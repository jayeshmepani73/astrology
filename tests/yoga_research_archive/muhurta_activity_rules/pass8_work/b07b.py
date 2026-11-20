import add8
from gsb import *
g=G('Khadira Grhyasutra','sources/pass5/titus/khadira_gs.txt','Khadira Grhyasutra');r=g.r;q=g.q
X=[r('upakarma','tithi','3.2.14',D,'"upākuryuḥ" named','KhGS 3.2.14–15: they begin the (Vedic) lessons on the Praushthapada full moon, with Hasta; some say on the Shravana (full moon).','require',context_quote=q('3.2.15')),
r('upakarma','nakshatra','3.2.14',D,'"upākuryuḥ" named','KhGS 3.2.14: with Hasta.','require'),
r('upakarma','tithi','3.2.15',D,'continues 3.2.14','KhGS 3.2.15: some: on the Shravana full moon.','permit')]
add8.add('B07b_khadira',g.M,X)
