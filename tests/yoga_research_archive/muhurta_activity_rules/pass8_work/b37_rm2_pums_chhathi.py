import add8
from rm2 import r,m,D,C
P='Puṃsavana';A='pumsavana';CH='Jananādiṣu kartavyam (ṣaṣṭhī-pūjana)';B='chhathi_shashthi_puja'
X=[
r(A,'paksha','अथातः पुंसवनं तृतीये मास्यापूर्यमाणपक्षे पुण्ये नक्षत्रे',811,'Gṛhya (Satyāṣāḍha)',D,P,'SRM2 p.811 (gṛhya): puṃsavana in the 3rd month, in the bright fortnight, under a puṇya nakṣatra; repeated in every pregnancy.','require'),
r(A,'event_relative_day','व्यक्ते गर्भे भवेत्कार्यं सीमन्तेन सहाथ वा',811,'Garga',D,P,'SRM2 p.811 (Garga): when the pregnancy is evident, or together with sīmanta.','permit'),
r(A,'masa','चतुर्थे मासि षष्ठे वाऽप्यष्टमे वा शुभे दिने',811,'Nārada',D,P,'SRM2 p.811 (Nārada): if missed, in the 4th, 6th or 8th month on an auspicious day.','permit'),
r(A,'masa','तृतीये मासि कर्तव्यं गृष्टेरन्यत्र शोभनम् । गृष्टेश्चतुर्थमासे तु षष्ठे वाऽप्यथ वाऽष्टमे',811,'Bṛhaspati',D,P,'SRM2 p.811 (Bṛhaspati): the 3rd month except for a first pregnancy (gṛṣṭi), which takes the 4th, 6th or 8th. CONFLICT with Yājñavalkya "before quickening" (spandana), kept verbatim.','require'),
r(A,'event_relative_day','पुंसः सवनं स्पन्दनात्पुरा',811,'Yājñavalkya',D,P,'SRM2 p.811 (Yājñavalkya): puṃsavana before the foetus quickens; per Śārīraka, quickening is in the 4th month.','require'),
r(A,'masa','चतुर्थे सावने मासि षष्ठे वाऽप्यथ वाऽष्टमे',811,'Vasiṣṭha',D,P,'SRM2 p.811 (Vasiṣṭha): the months are sāvana: 4th, 6th or 8th. This is stated as an exception to "all month-rites are solar".','require'),
r(A,'nakshatra','कुर्यात्पुंसवनं प्रसिद्धिविषये गर्भे तृतीयेऽथवा मासि स्फीततनौ तुषारकिरणे पुष्येऽथवा वैष्णवे',811,'Kālavidhāna (via Madanaratna)',D,P,'SRM2 p.811 (Kālavidhāna, in Madanaratna): when the pregnancy is evident or in the 3rd month, with a full Moon, in Puṣya or Śravaṇa; avoid the Cancer, Gemini and Virgo lagnas, use a non-riktā tithi with the 8th house pure, on Friday, Monday, Wednesday or Thursday.','prefer',context_quote='हित्वा कर्कटकं नृयुग्ममबलामन्येष्वरिक्तातिथौ शुद्धे नैधनधाम्नि शुक्रशशभृद्भिन्मित्रिणां वासरे'),
r(A,'lagna','हित्वा कर्कटकं नृयुग्ममबलामन्येष्वरिक्तातिथौ शुद्धे नैधनधाम्नि शुक्रशशभृद्भिन्मित्रिणां वासरे',811,'Kālavidhāna (via Madanaratna)',D,P,'SRM2 p.811: avoid the Cancer, Gemini and Virgo lagnas; non-riktā tithi; 8th house pure; Friday, Monday, Wednesday or Thursday.','avoid'),
r(B,'day_count','उत्पन्नस्य तु बालस्य षष्ठे वा पञ्चमे दिने',846,'Bālatantra',D,CH,'SRM2 p.846 (Bālatantra): on the 6th or 5th day after birth, worship Vighneśa, the birth goddesses, Ṣaṣṭhī-devī and Jīvantikā in the evening (pradoṣa) with scents and flowers; the women keep a night vigil with singing.','require',context_quote='प्रदोषे पूजनीयाश्च गन्धपुष्पादिदानतः'),
r(B,'time_of_day','प्रदोषे पूजनीयाश्च गन्धपुष्पादिदानतः',846,'Bālatantra',D,CH,'SRM2 p.846: the ṣaṣṭhī worship is in the pradoṣa (evening), with a night vigil.','require',context_quote='स्त्रियश्च गानं कुर्वन्त्यो जागृयुस्तां निशां पराम्'),
r(B,'exemption','प्रथमे दिवसे षष्ठे दशमे चैव सर्वदा । त्रिष्वाशौचं न कुर्वीत सूतके पुत्रजन्मनि',846,'(smṛti, unnamed on this page)',D,CH,'SRM2 p.846: the birth impurity does not apply on the 1st, 6th and 10th days for gifts etc.; gifts of gold on the 1st, 6th or 7th day are allowed.','permit'),
]
add8.add('B37_ratnamala2_pumsavana_shashthi',m,X)
