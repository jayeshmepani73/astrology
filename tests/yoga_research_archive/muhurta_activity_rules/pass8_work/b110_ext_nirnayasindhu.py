"""B110: extended list — Nirṇayasindhu (Kamalākara), NSP Bombay 1901, archive.org OCR (full text, 3 paricchedas).
Records VQ against the OCR (W). NF for the rest."""
import add8,sys
sys.path.insert(0,'pass8_work');import xg,ocrrec
LC='sources/pass8/nis/nis1901_djvu.txt';G='Nirnayasindhu (Kamalakara)';AB='NirS (NSP 1901)'
D='direct_activity';C='contextual_activity'
S3='3rd pariccheda'
def r(a,f,q,basis,interp,pol='prescribe',tag=D,**kw):return ocrrec.mk(LC,AB,a,f,q,tag,S3+', '+basis,'NirS: '+interp,pol,**kw)
R=[r('garbhadhana','adhika_masa','गर्भाधानं च मलमासशुक्रास्तादावपि कार्यम्‌','garbhādhāna','garbhādhāna is done even in an intercalary (mala) month.','exempt'),
 r('garbhadhana','guru_shukra_asta','गर्भाधानं च मलमासशुक्रास्तादावपि कार्यम्‌','garbhādhāna','garbhādhāna is done even while Venus (or Jupiter) is set.','exempt'),
 r('simantonnayana','guru_shukra_asta','सीमन्तऋतुजन्मसु । सुरासुरेज्ययोश्रैव मौळ्यदोषो न विद्यते','garbhādhāna, Bhṛgu via Jyotirnibandha','(Bhṛgu) in sīmanta, the season rite and birth rites the fault of Jupiter or Venus being set does not apply.','exempt'),
 r('simantonnayana','event_relative_day',"हेमाद्रौ वेजवापः-'चतुर्थे पञ्चमे पष्ठे च'",'sīmantonnayana, Baijavāpa via Hemādri','(Baijavāpa) sīmanta in the 4th, 5th or 6th month (of pregnancy).'),
 r('simantonnayana','tithi','अरिक्तापवेदिवसे','sīmantonnayana, Nārada via Jyotirnibandha','(Nārada) sīmanta on a day that is not riktā or parvan.'),
 r('simantonnayana','nakshatra','सीमन्ते तिष्यहस्तादितिहरिशशशषस्पोणविं','sīmantonnayana, Kālavidhāna','(Kālavidhāna) for sīmanta: Tiṣya (Puṣya), Hasta, Aditi (Punarvasu), Hari (Śravaṇa), Śaśi (Mṛgaśiras) ... (rest garbled in OCR).'),
 r('namkarana','day_count','जननादशरात्रे व्युष्टे शतरात्रे संवत्सरे वा नामकरणम्‌','nāmakaraṇa, Gṛhya-pariśiṣṭa','(Gṛhyapariśiṣṭa) naming after ten nights from birth have passed, or at a hundred nights, or at a year.'),
 r('namkarana','tithi','अमासंक्रान्तिविध्यादौ पराप्तकालेपि नाचरेत्‌','nāmakaraṇa, Garga via Jyotirnibandha','(Garga) not on the new moon, a saṃkrānti, viṣṭi etc., even when the proper time has come.','prohibit'),
 r('cradling','day_count','द्वादशों दिवसः शुभः । त्रयोदशस्तु कन्याया न नक्षत्रविचारणा','dolārohaṇa','putting in the cradle (āndolā-śayana): the 12th day is good for a boy, the 13th for a girl; the nakṣatra need not be examined.',context_quote='आन्दोलाशयने पुंस'),
 r('karnavedha','age','मासे षष्ठे सप्तमे वाएमे वा वेध्या','karṇavedha, Vasiṣṭha and Śrīdhara via Madanaratna','ears are pierced in the 6th, 7th or 8th month.'),
 r('karnavedha','day_count','कणों द्वादशे षोडशेह्नि','karṇavedha, Vasiṣṭha and Śrīdhara via Madanaratna','or on the 12th or 16th day.'),
 r('karnavedha','masa','अत्र जन्ममासो वज्येः','karṇavedha','the birth month is avoided for karṇavedha.','prohibit'),
 r('mundan_chudakarana','age','तृतीयेब्दे शिशो','caula, Bṛhaspati','(Bṛhaspati) caula in the child\'s 3rd year (or 5th, 7th).'),
 r('mundan_chudakarana','ayana','उत्तरायणगे सूर्य विशेषात्सोम्यगोलके','caula, Bṛhaspati via Pārijāta','with the sun in uttarāyaṇa, especially in the northern hemisphere.'),
 r('mundan_chudakarana','paksha','शुक्तपक्षे शुभ प्रोक्तं','caula, Bṛhaspati via Pārijāta','the bright fortnight is auspicious (the dark fortnight except its last third).'),
 r('mundan_chudakarana','vara','रवेरङ्गारकस्येव सूर्यपुत्रस्य चेव हिः','caula, Vasiṣṭha','(Vasiṣṭha) the days of the Sun, Mars and Saturn are condemned for shaving; the others are effective.','prohibit'),
 r('mundan_chudakarana','nakshatra','सौम्यचित्रे नवक्षौरे उत्तमा','caula, Bṛhaspati via Jyotirnibandha','(Bṛhaspati) Śravaṇa, Revatī, Dhaniṣṭhā, Punarvasu, Puṣya, Mṛgaśiras and Citrā are best for the first shaving.'),
 r('mundan_chudakarana','other_doshas','पुत्रचूडाकृतौ माता यदि सा गर्भिणी','caula, Vṛddha-Gārgya','(Vṛddha-Gārgya) if the mother is pregnant at the son\'s cūḍā (he dies by a weapon), so the shaving is avoided (exceptions follow).','prohibit'),
 r('upanayana','age','गर्भाष्टमेऽष्टमे वाब्दे पञ्चमे सप्तमेपि वा','upanayana, Āśvalāyana','upanayana in the 8th year from conception or birth, or the 5th or 7th.'),
 r('upanayana','nakshatra','तिषूत्तरेषु रोहिण्यां हस्त','upanayana, Bṛhaspati','(Bṛhaspati) the three Uttarās, Rohiṇī, Hasta ... (the verse continues on the next OCR line) are best for upanayana.'),
 r('upanayana','vara','जीवशुक्रज्ञवाराः प्रोक्ता व्रते शुभाः','upanayana, Nārada via Jyotirnibandha','(Nārada) Thursday, Friday and Wednesday are good for the vow (upanayana); Monday and Sunday middling.'),
 r('upanayana','other_doshas','प्रकम्पे केतूहमोल्कापतनादिदोपे','upanayana, Garga','(Garga) after an earthquake, a comet, meteors and such portents, (the upanayana is put off) for ten days.','prohibit'),
 r('vedarambha','other_doshas','तदोपनयनं कार्ये वेदारम्भं न कारये','upanayana / anadhyāya, Jyotirnibandha','(Jyotirnibandha) if an anadhyāya falls after the nāndī-śrāddha, the upanayana is done but vedārambha is not.','prohibit'),
 r('keshanta','nakshatra','चोलवत्सवेमार्यात॑ सगोदानत्रतेषु च','mahānāmnī-vratas, Śrīdhara','(Śrīdhara) for the vratas including godāna (keśānta) the tithi, nakṣatra, weekday, aṃśa, varga and rising sign are examined as for caula.',tag=C,context_quote='तिथिनक्षत्रवारांशवगोदयनिरीक्'),
 r('bride_entry','masa','मार्गशीर्षे तथा माघे माधवे ज्येष्ठसंज्ञके','vadhū-praveśa, Jayatuṅga','(Jayatuṅga) the bride\'s entry in Mārgaśīrṣa, Māgha, Mādhava (Vaiśākha) and Jyeṣṭha.'),
 r('bride_entry','day_count','वधूमवेशः संपत्त्य दशमेऽय समे दिने','vadhū-praveśa, Nārada','(Nārada) counting from the wedding day, the bride\'s entry on the 6th, 8th or 10th day, an even day, brings prosperity.'),
 r('bride_entry','nakshatra','पोष्णात्कराच श्रवणाच्च युग्मे हस्तत्रये मूलमघोत्तरास','vadhū-praveśa, Vyavahāratattva','(Vyavahāratattva) Revatī, Hasta, Śravaṇa and the next of each, the three from Hasta, Mūla, Maghā, the Uttarās, Puṣya, Anurādhā.'),
 r('bride_entry','vara','बधूमवेशो रिक्तेतरे व्यकेङुजे च शस्तः','vadhū-praveśa, Vyavahāratattva','on a non-riktā tithi and on a day not of the Sun or Mars.'),
 r('bride_entry','other_doshas','नववध्वा ग्रहगमने प्रतिश्क्रविचारणा नास्ति','vadhū-praveśa, Lalla','(Lalla) when the new bride goes to the house there is no examination of pratiśukra (Venus in front).','exempt'),
 r('dviragamana','masa','माघफाल्गुनवेशाखे शुकृपक्षे शुभे दिने','dvirāgamana, Ṛkṣoccaya','dvirāgamana in Māgha, Phālguna or Vaiśākha.'),
 r('dviragamana','paksha','माघफाल्गुनवेशाखे शुकृपक्षे शुभे दिने','dvirāgamana, Ṛkṣoccaya','in the bright fortnight, on an auspicious day.'),
 r('dviragamana','other_doshas','तदेव बिषुचैबयँ केवलं तु द्विरागमे','vadhū-praveśa / dvirāgamana, Jyotiḥprakāśa','(Jyotiḥprakāśa) the fault of Venus in front (bride\'s widowhood) applies only to the dvirāgamana.','prohibit'),
 r('upakarma','guru_shukra_asta','एतच्च शुक्रास्तादाबपि कार्यम्‌','upākarma (Śrāvaṇa section)','upākarma is done even while Venus is set (the very first one is not).','exempt'),
 r('upakarma','adhika_masa','एतच्चाधिमासे न कार्यम्‌','upākarma','it is not done in an intercalary month.','prohibit'),
 r('upakarma','time_of_day','एतच्चापराह्ने कार्यम्‌','upākarma','it is done in the afternoon (for Sāmagas the forenoon, as discussed).'),
 r('new_grain_eating','vara','गुरुभौमदिने रिक्ते तिथौ नाद्यान्नवोदनस्‌','navānna-śrāddha, Jyotiṣa','new rice is not eaten on a Thursday or Tuesday or on a riktā tithi.','prohibit'),
 r('new_grain_eating','tithi','गुरुभौमदिने रिक्ते तिथौ नाद्यान्नवोदनस्‌','navānna-śrāddha, Jyotiṣa','not on a riktā tithi.','prohibit'),
 r('new_grain_eating','paksha','शुक्रपक्षे तु नवान्नं शस्यते बुधैः','navānna-śrāddha','new grain is praised in the bright fortnight (so not the dark, say the Gauḍas).'),
 r('new_grain_eating','nakshatra','रेवतीश्रुतिपुनवेसुहस्तब्राह्मतः पृथगपि द्वितये','prakīrṇaka muhūrtas, navānna, Śrīpati','(Śrīpati) Revatī, Śravaṇa, Punarvasu, Hasta, Rohiṇī and the next of each for new grain.'),
 r('shaving','guru_shukra_asta','क्षौरं विद्योपविद्यां च यत्नतः परिवजेयेत्‌','acts forbidden at Jupiter\'s and Venus\'s combustion, Śaunaka','(Śaunaka) while Jupiter or Venus is set (and in vyatīpāta, adhimāsa etc.) shaving is carefully avoided.','prohibit',context_quote='गुवादिल्ये व्यतीपाते'),
 r('travel','guru_shukra_asta','विवाहत्रतयात्रादिषुर','acts forbidden at Jupiter\'s and Venus\'s combustion, Śaunaka','(Śaunaka) while Jupiter or Venus is set, marriage, vows, journeys etc. are avoided.','prohibit',context_quote='गुवादिल्ये व्यतीपाते'),
 r('shaving','nakshatra','क्षौरं कार्यं वेष्णवादित्रये च मुक्‍त्वा भोमादित्','śmaśru-karma, Śrīpati','(Śrīpati) shaving in Puṣya, Revatī, Aśvinī, Mṛgaśiras, Jyeṣṭhā, the three from Hasta, Punarvasu and the three from Śravaṇa.',context_quote='पुष्ये पोष्णे चाशिनीष्वेन्ददे च शाक्रे हस्ताद्े'),
 r('shaving','vara','क्षौरं कार्यं वेष्णवादित्रये च मुक्‍त्वा भोमादित्','śmaśru-karma, Śrīpati','avoiding Tuesday, Sunday and Saturday.','prohibit'),
 r('shaving','time_of_day','सौरं विदध्यात्रिशिसंध्ययोवों','śmaśru-karma, Śrīpati','not at night or at the twilights.','prohibit'),
 r('shaving','masa','क्षौरकर्म न कुर्वीत जन्ममासे च जन्मभे','śmaśru-karma','no shaving in the birth month or on the birth nakṣatra.','prohibit'),
 r('shaving','apavada','समश्चठोमनखरच्छेदे नास्ति काळविश्ञोधनम्','śmaśru-karma, Bṛhaspati','(Bṛhaspati) for those in royal service there is no examination of time for cutting beard, hair and nails.','exempt'),
 r('ploughing','nakshatra','दच्वा क्षेत्रपतेवेलिं हृळधरः क्षेत्रं ततः क्षयेत्‌','kṛṣi, Rājamārtaṇḍa','(Rājamārtaṇḍa) in the Uttarās, Revatī, Śravaṇa, Maghā, Mūla, Anurādhā, Aśvinī, Rohiṇī, Hasta, Viśākhā, Puṣya ... the ploughman, after offering to the lord of the field, ploughs.',context_quote='कक्षेपृत्तरपो णबैष्णवमघामूलाबुराधाखिनीमा-'),
 r('new_clothes','nakshatra','नव्यवस्रपरिधानमिष्यते','vastra, Śrīpati','(Śrīpati) new clothes in Rohiṇī, the five from Hasta, Aśvinī, the Uttarās, Punarvasu, Puṣya, Revatī and Dhaniṣṭhā.',context_quote='रोहिणीषु करपश्वकेडखिभे च्युत्तरासु च पुनवेसुद्-'),
 r('new_clothes','vara','मन्दे मलाय च नवाम्वरधारणं स्यात्‌','vastra, Śrīpati','(Śrīpati) new clothes on Saturday bring dirt (the weekday fruits are given).','prohibit'),
 r('jewellery_wearing','nakshatra','हेमादिधारणविधिः कथितो नराणाम्‌','alaṅkāra, Jyotirnibandha','(Jyotirnibandha) wearing gold etc. in Hasta, Anurādhā, Mṛga, Revatī, Dhaniṣṭhā, Citrā, the Uttarās, Punarvasu and Rohiṇī, in a fixed lagna.',context_quote='मृगपूषधनिष्ठयुक्तचित्रोत्तरासु च पुनवेसुरीहिणीपु'),
 r('new_job','nakshatra','रोहिष्युत्तरपोष्णेषु बसुवारुणयोरपि । सेवेत','svāmi-sevā, Caṇḍeśvara','(Caṇḍeśvara) enter a master\'s service in Rohiṇī, the Uttarās, Revatī, Dhaniṣṭhā or Śatabhiṣaj, on a good weekday.'),
 r('business_shop_opening','nakshatra','लाभः सदैव भवति क्रयविक्रया-','kraya-vikraya','buying and selling in the listed nakṣatras always brings profit (trade, read here for business: Interp).',tag=C,context_quote='सारङ्गपाणिरजनीकरमैत्रमेघु'),
 r('cattle_trade','nakshatra','श्रेष्ठ पशुक्रयणमुच्यते','paśu-kṛtya, Caṇḍeśvara','(Caṇḍeśvara) buying animals is best in Hasta, Mūla, Viśākhā, Revatī, Śravaṇa, Anurādhā and Śatabhiṣaj.',context_quote='हस्तमूलविशाखासु रेवत्यां श्रवणे तथा । मैत्रे च वारुणे'),
 r('griha_pravesh_old','vara','भानोश्च भौमस्य विहाय वारौ शूलादियोगानश्षभान्नवापि','gṛha-praveśa, Vṛddha-Gārgya','(Vṛddha-Gārgya) enter the house avoiding Sunday and Tuesday, the nine bad yogas and riktā tithis. The source does not separate new and old houses (contextual, Interp).','prohibit',tag=C),
 r('diksha','eclipses','सूयग्रहणकालेन समो नान्यः कदाचन','mantra-dīkṣā at an eclipse, Kālottara','(Kālottara) for mantra-dīkṣā no time equals a solar eclipse; no month, tithi or weekday checks are needed then.'),
 r('diksha','masa','कातिके तु कृता दीक्षा नृणाँ जन्मविमोचनी','Kārttika observances','dīkṣā taken in Kārttika frees men from rebirth.'),
 r('chhathi_shashthi_puja','day_count','रक्षणीया तथा पष्ठी निशा तत्र विशेषतः','ṣaṣṭhī / janmadā worship, Mārkaṇḍeya via Mitākṣarā','(Mārkaṇḍeya) the sixth night (after birth) is specially guarded, with a vigil and offerings to the Janmadā goddesses.'),
 r('chhathi_shashthi_puja','time_of_day','रक्षणीया तथा पष्ठी निशा तत्र विशेषतः','ṣaṣṭhī / janmadā worship, Mārkaṇḍeya via Mitākṣarā','the rite is at night (a night vigil).')]
