import add8
from gsb import *
from gs_sweep_kw import KW
g=G('Asvalayana Grhyasutra','sources/pass5/sa_AzvalAyanagRhyasUtra.txt','Asvalayana Grhyasutra')
X=[g.r('upanayana','age','AsvGS_1.19-3',D,'continues 1.19.1 "upanayet"','AsvGS 1.19.3–4: a Kshatriya in the eleventh (year), a Vaishya in the twelfth.','require',context_quote=g.q('AsvGS_1.19-4')),
g.r('upanayana','age','AsvGS_1.19-5',D,'upanayana time limit (1.19.9 "na enān upanayen")','AsvGS 1.19.5–8: the time has not passed up to the 16th year for a Brahmin, 22nd for a Kshatriya, 24th for a Vaishya; after that they become patita-sāvitrīka.','avoid',context_quote=g.q('AsvGS_1.19-8')),
g.r('upakarma','nakshatra','AsvGS_3.5-2',D,'3.5.1 "adhyāya upākaraṇam" named','AsvGS 3.5.1–2: the upakarana (beginning of the study term) when the herbs appear, on Shravana nakshatra in the month Shravana.','require',context_quote=g.q('AsvGS_3.5-1')),
g.r('upakarma','tithi','AsvGS_3.5-3',D,'continues 3.5.2','AsvGS 3.5.3: or on the fifth (tithi), or with Hasta.','permit'),
g.r('upakarma','nakshatra','AsvGS_3.5-3',D,'continues 3.5.2','AsvGS 3.5.3: alternative nakshatra Hasta ("hastena vā").','permit'),
g.r('upakarma','day_count','AsvGS_3.5-14',D,'study term after upakarana','AsvGS 3.5.14: study for six months (then utsarjana at the middle aṣṭakā, 3.5.20–23).','other'),
g.r('vedarambha','nakshatra','AsvGS_3.5-2',C,'3.5.12 "veda ādim ārabhet" — the beginning of Veda study is done within the upakarana','AsvGS 3.5.2 with 3.5.12: the start of Vedic study ("vedādim ārabhet") falls in the upakarana held on Shravana nakshatra in Shravana when herbs appear.','require',context_quote=g.q('AsvGS_3.5-12')),
g.r('samavartana','event_relative_day','AsvGS_3.9-4',D,'"snānam" (the graduation bath) named','AsvGS 3.9.4: the bath at the end of study, after inviting the teacher with a fee, or when permitted by him.','require'),
g.r('vivah','event_relative_day','AsvGS_1.8-10',D,'continues the marriage rite (1.8.9 "vivāha agnim")','AsvGS 1.8.10–11: thereafter the couple avoid salty and pungent food, sleep on the ground and are continent for three nights, or twelve nights, or a year.','require',context_quote=g.q('AsvGS_1.8-11')),
g.r('garbhadhana','event_relative_day','AsvGS_1.8-10',C,'continence after marriage before cohabitation (garbhadhana not named)','AsvGS 1.8.10–11: cohabitation is deferred three nights, twelve nights, or a year after the marriage.','avoid',context_quote=g.q('AsvGS_1.8-11'))]
NF=[g.nf(a,KW[a]) for a in ['namkarana','karnavedha','vidyarambha','sagai_vagdana','chhathi_shashthi_puja','griha_pravesh_old']]
NF[0]['note']='1.15.4–8 give name rules (syllables), no day; existing NAMKARANA-009/010 are procedure'
add8.add('B03_asvalayana',g.M,X,nf=NF)
