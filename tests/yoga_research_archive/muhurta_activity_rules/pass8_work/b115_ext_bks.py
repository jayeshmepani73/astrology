"""B115: extended list — Baudhāyanīya Brahmakarmasamuccaya (Gokarṇa: Śrī Medhā Dakṣiṇāmūrti Saṃskṛta Vidyāpīṭha), archive.org OCR (Gurukul Kangri collection), full volume, fetched pass 8 to sources/pass8/bks/."""
import add8,sys
sys.path.insert(0,'pass8_work');import xg,ocrrec
LC='sources/pass8/bks/bks_djvu.txt';G='Baudhayaniya Brahmakarmasamuccaya';AB='BKS (Gokarṇa ed., archive.org OCR)'
D='direct_activity';C='contextual_activity'
def r(a,f,q,sec,interp,pol='prescribe',tag=D,**kw):return ocrrec.mk(LC,AB,a,f,q,tag,sec,'BKS: '+interp,pol,**kw)
CH='चौलं कुर्यादिति निष्कर्षः'
chi='summary (niṣkarṣa) for caula: in the 2nd, 3rd, 5th or 7th year, in uttarāyaṇa, bright fortnight, avoiding Jupiter/Venus combustion, mala-māsa and the birth month, tithi and nakṣatra, on good weekdays and tithis, under Aśvinī … Revatī, in Vṛṣa, Mithuna, Karka, Kanyā, Tulā, Makara, Mīna lagnas with a clean 8th and 9th'
GP='यज्ञो ग्रहप्रवेशश्र प्रतिष्ठादेवभूभ्रुजाम्‌';GPc='पुण्यानि यानि कर्माणि न स्युः सुते जगत्पतो'
gpi='citing a jyotiṣa work: sacrifice, house entry, installation of gods and kings and other meritorious acts are not done while the Lord of the world (Viṣṇu) sleeps'
R=[r('garbhadhana','day_count','तासामाद्याञ्चतस्तस्तु निन्दितैकादशी च या','garbhādhāna-kāla-nirṇaya (citing Manu)','of the sixteen nights the first four, the 11th and the 13th are condemned; the other ten are praised, the even ones more so.'),
 r('pumsavana','masa','तृतीये मासि शुभग्रहाणां वारे रिक्तार्वाजितायां तिथो','puṃsavana summary','puṃsavana once the pregnancy is known, in the 3rd month, on a weekday of a benefic, on a tithi other than riktā.'),
 r('pumsavana','vara','तृतीये मासि शुभग्रहाणां वारे रिक्तार्वाजितायां तिथो','puṃsavana summary','on the weekday of a benefic (footnote: Monday, Wednesday, Thursday, Friday).'),
 r('pumsavana','tithi','तृतीये मासि शुभग्रहाणां वारे रिक्तार्वाजितायां तिथो','puṃsavana summary','on a tithi other than riktā.'),
 r('pumsavana','nakshatra','ख्ृगशीर्षेतिष्यहस्तश्रवणान्यतमे नक्षत्रे','puṃsavana summary','under one of Mṛgaśiras, Puṣya, Hasta, Śravaṇa.'),
 r('pumsavana','lagna','मिथुनकर्ककन्यावर्जिते अष्टमशुद्धिय॒ते','puṃsavana summary','in a lagna other than Mithuna, Karka, Kanyā, with a clean 8th.'),
 r('simantonnayana','masa','प्रथमगर्भायाश्चतुर्थे मासि सीमन्तोन्नयनम्‌','sīmantonnayana (citing the Baudhāyana gṛhya)','for the first pregnancy, sīmantonnayana in the 4th month.'),
 r('simantonnayana','tithi','षठ्यष्टमीद्वादश्यः पक्षाच्छित्राः, चतुर्थीनवमीचतुदस्यो रिक्ताः','sīmantonnayana summary','avoiding the pakṣa-chidra (6, 8, 12) and riktā (4, 9, 14) tithis, on the others.','prohibit'),
 r('simantonnayana','vara','तिथिषु चन्द्रबुधणरुशक्राणा वारराञ्यंकेषु','sīmantonnayana summary','on the weekdays of the Moon, Mercury, Jupiter and Venus.'),
 r('simantonnayana','nakshatra','तिष्यहस्तपुनर्वछश्रवणमृगरिरोरेवतीरोहिण्युत्तरात्रयेषु नक्षत्रेषु','sīmantonnayana summary','under Puṣya, Hasta, Punarvasu, Śravaṇa, Mṛgaśiras, Revatī, Rohiṇī and the three Uttarās.'),
 r('namkarana','day_count','नामधेयं दराम्यान्तु द्वादश्यां वापि कारयेत्‌','nāmakaraṇa (citing Manu)','naming on the 10th or 12th day, on a meritorious tithi, muhūrta or nakṣatra.'),
 r('namkarana','nakshatra','मित्राउदित्यमघोत्तराशतभिषकस्वाताधानिष्ठा5च्युतप्राजेशा 5श्विशशाइूपौष्णदिनकृ त्पुष्येष','nāmakaraṇa (Śrīdhara cited from Nirṇayasindhu)','Anurādhā, Punarvasu, Maghā, the Uttarās, Śatabhiṣaj, Svāti, Dhaniṣṭhā, Śravaṇa, Rohiṇī, Aśvinī, Mṛga, Revatī, Hasta, Puṣya.'),
 r('namkarana','tithi','छिद्रा पश्चदशों विहाय नवमीं','nāmakaraṇa (Śrīdhara)','leaving out the chidra tithis, the 15th and the 9th.','prohibit'),
 r('nishkramana','age','चतुर्थे मास्युपनिष्क्रमणम्‌','upaniṣkramaṇa (citing the Baudhāyana gṛhya)','the first outing in the 4th month.'),
 r('annaprashana','age','षष्ठे मास्यन्नप्राशनम्‌','annaprāśana (Baudhāyana gṛhya)','the first feeding in the 6th month.'),
 r('karnavedha','age','सप्तमेऽष्टमे वा मासे कर्णवेधः','karṇavedha (Baudhāyana gṛhya-śeṣa)','ear-piercing in the 7th or 8th month.'),
 r('karnavedha','day_count','वेध्यौ कणां द्वादशे षोडरोह्लि','karṇavedha (Śrīdhara cited from Nirṇayasindhu)','in the 6th, 7th or 8th month, or on the 12th or 16th day.'),
 r('karnavedha','masa','तत्र जन्सध्ते दितीयादिवर्ष जन्ममास्तश्च वर्जयेदित्यन्यत्र विस्तरः','karṇavedha','the birth month is avoided.','prohibit'),
 r('mundan_chudakarana','age','तथा च बालस्य जन्मनो द्रितीयतृतीयपत्चमसत्तमान्यतमवर्षं उत्तरायणे शुङ्ुपक्षे','cūḍākaraṇa summary',chi+'.',context_quote=CH),
 r('mundan_chudakarana','ayana','तथा च बालस्य जन्मनो द्रितीयतृतीयपत्चमसत्तमान्यतमवर्षं उत्तरायणे शुङ्ुपक्षे','cūḍākaraṇa summary','in uttarāyaṇa.',context_quote=CH),
 r('mundan_chudakarana','paksha','तथा च बालस्य जन्मनो द्रितीयतृतीयपत्चमसत्तमान्यतमवर्षं उत्तरायणे शुङ्ुपक्षे','cūḍākaraṇa summary','in the bright fortnight.',context_quote=CH),
 r('mundan_chudakarana','guru_shukra_asta','गुरुशुक़ाऽस्तमलमासजन्ममासजन्मतिथिजन्मनक्षत्राऽऽदिकं वर्जयित्वा','cūḍākaraṇa summary','avoiding Jupiter/Venus combustion.','prohibit',context_quote=CH),
 r('mundan_chudakarana','adhika_masa','गुरुशुक़ाऽस्तमलमासजन्ममासजन्मतिथिजन्मनक्षत्राऽऽदिकं वर्जयित्वा','cūḍākaraṇa summary','avoiding mala-māsa.','prohibit',context_quote=CH),
 r('mundan_chudakarana','masa','गुरुशुक़ाऽस्तमलमासजन्ममासजन्मतिथिजन्मनक्षत्राऽऽदिकं वर्जयित्वा','cūḍākaraṇa summary','avoiding the birth month (and birth tithi and nakṣatra).','prohibit',context_quote=CH),
 r('mundan_chudakarana','nakshatra','न्रात्रायहर्तचित्रास्वातीश्रवणध निष्ठारतभिषग्रेवतीनक्षत्रेषु','cūḍākaraṇa summary','Aśvinī, Rohiṇī, Mṛgaśiras, Punarvasu, Puṣya, the Uttarās, Hasta, Citrā, Svāti, Śravaṇa, Dhaniṣṭhā, Śatabhiṣaj, Revatī.',context_quote=CH),
 r('mundan_chudakarana','lagna','वृषभमिथुनकर्ककन्यातुलामकरमीनलञ्चेषु नवमाष्ठमशुद्धियुतेषु','cūḍākaraṇa summary','in Vṛṣa, Mithuna, Karka, Kanyā, Tulā, Makara, Mīna lagnas with a clean 9th and 8th.',context_quote=CH),
 r('vidyarambha','ayana','तथाचोत्तरायणे कुम्भरहितषु मासेषु शुक्तपक्ष','akṣarārambha summary','in uttarāyaṇa, in months other than (the sun in) Kumbha, in the bright fortnight.'),
 r('vidyarambha','paksha','तथाचोत्तरायणे कुम्भरहितषु मासेषु शुक्तपक्ष','akṣarārambha summary','bright fortnight.'),
 r('vidyarambha','nakshatra','तिथिषु हस्तपुनव सुस्वात्यनुराधाद्वारेवत्यश्विना चित्राश्रवणनक्षत्रेषु','akṣarārambha summary','under Hasta, Punarvasu, Svāti, Anurādhā, Ārdrā, Revatī, Aśvinī, Citrā, Śravaṇa.'),
 r('vidyarambha','vara','वारे दिनेशभगुपुञरब्रृहस्पतीनां विद्वानलों भवति योऽपि विमूढबुद्धिः','akṣarārambha (Mārkaṇḍeya cited from the Saṃskāra-ratnamālā)','begun on the days of the Sun, Venus and Jupiter even a dull child becomes learned; on Tuesday and Saturday, ruin.'),
 r('upanayana','age','गर्भाष्मेषु बाह्माणमुपनयीत गर्मैकादशेषु राजन्यं','upanayana-vidhi (citing the Baudhāyana gṛhya)','a brāhmaṇa in the 8th year from conception, a kṣatriya in the 11th (a vaiśya in the 12th).'),
 r('upanayana','ayana','विप्रस्य क्षत्रियस्याऽपि मोञ्जी स्याुत्तरायणे','upanayana, ayana-māsa-nirṇaya (citing Vṛddha-Vasiṣṭha)','for brāhmaṇa and kṣatriya the girdle in uttarāyaṇa; for vaiśyas in dakṣiṇāyana.'),
 r('upanayana','masa','न ज्येष्ठमासे प्रथमस्य सूनोस्तथा सुताया अपि मङ्गलानि','upanayana, ayana-māsa-nirṇaya','no auspicious rites in Jyeṣṭha for the first-born son or daughter.','prohibit'),
 r('vivah','masa','न ज्येष्ठमासे प्रथमस्य सूनोस्तथा सुताया अपि मङ्गलानि','upanayana, ayana-māsa-nirṇaya','no auspicious rites (incl. marriage) in Jyeṣṭha for the first-born.','prohibit',tag=C),
 r('keshanta','age','षोडरो वर्षे ( उदगयने विद्यारम्भानुकूले शुभे मुरडत )','godāna-vrata','godāna in the 16th year, in uttarāyaṇa, at a good muhūrta suited to vidyārambha.'),
 r('keshanta','ayana','षोडरो वर्षे ( उदगयने विद्यारम्भानुकूले शुभे मुरडत )','godāna-vrata','in uttarāyaṇa.'),
 r('samavartana','ayana','एतेनोदगयने विवाहात पूर्व पर्वप्रतिपदष्टमीरिक्तातिरिक्तासु॒ तिथिषु','samāvartana summary','samāvartana in uttarāyaṇa before the marriage, on tithis other than parvan, pratipad, the 8th and riktā.'),
 r('samavartana','tithi','एतेनोदगयने विवाहात पूर्व पर्वप्रतिपदष्टमीरिक्तातिरिक्तासु॒ तिथिषु','samāvartana summary','on tithis other than parvan, pratipad, the 8th and riktā.'),
 r('samavartana','vara','भानुसामशुरुशुक्रवारेषु','samāvartana summary','on Sunday, Monday, Thursday and Friday.'),
 r('samavartana','nakshatra','रोहिणीम्रुगशिरःपुनवंसुतिष्यो-','samāvartana summary','Rohiṇī, Mṛgaśiras, Punarvasu, Puṣya, the Uttarās, Hasta, Anurādhā, Śravaṇa, Revatī.'),
 r('samavartana','lagna','मेषासिहवृश्विकवजितेषु लभेषु समावर्तनं','samāvartana summary','in lagnas other than Meṣa, Siṃha, Vṛścika.'),
 r('vivah','age','य॒म्मेऽब्दे जन्मतः स्त्रीणां घीतिदं पाणिपीडनम्‌','strī-puṃ-vivāha-kāla (Nārada cited from the Saṃskāra-ratnamālā)','marriage in an even year from birth is good for girls, in an odd year for men.'),
 r('vivah','masa','सर्वे मासा विवाहस्य','vivāha māsādi-nirṇaya (citing the Baudhāyana gṛhya 1.1)','all months are fit for marriage; some exclude Śuci, Tapas and Tapasya.'),
 r('vivah','nakshatra','मुगशीषमुत्तरे फल्गुनी रुवातीति चिवाह्स्य नक्षत्राणि','vivāha māsādi-nirṇaya (Baudhāyana gṛhya)','Rohiṇī, Mṛgaśīrṣa, Uttaraphalgunī and Svāti are the marriage nakṣatras.'),
 r('griha_pravesh_new','masa','साघफाल्गुनवैशाखज्येष्ठमासेषु शोभनः','gṛhapraveśa-kāla (citing Nārada)','entry is middling in Saumya (Mārgaśīrṣa) and Kārttika, good in Māgha, Phālguna, Vaiśākha, Jyeṣṭha.'),
 r('griha_pravesh_new','nakshatra','पुष्ये धनिष्ठासृगवारुणेषु स्वायम्भुवे च त्रिषु चोत्तरेषु','gṛhapraveśa-kāla (citing Ratnakośa)','house entry under Puṣya, Dhaniṣṭhā, Mṛga, Śatabhiṣaj, Rohiṇī and the three Uttarās, with the moon not waning, on a non-riktā tithi.'),
 r('griha_pravesh_new','tithi','तिथावरिक्त च ग्रहप्रवेशः','gṛhapraveśa-kāla (Ratnakośa)','on a tithi other than riktā.'),
 r('griha_pravesh_new','chaturmas',GP,'gṛhapraveśa-kāla',gpi+'.','prohibit',context_quote=GPc),
 r('yajna_havan','chaturmas',GP,'gṛhapraveśa-kāla',gpi+'.','prohibit',context_quote=GPc),
 r('idol_pratishtha','chaturmas',GP,'gṛhapraveśa-kāla',gpi+'.','prohibit',context_quote=GPc),
 r('royal_coronation','chaturmas',GP,'gṛhapraveśa-kāla',gpi+' (installation of kings).','prohibit',tag=C,context_quote=GPc),
 r('well_digging','ayana','उदगयन आपूर्यमाणपक्ष पुण्ये नक्षत्रे शुभवासरे वापीक्कपतडागाद्यत्सर्ग कुर्यात्‌','taḍāgādy-utsarga-prayoga','dedicate step-wells, wells, tanks etc. in uttarāyaṇa, bright fortnight, under a meritorious nakṣatra, on a good weekday (dedication, not digging).',tag=C),
 r('well_digging','paksha','उदगयन आपूर्यमाणपक्ष पुण्ये नक्षत्रे शुभवासरे वापीक्कपतडागाद्यत्सर्ग कुर्यात्‌','taḍāgādy-utsarga-prayoga','bright fortnight (dedication, not digging).',tag=C),
 r('upakarma','masa','यद्याषाढ्यामुपाकर्म तैष्यां स्वाध्यायमुत्स्रजेत्‌','utsarjana-kāla (Gṛhya-saṅgraha)','if the upākarma is on the Āṣāḍha full moon, the release is on the Pauṣa full moon; on the Śrāvaṇa (or Bhādrapada) full moon per others.',tag=C)]
