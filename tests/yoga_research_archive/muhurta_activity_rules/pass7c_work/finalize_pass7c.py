"""Pass7c: apply quote re-read decisions to the 583 unresolved records, fix P7-EDGE-001, validate, write validation/changes/CHANGELOG/PASS7C_REPORT.
Run once from a clean pass7b state (rules.json == revisions/pass7b_snapshot/rules.json)."""
import json,sys,collections,hashlib,datetime,importlib,copy
from pathlib import Path
P=Path(__file__).resolve().parent.parent;sys.path.insert(0,str(P/'pass7c_work'))
import lib7c as L, apply7c as AP
MODS='d1_vivah d2_simant d3_griha d4_travel d5_sagai_chhathi d6_mc d7_grhya d8_ds d9_ns d10_raman d11_rest'.split()
STAMP=datetime.datetime.now().strftime('%Y-%m-%d %H:%M IST')
S=P/'revisions/pass7b_snapshot'
for f in ['rules.json','precedence_pass7.json','changes.json','validation.json','CHANGELOG.md']:
    if (P/f).read_bytes()!=(S/f).read_bytes():raise SystemExit('not at pass7b state: '+f)
before=json.loads((S/'rules.json').read_text())
B={r['id']:(a,r) for a,v in before.items() for r in v['rules']}
D=AP.load(MODS);bad=AP.check(D,{i:r for i,(a,r) in B.items()})
if bad:raise SystemExit('decision problems: %s'%bad[:5])
def active(r):return r['record_type']!='source_bundle' and r.get('rule_architect_exclusion') is not True
UNRES=[i for i,(a,r) in B.items() if r.get('source_activity_pair_support')=='unresolved']
NEWF={'quote','quote_kind','local_copy','source_activity_pair_support','source_activity_pair_support_basis','source_activity_pair_support_revision','source_activity_pair_support_unresolved_reason',
 'pass7c_previous_quote_kind','pass7c_context_quote','pass7c_context_quote_kind','pass7c_quote_locator','pass7c_quote_local_copy','pass7c_pair_evidence','pass7c_quote_conflict','pass7c_note',
 'pass7c_previous_unresolved_reason','pass7c_previous_pair_support_basis','pass7c_previous_pair_support_revision','pass7c_existing_quote_on_cited_page'}
d=copy.deepcopy(before);A={r['id']:(a,r) for a,v in d.items() for r in v['rules']}
recchg=[]
for i in UNRES:
    x=D[i];r=A[i][1];o=B[i][1]
    r['pass7c_previous_unresolved_reason']=o.get('source_activity_pair_support_unresolved_reason')
    if 'source_activity_pair_support_basis' in o:r['pass7c_previous_pair_support_basis']=o['source_activity_pair_support_basis']
    if 'source_activity_pair_support_revision' in o:r['pass7c_previous_pair_support_revision']=o['source_activity_pair_support_revision']
    r['source_activity_pair_support_revision']='pass7c'
    if x['tag']=='unresolved':
        r['source_activity_pair_support_unresolved_reason']=x['reason']
        r['source_activity_pair_support_basis']='pass7c re-read: not decidable from a page in sources/'
    else:
        r['source_activity_pair_support']=x['tag'];r['source_activity_pair_support_basis']=x['basis']
        r.pop('source_activity_pair_support_unresolved_reason',None)
        if not o['quote'].strip():
            r['quote']=x['q'];r['pass7c_previous_quote_kind']=o.get('quote_kind');r['quote_kind']=x['kind']
        else:
            r['pass7c_context_quote']=x['q'];r['pass7c_context_quote_kind']=x['kind']
            r['pass7c_existing_quote_on_cited_page']=bool(L.found(o['quote'],x['lc']))
        if 'local_copy' not in r:r['local_copy']=x['lc']
        r['pass7c_quote_locator']=x['loc'];r['pass7c_quote_local_copy']=x['lc'];r['pass7c_pair_evidence']=x['ev'] or x['q']
        if x['conflict']:r['pass7c_quote_conflict']=x['conflict']
    if x['note']:r['pass7c_note']=x['note']
    recchg.append(dict(id=i,activity=A[i][0],tag_before='unresolved',tag_after=r['source_activity_pair_support'],quote_added=(x['q'] if x['tag']!='unresolved' else None),
        quote_kind=x['kind'],quote_field=('quote' if x['tag']!='unresolved' and not o['quote'].strip() else ('pass7c_context_quote' if x['tag']!='unresolved' else None)),
        locator=x['loc'],basis=x['basis'],conflict=x['conflict'],reason=x['reason'],note=x['note']))
