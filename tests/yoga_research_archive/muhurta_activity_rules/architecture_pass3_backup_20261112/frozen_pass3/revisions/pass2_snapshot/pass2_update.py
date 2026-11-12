"""Research-only pass2; consumes frozen pass1, never renumbers IDs. Not app code."""
from pathlib import Path
import json,copy,re,csv,hashlib,datetime,collections
P=Path('/workspace/research/muhurta_activity_rules');S=P/'sources/pass2'
base=json.loads((P/'revisions/pass1_snapshot/rules.json').read_text());D=copy.deepcopy(base)
B={r['id']:copy.deepcopy(r) for a in base.values() for r in a['rules']};changes=[]
MC='https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः';PY='https://archive.org/details/muhurta-chintamani-kedar-datt-joshi';MM='https://archive.org/details/crzy-muhurta-martanda-with-martanda-vallabha-commentary';JN='https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H'
for aid,a in D.items():
 for r in a['rules']:
  if 'Nirnayasindhu' in r['citation'] or 'Dharmasindhu' in r['citation']:cl='nibandha';tt='ritual_digest'
  else:cl='jyotisha';tt='modern_compilation' if 'Drik' in r['citation'] or 'Raman' in r['citation'] else 'electional_treatise'
  r.update(source_class=cl,text_type=tt,change_status='metadata_enriched',revision='pass2',supersedes=r['id']+'@pass1',record_type='evidence_assertion',atomicity='not_reviewed',quote_kind='VQ' if r['quote'] else 'Interp.')
  if r.get('transcribed'):r['quote_kind']='TRANSCRIBED'
def get(id):return next(r for a in D.values() for r in a['rules'] if r['id']==id)
def patch(id,**kw):get(id).update(kw)
def new(aid,f,txt,cite,url,quote='',status='P',source_class='jyotisha',text_type='electional_treatise',**kw):
 a=D[aid];nums=[int(r['id'].rsplit('-',1)[1]) for r in a['rules'] if re.fullmatch(aid.upper()+r'-\d+',r['id'])];n=max(nums,default=0)+1;id=aid.upper()+'-'+str(n).zfill(3)
 r=dict(id=id,factor=f,interpretation=txt,citation=cite,url=url,quote=quote,status=status,source_class=source_class,text_type=text_type,change_status='new',revision='pass2',record_type='atomic_condition',atomicity='single_editorial_condition',quote_kind='VQ' if quote else 'Interp.');r.update(kw);a['rules'].append(r);return id

def split(id,conds):
 r=get(id);r.update(record_type='source_bundle',atomicity='split_parent_retained',change_status='changed_and_split',split_children=[])
 for n,(f,txt) in enumerate(conds,1):
  child=copy.deepcopy(r);cid=id+'-C'+str(n).zfill(2);child.update(id=cid,factor=f,interpretation=txt,split_from=id,change_status='split',record_type='atomic_condition',atomicity='single_editorial_condition',quote='',quote_kind='Interp.');child.pop('split_children',None);child.pop('supersedes',None);child.pop('transcribed',None);child.pop('transcribed_2',None)
  aid=id.rsplit('-',1)[0].lower();D[aid]['rules'].append(child);r['split_children'].append(cid)
 # Children inherit evidence confidence, source and contextual qualifiers; never independently promote an OCR parent.

# STEP1: neonatal rite, distinguished from monthly Shashthi and solar Chhath.
D['chhathi_shashthi_puja']['scope']='Neonatal day-relative Shashthi puja now attested in primary-work typed witnesses; sixth/seventh-night options preserved. Not Kartika solar Chhath or a generic lunar-Shashthi election. Printed editions of these typed witnesses remain uncollated.'
u='https://www.satsangdhara.net/brahmaV/adhyaya-02-43.htm'
new('chhathi_shashthi_puja','event_relative_day','Neonatal worship in the lying-in room on the sixth day; this passage is event-relative, not lunar tithi6.','Brahmavaivartapurana Prakrtikhanda2.43.46; typed Satsangdhara edition unspecified',u,'बालानां सूतिकागारे षष्ठाहे यत्‍नपूर्वकम्',source_class='purana',text_type='mahapurana',relative_day=6,day_counting='birth-inclusive/sunrise convention not specified by this verse')
new('chhathi_shashthi_puja','event_relative_day','The same verse also prescribes worship on the twenty-first day; distinct event from neonatal sixth-day worship.','Brahmavaivartapurana2.43.46',u,'चैकविंशतिवासरे',source_class='purana',text_type='mahapurana',relative_day=21)
new('chhathi_shashthi_puja','tithi','Monthly Shukla Shashthi festival is separately prescribed; do not transfer this lunar-tithi condition to the neonatal sixth-day clause.','Brahmavaivartapurana2.43.45',u,'प्रतिमासेषु शुक्लषष्ठ्यां',source_class='purana',text_type='mahapurana',stage='monthly_shashthi_not_neonatal')
u2='https://satsangdhara.net/devi/devi09-46.htm'
new('chhathi_shashthi_puja','event_relative_day','Independent named-work witness also places neonatal worship on day6; textual parallel does not establish independent transmission.','Devibhagavatapurana9.46.46–47; typed Satsangdhara edition unspecified',u2,'बालानां सूतिकागारे षष्ठाहे',source_class='purana',text_type='mahapurana',relative_day=6)
bk='https://vishvasa.github.io/vedAH_yajuH/taittirIyam/sUtram/baudhAyanaH/gRhyam/paddhatiH/brahma-karma-samuchchayaH/2_saMskArakANDam/21_ShaShThIpUjA/'
new('chhathi_shashthi_puja','event_relative_day','Baudhayaniya Brahmakarmasamuccaya allows the sixth OR seventh birth-relative day according to custom; this is a later paddhati, not a direct Baudhayana Grhyasutra verse.','Baudhayaniya Brahmakarmasamuccaya, Samskarakanda21, opening/procedure; typed witness, print edition U',bk,'शिशुजननात्षष्ठे सप्तमे वाह्नि यथाचारं',source_class='nibandha',text_type='ritual_paddhati',relative_day_options=[6,7],conflict_ids=['P2-C01'])
new('chhathi_shashthi_puja','time_of_day','Procedure specifies first yama of the night; quoted Samskararatnamala says pradosha. Do not equate first-yama and pradosha numerically without a source-specific definition.','Brahmakarmasamuccaya Samskarakanda21 procedure',bk,'रात्रेः प्रथमयामे',source_class='nibandha',text_type='ritual_paddhati')
new('chhathi_shashthi_puja','apavada','Drik explicitly says no special muhurta is required because this is performed on the sixth birth-relative day. This is modern guidance; do not invent planetary exemptions attributed to the Purana.','Drik Shashthi-puja note; modern Hindi webpage','https://www.drikpanchang.com/shubh-dates/sanskara/shashthi-puja/shashthi-puja-dates.html?lang=hi','किसी विशेष मुहूर्त की आवश्यकता नहीं होती है।',text_type='modern_compilation')

