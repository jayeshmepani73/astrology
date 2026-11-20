import add8
from gsb import *
from gs_sweep_kw import KW
g=G('Manava Grhyasutra','sources/pass5/sa_mAnavagRhyasUtra-maitrAyaNIyamAnavagRhyasUtra.txt','Manava Grhyasutra');r=g.r;q=g.q
R='related_rite_context_not_activity_named'
X=[r('upakarma','nakshatra','ManGS_1,4.1',D,'"upākurute" named','ManGS 1.4.1: in the rains, under Shravana, he begins the Veda study (upākarma).','require',part='varṣāsu śravaṇena svādhyāyānupākurute'),
r('upakarma','ritu','ManGS_1,4.1',D,'as above','ManGS 1.4.1: in the rainy season.','require',part='varṣāsu śravaṇena svādhyāyānupākurute'),
r('upakarma','day_count','ManGS_1,4.7',C,'term length after upākarma','ManGS 1.4.7: after studying four and a half (or five and a half) months he ends the term (utsarga).','other'),
r('upakarma','day_count','ManGS_1,4.17',D,'"upākṛtya" named','ManGS 1.4.17: after upākarma and utsarga, (no study) for three days; some say five nights.','require'),
r('vivah','event_relative_day','ManGS_1,14.14',D,'post-marriage continence (marriage section)','ManGS 1.14.14: the couple keep continence for a year, twelve nights, three nights, or one night.','require'),
r('simantonnayana','masa','ManGS_1,15.1',D,'"sīmantaṃ karoti" named','ManGS 1.15.1: "in the third month of pregnancy, having fetched the araṇis, in the sixth or eighth (month)" … he parts her hair. Reading of the month clause is W.','require',part="tṛtīye garbhamāse araṇī āhṛtya ṣaṣṭhe 'ṣṭhame vā",pass8_note='W: which act the third month governs (fetching araṇis) vs. sīmanta in 6th/8th is my reading'),
r('jatakarma','event_relative_day','ManGS_1,17.1',D,'birth rite opening','ManGS 1.17.1: when a son is born he gives a boon (gift).','require',part='putre jāte varaṃ dadāti'),
r('namkarana','event_relative_day','ManGS_1,18.1',D,'"putrasya nāma dadhyād" named','ManGS 1.18.1: on the tenth night he should give the son his name.','require',part='daśamyāṃ rātryāṃ putrasya nāma dadhyād'),
r('nishkramana','age','ManGS_1,19.2',D,'1.19.1 "athādityadarśanam" (showing the sun = going-out rite)','ManGS 1.19.1–2: the sun-viewing rite in the fourth month.','require',context_quote='athādityadarśanam'),
r('annaprashana','age','ManGS_1,20.2',D,'1.20.1 "athānnaprāśanam"','ManGS 1.20.2: first feeding in the fifth or sixth month.','require',part='pañcame ṣaṣṭhe vā māsi',context_quote='athānnaprāśanam'),
r('mundan_chudakarana','age','ManGS_1,21.1',D,'"cūḍāḥ kārayet" named','ManGS 1.21.1: when most of the third year has passed.','require',part='tṛtīyasya varṣasya bhūyiṣṭe gate cūḍāḥ kārayet'),
r('mundan_chudakarana','ayana','ManGS_1,21.1',D,'as above','ManGS 1.21.1: in the northern course.','require',part="udagayane jyautsne puṇye nakṣatre 'nyatra navābhyām"),
r('mundan_chudakarana','paksha','ManGS_1,21.1',D,'as above','ManGS 1.21.1: in the bright fortnight ("jyautsne").','require',part="udagayane jyautsne puṇye nakṣatre 'nyatra navābhyām"),
r('mundan_chudakarana','nakshatra','ManGS_1,21.1',D,'as above','ManGS 1.21.1: on an auspicious nakshatra, other than the "two nine" (navābhyām; meaning W — perhaps the 9th tithis).','require',part="udagayane jyautsne puṇye nakṣatre 'nyatra navābhyām"),
r('keshanta','age','ManGS_1,21.13',D,'"godānam" named','ManGS 1.21.13: by the same procedure, godāna in the sixteenth year.','require',part='ṣoḍaśe varṣe godānam'),
r('upanayana','age','ManGS_1,22.1',D,'"upāyanam" (= upanayana) named','ManGS 1.22.1: upanayana in the seventh or ninth (year).','require',part='saptame navame vopāyanam'),
r('samavartana','day_count','ManGS_1,2.6',C,'"snātvā" (the bath) after studentship','ManGS 1.2.6: having kept brahmacarya for 12, 24, 36 or 48 years, he bathes and gains all.','other',part='dvādaśacaturviṃśatiṃ ṣaṭtriśatamaṣṭācatvāriṃ śataṃ vā varṣāṇi'),
r('chhathi_shashthi_puja','paksha','ManGS_2,13.2',R,'"ṣaṣṭhīkalpa" (worship of the goddess Ṣaṣṭhī for wealth; not the 6th-day birth rite)','ManGS 2.13.1–8: the Ṣaṣṭhī rite: on the bright-fortnight fifth he eats havis and keeps vows; next day; at sunset offerings to Ṣaṣṭhī; kept for six months or three fortnights each side.','require',context_quote='athātaḥ ṣaṣṭhīkalpaṃ vyākhyāsyāmaḥ'),
r('chhathi_shashthi_puja','time_of_day','ManGS_2,13.6',R,'Ṣaṣṭhīkalpa','ManGS 2.13.6: after sunset, offering to the goddess Ṣaṣṭhī.','require',part='astamita āditye payasi sthālīpākaṃ śrapayitvāthaitairnāmadheyairjuhoti'),
r('vedarambha','day_count','ManGS_1,4.18',C,'"vedārambhaṇe" named (non-study day)','ManGS 1.4.18: at the start and at the completion of the Veda, (study is suspended) for the "akāla" period.','require',part='vedārambhaṇe samāptau cākālam')]
NF=[g.nf(a,KW[a]) for a in ['karnavedha','vidyarambha','griha_pravesh_old','travel','pumsavana','garbhadhana']]
add8.add('B14_manava',g.M,X,nf=NF)
