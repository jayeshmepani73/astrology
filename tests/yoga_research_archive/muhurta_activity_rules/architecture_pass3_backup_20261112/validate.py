"""Pass-three local artifact/fixture validator, not a production astrology engine.
Inputs only frozen_pass3 plus versioned declarative artifacts. Formula strings never eval.
Run with the exact interpreter documented in ENVIRONMENT.md. Writes reports/examples only.
"""
from pathlib import Path
from fractions import Fraction
from importlib.metadata import version
import sys,json,re,hashlib,collections,copy
import jsonschema
P=Path(__file__).resolve().parent;S=P/'frozen_pass3';V='3.0.0'
def load(n):return json.loads((P/n).read_text())
C=load('normalized_corpus.json');R={r['id']:r for r in C['active_rules']};B={r['id']:r for r in C['source_bundles']};A={a['id']:a for a in C['activities']};W={w['id']:w for w in load('window_profiles.json')['profiles']};CFG=load('config.json');GROUPS=load('variants.json')['groups'];SCHEMA=load('schema.json')
SAFE=9007199254740991
WEEKDAYS=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']
FIELDS=load('input_fields.json')['fields'];PROFILES={p['id']:p for p in load('profiles.json')['profiles']}
def rational(v):
    if type(v) is int:return Fraction(v)
    if isinstance(v,dict) and set(v)=={'numerator','denominator'}:
        if not re.fullmatch(r'-?(0|[1-9][0-9]*)',v['numerator']) or not re.fullmatch(r'[1-9][0-9]*',v['denominator']):raise ValueError('Invalid exact rational')
        return Fraction(int(v['numerator']),int(v['denominator']))
    raise ValueError('Exact integer/rational required')
def pack(q):
    q=Fraction(q);return {'numerator':str(q.numerator),'denominator':str(q.denominator)}
def strict_equal(x,y):
    if type(x) is bool or type(y) is bool:return type(x) is type(y) and x==y
    if isinstance(x,dict) or isinstance(y,dict):
        try:return rational(x)==rational(y)
        except (ValueError,KeyError,TypeError):return False
    return type(x) is type(y) and x==y

def exact_transport(x,path=''):
    errors=[]
    if type(x) is float:errors.append(path+': floats forbidden, even integral floats')
    elif type(x) is int and abs(x)>SAFE:errors.append(path+': integer outside Dart/web-safe transport; use rational strings')
    elif isinstance(x,list):
        for i,v in enumerate(x):errors+=exact_transport(v,path+'/'+str(i))
    elif isinstance(x,dict):
        if set(x)=={'numerator','denominator'}:
            try:rational(x)
            except (ValueError,KeyError,TypeError):errors.append(path+': invalid rational')
        else:
            for k,v in x.items():errors+=exact_transport(v,path+'/'+k)
    return errors

def validate_facts(facts):
    errors=exact_transport(facts)
    if not isinstance(facts,dict):return ['facts must be object']
    for key,value in facts.items():
        if value is None:continue
        spec=FIELDS.get(key)
        if spec is None:continue # Retained observations are never executable unless registered.
        typ=spec['type']
        if typ=='integer' and type(value) is not int:errors.append(key+': integer required');continue
        if typ=='boolean' and type(value) is not bool:errors.append(key+': boolean required');continue
        if typ=='string' and type(value) is not str:errors.append(key+': string required');continue
        if typ=='exact':
            try:
                q=rational(value)
                if 'minimum' in spec and q<spec['minimum']:errors.append(key+': below '+str(spec['minimum']))
            except (ValueError,KeyError,TypeError):errors.append(key+': exact quantity required')
            continue
        if 'minimum' in spec and value<spec['minimum']:errors.append(key+': below '+str(spec['minimum']))
        if 'maximum' in spec and value>spec['maximum']:errors.append(key+': above '+str(spec['maximum']))
        if 'enum' in spec and value not in spec['enum']:errors.append(key+': unrecognized category')
        if typ=='string' and not value:errors.append(key+': empty known string')
    return errors

EDITION_REGISTRY=load('edition_registry.json')['witnesses']
EDITION_BY_RULE={rid:w['id'] for w in EDITION_REGISTRY for rid in w['record_ids']}
def source_identity(raw,rid):
    return {'edition':raw.get('edition','UNSPECIFIED'),'source_witness_id':raw.get('source_witness_id','UNSPECIFIED'),'text_type':raw.get('text_type','UNSPECIFIED'),'verification_claim':str(raw.get('verification_scope',raw.get('verification_method',raw.get('verification','source status only')))),'edition_registry_id':EDITION_BY_RULE.get(rid)}

def provenance(ids):
    out=[]
    for rid in dict.fromkeys(ids):
        r=R.get(rid) or B.get(rid)
        if r:
            out.append({'rule_id':rid,'citation':r['raw']['citation'],'url':r['raw']['url'],'source_pointer':'frozen_pass3/rules.json#'+r['source_pointer'],'source_class':r['source_class'],'supplied_status':r['source_status_claim'],'independently_primary_verified':False,'tier':'T2',**source_identity(r['raw'],rid)})
    for wid in dict.fromkeys(ids):
        if wid in W:
            w=W[wid]['raw'];i=int(wid.split('-')[1])-1
            out.append({'rule_id':wid,'citation':w['citation'],'url':w['url'],'source_pointer':'frozen_pass3/window_algorithms.json#/records/'+str(i),'source_class':w['source_class'],'supplied_status':w['verification'],'independently_primary_verified':False,'tier':'T2',**source_identity(w,wid)})
    return out

def result(entity,path,status,scope='SOURCE_CLAUSE_ONLY',source_ids=(),message='',known=False,active=False,unknowns=None,values=None,children=None,applied=None,pending=None):
    valid=True if status in ['PASS','ALLOW','SATISFIED','RECOMMENDED','COMPUTED'] else False if status in ['FORBID','INVALID_INPUT'] else None
    source_ids=list(source_ids)
    if entity in W and entity not in source_ids:source_ids.append(entity)
    root={'id':entity+'.'+path,'status':status,'message':message,'sources':provenance(source_ids),'diagnostics':unknowns or []}
    chain=[root]
    for child in children or []:chain+=child['reason']
    return {'status':status,'valid':valid,'computed_value':{'entity_id':entity,'terminal_path':path,'assessment_scope':scope,'known_forbid':known,'active_forbid':active,'unknowns':unknowns or [],'values':values or {},'local_results':children or [],'applied_edge_ids':applied or [],'pending_edge_ids':pending or [],'universal_activity_verdict':'UNKNOWN'},'reason':chain}