NOTE={'*':'No time stated for this activity in the kāla sections and prayoga openings of the volume, located by "अथ…" headings and read in OCR (W).'}
if __name__=='__main__':
    acts={x['activity'] for x in R}
    nf=xg.nf_entries(G,[LC],'B115_ext_bks','Baudhāyanīya Brahmakarmasamuccaya, Gokarṇa: Śrī Medhā Dakṣiṇāmūrti Saṃskṛta Vidyāpīṭha; archive.org OCR (Gurukul Kangri collection, full volume, 42,624 lines)',done=acts,notes=NOTE,ss='extended_list',readmsg={a:'the kāla sections (garbhādhāna, puṃsavana, sīmanta, nāmakaraṇa, niṣkramaṇa, annaprāśana, karṇavedha, caula, akṣarārambha, upanayana, godāna, samāvartana, vivāha, upākarma/utsarjana, gṛhapraveśa, taḍāgotsarga) were read in OCR; the rest of the volume was keyword-scanned only (W)' for a in xg.nfb.open_acts(G,'x')})
    print(len(R),len(nf))
    if 'dry' in sys.argv:sys.exit()
    add8.add('B115_ext_bks',dict(source_work=G,source_class='grhya_prayoga',text_type='prayoga_manual',edition='Baudhāyanīya Brahmakarmasamuccaya, Gokarṇa ed.; archive.org OCR (quotes VQ against the OCR, W)',url='https://archive.org/details/goyj_atha-bodhayaniya-brahmakarmasamucchaya-gokarnam-shri-medha-dakshina-murti-samskruta-vidyapeeth',witness='archive.org OCR',source_set='extended_list',core_29_text=None),R,nf=nf)