# STEP2: actual transaction/relationship subtypes, not a fabricated universal contract list.
D['contracts']['scope']='Written agreement has modern explicit Mercury-hora evidence. Classical sandhana concerns friendship/alliance; buying, selling, lending and borrowing retain distinct subtypes. None implies a universal signature-time whitelist.'
new('contracts','hora','Mercury hora is specifically recommended for finalizing a written agreement.','Drik Hora, Mercury Hora subsection','https://www.drikpanchang.com/muhurat/hora.html','finalizing written agreement',text_type='modern_compilation',stage='written_agreement')
for f,txt in [('nakshatra','For sandhana (friendship/alliance), Pushya/Anuradha/Purva Phalguni.'),('tithi','For sandhana, Ashtami or Dvadashi (the Hari term is glossed Dvadashi by Piyushadhara).'),('karana','For sandhana, Taitila karana.'),('vara','For sandhana, a benefic weekday; no new decoded numerical whitelist inferred here.'),('lagna_shuddhi','For sandhana, lagna aspected by Venus in the root; commentary additionally quotes Venus in lagna as an alternative authority.')]:
 new('contracts',f,txt,'MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162',PY,status='T',stage='sandhana_friendship',scan_pages=[161,162],print_pages=[107,108],witness='piyushadhara')
for f,txt in [('nakshatra','Generic purchasing: Revati,Shatabhisha,Ashvini,Swati,Shravana,Chitra (MC2.16).'),('nakshatra','Do not sell in buying-stars or buy in selling-stars; preserve transaction side rather than intersecting the lists (MC2.16).')]:new('contracts',f,txt,'MC2.16 typed witness; print collation U',MC,stage='krayavikraya')
new('contracts','other_doshas','Vyavahara is polysemous: legal procedure, commercial dealing and lending are not automatically a single modern contract activity. No election inferred from a dharma-law document-form prescription.','Editorial disambiguation based on MC2.16–17,27,42 and Manu8.4–7',MC,status='W',record_type='scope_guardrail')
# Direct commentarial corroboration, not an upgrade of Raman without its own plate.
new('simantonnayana','guru_shukra_asta','Piyushadhara quotes Brhaspati: Guru/Shukra combustion not a defect in month-prescribed rites; applied here in simanta commentary.','MC Samskaraprakarana5.8 commentary, Piyushadhara printed234/PDF288',PY,status='T',scan_pages=[288],print_pages=[234],witness='piyushadhara',quote_kind='Interp.',attributed_authority='Brhaspati via Govinda Piyushadhara')
# Martanda directly checked: lending/borrowing not all contracts.
new('loans','lagna','Martanda prescribes movable lagna for lending/investment under kusida-vyavahara.','Muhurta Martanda, commentary to miscellaneous v14, printed128/PDF132',MM,status='T',scan_pages=[132],print_pages=[128],witness='martanda',stage='lending')
new('loans','vara','Martanda commentary says do not borrow on Tuesday.','Muhurta Martanda miscellaneous v14 commentary, printed128/PDF132',MM,status='T',scan_pages=[132],print_pages=[128],stage='borrowing')
new('debt_repayment','vara','Martanda commentary permits debt discharge on Tuesday; distinct from Tuesday borrowing prohibition.','Muhurta Martanda miscellaneous v14 commentary, printed128/PDF132',MM,status='T',scan_pages=[132],print_pages=[128])
# STEP5: all25 first-pass Raman OCR records visually checked against their own scan.
RAMAN_PAGES={
'VIVAH-010':[94],'VIVAH-011':[94],'VIVAH-012':[94,95],'VIVAH-013':[95],
'SIMANTONNAYANA-007':[62],'SIMANTONNAYANA-008':[63],'SIMANTONNAYANA-009':[62],
'PUMSAVANA-007':[61],'PUMSAVANA-008':[61,62],'NAMKARANA-006':[63],
'ANNAPRASHANA-009':[65],'UPANAYANA-008':[67,68],'GRIHA_PRAVESH_NEW-007':[129],
'PROPERTY_PURCHASE-002':[130],'PROPERTY_PURCHASE-003':[130],'PROPERTY_PURCHASE-004':[130],
'GOLD_JEWELLERY_PURCHASE-001':[103,104],'BUSINESS_SHOP_OPENING-002':[105],
'SURGERY_MEDICAL-002':[155],'SURGERY_MEDICAL-003':[155,156],'LOANS-003':[104],'LOANS-004':[104],
'LEGAL_MATTERS-001':[164],'LEGAL_MATTERS-002':[164],'MEDICINE_PREPARATION-002':[156]}
for id,ns in RAMAN_PAGES.items():
 patch(id,status='T',change_status='scan_verified',scan_pages=ns,scan_evidence=[f'sources/pass2/scan_checks/Raman_pdf{n}.png' for n in ns],verification_method='direct_visual_reading',quote_kind='Interp.',edition='B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified')
