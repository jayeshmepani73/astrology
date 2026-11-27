import re,nfb
"""B87: Muhurta Martanda, vivaha/griha/samisra/anadhyaya sections + Devanagari-regex OCR sweep closing MM: records from the IA djvu OCR (OCR-level, not image-checked: all W)."""
import add8
B='B87_mm_rest';W='Muhurta Martanda (Narayana)';LC='sources/pass8/mm/mm_djvu.txt'
META=dict(source_work=W,source_class='muhurta_text',text_type='muhurta treatise with Sanskrit commentary (Martandavallabha)',edition='Muhurta Martanda with Martandavallabha, Gangavishnu Shrikrishnadass (Bombay); archive.org crzy-muhurta-martanda-with-martanda-vallabha-commentary, djvu OCR text',url='https://archive.org/details/crzy-muhurta-martanda-with-martanda-vallabha-commentary',witness='djvu OCR (poor); quotes are verbatim OCR strings',source_set='extended_list')
def L(q):
    for i,l in enumerate(open(LC).read().split('\n')):
        if q[:12] in l:return i+1
def r(a,f,q,cv,pol,interp,tag='direct_activity',basis=None,**k):
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=LC,source_activity_pair_support=tag,basis=basis or 'activity named in the root verse or commentary',citation='Muhurta Martanda %s (djvu OCR line %s)'%(cv,L(q)),cv=cv,polarity=pol,interp=interp+' OCR-level reading, not checked against the page image (W).',commentary_layer='Martandavallabha (Narayana)');d.update(k);return d
C='contextual_activity'
R=[
 r('pumsavana','nakshatra','पुंभेऽकज्यारवारेविमिथुनविषमांगांशयोःपुंस','saṃskāra-prakaraṇa v.2','prescribe','MM v.2 (puṃsavana and sīmanta): in a male star, on a Sunday, Thursday or Tuesday, with an odd (non-Gemini) navāṃśa and a male lagna.'),
 r('pumsavana','event_relative_day','मासेद्वित्रिप्रसंख्येप्रथमकंमपरंतुरयषष्ट','saṃskāra-prakaraṇa v.2','prescribe','MM v.2: the first (puṃsavana) in the 2nd or 3rd month; the other (sīmanta) in the 4th, 6th or 8th.'),
 r('bride_entry','event_relative_day','षोडच्तादिनसमध्ये सममुनी','vivāha-prakaraṇa v.40ff comm.','prescribe','MM (vadhū-praveśa): the bride enters within 16 days from the wedding, on even days or the 7th, 5th or 9th; after the 16th day, in odd months or years.',context_quote='अथकूसप्राप्तवधुप्रवे्षामाहालग्नादाते'),
 r('yajna_havan','event_relative_day','आवसथ्याधानंदारकालेदायाद्यकाल','agnyādhāna comm.','prescribe','MM (agnyādhāna) comm., quoting a gṛhya text: setting up the domestic fire (āvasathya) at marriage or at the division of inheritance.',tag=C,basis='agnyādhāna (setting up the sacred fire)',context_quote='अथाग्न्याधानंृत्तेनेक'),
 r('vastu_shanti','other_doshas','इष्टा पूर्तेचचौलादिसस्कारान्वास','vivāha-prakaraṇa, siṃhastha-guru comm.','prohibit','MM comm., quoting Māṇḍavya: iṣṭa-pūrta works, saṃskāras such as cūḍā, vāstu-karma and other auspicious acts are not done while Jupiter is in Leo.',tag=C,basis='vāstu-karma (in a list)',context_quote='अकमोणिनङुयोरिछिंहगेयुरौ'),
 r('bhoomi_pujan_shilanyas','panchaka','क्षेत्रसूच्नशिलान्यासंप्राकारादिससाच','gṛha-prakaraṇa comm.','prohibit','MM gṛha comm., quoting Māṇḍavya: in the pañcaka stars (Moon in Aquarius or Pisces) do not raise pillars or begin the field-string, foundation stone (śilānyāsa), walls and the like.',context_quote='पिकुंभसीनगविधौसतिपस्तंभाच्छितिनाचरेत'),
 r('bhoomi_pujan_shilanyas','masa','शदारंभो दितमास्सुनारदमतान्माघ','gṛha-prakaraṇa','prescribe','MM gṛha: the house is begun in the months stated after Nārada, from Māgha (the list is OCR-damaged, W).',basis='gṛhārambha'),
 r('royal_coronation','vara','राहितादिने भूपस्थितिः','samiśra-prakaraṇa v.1 comm.','prohibit','MM samiśra v.1 (rājābhiṣeka): the king\'s installation on a day without Tuesday and Saturday, with strong planets in the birth chart.',context_quote='अथसमिश्रप्रकरणंविवक्षरादौराजाभिषकंबृत्ता'),
 r('idol_pratishtha','masa','युगे साघफाल्गुनयोः तथाराधयुगलेराघोवैशाखःत','samiśra-prakaraṇa v.1 comm.','prescribe','MM samiśra v.1 (devasthāpana): in Māgha and Phālguna, and in Vaiśākha and Jyeṣṭha.',context_quote='अथदेवस्थापनसुत्तराडेंनाह'),
 r('idol_pratishtha','time_of_day','आमरहितेदिनइत्यर्थः। पूर्वाहके','samiśra-prakaraṇa v.1 comm.','prescribe','MM comm.: in the forenoon, on a day free of Tuesday (OCR).'),
 r('new_job','nakshatra','सेवेति । धुवादिभिनक्षत','samiśra-prakaraṇa v.4 comm.','prescribe','MM samiśra v.4 (sevā, entering service): in the fixed and other listed stars, with the Sun in the 10th or 11th.',basis='sevā (service)'),
 r('ploughing','nakshatra','मूलांत्याकेत्यादीनि एकाद शसंख्याकानि चराण','samiśra-prakaraṇa v.5 comm.','prescribe','MM samiśra v.5 (kṛṣikarma): in the marriage stars, the movable stars and others listed.',context_quote='अथवृत्तद्वयेनकषिकर्साह'),
 r('ploughing','vara','विगताआकिञ्ञारा','samiśra-prakaraṇa v.5 comm.','prohibit','MM comm.: on a day other than Saturday, Wednesday or Tuesday; lagna Pisces, Taurus, Virgo or Gemini.'),
 r('sowing','nakshatra','विवारुणहरीन्द्रैबीजवाप! शभः','samiśra-prakaraṇa v.6','prescribe','MM v.6: sowing is good in the agriculture stars except Śatabhiṣaj, Śravaṇa and Jyeṣṭhā.'),
 r('sowing','other_doshas','सूययुक्तनक्षत्रादितृतायम्‌','samiśra-prakaraṇa v.6 comm.','prescribe','MM v.6 comm. (phaṇi-cakra): counting from the Sun\'s star, the 3rd and the next eight are good; others are given.'),
 r('harvest','nakshatra','तेषांधान्यानांछेद्नंतच्छेद्नस्‌ वापभैः','samiśra-prakaraṇa v.6 comm.','prescribe','MM v.6: reap the grain in the sowing stars.'),
 r('new_grain_eating','ritu','द्न्नगाशनवद्वसन्तशरदोः प्रोक्तंनवान्नंबु','samiśra-prakaraṇa v.7','prescribe','MM v.7: the new-grain meal in spring and autumn, with the stars used for annaprāśana.'),
 r('cattle_trade','vara','चआूनांक्रयविक्रयादिकमशुभदेभोक्तमित्यथेः','samiśra-prakaraṇa v.8 comm.','prescribe','MM comm. (nānā-paśu-karma): buying and selling of animals on Sunday, Monday, Tuesday or Wednesday in Rohiṇī, the Uttarās and others; avoid the new moon, riktā and aṣṭamī (OCR, W).',context_quote='अकचतुएवारेण रविचंद्रभोमवुधवारेजु'),
 r('vehicle_purchase','nakshatra','अथाइवकसरवृत्तकेनाह','samiśra-prakaraṇa v.10 comm.','prescribe','MM (aśva-karma): horse business in Punarvasu, the fixed stars, Aśvinī, Svāti and Hasta (list OCR-damaged). Horse as a vehicle (Interp., as for NS 6.37).',tag=C,basis='aśva-karma (horse business)'),
 r('new_clothes','nakshatra','बसुनिष्ठाअदितिः पुनव इनपंचकंहस्तपंचकं','samiśra-prakaraṇa v.3 comm.','prescribe','MM (vastra-paridhāna): new clothes in Dhaniṣṭhā, Punarvasu, the five from Hasta, Aśvinī, Revatī and the fixed stars.',context_quote='अथवस्जपरिघानंतस्यक्षाळनसंदुरादि'),
 r('jewellery_wearing','nakshatra','भादिभिवस्वादेतोत्यचाक्तः','samiśra-prakaraṇa v.3 comm.','prescribe','MM (bhūṣaṇa-dhāraṇa): new ornaments in the stars given for clothes, with a fixed lagna.',context_quote='अथनजरशणा भूषणघारणं व्त्तंचरणेनाह'),
 r('jewellery_wearing','apavada','विप्राज्ञात्राझणाज्ञा उत्सवाविवाहादिक','samiśra-prakaraṇa v.3 comm.','exempt','MM comm.: at a brāhmaṇa\'s word, or at a festival or wedding, clothes and ornaments may be put on regardless of the star (Vyāsa: also when given by the king).'),
 r('business_shop_opening','tithi','रिक्तापचयरूञ्नपण्यानांपूगफलख','samiśra-prakaraṇa v.3 comm.','prescribe','MM comm. (paṇya-vikraya): sell goods (areca, dates, etc.) on a riktā tithi with an upacaya lagna; buy in Revatī, Aśvinī, the Uttarās and others.',tag=C,basis='selling and buying goods'),
 r('medicine_preparation','vara','अन्येरविचंद्रबुधयरुशुक्रास्तेषांदिनं','samiśra-prakaraṇa v.11 comm.','prescribe','MM (auṣadha-niṣpādana): prepare medicine on a day other than Saturday or Tuesday, in the bright fortnight, under a good yoga.',context_quote='अथोषधनिष्पादनमाह'),
 r('starting_medicine','nakshatra','चसिहानंतरोक्तेभादौ दद्यात्‌','samiśra-prakaraṇa v.11 comm.','prescribe','MM (auṣadha-dāna): give medicine in the stars stated just after, on a day free of Wednesday and Sunday (OCR, W).'),
 r('surgery_medical','vara','त्रणक्रियाकुजेसूर्यकं','samiśra-prakaraṇa v.12 comm.','prescribe','MM v.12 comm. (rakta-srāva, vraṇa): blood-letting and wound treatment on Tuesday or Sunday, with the Sun and Mars in kendras, in movable, light and fixed stars.',context_quote='अथरक्त्रावत्रणयोविश'),
 r('bath_after_illness','nakshatra','आदित्याह्यनिल्युवांत्यपितभेशक्रेदुवा','samiśra-prakaraṇa v.13','prohibit','MM v.13: the bath on recovery is not taken in Punarvasu, Āśleṣā, Svāti, the fixed stars, Revatī, Maghā or Jyeṣṭhā, nor on Friday or Monday (consistent with NS 6.45 and NP 1.56; differs from AP 121.14-15, see P8-C01).',context_quote='त्यक्तस्नानमानि्टमिष्ठमशुमेमादोखलास'),
 r('legal_matters','lagna','स्थिरलग्रदिव्यंनेचकुयात्‌','samiśra-prakaraṇa divya comm.','prohibit','MM (divya, the judicial ordeal): no ordeal in a fixed lagna; Jupiter and Venus must not be set.',tag=C,basis='divya (judicial ordeal)',context_quote='अथव्वृत्ताडेनद्व्यंसाह'),
 r('well_digging','nakshatra','5शिनी इज्य!पुष्पः एभिस्तडागाद्योजलाइाया','samiśra-prakaraṇa v.16 comm.','prescribe','MM v.16 (vāpī, kūpa, taḍāga): in the marriage stars, the Śravaṇa triad, Aśvinī and Puṣya, on a benefic\'s day.',context_quote='अथवापीक्पादीन्‌ बृत्ताडनाह'),
 r('tree_planting','nakshatra','एभिनेक्षच्ैः तरून्‌','samiśra-prakaraṇa v.15 comm.','prescribe','MM v.15 (vṛkṣāropaṇa): plant trees in the fixed and soft stars, Aśvinī, Śatabhiṣaj and others, with a watery lagna and benefics in the 4th and 10th.',context_quote='अथः वृक्षारोपणपाह'),
 r('diksha','tithi','तथास्वदेवतिथि भेस्वेश्देवातिथि','samiśra-prakaraṇa, mantra-sādhana comm.','prescribe','MM (Nṛsiṃha and other mantra-vidyā sādhana): on the tithi and star of one\'s own deity, in the stars for Veda study. Mantra-sādhana is treated as dīkṣā here (Interp., W).',tag=C,basis='mantra-vidyā-sādhana'),
 r('upakarma','tithi','श्रावण्यांपौणतास्यासध्ययनसुपाकृत्ण','anadhyāya-prakaraṇa comm.','prescribe','MM anadhyāya comm., quoting Āpastamba: upākaraṇa of study on the Śrāvaṇa full moon.'),
 r('upakarma','nakshatra','अध्यायानासुपाकमेश्रावण्यांश्रवणेनचा','anadhyāya-prakaraṇa comm.','prescribe','MM comm. (quoted): upākarma on the Śrāvaṇī (full moon) or in Śravaṇa.'),
]
DX={'boat_building':'नौका|नौकर्म|नावः|नौघट','chhathi_shashthi_puja':'षष्ठीपूज|षष्ठीदेव|षष्ठ्यां पूज','coin_minting':'मुद्रा|टंक','contracts':'संधि|सन्धि|मैत्री|प्रतिज्ञा','dviragamana':'द्विरागम|द्विरा|पुनरागम','gold_jewellery_purchase':'सुवर्णक्रय|स्वर्णक्रय|हेमक्रय|क्रय','grain_storage':'धान्य.{0,6}(संग्रह|स्थाप|निक्षे|कोष्ठ)|कोष्ठ','jewellery_manufacture':'भूषणघट|आभूषणघट|घटन|स्वर्णकार|सुवर्णकार','property_purchase':'भूमिक्रय|गृहक्रय|क्षेत्रक्रय|भूक्रय|क्रय'}
NOTES={'boat_building':'no hit.','chhathi_shashthi_puja':'no hit.','coin_minting':'no hit.',
 'contracts':'the hits are tithi, star and season junctions (sandhi), a verse heading (pratijñā) and planet-sign joins; no contracts.',
 'dviragamana':'no hit; bride entry after marriage is recorded under bride_entry.',
 'gold_jewellery_purchase':'the kraya hits are animal trade, goods and an apavāda heading; no gold purchase.',
 'grain_storage':'one hit, a house-result verse (koṣṭha = granary as a house part); no time for storing grain.',
 'jewellery_manufacture':'the ghaṭana hits are lagna and other uses; no time for making jewellery.',
 'property_purchase':'the kraya hits are animal trade and goods (recorded elsewhere); nothing on buying land or a house.'}
acts=[a for a in nfb.open_acts(W,B) if a not in {x['activity'] for x in R}]
T=[l for l in open(LC).read().split('\n')];NF=[]
for a in acts:
    rx=DX[a];h=[l for l in T if re.search(rx,l)]
    NF.append(dict(activity=a,work=W,source_set='extended_list',edition=META['edition'],local_copy=LC,searched='Muhurta Martanda djvu OCR, full text (%d lines), Devanagari regex /%s/ (pass8_work/b87_mm_rest.py; stems as in pass8_work/dkw.py); %d hits, all read'%(len(T),rx,len(h)),result='no timing rule for this activity in Muhurta Martanda (OCR)',note=NOTES[a]+' The search is OCR-based, so a miss is W.'))
add8.add(B,META,R,nf=NF)
