"""Regenerate pass4 research artifacts only. Architecture is strictly read-only."""
from pathlib import Path
import json,csv,copy,collections,hashlib,datetime
import pass4_update as U
P=Path(__file__).resolve().parent;D,R,B=U.D,U.R,U.BASE;Q=P/'revisions/pass3_snapshot'
STAMP=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5,minutes=30))).strftime('%Y-%m-%d %H:%M IST')
def load(f):return json.loads((Q/f).read_text())
def put(f,d):(P/f).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def text(f,s):(P/f).write_text(s)
def tsv(f,h,rows):
 with (P/f).open('w') as o:w=csv.writer(o,delimiter='\t');w.writerow(h);w.writerows(rows)
blocksrc=json.loads((P/'sources/pass4/frozen_PRIORITY_BLOCKERS.json').read_text())
# Exact listed-question closures, not full-activity certificates.
RESOLVED={
 'SIMANTONNAYANA-007-C03':('Missed Raman5/7-month schedule targets only month clause, with before-delivery boundary; Shankha attribution retained.',['SIMANTONNAYANA-007-C01']),
 'SIMANTONNAYANA-010-P3C03':('Dharmasindhu postpartum/holding-putra branch targets ordinary before-birth limit, not every muhurta factor.',['SIMANTONNAYANA-010-P3C02']),
 'GRIHA_PRAVESH_NEW-007-C03':('Split into movable-ban and Taurus-navamsha exception; exact same-source target linked. Other factors not cancelled.',U.GPNAV),
 'VIVAH-010-P3C02':('Authority-qualified Pausha/Capricorn exception targets Raman’s other-month rejection only.',[U.VRNEG]),
 'VIVAH-010-P3C03':('Authority-qualified Chaitra/Aries exception targets Raman’s other-month rejection only.',[U.VRNEG])}
# All source conditions remain visible, including unknown actor/calendar/definition parameters.
for aid in U.PRIORITY:
 for r in D[aid]['rules']:
  if 'pass4_scope' not in r:continue
  c=r['pass4_scope'];c['review_boundary']=r['citation']+'; applicable chapter passage, not proof of silence throughout all Hindu literature'
  c['actor_eligibility']='As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test'
  c['family_or_lineage_selection']='Source-dependent; no automatic winner across schools or quoted authorities'
  c['condition_completeness']='NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained'
  c['exception_targeting']='Only explicit edge targets/clause selectors may be weakened; no blanket target expansion'
# Priority source/activity profiles.
profiles=[]
for aid in U.PRIORITY:
 groups={}
 for r in D[aid]['rules']:
  if r.get('record_type')=='source_bundle':continue
  c=r['pass4_scope'];k=c['source_profile_id']
  if k not in groups:groups[k]=dict(id=k,source_class=r['source_class'],source_work=r['source_work'],edition=r.get('edition','U'),url=r['url'],record_ids=[],complete=False,precedence_across_other_profiles='UNSTATED unless separately cited by an explicit nibandha edge')
  groups[k]['record_ids'].append(r['id'])
 ids={r['id'] for r in D[aid]['rules']}
 profiles.append(dict(activity=aid,order=U.PRIORITY.index(aid)+1,source_profiles=list(groups.values()),scope_contracts=[dict(record_id=r['id'],**r['pass4_scope']) for r in D[aid]['rules'] if r.get('pass4_scope')],exception_precedence_edge_ids=[e['id'] for e in U.EDGES if ids.intersection(e['winner_record_ids']+e['target_record_ids'])],complete_set_of_conditions_certified=False,completeness_certificate=None,unknown_is_permission=False))
