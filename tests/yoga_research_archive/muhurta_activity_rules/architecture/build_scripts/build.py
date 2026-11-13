import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import *
import hashlib,copy,itertools
import models as MD
import models_4b as M4B
import formalize as FZ
import pair_tags as PT
import definitions as DEFS
import switches as SW
import decodings as DEC
OVERLAP={'GRIHA_PRAVESH_AFTER_TRAVEL-002':{'group':'P7D-N02','counted_via':'TRAVEL-019','basis':'frozen_pass7d/conflicts_pass7d.json notes P7D-N02: same MC 11.80-81 exception; not merged, IDs kept (J-19)'}}
TAGS_DOC=PT.load_tags();TAG_ERRS=PT.validate_tags(TAGS_DOC,ALL);assert not TAG_ERRS,TAG_ERRS;TAGS=TAGS_DOC['tags'];UNRES=TAGS_DOC.get('unresolved',{})
MCB={k.lower():[FZ.NAK_AL[v.lower()] for v in vs] for k,vs in json.loads((S7/'star_class_bindings_pass4.json').read_text())['groups'].items() if k.lower()!='kshipra'}
AUTO_LOG=[];DEFVAR={}
SIGN_ORIGIN='SIGN_TABLE_7D_FINAL_1_0_2';SIGNWIRE_STATE={};SWITCHABLE_ORIGINS=('PASS4B_TEXT_FORMALIZER',SIGN_ORIGIN)
SIGNWIRE={'GRIHA_PRAVESH_NEW-022':'7D-FINAL-1.0.2: "चरे लग्ने चरांशस्थे" (Muhurta Ganapati 22.11) — movable lagna AND movable navamsha; the movable class of the lagna sign and of the navamsha sign is now read from the cited sign table (no MG definition: cross_source; navamsha application stated only in the Piyushadhara, cross_source).'}
def has_not_stated(n):
    if not n:return False
    if n['op']=='NOT_STATED':return True
    return any(has_not_stated(a) for a in n.get('args',[])) or has_not_stated(n.get('arg'))
P=ROOT;BK=Path(__file__).resolve().parent/'legacy';V='4.0.0'
def dump(n,x):(P/n).write_text(json.dumps(x,ensure_ascii=False,indent=1)+'\n')
def jl(p):return json.loads(Path(p).read_text())
P3=jl(Path(__file__).resolve().parent/'p3_models.json')
NONSEL={'procedure','deity','ritual_location','ritual_direction','sequence'}
MOD_AUD={'mislabelled_classical_time_of_day_not_planetary_hora':'CLASSICAL_TIME_OF_DAY_NOT_PLANETARY_HORA','hora_term_is_varga_division_not_modern_hora':'D2_VARGA_DIVISION_NOT_PLANETARY_HORA','ambiguous_hora_term_flag':'AMBIGUOUS_NOT_IMPLEMENTED'}
P3_EFFECT={'ORDINARY':('QUALIFIED','ordinary_as_stated'),'DISFAVOUR':('QUALIFIED','disfavoured_as_stated'),'EXEMPTION_DECLARATION':('CANCEL_GUARD',None)}
P3_DROP={'CONTRACTS-002':'record now rule_architect_exclusion=true (Drik hora page)','GRIHA_PRAVESH_NEW-007-C03':'record became a source_bundle in pass4 (split into -P4C01/-P4C02)'}
SUBTYPE_TEXT=('subtype unspecified','subtype not distinguished','not distinguished here','new/old subtype unspecified','subtype not')
# 7D-FINAL-1.0.2 (relayed by J, item B): the pass-3 notes on amavasya/purnima read as a ban on runtime mapping; they govern formalization only (EVALUATION_SPEC tithi_input)
LIMIT_FIX={('VIVAH-011-C01','Krishna 11–14 and explicitly supplied amavasya; do not silently infer a phase boundary or a Krishna ordinal15→amavasya mapping.'):
  'Krishna 11–14, or amavasya. The text names amavasya, so the formalization reads tithi.is_amavasya and does not rewrite it as Krishna ∧ tithi.ordinal 15; the evaluator never derives tithi.is_amavasya from tithi.ordinal. This is a formalization rule only: the port may set tithi.is_amavasya from a 1..30 panchang tithi number (n = 30) by EVALUATION_SPEC tithi_input (Muhurta Prakasha vv.10-11, pinned; the numeral 30 is from the modern gloss — flagged). When a tithi begins or ends (phase boundary) is NOT_STATED_IN_TEXTS. [wording corrected in 7D-FINAL-1.0.2]',
 ('TRAVEL-002','Current source gives explicit full/new Moon/rikta; flags explicit rather than guessed ordinal15 phase. Rikta numeric definition explicitly present in MC VIVAH-002; no cancellation inferred.'):
  'The text names full Moon, new Moon and the rikta tithis; full/new Moon are read from tithi.is_purnima / tithi.is_amavasya, never derived by the evaluator from tithi.ordinal 15 (formalization rule only; the port may set the booleans from a 1..30 panchang tithi number by EVALUATION_SPEC tithi_input). Rikta numeric definition explicitly present in MC VIVAH-002; no cancellation inferred. [wording corrected in 7D-FINAL-1.0.2]'}
def p3lim(rid,lims):return [LIMIT_FIX.get((rid,l),l) for l in lims]
def p3model(rid):
    v=P3[rid];eff,grade=P3_EFFECT.get(v['effect'],(v['effect'],None))
    return {'effect':eff,'predicate':v['predicate'],'applicability':v['applicability'],'grade':grade,'limitations':p3lim(rid,v['limitations']),'endpoints':'CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS','formalization':v['formalization'],'model_origin':'pass3_architecture_carried (raw changed only in metadata fields %s)'%v['raw_changed_fields']}
