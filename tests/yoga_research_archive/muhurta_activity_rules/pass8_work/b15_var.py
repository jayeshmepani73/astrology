import add8
from gsb import *
from gs_sweep_kw import KW
g=G('Varaha Grhyasutra','sources/pass5/sa_vArAhagRhyasUtra.txt','Varaha Grhyasutra');r=g.r;q=g.q
K='kumārakarmāṇi śukla udagayane puṇye nakṣatre navamīvarjam'
X=[r('jatakarma','event_relative_day','VGrs_2.3',D,'birth rite (2.4–2.5 ear-mantra, aśmā bhava)','VGrS 2.3: the son just born and bathed — the mother does not touch (nurse) him until the mantras are applied.','require',part='putraṃ jātam anvakṣaṃ snātaṃ na mātopahanyād ā mantraprayogāt'),
r('namkarana','event_relative_day','VGrs_3.1',D,'"putrasya nāma dadhyatām" named','VGrS 3.1: in the same way on the tenth (day) father and mother give the son his name.','require',part='evam eva daśamyāṃ kṛtvā pitā mātā ca putrasya nāma dadhyatām'),
r('namkarana','paksha','VGrs_3.13','general_rule_all_acts_scope_stated_by_source','scope "kumārakarmāṇi" (all child rites) stated by source','VGrS 3.13: child rites in the bright fortnight, northern course, on an auspicious nakshatra, avoiding the ninth (tithi).','require',part=K,pass8_note='scope = all kumārakarmāṇi; same quote recorded for each child rite present in VGrS'),
r('annaprashana','paksha','VGrs_3.13','general_rule_all_acts_scope_stated_by_source','scope "kumārakarmāṇi"','VGrS 3.13 (child-rite general rule): bright fortnight, northern course, auspicious nakshatra, not the ninth. VGrS has no separately named annaprāśana; 2.8/3.12 feeding (prāśana) noted.','require',part=K),
r('mundan_chudakarana','paksha','VGrs_3.13','general_rule_all_acts_scope_stated_by_source','scope "kumārakarmāṇi"','VGrS 3.13: bright fortnight, northern course, auspicious nakshatra (MUNDAN-039 already has the tithi factor).','require',part=K),
r('mundan_chudakarana','age','VGrs_4.1',D,'"jaṭāḥ kurvanti" (= chūḍā)','VGrS 4.1: in the third year they make the locks (jaṭā), or as the family custom.','require',part='tṛtīyavarṣasya jaṭāḥ kurvanti / yathā vā kulakalpaḥ'),
r('upanayana','age','VGrs_5.1',D,'"upanayet" named','VGrS 5.1–2: Brahmin in the eighth from conception, or sixth, seventh or fifth; Kshatriya eleventh, Vaishya twelfth.','require',context_quote=q('VGrs_5.2')),
r('upanayana','age','VGrs_5.3',D,'Sāvitrī-lapse limit','VGrS 5.3: Sāvitrī does not lapse before 16 for a Brahmin, 22 Kshatriya, 24 Vaishya; beyond, patitasāvitrika.','avoid',part='prākṣoḍaśād varṣād brāhmaṇasyāpatitā sāvitrī dvāviṃśāt kṣatriyasya caturviṃśād vaiśyasya'),
r('upakarma','nakshatra','VGrs_8.1',D,'"upākaroti" named','VGrS 8.1: in the rains under Shravana he begins the texts; or under Hasta; some say on the Prauṣṭhapadī (full moon).','require'),
r('upakarma','day_count','VGrs_8.7',C,'term length','VGrS 8.7: having studied 4½ or 5½ months, or (until) the southern course, they end the term (utsarga).','other',part='ardhapañcamān māsān adhītya pañcārdhaṣaṣṭhān vā dīkṣaṇāyanaṃ vādhītyāthotsṛjanty'),
r('keshanta','age','VGrs_9.1',D,'"godānam" named','VGrS 9.1: godāna of the sixteen-year-old.','require',part='ṣoḍaśavarṣasya godānam'),
r('samavartana','event_relative_day','VGrs_9.6',D,'"snāyāt" (the samāvartana bath)','VGrS 9.6: when the Veda is done, permitted by the teacher, he bathes.','require'),
r('vivah','event_relative_day','VGrs_15.24',D,'post-marriage','VGrS 15.24: the couple keep continence for a year, twelve, three or one night.','require'),
r('travel','event_relative_day','VGrs_15.28',D,'"na pravaset" (not go on a journey) after marriage','VGrS 15.28: (after marriage) he should not travel away for a year, twelve, three or one night.','avoid'),
r('garbhadhana','event_relative_day','VGrs_16.1',C,'"tau saṃnipātayataḥ" (union) after the continence','VGrS 16.1: (after 15.24) they come together (first union).','require',part='tau saṃnipātayataḥ'),
r('pumsavana','masa','VGrs_16.5',D,'pumsavana act (nyagrodha-shoot into the nostril; 16.6 "pumān")','VGrS 16.5: in the third month of pregnancy, under a male nakshatra, or on the day the moon is not seen (new moon), after fasting.','require',part='tṛtīye garbhamāse puṃsā nakṣatreṇa yad ahaścandramā na dṛśyeta tadahar'),
r('pumsavana','nakshatra','VGrs_16.5',D,'as above','VGrS 16.5: under a nakshatra of male name.','require',part='puṃsā nakṣatreṇa'),
r('pumsavana','tithi','VGrs_16.5',D,'as above','VGrS 16.5: or on the day the moon is not seen (amāvāsyā).','permit',part='yad ahaścandramā na dṛśyeta tadahar'),
r('simantonnayana','masa','VGrs_16.7',D,'"sīmantaṃ" (16.8, 16.10)','VGrS 16.7: in the fifth, sixth or seventh month of pregnancy.','require',part='pañcame ṣaṣṭhe saptame vā garbhamāse')]
X[2]['source_activity_pair_support']='general_rule_all_acts_scope_stated_by_source'
NF=[g.nf(a,KW[a]) for a in ['karnavedha','sagai_vagdana','chhathi_shashthi_puja','vidyarambha','vedarambha','griha_pravesh_new','griha_pravesh_old','nishkramana']]
add8.add('B15_varaha',g.M,X,nf=NF)