put('application_scope_pass4.json',{'revision':'pass4','profiles':profiles,'policy':'All conditions indexed per source, but no full activity completion certificate. Do not union profiles or assign source precedence by date, class or specificity without a cited edge.'})
put('precedence_pass4.json',{'revision':'pass4','edges':U.EDGES,'policy':'Edges are research readings with exact targets/selectors, not automatic AST rules. UNSTATED does not mean unrestricted permission. Family-only/unverified guards require further work.'})
# Source-local glossary, not silently transplanted to other works.
glossary={'dhruva':['Rohini','Uttara Phalguni','Uttara Ashadha','Uttara Bhadrapada'],'chara':['Swati','Punarvasu','Shravana','Dhanishtha','Shatabhisha'],'ugra':['Purva Phalguni','Purva Ashadha','Purva Bhadrapada','Bharani','Magha'],'mishra':['Vishakha','Krittika'],'kshipra':['Hasta','Ashvini','Pushya','Abhijit'],'mridu':['Mrigashira','Revati','Chitra','Anuradha'],'tikshna':['Mula','Jyeshtha','Ardra','Ashlesha']}
put('star_class_bindings_pass4.json',{'revision':'pass4','source_class':'jyotisha','text_type':'source_local_glossary','citation':'MC2.2–8 typed Sanskrit Wikisource','edition':U.SRC['MC']['edition'],'url':U.SRC['MC']['url'],'quote_kind':'Interp.','groups':glossary,'scope':'MC only. Associated weekdays/planets not nakshatra members. Abhijit angular span remains undefined here. Cross-reference vedha/authority guards remain separate.','implementation_status':'Research glossary supplied; no architecture adapter edited/implemented.'})
# Map every frozen blocker, including11 implementation items in addition to599 research items.
res=[]
for b in blocksrc['blockers']:
 aid=b['activity_id'];level=b['level'];baseids=b.get('record_ids',[]);f=b['factor']
 candidate=baseids[:] if level!='FACTOR_COMPLETION' else [r['id'] for r in D[aid]['rules'] if r['factor']==f and r.get('record_type') not in ['source_bundle','source_index']]
 evidence=set(candidate)
 for e in U.EDGES:
  if set(baseids)&set(e['winner_record_ids']+e['target_record_ids']):evidence.update(e['citation_record_ids']);evidence.update(e['winner_record_ids']);evidence.update(e['target_record_ids'])
 for rid in baseids:
  evidence.update(R[rid].get('split_children',[]))
 if level=='RECORD_COMPLETION' and len(baseids)==1 and baseids[0] in RESOLVED:
  status='resolved';why,extra=RESOLVED[baseids[0]];evidence.update(extra)
 elif baseids==['SIMANTONNAYANA-008']:status='partial';evidence.add(U.SI_RANK);why='Month-over-combustion is explicit in Raman; no separately indexed negative Raman combustion predicate/threshold is supplied as an exact target. Category waiver known, target-node closure remains partial.'
 elif baseids==['GRIHA_PRAVESH_AFTER_TRAVEL-002']:status='partial';evidence.add(U.TSAME);why='Same-day royal shula waiver and entry-time priority explicit, but a verified MC-specific atomic yogini target is not yet indexed. Do not silently target the unidentified secondary yogini model.'
 elif level=='IMPLEMENTATION':status='partial';why='Source-local MC glossary and evidence supplied, but engine/name adapters and remaining cross-reference guards are not implemented; architecture untouched.'
 elif not candidate or all(R[i].get('status')=='W' for i in candidate):status='not found';why='No verified applicable primary activity/factor evidence found in the targeted reviewed passages/index. This is a bounded search outcome, NOT a claim no such rule exists anywhere.'
 elif level=='RECORD_COMPLETION' and set(b['missing_categories']) <= {'precedence','tradition_binding','exception_target','endpoint'} and all(R[i].get('pass4_scope',{}).get('pass4_review')=='selected_source_passages_re_read' for i in baseids):
  status='unstated in the sources';why='Within the cited reviewed passage, no additional hierarchy/target list or computational endpoint convention answering the remaining questions is stated. Source binding is known; silence is not cancellation. This does NOT claim whole-text or whole-tradition silence.'
 else:status='partial';why='Cited conditions/guards or retained evidence exist, but full scope, parameter definitions, endpoints or cross-source precedence are not established. See record contracts and exact edge selectors.'
 res.append(dict(blocker_id=b['id'],activity=aid,level=level,classification=b['classification'],status=status,evidence_record_ids=sorted(evidence),new_evidence_record_ids=sorted(i for i in evidence if i not in B),cited_precedence_edge_ids=[e['id'] for e in U.EDGES if set(evidence)&set(e['citation_record_ids'])],reason=why,original_missing_categories=b['missing_categories'],remaining_categories=[] if status=='resolved' else sorted(set(b['missing_categories'])),resolution_scope='listed_source_questions_only_NOT_full_activity',full_activity_certificate=None,source_silence_boundary=[R[i]['citation'] for i in baseids if R[i].get('pass4_scope',{}).get('pass4_review')=='selected_source_passages_re_read']))
