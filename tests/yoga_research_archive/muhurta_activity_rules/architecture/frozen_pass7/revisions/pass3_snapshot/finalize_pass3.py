"""Pass3 successor. Rebuild only research artifacts from frozen pass2 + explicit pass3 deltas.
Never imports pass1/pass2 builders; never writes architecture/, a repository, or an app.
"""
from pathlib import Path
import json,copy,collections,csv,hashlib,datetime,re
import pass3_update as U
P=Path(__file__).resolve().parent
D,R,BASE=U.D,U.R,U.BASE
STAMP=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5,minutes=30))).strftime('%Y-%m-%d %H:%M IST')
def load(f):return json.loads((P/'revisions/pass2_snapshot'/f).read_text())
def put(f,d): (P/f).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def text(f,s):(P/f).write_text(s)
def tsv(f,headers,rows):
 with (P/f).open('w') as h:
  w=csv.writer(h,delimiter='\t');w.writerow(headers);w.writerows(rows)
changes=[]
for aid,a in D.items():
 for r in a['rules']:
  old=BASE.get(r['id'])
  if old==r:continue
  fields=sorted(k for k in set(r)|set(old or {}) if (old or {}).get(k)!=r.get(k))
  changes.append(dict(id=r['id'],activity=aid,revision='pass3',change_status=r.get('change_status'),change_kinds=['split_child' if r.get('split_from_revision')=='pass2' else 'new_evidence' if old is None else 'changed_existing'],changed_fields=fields,old_status=old.get('status') if old else None,new_status=r['status'],split_from=r.get('split_from'),supersedes=r.get('supersedes'),reason=' '.join(U.REASONS[r['id']]),field_changes={k:{'before':(old or {}).get(k),'after':r.get(k)} for k in fields}))
# Activity-factor coverage describes evidence presence, NEVER executable approval.
mat=load('activity_factor_matrix.json'); factors=mat['factors'][:]
for r in R.values():
 if r['factor'] not in factors:factors.append(r['factor'])
rows=[];cov=[]
for aid,a in D.items():
 usable=[r for r in a['rules'] if r.get('record_type') not in ['source_bundle','source_index']]
 row={'activity':aid}
 for f in factors:
  rr=[r for r in usable if r['factor']==f]
  row[f]='A' if any(r['status'] in ['P','T'] for r in rr) else 'O' if rr else 'U'
 rows.append(row)
 counts=collections.Counter(r['status'] for r in a['rules'])
 cov.append([aid,len(a['rules']),sum(r['id'] not in BASE for r in a['rules']),sum(r['id'] in BASE and r!=BASE[r['id']] for r in a['rules']),counts['P'],counts['T'],counts['W'],sum(row[f]=='A' for f in factors),len(factors),','.join(f for f in factors if row[f]=='U')])
mat.update(revision='pass3',factors=factors,rows=rows,legend={'A':'at least one typed/scan evidence assertion; not complete, agreed, regional default or executable permission','O':'secondary/preliminary evidence only','U':'no indexed activity-specific assertion; NOT permission'},shared_window_profiles_separate=True)
put('activity_factor_matrix.json',mat);tsv('activity_factor_matrix.tsv',['activity']+factors,[[r['activity']]+[r[f] for f in factors] for r in rows]);tsv('coverage_pass3.tsv',['activity','records','new_records','changed_existing','P','T','W','verified_factors','total_factors','missing_factors'],cov)
# Preserve all 354 cells and candidate leads; count selected directly read passages only.
coll=load('collation_register.json')
for c in coll['cells']:
 aid,w=c['activity'],c['witness'];ids=set(c['verified_record_ids'])
 new=[r for r in D[aid]['rules'] if r.get('witness')==w and r['status'] in ['P','T'] and r.get('source_activity_pair_support')=='direct_activity' and r.get('record_type') not in ['source_bundle','source_index'] and r.get('execution_status')!='unverified_textual_reading']
 ids.update(r['id'] for r in new)
 c.update(verified_record_ids=sorted(ids),scan_verified_record_ids=sorted(i for i in ids if R[i]['status']=='T'),typed_witness_record_ids=sorted(i for i in ids if R[i]['status']=='P'),full_activity_collation_completed=False)
 if ids:c['status']='selected_passage_verified_NOT_full_collation'
 if w=='ganapati':c['edition_warning']='1885 scan and publisher-claimed1910 typed Sanskrit are distinct witnesses. Work-level count includes either; typed1910 ancestry NOT independently checked.'
 c['contextual_only_record_ids']=[r['id'] for r in D[aid]['rules'] if r.get('witness')==w and r.get('source_activity_pair_support')=='contextual_activity_only']
