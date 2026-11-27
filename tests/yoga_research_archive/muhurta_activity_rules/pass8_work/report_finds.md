- **Saṃskāra Ratnamālā (core-29) is now covered for every main activity.** Records come from page images, transcribed (TRANSCRIBED / status T), and each cites its printed page and scan image.
  - **Part 1 (ASS 39, 1899):**
    - upanayana pp.170–179
    - vedādhyayana pp.308–310
    - samāvartana pp.370–371
    - vivāha-kāla pp.456–475
    - pratikūla pp.480–482
    - vadhūpraveśa pp.567–569
    - garbhādhāna pp.680–681 and 694
    - gṛhakaraṇa, vāstuśamana and gṛhapraveśa pp.804–809
  - **Part 2** (found this pass on archive.org): puṃsavana p.811, sīmanta pp.821–822, jātakarma p.833, ṣaṣṭhī-pūjana p.846, nāmakaraṇa pp.849–851, first garment and karṇavedha pp.872–874, niṣkramaṇa p.886, upaveśana and annaprāśana pp.891–893, cūḍākarma pp.898–900, akṣarasvīkāra pp.904–905.
- **Previously no-record pairs that now have records:**
  - simantonnayana, chhathi_shashthi_puja (Bālatantra: 6th or 5th day, pradoṣa, night vigil), griha_pravesh_new, griha_pravesh_old and griha_pravesh_after_travel (SRM p.809: the entry rite serves both a new house and return from another village), and karnavedha, all in the Ratnamālā.
  - Baudhāyana GS 3.5.5 (vāstoṣpatīya before first occupying a new house) and 3.5.2 (vāstoṣpatīya before departing after a stay of ten or more).
  - Hiraṇyakeśi GS 1.8.27.9–10 (Anurādhā vāstuśamana, then the first fire inside the house at night).
- **Gṛhapraveśa timing (SRM p.807, from the second archive.org scan because the main scan lacks pp.806–807):**
  - Months: Nārada (Māgha, Phālguna, Vaiśākha, Jyeṣṭha good; Mārgaśīrṣa, Kārttika middling).
  - Nakṣatras: Ratnakośa.
  - Cāturmāsya ban: Jyotirgrantha.
  - Sun-nakṣatra exclusion: Mārtaṇḍa.
  - Day vs night: Vasiṣṭha.
  - Uttarāyaṇa for a permanent house, any time for a thatched one.
- **Day/night by type of entry (SRM p.567, Smṛtisāgara / Jyotirnibandha):**
  - bride entry at night;
  - new house by day;
  - repaired old house by night or day.
- **Explicit exemptions from the general gates:**
  - garbhādhāna: "nātra guruśukrāstamalamāsādiniṣedhaḥ" (p.694);
  - nāmakaraṇa at its prescribed time ignores malamāsa and combustion, and within the 12 days ignores tithi and nakṣatra quality (p.850);
  - Bṛhaspati (p.851): any act whose time is fixed by month or day count is not barred by Jupiter or Venus combustion;
  - Māṇḍavya (p.569): combustion is no bar for daily travel, an old house, rites up to annaprāśana, or bride entry;
  - Lalla (p.568): no pratiśukra for return into one's own house or town, at marriage, or for a new bride;
  - adhika-māsa permitted for sīmanta, puṃsavana and jātakarma (p.833).
- **Precedence statements:**
  - SRM p.179: "mukhyo vidhiḥ svaśāstrokta itaraḥ syāt tu saṃkaṭe";
  - SRM p.474: the Rājamārtaṇḍa sāpekṣa/nirapekṣa method;
  - SRM p.850: the primary time window overrides the quality checks.