byact={a:dict(collections.Counter(x['status'] for x in res if x['activity']==a and x['classification']=='RESEARCH_EVIDENCE_MISSING')) for a in U.PRIORITY}
for d in byact.values():
 for s in ['resolved','partial','unstated in the sources','not found']:d.setdefault(s,0)
summary={'research_items':599,'implementation_items':11,'total_items':610,'by_activity_research_only':byact,'research_status_counts':dict(collections.Counter(x['status'] for x in res if x['classification']=='RESEARCH_EVIDENCE_MISSING')),'implementation_status_counts':dict(collections.Counter(x['status'] for x in res if x['classification']=='IMPLEMENTATION_MISSING'))}
put('blocker_resolution_pass4.json',{'revision':'pass4','timestamp':STAMP,'input_version':blocksrc['version'],'input_path':'architecture/PRIORITY_BLOCKERS.json (read only; frozen copy in sources/pass4)','summary':summary,'resolutions':res,'policy':'Resolved means the listed bounded source questions were addressed, not that a complete classifier now exists. not found is limited to inspected passages; unstated is limited to the named reviewed passage.'})
tsv('blocker_resolution_pass4.tsv',['blocker_id','activity','level','classification','status','evidence_record_ids','reason'],[[r['blocker_id'],r['activity'],r['level'],r['classification'],r['status'],','.join(r['evidence_record_ids']),r['reason']] for r in res])
bmd=['# Blocker resolution — pass4',STAMP,'The input contains599 research blockers plus11 implementation items (610 total). No architecture files edited. Status counts below exclude implementation items. Resolved is a bounded source-question closure, never a full activity certificate.','|Activity|Resolved|Partial|Unstated in reviewed sources|Not found|','|---|---:|---:|---:|---:|']
for a,c in byact.items():bmd.append('|'+a+'|'+ '|'.join(str(c[k]) for k in ['resolved','partial','unstated in the sources','not found'])+'|')
for x in res:bmd+=['\n## '+x['blocker_id'],'Status: **'+x['status']+'**; '+x['classification'],x['reason'],'Evidence: '+(', '.join(x['evidence_record_ids']) or 'NONE FOUND in bounded search'),'Remaining: '+', '.join(x['remaining_categories'])]
text('blocker_resolution_pass4.md','\n\n'.join(bmd)+'\n')
# Derived matrices are evidence presence, not approval.
mat=load('activity_factor_matrix.json');fs=mat['factors'][:]
for r in R.values():
 if r['factor'] not in fs:fs.append(r['factor'])
rows=[];coverage=[]
for aid,a in D.items():
 rr=[r for r in a['rules'] if r.get('record_type') not in ['source_bundle','source_index']];row={'activity':aid}
 for f in fs:
  found=[r for r in rr if r['factor']==f];row[f]='A' if any(r['status'] in ['P','T'] for r in found) else 'O' if found else 'U'
 rows.append(row);coverage.append([aid,len(a['rules']),sum(r['id'] not in B for r in a['rules']),sum(r['id'] in B and r!=B[r['id']] for r in a['rules']),','.join(f for f in fs if row[f]=='U')])
