"""B73: new-pair sweep, Agni Purana outside ch.121 (GRETIL e-text, whole text searched) for the 29 activities still open after B72."""
import add8
AP='sources/pass5/gretil_txt/sa_agnipurANa.txt'
META=dict(source_work='Agni Purana',source_class='purana',text_type='purana',edition='GRETIL e-text of the Agnipurana (verse labels ap_N.M); variant readings in the e-text notes',url='https://gretil.sub.uni-goettingen.de/',witness='typed e-text',source_set='extended_list')
def r(a,f,q,cv,pol,interp,tag='direct_activity',basis=None,**k):
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=AP,source_activity_pair_support=tag,basis=basis or 'activity named in the verse',citation='Agni Purana '+cv,cv=cv,polarity=pol,interp=interp);d.update(k);return d
C='contextual_activity'
R=[
 r('garbhadhana','event_relative_day','ṣoḍaśartuniśā strīṇāmādyastisrastu garhitāḥ','153.1cd','avoid','AP 153.1cd: a woman\'s season is sixteen nights; the first three are condemned.',context_quote='vrajedyugmāsu putrārthī karmādhānikamiṣyate'),
 r('garbhadhana','day_count','vrajedyugmāsu putrārthī karmādhānikamiṣyate','153.2ab','prescribe','AP 153.2ab: one who wants a son goes (to her) on the even nights; this is the ādhāna rite.'),
 r('simantonnayana','event_relative_day','ṣaṣṭhe \'ṣṭame vā sīmantaṃ putrīyaṃ nāmabhaṃ śubhaṃ','153.3ab','prescribe','AP 153.3ab: sīmanta in the 6th or 8th month (of pregnancy, Interp.); "putrīyaṃ nāmabhaṃ śubham" is unclear (W).'),
 r('jatakarma','event_relative_day','acchinnanāḍyāṃ kartavyaṃ jātakarma vicakṣaṇaiḥ','153.3cd','prescribe','AP 153.3cd: jātakarma before the navel cord is cut.'),
 r('namkarana','event_relative_day','aśauce tu vyatikrānte nāmakarma vidhīyate','153.4ab','prescribe','AP 153.4ab: the naming rite after the birth impurity has passed.'),
 r('upakarma','tithi','svādhyāyānāmupākarma śrāvaṇyāṃ śrāvaṇena tu','162.9cd','prescribe','AP 162.9cd: upākarma of Vedic study on the Śrāvaṇa full moon (śrāvaṇī) with the Śravaṇa star; or (162.10ab) in Hasta, on the "auṣadhi" day (Interp.: Monday, W), or on the 5th of Śrāvaṇa.',context_quote='haste cauṣadhivāre ca pañcamyāṃ śrāvaṇasya vā'),
 r('upakarma','nakshatra','svādhyāyānāmupākarma śrāvaṇyāṃ śrāvaṇena tu','162.9cd','prescribe','AP 162.9cd-10ab: with Śravaṇa, or in Hasta.',context_quote='haste cauṣadhivāre ca pañcamyāṃ śrāvaṇasya vā'),
 r('upakarma','vara','haste cauṣadhivāre ca pañcamyāṃ śrāvaṇasya vā','162.10ab','prescribe','AP 162.10ab: on the day of the lord of plants (Interp.: Monday; W).'),
 r('shaving','event_relative_day','ekaḥ piṇdo daśāhe tu śmaśrukarmakaraḥ śuciḥ','157.39cd','prescribe','AP 157.39cd: in mourning, one piṇḍa (daily); on the 10th day the mourner shaves and is pure (Interp.).',tag=C,basis='shaving at the end of mourning'),
 r('tree_planting','nakshatra','nakṣatrāṇi tathā mūlaṃ śasyante drumaropaṇe','281.4ab','prescribe','AP 281.3cd-4ab (vṛkṣāyurveda): for planting trees the dhruva stars, Svātī, Hasta, Rohiṇī, Śravaṇa and Mūla are praised ("pañca" unclear, W); worship brahmins and the Moon first.',context_quote='dhruvāṇi pañca vāyavyaṃ hastaṃ prājeśavaiṣṇavaṃ'),
 r('well_digging','nakshatra','jalāśayasamārambhe vāruṇañcottarātrayam','281.5cd','prescribe','AP 281.5: starting a water reservoir in Hasta, Maghā, Anurādhā, the first (Aśvinī), Puṣya, Dhaniṣṭhā, Śatabhiṣā and the three Uttaras, after worshipping Varuṇa, Viṣṇu and Parjanya (Interp.: jalāśaya includes wells).',tag=C,basis='jalāśaya (reservoir) start',context_quote='hastā maghā tathā maitramādyaṃ puṣyaṃ savāsavaṃ'),
 r('vehicle_purchase','nakshatra','nakṣatrāṇi praśastāni hayānāmādivāhane','287.2cd','prescribe','AP 287.2: for the first riding of horses Aśvinī, Śravaṇa, Hasta and the three Uttaras are praised. Horse = vehicle, first riding = first use (Interp.).',tag=C,basis='first riding of horses',context_quote='aśvinī śraṇaṃ hastaṃ uttarātritayantathā'),
 r('vehicle_purchase','ritu','hemantaḥ śiśiraś caiva vasantaścāśvavāhane','287.3ab','prescribe','AP 287.3: horse riding (training) in hemanta, śiśira and vasanta; forbidden in grīṣma, śarad and the rains (Interp.).',tag=C,basis='horse riding',context_quote='grīṣmeśaradi varṣāsu niṣiddhaṃ vāhanaṃ haye'),
]
S='Agni Purana GRETIL e-text, all chapters, IAST regexes (%s); hits read'
def nf(a,rx,note):return dict(activity=a,work=META['source_work'],source_set='extended_list',edition=META['edition'],local_copy=AP,searched=S%rx,result='no timing rule for this activity in the Agni Purana',note=note)
NF=[nf('bride_entry','vadhūpraveś|vadhvāḥ praveś|vivāhād.*(daśam|caturth)','no hit.'),
 nf('chhathi_shashthi_puja','ṣaṣṭhīpūj|ṣaṣṭhyāṃ.*(jāt|sūti)|sūtikāgṛh','no hit.'),
 nf('coin_minting','ṭaṅk|nāṇak|mudrā','257.34-35 nāṇaka is the offence of false coins and the coin examiner (law), not a time for minting.'),
 nf('contracts','kraya|vikray','hits are the vyavahāra chapters (252-257: sale without ownership, sale and rescission, fines); legal periods, not a time for the act. 121.33-34 (buying/selling) is recorded under business_shop_opening.'),
 nf('cradling','dolā|śayyārohaṇ','228.3 and 365.9 dolā is a swing for pleasure / a word list.'),
 nf('debt_repayment','ṛṇ[^ ]*(dān|kāl)|ṛṇādān','252.13 names ṛṇādāna as a title of law; no time for the act. 121.35-36 is recorded under loans.'),
 nf('diksha','dīkṣ[^ ]* .*(māse|tithau|nakṣatr|kārtik)|(māse|kārtik|mārgaśīr).* dīkṣ; time words in chs.27, 81-90','the dīkṣā chapters (27, 81-90) give the rite but no month, tithi or star. 84.2 is a dream omen.'),
 nf('dviragamana','dvirāgam|punarāgam','175.58 punarāgamana is a prayer for the deity to come again.'),
 nf('gold_jewellery_purchase','suvarṇa[^ ]*kray|ratnaparīk|bhūṣaṇa[^ ]*kray','245 (ratnaparīkṣā) describes gems, no time for buying.'),
 nf('griha_pravesh_after_travel','pravāsa|yātrāto|yātrānivṛtt','pravāsa hits are banishment as punishment (226, 256, 257) and a rasa term (336).'),
 nf('griha_pravesh_old','jīrṇ[^ ]*(gṛh|veśm|geh)|punaḥ praveś','293.23 jīrṇaveśmani is a place in a mantra/snake text.'),
 nf('jewellery_manufacture','bhūṣaṇa[^ ]*(ghaṭ|kar)|suvarṇakār|svarṇakār','365.44 svarṇakāra is a word list.'),
 nf('keshanta','keśānt|godān','32.4 lists godāna among saṃskāras without time; other hits are gifts of cows or "ā-keśāntāt".'),
 nf('legal_matters','vyavahār[^ ]*(kāl|divas)|dinatray','the vyavahāra chapters (252-258) give procedure and periods of limitation, not a muhūrta.'),
 nf('medicine_preparation','auṣadha[^ ]*(saṅgrah|grahaṇ|uddhar|khanan)|oṣadhī.*(uddhar|grah)','no hit. 279.2 (ghee and jaggery on Sunday) is a remedy, not preparation; 121.13-14 is recorded under starting_medicine.'),
 nf('new_job','sevā[^ ]*(ārambh|praveś)|rājasevā|bhṛtyakarm','no hit.'),
 nf('property_purchase','kṣetra[^ ]*kray|bhū[^ ]*kray|gṛhakray','no hit.'),
 nf('sagai_vagdana','vāgdān|vāgdatt|varaṇ','varaṇa hits are āvaraṇa (enclosure deities) and the river Varaṇā.'),
 nf('surgery_medical','śalya|śastrakarm|chedyaṃ|bhedyaṃ','śalya hits are buried bone/foreign objects in house sites (40, 92) and the herb viśalyā (10).'),
 nf('vastu_shanti','vāstu[^ ]*(pūj|śānt|bali|yāg) + time words in chs.40, 41, 65, 92, 93, 246, 247','the vāstu-pūjā chapters (93 etc.) give procedure; the only time word is "prāpte lagne" in 92.16 (śilānyāsa, not vāstu-śānti).'),
 nf('upaveshana','upaveśan|bhūmyupaveś|niveśan.*bāl','no hit.'),
 nf('vedarambha','vedārambh|vedavrat','24.34 and 166.11 list the vedavratas without time.'),
]
add8.add('B73_newpair_agni_rest',META,R,nf=NF)
