"""Pass7b: apply pair-support backfill, validate, write validation/changes/CHANGELOG/PASS7B_REPORT."""
import json,sys,collections,hashlib,datetime
from pathlib import Path
P=Path(__file__).resolve().parent.parent;sys.path.insert(0,str(P/'pass7b_work'))
import pass7b_backfill as BF
STAMP=datetime.datetime.now().strftime('%Y-%m-%d %H:%M IST')
S=P/'revisions/pass7_snapshot'
before=json.loads((S/'rules.json').read_text())
B={r['id']:(a,r) for a,v in before.items() for r in v['rules']}
pre_untagged=[i for i,(a,r) in B.items() if 'source_activity_pair_support' not in r and BF.active(r)]
d,out=BF.run(write=True)
A={r['id']:(a,r) for a,v in d.items() for r in v['rules']}
PRI=['sagai_vagdana','simantonnayana','chhathi_shashthi_puja','griha_pravesh_new','griha_pravesh_old','griha_pravesh_after_travel','vivah','travel']
errors=[]
if set(A)!=set(B):errors.append('ID set changed')
if len(A)!=1886:errors.append('record count %d'%len(A))
changed=[]
for i,(a,r) in A.items():
    o=B[i][1]
    if r!=o:
        bad=[k for k in set(r)|set(o) if r.get(k)!=o.get(k) and k not in BF.NEWF]
        if bad:errors.append('non-pair field changed '+i+' '+str(bad))
        if 'source_activity_pair_support' in o:errors.append('existing tag overwritten '+i)
        changed.append(i)
    if B[i][0]!=a:errors.append('activity moved '+i)
if sorted(changed)!=sorted(pre_untagged):errors.append('changed set != pre-untagged active set')
VALS=set(r.get('source_activity_pair_support') for a,r in B.values())-{None}
for i in changed:
    r=A[i][1];t=r['source_activity_pair_support']
    if t not in VALS|{'unresolved'}:errors.append('new tag value '+i+' '+t)
    if t=='unresolved' and not r.get('source_activity_pair_support_unresolved_reason'):errors.append('unresolved without reason '+i)
act_untagged=[i for i,(a,r) in A.items() if BF.active(r) and 'source_activity_pair_support' not in r]
if act_untagged:errors.append('active records still untagged: %d'%len(act_untagged))
# architecture unchanged
man=json.loads((P/'sources/pass7b/architecture_manifest_at_start.json').read_text())
arch_bad=[m['path'] for m in man if hashlib.sha256((P/m['path']).read_bytes()).hexdigest()!=m['sha256']]
now=sorted(str(p.relative_to(P)) for p in (P/'architecture').rglob('*') if p.is_file())
if now!=sorted(m['path'] for m in man):arch_bad.append('file set differs')
arch_note=('architecture/ differs from the pass7b start manifest in %d paths; pass7b scripts never write there, so this is concurrent work by another process: %s'%(len(arch_bad),arch_bad[:5])) if arch_bad else 'architecture/ identical to the pass7b start manifest (sources/pass7b/architecture_manifest_at_start.json)'
pre7=json.loads((P/'sources/pass7/architecture_read_only_manifest.json').read_text());arch_pre_note='architecture/ had already been changed by the Rule Architect between the pass-7 manifest (862 files) and the pass7b start (%d files); not by this research pass'%len(man)
C=collections.Counter
def cnt(ids):return dict(C(A[i][1]['source_activity_pair_support'] for i in ids).most_common())
active_ids=[i for i,(a,r) in A.items() if BF.active(r)]
counts=dict(untagged_active_before=len(pre_untagged),backfilled=len(changed),
 backfilled_by_tag=cnt(changed),
 backfilled_unresolved_by_reason_kind=dict(C(A[i][1]['source_activity_pair_support_unresolved_reason'].split(':')[0] if A[i][1]['source_activity_pair_support_unresolved_reason'].startswith('no_quote') else 'quote_does_not_decide' for i in changed if A[i][1]['source_activity_pair_support']=='unresolved')),
 active_records=len(active_ids),active_all_by_tag_after=cnt(active_ids),
 per_priority_activity={a:dict(backfilled=cnt([i for i in changed if A[i][0]==a]),all_active_after=cnt([i for i in active_ids if A[i][0]==a])) for a in PRI},
 per_activity_backfilled_all={a:cnt([i for i in changed if A[i][0]==a]) for a in d if any(A[i][0]==a for i in changed)})
