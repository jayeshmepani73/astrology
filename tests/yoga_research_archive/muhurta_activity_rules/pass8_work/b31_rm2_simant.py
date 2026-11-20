import add8
from rm2 import r,m,D,C
S='Sīmantonnayana';A='simantonnayana'
X=[
r(A,'masa','आधानादष्टमे मासि सीमन्तोन्नयनं भवेत् । नवमे मासि वा कुर्याद्यावद्गर्भविमोचनम्',821,'Atri',D,S,'SRM2 p.821 (Atri): sīmanta in the 8th month from conception, or the 9th, any time until delivery.','require'),
r(A,'event_relative_day','गर्भस्पन्दने सीमन्तोन्नयनं यावद्वा न प्रसवः',821,'Śaṅkha',D,S,'SRM2 p.821 (Śaṅkha): when the foetus moves, or any time before delivery.','permit'),
r(A,'masa','सीमन्तः सावने मासि चतुर्थेऽप्यथवाऽष्टमे',821,'Vasiṣṭha',D,S,'SRM2 p.821: the month here is the sāvana month (Vasiṣṭha: 4th or 8th sāvana month). CONFLICT: Bṛhaspati says the solar month (next record).','require'),
r(A,'masa','सौरेणैव चतुर्थे स्यान्मासे षष्ठेऽष्टमेऽपि वा',821,'Bṛhaspati',D,S,'SRM2 p.821 (Bṛhaspati): by the solar month: 4th, 6th or 8th. CONFLICT with Vasiṣṭha (sāvana), kept verbatim.','require'),
r(A,'paksha','शुक्लपक्षः शुभः प्रोक्तः कृष्णश्चान्त्यत्रिकं विना',821,'Bṛhaspati',D,S,'SRM2 p.821: the bright fortnight is primary (the gṛhya "āpūryamāṇa-pakṣa"); if that is impossible, the dark fortnight except its last three days (Bṛhaspati).','prefer'),
r(A,'tithi','पक्षच्छिद्राश्च रिक्ताः पितृतिथिमपहायापराः स्युः प्रशस्ताः',821,'Kālavidhāna',D,S,'SRM2 p.821 (Kālavidhāna): avoid the pakṣacchidra tithis, the riktā tithis and amāvāsyā; the rest are good.','avoid'),
r(A,'tithi','चतुर्दशी चतुर्थी च अष्टमी नवमी तथा । षष्ठी च द्वादशी चैव पक्षच्छिद्राह्वया इमाः',821,'Vasiṣṭha',D,S,'SRM2 p.821 (Vasiṣṭha): the pakṣacchidras are 14, 4, 8, 9, 6 and 12; in them avoid the first 5, 8, 14, 25, 9 and 10 ghaṭikās respectively (bhūta-aṣṭa-manu-tattva-aṅka-daśa), the rest being good. CONFLICT: Kaśyapa (next record).','avoid'),
r(A,'tithi','अष्टमी द्वादशी षष्ठी पक्षच्छिद्रास्तु तासु च । मङ्गले सर्वदा त्याज्या न्यूनं हि दश नाडिकाः',821,'Kaśyapa',D,S,'SRM2 p.821 (Kaśyapa): only 8, 12 and 6 are pakṣacchidra, and in auspicious rites always avoid at least 10 nāḍikās of them. CONFLICT with Vasiṣṭha\'s six-tithi list, kept verbatim.','avoid'),
r(A,'tithi','शुभसंस्थे निशानाथे चतुर्थी च चतुर्दशीम् । पौर्णमासीं प्रशंसन्ति केचित्सीमन्तकर्मणि',822,'Kālanirṇaya',D,S,'SRM2 p.822 (Kālanirṇaya): some praise 4, 14 and pūrṇimā for sīmanta when the Moon is well placed; the text says 4 and 14 are of the bright fortnight only. CONFLICT with the riktā/pakṣacchidra ban (p.821).','permit'),
r(A,'vara','पुरुषग्रहवाराः स्युः शुभाः सीमन्तकर्मणि । मध्यौ स्त्रीग्रहवारौ तु वर्जयेत्तु नपुंसकौ',822,'Bṛhaspati',D,S,'SRM2 p.822 (Bṛhaspati): the weekdays of the male planets (Sun, Mars, Jupiter) are good; the female ones (Moon, Venus) are middling; avoid the neuter ones (Mercury, Saturn), per Jyotirnibandha.','prefer'),
r(A,'nakshatra','रोहिण्यैन्दवमादित्यपुष्यहस्तोत्तरात्रयम् । पौष्णं वैष्णवमं चैव सीमन्ते दशकं स्मृतम्',822,'Bṛhaspati',D,S,'SRM2 p.822 (Bṛhaspati): ten nakṣatras for sīmanta: Rohiṇī, Mṛgaśiras, Punarvasu, Puṣya, Hasta, the three Uttarās, Revatī and Śravaṇa.','prefer'),
r(A,'lagna','सीमन्तोन्नयनं कार्यं शुभांशे शुभलग्नके । कुलीरमृगकन्याश्च वर्ज्याः शेषाश्च शोभनाः',822,'Kālavidhāna',D,S,'SRM2 p.822 (Kālavidhāna): in a benefic aṃśa and benefic lagna; avoid Cancer, Leo ("mṛga" glossed as Siṃha) and Virgo. CONFLICT: Bṛhaspati avoids Cancer, Gemini and Virgo (next record).','avoid'),
r(A,'lagna','कुलीरं मिथुनं कन्यां हित्वा शेषाः शुभावहाः',822,'Bṛhaspati',D,S,'SRM2 p.822 (Bṛhaspati): avoid Cancer, Gemini and Virgo; the others are good. CONFLICT (Gemini vs Leo) with Kālavidhāna, kept verbatim.','avoid'),
r(A,'time_of_day','विप्रक्षत्रिययोः कुर्याद्दिवा सीमन्तकर्म तत् । वैश्यशूद्रकयोरेतद्दिवा निश्यपि केचन',822,'Nārada',D,S,'SRM2 p.822 (Nārada): by day for brāhmaṇas and kṣatriyas; some allow night as well for vaiśyas and śūdras.','require'),
r(A,'scope','सकृच्च कृतसंस्काराः सीमन्तेन द्विजस्त्रियः । यं यं गर्भं प्रसूयन्ते स सर्वः संस्कृतो भवेत्',822,'Hārīta',D,S,'SRM2 p.822 (Hārīta): sīmanta is done once (first pregnancy) for dvija women; the text says śūdras repeat it for every pregnancy.','require'),
]
add8.add('B31_ratnamala2_simant',m,X)
