"""B111: extended list — Dharmasindhu (Kāśīnātha Upādhyāya), NSP ed. (Kṛṣṇa Śāstrī Navare), archive.org DLI OCR in.ernet.dli.2015.513461 (full; ends 'इति धर्मसिन्धुः समाप्तः').
The OCR runs words together; quotes are VQ against the OCR (W)."""
import add8,sys
sys.path.insert(0,'pass8_work');import xg,ocrrec
LC='sources/pass8/dhs/dhs_djvu.txt';G='Dharmasindhu';AB='DhS (NSP, DLI OCR)'
D='direct_activity';C='contextual_activity'
def r(a,f,q,sec,interp,pol='prescribe',tag=D,**kw):return ocrrec.mk(LC,AB,a,f,q,tag,sec,'DhS: '+interp,pol,**kw)
NK='3rd pariccheda, niṣkramaṇa etc.'
R=[r('yajna_havan','tithi','आधानंतुपवैणिनक्षतेचोक्तम्‌','2nd pariccheda, ādhāna-kāla','the (śrauta) fire-setting (ādhāna) is on a parvan and under the stated nakṣatra.'),
 r('yajna_havan','ritu','वसन्तऋतुपर्वाक्तनक्षतरयेतत्रितयसम्निपातेपशस्ततमम्‌','2nd pariccheda, ādhāna-kāla','the coincidence of spring, the parvan and the stated nakṣatra is best; without the season, middling; parvan or nakṣatra alone, lowest.'),
 r('yajna_havan','nakshatra','नक्षत्राणितुकृत्तिकारोहिणीविश्ाखापएू्वफल्य॒न्युत्तराफ-','2nd pariccheda, ādhāna-kāla','the nakṣatras (Āśvalāyana) are Kṛttikā, Rohiṇī, Viśākhā, the Phalgunīs, Mṛgaśiras and Uttarabhādrapadā.'),
 r('upakarma','nakshatra','तत्रवन्दरचानांभावणणुद्धप्षेश्रवणनक्षत्र॑पशमीहस्तइतिकाटन्रयम्‌','2nd pariccheda, upākarma-kāla','for Ṛgvedins three times: Śravaṇa nakṣatra in the bright half of Śrāvaṇa, the 5th, or Hasta; Śravaṇa is the main one.'),
 r('upakarma','masa','तत्रवन्दरचानांभावणणुद्धप्षेश्रवणनक्षत्र॑पशमीहस्तइतिकाटन्रयम्‌','2nd pariccheda, upākarma-kāla','in Śrāvaṇa, bright fortnight.'),
 r('cradling','day_count','शुभः । त्रयोदशस्तुकन्यायाननक्षत्रविचारणा','3rd pariccheda, āndolārohaṇa','cradling on the 12th day for a boy, the 13th for a girl, without examining the nakṣatra.',context_quote='आन्दोखशयनेपुंसोद्रादशोदिवसः'),
 r('cradling','nakshatra','तिनक्षतरषुशुभवारेरिक्तातिरिक्ततिथौचन्द्रताराबटेकुख्योषिद्धिरान्दो खशयनंका्यम्‌','3rd pariccheda, āndolārohaṇa','on another day: the Uttarās, Rohiṇī, Hasta, Aśvinī, Puṣya, Revatī, Anurādhā, Mṛga, Citrā, Punarvasu, Śravaṇa and Svāti, on a good weekday, a non-riktā tithi, with moon- and star-strength.',context_quote='उत्तरात्रयरोहिणीहस्ताश्विनी पुष्यरेवत्यनुराधामगचित्रा पुनवेसुश्रवणसा-'),
 r('cradling','tithi','तिनक्षतरषुशुभवारेरिक्तातिरिक्ततिथौचन्द्रताराबटेकुख्योषिद्धिरान्दो खशयनंका्यम्‌','3rd pariccheda, āndolārohaṇa','on a tithi other than riktā.'),
 r('cradling','tara_bala','तिनक्षतरषुशुभवारेरिक्तातिरिक्ततिथौचन्द्रताराबटेकुख्योषिद्धिरान्दो खशयनंका्यम्‌','3rd pariccheda, āndolārohaṇa','with candra- and tārā-bala.'),
 r('nishkramana','age','चतुर्थमासिअनपाशनकारेवानिष्क्रमणम्‌',NK,'niṣkramaṇa in the 4th month or at the time of annaprāśana (sun-viewing in the 3rd).'),
 r('nishkramana','paksha','तजरकालः शुङ्कपक्षःशुभःपोक्तःकृणश्वान्त्य-',NK,'the bright fortnight is good, the dark one except its last three days.'),
 r('nishkramana','tithi','रिक्ताषष्टयष्टमीदशद्रादशीचविवजिता',NK,'riktā, the 6th, the 8th, the new moon and the 12th are avoided.','prohibit'),
 r('nishkramana','vara','गुरुशुक्रबुधवाराः अरिविनी',NK,'Thursday, Friday and Wednesday are good.'),
 r('nishkramana','nakshatra','रोहिणीमृग पुष्योत्तरात्रयहस्तथनिषएरा्रवणरेवती पुनवेस्वनुराधानक्षत्राणिचकशस्तानि',NK,'Aśvinī, Rohiṇī, Mṛga, Puṣya, the Uttarās, Hasta, Dhaniṣṭhā, Śravaṇa, Revatī, Punarvasu and Anurādhā are praised.'),
 r('upaveshana','age','पञथममासेनिष्कमोक्ततिथ्यादौभोमवटेसतिभूम्युपवेशनंकार्यम्‌',NK,'sitting on the ground (upaveśana) in the 5th month, on the tithis etc. given for niṣkramaṇa, when Mars is strong.'),
 r('upaveshana','tithi','पञथममासेनिष्कमोक्ततिथ्यादौभोमवटेसतिभूम्युपवेशनंकार्यम्‌',NK,'on the tithis (and nakṣatras, weekdays) stated for niṣkramaṇa.',tag=C),
 r('annaprashana','age','पष्ठेऽष्टमेदशमेद्रादशेवामासेपूर्णेवत्सरेवा पुंसोन्नपराशनम्‌',NK,'for a boy annaprāśana in the 6th, 8th, 10th or 12th month or at a full year; for girls the 5th, 7th or 9th.'),
 r('annaprashana','tithi','प्राशनेतिथयःशथुभाः',NK,'the 2nd, 3rd, 5th, 7th, 13th and 10th tithis are good.',context_quote='जयोदशीचदशमी'),
 r('annaprashana','vara','बुधशुक्रगुरूषाराः शुभाः रविचन्द्रवारोकचित्‌',NK,'Wednesday, Friday and Thursday are good; Sunday and Monday per some.'),
 r('annaprashana','nakshatra','हिणीमृगपुनवसुपुष्योत्तरात्रयरस्तचित्रास्वात्यनुराधाश्रवणधनिष्ठाशततारकारेवत्यः',NK,'Aśvinī, Rohiṇī, Mṛga, Punarvasu, Puṣya, the Uttarās, Hasta, Citrā, Svāti, Anurādhā, Śravaṇa, Dhaniṣṭhā, Śatabhiṣaj and Revatī.'),
 r('annaprashana','yoga','भद्राविधूतिव्यतीपातगण्डातिगण्डवजशुखपरिषा',NK,'bhadrā, vaidhṛti, vyatīpāta, gaṇḍa, atigaṇḍa, vajra, śūla and parigha are avoided.','prohibit'),
 r('annaprashana','guru_shukra_asta','स्कारेषुमलमासगुरशुक्रास्तादिदोषोनास्तिइत्युक्ततच्छद्धकाटेष्वसंभवेक्ञेयम्‌',NK,'for the rites up to annaprāśana, mala-māsa and Jupiter/Venus combustion are no fault, but only when a clean time is impossible (so with a 6th-month fault, use the 8th month).','exempt'),
 r('nishkramana','guru_shukra_asta','स्कारेषुमलमासगुरशुक्रास्तादिदोषोनास्तिइत्युक्ततच्छद्धकाटेष्वसंभवेक्ञेयम्‌',NK,'for the rites up to annaprāśana (incl. niṣkramaṇa), combustion is no fault only if a clean time is impossible.','exempt'),
 r('karnavedha','day_count','दशमेद्रादशेवाहिषोडशेकणेवेधनम्‌','3rd pariccheda, karṇavedha','ear-piercing on the 10th, 12th or 16th day (or the 6th, 7th, 8th month or odd years).'),
 r('karnavedha','masa','कािकेपौषमासेवाचेत्रेवाफाल्णनेपिवा','3rd pariccheda, karṇavedha','from the 3rd year on, in Kārttika, Pauṣa, Caitra or Phālguna.'),
 r('karnavedha','paksha','शुभःमो क्तोजन्ममासोनिषेथितः','3rd pariccheda, karṇavedha','the bright fortnight is good; the birth month is forbidden.',context_quote='शष्टपक्षः'),
 r('karnavedha','chaturmas','भद्रायां विष्णुशयनेकर्णवेधंविव्जयेत्‌','3rd pariccheda, karṇavedha','avoid ear-piercing in bhadrā and during Viṣṇu\'s sleep (cāturmāsya).','prohibit'),
 r('karnavedha','tithi','द्रादशीपश्चमीहास्तातृतीयाकणवेषने','3rd pariccheda, karṇavedha','the 2nd, 10th, 6th, 7th, 13th, 12th, 5th and 3rd tithis are praised for ear-piercing.'),
 r('karnavedha','nakshatra','बुधगुरशुक्रवाराःपुष्यपुनवेसुम्रगोत्तरा्रयषहस्तचित्राश्विनी भरवणरेवतीधनिष्ठाः शुभाः','3rd pariccheda, karṇavedha','Puṣya, Punarvasu, Mṛga, the Uttarās, Hasta, Citrā, Aśvinī, Śravaṇa, Revatī, Dhaniṣṭhā.'),
 r('karnavedha','vara','बुधगुरशुक्रवाराःपुष्यपुनवेसुम्रगोत्तरा्रयषहस्तचित्राश्विनी भरवणरेवतीधनिष्ठाः शुभाः','3rd pariccheda, karṇavedha','Wednesday, Thursday and Friday are good (the previous OCR line ends with चन्द्र, i.e. Monday is listed too).'),
 r('vidyarambha','age','पञ्चमेपर्षअक्षरटेखनारम्भरत्तरायणेकायः','3rd pariccheda, vidyārambha','beginning letters in the 5th year.'),
 r('vidyarambha','ayana','पञ्चमेपर्षअक्षरटेखनारम्भरत्तरायणेकायः','3rd pariccheda, vidyārambha','in uttarāyaṇa; the sun in Kumbha is avoided.'),
 r('vidyarambha','paksha','शुद्कपक्षःशुभःपोक्तःकृष्णशान्त्यत्रिकंविना।','3rd pariccheda, vidyārambha','bright fortnight; dark except its last three days.'),
 r('vidyarambha','tithi','द्वितीयाततीयापशथमीदशम्ये-','3rd pariccheda, vidyārambha','the 2nd, 3rd, 5th, 10th, 11th, 12th and 13th are best.'),
 r('vidyarambha','nakshatra','श्रवणधनिष्ठाश्षततारकारेवत्यो भोपहनिभिन्नवाराथशभाः','3rd pariccheda, vidyārambha','Aśvinī, Mṛga, Ārdrā, Punarvasu, Puṣya, Hasta, Citrā, Svāti, Anurādhā, Śravaṇa, Dhaniṣṭhā, Śatabhiṣaj, Revatī; weekdays other than (Tuesday and Saturday) are good.'),
 r('upanayana','age','गभैतोजन्मतोवापशचमेषटमेवावर्भत्राह्मणस्योपनयनम्‌','3rd pariccheda, upanayana-kāla','for a brāhmaṇa in the 5th or 8th year from conception or birth.'),
 r('upanayana','ayana','विप्रक्षत्रिययोरुत्तरायणेमो वन्धः','3rd pariccheda, upanayana-kāla','for brāhmaṇa and kṣatriya the girdle-tying in uttarāyaṇa (for a vaiśya even dakṣiṇāyana).'),
 r('upanayana','ritu','ब्राह्मणग्रुपनयीतग्रीष्मेराजन्यंशारदिषैर्यम्‌','3rd pariccheda, upanayana-kāla','a brāhmaṇa in spring, a kṣatriya in summer, a vaiśya in autumn.'),
 r('upanayana','masa','माघादिशुक्रान्तकपशथ्चमासाःसाधारणा','3rd pariccheda, upanayana-kāla','the five months from Māgha to Śukra (Jyeṣṭha) are common to all.'),
 r('keshanta','ayana','रिक्रमेणजन्मतस्रयोदशादिषुवर्षपूत्तरायणचौ टोक्ततिथिनक्षत्रवारादिषुकार्याणि','3rd pariccheda, vratas (godāna-vrata among them)','the four vratas (mahānāmnī, mahāvrata, upaniṣad, godāna) are done in order from the 13th year, in uttarāyaṇa, on the tithis, nakṣatras and weekdays stated for caula.'),
 r('keshanta','nakshatra','रिक्रमेणजन्मतस्रयोदशादिषुवर्षपूत्तरायणचौ टोक्ततिथिनक्षत्रवारादिषुकार्याणि','3rd pariccheda, vratas','godāna on the caula nakṣatras (cross-reference).',tag=C),
 r('vivah','masa','माधफार्शनवैशाख्येष्ठमासाः शुभदाः','3rd pariccheda, vivāha-māsa','Māgha, Phālguna, Vaiśākha and Jyeṣṭha are good for marriage (Mārgaśīrṣa per some).'),
 r('sagai_vagdana','nakshatra','विवाहन्ष्रादियुतेुदिनेवरखपित्रादिःकन्याश्रहंग-','3rd pariccheda, vāgdāna','on a day with the marriage nakṣatra etc., the groom\'s father goes to the girl\'s house (for the vāgdāna).'),
 r('bride_entry','day_count','विवाहात्पोडशदिनान्तःसमदिनेषुप ध पसप्तमनवमदिनेषुचरा-','3rd pariccheda, vadhū-praveśa','within 16 days of the wedding, on even days, or the 5th, 7th, 9th days.'),
 r('bride_entry','guru_shukra_asta','छाधभावेपिशरुथक्रास्तादावपिनदोषः','3rd pariccheda, vadhū-praveśa','within the 16 days, even without nakṣatra, tithi and moon strength, and even with Jupiter/Venus set, there is no fault.','exempt'),
 r('bride_entry','other_doshas','संक्रान्तिविष्यादोपाप्रकाटे पिनाचरेत्‌','3rd pariccheda, vadhū-praveśa','(but) vyatīpāta, kṣaya-tithi, eclipse, vaidhṛti, new moon, saṃkrānti, viṣṭi are avoided even at the due time.','prohibit'),
 r('bride_entry','nakshatra','णीशगपुष्यमपो तरात्रयहस्तचित्रास्वात्यनुराधामूखश्रवणधनिषएठारेवत्यःशुभाः','3rd pariccheda, vadhū-praveśa','after the 16 days: Aśvinī, Rohiṇī, Mṛga, Puṣya, Maghā, the Uttarās, Hasta, Citrā, Svāti, Anurādhā, Mūla, Śravaṇa, Dhaniṣṭhā, Revatī.'),
 r('bride_entry','masa','सोत्तरमागेशीषमाघफात्यनवैशाखन्येष्टमासाः शुभाः','3rd pariccheda, vadhū-praveśa','after a month: Mārgaśīrṣa, Māgha, Phālguna, Vaiśākha, Jyeṣṭha.'),
 r('bride_entry','tithi','चतुर्थानवमी चतुदंशीपशदरी-','3rd pariccheda, vadhū-praveśa','the 4th, 9th, 14th and others are avoided (tithis other than these good).','prohibit'),
 r('dviragamana','masa','तत्रमापफाच्छनवेशाखाःशहपक्षथशभाः','3rd pariccheda, dvirāgamana','Māgha, Phālguna, Vaiśākha.'),
 r('dviragamana','paksha','तत्रमापफाच्छनवेशाखाःशहपक्षथशभाः','3rd pariccheda, dvirāgamana','bright fortnight.'),
 r('dviragamana','vara','बुधगुरुथुक्रवारेगरथक्रास्तादिरहितेस्थिरग्नादिशुभकलेदितीयवधूपवेशाः शमः','3rd pariccheda, dvirāgamana','on Monday, Wednesday, Thursday, Friday, without Jupiter/Venus combustion, in a fixed lagna.',context_quote='णीपुन्व॑सुपुष्योत्तरात्रयानुराधाज्येष्ठाहस्तखाती चिन्ाश्रवणदाततारकानकषत्ेषुचनद्र-'),
 r('dviragamana','nakshatra','णीपुन्व॑सुपुष्योत्तरात्रयानुराधाज्येष्ठाहस्तखाती चिन्ाश्रवणदाततारकानकषत्ेषुचनद्र-','3rd pariccheda, dvirāgamana','Aśvinī, Rohiṇī, Punarvasu, Puṣya, the Uttarās, Anurādhā, Jyeṣṭhā, Hasta, Svāti, Citrā, Śravaṇa, Śatabhiṣaj.'),
 r('dviragamana','adhika_masa','द्िरागमनेऽधिमासविष्णुरायनमासाःसमवत्सराःपतिशुक्रादिदोषाश्चवर्म्याः','3rd pariccheda, dvirāgamana','in dvirāgamana avoid the adhimāsa, the months of Viṣṇu\'s sleep, even years and pratiśukra.','prohibit'),
 r('well_digging','ayana','वाषीक्रूपतडागादुत्सर्मउत्तरायणेमाधादिमास्षपटकस्य','3rd pariccheda, vāpī-kūpa-utsarga (dedication of wells and tanks)','dedication of wells and tanks in uttarāyaṇa, in the six months from Māgha, bright fortnight. Dedication, not digging (contextual).',tag=C,context_quote='शुक्कपक्षेपुभरशस्तः'),
 r('well_digging','nakshatra','तिथिषुवुधगरुशुकरसोमवारेषुजरोत्सगः शुभः','3rd pariccheda, vāpī-kūpa-utsarga','the dedication of water is good under the listed nakṣatras and tithis and on Wednesday, Thursday, Friday and Monday.',tag=C),
 r('well_digging','chaturmas','चतुषुविष्णुशयनमासेषुशुक्रास्तादो चवज्यंम्‌','3rd pariccheda, vāpī-kūpa-utsarga','it is avoided in the four months of Viṣṇu\'s sleep and while Venus is set.','prohibit',tag=C),
 r('tree_planting','nakshatra','विशाखाब्ुराधामूलङततारकारेवतीषुसत्तिथिवारेषुक्षरतारोपःशस्तः','3rd pariccheda, vṛkṣādi-ropaṇa','planting trees in Aśvinī, Rohiṇī, Mṛga, Puṣya, Maghā, the Uttarās, Hasta, Citrā, Viśākhā, Anurādhā, Mūla, Śatabhiṣaj and Revatī on good tithis and weekdays.'),
 r('idol_pratishtha','masa','भतिष्ठासवेदे वानावैशाखज्येष्टफास्णुने','3rd pariccheda, mūrti-pratiṣṭhā','installation of all gods in Vaiśākha, Jyeṣṭha, Phālguna (and Caitra, Māgha as options).'),
 r('idol_pratishtha','ayana','सौम्यायनेशभामोक्तानिन्दितादक्षिणायने','3rd pariccheda, mūrti-pratiṣṭhā','good in uttarāyaṇa, condemned in dakṣiṇāyana (some goddesses excepted).')]