workcells=sum(bool(c['verified_record_ids']) for c in coll['cells']);scancells=sum(bool(c['scan_verified_record_ids']) for c in coll['cells'])
coll.update(revision='pass3',verified_work_activity_cells=workcells,scan_supported_work_activity_cells=scancells,baseline_selected_passage_cells=15,full_collation_completed=False,counting_note='354 fixed work/activity cells, not354 editions. Selected-passage coverage only. Quoted Narada in Nirnayasindhu does not count as direct Narada.')
put('collation_register.json',coll);tsv('collation_register.tsv',['activity','witness','status','scan_supported','verified_record_ids','typed_witness_record_ids','candidate_page_count'],[[c['activity'],c['witness'],c['status'],bool(c['scan_verified_record_ids']),','.join(c['verified_record_ids']),','.join(c['typed_witness_record_ids']),len(c.get('candidate_pages',[]))] for c in coll['cells']])
# Source scope register: selected new chapters, never whole-text completion.
scope=load('source_scope_register.json');scope['revision']='pass3'
namemap={'Muhurta Ganapati':'Muhurta Ganapati','Narada Samhita (Jyotisha)':'Narada Jyotisha Samhita','Vishnu Purana':'Visnu Purana','Agni Purana':'Agni Purana','Garuda Purana':'Garuda Purana','Matsya Purana':'Matsya Purana','Nirnayasindhu':'Nirnayasindhu','Kamika Agama, Purva':'Saiva Agamas','Gujarati Vishwakosh, Samskara':'Gujarati ceremonial customs','Saam TV: Dohale Jevan History':'Marathi ceremonial customs'}
for work,name in namemap.items():
 rr=[R[i] for i in U.NEW if R[i]['source_work']==work]
 if not rr:continue
 item=next((s for s in scope['sources'] if s['text']==name),None)
 if item is None:item={'text':name};scope['sources'].append(item)
 item.update(source_class=rr[0]['source_class'],text_type=rr[0]['text_type'],status='selected_passages_directly_read_NOT_full_text',pass3_record_ids=[r['id'] for r in rr],url=rr[0]['url'],note='Selected passages only. Editions and uncertainty in individual records. Other chapters, recensions and full collation remain open.')
 if work.startswith('Kamika'):item['note']+=' Requested six-class schema lacks agama; smriti administrative mapping only; text_type=shaiva_agama is controlling.'
put('source_scope_register.json',scope);tsv('source_scope_register.tsv',['text','source_class','text_type','status','url','note'],[[s.get(k,'') for k in ['text','source_class','text_type','status','url','note']] for s in scope['sources']])
# Independent window witness. Partial numeric transcription is intentionally not filled from MC.
windows=load('window_algorithms.json')
for w in windows['records']:
 if w['id']=='WINDOW-008':
  w.update(revision='pass3',change_status='changed_pass3',supersedes='WINDOW-008@pass2')
  w['limitations']=[x.replace('Raman offset list remains separate OCR evidence','Raman printed offset list was independently scan-checked in pass2; remains separate in WINDOW-016') for x in w['limitations']]