records=[];order=0
for act,a in RAW.items():
    for i,r in enumerate(a['rules']):
        rid=r['id'];mfa=r.get('modern_factor_audit');bundle=r['record_type']=='source_bundle';excl=r.get('rule_architect_exclusion') is True
        ledger='PROVENANCE_SOURCE_BUNDLE' if bundle else 'PROVENANCE_ARCHITECT_EXCLUDED' if excl else 'ACTIVE'
        if bundle and excl:ledger='PROVENANCE_SOURCE_BUNDLE_AND_ARCHITECT_EXCLUDED'
        fnorm='time_of_day' if mfa=='mislabelled_classical_time_of_day_not_planetary_hora' else r['factor']
        eff_sup,sup_origin=PT.effective_pair_support(r,TAGS,UNRES);sup=support_class(dict(r,source_activity_pair_support=eff_sup));sup='PASS7D_UNRESOLVED_NOT_STATED' if sup_origin=='PASS7D_UNRESOLVED' else sup;tier=PT.evidence_tier(r,TAGS);modern=fnorm in MODERN;retained=mfa=='text_tied_to_activity_retain'
        model=None;state=None;code=None;detail=None;role=None
        if ledger!='ACTIVE':role='PROVENANCE_ONLY'
        elif sup.startswith('NON_RESOLVING'):role='NON_RESOLVING_EVIDENCE'
        elif rid in OVERLAP:role='NON_GATING:SAME_SOURCE_OVERLAP_P7D_N02'
        elif act.startswith('griha_pravesh') and any(t in r['interpretation'] for t in SUBTYPE_TEXT):role='SUBTYPE_UNBOUND_EVIDENCE'
        elif rid in MD.NONGATING:role='NON_GATING:'+MD.NONGATING[rid]['kind']
        elif rid=='CONTRACTS-014':role='NON_GATING:CALENDAR_RECORDING_NOT_SELECTION'
        elif fnorm in NONSEL and rid not in MD.MODELS:role='NON_GATING:RITUAL_INSTRUCTION'
        elif mfa=='ambiguous_hora_term_flag':role='GATING_CONDITION'
        elif modern and not retained:role='MODERN_FACTOR_OUT_OF_SCOPE'
        else:role='GATING_CONDITION'
        latent_role=role
        if role=='GATING_CONDITION' and sup in ('LEGACY_ACTIVITY_FILED_UNTAGGED','PASS7D_UNRESOLVED_NOT_STATED'):role='NOT_DECIDING:PAIR_SUPPORT_UNRESOLVED_PASS7D' if sup_origin=='PASS7D_UNRESOLVED' else 'NOT_DECIDING:UNTAGGED_PAIR_SUPPORT'
        trace=None;fz_attempt=None
        if latent_role=='GATING_CONDITION':
            if mfa=='ambiguous_hora_term_flag':state,code,detail='NON_EXECUTABLE','AMBIGUOUS_TERM',MD.NONEXEC[rid]['detail']
            elif r.get('do_not_implement'):state,code,detail='NON_EXECUTABLE','DO_NOT_IMPLEMENT',r.get('do_not_implement_reason')
            elif rid in MD.MODELS:
                model=copy.deepcopy(MD.MODELS[rid])
                if rid in MD.NONEXEC:state,code,detail='PARTIAL',MD.NONEXEC[rid]['code'],MD.NONEXEC[rid]['detail'];model['formalization']='PARTIAL'
                elif r['status']=='W':state,code,detail='PARTIAL','TEXT_READING_UNCERTAIN','frozen status W';model['formalization']='PARTIAL'
                else:state='EXECUTABLE'
            elif rid in M4B.H:
                h=M4B.H[rid];model={k:copy.deepcopy(h[k]) for k in ('effect','predicate','applicability','grade','limitations')+(('day_count',) if 'day_count' in h else ())};model['endpoints']='CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS';model['formalization']='COMPLETE_CLAUSE';model['model_origin']='pass4b_hand_formalization'
                state='EXECUTABLE' if r['status']!='W' else 'PARTIAL'
                if state=='PARTIAL':code,detail='TEXT_READING_UNCERTAIN','frozen status W';model['formalization']='PARTIAL'
                trace={'origin':'PASS4B_HAND','record_id':rid,'quote_span':r.get('quote'),'interpretation_span':r['interpretation'],'citation':r['citation'],'rationale':h['rationale'],'judgment_calls':h['judgment_calls'],'tier':'T1','superseded_state':h['supersedes_state']}
                if h.get('hold'):  # 7D-FINAL-1.0.1 (relayed by J): held at UNKNOWN; the hand model is kept for the record only and never executed
                    state,code,detail='NON_EXECUTABLE',h['hold']['code'],h['hold']['detail'];trace['held_model']=model;trace['held_by']='J (relayed by J, 7D-FINAL-1.0.1)';model=None
            elif rid in MD.NONEXEC and not (MD.NONEXEC[rid]['code']=='UNDEFINED_CLASS_IN_SOURCE' and FZ.auto(r,fnorm,work_key(r['source_work']),layer(r),MCB,ACT_OF[rid])[0] and FZ.auto(r,fnorm,work_key(r['source_work']),layer(r),MCB,ACT_OF[rid])[0]['class_resolutions']):state,code,detail='NON_EXECUTABLE',MD.NONEXEC[rid]['code'],MD.NONEXEC[rid]['detail'];fz_attempt=FZ.auto(r,fnorm,work_key(r['source_work']),layer(r),MCB,ACT_OF[rid])[1]
            elif rid in P3 and rid not in P3_DROP:
                model=p3model(rid)
                if model['effect']=='ALLOW' and P3[rid]['effect']=='ALLOW' and False:pass
                if rid in SIGNWIRE and model['formalization']!='PARTIAL' and r['status']!='W':  # 7D-FINAL-1.0.2 (relayed by J): caller category -> cited sign table
                    _wk=work_key(r['source_work']);wb,wa,wres=DEFS.wire_category(model['predicate'],_wk,layer(r),DEFS.author_group_of(_wk))
                    model['model_origin']+='; 7D-FINAL-1.0.2 sign-category wiring (caller-supplied lagna/navamsha category replaced by the cited sign table)'
                    if wa:model['predicate']={'op':'NOT_STATED','term':'+'.join(sorted({x['term'] for x in wres if x.get('variants')})),'reason':'DEFINITION_VARIANTS_UNRESOLVED_WITHOUT_EXPANSION: conflicting classical definitions; evaluated per alternative'};model['alternatives']=wa;model['alternative_group']='P4C-DEFVAR-'+rid;DEFVAR[rid]={'class_resolutions':wres,'alternatives':wa}
                    else:model['predicate']=wb
                    if any(has_not_stated(SW.specialize(a,SW.DEFAULTS)) for a in ([model['predicate']] if not wa else list(wa.values()))):
                        model['formalization']='PARTIAL';nsr=[x for x in wres if x['status']!='RESOLVED']
                        _sc,_sd='DEFINITION_NOT_STATED' if nsr else 'DEFINITION_MEMBER_NOT_STATED','; '.join('%s: %s'%(x['term'],x['reason']) for x in nsr) if nsr else 'a resolved definition carries a NOT_STATED member or token (see predicate reasons)'
                        model['limitations']=model['limitations']+[_sd];SIGNWIRE_STATE[rid]=('PARTIAL',_sc,_sd)
                    trace={'origin':SIGN_ORIGIN,'record_id':rid,'quote_span':r.get('quote'),'interpretation_span':r['interpretation'],'citation':r['citation'],'rationale':SIGNWIRE[rid]+' Class terms via the definitions registry: '+'; '.join('%s %s->%s[%s]'%(x['field'],x['token'],x['status'],x.get('scope')) for x in wres)+'.','judgment_calls':['J-27','J-28','J-31'],'tier':'T1','superseded_state':'EXECUTABLE (caller-supplied lagna.category / navamsha.category)','definitions':wres}
                if rid in SIGNWIRE_STATE:state,code,detail=SIGNWIRE_STATE[rid]
                elif model['formalization']=='PARTIAL':state,code,detail='PARTIAL','PASS3_PARTIAL','; '.join(model['limitations'])
                elif r['status']=='W':state,code,detail='PARTIAL','TEXT_READING_UNCERTAIN','frozen status W';model['formalization']='PARTIAL'
                else:state='EXECUTABLE'
            elif FZ.auto(r,fnorm,work_key(r['source_work']),layer(r),MCB,ACT_OF[rid])[0]:
                core,_=FZ.auto(r,fnorm,work_key(r['source_work']),layer(r),MCB,ACT_OF[rid])
                model={'effect':core['effect'],'predicate':core['predicate'],'applicability':None,'grade':None,'limitations':[],'endpoints':'CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS','formalization':'COMPLETE_CLAUSE','model_origin':'pass4c_text_formalizer_with_definitions_registry' if core['class_resolutions'] else 'pass4b_text_formalizer'}
                if core['alternatives']:model['alternatives']=core['alternatives'];model['alternative_group']='P4C-DEFVAR-'+rid;DEFVAR[rid]=core
                _preds=[model['predicate']] if not core['alternatives'] else list(core['alternatives'].values())
                ns_in=any(has_not_stated(SW.specialize(a,SW.DEFAULTS)) for a in _preds);ns_dep=any(SW.switch_flags_in(a) for a in _preds)
                state='EXECUTABLE' if r['status']!='W' else 'PARTIAL'
                if state=='PARTIAL':code,detail='TEXT_READING_UNCERTAIN','frozen status W';model['formalization']='PARTIAL'
                elif ns_in:
                    state='PARTIAL';model['formalization']='PARTIAL'
                    nsr=[x for x in core['class_resolutions'] if x['status']!='RESOLVED']
                    code='DEFINITION_NOT_STATED' if nsr else 'DEFINITION_MEMBER_NOT_STATED'
                    detail='; '.join('%s: %s'%(x['term'],x['reason']) for x in nsr) if nsr else 'a resolved definition carries a NOT_STATED member or token (see predicate reasons)'
                    model['limitations'].append(detail)
                prev='NON_EXECUTABLE:'+MD.NONEXEC[rid]['code'] if rid in MD.NONEXEC else 'NOT_FORMALIZED'
                trace={'origin':'PASS4B_TEXT_FORMALIZER','record_id':rid,'quote_span':r.get('quote'),'interpretation_span':r['interpretation'],'citation':r['citation'],'rationale':'Interpretation fully parsed: %s of %s values %s (polarity %s)%s.'%(core['effect'],core['field'],core['values'],core['polarity_words'],'; class term(s) via definitions registry: '+'; '.join('%s->%s[%s]'%(x['token'],x['status'],x.get('scope')) for x in core['class_resolutions']) if core['class_resolutions'] else ''),'judgment_calls':FZ.calls(core),'tier':'T1','superseded_state':prev,'formalizer_pass':'PASS4C' if core['class_resolutions'] else 'PASS4B','definitions':[{k:v for k,v in x.items() if k not in ('predicate','variants')} for x in core['class_resolutions']]}
                AUTO_LOG.append(rid)
            else:
                fz_attempt=FZ.auto(r,fnorm,work_key(r['source_work']),layer(r),MCB,ACT_OF[rid])[1]
                marks=[k for k,pat in [('STATUS_W',r['status']=='W'),('INTERP_MARK','Interp' in r['interpretation']),('UNCERTAIN_MARK',('?' in r['interpretation']) or ('UNCLEAR' in r['interpretation']) or ('not settled' in r['interpretation'])),('NOT_LISTED_MARK',any(s in r['interpretation'].lower() for s in ['not listed','not given','no list','not stated','not supplied','not defined','unstated'])),('CROSS_REF_MARK','same ' in r['interpretation'].lower()[:12] or 'cross-ref' in r['interpretation'].lower())] if pat]
                state,code,detail='NOT_FORMALIZED','NOT_FORMALIZED_IN_PASS4_ARCHITECTURE','markers: '+(','.join(marks) or 'none')
        records.append({'id':rid,'activity_id':act,'original_order':i,'source_pointer':f'/{act}/rules/{i}','raw':r,'ledger':ledger,'active':ledger=='ACTIVE',
          'profile_id':profile_id(r),'work_key':source_key(r),'host_work_key':work_key(r['source_work']),'edition_family':edition_family(r,work_key(r['source_work'])),'layer':layer(r),
          'support_class':sup,'factor_as_filed':r['factor'],'factor_normalized':fnorm,'hora_term_semantics':MOD_AUD.get(mfa),'modern_factor':modern,'modern_factor_audit':mfa,'text_tied_retained':retained,
          'do_not_implement':bool(r.get('do_not_implement')),'role':role,'execution_state':state,'blocker_code':code,'blocker_detail':detail,'model':model,
          'source_status_claim':r['status'],'independently_primary_verified':False,'pair_support_evidence_tier':tier,'overlap':OVERLAP.get(rid),'source_witness_relationship':r.get('witness_relationship'),'attributed_authority':r.get('attributed_authority'),'tier':'T1' if trace else 'T2','latent_role':latent_role,'pair_support_effective':eff_sup,'pair_support_origin':sup_origin,'formalization_trace':trace,'formalization_attempt':fz_attempt})