NOTE={'*':'No time stated for this activity in the 3rd-pariccheda saṃskāra, utsarga and pratiṣṭhā sections, which were read in OCR; other hits not read individually (W).'}
if __name__=='__main__':
    acts={x['activity'] for x in R}
    nf=xg.nf_entries(G,[LC],'B111_ext_dharmasindhu','Dharmasindhu of Kāśīnātha Upādhyāya, Nirṇayasāgara Press ed. (Kṛṣṇa Śāstrī Navare); archive.org DLI in.ernet.dli.2015.513461 djvu OCR (full text)',done=acts,notes=NOTE,ss='extended_list',readmsg={a:'the sections on ādhāna and upākarma (2nd pariccheda) and on saṃskāras, vivāha, vadhū-praveśa, utsarga and pratiṣṭhā (3rd pariccheda, OCR lines about 6400–11600) were read; hits elsewhere not read individually (W)' for a in xg.nfb.open_acts(G,'x')},extra=' OCR runs words together, so the keyword regex under-counts (W).')
    print(len(R),len(nf))
    if 'dry' in sys.argv:sys.exit()
    add8.add('B111_ext_dharmasindhu',dict(source_work=G,source_class='nibandha',text_type='dharma_nibandha',edition='Dharmasindhu of Kāśīnātha Upādhyāya, Nirṇayasāgara Press ed. (Kṛṣṇa Śāstrī Navare); archive.org DLI djvu OCR (quotes VQ against the OCR, W)',url='https://archive.org/details/in.ernet.dli.2015.513461',witness='archive.org OCR',source_set='extended_list',core_29_text=None),R,nf=nf)