mat.update(revision='pass4',factors=fs,rows=rows);put('activity_factor_matrix.json',mat);tsv('activity_factor_matrix.tsv',['activity']+fs,[[x['activity']]+[x[f] for f in fs] for x in rows]);tsv('coverage_pass4.tsv',['activity','records','new_records','changed_existing','missing_factors'],coverage)
coll=load('collation_register.json')
for c in coll['cells']:
 new=[r for r in D[c['activity']]['rules'] if r['id'] in U.NEW and r.get('witness')==c['witness'] and r['status'] in ['P','T']]
 ids=set(c['verified_record_ids'])|{r['id'] for r in new};c['verified_record_ids']=sorted(ids);c['scan_verified_record_ids']=sorted(i for i in ids if R[i]['status']=='T');c['typed_witness_record_ids']=sorted(i for i in ids if R[i]['status']=='P')
 if ids:c['status']='selected_passage_verified_NOT_full_collation'
coll.update(revision='pass4',verified_work_activity_cells=sum(bool(c['verified_record_ids']) for c in coll['cells']),scan_supported_work_activity_cells=sum(bool(c['scan_verified_record_ids']) for c in coll['cells']))
put('collation_register.json',coll);tsv('collation_register.tsv',['activity','witness','status','verified_record_ids'],[[c['activity'],c['witness'],c['status'],','.join(c['verified_record_ids'])] for c in coll['cells']])
scope=load('source_scope_register.json');scope['revision']='pass4';scope['pass4_note']='Targeted scope/precedence readings only; no additional whole-text completion claimed.';put('source_scope_register.json',scope);tsv('source_scope_register.tsv',['text','source_class','text_type','status','url','note'],[[s.get(k,'') for k in ['text','source_class','text_type','status','url','note']] for s in scope['sources']])
# Preserve earlier regional/window evidence unchanged, but regenerate readable renderings.
for base,key in [('regional_profiles','profiles'),('window_algorithms','records')]:
 obj=load(base+'.json');obj['pass4_application_note']='No new automatic regional default or window precedence inferred. Read application_scope_pass4.json and precedence_pass4.json; earlier profiles remain partial.';put(base+'.json',obj)
 text(base+'.md','# '+base.replace('_',' ').title()+' — pass4 rendering\n\n'+obj['pass4_application_note']+'\n\n'+'\n\n'.join('## '+r['id']+'\n\n```json\n'+json.dumps(r,ensure_ascii=False,indent=2)+'\n```' for r in obj[key])+'\n')
# New unresolved differences; earlier conflict registers untouched.
cf=[dict(id='P4-C01',status='UNRESOLVED',title='Dharmasindhu simanta once-only versus Katyayana every pregnancy',record_ids=[U.DSFIRST,U.DSEACH],note='Adjacent attributed branches, not a resolved universal frequency rule.'),dict(id='P4-C02',status='UNRESOLVED',title='Ganapati short-journey factor stack versus Raman ordinary-short-journey exemption',record_ids=[U.TSHORT,'TRAVEL-014'],note='Different definitions of short/ordinary; no yojana threshold imported into Raman. Source-local profiles remain separate.'),dict(id='P4-C03',status='UNRESOLVED',title='Ganapati old-house22.5 versus rebuilt purva-apurva22.23 lists',record_ids=['GRIHA_PRAVESH_OLD-006',U.GPO],note='Subtype distinction recorded; no proof later list supersedes earlier list, no union/intersection imposed.'),dict(id='P4-C04',status='UNRESOLVED',title='Ganapati house-facing Purna group versus explicit amavasya ban',record_ids=[U.GPDH,'GRIHA_PRAVESH_NEW-021'],note='Overlap remains unstated in reviewed verses; no generic positive-over-negative hierarchy invented.'),dict(id='P4-C05',status='UNRESOLVED',title='Nirnayasindhu solar-month framing versus Raman lunar-month framing',record_ids=[U.VNSM,U.VRNEG],note='Nibandha’s concluding solar-month note and Raman’s explicit lunar framing retained; no shared enum without month-system discriminator.'),dict(id='P4-C06',status='UNRESOLVED',title='Godhuli general exemption versus specific restrictions remains a source-profile issue',record_ids=['VIVAH-009',U.VGO,U.VGOT,U.VGOW],note='Piyushadhara explicitly argues specific-over-general locally. This does not erase the earlier conflict or create agreement across all godhuli witnesses.' )]
put('conflicts_pass4.json',{'revision':'pass4','conflicts':cf,'prior_registers_unchanged':True,'quotation_policy':'No synthetic source quotes. Exact short quotes and Interp. passages remain in evidence records.'})
text('conflicts_pass4.md','# Pass4 unresolved conflicts / profile differences\n\n'+'\n\n'.join('## '+c['id']+' '+c['title']+'\n\n'+c['status']+' — '+c['note']+'\n\n'+', '.join(c['record_ids']) for c in cf)+'\n')
# Lossless current rules and source/edition register.
put('rules.json',D);eds={}
for r in R.values():
 k=tuple(r.get(x,'U') for x in ['source_work','source_class','text_type','edition','url'])
 if k not in eds:eds[k]={x:r.get(x,'U') for x in ['source_work','source_class','text_type','edition','url']};eds[k]['record_ids']=[]
 eds[k]['record_ids'].append(r['id'])
