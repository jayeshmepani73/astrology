"""Pass7d steps 8–9: validate, then add pass7d blocks to validation.json and changes.json, a Pass7d entry to CHANGELOG.md, and a revisions/pass7d_snapshot/. Refuses to run twice."""
import json,sys,re,unicodedata,hashlib,datetime,collections,shutil
from pathlib import Path
P=Path(__file__).resolve().parent.parent;sys.path.insert(0,str(P/'pass7d_work'))
import edits7d as ED
STAMP=datetime.datetime.now().strftime('%Y-%m-%d %H:%M IST')
S=P/'revisions/pass7c_snapshot'
CH=json.loads((P/'changes.json').read_text());V=json.loads((P/'validation.json').read_text())
if 'pass7d' in CH or 'pass7d' in V or '# Pass7d' in (P/'CHANGELOG.md').read_text():raise SystemExit('pass7d already logged')
for f in ['changes.json','validation.json','CHANGELOG.md']:
    if (P/f).read_bytes()!=(S/f).read_bytes():raise SystemExit('not at pass7c log state: '+f)
def norm(s):return re.sub(r'\s+',' ',unicodedata.normalize('NFC',s)).strip()
def found(q,lc):
    t=(P/lc).read_text(errors='ignore')
    if lc==ED.MC:t=re.sub(r'(?m)^:+','',t)
    T=norm(t);q=norm(q);return q in T or q.replace(' ','') in T.replace(' ','')
AD=json.loads((P/'pass7d_work/apply_data.json').read_text());RG=json.loads((P/'pass7d_work/regen_data.json').read_text());J=json.loads((P/'j12_verification_pass7d.json').read_text())
raw=(P/'rules.json').read_text();d=json.loads(raw);before=json.loads((S/'rules.json').read_text())
A={};dup=[]
for a,v in d.items():
    for r in v['rules']:
        if r['id'] in A:dup.append(r['id'])
        A[r['id']]=(a,r)
B={r['id']:(a,r) for a,v in before.items() for r in v['rules']}
E=[];chk=collections.OrderedDict()
def c(name,ok,detail=None):
    chk[name]=dict(ok=bool(ok),detail=detail)
    if not ok:E.append(name+(': '+str(detail) if detail else ''))
c('rules.json parses as JSON and ends with a newline',raw.endswith('\n'))
c('no duplicate IDs',not dup,dup)
c('ID set identical to the pass7c snapshot',set(A)==set(B),sorted(set(A)^set(B))[:5])
c('activity set identical to the pass7c snapshot',list(d)==list(before))
changed=sorted(i for i in A if A[i][1]!=B[i][1] or A[i][0]!=B[i][0])
c('changed records are exactly the 19 pass7d edits',changed==sorted(AD['changed'])==sorted({e[0] for e in ED.E}),changed)
moved=[i for i in changed if A[i][0]!=B[i][0]]
c('only GRIHA_PRAVESH_AFTER_TRAVEL-002 changed activity (→ travel)',moved==['GRIHA_PRAVESH_AFTER_TRAVEL-002'] and A[moved[0]][0]=='travel',moved)
hb=[];undoc=[]
for i in changed:
    r=A[i][1];o=B[i][1];H=r.get('pass7d_history',[])
    for h in H:
        if h['field']!='activity' and h['before']!=o.get(h['field']):hb.append((i,h['field']))
    hist_f={h['field'] for h in H}
    META={'pass7d_history','pass7d_source_quote','pass7d_source_local_copy','pass7c_quote_conflict_status','pass7d_previous_activity'}
    for k in set(r)|set(o):
        if r.get(k)!=o.get(k) and k not in hist_f and k not in META:undoc.append((i,k))
c('every pass7d_history before-value equals the pass7c snapshot value',not hb,hb)
c('every changed field is recorded in pass7d_history (or is pass7d metadata)',not undoc,undoc)
nlog=len(AD['log']);nhist=sum(len(A[i][1]['pass7d_history']) for i in changed)
c('apply log field changes recorded in history',nhist==nlog+2*len(changed),dict(log=nlog,history_entries=nhist))
qbad=[]
for i in changed:
    r=A[i][1]
    if not found(r['pass7d_source_quote'],r['pass7d_source_local_copy']):qbad.append((i,'pass7d_source_quote'))
    if r.get('quote') and r['quote']!=B[i][1].get('quote') and not found(r['quote'],r.get('local_copy') or r['pass7d_source_local_copy']):qbad.append((i,'quote'))
    for q in r.get('pass7d_limit_quotes',[]):
        if not found(q,r['pass7d_limit_quote_local_copy']):qbad.append((i,'limit'))
    if r.get('pass7d_gloss_quote') and not found(r['pass7d_gloss_quote'],r['pass7d_source_local_copy']):qbad.append((i,'gloss'))
    if r.get('pass7d_sanskrit_witness_quote') and not found(r['pass7d_sanskrit_witness_quote'],r['pass7d_sanskrit_witness_local_copy']):qbad.append((i,'sanskrit'))
    if r.get('quote') and r.get('quote_kind') not in ('VQ','TRANSCRIBED'):qbad.append((i,'kind'))
