import add8
from gsb import *
from gs_sweep_kw import KW
g=G('Sankhayana Grhyasutra','sources/pass5/sa_zAGkhAyanagRhyasUtra.txt','Sankhayana Grhyasutra')
r=g.r
X=[r('namkarana','event_relative_day','ŚGS_1.24.6',D,'name-giving (1.24.4 "nāma asya dadhāti") continued','ŚGS 1.24.4–6: a (secret) name is given at the birth rite; on the tenth (day) the common name approved by Brahmins.','require'),
r('namkarana','event_relative_day','ŚGS_1.25.1',D,'1.25.0 "atha nāma karma" heading','ŚGS 1.25.1: (the naming rite comes with) the rising (of the mother) on the tenth night.','require',context_quote=g.q('ŚGS_1.25.0')),
r('namkarana','procedure','ŚGS_1.25.5',D,'within the nāma karma','ŚGS 1.25.5–6, 1.25.10: offerings to the birth tithi and to three stars with their deities, the birth star in the middle; repeated every month on the birth tithi, and after a year in the household fire. Not a selection rule.','other'),
r('mundan_chudakarana','age','ŚGS_1.28.1',D,'"cūḍā karma" named','ŚGS 1.28.1–2: chudakarma in the (first) year, or in the third year.','require',context_quote=g.q('ŚGS_1.28.2')),
r('mundan_chudakarana','age','ŚGS_1.28.3',D,'continues 1.28.1','ŚGS 1.28.3–4: in the fifth (year) for a Kshatriya, in the seventh for a Vaishya.','require',context_quote=g.q('ŚGS_1.28.4')),
r('keshanta','age','ŚGS_1.28.20',D,'"go dāna karma" (1.28.19) named','ŚGS 1.28.19–20: the godāna rite, done like the chudakarma, in the sixteenth or eighteenth year.','require',context_quote=g.q('ŚGS_1.28.19')),
r('upanayana','age','ŚGS_2.1.1',D,'"upanayet" named','ŚGS 2.1.1–5: a Brahmin in the eighth year from conception, or the tenth; a Kshatriya in the eleventh, a Vaishya in the twelfth from conception.','require',context_quote=g.q('ŚGS_2.1.3')),
r('upanayana','age','ŚGS_2.1.4',D,'"kṣatriyam" (upanayet) continued','ŚGS 2.1.4–5: Kshatriya eleventh, Vaishya twelfth year from conception.','require',context_quote=g.q('ŚGS_2.1.5')),
r('upanayana','age','ŚGS_2.1.6',D,'upanayana time limit','ŚGS 2.1.6–10: the time is not past up to the 16th year (Brahmin), 22nd (Kshatriya), 24th (Vaishya); after that they are patita-sāvitrīka and are not to be initiated.','avoid',context_quote=g.q('ŚGS_2.1.10')),
r('vedarambha','ayana','ŚGS_2.11.5',C,'"vrata ādeśanam" (assigning the vow of study for a Veda section) named in 2.11.1','ŚGS 2.11.1–5: the vratādeśana in the northern course, in the bright fortnight.','require',context_quote=g.q('ŚGS_2.11.1')),
r('vedarambha','paksha','ŚGS_2.11.5',C,'vratādeśana','ŚGS 2.11.5: bright fortnight.','require'),
r('vedarambha','tithi','ŚGS_2.11.7',C,'vratādeśana','ŚGS 2.11.7–8: avoiding the fourteenth and the eighth; some also the first and the last (tithi).','avoid',context_quote=g.q('ŚGS_2.11.8')),
r('vedarambha','nakshatra','ŚGS_2.11.9',C,'vratādeśana','ŚGS 2.11.9: or on any other (day) with a star he considers auspicious ("bhapraśastām"); no list.','permit',pass8_note='"bha-praśasta" undefined'),
r('upakarma','nakshatra','ŚGS_4.5.2',D,'4.5.1 "upākaraṇam" named','ŚGS 4.5.1–2: upakarana when the herbs appear, with Hasta or Shravana.','require'),
r('upakarma','day_count','ŚGS_4.5.17',D,'"upākarmaṇi" named','ŚGS 4.5.17: three nights of suspension at upakarma and utsarga.','other'),
r('vedarambha','tithi','ŚGS_4.7.7',C,'uparama (cessation of study) list','ŚGS 4.7.7: study ceases on the fourteenth, new moon and the aṣṭakās (4.7.1 "atha uparamam").','avoid'),
r('vedarambha','day_count','ŚGS_4.7.6',C,'uparama list','ŚGS 4.7.6: ten days in birth/death impurity.','avoid'),
r('travel','event_relative_day','ŚGS_1.17.10',C,'after the marriage, the husband\'s staying away ("pravāsa") is barred','ŚGS 1.17.10: for ten nights (after the marriage) no journey away from home.','avoid'),
r('vivah','event_relative_day','ŚGS_1.17.5',D,'post-marriage observances (1.17)','ŚGS 1.17.5–6: the couple keep continence for three nights and sleep on the ground.','require'),
r('bride_entry','time_of_day','ŚGS_1.17.3',C,'after the gṛha-prapādana of the bride (1.16.12), silence until the pole star is seen','ŚGS 1.17.2–3: they sit silent until the pole star is seen; after sunset he shows her the pole star.','require',context_quote=g.q('ŚGS_1.17.2')),
r('garbhadhana','event_relative_day','ŚGS_1.18.2',C,'"caturthī karma" (fourth-day rite before cohabitation)','ŚGS 1.18.1–2: the caturthīkarma when three nights have passed.','require'),
r('garbhadhana','event_relative_day','ŚGS_1.19.1',D,'1.19.0 "atha garbha ādhānam"','ŚGS 1.19.1: the garbhādhāna at the season time ("ṛtu velāyām").','require',part='ṛtu.velāyām'),
r('pumsavana','masa','ŚGS_1.20.1',D,'"pum.savanam" named','ŚGS 1.20.1: pumsavana in the third month.','require'),
r('simantonnayana','nakshatra','ŚGS_1.22.6',D,'within the sīmantonnayana','ŚGS 1.22.6: the accessories and the nakshatra are as for (the) male (rite, i.e. pumsavana 1.20.2: Pushya or Shravana) — same-work cross-reference.','require',pass8_note='"puṃvat" read as referring to pumsavana; the reference is not spelled out'),
]
NF=[g.nf(a,KW[a]) for a in ['karnavedha','vidyarambha','sagai_vagdana','chhathi_shashthi_puja','griha_pravesh_old','nishkramana','jatakarma','samavartana']]
add8.add('B04_sankhayana',g.M,X,nf=NF)