def predicate(node,facts,node_path='root'):
    if node['op']=='MEMBER':
        f=node['field']
        if f not in facts:return None,[node_path+': NOT_PROVIDED '+f]
        if facts[f] is None:return None,[node_path+': UNKNOWN '+f]
        return any(strict_equal(facts[f],x) for x in node['values']),[]
    if node['op']=='GT':
        f=node['field']
        if f not in facts or facts[f] is None:return None,[node_path+': unknown '+f]
        return rational(facts[f])>rational(node['threshold']),[]
    if node['op']=='EQ_FIELDS':
        fs=[node['left'],node['right']];missing=[node_path+': unknown '+f for f in fs if f not in facts or facts[f] is None]
        return (None,missing) if missing else (strict_equal(facts[fs[0]],facts[fs[1]]),[])
    children=[predicate(c,facts,node_path+'.'+str(i)) for i,c in enumerate(node['args'])]
    states=[v for v,d in children];diags=[d for v,ds in children for d in ds]
    if node['op']=='ANY':answer=True if any(v is True for v in states) else None if any(v is None for v in states) else False
    else:answer=False if any(v is False for v in states) else None if any(v is None for v in states) else True
    return answer,diags

def selected(rid,cfg):
    if rid in cfg['disabled_rule_ids']:return False
    for g in GROUPS:
        chosen=cfg['tradition_selection'].get(g['id'],'ALL_UNRESOLVED')
        members={r for o in g['options'] for r in o['active_rule_ids']}
        if chosen!='ALL_UNRESOLVED' and rid in members:
            option=next(o for o in g['options'] if o['id']==chosen)
            if rid not in option['active_rule_ids']:return False
    return True

def validate_config(cfg):
    if not isinstance(cfg,dict):return ['Config must be object']
    errors=[]
    try:jsonschema.Draft202012Validator({'$defs':SCHEMA['$defs'],'$ref':'#/$defs/config'}).validate(cfg)
    except jsonschema.ValidationError as ex:errors.append('Config schema: '+ex.message)
    choices=cfg.get('tradition_selection',{})
    if not isinstance(choices,dict):choices={}
    for k,v in choices.items():
        gs=[g for g in GROUPS if g['id']==k]
        if not gs or v not in ['ALL_UNRESOLVED']+[o['id'] for o in gs[0]['options']]:errors.append('Unknown tradition option '+k+':'+v)
    for rid in cfg.get('disabled_rule_ids',[]):
        if rid not in R:errors.append('Unknown or bundle disabled ID '+rid)
    return errors

def eval_rule(rid,facts,mode='WITH_CANCELLATIONS',cfg=None):
    cfg=CFG if cfg is None else cfg
    errors=validate_facts(facts)+validate_config(cfg)
    if mode not in ['WITH_CANCELLATIONS','WITHOUT_CANCELLATIONS']:errors.append('Unknown mode')
    if rid not in R and rid not in B:errors.append('Unknown rule ID')
    if errors:return result(rid,'T01_INVALID_INPUT','INVALID_INPUT',unknowns=errors)
    if rid in B:return result(rid,'T02_BUNDLE_EXCLUDED','NOT_SELECTED',source_ids=[rid],message='Provenance bundle excluded from active predicates/counts.')
    r=R[rid]
    cited_ids=[rid]+r.get('supporting_rule_ids',[])
    if not selected(rid,cfg):return result(rid,'T03_RULE_DISABLED','NOT_SELECTED',source_ids=cited_ids,message='Explicit optional/source selection; not a religious rejection.')
    if r['applicability']:
        applies,scope_diags=predicate(r['applicability'],facts)
        if applies is None:return result(rid,'T04_SCOPE_UNKNOWN','UNKNOWN',source_ids=cited_ids,unknowns=scope_diags)
        if applies is False:return result(rid,'T05_OUTSIDE_SCOPE','NOT_APPLICABLE',source_ids=cited_ids)
    if r['predicate'] is None:return result(rid,'T06_UNFORMALIZED','UNKNOWN',source_ids=cited_ids,unknowns=r['limitations'])
    truth,diags=predicate(r['predicate'],facts)
    if truth is None:return result(rid,'T07_PREDICATE_UNKNOWN','UNKNOWN',source_ids=cited_ids,unknowns=diags+r['limitations'])
    effect=r['effect'];known=truth is True and effect=='FORBID'
    if truth is True:
        path,status={'FORBID':('T08_FORBID_MATCH','FORBID'),'ALLOW':('T09_ALLOW_MATCH','ALLOW'),'REQUIRE':('T10_REQUIRE_MATCH','SATISFIED'),'RECOMMEND':('T11_RECOMMEND_MATCH','RECOMMENDED'),'ORDINARY':('T12_ORDINARY_MATCH','ORDINARY'),'DISFAVOUR':('T13_DISFAVOUR_MATCH','DISFAVOURED'),'EXEMPTION_DECLARATION':('T14_EXEMPTION_DECLARED','EXEMPTION_DECLARED')}[effect]
        if effect=='ALLOW' and not cfg['optional_flags']['enable_profile_local_permissions']:path,status='T03_RULE_DISABLED','NOT_SELECTED'
    elif effect=='FORBID':path,status='T15_FORBID_MISS','PASS'
    else:path,status='T16_POSITIVE_MISS','UNKNOWN'
    base=result(rid,path,status,source_ids=cited_ids,known=known,active=known,unknowns=diags,values={'predicate_truth':truth,'source_effect':effect,'parent_id':r['parent_id'],'mode':mode,'source_limitations':r['limitations']})
    relevant=[e for e in C['exception_edges'] if e['target_rule_id']==rid]
    applied=[];pending=[];edge_children=[]
    for edge in relevant:
        enabled=cfg['optional_flags'][edge['optional_flag']]
        trigger,ed=predicate(edge['trigger'],facts)
        if mode=='WITHOUT_CANCELLATIONS' or not enabled:
            edge_children.append(result(edge['id'],'T03_RULE_DISABLED','NOT_SELECTED',source_ids=[edge['source_rule_id']],message='Exception explicitly disabled by mode/Boolean flag; base source condition retained.',unknowns=ed))
        elif trigger is True and known:
            applied.append(edge['id']);edge_children.append(result(edge['id'],'T19_EXACT_TARGET_CANCELLED','CANCELLED',source_ids=[edge['source_rule_id']],message=edge['scope']))
        elif trigger is None and known:
            pending.append(edge['id']);edge_children.append(result(edge['id'],'T18_EXCEPTION_PENDING','UNKNOWN',source_ids=[edge['source_rule_id']],unknowns=ed))
    if applied:return result(rid,'T19_EXACT_TARGET_CANCELLED','CANCELLED',source_ids=cited_ids,known=known,active=False,children=[base]+edge_children,applied=applied)
    if pending:return result(rid,'T18_EXCEPTION_PENDING','UNKNOWN',source_ids=cited_ids,known=known,active=known,children=[base]+edge_children,pending=pending)
    if r['formalization']=='PARTIAL':return result(rid,'T17_PARTIAL_RECORD','UNKNOWN',source_ids=cited_ids,known=known,active=known,unknowns=r['limitations']+diags,children=[base]+edge_children)
    base['reason']+=sum([x['reason'] for x in edge_children],[])
    return base