NOTE={'royal_coronation':'NirS mentions the abhiṣeka nakṣatra only in eclipse fruits (a king\'s abhiṣeka star eclipsed means loss of the kingdom); no time for the coronation.','*':'No time stated for this activity in the hits read or in the prakīrṇaka muhūrta section (3rd pariccheda), which was read in full.'}
if __name__=='__main__':
    acts={x['activity'] for x in R}
    nf=xg.nf_entries(G,[LC],'B110_ext_nirnayasindhu','Nirṇayasindhu of Kamalākara, Nirṇayasāgara Press, Bombay 1901 (full, 3 paricchedas); archive.org item xqwn_nirnaya-sindhu-by-shri-kamalakara-bhatta-mumbai-1901-nirnaya-sagara-press, djvu OCR',done=acts,notes=NOTE,ss='extended_list',readmsg={a:'the saṃskāra sections and the prakīrṇaka muhūrta section (OCR lines about 12480–17100) were read in full in OCR; other hits were not read individually (W)' for a in xg.nfb.open_acts(G,'x')},extra=' Noisy OCR (W).')
    print(len(R),len(nf))
    if 'dry' in sys.argv:sys.exit()
    add8.add('B110_ext_nirnayasindhu',dict(source_work=G,source_class='nibandha',text_type='dharma_nibandha',edition='Nirṇayasindhu of Kamalākarabhaṭṭa, Nirṇayasāgara Press, Bombay 1901; archive.org djvu OCR (quotes VQ against the OCR, W)',url='https://archive.org/details/xqwn_nirnaya-sindhu-by-shri-kamalakara-bhatta-mumbai-1901-nirnaya-sagara-press',witness='archive.org OCR',source_set='extended_list',core_29_text=None),R,nf=nf)
