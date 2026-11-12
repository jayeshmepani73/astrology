from lib7c import *
mc('VIVAH-002',D,'रिक्ताऽमारहिततिथौ शुभेऽह्नि वैश्व',6,'MC 6.55',named='शुभो विवाहः')
mc('VIVAH-004',D,'ज्येष्ठापौष्णभसार्पभान्त्यघटिकायुग्मं च मूलाश्विनी',6,'MC 6.43',note='record summarises defects across 6.43–110; quote covers the first (gandanta) clause only')
mc('VIVAH-005',D,'वर्ज्याः शुभेऽथो विषनाडिका ध्रुवाः',6,'MC 6.51')
mc('VIVAH-006',D,'नश्यन्ति विद्गुरुसितेष्विह केन्द्रकोणे',6,'MC 6.89')
mc('VIVAH-007',D,'बुधे चाभिजित्स्यात्',6,'MC 6.54',note='6.54 ends "मुहूर्ता निषिद्धाः"')
mc('VIVAH-009',GA,'गोधूलिः सा मुनिभिरुदिता सर्वकार्येषु शस्ता',6,'MC 6.100',basis='verse states its own scope "सर्वकार्येषु" (all acts); 6.101 also "सकलशुभे कार्यादौ"; it stands in the vivaha chapter but is not limited to marriage by the text',ev='सर्वकार्येषु शस्ता')
mc('VIVAH-003-C01',D,'लग्नाच्चन्द्रान्मदनभवनगे खेटे न स्यादिह परिणयनम्',6,'MC 6.67',named='न स्यादिह परिणयनम्')
mc('VIVAH-003-C02',D,'मृतौ ग्लौर्लग्नेट्शुभाराश्च',6,'MC 6.86',note='exception 6.88 "भौमेऽस्ते रिपुनीचगे नहि भवेद्भौमोऽष्टमो दोषकृ"')
mc('VIVAH-003-C03',D,'लग्नेट् कविर्ग्लौश्च रिपौ',6,'MC 6.86')
mc('VIVAH-003-C04-P4C01',D,'कविर्ग्लौश्च रिपौ मृतौ ग्लौर्',6,'MC 6.86')
mc('VIVAH-003-C04-P4C02',D,'लग्नेट् कविर्ग्लौश्च रिपौ मृतौ ग्लौर्लग्नेट्',6,'MC 6.86')
mc('VIVAH-008-P3C01',D,'उपग्रहर्क्षं कुरुबाह्लिकेषु',6,'MC 6.69')
mc('VIVAH-008-P3C02',D,'कलिङ्गवङ्गेषु च पातितं भम्',6,'MC 6.69')
mc('VIVAH-008-P3C03',D,'सौराष्ट्रशाल्वेषु च लत्तितं मं',6,'MC 6.69')
mc('VIVAH-008-P3C04',D,'त्यजेत्तु विद्धं किल सर्व देशे',6,'MC 6.69')
AG='udag.ayana.āpūryamāṇa.pakṣe.kalyāṇe.nakṣatre.caula.karma.upanayana.godāna.vivāhāḥ'
for i in 'VIVAH-016 VIVAH-017 VIVAH-018'.split():
    dec(i,C,q=AG,lc=AGS,kind='VQ',loc='AGS 1.4.1 (GRETIL typed e-text)',basis='sutra names the activity in a list of four rites: "caula.karma.upanayana.godāna.vivāhāḥ"',ev='vivāhāḥ')
dec('VIVAH-020',D,q='atha.khalu.ucca.avacā.jana.pada.dharmā.grāma.dharmāś.ca.tān.vivāhe.pratīyāt',lc=AGS,kind='VQ',loc='AGS 1.7.1 (GRETIL)',basis='sutra names the activity: "tān.vivāhe.pratīyāt"',ev='vivāhe')
SG='pañcasu.bahiḥ.śālāyām.vivāhe.cūḍā.karaṇa.upanayane.keśa.ante.sīmanta.unnayana.iti'
dec('VIVAH-021',C,q=SG,lc=SGS,kind='VQ',loc='ŚGS 1.5.2 (GRETIL)',basis='sutra names the activity in a list of five rites',ev='vivāhe')
def ram(ids,tag,q,pdf,pr,basis,ev=None,**k):
    dec(ids,tag,q=q,lc=TR,kind='TRANSCRIBED',loc='Raman, Muhurtha 1948, printed p.%s (sources/raman.pdf pdf %s, page image)'%(pr,pdf),basis=basis,ev=ev,**k)
