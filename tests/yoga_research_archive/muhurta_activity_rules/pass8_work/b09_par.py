import add8
from gsb import *
from gs_sweep_kw import KW
g=G('Paraskara Grhyasutra (with Parisista)','sources/pass5/titus/paraskara_gs.txt','Paraskara Grhyasutra (with Parisista)');r=g.r;q=g.q
X=[r('vivah','nakshatra','1.4.6',D,'continues 1.4.5 "pāṇiṃ gr̥hṇīyāt"','PGS 1.4.6–7: (marriage) under the three Uttaras ("triṣu triṣūttarādiṣu"), or Svati, Mrigashira or Rohini.','require',context_quote=q('1.4.7'),pass8_note='"triṣu triṣūttarādiṣu" read with commentators as the three Uttaras; Bakre-ed. commentaries not checked here'),
r('vivah','time_of_day','1.8.19',D,'marriage rite (dhruva-darśana)','PGS 1.8.19: after sunset he shows (the bride) the pole star.','require',part='astamite dʰruvaṃ darśayati'),
r('vivah','event_relative_day','1.8.21',D,'post-marriage observances','PGS 1.8.21: three nights without salt/pungent food, sleeping on the ground; no intercourse for a year, or twelve, six, at least three nights.','require'),
r('garbhadhana','event_relative_day','1.11.1',C,'caturthī rite (consummation)','PGS 1.11.1: on the fourth (night), in the latter part of the night ("caturthyām apararātre").','require',part="caturtʰyāmapararātre"),
r('pumsavana','masa','1.14.2',D,'1.14.1 "atʰa puṃsavanam"','PGS 1.14.2: before the foetus moves, in the second or third month.','require'),
r('pumsavana','nakshatra','1.14.3',D,'continues 1.14.2','PGS 1.14.3: on the day when the Moon is joined with a male nakshatra; the male stars are not listed.','require',part='yadahaḥ puṃsā nakṣatreṇa candramā yujyeta',pass8_note='"puṃ-nakṣatra" undefined in PGS'),
r('jatakarma','event_relative_day','1.16.3',D,'"jātasya kumārasya" (birth rite)','PGS 1.16.3: for the newborn, before the navel cord is cut, the medhājanana and āyuṣya.','require'),
r('namkarana','event_relative_day','1.17.1',D,'"nāma karoti" named','PGS 1.17.1: on the tenth (day), having made (the mother) rise and fed Brahmins, the father gives the name.','require'),
r('nishkramana','age','1.17.5',D,'"niṣkramaṇikā" named','PGS 1.17.5–6: going out in the fourth month; he makes the child look at the sun.','require',context_quote=q('1.17.6')),
r('annaprashana','age','1.19.1',D,'"annaprāśanam" named','PGS 1.19.1: first feeding in the sixth month.','require'),
r('mundan_chudakarana','age','2.1.1',D,'"cūḍākaraṇam" named','PGS 2.1.1–2: chudakarana of the one-year-old, or in the third (year) if unobstructed; 2.1.4: or for all as is auspicious (in the family).','require',context_quote=q('2.1.2')),
r('mundan_chudakarana','regional','2.1.4',D,'continues 2.1.1–3','PGS 2.1.4: or for all according to (family) auspicious custom ("yatʰāmaṅgalaṃ").','permit'),
r('keshanta','age','2.1.3',D,'"keśāntaḥ" named','PGS 2.1.3: keshanta of the sixteen-year-old.','require'),
r('upanayana','age','2.2.1',D,'"upanayet" named','PGS 2.2.1–3: Brahmin at eight years or eighth from conception, Kshatriya eleven, Vaishya twelve; 2.2.4: or for all as is auspicious.','require',context_quote=q('2.2.3')),
r('upanayana','regional','2.2.4',D,'continues 2.2.1–3','PGS 2.2.4: or for all according to auspicious (family) custom.','permit'),
r('upanayana','age','2.5.36',D,'upanayana limit','PGS 2.5.36–39: the time is not past up to 16, 22, 24 years; after that patitasāvitrīka.','avoid',context_quote=q('2.5.39')),
r('samavartana','event_relative_day','2.6.1',D,'"snāyāt" (samāvartana bath) named','PGS 2.6.1–4: having completed the Veda he should bathe; or after a 48-year studentship, or 12 according to some; with the teacher\'s leave.','require',context_quote=q('2.6.3')),
r('upakarma','tithi','2.10.2',D,'"adʰyāyopākarma" named (2.10.1)','PGS 2.10.2: when herbs appear, with Shravana, on the Shravana full moon; or on the fifth of Shravana with Hasta.','require'),
r('upakarma','day_count','2.10.23',D,'after upakarma','PGS 2.10.23: they do not study for three nights.','other'),
r('vedarambha','tithi','2.11.1',C,'anadhyāya list for Vedic study','PGS 2.11.1–2: on a windy new-moon day no study at all; on a śrāddha meal, meteors, earthquakes, fire portents and at season junctions, suspension.','avoid',context_quote=q('2.11.2'))]
NF=[g.nf(a,KW[a]) for a in ['karnavedha','vidyarambha','sagai_vagdana','chhathi_shashthi_puja','griha_pravesh_old','travel']]
NF[3]['note']='PGS itself has no ṣaṣṭhī rite; the existing CHHATHI records are from Samskara Ganapati (prayoga on PGS)'
add8.add('B09_paraskara',g.M,X,nf=NF)
