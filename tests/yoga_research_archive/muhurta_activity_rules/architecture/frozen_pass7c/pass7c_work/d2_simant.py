from lib7c import *
from d1_vivah import ram,vvs,VV,VQC
S8='सीमन्तोऽष्टमषष्ठमासि शुभदैः केन्द्रत्रिकोणे खलै'
mc('SIMANTONNAYANA-002',D,'जीवार्कारदिने मृगेज्यनिरृतिश्रोत्रादितिब्रघ्नभैः',5,'MC 5.8',named='सीमन्तोऽष्टमषष्ठमासि')
mc('SIMANTONNAYANA-003',D,'जीवार्कारदिने मृगेज्यनिरृतिश्रोत्रादितिब्रघ्नभैः',5,'MC 5.8',named='सीमन्तोऽष्टमषष्ठमासि',note='later clause "र्लाभारित्रिषु वा ध्रुवान्त्यसदहे लग्ने च पुंभांशके"')
mc('SIMANTONNAYANA-004',D,'रिक्तामार्करसाष्टवर्ज्यतिथिभिर्मासाधिपे पीवरे',5,'MC 5.8',named='सीमन्तोऽष्टमषष्ठमासि')
mc('SIMANTONNAYANA-006-P3C01',D,S8,5,'MC 5.8',named='सीमन्तोऽष्टमषष्ठमासि')
mc('SIMANTONNAYANA-006-P3C02',D,'र्लाभारित्रिषु वा ध्रुवान्त्यसदहे लग्ने च पुंभांशके',5,'MC 5.8',named='सीमन्तोऽष्टमषष्ठमासि',note='"खलै-र्लाभारित्रिषु": malefics in 11/6/3')
unres('SIMANTONNAYANA-005-P3C01 SIMANTONNAYANA-005-P3C02','activity_not_named: re-read MC 5.9 (typed e-text): "स्त्रीणां विधोर्बलमुशन्ति विवाहगर्भसंस्कारयोरितरकर्मसु भर्तुरेव" names marriage and the CLASS "गर्भसंस्कार", not simanta by name; the verse does not say which rites the class contains')
SR='SEEMANTHA'
BS='Raman running head and sentence name the activity ("SEEMANTHA"; "ceremony named Seemantha")'
ram('SIMANTONNAYANA-007-C01',D,'There is another ceremony named Seemantha immediately following Pumsavanam, being performed in the 5th or 7th month.',62,57,BS,ev=SR)
ram('SIMANTONNAYANA-007-C02',D,'This is ordained only in regard to first conceptions.',62,57,BS,ev=SR)
ram('SIMANTONNAYANA-007-C03',D,'If the time-schedule cannot be kept up, it should not be abandoned, but the function must be performed at least before delivery. This is the view of sage Sankha.',62,57,BS,ev=SR)
ram('SIMANTONNAYANA-009',D,'Sunday, Tuesday and Saturday should be avoided. The rest of the week days are good.',62,57,BS,ev=SR)
ram('SIMANTONNAYANA-008',D,'So far as this particular ceremony is concerned, the month ranks first in importance. Hence even if Jupiter and Venus are combust, such a circumstance may be ignored.',63,58,'continuation of the Seemantha paragraph from p.57 ("this particular ceremony"); chapter VIII starts after it',ev=SR)
CTX='caturthe.garbha.māse.sīmanta.unnayanam.'
for i,q in [('SIMANTONNAYANA-014','āpūryamāṇa.pakṣe.yadā.puṃsā.nakṣatreṇa.candramā.yuktaḥ.syāt.'),('SIMANTONNAYANA-015','āpūryamāṇa.pakṣe.yadā.puṃsā.nakṣatreṇa.candramā.yuktaḥ.syāt.'),('SIMANTONNAYANA-016','brāhmaṇyaś.ca.vṛddhā.jīva.patyo.jīva.prajā.yad.yad.upadiśeyus.tat.tat.kuryuḥ.')]:
    dec(i,D,q=q,lc=AGS,kind='VQ',loc='AGS '+('1.14.2' if i!='SIMANTONNAYANA-016' else '1.14.8')+' (GRETIL)',basis='sutra continues khaṇḍa AGS 1.14, whose opening sutra 1.14.1 names the rite ("caturthe.garbha.māse.sīmanta.unnayanam"); the sutra itself does not repeat the name',ev=CTX)