import daycount as DCNT  # 7D-FINAL-1.0.2 (relayed by J): dual-reading day counts
for x in records:
    if x['model'] is not None and x['id'] in DCNT.ORIGIN:DCNT.apply(x['id'],x['model'])
assert {x['id'] for x in records if x['model'] and x['model'].get('day_count')}==set(DCNT.ORIGIN),sorted(set(DCNT.ORIGIN)-{x['id'] for x in records if x['model'] and x['model'].get('day_count')})
assert not any(f in json.dumps(x['model']) for x in records for f in DCNT.RENAME),'old caller day-count field still in a model'
REC={x['id']:x for x in records}
# ---------------- PASS7D switches: role / execution state of every record under every switch combination ----------------
SWITCH_KEYS=[SW.key(f) for f in SW.combos()]
def rec_under(x,flags):
    role=x['role'];state=x['execution_state']
    if role=='GATING_CONDITION' and x['pair_support_evidence_tier']==PT.ADJ_TIER and not flags['include_adjacent_verse_tags']:role='NOT_DECIDING:ADJACENT_VERSE_TAG_SWITCHED_OFF'
    m=x['model']
    if m:
        preds=[m['predicate']]+list((m.get('alternatives') or {}).values())
        if (x['formalization_trace'] or {}).get('origin') not in SWITCHABLE_ORIGINS:assert not any(SW.switch_flags_in(p) for p in preds),x['id']
        elif state in ('EXECUTABLE','PARTIAL') and x['raw']['status']!='W':
            ps=[m['predicate']] if not m.get('alternatives') else list(m['alternatives'].values())
            state='PARTIAL' if any(SW.has_not_stated(SW.specialize(p,flags)) for p in ps) else 'EXECUTABLE'
    return role,state
for x in records:
    by={SW.key(f):list(rec_under(x,f)) for f in SW.combos()}
    assert by[SW.DEFAULT_KEY]==[x['role'],x['execution_state']],(x['id'],by[SW.DEFAULT_KEY])
    def _flip(k,j):return k[:j]+('0' if k[j]=='1' else '1')+k[j+1:]
    fl=sorted(f for j,f in enumerate(SW.SWITCH_FLAGS) if any(by[k]!=by[_flip(k,j)] for k in by))
    x['switch_sensitive_flags']=fl;x['by_switch']=by if fl else None
def role_state(rid,k):x=REC[rid];return tuple(x['by_switch'][k]) if x['by_switch'] else (x['role'],x['execution_state'])
# PASS4B J-3: auto models inherit the single stage applicability used by every other model of the same profile
_byprof=collections.defaultdict(list)
for x in records:
    if x['model'] and (x['formalization_trace'] or {}).get('origin')!='PASS4B_TEXT_FORMALIZER':_byprof[x['profile_id']].append(json.dumps(x['model']['applicability'],sort_keys=True))