put('source_editions_pass4.json',{'revision':'pass4','witnesses':list(eds.values()),'note':'Unknown print details U; claimed typed editions are not independent scan verification.'})
text('source_editions_pass4.md','# Source/edition index — pass4\n\n'+'\n\n'.join('## '+x['source_work']+'\n\n'+x['source_class']+' / '+x['text_type']+'\n\n'+x['edition']+'\n\n'+x['url']+'\n\n'+', '.join(x['record_ids']) for x in eds.values())+'\n')
for aid,a in D.items():
 lines=['# '+a['title'],a['scope'],'Revision pass4. P=typed witness, T=visually checked scan, W=secondary/unverified. VQ/TRANSCRIBED are literal short quotations; Interp. is our reading. No full classifier certificate.']
 if aid in U.PRIORITY:lines+=['## Applicability / exceptions / precedence','See application_scope_pass4.json, precedence_pass4.json and blocker_resolution_pass4.json. All unprovided endpoints/guards remain unknown. Source-local exceptions do not establish cross-book priority.']
 for r in a['rules']:
  lines+=['\n### '+r['id'],'- Factor/status/class: `'+r['factor']+'` / `'+r['status']+'` / `'+r['source_class']+'`','- Record/atomicity: '+r.get('record_type','U')+' / '+r.get('atomicity','U'),'- Revision/change: '+r.get('revision','U')+' / '+r.get('change_status','U'),'- [Interp.] '+r['interpretation'],'- Citation: '+r['citation'],'- Edition: '+r.get('edition','U'),'- URL: '+r['url']]
  if r.get('quote'):lines+=['- ['+r['quote_kind']+'] “'+r['quote']+'”']
  for k in ['split_from','supersedes','split_children','condition_context','source_class_mapping_note','verification_scope','execution_status','safety_scope']:
   if r.get(k):lines+=['- '+k+': '+str(r[k])]
  if r.get('pass4_scope'):lines+=['- Scope contract:\n```json\n'+json.dumps(r['pass4_scope'],ensure_ascii=False,indent=2)+'\n```']
 row=next(x for x in rows if x['activity']==aid);lines+=['\n## Unindexed factors',', '.join(f for f in fs if row[f]=='U')+'; absence is not permission.']
 text(aid+'.md','\n\n'.join(lines)+'\n')