patch('UPANAYANA-008',interpretation='Printed p64: Shukla2/3/5/7/10/13 and Krishna1/2/3 auspicious; reject4/8/9/11/12/14/full/new Moon. Some favour13;14 allowed if boy above prescribed age. First-pass OCR interpretation includingShukla6 was wrong.',change_status='corrected_and_scan_verified',transcribed='11th, 12th',quote_kind='TRANSCRIBED',conflict_ids=['P2-C05'])
patch('VIVAH-013',interpretation='Scan confirms printed Dhruva in rejected list with Vyatipata,Mrityu,Ganda,Vajra,Shula,Vishkambha,Atiganda,Vyaghata,Parigha. This is not merely an OCR error; keep printed reading unresolved.',change_status='corrected_and_scan_verified',transcribed='Dhruva',quote_kind='TRANSCRIBED',conflict_ids=['P2-C03'])
patch('MEDICINE_PREPARATION-002',interpretation='The printed text itself permits Chara or Dwiswabhava and immediately rejects common signs. Both incompatible clauses verified; do not repair to fixed signs.',change_status='corrected_and_scan_verified',transcribed='Chara or Dwiswabhava',transcribed_2='Common signs should be invariably rejected.',quote_kind='TRANSCRIBED',conflict_ids=['P2-C04'])
patch('PROPERTY_PURCHASE-002',transcribed='Tuesday should be rejected.',quote_kind='TRANSCRIBED',conflict_ids=['C11'])
# Newly recovered omissions from these inspected pages, each condition separate.
for aid,f,txt,page,pr in [
 ('pumsavana','masa','Third pregnancy month when pregnancy signs evident.',61,56),
 ('pumsavana','tithi','Reject4/6/8/9/12/14/full/new Moon for pumsavana in Raman.',61,56),
 ('pumsavana','vara','Mon/Wed/Thu/Fri favourable for pumsavana in Raman; differs from MC/NS Sun/Tue/Thu.',61,56),
 ('namkarana','tithi','Raman naming rejects4/6/8/9/12/14/full/new Moon.',63,58),
 ('namkarana','lagna_shuddhi','Raman naming requires eighth house unoccupied.',63,58),
 ('annaprashana','masa','Raman first food months6/8/9/12.',64,59),
 ('annaprashana','lagna_shuddhi','Raman first food requires tenth house unoccupied.',64,59),
 ('karnavedha','time_of_day','Raman ear boring allows forenoon or afternoon, never night.',65,60),
 ('upanayana','time_of_day','Raman upanayana before noon.',68,65),
 ('griha_pravesh_new','apavada','Raman house-entry not when wife pregnancy exceeds six months.',129,136),
 ('surgery_medical','vara','Historical Raman surgical election: Tuesday or Saturday; never delay actual clinical care.',155,167),
 ('surgery_medical','tithi','Historical Raman surgery: rikta4/9/14.',155,167),
 ('surgery_medical','nakshatra','Historical Raman surgery: Ardra,Jyeshtha,Ashlesha,Mula.',155,167),
 ('medicine_preparation','lagna_shuddhi','Historical Raman medicine preparation: sixth,seventh,eighth unoccupied.',156,168),
 ('medicine_preparation','vara','Historical Raman medicine preparation: Sun/Mon/Wed/Thu/Fri.',156,168),
 ('medicine_preparation','tithi','Historical Raman medicine preparation:1/6/8/4/9/14/11.',156,168),
 ('contracts','vara','Raman selling for profit prefersMon/Wed/Thu; Tue avoided,Friday unpropitious,Saturday middling. Sales-specific, not all contracts.',105,112)]:
 new(aid,f,txt,f'Raman Muhurtha first-edition1948, printed{pr}/PDF{page}','https://archive.org/details/in.ernet.dli.2015.128092',status='T',text_type='modern_compilation',scan_pages=[page],print_pages=[pr],scan_evidence=[f'sources/pass2/scan_checks/Raman_pdf{page}.png'])

