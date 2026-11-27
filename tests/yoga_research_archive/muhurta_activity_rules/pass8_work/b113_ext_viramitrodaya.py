"""B113: extended list — Vīramitrodaya, Saṃskāra-prakāśa (Mitra Miśra), Chowkhamba ed., archive.org OCR (viramitrodaya_02_djvu.txt). OCR garbled in places; quotes VQ against the OCR (W)."""
import add8,sys
sys.path.insert(0,'pass8_work');import xg,ocrrec
LC='sources/pass6/ia_texts/viramitrodaya__viramitrodaya_02_djvu.txt';G='Viramitrodaya, Samskara Prakasha (Mitra Mishra)';AB='VMS (Chowkhamba, archive.org OCR)'
D='direct_activity';C='contextual_activity'
def r(a,f,q,sec,interp,pol='prescribe',tag=D,**kw):return ocrrec.mk(LC,AB,a,f,q,tag,'Saṃskāra-prakāśa, '+sec,'VMS: '+interp,pol,**kw)
ASV='सत्राहाश्वलाथनः, उद्गयनापूर्यमाणप्रे कस्याणे नक्षत्र';ASC='चौरुकर्मोपनयनगेादानव्रिवादा इति'
ai='citing Āśvalāyana: caula, upanayana, godāna and vivāha in uttarāyaṇa, in the bright fortnight, under an auspicious nakṣatra'
R=[r('garbhadhana','day_count','पोडशर््तमिशाः सोणां तस्मिन युग्मासु सविद','ṛtu-gamana-kāla (citing Yājñavalkya)','sixteen nights from the onset of menses are the season; approach on the even nights.'),
 r('garbhadhana','tithi','दापाः शमाः स्युस्तिथयो निपेके','garbhādhāna tithi etc. (citing Śrīdhara)','for niṣeka the remaining tithis are good (after excluding those just listed: the 6th, 15th, 4th, 14th, 8th etc.).',context_quote='चतुद॑शीमध्युभयत्र शा'),
 r('garbhadhana','vara','वाराः शराङ्कायप्सतेन्दुजानाम','garbhādhāna (Śrīdhara)','the weekdays of the Moon, Jupiter, Venus and Mercury (gloss follows).'),
 r('garbhadhana','nakshatra','मृरोत्तरावरूणभानि निपेककरर्थे','garbhādhāna (Śrīdhara)','Śravaṇa, Rohiṇī, Hasta, Anurādhā, Svāti, Revatī, Mūla, the Uttarās and Śatabhiṣaj are revered for niṣeka; six are middling; the rest fruitless.',context_quote='एतान्येकादक नक्षत्राणि पूज्यानि'),
 r('pumsavana','masa','अथ पृस्तवनं कुर्याच्रतीये मासि एस्वदम्‌','puṃsavana','puṃsavana in the 3rd month (in the 4th if the pregnancy is not yet evident).'),
 r('pumsavana','paksha','अथ पुप्तवनानमरोभने करोति आपूर्यमाणपसे पुण्या','puṃsavana (citing the gṛhya rule)','puṃsavana (and anavalobhana) in the bright fortnight, on a day the moon is joined with a male (puṃ-) nakṣatra.'),
 r('pumsavana','nakshatra','यदहः पृषा मक्षत्रेण चन्द्रमा युज्यते इति','puṃsavana','on the day the moon is joined with a male nakṣatra.'),
 r('namkarana','tithi','चिद्राख्यां पर्वं नवमीं हिला क्षेपाः शमावराः','tithi etc. for nāmakaraṇa (citing Nṛsiṃha)','leaving out the chidra tithis (4, 6, 8, 12, 14), the parvan and the 9th, the rest are good.'),
 r('namkarana','vara','बुधेन्दुसितजीषानामेश्षके दिव्तोदये','nāmakaraṇa (citing Vasiṣṭha)','the naming is praised on the days of Mercury, the Moon, Venus and Jupiter.'),
 r('namkarana','nakshatra','शयुत्रा धनिष्ठायां रेवती दस्तयोरपि','nāmakaraṇa (citing Bṛhaspati)','naming in Dhaniṣṭhā, Revatī, Hasta, Puṣya, Śravaṇa and others (OCR garbled).'),
 r('cradling','day_count','दोदर दिदमे वापि द्रापे दिवसेऽपिवा','dolārohaṇa (citing Bṛhaspati)','placing in the cradle (dolā) on the 10th or the 12th day (OCR garbled).'),
 r('nishkramana','age','उपनिष्कमणं कु्याचतुर्थे मासि सावने','niṣkramaṇa (citing Yama)','the first outing in the 4th (civil) month.'),
 r('nishkramana','tithi','रिक्ता पष्ठयषटमी दर्शो द्वादशी च विवर्जिताः','niṣkramaṇa','riktā, the 6th, the 8th, the new moon and the 12th are avoided.','prohibit'),
 r('nishkramana','vara','जोवभागीवसोम्यानां शिद्निष्कमणक्रिया','niṣkramaṇa (citing Bṛhaspati)','the outing is praised on the days of Jupiter, Venus and Mercury.'),
 r('nishkramana','nakshatra','इमानि भानि शस्तानि शि्रीनिष्कमणे विधी','niṣkramaṇa (citing Bṛhaspati)','Aśvinī, Revatī, Hasta, Dhaniṣṭhā, Rohiṇī, Śravaṇa, Puṣya, Mṛga, Uttaraphalgunī, Anurādhā, Uttarāṣāḍhā and Punarvasu.',context_quote='अधिनी रेवती दस्तो घनिष्ठा सेहिणी तथा'),
 r('upaveshana','age','पश्चमे च तथा मासि भूमी तमुपयेशयेव','bhūmy-upaveśana (Viṣṇudharmottara)','seat the child on the ground in the 5th month.'),
 r('upaveshana','tithi','तिथि दिवर्जयेद्रक्तां शस्तानि शण भानि मे','bhūmy-upaveśana','avoid the riktā tithis.','prohibit'),
 r('upaveshana','nakshatra','उत्तरात्रितयं सोम्यं पुष्यं दाप्रदैवतम्‌','bhūmy-upaveśana','the three Uttarās, Mṛgaśiras, Puṣya, Jyeṣṭhā, Rohiṇī, Hasta, Aśvinī and Anurādhā are praised.'),
 r('karnavedha','masa','कार्तिके पीपमासे वा चैत्रे वा फारयुनेऽपिवा','karṇavedha (citing Vyāsa)','ear-piercing in Kārttika, Pauṣa, Caitra or Phālguna.'),
 r('karnavedha','paksha','कणेवेधं भरशंप्न्ति ॒ङ्कपक्े मे दिने','karṇavedha (Vyāsa)','in the bright fortnight on an auspicious day.'),
 r('karnavedha','chaturmas','न जन्ममाति न च चैजपौपे न मादरसं्े न हरौ भप्त','karṇavedha (citing Vyavahāroccaya)','not in the birth month, not in Caitra or Pauṣa (sun in Mīna/Dhanus), not while Hari sleeps, nor on riktā tithis.','prohibit'),
 r('karnavedha','masa','यो जन्ममाते क्षुरकं यातां कर्णस्य वेधं कुरुते ऽतिपोहाव','karṇavedha (Vyāsa)','whoever does tonsure or ear-piercing in the birth month suffers loss; the birth month stands also for the birth nakṣatra.','prohibit'),
 r('karnavedha','other_doshas','गलग्रहे न कुरीति यदीच्छेत्पुत्नजी चितम्‌','cūḍākaraṇa tithis','cūḍā, vrata, marriage and ear-piercing are not done on galagraha days.','prohibit',context_quote='चूडां चरतं तथोद्राद कर्णमोरपि वेधनम्‌'),
 r('mundan_chudakarana','other_doshas','गलग्रहे न कुरीति यदीच्छेत्पुत्नजी चितम्‌','cūḍākaraṇa tithis','cūḍā is not done on galagraha days.','prohibit',context_quote='चूडां चरतं तथोद्राद कर्णमोरपि वेधनम्‌'),
 r('vivah','other_doshas','गलग्रहे न कुरीति यदीच्छेत्पुत्नजी चितम्‌','cūḍākaraṇa tithis','marriage is not done on galagraha days.','prohibit',tag=C,context_quote='चूडां चरतं तथोद्राद कर्णमोरपि वेधनम्‌'),
 r('annaprashana','age','पष्ठ मासि शुम चन्दे पक्ष चाप्यसिततरे','annaprāśana (citing Rājamārtaṇḍa)','the first feeding in the 6th month, when the moon is favourable, in the bright fortnight.'),
 r('annaprashana','paksha','पक्षयोरूभयोरुक्त ष्णे चान्त्यत्निक विना','annaprāśana (citing Nārada)','in both fortnights; in the dark one except its last three days.'),
 r('annaprashana','tithi','आओजाश्च तिथयः श्चेष्ठा नवमीपर्वैवर्जिवाः','annaprāśana (Bṛhannāradīya)','the odd tithis except the 9th and parvan are best; among the even, the 10th and 2nd.'),
 r('annaprashana','nakshatra','श्रविष्ठा च शुमा छेते पोडशान्नाशने छभाः','annaprāśana (citing Bṛhaspati)','sixteen nakṣatras from Revatī, Aśvinī, Mṛga, Hasta … Rohiṇī, Anurādhā, Puṣya, Śatabhiṣaj, the Uttarās and Śraviṣṭhā are good for feeding.',context_quote='पोप्णादिवीन्दुदस्तान्विसाप्रेप्णददामवाः'),
 r('mundan_chudakarana','tithi','घ्रयोद्शी तृतीया च चौलकर्मद्वमावहाः','cūḍākaraṇa (citing Parāśara)','the 5th, 7th, 10th, 11th, 13th and 3rd tithis are auspicious for caula.'),
 r('mundan_chudakarana','tithi','पष्रयषटमी चतुथी च नवमी च चतुर्दशी','cūḍākaraṇa (citing Nṛsiṃha)','the 6th, 8th, 4th, 9th, 14th, 12th, new and full moon and pratipad are condemned.','prohibit'),
 r('mundan_chudakarana','vara','पितिश्पसीम्यवारेषु चौर पक्षद्रये दितम्‌','cūḍākaraṇa (citing Parāśara)','caula on the days of Jupiter, Venus and Mercury is good in both fortnights; Monday in the bright one; the rest are not good.'),
 r('mundan_chudakarana','ayana',ASV,'upanayana, ayana section',ai+'.',context_quote=ASC),
 r('mundan_chudakarana','paksha',ASV,'upanayana, ayana section',ai+'.',context_quote=ASC),
 r('keshanta','ayana',ASV,'upanayana, ayana section',ai+' (godāna = keśānta).',context_quote=ASC),
 r('keshanta','paksha',ASV,'upanayana, ayana section',ai+' (godāna = keśānta).',context_quote=ASC),
 r('keshanta','nakshatra',ASV,'upanayana, ayana section',ai+' (godāna = keśānta).',context_quote=ASC),
 r('vivah','ayana',ASV,'upanayana, ayana section',ai+'.',context_quote=ASC),
 r('vivah','paksha',ASV,'upanayana, ayana section',ai+'.',context_quote=ASC),
 r('upanayana','paksha',ASV,'upanayana, ayana section',ai+'.',context_quote=ASC),
 r('upanayana','ayana','उत्तरायणे सूर्ये कत्तव्यं द्यपनायनम्‌','upanayana, ayana (citing Nṛsiṃha)','upanayana is done while the sun is in uttarāyaṇa.'),
 r('upanayana','ritu','ऋतो वसन्ते विप्राणां ग्रीष्मे राज्ञां शरद्थ','upanayana, ṛtu','spring for brāhmaṇas, summer for kings, autumn (for vaiśyas).'),
 r('upanayana','tithi','दयोदक्षी तृर्षाया च थुक्टे श्रेष्ठाः प्रचोदिताः','upanayana tithis (citing Bṛhaspati)','the 2nd, 5th, 6th, 7th, 10th, 13th and 3rd in the bright fortnight are best.',context_quote='द्वितीया पश्चमी पष्ठ सप्तमी दशमी तथा'),
 r('upanayana','vara','गुरुथकदुधानां त वाराः श्रषठतमा; स्मृताः','upanayana weekdays (citing Nārada)','the days of Jupiter, Venus and Mercury are best; Monday lowest, Sunday middling.'),
 r('upakarma','nakshatra','अध्यायानायुपाकमं श्रावण्यां श्रवणेन वा।','upākaraṇa','the upākarma of the Vedic texts on the Śrāvaṇa full moon or under Śravaṇa, or under Hasta, or on the 5th of Śrāvaṇa.',context_quote='दस्तेनोपधिभावे वा पञ्चम्या श्रावणस्य त'),
 r('upakarma','masa','अध्यायानायुपाकमं श्रावण्यां श्रवणेन वा।','upākaraṇa','in Śrāvaṇa.'),
 r('upakarma','eclipses','सेक्रमदृ्टेषु उपाकर्म न कार्यम्‌','upākaraṇa','the upākarma is not done when the parvan, Śravaṇa or Hasta is spoiled by an eclipse or saṃkrānti.','prohibit',context_quote='अदसंकरान्तियुकतेषु दस्तश्रवणपर्वष्'),
 r('samavartana','ayana','अधोत्तरायणे जविशकयोरश्यमानयोः','samāvartana kāla-nirṇaya (citing Laghu-Nārada)','in uttarāyaṇa while Jupiter and Venus are visible.'),
 r('samavartana','guru_shukra_asta','अधोत्तरायणे जविशकयोरश्यमानयोः','samāvartana kāla-nirṇaya','only while Jupiter and Venus are visible (not set).','prohibit'),
 r('samavartana','tithi','विच्छिद्राषु विरिक्ताघ् तिपिषु स्नानमाचरेद्‌','samāvartana (citing Devarāta)','the bath on tithis that are neither chidra nor riktā.'),
 r('samavartana','nakshatra','हस्तश्रदणपौप्णाथ स्नानकर्मणि पूजिताः','samāvartana (citing Nṛsiṃha)','the three Uttarās, Maghā, Mṛga, Rohiṇī, Punarvasu, Puṣya, Hasta, Śravaṇa and Revatī are revered for the bath.',context_quote='घीण्युत्तराणि पैतरन्दुरोहिण्यादिर्यपुष्पभाः'),
 r('vivah','age','विशषदरषो वहेकन्यां हुयं द्रादशवार्पिकीम्‌','vadhū-vara vivāha-kāla (citing Manu)','a man of thirty marries a girl of twelve (and so on).')]
