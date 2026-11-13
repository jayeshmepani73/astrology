import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import *
import hashlib,models as MD
P=ROOT;V='4.0.0'
def jl(n):return json.loads((P/n).read_text())
def dump(n,x):(P/n).write_text(json.dumps(x,ensure_ascii=False,indent=1)+'\n')
N=jl('normalized_corpus.json');REC={x['id']:x for x in N['records']};PROF={p['id']:p for p in jl('profiles.json')['profiles']};EDGES=jl('precedence.json')['edges'];GROUPS=jl('variants.json')['groups'];COV=jl('coverage.json')
SIGNS=['Aries','Taurus','Gemini','Cancer','Leo','Virgo','Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces']
old=json.loads((Path(__file__).resolve().parent/'legacy'/'pass3_input_fields.json').read_text())['fields']
fields={}
def reg(n):
    if not n:return
    op=n['op']
    if op=='MEMBER':
        f=n['field'];vals=n['values'];t='boolean' if type(vals[0]) is bool else 'integer' if type(vals[0]) is int else 'string'
        d=fields.setdefault(f,{'type':t,'observed_values':set()});d['observed_values'].update(vals)
    elif op=='CONTAINS':d=fields.setdefault(n['field'],{'type':'string_set','observed_values':set()});d['observed_values'].add(n['value'])
    elif op=='GE':fields.setdefault(n['field'],{'type':'integer','observed_values':set()})
    elif op=='GT':fields.setdefault(n['field'],{'type':'exact','observed_values':set()})
    elif op=='EQ_FIELDS':
        for f in (n['left'],n['right']):fields.setdefault(f,{'type':'integer','observed_values':set()})
    elif op in ('ALL','ANY'):[reg(c) for c in n['args']]
    elif op=='NOT':reg(n['arg'])
    elif op=='CMP':fields.setdefault(n['field'],{'type':'exact','observed_values':set()})
    elif op=='SWITCH':reg(n['if_on']);reg(n['if_off'])
for x in N['records']:
    if x['model']:
        reg(x['model']['predicate']);reg(x['model']['applicability'])
        for a in (x['model'].get('alternatives') or {}).values():reg(a)
for e in EDGES:
    if e['runtime'] and e['runtime'].get('guard'):reg(e['runtime']['guard'])