for x in records:
    if (x['formalization_trace'] or {}).get('origin')=='PASS4B_TEXT_FORMALIZER':
        apps=set(_byprof.get(x['profile_id'],[]))
        if len(apps)==1:
            a=json.loads(next(iter(apps)))
            if a and a.get('op')=='MEMBER' and a.get('field')=='scope.stage' and len(a['values'])==1:
                x['model']['applicability']=a;x['formalization_trace']['applicability_basis']='J-3: inherited single stage %s used by all %d other models of this profile'%(a['values'][0],len(_byprof[x['profile_id']]));continue
        x['formalization_trace']['applicability_basis']='J-3: no single profile stage to inherit; no stage restriction (text names none)'
C=collections.Counter
counts={'total_records':len(records),'activities':len(RAW),'source_bundles':sum(1 for x in records if x['raw']['record_type']=='source_bundle'),
 'rule_architect_exclusion_true':sum(1 for x in records if x['raw'].get('rule_architect_exclusion') is True),
 'excluded_overlap_bundle_and_exclusion':sum(1 for x in records if x['ledger']=='PROVENANCE_SOURCE_BUNDLE_AND_ARCHITECT_EXCLUDED'),
 'provenance_only_total':sum(1 for x in records if not x['active']),'active_records':sum(1 for x in records if x['active']),
 'text_tied_to_activity_retain':sum(1 for x in records if x['text_tied_retained']),'text_tied_retain_active':sum(1 for x in records if x['text_tied_retained'] and x['active']),
 'hora_time_of_day_reinterpreted':sum(1 for x in records if x['hora_term_semantics']=='CLASSICAL_TIME_OF_DAY_NOT_PLANETARY_HORA'),
 'hora_d2_varga':sorted(x['id'] for x in records if x['hora_term_semantics']=='D2_VARGA_DIVISION_NOT_PLANETARY_HORA'),
 'hora_ambiguous':sorted(x['id'] for x in records if x['hora_term_semantics']=='AMBIGUOUS_NOT_IMPLEMENTED'),
 'do_not_implement':sorted(x['id'] for x in records if x['do_not_implement']),
 'role_counts_active':dict(C(x['role'] for x in records if x['active'])),'execution_state_counts_gating':dict(C(x['execution_state'] for x in records if x['role']=='GATING_CONDITION')),
 'support_class_counts_active':dict(C(x['support_class'].split(':')[0] for x in records if x['active']))}
# ---------------- profiles ----------------
prof=collections.defaultdict(list)
for x in records:
    if x['active']:prof[x['profile_id']].append(x['id'])
# ---------------- edges ----------------
EDGES=[];raw_edges={}
for f in ['precedence_pass4.json','precedence_pass5.json','precedence_pass6.json','precedence_pass7.json']:
    xx=json.loads(((S if f=='precedence_pass7.json' else S7)/f).read_text())
    for e in xx['edges']:raw_edges.setdefault(e['id'],[]).append((f,'edges',e))
    for e in xx.get('p6_edge_fixes',[]):raw_edges.setdefault(e['id'],[]).append((f,'p6_edge_fixes',e))
RUNTIME={'P4-EDGE-007':('CANCEL','GRIHA_PRAVESH_NEW-007-C03-P4C02','apply_newentry_navamsha_exception'),'P4-EDGE-021':('CANCEL','TRAVEL-019',None),'P4-EDGE-022':('CANCEL','TRAVEL-019',None),
 'P4-EDGE-023':('CANCEL','TRAVEL-024','apply_dikshula_remedy_cancellations'),'P4-EDGE-025':('CANCEL','TRAVEL-028',None)}
for k in ['P4-EDGE-017','P4-EDGE-018','P4-EDGE-019','P4-EDGE-020']:RUNTIME[k]=('NON_CANCELLATION_ASSERTION',None,None)
P7_GUARD={'op':'ALL','args':[MD.V187_CONDS,{'op':'MEMBER','field':'girl.is_praudha','values':[True]}]}  # PASS4C J-8 (relayed by J): praudha is a scope condition of the VIVAH-188 allowance
RUNTIME.update({'P7-EDGE-001':('RESTRICT',P7_GUARD,None),
 'P7-EDGE-003':('ENCODED_IN_APPLICABILITY',None,None),'P5-EDGE-010':('ATTRIBUTED_ALTERNATIVE_VARIANT',None,None),'P5-EDGE-011':('ATTRIBUTED_ALTERNATIVE_VARIANT',None,None),
 'P5-EDGE-009':('NO_TARGET_REMEDY',None,None),'P6-EDGE-003':('NO_TARGET_CUSTOM_DEFERENCE',None,None)})
def pkey(rid):x=REC[rid];return (x['work_key'],x['edition_family'],x['layer'])
for eid,lst in raw_edges.items():
    f,where,e=lst[-1]
    superseded=[{'file':a,'section':b} for a,b,_ in lst[:-1]]
    ids=e['winner_record_ids']+e['target_record_ids'];keys={pkey(i) for i in ids};works={k[0] for k in keys}
    if len(works)>1:cls='CROSS_SOURCE_NOT_APPLIED'
    elif len(keys)>1:cls='CROSS_EDITION_OR_LAYER_NOT_APPLIED'
    else:cls='SAME_SOURCE'
    rt=RUNTIME.get(eid);runtime=None;reason=None
    if cls!='SAME_SOURCE':reason='Endpoints span sources/layers %s; owner rule: no cross-source precedence'%sorted(keys)
    elif rt:
        mode,guard,flag=rt
        if mode in ('CANCEL','RESTRICT'):
            tg=[t for t in e['target_record_ids'] if REC[t]['execution_state'] in ('EXECUTABLE','PARTIAL')]
            if mode=='CANCEL' and REC[guard]['execution_state']!='EXECUTABLE':runtime=None;reason='guard record not executable'
            elif len(tg)!=len(e['target_record_ids']):reason='some targets not executable: '+','.join(t for t in e['target_record_ids'] if t not in tg);runtime={'mode':mode,'guard_record':guard if mode=='CANCEL' else None,'guard':guard if mode=='RESTRICT' else None,'flag':flag,'targets':tg,'partial':True}
            else:runtime={'mode':mode,'guard_record':guard if mode=='CANCEL' else None,'guard':guard if mode=='RESTRICT' else None,'flag':flag,'targets':tg,'partial':False}
        else:runtime={'mode':mode,'targets':e['target_record_ids']}
    else:
        reason='guard/winner/target not formalized: '+','.join(i for i in ids if REC[i]['execution_state']!='EXECUTABLE') if any(REC[i]['execution_state']!='EXECUTABLE' for i in ids) else 'guard prose not formalized'
        if {ACT_OF[i] for i in e['target_record_ids']}-{ACT_OF[i] for i in e['winner_record_ids']} and eid=='P6-EDGE-006':runtime={'mode':'CROSS_ACTIVITY_SCOPE_CONFIRMATION','targets':e['target_record_ids']};reason='targets lie in the apurva profile; winners scope sapurva/dvandva — no runtime effect needed'
    if eid=='P7-EDGE-001' and runtime:
        runtime['exception_record']=None;runtime['guard_source_record']='VIVAH-187';runtime['runtime_applied']=True
        runtime['semantics']='PASS4B/PASS7B (J via parent; answers.2c): VIVAH-186 (Bhrigu) is cancelled only when ALL VIVAH-187 (Jyotishprakasha) conjuncts hold: death after vagdana, within a month, shanti performed, cow given, vagdana redone. The "within a month" conjunct is NOT_STATED (no endpoint) so the guard is FALSE (186 stands) or UNKNOWN (186 -> MISSING_FACT), never TRUE. PASS4C J-8 (relayed by J): girl.is_praudha==True is an added scope conjunct because VIVAH-188 states प्रौढायां कन्यकायां (no "only"); no single-parent condition.'
        runtime['partial']=True;reason='guard conjunct मासमंतरात् NOT_STATED (no endpoint); edge applied three-state at runtime but not certifiable'
    EDGES.append({'id':eid,'raw':e,'source_file':f,'source_section':where,'superseded_versions':superseded,'source_relation':cls,'target_profiles':sorted({REC[t]['profile_id'] for t in e['target_record_ids']}),'runtime':runtime,'executable':bool(runtime) and not (runtime or {}).get('partial'),'not_executable_reason':reason,'precedence_scope':e.get('precedence_scope'),'tier':'T4'})