HM='TIME FOR MARRIAGE'
B='Raman section/running head names the activity: "TIME FOR MARRIAGE" (printed p.101; text continues on p.102)'
ram('VIVAH-013',D,'The following yogas should be rejected: Vyatipata, Dhruva, Mrityu, Ganda, Vajra, Sula, Vishkambha, Atiganda, Vyaghata, and Parigha.',95,102,B,ev=HM)
ram('VIVAH-011-C01',D,'from the 11th day (dark half) to New Moon',94,101,B,ev=HM)
ram('VIVAH-011-C02',D,'Riktha Thithis',94,101,B,ev=HM)
ram('VIVAH-011-C03',D,'8th, 12th, and 6th, should be rejected.',94,101,B,ev=HM)
ram('VIVAH-011-C04',D,'The best lunar days are the 2nd, 3rd, 5th, 7th, 10th, 11th and 13th (of the bright half).',94,101,B,ev=HM)
ram('VIVAH-012-C01',D,'Monday, Wednesday, Thursday and Friday are the best.',94,101,B,ev=HM)
ram('VIVAH-012-C02',D,'Sunday and Saturday are',94,'101–102',B+'; sentence ends "middling." on p.102',ev=HM)
ram('VIVAH-012-C03',D,'And Tuesday should be invariably rejected.',95,102,B,ev=HM)
ram('VIVAH-010-P3C01',D,'The Lunar months of Magha, Phalguna, Vaisakha and Jyeshta are good. Kartika and Margasira are ordinary.',94,101,B,ev=HM)
ram('VIVAH-010-P3C02',D,'Some sages opine that marriages can be celebrated in Pushya and Chaitra provided the Sun is in Capricorn and Aries respectively.',94,101,'sentence names marriage ("marriages can be celebrated"); Pushya = Pausha month',ev='marriages can be celebrated')
ram('VIVAH-010-P3C03',D,'Some sages opine that marriages can be celebrated in Pushya and Chaitra provided the Sun is in Capricorn and Aries respectively.',94,101,'sentence names marriage ("marriages can be celebrated")',ev='marriages can be celebrated')
ram('VIVAH-010-P3C04',D,'a Tamilian would not mind marriage being performed in the lunar month of Ashadha (provided the Sun has not entered Cancer).',94,101,'sentence names marriage',ev='marriage being performed')
ram('VIVAH-010-P3C05',D,'But strong objection is taken to this by people living in Andhra and Karnataka.',94,101,B+'; "this" = Ashadha marriage in the preceding sentence',ev=HM)
ram('VIVAH-023 VIVAH-024',C,'In marriage and Upanayanam, Roga and Mrityu panchka should be avoided.',26,21,'sentence names the activity with one other ("In marriage and Upanayanam")',note='the remainder numbers (Roga 8, Mrityu 1) are not on p.21; only the activity mapping is')
ram('VIVAH-025',C,'But it is inauspicious for war, sexual union, shaving, taking medical treatment, travel and marriage.',27,22,'sentence names the activity in a list; the preceding sentence lists "nuptials" as favourable (ambiguity kept as in the record)',ev='But in regard to nuptials, sacrifices, first feeding, agriculture, upanayanam, coronation, buying lands, learning the alphabet, Janma Nakshatra is favourable without exception.')
VV='शुभं त्वनिष्टं सततं विवाहसीमन्तयात्रादिषु मंगलेषु।।५।।'
def vvs(ids,tag,q,pdf,pr,loc,basis,**k):
    dec(ids,tag,q=q,lc=TR,kind='TRANSCRIBED',loc='Vriddha Vasishtha Samhita (Raina vol.2) %s, printed p.%s (sources/pass2/vasishtha2.pdf pdf %s, page image)'%(loc,pr,pdf),basis=basis,**k)
VQC='QUOTE: existing record quote "निन्द्यं" is NOT on the cited page; the verse reads "शुभं त्वनिष्टं सततं" (अनिष्टं, "inauspicious"); the sense (birth star inauspicious) agrees with the record, the quoted word does not'
vvs('VIVAH-022',C,VV,42,28,'27.5','verse names the activity in a list: "विवाहसीमन्तयात्रादिषु मंगलेषु"',conflict=VQC)