# STEP6: curated single-condition children. Parent IDs remain as non-atomic evidence bundles.
split('PUMSAVANA-008',[('lagna_shuddhi','Pumsavana: eighth house empty.'),('lagna_shuddhi','Pumsavana: benefics in kendra or trikona.'),('lagna_shuddhi','Pumsavana: Moon in lagna or12 favourable.'),('lagna_shuddhi','Pumsavana: Venus aspect on lagna favourable.')])
split('VIVAH-011',[('paksha','Raman marriage rejectsKrishna11 throughamavasya.'),('tithi','Raman marriage rejectsrikta4/9/14.'),('tithi','Raman marriage rejects8/12/6.'),('tithi','Raman marriage prefersShukla2/3/5/7/10/11/13.')])
split('VIVAH-012',[('vara','Raman marriage prefersMon/Wed/Thu/Fri.'),('vara','Raman marriage treatsSun/Sat asmiddling.'),('vara','Raman marriage rejectsTuesday.')])
split('VIVAH-003',[('lagna_shuddhi','MC marriage: no planet7from lagna orMoon (jamitra).'),('lagna_shuddhi','MC marriage: Mars8 disfavoured, exceptions in6.88 remain.'),('lagna_shuddhi','MC marriage: Venus6 disfavoured, exceptions in6.88 remain.'),('lagna_shuddhi','MC marriage: Moon/lagna lord not6/8, preserve6.86–88 context.')])
split('SIMANTONNAYANA-007',[('masa','Raman simanta in pregnancy month5 or7.'),('other_doshas','Raman simanta ordained onlyfirstconception.'),('apavada','Raman simanta missed prescribed month: performbefore delivery (Shankha attribution).')])
split('GRIHA_PRAVESH_NEW-007',[('lagna','Raman new-entry fixedsign best.'),('lagna','Raman new-entry dualsign ordinary.'),('lagna','Raman new-entry movablesign prohibited unlessnavamshaTaurus.'),('lagna_shuddhi','Raman new-entry eighth empty.'),('tara_bala','Raman new-entry natalstar praised.'),('chandra_bala','Raman new-entry natalMoonsign praised.'),('lagna','Raman new-entry natallagna praised.')])
split('PROPERTY_PURCHASE-004',[('lagna','Raman final landnegotiations preferfixedlagna.'),('lagna_shuddhi','Raman final landnegotiations Jupiterkendra/trikona.'),('lagna_shuddhi','Raman final landnegotiations Mars11.'),('lagna_shuddhi','Raman final landnegotiations Marsnotlagna.'),('lagna_shuddhi','Raman landnegotiations lagna/seventh lords harmonious.'),('lagna_shuddhi','Raman landnegotiations avoid11thlord12.')])
split('PROPERTY_PURCHASE-003',[('nakshatra','Raman landpurchase star list exactly as parent PROPERTY_PURCHASE-003.'),('tithi','Raman landpurchase rejectsrikta4/9/14.')])
split('LOANS-003',[('nakshatra','Raman lending excludesKrittika/Magha/Mula/Shatabhisha/UttaraPhalguni/Punarvasu/natalstar.'),('nakshatra','Raman borrowing excludesKrittika/Mula/Punarvasu/Dhanishtha/natalstar.')])
split('LOANS-004',[('vara','Raman lendingTue/Fri inauspicious.'),('tithi','Raman lending forbidden onSaturday-amavasya conjunction; compound isone predicate, not standaloneSaturdayban.'),('chandra_bala','Raman lending MoonScorpio adverse; transitingMoon signnot natalstrength.')])
split('LEGAL_MATTERS-001',[('nakshatra','Raman filing suit star list as parent LEGAL_MATTERS-001.'),('vara','Raman filing suit rejectsTue/Sat; do not misslegaldeadlines.')])
split('LEGAL_MATTERS-002',[('lagna_shuddhi','Raman filing suit Jupitertrikona.'),('lagna_shuddhi','Raman filing suit nomalefic6.'),('lagna_shuddhi','Raman filing suit lagna/sixthlords farapart; numericorb unspecified.'),('lagna','Raman filing suit Arieslagna OR Ariesnavamsha.'),('apavada','Raman beneficskendras indicatepeace, not permissiontoignoreotherclauses.')])
split('SURGERY_MEDICAL-002',[('paksha','Historical Raman surgery preferswaxingMoon; clinicalcareoverrides.'),('tithi','Historical Raman surgery avoidsexactfullMoon; clinicalcareoverrides.'),('chandra_bala','Historical Raman surgery avoidsMooninnatalMoonsign.'),('other_doshas','Historical Raman surgery avoidsbodypart correspondingtotransitMoonsign; no anatomicaltablederived.')])
split('SURGERY_MEDICAL-003',[('lagna_shuddhi','Historical Raman surgery eighthunoccupied.'),('other_doshas','Historical Raman surgery Marspowerful.'),('lagna_shuddhi','Historical Raman surgery fortifybodyparthouse; numericmappingnotfullyextracted.'),('other_doshas','Historical Raman surgery avoidMars-Saturn mutualaspect.')])
split('MEDICINE_PREPARATION-002',[('lagna','Raman medicinepreparation permitsmovableORdualsigns, printedclause1.'),('lagna','Raman medicinepreparation rejectscommonsigns, printedclause2; conflictswithdualinclusion.')])
split('BUSINESS_SHOP_OPENING-002',[('vara','Raman buyingstockforbusiness prefersThursday.'),('tithi','Raman buyingstockforbusiness prefers10.'),('nakshatra','Raman buyingstockforbusiness prefersPushya.'),('vara','Raman buyingstockforbusiness rejectsTuesday.'),('lagna_shuddhi','Raman buyingstockforbusiness strengthensMercury.'),('lagna_shuddhi','Raman buyingstockforbusiness strengthenssecondlord.'),('lagna_shuddhi','Raman buyingstockforbusiness strengthenssecondhouse.'),('other_doshas','Raman buyingstockforbusiness avoidsMercuryafflictedbyMars.')])
split('GOLD_JEWELLERY_PURCHASE-001',[('other_doshas','Raman jewellerypurchase Sunwellplaced/aspected.'),('chandra_bala','Raman jewellerypurchase Moonwellplaced/aspected; notanatalMoonrelativepredicate.')])
# Further first-pass composite examples, retaining exact context in original bundle.
split('ANNAPRASHANA-002',[('tithi','MC annaprashana rejectsrikta4/9/14.'),('tithi','MC annaprashana rejectsnanda; exactscopeconflictswithMarathipratipadaglossa andrequirescommentary.'),('tithi','MC annaprashana rejects8/amavasya/dvadashi.')])
split('KARNAVEDHA-004',[('lagna_shuddhi','MC karnavedha eighthclear.'),('lagna_shuddhi','MC karnavedha beneficskendra/trikona/3/11.'),('lagna_shuddhi','MC karnavedha malefics3/6/11.'),('lagna_shuddhi','MC karnavedha Jupiterlagnaespeciallygood.')])
split('GARBHADHANA-003',[('vara','MC garbhadhana rejectsTue/Sun/Sat.')])
# The above one-condition parent is retained as a structural demonstration, not counted as decomposed composite.
# Export extensions are executed by finalize_pass2.py after supplementary data files are ready.
# Scope addition: direct ritual-prescription literature, kept distinct from election.
AS='https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm'
AP='https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm'
MA='https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_manusmRti.htm'
SH='https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm'
YA='https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/smrti/yajn2_pu.htm'
def sut(aid,f,txt,ref,quote,url=AS,ed='A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020',**kw):
 kw.setdefault('rule_domain','ritual_prescription');return new(aid,f,txt,ref+'; '+ed,url,quote,source_class='smriti',text_type='grhya_sutra',edition=ed,**kw)
for aid in ['vivah','mundan_chudakarana','upanayana','keshanta']:
 sut(aid,'ayana','Uttarayana prescribed for the four explicitly named rites; no unlisted activity inherits it.','Asvalayana Grhyasutra1.4.1','udag.ayana.āpūryamāṇa.pakṣe.kalyāṇe.nakṣatre')
 sut(aid,'paksha','Waxing fortnight prescribed for the four explicitly named rites.','Asvalayana Grhyasutra1.4.1','āpūryamāṇa.pakṣe')
 sut(aid,'nakshatra','An auspicious star required, but this sutra gives no exhaustive named-star list.','Asvalayana Grhyasutra1.4.1','kalyāṇe.nakṣatre')