EDGES.append({'id':'EX-RAMAN-SHORT-TRAVEL-PANCHAKA','raw':{'winner_record_ids':['TRAVEL-014'],'target_record_ids':['TRAVEL-012'],'origin':'pass1-3 architecture exception edge (TRAVEL-014 explicitly scopes ordinary short journey with favourable tara)'},'source_file':'architecture_pass3_backup_20261112/normalized_corpus.json','source_section':'exception_edges','superseded_versions':[],'source_relation':'SAME_SOURCE','target_profiles':[REC['TRAVEL-012']['profile_id']],'runtime':{'mode':'CANCEL','guard_record':'TRAVEL-014','guard':None,'flag':'apply_short_travel_panchaka_exception','targets':['TRAVEL-012'],'partial':False},'executable':True,'not_executable_reason':None,'precedence_scope':'source_local_only','tier':'T2'})
retired=[{'id':'EX-RAMAN-NEWENTRY-NAVAMSHA','replaced_by':'P4-EDGE-007','reason':'pass4 split GRIHA_PRAVESH_NEW-007-C03 into -P4C01 (ban) and -P4C02 (Taurus-navamsha exception); flag apply_newentry_navamsha_exception now gates P4-EDGE-007'}]
# ---------------- variants ----------------
groups=[]
old=jl(BK/'pass3_variants.json')['groups']  # legacy pass1-3 register, copied byte-identical from architecture_pass3_backup_20261112/variants.json
for g in old:
    opts=[]
    for o in g['options']:
        ids=[i for i in o['active_rule_ids'] if i in REC and REC[i]['active']];gone=[i for i in o['active_rule_ids'] if i not in ids]
        opts.append({'id':o['id'],'label':o['label'],'member_record_ids':ids,'dropped_inactive_ids':gone})
    groups.append({'id':g['id'],'origin':'pass1-3 register (carried from architecture backup)','title_verbatim':g.get('conflict_or_shared_id'),'status':'UNRESOLVED','default':'ALL_UNRESOLVED','options':opts})
for f in ['conflicts_pass4.json','conflicts_pass5.json','conflicts_pass6.json','conflicts_pass7.json','conflicts_pass7d.json']:
    for c in json.loads(((S if f in ('conflicts_pass7.json','conflicts_pass7d.json') else S7)/f).read_text())['conflicts']:
        if f=='conflicts_pass7d.json' and len(c['record_ids'])==1:  # P7D-C03: two readings of ONE record (Marathi translation vs 1907 Sanskrit) -> in-source reading variant
            rid=c['record_ids'][0]
            groups.append({'id':c['id'],'origin':f,'title_verbatim':c['title'],'note_verbatim':c['note'],'status':c['status'],'default':'ALL_UNRESOLVED','kind':'READING_VARIANT','record_alternatives':rid,
              'options':[{'id':'READING_MARATHI_TRANSLATION','label':'Dharmasindhu Marathi translation: birth impurity ("सपिंडाचें सोयर")','member_record_ids':[rid],'dropped_inactive_ids':[]},
                         {'id':'READING_SANSKRIT_1907','label':'Dharmasindhu 1907 Sanskrit: "अन्यसपिंडाशौचमध्ये" (impurity unspecified)','member_record_ids':[rid],'dropped_inactive_ids':[]}]});continue
        groups.append({'id':c['id'],'origin':f,'title_verbatim':c['title'],'note_verbatim':c['note'],'status':c['status'],'default':'ALL_UNRESOLVED','options':[{'id':rid,'label':REC[rid]['raw']['citation'],'member_record_ids':[rid] if REC[rid]['active'] else [],'dropped_inactive_ids':[] if REC[rid]['active'] else [rid]} for rid in c['record_ids']]})
member_of=collections.defaultdict(set)
for g in groups:
    for o in g['options']:
        for i in o['member_record_ids']:member_of[i].add(g['id'])
for eid,(a,b) in {'P5-EDGE-010':('VIVAH-107','VIVAH-108'),'P5-EDGE-011':('VIVAH-103','VIVAH-104')}.items():
    shared=member_of[a]&member_of[b]
    if not shared:groups.append({'id':'P7A-ALT-'+eid,'origin':'architecture: in-source attributed alternative with no winner ('+eid+')','title_verbatim':raw_edges[eid][-1][2]['guard'],'status':'UNRESOLVED','default':'ALL_UNRESOLVED','options':[{'id':a,'label':REC[a]['raw']['citation'],'member_record_ids':[a],'dropped_inactive_ids':[]},{'id':b,'label':REC[b]['raw']['citation'],'member_record_ids':[b],'dropped_inactive_ids':[]}]})
# P7A-ALT-CHHATHI-BKS-WINDOW dropped in PASS4B (PASS7B answers.2b: no quote joins CHHATHI-006/-010 as alternatives; precedence NOT_STATED)
groups.append({'id':'P7A-ALT-CHHATHI-021','origin':'architecture: two alternatives stated inside CHHATHI_SHASHTHI_PUJA-021','title_verbatim':REC['CHHATHI_SHASHTHI_PUJA-021']['raw']['interpretation'],'status':'UNRESOLVED','default':'ALL_UNRESOLVED','record_alternatives':'CHHATHI_SHASHTHI_PUJA-021','options':[{'id':'FIVE_AND_SIX','label':'5th and 6th days','member_record_ids':['CHHATHI_SHASHTHI_PUJA-021'],'dropped_inactive_ids':[]},{'id':'SIX_ONLY','label':'6th day only','member_record_ids':['CHHATHI_SHASHTHI_PUJA-021'],'dropped_inactive_ids':[]}]})
for rid,core in sorted(DEFVAR.items()):
    groups.append({'id':'P4C-DEFVAR-'+rid,'origin':'PASS4C definitions registry: conflicting classical definitions of a class term used by '+rid,'title_verbatim':REC[rid]['raw']['interpretation'],'status':'UNRESOLVED','default':'ALL_UNRESOLVED','kind':'DEFINITION_VARIANT','record_alternatives':rid,
      'definition_terms':sorted({x['term'] for x in core['class_resolutions'] if x.get('variants')}),'options':[{'id':k,'label':'definition reading '+k,'member_record_ids':[rid],'dropped_inactive_ids':[]} for k in sorted(core['alternatives'])]})
