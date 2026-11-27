"""B97: Jyotirnibandha (Shivaraja), saṃskāra section (OCR lines 6977-7860): ādhāna, puṃsavana, jātakarma, nāmakarma, khaṭvārohaṇa, karṇavedha, niṣkramaṇa, bhūmy-upaveśana, cūḍākaraṇa and its niṣedha, kṣaura-niṣedha, akṣarārambha, upanayana, upākaraṇa, keśānta, samāvartana. Records from the IA djvu OCR (all W). JN is a nibandha of quoted authorities; the quoted author is noted in the interp."""
import add8
B='B97_jn_samskara';W='Jyotirnibandha (Shivaraja)';LC='sources/pass8/jn/jn_djvu.txt'
META=dict(source_work=W,source_class='muhurta_text',text_type='jyotisha nibandha (compilation of quoted authorities)',edition='Jyotirnibandha of Śivarāja, ed. Raṅganātha Śāstrī Vaidya, Ānandāśrama Sanskrit Series (Pune; title page read from OCR); archive.org djvu OCR text (item id not recorded at download, W)',url='https://archive.org/ (item id not recorded)',witness='djvu OCR; quotes are verbatim OCR strings',source_set='extended_list')
T=open(LC).read().split('\n')
def L(q):
    h=[i+1 for i,l in enumerate(T) if q in l];assert len(h)==1,(q,h);return h[0]