# ---- validation
errors=[]
if set(A)!=set(B):errors.append('ID set changed')
for i,(a,r) in A.items():
    o=B[i][1]
    if B[i][0]!=a:errors.append('activity moved '+i)
    if r!=o:
        if i not in UNRES:errors.append('record outside the 583 changed '+i)
        badk=[k for k in set(r)|set(o) if r.get(k)!=o.get(k) and k not in NEWF]
        if badk:errors.append('disallowed field change %s %s'%(i,badk))
        if o['quote'].strip() and r['quote']!=o['quote']:errors.append('existing quote overwritten '+i)
        for k in ('interpretation','factor','citation','status','id'):
            if r.get(k)!=o.get(k):errors.append('rule field changed %s %s'%(i,k))
for i in UNRES:
    r=A[i][1]
    if r['source_activity_pair_support']!='unresolved':
        q=r.get('pass7c_context_quote') or r['quote']
        if not L.found(q,r['pass7c_quote_local_copy']):errors.append('quote not in local copy '+i)
        if r.get('pass7c_context_quote_kind',r['quote_kind']) not in('VQ','TRANSCRIBED'):errors.append('kind '+i)
    elif not r.get('source_activity_pair_support_unresolved_reason'):errors.append('unresolved w/o reason '+i)
man=json.loads((P/'sources/pass7c/architecture_manifest_at_start.json').read_text())
# ---- P7-EDGE-001 fix
prec=json.loads((P/'precedence_pass7.json').read_text());E=[e for e in prec['edges'] if e['id']=='P7-EDGE-001'][0];E0=copy.deepcopy(E)
E['winner_record_ids']=['VIVAH-188','VIVAH-187'];E['citation_record_ids']=['VIVAH-188','VIVAH-187'];E['target_record_ids']=['VIVAH-186']
E['guard']=('Grown girl (प्रौढायां कन्यकायां), the adverse event after vagdana including even the death of the parents (पित्रोर्मरणेपि: पित्रोः = मातापित्रोः, mother and father; मरणेपि = "even on the death", no "only"), '
            'AND all VIVAH-187 conditions: marriage within a month (मासमंतरात्), after performing a shanti (शान्तिंविधाय), after giving a cow (गांदत्त्वा), with the vagdana etc. performed again (वाग्दानादिचरेत्पुनः)')
E['guard_conditions']=[dict(term='प्रौढायांकन्यकायां',reading='the girl is grown (praudha)',record='VIVAH-188'),
 dict(term='पित्रोर्मरणेपि',reading='even on the death of the parents (mother and father); "अपि" = even, not "only"',record='VIVAH-188'),
 dict(term='मासमंतरात्',reading='within a month',record='VIVAH-187'),dict(term='शान्तिंविधाय',reading='after performing a shanti',record='VIVAH-187'),
 dict(term='गांदत्त्वा',reading='after giving a cow',record='VIVAH-187'),dict(term='वाग्दानादिचरेत्पुनः',reading='the vagdana etc. performed again',record='VIVAH-187')]
