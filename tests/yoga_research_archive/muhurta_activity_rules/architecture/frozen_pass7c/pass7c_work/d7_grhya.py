from lib7c import *
from d1_vivah import AG, SG
def g(i,tag,q,lc,loc,basis,ev,note=None):dec(i,tag,q=q,lc=lc,kind='VQ',loc=loc+' (GRETIL typed e-text)',basis=basis,ev=ev,note=note)
K='sutra sequence (khaṇḍa) names the rite: "%s"'
for i in ['PUMSAVANA-014','PUMSAVANA-015']:
    g(i,D,'yady.na.adhīyāt.tṛtīye.garbha.māse.tiṣyeṇa.upoṣitāyāḥ',AGS,'AGS 1.13.2',K%'upaniṣadi.garbha.lambhanam.puṃsavanam (1.13.1); puṃsavanam.puṃsavanam (1.13.3)','upaniṣadi.garbha.lambhanam.puṃsavanam.anavalobhanam.ca')
g('JATAKARMA-005',D,'kumāram.jātam.purā.anyair.ālambhāt.sarpir.madhunī.hiraṇya.nikāṣam.hiraṇyena.prāśayet',AGS,'AGS 1.15.1','sutra names the newborn and the birth-feeding rite ("kumāram.jātam … prāśayet"); the word jātakarma is not used','kumāram.jātam')
g('NAMKARANA-010',D,'catur.akṣaram.vā./',AGS,'AGS 1.15.5',K%'nāma.ca.asmai.dadyur (1.15.4)','nāma.ca.asmai.dadyur')
g('ANNAPRASHANA-013',D,'āvṛtā.eva.kumāryai./ (AsvGS_1.16-6)',AGS,'AGS 1.16.6',K%'ṣaṣṭhe.māsy.anna.prāśanam (1.16.1)','ṣaṣṭhe.māsy.anna.prāśanam')
for i in ['MUNDAN_CHUDAKARANA-010','MUNDAN_CHUDAKARANA-011','MUNDAN_CHUDAKARANA-012','UPANAYANA-010','UPANAYANA-011','UPANAYANA-012','KESHANTA-003','KESHANTA-004','KESHANTA-005']:
    g(i,C,AG,AGS,'AGS 1.4.1','sutra names the activity in a list of four rites: "caula.karma.upanayana.godāna.vivāhāḥ"','caula.karma.upanayana.godāna.vivāhāḥ',note='godāna = keśānta' if i.startswith('KESH') else None)
g('MUNDAN_CHUDAKARANA-014',D,'yathā.kula.dharmam.keśa.veśān.kārayet./',AGS,'AGS 1.17.18',K%'tṛjīye.varṣe.caulam (1.17.1)','tṛjīye.varṣe.caulam',note='e-text spells "tṛjīye" (for tṛtīye)')
g('KESHANTA-006',D,'etena.go.dānam./ (AsvGS_1.18-1) ṣoḍaśe.varṣe./',AGS,'AGS 1.18.1–2','sutra names godāna (= keśānta, first shaving of the beard, 1.18.3 "śmaśru")','etena.go.dānam')
g('UPANAYANA-013',D,'garbha.aṣṭame.vā./',AGS,'AGS 1.19.2',K%'aṣṭame.varṣe.brāhmaṇam.upanayet (1.19.1)','aṣṭame.varṣe.brāhmaṇam.upanayet')
g('UPANAYANA-014',D,'samanvārabdhe.hutvā.uttarato.agneḥ.prān.mukha.ācāryo.avatiṣṭhate',AGS,'AGS 1.20.2','the upanayana procedure begun in 1.19.1 ("upanayet") continues; 1.20 does not repeat the name','aṣṭame.varṣe.brāhmaṇam.upanayet')
g('UPANAYANA-015',D,'purastāt.pratyan.mukha.itaraḥ./ (AsvGS_1.20-3)',AGS,'AGS 1.20.3','the upanayana procedure begun in 1.19.1 ("upanayet") continues; 1.20 does not repeat the name','aṣṭame.varṣe.brāhmaṇam.upanayet')
for i in ['MUNDAN_CHUDAKARANA-018','UPANAYANA-016','KESHANTA-009']:
    g(i,C,SG,SGS,'ŚGS 1.5.2','sutra names the activity in a list of five rites','pañcasu.bahiḥ.śālāyām')