windows['records'].append(dict(id='WINDOW-018',name='varjyam',profile='Narada1906_29_55_61_partial',revision='pass3',change_status='new_evidence_pass3',source_class='jyotisha',text_type='jyotisha_samhita_with_hindi_tika',citation='Narada Samhita29.55–61; printed161–162/PDF171–172',edition=U.SRC['NR']['edition'],url=U.SRC['NR']['url'],quote_kind='Interp.',verification='visual_scan',scan_pages=[171,172],scope='Nakshatra visha-nadi for marriage context, not universal activity rejection',offset_coefficients_partial={'Ashvini':50,'Rohini':40,'Hasta':21,'Mula':56,'Revati':30},other_offsets=None,duration_coefficient=4,normalization=60,formula_interpretation='29.61 describes proportional conversion to actual nakshatra duration; source offsets are on a60-nadi scale. Exact anchor/rollover and remaining digits need further collation.',execution_status='incomplete_NOT_executable',endpoint_convention='U; half-open software convention would be an implementation choice',limitations=['Only five clear numeric entries transcribed. Missing entries MUST NOT be imported from WINDOW-008 or repaired from modern tables.','Mula56 differs from Raman printed Moola20 (WINDOW-016); witnesses unresolved.','Root and Hindi numeric encoding not fully collated; partial evidence is not a complete production algorithm.']))
put('window_algorithms.json',windows)
text('window_algorithms.md','# Window algorithms — pass3\n\n16 earlier profiles retained unchanged; WINDOW-008 has a provenance-note correction only, and WINDOW-018 is an independent partial Narada witness. None of these definitions establishes an activity’s acceptance/precedence. Unknowns are not permission.\n\n'+'\n\n'.join('## '+w['id']+' — '+w['name']+'\n\n```json\n'+json.dumps(w,ensure_ascii=False,indent=2)+'\n```' for w in windows['records'])+'\n')
# Four selectable, evidence-scoped partial presets, not universal regional injunctions.
reg=load('regional_profiles.json')
def refs(a,work=None):return [r['id'] for r in D[a]['rules'] if r['id'] in U.NEW and (work is None or r['source_work']==work)]
for p in reg['profiles']:
 p.update(revision='pass3',change_status='changed_pass3',supersedes=p['id']+'@pass2',completeness='PARTIAL_NOT_A_COMPLETE_REGIONAL_MUHURTA_PROFILE',unknown_is_permission=False,auto_select_on_geography=False)
 p['elements']=[dict(key='lunar_calendar_option',value=p['calendar_mode_as_documented'],source_class='custom',text_type='modern_calendar_option_note',citation='Drik Panchang FAQ8, re-opened pass3',url=p['url'],quote_kind='Interp.',qualification=p['limitation'],scope='Documented website option, not universal calendar practice or a rite-specific rule')]
 p['window_selection']={'available_profile_ids':[w['id'] for w in windows['records']],'enabled_profile_ids':None,'precedence':None,'status':'UNVERIFIED per regional lineage; availability is not selection'}
 p['unresolved_factors']=['kharmas','holashtak_local_scope','pitru_paksha','chaturmas_per_activity','panchaka_school','bhadra_precedence','hora_precedence','choghadiya_precedence','dur_muhurta_school','varjyam_witness_selection']
 if p['region']=='South':
  p['elements'].append(dict(key='marriage_month_subtraditions',value='Tamil Ashadha before solar Cancer differs from Andhra/Karnataka objection',source_class='jyotisha',text_type='modern_compilation',rule_ids=['VIVAH-010','VIVAH-010-P3C04','VIVAH-010-P3C05'],citation=R['VIVAH-010']['citation'],url=R['VIVAH-010']['url'],quote_kind='Interp.',scope='Raman’s documented subtraditions, NOT all South India; inspect parent and split children for exact context'))
  p['elements'].append(dict(key='rahu_kala_importance',value='Modern Drik note says South gives Rahu Kala utmost importance',source_class='custom',text_type='modern_regional_panchanga_practice_note',url='https://www.drikpanchang.com/muhurat/choghadiya.html',citation='Drik Choghadiya notes',quote_kind='Interp.',scope='Documented modern practice only; no claim of universal classical precedence'))
 if p['region']=='Gujarati':
  ids=[]
  for a in ['simantonnayana','chhathi_shashthi_puja','namkarana','vidyarambha','mundan_chudakarana']:ids+=refs(a,'Gujarati Vishwakosh, Samskara')
  for rid in ids:
   r=R[rid];p['elements'].append(dict(key='custom_'+rid,value=r['interpretation'],source_class='custom',text_type=r['text_type'],rule_ids=[rid],citation=r['citation'],url=r['url'],quote_kind=r['quote_kind'],scope='Gujarati encyclopedia describes a custom; family variants retained, not statewide mandatory'))
 if p['region']=='Marathi':
  for rid in refs('simantonnayana','Saam TV: Dohale Jevan History'):
   r=R[rid];p['elements'].append(dict(key='dohale_jevan',value=r['interpretation'],source_class='custom',text_type=r['text_type'],rule_ids=[rid],citation=r['citation'],url=r['url'],quote_kind='Interp.',scope='Press documentation of custom only; dohale/godh bharai is not silently identical to the Vedic simanta rite; no medical validation'))
 p['activity_variant_refs']=sorted(set(p.get('activity_variant_refs',[])+[i for e in p['elements'] for i in e.get('rule_ids',[])]))