E['guard_source_lines']=['प्रतिकूलेपिकर्तव्योविवाहोमासमंतरात् शान्तिंविधायगांदत्त्वावाग्दानादिचरेत्पुनः','इत्येतत्प्रौढायांकन्यकायांपित्रोर्मरणेपिज्ञेयम्']
E['guard_source_local_copy']='sources/pass7/scan_checks/transcriptions_pass7.txt (lines 15–16; Muhurta Martanda 4.51 comm., printed p.144, n161)'
E['limitations']=('Martandavallabha on 4.51: "इत्येतत्" (this) refers back to the Jyotishprakasha allowance (VIVAH-187), which is said to apply to a grown girl, even on the death of the parents. '
  'Where the guard holds, the VIVAH-187 allowance (with all its conditions) displaces the Bhrigu prohibition (VIVAH-186); otherwise VIVAH-186 stands. The text has no "only" and names both parents (gloss "मातापित्रोः"). Source-local only.')
E['pass7c_fix']=dict(revision='pass7c',timestamp=STAMP,previous=dict(winner_record_ids=E0['winner_record_ids'],citation_record_ids=E0['citation_record_ids'],guard=E0['guard'],limitations=E0['limitations']),
  reason='pass7b check 2c: guard omitted VIVAH-187 conditions and over-read "मरणेपि" as "only … a parent"')
for t in E['guard_source_lines']:
    if not L.found(t,'sources/pass7/scan_checks/transcriptions_pass7.txt'):errors.append('edge guard line not found '+t)
if not all(x in A for x in E['winner_record_ids']+E['target_record_ids']):errors.append('edge ids missing')
# architecture
arch_bad=[m['path'] for m in man if not (P/m['path']).exists() or hashlib.sha256((P/m['path']).read_bytes()).hexdigest()!=m['sha256']]
now=sorted(str(p.relative_to(P)) for p in (P/'architecture').rglob('*') if p.is_file())
if now!=sorted(m['path'] for m in man):arch_bad.append('file set differs (%d now vs %d at start)'%(len(now),len(man)))
m7b=json.loads((P/'sources/pass7b/architecture_manifest_at_start.json').read_text());o7={x['path']:x['sha256'] for x in m7b};n7={x['path']:x['sha256'] for x in man}
arch_between=dict(added=len(set(n7)-set(o7)),removed=len(set(o7)-set(n7)),changed=sum(1 for k in n7 if k in o7 and n7[k]!=o7[k]))
# ---- counts
C=collections.Counter
PRI=['vivah','simantonnayana','griha_pravesh_new','griha_pravesh_old','griha_pravesh_after_travel','travel','sagai_vagdana','chhathi_shashthi_puja']
def cnt(M,ids):return dict(C(M[i][1].get('source_activity_pair_support') for i in ids).most_common())
act=[i for i,(a,r) in A.items() if active(r)]
cb=cnt(B,act);ca=cnt(A,act)
per={a:dict(before=cnt(B,[i for i in act if A[i][0]==a]),after=cnt(A,[i for i in act if A[i][0]==a])) for a in PRI}
per_rest={a:dict(before=cnt(B,[i for i in act if A[i][0]==a]),after=cnt(A,[i for i in act if A[i][0]==a])) for a in d if a not in PRI and any(A[i][0]==a and i in UNRES for i in act)}
re583=dict(C(D[i]['tag'] for i in UNRES).most_common())
still=[i for i in UNRES if D[i]['tag']=='unresolved']
byreason=collections.defaultdict(list)
for i in still:byreason[D[i]['reason'].split(':')[0]].append(i)
kinds=dict(C(D[i]['kind'] for i in UNRES if D[i]['tag']!='unresolved'))
conf=[(i,D[i]['conflict']) for i in UNRES if D[i]['conflict']]
adjn=[i for i in UNRES if D[i]['basis'] and D[i]['basis'].startswith('adjacent verse')]
ctxq=[i for i in UNRES if D[i]['tag']!='unresolved' and B[i][1]['quote'].strip()]
ctx_not=[i for i in ctxq if not A[i][1]['pass7c_existing_quote_on_cited_page']]
bysrc=dict(C(('MC' if D[i]['lc']==L.MC else Path(D[i]['lc']).name if D[i]['lc']!=L.TR else 'transcriptions_pass7c.txt') for i in UNRES if D[i]['tag']!='unresolved'))
counts=dict(records_reread=len(UNRES),resolved=len(UNRES)-len(still),still_unresolved=len(still),by_new_tag=re583,quote_kinds=kinds,by_local_copy=bysrc,
  quote_field_filled=len(UNRES)-len(still)-len(ctxq),context_quote_added=len(ctxq),existing_quote_not_string_matched_on_page=len(ctx_not),
  adjacent_verse_basis=len(adjn),conflicts=len(conf),active_records=len(act),active_by_tag_before=cb,active_by_tag_after=ca)
