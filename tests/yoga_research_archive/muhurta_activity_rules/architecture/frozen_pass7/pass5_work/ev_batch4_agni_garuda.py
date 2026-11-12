"""Pass5 batch4: Agni Purana ch.121, 126-127, 154 and Garuda Purana 1.59-61 (GRETIL typed witnesses, purana class).
VQ quotes verbatim incl. e-text typos and editorial footnote markers like '(1)' where they occur inside the quoted span."""
GR='https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/'
SRC={
 'AP':dict(source_work='Agni Purana',source_class='purana',text_type='purana_jyotisha_and_samskara_chapters',edition='GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated',url=GR+'sa_agnipurANa.htm',witness='agnipurana_gretil',local_copy='sources/pass5/gretil_txt/sa_agnipurANa.txt'),
 'GP':dict(source_work='Garuda Purana',source_class='purana',text_type='purana_jyotisha_chapter',edition='GRETIL e-text sa_garuDapurANa (Sansknet input; GRETIL source: Bombay Venkatesvara Steam Press or reprint); labels garp_1,ch.verse; not print-collated',url=GR+'sa_garuDapurANa.htm',witness='garudapurana_gretil',local_copy='sources/pass5/gretil_txt/sa_garuDapurANa.txt')}
V='vivah';GN='griha_pravesh_new';TR='travel';BP='bhoomi_pujan_shilanyas';S='sagai_vagdana'
GA={'source_activity_pair_support':'general_rule_all_acts_scope_stated_by_source'}
EV=[
 ('A1',V,'guru_shukra_asta','When Jupiter or Venus is set (at marriage) the man or woman dies.','AP','121.4cd','jīve bhṛgau cāstamite mriyate ca pumān striyā'),
 ('A2',V,'other_doshas','Marriage not praised when the Sun is in Jupiter\'s sign or Jupiter in the Sun\'s sign (Leo) — causes the girl\'s widowhood.','AP','121.5','gurukṣetragate sūrye sūryakṣetragate gurau'),
 ('A3',V,'other_doshas','Jupiter\'s aticara: three fortnights; retrograde: four months — no vrata or marriage (anchor of the windows not defined).','AP','121.6','vratodvāhau na kurvīta gurorvakrāticārayoḥ'),
 ('A4',V,'masa','Not in Chaitra or Pausha.','AP','121.7ab','caitre pauṣe na riktāsu harau supte kuje ravau'),
 ('A5',V,'chaturmas','Not while Hari sleeps.','AP','121.7ab','harau supte'),
 ('A6',V,'vara','Not on Tuesday or Sunday.','AP','121.7ab','kuje ravau'),
 ('A7',V,'tithi','Not on rikta tithis.','AP','121.7ab','na riktāsu'),
 ('A8',V,'paksha','Inauspicious at the waning/new Moon (candrakṣaya); exact phase limit not defined.','AP','121.7cd','candrakṣaye cāśubhaṃ syāt'),
 ('A9',V,'time_of_day','Twilight time (sandhyakala) is auspicious (for marriage, in this verse context).','AP','121.7cd','sandhyākālaḥ śubhāvahaḥ'),
 ('A10',V,'nakshatra','Rohini, the Uttaras, Mula, Svati, Hasta, Revati.','AP','121.8ab','rohiṇī cottarā mūlaṃ svātī hasto \'tha revatī'),
 ('A11',V,'lagna','121.8cd "tule na mithune śasto vivāhaḥ" — either "in Libra and Gemini marriage is praised" or a negation; reading UNRESOLVED (possible e-text corruption of "tulena"?). Do not compute.','AP','121.8cd','tule na mithune śasto vivāhaḥ parikīrtitaḥ'),
 ('A12',V,'nakshatra','Avoid a pierced (viddha) star in marriage, karnavedha, vrata, pumsavana, annaprashana and first chuda.','AP','121.9','biddharkṣañca vivarjayet'),
 ('A13',V,'chaturmas','No marriage while Keshava sleeps.','AP','154.13ab','praśupte keśave naiva vivāhaḥ kārya eva hi'),
 ('A14',V,'bhadra','Not in Pausha, Chaitra, on Tuesday, rikta, or Vishti.','AP','154.13cd','poṣe caitre kujadine riktāviṣṭitatho na ca'),
 ('A15',V,'guru_shukra_asta','Not when Venus or Jupiter is set; not when the Moon is afflicted by a planet.','AP','154.14ab','na śukrajīve \'stamite na śaśāṅke grahārdite'),
 ('A16',V,'yoga','Not in a star joined by Sun, Saturn or Mars, nor one struck by Vyatipata.','AP','154.14cd','vyatīpātahate na hi'),
 ('A17',V,'nakshatra','Marriage stars: Mrigashira, Magha, Svati, Hasta, Rohini, three Uttaras, Mula, Anuradha, Revati (deity names; decoding Interp.). Differs from 121.8 (adds Mrigashira, Magha, Anuradha) — kept.','AP','154.15','uttarātritayaṃ mūlaṃ maitraṃ pauṣṇaṃ vivāhabhaṃ'),
 ('A18',V,'lagna','A "human" (manusha) lagna and navamsha is auspicious (sign classes not enumerated here).','AP','154.16ab','mānuṣākhyas tathā lagno mānuṣākhyāṃśakaḥ śubhaḥ'),
 ('A19',V,'lagna_shuddhi','Sun, Saturn, Mercury praised in 3/6/10/11/8(?); Mars not in 8th; Venus in the 6th not praised.','AP','154.16cd–18ab','ṣaṣṭhaḥ śukro na śasyate'),
 ('A20',V,'sequence','The fourth-day rite (caturthika) is likewise done under the marriage star.','AP','154.18cd','vaivāhike bhe kartavyā tathaiva ca caturthikā'),
 ('A21',V,'procedure','On the wedding day a (figure of a) woman made of potter\'s clay is worshipped at a water body with music etc. (reading of 154.12 Interp.).','AP','154.12','vaivāhike \'hni(1) kurvīta kumbhakāramṛdā śucīṃ'),
 ('A22',V,'lagna','Dual signs (Gemini, Virgo, Pisces, Sagittarius) are always good in all acts — travel, trade, battle, marriage, seeing the king.','AP','127.17–18','yātrāvāṇijyasaṅgrāme vivāhe rājadarśane'),
 ('A23',V,'yoga','Yoga ghatikas: avoid 3 of Vishkambha, 5 of Shula, 6 of Ganda/Atiganda, 9 of Vyaghata/Vajra; Parigha and Vyatipata the whole day; Vaidhriti the whole day — avoid travel, battle etc. CONFLICTS with Garuda 1.59.42 (5/7/6/9) and NP 1.56.214–215 — kept.','AP','127.1–2','viṣkumbhe ghaṭikāstisraḥ'),
 ('A24',TR,'yoga','Same yoga-ghatika rule explicitly for travel and battle (yātrāyuddhādi).','AP','127.2cd','vaidhṛte taddinañcaiva yātrāyuddhādikantyajet'),
 ('A25',TR,'lagna','Dual-sign lagnas good for travel (with trade, battle, marriage).','AP','127.17–18','yātrāvāṇijyasaṅgrāme'),
 ('A26',TR,'nakshatra','The five kshipra/chara stars (Ashvini, Revati, Svati, Dhanishtha, Shatabhisha per 126.13cd) should be used by one wishing to travel; kshipra best for travel (126.16).','AP','126.14ab','kṣiprāṇi pañcabhānyeva yātrārthī'),
 ('A27',TR,'nakshatra','Purva triad, Dhanishtha, Ardra, Krittika, Mrigashira, Vishakha, Ashlesha, Ashvini: "yātrāsiddhi" — list as in the e-text; conflicts with 126.14 and with the common bans on Ardra/Ashlesha/Krittika; reading/sense UNVERIFIED.','AP','121.43','yātrāsiddhistu sampadā'),
 ('A28',GN,'nakshatra','House entry under Dhanishtha, Uttaras, Shatabhisha (vāruṇa).','AP','121.41cd','gṛhapraveśanaṃ kuryāddhaniṣṭhottaravāruṇe'),
 ('A29',GN,'panchaka','Panchaka-related: the source\'s Shravana-panchaka ban in 121.41ab is stated for gathering grass and wood (fire, fear, disease…); the very next half-verse names Dhanishtha and Shatabhisha (panchaka stars) for house entry. No panchaka ban on house entry is stated here.','AP','121.41','saṅgrahe tṛṇakāṣṭhānāṃ kṛte śravaṇapañcake'),
 ('A30',BP,'masa','House (building) auspicious in months other than Chaitra, Jyeshtha, Bhadra, Ashvina, Pausha, Magha.','AP','121.37','māghaṃ caiva parityajya śeṣamāse gṛhaṃ śubhaṃ'),
 ('A31',BP,'nakshatra','Griharambha stars: Ashvini, Rohini, Mula, three Uttaras, Mrigashira, Svati, Hasta, Anuradha.','AP','121.38','svātī hastānurādhā ca gṛhārambhe praśasyate'),
 ('A32',BP,'adhika_masa','Avoid house work (gṛhakarma) when Jupiter is in Leo, in gurvaditya, in malimluca (intercalary month), and when Venus is child/old/set.','AP','121.39–40','siṃharāśigate jīve gurvāditye malimluce'),
 ('A33',GN,'adhika_masa','Same 121.39–40 ban on gṛhakarma (house work) in malimluca; whether "gṛhakarma" includes entry is Interp.','AP','121.39–40','gurvāditye malimluce'),
 ('A34',GN,'guru_shukra_asta','121.40: avoid gṛhakarma when Venus is child, old or set (entry inclusion Interp.).','AP','121.40ab','bāle vṛddhe \'stage śukre gṛhakarma vivarjayet'),
 ('A35',V,'regional','(none)','AP','—',''),
 # Garuda
 ('G1',V,'nakshatra','Auspicious always for giving the girl (kanyapradana), travel and installations: Mrigashira, Ashvini, Chitra, Pushya, Mula, Hasta.','GP','1,61.12','kanyāpradāne yātrāyāṃ pratiṣṭhādiṣu karmasu'),
 ('G2',TR,'nakshatra','Travel stars: Mrigashira, Ashvini, Chitra, Pushya, Mula, Hasta always good (with kanyapradana, installations).','GP','1,61.12','mṛgāśvicitrāpuṣyāśca mūlā hastā śubhāḥ sadā'),
 ('G3',TR,'disha_shool','Directional star groups: seven from Krittika go east, from Magha south, from Anuradha west; north travel praised in the seven from Dhanishtha.','GP','1,61.10–11','kṛttikādau ca pūrveṇa saptarkṣāṇi ca vai vrajet'),
 ('G4',TR,'chandra_bala','Moon from the janma rashi: 1st contentment, 2nd no peace, 3rd royal honour, 4th quarrel, 5th gain of woman, 6th wealth, 7th pleasure, 8th danger to life, 9th treasury, 10th success, 11th victory, 12th death. Context is the travel/yatra section (activity-scope of this list Interp.).','GP','1,61.6–9','aṣṭame prāṇasandeho navame kośasañcayaḥ'),
 ('G5',V,'yoga','General: avoid 5 ghatikas of Vishkambha, 7 of Shula, 6 of Ganda/Atiganda, 9 of Vyaghata/Vajra; Vyatipata, Parigha, Vaidhriti day by day — avoid all acts. CONFLICTS with Agni 127.1 (3/5) and NP 1.56.214 — kept.','GP','1,59.42–43','viṣkambhe ghaṭikāḥ pañca śūle sapta prakīrtitāḥ',GA),
 ('G6',TR,'yoga','Same Garuda general yoga-ghatika rule (all acts).','GP','1,59.42–43','etai mṛtyuyutā hyeṣu sarvakarmāṇi varjayet',GA),
 ('G7',S,'yoga','Same Garuda general yoga-ghatika rule (all acts).','GP','1,59.42–43','etai mṛtyuyutā hyeṣu sarvakarmāṇi varjayet',GA),
 ('G8',GN,'yoga','Same Garuda general yoga-ghatika rule (all acts).','GP','1,59.42–43','etai mṛtyuyutā hyeṣu sarvakarmāṇi varjayet',GA),
 ('G9','simantonnayana','yoga','Same Garuda general yoga-ghatika rule (all acts).','GP','1,59.42–43','etai mṛtyuyutā hyeṣu sarvakarmāṇi varjayet',GA),
]
EV=[e for e in EV if e[0]!='A35']
EDGES=[]