- **Keyword-miss correction:** the Baudhāyana travel nothing-found entry (B11b) was withdrawn because the regex missed "prayāsyan" (GS 3.5.2). The travel keyword set was widened (prayāsy|prayāṇ|pravatsy|yāsyan) and re-run over every travel nothing-found text, and no other timing hit was found. This is logged in the ledger notes and the backup is `pass8_work/nf_bak_before_B38.json`.
- **Data fix:** the 101 Part 2 records had inherited the Part 1 URL. They were repointed to the Part 2 item (backup `pass8_work/rules_pass8_additions.bak_before_p2url.json`).

**Saṃskāra Kaustubha (B41–B47, 85 records, 3 nothing-found):**
- Kāla sections were transcribed from the page images for puṃsavana, sīmanta, nāmakaraṇa, cradling, annaprāśana, karṇavedha, cūḍā, akṣarasvīkāra, upanayana (with Veda-wise nakṣatra lists), vivāha, vāgdāna, vadhūpraveśa and dvirāgamana.
- **Kṣaya-pakṣa (n419, Jyotirnibandha):** no upanayana, marriage, house-starting or travel in a fortnight of 13 days. Caṇḍeśvara gives the same rule for marriage. A kṣaya-pakṣa detector is needed.
- **Vadhūpraveśa (n479–480):**
  - even days 6/8/10 after the wedding (Nārada), or an even tithi within 16 days;
  - inside that window, nakṣatra, tithi, yoga and weekday need not be checked (an exemption window);
  - Māṇḍavya: guru-śukra combustion is no bar.
- **Dvirāgamana (n480):** Māgha, Phālguna or Vaiśākha, bright fortnight (Ṛkṣoccaya). Pratiśukra applies only to dvirāgamana. A conflicting "no pratiśukra at dvirāgamana" line is recorded with W.
- **Performer-state prohibition (n88, Kālavidhāna):** the husband of a pregnant woman must avoid long journeys, house-building, marriage and shaving.
- Gṛhapraveśa (new, old and after travel) has no timing rule in Kaustubha; these are recorded as nothing-found.