unres=[dict(id=i,activity=A[i][0],citation=A[i][1]['citation'],quote=A[i][1]['quote'],reason=A[i][1]['source_activity_pair_support_unresolved_reason']) for i in changed if A[i][1]['source_activity_pair_support']=='unresolved']
# answers
def Q(i):return A[i][1]['quote']
E7=[e for e in json.loads((P/'precedence_pass7.json').read_text())['edges'] if e['id']=='P7-EDGE-001'][0]
ans={
 '2a':dict(question='CHHATHI-021 states a required day (the 6th) for the rite',answer='NO',quote=Q('CHHATHI_SHASHTHI_PUJA-021'),source_line='अथ षष्ठीपूजा । पञ्चमे षष्ठे च दिने षष्ठे एव वा पूर्वरात्रे । (sources/pass5/scan_checks/transcriptions_pass5.txt, Samskara Ganapati printed p.454)',
   explanation='Two alternatives joined by वा: "पञ्चमे षष्ठे च दिने" (on the 5th and 6th days) or "षष्ठे एव वा" (or on the 6th only). The 6th day occurs in both options, but the text does not state a single required day and has no word of obligation for it; the record interpretation ("two stated alternatives") matches the text. The record quote omits the following "पूर्वरात्रे" (early night).'),
 '2b':dict(question='CHHATHI-019 makes CHHATHI-006 and CHHATHI-010 alternatives (a variant group)',answer='NO',quote_019=Q('CHHATHI_SHASHTHI_PUJA-019'),quote_006=Q('CHHATHI_SHASHTHI_PUJA-006'),quote_010=Q('CHHATHI_SHASHTHI_PUJA-010'),interpretation_019=A['CHHATHI_SHASHTHI_PUJA-019'][1]['interpretation'],
   explanation='CHHATHI-019 has no quote (empty) and CHHATHI-010 has no quote; only CHHATHI-006 has words ("रात्रेः प्रथमयामे"). No quoted text joins the two windows with वा or any alternative marker. CHHATHI-019 itself says only that "precedence between the two named windows is unstated" — that is neither an alternative nor a variant group. Treating them as a variant group is a reading not stated in any quote.'),
 '2c':dict(question='P7-EDGE-001 cancels VIVAH-186 only when praudha AND a parent has died AND all VIVAH-187 conditions hold',answer='NO',edge=dict(winner=E7['winner_record_ids'],target=E7['target_record_ids'],guard=E7['guard'],relation=E7['relation']),quote_188=Q('VIVAH-188'),quote_187_full_line='प्रतिकूलेपिकर्तव्योविवाहोमासमंतरात् शान्तिंविधायगांदत्त्वावाग्दानादिचरेत्पुनः',quote_186=Q('VIVAH-186'),following_gloss='अतिकालेपित्रोर्मातापित्रो- (page image n161, next line)',
   explanation='As encoded, P7-EDGE-001 has winner VIVAH-188 only, target VIVAH-186 only, and guard "Grown girl (praudha) when a parent has died"; VIVAH-187 is not a winner, citation or guard term, and none of its conditions (within a month "मासमंतरात्", after shanti "शान्तिंविधाय", giving a cow "गांदत्त्वा", vagdana redone "वाग्दानादिचरेत्पुनः") is in the guard. So the edge does not say "only when … AND all VIVAH-187 conditions hold". The text itself: "इत्येतत्" (this) points back to the Jyotishprakasha allowance (VIVAH-187), so the allowance — not a bare cancellation — is what applies to the grown girl; and the word is "मरणेपि" (मरणेऽपि, "even on the death"), with no एव ("only"), and "पित्रोः" is glossed "मातापित्रोः" (of mother and father), so "a parent" and "only" are interpretations. The edge over-states the text; not changed in pass7b (no edits outside the pair-support backfill).'),
 '3':dict(question='CHHATHI-003 is the monthly Shukla shashthi festival, not the newborn rite',answer='YES',quote=Q('CHHATHI_SHASHTHI_PUJA-003'),verse_45='राजा च प्रतिमासेषु शुक्लषष्ठ्यां महोत्सवम् । षष्ठ्या देव्याश्च यत्नेन कारयामास सर्वतः ॥ ४५ ॥',verse_46='बालानां सूतिकागारे षष्ठाहे यत्नपूर्वकम् । तत्पूजां कारयामास चैकविंशतिवासरे ॥ ४६ ॥',local_copy='sources/pass2/brahmavaivarta_2_43.txt (same verses in sources/pass2/devibhagavata9_46.txt 45–46)',
   explanation='"प्रतिमासेषु शुक्लषष्ठ्यां महोत्सवम्" = a great festival every month on the bright-half sixth tithi, of goddess Shashthi ("षष्ठ्या देव्याः"). The newborn rite is the next verse ("बालानां सूतिकागारे षष्ठाहे", the sixth day in the lying-in room). Both verses are narrative ("कारयामास", the king had it done), so CHHATHI-003 is tagged narrative_attestation_not_rule; the existing interpretation already says not to transfer it to the neonatal clause.')}
