from lib7c import *
def ns(ids,tag,q,f,sec,basis,ev):
    for i in ids.split():dec(i,tag,q=q,lc='sources/'+f+'_body.txt',kind='VQ',loc='Nirnayasindhu III pūrvārdha with Marathi (TransLiteral typed e-text, sources/%s_body.txt), %s'%(f,sec),basis=basis,ev=ev)
def nm(w):return 'quoted verse names the activity: "%s"'%w
def sh(h):return 'Nirnayasindhu section heading names the activity: "%s"; the quoted verse does not repeat it'%h
ns('PUMSAVANA-010',D,'मृत्युश्चसौरेस्तनहानिरिंदोर्मृतप्रजापुंसवनेबुधस्य काकीववंध्याभवतीहशुक्रेस्त्रीपुत्रलाभोरविभौमजीवैः','z130624051105','Pumsavana, Vasishtha via Jyotirnibandha',nm('पुंसवने'),'मृतप्रजापुंसवनेबुधस्य')
ns('JATAKARMA-003',D,'जन्मतोनंतरंकार्यंजातकर्मयथाविधि दैवादतीतकालंचेदतीतेसूतकेभवेत्','z130624051529','Jatakarma, Baijavapa via Hemadri',nm('जातकर्म'),'जातकर्मयथाविधि')
F='z130710000944'
ns('NISHKRAMANA-004',D,'कुर्यान्निष्क्रमणंशिशोर्बुधगुरौशुक्रेविरिक्तेतिथौकन्याकुंभतुलामृगारिभवनेसौम्यग्रहालोकिते',F,'Nishkramana, Vyasa',nm('निष्क्रमणं'),'कुर्यान्निष्क्रमणंशिशो')
ns('NISHKRAMANA-002-P3C01',D,'तृतीयेवाचतुर्थेवामासिनिष्क्रमणंभवेत्',F,'Nishkramana, Yama via Jyotirnibandha',nm('निष्क्रमणं'),'मासिनिष्क्रमणंभवेत्')
ns('NISHKRAMANA-002-P3C02',D,'ततस्तृतीये कर्तव्यंमासिसूर्यस्यदर्शनं',F,'Nishkramana, Yama',sh('अथनिष्क्रमणं'),'अथनिष्क्रमणं')
ns('NISHKRAMANA-002-P3C03',D,'चतुर्थेमासिकर्तव्यंशिशोश्चंद्रस्यदर्शनं',F,'Nishkramana, Yama',sh('अथनिष्क्रमणं'),'अथनिष्क्रमणं')
ns('NISHKRAMANA-002-P3C04',D,'अन्नप्राशनकालेवाकुर्यान्निष्क्रमणक्रियां',F,'Nishkramana, Madanaratna',nm('निष्क्रमणक्रियां'),'कुर्यान्निष्क्रमणक्रियां')
ns('NISHKRAMANA-003-P3C01 NISHKRAMANA-003-P3C02 NISHKRAMANA-003-P3C03',D,'मैत्रेपुष्यपुनर्वसुप्रथमभेपौष्णेनुकूलेविधौहस्तेचैवसुरेश्वरेचमृगभेतारासुशस्तासुच',F,'Nishkramana, Vyasa',nm('निष्क्रमणं')+' (same verse)','कुर्यान्निष्क्रमणंशिशो')
F='z130710001733'
ns('ANNAPRASHANA-007-P3C01',D,'जन्मतोमासिषष्ठेस्यात्सौरेणान्नाशनंपरं तदभावेऽष्टमेमासिनवमेदशमेपिवा द्वादशेवापिकुर्वीतप्रथमान्नाशनंपरं संवत्सरेवासंपूर्णेकेचिदिच्छंतिपंडिताः',F,'Annaprashana, Narada via Parijata',nm('अन्नाशनं'),'सौरेणान्नाशनंपरं')
ns('ANNAPRASHANA-007-P3C02',D,'षष्ठेन्नप्राशनंजातेषुदंतेषुवेति',F,'Annaprashana, Laugakshi via Madanaratna',nm('अन्नप्राशनं'),'षष्ठेन्नप्राशनं')
ns('ANNAPRASHANA-007-P3C03',D,'संवत्सरेऽन्नप्राशनमर्धसंवत्सरेवेति',F,'Annaprashana, Shankha',nm('अन्नप्राशनम्'),'संवत्सरेऽन्नप्राशनम')
ns('ANNAPRASHANA-007-P3C04',D,'षष्ठेवाप्यष्टमेमासिपुंसांस्त्रीणांतुपंचमे सप्तमेमासिवाकार्यंनवान्नप्राशनंशुभं',F,'Annaprashana, Narada via Jyotirnibandha',nm('अन्नप्राशनं'),'नवान्नप्राशनंशुभं')
F='z130726001917'
ns('VIDYARAMBHA-005',D,'पक्षेपूर्णनिशाकरेप्रंतिपदंरिक्तांविहायाष्टमींषष्ठीमष्टमशुद्धभाजिभवनेप्रोक्ताक्षरस्वीकृतिः',F,'Vidyarambha, Shridhara',nm('अक्षरस्वीकृतिः'),'प्रोक्ताक्षरस्वीकृतिः')
ns('VIDYARAMBHA-004-P3C01 VIDYARAMBHA-004-P3C02 VIDYARAMBHA-004-P3C03',D,'अक्षरस्वीकृतिंकुर्यात्प्राप्तेपंचमहायने उत्तरायणगेसूर्येकुंभमासंविवर्जयेत्',F,'Vidyarambha, Nrsimha via Madanaratna',nm('अक्षरस्वीकृतिं'),'अक्षरस्वीकृतिंकुर्यात्')
F='z130726003514'
ns('SAMAVARTANA-003-P3C01',D,'स्नानंमध्याह्नकालेतुहोरायांकारयेच्छुभं पूर्वाह्णेतदभावेतुकुर्यात्स्नानंयथाविधि',F,'Samavartana, Vasishtha',sh('अथसमावर्तनं')+' (स्नान = the samāvartana bath)','अथसमावर्तनं')
ns('SAMAVARTANA-003-P3C02',D,'यदादक्षिणायनेविवाहस्तदासमावर्तनमपितत्रैव',F,'Samavartana, Sudarshana-bhashya',nm('समावर्तनम्'),'तदासमावर्तनमपितत्रैव')
ns('BHOOMI_PUJAN_SHILANYAS-006',D,'पौषाषाढनिषेधस्तुप्रधानगृहपरः नप्रधानगृहारंभंकुर्यात्पौषेशुचावपीतितत्रैवोक्तेः','z130731000349','Griharambha, Kaladarsha / Karanatantra',nm('गृहारंभं'),'नप्रधानगृहारंभंकुर्यात्')
ns('VASTU_SHANTI-003',D,'जीर्णोद्धारेतथोद्यानेतथा गृहनिवेशने नवप्रासादभवनेप्रासादपरिवर्तने द्वाराभिवर्तनेतद्वत्','z130731000521','Grihapravesha, Matsya quoted',nm('वास्तूपशमनंकुर्यात्'),'वास्तूपशमनंकुर्यात्')
ns('STARTING_MEDICINE-002-P3C01 STARTING_MEDICINE-002-P3C02',D,'मूलानुराधमृगतिष्यपुनर्वसौचपौष्णाश्विनीश्रवणशक्रकरत्रयेच वारेषुवाक्पतिसितेंदुदिनेषुशस्तंभैषज्यभक्षणममीषुहितंनराणाम्','z130731000107','Bheshaja, Candeshvara',nm('भैषज्यभक्षणम्'),'भैषज्यभक्षणम')
ns('BATH_AFTER_ILLNESS-001-P3C01 BATH_AFTER_ILLNESS-001-P3C02',D,'इंदोर्वारेभार्गवेच ध्रुवेषुसार्पादित्यस्वातियुक्तेषुभेषु पित्र्येचांतेवापिकुर्यात्कदाचिन्नैवस्नानंरोगनिर्मुक्तजंतुः','z130731000107','Arogya-snana, Shripati',nm('स्नानंरोगनिर्मुक्तजंतुः'),'अथारोग्यस्नानम्')
ns('BATH_AFTER_ILLNESS-001-P3C03',D,'चरेविलग्नेरविभौमवारेरिक्तेतिथौस्याद्बहुलेचपक्षे','z130731000107','Arogya-snana, Shripati',nm('स्नानंनराणांनिरुजत्वकारि')+' (bath of the sick, under the heading "अथारोग्यस्नानम्")','स्नानंनराणांनिरुजत्वकारि')
F='z130730234637';VL='जीवार्केंदुसितेंदुनंदनदिनेलग्नेचसौम्योदयेसस्यानांवपनेतथैवलवनेशस्तास्तथारोपणे'
BL='Rajamartanda verse names the activity in a list of three field acts: "सस्यानांवपने … लवने … रोपणे" (sowing, reaping, transplanting)'
for i in ['SOWING-004-P3C01','HARVEST-003-P3C01']:ns(i,C,'प्राजेशश्रवणोत्तरादितिमघामार्तंडतिष्याश्विनीपौष्णानुष्णमरीचयः',F,'Krshi, Rajamartanda',BL,VL)
for i in ['SOWING-004-P3C02','SOWING-004-P3C03','HARVEST-003-P3C02','HARVEST-003-P3C03']:ns(i,C,VL,F,'Krshi, Rajamartanda',BL,VL)
ns('GRAIN_STORAGE-002-P3C01 GRAIN_STORAGE-002-P3C02 GRAIN_STORAGE-002-P3C03',D,'हस्तचित्रादितिस्वातीरेवत्यांश्रवणत्रये स्थिरलग्नेगुरोर्वारेबीजंधार्यंज्ञशुक्रयोः',F,'Krshi, Candeshvara',nm('बीजंधार्यं')+' (Marathi: "धान्य सांठवावें")','बीजंधार्यं')
F='z130730235453'
ns('BOAT_BUILDING-002-P3C01 BOAT_BUILDING-002-P3C02',D,'पौष्णाश्विनीतुरगवारुणमित्रचित्राशीतोष्णरश्मिवसवोनलवंत्यमूनि वारेचजीवभृगुनंदनकेप्रशस्तनौकादिसंघटनवाहनमेषुकुर्यात्',F,'Nauka, Candeshvara',nm('नौकादिसंघटन'),'अथनौः')
ns('COIN_MINTING-002',D,'मृदुध्रुवक्षिप्रचरेषुभेषुयोगेप्रशस्तेशनि चंद्रवर्ज्ये वारेतिथौपूर्णजयाह्वयेचमुद्राप्रतिष्ठाशुभदाहिराज्ञाम्',F,'Rajamudra',nm('मुद्राप्रतिष्ठा')+' (Marathi: "टांकशाळेंत नाणें पाडावें")','अथराजमुद्रा')
F='z130727004009'
EVW='कूपतडागकर्ममुनयः शंसंतिशुद्धष्टमे'
ns('WELL_DIGGING-003-P3C01',D,'हस्तेचांबुपपौष्णकेशवमघामित्रोत्तरारोहिणीदेवेज्येषुच',F,'Kshudrakala, Varaha',nm('कूपतडागकर्म'),EVW)
ns('WELL_DIGGING-003-P3C02',D,'हस्तोमृगानुराधापुष्यधनिष्ठोत्तराणिरोहिण्यः शतभिषगित्यारंभेकूपानांशस्यतेभगणः',F,'Kshudrakala, Varaha',nm('आरंभेकूपानां'),'त्यारंभेकूपानां')
ns('WELL_DIGGING-003-P3C03',D,'शुक्रसौम्यशशभृद्वागीशवारांशके',F,'Kshudrakala, Varaha',nm('कूपतडागकर्म'),EVW)
ns('WELL_DIGGING-003-P3C04',D,'रिक्तांछिद्रतिथिंविहाय',F,'Kshudrakala, Varaha',nm('कूपतडागकर्म'),EVW)
ns('WELL_DIGGING-003-P3C05',D,'वृषभेनक्रेकुलीरेघटेमीने',F,'Kshudrakala, Varaha',nm('कूपतडागकर्म'),EVW)
ns('WELL_DIGGING-003-P3C06',D,'शंसंतिशुद्धष्टमे',F,'Kshudrakala, Varaha',nm('कूपतडागकर्म'),EVW)
ns('WELL_DIGGING-004',RR,'तस्मिन्सलिलसंपूर्णेकार्तिकेतुविशेषतः मुनयः केचिदिच्छंतिव्यतीतेचोत्तरायणे नकालनियमस्तत्रसलिलंतत्रकारणम्',F,'Kshudrakala, Bhavishya via Hemadri; Dipika','the verse is about consecrating a reservoir already full of water (Marathi: "जलाशयाची प्रतिष्ठा"); digging is not named','तस्मिन्सलिलसंपूर्णे')
F='z130727004730'
ns('IDOL_PRATISHTHA-005',D,'मातृभैरववाराहनरसिंहत्रिविक्रमाः माहिषासुरहत्र्त्रीचस्थाप्यावैदक्षिणायने',F,'Murtipratishtha, Vaikhanasa via Madhaviya',nm('स्थाप्या'),'अथमूर्तिप्रतिष्ठा')
ns('IDOL_PRATISHTHA-006',D,'चतुर्थ्यांनाशमाप्नोति यमस्यस्यात्सुखावहा विनायकस्यदेवस्यतथातत्रहितप्रदा',F,'Murtipratishtha, Matsya',sh('अथमूर्तिप्रतिष्ठा')+'; the tithi verses describe the प्रतिष्ठा with feminine predicates','अथमूर्तिप्रतिष्ठा')
ns('TREE_PLANTING-002',D,'आदित्यचांद्रपितृतिष्यविशाखपौष्णमूलोत्तरात्रयतुरंगमवारुणाश्च','z130727004628','Vrksaropana, Candeshvara',nm('वृक्षादिरोपणम्'),'वृक्षादिरोपणमिहोपदिशंतिधीराः')
