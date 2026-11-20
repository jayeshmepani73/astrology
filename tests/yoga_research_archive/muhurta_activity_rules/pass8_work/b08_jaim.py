import add8
from gsb import *
from gs_sweep_kw import KW
g=G('Jaiminiya Grhyasutra','sources/pass5/sa_jaiminIyagRhyasUtra.txt','Jaiminiya Grhyasutra');r=g.r
X=[r('pumsavana','masa','JaimGS_1.5',D,'"puṃsavanaṃ" named','JaimGS 1.5: pumsavana in the third month.','require',part='puṃsavanaṃ tṛtīyo māsy'),
r('jatakarma','event_relative_day','JaimGS_1.8',D,'"jātakarma" named','JaimGS 1.8: jātakarma when the boy is born, before suckling.','require',part='kumāre jāte jātakarma prākstanaprāśanā'),
r('annaprashana','paksha','JaimGS_1.10',D,'"prāśanakarma" (first feeding) named','JaimGS 1.10: the feeding rite in the bright fortnight on an auspicious nakshatra; no month stated.','require',part="athātaḥ prāśanakarma pūrvapakkṣe puṇye nakṣatre"),
r('annaprashana','nakshatra','JaimGS_1.10',D,'"prāśanakarma" named','JaimGS 1.10: on an auspicious ("puṇya") nakshatra; not listed.','require',part="athātaḥ prāśanakarma pūrvapakkṣe puṇye nakṣatre",pass8_note='"puṇya nakṣatra" undefined in JaimGS'),
r('mundan_chudakarana','age','JaimGS_1.11',D,'"jaṭāḥ kurvīta" (arranging the locks = cūḍākaraṇa) named','JaimGS 1.11: in the third year, or the third from conception per some.','require',part='tṛtīye saṃvatsare jaṭāḥ kurvīta garbhatṛtīya ityeka'),
r('mundan_chudakarana','ayana','JaimGS_1.11',D,'same sentence','JaimGS 1.11: northern course, bright fortnight, auspicious nakshatra.','require',part="udagayane pūrvapakṣe puṇye nakṣatre"),
r('mundan_chudakarana','paksha','JaimGS_1.11',D,'same sentence','JaimGS 1.11: bright fortnight.','require',part="udagayane pūrvapakṣe puṇye nakṣatre"),
r('mundan_chudakarana','nakshatra','JaimGS_1.11',D,'same sentence','JaimGS 1.11: auspicious nakshatra (undefined).','require',part="udagayane pūrvapakṣe puṇye nakṣatre"),
r('mundan_chudakarana','time_of_day','JaimGS_1.11',D,'same sentence','JaimGS 1.11: after the svastivācana the fire is brought in the afternoon ("aparāhne").','require',part="brāhmaṇānsvastivācyāparāhne 'gnaṃ praṇayitvā"),
r('upanayana','age','JaimGS_1.12',D,'"upanayīta" named','JaimGS 1.12: Brahmin in the seventh (year); fifth for brahmavarcas, ninth for long life; Kshatriya eleventh, Vaishya twelfth; not beyond the sixteenth.','require',part='saptame brāhmaṇāmupanayīta pañcame brahmavarcasakāmaṃ navame tvāyuṣkāmamekādaśe kkṣatriyaṃ dvādaśe vaiśyaṃ'),
r('upanayana','age','JaimGS_1.12',D,'upanayana limit','JaimGS 1.12: not beyond the sixteenth (he becomes like a vṛṣala).','avoid',part='nāti ṣoḍaśamupanayīta'),
r('upakarma','tithi','JaimGS_1.14',D,'"upākaraṇaṃ" named','JaimGS 1.14: upakarana on the Shravana (full moon) or on the Praushthapada (full moon) with Hasta.','require',part='śravaṇyāmupākaraṇaṃ prauṣṭhapadyāṃ vā hastena'),
r('upakarma','nakshatra','JaimGS_1.14',D,'"upākaraṇaṃ" named','JaimGS 1.14: with Hasta (for the Praushthapada option).','permit',part='śravaṇyāmupākaraṇaṃ prauṣṭhapadyāṃ vā hastena'),
r('keshanta','age','JaimGS_1.18',D,'"godānakaraṇaṃ … keśāntakaraṇam" named','JaimGS 1.18: godāna in the sixteenth (year), called keshanta.','require',part='ṣoḍaśe godānakaraṇaṃ tatkeśāntakaraṇamityācakṣate'),
r('samavartana','nakshatra','JaimGS_1.19',D,'"snāsyan" (the graduation bath) named','JaimGS 1.19: he should bathe on Rohini, Mrigashira, Tishya, Hasta, Anuradha or Shravana, each with a stated purpose (Rohini: Prajāpati\'s star, for offspring; etc.).','require',part='rohiṇyāṃ srāyātprajāpatervā etannakṣatraṃ',context_quote='śravaṇe snāyādviṣṇorvā etannakṣatraṃ'),
r('vivah','event_relative_day','JaimGS_1.22',D,'post-marriage observances','JaimGS 1.22: three nights without salt/pungent food, continent, sleeping on the ground; after three nights union at night.','require',part='trirātramakṣārālavaṇāśinau brahmacāriṇāvadhaḥ saṃveśināvasaṃvartamānau saha śayātām'),
r('garbhadhana','event_relative_day','JaimGS_1.22',C,'consummation rite after marriage','JaimGS 1.22: union after three nights, at night; (later in 1.22) the same in each season ("ṛtāvṛtāv").','require',part='ūrdhvaṃ trirātrātsaṃbhavo niśāyāṃ'),
r('garbhadhana','time_of_day','JaimGS_1.22',C,'consummation rite','JaimGS 1.22: lying together after midnight ("ūrdhvamardharātrātsaṃveśanaṃ").','require',part='ūrdhvamardharātrātsaṃveśanaṃ'),
r('vivah','sequence','JaimGS_1.20',C,'"jāyāṃ vindet" after the snāna','JaimGS 1.20: having bathed (samāvartana), with parents\' leave, he finds a wife.','require',part='tābhyāmanujñāto jāyāṃ vindet')]
NF=[g.nf(a,KW[a]) for a in ['karnavedha','vidyarambha','sagai_vagdana','chhathi_shashthi_puja','griha_pravesh_new','griha_pravesh_old','nishkramana','travel']]
add8.add('B08_jaiminiya',g.M,X,nf=NF)