sut('vivah','apavada','Some authorities allow marriage at all times; retained as a separate authorial alternative, not a cancellation of every later dosha.','Asvalayana Grhyasutra1.4.2','sārvakālam.eke.vivāham.',conflict_ids=['P2-C06'])
sut('vivah','regional','Marriage must take account of high/low local and village customs; no modern state mapping is supplied.','Asvalayana Grhyasutra1.7.1','jana.pada.dharmā.grāma.dharmāś.ca',rule_domain='regional_custom_authorization')
sut('pumsavana','masa','Conditional procedure if the Upanisadic rite is not studied: third pregnancy month. Preserve the conditional context, not a universal third-month override.','Asvalayana Grhyasutra1.13.1–2','tṛtīye.garbha.māse',prerequisite='yady na adhiyat in1.13.2')
sut('pumsavana','nakshatra','The same conditional procedure selects Tishya/Pushya.','Asvalayana Grhyasutra1.13.2','tiṣyeṇa',prerequisite='yady na adhiyat in1.13.2')
sut('simantonnayana','masa','Fourth pregnancy month.','Asvalayana Grhyasutra1.14.1','caturthe.garbha.māse.sīmanta.unnayanam.',conflict_ids=['P2-C07'])
sut('simantonnayana','paksha','Waxing fortnight.','Asvalayana Grhyasutra1.14.2','āpūryamāṇa.pakṣe')
sut('simantonnayana','nakshatra','Moon conjoined with a masculine star; no named-star list silently inferred.','Asvalayana Grhyasutra1.14.2','puṃsā.nakṣatreṇa.candramā.yuktaḥ')
sut('simantonnayana','regional','Follow detailed guidance given by elder women whose husbands and offspring live; records ritual authority as written, not an endorsement of exclusion.','Asvalayana Grhyasutra1.14.8','yad.yad.upadiśeyus.tat.tat.kuryuḥ.')
sut('jatakarma','sequence','At birth, before handling by others; historical rite only, no neonatal feeding advice.','Asvalayana Grhyasutra1.15.1','kumāram.jātam.purā.anyair.ālambhāt')
sut('namkarana','procedure','A name is assigned in the birth-rite sequence; do not confuse this with a universally mandated public naming date.','Asvalayana Grhyasutra1.15.4','nāma.ca.asmai.dadyur')
sut('namkarana','procedure','Male name may have two OR four syllables; alternatives not cumulative.','Asvalayana Grhyasutra1.15.4–5','catur.akṣaram.vā.')
sut('annaprashana','masa','Sixth month.','Asvalayana Grhyasutra1.16.1','ṣaṣṭhe.māsy.anna.prāśanam.')
sut('annaprashana','other_doshas','Same ritual procedure for a girl; sutra does not establish an odd-month rule.','Asvalayana Grhyasutra1.16.6','āvṛtā.eva.kumāryai.')
sut('mundan_chudakarana','age','Third year OR according to family custom.','Asvalayana Grhyasutra1.17.1','tṛjīye.varṣe.caulam.yathā.kula.dharmam.vā.')
sut('mundan_chudakarana','regional','Arrange hair according to family custom.','Asvalayana Grhyasutra1.17.18','yathā.kula.dharmam.keśa.veśān.kārayet.')
sut('keshanta','age','Godana/first beard-shaving in sixteenth year; not a generic cattle-gift election.','Asvalayana Grhyasutra1.18.1–3','ṣoḍaśe.varṣe.')
sut('upanayana','age','Brahmana eighth year, with conception-eighth alternative; birth/conception anchors remain explicit. Historical social scope not normative.','Asvalayana Grhyasutra1.19.1–2','garbha.aṣṭame.vā.')
sut('upanayana','ritual_location','Teacher stands north of the fire facing east.','Asvalayana Grhyasutra1.20.2','uttarato.agneḥ.prān.mukha.ācāryo')
sut('upanayana','ritual_location','Pupil stands east of the fire facing west (paired with teacher position).','Asvalayana Grhyasutra1.20.3','purastāt.pratyan.mukha.itaraḥ.')
sut('yajna_havan','time_of_day','Cooked-food household offerings in evening and morning; applies to this domestic offering, not every yajna.','Asvalayana Grhyasutra1.2.1','atha.sāyam.prātaḥ.siddhasya.haviṣyasya.juhuyāt.')
APED='GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries'
for aid,f,txt,ref,q in [
 ('simantonnayana','masa','First pregnancy, fourth month (month clause).','14.1','caturthe māsi'),
 ('simantonnayana','other_doshas','First pregnancy (eligibility clause).','14.1','prathame garbhe'),
 ('pumsavana','nakshatra','When pregnancy is manifest, Tishya/Pushya star; manifest pregnancy is a prerequisite, no numerical month in root.','14.9','puṃsuvanaṃ vyakte garbhe tiṣyeṇa'),
 ('namkarana','procedure','Birth-star name is declared at birth.','15.2','nakṣatranāma ca nirdiśati'),
 ('namkarana','procedure','Birth-star name is secret.','15.3','tadrahasyaṃ bhavati'),
 ('namkarana','event_relative_day','Public naming on tenth day after mother rises and bathes; retain procedure condition.','15.8','daśamyāmutthitāyāṃ snātāyāṃ'),
 ('annaprashana','masa','Sixth month counted from birth.','16.1',"janmano 'dhi ṣaṣṭhe māsi"),
 ('mundan_chudakarana','age','Third year counted from birth.','16.3',"janmano 'dhi tṛtīye varṣe"),
 ('mundan_chudakarana','nakshatra','Punarvasu for caula.','16.3','caulaṃ punarvasvoḥ'),
 ('mundan_chudakarana','regional','Hair arrangement according to family practice, root following Rshi-pattern clause.','16.6–7','kuladharmaḥ syāt'),
 ('keshanta','age','Godana in sixteenth year.','16.12','ṣoḍaśe varṣe'),
 ('keshanta','apavada','Godana may be in another star, unlike caula Punarvasu prescription.','16.12','anyasminnapi nakṣatre'),
 ('bhoomi_pujan_shilanyas','ritual_location','House-site slope south/west in this house-building rite; record as ritual prescription, not engineering advice.','17.1','dakṣiṇāpratyakpravaṇam'),
 ('griha_pravesh_new','ritual_location','Domestic fire installed in the northeast part of house.','17.7',"uttarapūrvadeśe"),
 ('vastu_shanti','procedure','House/site sprinkled three times clockwise in this house-establishment rite; not a lunar election.','17.13',"triḥ pradakṣiṇamantarato 'gāraṃ niveśanaṃ vā pariṣicya"),
 ('new_grain_eating','sequence','Agrayana before eating new grain in the non-Ahitagni procedure; keep ritual population scope.','19.6–7','anāhitāgnerāgrayaṇam'),
 ('travel','ritual_direction','After mounting the chariot first move east OR north, then go where required; not a dishashula prohibition on the final destination.','22.14–15','prācīmudīcīṃ vā diśamabhiprayāya yathārtha yāyāt')]:
 sut(aid,f,txt,'Apastamba Grhyasutra'+ref,q,url=AP,ed=APED)
