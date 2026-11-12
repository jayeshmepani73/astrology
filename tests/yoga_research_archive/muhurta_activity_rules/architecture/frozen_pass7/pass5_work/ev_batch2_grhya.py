"""Pass5 batch2: Grhya Sutras (GRETIL + TITUS typed witnesses), timing-relevant sutras only.
Quotes are short verbatim extracts (VQ). TITUS witnesses: quotes are given after normalising TITUS
aspirate superscript (ʰ->h) and r̥->ṛ, l̥->ḷ; validation applies the same normalisation to the local copy.
TITUS forbids republication: only short sutra-length quotes are kept. Refs are source-local (Prasna/Khanda/Sentence
as numbered in the witness)."""
TT='https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/'
GR='https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/'
def _t(work,ed,path,local,wit):
    return dict(source_work=work,source_class='smriti',text_type='grhya_sutra',edition='TITUS typed e-text, '+ed+'; TITUS numbering; no print-page collation',url=TT+path,witness=wit,local_copy='sources/pass5/titus/'+local,quote_normalisation='titus_superscript_h_and_ring_r')
def _g(work,ed,f,wit):
    return dict(source_work=work,source_class='smriti',text_type='grhya_sutra',edition='GRETIL typed e-text, '+ed+'; GRETIL labels (labels follow the sutra in the e-text)',url=GR+f+'.htm',witness=wit,local_copy='sources/pass5/'+f+'.txt')