NOTE={'*':'No time stated for this activity in the Saṃskāra-prakāśa kāla sections located by heading in the OCR (W).'}
if __name__=='__main__':
    acts={x['activity'] for x in R}
    nf=xg.nf_entries(G,[LC],'B113_ext_viramitrodaya','Vīramitrodaya, Saṃskāra-prakāśa (Mitra Miśra), Chowkhamba Sanskrit Series ed.; archive.org OCR viramitrodaya_02_djvu.txt (35,532 lines)',done=acts,notes=NOTE,ss='extended_list',readmsg={a:'the kāla sections for garbhādhāna, puṃsavana, nāmakaraṇa, dolā, niṣkramaṇa, upaveśana, karṇavedha, annaprāśana, cūḍā, upanayana, upākarma, samāvartana and vivāha were located by "अथ…" headings and read in OCR; the full volume was keyword-scanned but not read line by line (W)' for a in xg.nfb.open_acts(G,'x')},extra=' OCR is garbled in places, so keyword hits under-count (W).')
    print(len(R),len(nf))
    if 'dry' in sys.argv:sys.exit()
    add8.add('B113_ext_viramitrodaya',dict(source_work=G,source_class='nibandha',text_type='dharma_nibandha',edition='Vīramitrodaya, Saṃskāra-prakāśa, Chowkhamba ed.; archive.org OCR (quotes VQ against the OCR, W)',url='https://archive.org/details/viramitrodaya',witness='archive.org OCR',source_set='extended_list',core_29_text=None),R,nf=nf)