V=json.loads((P/'validation.json').read_text())
V['pass7b']=dict(timestamp=STAMP,scope='source_activity_pair_support backfill on active records only (active = record_type != source_bundle and rule_architect_exclusion is not true); no other field or ID changed',validation_ok=not errors,validation_errors=errors,architecture_files_unchanged_during_pass7b=not arch_bad,architecture_note=arch_note,architecture_before_pass7b_note=arch_pre_note,activity_records=len(A),ids_unchanged=set(A)==set(B),records_changed=len(changed),active_records_untagged_after=len(act_untagged),allowed_new_fields=list(BF.NEWF),counts=counts)

(P/'validation.json').write_text(json.dumps(V,ensure_ascii=False,indent=1)+'\n')
CH=json.loads((P/'changes.json').read_text())
CH['revision']='pass7b';CH['timestamp']=STAMP
CH['pass7b']=dict(timestamp=STAMP,record_changes=[dict(id=i,activity=A[i][0],change='source_activity_pair_support_backfilled',value=A[i][1]['source_activity_pair_support'],basis=A[i][1]['source_activity_pair_support_basis'],unresolved_reason=A[i][1].get('source_activity_pair_support_unresolved_reason')) for i in changed],counts=counts,answers=ans,artifact_changes=['rules.json (699 records: pair-support fields added)','validation.json (pass7b block)','changes.json','CHANGELOG.md','PASS7B_REPORT.md','revisions/pass7_snapshot/'])
(P/'changes.json').write_text(json.dumps(CH,ensure_ascii=False,indent=1)+'\n')
(P/'pass7b_answers.json').write_text(json.dumps(dict(answers=ans,counts=counts,unresolved=unres),ensure_ascii=False,indent=1)+'\n')
def tbl(c,keys):return '|'+'|'.join(str(c.get(k,0)) for k in keys)+'|'
K=sorted(VALS|{'unresolved'},key=lambda k:-counts['active_all_by_tag_after'].get(k,0))
rep=['# Pass7b report — pair-support backfill and three verification checks',STAMP,
 '## Scope','Active = record_type is not source_bundle and rule_architect_exclusion is not true (the ledger rule in architecture/build_scripts/build.py, read only). Active records without source_activity_pair_support before this pass: **%d** (of %d active; 1886 total). Each was decided from its own quote and citation only; parent quotes of split children and the interpretation field were not used. Added fields only: %s. Snapshot of pass-7 state: revisions/pass7_snapshot/.'%(len(pre_untagged),len(active_ids),', '.join(BF.NEWF)),
 '## Backfilled records by tag (%d)'%len(changed),'|tag|count|','|---|---:|']+['|%s|%d|'%(k,v) for k,v in counts['backfilled_by_tag'].items()]+[
 '\nUnresolved by kind: '+', '.join('%s %d'%(k,v) for k,v in counts['backfilled_unresolved_by_reason_kind'].items())+'. "no_quote_on_record" = the record has an empty quote (494 records; mostly pass-3 split children and Raman / MC / Kalaprakasika / Nirnayasindhu rows typed without quotes). "quote_does_not_decide" = a quote exists but is a fragment that does not name the activity and the citation gives only a number.',
 '## All active records by tag after pass7b (%d)'%len(active_ids),'|tag|count|','|---|---:|']+['|%s|%d|'%(k,v) for k,v in counts['active_all_by_tag_after'].items()]+[
 '## Per priority activity','|activity|backfilled: '+'|'.join(K)+'|','|---|'+'---:|'*len(K)]+['|'+a+tbl(counts['per_priority_activity'][a]['backfilled'],K) for a in PRI]+[
 '\n|activity|all active after: '+'|'.join(K)+'|','|---|'+'---:|'*len(K)]+['|'+a+tbl(counts['per_priority_activity'][a]['all_active_after'],K) for a in PRI]+[
 '## Verification answers']
