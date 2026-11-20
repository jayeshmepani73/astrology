import add8
from gsb import *
from gs_sweep_kw import KW
g=G('Gobhila Grhyasutra','sources/pass5/titus/gobhila_gs.txt','Gobhila Grhyasutra');r=g.r;q=g.q
X=[r('vivah','event_relative_day','2.3.15',D,'post-marriage observances','GobhGS 2.3.15: from then on, for three nights both eat no salty/pungent food, are continent and sleep together on the ground.','require'),
r('garbhadhana','event_relative_day','2.5.7',C,'"sambhava" (cohabitation) after the caturthīkarma 2.5.1','GobhGS 2.5.7–8: some say cohabitation after three nights; (the rule is) when she is in her season and the blood has stopped, that is the time of union.','require',context_quote=q('2.5.8')),
r('garbhadhana','event_relative_day','2.5.8',C,'"sambhavakālaḥ" stated','GobhGS 2.5.8: the time of union is when she is ṛtumatī and the flow has stopped.','require'),
r('pumsavana','masa','2.6.1',D,'"pum̐savanasya kālaḥ" named','GobhGS 2.6.1: the time for pumsavana is at the beginning of the third month of pregnancy.','require'),
r('pumsavana','time_of_day','2.6.2',D,'continues 2.6.1','GobhGS 2.6.2: in the morning, after bathing including the head.','require',part="prātaḥ saśiraskā ''pluto"),
r('jatakarma','event_relative_day','2.7.17',D,'birth rite (2.7.17–22)','GobhGS 2.7.17: when they announce the boy is born, he says "wait with cutting the navel cord and giving the breast"; (2.7.22) then no touching until ten nights.','require',context_quote=q('2.7.22')),
r('namkarana','event_relative_day','2.8.8',D,'"nāmadheyakaraṇam" named','GobhGS 2.8.8: naming after the tenth night from birth has dawned, or after a hundred nights, or after a year.','require'),
r('namkarana','procedure','2.8.12',D,'within the naming rite','GobhGS 2.8.12: he offers to Prajāpati, to the tithi, the nakshatra and its deity (of the birth). Not a selection rule.','other'),
r('mundan_chudakarana','age','2.9.1',D,'"cūḍākaraṇam" named','GobhGS 2.9.1: chudakarana in the third year.','require'),
r('upanayana','age','2.10.1',D,'"upanayet" named','GobhGS 2.10.1–3: Brahmin in the eighth year from conception, Kshatriya eleventh, Vaishya twelfth.','require',context_quote=q('2.10.3')),
r('upanayana','age','2.10.4',D,'upanayana limit','GobhGS 2.10.4–6: the time is not past until the 16th, 22nd, 24th year; after that patitasāvitrīka, not to be initiated.','avoid',context_quote=q('2.10.6')),
r('upanayana','time_of_day','2.10.7',D,'"upaiṣyan" (the day he is to be initiated)','GobhGS 2.10.7: on the day of the initiation, early ("praga eva") they feed him, have him shaved, bathe and dress him.','require'),
r('keshanta','age','3.1.1',D,'"godānam" named','GobhGS 3.1.1–2: godāna in the sixteenth year; keshanta explained by the chudakarana.','require',context_quote=q('3.1.2')),
r('upakarma','tithi','3.3.1',D,'"upākaraṇam" named','GobhGS 3.3.1: upakarana on the Praushthapada full moon, with Hasta.','require'),
r('upakarma','nakshatra','3.3.1',D,'"upākaraṇam" named','GobhGS 3.3.1: with Hasta (nakshatra); 3.3.13: some do it on Shravana.','require',context_quote=q('3.3.13')),
r('upakarma','nakshatra','3.3.13',D,'"upākr̥tya" named','GobhGS 3.3.13: some perform upakarma on Shravana and wait until the Sāvitra (day).','permit'),
r('upakarma','day_count','3.3.10',D,'suspension after upakarma (3.3.9–11)','GobhGS 3.3.9–11: they keep the Sāvitra day; in the northern course a night with the two adjoining days; some three nights on both sides.','other',context_quote=q('3.3.11')),
r('vivah','sequence','3.4.3',C,'"dārān kurvīta" after study and samāvartana','GobhGS 3.4.1–3: the student, having studied the Veda and given the fee, with permission, takes a wife.','require',context_quote=q('3.4.1')),
r('vastu_shanti','day_count','4.7.43',D,'vāstu offering (4.7.27–43, "vāstoṣ pata")','GobhGS 4.7.42–43: the vāstu bali is daily; the (full vāstu) sacrifice every year, or at the two new-grain sacrifices.','require')]
NF=[g.nf(a,KW[a]) for a in ['annaprashana','karnavedha','vidyarambha','sagai_vagdana','chhathi_shashthi_puja','griha_pravesh_new','griha_pravesh_old','nishkramana','samavartana','travel']]
NF[5]['note']='4.7 is site selection and the vāstu sacrifice; no entry day'
add8.add('B06_gobhila',g.M,X,nf=NF)
