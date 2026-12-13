from lib7c import *
def ds(i,tag,q,f,sec,basis,ev):dec(i,tag,q=q,lc='sources/'+f+'_body.txt',kind='VQ',loc='Dharmasindhu (Marathi translation, TransLiteral typed e-text, sources/%s_body.txt), %s'%(f,sec),basis=basis,ev=ev)
P='z80512015706';BP='TransLiteral section "DS pumsavana"; the text names the rite ("पुंसवनाबरोबरच", "पुंसवनसंस्कार")'
ds('PUMSAVANA-003-P3C01',D,'गर्भाचें स्पष्ट ज्ञान झाल्यावर दुसर्‍या, चौथ्या, सहाव्या अथवा आठव्या महिन्यांत करावा, किंवा सीमन्तोन्नयनाबरोबरही करावा.',P,'Pumsavana',BP,'पुंसवनसंस्कार नवर्‍यानें करावा')
ds('PUMSAVANA-003-P3C02',D,'पुंसवन व अनवलोभन हे गर्भसंस्कार असल्यानें प्रत्येक गर्भारपणांत करावेत.',P,'Pumsavana','sentence names the activity: "पुंसवन"','पुंसवन व अनवलोभन')
for i in ['PUMSAVANA-004-P3C01','PUMSAVANA-004-P3C02']:ds(i,D,'शुद्धपक्षांतल्या पंचमीपासून वद्यपक्षांतल्या पंचमीपर्यंतच्या-चतुर्थी, नवमी, चतुर्दशी आणि पौर्णिमा या तिथींखेरीजकरुन बाकीच्या तिथि',P,'Pumsavana',BP,'पुंसवनसंस्कार नवर्‍यानें करावा')
ds('PUMSAVANA-005-P3C01',D,'रविवार, मंगळवार आणि गुरुवार हे दिवस-शुभ होत.',P,'Pumsavana',BP,'पुंसवनसंस्कार नवर्‍यानें करावा')
ds('PUMSAVANA-005-P3C02',D,'क्वचित् ग्रंथांत-सोमवार, बुधवार व शुक्रवार हेही सांगितले आहेत.',P,'Pumsavana',BP,'पुंसवनसंस्कार नवर्‍यानें करावा')
ds('PUMSAVANA-006-P3C01',D,'पुष्य, श्रवण, हस्त, पुनर्वसु, मृग, अभिजित, मूळ, अनुराधा आणि अश्विनी.',P,'Pumsavana',BP,'पुंसवनसंस्कार नवर्‍यानें करावा')
ds('PUMSAVANA-006-P3C02',D,'यांतलें पुष्यनक्षत्र मुख्य आहे. त्याच्या अभावीं श्रवण, त्याच्या अभावीं हस्त असा क्रम घ्यावा.',P,'Pumsavana',BP,'पुंसवनसंस्कार नवर्‍यानें करावा')
N='z80517015359';BN='sentence names the activity: "नामकरण"'
ds('NAMKARANA-001',D,'ब्राह्मणाचें नामकरण बाराव्या किंवा क्वचित्‌ अकराव्या दिवशीं करावें.',N,'Namakarana',BN,'ब्राह्मणाचें नामकरण')
BN2='TransLiteral section "DS namakarana"; the passage continues "उक्‍त कालाचा अतिक्रम झाल्यास" after naming नामकरण'
ds('NAMKARANA-003',D,'सोमवार, बुधवार, गुरुवार व शुक्रवार हे शुभ होत.',N,'Namakarana',BN2,'नामकरणाचा काळ सांगितला आहे')
ds('NAMKARANA-004',D,'अश्विनी, तीन उत्तरा, रोहिणी, मृग, पुनर्वसु, पुष्य, हस्त, स्वाती, अनुराधा, श्रवण, धनिष्ठा, शततारका व रेवती',N,'Namakarana',BN2,'नामकरणाचा काळ सांगितला आहे')
ds('NAMKARANA-005',D,'वृषभ, सिंह व वृश्चिक हीं लग्नें प्रशस्त होत.',N,'Namakarana',BN2,'नामकरणाचा काळ सांगितला आहे')
C='z80513225817';BC='Sanskrit verses of the "अथ चौलम्" section; verse 1 names the rite ("चौलकर्मप्रशस्यते")'
EV='तृतीयेपञ्चमेवापिचौलकर्मप्रशस्यते'
ds('MUNDAN_CHUDAKARANA-008',D,'शुक्लपक्षःशुभःप्रोक्तःकृष्णश्चान्त्यत्रिकविना',C,'Atha chaulam v.3',BC,EV)
ds('MUNDAN_CHUDAKARANA-009',D,'द्वितीयाथतृतीयाचपञ्चमीसप्तमीशुभा । दशम्येकादशीवापित्रयोदश्यपिशस्यते',C,'Atha chaulam v.4',BC,EV)
ds('MUNDAN_CHUDAKARANA-007-P3C01',D,'जन्मतोगर्भतोवाब्देप्रथमेऽथद्वितीयके । तृतीयेपञ्चमेवापिचौलकर्मप्रशस्यते',C,'Atha chaulam v.1–2','verse names the activity: "चौलकर्म"',EV)
ds('MUNDAN_CHUDAKARANA-007-P3C02',D,'माघफाल्गुनवैशाखज्येष्ठेमासिशुभंस्मृतम्',C,'Atha chaulam v.2',BC,EV)
for i in ['MUNDAN_CHUDAKARANA-007-P3C03','MUNDAN_CHUDAKARANA-007-P3C04','MUNDAN_CHUDAKARANA-007-P3C05']:
    ds(i,D,'जन्ममासेऽधिमासेनज्येष्ठेज्येष्ठस्यनोभवेत्',C,'Atha chaulam v.3',BC,EV)
unres('JATAKARMA-004-P3C01 JATAKARMA-004-P3C02 JATAKARMA-004-P3C03','source_not_in_sources: the Dharmasindhu "Jatakarma-samskara-vidhi" section is not among the downloaded TransLiteral sections in sources/ (only pumsavana, simanta, namakarana, chaula, adhika); no copy to re-read')