def eval_profile(pid,facts,mode='WITH_CANCELLATIONS',cfg=None):
    if pid not in PROFILES:return result(pid,'T01_INVALID_INPUT','INVALID_INPUT',scope='SOURCE_PROFILE_LOCAL',unknowns=['Unknown profile'])
    profile=PROFILES[pid];children=[eval_rule(r,facts,mode,cfg) for r in profile['rule_ids']]
    # Profiles here are deliberately complete single-clause assessments, not arbitrary handpicked full-activity subsets.
    child=children[0];s=child['status']
    path='T21_PROFILE_LOCAL_FORBID' if s=='FORBID' else 'T22_PROFILE_LOCAL_ALLOW' if s=='ALLOW' else 'T23_PROFILE_LOCAL_UNKNOWN' if s=='UNKNOWN' else child['computed_value']['terminal_path']
    return result(pid,path,s if s not in ['INVALID_INPUT'] else 'INVALID_INPUT',scope='SOURCE_PROFILE_LOCAL',source_ids=profile['rule_ids'],known=child['computed_value']['known_forbid'],active=child['computed_value']['active_forbid'],children=children,applied=child['computed_value']['applied_edge_ids'],pending=child['computed_value']['pending_edge_ids'],message=profile['verdict_scope'])

def eval_activity(aid,facts,mode='WITH_CANCELLATIONS',cfg=None):
    cfg=CFG if cfg is None else cfg;errors=validate_facts(facts)+validate_config(cfg)
    if aid not in A:errors.append('Unknown activity')
    if errors:return result(aid,'T01_INVALID_INPUT','INVALID_INPUT',scope='FULL_ACTIVITY',unknowns=errors)
    children=[eval_rule(r,facts,mode,cfg) for r in A[aid]['active_ids']]
    gaps=[f+': full factor scope/completeness unresolved' for f in load('coverage.json')['factors']]
    known=any(x['computed_value']['known_forbid'] for x in children);active=any(x['computed_value']['active_forbid'] for x in children)
    conflict_ids=[g['id'] for g in GROUPS if any(rid in A[aid]['active_ids'] for option in g['options'] for rid in option['active_rule_ids'])]
    return result(aid,'T20_ACTIVITY_INCOMPLETE','UNKNOWN',scope='FULL_ACTIVITY',known=known,active=active,unknowns=gaps,values={'unresolved_variant_group_ids':conflict_ids,'selected_variant_options':{k:v for k,v in cfg['tradition_selection'].items() if k in conflict_ids}},children=children,applied=[e for x in children for e in x['computed_value']['applied_edge_ids']],pending=[e for x in children for e in x['computed_value']['pending_edge_ids']],message='No full activity has source-bounded completeness across 46 factors; local signals retained.')

def compare_modes(entity,facts,level='rule',cfg=None):
    fn=eval_rule if level=='rule' else eval_activity if level=='activity' else eval_profile
    without=fn(entity,facts,'WITHOUT_CANCELLATIONS',cfg);with_=fn(entity,facts,'WITH_CANCELLATIONS',cfg)
    # Compare domain effects, not extra explanatory mode text.
    def effects(x):return (x['status'],x['computed_value']['active_forbid'],tuple(x['computed_value']['applied_edge_ids']),tuple((z['computed_value']['entity_id'],z['status'],z['computed_value']['active_forbid']) for z in x['computed_value']['local_results'] if z['computed_value']['assessment_scope']=='SOURCE_CLAUSE_ONLY'))
    same=effects(without)==effects(with_)
    return result(entity,'T30_MODES_IDENTICAL' if same else 'T31_MODES_DIFFERENT','UNCHANGED' if same else 'DIFFERENT',scope='MODE_COMPARISON',children=[without,with_],message='Real domain difference only for exact sourced exception edges; no ranking of modes.')

def compare_candidates(left,right):
    # Comparison deliberately cannot rank different traditions or convert a local pass into activity permission.
    return result('CANDIDATES','T29_CANDIDATES_UNRANKED','UNKNOWN',scope='CANDIDATE_COMPARISON',children=[left,right],values={'preferred_candidate':None,'same_status':left['status']==right['status']},message='Both cited candidates retained; no sourced precedence or completeness permits ranking.')