reg.update(revision='pass3',selection_policy='Choose explicitly by family/school; do not infer from GPS/state. Missing values are null, never false/permission.')
put('regional_profiles.json',reg);text('regional_profiles.md','# Regional presets — pass3\n\nFour partial selectable documentation presets. Every asserted element has a source or custom classification. Unverified blackouts and window precedence remain null. No universal North/South/Gujarati/Marathi practice is claimed.\n\n'+'\n\n'.join('## '+p['id']+' '+p['region']+'\n\n```json\n'+json.dumps(p,ensure_ascii=False,indent=2)+'\n```' for p in reg['profiles'])+'\n')
# New conflict register: available source quotations are preserved exactly; no synthetic quotes.
conf=[]
def find(a,work,loc):return [r['id'] for r in D[a]['rules'] if r.get('source_work')==work and loc in r.get('chapter_verse','') and not r.get('split_from')]
def C(title,left,right,note):
 sides=[]
 for label,ids in [('A',left),('B',right)]:
  sides.append(dict(side=label,records=[{k:R[i].get(k) for k in ['id','interpretation','citation','chapter_verse','quote','quote_kind','edition','url']} for i in ids if i in R]))
 conf.append(dict(id='P3-C'+str(len(conf)+1).zfill(2),title=title,status='UNRESOLVED',revision='pass3',change_status='new_conflict_pass3',sides=sides,note=note,quotation_policy='Only literal record quote fields are source quotations. Empty quote means cited Interp. only, not a fabricated verbatim statement.'))
C('Abhijit for marriage / upanayana: direct Narada versus modern prohibition',find('vivah','Narada Samhita (Jyotisha)','29.144')+find('upanayana','Narada Samhita (Jyotisha)','29.144'),['VIVAH-014'],'Retain earlier Drik/blog conflict provenance; Narada now direct. No universal cancellation or duration inferred.')
C('Narada simanta root weekday locative versus Hindi rejection',find('simantonnayana','Narada Samhita (Jyotisha)','18.2 root'),find('simantonnayana','Narada Samhita (Jyotisha)','18.2 Hindi'),'Root quotation retained; Hindi side is visually checked Interp., not supplied as guessed exact text. Philological interpretation unresolved.')
C('Birth nakshatra for first tonsure',find('mundan_chudakarana','Narada Samhita (Jyotisha)','22.4'),['MUNDAN_CHUDAKARANA-004'],'Narada positive birth-star rule versus MC bundle’s birth-star exclusion. Scope and other conditions preserved.')
C('Naming tenth versus eleventh birth-relative day',find('namkarana','Vishnu Purana','3.10.8'),find('namkarana','Garuda Purana','93.12'),'Distinct Puranic witnesses; neither day normalized to the other or to Gujarati twelfth-day custom.')
C('Ganapati internal Krishna-paksha upanayana variants',find('upanayana','Muhurta Ganapati','14.96')+find('upanayana','Muhurta Ganapati','14.98'),find('upanayana','Muhurta Ganapati','14.106'),'Some/alternative-authority permissions in first third/5,2,3 versus exclusion. Preserve authority and stage context, no merged whitelist.')
C('Upakarma eclipse/ingress permission versus rejection inside Kalaprakasika',[i for i in U.NEW if R[i].get('source_work')=='Kalaprakasika' and 'ALSO permits' in R[i]['interpretation']],[i for i in U.NEW if R[i].get('source_work')=='Kalaprakasika' and ('again rejects eclipses' in R[i]['interpretation'] or 'BEFORE midnight' in R[i]['interpretation'])],'Different branches plus same-page tension; no silent essential-duty exception chosen.')
C('Upakarma Uttara Ashadha excluded versus included',[i for i in U.NEW if R[i].get('source_work')=='Kalaprakasika' and 'Avoid Shravana full Moon' in R[i]['interpretation']],[i for i in U.NEW if R[i].get('source_work')=='Kalaprakasika' and 'Yajur alternative: Uttara' in R[i]['interpretation']],'Retain Veda/month qualifications; relation unresolved, not a universal star ban.')
C('Pratishtha Chaitra variants',find('idol_pratishtha','Matsya Purana','264'),find('idol_pratishtha','Muhurta Ganapati','23.1')+find('idol_pratishtha','Muhurta Ganapati','23.2')+find('idol_pratishtha','Narada Samhita (Jyotisha)','30.2'),'Matsya includes Chaitra; Ganapati excludes with some middling allowance; Narada excludes. Deity/stage/scope preserved.')
C('Delayed naming Jupiter/Venus visibility versus exemption',find('namkarana','Narada Samhita (Jyotisha)','20.2'),['NAMKARANA-002'],'Apparent source/scope variant: delayed naming versus ordinary prescribed-time rite. No source flattened or exception chosen.')
C('Land transaction weekday sets',find('property_purchase','Muhurta Ganapati','11.120'),['PROPERTY_PURCHASE-001'],'Ganapati Thu/Fri purchase-and-sale versus Kalaprakasika purchase whitelist. Buying/selling context retained; no intersection or union substituted.')
conf.append(dict(id='P3-C11',title='Varjyam Mula56 versus Raman printed Moola20',status='UNRESOLVED',revision='pass3',change_status='new_conflict_pass3',window_refs=['WINDOW-008','WINDOW-016','WINDOW-018'],note='Narada visual five-entry partial table includes Mula56. Raman printed20 remains unrepaired. Earlier P2-C09 remains unchanged. Other Narada digits not guessed.'))
put('conflicts_pass3.json',{'conflicts':conf,'earlier_registers_retained':['corpus.md legacy C01–C19','conflicts_pass2.json']})
cm=['# Additional unresolved conflicts — pass3','Earlier conflict registers remain unchanged. These are competing witnesses/readings, not decisions.']
for c in conf:
 cm+=['\n## '+c['id']+' '+c['title'],c['note']]
 for side in c.get('sides',[]):
  cm+=['\n### Side '+side['side']]
  for x in side['records']:
   cm+=['- '+x['id']+': '+str(x['interpretation'])+' — '+str(x['citation']), '  - '+('['+str(x['quote_kind'])+'] “'+x['quote']+'”' if x['quote'] else '[Interp.; exact source quotation not supplied]')]