c('all pass7d quotes string-match their local copies; quote_kind VQ/TRANSCRIBED',not qbad,qbad)
QC=[i for i,(a,r) in A.items() if r.get('pass7c_quote_conflict')]
c('scope 1: the 7 pass7c quote/rule/filing conflicts are corrected (status corrected_in_pass7d, history kept)',len(QC)==7 and all(A[i][1].get('pass7c_quote_conflict_status')=='corrected_in_pass7d' and A[i][1].get('pass7d_history') for i in QC),QC)
c('scope 2: GRIHA_PRAVESH_NEW-002-P3C01/-P3C02 direct_activity',all(A[i][1]['source_activity_pair_support']=='direct_activity' for i in ['GRIHA_PRAVESH_NEW-002-P3C01','GRIHA_PRAVESH_NEW-002-P3C02']))
c('scope 3: SURGERY_MEDICAL-005 and -001-P3C05 prescribed_not_avoided',all(A[i][1].get('pass7d_polarity')=='prescribed_not_avoided' and 'PRESCRIBED, not avoided' in A[i][1]['interpretation'] for i in ['SURGERY_MEDICAL-005','SURGERY_MEDICAL-001-P3C05']))
c('scope 4: VIVAH-187/-188 say "the parents (mother and father)" and "even on"',all('the parents (mother and father' in A[i][1]['interpretation'] and 'even on' in A[i][1]['interpretation'] for i in ['VIVAH-187','VIVAH-188']))
JK=['JATAKARMA-004-P3C01','JATAKARMA-004-P3C02','JATAKARMA-004-P3C03']
c('scope 5: JATAKARMA-004-P3C01..03 settled (direct_activity, no unresolved reason, Sanskrit witness)',all(A[i][1]['source_activity_pair_support']=='direct_activity' and not A[i][1].get('source_activity_pair_support_unresolved_reason') and A[i][1].get('pass7d_sanskrit_witness_quote') for i in JK))
c('scope 6: J12 verification file written with no quote errors',not J['errors'] and J['counts']['clean_text_decodings_checked']==22,J['counts'])
# artifacts
prec=json.loads((P/'precedence_pass7.json').read_text());cf=json.loads((P/'conflicts_pass7.json').read_text());cf7d=json.loads((P/'conflicts_pass7d.json').read_text())
c('precedence_pass7.json / conflicts_pass7.json wording changes carry pass7d_history',sum(1 for s in prec['source_stated_precedence_statements'] if s.get('pass7d_history'))==1 and sum(1 for x in cf['conflicts'] if x.get('pass7d_history'))==1)
c('conflicts_pass7d.json record_ids exist',all(i in A for x in cf7d['conflicts']+cf7d['notes'] for i in x['record_ids']))
# derived
mat=json.loads((P/'activity_factor_matrix.json').read_text())
pg=[];miss_ids=[]
for a,v in d.items():
    t=(P/(a+'.md')).read_text()
    for r in v['rules']:
        if '### '+r['id']+'\n' not in t:miss_ids.append(r['id'])
    if 'Revision pass7d' not in t:pg.append(a)