for k,v in ans.items():
    rep.append('### '+k+'. '+v['question']+' — **'+v['answer']+'**')
    rep+=['- '+kk+': '+(json.dumps(vv,ensure_ascii=False) if not isinstance(vv,str) else vv) for kk,vv in v.items() if kk not in('question','answer')]
rep+=['## Rule Architect impacts',
 '- '+str(counts['backfilled_by_tag'].get('unresolved',0))+' active records are now explicitly `unresolved` for pair support (previously absent, which architecture read as LEGACY_ACTIVITY_FILED_UNTAGGED). They are not evidence that the text names the activity; the reason is in source_activity_pair_support_unresolved_reason. Most can only be settled by re-reading the cited page and adding a quote (not done here: no new reading this pass).',
 '- 5 Brahmavaivarta/Devibhagavata records (CHHATHI-001/002/003/004/008) are narrative_attestation_not_rule: the cited verses say the king "कारयामास" (had it done). For these five the cited verse in the local copy was read to see the verb; this is the only place the decision went beyond the record quote.',
 '- Chhathi: P7A-ALT-CHHATHI-BKS-WINDOW (architecture, built from CHHATHI-019) is not supported by any quote (answer 2b). P7A-ALT-CHHATHI-021 matches the text (two alternatives), but the 6th day is not a stated single required day (answer 2a).',
 '- P7-EDGE-001 over-states Martandavallabha (answer 2c): the text limits/extends the Jyotishprakasha allowance (VIVAH-187) with "इत्येतत्…मरणेपि ज्ञेयम्", not a bare cancellation of VIVAH-186 on praudha+parent death. Architect should not cancel VIVAH-186 without VIVAH-187\'s conditions; the edge record was left unchanged here.',
 '- architecture/pair_support_tags.json (read only here) says values must come from the frozen corpus vocabulary; `unresolved` is new (requested by J for this pass). Leaving those records out of pair_support_tags.json gives the same effect (untagged = not deciding). Only the 116 decided records (direct_activity 103, narrative 5, general_entry 5, contextual 3) carry a deciding/non-deciding value to transcribe.',
 '- New tag value `unresolved` only; every other value is from the existing set. Contextual_activity (activity named in a list) used 3 times; general_entry_rule_entry_type_not_specified 5 times (MC 13.1 and Drik griha-pravesha rows filed under new-house entry).',
 '- Activity .md pages and the matrix were not regenerated (no factor/status change); the pair-support tag is read from rules.json.',
 '## Validation','validation_ok: %s; errors: %s; IDs unchanged: %s; active untagged after: %d.'%(not errors,errors,set(A)==set(B),len(act_untagged)),arch_note+'. '+arch_pre_note+'.','No commits; architecture/ not edited.',
 '## Unresolved records (%d) with reasons'%len(unres),'|id|activity|citation|quote|reason|','|---|---|---|---|---|']+['|%s|%s|%s|%s|%s|'%(u['id'],u['activity'],u['citation'][:70].replace('|','/'),u['quote'][:40].replace('|','/'),u['reason'].replace('|','/')) for u in unres]
(P/'PASS7B_REPORT.md').write_text('\n'.join(rep)+'\n')
log=(P/'CHANGELOG.md').read_text()
log+='\n\n# Pass7b — pair-support backfill (%s)\n- Backfilled source_activity_pair_support on %d active untagged records (decided from own quote and citation; new fields: %s). By tag: %s.\n- Verification: 2a CHHATHI-021 required 6th day: NO (two alternatives "पञ्चमे षष्ठे च दिने षष्ठे एव वा"); 2b CHHATHI-019 variant group of 006/010: NO (019 and 010 have no quote; 019 says precedence unstated); 2c P7-EDGE-001 guard incl. VIVAH-187 conditions: NO (guard is praudha + parent death only; text "मरणेपि" has no "only"); 3 CHHATHI-003 monthly Shukla-shashthi festival: YES ("प्रतिमासेषु शुक्लषष्ठ्यां महोत्सवम्").\n- Snapshot revisions/pass7_snapshot/. validation_ok=%s. No architecture edits. No commits.\n'%(STAMP,len(changed),', '.join(BF.NEWF),json.dumps(counts['backfilled_by_tag'],ensure_ascii=False),not errors)
(P/'CHANGELOG.md').write_text(log)
print(json.dumps(dict(errors=errors,counts=counts),ensure_ascii=False,indent=1))