# Exact record event delta with before/after values.
changes=[]
for aid,a in D.items():
 for r in a['rules']:
  old=B.get(r['id'])
  if old==r:continue
  ks=sorted(k for k in set(r)|set(old or {}) if (old or {}).get(k)!=r.get(k))
  changes.append(dict(id=r['id'],activity=aid,revision='pass4',change_status=r['change_status'],change_kinds=['split_child' if r.get('split_from_revision')=='pass3' else 'new_evidence' if old is None else 'scope_or_interpretation_changed'],changed_fields=ks,split_from=r.get('split_from'),supersedes=r.get('supersedes'),reason=' '.join(U.REASONS[r['id']]),field_changes={k:{'before':(old or {}).get(k),'after':r.get(k)} for k in ks}))
ch=load('changes.json');ch['record_changes']+=changes;ch.update(revision='pass4',timestamp=STAMP,pass4={'timestamp':STAMP,'record_changes':changes,'artifact_changes':['application_scope_pass4','precedence_pass4','blocker_resolution_pass4','star_class_bindings_pass4','conflicts_pass4','all derived corpus files'],'architecture_edited':False});put('changes.json',ch)
counts=dict(activities=len(D),activity_records=len(R),pass3_baseline_records=len(B),existing_ids_retained=len(set(B)&set(R)),new_evidence_records=len(U.NEW),new_split_children=sum(r.get('split_from_revision')=='pass3' for r in R.values()),new_records=len(R)-len(B),changed_existing_records=sum(i in B and r!=B[i] for i,r in R.items()),record_change_events_pass4=len(changes),source_bundle_parents_total=sum(r.get('record_type')=='source_bundle' for r in R.values()),precedence_exception_edges=len(U.EDGES),source_activity_cells=coll['verified_work_activity_cells'],scan_supported_source_activity_cells=coll['scan_supported_work_activity_cells'],full_activity_certificates=0,blocker_summary=summary)
# Schema/reference validation plus read-only architecture checksum check.
errors=[]
if set(B)-set(R):errors.append('stable IDs lost')
if len(R)!=sum(len(a['rules']) for a in D.values()):errors.append('duplicate rule IDs')
for r in R.values():
 if r['source_class'] not in ['shruti','smriti','purana','jyotisha','nibandha','custom']:errors.append(r['id']+' source_class')
 if r.get('quote_kind') not in ['VQ','TRANSCRIBED','Interp.']:errors.append(r['id']+' quote_kind')
 for x in r.get('split_children',[]):
  if x not in R:errors.append('split missing '+x)
 if r.get('scan_image') and not (P/r['scan_image']).exists():errors.append('scan missing '+r['id'])
for e in U.EDGES:
 for i in e['winner_record_ids']+e['target_record_ids']+e['citation_record_ids']:
  if i not in R:errors.append('edge ref '+i)
for x in res:
 for i in x['evidence_record_ids']:
  if i not in R:errors.append('blocker ref '+i)