groups.append({'id':'P4C-ALT-CHHATHI-022-SCOPE','origin':'PASS4C J-7 rejected (relayed by J): the extent of पूर्वरात्रे over the two CHHATHI-021 options is grammatically open; NOT_STATED; optional within-source readings, no default','title_verbatim':REC['CHHATHI_SHASHTHI_PUJA-022']['raw']['interpretation'],'status':'UNRESOLVED','default':'ALL_UNRESOLVED','kind':'CONDITIONAL_SCOPE_READING',
  'conditional_scope':{'record':'CHHATHI_SHASHTHI_PUJA-022','depends_on_group':'P7A-ALT-CHHATHI-021','applies_when':{'GOVERNS_SIX_ONLY_OPTION':['SIX_ONLY'],'GOVERNS_BOTH_OPTIONS':['FIVE_AND_SIX','SIX_ONLY']}},
  'options':[{'id':'GOVERNS_SIX_ONLY_OPTION','label':'(i) पूर्वरात्रे governs only the 6th-only option','member_record_ids':['CHHATHI_SHASHTHI_PUJA-022'],'dropped_inactive_ids':[]},{'id':'GOVERNS_BOTH_OPTIONS','label':'(ii) पूर्वरात्रे governs both options','member_record_ids':['CHHATHI_SHASHTHI_PUJA-022'],'dropped_inactive_ids':[]}]})
# edge-joint options where an in-source edge links members of a group
for g in groups:
    mem={i for o in g['options'] for i in o['member_record_ids']}
    for e in EDGES:
        if e['runtime'] and e['runtime']['mode'] in ('RESTRICT','CANCEL') and set(e['runtime']['targets'])&mem and e['source_relation']=='SAME_SOURCE':
            g['options'].append({'id':'EDGE:'+e['id'],'label':'all members of this group in the edge source, with in-source edge '+e['id']+' applied','member_record_ids':sorted(mem),'dropped_inactive_ids':[],'edge_joint':True})
member_of=collections.defaultdict(set)
for g in groups:
    for o in g['options']:
        for i in o['member_record_ids']:member_of[i].add(g['id'])
for x in records:x['variant_group_ids']=sorted(member_of.get(x['id'],[]))
# ---------------- profiles & certificates ----------------
profiles=[]
def cert_under(ids,edge_bl,k):
    rsk=[role_state(i,k) for i in ids];g=[st for ro,st in rsk if ro=='GATING_CONDITION']
    if not g and any(ro.startswith('NOT_DECIDING') for ro,_ in rsk):
        return 'NO_DECIDING_EVIDENCE_ADJACENT_VERSE_TAGS_OFF' if all(ro=='NOT_DECIDING:ADJACENT_VERSE_TAG_SWITCHED_OFF' for ro,_ in rsk if ro.startswith('NOT_DECIDING')) else 'NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED'
    if not g:return 'NO_GATING_CONDITION' if any(ro.startswith('NON_GATING') for ro,_ in rsk) else 'NO_RESOLVING_EVIDENCE'
    if all(st=='EXECUTABLE' for st in g) and not edge_bl:return 'COMPLETE'
    return 'PARTIAL' if any(st=='EXECUTABLE' for st in g) else 'UNRESOLVED'
for pid,ids in sorted(prof.items()):
    act=pid.split('::')[0];rs=[REC[i] for i in ids];gating=[x for x in rs if x['role']=='GATING_CONDITION']
    ex=[x['id'] for x in gating if x['execution_state']=='EXECUTABLE'];bl=[x for x in gating if x['execution_state']!='EXECUTABLE']
    edge_bl=[e['id'] for e in EDGES if pid in e['target_profiles'] and e['source_relation']=='SAME_SOURCE' and not e['executable'] and not (e['runtime'] and e['runtime']['mode'] in ('CROSS_ACTIVITY_SCOPE_CONFIRMATION',))]
    edge_ok=[e['id'] for e in EDGES if pid in e['target_profiles'] and e['executable']]
    groups_here=sorted({g for x in gating for g in x['variant_group_ids']})
    if not gating and any(x['role'].startswith('NOT_DECIDING') for x in rs):cert='NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED'
    elif not gating:cert='NO_GATING_CONDITION' if any(x['role'].startswith('NON_GATING') for x in rs) else 'NO_RESOLVING_EVIDENCE'
    elif not bl and not edge_bl:cert='COMPLETE'
    elif ex:cert='PARTIAL'
    else:cert='UNRESOLVED'
    cbs={k:cert_under(ids,edge_bl,k) for k in SWITCH_KEYS};assert cbs[SW.DEFAULT_KEY]==cert,(pid,cbs[SW.DEFAULT_KEY],cert)
    stages=sorted({s for x in gating if x['model'] for s in (lambda a:[v for n in ([a] if a else []) for v in (n.get('values',[]) if n.get('field')=='scope.stage' else [vv for c in n.get('args',[]) if c.get('field')=='scope.stage' for vv in c['values']])])(x['model']['applicability'])})
    w=rs[0]
    profiles.append({'id':pid,'activity_id':act,'work_key':w['work_key'],'edition_family':w['edition_family'],'layer':w['layer'],'source_classes':sorted({x['raw']['source_class'] for x in rs}),'record_ids':ids,
      'gating_record_ids':[x['id'] for x in gating],'executable_record_ids':ex,'non_gating_record_ids':[x['id'] for x in rs if x['role'].startswith('NON_GATING')],'non_resolving_record_ids':[x['id'] for x in rs if x['role'] in ('NON_RESOLVING_EVIDENCE','SUBTYPE_UNBOUND_EVIDENCE','MODERN_FACTOR_OUT_OF_SCOPE')],'not_deciding_record_ids':[x['id'] for x in rs if x['role'].startswith('NOT_DECIDING')],
      'certificate':cert,'blockers':[{'record_id':x['id'],'execution_state':x['execution_state'],'code':x['blocker_code'],'detail':x['blocker_detail'],'citation':x['raw']['citation'],'factor':x['factor_normalized']} for x in bl]+[{'edge_id':e,'code':'IN_SOURCE_EDGE_NOT_EXECUTABLE','detail':next(z['not_executable_reason'] for z in EDGES if z['id']==e)} for e in edge_bl],
      'certificate_by_switch':cbs,'switch_key_order':SW.SWITCH_FLAGS,'gating_record_ids_by_switch':{k:[i for i in ids if role_state(i,k)[0]=='GATING_CONDITION'] for k in SWITCH_KEYS} if any(REC[i]['by_switch'] for i in ids) else None,
      'executable_edges':edge_ok,'variant_group_ids':groups_here,'stages':stages,
      'stated_factors':sorted({x['factor_normalized'] for x in gating}),'certificate_basis':'COMPLETE iff >=1 gating condition, every gating condition of this source/edition/layer executable, and every same-source edge targeting it executable; unstated factors are NOT_STATED_IN_TEXTS and do not block (owner decision relayed by J, 2026-11-12).'})
