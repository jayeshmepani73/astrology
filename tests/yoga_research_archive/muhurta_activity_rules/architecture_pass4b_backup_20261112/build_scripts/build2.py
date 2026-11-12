import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import *
import hashlib,models as MD
P=ROOT;V='4.0.0'
def jl(n):return json.loads((P/n).read_text())
def dump(n,x):(P/n).write_text(json.dumps(x,ensure_ascii=False,indent=1)+'\n')
N=jl('normalized_corpus.json');REC={x['id']:x for x in N['records']};PROF={p['id']:p for p in jl('profiles.json')['profiles']};EDGES=jl('precedence.json')['edges'];GROUPS=jl('variants.json')['groups'];COV=jl('coverage.json')
SIGNS=['Aries','Taurus','Gemini','Cancer','Leo','Virgo','Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces']
old=json.loads((ROOT.parent/'architecture_pass3_backup_20261112/input_fields.json').read_text())['fields']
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
    if d['type']=='string_set':spec['note']='Caller-declared set of named segments containing the candidate instant; boundaries NOT_STATED_IN_TEXTS. Empty array = no named segment.'
    for k,v in (('vara',None),):pass
    out[f]=spec
for f,spec in out.items():
    if 'enum' in spec and f in fields and fields[f]['type'] in ('string','string_set'):
        miss=set(fields[f]['observed_values'])-set(spec['enum']);assert not miss,(f,miss)
dump('input_fields.json',{'kind':'input_fields','version':V,'fields':out,'unknown_fields_policy':'Unregistered keys are ignored and never executable. A registered key absent or null makes dependent predicates UNKNOWN (three-state).','exact_arithmetic':'Integers must be JSON integers within +/-9007199254740991; exact quantities as {"numerator":"..","denominator":".."} strings; floats rejected.'})
FLAGS={'apply_in_source_edges':True,'apply_newentry_navamsha_exception':True,'apply_short_travel_panchaka_exception':True,'apply_dikshula_remedy_cancellations':True,'enable_profile_local_permissions':True,'include_modern_and_documentary_profiles':False}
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
spec_acts=[]
for act in PRIOR+[a for a in RAW if a not in PRIOR]:
    ps=[p for p in PROF.values() if p['activity_id']==act];req=set();plist=[]
    for p in sorted(ps,key=lambda p:({'COMPLETE':0,'PARTIAL':1,'UNRESOLVED':2}.get(p['certificate'],3),p['id'])):
        checks=[]
        for rid in p['gating_record_ids']:
            x=REC[rid];mdl=x['model']
            if not mdl:checks.append({'priority':None,'record_id':rid,'executable':False,'state':x['execution_state'],'blocker_code':x['blocker_code'],'blocker_detail':x['blocker_detail'],'citation':x['raw']['citation'],'url':x['raw']['url'],'factor':x['factor_normalized']});continue
            fs=fields_of(mdl['predicate'],set());fields_of(mdl['applicability'],fs)
            if x['execution_state']=='EXECUTABLE':req|=fs
            checks.append({'priority':PRI[mdl['effect']],'record_id':rid,'executable':x['execution_state']=='EXECUTABLE','state':x['execution_state'],'effect':mdl['effect'],'grade':mdl.get('grade'),'applicability':mdl['applicability'],'predicate':mdl['predicate'],'alternatives':mdl.get('alternatives'),'endpoints':mdl['endpoints'],'limitations':mdl['limitations'],'inputs':sorted(fs),'citation':x['raw']['citation'],'url':x['raw']['url'],'quote_kind':x['raw']['quote_kind'],'source_status_claim':x['raw']['status'],'interpretation_verbatim':x['raw']['interpretation'],'factor':x['factor_normalized'],'variant_group_ids':x['variant_group_ids'],'blocker_code':x['blocker_code'],'blocker_detail':x['blocker_detail']})
        checks.sort(key=lambda c:(c['priority'] is None,c['priority'] or 99,c['record_id']))
        stated=set(p['stated_factors']);row=COV['activities'][act]
        plist.append({'profile_id':p['id'],'certificate':p['certificate'],'source_classes':p['source_classes'],'modern_or_documentary':any(REC[r]['raw']['text_type'] in ('modern_compilation','modern_custom_note','regional_press_custom_documentation','regional_encyclopedic_custom_documentation') for r in p['record_ids']),
          'stages':p['stages'],'ordered_checks':checks,'in_source_edges':[e['id'] for e in EDGES if p['id'] in e['target_profiles']],'variant_group_ids':p['variant_group_ids'],
          'factors_stated_in_profile':sorted(stated),'factors_not_stated_in_profile':sorted(f for f in COV['factors'] if f not in stated and f not in MODERN),'modern_factors':{f:row[f]['status'] for f in sorted(MODERN)},
          'non_gating_record_ids':p['non_gating_record_ids'],'non_resolving_record_ids':p['non_resolving_record_ids'],'blockers':p['blockers']})
    spec_acts.append({'activity_id':act,'priority':act in PRIOR,'griha_pravesh_subtype':SUBTYPE.get(act),'required_inputs_executable':sorted(req),'always_required':['scope.stage'],
      'factor_status':{f:v['status'] for f,v in COV['activities'][act].items()},'profiles':plist,
      'complete_profile_ids':[p['profile_id'] for p in plist if p['certificate']=='COMPLETE']})
dump('evaluation_spec.json',{'kind':'evaluation_spec','version':V,'verdicts':['ALLOWED','FORBIDDEN','QUALIFIED','VARIANT','NOT_STATED','CANCELLED','UNKNOWN','INVALID_INPUT'],
 'check_priorities':{'1':'INPUT VALIDATION (INVALID_INPUT)','2':'PROFILE/STAGE APPLICABILITY','3':'VARIANT EXPANSION','4':'CANCEL_GUARD evaluation (in-source edges)','5':'FORBID','6':'REQUIRE','7':'QUALIFIED','8':'ALLOW/RECOMMEND','9':'FALLBACK NOT_STATED'},
 'aggregation_order':['INVALID_INPUT','NOT_STATED.NO_APPLICABLE_RULE','FORBIDDEN','UNKNOWN','QUALIFIED','ALLOWED','CANCELLED','NOT_STATED.ALL_SILENT'],
 'uncertified_profile_rule':'FORBIDDEN from an executable prohibition is sound and is returned; every other outcome of an uncertified profile is UNKNOWN.PROFILE_NOT_CERTIFIED.',
 'portability':'Predicates are a closed whitelist (MEMBER, CONTAINS, EQ_FIELDS, GE, GT, ALL, ANY, NOT); integers only, rationals as numerator/denominator strings; no eval. Python reference: validate.py; Dart port: same AST walk with int/BigInt and a rational class.',
 'activities':spec_acts})
print('spec ok',len(spec_acts),len(out),'fields')