text('conflicts_pass3.md','\n\n'.join(cm)+'\n')
# Lossless rule payload remains the source for activity rendering.
put('rules.json',D);put('atomicity_review_pass3.json',{'reviewed_original_records':192,'review':U.AUDIT,'policy':'Manual condition/scope review. Lists and named guarded conjunctions may remain one predicate;30 old compounds remain unresolved.'})
for aid,a in D.items():
 lines=['# '+a['title'],'\n'+a.get('scope',''),'\nRevision pass3. Stable earlier IDs retained. P=typed witness; T=visually checked scan; W=secondary/unverified witness. These are evidence records, NOT production election decisions. Missing factors are not permission.','\n## Evidence records']
 for r in a['rules']:
  lines+=['\n### '+r['id'],'- Factor: `'+r['factor']+'`; evidence: `'+r['status']+'`; class: `'+r['source_class']+'`','- Record type: `'+r.get('record_type','evidence_assertion')+'`; atomicity: `'+r.get('atomicity','U')+'`','- Revision/status: `'+r.get('revision','pass2')+'` / `'+r.get('change_status','retained')+'`','- [Interp.] '+r['interpretation'],'- Citation: '+r['citation'],'- Edition: '+r.get('edition','UNVERIFIED'),'  '+r['url']]
  if r.get('quote'):lines+=['- ['+r['quote_kind']+'] “'+r['quote']+'”']
  for k in ['split_from','supersedes','split_children','condition_context','source_class_mapping_note','verification_scope','execution_status','atomicity_review_note','safety_scope']:
   if r.get(k):lines+=['- '+k+': '+str(r[k])]
 row=next(x for x in rows if x['activity']==aid)
 lines+=['\n## Remaining factor gaps','No indexed activity-specific assertion: '+', '.join(f for f in factors if row[f]=='U')+'.','A factor marked present still may lack all values, exceptions, regional school, edition verification or source agreement. Shared windows are separately indexed; no default precedence inferred.']
 text(aid+'.md','\n'.join(lines)+'\n')
