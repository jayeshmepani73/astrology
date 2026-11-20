import add8
from gsb import *
from gs_sweep_kw import KW
g=G('Khadira Grhyasutra','sources/pass5/titus/khadira_gs.txt','Khadira Grhyasutra');r=g.r;q=g.q
GEN='general_rule_all_acts_scope_stated_by_source'
X=[r(a,f,'1.1.2',GEN,'1.1.1–2: default time for all grhya rites where no time is specified ("anādeśe")','KhGS 1.1.2: where no time is stated, the time (for grhya rites) is the northern course, the bright fortnight, an auspicious day, before the turning of the day (noon).','require',context_quote=q('1.1.1')) for a,f in [('vivah','ayana'),('vivah','paksha'),('vivah','time_of_day'),('mundan_chudakarana','ayana'),('mundan_chudakarana','paksha'),('upanayana','ayana'),('upanayana','paksha'),('keshanta','ayana'),('keshanta','paksha')]]
X+=[r('vivah','nakshatra','1.4.3',D,'within the marriage rite (1.4.1 "udvahet")','KhGS 1.4.3: when the (auspicious) star has been announced ("prokte nakṣatre") he offers; the stars are not named.','require',pass8_note='"prokta nakṣatra" undefined'),
r('vivah','sequence','1.3.1',C,'"dārān kurvīta" after study','KhGS 1.3.1: having studied the Veda and given the fee, with the teacher\'s leave, he takes a wife.','require'),
r('pumsavana','masa','2.2.17',D,'"puṃsavanam" named','KhGS 2.2.17: in the first pregnancy, pumsavana in the third month.','require'),
r('jatakarma','event_relative_day','2.2.33',D,'birth rite (2.2.31–35)','KhGS 2.2.33: before cutting the navel cord and giving the breast.','require'),
r('namkarana','event_relative_day','2.3.6',D,'"nāma kuryāt" named','KhGS 2.3.6: naming after ten nights from birth, or a hundred nights, or a year.','require'),
r('mundan_chudakarana','age','2.3.16',D,'"caulam" named','KhGS 2.3.16: caula in the third year.','require'),
r('upanayana','age','2.4.1',D,'"upanayet" named','KhGS 2.4.1–6: Brahmin in the eighth year, limit not past until 16; Kshatriya eleventh, until 22; Vaishya twelfth, until 24.','require',context_quote=q('2.4.5')),
r('upanayana','age','2.4.2',D,'upanayana limit','KhGS 2.4.2, 2.4.4, 2.4.6: the time is not past until the 16th, 22nd, 24th year.','avoid',context_quote=q('2.4.6'))]
NF=[g.nf(a,KW[a]) for a in ['annaprashana','karnavedha','vidyarambha','sagai_vagdana','chhathi_shashthi_puja','griha_pravesh_new','griha_pravesh_old','nishkramana','samavartana','upakarma','travel']]
NF[-2]['note']='no upākaraṇa section in the TITUS Khadira text searched'
add8.add('B07_khadira',g.M,X,nf=NF)