dec('SIMANTONNAYANA-017 SIMANTONNAYANA-018',D,q='sīmantonnayanaṃ prathame garbhe caturthe māsi',lc=APGS,kind='VQ',loc='ĀpGS 14.1 (GRETIL)',basis='sutra names the activity',ev='sīmantonnayanaṃ')
dec('SIMANTONNAYANA-019',D,q='saptame.māsi.prathama.garbhe.sīmanta.unnayanam',lc=SGS,kind='VQ',loc='ŚGS 1.22.1 (GRETIL)',basis='sutra names the activity',ev='sīmanta.unnayanam')
dec('SIMANTONNAYANA-020',C,q='pañcasu.bahiḥ.śālāyām.vivāhe.cūḍā.karaṇa.upanayane.keśa.ante.sīmanta.unnayana.iti',lc=SGS,kind='VQ',loc='ŚGS 1.5.2 (GRETIL)',basis='sutra names the activity in a list of five rites',ev='sīmanta.unnayana')
vvs('SIMANTONNAYANA-021',D,'विहितमथ चतुर्थे मासि षष्ठाष्टमे वा।।',34,20,'25.4','section head and verse name the activity ("सीमन्तोन्नयन संस्कार"; "सीमन्त कर्म")',ev='बहुगुणयुतधस्त्रेऽप्येव सीमन्त कर्म।।४।।')
vvs('SIMANTONNAYANA-022',C,VV,42,28,'27.5','verse names the activity in a list: "विवाहसीमन्तयात्रादिषु मंगलेषु"',conflict=VQC)
DSS='sources/z80512015839_body.txt'
def ds(ids,tag,q,lc,loc,basis,**k):dec(ids,tag,q=q,lc=lc,kind='VQ',loc=loc+' (TransLiteral typed Marathi Dharmasindhu, '+lc+')',basis=basis,**k)
BD='Dharmasindhu Simanta section names the activity: "हा सीमन्तोन्नयनसंस्कार"'
EVS='हा सीमन्तोन्नयनसंस्कार गर्भिणीच्या चौथ्या'
ds('SIMANTONNAYANA-010-P3C01',D,'हा सीमन्तोन्नयनसंस्कार गर्भिणीच्या चौथ्या, आठव्या, सहाव्या पांचव्या अथवा नवव्या महिन्यांत करावा.',DSS,'Dharmasindhu, Simantakala',BD)
ds('SIMANTONNAYANA-010-P3C02',D,'याचा मर्यादा काल पोटांतून गर्भ बाहेर येईपर्यंतचा (गर्भविमोचन) आहे.',DSS,'Dharmasindhu, Simantakala',BD,ev=EVS)
ds('SIMANTONNAYANA-010-P3C03',D,'हा सीमन्तोन्नयनसंस्कार केल्यावांचून जर स्त्री बाळंत होईल तर तिला हातांत पुत्र घेऊन यथाविधि संस्कार करण्याची योग्यता येते.',DSS,'Dharmasindhu, Simantakala',BD)
ds('SIMANTONNAYANA-011-P4C01',D,'या संस्कारासाठीं पक्ष तिथि, वार व नक्षत्रें--जीं पुंसवनासाठीं (मागें) सांगितलीं तीच प्रशस्त होत.',DSS,'Dharmasindhu, Simantakala',BD+'; text-stated cross-reference to its Pumsavana section',ev=EVS)
ds('SIMANTONNAYANA-011-P4C02',D,'क्वचित् जागीं कृष्णपक्षांतल्या दशमीपर्यंतही घेण्यास सांगितलें आहे.',DSS,'Dharmasindhu, Simantakala',BD,ev=EVS)
ds('SIMANTONNAYANA-011-P4C03',D,'षष्ठी, अष्टमी, द्वादशी, चतुर्दशी व पौर्णिमा या तिथि अडचणीच्या वेळीं घ्याव्या.',DSS,'Dharmasindhu, Simantakala',BD,ev=EVS)
ds('SIMANTONNAYANA-011-P4C04',D,'षष्ठी, अष्टमी आणि द्वादशी या तिथि अनुक्रमें ८,१४ व १० घटका वर्ज्य करुन घ्याव्या.',DSS,'Dharmasindhu, Simantakala',BD,ev=EVS)
ds('SIMANTONNAYANA-011-P4C05',D,'पुरुषनक्षत्रें जर न मिळतील, तर रोहिणी, रेवती व तीन उत्तरा-हीं नक्षत्रें घ्यावींत.',DSS,'Dharmasindhu, Simantakala',BD,ev=EVS)
ds('SIMANTONNAYANA-011-P4C06',D,'उक्त नक्षत्रांचा पहिला व चौथा असे दोन पाद सोडून मधले दोन पाद घेण्यास सांगितले आहे.',DSS,'Dharmasindhu, Simantakala',BD,ev=EVS)
dec('SIMANTONNAYANA-012',D,q='एवं निर्णीते सीमन्तोन्नयनमुहूर्ते शुक्रास्तादिदोषविचारो नास्ति, नियतमासविहितत्वात् ।',lc=TR,kind='TRANSCRIBED',loc='Piyushadhara on MC 5.8, printed p.234 (sources/pass2/piyushadhara_text.pdf pdf 288, page image)',basis='commentary names the activity: "सीमन्तोन्नयनमुहूर्ते"',ev='सीमन्तोन्नयनमुहूर्ते',
    conflict='RULE: the same commentary goes on: "यत्र तु सीमन्तादौ चतुर्थषष्ठाष्टममासरूपं कालत्रय विधानं तत्र शुक्रास्तादिदोषरहितः कालो ग्राह्यः सम्भवात्" — for simanta, which has three allowed months, a time free of Venus-combustion etc. is to be taken where possible; no fault only when family custom fixes one time ("कुलाचारवशात्…नियत एव कालो…तदा न दोषः"). The record states combustion is simply not a defect for simanta; the text restricts that.')