SHED='H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9)'
sut('simantonnayana','masa','Seventh month, first pregnancy. Month differs from Asvalayana/Apastamba fourth.','Sankhayana Grhyasutra1.22.1','saptame.māsi.prathama.garbhe.',url=SH,ed=SHED,conflict_ids=['P2-C07'])
sut('annaprashana','masa','Sixth month.','Sankhayana Grhyasutra1.27.1','ṣaṣṭhe.māsy.anna.prāśanam',url=SH,ed=SHED)
for aid in ['vivah','mundan_chudakarana','upanayana','keshanta','simantonnayana']:sut(aid,'ritual_location','These five rites performed outside the hall/house (bahih-salayam); no automatic application to unnamed rites.','Sankhayana Grhyasutra1.5.2','pañcasu.bahiḥ.śālāyām.',url=SH,ed=SHED)
MANUED='GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992)'
for aid,f,txt,ref,q in [
 ('jatakarma','sequence','Jatakarma before nabhivardhana (cord-cutting); historical ritual relation, not clinical management.','2.29','prāṅ nābhivardhanāt'),
 ('namkarana','event_relative_day','Naming tenth OR twelfth day; auspicious tithi/muhurta/star alternatives in second half not normalized as universal hard AND.','2.30','nāmadheyaṃ daśamyāṃ tu dvādaśyāṃ'),
 ('nishkramana','masa','Fourth month for infant leaving the house.','2.34','caturthe māsi kartavyaṃ śiśor niṣkramaṇaṃ gṛhāt'),
 ('annaprashana','masa','Sixth month; family auspicious custom is explicitly acknowledged in same verse.','2.34',"ṣaṣṭhe 'nnaprāśanaṃ māsi"),
 ('mundan_chudakarana','age','First OR third year for the named dvijati population; the verse cites sruti but remains direct Smriti evidence here.','2.35',"prathame 'bde tṛtīye vā"),
 ('upanayana','age','Brahmana eighth year from conception; historical social scope, not current inclusion policy.','2.36',"garbhāṣṭame 'bde"),
 ('upanayana','age','Kshatriya eleventh year from conception, historical scope.','2.36','garbhād ekādaśe rājño'),
 ('upanayana','age','Vaishya twelfth year from conception, historical scope.','2.36','garbhāt tu dvādaśe viśaḥ')]:
 new(aid,f,txt,'Manusmrti'+ref+'; '+MANUED,MA,q,source_class='smriti',text_type='dharmasastra_smriti',edition=MANUED,rule_domain='ritual_prescription')
YAED='Narayan Ram Acharya, Nirnayasagara Press Bombay1949 with Mitaksara; GRETIL Tokunaga/Ikari plain root'
for f,txt,ref,q in [
 ('procedure','Mutually agreed transaction recorded in writing with witnesses. This is documentary law, not election.','2.84','lekhyaṃ tu sākṣimat kāryaṃ'),
 ('procedure','Document begins with creditor; scope financial transaction, not every modern contract.','2.84','dhanikapūrvakam'),
 ('calendar_recording','Record year/month/half-month/day in instrument; recording date is NOT a favourable-date selection rule.','2.85','samāmāsatadardhāhar-'),
 ('procedure','Borrower writes own name after the agreed matter; consent statement specified.','2.86','ṛṇī nāma svahastena niveśayet'),
 ('procedure','Witnesses write attestation in their own hand with paternal identity.','2.87','sākṣiṇaś ca svahastena')]:
 new('contracts',f,txt,'Yajnavalkyasmrti Lekhyaprakarana'+ref+'; '+YAED,YA,q,source_class='smriti',text_type='dharmasastra_smriti',edition=YAED,rule_domain='documentary_prescription',stage='financial_agreement')
# Important: requested Shruti/Agama/Purana-wide corpus remains a scope backlog, not fabricated here.
# Additional birth-rite placement, directly in Purana prose/verse.
new('chhathi_shashthi_puja','ritual_location','Neonatal rite in the lying-in room (location clause separate from day6).','Brahmavaivartapurana2.43.46; typed edition unspecified',u,'सूतिकागारे',source_class='purana',text_type='mahapurana')
new('chhathi_shashthi_puja','procedure','Puja representation may be on salagrama, pot, banyan base OR a wall doll; alternatives preserved, not jointly required.','Brahmavaivartapurana2.43.49',u,'शालग्रामे घटे वाऽथ वटमूले',source_class='purana',text_type='mahapurana')
# No-op demonstration removed; GARBHADHANA-003 was already one condition.
for a in D.values():a['rules']=[r for r in a['rules'] if r['id']!='GARBHADHANA-003-C01']
r=get('GARBHADHANA-003');r.pop('split_children',None);r.update(record_type='evidence_assertion',atomicity='single_editorial_condition',change_status='metadata_enriched')
# Further curated decomposition: direction/lagna clauses are separate from source bundles.
split('TRAVEL-003',[('disha_shool','East travel shula onMon/Sat or Jyeshtha.'),('disha_shool','South travel shula onThu or PurvaBhadrapada.'),('disha_shool','West travel shula onSun/Fri or Rohini.'),('disha_shool','North travel shula onTue/Wed or UttaraPhalguni.')])
split('TRAVEL-006',[('lagna_shuddhi','Travel beneficskendra/trikona.'),('lagna_shuddhi','Travel malefics3/6/10/11.'),('lagna_shuddhi','Travel Moonnot1/6/8/12.'),('lagna_shuddhi','Travel Saturnnot10.'),('lagna_shuddhi','Travel Venusnot7.'),('lagna_shuddhi','Travel lagnalordnot7/6/8/12.')])
new('travel','chandra_vasa','BhumaNiketan transit-Moon abode: firetrinesE,earthtrinesS,airtrinesW,watertrinesN. Absolute direction only; relative travel judgement and natalMoon strength not inferred.','Shri BhumaNiketan ShubhMuhurt, Chandra-vasa section','https://shribhumaniketan.com/shubh-muhurt/',status='W',text_type='modern_compilation',window_profile='WINDOW-012')
# Calendar customs/options are documentation, not a universal regional election rule.
for r in D['contracts']['rules']:
 if 'Raman selling for profit prefersMon' in r['interpretation']:r['interpretation']='Raman selling for profit prefersMonday/Wednesday/Thursday; transaction stage is sales, not all contracts.';r['stage']='selling_for_profit'
for text in ['Raman selling for profit avoidsTuesday.','Raman selling for profit treatsFriday unpropitious.','Raman selling for profit treatsSaturday middling.']:
 new('contracts','vara',text,'Raman Muhurtha1948 printed112/PDF105','https://archive.org/details/in.ernet.dli.2015.128092',status='T',text_type='modern_compilation',scan_pages=[105],stage='selling_for_profit')
for r in D['chhathi_shashthi_puja']['rules']:
 if r['factor']=='time_of_day':r['interpretation']='Brahmakarmasamuccaya procedure prescribes the first yama of night; numerical definition of yama not supplied here.'