c('59 activity pages regenerated, each lists all its records',not pg and not miss_ids and RG['pages']==len(d),dict(stale=pg,missing=miss_ids[:5]))
c('matrix rows = activities; coverage rows = activities',len(mat['rows'])==len(d)==RG['coverage_rows'] and mat['revision']=='pass7d')
c('GRIHA_PRAVESH_AFTER_TRAVEL-002 appears on travel.md only','### GRIHA_PRAVESH_AFTER_TRAVEL-002\n' in (P/'travel.md').read_text() and '### GRIHA_PRAVESH_AFTER_TRAVEL-002\n' not in (P/'griha_pravesh_after_travel.md').read_text())
# architecture
man=json.loads((P/'sources/pass7d/architecture_manifest_at_start.json').read_text())
arch_bad=[m['path'] for m in man if not (P/m['path']).exists() or hashlib.sha256((P/m['path']).read_bytes()).hexdigest()!=m['sha256']]
now=sorted(str(p.relative_to(P)) for p in (P/'architecture').rglob('*') if p.is_file())
added=sorted(set(now)-{m['path'] for m in man})
m7c=json.loads((P/'sources/pass7c/architecture_manifest_at_start.json').read_text());o7={x['path']:x['sha256'] for x in m7c};n7={x['path']:x['sha256'] for x in man}
between=dict(added=len(set(n7)-set(o7)),removed=len(set(o7)-set(n7)),changed=sum(1 for k in n7 if k in o7 and n7[k]!=o7[k]))
arch_note=('architecture/ differs from the pass7d start manifest (%d changed/removed, %d added): %s — pass7d scripts never write there (concurrent Rule Architect work)'%(len(arch_bad),len(added),(arch_bad+added)[:6])) if (arch_bad or added) else 'architecture/ identical to the pass7d start manifest (sources/pass7d/architecture_manifest_at_start.json)'
j12now=hashlib.sha256((P/'architecture/J12_DECODINGS_FOR_REVIEW.md').read_bytes()).hexdigest()
c('J12 file read-only: unchanged since j12_verify.py read it (it is not in the pass7d start manifest: added to architecture/ later by the Rule Architect)',j12now==J['j12_file_sha256'],dict(in_start_manifest='architecture/J12_DECODINGS_FOR_REVIEW.md' in n7,mtime=datetime.datetime.fromtimestamp((P/'architecture/J12_DECODINGS_FOR_REVIEW.md').stat().st_mtime).strftime('%Y-%m-%d %H:%M IST')))
# counts
def active(r):return r.get('record_type')!='source_bundle' and r.get('rule_architect_exclusion') is not True
act=[i for i,(a,r) in A.items() if active(r)]
tb=dict(collections.Counter(B[i][1].get('source_activity_pair_support') for i in act).most_common());ta=dict(collections.Counter(A[i][1].get('source_activity_pair_support') for i in act).most_common())
tagchg=[dict(id=i,before=B[i][1].get('source_activity_pair_support'),after=A[i][1].get('source_activity_pair_support')) for i in changed if B[i][1].get('source_activity_pair_support')!=A[i][1].get('source_activity_pair_support')]
fc=collections.Counter(k for i,k,o,n in AD['log'])
counts=dict(activities=len(d),activity_records=len(A),active_records=len(act),records_changed=len(changed),source_bundle_records_changed=sum(A[i][1].get('record_type')=='source_bundle' for i in changed),
  field_changes=len(AD['log']),field_changes_by_field=dict(fc.most_common()),records_moved=len(moved),factor_changes=fc.get('factor',0),pair_tag_changes=tagchg,
  active_by_tag_before=tb,active_by_tag_after=ta,artifact_wording_changes=len(AD['art']),new_conflicts=len(AD['new']),notes=len(AD['notes']),
  quote_conflicts_corrected=len(QC),jatakarma_settled=len(JK),unresolved_active_before=tb.get('unresolved',0),unresolved_active_after=ta.get('unresolved',0),
  pages_regenerated=RG['pages'],matrix_cell_changes=RG['matrix_cell_changes_vs_previous_file'],j12=J['counts'])