PROF={p['id']:p for p in profiles}
for x in records:x['profile_certificate']=PROF[x['profile_id']]['certificate'] if x['active'] else None
# ---------------- factor coverage ----------------
FACTORS=sorted(set(json.loads((S/'activity_factor_matrix.json').read_text())['factors'])|{x['factor_normalized'] for x in records})
coverage={}
for act in RAW:
    rs=[x for x in records if x['activity_id']==act];row={}
    for f in FACTORS:
        fr=[x for x in rs if x['factor_normalized']==f]
        act_g=[x for x in fr if x['active'] and x['role']=='GATING_CONDITION']
        if f in MODERN:
            ret=[x for x in fr if x['text_tied_retained'] and x['active']]
            status='TEXT_TIED_RETAINED' if ret else 'modern_factor_out_of_scope'
        else:status='STATED' if act_g else 'NOT_STATED_IN_TEXTS'
        row[f]={'status':status,'gating_record_ids':[x['id'] for x in act_g],'executable':[x['id'] for x in act_g if x['execution_state']=='EXECUTABLE'],'non_resolving_or_nongating_ids':[x['id'] for x in fr if x['active'] and x['role']!='GATING_CONDITION'],'provenance_only_ids':[x['id'] for x in fr if not x['active']]}
    coverage[act]=row
# ---------------- activity table ----------------
PRIOR=['sagai_vagdana','simantonnayana','chhathi_shashthi_puja','griha_pravesh_new','griha_pravesh_after_travel','griha_pravesh_old','vivah','travel']
acts=[]
for act in PRIOR+[a for a in RAW if a not in PRIOR]:
    rs=[x for x in records if x['activity_id']==act];ps=[p for p in profiles if p['activity_id']==act]
    g=[x for x in rs if x['role']=='GATING_CONDITION']
    acts.append({'id':act,'priority':act in PRIOR,'records_total':len(rs),'provenance_only':sum(not x['active'] for x in rs),'active':sum(x['active'] for x in rs),'gating':len(g),
      'models_complete':sum(x['execution_state']=='EXECUTABLE' for x in g),'models_partial':sum(x['execution_state']=='PARTIAL' for x in g),'models_unresolved':sum(x['execution_state'] in ('NON_EXECUTABLE','NOT_FORMALIZED') for x in g),
      'non_gating':sum(x['role'].startswith('NON_GATING') for x in rs),'non_resolving':sum(x['role'] in ('NON_RESOLVING_EVIDENCE','SUBTYPE_UNBOUND_EVIDENCE') for x in rs),
      'profiles':len(ps),'profiles_complete':[p['id'] for p in ps if p['certificate']=='COMPLETE'],'profiles_partial':sum(p['certificate']=='PARTIAL' for p in ps),'profiles_unresolved':sum(p['certificate']=='UNRESOLVED' for p in ps),'profiles_no_gating':sum(p['certificate'] in ('NO_GATING_CONDITION','NO_RESOLVING_EVIDENCE') for p in ps),'profiles_pair_support_unresolved_only':sum(p['certificate']=='NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED' for p in ps),'not_deciding_gating_latent':sum(x['role'].startswith('NOT_DECIDING') for x in rs)})
dump('normalized_corpus.json',{'kind':'normalized_corpus','version':V,'source':'frozen_pass7/rules.json','reported_revision':'UNREPORTED','revision_independently_verified':False,'counts':counts,'records':records,'retired_edges':retired})
dump('profiles.json',{'kind':'profiles','version':V,'profiles':profiles,'policy':'One profile = activity x normalized source work x edition family x root/commentary layer. No union across profiles; no cross-source precedence.','work_key_aliases':ALIASES})
OVERLAPS=[{'id':n['id'],'title_verbatim':n['title'],'record_ids':n['record_ids'],'kind':'SAME_SOURCE_OVERLAP_NO_PRECEDENCE','counted_via':'TRAVEL-019','non_gating_record':'GRIHA_PRAVESH_AFTER_TRAVEL-002','same_profile':len({REC[i]['profile_id'] for i in n['record_ids']})==1,'basis':'J-19: the two records state the same MC 11.80-81 exception; the overlap is represented once (TRAVEL-019 gates and guards P4-EDGE-021/022); no precedence is asserted between them'} for n in json.loads((S/'conflicts_pass7d.json').read_text())['notes'] if n['id']=='P7D-N02']
dump('precedence.json',{'kind':'precedence','version':V,'edges':EDGES,'retired':retired,'overlaps':OVERLAPS,'policy':'Edges apply only when winner and target share source work, edition family and layer (owner decision relayed by J). Raw edge objects are copied verbatim from frozen precedence_pass4-7.json; p6_edge_fixes supersede pass6 P6-EDGE-003/006.'})
for g in groups:
    srcs={(REC[i]['work_key'],REC[i]['edition_family'],REC[i]['layer']) for o in g['options'] for i in o['member_record_ids']}
    g['scope']='DEFINITION_VARIANT' if g.get('kind')=='DEFINITION_VARIANT' else ('IN_SOURCE' if (g['id'].startswith(('P7A-ALT','P4C-ALT')) or len(srcs)==1) else 'CROSS_SOURCE')
    g['sources']=sorted('::'.join(x) for x in srcs)
dump('variants.json',{'kind':'variants','version':V,'groups':groups,'default_policy':'ALL_UNRESOLVED. IN_SOURCE groups (all members from one source/edition/layer, or architecture P7A-ALT groups for alternatives a single record or source states) are expanded inside the profile; differing outcomes give profile VARIANT. CROSS_SOURCE groups are never resolved inside a profile: each source keeps its own reading and disagreement surfaces as activity-level VARIANT (no cross-source precedence). Selecting an option (caller choice, never automatic) disables the member records of the other options of that group for that evaluation.'})
# ---------------- PASS4C definitions registry ----------------
uses=collections.defaultdict(list);ns_terms=collections.defaultdict(list)
for x in records:
    for d in ((x['formalization_trace'] or {}).get('definitions') or []):
        if d['status']=='RESOLVED':
            for i in d['definition_ids']:uses[i].append({'record_id':x['id'],'scope':d['scope'],'token':d['token'],'execution_state':x['execution_state'],'role':x['role']})
        else:ns_terms[d['term']].append({'record_id':x['id'],'reason':d['reason'],'role':x['role']})
