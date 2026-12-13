"""Local validation/fixture helper only; not a production muhurta engine.
Run: /workspace/.venv-muhurta-schema/bin/python validate.py
No arbitrary expressions, date generation, scripture inference or repository writes.
"""
from pathlib import Path
import json, hashlib, copy, collections, re
import jsonschema
from importlib.metadata import version
JSONSCHEMA_VERSION=version("jsonschema")
P=Path(__file__).resolve().parent
load=lambda name: json.loads((P/name).read_text())
schema=load('schema.json'); C=load('normalized_corpus.json'); V=load('variants.json'); F=load('fixtures.json'); CV=load('coverage.json')
R={r['id']:r for r in C['rules']}; A={a['id']:a for a in C['activities']}
checks=[]
def check(name,ok,detail=''):
    checks.append({'name':name,'passed':bool(ok),'detail':str(detail)})
def validdef(name,x):
    return not list(jsonschema.Draft202012Validator({'$schema':schema['$schema'],'$defs':schema['$defs'],'$ref':'#/$defs/'+name}).iter_errors(x))
def input_errors(facts):
    errors=[]
    for k,v in facts.items():
        if type(v) is float:
            errors.append(k+": binary floating point forbidden")
            continue
        if v is None: continue
        if k=='tithi.day_in_paksha' and (type(v) is not int or not 1<=v<=15):errors.append(k+': integer 1..15 required')
        elif k=='vara' and (type(v) is not str or v not in ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']):errors.append(k+': exact weekday label required')
        elif k in ['tithi.is_amavasya','abhijit.muhurta_active'] and type(v) is not bool:errors.append(k+': boolean required')
        elif k=='paksha' and v not in ['Shukla','Krishna']:errors.append(k+': explicit paksha required')
        elif k=='direction' and v not in ['east','south','west','north']:errors.append(k+': cardinal direction required for this diagnostic')
    return errors
# This bounded interpreter is only for testing the declarative categorical clauses.
def predicate(p,facts):
    if p['op']=='MEMBER':
        k=p['field']
        if k not in facts or facts[k] is None:return 'UNKNOWN',[k]
        v=facts[k]
        return ('MATCH' if any(type(v) is type(x) and v==x for x in p['values']) else 'NO_MATCH'),[]
    children=[predicate(x,facts) for x in p['args']]
    states=[x[0] for x in children]; missing=[m for x in children for m in x[1]]
    if p['op']=='ANY':s='MATCH' if 'MATCH' in states else ('UNKNOWN' if 'UNKNOWN' in states else 'NO_MATCH')
    else:s='NO_MATCH' if 'NO_MATCH' in states else ('UNKNOWN' if 'UNKNOWN' in states else 'MATCH')
    return s,missing

def rule(rid,facts):
    errors=input_errors(facts)
    if errors:return 'INVALID_INPUT',False,False,errors
    r=R[rid]
    if r['raw']['status'] in ['O','W'] or not r['clauses']:return 'UNKNOWN',None,False,r['unresolved'] or ['Natural-language condition unformalized.']
    results=[predicate(c['predicate'],facts) for c in r['clauses']]
    known=any(s=='MATCH' for s,m in results)
    missing=[m for s,ms in results for m in ms]
    if r['formalization']!='COMPLETE':return 'UNKNOWN',None,known,missing+r['unresolved']
    if known:return 'FORBID',False,True,missing
    if any(s=='UNKNOWN' for s,m in results):return 'UNKNOWN',None,False,missing
    return 'PASS',True,False,missing

def reason(id,rid,clause,factor,effect,status,msg):
    r=R.get(rid)
    return {'id':id,'rule_id':rid,'clause_id':clause,'factor':factor,'effect':effect,'citation':r['raw']['citation'] if r else None,'tier':'T2' if r else 'T3','source_pointer':'snapshot/rules.json#'+r['source_pointer'] if r else None,'primary_verified_this_extract':False,'status':status,'message':msg,'dependencies':[]}

def activity(aid,facts,mode):
    if aid not in A or input_errors(facts):
        return {'status':'INVALID_INPUT','valid':False,'computed_value':{'known_forbid':False,'unknowns':input_errors(facts) or ['Unknown activity identifier.'],'pending_exception_ids':[],'pending_conflict_ids':[],'local_statuses':{},'full_activity_complete':False},'reason':[reason('INPUT_INVALID',None,None,None,'DIAGNOSTIC','INVALID_INPUT','No domain inference performed.')]}
    local={}; reasons=[]; known=False; unknowns=[]; exc=[]
    for rid in A[aid]['rule_ids']:
        s,v,k,u=rule(rid,facts);local[rid]=s;known=known or k;unknowns+=u
        r=R[rid]
        reasons.append(reason(rid+'.'+mode,rid,None,r['raw']['factor'],'LOCAL_CHECK',s,'Local result only; full raw record retained. '+('; '.join(u) if u else 'No local residual.')))
        if r['exception_candidate']:
            exc.append(rid)
            reasons.append(reason(rid+'.EXCEPTION.'+mode,rid,None,r['raw']['factor'],'UNRESOLVED_EXCEPTION','UNKNOWN' if mode=='WITH_CANCELLATIONS' else 'NOT_APPLIED_MODE','Candidate scope/targets are not formalized; no cancellation applied. Mixed nonexception clauses are not skipped.'))
    for f in C['factors']:
        gap=f+': incomplete activity/factor semantics; no full approval.'
        unknowns.append(gap)
        reasons.append(reason('FACTOR.'+f,None,None,f,'GAP','UNKNOWN',gap))
    pc=[g['id'] for g in V['groups'] if any(R[r]['activity_id']==aid for o in g['options'] for r in o['rule_ids'])]
    return {'status':'UNKNOWN','valid':None,'computed_value':{'known_forbid':known,'unknowns':unknowns,'pending_exception_ids':exc,'pending_conflict_ids':pc,'local_statuses':local,'full_activity_complete':False},'reason':reasons}

# Schema validation, all JSON artifacts except frozen raw payloads are schema-constrained.
jsonschema.Draft202012Validator.check_schema(schema)
check('schema_meta_validation',True,'Draft 2020-12 accepted by jsonschema '+JSONSCHEMA_VERSION)
for p in sorted(P.glob('*.json')):
    if p.name in ['schema.json','validation_report.json','example_output.json']:continue
    errs=list(jsonschema.Draft202012Validator(schema).iter_errors(json.loads(p.read_text())))
    check('schema:'+p.name,not errs,'; '.join(e.message for e in errs[:5]))
original=load('snapshot/rules.json'); rebuilt={a['id']:{'title':a['title'],'scope':a['scope_raw'],'rules':[R[r]['raw'] for r in a['rule_ids']]} for a in C['activities']}
check('exact_source_roundtrip',rebuilt==original,'All 59 activity scopes/titles and all 214 raw records compare equal, without coercion.')
check('source_id_uniqueness',len(R)==len(C['rules'])==214)
check('activity_order_retained',list(rebuilt)==list(original))
check('every_source_pointer_reversible',all(original[r['activity_id']]['rules'][int(r['source_pointer'].split('/')[-1])]==r['raw'] for r in R.values()))
check('counts',len(A)==59 and len(R)==214 and len(C['factors'])==36 and len(CV['cells'])==2124)
check('coverage_cartesian_product',len({(x['activity_id'],x['factor']) for x in CV['cells']})==59*36 and all((a,f) in {(x['activity_id'],x['factor']) for x in CV['cells']} for a in A for f in C['factors']))
check('coverage_primary_links',all(set(x['primary_rule_ids'])=={r['id'] for r in R.values() if r['activity_id']==x['activity_id'] and r['raw']['factor']==x['factor']} for x in CV['cells']))
check('chhathi_confirmed',not A['chhathi_shashthi_puja']['rule_ids'] and all(x['corpus_primary_matrix']=='U' for x in CV['cells'] if x['activity_id']=='chhathi_shashthi_puja'))
check('no_fabricated_primary_verification',C['primary_verification_count']==0 and all(not r['evidence']['primary_verified_this_extract'] for r in R.values()))
check('no_executable_O_W',all(not r['clauses'] for r in R.values() if r['raw']['status'] in ['O','W']))
check('no_guessed_cancellation_edges',not any(r['cancellation_edges'] for r in R.values()))
check('all_shared_and_conflicts_retained',len(C['shared_candidates'])==19 and len(C['conflicts'])==19)
for ss in C['shared_candidates']+C['conflicts']:
    lines=(P/ss['source_path']).read_text().splitlines()
    check('section_pointer:'+ss['id'],'\n'.join(lines[ss['start_line']-1:ss['end_line']])==ss['raw_markdown'])
manifest=load('manifest.json')
check('snapshot_checksums',all(hashlib.sha256((P/x['path']).read_bytes()).hexdigest()==x['sha256'] for x in manifest['snapshot_files']))
check('source_payloads_unchanged',all(hashlib.sha256((P.parent/x['path']).read_bytes()).hexdigest()==x['sha256'] for x in manifest['source_files']))
check('source_top_files_unchanged',all((P/x['path']).read_bytes()==(P.parent/Path(x['path']).name).read_bytes() for x in manifest['snapshot_files']))
check('variant_rule_links',all(r in R for g in V['groups'] for o in g['options'] for r in o['rule_ids']))
check('no_full_activity_completeness_claim',all(not a['full_activity_formalization_complete'] for a in A.values()))
# Semantic source-ID duplicates are different from repeated passages. Report exact duplicates, don't merge.
passages=collections.defaultdict(list)
for r in R.values():
    key=tuple(r['raw'][k] for k in ['interpretation','citation','url','quote','status'])
    passages[key].append(r['id'])
check('exact_duplicate_payload_audit',True,str([ids for ids in passages.values() if len(ids)>1]))
results=[]
for t in F['tests']:
    level=t['level']; inp=t['input']; target=t['target']; detail=''
    if level=='rule':s,v,k,u=rule(target,inp)
    elif level=='activity':res=activity(target,inp,'WITH_CANCELLATIONS');s=res['status'];v=res['valid']
    elif level=='predicate_evaluation':s,missing=predicate(inp['predicate'],inp['facts']);v=None
    elif level=='selected_rule':
        group=next(g for g in V['groups'] if g['id']==inp['group'])
        chosen=inp['option']
        selected=chosen=='ALL_UNRESOLVED' or any(o['id']==chosen and target in o['rule_ids'] for o in group['options'])
        if selected:s,v,k,u=rule(target,inp['facts'])
        else:s='NOT_SELECTED';v=None
    elif level=='predicate':s='PASS' if validdef('predicate',inp) else 'INVALID_INPUT';v=s=='PASS'
    elif level=='input':
        ok=all(validdef('value',x) and (type(x) is not float) for x in inp.values());s='PASS' if ok else 'INVALID_INPUT';v=ok
    elif level=='direction':s='INVALID_INPUT' if input_errors(inp) else 'UNKNOWN';v=False if s=='INVALID_INPUT' else None
    elif level=='selection':
        group=next(g for g in V['groups'] if g['id']==target);ok=inp['option'] in ['ALL_UNRESOLVED']+[o['id'] for o in group['options']];s='PASS' if ok else 'INVALID_INPUT';v=ok
    elif level=='mode_comparison':
        w=activity(target,inp,'WITH_CANCELLATIONS');wo=activity(target,inp,'WITHOUT_CANCELLATIONS');s='UNCHANGED' if w['status']==wo['status'] and w['computed_value']['local_statuses']==wo['computed_value']['local_statuses'] else 'DIFFERENT';v=None
    passed=s==t['expected_status'] and v is t['expected_valid']
    results.append({'id':t['id'],'actual_status':s,'expected_status':t['expected_status'],'passed':passed})
check('fixture_assertions',all(x['passed'] for x in results),str(sum(x['passed'] for x in results))+'/'+str(len(results)))
# Non-vacuous direction marker checks, distinct from a religious verdict.
dirs=load('direction_diagnostics.json')
e=dirs['markers'][0]
check('disha_marker_true_true',e['direction']=='east' and 'Monday' in e['weekdays'] and e['nakshatra']=='Jyeshtha')
check('disha_marker_false_false','Tuesday' not in e['weekdays'] and 'Rohini'!=e['nakshatra'])
# Validate example full output and result invariants including malformed statuses.
example=load('example_input.json'); facts={k:f['value'] for k,f in example['facts'].items()}
w=activity('vivah',facts,'WITH_CANCELLATIONS');wo=activity('vivah',facts,'WITHOUT_CANCELLATIONS')
out={'kind':'output','version':'1.0.0','activity_id':'vivah','without_cancellations':wo,'with_cancellations':w,'comparison':{'status':'UNCHANGED','changed_rule_ids':[],'note':'Local checks/status unchanged. Mode-specific unresolved exception diagnostics differ; equivalence does not imply no cancellations exist.'}}
(P/'example_output.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
check('schema:example_output.json',validdef('output',out))
check('all_36_factor_gaps_retained',sum(x['effect']=='GAP' for x in w['reason'])==36)
bad=copy.deepcopy(w);bad['valid']=True
check('unknown_not_true_schema',not validdef('result',bad))
for mode in ['WITH_CANCELLATIONS','WITHOUT_CANCELLATIONS']:
    check('no_activity_allow:'+mode,all(activity(a,{},mode)['status']=='UNKNOWN' for a in A))
audit=load('criteria_audit.json')
spec=(P/'SPEC.md').read_text()
audit_md=(P/'CRITERIA_AUDIT.md').read_text()
exact_parent_criteria=[
    'Forward chain deterministic top-down pass no backtracking.',
    'Explicit IF/ELSE IF/ELSE not lookup tables.',
    'Precompute named AND/OR/NOT booleans; no complex inline tests.',
    'Name thresholds/arithmetic no magic numbers.',
    'Number priorities in comments; justify N over N+1; match execution.',
    'Per check open/closed/half-open endpoints; flag mixed boundaries.',
    'Separate selection/evaluation/candidate-comparison functions.',
    'Every branch fallback named NONE/null unless EXTRACT lacks it.',
    'Boolean flags for optional rules.',
    'Branch by differing category/tier/jurisdiction/tradition.',
    'Early RETURN when higher-priority terminal rule fires.',
    'RESULT status/valid/computed_value/reason, rejected candidates/reasons.',
    'Unique status and reason per terminal path including rejection/null.',
    'Name later overrides negating earlier qualification.',
    'Test missing/malformed, zero/negative,endpoints,barely-pass/fail,empty sets.'
]
check('exact_15_parent_criteria_verbatim',[x['criterion_verbatim'] for x in audit['criteria']]==exact_parent_criteria)
check('criteria_ids_exactly_1_to_15',[x['id'] for x in audit['criteria']]==list(range(1,16)))
check('all_exact_criteria_present_in_spec_and_audit',all(c in spec and c in audit_md for c in exact_parent_criteria))
check('audit_failures_reported_honestly',audit['all_criteria_satisfied'] is False and audit['remaining_failed_criterion_ids']==[x['id'] for x in audit['criteria'] if x['audit_result']=='FAIL_AUDIT_IDEAL'])
check('audit_partial_ids_consistent',audit['partial_criterion_ids']==[x['id'] for x in audit['criteria'] if x['audit_result']=='PARTIAL_EXTRACT_GAP'])
check('corpus_preserved_this_revision',hashlib.sha256((P/'normalized_corpus.json').read_bytes()).hexdigest()==audit['normalized_corpus_sha256_before_revision'])
check('unresolved_partial_complete_partition',sum(r['formalization']=='UNRESOLVED' for r in R.values())==208 and sum(r['formalization']=='PARTIAL' for r in R.values())==3 and sum(r['formalization']=='COMPLETE' for r in R.values())==3 and len(R)==208+3+3)
code_blocks=re.findall(r'```\n(.*?)```',spec,re.S)
compound_branches=[line for b in code_blocks for line in b.splitlines() if re.match(r'\s*(ELSE )?IF\b',line) and re.search(r'\b(AND|OR)\b',line)]
check('pseudocode_no_inline_compound_branches',not compound_branches,str(compound_branches))
functions=[line for b in code_blocks for line in b.splitlines() if line.startswith('FUNCTION ')]
priority_comments=[line for b in code_blocks for line in b.splitlines() if line.strip().startswith('# P1')]
check('every_pseudocode_function_has_numbered_priority_comment',len(functions)==len(priority_comments),str(len(functions))+' functions / '+str(len(priority_comments))+' comments')
check('candidate_comparison_separate',all('FUNCTION '+name+'(' in spec for name in ['SELECT_RECORD','SELECT_CLAUSE','EVALUATE_RECORD','COMPARE_CANDIDATES','COMPARE_RESULTS']))
activity_spec=spec.split('FUNCTION CLASSIFY_ACTIVITY(',1)[1].split('END FUNCTION',1)[0]
check('terminal_input_guard_returns_before_domain_checks',activity_spec.index('APPEND TERMINAL_INPUT_INVALID')<activity_spec.index('RETURN RESULT')<activity_spec.index('SET records TO'))
check('no_stale_criteria_unavailable_claim',all(phrase not in spec for phrase in ['15 provisional audit slots','exact 15-criteria text prevent','criteria text unavailable','Confirm the parent\'s exact **15 mandatory criteria**']))

counts={'activities':len(A),'records':len(R),'priority_activities':len(CV['priority_activities']),'priority_records':CV['priority_rule_count'],'factors':len(C['factors']),'coverage_cells':len(CV['cells']),'shared_sections':len(C['shared_candidates']),'conflict_sections':len(C['conflicts']),'variant_groups':len(V['groups']),'complete_categorical_records':sum(r['formalization']=='COMPLETE' for r in R.values()),'partial_records':sum(r['formalization']=='PARTIAL' for r in R.values()),'unresolved_records':sum(r['formalization']=='UNRESOLVED' for r in R.values()),'categorical_clauses':sum(len(r['clauses']) for r in R.values()),'fixtures':len(results),'fixtures_passed':sum(x['passed'] for x in results),'checks':len(checks),'primary_verified_this_extract':0,'executable_cancellation_edges':0}
report={'kind':'validation_report','version':'1.0.0','validator':'Python jsonschema '+JSONSCHEMA_VERSION+'; bounded categorical fixture helper','schema_draft':'2020-12','checks':checks,'fixture_results':results,'counts':counts,'all_checks_passed':all(x['passed'] for x in checks),'criteria_audit_passed':audit['all_criteria_satisfied'],'criteria_audit_failed_ids':audit['remaining_failed_criterion_ids'],'criteria_audit_partial_ids':audit['partial_criterion_ids'],'scope_limitations':['No independent primary-text, edition or religious semantic verification.','No ephemeris/date/window generation or Dart runtime test.','Only three complete local categorical prohibition checks; no complete activity decision.','No executable cancellation edges can be sourced safely yet.','Exact parent criteria mapped verbatim; criteria 9 and 13 fail the audit ideal and eight criteria remain partial. Artifact validation is not 15/15 certification.']}
jsonschema.Draft202012Validator(schema).validate(report)
(P/'validation_report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
summary=['# Validation report','', 'Artifact/schema/fixture consistency checks passed: **'+str(report['all_checks_passed'])+'** (not religious completeness or full criteria compliance).','', 'Counts: `'+json.dumps(counts,sort_keys=True)+'`.','', '## Checks','']
summary += ['- '+('PASS' if x['passed'] else 'FAIL')+' — '+x['name']+(': '+x['detail'] if x['detail'] else '') for x in checks]
summary+=['','## Exact parent criteria audit','', 'All audit ideals satisfied: **'+str(report['criteria_audit_passed'])+'**.', 'FAIL_AUDIT_IDEAL: '+str(report['criteria_audit_failed_ids'])+'.', 'PARTIAL_EXTRACT_GAP: '+str(report['criteria_audit_partial_ids'])+'.', 'PASS_ENGINEERING: '+str(audit['engineering_pass_criterion_ids'])+'.', 'Verbatim mapping, locations and candid gaps: CRITERIA_AUDIT.md / criteria_audit.json / SPEC.md Section 5.','', 'Corpus partition: **208 fully unresolved + 3 partial + 3 complete = 214**.','', '## Scope limitations','']+['- '+x for x in report['scope_limitations']]
(P/'TEST_REPORT.md').write_text('\n'.join(summary)+'\n')
print(json.dumps({'all_checks_passed':report['all_checks_passed'],'counts':counts,'criteria_audit_passed':report['criteria_audit_passed'],'criteria_failed_ids':report['criteria_audit_failed_ids'],'criteria_partial_ids':report['criteria_audit_partial_ids'],'failures':[x for x in checks if not x['passed']]},indent=2))
raise SystemExit(0 if report['all_checks_passed'] else 1)