g('NAMKARANA-012',D,'tadrahasyaṃ bhavati // ĀpGs_15.3 //',APGS,'ĀpGS 15.3',K%'nakṣatranāma ca nirdiśati (15.2)','nakṣatranāma ca nirdiśati')
g('NAMKARANA-013',D,"daśamyāmutthitāyāṃ snātāyāṃ putrasya nāma dadhāti pitā māteti",APGS,'ĀpGS 15.8','sutra names the naming: "putrasya nāma dadhāti"','putrasya nāma dadhāti')
g('ANNAPRASHANA-014',D,"janmano 'dhi ṣaṣṭhe māsi brāhmaṇān bhojayitvā'śiṣo vācayitvā dadhi madhu ghṛtamodanamiti saṃsṛjyottarairmantraiḥ kumāraṃ prāśayet",APGS,'ĀpGS 16.1','sutra names the first feeding of the child ("… odanam … kumāraṃ prāśayet"); the compound annaprāśana is not used','kumāraṃ prāśayet')
g('MUNDAN_CHUDAKARANA-015',D,"janmano 'dhi tṛtīye varṣe caulaṃ punarvasvoḥ",APGS,'ĀpGS 16.3','sutra names the activity: "caulaṃ"','caulaṃ punarvasvoḥ')
g('MUNDAN_CHUDAKARANA-017',D,'keśān vinīya yatharṣi śikhā nidadhāti // ĀpGs_16.6 //',APGS,'ĀpGS 16.6–7',K%"caulaṃ (16.3)",'yathā vaiṣāṃ kuladharmaḥ syāt',note='16.7 "yathā vaiṣāṃ kuladharmaḥ syāt"')
for i in ['KESHANTA-007','KESHANTA-008']:
    g(i,D,'evaṃ godānamanyasminnapi nakṣatre ṣoḍaśe varṣe',APGS,'ĀpGS 16.12','sutra names godāna (= keśānta)','evaṃ godānam')
g('BHOOMI_PUJAN_SHILANYAS-007',D,'dakṣiṇāpratyakpravaṇamagarāvakāśamuddhatya',APGS,'ĀpGS 17.1','sutra names the house site ("agarāvakāśam", typed e-text spelling) at the start of the house-building rite','agarāvakāśamuddhatya')
g('VASTU_SHANTI-004',RR,"triḥ pradakṣiṇamantarato 'gāraṃ niveśanaṃ vā pariṣicya brāhmaṇān bhojayed",APGS,'ĀpGS 17.13','the sprinkling closes the house-building and entry rite of ĀpGS 17; vāstu-śānti as such is not named',"'gāraṃ niveśanaṃ vā pariṣicya")
g('JATAKARMA-006',D,'prāṅ nābhivardhanāt puṃso jātakarma vidhīyate',MANU,'Manu 2.29','verse names the activity: "jātakarma"','jātakarma vidhīyate')
g('MUNDAN_CHUDAKARANA-019',D,"cūḍākarma dvijātīnāṃ sarveṣām eva dharmataḥ prathame 'bde tṛtīye vā",MANU,'Manu 2.35','verse names the activity: "cūḍākarma"','cūḍākarma')
for i,q in [('UPANAYANA-017',"garbhāṣṭame 'bde kurvīta brāhmaṇasyopanāyanam"),('UPANAYANA-018',"garbhād ekādaśe rājño"),('UPANAYANA-019','garbhāt tu dvādaśe viśaḥ')]:
    g(i,D,"garbhāṣṭame 'bde kurvīta brāhmaṇasyopanāyanam garbhād ekādaśe rājño garbhāt tu dvādaśe viśaḥ",MANU,'Manu 2.36','verse names the activity: "upanāyanam"','brāhmaṇasyopanāyanam')
g('UPANAYANA-020',D,'garbha.ādiḥ saṃkhyā varṣāṇām / tad.aṣṭameṣu brāhmaṇam(upanayīta',BDHS,'BDhS 1.2.3.7','sutra names the activity: "upanayīta"','brāhmaṇam(upanayīta',note='1.2.3.8–9 continue ("try.adhikeṣu rājanyam", "eka.adhikeṣu vaiśyam")')
for i in ['UPANAYANA-021','UPANAYANA-022','UPANAYANA-023']:
    g(i,D,'vasanto grīṣmaḥ śarad ity ṛtavo varṇa.ānupūrvyeṇa',BDHS,'BDhS 1.2.3.10','sutra continues the upanayana rule of 1.2.3.7 ("upanayīta") within the same section','brāhmaṇam(upanayīta')
BG='sources/pass2/brhadaranyaka.txt'
CB='BAU 6.4 conception section; the act is named "garbhaṃ dadhāmi" (6.4.21–22)'
g('GARBHADHANA-006',D,'atha yasya jāyām ārtavaṃ vindet tryahaṃ kaṃse na pibet | ahatavāsāḥ | naināṃ vṛṣalo na vṛṣaly apahanyāt | trirātrānta āplutya vrīhīn avaghātayet',BAU,'BAU 6.4.13',CB,'garbhaṃ dadhāmi')
g('GARBHADHANA-007',D,'athābhiprātar eva sthālīpākāvṛtājyaṃ ceṣṭitvā sthālīpākasyopaghātaṃ juhoty',BAU,'BAU 6.4.19',CB,'garbhaṃ dadhāmi')
g('JATAKARMA-007',D,"jāte 'gnim upasamādhāyāṅka ādhāya kaṃse pṛṣadājyaṃ saṃnīya pṛṣadājyasyopaghātaṃ juhoti",BAU,'BAU 6.4.24','sentence names the occasion: "jāte" (on birth)',"jāte 'gnim")
g('JATAKARMA-008',D,'athāsya dakṣiṇaṃ karṇam abhinidhāya vāg vāg iti triḥ',BAU,'BAU 6.4.25','birth-rite sequence opened by 6.4.24 "jāte"',"jāte 'gnim upasamādhāyāṅka ādhāya")