wit={w:DEFS.witness_info(w) for w in DEFS.ALL_W}
dd=[]
for d in DEFS.D:
    w=wit[d['witness']];F_=DEFS.FIELD[d['kind']]
    def ptrue(y):  # values the definition can make TRUE with every switch on (member-level comparison)
        if y['predicate']:return 'PRED:'+DEFS.sig(y,F_)
        v=set(y['members'] or [])|{m for t in (y.get('gloss_tokens') or []) for m in t['members']}|(set(y['split']['dual_signs']) if y.get('split') else set())
        return json.dumps(sorted(v,key=str))
    same_term=[y for y in DEFS.D if y['term']==d['term'] and y['kind']==d['kind'] and y['status']=='USABLE' and y['id']!=d['id']]
    def openset(y):  # values a definition may still contain: everything if it has an undecoded token / span-less member, else its gloss-only members
        if y.get('undecoded_tokens') or y.get('not_stated_members'):return None
        return {m for t in (y.get('gloss_only_members') or []) for m in t['members']}
    def clash(a_,b_):
        pa,pb=ptrue(a_),ptrue(b_)
        if pa.startswith('PRED:') or pb.startswith('PRED:'):return pa!=pb
        A_,B_=set(json.loads(pa)),set(json.loads(pb));oa,ob=openset(a_),openset(b_)
        return bool((ob is not None and A_-B_-ob) or (oa is not None and B_-A_-oa))
    conf=sorted(y['id'] for y in same_term if clash(d,y)) if d['status']=='USABLE' else []
    ddiff=sorted(y['id'] for y in same_term if not clash(d,y) and DEFS.sig(y,F_)!=DEFS.sig(d,F_)) if d['status']=='USABLE' else []
    rw=wit[d['reading_witness']] if d.get('reading_witness') else None
    def srcblock(w,wid):return {'witness_id':wid,'work':w['work'],'same_text_works':w['same_text_works'],'author_group':w['author_group'],'tradition':w['tradition'],'citation':w['citation'],'file':(w.get('tree') or 'frozen_pass7')+'/sources/'+w['file'],
                'line_start':w.get('line_start'),'line_end':w.get('line_end'),'pdf_page':w.get('pdf_page'),'quote_span':w['quote_span'],'quote_sha256':w['quote_sha256'],'file_sha256':w['file_sha256'],'classical':True}
    dd.append({'id':d['id'],'term':d['term'],'kind':d['kind'],'field':F_,'members':d['members'],'predicate':d['predicate'] or (DEFS.frag(d,F_) if d['members'] is not None else None),'not_stated_members':d['not_stated_members'],
      'names_in_quote':d['names_in_quote'],'member_decoding':d['member_decoding'],'status':d['status'],'judgment_calls':d['judgment_calls'],'note':d['note'],'layer':d.get('layer','root'),
      'tokens':d.get('tokens'),'decoding_kinds':sorted({t['decoding_kind'] for t in (d.get('tokens') or [])}),'decoding_complete':d.get('decoding_complete',True),'decoding_basis':d.get('decoding_basis'),'split':d.get('split'),
      'switches':sorted(SW.switch_flags_in(DEFS.frag(d,F_)) if d['members'] is not None or d['predicate'] else set()),
      'source':srcblock(w,d['witness']),'reading_witness':srcblock(rw,d['reading_witness']) if rw else None,
      'scope_rule':'same_text for records of source.same_text_works; same_tradition for other works of the same author_group or commentary-layer definitions used by root records; cross_source otherwise (cross_source behind include_cross_source_definitions; J-17 fully decoded definitions first)',
      'conflicts_with':conf,'decoding_differs_from':ddiff,'unlocks':uses.get(d['id'],[])})
TABLES={t:dict(DEC.read_table(t),pass7d_quote_check=DEC.verify_table(t)) for t in DEC.TABLES}
TABLE_ROWS=[dict(r,root_word_present={t:DEC.row_word_present(t,r['row']) for t in DEC.COLS}) for r in sorted(DEC.rows().values(),key=lambda r:r['row'])]
dump('definitions.json',{'kind':'definitions_registry','version':V,'pass':'PASS7D','policy':'Class terms resolve only from a definition stated in a classical text present in frozen_pass7/sources: same text (its own definitional chapter or verse) first; then same tradition (same author / commentary of the same printed work); otherwise cross_source (all usable classical definitions; tagged cross_source with citations and traditions). Conflicting definitions are kept as selectable variants (record alternatives in variant groups P4C-DEFVAR-*, default ALL_UNRESOLVED). A same-text definition that exists but is illegible blocks fallback (term NOT_STATED). Modern/documentary sources, Hindi bhashatika glosses and translator notes never supply members. No textual definition -> NOT_STATED. Every quote_span is re-read from the frozen file and re-hashed by validate.py.',
  'token_map':DEFS.TOKENS,'excluded_tokens':{'bhadra':'ambiguous in the corpus between the tithi class and Vishti karana / Bhadrapada; not resolved','maitra':'alias of mridu in MC 2.7 but also the name of Anuradha; not used as a class token','puṇya / punya nakshatra or day':'no classical definition located in the frozen sources','male/female nakshatra (pum-nakshatra)':'no classical definition located in the frozen sources','Abhijit (as a 28th nakshatra)':'span not defined in any frozen classical witness; NOT_STATED member of MC kshipra','fulla':'not a class name in any frozen definition','odd/even (tithi, year, day)':'not class terms; arithmetic predicates not introduced in PASS4C'},
  'sign_length_basis':dict(DEFS.SIGN_LENGTH_BASIS,sign_length=DEFS.SIGN_LENGTH,dual_sign_half=DEFS.DUAL_SIGN_HALF,pins={w:{'quote_span':wit[w]['quote_span'],'quote_sha256':wit[w]['quote_sha256'],'file_sha256':wit[w]['file_sha256']} for w in DEFS.SIGN_LENGTH_BASIS['witnesses']},decided_by='J-18 (relayed by J, 7D-FINAL-1.0.1)'),
  'sign_category_table':dict(DEFS.sign_category_table(),decided_by='7D-FINAL-1.0.2 item A (relayed by J, 18:50 IST)',pins={w:{'file':wit[w]['file'] if 'file' in wit[w] else None,'line_start':wit[w]['line_start'],'quote_span':wit[w]['quote_span'],'quote_sha256':wit[w]['quote_sha256'],'file_sha256':wit[w]['file_sha256']} for w in ['W-VM-1.17','W-VM-1.17-p7d','W-VM-1.17-comm','W-VM-1.17-comm-p7d','W-JN-signclass','W-PD-chara-lagna','W-PD-others','W-PD-chara-rashi-a','W-PD-chara-rashi-b','W-PD-dual-ref','W-PD-dual-verse','W-PD-shripati-amsha']},
     wired_records={k:v for k,v in sorted(SIGNWIRE.items())},not_wired={'GRIHA_PRAVESH_NEW-007-C01':'Raman (modern_compilation): modern records do not resolve class terms; caller lagna.category kept (J-29)','GRIHA_PRAVESH_NEW-007-C02':'as -007-C01 (J-29)','GRIHA_PRAVESH_NEW-007-C03-P4C01':'as -007-C01 (J-29)','GRIHA_PRAVESH_NEW-003-P3C05':'MC 13.3-4 "Avoid movable lagna": NON_RESOLVING_EVIDENCE (no model executes); it would resolve same_tradition to DEF-SIGN-CHARA_SIGN-PD'}),
  'tithi_input':DEFS.tithi_input(),
  'witnesses':wit,'deity_tables':TABLES,'deity_table_rows':TABLE_ROWS,'decoding_kind_counts':DEC.summary(),'switches':{'include_synonym_gloss_decodings':'J-12: synonym_gloss tokens decide only when ON (default ON)','include_cross_source_readings':'J-14: NS 6.33-34 label alignment (chara/mridu/ugra) decides only when ON (default ON)','include_cross_source_definitions':'class terms resolved from another work (cross_source) decide only when ON (default ON)'},'definitions':dd,'terms_not_stated_in_records':{k:v for k,v in sorted(ns_terms.items())}})
dump('coverage.json',{'kind':'coverage','version':V,'factors':FACTORS,'modern_factors':sorted(MODERN),'activities':coverage,'activity_table':acts})
print(json.dumps(counts,indent=1));print('profiles',C(p['certificate'] for p in profiles));print('edges',len(EDGES),C((e['source_relation'],e['executable']) for e in EDGES));print('groups',len(groups))
for a in acts[:8]:print(a['id'],a['gating'],a['models_complete'],a['models_partial'],a['models_unresolved'],len(a['profiles_complete']),a['profiles_partial'],a['profiles_unresolved'],a['profiles_no_gating'])
print([p['id'] for p in profiles if p['certificate']=='COMPLETE'])