# Changes is append-only across passes, with an explicit pass3 slice for consumers.
ch=load('changes.json');old_events=copy.deepcopy(ch['record_changes']);ch.update(timestamp=STAMP,revision='pass3',event_log_note='record_changes is append-only history and can contain the same stable ID in different passes. For this migration consume pass3.record_changes.',record_changes=old_events+changes,pass3={'timestamp':STAMP,'record_changes':changes,'artifact_changes':[{'id':p['id'],'change_status':'changed_pass3','supersedes':p['supersedes']} for p in reg['profiles']]+[{'id':'WINDOW-008','change_status':'changed_pass3','supersedes':'WINDOW-008@pass2','reason':'Correct stale reference to Raman OCR; its printed offsets were scan-verified in pass2.'},{'id':'WINDOW-018','change_status':'new_evidence_pass3'}]+[{'id':c['id'],'change_status':'new_conflict_pass3'} for c in conf]})
put('changes.json',ch)
counts={'activities':len(D),'activity_records':len(R),'pass2_baseline_records':len(BASE),'existing_ids_retained':len(set(BASE)&set(R)),'new_evidence_records':len(U.NEW),'new_split_children':sum(r.get('split_from_revision')=='pass2' for r in R.values()),'new_records':len(R)-len(BASE),'changed_existing_records':sum(i in BASE for i in [c['id'] for c in changes]),'record_change_events_pass3':len(changes),'originals_reviewed':len(U.AUDIT),'original_review_outcomes':dict(collections.Counter(a['resolution'] for a in U.AUDIT)),'original_O_to_T_upgrades':len(U.CHECKS),'remaining_O_records':sum(r['status']=='O' for r in R.values()),'selected_source_activity_cells':workcells,'scan_supported_source_activity_cells':scancells,'source_activity_cells_total':354,'fully_collated_cells':0,'new_conflicts':len(conf),'source_bundle_parents_total':sum(r.get('record_type')=='source_bundle' for r in R.values()),'window_profiles':len(windows['records']),'regional_presets':len(reg['profiles']),'regional_presets_complete':0,'source_classes':dict(collections.Counter(r['source_class'] for r in R.values()))}
errs=[]
if len(R)!=sum(len(a['rules']) for a in D.values()):errs.append('duplicate IDs')
if set(BASE)-set(R):errs.append('missing stable IDs')
for r in R.values():
 if r['source_class'] not in ['shruti','smriti','purana','jyotisha','nibandha','custom']:errs.append(r['id']+' invalid source_class')
 if r.get('quote_kind') not in ['VQ','TRANSCRIBED','Interp.']:errs.append(r['id']+' invalid quote_kind')
 if r.get('split_from') and r['split_from'] not in R:errs.append(r['id']+' broken split_from')
 if r.get('revision')=='pass3' and not r.get('change_status'):errs.append(r['id']+' missing change mark')
 if r.get('scan_image') and not (P/r['scan_image']).exists():errs.append(r['id']+' missing scan image')
for c in coll['cells']:
 for i in c['verified_record_ids']:
  if i not in R:errs.append('bad collation ref '+i)
if len(coll['cells'])!=354:errs.append('collation cardinality')
validation=dict(counts,validation_errors=errs,validation_ok=not errs,limitations=['Schema/provenance integrity validation only, not philological correctness or production astrology testing.','Not an exhaustive corpus.30 original compounds still unresolved; additional new unresolved readings explicitly labelled.','No ephemeris, Swiss Ephemeris or GPL/AGPL astrological code used; research scripts do not convey rights to third-party source texts.','architecture/ and architecture_pass1_backup_20261107/ are excluded from writes and current inventory; owned by Rule Architect.'])
put('validation.json',validation)
# Complete current witness/edition index; individual citations remain in rules.json.
editions={}
for r in R.values():
 key=tuple(r.get(k,'U') for k in ['source_work','source_class','text_type','edition','url'])
 if key not in editions:editions[key]={k:r.get(k,'U') for k in ['source_work','source_class','text_type','edition','url']};editions[key]['record_ids']=[]
 editions[key]['record_ids'].append(r['id'])
put('source_editions_pass3.json',{'revision':'pass3','witnesses':list(editions.values()),'note':'Distinct URL/edition metadata retained. Unknown print details explicitly U; typed-source claims are not independent scan verification.'})
text('source_editions_pass3.md','# Source / edition index — pass3\n\n'+'\n\n'.join('## '+e['source_work']+'\n\nClass/type: '+e['source_class']+' / '+e['text_type']+'\n\nEdition: '+e['edition']+'\n\n'+e['url']+'\n\nRecord IDs: '+', '.join(e['record_ids']) for e in editions.values())+'\n')

# Overview retains original shared rules, original conflicts and original editions verbatim as history.
old=(P/'revisions/pass2_snapshot/corpus.md').read_text()
def section(start,end):
 a=old.find(start);b=old.find(end,a+len(start));return old[a:b] if a>=0 and b>=0 else ''