def r(a,f,q,cv,pol,interp,tag='direct_activity',basis='activity named in the section heading or verse',**k):
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=LC,source_activity_pair_support=tag,basis=basis,citation='Jyotirnibandha %s (djvu OCR line %d)'%(cv,L(q)),cv=cv,polarity=pol,interp=interp+' OCR-level reading, not checked against the page image (W).');d.update(k);return d
R=[
 r('garbhadhana','day_count','रजोद्दीनतोऽ्या नारयो दिनचतुष्यमू','garbhādhāna v.1 (Nārada)','prohibit','JN quoting Nārada: from the appearance of menses the first four days of the woman are excluded; after that she is pure for these rites. JN then quotes the VS 24.40-42 avoid list.'),
 r('pumsavana','masa','गभ तृतीये वाऽय मासि च','puṃsavana v.1 (Nārada)','prescribe','JN quoting Nārada: puṃsavana when the pregnancy is manifest, in the third month or later (OCR partly garbled).'),
 r('pumsavana','masa','द्विरीये बा तृीये वा माति पुंसवनं भवेत्','puṃsavana v.2 (Jātūkarṇya)','prescribe','JN quoting Jātūkarṇya: puṃsavana in the second or third month.'),
 r('pumsavana','apavada','मटमासेऽपि फतन्यम्','puṃsavana v.2-3 comm.','exempt','JN comment and quotation: because the time is fixed by the month of pregnancy, puṃsavana is done even in a mala-māsa (and, per the quoted verse, the asta of Jupiter and Venus is no fault).',context_quote='मासमाधान्येन विदितस्वात्सु'),
 r('jatakarma','event_relative_day','सूतकान्तेऽ्थवा रिदोः','jātakarma v.1','prescribe','JN jātakarma v.1: performed right at birth, or at the end of the sūtaka, with worship of the ancestors first.'),
 r('jatakarma','ayana','सिखानि तानि कायोणि सौम्यायने दिनेश','jātakarma v.3 (Vasiṣṭha)','prescribe','JN quoting Vasiṣṭha (= VS 26.3): rites whose time has passed are done with the Sun in uttarāyaṇa.'),
 r('namkarana','event_relative_day','पोढशे विंशतौ चैव द्वाविंशे बणतः कमात्','nāmakarma v.3 (Bṛhaspati)','prescribe','JN quoting Bṛhaspati: the naming on the 12th (?), 16th, 20th or 22nd day from birth, by varṇa in order.'),
 r('namkarana','time_of_day','अपरालं च राधि च बजेयेन्नामकर्मणि','nāmakarma v.7','prohibit','JN nāmakarma v.7: the forenoon is best, midday middling; the afternoon and the night are avoided.'),
 r('namkarana','apavada','नामकमोणि गुरुञुक्रयोधूढता नास्ति','nāmakarma v.5-6 comm.','exempt','JN comment with Bṛhaspati: since the day is fixed, the asta (and retrogression) of Jupiter and Venus is no fault for the naming.'),
 r('namkarana','nakshatra','चरस्थिरमृदुक्षिप्रनक्षतरे शुभवासरे','nāmakarma v.9 (Nārada)','prescribe','JN quoting Nārada: if the time is missed, the naming is done in uttarāyaṇa in movable, fixed, soft or light stars, on a benefic weekday with Moon and tārā strength.'),
 r('namkarana','vara','सायाहे दष्टयोगे च शनिभूमिजवारयोः','nāmakarma v.10 (Nṛsiṃha)','prohibit','JN quoting Nṛsiṃha: avoid the evening, a bad yoga, Saturday and Tuesday, riktā and parva tithis and viṣṭi.'),
 r('namkarana','karana','विष्टिं च नामकमौगि चजेयेत्','nāmakarma v.12','prohibit','JN nāmakarma v.12: śakuni and the other fixed karaṇas and viṣṭi are avoided.'),
 r('namkarana','lagna','रायश्च स्थिराः श्रेष्ठा','nāmakarma v.13 (Bṛhaspati)','prescribe','JN quoting Bṛhaspati: fixed signs are best for the naming, dual signs middling.'),
 r('cradling','event_relative_day','खटारोदस्तु कतन्यो दशमे दवाद्रोऽपि वा','khaṭvārohaṇa v.1 (Bṛhaspati)','prescribe','JN quoting Bṛhaspati: putting the child in the cradle (khaṭvārohaṇa) on the 10th, 12th, 16th or 22nd day.'),
 r('cradling','nakshatra','मृदुधुयहषिममे तु माता वा कर्योपितः','khaṭvārohaṇa v.2','prescribe','JN khaṭvārohaṇa v.2: on an auspicious day with Moon and tārā strength, in soft, fixed or light stars; the mother or another woman lays the child down.',context_quote='अभीपुण्यदिवसे चन्दरतारावशान्विते'),
 r('karnavedha','age','मासे षठ सकषम वाऽमेऽपि द्वादशेऽपि वा','karṇavedha v.1 (Garga)','prescribe','JN quoting Garga: ear-piercing in the 6th, 7th, 8th or 12th month.'),
 r('karnavedha','event_relative_day','जन्मतो दशमे वाऽह द्वादशे चाऽथ','karṇavedha v.2 (Bṛhaspati)','prescribe','JN quoting Bṛhaspati: on the 10th, 12th or 16th day from birth, or in the 7th or 8th month.'),
 r('karnavedha','masa','कणेवेधं परशंसन्ति शुृपक्ष शुभे दिने','karṇavedha v.3 (Garga)','prescribe','JN quoting Garga: in Kārttika, Pauṣa, Caitra or Phālguna, in the bright fortnight, on a good day.',context_quote='मासे वाते वा फालुनेऽपि वा'),
 r('karnavedha','other_doshas','कणवेधं न पर्वत कुयचेच्ठेदनं भवेत्','karṇavedha v.4 (Agastya)','prohibit','JN quoting Agastya: no ear-piercing at the twilights, at night, during an eclipse, at tithi junctions or on parva days, or the ear may be cut.'),
 r('karnavedha','lagna','मिथुने मीने कुटीरे कन्यकासु च','karṇavedha v.9 (Bṛhannārada)','prescribe','JN quoting Bṛhannārada: lagnas Taurus, Gemini, Pisces, Cancer (?), Virgo and Libra; Aries and Sagittarius (?) middling; Leo, Scorpio and Aquarius avoided.'),
 r('karnavedha','vara','मन्दारार्काशवाराः स्युवज्यौः','karṇavedha v.11 (Bṛhaspati)','prohibit','JN quoting Bṛhaspati: Saturday, Tuesday and Sunday are avoided; Jupiter, Venus, Mercury and Moon weekdays, navāṃśas and lagnas are honoured.'),
 r('nishkramana','age','टपनिष्करमणं कुर्याचतुे मासि सावने','niṣkramaṇa v.2 (Yama)','prescribe','JN quoting Yama: showing the Sun in the 3rd month, the Moon in the 4th; the niṣkramaṇa in the 4th (sāvana) month.'),
 r('upaveshana','age','पन्मे च तया मासि भू तमुपवेगयद्','bhūmy-upaveśana v.1','prescribe','JN bhūmy-upaveśana v.1: the child is seated on the ground in the fifth month.'),
 r('upaveshana','tithi','तिथि विव्रजयेद्िक्तां','bhūmy-upaveśana v.2','prohibit','JN bhūmy-upaveśana v.2: riktā tithis are avoided; Hasta, the three Uttarās, Mṛgaśiras, Puṣya and others are commended.'),
 r('mundan_chudakarana','age','पञचमे चा ततीयेऽब्दे स्वकुलाचारतोऽपि वा','cūḍākaraṇa v.1 (Nārada)','prescribe','JN quoting Nārada: caula in the 3rd or 5th year, or by family custom.'),
 r('mundan_chudakarana','masa','हित्वा क्षीणविधुं मधुम्','cūḍākaraṇa v.2','prohibit','JN cūḍākaraṇa v.2: in the five months from Māgha (?), leaving out the waning Moon and Caitra, cruel weekdays, night, parva days, the twilight and the birth star (OCR partly garbled).'),
 r('mundan_chudakarana','scope','यदि मूढात्मा तदा गर्भस्य नाशनम्','cūla-niṣedha v.1-2','prohibit','JN cūla-niṣedha: no caula while the mother is pregnant (else the foetus is lost); also not in the 6th or 16th year or the year of marriage.',context_quote='अन्तवेत्नयां तु जायायां नेष्यते'),
 r('mundan_chudakarana','vara','विप्राणां ह ज्ुमो रविः','cūḍākaraṇa v.8 (Bṛhaspati)','prescribe','JN quoting Bṛhaspati: among the malefic weekdays, Sunday is good for brāhmaṇas, Tuesday for kṣatriyas and Saturday for śūdras.'),
 r('shaving','scope','नान्तर्वल्याः पतिः कुर्याद','kṣaura-niṣedha v.1','prohibit','JN kṣaura-niṣedha v.1: the husband of a pregnant wife should not bathe in the sea, cut nails and hair, and the like.'),
 r('shaving','apavada','क्षौरं नैमित्तिकं कु्यानिपेधे','kṣaura-niṣedha v.3-4','exempt','JN kṣaura-niṣedha v.3-4: occasional (naimittika) shaving is done even where prohibited: at the Gaṅgā, at Bhāskara-kṣetra, on the death of parents, at ādhāna and soma rites.'),
 r('vidyarambha','ayana','उद्ग्गते भास्वति पश्वमेऽब्दे','akṣarārambha v.1 (Śrīdhara)','prescribe','JN quoting Śrīdhara: the child begins letters in the fifth year when the Sun has gone north, after worshipping Sarasvatī and Vināyaka.'),
 r('vidyarambha','masa','कुम्भमासं षिषजेयेत्','akṣarārambha v.4 (Nṛsiṃha)','prohibit','JN quoting Nṛsiṃha: akṣara-svīkṛti in the fifth year in uttarāyaṇa, avoiding the Kumbha solar month.'),
 r('vidyarambha','chaturmas','त्वसुपते च जनादंने','akṣarārambha v.5 (Viśvāmitra)','prescribe','JN quoting Viśvāmitra: vidyārambha in the fifth year when Janārdana is not asleep (outside cāturmāsya).'),
 r('upanayana','age','आधानाद्टमे वेषं नन्मतो वाऽग्रनन्मनाम्','upanayana v.5 (Nārada)','prescribe','JN quoting Nārada: brāhmaṇas in the 8th year from conception or birth; kṣatriyas in the 11th; vaiśyas (later).'),
 r('upakarma','nakshatra','अध्यायानामुपाकम श्रावण्यां श्रवणेन तु','upākaraṇa v.1','prescribe','JN upākaraṇa v.1: upākarma on the Śrāvaṇa full moon with Śravaṇa, or on the fifth with Hasta in that month.'),
 r('upakarma','masa','तद भाद्रपदे मासि रवणेन तु कारयेत्','upākaraṇa v.2','prescribe','JN upākaraṇa v.2: if the herbs have not appeared that month, it is done in Bhādrapada with Śravaṇa.'),
 r('keshanta','age','केशान्तं पीदक्ञे वर्प कूर्याचीलोक्तभादिके','keśānta v.1','prescribe','JN keśānta v.1: keśānta in the sixteenth year, in the stars and other limbs given for caula; without Jupiter strength, at the time given for the vow.'),
 r('samavartana','ayana','अथोत्तरायणे शुक्रनीवयोटेश्यमानयोः','samāvartana v.3 (Nārada)','prescribe','JN quoting Nārada: samāvartana in uttarāyaṇa with Venus and Jupiter visible.'),
 r('samavartana','tithi','भरतिपत्पवोरिक्तामा . अष्टमीं च दिनक्षयम्','samāvartana v.5','prohibit','JN samāvartana v.5: avoid pratipad, parva, riktā and amāvāsyā tithis, the eighth and a kṣaya day.'),
]
add8.add(B,META,R)