ok=not E
if not ok:print(json.dumps(E,ensure_ascii=False,indent=1));raise SystemExit('VALIDATION FAILED; nothing written')
W=lambda f,o:(P/f).write_text(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
V['pass7d']=dict(timestamp=STAMP,apply_timestamp=AD['STAMP'],scope='pass7d text-wins corrections of 19 records, Dharmasindhu jatakarma settlement, J12 decoding check; derived pages/matrix/coverage regenerated',
  validation_ok=ok,validation_errors=E,checks=chk,counts=counts,architecture_files_unchanged_during_pass7d=not(arch_bad or added),architecture_note=arch_note,
  architecture_between_pass7c_and_pass7d_start=dict(between,note='concurrent Rule Architect work, not this research pass'),
  resume_note='pass7d stopped at 2026-11-12 11:28 IST after writing rules.json/precedence_pass7.json/conflicts_pass7.json/conflicts_pass7d.json; on resume (2026-11-13) a dry re-run of apply7d.py from the pass7c snapshot reproduced those four files byte-for-byte, so no restore was needed and nothing was reapplied')
W('validation.json',V)
rc=[]
for i in changed:
    r=A[i][1];rc.append(dict(id=i,activity=A[i][0],activity_before=B[i][0],revision='pass7d',change_status=r['change_status'],
      field_changes={h['field']:dict(before=h['before'],after=h['after']) for h in r['pass7d_history'] if h['field'] not in('revision','change_status')},
      basis=sorted({h['basis'] for h in r['pass7d_history'] if h['field'] not in('revision','change_status')}),source_quote=r['pass7d_source_quote'],source_local_copy=r['pass7d_source_local_copy']))
CH['pass7d']=dict(timestamp=STAMP,apply_timestamp=AD['STAMP'],record_changes=rc,artifact_changes=[dict(file=f,id=k,before=o,after=n) for f,k,o,n in AD['art']],
  new_conflicts=[x['id'] for x in AD['new']],notes=[x['id'] for x in AD['notes']],j12=dict(file='j12_verification_pass7d.json',counts=J['counts']),counts=counts,
  files_written=['rules.json','precedence_pass7.json','conflicts_pass7.json','conflicts_pass7d.json','j12_verification_pass7d.json','j12_verification_pass7d.md','59 activity pages (*.md)','activity_factor_matrix.json','activity_factor_matrix.tsv','coverage_pass7.tsv (recomputed)','coverage_pass7d.tsv (new)','validation.json','changes.json','CHANGELOG.md','PASS7D_REPORT.md','sources/pass7d/*','revisions/pass7d_snapshot/'],
  architecture_edited=False,commits=False)
W('changes.json',CH)
cl=['','# Pass7d — text-wins corrections, Dharmasindhu jatakarma, J12 check (applied 2026-11-12 11:28 IST; resumed and finished %s)'%STAMP,'',
 '- Resumed after the 2026-11-12 11:28 IST stop: rules.json/precedence_pass7.json/conflicts_pass7.json/conflicts_pass7d.json were valid and matched a dry re-run of pass7d_work/apply7d.py from revisions/pass7c_snapshot byte-for-byte; nothing restored or reapplied.',
 '- %d records changed (%d field changes, history in `pass7d_history`, before values = pass7c snapshot): %s.'%(len(changed),len(AD['log']),', '.join(changed)),
 '- Quote/rule/filing conflicts corrected to the page reading (pass7c_quote_conflict_status=corrected_in_pass7d): '+', '.join(QC)+'. VIVAH-022/SIMANTONNAYANA-022/TRAVEL-011 quote "निन्द्यं" → "शुभं त्वनिष्टं सततं विवाहसीमन्तयात्रादिषु मंगलेषु।।५।।"; SIMANTONNAYANA-012 carries the Piyushadhara limit; ANNAPRASHANA-017 "संवत्सरे वा" / "वर्ष पर्यन्त" (no "after a year"); CRADLING-001-P3C01 days 32/12/16/18/10 and factor masa→event_relative_day (CRADLING-001 bundle interpretation too); GRIHA_PRAVESH_AFTER_TRAVEL-002 moved to travel (after TRAVEL-019), direct_activity, city entry by a king.',
 '- GRIHA_PRAVESH_NEW-002-P3C01/-P3C02: GE → direct_activity ("नृपतेर्नवे गृहे").',
 '- SURGERY_MEDICAL-005, -001-P3C05 (and bundle -001): 4th/9th/14th prescribed, not avoided (pass7d_polarity).',
 '- VIVAH-187/-188, SAGAI_VAGDANA-048: "the parents (mother and father)", "even on" (पित्रोर्मरणेपि). Same wording fixed in precedence_pass7.json statement and conflicts_pass7.json P7-C09 title (history kept).',
 '- JATAKARMA-004-P3C01..03 settled direct_activity from the Dharmasindhu jatakarma section (TransLiteral Marathi VQ, sources/pass7d/z80512021020_body.txt) with the Khemraj 1907 Sanskrit p.144 as TRANSCRIBED witness.',
 '- New register conflicts_pass7d.json: P7D-C01 (simanta combustion), P7D-C02 (annaprashana year), P7D-C03 (jatakarma impurity, Marathi vs Sanskrit); notes P7D-N01..N03.',
 '- J12 check (architecture/J12_DECODINGS_FOR_REVIEW.md read-only): j12_verification_pass7d.json/.md. (a) 22/22 MC clean-text decodings confirmed against corpus lord tables MC 2.1, BS 97.4–5, VVS 14.1 (p.201); differences recorded verbatim (VVS root has 27 lords, no Brahma/Abhijit; synonyms). (b) %d OCR items checked against page images: %d confirmed, %d corrected (Vidyamadhaviya 1.17 "extra चर" is in the print, not OCR), 0 still uncertain; J12 अम्बुप note amended (legible on the 1906 page itself).'%(J['counts']['ocr_items_checked'],J['counts']['ocr_confirmed'],J['counts']['ocr_corrected']),
 '- Regenerated 59 activity pages, activity_factor_matrix.json/.tsv (1 cell change: cradling/masa A→U), coverage_pass7.tsv (recomputed against the pass6 snapshot) and new coverage_pass7d.tsv.',
 '- validation_ok=%s. %s. No architecture edits. No commits. Snapshot revisions/pass7d_snapshot/. Report: PASS7D_REPORT.md.'%(ok,arch_note)]
with (P/'CHANGELOG.md').open('a') as o:o.write('\n'.join(cl)+'\n')
json.dump(dict(STAMP=STAMP,counts=counts,errors=E,arch_note=arch_note,between=between,arch_bad=arch_bad,added=added,QC=QC,changed=changed),open(P/'pass7d_work/final_data.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(dict(ok=ok,errors=E,counts={k:v for k,v in counts.items() if k not in('j12',)},arch=arch_note,between=between),ensure_ascii=False,indent=1))