shared=section('## 2.', '## 4.')
legacy=section('## 6.', '## 8.')
head=['# Muhurta activity-rule corpus — pass3','Updated '+STAMP+'. Research corpus; incomplete, conflicts unresolved; not a production rule engine.','## Pass3 current state','```json',json.dumps(counts,ensure_ascii=False,indent=2),'```','All462 pass2 IDs retained.355 hand-reviewed split children are linked to retained parent bundles; parents are NOT additional executable conditions. New primary-text evidence includes direct Narada scans, Ganapati typed Sanskrit plus1885 selected scan passages, Puranas, Kamika Agama and Nirnayasindhu.','### Meaning of verification','P=directly read typed witness; not independent proof of its claimed print edition. T=direct visual scan check; the interpretation can still be uncertain. VQ=literal typed-source quote; TRANSCRIBED=literal scan quote; Interp.=our reading. Empty quote is not a missing fabricated quotation. All new evidence is research-only pending scope compilation.','### Source/activity count','Selected work/activity cells: '+str(workcells)+'/354 (pass2:15). Of these '+str(scancells)+' have scan support. Ganapati typed1910 is publisher-claimed and NOT the1885 scan. No cell is claimed fully collated. Quoted authorities and contextual-only activity matches do not count as direct activity evidence.','## General/shared rules — retained prior text','The following earlier shared-rule/proposed architecture sections are historical evidence/context, not an endorsement of resolving conflicts. New pass3 witness distinctions and gaps govern current completeness statements.',shared,'## Master activity × factor matrix','A=typed/scan assertion; O=secondary only; U=no indexed assertion. Presence does not mean permission, agreement or full coverage.','|Activity|'+'|'.join(factors)+'|','|---|'+'|'.join('---' for _ in factors)+'|']
head+=['|'+r['activity']+'|'+'|'.join(r[f] for f in factors)+'|' for r in rows]
head+=['## Earlier conflicts and editions — preserved verbatim','Historical C01–C19 and S01–S13 are retained below without resolution. Confidence/completeness statements are supplemented by the current pass3 register; earlier statements that Ganapati/Narada were not extracted are historical only.',legacy,'## Pass3 conflicts','See [conflicts_pass3.md](conflicts_pass3.md) and earlier [conflicts_pass2.md](conflicts_pass2.md). Every conflict remains unresolved; quoted-source wording is not manufactured when only an interpretation is available.','## Pass3 source witnesses / editions','Full current witness/edition inventory: [source_editions_pass3.md](source_editions_pass3.md). Unknown print ancestry remains explicitly unverified.']
for key,s in U.SRC.items():head+=['- '+key+': **'+s['source_work']+'** — '+s['source_class']+' / '+s['text_type']+'; '+s['edition']+'; '+s['url']]
head+=['## Unverified / inaccessible / incomplete','- ALL primary Hindu literature is not exhausted. Expanded source-scope register contains unprocessed Vedas/Brahmanas, Grihyas/Dharmasutras, Smritis, Puranas, Agamas and nibandhas. Selected chapters are not whole-work completion.','-354 work/activity pairs: '+str(354-workcells)+' still lack a selected verified direct passage. Even covered cells remain partial. Piyushadhara, Martanda, Jyotirnibandha and Vasishtha still require broad collation across activities.','-Ganapati: typed Sanskrit claims1910 Mumbai Venkateshvara print; not independently scan-collated.1885 scan and1910 typed witness MUST remain separate. Only selected chapters/1885 pages read.','-Narada: public PDF page ranges recovered as self-contained selected-page PDFs; no complete385MB PDF download claimed. Further chapters, numeric encodings and exact edition-title-page verification remain open.','-Nine remaining old OCR assertions were Kalaprakasika, NOT Raman. All nine are now scan-checked; all25 original Raman OCR assertions were checked in pass2. Zero O records does NOT mean zero doubtful interpretations.','-All192 previously not-reviewed originals were reviewed:102 split parents,43 single predicates/tables,30 still unresolved,16 scope/reference assertions,1 source index.30 compounds still require philological/AST work. New unresolved compounds are explicitly marked.','-Regional presets remain partial. Documented calendar options, Gujarati customs, Marathi dohale custom and scoped South evidence are sourced; regional blackouts and window precedence are null/unverified. Do not auto-select by state/GPS.','-WINDOW-018 is a partial Narada varjyam table, not a complete executable algorithm. Other17 window witnesses are retained; endpoint/day-boundary/precedence and source disagreements remain explicit.','-Agama has no distinct slot in requested six-class vocabulary. Kamika is administratively bucketed smriti with text_type=shaiva_agama and a mapping warning; NOT a claim it is Dharmasmrti.','-No modern surgery/medicine timing rule is clinical guidance; historical sex-selection/medical claims are not validated. Do not delay necessary healthcare.','-Sword investiture and additional classical activities are visible leads but not yet new activity files; the59-activity/354-cell baseline remains stable.','## Deliverables / reproducibility','Canonical rules: rules.json. Readable evidence:59 activity markdown files. Derived coverage: activity_factor_matrix.json/.tsv, coverage_pass3.tsv, collation_register.json/.tsv. Expanded backlog: source_scope_register.json/.tsv. Deltas: changes.json pass3 section, CHANGELOG.md, atomicity_review_pass3.json. Profiles: regional_profiles and window_algorithms JSON/MD. Integrity: validation.json, file_inventory.tsv, sources_sha256.tsv.','Rebuild: python3 finalize_pass3.py. DO NOT rerun old pass1/pass2 builders. They predate pass3 and can overwrite these files. No repository commits, no app code and no architecture/ changes by this pass.']
text('corpus.md','\n\n'.join(head)+'\n')
report=['# Pass3 report',STAMP,'```json',json.dumps(counts,ensure_ascii=False,indent=2),'```','## Resolved/improved','-Direct Narada PDF page retrieval succeeded by public range reads; selected original pages visually read. Direct Ganapati Sanskrit evidence added with separate1885-scan/claimed1910-typed provenance.','-Primary Ganapati14.42 explicitly distinguishes fifth-day Jivanti at night and sixth birth-relative-day Shashthika with songs/vigil. Not monthly lunar shashthi and not a source for all later Chhathi customs.','-Treaties, loans, repayment, land purchase/sale and legal dispute stages now have more activity-specific witnesses; enemy treaty is not generalized to every modern contract.','-Nine original unchecked Kalaprakasika OCR records upgraded O→T.192 remaining originals manually reviewed; no original IDs removed.','## Remaining gaps','See corpus.md current gap list, source_scope_register.json and coverage_pass3.tsv. Full primary literature, full354-cell collation,30 old compounds, additional new ambiguous readings and complete regional defaults are not resolved. Typed1910 Ganapati claim remains uncorroborated by its print scan.','## Rule Architect migration','-All462 pass2 IDs remain. New numeric evidence IDs append; split IDs use -P3Cnn.102 newly split source_bundle parents are non-executable; do not double-count them with children.','-changes.json is append-only history; use changes.pass3.record_changes for this delta. Same stable ID can occur in different historical events.','-New source_class on every record; Kamika requires preserving text_type=shaiva_agama despite broad administrative smriti mapping.','-Keep authority, stage, source witness, regional qualification, AND/OR scope and exception guards. Evidence presence and verification tags are not production AST confidence.','-Do not merge Ganapati1885 scan with claimed1910 typed witness. Do not automatically translate historical service/vehicle/ornament work into modern job/purchase rules.','-architecture/ untouched by this pass. Do not rerun older builders. No production AST or astronomical engine provided.']
text('PASS3_REPORT.md','\n\n'.join(report)+'\n')
log=(P/'revisions/pass2_snapshot/CHANGELOG.md').read_text()
log+='\n\n# Pass3 — '+STAMP+'\n\n'+json.dumps(counts,ensure_ascii=False,indent=2)+'\n\nEvery record change follows; full before/after values are in changes.json → pass3.record_changes. Earlier IDs retained.\n\n'
for c in changes:log+='- `'+c['id']+'` ['+c['change_status']+']'+(' split_from='+c['split_from'] if c['split_from'] else '')+(' supersedes='+c['supersedes'] if c['supersedes'] else '')+'; fields: '+', '.join(c['changed_fields'])+'; '+c['reason']+'\n'
log+='\nArtifact changes: REGION-001–004 changed; WINDOW-008 provenance-note corrected; WINDOW-018 new; P3-C01–11 new;354-cell collation ledger enriched; all derived corpus files regenerated.\n'
text('CHANGELOG.md',log)
# Consolidated provenance for selected Narada page extraction, not a full-volume claim.
pagefiles=sorted((P/'sources/pass3').glob('Narada_source_pdfpage*.pdf'))
put('sources/pass3/narada_selected_pages_manifest.json',{'original_url':'https://archive.org/download/NaradSamhitaJyotish1906KhemrajPress/Narad%20Samhita%20Jyotish%201906%20-%20Khemraj%20Press.pdf','complete_volume_downloaded':False,'method':'Ordinary public HTTP range reads + pypdf page extraction; rendering via pdftoppm. No credential or private API.','selected_pages':[{'pdf_page':int(re.search(r'page(\d+)',p.name).group(1)),'file':str(p.relative_to(P)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in pagefiles]})
# Exclude live architecture and duplicate immutable historical snapshots from current inventory.
def included(p):
 rel=p.relative_to(P)
 return not any(x in rel.parts for x in ['__pycache__','architecture','architecture_pass1_backup_20261107','revisions']) and p.name!='file_inventory.tsv'
sourcefiles=sorted(p for p in (P/'sources').rglob('*') if p.is_file() and '__pycache__' not in p.parts)
tsv('sources_sha256.tsv',['path','bytes','sha256'],[[str(p.relative_to(P)),p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest()] for p in sourcefiles])
allfiles=sorted(p for p in P.rglob('*') if p.is_file() and included(p))
tsv('file_inventory.tsv',['path','bytes','sha256'],[[str(p.relative_to(P)),p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest()] for p in allfiles])
print(json.dumps(validation,ensure_ascii=False,indent=2))
if errs:raise SystemExit(1)
