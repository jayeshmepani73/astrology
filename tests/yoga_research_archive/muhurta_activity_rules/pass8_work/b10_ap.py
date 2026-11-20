import add8
from gsb import *
from gs_sweep_kw import KW
g=G('Apastamba Grhyasutra','sources/pass5/titus/apastamba_gs.txt','Apastamba Grhyasutra')
def r(a,f,c,*x,**k):
    p=c.split('.');k.setdefault('cv','%s.%s (TITUS %s)'%(p[1],p[2],c));return g.r(a,f,c,*x,**k)
q=g.q;GEN='general_rule_all_acts_scope_stated_by_source'
X=[r(a,f,'1.1.2',GEN,'1.1.1–2: default time for the grhya rites','ApGS 1.2: (the rites) are to be done in the northern course, the bright fortnight, by day, on an auspicious day.','require',context_quote=q('1.1.1')) for a,f in [('upanayana','ayana'),('upanayana','paksha'),('mundan_chudakarana','ayana'),('mundan_chudakarana','paksha'),('annaprashana','ayana'),('annaprashana','paksha'),('keshanta','ayana'),('keshanta','paksha')]]
X+=[r('vivah','event_relative_day','3.8.8',D,'post-marriage (8.7 "yadaharbʰāryāmāvahate")','ApGS 8.8: for three nights both sleep on the ground, are continent and avoid salty/pungent food.','require',context_quote=q('3.8.7')),
r('garbhadhana','event_relative_day','3.8.10',C,'consummation after the three nights','ApGS 8.10: on the fourth (night), in the latter part of the night, (the staff between them is removed and offerings made).','require',part="caturtʰyā 'pararātra"),
r('garbhadhana','event_relative_day','3.8.13',C,'"r̥tusamāveśane" (union in the season)','ApGS 8.13: after menstruation, when she has bathed, at the union in the season.','require'),
r('garbhadhana','event_relative_day','3.9.1',C,'"r̥tugamana" (approach in the season)','ApGS 9.1: from the fourth to the sixteenth (night), each later even (night) is better for offspring.','prefer'),
r('upanayana','age','4.10.2',D,'"upanayīta" named (10.1 "upanayanaṃ vyākʰyāsyāmaḥ")','ApGS 10.2–3: Brahmin in the eighth year from conception, Rajanya eleventh, Vaishya twelfth.','require',context_quote=q('4.10.3')),
r('upanayana','ritu','4.10.4',D,'continues 10.2–3','ApGS 10.4: the seasons in order of varna: spring, summer, autumn.','require'),
r('upakarma','nakshatra','4.11.2',D,'"adʰyāyopākarma" named','ApGS 11.2: the adhyāyopākarma in the Shravana fortnight when herbs have come up, under Hasta, or on the full moon.','require'),
r('upakarma','tithi','4.11.2',D,'"adʰyāyopākarma" named','ApGS 11.2: or on the full moon (of Shravana).','permit'),
r('upakarma','day_count','4.11.6',D,'after upakarma','ApGS 11.6: they pause for three days or one day, then study.','other'),
r('jatakarma','event_relative_day','6.15.1',D,'birth rite (15.1–7)','ApGS 15.1: on the newborn ("jātaṃ") the touching, lap, mantras, smelling the head, japa in the right ear.','require',part='jātaṃ vātsapreṇā')]
NF=[g.nf(a,KW[a]) for a in ['karnavedha','vidyarambha','sagai_vagdana','chhathi_shashthi_puja','griha_pravesh_new','griha_pravesh_old','nishkramana','samavartana']]
add8.add('B10_apastamba',g.M,X,nf=NF)
