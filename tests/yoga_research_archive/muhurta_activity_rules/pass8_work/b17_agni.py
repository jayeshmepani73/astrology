import add8
from gsb import *
from gs_sweep_kw import KW
g=G('Agnivesya Grhyasutra','sources/pass5/titus/agnivesya_gs.txt','Agnivesya Grhyasutra');r=g.r;q=g.q
IDX='index line of khaṇḍa incipits in the TITUS e-text (adhyāya-end pratīka list); the incipit is not repeated in the body text, so the link to the rite is W'
X=[r('upanayana','age','1.1.1.1',D,'"upanayanaṃ vyākʰyāsyāmaḥ"','AgnGS 1.1.1.1: Brahmin in the seventh year, Rajanya eleventh, Vaishya twelfth.','require'),
r('upanayana','ritu','1.1.1.2',D,'upanayana section','AgnGS 1.1.1.2: spring, summer, autumn by varṇa.','require'),
r('upanayana','paksha','1.1.1.3',D,'upanayana section','AgnGS 1.1.1.3: bright fortnight, auspicious nakshatra, especially masculine-named.','require',part='āpūryamāṇapakṣe puṇye nakṣatre viśeṣeṇa puṃnāmadʰeye'),
r('upakarma','nakshatra','1.2.1.1',D,'"adʰyāyopākarma" named','AgnGS 1.2.1.1: in the Shravana fortnight when herbs have come up, under Hasta or on the full moon.','require'),
r('vedarambha','ayana','1.2.3.2',C,'"avāntaradīkṣā" (intermediate Veda-vow consecration, 1.2.3.1)','AgnGS 1.2.3.2: in the northern course, bright fortnight, auspicious nakshatra.','require',part='udagayanāpūryamāṇapakṣe puṇye nakṣatre',context_quote="atʰāto 'vāntaradīkṣā"),
r('samavartana','nakshatra','1.3.1.3',D,'1.3.1.1 "vedamadʰītya snāsyan" (samāvartana bath)','AgnGS 1.3.1.3–4: one view: bathe under Rohiṇī, the Prajāpati star.','prefer',context_quote=q('1.3.1.4')),
r('vivah','paksha','1.6.1.7',D,'marriage (vadhū requested, 1.6.1.5)','AgnGS 1.6.1.7: in the bright fortnight on an auspicious nakshatra the groom goes to the bride\'s house.','require',part='āpūryamāṇapakṣe puṇye nakṣatre śobʰanānyagārāṇi kalpayitvā'),
r('vivah','nakshatra','1.6.1.7',D,'as above','AgnGS 1.6.1.7: auspicious nakshatra (undefined).','require',part='āpūryamāṇapakṣe puṇye nakṣatre'),
r('pumsavana','masa','2.1.1.2',D,'2.1.1.1 "atʰātaḥ puṃsavanam"','AgnGS 2.1.1.2: in the third month, bright fortnight, auspicious nakshatra.','require',part='tr̥tīyamāsyāpūryamāṇapakṣe puṇye nakṣatre',context_quote=q('2.1.1.1')),
r('pumsavana','paksha','2.1.1.2',D,'as above','AgnGS 2.1.1.2: bright fortnight.','require',part='tr̥tīyamāsyāpūryamāṇapakṣe'),
r('simantonnayana','paksha','2.1.2.2',D,'2.1.2.1 "atʰātaḥ sīmantonnayanam"','AgnGS 2.1.2.2: (first pregnancy, fourth month) bright fortnight, auspicious nakshatra.','require',part='caturtʰe māsyāpūryamāṇapakṣe puṇye nakṣatre'),
r('jatakarma','event_relative_day','2.1.3.1',C,'"suvanam" (quick-delivery rite) at the time of birth; medhājanana (2.1.4.1) follows','AgnGS 2.1.3.1, 2.1.4.1: at the time of birth the quick-delivery rite, then the intelligence-producing rite (part of jatakarma).','require',context_quote="atʰāto medʰājananam"),
r('namkarana','event_relative_day','2.1.5.1',C,IDX,'AgnGS 2.1.5.1 (incipit list): khaṇḍa 5 begins "dvādaśyāṃ" — on the twelfth (day); body 2.1.5.32 "putrasya nāma dadyāt".','require',part='dvādaśyāṃ pañca',context_quote='putrasya nāma dadyāt',pass8_note='W: incipit-list reading'),
r('namkarana','nakshatra','2.1.5.39',D,'naming','AgnGS 2.1.5.39: the second name should be a nakshatra name (naming rule, not a timing gate).','other'),
r('nishkramana','age','2.2.3.1',D,'"upaniṣkrāmaṇaṃ" named','AgnGS 2.2.3.1: going out in the fourth month (or sixth or eighth: W whether "ṣaṣṭʰe \'ṣṭame vā" belongs here).','require',part="caturtʰe māsyupaniṣkrāmaṇaṃ ṣaṣṭʰe 'ṣṭame vā"),
r('nishkramana','nakshatra','2.2.3.1',D,'as above','AgnGS 2.2.3.1: under one of Hasta, Tiṣya, Punarvasu, Anurādhā, Aśvinī, Revatī; the child is taken, carried under a parasol, to a crossroads.','require',part='haste tiṣyapunarvasvanūrādʰāśvirevatyāmekatamasmin nakṣatre'),
r('annaprashana','age','2.2.4.1',D,'"annaprāśanam" named','AgnGS 2.2.4.1: in the sixth month.','require'),
r('annaprashana','paksha','2.2.4.2',D,'continues 2.2.4.1','AgnGS 2.2.4.2: bright fortnight, auspicious nakshatra.','require',part="āpūryamāṇapakṣe puṇye nakṣatre"),
r('mundan_chudakarana','age','2.2.5.1',C,IDX,'AgnGS 2.2.5.1 (incipit list): khaṇḍa 5 (the caula, 2.2.5.14) begins "tr̥tīye varṣe" — in the third year.','require',part='tr̥tīyevarṣe',context_quote='yatʰoditaṃ caul̥aṃ kārayati',pass8_note='W: incipit-list reading'),
r('keshanta','age','2.2.5.20',D,'"godānakarma" named','AgnGS 2.2.5.20: godāna in the sixteenth year.','require',part='ṣoḍaśe varṣe godānakarma'),
r('bhoomi_pujan_shilanyas','nakshatra','2.4.1.1',D,'"śālāṃ kariṣyan" (about to build a house)','AgnGS 2.4.1.1: about to build a house, in the northern course, bright fortnight, under Rohiṇī, Mṛgaśiras, Tiṣya, the Uttara-Phalgunis, Hasta, Citrā or Viśākhā.','require'),
r('bhoomi_pujan_shilanyas','ayana','2.4.1.1',D,'as above','AgnGS 2.4.1.1: northern course, bright fortnight.','require',part='śālāṃ kariṣyannudagayana āpūryamāṇapakṣe'),
r('griha_pravesh_old','masa','2.5.9.1',C,'"gr̥haśānti" for house prosperity (inhabited house)','AgnGS 2.5.9.1: wishing growth of the house, one begins the house-śānti monthly, per season or yearly, in the bright fortnight on an auspicious nakshatra.','require'),
r('griha_pravesh_old','paksha','2.5.9.1',C,'as above','AgnGS 2.5.9.1: bright fortnight, auspicious nakshatra.','require',part='pūrvapakṣe puṇye nakṣatre gr̥haśāntimārabʰeta')]
NF=[g.nf(a,KW[a]) for a in ['karnavedha','sagai_vagdana','chhathi_shashthi_puja','vidyarambha','travel','griha_pravesh_new','griha_pravesh_after_travel','garbhadhana']]
add8.add('B17_agnivesya',g.M,X,nf=NF)
