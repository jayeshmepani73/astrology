"""B68: new-pair sweep, Narada Purana 1.56 (Narada jyotisha), the samskara section 1.56.315-372 and the nakshatra-activity list 1.56.179-189."""
import add8,lib8
NP='sources/pass5/gretil_txt/sa_nAradapurANa.txt'
META=dict(source_work='Narada Purana (Purvabhaga 1.56, jyotisha)',source_class='purana',text_type='purana_jyotisha_section',edition='GRETIL e-text of the Naradapurana (verse labels narp_1,56.N); print edition U; e-text has input errors',url='https://gretil.sub.uni-goettingen.de/',witness='typed e-text',source_set='extended_list')
def r(a,f,q,cv,pol,interp,tag='direct_activity',basis=None,**k):
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=NP,source_activity_pair_support=tag,basis=basis or 'activity named in the verse',citation='Narada Purana 1.56.'+cv,cv='1.56.'+cv,polarity=pol,interp=interp);d.update(k);return d
SIM='sīmantaṃ ca yathā tathā'
R=[
 # garbhadhana 318-319
 r('garbhadhana','event_relative_day','ādyā niśaścatasrastu tyājyā','318','avoid','NP 1.56.318: the first four nights (after the onset of menses) are to be avoided.',basis='niṣeka context (318-319, "kāmayet striyam")',tag='contextual_activity',context_quote='upavītī yugmatithāvanagnaḥ kāmayetstriyam'),
 r('garbhadhana','lagna','ojarāśyaṃśage candre lagne puṅgrahavīkṣite','318','prescribe','NP 1.56.318: (for a son) the Moon in an odd sign/aṃśa and the lagna aspected by male planets (Interp.).',tag='contextual_activity',basis='niṣeka context (318-319)'),
 r('garbhadhana','tithi','upavītī yugmatithāvanagnaḥ kāmayetstriyam','319','prescribe','NP 1.56.319: on an even ("yugma") tithi (Interp.: may mean even night; W).',tag='contextual_activity',basis='"kāmayet striyam" (union) named'),
 r('garbhadhana','nakshatra','putrārthī puruṣaśastyaktvā pauṣṇamūlāhipitryabham','319','avoid','NP 1.56.319: one wanting a son avoids Revatī, Mūla, Āśleṣā and Maghā.',tag='contextual_activity',basis='"putrārthī" union named'),
 # pumsavana / simanta
 r('pumsavana','event_relative_day','māse puṃsavanaṃ kāryaṃ','320','prescribe','NP 1.56.320: puṃsavana in the 2nd or 3rd month of a first pregnancy ("prasiddhe prathame garbhe").',context_quote='prasiddhe prathame garbhe tṛtīye vā dvitīyake'),
 r('pumsavana','tithi','ariktāparvadivase kujajīvārkavāsare','322','prescribe','NP 1.56.322: on a day that is not riktā or parvan. Scope: 320 says sīmanta is done "in the same way" ("yathā tathā"); whether 321-325 also bind puṃsavana is Interp. (W).',tag='cross_reference_interp',basis='320 names puṃsavana and sīmanta together; 321-325 follow',context_quote=SIM),
 r('pumsavana','vara','ariktāparvadivase kujajīvārkavāsare','322','prescribe','NP 1.56.322: on Tuesday, Thursday or Sunday (as for sīmanta; scope W).',tag='cross_reference_interp',basis='as above',context_quote=SIM),
 r('pumsavana','nakshatra','tīkṣṇamiśrārkavarjyeṣu puṃbhāṃśerātrināyake','322','avoid','NP 1.56.322: avoid the tīkṣṇa and miśra stars and "ārka" (Interp.: Hasta, W); with the Moon in a male star/aṃśa (scope W).',tag='cross_reference_interp',basis='as above',context_quote=SIM),
 # jatakarma
 r('jatakarma','event_relative_day','tasmiñjanmamuhūrte \'pi sūtakāntepi vā śiśoḥ','326','prescribe','NP 1.56.326: jātakarma at the birth muhūrta itself, or at the end of the sūtaka, preceded by worship of the ancestors.',context_quote='jātakarma prakartavyaṃ pitṛpūjanapūrvakam'),
 # namkarana 327-330
 r('namkarana','event_relative_day','sūtakānte nāmakarma vidheyaṃ tatkulocitam','327','prescribe','NP 1.56.327: nāmakarma at the end of the sūtaka, as the family custom is (sūtaka length external; see NAMKARANA-019).'),
 r('namkarana','guru_shukra_asta','anastage bhṛgāvījye tatkārye cottarāyaṇe','328','avoid','NP 1.56.328: if the time has passed (through obstacles of place or time), do it when Venus and Jupiter are not set, in uttarāyaṇa.',context_quote='deśakālopaghātādyaiḥ kālātikramaṇaṃ yadā'),
 r('namkarana','ayana','anastage bhṛgāvījye tatkārye cottarāyaṇe','328','prescribe','NP 1.56.328: a delayed nāmakarma in uttarāyaṇa.',context_quote='deśakālopaghātādyaiḥ kālātikramaṇaṃ yadā'),
 r('namkarana','nakshatra','carasthiramṛdukṣipranakṣatre śubhavāsare','329','prescribe','NP 1.56.329: (delayed nāmakarma) in a cara, sthira, mṛdu or kṣipra star, on a benefic weekday, with Moon and tārā strength of the child and the father.',context_quote='candrātārābalopete divase ca śiśoḥ pituḥ'),
 r('namkarana','lagna_shuddhi','śubhalagne śubhāṃśe ca nidhane śuddhisaṃyute','330','prescribe','NP 1.56.330: in a benefic lagna and aṃśa, with the 8th pure.'),
 # annaprashana 330-334
 r('annaprashana','age','ṣaṣṭe māsyaṣṭame vāpi puṃsāṃ strīṇāṃ tu pañcame','330','prescribe','NP 1.56.330-331: first feeding in the 6th or 8th month for boys; for girls the 5th or 7th.',context_quote='saptame māsi vā kāryaṃ navānnapraśanaṃ śubham'),
 r('annaprashana','tithi','riktāṃ dinakṣayaṃ nandāṃ dvādaśīmaṣṭamīmatha','331','avoid','NP 1.56.331-332: avoid riktā, a lost tithi (dinakṣaya), nandā, the 12th and the 8th; other tithis are good.',context_quote='tyaktvānyatithiṣu proktaṃ praśanaṃ śubhavāsare'),
 r('annaprashana','vara','tyaktvānyatithiṣu proktaṃ praśanaṃ śubhavāsare','332','prescribe','NP 1.56.332: on a benefic weekday.'),
 r('annaprashana','nakshatra','carasthiramṛdukṣipranakṣatre śubhanaidhane','332','prescribe','NP 1.56.332: in a cara, sthira, mṛdu or kṣipra star, with the 8th benefic/pure.',context_quote='tyaktvānyatithiṣu proktaṃ praśanaṃ śubhavāsare'),
 r('annaprashana','lagna_shuddhi','triṣaṣṭalābhagaiḥ krūraiḥ kendradhīdharmagaiḥ śubhaiḥ','334','prescribe','NP 1.56.333-334: 10th pure, benefic lagna and aṃśa; malefics in 3, 6, 11; benefics in kendras, 5, 9; the Moon not in 12, 6 or 8.',context_quote="vyayārinidhanasthe ca candre 'nnaprāśanaṃ śubham"),
 # mundan 335-340
 r('mundan_chudakarana','age','tṛtīye pañcame cābde svakulācārato \'pi vā','335','prescribe','NP 1.56.335: caula in the 3rd or 5th year from birth, or by family custom, by one\'s own gṛhya rules.',context_quote='bālānāṃ janmataścaulaṃ svagṛhyoktavidhānataḥ'),
 r('mundan_chudakarana','ayana','saumyāyane nāstagayoḥ surārisuramantriṇoḥ','336','prescribe','NP 1.56.336: in uttarāyaṇa, with Venus and Jupiter not set.'),
 r('mundan_chudakarana','guru_shukra_asta','saumyāyane nāstagayoḥ surārisuramantriṇoḥ','336','avoid','NP 1.56.336: not while Venus (surāri-mantrin) or Jupiter is set (orb an astronomical input).'),
 r('mundan_chudakarana','tithi','aparvariktātithiṣu śukrejyajñenduvāsare','336','avoid','NP 1.56.336: on tithis that are not parvan or riktā.'),
 r('mundan_chudakarana','vara','aparvariktātithiṣu śukrejyajñenduvāsare','336','prescribe','NP 1.56.336: on Friday, Thursday, Wednesday or Monday.'),
 r('mundan_chudakarana','nakshatra','dasrāditījyacandrendrapūṣabhāni śubhāni ca','337','prescribe','NP 1.56.337: Aśvinī, Punarvasu, Puṣya, Mṛgaśirā, Jyeṣṭhā, Revatī, three from Hasta and three from Śravaṇa (Interp. of "candra"=Mṛgaśirā, "indra"=Jyeṣṭhā).',context_quote='caulakarmaṇi hastakṣārrtrīṇitrīṇi ca viṣṇubhāt'),
 r('mundan_chudakarana','lagna_shuddhi','dhanatrikoṇakendrasthaiḥ śubhaistryāyārigaiḥ paraiḥ','340','prescribe','NP 1.56.339-340: 8th pure, benefic lagna and aṃśa; the Moon not in the 8th from the birth sign nor in 6/8/12; benefics in 2, trikoṇas, kendras; malefics in 3, 11, 6.',context_quote='janmāṣṭame na śītāṃśau ṣaṣṭāṣṭāntyavivarjite'),
 # shaving 340-343
 r('shaving','time_of_day','abhyakte sandhyayornāre niśi bhuktvā na vāhave','340','avoid','NP 1.56.340-341: no shaving after an oil bath, at the twilights, on Tuesday, at night, after eating, before battle (Interp. "na āhave"), when ornamented, on a journey, or on the 9th day.',context_quote="notkaṭe bhūṣite naiva yāne na navame 'hni ca"),
 r('shaving','vara','abhyakte sandhyayornāre niśi bhuktvā na vāhave','340','avoid','NP 1.56.340: not on Tuesday ("nāre").'),
 r('shaving','nakshatra','kartavyaṃ kṣoranakṣatre \'pyatha vāsyodaye śubham','342','prescribe','NP 1.56.341-342: for kings, shaving every fifth day, in a kṣaura star (the caula stars of 337, Interp.) or at a good rising.',context_quote="kṣaurakarma mahīpānāṃ pañcamepañcame 'hani"),
 r('shaving','apavada','udvāhe \'khilavārarkṣatithiṣu kṣauramiṣṭadam','343','exempt','NP 1.56.342-343: on the order of a king or brāhmaṇa, at a sacrifice, a death, release from bonds, and marriage, shaving is fine on any weekday, star or tithi.',context_quote='nṛpaviprājñayā yajñe maraṇe bandhamokṣaṇeṃ'),
 # upanayana 348-361
 r('upanayana','age','ādhānādaṣṭame varṣe janmato vāgrajanmanām','348','prescribe','NP 1.56.348-349: brāhmaṇas in the 8th year from conception or birth; kings (kṣatriyas) the 11th; vaiśyas the 12th; the 5th from birth for one who wants learning.',context_quote='rājñā mekādaśe maiñjībandhanaṃ dvādaśe viśām'),
 r('upanayana','guru_shukra_asta','dṛśyamānagurau śukre śākheśe cottarāyaṇe','351','prescribe','NP 1.56.351: with Jupiter, Venus and the lord of one\'s Veda-śākhā visible, in uttarāyaṇa. Veda lords: Jupiter, Venus, Mars, Mercury in order (Ṛg, Yajus, Sāma, Atharva).',context_quote='vedānāmadhipā jīvaśukrabhaumabudhāḥ kramāt'),
 r('upanayana','ayana','dṛśyamānagurau śukre śākheśe cottarāyaṇe','351','prescribe','NP 1.56.351: in uttarāyaṇa.'),
 r('upanayana','ritu','śaradgrīṣmavasaṃteṣu vyutkramāttu dvijanmanām','352','prescribe','NP 1.56.352: spring, summer and autumn for the twice-born in reverse order (Interp.: vasanta brāhmaṇa, grīṣma kṣatriya, śarad vaiśya); the five months from Tapas (Māgha) are common to all.',context_quote='mukhyaṃ sādhāraṇaṃ teṣāṃ tapomāsādipañcasu'),
 r('upanayana','masa','mukhyaṃ sādhāraṇaṃ teṣāṃ tapomāsādipañcasu','352','prescribe','NP 1.56.352-354: Māgha, Phālguna, Caitra, Vaiśākha, Jyeṣṭha, with results per month (353-354).',context_quote='svakulācāradharmajño mādhamāse tu phalgune'),
 r('upanayana','tithi','śuklapakṣe dvitīyā ca tṛtīyā pañcamī tathā','355','prescribe','NP 1.56.355-356: bright 2, 3, 5, 13, 10, 7 for vratabandha; 356 "śreṣṭhā tv ekādaśī ṣaṣṭhī dvādaśy anyās tu madhyamāḥ" (whether śreṣṭhā refers back to the 355 list or to 11, 6, 12 is unclear, W); in the dark fortnight 2, 3, 5 (Interp. of dvi-tri-iṣu); other tithis very censured.',context_quote='trayodaśī ca daśamī saptamī vratabandhane'),
 r('upanayana','nakshatra','dhiṣṇānyarkatrayāntejyarudrādityuttarāṇi ca','357','prescribe','NP 1.56.357: Hasta and the next two (arka-traya), Revatī, Puṣya, Ārdrā, Punarvasu, the three Uttaras, Śravaṇa and the next two, Aśvinī (e-text "aṃśvi"), Anurādhā and "abjayoni" (Brahmā\'s star, Interp. Rohiṇī, W).',context_quote='viṣṇutrayāṃśvimitrābjayonibhānyupanāyane'),
 r('upanayana','tara_bala','janmabhāddaśamaṃ karma saṃghātarkṣaṃ tu ṣoḍaśam','358','avoid','NP 1.56.358-359: from the birth star, the 10th (karma), 16th (saṅghāta), 18th (samudaya), 23rd (vināśa) and 25th (mānasa) stars are avoided.'),
 r('upanayana','vara','ācāryasaumyakāvyānāṃ vārāḥ śastāḥ śaśīnayoḥ','359','prescribe','NP 1.56.359-360: Thursday, Wednesday, Friday good; Monday and Sunday middling; the others (Tue, Sat) censured.',context_quote="vārau tu madhyamau caiva vrate 'nyau ninditau matau"),
 r('upanayana','time_of_day','tridhā vibhajya divasaṃ tatrādau karma daivikam','360','prescribe','NP 1.56.360-361: divide the day in three; the first third for rites to the gods (upanayana as daiva, Interp.).'),
 # karnavedha 179-180
 r('karnavedha','nakshatra','citrādityaṃbuviṣṇvaṃbāntyādhimitravasūḍuṣu','179','prescribe','NP 1.56.179-180: karṇavedha in Citrā, Punarvasu, Śravaṇa, Revatī, Anurādhā, Dhaniṣṭhā, Mṛgaśirā and Puṣya, and "ambu" (Interp.: Pūrvāṣāḍhā or Śatabhiṣā, W); the e-text is corrupt here ("ṃbu…ṃbāntyādhi").',context_quote='samṛgejyeṣu bālānāṃ karṇavedhaṅkriyā hitā'),
 # bath after illness 189
 r('bath_after_illness','nakshatra','sthireṣvaditisārpāntyapitṛmārutabheṣu ca','189','avoid','NP 1.56.189: no bath for one freed from illness in the sthira stars, Punarvasu, Āśleṣā, Revatī, Maghā or Svātī; agrees with MC 2.40.',context_quote='na kuryādrogamuktasya snānamāhīṃ duśukrayoḥ'),
 r('bath_after_illness','vara','na kuryādrogamuktasya snānamāhīṃ duśukrayoḥ','189','avoid','NP 1.56.189: nor on Monday or Friday (Interp. of the corrupt "āhīṃduśukrayoḥ" = "ahni indu-śukrayoḥ").'),
 # ploughing 183-185, sowing 186-188
 r('ploughing','nakshatra','mṛdudhruvakṣipracaraviśākhāpitṛbheṣu ca','183','prescribe','NP 1.56.183: first ploughing in mṛdu, dhruva, kṣipra and cara stars, Viśākhā, Maghā and Mūla, with oxen.',context_quote='halapravāhaṃ prathamaṃ vidadhyānmūlabhe vṛṣaiḥ'),
 r('ploughing','other_doshas','halādau vṛṣānāśāya bhatrayaṃ sūryamuktabhāt','184','avoid','NP 1.56.184-185: the plough-wheel (lāṅgala-cakra) counted from the star the Sun has left: 3 for the death of oxen, etc. (cakra layout Interp.).'),
 r('sowing','nakshatra','mṛdudhruvakṣiprabheṣu pitṛvāyuvasūṅṣu','186','prescribe','NP 1.56.186: sowing in mṛdu, dhruva and kṣipra stars, Maghā, Svātī, Dhaniṣṭhā and Mūla.',context_quote='samūlabheṣu bījoptiratyuntkṛṣṭaṃ phalapradā'),
 r('sowing','other_doshas','bhavedbhatritayaṃ mūrghni dhānyanāśāya rāhubhāt','187','avoid','NP 1.56.187-188: the sowing wheel counted from Rāhu\'s star (head 3 grain loss, …).'),
 # cattle 182
 r('cattle_trade','nakshatra','citrāvaruṇavairiñcatryuttarāsu gamāgamam','182','avoid','NP 1.56.182: no moving cattle (going and coming) in Citrā, Śatabhiṣā, Rohiṇī and the three Uttaras, nor on the new moon, 8th or 14th (Interp.: "paśūnāṃ na kadācana").',tag='contextual_activity',basis='cattle movement, not trade as such',context_quote='darśāṣṭabhyāṃ caturdaśyāṃ paśūnāṃ na kadācana'),
]
add8.add('B68_newpair_np156',META,R)