if len(res)!=610 or len({x['blocker_id'] for x in res})!=610:errors.append('blocker count')
arch=json.loads((P/'sources/pass4/architecture_read_only_manifest.json').read_text());same=all(hashlib.sha256((P/x['path']).read_bytes()).hexdigest()==x['sha256'] for x in arch['files_read_not_edited'])
if not same:errors.append('architecture blocker input changed concurrently; rebase needed')
put('validation.json',dict(counts,validation_ok=not errors,validation_errors=errors,architecture_blocker_files_unchanged=same,scope='Research schema/link integrity; not a production classifier or proof of philological completeness.'))
# Overview: shared general rules and earlier conflicts kept verbatim; no stale pass3 summary.
prior=(Q/'corpus.md').read_text();g=prior[prior.index('## General/shared rules'):prior.index('## Master activity')];h=prior[prior.index('## Earlier conflicts'):prior.index('## Pass3 conflicts')]
intro=['# Muhurta activity corpus — pass4',STAMP,'Targeted research, not a complete classifier. All1173 pass3 IDs retained; architecture untouched. Primary scope/exception/precedence findings are separate from implementation.','## Current counts','```json',json.dumps(counts,ensure_ascii=False,indent=2),'```','## Main targeted findings','-Sagai: MC6.10 kanya-varana differs from6.11 vara-vriti; auspicious-day/performer clause belongs to groom selection. Modern ring engagement equivalence remains unverified.','-Simanta: source-specific month, first/every-pregnancy and hardship/postpartum branches preserved;6/8/12 omitted-ghatika anchor remains unstated. Raman month-over-combustion is explicit and limited.','-Chhathi: neonatal sixth/seventh-night family custom differs from monthly lunar Shashthi and fifth-day Jivanti. Paddhati first-yama and quoted pradosha priority is unstated; no invented planetary cancellations.','-House entry: new/old/rebuilt/return/emergency branches separate. Asta waiver does not silently remove roof/door/Vastu or all tithi rules. Taurus-navamsha Raman exception is distinct from Ganapati good-navamsa/upachaya exception.','-Vivah: exact Venus6/Mars8/Moon6/8 targets linked. Piyushadhara explicitly argues specific-over-general for godhuli; other sources not forced to agree. Nirnayasindhu’s historical category/school month hierarchy remains scoped to that discussion.','-Travel: urgent parigha exception PRESERVES Disha Shool; royal same-day entry/departure has a separately stated waiver and entry-time priority. Ganapati supplies independent Shool remedies and distance classes; Raman’s ordinary short trip is not automatically12yojanas.','## Blocker status by activity','Counts below cover599 research items.11 implementation items are separately partial. Resolved means the listed source questions, not full activity closure.','|Activity|Resolved|Partial|Unstated|Not found|','|---|---:|---:|---:|---:|']
intro+=['|'+a+'|'+'|'.join(str(c[k]) for k in ['resolved','partial','unstated in the sources','not found'])+'|' for a,c in byact.items()]
intro+=['## Applicability / apavada / precedence deliverables','[application_scope_pass4.json](application_scope_pass4.json); [precedence_pass4.json](precedence_pass4.json); [blocker_resolution_pass4.md](blocker_resolution_pass4.md) and JSON/TSV. No source silence is treated as approval. Numeric windows and operational tradition binding remain unknown unless separately cited.',g,'## Master activity × factor matrix','Evidence presence only: A=typed/scan; O=secondary; U=unindexed, not permission.','|Activity|'+'|'.join(fs)+'|','|---|'+'|'.join('---' for _ in fs)+'|']
intro+=['|'+r['activity']+'|'+'|'.join(r[f] for f in fs)+'|' for r in rows]
intro +=[h,'## Current source/edition list','See source_editions_pass4.md/.json. Typed print claims remain unverified where stated; source_class and exact chapter/verse retained for every record.','## Conflicts','Earlier C01–C19, conflicts_pass2 and conflicts_pass3 are unchanged/unresolved. Additional differences in conflicts_pass4.md/.json remain unresolved. A commentator’s source-local hierarchy is not cross-source reconciliation.','## Gaps','No full activity certificates. Most of354 source/activity cells remain without a selected direct passage; every covered cell is still partial. Expanded Veda/Grhya/Smriti/Purana/Agama/nibandha work is not exhausted. Calendar day/yama boundaries, strengths, source-local class/vedha bindings and unknown applicability parameters must not be guessed. Regional presets/windows remain partial; no geographic defaults inferred.','## Rebuild / migration','Use python3 finalize_pass4.py. Do not rerun older builders. changes.json → pass4.record_changes is the exact delta. Three newly split parents are non-executable; nested source-bundle links now occur. architecture/ was read only, no commits, no prohibited astrological code. Source quotations do not become MIT-licensed code.']
text('corpus.md','\n\n'.join(intro)+'\n')
report=['# Pass4 report',STAMP,'```json',json.dumps(counts,ensure_ascii=False,indent=2),'```','## Rule Architect impacts','-Exact frozen input:599 research +11 implementation =610 mapped IDs. Input files unchanged. Every blocker maps status/evidence IDs, with bounded meaning of not found/unstated.','-All1173 old IDs retained. New IDs append;10 split children use-P4Cnn. Newly non-executable parents: SIMANTONNAYANA-011, GRIHA_PRAVESH_NEW-007-C03, VIVAH-003-C04. Nested source-bundle traversal required.','-Do not clear full-activity blockers from a resolved local source-question row. Full certificates remain NULL. Implementation adapters remain partial and were not edited.','-TRAVEL-004-P3C02 corrected: urgent parigha crossing retains shula exclusion, not a shula waiver. Same-day royal waiver is a DIFFERENT guarded branch.','-Only edge target selectors may be cancelled. Moon cancellation does not remove lagna-lord clause; Venus6 exception does not automatically include combustion.','-Ganapati claimed1910 typed and1885 scan remain distinct; Piyushadhara/Pitambara layers must remain distinguishable. Historical category prescriptions are source evidence, not operational caste recommendations.','-Application contracts are evidence strings/guards, not production AST or astronomical endpoint algorithms. source_excerpt_evidence and scoped_lookup_evidence types explicitly prevent unresolved/composite readings being falsely certified atomic.','## Remaining work','No full activity classified. Source-local silence is bounded to reviewed passages, not all texts. Unread witnesses/ambiguous endpoints, strength thresholds, star-cross-reference guards and conflicting authority interpretations remain open. Regional presets unchanged/partial;18 window witnesses retained.']
text('PASS4_REPORT.md','\n\n'.join(report)+'\n')
log=(Q/'CHANGELOG.md').read_text()+'\n\n# Pass4 — '+STAMP+'\n\n'+json.dumps(counts,ensure_ascii=False,indent=2)+'\n\n'
for c in changes:log+='- `'+c['id']+'` ['+c['change_status']+']; '+('split_from='+c['split_from']+'; ' if c['split_from'] else '')+'fields: '+', '.join(c['changed_fields'])+'; '+c['reason']+'\n'
log+='\n610 blocker mappings and25 source-local exception/precedence edges added. No architecture edits. Every record field delta is in changes.json → pass4.record_changes.\n';text('CHANGELOG.md',log)
# Cite short pass4 source excerpts separately for audit; no long publisher English copied.
put('sources/pass4/reading_log.json',{'revision':'pass4','timestamp':STAMP,'typed_urls':[{'url':s['url'],'work':s['source_work'],'edition':s['edition']} for s in U.SRC.values() if s['source_work']!=U.SRC['RP']['source_work'] and s['source_work']!=U.SRC['PC']['source_work']],'additional_urls':['https://www.transliteral.org/pages/z80512015706/view','https://www.transliteral.org/pages/z130731000521/view','https://www.satsangdhara.net/brahmaV/adhyaya-02-43.htm','https://www.drikpanchang.com/shubh-dates/sanskara/shashthi-puja/shashthi-puja-dates.html?lang=hi','https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22','https://vedicpupil.in/library/books/muhurta-ganapati/chapter-20?page=4'],'scan_readings':{'Piyushadhara_Pitambara':[471,472,473],'Raman':[24,62,63,94,95,129]},'short_quote_records':[{'id':i,'citation':R[i]['citation'],'quote':R[i].get('quote',''),'quote_kind':R[i]['quote_kind']} for i in U.NEW],'limits':'Selected targeted passages; no full354-cell or full-primary-literature completion claim.'})
# Current inventory excludes architect-owned files and frozen history copies.
sourcefiles=sorted(p for p in (P/'sources').rglob('*') if p.is_file() and '__pycache__' not in p.parts)
tsv('sources_sha256.tsv',['path','bytes','sha256'],[[str(p.relative_to(P)),p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest()] for p in sourcefiles])
files=sorted(p for p in P.rglob('*') if p.is_file() and not set(['__pycache__','architecture','architecture_pass1_backup_20261107','revisions']).intersection(p.relative_to(P).parts) and p.name!='file_inventory.tsv')
tsv('file_inventory.tsv',['path','bytes','sha256'],[[str(p.relative_to(P)),p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest()] for p in files])
print(json.dumps(dict(counts,validation_errors=errors,architecture_unchanged=same),indent=2))
if errors:raise SystemExit(1)
