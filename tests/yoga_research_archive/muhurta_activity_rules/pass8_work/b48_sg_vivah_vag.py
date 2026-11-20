import add8
from sg import r,m,D,C,G,E
V='Vivāha-kāla (1.4)';SA='Śaunaka';SAQ='गुर्वादित्यव्यतीपाते वक्रातिचारगे गुरौ । नष्टे शशिनि शुक्रे वा बाले वृद्धेऽथवा गुरौ ॥ पौषे चैत्रेऽथ वर्षासु शरद्यधिकमासके । केतूद्गमे निरंशेऽर्के सिंहस्थेऽमरमन्त्रिणि ॥ विवाहव्रतयात्रादि पुनर्हर्म्यगृहादिकम् । क्षौरं विद्योपविद्यां च यत्नतः परिवर्जयेत् ॥'
def sau(a,f,what,tag=D):return r(a,f,SAQ,278,None,SA,tag,V,'SG n278 (Śaunaka): %s is to be avoided in guru-āditya, vyatīpāta, Jupiter retrograde/aticāra, Moon or Venus "lost" (combust), Venus or Jupiter infant/old, Pauṣa, Caitra, the rains, śarad(?), an adhika month, a comet, the Sun without aṃśa (W) and Jupiter in Leo.'%what,'avoid')
SP='गृहप्रवेशत्रिदशप्रतिष्ठाविवाहचौलव्रतबन्धपूर्वम् । सौम्यायने कर्म शुभं विधेयं यद्गर्हितं तत्खलु दक्षिणेऽपि'
def sri(a,tag=D):return r(a,'ayana',SP,296,'227','Śrīpati',tag,V,'SG p.227 (Śrīpati): house entry, idol consecration, marriage, caula, upanayana and similar acts are done in uttarāyaṇa; what is censured is so in dakṣiṇāyana as well.','require')
VA='उद्वाहयज्ञोपनयप्रतिष्ठातिथिव्रतक्षौरमहोत्सवाद्यम् । पर्वक्रिया वास्तुगृहप्रवेशः सर्वं हि चान्द्रेण विगृह्यमेतत्'
def vas(a,tag=D):return r(a,'masa',VA,297,'228','Vasiṣṭha',tag,V,'SG p.228 (Vasiṣṭha): marriage, sacrifice, upanayana, consecration, tithi-vratas, tonsure, festivals, parvan rites and vāstu/house entry are all reckoned by the lunar month. CONFLICT: Ṛṣyaśṛṅga (same page) prefers the solar month for marriage, vrata and yajña; regional rule (Jyotirnibandha) follows.','require')
RA='जन्मराशि न च जन्मभे तिथौ नैव जन्मदिवसेऽपि कारयेत् । आद्यगर्भदुहितुः सुतस्य वा ज्येष्ठमासि न च जातु मङ्गलम्'
recs=[
 sau('vivah','general_prohibition','marriage'),sau('upanayana','general_prohibition','vrata (upanayana)'),sau('travel','general_prohibition','travel'),
 sau('griha_pravesh_new','general_prohibition','"punar harmyagṛhādikam" (house matters; entry type not stated)',tag=E),
 sau('mundan_chudakarana','general_prohibition','kṣaura'),sau('vidyarambha','general_prohibition','vidyā/upavidyā (learning)'),
 r('travel','other_doshas','सप्तरात्रं न कुर्वीत यात्रोद्वाहादि मङ्गलम्',284,None,'(uktaṃ ca)',D,V,'SG n284: after the three kinds of portents (utpāta) or the sight of Rāhu, no travel, marriage or other auspicious act for seven nights.','avoid'),
 r('vivah','other_doshas','सप्तरात्रं न कुर्वीत यात्रोद्वाहादि मङ्गलम्',284,None,'(uktaṃ ca)',D,V,'SG n284: no marriage for seven nights after portents.','avoid'),
 r('sagai_vagdana','masa','कुर्याद्वैवाहिके मासि वाग्दानं द्विजसत्तम',284,None,'Dharmapravṛtti',D,'Vāgdāna','SG n284 (Dharmapravṛtti): betrothal in a month valid for marriage.','require'),
 r('sagai_vagdana','paksha','वाग्दानं फलदानं च मासे वैवाहिके तथा । मधोः पौषस्य चोर्जस्य कर्तव्यं बहुले दले',284,None,'Cūḍāratna',D,'Vāgdāna','SG n284 (Cūḍāratna): betrothal and phaladāna in a marriage month, and in Caitra, Pauṣa and Kārttika in the dark fortnight. W: "bahule dale" read as the dark half.','permit'),
 r('sagai_vagdana','nakshatra','पुण्याहे च विवाहर्क्षे चित्रावस्वश्विविष्णुभे । लब्ध्वा चन्द्रबलं कुर्यान्निश्चयं सत्यया गिरा',285,'218','Jyotirnibandha',D,'Vāgdāna','SG p.218 (Jyotirnibandha): betrothal on an auspicious day in a marriage nakṣatra or in Citrā, Dhaniṣṭhā, Aśvinī or Śravaṇa, with Moon strength.','require'),
 r('sagai_vagdana','chandra_bala','पुण्याहे च विवाहर्क्षे चित्रावस्वश्विविष्णुभे । लब्ध्वा चन्द्रबलं कुर्यान्निश्चयं सत्यया गिरा',285,'218','Jyotirnibandha',D,'Vāgdāna','SG p.218: Moon strength is needed for betrothal.','require'),
 sri('vivah'),sri('upanayana'),sri('mundan_chudakarana'),sri('idol_pratishtha'),sri('griha_pravesh_new',tag=E),
 r('vivah','season','शरद्वसन्तश्च शुभोऽग्रजानां ग्रीष्मश्च राजन्यविशोः प्रशस्तः । शूद्रस्य वर्षाः शिशिरोऽखिलस्य लोकस्य पाणिग्रहणे प्रदिष्टः',296,'227','Śrīdhara',D,V,'SG p.227 (Śrīdhara): for marriage, autumn and spring suit brāhmaṇas, summer kṣatriyas and vaiśyas, the rains śūdras, and śiśira everyone. Varṇa input needed.','prefer'),
 r('vivah','masa','माघफाल्गुनवैशाखज्येष्ठमासाः शुभावहाः । मध्यमः कार्त्तिको मार्गशीर्षको निन्दिताः परे',296,'227','Nārada',D,V,'SG p.227 (Nārada): Māgha, Phālguna, Vaiśākha and Jyeṣṭha good; Kārttika and Mārgaśīrṣa middling; the others censured.','prefer'),
 r('vivah','other_doshas','न कदाचिद्दशर्क्षेषु भानोरार्द्राप्रवेशनात् । विवाहो देवतानां च प्रतिष्ठा चोपनायनम्',296,'227','Nārada',D,V,'SG p.227 (Nārada): never marriage, idol consecration or upanayana in the ten nakṣatras from the Sun\'s entry into Ārdrā (Vasiṣṭha: until the end of Svāti).','avoid'),
 r('upanayana','other_doshas','न कदाचिद्दशर्क्षेषु भानोरार्द्राप्रवेशनात् । विवाहो देवतानां च प्रतिष्ठा चोपनायनम्',296,'227','Nārada',D,V,'SG p.227: no upanayana while the Sun is in the ten nakṣatras from Ārdrā.','avoid'),
 r('mundan_chudakarana','other_doshas','विवाहचौलव्रतबन्धदीक्षासुरप्रतिष्ठादि न कार्यमेतत्',296,'227','Vasiṣṭha',D,V,'SG p.227 (Vasiṣṭha): while the Sun is in the ten stars from Ārdrā to Svāti, no marriage, caula, upanayana, dīkṣā or idol consecration.','avoid'),
 vas('vivah'),vas('upanayana'),vas('griha_pravesh_new',tag=E),
 r('vivah','masa','मार्गशीर्षे तथा ज्येष्ठे क्षौरं परिणयव्रतम् । आद्यपुत्रदुहित्रोश्च यत्नेन परिवर्जयेत्',298,'229','Bhāradvāja',D,V,'SG p.229 (Bhāradvāja): for the first-born son or daughter, avoid tonsure, marriage and upanayana in Mārgaśīrṣa and Jyeṣṭha. Birth-order input needed.','avoid'),
 r('mundan_chudakarana','masa','मार्गशीर्षे तथा ज्येष्ठे क्षौरं परिणयव्रतम् । आद्यपुत्रदुहित्रोश्च यत्नेन परिवर्जयेत्',298,'229','Bhāradvāja',D,V,'SG p.229: no tonsure of the first-born in Mārgaśīrṣa or Jyeṣṭha.','avoid'),
 r('upanayana','masa','मार्गशीर्षे तथा ज्येष्ठे क्षौरं परिणयव्रतम् । आद्यपुत्रदुहित्रोश्च यत्नेन परिवर्जयेत्',298,'229','Bhāradvāja',D,V,'SG p.229: no upanayana (vrata) of the first-born in Mārgaśīrṣa or Jyeṣṭha. W: "vrata" read as upanayana.','avoid'),
 r('vivah','other_doshas',RA,299,'230','Ratnamālā',D,V,'SG p.230 (Ratnamālā): no marriage in the birth rāśi, birth star, birth tithi or birthday; for a first-born daughter or son nothing auspicious in Jyeṣṭha.','avoid'),
 r('vivah','tithi','एकादशी द्वितीया च पञ्चमी सप्तमी तथा । त्रयोदशी तृतीया च विवाहे तु शुभावहाः',300,'231','Vasiṣṭha',D,V,'SG p.231 (Vasiṣṭha): tithis 11, 2, 5, 7, 13 and 3 are good for marriage.','prefer'),
 r('vivah','tithi','अमायां चैव रिक्तायां करणे विष्टिसंज्ञके ॥ यः करोति विवाहं स शीघ्रं याति यमालयम्',300,'231','Garga',D,V,'SG p.231 (Garga): marriage on amāvāsyā, a riktā tithi or in viṣṭi karaṇa leads to death.','avoid'),
 r('vivah','vara','बुधजीवेन्दुशुक्राणां दिनैरेतैर्विवाहिता । कन्या सुखमवाप्नोति पुत्रारोग्यधनान्विता',300,'231','Vyāsa',D,V,'SG p.231 (Vyāsa): Wednesday, Thursday, Monday and Friday are good for marriage.','prefer'),
 r('vivah','vara','अर्कार्किभौमवाराणां दिनेषु कलहप्रिया',300,'231','Vṛddhagarga',D,V,'SG p.231 (Vṛddhagarga): Sunday, Saturday or Tuesday makes the bride quarrelsome; Monday brings a co-wife. CONFLICT with Vyāsa (Monday good).','avoid'),
 r('vivah','nakshatra','तिस्रोत्तरा मूलमघान्त्यमैत्रप्राजेशचन्द्रार्कसमीरभेषु । तदा प्रशस्तः खलु कन्यकानां पाणिग्रहोऽन्येषु विवर्जितस्तु',300,'231','Vasiṣṭha',D,V,'SG p.231 (Vasiṣṭha): the three Uttarās, Mūla, Maghā, Revatī, Anurādhā, Rohiṇī, Mṛgaśiras, Hasta and Svāti; all others are excluded.','require'),
]
add8.add('B48_ganapati_vivah_vagdana',m,recs)