# ---- write
if errors:print(json.dumps(errors[:30],ensure_ascii=False,indent=1));raise SystemExit('VALIDATION FAILED; nothing written')
W=lambda f,o:(P/f).write_text(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
W('rules.json',d);W('precedence_pass7.json',prec)
arch_note=('architecture/ differs from the pass7c start manifest: %s — pass7c scripts never write there'%arch_bad[:5]) if arch_bad else 'architecture/ identical to the pass7c start manifest (sources/pass7c/architecture_manifest_at_start.json)'
V=json.loads((P/'validation.json').read_text())
V['pass7c']=dict(timestamp=STAMP,scope='quote re-read of the 583 pass7b-unresolved records + P7-EDGE-001 guard fix; no rule/interpretation field changed',validation_ok=True,validation_errors=[],
  ids_unchanged=True,activity_records=len(A),records_changed=len(UNRES),allowed_changed_fields=sorted(NEWF),
  architecture_files_unchanged_during_pass7c=not arch_bad,architecture_note=arch_note,
  architecture_between_pass7b_and_pass7c_start=dict(arch_between,note='concurrent Rule Architect work, not this research pass'),
  manifest_note='pass7c start manifest was taken after decision drafting and before any write to rules.json; pass7c drafting wrote only under pass7c_work/ and sources/pass7c/',
  counts=counts,edge_fix='P7-EDGE-001 winners/citations VIVAH-188+VIVAH-187, guard includes the four VIVAH-187 conditions, "even on the death of the parents"; guard lines verified in sources/pass7/scan_checks/transcriptions_pass7.txt')
W('validation.json',V)
CH=json.loads((P/'changes.json').read_text())
CH['pass7c']=dict(timestamp=STAMP,record_changes=recchg,edge_changes=[dict(id='P7-EDGE-001',file='precedence_pass7.json',before=E0,after=E)],counts=counts,
  artifact_changes=['rules.json','precedence_pass7.json','validation.json','changes.json','CHANGELOG.md','PASS7C_REPORT.md','sources/pass7c/transcriptions_pass7c.txt','sources/pass7c/architecture_manifest_at_start.json'],
  not_regenerated='per-activity .md, matrix, coverage and other derived pass7 files were not regenerated (same as pass7b)',architecture_edited=False,commits=False)
W('changes.json',CH)
json.dump(dict(counts=counts,per=per,per_rest=per_rest,byreason=byreason,conf=conf,adjn=adjn,ctx_not=ctx_not,E0=E0,E=E,arch_bad=arch_bad,arch_between=arch_between,STAMP=STAMP,
  rec={i:dict(a=A[i][0],cit=A[i][1]['citation'],interp=A[i][1]['interpretation'],reason=D[i]['reason'],note=D[i]['note'],tag=D[i]['tag'],q=D[i]['q'],loc=D[i]['loc']) for i in UNRES}),
  open(P/'pass7c_work/report_data.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(dict(errors=errors,counts=counts,arch=arch_note,between=arch_between),ensure_ascii=False,indent=1))