def eval_window(wid,facts,cfg=None):
    cfg=CFG if cfg is None else cfg;errors=validate_facts(facts)+validate_config(cfg)
    if wid not in W:errors.append('Unknown window')
    if errors:return result(wid,'T01_INVALID_INPUT','INVALID_INPUT',scope='WINDOW_DEFINITION',unknowns=errors)
    n=int(wid.split('-')[1]);w=W[wid]['raw'];unknown=W[wid]['unresolved'];intervals=[];values={'source_endpoint_policy':'UNKNOWN','source_verification_claim':w['verification'],'independently_primary_verified':False}
    if wid=='WINDOW-018':return result(wid,'T26_WINDOW_UNRESOLVED','UNKNOWN',scope='WINDOW_DEFINITION',unknowns=['EXPLICIT_NOT_EXECUTABLE_GATE: no offset import, anchor/rollover or missing-digit completion permitted']+unknown,values=values,message='WINDOW-018 cannot execute even if readiness metadata, tags or optional flags elsewhere claim executable.')
    if w['verification']=='modern_secondary' and not cfg['optional_flags']['enable_modern_secondary_windows']:return result(wid,'T03_RULE_DISABLED','NOT_SELECTED',scope='WINDOW_DEFINITION')
    def missing(keys):return [k for k in keys if k not in facts or facts[k] is None]
    needed=[]
    if n in [1,2,3,4,5,6,7,9]:needed=['time.sunrise','time.sunset','time.unit']
    if n in [1,2,3,4,5,6,9]:needed+=['vara']
    if n in [4,5,6,9]:needed+=['time.next_sunrise']
    if n==8:needed=['star.start','star.end','nakshatra.name','time.unit']
    if n in [10]:needed=['vara','nakshatra.name']
    if n in [12,13]:needed=['moon.transit_sign']
    if n==14:needed=['tithi.ordinal','vara','nakshatra.name']
    if n==17:needed=['panchaka.tithi_index','panchaka.weekday_index','panchaka.star_index','panchaka.lagna_index']
    absent=missing(needed)
    if absent:return result(wid,'T07_PREDICATE_UNKNOWN','UNKNOWN',scope='WINDOW_DEFINITION',unknowns=absent)
    if n in [11,15,16]:return result(wid,'T26_WINDOW_UNRESOLVED','UNKNOWN',scope='WINDOW_DEFINITION',unknowns=unknown,message='Source code/table exists; semantics do not support a complete executable window.')
    if n in [1,2,3,4,5,6,7,9]:
        rise=rational(facts['time.sunrise']);sett=rational(facts['time.sunset']);D=sett-rise
        if D<=0:return result(wid,'T01_INVALID_INPUT','INVALID_INPUT',scope='WINDOW_DEFINITION',unknowns=['sunset must follow sunrise'])
    if n in [4,5,6,9]:
        nxt=rational(facts['time.next_sunrise']);N=nxt-sett
        if N<=0:return result(wid,'T01_INVALID_INPUT','INVALID_INPUT',scope='WINDOW_DEFINITION',unknowns=['next sunrise must follow sunset'])
    if n in [1,2,3,4,5,6,9]:day=WEEKDAYS.index(facts['vara'])
    def interval(start,end,label,basis='SOURCE_FORMULA'):
        intervals.append({'start':pack(start),'end':pack(end),'label':label,'unit':facts['time.unit'],'endpoint_policy':'T3_HALF_OPEN' if cfg['optional_flags']['use_engineering_half_open_endpoints'] else 'UNKNOWN','basis':basis})
    if n in [1,2,3]:
        i=w['segments'][day];interval(rise+(i-1)*D/8,rise+i*D/8,w['name'])
    elif n==4:
        for i in range(8):interval(rise+i*D/8,rise+(i+1)*D/8,'day:'+w['day'][day][i]);interval(sett+i*N/8,sett+(i+1)*N/8,'night:'+w['night'][day][i])
    elif n==5:
        for namespace,anchor,length in [('vaar_vela',rise,D),('kaal_vela',rise,D),('kaal_ratri',sett,N)]:
            for i in w[namespace][day]:interval(anchor+(i-1)*length/8,anchor+i*length/8,namespace,'EDITORIAL_OBSERVED_ARRAY')
    elif n==6:
        lord=['Sun','Moon','Mars','Mercury','Jupiter','Venus','Saturn'][day];start=w['cycle'].index(lord)
        for i in range(24):
            anchor,length,j=(rise,D,i) if i<12 else (sett,N,i-12)
            interval(anchor+j*length/12,anchor+(j+1)*length/12,w['cycle'][(start+i)%7],'SOURCE_TABLE_DERIVATION_NOT_PRIMARY_VERIFIED')
    elif n==7:interval(rise+7*D/15,rise+8*D/15,'Abhijit_muhurta_not_star')
    elif n==8:
        start=rational(facts['star.start']);end=rational(facts['star.end']);L=end-start
        if L<=0:return result(wid,'T01_INVALID_INPUT','INVALID_INPUT',scope='WINDOW_DEFINITION',unknowns=['Star duration must be positive'])
        star=facts['nakshatra.name']
        if star not in w['offset_coefficients']:return result(wid,'T26_WINDOW_UNRESOLVED','UNKNOWN',scope='WINDOW_DEFINITION',unknowns=['No exact source star key; aliases not inferred'])
        offset=w['offset_coefficients'][star];a=start+offset*L/w['normalization'];b=a+w['duration_coefficient']*L/w['normalization'];interval(a,b,'MC_Piyushadhara_varjyam')
    elif n==9:
        if not cfg['optional_flags']['enable_inferred_durmuhurta_indices']:return result(wid,'T26_WINDOW_UNRESOLVED','UNKNOWN',scope='WINDOW_DEFINITION',unknowns=['Inferred indices explicitly disabled; Thursday remains ambiguous even when enabled.'])
        short=w['weekday_bad_names'];weekday=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'][day]
        if weekday not in w['inferred_unambiguous_indices']:return result(wid,'T26_WINDOW_UNRESOLVED','UNKNOWN',scope='WINDOW_DEFINITION',unknowns=['Thursday Toya/Narada naming unresolved'])
        for part,indices in w['inferred_unambiguous_indices'][weekday].items():
            anchor,length=(rise,D) if part=='day' else (sett,N)
            for i in indices:interval(anchor+(i-1)*length/15,anchor+i*length/15,part+':'+str(i),'SUPPLIED_INFERRED_INDICES_EXPLICIT_OPT_IN')
    elif n==10:
        weekday=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'][WEEKDAYS.index(facts['vara'])]
        values.update({'weekday_direction':w['weekday_directions'][weekday],'star_direction':w['star_directions'].get(facts['nakshatra.name']),'join':'OR explicitly in pass-three children, not inferred from old parent'})
    elif n==12:values['absolute_moon_direction']=w['sign_directions'][facts['moon.transit_sign']]
    elif n==13:values['bhadra_loka']=next(k for k,signs in w['loka'].items() if facts['moon.transit_sign'] in signs)
    elif n==14:
        short=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'][WEEKDAYS.index(facts['vara'])]
        common=facts['tithi.ordinal'] in w['require_all']['tithi_in'] and short in w['require_all']['weekday_in']
        values['combination']='TRIPUSHKARA' if common and facts['nakshatra.name'] in w['tripushkara_stars'] else 'DWIPUSHKARA' if common and facts['nakshatra.name'] in w['dwipushkara_stars'] else 'NONE'
        values['not_an_auspiciousness_verdict']=True
    elif n==17:
        total=sum(facts[k] for k in needed);remainder=total%9;values.update({'sum':total,'remainder':remainder,'name':w['remainder_names'].get(str(remainder)),'tithi_index_semantics':'UNKNOWN; supplied index only'})
        return result(wid,'T32_ARITHMETIC_ONLY','COMPUTED',scope='WINDOW_DEFINITION',values=values,unknowns=unknown)
    if intervals:
        values['intervals']=intervals
        if 'time.instant' in facts and facts['time.instant'] is not None:
            instant=rational(facts['time.instant']);endpoint=any(instant in [rational(x['start']),rational(x['end'])] for x in intervals)
            values['at_any_endpoint']=endpoint
            if endpoint and not cfg['optional_flags']['use_engineering_half_open_endpoints']:return result(wid,'T27_WINDOW_ENDPOINT_UNKNOWN','UNKNOWN',scope='WINDOW_DEFINITION',values=values,unknowns=['Source endpoint inclusivity UNKNOWN; bounds retained.'])
            values['active_labels']=[x['label'] for x in intervals if rational(x['start'])<=instant<rational(x['end'])] if cfg['optional_flags']['use_engineering_half_open_endpoints'] else [x['label'] for x in intervals if rational(x['start'])<instant<rational(x['end'])]
            return result(wid,'T28_WINDOW_ACTIVE','COMPUTED',scope='WINDOW_DEFINITION',values=values,unknowns=unknown)
        return result(wid,'T24_WINDOW_BOUNDS','COMPUTED',scope='WINDOW_DEFINITION',values=values,unknowns=unknown)
    return result(wid,'T25_WINDOW_MAPPING','COMPUTED',scope='WINDOW_DEFINITION',values=values,unknowns=unknown)

