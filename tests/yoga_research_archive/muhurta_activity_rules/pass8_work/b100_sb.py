"""B100: Shighrabodha (Kashinatha) with Sarala Hindi tika: vivaha chapter opening and the second prakarana (dviragamana to rogi-snana); records from the IA djvu OCR (all W); NF for the rest."""
import add8,sys,re
sys.path.insert(0,'pass8_work')
import nfb
from dkw import DKW,TIME
B='B100_sb';W='Shighrabodha (with Hindi commentary)';LC='sources/pass8/sb/sb_djvu.txt'
META=dict(source_work=W,source_class='muhurta_text',text_type='muhurta treatise with Hindi Saralā ṭīkā',edition='Śīghrabodha of Kāśīnātha with Saralā Hindi ṭīkā, Chowkhamba Sanskrit Series (preface mentions 1934; imprint read from OCR only); archive.org djvu OCR text (item id not recorded at download, W)',url='https://archive.org/ (item id not recorded)',witness='djvu OCR; quotes are verbatim OCR strings',source_set='extended_list')
T=open(LC).read().split('\n')
def L(q):
    h=[i+1 for i,l in enumerate(T) if q in l];assert len(h)==1,(q,h);return h[0]
def r(a,f,q,cv,pol,interp,tag='direct_activity',basis='activity named in the section heading or verse',**k):
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=LC,source_activity_pair_support=tag,basis=basis,citation='Shighrabodha %s (djvu OCR line %d)'%(cv,L(q)),cv=cv,polarity=pol,interp=interp+' OCR-level reading, not checked against the page image (W).');d.update(k);return d
C='contextual_activity'
R=[
 r('vivah','nakshatra','अनुराधा च हस्तश्च विवाहे मङ्लपरदाः','1.2','prescribe','SB 1.2: Rohiṇī, the Uttarās, Revatī, Mūla, Svātī, Mṛgaśiras, Maghā, Anurādhā and Hasta are auspicious for marriage.'),
 r('vivah','masa','आषाढे कलघ्राद्िः स्यादन्ये सासाश्च बाजताः','1.3-4','prescribe','SB 1.3-4: Māgha, Phālguna, Vaiśākha, Jyeṣṭha and Āṣāḍha (with its stated result) are the marriage months; others are excluded, though some allow Mārgaśīrṣa.'),
 r('vivah','general_prohibition','गण्डान्तं कूरवाराश्च वजेनीयाः पयत्नतः','1.5','prohibit','SB 1.5 (faults avoided in all good works, marriage included): amāvāsyā, riktā tithis, vāra-velā, the birth star, gaṇḍānta and cruel weekdays.',context_quote='अमावास्या च रिक्ता च वारवेला च जन्मभम्'),
 r('dviragamana','masa','विषमे वत्सरे मासे मागेवैराखफाल्युने','2.2','prescribe','SB 2.2: dvirāgamana in an odd year, in Mārgaśīrṣa, Vaiśākha or Phālguna; lagna Virgo, Libra, Pisces, Sagittarius, Taurus or Capricorn (Hindi gloss).'),
 r('dviragamana','vara','भोमाकिंवजिता वारा गृद्यन्ते च द्विरागमे','2.3','prescribe','SB 2.3: all weekdays except Tuesday and Saturday are taken for dvirāgamana.'),
 r('dviragamana','tithi','षष्टी रिक्ता द्वादरी च अमावास्या च व्जिंताः','2.3','prohibit','SB 2.3: ṣaṣṭhī, the riktā tithis, dvādaśī and amāvāsyā are excluded.'),
 r('pumsavana','vara','सूल यं कुजाकैज्या वारा रिक्तां विना तिथिः','2.4','prescribe','SB 2.4: puṃsavana in Ārdrā, Punarvasu, Puṣya, the two Bhādrapadās, Mṛgaśiras, Revatī, Śravaṇa, Hasta and the Mūla group, on Tuesday, Sunday or Thursday, on any tithi except riktā.'),
 r('pumsavana','masa','आव्यमाखज्रयं गभाच्चरवर्जितरग्नकम्','2.5','prescribe','SB 2.5: in the first three months of pregnancy (Hindi gloss: second or third), in a lagna other than a movable one.'),
 r('garbhadhana','nakshatra','खुतिथ्यादौ ग माधानं सुभं भवेत्','2.6','prescribe','SB 2.6: garbhādhāna in Rohiṇī, Anurādhā, Dhaniṣṭhā, Svātī, Mṛgaśiras, Hasta, the Uttarās and Śatabhiṣaj, on good tithis.',context_quote='ब्रह्मभि च्वस्ुस्वाती सरग हस्तोत्तराचये'),
 r('garbhadhana','day_count','पुचकामः चयं गच्छेन्रो युगमाखु रात्रिषु','2.7','prescribe','SB 2.7: with benefics in kendra or trikoṇa, one who wants a son goes to his wife on the even nights; the Hindi gloss leaves out the first four nights after menses.'),
 r('namkarana','event_relative_day','मूलात्तराघनिष्ठाखु द्रादक्तेकाददो दिने','2.8','prescribe','SB 2.8: naming on the 11th or 12th day, in Punarvasu, Puṣya, the three from Hasta, Anurādhā, Jyeṣṭhā, Mṛgaśiras, Mūla, the Uttarās and Dhaniṣṭhā.'),
 r('namkarana','lagna','भानाथरोः स्थिरे लपने बालनाम कृतं छुभम्','2.9','prescribe','SB 2.9: otherwise in a good star and yoga, on Wednesday, Monday, Sunday or Thursday, in a fixed lagna.'),
 r('nishkramana','age','सिदन्नये घटे खम्ने मासयोश्िचतुथयोः','2.11','prescribe','SB 2.10-11: niṣkramaṇa in the third or fourth month, in the listed fifteen stars, in a Leo, Virgo, Libra or Aquarius lagna, on the travel tithis.'),
 r('nishkramana','vara','शिद्युनेवार्किमौमयो','2.11','prohibit','SB 2.11: the child is never taken out on Saturday or Tuesday.'),
 r('new_clothes','vara','धार्य खी भिनेवास्बरम्','2.14','prescribe','SB 2.14: a woman puts on new clothes on Friday, Wednesday or Thursday, in the five from Hasta, Aśvinī, Revatī and Dhaniṣṭhā; the gloss adds the rules for men.',context_quote='हस्तादिषश्चके दख्रपौष्णवासवमेषुं च'),
 r('new_grain_eating','nakshatra','अधिकौ सूय॑सोमौ च नश्चच्नं ्रवणो सगः','2.19','prescribe','SB 2.19: navānna-bhojana in the stars and lagnas given for clothes, with Sunday and Monday and the stars Śravaṇa and Mṛgaśiras added.',context_quote='नदान मोजने राद्यं वख पोक्तमरोषतः'),
 r('annaprashana','vara','चारौ मौमाकनन्दनौ','2.20','prohibit','SB 2.20: annaprāśana leaves out Ārdrā, the Pūrvās, Āśleṣā, Śatabhiṣaj and Bharaṇī, and the weekdays of Mars and Saturn.'),
 r('annaprashana','tithi','द्वादरीखप्रमीरिक्तापवनन्दास्तु वजिताः','2.21','prohibit','SB 2.21: dvādaśī, saptamī, the riktā tithis, parva days and the nandā tithis are excluded; the lagnas Pisces, Taurus, Virgo and Gemini are taken.'),
 r('annaprashana','age','मासौ षष्ठाष्टमौ पुंसां खीणां सक्चमपश्चमो','2.22','prescribe','SB 2.22: the sixth or eighth month for boys, the seventh or fifth for girls, in the bright fortnight, on a good yoga and with a good Moon.'),
 r('mundan_chudakarana','nakshatra','ङ्कपक्षोत्तरायणे','2.23','prescribe','SB 2.23: cūḍākarma in Punarvasu, Puṣya, Jyeṣṭhā, Mṛgaśiras, Śravaṇa, Dhaniṣṭhā, the three from Hasta and Revatī, in the bright fortnight and uttarāyaṇa.'),
 r('mundan_chudakarana','lagna','खग्ने गोखीधनुःकुम्मसकरे मन्मथे तथा','2.24','prescribe','SB 2.24: lagnas Taurus, Virgo, Sagittarius, Aquarius, Capricorn and Gemini, on benefic weekdays and in a good yoga.'),
 r('vidyarambha','nakshatra','सूखे पौष्णे च न्तत्रे चुधेऽके ारुदकथोः','2.25','prescribe','SB 2.25: vidyārambha in the three from Hasta, Punarvasu and Puṣya, the three from Śravaṇa, Mṛgaśiras, the five Pūrvā-group stars (?), Mūla and Revatī, on Wednesday, Sunday, Thursday and Friday.'),
 r('vidyarambha','tithi','रिक्तामापरतिपत्तिथ्यो विद्ारञ्मे विरोषतः','2.26','prohibit','SB 2.26: ṣaṣṭhī, anadhyāya days, riktā, amāvāsyā and pratipad are especially avoided for vidyārambha.'),
 r('upanayana','tithi','द्वितायायां तृतीयायां पञ्चम्यां दकामीच्रये','2.30','prescribe','SB 2.29-30: vratabandha on the 2nd, 3rd, 5th and 10th-12th tithis, on Sunday, Wednesday, Monday, Thursday or Friday, in the listed stars.'),
 r('upanayana','lagna','व्रतचन्धः शुम योगे ब्रह्मक्षज्रविश्ां मतः','2.31','prescribe','SB 2.31: lagnas Taurus, Sagittarius, Leo, Virgo and Gemini, in a good yoga, for brāhmaṇas, kṣatriyas and vaiśyas.'),
 r('karnavedha','lagna','घटे लग्ने कणेवधः प्रदास्यते','2.33','prescribe','SB 2.33: karṇavedha in Śravaṇa and the two after it, Punarvasu and Puṣya, Anurādhā, the three from Hasta, the Uttarās, Pūrvaphalgunī, Rohiṇī and Mṛgaśiras, Mūla and Revatī, on benefic weekdays, in a dual lagna or Aquarius.'),
 r('karnavedha','masa','चेच्रपौषौ दरिस्वापं युग्भवषं परिलयजेत्','2.34','prohibit','SB 2.34: avoid Caitra and Pauṣa, Hari\'s sleep (cāturmāsya) and even years.'),
 r('bhoomi_pujan_shilanyas','nakshatra','उत्तरा हस्ततखीणि मानि सूलं च रेवती','2.35','prescribe','SB 2.35 (vāstukarma, the start of house building): Pūrvāṣāḍhā (?), Punarvasu and Puṣya, Rohiṇī and Mṛgaśiras, the Uttarās, the three from Hasta, Mūla and Revatī.',tag=C,basis='vāstukarma = start of house building (gṛhārambha), per the Hindi gloss'),
 r('bhoomi_pujan_shilanyas','masa','मासेषु माग खीर्षोऽपि वास्तुकर्मणि रस्यते','2.37','prescribe','SB 2.37: Śrāvaṇa, Vaiśākha, Kārttika, Phālguna and also Mārgaśīrṣa are commended for vāstukarma.',tag=C,basis='vāstukarma = start of house building',context_quote='श्रावणश्चाय वैराखः कार्तिकः फाल्यनस्तथा'),
 r('bhoomi_pujan_shilanyas','lagna','पसिथुन मकरो ग्राह्यो वास्तुकसणि कोविदः','2.36','prescribe','SB 2.36: lagnas Leo, Virgo, Aquarius, Taurus, Gemini and Capricorn for vāstukarma.',tag=C,basis='vāstukarma = start of house building'),
 r('idol_pratishtha','ayana','देवमूर्सिः स्थापनीया स्थिराद्धेऽयन उत्तरे','2.40','prescribe','SB 2.40: the deity image is installed in a fixed lagna in uttarāyaṇa.'),
 r('idol_pratishtha','vara','लाज्यौ चनिङ्जौ','2.39','prohibit','SB 2.39: pratipad and the weekdays of Saturn and Mars are avoided for pratiṣṭhā.'),
 r('ploughing','nakshatra','अनराधाचतुष्के च मघादितियुगे करे','2.43','prescribe','SB 2.43 (hala-pravahaṇa): ploughing in the four from Anurādhā, Maghā, Punarvasu and Puṣya, Hasta, Svātī, Śravaṇa, Rohiṇī and Mṛgaśiras, Revatī and the Uttarās.'),
 r('ploughing','vara','हेयः सथः शनिः कुजः','2.44','prohibit','SB 2.44: the plough is yoked in a Taurus lagna (?); Sunday (?), Saturday and Tuesday are avoided.'),
 r('ploughing','tithi','षष्ठी रिक्ता द्रादरी च द्वितीयाद्रयपवे च','2.44','prohibit','SB 2.44: ṣaṣṭhī, riktā, dvādaśī and parva tithis are avoided for ploughing.'),
 r('travel','nakshatra','यात्रायां रेवती रास्ता निंद्याद्रौ भरणीद्वयम्','2.46','prescribe','SB 2.46: travel is good in the three from Anurādhā, Hasta, Mṛgaśiras, Aśvinī, Punarvasu and Puṣya, and Revatī; Ārdrā, Bharaṇī and Kṛttikā are condemned.'),
 r('travel','tithi','वष्टी रिक्ता द्रादरी च पूर्णिमाऽमा च वजयेत्','2.47','prohibit','SB 2.47: ṣaṣṭhī, riktā, dvādaśī, pūrṇimā and amāvāsyā are avoided for travel.'),
 r('travel','disha_shool','सूयं करे पिमा शां बुधे नमे तथात्तराम्','2.49','prohibit','SB 2.49 (diś-śūla): the east is avoided on Saturday and Monday, the south on Thursday, the west on Sunday and Friday, and the north on Wednesday and Tuesday.',context_quote='दिक्‌-शुढकथनम्'),
 r('business_shop_opening','nakshatra','ग्राह्याणि भानि चैतानि कथयविक्रयणे बुधैः','2.75-76','prescribe','SB 2.75-76: buying and selling in Pūrvabhādrapadā, Puṣya, Anurādhā, Aśvinī, Śravaṇa, Hasta, Uttara, Mṛgaśiras, Svātī, Āśleṣā and Revatī, on Monday, Friday or Thursday, with a good omen.',tag=C,basis='kraya-vikraya (trade), not opening a shop as such'),
 r('bride_entry','nakshatra','स्थिरेषु लश्ेषु वधूपयेराः','2.80','prescribe','SB 2.80: the bride\'s entry in the three from Hasta, Rohiṇī and Mṛgaśiras, Maghā, Puṣya, Dhaniṣṭhā, Śravaṇa, the Uttarās, Mūla, Anurādhā, Aśvinī and Revatī, in fixed lagnas.'),
 r('bath_after_illness','nakshatra','रोगिस्नाने रेवती च वजितञ्चोत्तराजयम्','2.81','prohibit','SB 2.81: for the bath after illness, Āśleṣā (?), Svātī, Rohiṇī, Punarvasu, Revatī and the three Uttarās are excluded.'),
 r('bath_after_illness','vara','रिक्तातिथो चरे लप्र वारे च रविभौमयोः','2.82','prescribe','SB 2.82: the sick person bathes on a riktā tithi, in a movable lagna, on Sunday or Tuesday, followed by feeding brāhmaṇas.'),
 r('shaving','nakshatra','रेवतीद्धितयं ज्येष्ठा सरगदीष च गद्यते','2.208','prescribe','SB 2.208 (kṣaura): Punarvasu and Puṣya, Śravaṇa and Dhaniṣṭhā, the three from Hasta, Revatī and Aśvinī, Jyeṣṭhā and Mṛgaśiras are taken for shaving.'),
 r('shaving','vara','उत्तरा कृत्तिका वारा मानु मौमरान शराः','2.209','prohibit','SB 2.209: Maghā, Anurādhā, Rohiṇī, the Uttarās and Kṛttikā take life, as do Sunday, Tuesday and Saturday; all are avoided for shaving.',context_quote='श्वरे प्राणहरास्त्याञ्या मधा मेर च रोहिणी'),
 r('shaving','time_of_day','रिक्ता षषछयष्टमी ज्ञेया क्षौरे चन्द्रक्षया निशा','2.210','prohibit','SB 2.210: riktā tithis, ṣaṣṭhī, aṣṭamī, amāvāsyā (candra-kṣaya) and the night are avoided for shaving.'),
 r('royal_coronation','nakshatra','राज्ञां स्यादभिषेचनम्','2.211','prescribe','SB 2.211: a king\'s consecration is in Revatī and Aśvinī, Puṣya, Rohiṇī, Mṛgaśiras, Anurādhā, Śravaṇa, the Uttarās and Jyeṣṭhā (?).',context_quote='रेवतीयुगले पुष्ये रोहिण्यां खगमे्रयोः'),
 r('tree_planting','nakshatra','बृ्षारोपणवाणिल्ये वाहनं यन्त्रनि्ितिः','2.212-213','prescribe','SB 2.212-213: in the tiryaṅmukha stars (with Punarvasu and the others listed), tree planting, trade, vehicles, machines, road building and travel succeed.',tag=C,basis='vṛkṣāropaṇa in a nakṣatra-group list'),
 r('well_digging','nakshatra','भूकायघुयरार्य च खननं विवरस्य च','2.214-215','prescribe','SB 2.214-215: in the adhomukha stars (the three Pūrvās, Maghā, Āśleṣā, Viśākhā, Kṛttikā, Bharaṇī, Mūla), work in the ground and the digging of pits succeed.',tag=C,basis='khanana (digging) in a nakṣatra-group list'),
 r('starting_medicine','nakshatra','भिषक्कमेणि गृह्यते','2.218','prescribe','SB 2.218 (bhaiṣajya-sevana): taking medicine in Punarvasu and Puṣya, Revatī, Mṛgaśiras, Aśvinī, the three from Hasta, Mūla, the three from Śravaṇa and Anurādhā.',context_quote='पुनर्वसुद्यं पौष्णं खगारवौ च करत्रयम्'),
 r('starting_medicine','vara','सोमश्युक्रसुरेज्यानां वाराः राकुनखुत्तमम्','2.219','prescribe','SB 2.219: on Monday, Friday or Thursday, with a good omen; lagnas Sagittarius, Pisces, Taurus and Libra.'),
 r('cattle_trade','nakshatra','पशनां कयविक्रये','2.223','prescribe','SB 2.223: buying and selling cattle in the Pūrvās (?), Anurādhā and Jyeṣṭhā, Mūla, Dhaniṣṭhā, Revatī, Hasta, Punarvasu and Puṣya.'),
 r('diksha','masa','मन्चस्वीकरणे चैत्रे बहुदुःखष्ल्रदम्','mantra-grahaṇa v.71-73','prescribe','SB mantra-grahaṇa: taking a mantra (dīkṣā) brings much suffering in Caitra; gain of jewels in Vaiśākha; death in Jyeṣṭha; loss of kin in Āṣāḍha; good in Śrāvaṇa; loss of offspring in Bhādrapada; happiness in Āśvina; wealth in Kārttika; good in Mārgaśīrṣa; loss of knowledge in Pauṣa; growth of intellect in Māgha; happiness in Phālguna.',context_quote='दीक्षाक्मकल मासेष्वित्येवं'),
 r('legal_matters','ritual_direction','या्ाविवादस्स्बन्धद्रारं च गहरट्स्ययाः','2.100','prohibit','SB 2.99-100 (vatsa-gati): in travel, a dispute (vivāda), a house door, meeting the king and war, the vatsa is not to be faced; the Hindi gloss names lawsuits (mukadamebājī) and royal audiences.',tag=C,basis='vivāda named in a direction rule; not a timing rule as such'),
]
EX={'sowing':'बीज|बोना|बोने','harvest':'काटना|कटाई|लवन','cradling':'झूला|पालना|दोला','shaving':'क्षौर|हजामत|बाल','yajna_havan':'होम|यज्ञ|हवन','vastu_shanti':'वास्तुशान्ति|वास्तुपूजा','vehicle_purchase':'वाहन|सवारी','starting_medicine':'औषध|दवा','medicine_preparation':'औषध|दवा'}
NOTE={'griha_pravesh_old':'SB 2.41-42 gives one general gṛha-praveśa rule without the old or new distinction; it was not split into this activity.','griha_pravesh_after_travel':'SB 2.41-42 gives one general gṛha-praveśa rule; no separate rule for return from travel was read.'}
def nfs(acts):
    out=[]
    for a in acts:
        rx='|'.join(x for x in (DKW.get(a,''),EX.get(a,'')) if x)
        h=[l for l in T if re.search(rx,l)];ht=[l for l in h if re.search(TIME,l) or '--' in l]
        out.append(dict(activity=a,work=W,source_set='extended_list',edition=META['edition'],local_copy=LC,searched='Shighrabodha djvu OCR, full text (%d lines; Sanskrit mūla with Hindi Saralā ṭīkā; the viṣaya-sūcī and every section heading of the vivāha chapter and of the second prakaraṇa were read). Devanagari regex /%s/ (pass8_work/dkw.py stems plus the Hindi stems in pass8_work/b100_sb.py). %d hits; the %d that hold a time term or a "--" section heading were read'%(len(T),rx,len(h),len(ht)),result='no timing rule for this activity in Shighrabodha (OCR)',note=(NOTE.get(a) or 'No hit names this activity in a timing rule.')+' The search is OCR-based, so a miss is W.'))
    return out
left=[a for a in nfb.open_acts(W,B) if a not in {x['activity'] for x in R}]
print('NF',len(left),left)
if 'dry' in sys.argv:sys.exit()
add8.add(B,META,R,nf=nfs(left))
