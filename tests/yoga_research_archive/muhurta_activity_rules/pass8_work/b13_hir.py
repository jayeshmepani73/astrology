import add8
from gsb import *
from gs_sweep_kw import KW
g=G('Hiranyakesi Grhyasutra','sources/pass5/titus/hiranyakesi_gs.txt','Hiranyakesi Grhyasutra');r=g.r;q=g.q
U='upanayanaṃ vyākʰyāsyāmaḥ'
X=[r('upanayana','age','1.1.1.2',D,'1.1.1.1 "upanayanaṃ vyākʰyāsyāmaḥ"','HGS 1.1.1.2–3: Brahmin at seven years; Rajanya eleven, Vaishya twelve.','require',context_quote=q('1.1.1.3')),
r('upanayana','ritu','1.1.1.4',D,'upanayana section','HGS 1.1.1.4: Brahmin in spring, Rajanya in summer, Vaishya in autumn.','require'),
r('upanayana','paksha','1.1.1.5',D,'upanayana section','HGS 1.1.1.5: bright fortnight, auspicious nakshatra, especially one with a masculine name.','require'),
r('upanayana','nakshatra','1.1.1.5',D,'upanayana section','HGS 1.1.1.5: auspicious nakshatra (not listed), especially masculine-named.','require'),
r('vivah','time_of_day','1.6.19.3',C,'stated within the marriage section (after 1.6.19.2 "bʰāryāmupayaccʰet"); wording general ("yatkārī syāt")','HGS 1.6.19.3: of the five parts of the day (morning, saṃgava, midday, afternoon, evening), whatever he would do he does on an auspicious day.','require',pass8_note='scope may be general (all acts); recorded where the text puts it'),
r('pumsavana','masa','2.1.2.2',D,'2.1.2.1 "atʰātaḥ puṃsavanam"','HGS 2.1.2.2: in the third month, bright fortnight, auspicious nakshatra.','require',part='tr̥tīye māsyāpūryamāṇapakṣe puṇye nakṣatre',context_quote=q('2.1.2.1')),
r('pumsavana','paksha','2.1.2.2',D,'as above','HGS 2.1.2.2: bright fortnight.','require',part='tr̥tīye māsyāpūryamāṇapakṣe puṇye nakṣatre'),
r('simantonnayana','paksha','2.1.1.2',D,'sīmanta section','HGS 2.1.1.2: (first pregnancy, fourth month) bright fortnight, auspicious nakshatra.','require',part='caturtʰe māsyāpūryamāṇapakṣe puṇye nakṣatre'),
r('jatakarma','event_relative_day','2.1.3.2',D,'birth rite ("jāte", aśmā bhava)','HGS 2.1.3.2: when (the child) is born he holds the boy over the stone, axe and gold.','require',part='jāteśmani paraśuṃ'),
r('namkarana','event_relative_day','2.1.4.6',C,'naming follows (2.1.4.11–13 "dve nāmanī kuryāt")','HGS 2.1.4.6–13: on the twelfth (day) mother and son bathe, the house is cleaned, offerings are made and two names are given (the second a nakshatra name).','require',context_quote=q('2.1.4.12')),
r('namkarana','nakshatra','2.1.4.13',D,'naming','HGS 2.1.4.13: the second name should be a nakshatra name, one of the two kept secret (name rule, not a timing gate).','other'),
r('annaprashana','age','2.1.5.1',D,'"annaprāśanam" named','HGS 2.1.5.1: first feeding in the sixth month.','require'),
r('annaprashana','paksha','2.1.5.2',D,'continues 2.1.5.1','HGS 2.1.5.2: bright fortnight, auspicious nakshatra.','require',part='āpūryamāṇapakṣe puṇye nakṣatre'),
r('mundan_chudakarana','age','2.1.6.1',D,'"cūḍākarma" named','HGS 2.1.6.1: chudakarma in the third year.','require'),
r('mundan_chudakarana','paksha','2.1.6.2',D,'continues 2.1.6.1','HGS 2.1.6.2: bright fortnight, auspicious nakshatra.','require',part='āpūryamāṇapakṣe puṇye nakṣatre'),
r('upakarma','nakshatra','2.8.18.2',D,'"upākarma" named','HGS 2.8.18.2: upakarma of study in the Shravana fortnight when herbs have come up, under Hasta or on the full moon.','require'),
r('vivah','time_of_day','1.7.22.11',C,'post-marriage dhruva/Arundhatī viewing (1.7.22.14)','HGS 1.7.22.11: when the stars have risen he goes out east or north (to show the bride the stars).','require',part='uditeṣu nakṣatreṣu'),
r('bhoomi_pujan_shilanyas','ayana','1.8.27.1',D,'"śālāṃ kārayiṣyan" (about to build a house)','HGS 1.8.27.1: about to have a house built, in the northern course, bright fortnight, under Rohini or the three Uttaras.','require',part='śālāṃ kārayiṣyannudagayana āpūryamāṇapakṣe'),
r('bhoomi_pujan_shilanyas','paksha','1.8.27.1',D,'as above','HGS 1.8.27.1: bright fortnight.','require',part='udagayana āpūryamāṇapakṣe'),
r('upakarma','day_count','2.8.18.7',D,'upākarma section','HGS 2.8.18.7: after it study pauses three days or one day.','require',part='tryahamekāhaṃ vā kṣamya')]
NF=[g.nf(a,KW[a]) for a in ['karnavedha','sagai_vagdana','chhathi_shashthi_puja','vedarambha','vidyarambha','griha_pravesh_old','travel','nishkramana'] if a in KW]
add8.add('B13_hiranyakesi',g.M,X,nf=NF)
