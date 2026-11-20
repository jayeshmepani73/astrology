import add8
from gsb import *
from gs_sweep_kw import KW
g=G('Kausitaki Grhyasutra','sources/pass5/titus/kausitaki_gs.txt','Kausitaki Grhyasutra');r=g.r;q=g.q
X=[r('jatakarma','event_relative_day','1.16.2',D,'1.16.1 "atha jātakarma"','KauGS 1.16.2: performed on the newborn.','require'),
r('namkarana','nakshatra','1.16.8',D,'name rules in the jātakarma (1.16.8–15)','KauGS 1.16.8: here (at birth) he declares the nakshatra name. Not a selection rule for the day.','other'),
r('namkarana','event_relative_day','1.16.15',D,'name rules','KauGS 1.16.15: on the tenth (day) the common name approved by Brahmins.','require'),
r('namkarana','event_relative_day','1.17.1',D,'naming/rising rite (1.17.1–7)','KauGS 1.17.1–5: the rising on the tenth night; offerings to the birth tithi and three stars with their deities, the birth star in the middle.','require',context_quote=q('1.17.3')),
r('nishkramana','age','1.18.1',D,'"niṣkramaṇikā" named','KauGS 1.18.1: the going-out rite in the fourth month.','require'),
r('annaprashana','age','1.19.1',D,'"annaprāśanam" named','KauGS 1.19.1: first feeding in the sixth month.','require'),
r('karnavedha','age','1.20.1',D,'"karṇavedhanam" named','KauGS 1.20.1–2: ear-piercing in the seventh or eighth month, or according to family custom.','require',context_quote=q('1.20.2')),
r('karnavedha','regional','1.20.2',D,'continues 1.20.1','KauGS 1.20.2: or according to the family usage ("yathā kuladharmaṃ").','permit'),
r('karnavedha','nakshatra','1.20.3',D,'continues 1.20.1','KauGS 1.20.3–5: on Tishya (Pushya) or Punarvasu, or Shravana or Dhanishtha; or on the "pūrva" and "uttara" (stars); or for all, as convenient.','require',context_quote=q('1.20.4')),
r('karnavedha','nakshatra','1.20.4',D,'continues 1.20.3','KauGS 1.20.4: or the pūrva/uttara stars (presumably the three Purvas and three Uttaras; not spelled out).','permit',pass8_note='"pūrvottareṣu" left unexpanded in the text'),
r('karnavedha','apavada','1.20.5',D,'continues 1.20.3','KauGS 1.20.5: or for all (stars) as is suitable.','permit'),
r('mundan_chudakarana','age','1.21.1',D,'"cūḷākarma" named','KauGS 1.21.1–5: chudakarma of a Brahmin in the (first) year or the third; Kshatriya fifth, Vaishya seventh; or in the (first) year for all.','require',context_quote=q('1.21.5')),
r('keshanta','age','1.21.17',D,'"godānakarma" named','KauGS 1.21.17: the godāna rite, like the chudakarma, in the sixteenth or eighteenth year.','require'),
r('upanayana','age','2.1.1',D,'"upanayīta" named','KauGS 2.1.1–4: Brahmin in the eighth year from conception, or the tenth; Kshatriya eleventh, Vaishya twelfth.','require',context_quote=q('2.1.3')),
r('upanayana','age','2.1.5',D,'upanayana limit','KauGS 2.1.5–7: sāvitrī does not lapse up to the 16th (Brahmin), 22nd (Kshatriya), 24th (Vaishya) year.','avoid',context_quote=q('2.1.7')),
r('vedarambha','event_relative_day','2.3.1',C,'teaching the Sāvitrī after upanayana (start of Vedic instruction)','KauGS 2.3.1: he recites the Sāvitrī (to the pupil) after a year, after three nights, or immediately.','require'),
r('upakarma','tithi','3.7.3',D,'3.7.1 "upākaraṇam" named','KauGS 3.7.1–4: upakarana when the herbs appear, on the full moon of Shravana, with Hasta or Shravana.','require',context_quote=q('3.7.2')),
r('upakarma','nakshatra','3.7.4',D,'continues 3.7.3','KauGS 3.7.4: with Hasta or Shravana.','require'),
r('upakarma','day_count','3.7.13',D,'"upākarmaṇi" named','KauGS 3.7.13: three nights\' suspension at upakarma and utsarga.','other'),
r('pumsavana','masa','1.12.7',D,'"puṃsavanam" named','KauGS 1.12.7: pumsavana in the third month.','require'),
r('pumsavana','nakshatra','1.12.8',D,'continues 1.12.7','KauGS 1.12.8: with Pushya or Shravana.','require',part='puṣyeṇa śravaṇena vā'),
r('vivah','event_relative_day','1.10.18',D,'post-marriage observances','KauGS 1.10.18–19: no intercourse for a year, twelve nights, six nights, at the least three nights.','require',context_quote=q('1.10.19')),
r('garbhadhana','event_relative_day','1.11.1',C,'caturthī rite before cohabitation','KauGS 1.11.1: on the fourth (day), when three nights have passed, the sthālīpāka.','require'),
r('travel','event_relative_day','1.10.25',C,'post-marriage bar on being away','KauGS 1.10.25: for ten nights (after marriage) no journey away.','avoid')]
NF=[g.nf(a,KW[a]) for a in ['vidyarambha','sagai_vagdana','chhathi_shashthi_puja','griha_pravesh_old','samavartana']]
add8.add('B05_kausitaki',g.M,X,nf=NF)
