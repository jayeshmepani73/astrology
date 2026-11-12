"""Rebuild research exports without changing any pass1 rule ID or architecture files."""
from pathlib import Path
import json,re,csv,collections,hashlib,copy,datetime,shutil
from zoneinfo import ZoneInfo
import pass2_update as U
P=U.P;D=U.D;B=U.B
STAMP=datetime.datetime.now(ZoneInfo('Asia/Calcutta')).strftime('%Y-%m-%d %H:%M IST')
def dump(name,obj):(P/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def tsv(name,rows,fields):
 with (P/name).open('w') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',extrasaction='ignore');w.writeheader();w.writerows(rows)
# Freeze all prior activity artifacts before the first pass2 rendering.
for n in list(D)+['validation','activity_factor_matrix']:
 for ext in ['.md','.json']:
  src=P/(n+ext);dst=P/'revisions/pass1_snapshot'/(n+ext)
  if src.exists() and not dst.exists():shutil.copy2(src,dst)
oldmatrix=json.loads((P/'activity_factor_matrix.json').read_text())
oldfactors=list(oldmatrix['rows'][0])[1:]
for a in D.values():
 for r in a['rules']:
  c=r['citation'];r.setdefault('edition','U — printed edition/imprint not independently identified; see literal citation and source register')
  if c.startswith('MC'):work='Muhurta Chintamani'
  elif c.startswith('BS'):work='Brhat Samhita'
  elif c.startswith('Raman'):work='Muhurtha (B.V.Raman)'
  else:work=c.split(';')[0].split(',')[0]
  r.setdefault('source_work',work);r.setdefault('chapter_verse',re.search(r'\d+(?:\.\d+)+(?:[–-]\d+(?:\.\d+)*)?',c).group() if re.search(r'\d+(?:\.\d+)+(?:[–-]\d+(?:\.\d+)*)?',c) else 'U or unnumbered section — retain literal citation')
  r.setdefault('rule_domain','election_or_scope_evidence');r.setdefault('interpretation_kind','Interp.')
  if r.get('split_from'):r['condition_context']='Inherits activity, stage, prerequisites and all limiting context of retained parent '+r['split_from']+'; source bundle remains authoritative.'
# Change ledger: each original is enriched, not a false claim of214 substantive corrections.
changes=[]
for aid,a in D.items():
 for r in a['rules']:
  old=B.get(r['id']);fields=sorted(k for k in set(old or {})|set(r) if (old or {}).get(k)!=r.get(k))
  kinds=[]
  if old:
   kinds.append('metadata_enriched')
   if old['status']!=r['status']:kinds.append('scan_verified' if r['status']=='T' else 'verification_changed')
   if old['interpretation']!=r['interpretation']:kinds.append('interpretation_changed')
   if r.get('split_children'):kinds.append('split_parent')
  else:kinds.append('split_child' if r.get('split_from') else 'new_evidence')
  r['change_kinds']=kinds
  changes.append(dict(id=r['id'],activity=aid,change_kinds=kinds,changed_fields=fields,old_status=(old or {}).get('status'),new_status=r['status'],split_from=r.get('split_from'),supersedes=r.get('supersedes'),reason=('Schema/provenance enrichment; see changed fields and retained pass1 snapshot.' if kinds==['metadata_enriched'] else r['interpretation'])))
R={r['id']:r for a in D.values() for r in a['rules']}
factors=oldfactors+[f for f in sorted({r['factor'] for r in R.values()}) if f not in oldfactors]
rows=[];coverage=[]
for aid,a in D.items():
 row={'activity':aid}
 for f in factors:
  rr=[r for r in a['rules'] if r['factor']==f]
  row[f]='A' if any(r['status'] in ('P','T') for r in rr) else 'O' if rr else 'U'
 rows.append(row)
 coverage.append(dict(activity=aid,records=len(a['rules']),new_records=sum(r['id'] not in B for r in a['rules']),scan_checked=sum(r['status']=='T' for r in a['rules']),typed=sum(r['status']=='P' for r in a['rules']),preliminary=sum(r['status'] in ('O','W') for r in a['rules']),indexed_factors=sum(v!='U' for k,v in row.items() if k!='activity'),unindexed_factors=','.join(k for k,v in row.items() if k!='activity' and v=='U')))
 for_md='# '+a['title']+'\n\nSecond-pass research update '+STAMP+'. Incomplete; no row is an executable permission.\n\n'+a['scope']+'\n\n## Source-indexed evidence\n\nAll `interpretation` prose is **Interp.** VQ is from typed witnesses; TRANSCRIBED only from visually read scans. P=typed primary-work witness (or identified modern typed source), T=visually checked source assertion, O=OCR-only, W=attributed/secondary. T does not make a paraphrase a quotation.\n\n'
 for r in a['rules']:
  for_md+='### '+r['id']+' — '+r['factor']+' ['+r['status']+']\n\nInterp. '+r['interpretation']+'\n\nSource: ['+r['citation']+']('+r['url']+').\n\n'
  for_md+='`source_class='+r['source_class']+'`; `text_type='+r['text_type']+'`; `change_status='+r['change_status']+'`; `record_type='+r['record_type']+'`.\n\n'
  if r.get('quote'):for_md+=r['quote_kind']+': “'+r['quote']+'”\n\n'
  for k in ['transcribed','transcribed_2']:
   if r.get(k):for_md+='TRANSCRIBED: “'+r[k]+'”\n\n'
  if r.get('supersedes'):for_md+='Supersedes: `'+r['supersedes']+'` (ID retained).\n\n'
  if r.get('split_from'):for_md+='Split from: `'+r['split_from']+'`; parent scope/prerequisites retained.\n\n'
  if r.get('split_children'):for_md+='Children: '+', '.join('`'+x+'`' for x in r['split_children'])+'. Parent is evidence bundle, not an extra atomic condition.\n\n'
  if r.get('scan_pages'):for_md+='PDF scan page(s): '+', '.join(map(str,r['scan_pages']))+'. Edition/locator metadata in rules.json.\n\n'
  if r.get('conflict_ids'):for_md+='Unresolved: '+', '.join(r['conflict_ids'])+'.\n\n'
 for_md+='## Factor audit (primary tags, no shared-rule inheritance)\n\n|Factor|Coverage|\n|---|---|\n'+''.join('|'+f+'|'+row[f]+'|\n' for f in factors)+'\n## Remaining gaps\n\nA=typed/scan evidence indexed, O=only secondary/preliminary, U=not independently indexed. An A is not exhaustive or agreement. All omitted factors and regional application remain unknown, not automatically permitted. See [collation register](collation_register.tsv), [source scope](source_scope_register.tsv), [windows](window_algorithms.md), [conflicts](conflicts_pass2.md), and [changelog](CHANGELOG.md).\n'
 (P/(aid+'.md')).write_text(for_md)
dump('rules.json',D);tsv('activity_factor_matrix.tsv',rows,['activity']+factors);dump('activity_factor_matrix.json',{'format':'activity_factor_matrix','revision':'pass2','legend':{'A':'typed or scan assertion; not exhaustive','O':'preliminary or secondary only','U':'no indexed activity-specific assertion'},'factors':factors,'rows':rows});tsv('coverage_pass2.tsv',coverage,list(coverage[0]));dump('changes.json',{'timestamp':STAMP,'record_changes':changes})
# Explicit source×activity search ledger: OCR keyword search is never called full collation.
KW={
'sagai_vagdana':['वरण','वाग्दान'],'vivah':['विवाह'],'simantonnayana':['सीमन्त','सीमंत'],'pumsavana':['पुंसवन','पुंसुवन'],'garbhadhana':['गर्भाधान','निषेक'],'jatakarma':['जातकर्म'],'chhathi_shashthi_puja':['षष्ठीपूज','षष्ठाह','सप्तमे'],'namkarana':['नामकरण','नामकर्म'],'nishkramana':['निष्क्रम'],'annaprashana':['अन्नप्राश'],'mundan_chudakarana':['चौल','चूडा','चूड़ा'],'karnavedha':['कर्णवेध'],'vidyarambha':['विद्यारम्भ','अक्षरारम्भ'],'upanayana':['उपनयन','व्रतबन्ध'],'keshanta':['केशान्त','गोदान'],'samavartana':['समावर्तन'],'griha_pravesh_new':['गृहप्रवेश','गृहप्रवेश'],'griha_pravesh_old':['जीर्ण','पुराणगृह'],'griha_pravesh_after_travel':['यात्रा','प्रवेश'],'bhoomi_pujan_shilanyas':['शिलान्यास','गृहारम्भ','वास्तु'],'vastu_shanti':['वास्तु'],'property_purchase':['भूमिक्रय','भूमि','क्रय'],'vehicle_purchase':['वाहन','रथ'],'gold_jewellery_purchase':['सुवर्ण','आभूषण'],'business_shop_opening':['पण्य','वाणिज्य','व्यापार'],'new_job':['सेवा','वृत्ति'],'contracts':['सन्धि','संधि','व्यवहार','क्रयविक्रय','ऋण'],'travel':['यात्रा'],'surgery_medical':['शस्त्र','चिकित्सा'],'starting_medicine':['औषध','भेषज'],'medicine_preparation':['औषध'],'sowing':['वपन','बीज'],'harvest':['सस्य','छेदन'],'well_digging':['कूप','वापी'],'idol_pratishtha':['प्रतिष्ठा'],'yajna_havan':['यज्ञ','होम'],'diksha':['दीक्षा'],'loans':['ऋण','कुसीद'],'legal_matters':['व्यवहार','विवाद'],'shaving':['क्षौर'],'jewellery_wearing':['भूषण'],'jewellery_manufacture':['भूषण'],'new_clothes':['नववस्त्र','वस्त्र'],'grain_storage':['धान्य'],'tree_planting':['वृक्ष','रोपण'],'ploughing':['हल','कृषि'],'cattle_trade':['पशु','गोक्रय'],'boat_building':['नौका'],'new_grain_eating':['आग्रयण','नवान्न'],'cradling':['दोलारो','दोल'],'upaveshana':['उपवेशन'],'vedarambha':['वेदारम्भ'],'upakarma':['उपाकर्म'],'royal_coronation':['राज्याभिषेक'],'bride_entry':['वधूप्रवेश'],'dviragamana':['द्विरागमन'],'bath_after_illness':['रोगमुक्त','स्नान'],'debt_repayment':['ऋण','ऋणमोचन'],'coin_minting':['टंक','मुद्रा']}
FILES={'piyushadhara':['piyushadhara_pages_ocr.json'],'martanda':['martanda_pages_ocr.json'],'ganapati':['ganapati_pages_ocr.json'],'jyotirnibandha':['jyotirnibandha_pages_ocr.json'],'vasishtha':['vasishtha1_pages_ocr.json','vasishtha2_pages_ocr.json'],'narada':['narada_pages_ocr.json']}
URLS={'piyushadhara':U.PY,'martanda':U.MM,'ganapati':'https://archive.org/details/MuhurtaGanapati1885NavalKishorePress','jyotirnibandha':U.JN,'vasishtha':U.VS,'narada':'https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress'}
coll=[]
for witness,files in FILES.items():
 pages=[]
 for name in files:
  for v in json.loads((U.S/name).read_text()):pages.append((name,v['pdf_page'],' '.join(v['text'].split())))
 for aid in D:
  terms=KW.get(aid,[]);hits=[(fn,n) for fn,n,s in pages if any(t in s for t in terms)]
  links=[r['id'] for r in D[aid]['rules'] if r.get('witness')==witness or (r['url']==URLS[witness] and r['status']=='T')]
  coll.append(dict(activity=aid,witness=witness,status='selected_passage_verified_NOT_full_collation' if links else 'OCR_candidates_NOT_collated' if hits else 'OCR_search_no_hit_NOT_evidence_of_absence',keywords=terms,candidate_pages=[{'file':fn,'pdf_page':n} for fn,n in hits],verified_record_ids=links,warning='Keyword candidates include quoted authorities, commentary, contents and false positives; neither hits nor no-hits establish an activity rule.'))
dump('collation_register.json',{'revision':'pass2','cells':coll,'expected_cells':59*6,'full_collation_completed':False});tsv('collation_register.tsv',[{**r,'keywords':';'.join(r['keywords']),'candidate_pages':';'.join(f"{p['file']}:{p['pdf_page']}" for p in r['candidate_pages']),'verified_record_ids':';'.join(r['verified_record_ids'])} for r in coll],['activity','witness','status','keywords','candidate_pages','verified_record_ids','warning'])
# Expanded source families: requested does not imply read or available.
sc=[]
def scope(text,cl,tt,status='requested_not_processed',url='',note='No rule asserted from this work in pass2.'):
 sc.append(dict(text=text,source_class=cl,text_type=tt,status=status,url=url,note=note))
for name in ['Rgveda','Samaveda','Atharvaveda','Taittiriya Samhita','Vajasaneyi Samhita','Satapatha Brahmana','Taittiriya Brahmana','Aitareya Brahmana','Kausitaki Brahmana']:scope(name,'shruti','veda_or_brahmana')
scope('Brhadaranyaka Upanisad (Kanva)','shruti','upanisad','selected_typed_passages',U.BU,'6.4.13,19,24–26 directly read; not whole Satapatha recension verification.')
for name in ['Asvalayana','Apastamba','Sankhayana']:scope(name+' Grhyasutra','smriti','grhya_sutra','selected_typed_passages',{'Asvalayana':U.AS,'Apastamba':U.AP,'Sankhayana':U.SH}[name])
for name in ['Paraskara','Gobhila','Baudhayana','Hiranyakeshi','Khadira','Manava']:scope(name+' Grhyasutra','smriti','grhya_sutra',note='Catalog/search lead only; original sutra not extracted. Brahmakarmasamuccaya is not Baudhayana sutra.')
scope('Baudhayana Dharmasutra','smriti','dharma_sutra','selected_typed_passages',U.BD,'1.2.3.7–10 checked; not whole work.')
for name in ['Apastamba','Gautama','Vasistha','Visnu']:scope(name+' Dharmasutra','smriti','dharma_sutra')
scope('Manusmrti','smriti','dharmasastra_smriti','selected_typed_passages',U.MA,'2.29–36 checked; caste/sex scope historical only.')
scope('Yajnavalkyasmrti','smriti','dharmasastra_smriti','selected_typed_passages',U.YA,'2.84–87 documentary law, not auspicious time selection.')
for name in ['Parasarasmrti','Naradasmrti','Brhaspatismrti','Katyayanasmrti','Dakshasmrti','Vyasasmrti']:scope(name,'smriti','dharmasastra_smriti',note='Distinct from similarly named Jyotisha samhitas and Puranas.')
for name in ['Brahma','Padma','Visnu','Siva','Bhagavata','Narada','Markandeya','Agni','Bhavisya','Brahmanda','Linga','Varaha','Skanda','Vamana','Kurma','Matsya','Garuda']:
 scope(name+' Purana','purana','mahapurana','mediated_passages_only' if name in ['Matsya','Narada','Agni','Garuda'] else 'requested_not_processed',note='A quotation in nibandha is not direct whole-Purana verification; list convention not resolved.')
scope('Brahmavaivarta Purana','purana','mahapurana','selected_typed_passages',U.u,'Prakrti2.43 direct typed neonatal witness; print edition U.')
scope('Devibhagavata Purana','purana','purana','selected_typed_passages',U.u2,'9.46 neonatal passage; mahapurana/upapurana classification disputes not resolved.')
scope('Other upapuranas','purana','upapurana',note='Open family, not a finite claim that every upapurana has been enumerated.')
scope('Saiva Agamas','unassigned','agama',note='User enum has no agama class; no actual Agama rule emitted or silently reclassified.')
scope('Vaikhanasa/Pancaratra texts','unassigned','agama',note='Direct pratishtha/grha prescriptions pending; nibandha quotations remain mediated.')
for name in ['Nirnayasindhu','Dharmasindhu']:scope(name,'nibandha','ritual_digest','selected_typed_sections_first_pass',note='Retained first-pass selected sections; not whole digest collation.')
for name in ['Kalamadhava','Hemadri Chaturvarga Chintamani','Smriti Chandrika','Viramitrodaya Samskara Prakasha']:scope(name,'nibandha','ritual_digest')
scope('Baudhayaniya Brahmakarmasamuccaya','nibandha','paddhati','selected_typed_section',U.bk,'Samskarakanda21; original Baudhayana Grhyasutra not implied.')
srcnotes={'Muhurta Chintamani with Piyushadhara':'Selected transaction/sandhana/simanta and shared-window passages scan-checked; whole660-page text not collated.','Muhurta Martanda':'Selected miscellaneous14 lending/borrowing commentary checked; other activity cells unfinished.','Muhurta Ganapati':'SelectedPDF40,41,97,194,196 inspected but no safe activity-specific assertion emitted. OCR especially poor; no absence claim.','Jyotirnibandha':'Selected printed110/PDF129 simanta and printed228/PDF253 cattle-work scan-checked; quoted Narada/Kaladipika remain mediated. PDF355 Rahu-related appendix is not proof of modern weekday RahuKaal arrays.','Vrddha Vasistha Samhita':'Selected Raina vol1/2 plates checked; identity versus earlier quoted Vasistha remains unresolved.','Narada Jyotisha Samhita':'OCR/XML retained; full385MB PDF transfer cancelled after slow16.5min. Chapter29v144/PDF191 is an OCR-only Abhijit/godhuli lead; blog27-numbering not print-corrected. Public IIIF endpoint SSL error; no TLS bypass.'}
for name,note in srcnotes.items():scope(name,'jyotisha','electional_treatise_or_samhita','see_354_cell_collation_register',note=note)
for name in ['North Indian neonatal Chhathi customs','Regional sagai/vagdana customs','Godh bharai customs','Gujarati ceremonial customs','Marathi ceremonial customs']:scope(name,'custom','documented_custom','requested_not_processed',note='No unsourced universal folk rule inferred. Drik modern Shashthi deity account separately labeled custom.')
scope('Kane History of Dharmasastra','secondary_reference','historical_scholarship','trace_lead_not_extracted',note='Useful citation tracer, not itself primary Shruti/Smriti.')
dump('source_scope_register.json',{'scope':'expanded primary-literature request; backlog explicit','sources':sc});tsv('source_scope_register.tsv',sc,list(sc[0]))
# Region profiles: calendar modes and checked activity variants are not a universal regional preset.
regions=[]
for id,name,mode,note in [('REGION-001','North','purnimanta_option','Drik FAQ names North states; no universal North ceremonial blackout profile.'),('REGION-002','South','amanta_option_in_selected_states','Drik names Andhra/Karnataka etc; Tamil solar/custom profile not inferred.'),('REGION-003','Gujarati','amanta_option','Gujarat option is not every ancient Gurjara/Saurashtra rule.'),('REGION-004','Marathi','amanta_option','Maharashtra option; no claim Maharashtra is Purnimanta.')]:
 regions.append(dict(id=id,region=name,calendar_mode_as_documented=mode,url='https://www.drikpanchang.com/faq/faq-ans8.html',source_class='custom',text_type='modern_calendar_option_note',quote_kind='Interp.',change_status='new',revision='pass2',note=note,limitation='FAQ explicitly disclaims authenticity of the state grouping; documented website options only, not universal ethnographic proof.',activity_variant_refs=['VIVAH-010'] if name=='South' else []))
dump('regional_profiles.json',{'profiles':regions});(P/'regional_profiles.md').write_text('# Regional profiles — deliberately incomplete\n\n'+''.join('## '+r['id']+' '+r['region']+'\n\nInterp. '+r['calendar_mode_as_documented']+'. '+r['note']+' '+r['limitation']+'\n\n'+r['url']+'\n\n' for r in regions)+'## Checked South marriage variant\n\nVIVAH-010: Raman printed101/PDF94 confirms Tamil Ashadha use before Sun reaches Cancer versus Andhra/Karnataka objection. This is that author’s reported variant, not a contemporary survey. Gujarati and Marathi ceremonial presets, folk customs, sunrise/night conventions and exception hierarchies remain uncollated.\n')
# Conflict additions; original nineteen entries stay in corpus.md untouched except verified status annotations.
conf=[
('P2-C01','Neonatal sixth day versus sixth/seventh customary option','VQ Brahmavaivarta2.43.46 “षष्ठाहे”; VQ Brahmakarmasamuccaya21 “षष्ठे सप्तमे वाह्नि यथाचारं”. Variant, not proof that the Purana forbids seventh. Printed editions U.'),
('P2-C02','Bhadra qualified versus reported blanket ban — provisional','VQ Drik Bhadra-vasa: “the period when it resides in Swarga and Patala Loka it is considered auspicious”. A blanket footer ban was reported in research notes but not returned by the current refetch; that side is UNVERIFIED and not promoted to a confirmed verbatim conflict.'),
('P2-C03','Raman Dhruva printed reading confirmed','TRANSCRIBED Raman printed102/PDF95: “Dhruva”. Do not repair it to Vaidhriti. MC1.34–35 has the other general bad-yoga framework (Interp., not a direct same-scope contradiction).'),
('P2-C04','Raman medicine dual/common internal contradiction confirmed','TRANSCRIBED Raman printed168/PDF156: “Chara or Dwiswabhava”; same paragraph “Common signs should be invariably rejected.” Both retained. Kalaprakasika comparative reading remains separately preliminary unless its scan is checked.'),
('P2-C05','Upanayana tithi lists; OCR6 corrected to printed5','TRANSCRIBED Raman printed64/PDF67 rejects “11th, 12th”. Interp. MC5.40 includes11/12; this side has not received a new printed-edition check. Raman list actually hasShukla5, not first-pass OCR6.'),
('P2-C06','Asvalayana general timing and all-time marriage alternative','VQ AsvGS1.4.1 “udag.ayana.āpūryamāṇa.pakṣe”; 1.4.2 “sārvakālam.eke.vivāham.” Alternative authorities within the same typed work, not silently resolved.'),
('P2-C07','Simanta pregnancy month alternatives','VQ AsvGS1.14.1 “caturthe.garbha.māse”; VQ Sankhayana1.22.1 “saptame.māsi.prathama.garbhe”. Apastamba14.1 givesfourth, VrddhaVasistha25.4 gives4/6/8 and Raman57 gives5/7 (Interp. from checked scans). First-pregnancy/prior-pumsavana qualifiers retained.'),
('P2-C08','Durmuhurta Thursday named-slot difference','TRANSCRIBED MC6.54 printed375/PDF429 root “तोयरक्षौ”; quoted Narada there “रक्षःसार्पौ”. Mediated Narada quotation only. Toya could point to Ambu6 or Udakanatha13 in the day sequence; no silent choice or reconciliation.'),
('P2-C09','Varjyam numeric disagreements are printed, not just OCR','TRANSCRIBED Raman printed15/PDF20: “Bharani 4”, “Uttara 1”, “Moola 20”. MC6.49–51/Piyushadhara printed372–374/PDF426–428 gives Bharani24, UttaraPhalguni18, Mula56; PurvaAshadha24 versus Raman20 (Interp. of visually checked numbers). Raman Uttarabhadra number is not independently printed; leave null instead of supplying24.'),
('P2-C10','Raman natal-star nuptials versus marriage scope ambiguity','TRANSCRIBED Raman printed22/PDF27: favourable “nuptials”; adverse “sexual union” and “marriage”. No synonym normalization or invented resolution. Other listed natal-star activities exported individually.'),
('P2-C11','Shashthi deity identification variant','VQ Brahmavaivarta2.43.5 “देवसेनाभिधा च सा”; VQ Drik modern account “देवी कात्यायनी अर्थात छठी दुर्गा”. Named identity variant; no theological harmonization asserted.')]
CONFS=[dict(id=i,title=t,unresolved_evidence=e,status='unresolved',change_status='new',revision='pass2') for i,t,e in conf];dump('conflicts_pass2.json',{'conflicts':CONFS});(P/'conflicts_pass2.md').write_text('# Second-pass conflicts and variants — UNRESOLVED\n\nSee corpus.md C01–C19 for preserved first-pass register. VQ/TRANSCRIBED are short witness quotations; all numeric expansion and scope discussion is Interp.\n\n'+''.join('## '+i+' '+t+'\n\n'+e+'\n\n' for i,t,e in conf))
# Validation is structural and provenance-level, NOT approval of interpretations or astronomical behavior.
errors=[]
missing=set(B)-set(R)
if missing:errors.append('Missing original IDs: '+str(sorted(missing)))
if len(R)!=sum(len(a['rules']) for a in D.values()):errors.append('Duplicate record IDs')
for r in R.values():
 if r['source_class'] not in ['shruti','smriti','purana','jyotisha','nibandha','custom']:errors.append('Invalid source class '+r['id'])
 if r.get('split_from') and r['split_from'] not in R:errors.append('Invalid parent '+r['id'])
 if r.get('scan_evidence'):
  for path in r['scan_evidence']:
   if not (P/path).exists():errors.append('Missing scan '+path)
# Verify short typed quotations in newly downloaded primary witnesses.
quotes=[]
MAP={U.AS:'ashvalayana',U.AP:'apastamba',U.MA:'manu',U.SH:'sankhayana',U.YA:'yajnavalkya',U.BU:'brhadaranyaka',U.BD:'baudhayana_dharma',U.bk:'brahmakarma_21',U.u:'brahmavaivarta_2_43',U.u2:'devibhagavata9_46'}
import unicodedata
def norm(s):return re.sub(r'\s+','',unicodedata.normalize('NFC',s))
for r in R.values():
 if r['id'] not in B and r['url'] in MAP and r.get('quote'):
  ok=norm(r['quote']) in norm((U.S/(MAP[r['url']]+'.txt')).read_text());quotes.append(dict(id=r['id'],exact_whitespace_normalized_match=ok))
  if not ok:errors.append('Typed quotation mismatch '+r['id'])
updated=[r for id,r in R.items() if id in B and r['status']!=B[id]['status']]
counts=dict(activities=len(D),activity_records=len(R),baseline_records=len(B),existing_ids_retained=len(set(B)&set(R)),existing_records_metadata_enriched=len(B),new_evidence_records=sum(c['change_kinds']==['new_evidence'] for c in changes),split_children=sum('split_child' in c['change_kinds'] for c in changes),split_parents=sum('split_parent' in c['change_kinds'] for c in changes),original_verification_upgrades=len(updated),original_interpretation_changes=sum(B[id]['interpretation']!=r['interpretation'] for id,r in R.items() if id in B),factors=len(factors),matrix_rows=len(rows),status_counts=dict(collections.Counter(r['status'] for r in R.values())),source_class_counts=dict(collections.Counter(r['source_class'] for r in R.values())),window_profiles=17,regional_profiles=len(regions),collation_cells=len(coll),selected_verified_collation_cells=sum(bool(c['verified_record_ids']) for c in coll),new_conflicts=len(conf),atomicity_not_reviewed=sum(r['atomicity']=='not_reviewed' for r in R.values()))
validation={**counts,'timestamp':STAMP,'all_25_baseline_Raman_OCR_records_now_T':all(R[i]['status']=='T' for i in U.RAMAN_PAGES),'zero_record_activities':[a for a in D if not D[a]['rules']],'structural_errors':errors,'typed_quote_checks':quotes,'textual_verification':'Incomplete selected-passages tranche, NOT exhaustive source collation; OCR no-hits never absence evidence.','known_limitations':['Remaining first-pass Kalaprakasika OCR records unverified','Some new and retained records still composite; curated children inherit source context','Most expanded primary-source families unprocessed; see scope register','No executable predicate AST, astronomical model, or universal region profile','Original P/T confidence labels do not mean every interpretation is correct','Narada full-PDF transfer cancelled after slow16.5min; OCR/XML retained; public IIIF image endpoint SSL verification failed; neither implies book unavailable']};dump('validation.json',validation)
# Changelog: one row per changed/new/split rule plus all supplementary record IDs.
cl='# CHANGELOG — second pass\n\n'+STAMP+'\n\nAll214 original IDs retained. Metadata enrichment is counted separately from substantive reading/verification changes. Supersedes links point to `ID@pass1`; split parents remain source bundles and must not be counted again as atomic conditions. No repo commits. Architecture directory left untouched.\n\n## Counts\n\n```json\n'+json.dumps(counts,indent=2)+'\n```\n\n## Activity record changes (each ID)\n\n|ID|Changes|Old→new verification|Parent/supersedes|Fields|\n|---|---|---|---|---|\n'
for c in changes:cl+='|'+c['id']+'|'+', '.join(c['change_kinds'])+'|'+str(c['old_status'] or 'new')+'→'+c['new_status']+'|'+str(c['split_from'] or c['supersedes'] or '—')+'|'+', '.join(c['changed_fields'])+'|\n'
cl+='\nFull reasons/content in `changes.json`, live record, and frozen pass1 snapshot.\n\n## Supplementary new records\n\n'+''.join('- WINDOW-'+str(i).zfill(3)+' — new source-profiled algorithm evidence; window_algorithms.json.\n' for i in range(1,18))+''.join('- '+r['id']+' — new incomplete calendar-option profile.\n' for r in regions)+''.join('- '+i+' — new unresolved conflict/variant: '+t+'.\n' for i,t,e in conf)+'\n## Scope and access changes\n\n- Full Piyushadhara/Martanda/Ganapati/Jyotirnibandha and VrddhaVasistha1/2 scans downloaded; selected plates checked, not whole-text collation.\n- Narada OCR/XML downloaded. Full385MB PDF transfer cancelled after slow16.5min; no full PDF claimed. Public IIIF image endpoint failed SSL validation; no TLS bypass attempted.\n- Candidate GRETIL HTML paths for Paraskara/Brhadaranyaka returned404; Brhadaranyaka found via official catalog legacy path; Paraskara not pursued to a rule in this tranche.\n- Direct Purana neonatal sources, three direct Grhyasutra witnesses (Asvalayana/Apastamba/Sankhayana), Dharma-sutra, Smritis and Kanva Upanisad added; expanded universe remains backlog.\n- Existing first-pass generators rebuild old data: do NOT rerun build_corpus.py/finish_corpus.py. Rebuild with pass2_update.py, pass2_windows.py and finalize_pass2.py.\n'
(P/'CHANGELOG.md').write_text(cl)
# Preserve original shared-rule and conflict text, annotate superseded status, regenerate only matrix/inventory sections.
c=(P/'corpus.md').read_text();c=re.sub(r'\n## 10\. Second-pass.*', '',c,flags=re.S);c=re.sub(r'\*\*Second-pass update \(.*?\*\* Full changes:.*?\n\n','',c,flags=re.S)
lead=f'**Second-pass update ({STAMP}): {len(R)} indexed records, all214 original IDs retained; {counts["new_evidence_records"]} new evidence records + {counts["split_children"]} split children, {counts["split_parents"]} retained split parents. {len(factors)} factors, 59 activities. Incomplete research, not a production whitelist.** Full changes: [CHANGELOG](CHANGELOG.md); exact status: [validation](validation.json).\n\n'
c=c.replace('## 1. Status and limits — read first\n\n','## 1. Status and limits — read first\n\n'+lead)
c=c.replace('There are 59 activity files, 214 activity-indexed evidence records, and an explicit 36-factor audit.','The first pass had59 activity files/214 records/36 factors; the updated counts above supersede those counts.')
c=c.replace('The Piyushadhara, Martanda, Ganapati and Jyotirnibandha editions have not been collated against these readings.','Selected Piyushadhara, Martanda and VrddhaVasistha passages are now visually collated; Ganapati/Jyotirnibandha and the remainder still require full collation.')
c=c.replace('Only two page-level checks currently qualify.','All25 original Raman OCR activity records now have direct scan checks; additional selected source pages checked. T marks visually checked source assertions, but a paraphrase remains Interp.')
c=c.replace('Raman simanta and annaprashana allow combustion to be ignored because the prescribed month dominates (OCR preliminary).','Raman simanta and annaprashana combustion exemptions are now scan-checked; Piyushadhara simanta commentary independently quotes the month-prescribed-rite exemption.')
c=c.replace('Raman\'s marriage OCR reads **Dhruva** in a rejected-yoga list; this is an unresolved reading, not silently corrected to Vaidhriti.','Raman marriage scan confirms printed **Dhruva** in the rejected-yoga list; not an OCR-only issue. No correction to Vaidhriti is made.')
c=c.replace('The complete weekday day/night order arrays have not been independently serialized.','Complete day/night arrays and observed VaarVela/KaalVela/KaalRatri indices are now serialized in WINDOW-004/005; Saturday carries two indices in two tables.')
c=c.replace('Exact weekday segment arrays for Rahu/yamaganda/gulika are **not verified in this tranche**.','Modern secondary weekday arrays are now recorded in WINDOW-001/002/003, explicitly1-based Sun→Sat; no new classical attribution is claimed.')
c=c.replace('No numeric offset table is approved.','MC/Piyushadhara numeric offsets and proportional formula now scan-checked in WINDOW-008. Raman printed table separately checked in WINDOW-016; its unusual digits and conflicts are preserved, not repaired.')
c=c.replace('**Chandra-vasa directional table remains entirely U**','A modern institutional Chandra-vasa direction table is now recorded in WINDOW-012 (not a primary-text validation)')
c=c.replace('Tamil/Andhra/Karnataka marriage-month differences are only Raman OCR at present.','Tamil/Andhra/Karnataka marriage-month differences in VIVAH-010 are now Raman scan-checked.')
c=c.replace('Raman III pp19–22 gives another common arithmetic panchaka method using tithi+weekday+star+lagna, modulo9, then activity-specific avoidances (OCR preliminary).','Raman III pp19–22 arithmetic panchaka is now scan-checked (WINDOW-017), with source-specific activity avoidances; Krishna/month tithi indexing still needs clarification.')
c=c.replace('Raman II p15 gives another OCR offset list, with possible Mula and other disagreements.','Raman II p15 table is now scan-checked: printed Bharani4/Uttara1/Mula20 and other differences are preserved in WINDOW-016/P2-C09, not repaired.')
c=c.replace('No independent edition verified. Quotations throughMC/NS/Jyotirnibandha chains are explicitly labelled mediated. Work identity itself must be disambiguated from other Vasishtha texts before assigning verse numbers.','Second pass directly checked selected VrddhaVasistha Raina volume1/2 pages; see rules.json locators. Earlier MC/NS/Jyotirnibandha quotations remain mediated. Identity between these Vasistha works/recensions is not assumed; imprint/year stillU.')
c=c.replace('### S09–S11. Martanda, Ganapati, Jyotirnibandha (available, not collated)','### S09–S11. Martanda, Ganapati, Jyotirnibandha (available; selected passages only)')
c=c.replace('### C11. Tuesday land purchase (one side scan-verified)','### C11. Tuesday land purchase (both source sides now scan-verified)')
c=c.replace('Interp. Raman XII p137 OCR: Mon/Wed/Thu/Sat, says some ancients permitTue but rejects it himself. **Raman-side verbatim scan quote still unverified.**','TRANSCRIBED Raman XII printed137/PDF130: “Tuesday should be rejected.” Interp. Mon/Wed/Thu/Sat; some ancients permitTue but author rejects it.')
c=c.replace('All following are **Interp., OCR preliminary, not verified verbatim conflicts**:','First-pass preliminary list retained below. Second-pass overrides: medicine dual/common and marriage Dhruva are now printed-scan confirmed (P2-C03/04); typhoid comparison remains unverified. Other entries retain their stated scope.')
mat='## 4. Master activity × factor matrix\n\n'+f'{len(factors)} factors; A=typed/scan assertion, O=secondary/OCR only, U=no independently indexed assertion. Shared windows never auto-fill activities; evidence bundles and children are not independent authorities.\n\n'
for i in range(0,len(factors),6):
 fs=factors[i:i+6];mat+='### Panel '+str(i//6+1)+'\n\n|Activity|'+'|'.join(fs)+'|\n|---|'+'|'.join('---' for f in fs)+'|\n'+''.join('|['+r['activity']+']('+r['activity']+'.md)|'+'|'.join(r[f] for f in fs)+'|\n' for r in rows)+'\n'
mat+='## 5. Activity inventory and coverage\n\n|Activity|Total records|New incl.split|Scan checked|Typed|Preliminary|Indexed factors|\n|---|---|---|---|---|---|---|\n'+''.join('|['+r['activity']+']('+r['activity']+'.md)|'+str(r['records'])+'|'+str(r['new_records'])+'|'+str(r['scan_checked'])+'|'+str(r['typed'])+'|'+str(r['preliminary'])+'|'+str(r['indexed_factors'])+'/'+str(len(factors))+'|\n' for r in coverage)+'\nDetailed missing factors: coverage_pass2.tsv.\n\n'
c=re.sub(r'## 4\. Master activity × factor matrix.*?(?=## 6\.)',mat,c,flags=re.S)
gaptext='''## 8. Unverified, uncollated and access register

- Exhaustiveness remains unfulfilled: see source_scope_register and354-cell collation ledger. No OCR negative is absence evidence.
- Chhathi now has12 typed-witness records, including primary-work day6 and paddhati6/7 options. Printed editions and event-day/night counting conventions remainU. Do not confuse monthly Shashthi or solar Chhath.
- Contracts now have stage-specific sandhana, sale/purchase, Mercury-hora written-agreement and documentary Smriti evidence; no universal classical contract-signature whitelist.
- All25 baseline Raman OCR activity records scan-checked; remaining9 originalO records are non-Raman preliminary evidence. Typhoid comparison and other uncaptured general Raman material still need collation.
- Complete six-work×59-activity collation and enlarged Shruti/Smriti/Purana/Agama/nibandha/custom universe remain unfinished; source availability is not the same as extraction.
- Primary tagged evidence is not complete factor coverage. Astronomy, interval endpoints, source-specific tithi conventions, complete apavada graphs, Gregorian region mapping and all ceremonial regional presets remain open.
- MC/Piyushadhara varjyam and named day/night windows, modern arrays and Raman panchaka checked as source profiles, not universal defaults. Bhadra face/tail, Thursday Toya ambiguity and conflicts remain unresolved.
- Most untouched original records still need atomicity review; children inherit parent context and are not independent witnesses.
- Narada full385MB PDF transfer cancelled after slow16.5min; OCR/XML retained. Public IIIF endpoint failed SSL validation, no bypass. This is not a claim that the source is unavailable.
- Candidate GRETIL paths for Paraskara/Brhadaranyaka returned404; Brhadaranyaka located successfully through official catalog legacy URL. Paraskara original not extracted here.
- Source snapshots/e-text licenses remain local; no SwissEphemeris, AGPL/GPL source code, commits or changes to architecture/. GRETIL/scan/text licenses are NOT relicensed MIT.

'''
c=re.sub(r'## 8\. Unverified, uncollated and inaccessible register.*?(?=## 9\.)',gaptext,c,flags=re.S)
deliver='''## 9. Deliverables and validation

- corpus.md, all59 activity markdown files, rules.json and activity_factor_matrix.tsv/json updated in place.
- CHANGELOG.md and changes.json enumerate every changed/new/split activity ID. Original214 IDs retained; revisions/pass1_snapshot preserves old data.
- validation.json gives current counts, quote/link/ID checks and limitations; coverage_pass2.tsv covers every activity/factor.
- window_algorithms.md/json (17 source profiles), regional_profiles.md/json (4 incomplete profiles), conflicts_pass2.md/json (11 unresolved additions).
- collation_register.tsv/json (354 cells) and source_scope_register.tsv/json distinguish searched/selected/unprocessed evidence.
- PASS2_REPORT.md summarizes outcome, full activity record counts, integration cautions and file list. file_inventory.tsv and sources_sha256.tsv provide hashes.
- Rebuild using pass2_windows.py followed by finalize_pass2.py (imports pass2_update.py). Do NOT rerun original build_corpus.py/finish_corpus.py, which reconstruct only pass1.

'''
c=re.sub(r'## 9\. Deliverables and validation.*',deliver,c,flags=re.S)
c+='\n## 10. Second-pass findings and expanded source scope\n\n'+f'Updated {STAMP}. See [CHANGELOG](CHANGELOG.md), [11 new conflicts](conflicts_pass2.md), [source scope](source_scope_register.tsv), and [354-cell collation ledger](collation_register.tsv).\n\n'
c+='### Resolved verification gaps\n\n- Neonatal Shashthi directly attested in Brahmavaivarta2.43.46 and Devibhagavata9.46.46–47. Distinct from monthly ShuklaShashthi and solar Chhath. A later paddhati permits6/7 by custom; day-counting/printed editions still U.\n- Contract subtypes separated: sandhana friendship/alliance, kraya/vikraya, lending/borrowing, written agreement. Piyushadhara glosses Hari asDvadashi, NOT Leo lagna. Drik MercuryHora specifically mentions written agreements. Yajnavalkya2.84–87 adds documentary requirements, NOT auspicious timing.\n- All25 baseline Raman OCR activity records visually checked. Upanayana5 versus OCR6 corrected. Dhruva and the medicine dual/common contradiction are printed.\n- MC/Piyushadhara varjyam offsets, day/night durmuhurta sequences, modern day/night Choghadiya arrays, modern Rahu/Yamaganda/Gulika indices, hora cycle, Chandra-vasa and Bhadra-loka profiles serialized without universal precedence. Raman panchaka and varjyam tables independently checked, disagreements retained.\n- Asvalayana/Apastamba/Sankhayana Grhyasutras, Baudhayana Dharmasutra, Manu/Yajnavalkya and Kanva Brhadaranyaka supply direct ritual what/when/where prescriptions. Their source classes are explicit; these are not automatically elective muhurta rules.\n\n'
c+='### Still unresolved — do not call this exhaustive\n\n- Six-source×59-activity complete verse-by-verse collation is NOT done; OCR search performed across all354 cells, selected passages checked only. Ganapati/Narada have no newly emitted direct scan rule in this tranche; Jyotirnibandha selected simanta/cattle passages now checked. VrddhaVasistha recension identity versus quoted earlier Vasistha remains open.\n- All-Veda/Brahmana/Grhyasutra/Dharmasutra/Smriti/Purana/Agama/nibandha/custom scope is a large explicit backlog, not fulfilled by the small verified tranche. No actual Agama record was misclassified to force the supplied enum.\n- Gujarati/Marathi/North/South complete ceremonial presets and ethnographic folk customs remain unverified. Modern calendar-mode options carry Drik own disclaimer.\n- Thursday Toya mapping, source differences in durmuhurta, Raman varjyam unusual digits, Bhadra face/tail, Krishna panchaka tithi-index convention, complete eclipse/apavada propagation and astronomical boundary conventions remain open.\n- Curated split parents/children are an incremental migration, not full atomization. Source bundles retain compound context; records markednot_reviewed require further review. No executable predicate AST is claimed.\n- Clean-room: factual/interpretive research only; no SwissEphemeris or GPL/AGPL code consulted; source quotations/e-text licenses are NOT relicensed MIT. Downloaded sources stay local, not committed. No repo or architecture directory was changed.\n\n'
c+='### Second-pass source/edition additions\n\n- MC with Govinda Piyushadhara Sanskrit and KedarDattJoshi Pitambara Hindi, local660-page witness; selectedPDF138–139,161–162,288,426–429 checked. Imprint/year not fully verified.\n- MuhurtaMartanda with Martandavallabha commentary, local148-page witness; miscellaneous14 commentary PDF132 checked; whole treatise uncollated.\n- VrddhaVasisthaSamhita Raina Sanskrit/Hindi vol1/2,362/464pages, selectedvol1PDF231 andvol2PDF33–34,41–42 checked; year/imprint U.\n- Asvalayana Grhyasutra Stenzler1864; Sankhayana Oldenberg IndischeStudienXV13–116; Apastamba SanskritNet witness notproofread/printU; Manu GRETILKulluka/Medhatithi editions and variants; Yajnavalkya AcharyaNirnayasagara1949; BaudhayanaDharmasutra Hultzsch1922/Pandeya1972; BrhadaranyakaKanva checked by e-text editors against Limaye/Vadekar1958. Exact URLs/locators in rules.json and source_scope_register. Typed is not scan-collated.\n\nCurrent machine exports and validation are authoritative for counts; older source references are retained where scope has not been newly collated.\n'
(P/'corpus.md').write_text(c)
# Human handoff report with complete per-activity counts and explicit partial status.
report='# Second-pass report — PARTIAL, not exhaustive\n\n'+STAMP+'\n\n'+json.dumps(counts,indent=2)+'\n\n## Main outcomes\n\n- Chhathi12 records, including direct Brahmavaivarta/Devibhagavata neonatal witnesses; sixth-day versus customary6/7 preserved.\n- Contract subtypes now explicit; Hari=Dvadashi in Piyushadhara, not Leo lagna; modern Mercury hora expressly covers written agreements; Yajnavalkya records document-form/date fields, not favourable timing.\n- All25 baseline Raman OCR activity records now visually checked; upanayana5 (not OCR6), Dhruva and medicine common-sign contradiction confirmed.\n- Selected Piyushadhara, Martanda, VrddhaVasistha and Jyotirnibandha passages;17 shared window profiles; primary Grhya/Dharma/Smriti/Upanisad ritual prescriptions added.\n\n## Main conflicts kept unresolved\n\nMedicine dual/common internal contradiction; upanayana11/12 rejection versus MC list; printed Raman varjyam digits versus MC; simanta4/6/8 versus5/7 and school-specific4/7; durmuhurta Thursday Toya/Rakshasa versus quoted Narada Rakshasa/Sarpa; natal-star nuptials versus marriage wording; Shashthi Devaseṇa versus modern Katyayani account. Existing Tuesday land-purchase conflict now scan-checked on both sides. Full register: conflicts_pass2.md plus corpus C01–C19.\n\n## Remaining gaps\n\nOnly selected passages, NOT full354-cell collation. Ganapati/Narada direct scan extraction remains unfinished; broad Veda/Brahmana/Purana/Agama/nibandha/custom scope largely backlog. Regional ceremonial presets and192 original records atomicity review remain unfinished.9 non-Raman OCR records remain. No executable predicate AST or ephemeris supplied. Narada full scan transfer was stopped after slow16.5min; OCR/XML saved, no source-unavailable claim.\n\n## Rule Architect integration\n\n- All214 original IDs stable. New IDs append; split children use-Cnn suffix and split_from.\n-21 retained split parents are source_bundle records, NOT extra atomic conditions; do not double-count. Child conditions inherit full parent context.\n- source_class/text_type/edition/chapter_verse added; U locators are explicit. Every interpretation is Interp.; T only indicates its source assertion was visually checked.\n- Scope rules, documentary/ritual prescriptions and election rules must remain distinct. Matrices do not inherit shared windows as approvals.\n- New factors: age,calendar_recording,deity,disha_shool,event_relative_day,procedure,ritual_direction,ritual_location,sequence,time_of_day.\n- Existing architecture/ was not modified; reconcile its original214-record caches intentionally. Rebuild using pass2_windows.py and finalize_pass2.py, NOT old first-pass generators.\n\n## Per-activity coverage\n\n|Activity|Total|New incl.split|Scan-checked assertions|Typed|Preliminary|Indexed factors|\n|---|---|---|---|---|---|---|\n'+''.join('|'+r['activity']+'|'+str(r['records'])+'|'+str(r['new_records'])+'|'+str(r['scan_checked'])+'|'+str(r['typed'])+'|'+str(r['preliminary'])+'|'+str(r['indexed_factors'])+'/'+str(len(factors))+'|\n' for r in coverage)+'\nDetailed missing-factor list is coverage_pass2.tsv. Counts include evidence bundles and children, not unique primary passages.\n\n## Files\n\nCore: corpus.md; rules.json; activity_factor_matrix.tsv/json; validation.json; CHANGELOG.md; changes.json; coverage_pass2.tsv; file_inventory.tsv; sources_sha256.tsv.\n\nNew supplements: window_algorithms.md/json; regional_profiles.md/json; conflicts_pass2.md/json; collation_register.tsv/json; source_scope_register.tsv/json; PASS2_REPORT.md.\n\nReproducers: pass2_update.py; pass2_windows.py; finalize_pass2.py. Sources and scan checks: sources/pass2/. Frozen baseline: revisions/pass1_snapshot/.\n\nActivity files:\n\n'+''.join('- '+aid+'.md\n' for aid in D)
(P/'PASS2_REPORT.md').write_text(report)
# Inventory built last, excludes itself and volatile caches; include source hashes separately.
files=[x for x in P.rglob('*') if x.is_file() and '__pycache__' not in x.parts and x.name not in ['file_inventory.tsv','sources_sha256.tsv']]
inv=[];src=[]
for f in sorted(files):
 rel=str(f.relative_to(P));h=hashlib.sha256(f.read_bytes()).hexdigest();row=dict(path=rel,bytes=f.stat().st_size,sha256=h);inv.append(row)
 if rel.startswith('sources/'):src.append(row)
tsv('file_inventory.tsv',inv,['path','bytes','sha256']);tsv('sources_sha256.tsv',src,['path','bytes','sha256'])
print(json.dumps(counts,indent=2));print('structural_errors',errors);print('inventory files',len(inv))
if errors:raise SystemExit(1)
