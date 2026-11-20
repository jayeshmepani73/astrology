import add8
from gsb import *
from gs_sweep_kw import KW
g=G('Bharadvaja Grhyasutra','sources/pass5/titus/bharadvaja_gs.txt','Bharadvaja Grhyasutra');r=g.r
X=[r('upanayana','age','1.1.4',D,'"upanayīta" named','BhGS 1.1.4: Brahmin in the eighth year from conception, Rajanya eleventh, Vaishya twelfth; per others the ninth for a Brahmin.','require',part='garbʰāṣṭameṣu brāhmaṇamupanayīta garbʰaikādaśeṣu rājanyaṃ garbʰadvādaśeṣu vaiśyaṃ garbʰanavameṣu brāhmaṇamityaparaṃ'),
r('upanayana','ritu','1.1.4',D,'"upanayīta" named','BhGS 1.1.4: Brahmin in spring, Rajanya in summer or winter, Vaishya in autumn, rathakāra in the rains, or all in śiśira.','require',part='vasante brāhmaṇamupanayīta grīṣme hemante vā rājanyaṃ śaradi vaiśyaṃ varṣāsu ratʰakāraṃ śiśire vā sarvān'),
r('upanayana','paksha','1.1.4',D,'same sentence','BhGS 1.1.4: in the bright fortnight on an auspicious nakshatra, especially one with a masculine name.','require',part='āpūryamāṇapakṣe puṇye nakṣatre viśeṣeṇa puṃnāmadʰeya'),
r('upanayana','nakshatra','1.1.4',D,'same sentence','BhGS 1.1.4: auspicious nakshatra, especially of masculine name ("puṃnāmadheya"; not listed).','require',part='āpūryamāṇapakṣe puṇye nakṣatre viśeṣeṇa puṃnāmadʰeya'),
r('vivah','paksha','1.12.1',D,'marriage ("upagr̥hṇīta") continued from 1.11','BhGS 1.12.1: marry in the bright fortnight (of the gods); others: the dark fortnight (of the fathers).','require',part='pūrvapakṣa upagr̥hṇīta'),
r('vivah','paksha','1.12.1',D,'alternative view in the same sūtra','BhGS 1.12.1: "aparapakṣa ity aparaṃ vijñāyate" — another view allows the dark fortnight.','permit',part="karmāparapakṣa ityaparaṃ vijñāyate 'parapakṣaḥ pitr̥̄ṇāmiti"),
r('vivah','time_of_day','1.12.1',D,'same sūtra','BhGS 1.12.1: in the forenoon (of the gods); or at midday (of the seers, when all auspicious things meet); or in the afternoon (of the fathers; also "Bhaga\'s afternoon").','require',part='pūrvāhṇa upagr̥hṇīta',context_quote='madʰyaṃdina upagr̥hṇīta'),
r('namkarana','event_relative_day','1.26.1',D,'"putrasya nāma dadʰāti" named','BhGS 1.26.1: on the tenth (day) mother and son bathe; on the tenth he gives the son a name.','require',part='daśamyāṃ putrasya nāma dadʰāti'),
r('mundan_chudakarana','age','1.28.1',D,'"cauḍaṃ" named','BhGS 1.28.1: the chauḍa of the one-year-old, according to the rishi (family) or as known.','require',part='atʰāsya sāṃvatsarikasya cauḍaṃ kurvanti yatʰarṣi yatʰopajñaṃ vā'),
r('travel','tithi','2.28.1',C,'rite performed by one about to go on a journey ("pravāsameṣyan")','BhGS 2.28.1: one about to travel performs the wife-protection rite on the new-moon night.','require',part='pravāsameṣyanbʰāryāyāḥ paridāṃ karoti',context_quote='kārayitvāmāvāsyāyāṃ rātryāṃ'),
r('vedarambha','tithi','3.4.1',C,'"vratādeśa" (assigning the Veda-section vow) named','BhGS 3.4.1: vratādeśa and visarjana on a parvan day, in the northern course, bright fortnight, auspicious nakshatra.','require',part='parvaṇyudagayana āpūryamāṇapakṣe puṇye nakṣatre'),
r('vedarambha','ayana','3.4.1',C,'vratādeśa','BhGS 3.4.1: northern course.','require',part='parvaṇyudagayana'),
r('vedarambha','paksha','3.4.1',C,'vratādeśa','BhGS 3.4.1: bright fortnight.','require',part='āpūryamāṇapakṣe puṇye nakṣatre'),
r('upakarma','nakshatra','3.8.1',D,'"upākarma" named','BhGS 3.8.1: upakarma in the Shravana fortnight when herbs have come up, under Hasta, or on the full moon; study paused three days or one day.','require',part='śravaṇāpakṣa oṣadʰīṣu jātāsu hastena paurṇamāsyāṃ'),
r('upakarma','tithi','3.8.1',D,'"upākarma" named','BhGS 3.8.1: or on the full moon.','permit',part='hastena paurṇamāsyāṃ'),
r('samavartana','day_count','3.5.1',C,'duration of studentship before return','BhGS 3.5.1: brahmacarya of 48, or 24 years, or until learning is grasped, or at least twelve years.','other',part='catvāriṃśatamaṣṭau caturviṃśatireva vā')]
NF=[g.nf(a,KW[a]) for a in ['annaprashana','karnavedha','vidyarambha','sagai_vagdana','chhathi_shashthi_puja','griha_pravesh_old','jatakarma']]
add8.add('B12_bharadvaja',g.M,X,nf=NF)