new('chhathi_shashthi_puja','time_of_day','Samskararatnamala quotation gives pradosha worship; mediated witness only, not direct verification of that quoted work.','Brahmakarmasamuccaya Samskarakanda21 quoting Samskararatnamala; typed witness, print edition U',bk,status='P',source_class='nibandha',text_type='ritual_paddhati',attributed_authority='Samskararatnamala',witness_relationship='mediated_quotation')
BU='https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/4_upa/brup___u.htm';BUED='Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958 and TITUS; scan not collated here'
for aid,f,txt,ref,q in [
 ('garbhadhana','sequence','Ritual bathing after three nights from onset of menstruation in conception-rite context; historical prescription, not a claim about fertility timing.','6.4.13','trirātrānta āplutya'),
 ('garbhadhana','time_of_day','Preliminary cooked-offering performed early in the morning in this conception rite; not a general hora whitelist.','6.4.19','athābhiprātar eva'),
 ('jatakarma','sequence','Birth triggers lighting the fire and offering while holding the newborn; historical household rite, not neonatal clinical advice.','6.4.24',"jāte 'gnim"),
 ('jatakarma','procedure','Speak vak three times close to right ear in birth-rite sequence; no planetary election supplied.','6.4.25','dakṣiṇaṃ karṇam abhinidhāya vāg vāg iti triḥ'),
 ('namkarana','procedure','Secret birth-rite name Veda; distinct from later public name and not a conflicting10/12-day public ceremony rule.','6.4.26','tad asyaitad guhyam eva nāma bhavati')]:new(aid,f,txt,'BrhadaranyakaUpanisad'+ref+'; '+BUED,BU,q,source_class='shruti',text_type='upanisad',edition=BUED,rule_domain='ritual_prescription')
BD='https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/sutra/baudhd_u.htm';BDED='GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions'
new('upanayana','age','Year count begins at conception; eighth for Brahmana,11thKshatriya,12thVaishya (latter numerical readings are context expansion of next two sutras). Historical social scope retained, not endorsed.','BaudhayanaDharmasutra1.2.3.7–9; '+BDED,BD,'garbha.ādiḥ saṃkhyā varṣāṇām',source_class='smriti',text_type='dharma_sutra',edition=BDED,rule_domain='ritual_prescription')
for season,scope in [('spring','Brahmana'),('summer','Kshatriya'),('autumn','Vaishya')]:new('upanayana','ritu',f'Initiation season {season} for historically scoped {scope}, according to sequential mapping in the sutra.','BaudhayanaDharmasutra1.2.3.10; '+BDED,BD,'vasanto grīṣmaḥ śarad',source_class='smriti',text_type='dharma_sutra',edition=BDED,rule_domain='ritual_prescription',subject_as_written=scope)
# Direct Vrddha-Vasistha witness; not silently identical to every earlier quoted 'Vasistha'.
VS='https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina';VSED='VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U'
def vs(aid,f,txt,ref,page,pr,q='',**kw):return new(aid,f,txt,'VrddhaVasisthaSamhita'+ref+'; '+VSED+f'; printed{pr}/PDF{page}',VS,q,status='T',text_type='samhita_with_hindi_commentary',edition=VSED,scan_pages=[page],print_pages=[pr],scan_evidence=[f'sources/pass2/scan_checks/vasishtha2_pdf{page}.png'],witness='vasishtha',quote_kind='TRANSCRIBED' if q else 'Interp.',**kw)
vs('pumsavana','masa','When pregnancy is evident, third month (the root alternatives must retain evident-pregnancy context).','25.1',33,19,'मासि')
vs('pumsavana','nakshatra','Pushya OR Shravana Moon for pumsavana.','25.1',33,19)
vs('pumsavana','lagna','Exclude Cancer/Gemini/Virgo.','25.1',33,19)
vs('pumsavana','tithi','Exclude rikta tithis.','25.1',33,19)
vs('pumsavana','lagna_shuddhi','Eighth house pure in pumsavana.','25.1',33,19)
vs('pumsavana','vara','Mon/Wed/Thu/Fri in this witness, contrasting MC Sun/Tue/Thu.','25.1',33,19)
vs('simantonnayana','masa','After pumsavana in first pregnancy, month4/6/8 for simanta.','25.4',34,20)
vs('annaprashana','masa','Even month from sixth OR after a year, for boys; keep timing alternatives rather than automatic intersection with all named-month lists.','27.1',41,27)
vs('annaprashana','masa','Odd months prescribed for girls.','27.1',41,27)
for aid in ['annaprashana','mundan_chudakarana','upanayana','royal_coronation']:
 vs(aid,'tara_bala','Birth star favourable in the four explicitly named rites (annabhukti/chaula/vratabandha/coronation).','27.5',42,28,'शुभं',natal_factor='janma_nakshatra',effect='prefer',conflict_ids=['C04'] if aid=='annaprashana' else [])
for aid in ['vivah','simantonnayana','travel']:
 vs(aid,'tara_bala','Same verse disapproves birth star for marriage/simanta/travel and similar auspicious acts; preserve named scope.','27.5',42,28,'निन्द्यं',natal_factor='janma_nakshatra',effect='reject')
new('contracts','nakshatra','Kasyapasamhita quotation recommends Krittika for sandhi as well as vigraha; this is alliance/political scope, not all written contracts. Direct VrddhaVasistha ROOT verification is not claimed.','VrddhaVasisthaSamhita Raina vol1 printed203/PDF231, quoting Kasyapasamhita14.5–10','https://archive.org/details/vriddha-vasishtha-samhita-vol-1-chander-mauli-raina',status='T',text_type='commentarial_quotation',scan_pages=[231],print_pages=[203],witness='vasishtha',attributed_authority='Kasyapasamhita14.5–10',witness_relationship='mediated_quotation',stage='sandhi_alliance')
# Raman panchaka and natal-star pages independently checked, beyond original25 activity OCR records.
for aid,remainder,label in [('new_job',4,'Raja'),('bhoomi_pujan_shilanyas',4,'Raja'),('bhoomi_pujan_shilanyas',2,'Agni'),('travel',6,'Chora'),('vivah',8,'Roga'),('vivah',1,'Mrityu'),('upanayana',8,'Roga'),('upanayana',1,'Mrityu')]:
 new(aid,'panchaka',f'Raman activity-scoped arithmetic-panchaka: avoid {label} remainder{remainder}; other panchaka families not imported. For new_job this records the source term occupation, not every hiring stage.','Raman MuhurthaIII printed21/PDF26','https://archive.org/details/in.ernet.dli.2015.128092',status='T',text_type='modern_compilation',scan_pages=[26],window_profile='WINDOW-017',stage='occupation' if aid=='new_job' else aid)
