"""Pass6 batch7: Viramitrodaya Samskara Prakasha, simantonnayana timing, printed pp.173-175, read from page images (T)."""
L='sources/pass6/scan_checks/transcriptions_pass6.txt'
SRC={'VMO':dict(source_work='Viramitrodaya, Samskara Prakasha (Mitra Mishra)',source_class='nibandha',text_type='dharmashastra_nibandha',status='T',
  edition='IA item viramitrodaya (12 vols), file viramitrodaya_02 = Samskara Prakasha (Chowkhamba print; editor/year not read); printed pp.173-175',url='https://archive.org/details/viramitrodaya',witness='viramitrodaya_samskaraprakasha_ia',local_copy=L)}
SI='simantonnayana'
QA=lambda a:{'quoted_authority':a}
EV=[
 ('W1',SI,'masa','Simanta in months 3 to 10 of pregnancy, according to capacity; if an earlier month is impossible, in the following one (author\'s statement).','VMO','p.173','पूर्वपूर्वासंभवे उत्तरोत्तरे मासि कार्यम्'),
 ('W2',SI,'masa','Laugakshi (quoted): in the 3rd month.','VMO','p.173','तृतीये गर्भमासे सीमन्तं कारयेदिति',QA('Laugakshi')),
 ('W3',SI,'masa','Baijavapa (quoted): in the 4th, 5th or 6th.','VMO','p.173','सीमन्तोन्नयनं चतुर्थे पञ्चमे षष्ठे वाऽपीति',QA('Baijavapa')),
 ('W4',SI,'masa','Jyotir-Vasishtha (quoted): in the 4th, 7th, 6th or 8th month.','VMO','p.173','चतुर्थे सप्तमे मासि षष्ठे वाऽप्यथवाऽष्टमे',QA('Jyotir-Vasishtha')),
 ('W5',SI,'sequence','Baudhayana (quoted): nandimukha etc. in the 4th, 5th or 6th month for a first pregnancy.','VMO','p.173','कुर्यान्नान्दीमुखादिकम्',QA('Baudhayana')),
 ('W6',SI,'calendar_recording','The month (of pregnancy) here is solar or savana; of these, the solar month (is taken).','VMO','p.174','मासश्चात्र सौरः सावनो वा । तत्र सौरः'),
 ('W7',SI,'calendar_recording','Kalavidhana (quoted): in the 4th, 6th or 8th month reckoned by the solar month, first pregnancy; Vishnubali in the 8th.','VMO','p.174','सौरेण गर्भे प्रथमे विधेयम्',QA('Kalavidhana')),
 ('W8',SI,'calendar_recording','Barhaspatya (quoted): by the solar month only, 4th, 6th or 8th.','VMO','p.174','सौरेणैव चतुर्थे स्यान्मासे षष्ठाष्टमेऽपि वा',QA('Barhaspatya')),
 ('W9',SI,'paksha','Brihaspati (quoted): bright fortnight auspicious; in the dark fortnight except the last three days.','VMO','p.174','पूर्वपक्षः शुभः प्रोक्तः कृष्णे चान्त्यत्रिकं विना',QA('Brihaspati')),
 ('W10',SI,'tithi','Brihaspati (quoted): all tithis except pakshachhidra, rikta and amavasya; 14th and 4th sometimes auspicious.','VMO','p.175','पक्षच्छिद्रां च रिक्तां च विना पञ्चदशी शुभाः',QA('Brihaspati')),
 ('W11',SI,'tithi','Kalanirnaya (quoted): some praise 4th, 14th and purnima when the Moon is well placed (attributed alternative).','VMO','p.175','पौर्णमासीं प्रशंसन्ति केचित् सीमन्तकर्मणि',QA('Kalanirnaya')),
 ('W12',SI,'tithi','Nrsimha (quoted): always avoid rikta, 8th and 6th.','VMO','p.175','वर्ज्या रिक्ताऽष्टमी षष्ठी सीमन्तोन्नयने सदा',QA('Nrsimha')),
 ('W13',SI,'tara_bala','Nrsimha (quoted): avoid night(?), Moon in 8th, and the naidhana, tri-janma, vipat and ari stars.','VMO','p.175','रात्रिश्चन्द्रोऽष्टमो नाशत्रिजन्मविपदारयः',QA('Nrsimha')),
 ('W14',SI,'time_of_day','Narada (quoted), on the prohibition of night: for Brahmins and Kshatriyas by day; for Vaishyas and Shudras some allow night as well (varna-scoped; attributed alternative).','VMO','p.175','विप्रक्षत्रिययोः कुर्याद्दिवा सीमन्तकर्म तत्',QA('Narada')),
 ('W15',SI,'vara','Vyasa (quoted): male-planet days (Sun, Tue, Thu) auspicious, female (Mon, Fri) middling, avoid neuter (Sat, Wed).','VMO','p.175','पुरुषग्रहवाराः स्युः शुभाः सीमन्तकर्मणि',QA('Vyasa')),
]
EDGES=[(['W1'],['W2','W3','W4'],'Viramitrodaya simanta month','later_month_if_earlier_impossible_source_local','Author\'s fallback ordering over months 3-10; not a ranking of the quoted authorities.')]