SRC={
 'AGS':_g('Asvalayana Grhyasutra','input M. Tokunaga 1995 from A.F. Stenzler 1864','sa_AzvalAyanagRhyasUtra','asvgs_gretil'),
 'SGS':_g('Sankhayana Grhyasutra','from H. Oldenberg, Indische Studien XV','sa_zAGkhAyanagRhyasUtra','sgs_gretil'),
 'MGS':_g('Manava Grhyasutra','Sansknet input from R.H. Sastri ed.','sa_mAnavagRhyasUtra-maitrAyaNIyamAnavagRhyasUtra','mangs_gretil'),
 'VGS':_g('Varaha Grhyasutra','input O. Hellwig from Raghu Vira ed.','sa_vArAhagRhyasUtra','vgs_gretil'),
 'JGS':_g('Jaiminiya Grhyasutra','no source stated in e-text (cf. Caland ed.); labels JaimGS_n.n follow the passage, so a sutra belongs to the khanda whose label FOLLOWS it','sa_jaiminIyagRhyasUtra','jaimgs_gretil'),
 'PGS':_t('Paraskara Grhyasutra (with Parisista)','M.G. Bakre ed.','yvw/pargs/pargs.htm','paraskara_gs.txt','pgs_titus'),
 'GGS':_t('Gobhila Grhyasutra','F. Knauer ed.','sv/gobhgs/gobhg.htm','gobhila_gs.txt','gobhgs_titus'),
 'KhGS':_t('Khadira Grhyasutra','Th. U. N. Singh ed.','sv/khadgs/khadg.htm','khadira_gs.txt','khgs_titus'),
 'KauGS':_t('Kausitaki Grhyasutra','T.R. Chintamani ed.','rv/kausgs/kausg.htm','kausitaki_gs.txt','kaugs_titus'),
 'ApGS':_t('Apastamba Grhyasutra','U.C. Pandey ed.','yvs/apgs/apgs.htm','apastamba_gs.txt','apgs_titus'),
 'BGS':_t('Baudhayana Grhyasutra','L. Srinivasachar and R.S. Sastri ed. (Grhyasutra proper, Prasnas 1-4)','yvs/baudhgs/baudh.htm','baudhayana_gs.txt','baudhgs_titus'),
 'BGSS':_t('Baudhayana Grhyasesasutra','L. Srinivasachar and R.S. Sastri ed. (Sesasutra section of the same TITUS file)','yvs/baudhgs/baudh.htm','baudhayana_gs.txt','baudhgss_titus'),
 'BhGS':_t('Bharadvaja Grhyasutra','H.J.W. Salomons ed.','yvs/bhargs/bharg.htm','bharadvaja_gs.txt','bhgs_titus'),
 'HGS':_t('Hiranyakesi Grhyasutra','J. Kirste ed.','yvs/hirgs/hirgs.htm','hiranyakesi_gs.txt','hgs_titus'),
 'KGS':_t('Kathaka Grhyasutra (Laugaksi)','TITUS edition with variant notes (LGS numbering)','yvs/kathgs/kathg.htm','kathaka_gs.txt','kgs_titus'),
 'VaiGS':_t('Vaikhanasa Grhyasutra','W. Caland ed.','yvs/vaikhgs/vaikh.htm','vaikhanasa_gs.txt','vaigs_titus'),
 'AgGS':_t('Agnivesya Grhyasutra','L.A. Ravi Varma ed.','yvs/agngs/agngs.htm','agnivesya_gs.txt','aggs_titus'),
}
V='vivah';S='sagai_vagdana';SI='simantonnayana';GN='griha_pravesh_new';GT='griha_pravesh_after_travel';TR='travel';BE='bride_entry';BP='bhoomi_pujan_shilanyas'
SAGAI_GUARD=' Scope: wooing/varana (sending wooers / choosing), not automatically a modern ring engagement; transfer to sagai is Interp.'
EV=[
 # ---- sagai / varana ----
 ('G1',S,'nakshatra','Varana (wooing) is to be done under Krittika, Svati or the Purva stars.'+SAGAI_GUARD,'MGS','ManGS_1,7.4','kṛttikā svāti pūrvairiti varayet'),
 ('G2',S,'nakshatra','Same varana star rule (Krittika, Svati, Purvas); independent Maitrayaniya-school witness.'+SAGAI_GUARD,'VGS','VGrs_10.3','kṛttikāsvātipūrvair iti varayet'),
 ('G3',S,'nakshatra','Kathaka school: varana under Krittika, Svati, Purvas.'+SAGAI_GUARD,'KGS','LGS_14,2','kṛttikāsvātipūrvair iti varayet'),
 ('G4',S,'ayana','Baudhayana: wooers (varan) are sent in udagayana.'+SAGAI_GUARD,'BGS','1.1.14','udagayana āpūryamāṇapakṣe puṇye nakṣatre yugmān brāhmaṇān varān prahiṇoti'),
 ('G5',S,'paksha','Baudhayana: wooers are sent in the waxing fortnight (apuryamana paksha).'+SAGAI_GUARD,'BGS','1.1.14','āpūryamāṇapakṣe'),
 ('G6',S,'nakshatra','Baudhayana: wooers are sent under a puṇya (auspicious) nakshatra; the list is not given in this sutra.'+SAGAI_GUARD,'BGS','1.1.14','puṇye nakṣatre yugmān brāhmaṇān varān prahiṇoti'),
 ('G7',S,'procedure','Baudhayana: an even number (yugman) of Brahmins are sent as wooers; if the girl is given together with gifts (dakshina), no wooers are sent (1.1.16).'+SAGAI_GUARD,'BGS','1.1.14–16','atha yadi dakṣiṇābhissaha dattā syānnātra varān prahiṇuyāt'),
 # ---- vivah ----
 ('G8',V,'nakshatra','Manava: marriage proper (upayama/udvaha) under Rohini, Mrigashira, Shravana, Shravishtha (Dhanishtha) and the Uttaras, or whatever is declared puṇya.','MGS','ManGS_1,7.5','rohiṇīmṛgaśiraḥ śravaṇāśraviṣṭhottarāṇītyupayame'),
 ('G9',V,'nakshatra','Varaha: marry under Mrigashira, Shravishtha, the Uttaras (no Rohini/Shravana in this witness; differs from ManGS 1.7.5 — kept unmerged).','VGS','VGrs_10.4','mṛgaśiraḥśraviṣṭhottarāṇīty upayamet'),
 ('G10',V,'nakshatra','Kathaka: upayama under Rohini, Mrigashira, Shravishtha, Uttaras (TITUS variant note records a reading without the plural ending).','KGS','LGS_14,8','rohiṇīmṛgaśiraḥ śraviṣṭhā uttarāṇīty upayame'),
 ('G11',V,'ayana','Kathaka: one should take a wife in udagayana.','KGS','LGS_14,1','udagayane bhāryāṃ vindeta'),
 ('G12',V,'nakshatra','Paraskara: (marriage) under Svati, Mrigashira or Rohini.','PGS','1.4.7','svātau mṛgaśirasi rohiṇyāṃ vā'),
 ('G13',V,'ayana','Paraskara: take the girl\'s hand in udagayana, waxing fortnight, on a puṇya day.','PGS','1.4.5','udagayana āpūryamāṇapakṣe puṇyāhe kumāryāḥ pāṇiṃ gṛhṇīyāt'),
 ('G14',V,'paksha','Paraskara: waxing fortnight for panigrahana.','PGS','1.4.5','āpūryamāṇapakṣe puṇyāhe kumāryāḥ'),
 ('G15',V,'ayana','Sankhayana: hand-taking in udagayana, waxing fortnight, on a puṇya day.','SGS','ŚGS_1.5.5','udag.ayana.āpūrya.māṇa.pakṣe.puṇya.ahe.kumāryai.pāṇim.gṛhṇīyāt'),
 ('G16',V,'paksha','Sankhayana: waxing fortnight for hand-taking.','SGS','ŚGS_1.5.5','āpūrya.māṇa.pakṣe'),
 ('G17',V,'ayana','Kausitaki: hand-taking in udagayana, waxing fortnight, puṇya day; the bride should have auspicious marks.','KauGS','1.1.8','udagayana āpūryamāṇapakṣe puṇyāhe kumāryai pāṇiṃ gṛhṇīyāt'),
 ('G18',V,'nakshatra','Gobhila: take a wife (dārān kurvīta) under a puṇya nakshatra; list not given here.','GGS','2.1.1','puṇye nakṣatre dārān kurvīta'),
 ('G19',V,'time_of_day','Gobhila general rule (paribhasha for grhya rites, not marriage-named): udagayana, waxing fortnight, auspicious day, before the turning of the day (forenoon); 1.1.4 adds "or as directed". Whether the marriage rite overrides this default is not stated in 1.1.3.','GGS','1.1.3–4',"udagayane pūrvapakṣe puṇye 'hani prāg āvartanād ahnaḥ kālaṃ vidyāt",{'source_activity_pair_support':'general_grhya_paribhasha_not_activity_named'}),
 ('G20',V,'ritu','Apastamba: all seasons are for marriage except the two Shishira months and the last summer (naidagha) month.','ApGS','1.2.12','sarvaṛtavo vivāhasya śaiśirau māsau parihāpyottamaṃ ca naidāgham'),
 ('G21',V,'nakshatra','Apastamba: all nakshatras declared puṇya (are allowed for marriage).','ApGS','1.2.13','sarvāṇi puṇyoktāni nakṣatrāṇi'),
 ('G22',V,'nakshatra','Apastamba: cows (the bride-gift) are taken under Magha; the bride is carried away (vyuhyate) under the Phalgunis (cf. RV 10.85.13).','ApGS','1.3.1–2','phalgunībhyāṃ vyūhyate'),
 ('G23',V,'nakshatra','Apastamba: a daughter one wants to be dear is given under Nishtya (= Svati, 1.3.5); "she becomes dear but does not come back" — stated as a Brahmana-based rule.','ApGS','1.3.3,1.3.5',"tāṃ niṣṭyāyāṃ dadyāt priyaiva bhavati"),
 ('G24',V,'masa','Varaha: all seasons for marriage, excluding the months Magha and Chaitra and the latter summer month. CONFLICTS with ApGS 1.2.12 (excludes both Shishira months) and BGS 1.1.19 — kept unresolved.','VGS','VGrs_3.13',"sarva ṛtavo vivāhe 'māghacaitrau māsau parihāpyottaraṃ ca naidāgham"),
 ('G25',V,'masa','Baudhayana: all months are for marriage.','BGS','1.1.18','sarve māsā vivāhasya'),
 ('G26',V,'masa','Baudhayana: some (eke) exclude Shuci, Tapas and Tapasya (month names; month equivalents not stated in the sutra). Attributed alternative to 1.1.18; no winner.','BGS','1.1.19','śucitapastapasyavarjamityeke'),
 ('G27',V,'nakshatra','Baudhayana: the marriage stars are Rohini, Mrigashira, Uttara Phalguni, Svati; Punarvasu, Tishya, Hasta, Shrona, Revati are for other prosperity rites (1.1.21).','BGS','1.1.20','rohiṇī mṛgaśīrṣamuttare phalgaunī svātīti vivāhasya nakṣatrāṇi'),
 ('G28',V,'sequence','Baudhayana: on the other puṇya stars, Brahmins (even number) are fed on the previous day for the prosperity rites (nandimukha/abhyudaya preliminary).','BGS','1.1.22','teṣu pūrvedyurevarddhipūrteṣu yugmān brāhmaṇān bhojayet'),
 ('G29',V,'ayana','Bharadvaja: marriage in udagayana ("udagayana is the gods\'"); 1.12.1 reports the alternative view dakshinayana ("of the fathers").','BhGS','1.11.2','udagayana upagṛhṇīta'),
 ('G30',V,'ayana','Bharadvaja alternative: dakshinayana is also known (aparam vijñāyate) because the rite is connected with the fathers. CONFLICTS with 1.11.2 within the same text; both retained.','BhGS','1.12.1','dakṣiṇāyana ityaparaṃ vijñāyate'),
 ('G31',V,'eclipses','Baudhayana Sesasutra: for marriage, chaula, upanayana, samavartana, simanta, agnyadhana and other auspicious rites, a shanti water (shantyudaka) is made; and on eclipse (grahoparaga) or planetary portent, one begins a shanti. Remedy, not a prohibition window; duration unstated.','BGSS','1.14.2','grahoparāge grahotpāte vā'),
 ('G32',V,'apavada','Baudhayana Sesasutra: people marry in the dark fortnight, on an inauspicious day, or impure; if one thinks he does not prosper by that marriage, he should perform the marriage again (punarvivaha). Remedial branch, not a permission.','BGSS','2.12.1',"vivāhaṃ kurvantyaparapakṣe 'śubhe dine vā"),
 ('G33',V,'nakshatra','Sankhayana: those who wish choose a nakshatra (kāmato nakṣatra eke) — attributed optionality.','SGS','ŚGS_1.1.7','kāmato.nakṣatra'),
 # ---- simanta ----
 ('G34',SI,'masa','Paraskara: simanta like pumsavana, in the first pregnancy, in the 6th or 8th month. CONFLICTS with AsvGS (4th), SGS (7th) — kept.','PGS','1.15.2–3',"prathamagarbhe māse ṣaṣṭhe 'ṣṭame vā"),
 ('G35',SI,'masa','Gobhila: simanta in the first pregnancy in the 4th, 6th or 8th month.','GGS','2.7.1–2',"caturthe māsi ṣaṣṭhe 'ṣṭame vā"),
 ('G36',SI,'masa','Khadira: simanta in the 4th or 6th month.','KhGS','2.2.24',"athāsyāścaturthe māsi ṣaṣṭhe vā sīmantonnayanam"),
 ('G37',SI,'masa','Kausitaki: simanta in the 7th month of the first pregnancy.','KauGS','1.14.1','saptame māsi prathamagarbhe sīmantonnayanam'),
 ('G38',SI,'masa','Kathaka: simanta in the 3rd month of pregnancy (garbhamasa).','KGS','LGS_31,1a','tṛtīye garbhamāse sīmantaṃ kārayate'),
 ('G39',SI,'paksha','Kathaka: on a puṇya day of the bright fortnight, or on a parvan.','KGS','LGS_31,2','śuddhapakṣasya puṇyāhe parvaṇi vā'),
 ('G40',SI,'masa','Baudhayana: simanta in the 4th month of the first pregnancy.','BGS','1.10.1','prathamagarbhāyāścaturthe māsi sīmantonnayanam'),
 ('G41',SI,'masa','Bharadvaja: simanta of the first-pregnant woman in the 4th month, waxing fortnight, puṇya nakshatra.','BhGS','1.21.1','prathamagarbhiṇyāścaturthe māsi sīmantaṃ kurvantyāpūryamāṇapakṣe puṇye nakṣatre'),
 ('G42',SI,'masa','Hiranyakesin: (simanta) of the first pregnancy in the 4th month, waxing fortnight, puṇya nakshatra.','HGS','2.1.1.2','prathamagarbhāyāścaturthe māsyāpūryamāṇapakṣe puṇye nakṣatre'),
 ('G43',SI,'masa','Agnivesya: simanta of first pregnancy in the 4th month, waxing fortnight, puṇya nakshatra.','AgGS','2.1.2.2','prathamagarbhāyāścaturthe māsyāpūryamāṇapakṣe puṇye nakṣatre'),
 ('G44',SI,'masa','Jaiminiya: simanta in the 4th, 6th or 8th month, in the former (bright) fortnight under a puṇya nakshatra, or under Hasta or the Uttaras.','JGS','JaimGS_1.7',"sīmantonnayanaṃ caturthe māsi ṣaṣṭhe 'ṣṭame vā pūrvapakṣe puṇye nakṣatre hastottarābhirvā"),
 ('G45',SI,'nakshatra','Jaiminiya: simanta under a puṇya nakshatra or under Hasta / the Uttaras.','JGS','JaimGS_1.7','puṇye nakṣatre hastottarābhirvā'),
 ('G46',SI,'masa','Vaikhanasa: simanta in the 8th month from garbhadhana; paksha and day as stated before (for pumsavana: shukla paksha, pure day, forenoon — VaiGS 1.3.11).','VaiGS','1.3.12',"garbhādhānādyaṣṭame māsi sīmantonnayanaṃ kuryātpakṣo dinaṃ ca vyākhyātaṃ pūrvavad"),
 ('G47',SI,'time_of_day','Vaikhanasa: by cross-reference (1.3.12 → 1.3.11), forenoon with shukla paksha and a pure day. Import of the forenoon clause through "pakṣo dinaṃ ca" is Interp.','VaiGS','1.3.11–12',"śuklapakṣe śuddhe 'hani pūrvāhne"),
 # ---- griha pravesh (new) / building ----
 ('G48',GN,'paksha','Bharadvaja: house entry (agarapravesha) in the waxing fortnight under a puṇya nakshatra.','BhGS','2.4.1',"agārapraveśaṃ vyākhyāsyāma āpūryamāṇapakṣe puṇye nakṣatre"),
 ('G49',GN,'nakshatra','Bharadvaja: house entry under a puṇya nakshatra (list not given in this sutra).','BhGS','2.4.1',"āpūryamāṇapakṣe puṇye nakṣatre 'ntarāgāre"),
 ('G50',GN,'time_of_day','Sankhayana house-entry rite (gṛhapraveśa): oblations with Rathantara verses in the forenoon, Vamadevya at midday, Brhat in the afternoon. Times of the oblation sets within the rite, not an entry-time window.','SGS','ŚGS_3.4.5–7','bṛhato.apara.ahṇe'),
 ('G51',GN,'sequence','Sankhayana: after the oblations he enters taking the eldest son and the wife, carrying grain (sahadhanyah).','SGS','ŚGS_3.4.9','jyeṣṭham.putram.ādāya.jāyām.ca.sahadhānyaḥ.prapadyeta'),
 ('G52',GN,'sequence','Kausitaki parallel: enters with the eldest son and the wife, with grain.','KauGS','3.3.6','jyeṣṭhaṃ putramādāya jāyayā saddadhānyāḥ prapadyate'),
 ('G53',GN,'procedure','Asvalayana: house entry (grhaprapadana) — one should enter the house carrying seeds.','AGS','AsvGS_2.10.1–2','bījavato.gṛhān.prapadyeta'),
 ('G54',GN,'sequence','Paraskara salakarman: the house is built on a puṇya day (3.4.2); he enters with permission of the Brahman (3.4.6); when finished he enters (niṣṭhitāṃ prapadyate, 3.4.18). Entry has no separate time in 3.4.','PGS','3.4.18','niṣṭhitāṃ prapadyate'),
 ('G55',GN,'nakshatra','Manava house (avasana) rite: he enters "as explained before" (yathā purastād vyākhyātam), i.e. by back-reference to ManGS 1.14.6 (entry on Rohini or Mula or a puṇya star). Whether the back-reference imports the star clause or only the procedure is Interp.','MGS','ManGS_2,11.16','prapadyate yathā purastādvyākhyātam',{'source_activity_pair_support':'cross_reference_interp'}),
 ('G56',BP,'paksha','Bharadvaja salakarman (house building): waxing fortnight, puṇya nakshatra.','BhGS','2.3.1','śālāṃ kārayiṣyamāṇa āpūryamāṇapakṣe puṇye nakṣatre'),
 ('G57',BP,'nakshatra','Hiranyakesin: one about to build a house — udagayana, waxing fortnight, under Rohini or the three Uttaras.','HGS','1.8.27.1','śālāṃ kārayiṣyannudagayana āpūryamāṇapakṣe rohiṇyāṃ triṣu cottareṣv'),
 ('G58',BP,'tithi','Paraskara: build the house on a puṇya day (tithi/day class not specified).','PGS','3.4.2','puṇyāhe śālāṃ kārayet'),
 ('G59',BP,'ritual_direction','Gobhila: door to the east for fame/strength, north for sons and cattle, south for all desires; not a west-facing door. Building orientation, not entry direction.','GGS','4.7.15–18','na pratyagdvāraṃ kurvīta'),
 # ---- after travel / travel ----
 ('G60',GT,'procedure','Sankhayana: on returning from a journey he looks at the house (gṛhān samīkṣate) with the verse "gṛhā mā bibhīta…", worships the domestic fire and speaks auspicious words (3.7.1–4). No timing stated.','SGS','ŚGS_3.7.1','atha.proṣya.āyan.gṛhān.samīkṣate'),
 ('G61',GT,'procedure','Kausitaki parallel: returning from a journey, he looks at the house.','KauGS','3.4.5','proṣyāyan gṛhān samīkṣate'),
 ('G62',GT,'procedure','Paraskara: having returned from a journey he approaches (worships) the house as before.','PGS','1.18.1','proṣyetya gṛhānupatiṣṭhate pūrvavat'),
 ('G63',GT,'procedure','Varaha: having been abroad, he should approach (worship) the house.','VGS','VGrs_17.22','viproṣya gṛhānupatiṣṭhet'),
 ('G64',GT,'sequence','Asvalayana: on return from a journey the father takes the son\'s head and mutters "aṅgād aṅgāt…" (parallels GGS 2.8.21, KhGS 2.3.13, ApGS 6.15.12, VGS 3.9). Sequence only.','AGS','AsvGS_1.15.9','pravāsād.etya.putrasya.śiraḥ.parigṛhya'),
 ('G65',TR,'procedure','Sankhayana: one without the srauta fires, about to travel, looks at the house (gṛhān samīkṣate).','SGS','ŚGS_3.6.1','anāhita.agniḥ.pravatsyan.gṛhān.samīkṣate'),
 ('G66',TR,'procedure','Asvalayana: before a long or dangerous journey, recite "sam pūṣann adhvanaḥ…".','AGS','AsvGS_3.7.10','mahāntam.adhvānam.eṣyan.pratibhayam.vā'),
 # ---- bride entry (vadhu-pravesha) ----
 ('G67',BE,'time_of_day','Manava: at the junction of the latter part of the day (evening twilight) he should bring (the bride) into the house.','MGS','ManGS_1,14.1','aparasminnahaḥ saṃdhau gṛhānpratipādayīta'),
 ('G68',BE,'nakshatra','Manava: enter the dwelling under Rohini or Mula, or whatever is declared puṇya.','MGS','ManGS_1,14.6','rohiṇyā mūlena vā yadvā puṇyoktam'),
 ('G69',BE,'nakshatra','Varaha: enter under Revati or Rohini, or whatever is declared puṇya. Differs from ManGS 1.14.6 (Mula) — kept.','VGS','VGrs_15.17','revatyā rohiṇyā yadvā puṇyoktam'),
 ('G70',BE,'time_of_day','Varaha: the bride is brought into the house at the junction of the latter part of the day.','VGS','VGrs_15.14','aparasyāhnaḥ saṃdhikāle gṛhān prapādayet'),
 ('G71',BE,'nakshatra','Kathaka: enter under Rohini or Mula, or what is declared puṇya.','KGS','LGS_28,4','rohiṇyā mūlena vā yad vā puṇyoktam'),
 ('G72',BE,'time_of_day','Manava: they enter the village with the cows at sunset, or according to the word of Brahmins.','MGS','ManGS_1,13.19','gobhiḥ sahāstāmite grāmaṃ praviśanti brāhmaṇavacanādvā'),
 # ---- other activities (Jayesh list: all activities, timing only) ----
 ('G73','pumsavana','nakshatra','Sankhayana: pumsavana in the 3rd month, under Pushya or Shravana.','SGS','ŚGS_1.20.1–2','puṣyeṇa.śravaṇena.vā'),
 ('G74','pumsavana','nakshatra','Bharadvaja: pumsavana in the 3rd month or from the 4th, under Tishya, Hasta, Anuradha, the Uttaras or Proshthapadas.','BhGS','1.22.1','tiṣyeṇa vā hastena vānurādhairvottarairvā proṣṭhapadair'),
 ('G75','pumsavana','masa','Vaikhanasa: pumsavana in the 4th month from garbhadhana, shukla paksha, pure day, forenoon. Differs from AsvGS/SGS 3rd month.','VaiGS','1.3.11',"caturthe māsi puṃsavanaṃ bhavati śuklapakṣe śuddhe 'hani pūrvāhne"),
 ('G76','namkarana','event_relative_day','Jaiminiya: namakarman in the bright fortnight under a puṇya nakshatra, or on the 12th (day); father or teacher gives the name.','JGS','JaimGS_1.9','athāto nāmakarma pūrvapakṣe puṇye nakṣatre dvādaśayāṃ vā'),
 ('G77','annaprashana','masa','Kathaka: annaprashana in the 6th month or when the teeth have appeared.','KGS','LGS_39,1',"ṣaṣṭhe māse 'nnaprāśanaṃ danteṣu vā jāteṣu"),
 ('G78','annaprashana','paksha','Vaikhanasa: annaprashana in the 6th month, shukla paksha, on a pure day.','VaiGS','1.3.22','ṣaṣṭhe māsyannaprāśanaṃ śuklapakṣe dine śuddhe'),
 ('G79','mundan_chudakarana','ayana','Vaikhanasa: chaula in the 1st or 3rd year, uttarayana, waxing fortnight, under a masculine-named (star).','VaiGS','1.3.23','cauḍakamuttarāyaṇe pakṣa āpūryamāṇe puṃnāmny'),
 ('G80','mundan_chudakarana','tithi','Manava (chaula context): udagayana, bright fortnight, puṇya nakshatra, except the 9th (tithi?) — "anyatra navābhyām" read by Interp. as excluding ninth tithis; cf. VGrs_3.13 navamīvarjam.','MGS','ManGS_1,21.1',"udagayane jyautsne puṇye nakṣatre 'nyatra navābhyām"),
 ('G81','mundan_chudakarana','tithi','Varaha: child rites (kumarakarmani) in shukla, udagayana, puṇya nakshatra, avoiding the 9th tithi.','VGS','VGrs_3.13','kumārakarmāṇi śukla udagayane puṇye nakṣatre navamīvarjam'),
 ('G82','ploughing','nakshatra','Asvalayana: plough the field under Uttara Proshthapada, the Phalgunis or Rohini.','AGS','AsvGS_2.10.3','kṣetram.prakarṣayed.uttaraiḥ.proṣṭhapadaiḥ.phālgunībhī.rohiṇyā.vā'),
 ('G83','ploughing','nakshatra','Paraskara: yoking the plough on a puṇya day or under Jyeshtha (Indra\'s star).','PGS','2.13.1',"puṇyāhe lāṅgalayojanaṃ jyeṣṭhayā vendradaivatyam"),
 ('G84','ploughing','nakshatra','Kausitaki: have agricultural work done under Rohini.','KauGS','3.13.1','rohiṇyāṃ kṛṣikarmāṇi kārayet'),
 ('G85','vastu_shanti','paksha','Jaiminiya: wishing increase of the house, perform grhashanti month by month, season by season or yearly, in the bright fortnight under a puṇya nakshatra.','JGS','JaimGS_2.6','puṇye nakṣatre gṛhaśāntimārabhetā'),
 ('G86','vehicle_purchase','nakshatra','Bharadvaja: mounting a (newly obtained) chariot — waxing fortnight, puṇya nakshatra. Chariot, not modern vehicle; transfer is Interp.','BhGS','2.29.1','atha rathārohaṇaṃ yadi rathaṃ labhata āpūryamāṇapakṣe puṇye nakṣatre'),
 ('G87','samavartana','nakshatra','Hiranyakesin: the graduation bath in udagayana, waxing fortnight, under Rohini, Mrigashira, Tishya, Uttara Phalguni, Hasta, Chitra or Vishakha.','HGS','1.3.9.3','udagayana āpūryamāṇapakṣe rohiṇyāṃ mṛgaśirasi tiṣya uttarayoḥ phalgunyorhaste citrāyāṃ viśākhayorvaiteṣu snāyāt'),
 ('G88','upakarma','nakshatra','Paraskara: upakarma when herbs appear, under Shravana on the Shravana full moon, or on the 5th of Shravana under Hasta.','PGS','2.10.2','oṣadhīnāṃ prādurbhāve śravaṇena śrāvaṇyāṃ paurṇamāsyāṃ'),
]
EDGES=[
 (['G32'],['VIVAH:factor:paksha'],'Marriage already performed in dark fortnight / inauspicious day / impure and the householder thinks it unprosperous (BGSS 2.12.1)','remedial_repeat_rite_not_permission','BGSS-local; does not license dark-fortnight marriage; target = Baudhayana-school paksha prescriptions only.'),
 (['G30'],['G29'],'Bharadvaja alternative view (aparam vijnayate)','attributed_alternative_no_winner','Both retained; the sutra states no ranking.'),
 (['G26'],['G25'],'eke (some) exclude Shuci/Tapas/Tapasya','attributed_alternative_no_winner','Both retained.'),
]
