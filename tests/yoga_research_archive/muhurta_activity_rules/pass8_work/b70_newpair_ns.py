"""B70: new-pair sweep, Narada Samhita (Khemraj 1906 page images) for the 32 activities still open for NS."""
import add8
NS='sources/pass8/ns/transcriptions_pass8_ns.txt'
META=dict(source_work='Narada Samhita (Jyotisha)',source_class='muhurta_text',text_type='printed edition page images',edition='Khemraj Press 1906 with Bhashatika (archive.org NaradSamhitaJyotish1906KhemrajPress)',url='https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress',witness='page image',source_set='extended_list')
def r(a,f,q,cv,pdf,pol,interp,tag='direct_activity',basis=None,**k):
    d=dict(activity=a,factor=f,quote=q,quote_kind='TRANSCRIBED',local_copy=NS,source_activity_pair_support=tag,basis=basis or 'activity named in the verse or its Hindi gloss',citation='Narada Samhita '+cv+' (Khemraj 1906, PDF p.'+pdf+')',cv=cv,polarity=pol,interp=interp);d.update(k);return d
C='contextual_activity'
R=[
 r('bath_after_illness','nakshatra','स्थिरेष्वदितिसर्पान्त्यपितृमारुतभेषु च','6.45','87','avoid','NS 6.45: one freed from illness does not bathe in the fixed (sthira) stars, Punarvasu, Āśleṣā, Revatī, Maghā or Svātī (Hindi gloss).',context_quote='न कुर्याद्रोगमुक्तश्च स्नानं वारेंदुशुक्रयोः',pass8_note='Confirms the corrupt NP 1.56.189 reading.'),
 r('bath_after_illness','vara','न कुर्याद्रोगमुक्तश्च स्नानं वारेंदुशुक्रयोः','6.45','87','avoid','NS 6.45: nor on Monday or Friday.'),
 r('karnavedha','nakshatra','चित्रा पुनर्वसु अश्विनी, श्रवण, रेवती हस्त, अनुराधा, धनिष्ठा, मृगशिर इन नक्षत्रोंमें बालकोंके कान बिंधवाने चाहिये','6.35 (Hindi gloss)','85','prescribe','NS 6.35: children\'s ears are pierced in Citrā, Punarvasu, Aśvinī, Śravaṇa, Revatī, Hasta, Anurādhā, Dhaniṣṭhā and Mṛgaśiras. The quote is the Bhāṣāṭīkā gloss; the root verse (PDF 84) is hidden in the scan (OCR only; W for the root wording).',commentary_layer='Khemraj Bhashatika (Hindi gloss)'),
 r('vehicle_purchase','nakshatra','सुदिने चरभे क्षिप्रे मृदुभे स्थिरभेषु च','6.37','85','prescribe','NS 6.37 (aśva-muhūrta): all horse business on a good day in cara, kṣipra, mṛdu and sthira stars. The gloss names selling and buying horses. Horse = vehicle is Interp.',tag=C,basis='horse trade (gloss: "घोडोंका कार्य ( बेचना खरीदना आदि )")',context_quote='घोडोंका कार्य ( बेचना खरीदना आदि ) करना रविवार विषे शुभ कहा है'),
 r('vehicle_purchase','vara','वाजिकर्माखिलं कर्म सूर्यवारे विशेषतः','6.37','85','prescribe','NS 6.37: horse business especially on Sunday (Interp.: horse as vehicle).',tag=C,basis='horse trade'),
 r('sagai_vagdana','tara_bala','पंचांगशुद्धिदिवसे चंद्रताराबलान्विते','28.1','154','prescribe','NS 28.1: kanyā-varaṇa (choosing/betrothing the bride; gloss "संबंध") on a day of pañcāṅga purity with Moon and tārā strength.',context_quote='विवाहभस्योदये वा कन्यावरणमिष्यते'),
 r('sagai_vagdana','chandra_bala','पंचांगशुद्धिदिवसे चंद्रताराबलान्विते','28.1','154','prescribe','NS 28.1: with Moon strength (candra-bala).',context_quote='विवाहभस्योदये वा कन्यावरणमिष्यते'),
 r('sagai_vagdana','nakshatra','विवाहभस्योदये वा कन्यावरणमिष्यते','28.1','154','prescribe','NS 28.1: in the marriage stars or the marriage lagna (gloss: "विवाहके नक्षत्र और लग्नविषे").',context_quote='पंचांगशुद्धिके दिन चंद्रताराका बल होनेके दिन विवाहके नक्षत्र और लग्नविषे कन्यावरण ( संबंध ) करना चाहिये'),
 r('sagai_vagdana','lagna','विवाहभस्योदये वा कन्यावरणमिष्यते','28.1','154','prescribe','NS 28.1: or at the rising of a marriage lagna (Interp. of "udaya" per gloss).'),
 r('bride_entry','event_relative_day','वधूप्रवेशः संपत्त्यै दशमेथ समे दिने','29.162','195','prescribe','NS 29.162: the bride\'s entry brings prosperity on the 10th day or on an even day (counted from the wedding, Interp.).'),
 r('bride_entry','other_doshas','संत्यज्य प्रतिशुक्रोपि यात्रा वैवाहिकी शुभा','29.162','195','exemption','NS 29.162: the wedding journey (bringing the bride home, per gloss) is good even with Venus in front (pratiśukra), after leaving the two ayanas(?) and the couple\'s birth month and day (W: "dvyayanaṃ dvitayam" unclear).',tag=C,basis='wedding journey bringing the bride (gloss: "विवाहकर बहू लानेकी यात्रा")',context_quote='द्व्ययनं द्वितयं जन्ममासाद्र्दिवसानपि'),
 r('griha_pravesh_after_travel','ayana','राजा यात्रासे निवृत्त होकर घरमें प्रवेश हो अथवा वरवधूका प्रवेश हो वह भी इसीप्रकार मुहूर्त्तमें होना चाहिये','navavāstupraveśa v.1 (Hindi gloss)','241','prescribe','NS navavāstupraveśa v.1 (gloss): a king\'s entry on returning from a journey, and the couple\'s entry, follow the same muhūrta as new-house entry (uttarāyaṇa; vv.2-4). Root verse is on PDF 240 (not read). Chapter number not legible (W).',basis='"राजा यात्रासे निवृत्त होकर घरमें प्रवेश" named in the gloss',context_quote='उत्तरायण सूर्य होवे तब नवीन घरमें प्रवेश करना चाहिये',commentary_layer='Khemraj Bhashatika (Hindi gloss)'),
 r('vastu_shanti','event_relative_day','विधाय पूर्वदिवसे वास्तुपूजां बलिक्रियाम्','navavāstupraveśa v.2','241','prescribe','NS navavāstupraveśa v.2: vāstu-pūjā and bali on the day before entry. Same verse as NP 1.56.713.',tag=C,basis='vāstu-pūjā before house entry'),
 r('grain_storage','nakshatra','वस्त्रभूषणवाणिज्यवस्तुधान्यादिसंग्रहः','6.18','81','prescribe','NS 6.18: storing (saṃgraha) cloth, ornaments, goods and grain in Viśākhā (gloss: "धान्य आदिका संग्रह").',tag=C,basis='grain collection (saṃgraha) in a list of acts',context_quote='विशाखा नक्षत्रमें करने शुभ हैं'),
 r('jewellery_manufacture','tithi','कृषिवाणिज्यधान्याश्मलोहसंग्रामभूषणम्','4.12','67','prescribe','NS 4.12: ornaments (bhūṣaṇa) among the acts for the 8th tithi. Bhūṣaṇa is also listed for the 2nd (4.6), 6th (4.10), 7th (4.11) and 11th (4.14). Whether this means making or wearing is not stated (Interp., W).',tag=C,basis='"bhūṣaṇa" (ornament) in a tithi list',context_quote='खेती वणिज धान्य पत्थर लोहा संग्राम आभूषण शिवस्थापन खोदनेका काम जलकर्म ये अष्टमी विषे करने चाहियें'),
 r('business_shop_opening','tithi','पशुवास्तुमहीसेवापण्यांबुक्रयविक्रये','4.10','66','prescribe','NS 4.10: trade goods (paṇya; gloss "दूकान", shop) and buying and selling on the 6th tithi.',tag=C,basis='paṇya / shop in a tithi list',context_quote='पशुकर्म, वास्तुकर्म, पृथ्वीके काम, सेवाकर्म, दूकान, जल, खरीदना, बेचना, आभूषण, व्यवहार ये कर्म षष्ठी तिथिमें करने चाहियें'),
 r('new_job','tithi','पशुवास्तुमहीसेवापण्यांबुक्रयविक्रये','4.10','66','prescribe','NS 4.10: service (sevā, gloss "सेवाकर्म") on the 6th tithi. NS 4.11 also lists royal service (rājasevā) for the 7th tithi.',tag=C,basis='sevā in a tithi list',context_quote='यानस्थापनवाहादि राजसेवादि कर्म यत्'),
 r('property_purchase','tithi','पशुवास्तुमहीसेवापण्यांबुक्रयविक्रये','4.10','66','prescribe','NS 4.10: land (mahī, gloss "पृथ्वीके काम") and buying and selling on the 6th tithi. It is not clear that kraya-vikraya governs mahī (Interp., W).',tag=C,basis='land work and buying/selling in a tithi list'),
 r('yajna_havan','tithi','अग्न्याधानं प्रतिष्ठा च विवाहव्रतबंधनम्','4.16','67','prescribe','NS 4.16: agnyādhāna (setting up the sacred fires) on the 13th tithi. NS 4.15 excludes "agni-grahaṇa" on the 12th. Fire-setting = yajña is Interp.',tag=C,basis='agnyādhāna named',context_quote='यात्राग्निग्रहणं त्यक्त्वा द्वादश्यां निखिलं हितम्'),
]
OCR='sources/pass2/narada_pages_ocr.json'
S='NS Khemraj 1906 OCR (316 pages, poor OCR) grepped for Devanagari regexes (%s); hits read; key pages re-read from page images'
def nf(a,rx,note):return dict(activity=a,work=META['source_work'],source_set='extended_list',edition=META['edition'],local_copy=OCR,searched=S%rx,result='no timing rule for this activity found in NS',note=note+' OCR-based search; a miss is W.')
NF=[nf('boat_building','नाव|नौका','4.7 gloss "जलमें गमन" is travel on water, not building a boat. नाव hits are mostly OCR noise (नाम/नाना).'),
 nf('chhathi_shashthi_puja','षष्ठी','षष्ठी hits are tithi 6 (140, 298-299).'),
 nf('coin_minting','मुद्रा|टंक','no hit.'),
 nf('cradling','दोला|पालन','पालन on PDF 55 is "prajāpālana" (protecting subjects).'),
 nf('debt_repayment','ऋण|कर्ज|उधार','PDF 205 ऋण is the vāstu āya/ṛṇa measure.'),
 nf('diksha','दीक्ष|मंत्रग्र','PDF 269 दीक्षित is an omen context (dīkṣita persons harmed).'),
 nf('dviragamana','द्विरागमन|गौना','no hit. 29.162 (wedding journey) is recorded under bride_entry.'),
 nf('gold_jewellery_purchase','सुवर्ण|सोना','hits are colour comparisons and omens (18, 55, 250, 282). 4.10 bhūṣaṇa + kraya-vikraya not recorded for purchase.'),
 nf('griha_pravesh_old','जीर्णगृह|पुराने घर|जीर्ण','no hit for old-house entry; only new-house entry (navavāstupraveśa) and the return-from-journey entry.'),
 nf('harvest','काटना|लवन|फसल|छेदन','PDF 250 छेदन is tree-felling in an omen.'),
 nf('keshanta','केशांत|केशान्त|गोदान','no hit.'),
 nf('loans','ऋण|कर्ज|उधार|प्रयोग','see debt_repayment.'),
 nf('new_grain_eating','नवान्न','नवान्न on PDF 8 and 134 is annaprāśana (index and chapter).'),
 nf('nishkramana','निष्क्रम|घरसे बाहर','no hit.'),
 nf('surgery_medical','शस्त्रकर्म|चीरना|शल्य','160 चीरना is OCR noise; 298 शल्य is śūnya-tithi text. Medicine (auṣadha) in 6.22-24 is not surgery.'),
 nf('tree_planting','वृक्ष|आराम|बगीचा|रोपण','6.32 ārāma (garden) appears among ūrdhvamukha acts; not recorded as planting (same decision as NP 1.56).'),
 nf('upakarma','उपाकर्म|श्रावणी','no hit.'),
 nf('upaveshana','उपवेशन|बैठाना','no hit.'),
 nf('vedarambha','वेदारंभ|वेदाध्ययन|वेद पढ','no hit. Vidyārambha is not vedārambha.'),
]
add8.add('B70_newpair_ns',META,R,nf=NF)