for aid in ['annaprashana','upanayana','royal_coronation','property_purchase','vidyarambha','yajna_havan']:
 new(aid,'tara_bala','Raman lists first feeding/upanayana/coronation/land buying/alphabet learning/sacrifices as favourable at natal star; this record applies only to its named activity, not every event called auspicious.','Raman MuhurthaIII printed22/PDF27','https://archive.org/details/in.ernet.dli.2015.128092',status='T',text_type='modern_compilation',scan_pages=[27],natal_factor='janma_nakshatra',effect='prefer')
new('travel','tara_bala','Raman explicitly calls natal star inauspicious for travel; distinguish the separate short-journey panchaka exemption.','Raman MuhurthaIII printed22/PDF27','https://archive.org/details/in.ernet.dli.2015.128092',status='T',text_type='modern_compilation',scan_pages=[27])
new('vivah','tara_bala','Raman explicitly calls natal star inauspicious for marriage; same paragraph says nuptials favourable. The word-scope ambiguity is retained, not silently reconciled.','Raman MuhurthaIII printed22/PDF27','https://archive.org/details/in.ernet.dli.2015.128092',status='T',text_type='modern_compilation',scan_pages=[27],conflict_ids=['P2-C10'])
new('travel','apavada','For ordinary short journeys Raman says favourable tarabala suffices without panchaka consideration; not an unrestricted travel exemption.','Raman MuhurthaIII printed19/PDF24','https://archive.org/details/in.ernet.dli.2015.128092',status='T',text_type='modern_compilation',scan_pages=[24],scope_qualifier='ordinary_short_journey',window_profile='WINDOW-017')
for r in D['pumsavana']['rules']:
 if r.get('witness')=='vasishtha' and r['factor']=='masa':r['interpretation']='Pumsavana when pregnancy is evident OR in the third month; root athava is retained as an alternative, not an AND.';r['quote']='तृतीयेऽथवा';r['quote_kind']='TRANSCRIBED'
new('chhathi_shashthi_puja','deity','Purana identifies Shashthi as Devaseṇa, wife of Skanda; preserve named identity without harmonizing with modern Katyayani description.','Brahmavaivartapurana2.43.4–6; typed edition U',u,'देवसेनाभिधा च सा',source_class='purana',text_type='mahapurana',conflict_ids=['P2-C11'])
new('chhathi_shashthi_puja','deity','Drik modern ritual account identifies deity as Katyayani/sixth Durga; this is a modern documented custom-account, not direct Purana evidence.','Drik Shashthi-puja Hindi note; modern witness','https://www.drikpanchang.com/shubh-dates/sanskara/shashthi-puja/shashthi-puja-dates.html?lang=hi','देवी कात्यायनी अर्थात छठी दुर्गा',source_class='custom',text_type='modern_custom_note',region_as_written='not specified',conflict_ids=['P2-C11'])
# Final provenance/factor audit: transit Moon is not natal chandra-bala.
for id,namespace in [('LOANS-004-C03','transit_moon.sign'),('GOLD_JEWELLERY_PURCHASE-001-C02','transit_moon.strength')]:
 patch(id,factor='other_doshas',condition_namespace=namespace)
for r in D['contracts']['rules']:
 if r.get('stage')=='krayavikraya':
  r.update(status='T',citation='MC2.16 with Piyushadhara/Pitambara, printed84–85/PDF138–139',url=PY,scan_pages=[138,139],print_pages=[84,85],witness='piyushadhara',quote_kind='Interp.',verification_method='direct_visual_reading')
new('contracts','procedure','Piyushadhara/Pitambara2.16 discusses distinct purchasing/selling roles and the apparent impossibility of simultaneous opposite-side timing. Do not mechanically turn these into a universal daily prohibition on all signatures; full commentarial logical normalization remains unfinished.','MC2.16 commentary printed84–85/PDF138–139',PY,status='T',text_type='electional_commentary',scan_pages=[138,139],print_pages=[84,85],witness='piyushadhara',stage='krayavikraya',record_type='scope_guardrail')
# Jyotirnibandha: quoting-work verification, not independent verification of Narada/Kaladipika.
JNED='Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U'
for f,txt,q in [('masa','Quoted Narada gives simanta month4/6/8.','चतुर्थे मासि षष्ठे वाऽष्टमे'),('vara','Quoted Narada excludes Tuesday for simanta.','कुजं'),('vara','Quoted Narada excludes Sunday for simanta.','भास्कर'),('vara','Quoted Narada excludes Saturday for simanta.','शनैश्चरौ')]:
 new('simantonnayana',f,txt,'Jyotirnibandha, unnumbered Simantonnayana section v1 quoting Narada, printed110/PDF129; '+JNED,JN,q,status='T',text_type='astrological_quoting_work',edition=JNED,scan_pages=[129],print_pages=[110],witness='jyotirnibandha',attributed_authority='Narada (work not specified in quotation)',witness_relationship='mediated_quotation',quote_kind='TRANSCRIBED')
new('simantonnayana','paksha','Kaladipika quotation in simanta section prescribes bright fortnight; do not promote to direct Kaladipika-edition verification.','Jyotirnibandha Simantonnayana v8 quoting Kaladipika, printed110/PDF129; '+JNED,JN,'सिते पक्षे',status='T',text_type='astrological_quoting_work',edition=JNED,scan_pages=[129],print_pages=[110],witness='jyotirnibandha',attributed_authority='Kaladipika',witness_relationship='mediated_quotation',quote_kind='TRANSCRIBED')
for f,txt,q in [('tithi','Cattle-work section excludes rikta tithis; applies to cattle buying/selling context, not all commerce.','रिक्तासु'),('other_doshas','Cattle-work section excludes sankranti; no universal ban on all activities inferred.','संक्रान्ति')]:
 new('cattle_trade',f,txt,'Jyotirnibandha Go-kraya-vikraya-adi section v2, printed228/PDF253; '+JNED,JN,q,status='T',text_type='astrological_quoting_work',edition=JNED,scan_pages=[253],print_pages=[228],witness='jyotirnibandha',quote_kind='TRANSCRIBED')