# The rest is the validation harness, not an application entry point.
def main():
    checks=[]
    def check(name,passed,detail=''):checks.append({'name':name,'passed':bool(passed),'detail':str(detail)})
    jsonschema.Draft202012Validator.check_schema(SCHEMA);check('schema_meta',True)
    for f in sorted(P.glob('*.json')):
        if f.name in ['schema.json','validation_report.json','example_output.json','observed_source_changes.json']:continue
        data=json.loads(f.read_text());errors=list(jsonschema.Draft202012Validator(SCHEMA).iter_errors(data))
        check('schema:'+f.name,not errors,'; '.join(e.message[:180] for e in errors[:3]));check('exact_transport:'+f.name,True if f.name=='fixtures.json' else not exact_transport(data),'Fixture inputs intentionally include malformed transport to test rejection.' if f.name=='fixtures.json' else '')
    original=json.loads((S/'rules.json').read_text());rr={r['id']:r for r in C['active_rules']+C['source_bundles']}
    rebuilt={a['id']:{'title':a['title'],'scope':a['scope_raw'],'rules':[rr[r]['raw'] for r in a['original_record_order']]} for a in C['activities']}
    check('exact_roundtrip',rebuilt==original)
    check('unique_source_ids',len(rr)==1173 and len(C['active_rules'])+len(C['source_bundles'])==1173)
    check('bundle_active_disjoint',not(set(R)&set(B)) and len(R)==1050 and len(B)==123)
    parent_children=[child for parent in B.values() for child in parent['raw']['split_children']]
    check('exact_child_lists',len(parent_children)==437 and len(set(parent_children))==437 and set(parent_children)=={r['id'] for r in R.values() if r['parent_id']})
    check('parent_child_reverse_links',all(R[c]['parent_id']==pid for pid,b in B.items() for c in b['raw']['split_children']))
    check('source_pointer_reversibility',all(original[r['activity_id']]['rules'][int(r['source_pointer'].split('/')[-1])]==r['raw'] for r in rr.values()))
    check('parent_context_exact',all(r['parent_context']==B[r['parent_id']]['raw'] for r in R.values() if r['parent_id']))
    check('no_active_bundle_predicates',all(r['raw']['record_type']!='source_bundle' for r in R.values()))
    check('active_type_counts',sum(r['raw']['record_type'] in ['atomic_condition','atomic_condition_evidence'] for r in R.values())==957 and len(R)==957+93)
    check('formalization_partition',len(R)==sum(C['counts'][k] for k in ['complete_clause_models','partial_models','fully_unresolved_active']))
    check('original_baseline_ids_retained',set(json.loads((S/'revisions/pass1_snapshot/rules.json').read_text())[a]['rules'][i]['id'] for a in json.loads((S/'revisions/pass1_snapshot/rules.json').read_text()) for i in range(len(json.loads((S/'revisions/pass1_snapshot/rules.json').read_text())[a]['rules'])))<=set(rr))
    check('source_class_counts',dict(collections.Counter(r['raw']['source_class'] for r in rr.values()))==C['source_class_counts_all'])
    check('no_independent_primary_claim',all(not r['independently_primary_verified'] for r in rr.values()))
    scan_paths=[path for r in rr.values() for path in r['raw'].get('scan_evidence',[])]+[r['raw']['scan_image'] for r in rr.values() if isinstance(r['raw'].get('scan_image'),str)]
    check('supplied_scan_links_exist',all((S/path).is_file() for path in scan_paths),str(len(scan_paths))+' record-to-image links; no visual re-verification claim')
    cv=load('coverage.json');cells=cv['cells'];check('coverage_cartesian',len(cells)==59*47 and len({(x['activity_id'],x['factor']) for x in cells})==59*47)
    check('coverage_exact_active_links',all(set(x['active_rule_ids'])=={r['id'] for r in R.values() if r['activity_id']==x['activity_id'] and r['raw']['factor']==x['factor']} for x in cells))
    check('no_bundle_active_cell_links',all(not(set(x['active_rule_ids'])&set(B)) for x in cells))
    check('chhathi_and_contracts_counts',cv['chhathi_source_record_count']==17 and cv['contracts_source_record_count']==len(original['contracts']['rules']))
    check('all_18_window_raw_payloads_retained',[w['raw'] for w in W.values()]==json.loads((S/'window_algorithms.json').read_text())['records'])
    check('window018_always_gated',eval_window('WINDOW-018',{'star.start':0,'star.end':60,'nakshatra.name':'Ashvini','time.unit':'minute'})['status']=='UNKNOWN')
    saved_readiness=W['WINDOW-018']['model_readiness'];W['WINDOW-018']['model_readiness']='BOUNDS_EXACT_ENDPOINTS_UNKNOWN'
    check('window018_gated_despite_mislabel',eval_window('WINDOW-018',{'star.start':0,'star.end':60,'nakshatra.name':'Ashvini','time.unit':'minute'})['computed_value']['values'].get('intervals') is None)
    W['WINDOW-018']['model_readiness']=saved_readiness
    saved_execution=W['WINDOW-018']['raw']['execution_status'];W['WINDOW-018']['raw']['execution_status']='executable'
    check('window018_gated_despite_raw_status',eval_window('WINDOW-018',{})['status']=='UNKNOWN')
    W['WINDOW-018']['raw']['execution_status']=saved_execution
    registry_ids=[rid for w in EDITION_REGISTRY for rid in w['record_ids']]
    check('edition_registry_exact_partition',len(registry_ids)==len(set(registry_ids))==1173 and set(registry_ids)==set(rr))
    check('edition_registry_matches_raw',all(all(rr[rid]['raw'].get(k)==w[k] for k in ['source_work','edition','url','text_type','source_class']) for w in EDITION_REGISTRY for rid in w['record_ids']))
    ganapati=[r for r in rr.values() if r['raw'].get('source_work')=='Muhurta Ganapati']
    check('ganapati_editions_separate',all((r['raw']['source_witness_id']=='ganapati_1885_scan' and '1885' in r['raw']['edition'] and 'archive.org' in r['raw']['url']) or (r['raw']['source_witness_id']=='ganapati_1910_typed_claimed' and '1910' in r['raw']['edition'] and 'vedicpupil.in' in r['raw']['url']) for r in ganapati) and not ({EDITION_BY_RULE[r['id']] for r in ganapati if r['raw']['source_witness_id']=='ganapati_1885_scan'} & {EDITION_BY_RULE[r['id']] for r in ganapati if r['raw']['source_witness_id']=='ganapati_1910_typed_claimed'}))
    check('kamika_text_type_preserved',all(r['raw']['text_type']=='shaiva_agama' for r in rr.values() if r['raw']['source_work'].startswith('Kamika')))
    raw_validator=jsonschema.Draft202012Validator({'$defs':SCHEMA['$defs'],'$ref':'#/$defs/raw'})
    kamika=copy.deepcopy(next(r['raw'] for r in rr.values() if r['raw']['source_work'].startswith('Kamika')));kamika['text_type']='dharmasastra_smriti'
    check('schema_rejects_kamika_retyping',bool(list(raw_validator.iter_errors(kamika))))
    typed=copy.deepcopy(next(r['raw'] for r in ganapati if r['raw']['source_witness_id']=='ganapati_1910_typed_claimed'));typed['source_witness_id']='ganapati_1885_scan'
    check('schema_rejects_cross_edition_laundering',bool(list(raw_validator.iter_errors(typed))))

    check('all_bundles_evaluation_excluded',all(eval_rule(rid,{})['status']=='NOT_SELECTED' for rid in B))
    check('supporting_definition_ids_valid',all(all(sid in R for sid in r.get('supporting_rule_ids',[])) for r in R.values()))
    old_raw=json.loads((P.parent/'architecture_pass2_backup_20261107_0908/frozen_pass2/rules.json').read_text());old_by_id={r['id']:r for a in old_raw.values()for r in a['rules']}
    check('pass3_delta_462_ids_retained',set(old_by_id)<=set(rr) and len(set(rr)-set(old_by_id))==711)
    check('pass3_changed_records_actual',sum(old_by_id[rid]!=rr[rid]['raw'] for rid in old_by_id)==192)
    change_events=json.loads((S/'changes.json').read_text())['pass3']['record_changes']
    check('pass3_change_event_count',len(change_events)==903)
    event_ids=[e['id'] for e in change_events];actual_changed={rid for rid in old_by_id if old_by_id[rid]!=rr[rid]['raw']}| (set(rr)-set(old_by_id))
    check('pass3_exact_event_id_coverage',len(event_ids)==len(set(event_ids)) and set(event_ids)==actual_changed)
    check('pass3_field_change_payloads_match',all(all(delta['after']==rr[e['id']]['raw'].get(field) and delta['before']==old_by_id.get(e['id'],{}).get(field) for field,delta in e['field_changes'].items()) for e in change_events))
    bl=load('PRIORITY_BLOCKERS.json');inv=bl['activities'];blocker_ids={b['id'] for b in bl['blockers']}
    check('priority_blockers_exact_47_factors',len(inv)==8 and all(len(a['factors'])==47 and {x['factor'] for x in a['factors']}==set(cv['factors']) and all(x['blocker_id'] in blocker_ids for x in a['factors']) for a in inv))
    check('priority_blockers_each_active_record',set(rid for b in bl['blockers'] if b['level']=='RECORD_COMPLETION' for rid in b['record_ids'])=={rid for rid,r in R.items() if r['activity_id'] in cv['priority_activities']})
    check('blocker_crosslinks_citations',len(blocker_ids)==len(bl['blockers']) and all(rid in R for b in bl['blockers'] for rid in b['record_ids']) and all(cit['citation']==R[cit['rule_id']]['raw']['citation'] for b in bl['blockers']for cit in b['citations']))
    check('no_full_activity_certificate_invented',all(not a['full_activity_complete'] and a['completeness_certificate'] is None for a in inv))
    check('blocker_counts_exact',len(bl['blockers'])==610 and sum(x['classification']=='RESEARCH_EVIDENCE_MISSING' for x in bl['blockers'])==599 and sum(x['classification']=='IMPLEMENTATION_MISSING' for x in bl['blockers'])==11)

    check('edge_targets_active',all(e['source_rule_id'] in R and e['target_rule_id'] in R for e in C['exception_edges']))
    check('optional_flags_boolean',all(type(x) is bool for x in CFG['optional_flags'].values()))
    check('edge_flags_exist',all(e['optional_flag'] in CFG['optional_flags'] for e in C['exception_edges']))
    check('variant_refs_not_bundles',all(r in R for g in GROUPS for o in g['options'] for r in o['active_rule_ids']))
    profile_rules=[rid for profile in PROFILES.values() for rid in profile['rule_ids']]
    check('profile_complete_clause_exact_links',len(profile_rules)==len(set(profile_rules))==112 and set(profile_rules)=={r['id'] for r in R.values() if r['formalization']=='COMPLETE_CLAUSE'} and all(R[rid]['activity_id']==profile['activity_id'] and not profile['full_activity_complete'] for profile in PROFILES.values() for rid in profile['rule_ids']))
    check('all_factors_in_coverage',len(cv['factors'])==47 and {cell['factor'] for cell in cells}==set(cv['factors']))
    manifest=json.loads((S/'FROZEN_MANIFEST.json').read_text());check('frozen_hashes',all(hashlib.sha256((S/x['path']).read_bytes()).hexdigest()==x['sha256'] for x in manifest['files']))
    check('manifest_self_hash',hashlib.sha256((S/'FROZEN_MANIFEST.json').read_bytes()).hexdigest()==load('manifest.json')['frozen_manifest_sha256'])
    fixture_results=[];outputs=[]
    for t in load('fixtures.json')['tests']:
        cfg=copy.deepcopy(CFG)
        for k,v in t.get('flag_overrides',{}).items():cfg['optional_flags'][k]=v
        for k,v in t.get('selection_overrides',{}).items():cfg['tradition_selection'][k]=v
        cfg['disabled_rule_ids']=t.get('disabled_rule_ids',[])
        level=t['level'];facts=t.get('facts',{});mode=t.get('mode','WITH_CANCELLATIONS')
        if level=='config_rule':out=eval_rule(t['target'],facts,mode,t['raw_config'])
        elif level=='rule':out=eval_rule(t['target'],facts,mode,cfg)
        elif level=='profile':out=eval_profile(t['target'],facts,mode,cfg)
        elif level=='activity':out=eval_activity(t['target'],facts,mode,cfg)
        elif level=='window':out=eval_window(t['target'],facts,cfg)
        elif level=='modes':out=compare_modes(t['target'],facts,t.get('comparison_level','rule'),cfg)
        elif level=='candidates':out=compare_candidates(eval_rule('CHHATHI_SHASHTHI_PUJA-005',facts,cfg=cfg),eval_rule('CHHATHI_SHASHTHI_PUJA-001',facts,cfg=cfg))
        elif level=='predicate':
            truth,diags=predicate(t['predicate'],facts);out=result(t['id'],'T07_PREDICATE_UNKNOWN' if truth is None else 'T10_REQUIRE_MATCH' if truth else 'T15_FORBID_MISS','UNKNOWN' if truth is None else 'SATISFIED' if truth else 'PASS',unknowns=diags,values={'truth':truth})
        elif level=='malformed_predicate':
            errs=list(jsonschema.Draft202012Validator({'$defs':SCHEMA['$defs'],'$ref':'#/$defs/predicate'}).iter_errors(t['predicate']));out=result(t['id'],'T01_INVALID_INPUT' if errs else 'T10_REQUIRE_MATCH','INVALID_INPUT' if errs else 'SATISFIED')
        else:raise ValueError(level)
        checks_this=[out['status']==t['expected_status']]
        for path,expected in t.get('expected_values',{}).items():
            value=out
            for part in path.split('/'):
                value=value[int(part)] if isinstance(value,list) else value.get(part)
            checks_this.append(value==expected)
        if t.get('require_diagnostics'):checks_this.append(bool(out['computed_value']['unknowns']))
        errs=list(jsonschema.Draft202012Validator({'$defs':SCHEMA['$defs'],'$ref':'#/$defs/result'}).iter_errors(out));checks_this.append(not errs)
        checks_this.append(not exact_transport(out))
        fixture_results.append({'id':t['id'],'expected_status':t['expected_status'],'actual_status':out['status'],'passed':all(checks_this),'schema_errors':[e.message[:180] for e in errs[:2]]});outputs.append(out)
    check('fixtures',all(x['passed'] for x in fixture_results),str(sum(x['passed'] for x in fixture_results))+'/'+str(len(fixture_results)))
    # Terminal paths themselves are unique in table and root (status,reason-id) pairs cannot collide across distinct entity/path.
    dt=load('decision_table.json')['paths'];check('terminal_table_unique',len({x['id'] for x in dt})==len(dt) and len({(x['status'],x['id']) for x in dt})==len(dt))
    def all_results(out):
        yield out
        for child in out['computed_value']['local_results']:yield from all_results(child)
    check('terminal_root_identity_all_outputs',all(x['reason'][0]['id']==x['computed_value']['entity_id']+'.'+x['computed_value']['terminal_path'] and x['reason'][0]['status']==x['status'] for out in outputs for x in all_results(out)))
    check('terminal_paths_in_table',all(x['computed_value']['terminal_path'] in {d['id'] for d in dt} for out in outputs for x in all_results(out)))
    terminal_statuses={d['id']:d['status'] for d in dt}
    check('terminal_status_matches_path',all(x['status']==terminal_statuses[x['computed_value']['terminal_path']] for out in outputs for x in all_results(out)))
    positive_statuses={'ALLOW','SATISFIED','RECOMMENDED','COMPUTED','PASS'}
    negative_statuses={'FORBID','INVALID_INPUT'}
    check('valid_status_contract',all(x['valid'] is (True if x['status'] in positive_statuses else False if x['status'] in negative_statuses else None) for out in outputs for x in all_results(out)))
    covered_paths={x['computed_value']['terminal_path'] for out in outputs for x in all_results(out)}
    check('terminal_path_fixture_coverage',covered_paths==set(terminal_statuses),'Covered '+str(len(covered_paths))+'/'+str(len(terminal_statuses))+' terminal paths; uncovered='+str(sorted(set(terminal_statuses)-covered_paths)))
    check('all_59_full_activity_unknown',all(eval_activity(a,{},'WITH_CANCELLATIONS')['status']=='UNKNOWN' for a in A))
    check('model_witness_fixture_coverage',set(t['target'] for t in load('fixtures.json')['tests'] if t['id'].startswith('model_witness_'))=={rid for rid,r in R.items() if r['predicate'] is not None})
    check('full_and_local_classifier_counts',C['counts']['full_activity_classifiers']==0 and C['counts']['universal_full_activity_classifiers']==0 and C['counts']['local_allow_clause_models']==sum(r['effect']=='ALLOW' and r['formalization']=='COMPLETE_CLAUSE' for r in R.values()) and C['counts']['local_forbid_clause_models']==sum(r['effect']=='FORBID' and r['formalization']=='COMPLETE_CLAUSE' for r in R.values()))
    # Frozen-file comparison is diagnostic only: concurrent pass three is not consumed or overwritten.
    live=P.parent;changed=[];missing=[];frozen_paths={x['path'] for x in manifest['files']}
    for x in manifest['files']:
        f=live/x['path']
        if not f.exists():missing.append(x['path'])
        elif hashlib.sha256(f.read_bytes()).hexdigest()!=x['sha256']:changed.append(x['path'])
    added=[str(f.relative_to(live)) for f in live.rglob('*') if f.is_file() and not any(v.startswith('architecture') for v in f.relative_to(live).parts) and str(f.relative_to(live)) not in frozen_paths]
    drift={'kind':'source_drift','version':V,'frozen_at_ist':manifest['frozen_at_ist'],'reported_revision':'bd0354c','revision_independently_verified':False,'changed_live_paths':changed,'missing_live_paths':missing,'added_live_paths':sorted(added),'policy':'All model/fixture evaluation uses frozen_pass3 only. Live differences never imported.'}
    (P/'observed_source_changes.json').write_text(json.dumps(drift,ensure_ascii=False,indent=2)+'\n')
    example={'kind':'example_output','version':V,'examples':{'newentry_modes':compare_modes('GRIHA_PRAVESH_NEW-007-C03',{'lagna.category':'movable','navamsha.sign':'Taurus'}),'travel_modes':compare_modes('TRAVEL-012',{'panchaka.namespace':'Raman_arithmetic_mod9','panchaka.remainder':6,'travel.kind':'ordinary_short_journey','tara_bala.favourable':True}),'chhathi_day7_permission':eval_rule('CHHATHI_SHASHTHI_PUJA-005',{'scope.stage':'neonatal_shashthi','birth.relative_day':7,'custom.selected_relative_day':7}),'travel_full_activity':eval_activity('travel',{'travel.direction':'east','vara':'Monday','nakshatra.name':'Jyeshtha'})}}
    jsonschema.Draft202012Validator(SCHEMA).validate(example);(P/'example_output.json').write_text(json.dumps(example,ensure_ascii=False,indent=2)+'\n')
    audit=load('criteria_audit.json');check('exact_criteria_ids', [x['id'] for x in audit['criteria']]==list(range(1,16)))
    old_audit=json.loads((P.parent/'architecture_pass1_backup_20261107/criteria_audit.json').read_text())
    check('criteria_verbatim_matches_supplied_parent_list',[x['criterion_verbatim'] for x in audit['criteria']]==[x['criterion_verbatim'] for x in old_audit['criteria']])
    check('exact_criteria_in_spec',all(x['criterion_verbatim'] in (P/'SPEC.md').read_text() for x in audit['criteria']))
    counts={**C['counts'],'fixtures':len(fixture_results),'fixtures_passed':sum(x['passed'] for x in fixture_results),'consistency_checks':len(checks),'profile_local_classifiers':len(PROFILES),'window_models_with_execution':sum(w['model_readiness']!='UNRESOLVED' for w in W.values()),'live_changed_files':len(changed),'live_added_files':len(added),'live_missing_files':len(missing)}
    report={'kind':'validation_report','version':V,'interpreter':sys.executable,'python_version':sys.version.split()[0],'jsonschema_version':version('jsonschema'),'counts':counts,'all_consistency_checks_passed':all(x['passed'] for x in checks),'checks':checks,'fixture_results':fixture_results,'criteria_all_ideals_satisfied':audit['all_criteria_satisfied'],'criteria_remaining_gaps':audit['partial_criterion_ids'],'source_snapshot_drift':drift,'limitations':['Zero independent primary verification this run; supplied source assertions retained.','1050 active records:957 tagged atomic conditions/evidence plus93 other evidence. Tags do not prove semantic completeness.','No complete 47-factor full-activity ALLOW/FORBID; local source permissions/prohibitions explicitly scoped.','Windows are definitions, not executable activity approval merely by code existence.','Exact source endpoints unknown; optional half-open convention is T3 only.']}
    jsonschema.Draft202012Validator(SCHEMA).validate(report);(P/'validation_report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    lines=['# Pass-three architecture validation','','Artifact/schema/fixture consistency passed: **'+str(report['all_consistency_checks_passed'])+'**. This is not universal religious completeness or all-criteria certification.','','Counts: `'+json.dumps(counts,sort_keys=True)+'`.','','## Actual checks','']+['- '+('PASS' if x['passed'] else 'FAIL')+' '+x['name']+(': '+x['detail'] if x['detail'] else '') for x in checks]+['','## Exact parent criteria','', 'All ideals satisfied: '+str(audit['all_criteria_satisfied'])+'. Partial/gap IDs: '+str(audit['partial_criterion_ids'])+'. Criteria 9 and 13 addressed at engineering level only.','','## Source drift','',json.dumps({'changed':changed,'added':sorted(added),'missing':missing},indent=2),'','## Limits','']+['- '+x for x in report['limitations']]
    (P/'TEST_REPORT.md').write_text('\n'.join(lines)+'\n');print(json.dumps({'passed':report['all_consistency_checks_passed'],'counts':counts,'failed_checks':[x for x in checks if not x['passed']],'failed_fixtures':[x for x in fixture_results if not x['passed']]},indent=2));return 0 if report['all_consistency_checks_passed'] else 1
if __name__=='__main__':raise SystemExit(main())
