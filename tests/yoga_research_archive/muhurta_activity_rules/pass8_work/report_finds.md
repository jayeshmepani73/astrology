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
