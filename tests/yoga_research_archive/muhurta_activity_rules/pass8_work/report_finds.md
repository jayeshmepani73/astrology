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
- **Muhūrta Gaṇapati sweep (B94)**: 10 TRANSCRIBED records from page images of leaves n10, n13, n42, n45, n61 and n94. They cover vedādhyayana on Wednesday, vāhana in Punarvasu, white and silk cloth, the kṣaura exception and prohibitions, the divya-parīkṣā weekday exclusions, the bath after illness and vāgdāna. Leaf n112 "vivāhe" is marriage yoga, not legal. 5 activities (coin_minting, gold_jewellery_purchase, jewellery_manufacture, namkarana, upakarma) are closed with NF entries over the 216-leaf tesseract OCR. For namkarana, the saṃskāra run n77–n81 was also read on the image. MG is now closed.
- **Vasiṣṭha Saṃhitā (B95)**: 17 records from the IA djvu OCR (saṃskāra chapters 26–30, kṣaura, pratiṣṭhā, vastra), all W.
- **Vasiṣṭha Saṃhitā rest (B96)**: 30 records from the djvu OCR, all W. They come from the ch.13 weekday and ch.14 nakṣatra activity lists, the saṃskāra-nakṣatra verses 14.41–45 (karṇavedha, sowing, vidyārambha, jalāśaya), the ch.23 lagna activities, ch.24 ādhāna (5 records), the vivāha-chapter vadhū-praveśa day count, the 39.96 vāstu-pūjā scope and the 42.69–70 pañca-doṣa result for navānna-bhojana. 17 activities are closed with NF entries. VS is now closed.
- **Jyotirnibandha saṃskāra section (B97)**: 39 records from the Ānandāśrama djvu OCR (lines 6977–7860), all W. They cover ādhāna, puṃsavana (including the mala-māsa exemption), jātakarma, nāmakarma (7 records), khaṭvārohaṇa (cradling), karṇavedha (7), niṣkramaṇa, bhūmy-upaveśana, cūḍākaraṇa and its niṣedha, the kṣaura-niṣedha, akṣarārambha, upanayana age, upākaraṇa, keśānta and samāvartana. New conflict **P8-C02**: the karṇavedha weekdays in VS 14.41 against JN quoting Bṛhaspati. It is recorded unresolved. The rest of JN (15 open activities, including annaprāśana) is next (B98).
- **Jyotirnibandha nānā-muhūrta section (B98)**: 24 records, all W. They cover alaṅkṛti and maṇi-dhāraṇa, bhūṣaṇa-nirmāṇa, navānna, the roga-mukti bath, auṣadha preparation and taking, vāpī-kūpa (stars and location), tree planting, kṛṣi, sowing, reaping, grain gathering and storing, kraya-vikraya, sandhi, sevā, dīkṣā and naukā.
- **Jyotirnibandha rest (B99)**: 23 records, all W. They cover the nakṣatra-list clothes item, sura-pratiṣṭhā (ayana, the VS months, Śrīpati's stars), vadhū-praveśa and the later entry, kanyā-varaṇa, the vivāha months, tithis and gaṇḍa, agnyādhāna, the gṛhārambha months, vāstu-pūjā before entry, rājyābhiṣeka, Garga's yātrā stars, and dravyārpaṇa (Tuesday repayment, the weekday bar on loans, the Hasta/Sunday/saṅkrānti debt). 9 activities are closed with NF entries. JN is now closed.
- **Śīghrabodha (B100)**: 53 records from the IA djvu OCR (Sanskrit mūla with Hindi Saralā ṭīkā), all W. They cover the opening of the vivāha chapter and the second prakaraṇa: dvirāgamana, puṃsavana, garbhādhāna, nāmakarma, niṣkramaṇa, new clothes, navānna, annaprāśana, cūḍā, vidyārambha, vratabandha, karṇavedha, vāstukarma, deva-pratiṣṭhā, hala-pravahaṇa, yātrā and diś-śūla, kraya-vikraya, vadhū-praveśa, rogi-snāna, kṣaura, rājyābhiṣeka, the tiryaṅ- and adhomukha star groups, bhaiṣajya-sevana, paśu-kraya-vikraya, the mantra-grahaṇa months and the vatsa rule for disputes. 29 activities are closed with NF entries. The SB rogi-snāna rule (avoid the Uttarās, Rohiṇī, Punarvasu, Svātī and Revatī; Sunday or Tuesday) is consistent with both sides of P8-C01, so no new conflict. SB is now closed.
- **Smṛtis / Dharmasūtras group (B101, B101a, B101b)**: 7 VQ records from the GRETIL e-texts: Manu 8.400 (trade akāle, contextual), Manu 4.150 (śānti-homa on parvan days), Kātyāyana 152 (land dispute tried even akāle, an exemption), BaudhDhS 1.3.5.7, 3.1.25, 3.7.5 (shaving on parvan / new or full moon) and 1.5.10.20 (śūdras shave half-monthly or monthly). 31 group-level NF entries. Each `searched` field gives the 13 files, the '/'-split units, the narrowed regex (csweep.NARROW or kw59.KW), the strict calendrical filter csweep.STIME, and the hit counts.
- **Gṛhya Sūtras (B102_core_grhya_00–15)**: 30 VQ records from the TITUS / GRETIL e-texts of 16 Gṛhya Sūtras. They cover the āgrayaṇa (MānGS: parvan, spring barley / autumn rice; ĀgnGS: Āśvayuja or Kārttika full moon), long-life and nakṣatra homas on the birth star (ĀgnGS, BaudhGŚS), half-monthly homas, the full-moon offering times (GobhGS), the ŚāṅkhGS 1.3.2 homa time, the Aṣṭakās (KāṭhGS), the piṇḍapitṛyajña on amāvāsyā (VaikhGS), Viṣṇu installation and re-installation (BaudhGŚS), the pariśiṣṭa consecration of wells, gardens and temples (PārGS), the gṛhaśānti / gṛhakarma in the waxing fortnight (BaudhGŚS, JaimGS), vāstusavana in a new house (VaikhGS), garbhādhāna in ṛtukāla (KhādGS), godāna in the 16th year (BaudhGS, HirGS), the avāntaradīkṣā (BhārGS) and shaving before vows. 566 NF entries. The sūtra numbers are not checked against a printed edition (W); citations give the local-copy line.
- **Conflict P8-C03 (B101)**: Baudhāyana DhS 1.3.5.7 and 3.1.25 prescribe shaving on parva days; MC (SHAVING-001), Vidyāmādhavīya (SHAVING-P8-014) and Śīghrabodha 2.210 (SHAVING-P8-027) exclude parva, full-moon or new-moon days. Recorded verbatim and unresolved in `conflicts_pass8.json`.
- **Brāhmaṇas (B103)**: 91 VQ records from TITUS Taittirīya Brāhmaṇa: TB 1.1.2.6 (agnyādhāna in Kṛttikā) and, for each of the 45 open activities, the two TB 1.5.2 general rules (do the act under the auspicious (deva) nakṣatras; do it at dawn), tagged `general_rule_all_acts_scope_stated_by_source`. The other Brāhmaṇas (Aitareya, Daivata, Gopatha, Mantra, Pañcaviṃśa, Śatapatha, Vaṃśa, Kauṣītaki) were swept.
- **Ṛgveda, Atharvaveda (B104a–b)**: no timing rule for any open activity; 85 NF.
- **Śrauta Sūtras (B105–B105d)**: 16 VQ records: agnyādhāna in Kṛttikā (BaudhŚS, HirŚS); āgrayaṇa times (ĀpŚS, BaudhŚS, HirŚS, ĀśvŚS 2.9.3); the rājasūya abhiṣecanīya dīkṣā on the Taiṣa full moon (HirŚS) and in the same fortnight (ĀśvŚS 9.3.7); shaving on parvan / new-moon days (ĀpŚS, BaudhŚS, HirŚS, MānŚS: SHAVING-P8-038 to 041, added to conflict P8-C03); garbhādhāna in the season (BaudhŚS, ĀśvŚS 2.16.25). 39 NF.
- **Kumārasambhava, Naiṣadhīya (B106a–b)**: no timing rule; 90 NF (Naiṣadhīya: mūla only, commentaries not searched, W).
- **Rāmāyaṇa, Mahābhārata, Brahma Purāṇa (B107a–d)**: Rām 3.15.6 (āgrayaṇa in Hemanta, narrative, contextual); MBh 14.71.4 (aśvamedha dīkṣā on the Caitra full moon); MBh 3.115.23 (puṃsavana caru after the season bath). 126 NF.
- **Saṃskāra Gaṇapati, Kaustubha, Ratnamālā (B108a–c)**: 38 records, VQ against the archive.org OCR search texts (OCR-level readings, all W). SG: puṃsavana (PGS sūtra: 2nd/3rd month, male nakṣatra; male-nakṣatra lists), niṣkramaṇa (4th month, or at annaprāśana; bright fortnight), garbhādhāna at night, cradling (mṛdu/dhruva/kṣipra nakṣatras, candra- and tārā-bala), shaving (Vasiṣṭha's tithis; no pratipad, riktā, bhadrā, night), samāvartana at a jyotiṣa-approved time, keśānta in the 16th year, upākarma on the Śrāvaṇa or Āṣāḍha full moon (Baudhāyana), and the list of acts avoided while Jupiter/Venus is set, young or old. SK: the samāvartana muhūrta (11 nakṣatras, weekdays, no riktā/parvan/8th/pratipad, no Aries/Scorpio/Leo lagna, no Jupiter/Venus combustion). RM: godāna (keśānta) timed as caula, Caṇḍeśvara's month ban on shaving for an eldest child, no pratiśukra fault for a bride led by her husband (exempt), upākarma on the Śrāvaṇa full moon. 96 NF.
- **Viṣṇu Purāṇa (B109a)**: 7 VQ records from ViP 3.11.114–124 (garbhādhāna: in the season, male nakṣatra, even nights; not on the 14th, 8th, new or full moon or a saṃkrānti, not by day or at twilight). 55 NF.
- **Garuḍa Purāṇa (B109b–c)**: 10 direct VQ records (GarP 1.59 nakṣatra groups: digging wells in the downward-facing, clothes, sowing and launching boats in the sideways-facing, and royal consecration in the upward-facing nakṣatras; GarP 1.128.13–14 no abhiṣeka, pratiṣṭhā, yajña or mekhalā in the mala-māsa; GarP 1.94.22 keśānta in the 16th year) plus 94 G-tag records (GarP 1.59.42–43 avoid all acts in the bad-yoga ghaṭikās; GarP 1.59.38–39 amṛta-yogas accomplish all works) for the 47 open activities.
- **Bṛhadāraṇyaka Upaniṣad (B109d)**: 4 VQ records, BĀU 6.3.1 (the mantha homa in uttarāyaṇa, in the waxing fortnight, under a male nakṣatra, after a 12-day upasad vow). 55 NF.
- **Nirṇayasindhu (B110)**: 58 VQ records from the full NSP 1901 OCR (saṃskāra and prakīrṇaka sections; OCR-level, W): mala-māsa and asta exemptions for garbhādhāna, times for sīmanta, nāma, cradling, karṇavedha, caula, upanayana, bride's entry, dvirāgamana, upākarma (done even with Venus set, except the first one), shaving, new grain, clothes, ornaments, ploughing, cattle trade, dīkṣā and ṣaṣṭhī-pūjā. 12 NF. New conflict P8-C04 (upākarma while Venus is set).
- **Dharmasindhu (B111)**: 60 VQ records from the DLI OCR (OCR-level, W): ādhāna (parvan, spring, nakṣatras), upākarma (Śravaṇa in Śrāvaṇa), cradling, niṣkramaṇa, upaveśana, annaprāśana (with a conditional mala-māsa/asta exemption), karṇavedha, vidyārambha, upanayana, godāna, the marriage months, vāgdāna, bride's entry (no asta fault within 16 days), dvirāgamana, well dedication, tree planting and image installation. 37 NF.
- **Viśvakarma Prakāśa ch.10 (B112)**: 5 VQ records (vāstu-pūjā on the day before entry and its nakṣatras; 10.28 no Jupiter/Venus combustion fault for prāśana, new clothes and the bride's entry). Śl. 61–105 were fetched in pass 8, so the whole chapter (105 ślokas) was read. 51 NF. New conflict P8-C05 (bride's entry while Jupiter/Venus is set).
- **Vīramitrodaya, Saṃskāra-prakāśa (B113)**: 52 VQ records (OCR-level, W) from the kāla sections: garbhādhāna, puṃsavana, nāmakaraṇa, dolā, niṣkramaṇa, upaveśana, karṇavedha (no cāturmāsya, no birth month, no galagraha), annaprāśana, cūḍā, upanayana (ayana, ṛtu, tithi, weekday), the Āśvalāyana rule for caula/upanayana/godāna/vivāha, upākarma (no eclipse/saṃkrānti), samāvartana and vivāha age. 44 NF.
- **Caturvarga-cintāmaṇi, Kālanirṇaya (B114)**: 16 VQ records (OCR-level, W) from the mala-māsa kāryākārya section: agnyādheya, pratiṣṭhā, yajña, cūḍā, upanayana, abhiṣeka, vow rites, marriage and well/tank dedication avoided in mala-māsa and while Venus is young, old or set. The 1985 local scan had no Devanagari OCR; the Bibliotheca Indica volume was fetched instead. 49 NF.
- **Baudhāyanīya Brahmakarmasamuccaya (B115)**: 54 VQ records (OCR-level, W) from the niṣkarṣa (summary) and kāla sections: garbhādhāna nights, puṃsavana, sīmanta, nāmakaraṇa, niṣkramaṇa, annaprāśana, karṇavedha, caula, akṣarārambha, upanayana, godāna, samāvartana, vivāha (Baudhāyana: all months; Rohiṇī, Mṛga, Uttaraphalgunī, Svāti), gṛhapraveśa, the cāturmāsya ban on sacrifice, house entry and installation, tank dedication and utsarjana. 39 NF.
- **Matsya Purāṇa (B116)**: 24 VQ records from the complete Wikisource text: image installation (264.3–12: months, bright half, uttarāyaṇa, tithis, nakṣatras, lagna, yoga, muhūrta), house beginning (253.2–9, with 253.10 extending it to wells, cross-reference), tank and tree dedication (58.5, 59.2) and the king's march (240). 54 NF.
- **Mārkaṇḍeya Purāṇa (B117)**: 7 VQ records (34.43–82: no intercourse on the 14th, 8th, 15th and parvans, by day or at twilight; the even nights after the 4th; no setting out at twilight). 56 NF.
- **Brahmavaivarta Purāṇa (B118)**: 6 VQ records (Brahma-khaṇḍa 27: no shaving on the new moon or under Kṛttikā; woman avoided on the new and full moon, saṃkrānti, the 14th and 8th and Sunday; not by day). 56 NF.
- **Devībhāgavata Purāṇa (B119)**: 5 narrative attestations (tag narrative_attestation_not_rule): annaprāśana in the 6th month and cūḍā in the 3rd year (6.21.3), jātakarma at an auspicious lagna (3.10.54), a marriage under Revatī (Māhātmya 4.67), and Lakṣmī leaving a man who has intercourse by day (9.41.40). 53 NF.
- **Kāmika Āgama, Pūrvabhāga (B120)**: 6 contextual records (garbhanyāsa in the bright half and by day or night by building type; no house beginning with the sun in Mīna; no entry at night; ritual seed-setting at night) plus 56 general-rule records (tag general_rule_auspicious_acts_scope_stated_by_source) from the kāla-vidhi paṭala, "शुभकर्म न कर्तव्यं जीवे चास्तं गते", for every open activity. 0 NF.
- **Conflicts added this run**: P8-C04 (upākarma while Venus is set: MC/SG avoid it, NirS allows it except the first one) and P8-C05 (bride's entry while Jupiter/Venus is set: MC avoids it; SR, SK, VKP and DhS exempt it). Both are recorded verbatim and left unresolved.