ENUMS={'nakshatra.name':MD.NAK,'masa.name':MD.MASA,'vara':['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],'paksha':['Shukla','Krishna'],'ayana':['Uttarayana','Dakshinayana'],'lagna.sign':SIGNS,'navamsha.sign':SIGNS,'sun.sign':SIGNS,'travel.direction':['east','south','west','north'],'time.day_or_night':['day','night'],'lagna.category':['movable','fixed','dual'],'pregnancy.month_system':['solar','lunar','savana','unspecified_by_caller'],'child.sex':['son','daughter'],'simanta.samskara_view':['woman_samskara','foetus_samskara'],'scope.performer':['father','other_pure_performer','other'],'scope.actor':['king','other'],'navamsha.category':['movable','fixed','dual'],'ritu':['Vasanta','Grishma','Varsha','Sharad','Hemanta','Shishira']}
RANGES={'tithi.ordinal':(1,15),'birth.relative_day':(1,None),'custom.selected_relative_day':(1,None),'pregnancy.month_ordinal':(1,10),'panchaka.remainder':(0,8),'travel.days_since_return_entry':(0,None),'travel.years_since_previous_departure':(0,None),'travel.months_since_previous_departure':(0,None),'travel.days_since_previous_departure':(0,None)}
out={}
for f,d in sorted(fields.items()):
    spec={'type':d['type']}
    if f in ENUMS:spec['enum']=ENUMS[f]
    elif d['type'] in ('string','string_set'):
        spec['referenced_values']=sorted(d['observed_values']);spec['open_domain']=True
    if f in RANGES:
        lo,hi=RANGES[f];spec['minimum']=lo
        if hi is not None:spec['maximum']=hi
    if f=='wife.pregnancy_months_elapsed':spec['minimum']=0
    if f=='lagna.degree_in_sign':spec['minimum']=0;spec['exclusive_maximum']=30;spec['unit']='degree of arc within the lagna sign (exact rational, 0 <= d < 30)';spec['note']='PASS7D: only the Vidyamadhaviya commentary dual-sign split (DEF-SIGN-*-VM-SPLIT) reads it, behind include_cross_source_definitions; boundary 15 = 30/2 exact, the point 15 itself NOT_STATED (J-18). 7D-FINAL-1.0.1: sign length 30 bhagas stated in the corpus (Martandavallabha "राशिभागास्त्रिंशत् ३०", definitions.json sign_length_basis, sha256-pinned).'
    if d['type']=='string_set':spec['note']='Caller-declared set of named segments containing the candidate instant; boundaries NOT_STATED_IN_TEXTS. Empty array = no named segment.'
    for k,v in (('vara',None),):pass
    out[f]=spec
for f,spec in out.items():
    if 'enum' in spec and f in fields and fields[f]['type'] in ('string','string_set'):
        miss=set(fields[f]['observed_values'])-set(spec['enum']);assert not miss,(f,miss)
dump('input_fields.json',{'kind':'input_fields','version':V,'fields':out,'unknown_fields_policy':'Unregistered keys are ignored and never executable. A registered key absent or null makes dependent predicates UNKNOWN (three-state).','exact_arithmetic':'Integers must be JSON integers within +/-9007199254740991; exact quantities as {"numerator":"..","denominator":".."} strings; floats rejected.'})
FLAGS={'apply_in_source_edges':True,'apply_newentry_navamsha_exception':True,'apply_short_travel_panchaka_exception':True,'apply_dikshula_remedy_cancellations':True,'enable_profile_local_permissions':True,'include_modern_and_documentary_profiles':False,
 'include_adjacent_verse_tags':True,'include_cross_source_definitions':True,'include_cross_source_readings':True,'include_synonym_gloss_decodings':True}  # PASS7D evidence switches (relayed by J): default ON
cfg={'kind':'config','version':V,'mode':'EXTRACT','evaluation_mode':'WITH_CANCELLATIONS','optional_flags':FLAGS,'disabled_rule_ids':[],'tradition_selection':{g['id']:'ALL_UNRESOLVED' for g in GROUPS},'profile_selection':{a:'ALL_PROFILES' for a in RAW},
 'retired_flags':{'enable_modern_secondary_windows':'retired: modern windows are modern_factor_out_of_scope (owner decision relayed by J, 2026-11-12)','enable_inferred_durmuhurta_indices':'retired: durmuhurta computed only from text-tied records; none executable in pass7','use_engineering_half_open_endpoints':'retired: no default endpoints; endpoints NOT_STATED_IN_TEXTS are surfaced, never filled'}}
dump('config.json',cfg)
# ------------- evaluation spec -------------
PRIOR=['sagai_vagdana','simantonnayana','chhathi_shashthi_puja','griha_pravesh_new','griha_pravesh_after_travel','griha_pravesh_old','vivah','travel']
SUBTYPE={'griha_pravesh_new':'apurva','griha_pravesh_after_travel':'sapurva','griha_pravesh_old':'dvandva / jirna (and source terms dvyatmaka, purva-apurva) — naming conflict P7-C01'}
PRI={'CANCEL_GUARD':4,'FORBID':5,'REQUIRE':6,'QUALIFIED':7,'ALLOW':8,'RECOMMEND':8}
def fields_of(n,acc):
    if not n:return acc
    if 'field' in n:acc.add(n['field'])
    for k in ('left','right'):
        if k in n:acc.add(n[k])
    for c in n.get('args',[]):fields_of(c,acc)
    if 'arg' in n:fields_of(n['arg'],acc)
    return acc
DEFS_J=jl('definitions.json');DEFD={d['id']:d for d in DEFS_J['definitions']};SWITCH_FLAGS=['include_adjacent_verse_tags','include_cross_source_definitions','include_cross_source_readings','include_synonym_gloss_decodings']
GD={g['id']:g for g in GROUPS}
SPEC_VERSION='7D-FINAL-1.0.1'
def fields_all(n,acc):
    if not n:return acc
    if 'field' in n:acc.add(n['field'])
    for k in ('left','right'):
        if k in n:acc.add(n[k])
    for k in ('if_on','if_off','arg'):
        if n.get(k):fields_all(n[k],acc)
    for c in n.get('args',[]):fields_all(c,acc)
    return acc
def verdict_map(effect):
    # what one check contributes when its predicate is TRUE / FALSE / UNKNOWN (applicability TRUE); see aggregation_order
    return {'FORBID':{'TRUE':'FORBIDDEN (FORBID_MATCHED)','FALSE':'no verdict from this check (FORBID_NOT_TRIGGERED)','UNKNOWN':'UNKNOWN (MISSING_FACT)'},
            'REQUIRE':{'TRUE':'ALLOWED-candidate (REQUIREMENT_MET)','FALSE':'FORBIDDEN (REQUIREMENT_UNMET)','UNKNOWN':'UNKNOWN (MISSING_FACT)'},
            'ALLOW':{'TRUE':'ALLOWED (ALLOW_MATCHED)','FALSE':'no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN)','UNKNOWN':'UNKNOWN (MISSING_FACT)'},
            'RECOMMEND':{'TRUE':'ALLOWED (ALLOW_MATCHED)','FALSE':'no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN)','UNKNOWN':'UNKNOWN (MISSING_FACT)'},
            'QUALIFIED':{'TRUE':'QUALIFIED (QUALIFIED_MATCHED)','FALSE':'no verdict from this check','UNKNOWN':'UNKNOWN (MISSING_FACT)'},
            'CANCEL_GUARD':{'TRUE':'targets CANCELLED (PROHIBITION_CANCELLED_IN_SOURCE)','FALSE':'targets stand','UNKNOWN':'targets UNKNOWN (GUARD_UNKNOWN)'}}[effect]
def field_spec(f):
    sp=dict(out.get(f,{'type':'UNREGISTERED'}));sp.pop('referenced_values',None);sp.pop('note',None)
    if 'unit' not in sp:sp['unit']={'integer':'count / ordinal (see field name)','exact':'exact rational {numerator,denominator} strings','boolean':'none','string':'enumerated name','string_set':'set of caller-declared named segments'}.get(sp.get('type'),'none')
    return dict(field=f,**sp)
def defs_used(x):
    out_=[]
    for d in ((x.get('formalization_trace') or {}).get('definitions') or []):
        out_.append({'token':d.get('token'),'term':d.get('term'),'status':d['status'],'scope':d.get('scope'),'definition_ids':d.get('definition_ids',[]),'citations':d.get('citations',[]),
                     'switches':sorted({f for i in d.get('definition_ids',[]) for f in (DEFD[i]['switches'] if i in DEFD else [])}|({'include_cross_source_definitions'} if d.get('scope')=='cross_source' else set())),
                     'definition_sources':[{'id':i,'citation':DEFD[i]['source']['citation'],'file':DEFD[i]['source']['file'],'lines':[DEFD[i]['source']['line_start'],DEFD[i]['source']['line_end']],'pdf_page':DEFD[i]['source'].get('pdf_page'),'quote_sha256':DEFD[i]['source']['quote_sha256']} for i in d.get('definition_ids',[]) if i in DEFD]})
    return out_
def edge_detail(e):
    rt=e['runtime'] or {}
    return {'id':e['id'],'executable':e['executable'],'source_relation':e['source_relation'],'mode':rt.get('mode'),'guard_record':rt.get('guard_record'),'guard_predicate':rt.get('guard'),'flag':rt.get('flag'),'targets':rt.get('targets'),
            'relation_verbatim':e['raw'].get('relation'),'guard_verbatim':e['raw'].get('guard'),'limitations_verbatim':e['raw'].get('limitations'),'citation_record_ids':e['raw'].get('citation_record_ids'),'not_executable_reason':e['not_executable_reason']}
def group_detail(g):
    G=GD[g];return {'id':g,'scope':G['scope'],'status':G['status'],'default':G['default'],'title_verbatim':G.get('title_verbatim'),'record_alternatives':G.get('record_alternatives'),'options':[{'id':o['id'],'label':o['label'],'member_record_ids':o['member_record_ids']} for o in G['options']]}
spec_acts=[]
for act in PRIOR+[a for a in RAW if a not in PRIOR]:
    ps=[p for p in PROF.values() if p['activity_id']==act];req=set();plist=[]
    for p in sorted(ps,key=lambda p:({'COMPLETE':0,'PARTIAL':1,'UNRESOLVED':2}.get(p['certificate'],3),p['id'])):
        checks=[];pin=set()
        gids=sorted(set(p['gating_record_ids'])|{i for k,v in (p.get('gating_record_ids_by_switch') or {}).items() for i in v})
        for rid in gids:
            x=REC[rid];mdl=x['model']
            sw={'switch_sensitive_flags':x['switch_sensitive_flags'],'state_by_switch':x['by_switch'],'pair_support_evidence_tier':x['pair_support_evidence_tier'],'gating_by_default':rid in p['gating_record_ids']}
            if not mdl:checks.append(dict({'priority':None,'record_id':rid,'executable':False,'state':x['execution_state'],'verdict':'BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires)','blocker_code':x['blocker_code'],'blocker_detail':x['blocker_detail'],'citation':x['raw']['citation'],'url':x['raw']['url'],'quote_kind':x['raw']['quote_kind'],'interpretation_verbatim':x['raw']['interpretation'],'factor':x['factor_normalized'],'variant_group_ids':x['variant_group_ids']},**sw));continue
            fs=fields_all(mdl['predicate'],set());fields_all(mdl['applicability'],fs)
            for a in (mdl.get('alternatives') or {}).values():fields_all(a,fs)
            pin|=fs
            if x['execution_state']=='EXECUTABLE':req|=fs
            checks.append(dict({'priority':PRI[mdl['effect']],'record_id':rid,'executable':x['execution_state']=='EXECUTABLE','state':x['execution_state'],'effect':mdl['effect'],'verdict':verdict_map(mdl['effect']),'grade':mdl.get('grade'),
              'applicability':mdl['applicability'],'predicate':mdl['predicate'],'alternatives':mdl.get('alternatives'),'endpoints':mdl['endpoints'],'limitations':mdl['limitations'],'day_count':mdl.get('day_count'),'inputs':sorted(fs),
              'definitions_used':defs_used(x),'citation':x['raw']['citation'],'url':x['raw']['url'],'quote_kind':x['raw']['quote_kind'],'source_status_claim':x['raw']['status'],'independently_primary_verified':False,
              'interpretation_verbatim':x['raw']['interpretation'],'factor':x['factor_normalized'],'variant_group_ids':x['variant_group_ids'],'blocker_code':x['blocker_code'],'blocker_detail':x['blocker_detail']},**sw))
        checks.sort(key=lambda c:(c['priority'] is None,c['priority'] or 99,c['record_id']))
        stated=set(p['stated_factors']);row=COV['activities'][act]
        eds=[e for e in EDGES if p['id'] in e['target_profiles']]
        plist.append({'profile_id':p['id'],'work_key':p['work_key'],'edition_family':p['edition_family'],'layer':p['layer'],'certificate':p['certificate'],'certificate_by_switch':p['certificate_by_switch'],'source_classes':p['source_classes'],
          'modern_or_documentary':any(REC[r]['raw']['text_type'] in ('modern_compilation','modern_custom_note','regional_press_custom_documentation','regional_encyclopedic_custom_documentation') for r in p['record_ids']),
          'mediated_quotation':' quoting ' in p['work_key'],'stages':p['stages'],'inputs':[field_spec(f) for f in sorted(pin)],'ordered_checks':checks,
          'exceptions_and_cancellations':[edge_detail(e) for e in eds],'in_source_edges':[e['id'] for e in eds],'within_source_precedence':'check priorities P4 CANCEL_GUARD > P5 FORBID > P6 REQUIRE > P7 QUALIFIED > P8 ALLOW/RECOMMEND; only SAME_SOURCE edges (same work, edition family, layer) execute; no cross-source precedence',
          'variant_group_ids':p['variant_group_ids'],'variant_groups':[group_detail(g) for g in p['variant_group_ids']],
          'factors_stated_in_profile':sorted(stated),'factors_not_stated_in_profile':sorted(f for f in COV['factors'] if f not in stated and f not in MODERN),'modern_factors':{f:row[f]['status'] for f in sorted(MODERN)},
          'non_gating_record_ids':p['non_gating_record_ids'],'non_resolving_record_ids':p['non_resolving_record_ids'],'blockers':p['blockers'],
          'profile_verdict':{'COMPLETE':'evaluated; votes in the activity result','PARTIAL':'evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED','UNRESOLVED':'as PARTIAL; no executable gating check','NO_GATING_CONDITION':'NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION','NO_RESOLVING_EVIDENCE':'NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION','NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED':'NOT_STATED.PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED','NO_DECIDING_EVIDENCE_ADJACENT_VERSE_TAGS_OFF':'NOT_STATED.PROFILE_EVIDENCE_ADJACENT_VERSE_SWITCHED_OFF'}[p['certificate']]})
    spec_acts.append({'activity_id':act,'priority':act in PRIOR,'griha_pravesh_subtype':SUBTYPE.get(act),'required_inputs_executable':sorted(req),'always_required':['scope.stage'],
      'factor_status':{f:v['status'] for f,v in COV['activities'][act].items()},'profiles':plist,
      'complete_profile_ids':[p['profile_id'] for p in plist if p['certificate']=='COMPLETE'],
      'complete_profile_ids_by_switch':{k:[p['profile_id'] for p in plist if p['certificate_by_switch'][k]=='COMPLETE'] for k in sorted(plist[0]['certificate_by_switch'],reverse=True)} if plist else {}})
used_defs=sorted({i for a in spec_acts for p in a['profiles'] for c in p['ordered_checks'] for d in (c.get('definitions_used') or []) for i in d['definition_ids']})
CHANGE_101={'version':'7D-FINAL-1.0.1','date_ist':'2026-11-13','pass':'PASS7D patch (J answers relayed by J, 18:28 IST)','status':'FINAL','changes':[
  'Spec version 7D-FINAL-1.0.0 -> 7D-FINAL-1.0.1; 1.0.0 backed up in ../architecture_7dfinal_1.0.0_backup_20261113/ (frozen trees referenced by hash). J answers recorded in SPEC.md §0.2f as relayed by J.',
  'J-16, J-17, J-19: agreed by J (relayed by J); kept as implemented; no data change.',
  'J-18: corpus search FOUND a 30-bhaga sign: Martandavallabha (Narayana, commentary on Muhurta Martanda) "राशिभागास्त्रिंशत् ३०" in three frozen OCR copies, hora = first/other 15 bhagas, and Vriddha-Vasishtha Samhita shadvarga v.95 "त्रंशदभागं लग्नमितं"; 5 witnesses added and sha256-pinned (W-MM-comm-rashi30, W-MM-comm-rashi30-kh1904, W-MM-comm-rashi30-ia2021, W-MM-comm-hora15-ia2021, W-VVS-6.95); definitions.json gains sign_length_basis.',
  'J-18: DEF-SIGN-STHIRA_SIGN-VM-SPLIT and DEF-SIGN-CHARA_SIGN-VM-SPLIT: split.sign_length 30/1 with its basis; boundary 15/1 = 30/2 (unchanged value); the dual-half part (CMP on lagna.degree_in_sign) now sits behind SWITCH include_cross_source_definitions (OFF -> NOT_STATED for every dual-sign degree); boundary point 15 stays NOT_STATED. Models of GRIHA_PRAVESH_NEW-077, HARVEST-001-P3C02, GRAIN_STORAGE-002-P3C03, SIMANTONNAYANA-086 re-derived (still PARTIAL under every switch key).',
  'J-18: input field lagna.degree_in_sign: note now cites the pinned 30-bhaga basis; type, minimum 0 and exclusive_maximum 30 unchanged.',
  'J-20: agreed by J (relayed by J): surgery tithis stay ALLOW tithi.ordinal in {4,9,14}; no "only" word (only/solely/exclusively/एव/केवल/ही/मात्र) in SURGERY_MEDICAL-001-P3C05 or -005; no data change.',
  'CRADLING-001-P3C01: held at UNKNOWN as instructed by J (relayed by J): EXECUTABLE -> NON_EXECUTABLE, blocker DAY_COUNT_ORIGIN_NOT_STATED; no corpus text states the day-count origin; the hand model is kept in formalization_trace.held_model and never executed. Profile cradling::Muhurta Chintamani PARTIAL -> UNRESOLVED (all 16 switch keys).',
  'Other day-count records using the caller convention listed for J (SPEC §0.2f; validation_report.json reported_for_j), not changed: 14 CHHATHI_SHASHTHI_PUJA records, TRAVEL-093, TRAVEL-094.',
  'Counts 1.0.0 -> 1.0.1: deciding EXECUTABLE 281 -> 280, NON_EXECUTABLE 116 -> 117; certificates PARTIAL 98 -> 97, UNRESOLVED 209 -> 210; COMPLETE 40 (default 35) unchanged in every switch scenario; records 1886, profiles 441, edges 52 (16 executable), variant groups 92, checks 105 unchanged; fixtures 1529 -> 1564 (+47 new: J-18 sign length and cross-source-off split, CRADLING hold, J-20; -12 CRADLING execution fixtures removed).',
  'validate.py: new fixture categories j18_sign_length, cradling_hold, j20; split fixtures evaluate the switch-specialised predicate; report adds reported_for_j.']}
CHANGELOG=[
 CHANGE_101,
 {'version':'7D-FINAL-1.0.0','date_ist':'2026-11-13','pass':'PASS7D','status':'superseded by 7D-FINAL-1.0.1',
  'changes':['frozen_pass7d corpus (rules, precedence_pass7, conflicts_pass7/7d, page transcriptions) replaces frozen_pass7 for those files',
             '6 pair-support tag changes; 18 unresolved records stay non-deciding',
             'J-11..J-15 answers relayed by J; new judgment calls J-16..J-20 open for J',
             'evidence switches include_adjacent_verse_tags, include_cross_source_definitions, include_cross_source_readings, include_synonym_gloss_decodings (all default ON); certificates per switch combination',
             'star-class definitions decoded token by token from cited deity-to-nakshatra tables (sha-pinned); synonym/gloss decodings behind a switch; OCR tokens PASS7D did not confirm never decide; Bharani (NS gloss only) never decides; Abhijit span NOT_STATED',
             'Vidyamadhaviya commentary dual-sign split (lagna.degree_in_sign, exact boundary 15/1, boundary point NOT_STATED)',
             'mediated quotations ("<host> quoting <authority>") are separate profiles (J-15)',
             'P7D-N02 overlap: GRIHA_PRAVESH_AFTER_TRAVEL-002 kept non-gating, counted once via TRAVEL-019',
             'P7D-C01..C03 kept verbatim as selectable variants; CRADLING-001-P3C01 day count origin NOT_STATED',
             'new predicate ops CMP (exact rational comparison) and SWITCH']},
 {'version':'4C+7C','date_ist':'2026-11-12','pass':'PASS4C + PASS7C','status':'superseded','changes':['definitions registry; PASS7C pair-support tags (see PASS4_ARCHITECTURE_CHANGELOG.md)']}]
PORTING=['Load evaluation_spec.json, input_fields.json, config.json, definitions.json, profiles.json, precedence.json, variants.json; never derive data from the markdown.',
 'Implement the predicate AST exactly: MEMBER, CONTAINS, GE (closed), GT (open), EQ_FIELDS, CMP (LT/EQ/GT on exact rationals), ALL, ANY, NOT, NOT_STATED (always UNKNOWN), SWITCH (replace by if_on/if_off from config.optional_flags BEFORE evaluation).',
 'Three-state logic: TRUE / FALSE / UNKNOWN; ALL = FALSE if any FALSE else UNKNOWN if any UNKNOWN else TRUE; ANY = TRUE if any TRUE else UNKNOWN if any UNKNOWN else FALSE; NOT swaps TRUE/FALSE, keeps UNKNOWN.',
 'Exact arithmetic only: JSON integers within +/-9007199254740991; rationals as {"numerator","denominator"} decimal strings, denominator > 0, normalised by gcd; floats and numeric strings are INVALID_INPUT. Python: int + fractions.Fraction. Dart: int (or BigInt) + a Rational class; never double.',
 'Validate facts against input_fields.json first (types, enums, minimum, maximum, exclusive_maximum); any error -> INVALID_INPUT.INVALID_FACTS.',
 'Evidence switches: compute key = the four flags in switch_key_order as 1/0; use profiles[].certificate_by_switch[key], gating_record_ids_by_switch[key] and records[].by_switch[key] (role, execution_state).',
 'Run checks in priority order P1..P9 (single forward pass; RETURN at the first terminal); apply only executable SAME_SOURCE edges; expand variant groups as dimensions, never pick one silently.',
 'Return RESULT {status, valid, computed_value, reason, rejected_candidates}; every (status, reason) pair in validate.py TERMINALS is unique.',
 'Conformance: run every fixture of validation_report.json (name, category, expected [status, reason]) through the port and compare; the port is conformant only when all pass. Python reference: validate.py.',
 'Iterate lists in file order; never rely on hash-map order. Keep NOT_STATED distinct from UNKNOWN and from modern_factor_out_of_scope.']
dump('evaluation_spec.json',{'kind':'evaluation_spec','version':V,'spec_version':SPEC_VERSION,'status':'FINAL','pass':'7D','independent_primary_verification':0,
 'verification_note':'independent primary verification = 0: citations, quotes and statuses are source-claimed by the research passes and re-read from the frozen copies; no primary source was independently verified in this run.',
 'changelog':CHANGELOG,
 'conformance_fixtures':{'runner':'validate.py','report':'validation_report.json (fixtures[]: name, category, ok, expected [status, reason], got)','examples':'example_output.json','command':'/workspace/.venv-muhurta-schema/bin/python validate.py'},
 'porting_targets':{'python':'astrology','dart':'nirnay'},'porting_checklist':PORTING,
 'verdicts':['ALLOWED','FORBIDDEN','QUALIFIED','VARIANT','NOT_STATED','CANCELLED','UNKNOWN','INVALID_INPUT'],
 'check_priorities':{'1':'INPUT VALIDATION (INVALID_INPUT)','2':'PROFILE/STAGE APPLICABILITY','3':'VARIANT EXPANSION','4':'CANCEL_GUARD evaluation (in-source edges)','5':'FORBID','6':'REQUIRE','7':'QUALIFIED','8':'ALLOW/RECOMMEND','9':'FALLBACK NOT_STATED'},
 'aggregation_order':['INVALID_INPUT','NOT_STATED.NO_APPLICABLE_RULE','FORBIDDEN','UNKNOWN','QUALIFIED','ALLOWED','CANCELLED','NOT_STATED.ALL_SILENT'],
 'uncertified_profile_rule':'FORBIDDEN from an executable prohibition is sound and is returned; every other outcome of an uncertified profile is UNKNOWN.PROFILE_NOT_CERTIFIED.',
 'switches':{'switch_key_order':SWITCH_FLAGS,'defaults':{f:FLAGS[f] for f in SWITCH_FLAGS},'meaning':{'include_adjacent_verse_tags':'PASS7C adjacent-verse pair-support tags (evidence tier ADJACENT_VERSE_BLOCK_TOPIC) decide (relayed by J: default ON)',
   'include_cross_source_definitions':'class terms resolved from another work decide','include_cross_source_readings':'J-14 NS 6.33-34 label alignment decides','include_synonym_gloss_decodings':'J-12 synonym/gloss token decodings decide'},
   'other_flags':{f:FLAGS[f] for f in FLAGS if f not in SWITCH_FLAGS}},
 'input_fields':out,
 'definitions':[{'id':i,'term':DEFD[i]['term'],'kind':DEFD[i]['kind'],'field':DEFD[i]['field'],'status':DEFD[i]['status'],'layer':DEFD[i]['layer'],'predicate':DEFD[i]['predicate'],'switches':DEFD[i]['switches'],
   'tokens':[{k:t[k] for k in ('token','decoding_kind','deciding','rows','members','tables','reading')} for t in (DEFD[i]['tokens'] or [])],'split':DEFD[i]['split'],
   'citation':DEFD[i]['source']['citation'],'file':DEFD[i]['source']['file'],'lines':[DEFD[i]['source']['line_start'],DEFD[i]['source']['line_end']],'pdf_page':DEFD[i]['source'].get('pdf_page'),'quote_sha256':DEFD[i]['source']['quote_sha256'],'conflicts_with':DEFD[i]['conflicts_with']} for i in used_defs],
 'portability':'Predicates are a closed whitelist (MEMBER, CONTAINS, EQ_FIELDS, GE, GT, CMP, ALL, ANY, NOT, NOT_STATED, SWITCH); integers only, rationals as numerator/denominator strings; no eval. Python reference: validate.py; Dart port: same AST walk with int/BigInt and a rational class.',
 'activities':spec_acts})
print('spec ok',len(spec_acts),len(out),'fields')
