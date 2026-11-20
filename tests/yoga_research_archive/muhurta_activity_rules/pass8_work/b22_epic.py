import add8,lib8
N='narrative_attestation_not_rule'
R=lib8.load('rules.json')
def meta(i):
    ex=next(x for v in R.values() for x in v['rules'] if x['id']==i)
    m={k:ex.get(k) for k in('source_work','source_class','text_type','edition','url','witness')};return m,ex['local_copy']
def mk(lc,pre):
    def r(a,f,q,cv,basis,interp,**kw):
        d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=lc,source_activity_pair_support=N,basis=basis,citation=pre+cv,cv=cv,polarity='other',interp=interp);d.update(kw);return d
    return r
# Ramayana
m,lc=meta('TRAVEL-089');r=mk(lc,'Valmiki Ramayana ')
RA=[r('royal_coronation','nakshatra','śva eva puṣyo bhavitā śvo','R_2,004.002','yauvarājya abhiṣeka of Rāma ("abhiṣecyeta")','Narrative: Daśaratha fixes Rāma\'s consecration as heir for the next day because the Moon will be in Puṣya; repeated at R_2,003.024 ("puṣyayogena"), R_2,004.022, R_2,007.007, R_2,008.003. Not a rule.',context_quote='rāmo rājīvatāmrākṣo yauvarājya iti prabhuḥ'),
r('royal_coronation','time_of_day','udite vimale sūrye puṣye cābhyāgate','R_2,013.003','"abhiṣekāya rāmasya" (next pāda)','Narrative: consecration materials ready at sunrise on the Puṣya day. Not a rule.',context_quote='abhiṣekāya rāmasya dvijendrair upakalpitam'),
r('travel','nakshatra','śubhe divasa nakṣatre niryāto jagatīpatiḥ','R_1,012.033','departure ("niryātaḥ") of Daśaratha for the sacrifice','Narrative: the king set out on an auspicious day and nakṣatra — which nakṣatra is NOT stated (undefined "śubha").'),
r('travel','muhurta','maitre muhūrte prayayau prayāgavanam uttamam','R_2,083.021','Bharata\'s army departs ("prayayau")','Narrative: departure in the Maitra muhūrta (muhūrta not defined in the text; Interp. only — commonly the 3rd daytime muhūrta, NOT stated here).'),
r('travel','muhurta','muhūrtena tu yuktena prasthānam abhirocaya','R_6,003.032','march to Laṅkā (prasthāna)','Narrative advice: choose departure at a suitable muhūrta (not specified); executed at R_6,004.003–004 (existing TRAVEL-089/090).'),
r('travel','tithi','kṛtvā niryāhy amāvāsyāṃ vijayāya balair vṛtaḥ','R_6,080.055','sortie for victory ("niryāhi")','Narrative: a counsellor tells Rāvaṇa to prepare on kṛṣṇa caturdaśī and march out on amāvāsyā for victory (rākṣasa speaker; cf. Interp. — conflicts in spirit with no rule; stated only as advice).',context_quote='abhyutthānaṃ tvam adyaiva kṛṣṇapakṣacaturdaśīm')]
add8.add('B22a_ramayana',m,RA)
# Mahabharata
m,_=meta('VIVAH-182');B='sources/pass5/gretil_zip/1_sanskr/2_epic/mbh/mbh_%02d_u.htm'
def rb(p,*a,**k):return mk(B%p,'Mahabharata ')(*a,**k)
MB=[rb(1,'vivah','nakshatra','vivāhaṃ sthāpayitvāgre nakṣatre bhagadaivate','1.8.13','Ruru–Pramadvarā marriage fixed','Narrative: wedding fixed for the nakṣatra whose deity is Bhaga (Interp.: Pūrvaphalgunī — deity-to-nakṣatra mapping not given in the verse).'),
rb(1,'vivah','other_doshas',"puṇye 'hani mahābāhur arjunaḥ kurutāṃ kṣaṇam",'1.187.19','pāṇigrahaṇa of Draupadī ("gṛhṇātu vidhivat pāṇim")','Narrative: Drupada asks that the hand-taking be done today, an auspicious (puṇya) day — "puṇya" undefined.',context_quote='gṛhṇātu vidhivat pāṇim adyaiva kurunandanaḥ'),
rb(2,'travel','muhurta','tithāv atha muhūrte ca nakṣatre ca tathā śive','2.23.4','Arjuna\'s digvijaya departure ("prayāsyāmi")','Narrative: Arjuna will set out at an auspicious tithi, muhūrta and nakṣatra — none named.',context_quote='vijayāya prayāsyāmi diśaṃ dhanadarakṣitām'),
rb(3,'travel','nakshatra','mārgaśīrṣyām atītāyāṃ puṣyeṇa prayayus tataḥ','3.91.25','Pāṇḍavas set out on pilgrimage ("prayayuḥ")','Narrative: departure under Puṣya after the Mārgaśīrṣa full moon.'),
rb(3,'travel','muhurta','tithau praśaste nakṣatre muhūrte cābhipūjite','3.267.14','Rāma\'s march ("prayayau", 3.267.15)','Narrative: Rāma marched at a praised tithi, nakṣatra and muhūrta — none named.',context_quote='prayayau rāghavaḥ śrīmān sugrīvasahitas tadā'),
rb(5,'travel','nakshatra','sa bhavān puṣyayogena muhūrtena jayena ca','5.6.17','embassy departure ("prayātu")','Narrative: Drupada\'s envoy is told to set out under Puṣya and at the "jaya" muhūrta (jaya undefined).',context_quote='kauraveyān prayātv āśu kaunteyasyārthasiddhaye'),
rb(5,'travel','muhurta','maitre muhūrte saṃprāpte mṛdvarciṣi divākare','5.81.6','Kṛṣṇa\'s departure to Hāstinapura (5.81.5 "eṣa yāsyāmi")','Narrative: after sunrise, at the Maitra muhūrta, in the Kaumuda month under Revatī (5.81.7).',context_quote='kaumude māsi revatyāṃ śaradante himāgame'),
rb(9,'travel','nakshatra',"puṣyeṇa saṃprayāto 'smi śravaṇe punarāgataḥ",'9.33.5','Balarāma\'s pilgrimage departure and return','Narrative: set out under Puṣya, returned under Śravaṇa (42 days, 9.33.5a).'),
rb(9,'travel','nakshatra','maitre nakṣatrayoge sma sahitaḥ sarvayādavaiḥ','9.34.12','Balarāma\'s tīrthayātrā ("jagāma")','Narrative: departure in the Maitra nakṣatra-conjunction (Interp.: Anurādhā, deity Mitra — not stated). Same narrative as 9.33.5 gives Puṣya — internal inconsistency, kept verbatim (see 9.34.14 "rauhiṇeye gate śūre puṣyeṇa").',context_quote='rauhiṇeye gate śūre puṣyeṇa madhusūdanaḥ')]
add8.add('B22b_mahabharata',m,MB)
# Brahma Purana
m,lc=meta('CHHATHI_SHASHTHI_PUJA-034');r=mk(lc,'Brahma Purana ')
BP=[r('idol_pratishtha','muhurta','pratiṣṭhāṃ kārayām āsa sumuhūrte dvijaiḥ saha','BrP_51.51','"pratiṣṭhāṃ kārayām āsa"','Narrative: installation done on an auspicious tithi, a nakṣatra of good marks and a good muhūrta — none named.',context_quote='tataḥ śubhatithau kāle nakṣatre śubhalakṣaṇe'),
r('vivah','age','tāvad vivāhaḥ kanyāyāḥ pitrā kāryaḥ prayatnataḥ','BrP_165.7','"vivāhaḥ kanyāyāḥ … kāryaḥ"','Prescriptive statement in narrative: father should marry the girl after her 4th year and before the 10th has passed.',context_quote='caturthād vatsarād ūrdhvaṃ yāvan na daśamātyayaḥ',polarity='require')]
for x in BP:x['source_activity_pair_support']=N
BP[1]['source_activity_pair_support']='direct_activity'
add8.add('B22c_brahmapurana',m,BP)