**Saṃskāra Gaṇapati (Rāmakṛṣṇa Paṇḍit, 1938; B48–B53, 116 records):** every record was checked on the page image (leaf ↔ printed page verified per page; the item's page_numbers.json is unreliable). One OCR attribution was wrong (n297 reads "Vātsya" in OCR; the image has Vasiṣṭha), so image checking was necessary.
- Vivāha and vāgdāna (n277–n300): Śaunaka's general prohibition, portents of 7 nights, Śrīpati's uttarāyaṇa rule, Śrīdhara's season by varṇa, Nārada's months, the Ārdrā–Svāti Sun bar, first-born in Mārgaśīrṣa/Jyeṣṭha (Bhāradvāja), Vasiṣṭha tithis and nakṣatras, Garga amā/riktā/viṣṭi, Vyāsa/Vṛddhagarga weekdays.
- Sīmanta (n493–494), nāmakaraṇa (n632–633, with the Dharmapravṛtti exemptions), karṇavedha (n651–652), annaprāśana (n658–660, months by sex), cūḍā (n686–688, galagraha), akṣarārambha (n703–704), upanayana (n721–728: ayana, season, re-initiation, months, Caitra exemption, Veda-wise weekdays, nakṣatras).
- Gṛhapraveśa and travel (n277, n399): Venus direction for travel; Lalla's no-pratiśukra exemption; Māṇḍavya's asta exemption; Jyotirnibandha "house and marriage not in the same year"; day vs night entry.
- Post-hoc fixes to four interpretation strings: an unverified "CONFLICT with SRM p.567–569" was removed; "padabandhana" and the Nārada/Varāha Veda-lord conflict are marked W.

**Saṃskāra Ratnamālā leftovers:** vāgdāna (B54, Kaśyapasaṃhitā at p.529, image n536): pañcāṅga purity, Moon and tārā strength, marriage nakṣatras, not Tuesday, avoid riktā/8th/9th. The sāgnika pravāsa section (pp.792–803, leaves 799–809) was read in OCR only: procedure for an āhitāgni's absence, no timing. No NF entry was written because Ratnamālā travel already has records.

**Naiṣadhīyacarita (B55, 6 records, 13 nothing-found):** better copies used: the sa.wikisource typed e-text of all 22 cantos, and the NSP 1933 edition with Nārāyaṇa's Prakāśa (page images).
- 15.8: the assembly of mauhūrtikas announces the marriage aṃśaka; Nārāyaṇa: "aṃśakaṃ vaivāhikaṃ lagnam", full jāmitra-guṇa, free of the defects of Venus/Jupiter rising and setting, and the śrauta/smārta preliminaries timed to the muhūrta (p.556, n582). All tagged narrative_attestation_not_rule.
- 16.13 comm.: puṇyāha glossed as "śubhanakṣatrādiyukta-puṇyadina" (p.588). 14.62 comm.: rāśikūṭa (ṣaḍaṣṭaka) matching and the same-pravara bar (p.539).
- Qualified NF for the other 13 activities: Nārāyaṇa read in OCR outside the viewed pages; Mallinātha's Jīvātu for cantos 12–22 not obtained (only its readings cited in NSP footnotes).

**Brāhmaṇas (B56, 35 records):**
- TB 1.5.2.3: give a daughter under Niṣṭyā (Svāti) if she is to be dear to her husband; "she does not come back" (vivah, direct).
- TB 1.5.2.4: send out a fighter under Abhijit for an unconquerable win (travel, contextual; W on "yātayet").
- TB 1.5.2.6: do not settle (āvasyet) or sacrifice at an ill-named place (griha_pravesh_new, entry type unspecified; location, not time; W).
- TB 1.5.2.1 and 1.5.2.7–9: "whatever one is about to do" (yatkārī syāt) — do it under the deva-nakṣatras (Kṛttikā–Viśākhā), at dawn while the nakṣatra is still visible. Recorded for all 14 main activities with tag general_rule_all_acts_scope_stated_by_source (28 records). **The Brāhmaṇa row is closed mostly by these general rules**; only vivah, travel, griha_pravesh_new, namkarana and upanayana have activity-specific evidence.
- ŚB 6.1.3.9: name a son once born; ŚB 14.9.4.25 (BĀU): secret name inside the birth rite; ŚB 11.5.4.6–12: Sāvitrī taught a year / 6 months / 24, 12, 6 or 3 days after upanayana, but at once to a brāhmaṇa. KB 7.3.7: no name for an unborn child.
- Swept with no find: AB, PB, Mantra, Daivata and Vaṃśa Brāhmaṇas, Gopatha (GB 1.2.23 lists the saṃskāras without timing).

**Śrauta Sūtras (B58, 14 nothing-found):** Āpastamba, Baudhāyana (with Pravarādhyāya), Hiraṇyakeśi, Mānava, Kātyāyana, Vaitāna, Āśvalāyana and Śāṅkhāyana ŚS swept. Hits are pravāsa procedures of the agnihotrin, pravara (marriage-compatibility) lists, the birth-fire passage MānŚS 8.4.3 and battle offerings; none carries timing for a main activity.

**Core non-gating recheck (B57, 69 corrections):** all 69 core non-gating records re-verified in their local copies; all kept (42 as non-gating ritual instruction or scope note, 27 as non-resolving evidence). Four local copies were missing and were re-located (NAMKARANA-009, NAMKARANA-011, TRAVEL-009, NEW_GRAIN_EATING-002). Cross-links noted: GRIHA_PRAVESH_NEW-043 → time in GRIHA_PRAVESH_NEW-042; GRIHA_PRAVESH_NEW-047 → BRIDE_ENTRY-007; SAGAI_VAGDANA-028/029 → B54.

**Extended priority-1 records (B59–B65, 140 corrections; all 140 dispositioned):** MC 34 (B59, Joshi-edition Pīyūṣadhārā page images), NP 1.56 20 (B60), Nārada Saṃhitā 17 (B61, Khemraj 1906 images), Varāhamihira works 21 (B62), Agni/Viśvakarma/Kāmika 12 (B63), Kālaprakāśikā 8 + Vidyāmādhavīya 7 (B64), Muhūrta Mārtaṇḍa 4, Muhūrta Gaṇapati 4, Nirṇayasindhu 4, the unidentified travel compilation 3, Muhūrta Prakāśa 2, Hemādri 1 (B65). Main finds this turn:
- KP defines Gulika (Saturn's 1/8 of the day, weekday-lord order) and a tithi-based Pradhosham; Veda lords Jupiter/Venus/Mars/Mercury; the Māgha praise-and-prohibition on one page is a real conflict.
- The Mārtaṇḍa-vallabha commentary (IA djvu OCR) reads "ādyaḥ pakṣaḥ" as the bright fortnight and "sat" in 3.4 as "free of malefics" (OCR, W until the page image is read).
- The travel compilation's Hindi ṭīkā settles "ripor-jayārthinām": the right-hand yoginī is only for enemy conquest.
- Nirṇayasindhu ārogya-snāna: the Sanskrit "bahule pakṣe" governs over the Marathi "Śukla".
- Muhūrta Gaṇapati: the IA djvu text is unusable OCR; its 4 records stay as they were (no page re-read).

**Extended non-gating recheck (B66, 189 corrections):** 155 re-verified in a local copy and kept (81 non-gating, 74 non-resolving; 16 local copies re-located); 33 kept on the record's own text but not re-verifiable (no quote in the record, or no local copy holds it: Kāmika, Matsya, Agni, Muhūrta Gaṇapati, NS no-quote records); 1 flagged for reclassification: PROPERTY_PURCHASE-001-P3C02 (KP: the weekday lord in the lagna at the transaction — computable with planet positions).

**New-pair sweep (B67–B69):**
- MC: the 9 open activities closed: 16 records for bath_after_illness (2.40 with the Pīyūṣadhārā: the "vi-" negates the nine stars), namkarana (5.11; the commentary says "ādi" includes nāmakarma; Vasiṣṭha's kendra rule), debt_repayment (Jyotiḥprakāśa quoted on 2.27: clear a debt on Tuesday), medicine_preparation, property_purchase and vehicle_purchase (contextual); nothing-found for chhathi, legal_matters, surgery.
- NP 1.56: the 47 open activities closed: 62 records for 23 activities (the saṃskāra section 315–372, the nakṣatra-activity list 179–189, the lagna-activity list 290–302, samāvartana 391–394, vāstu-pūjā 713) and 24 nothing-found.

### B70–B72 (Nārada Saṃhitā new pairs; work-name map; Agni Purāṇa 121)
- **NS (B70), from Khemraj 1906 page images** (transcriptions appended to `sources/pass8/ns/transcriptions_pass8_ns.txt`):
  - karṇavedha stars (6.35, Hindi gloss; the root verse is hidden in the scan);
  - kanyā-varaṇa / betrothal (28.1: pañcāṅga purity, Moon and tārā strength, marriage stars or lagna);
  - vadhū-praveśa on the 10th or an even day (29.162);
  - bath after illness: avoid lists of stars and weekdays (6.45). This confirms the corrupt NP 1.56.189 reading.
  - **Contextual matches:**
    - horse trade, stars and Sunday (6.37);
    - grain storing in Viśākhā (6.18);
    - tithi-list items for shop/trade, service, land, ornaments and agnyādhāna (4.10–4.16);
    - vāstu-pūjā the day before house entry;
    - a king's return-from-journey entry following the new-house muhūrta (navavāstupraveśa v.1–2, PDF 241).
  - 19 activities have no NS rule (OCR-based search, so each miss is W).
- **Agni Purāṇa 121 (B72):** 40 records over 24 newly covered activities.
  - Includes boat building (tithis), loans (stars where lent money is lost), royal consecration, harvest, grain in/out, new clothes, jewellery wearing, upanayana, vidyārambha in the 5th year, samāvartana, medicine, and the bath after illness.
  - **Conflict:** AP 121.14–15 *prescribes* bathing after illness on Tue/Sun/Sat in a star list that does not match the NS/NP avoid lists (NS avoids Mon/Fri). Candidate for the conflicts register.

### B73–B78 (Agni Purāṇa rest; Vivāhapaṭala; Yātrā works; Kauthuma GS)
- **Conflict P8-C01 opened** in the new register `conflicts_pass8.json`. It sets AP 121.14–15, which prescribes a bath after illness, against NS 6.45, NP 1.56.189 and MC 2.40, which list the times to avoid. The readings are kept verbatim and left unresolved.
- **Agni Purāṇa (B73):**
  - saṃskāra times in ch.153: even nights; sīmanta in the 6th or 8th month; jātakarma before the cord is cut; naming after the impurity ends;
  - upākarma on the Śrāvaṇa full moon with Śravaṇa, or in Hasta (162.9–10);
  - tree-planting stars (vṛkṣāyurveda 281.3–4);
  - stars for starting a water reservoir (281.5);
  - stars and seasons for the first riding of horses (287.2–3);
  - the mourner's shave on the 10th day (157.39).
  - With 22 NF entries, the Agni Purāṇa is now at 0 open pairs.
- **Vivāhapaṭala (B74):** a marriage-only text, closed with 58 NF entries backed by a sweep of its full text.
- **Ṭikanikayātrā (B75) and Bṛhadyātrā (B77):** the karaṇa vaṇij is allowed only for trade (TY 3.1 = BY 6.1). BY 15.1 gives a 7-day programme of rites before the march.
- **Yogayātrā (B76):** travel rules (5.3, 5.9, 5.11, 5.12, 5.27–33, 5.34) and the king's shave every 5th day (2.35).
- **Kauthuma GS (B78):** times for garbhādhāna, puṃsavana, jātakarma, naming, candropasthāna, annaprāśana, the 3rd-year vapana and upanayana in the 8th year. The e-text is corrupt, so several readings are marked W.
- **Kauśika-paddhati (B79):** Keśava gives naming on the 11th or 12th day, after 100 nights, or in a puṇya star; niṣkramaṇa in the 4th month; annaprāśana in the 6th (Paiṭhīnasi), with the child seated on the ground first; cūḍākaraṇa in the 2nd year; upanayana in the 5th or 8th year from conception and in spring; upākarma on the Śrāvaṇa or Proṣṭhapada full moon in Abhijit; jātakarma before the child takes the breast; pārvaṇa homa on the full and new moon; ploughing the day after kṛṣikarma; healing rites at dawn. The godāna and abhicāra-dīkṣā records are marked W.
- **Bṛhatsaṃhitā (B80):** the nakṣatra-class lists in 97.6–11 cover abhiṣeka, trade, medicine, vehicles, clothes, ornaments and movable work; 97.15 covers saṃskāra, dīkṣā and mekhalā; 97.16 covers house building and entry by lagna. The karaṇa lists in 99.3–5 cover houses, agriculture, trade, medicine and cattle. Marriage is in 99.7–8 and the godhūli hour in 102.13; image installation in 59.20–21; starting a well in 53.123; tree planting in 54.6 and 54.31; ṛtu nights in 77.23–26.
- **Kālaprakāśikā (B81–B85, English translation by Subramonia Iyer, 1917; quotes are verbatim from the OCR text layer, with errors left as they are):**
  - Child rites: jātakarma, naming, cradling, niṣkramaṇa, rice feeding, ear-boring.
  - Cūḍā and shaving; alphabet; upanayana; Veda study (including pradoṣa); samāvartana bath.
  - Marriage: the ten porutthams; ayana, stars, tithis, signs and weekdays; Jupiter and Venus rising and setting.
  - Niṣeka, puṃsavana and sīmanta.
  - Agriculture: ploughing (stars counted from the Sun), sowing (stars counted from Venus), harvest, gathering and drawing grain.
  - Wealth and goods: treasure, loans of gold, cattle, horses and elephants, contested land; new-grain meal, new clothes, ornaments, making jewels.
  - Building: foundation and gṛhapraveśa (the text does not separate new and old houses).
  - Kingship and worship: coronation, riding, installing a deity.
  - Travel: Sun signs, stars with ghaṭikā exceptions, śūla by star, tithi and weekday, pañcaka; home-coming on the 8th day; bath after illness.
  - The KP bath-after-illness stars and weekdays agree with the NS 6.45 avoid list (no new conflict).
  - The remaining 11 activities are closed with NF entries backed by English-regex sweeps of the full text.
- **Muhūrta Mārtaṇḍa (B86–B87)**: 58 records from the djvu OCR of the Mārtaṇḍavallabha edition. They are quoted verbatim from the OCR (VQ) and every one is W, because none was checked against the page images.
  - B86 covers the saṃskāras.
  - B87 covers puṃsavana, vadhū-praveśa, agnyādhāna and siṃhastha-guru, the gṛha section (śilānyāsa pañcaka, months), and the samiśra section. The samiśra section covers coronation, devasthāpana, sevā, kṛṣi, sowing, reaping, navānna, the animal trade, the horse trade, clothes and ornaments, selling goods, medicine, blood-letting and wounds, the bath after illness, the divya ordeal, wells, tree planting and mantra-sādhana. B87 also adds upākarma from the anadhyāya section.
  - The MM bath-after-illness avoid list agrees with NS 6.45, so there is no new conflict.
  - The remaining 9 activities are closed with NF entries backed by Devanagari-regex OCR sweeps; a miss is W.
- **Muhūrta Gaṇapati page images (B88)**: the 4 gap records were re-read from the 1885 Naval Kishore page images (per-leaf IA page service) and hand-transcribed in `sources/pass8/mg/transcriptions_mg_pass8.txt`.
  - UPANAYANA-032: the tension stays. v.107 prohibits the dark fortnight, and v.97 gives it only as the "kecit" (others') view.
  - GRIHA_PRAVESH_NEW-034: the note "orb not stated" is corrected. MG 14.75–77 give the bālya and vārdhaka periods in days. A new record was added.
  - GRIHA_PRAVESH_NEW-038: "vijanurbhāṣṭame'ṅgake" is confirmed on the page, but its referent stays unresolved.
  - BOAT_BUILDING-004: confirmed on the page; the good-lagna class is not stated.
- **Vidyāmādhavīya (B89–B90)**: 53 records from the DLI djvu OCR of vols. I–III, all W.
  - B89 covers the ch.6 saṃskāras, upanayana, vidyārambha and upākarma.
  - B90 covers the nakṣatra, pāda and yoga work lists, gṛhārambha months, kṛṣi, dīkṣā, pratiṣṭhā, ornaments, gold, clothes, medicine, blood-letting, the bath after illness (Monday and Friday avoided, which agrees with NS), cows, vehicles, debt release, disputes and service.
  - 13 activities are closed with NF entries backed by Devanagari-regex sweeps; the hits holding a time term were read.
- **Muhūrta Prakāśa (B91–B93)**: 44 records from the IA djvu OCR (mūla plus Hindi bhāṣāṭīkā), all W.
  - The nānā-muhūrta section covers clothes, shaving, coronation, chariot work, cows, the shop, the granary, ploughing, dīkṣā, the sevā-cakra, medicine and the kūpa-cakra.
  - The saṃskāra section runs from niṣeka to upanayana.
  - The other sections cover ṛṇa (loans and debt), dvirāgamana, vadhū-praveśa, gṛhārambha, vāstu-pūjā, pratiṣṭhā months, tree planting, agni-vāsa and the bath after illness. The bath avoid list agrees with NS, so there is no new conflict.
  - 18 activities are closed with NF entries backed by Devanagari-regex sweeps.
