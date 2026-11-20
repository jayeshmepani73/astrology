# PASS 8 REPORT — INTERIM

Generated 2026-11-20 16:22 IST. Interim report: the run stopped at a clean batch boundary (after batch B40). Every count below is computed from the output files as they stand. The ledger `pass8_work/ledger.json` is ready to resume: finished batches are marked `done` and are skipped if re-run.

Outputs (all valid JSON, checked at the 16:04 IST resume; none was truncated, and the batch counts in the ledger match the records, corrections and nothing-found entries in the files):

- `rules_pass8_additions.json`: **838** records
- `corrections_pass8.json`: **13** corrections
- `nothing_found_pass8.json`: **323** entries (and `nothing_found_pass8.md`)
- ledger: **80** finished batches
- `rules.json` not modified (mtime 2026-11-13 18:51 IST, sha256 212bf16b…a83b); `architecture/` not touched; nothing committed.

## 1. Counts

### 1.1 Records by source_set and witness status

| source_set | records |
|---|---|
| core_29 | 790 |
| extended_list | 48 |

Status: P = 501, T = 337 (P = typed witness VQ; T = transcribed from a checked scan image).

W items (where the interpretation flags a reading or parse as unverified): 43 records.

### 1.2 Records per activity

| activity | records | of which core_29 | extended_list |
|---|---|---|---|
| upanayana | 117 | 114 | 3 |
| vivah | 98 | 90 | 8 |
| mundan_chudakarana | 62 | 60 | 2 |
| upakarma | 59 | 57 | 2 |
| namkarana | 48 | 48 | 0 |
| garbhadhana | 47 | 47 | 0 |
| travel | 44 | 39 | 5 |
| pumsavana | 42 | 42 | 0 |
| annaprashana | 30 | 30 | 0 |
| simantonnayana | 30 | 30 | 0 |
| vedarambha | 28 | 26 | 2 |
| karnavedha | 26 | 24 | 2 |
| bride_entry | 21 | 19 | 2 |
| griha_pravesh_new | 20 | 19 | 1 |
| jatakarma | 20 | 20 | 0 |
| vidyarambha | 20 | 20 | 0 |
| samavartana | 18 | 16 | 2 |
| nishkramana | 16 | 16 | 0 |
| keshanta | 15 | 15 | 0 |
| bhoomi_pujan_shilanyas | 13 | 11 | 2 |
| royal_coronation | 8 | 6 | 2 |
| idol_pratishtha | 7 | 5 | 2 |
| vastu_shanti | 7 | 7 | 0 |
| chhathi_shashthi_puja | 5 | 5 | 0 |
| griha_pravesh_old | 5 | 5 | 0 |
| dviragamana | 4 | 4 | 0 |
| well_digging | 3 | 1 | 2 |
| diksha | 3 | 1 | 2 |
| sagai_vagdana | 3 | 3 | 0 |
| tree_planting | 2 | 0 | 2 |
| new_grain_eating | 2 | 0 | 2 |
| yajna_havan | 2 | 0 | 2 |
| jewellery_wearing | 2 | 0 | 2 |
| shaving | 2 | 1 | 1 |
| starting_medicine | 2 | 2 | 0 |
| cradling | 2 | 2 | 0 |
| surgery_medical | 1 | 1 | 0 |
| sowing | 1 | 1 | 0 |
| new_clothes | 1 | 1 | 0 |
| upaveshana | 1 | 1 | 0 |
| griha_pravesh_after_travel | 1 | 1 | 0 |

### 1.3 Records per text

| text (core-29 group, or the work for extended_list) | records |
|---|---|
| Samskara Ratnamala (Gopinatha Dikshita, ASS 39, 1899) | 252 |
| Samskara Kaustubha (Anantadeva, NSP 1916) | 85 |
| Smritis / Dharmasutras (Manu, Yajnavalkya, Narada, Visnu, Katyayana, Parasara, Angirasa, Yama; Apastamba, Gautama, Baudhayana, Vasistha, Vaikhanasa DhS) | 78 |
| Muhurta Chintamani [extended] | 48 |
| Vaikhanasa Grhyasutra | 28 |
| Sankhayana Grhyasutra | 25 |
| Kausitaki Grhyasutra | 24 |
| Baudhayana Grhyasutra + Grhyasesasutra | 24 |
| Hiranyakesi Grhyasutra | 24 |
| Agnivesya Grhyasutra | 24 |
| Manava Grhyasutra | 21 |
| Khadira Grhyasutra | 20 |
| Jaiminiya Grhyasutra | 20 |
| Paraskara Grhyasutra | 20 |
| Gobhila Grhyasutra | 19 |
| Varaha Grhyasutra | 19 |
| Atharvaveda Samhita (Saunaka) | 19 |
| Apastamba Grhyasutra | 18 |
| Kathaka (Laugaksi) Grhyasutra | 18 |
| Bharadvaja Grhyasutra | 17 |
| Mahabharata | 15 |
| Asvalayana Grhyasutra | 10 |
| Ramayana (Valmiki) | 6 |
| Brahma Purana | 4 |

### 1.4 Records per batch

| batch | records | corrections | nothing-found |
|---|---|---|---|
| B01_mc_ch1 | 48 | 0 | 0 |
| B02a_manu | 15 | 0 | 0 |
| B02b_yajnavalkya | 18 | 0 | 0 |
| B02c_gautama | 7 | 0 | 0 |
| B02d_visnu | 15 | 1 | 0 |
| B03_asvalayana | 10 | 0 | 6 |
| B04_sankhayana | 24 | 0 | 7 |
| B04b_sankhayana | 1 | 0 | 0 |
| B05_kausitaki | 24 | 0 | 5 |
| B06_gobhila | 19 | 0 | 10 |
| B07_khadira | 17 | 0 | 10 |
| B07b_khadira | 3 | 0 | 0 |
| B08_jaiminiya | 19 | 0 | 8 |
| B09_paraskara | 20 | 0 | 6 |
| B10_apastamba | 18 | 0 | 8 |
| B11a_baudhayana_gs | 18 | 1 | 0 |
| B11b_baudhayana_gss | 3 | 0 | 3 |
| B12_bharadvaja | 16 | 0 | 6 |
| B12b_bharadvaja | 1 | 0 | 0 |
| B13_hiranyakesi | 20 | 0 | 8 |
| B14_manava | 20 | 0 | 5 |
| B14b_manava | 1 | 0 | 0 |
| B15_varaha | 19 | 0 | 8 |
| B16_vaikhanasa | 31 | 0 | 6 |
| B17_agnivesya | 24 | 0 | 8 |
| B18_kathaka | 17 | 0 | 7 |
| B18b_kathaka | 1 | 0 | 0 |
| B19a_apastamba_dhs | 8 | 0 | 0 |
| B19b_baudhayana_dhs | 6 | 0 | 0 |
| B19c_vasistha_dhs | 6 | 0 | 0 |
| B20_nf_apastamba_dharmasutra | 0 | 0 | 13 |
| B20_nf_baudhayana_dharmasutra | 0 | 0 | 12 |
| B20_nf_vasistha_dharmasutra | 0 | 0 | 12 |
| B20_nf_vaikhanasa_dharmasutra | 0 | 0 | 14 |
| B20_nf_narada_smrti | 0 | 0 | 14 |
| B20_nf_parasara_smrti | 0 | 0 | 14 |
| B20_nf_angirasa_smrti | 0 | 0 | 14 |
| B20_nf_katyayana_smrti | 0 | 0 | 14 |
| B20_nf_brhaspati_smrti | 0 | 0 | 14 |
| B21_core_p1_dispositions | 0 | 11 | 0 |
| B22a_ramayana | 6 | 0 | 0 |
| B22b_mahabharata | 9 | 0 | 0 |
| B22c_brahmapurana | 2 | 0 | 0 |
| B22d_brahmapurana_acara | 2 | 0 | 0 |
| B23_nf_mahabharata | 0 | 0 | 12 |
| B23_nf_ramayana | 0 | 0 | 12 |
| B23_nf_purana | 0 | 0 | 11 |
| B22e_mahabharata_acara | 6 | 0 | 0 |
| B24_av_parisista | 18 | 0 | 0 |
| B25_nf_rgveda | 0 | 0 | 13 |
| B25_nf_atharvaveda | 0 | 0 | 13 |
| B25_nf_kumarasambhava | 0 | 0 | 13 |
| B24b_av_parisista_omens | 1 | 0 | 0 |
| B25b_nf_av_parisista | 0 | 0 | 11 |
| B26_ratnamala_upanayana | 36 | 0 | 0 |
| B27_ratnamala_vivah | 49 | 0 | 0 |
| B28_ratnamala_vedadhyayana_samavartana | 13 | 0 | 0 |
| B29_ratnamala_pratikula | 8 | 0 | 0 |
| B30_ratnamala_garbhadhana | 11 | 0 | 0 |
| B31_ratnamala2_simant | 15 | 0 | 0 |
| B32_ratnamala2_jatakarma_namakarana | 19 | 0 | 0 |
| B33_ratnamala2_karnavedha | 15 | 0 | 0 |
| B34_ratnamala2_nishkramana_annaprashana | 16 | 0 | 0 |
| B35_ratnamala2_chudakarma | 20 | 0 | 0 |
| B36_ratnamala2_aksharasvikara | 5 | 0 | 0 |
| B37_ratnamala2_pumsavana_shashthi | 11 | 0 | 0 |
| B38a_baudhayana_house_travel | 3 | 0 | 1 |
| B38b_hiranyakesi_house | 4 | 0 | 0 |
| B38c_jaiminiya_house | 1 | 0 | 1 |
| B38d_manava_nf | 0 | 0 | 1 |
| B39a_ratnamala_grihakarana_pravesha | 8 | 0 | 0 |
| B39b_ratnamala_vastushamana_pravesha_kala | 10 | 0 | 0 |
| B40_ratnamala_vadhupravesha | 16 | 0 | 0 |
| B41_kaustubha_pumsavana_simanta | 17 | 0 | 0 |
| B42_kaustubha_nama_cradle_anna_karna | 15 | 0 | 0 |
| B43_kaustubha_chuda_akshara | 14 | 0 | 0 |
| B44_kaustubha_upanayana | 13 | 0 | 0 |
| B45_kaustubha_vivah | 10 | 0 | 0 |
| B46_kaustubha_vagdana_vadhu_dviragamana | 12 | 0 | 0 |
| B47_kaustubha_garbhinipati_and_griha_nf | 4 | 0 | 3 |

## 2. Gap-list progress (extraction_gaps_pass8, generated 15:07 IST)

Categories in the gap file: partial 104, non_gating 258, unresolved 41, non_executable 406, ocr_damaged 8; 817 records with gaps.

| priority / category | total in gap file | core-29 | core-29 dispositioned in pass 8 | extended-list | extended dispositioned |
|---|---|---|---|---|---|
| 1. damaged + unresolved + partial | 153 | 13 | 13 | 140 | 0 |
| 3. non_executable | 406 | 12 | 0 | 394 | 0 |
| 4. non_gating | 258 | 69 | 0 | 189 | 0 |

Priority 1 core-29 status-after values: unresolved_same_work ×3; unresolved_same_work; cross_work_candidates_listed ×2; resolved_by_translation_W ×1; partially_resolved: season known, lunar-month mapping still needs a source ×1; resolved_same_corpus: definition explicit; star list from the śruti it quotes (TB 1.5.2.7) ×1; unresolved_same_work; cross_work_candidate_W ×1; resolved_by_reading: no constraint (free choice) ×1; resolved_by_reading: exemption (alternative view) ×1; resolved_by_reading: deferral to custom (not computable by design) ×1; resolved_by_reading: after-sunset, open end; alternative "or at the Brahmins' word" ×1.

**Priority 3 (non_executable)** is not research-blocked: 373 of the 406 carry blocker `NOT_FORMALIZED_IN_PASS4_ARCHITECTURE`, i.e. the evidence exists and the gap is in the architecture DSL, which this pass may not edit. No pass-8 work was done on them; they are listed for the Rule Architect (section 7).

**Priority 4 (non_gating recheck)**: not started (258 records, 69 of them in core-29 texts).

### 2.1 Priority 2: core-29 text × main-activity pairs

| text | pairs (14 main activities) | had records before pass 8 | pass-8 records | pass-8 nothing-found | still open |
|---|---|---|---|---|---|
| Rgveda Samhita | 14 | 1 | 0 | 13 | 0 |
| Atharvaveda Samhita (Saunaka) | 14 | 2 | 2 | 12 | 0 |
| Asvalayana Grhyasutra | 14 | 9 | 2 | 6 | 0 |
| Sankhayana Grhyasutra | 14 | 9 | 6 | 5 | 0 |
| Kausitaki Grhyasutra | 14 | 4 | 7 | 4 | 0 |
| Gobhila Grhyasutra | 14 | 3 | 4 | 8 | 0 |
| Khadira Grhyasutra | 14 | 2 | 4 | 8 | 0 |
| Jaiminiya Grhyasutra | 14 | 2 | 4 | 8 | 0 |
| Paraskara Grhyasutra | 14 | 5 | 5 | 6 | 0 |
| Apastamba Grhyasutra | 14 | 8 | 4 | 6 | 0 |
| Baudhayana Grhyasutra + Grhyasesasutra | 14 | 3 | 10 | 3 | 0 |
| Bharadvaja Grhyasutra | 14 | 4 | 5 | 6 | 0 |
| Hiranyakesi Grhyasutra | 14 | 2 | 7 | 6 | 0 |
| Manava Grhyasutra | 14 | 4 | 7 | 5 | 0 |
| Varaha Grhyasutra | 14 | 4 | 7 | 6 | 0 |
| Vaikhanasa Grhyasutra | 14 | 3 | 7 | 6 | 0 |
| Agnivesya Grhyasutra | 14 | 1 | 7 | 7 | 0 |
| Kathaka (Laugaksi) Grhyasutra | 14 | 4 | 6 | 7 | 0 |
| Ramayana (Valmiki) | 14 | 2 | 1 | 12 | 0 |
| Mahabharata | 14 | 1 | 2 | 12 | 0 |
| Brahma Purana | 14 | 1 | 2 | 11 | 0 |
| Kumarasambhava (Kalidasa) | 14 | 1 | 0 | 13 | 0 |
| Naishadhiyacharita with commentary (Mallinatha/Narayana) | 14 | 0 | 0 | 0 | 14 |
| Srauta Sutras | 14 | 0 | 0 | 0 | 14 |
| Brahmanas | 14 | 0 | 0 | 0 | 14 |
| Smritis / Dharmasutras (Manu, Yajnavalkya, Narada, Visnu, Katyayana, Parasara, Angirasa, Yama; Apastamba, Gautama, Baudhayana, Vasistha, Vaikhanasa DhS) | 14 | 6 | 5 | 9 | 0 |
| Samskara Ganapati (Pandit Sri Rama Krsna 1938) | 14 | 1 | 0 | 0 | 13 |
| Samskara Ratnamala (Gopinatha Dikshita, ASS 39, 1899) | 14 | 1 | 14 | 0 | 0 |
| Samskara Kaustubha (Anantadeva, NSP 1916) | 14 | 1 | 10 | 3 | 0 |
| **total** | 406 | 84 | 128 | 182 | 55 |

Open pairs (no record before pass 8, and neither a pass-8 record nor a nothing-found entry):

- Naishadhiyacharita with commentary (Mallinatha/Narayana): sagai_vagdana, simantonnayana, chhathi_shashthi_puja, griha_pravesh_new, griha_pravesh_old, griha_pravesh_after_travel, vivah, travel, namkarana, annaprashana, mundan_chudakarana, karnavedha, upanayana, vidyarambha
- Srauta Sutras: sagai_vagdana, simantonnayana, chhathi_shashthi_puja, griha_pravesh_new, griha_pravesh_old, griha_pravesh_after_travel, vivah, travel, namkarana, annaprashana, mundan_chudakarana, karnavedha, upanayana, vidyarambha
- Brahmanas: sagai_vagdana, simantonnayana, chhathi_shashthi_puja, griha_pravesh_new, griha_pravesh_old, griha_pravesh_after_travel, vivah, travel, namkarana, annaprashana, mundan_chudakarana, karnavedha, upanayana, vidyarambha
- Samskara Ganapati (Pandit Sri Rama Krsna 1938): sagai_vagdana, simantonnayana, griha_pravesh_new, griha_pravesh_old, griha_pravesh_after_travel, vivah, travel, namkarana, annaprashana, mundan_chudakarana, karnavedha, upanayana, vidyarambha

## 3. Main finds this pass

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


## 4. New conflicts (kept verbatim; the source does not rank them unless stated)

- **UPANAYANA-P8-081** (upanayana, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Upanayana-prakarana, printed p.172): SRM p.172 (Rājamārtaṇḍa): in spring, in the 8th year (from conception), the girdle may be given even in the birth month, on the birth nakṣatra and birth tithi. CONFLICT with Vṛttaśata (same page); Gopīnātha resolves: the avoidance holds outside spring ("etac ca vasantātiriktakāle"). — quote: “वसन्तसमये दद्यादब्दे गर्भाष्टमेऽष्टमे । मेखलां जन्ममासेऽपि जन्मभे च तिथावपि”
- **UPANAYANA-P8-083** (upanayana, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Upanayana-prakarana, printed p.173): SRM p.173 (Vasiṣṭha): occasional anadhyāya and kṛṣṇa pratipad are praised for upanayana, caula and vedavratas — Gopīnātha restricts this to an overdue boy (atītakāla). CONFLICT with Bṛhaspati p.170 (anadhyāya → re-initiation); resolved by scope. — quote: “नैमित्तिकमनध्यायं कृष्णे च प्रतिपद्दिनम् । मेखलाबन्धने शस्तं चौले वेदव्रतेषु च”
- **UPANAYANA-P8-089** (upanayana, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Upanayana-prakarana, printed p.174): SRM p.174: DEFINITION of sopapadā tithis — Jyeṣṭha śukla 2, Āśvina śukla 10, Māgha (śukla) 4 and 12; Smṛtisāra: one initiated on them needs re-initiation. CONFLICT: Smṛtidarpaṇa exempts Yajurvedins ("na doṣo yajuṣām"); Gopīnātha: some reject that exemption (not in the great nibandhas). — quote: “ज्येष्ठशुक्लद्वितीया तु आश्विने दशमी सिता । चतुर्थी द्वादशी माघ एताः सोपपदाः स्मृताः”
- **UPANAYANA-P8-095** (upanayana, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Upanayana-prakarana, printed p.178): SRM p.178: Rājamārtaṇḍa forbids Punarvasu (re-initiation needed). CONFLICT kept verbatim: Gopīnātha rejects this as baseless — not in Vasiṣṭha and other saṃhitās, Punarvasu is enjoined in Hemādri etc., and southern practice uses it ("nirmūlaḥ"). — quote: “पुनर्वसौ चोपनीतः पुनः संस्कारमर्हति”
- **VIVAH-P8-055** (vivah, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vivaha-prakarana, printed p.459): SRM p.459 (Garga): DEFINITION of month-reckoning — the solar month for marriage etc., the sāvana month for sacrifices; Kaśyapa (same page): the lunar month for fasts, vratas, marriage, travel, tonsure, upanayana and dating. CONFLICT (Garga solar vs Kaśyapa lunar for vivāha) kept verbatim; Gopīnātha: the month rules are meant solar. — quote: “सौरो मासो विवाहादौ यज्ञादौ सावनः स्मृतः”
- **VIVAH-P8-056** (vivah, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vivaha-prakarana, printed p.459): SRM p.459 (Bharadvāja): six months praised — Māgha, Phālguna, Vaiśākha, Jyeṣṭha, Āṣāḍha, Mārgaśīrṣa. CONFLICT with Nārada p.458 (Āṣāḍha "adhama") — Vasiṣṭha (Madanaratna) allows Pauṣa with Sun in Makara, Caitra with Sun in Meṣa, Āṣāḍha with Sun in Mithuna; rest by local custom. — quote: “माघफाल्गुनवैशाखज्येष्ठाषाढमृगाभिधाः । षडेते पूजिता मासाश्चातुर्वर्ण्यस्य नित्यशः”
- **VIVAH-P8-057** (vivah, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vivaha-prakarana, printed p.459): SRM p.459: Āpastamba — all seasons are for marriage except the two śiśira months (Māgha, Phālguna) and the last summer month (Āṣāḍha). CONFLICT with Nārada (Māgha/Phālguna best); Gopīnātha: sūtra months vs jyotiṣa months by local custom, and sūtra-enjoined Śrāvaṇa etc. for āsura etc. forms (p.460). — quote: “सर्वे ऋतवो विवाहस्य शैशिरौ मासौ परिहाप्योत्तमं च नैदाघम्”
- **VIVAH-P8-086** (vivah, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vivāha-pratikūla-nirṇaya, printed p.481): SRM p.481 (Medhātithi, for emergency): after a death in either family following vāgdāna, marriage after one year is auspicious; pratikūla extends to three generations; the same applies to entry, departure, tonsure and festivities. CONFLICT with Jyotiṣaprakāśa p.482 (one month with śānti) and smṛtyantara (three seasons) — kept verbatim. — quote: “वाग्दानानन्तरं यत्र कुलयोः कस्यचिन्मृतिः । तदा संवत्सरादूर्ध्वं विवाहः शुभदो भवेत्”
- **VIVAH-P8-088** (vivah, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vivāha-pratikūla-nirṇaya, printed p.482): SRM p.482 (Jyotiṣaprakāśa): even in pratikūla, marriage may be done after a month, after śānti and a cow-gift, repeating vāgdāna. CONFLICT: smṛtyantara "no lagna for three seasons" and Vasiṣṭha "no marriage in pratikūla" (same page). — quote: “प्रतिकूलेऽपि कर्तव्यो विवाहो मासमन्तरा । शान्तिं विधाय गां दत्त्वा वाग्दानादि चरेत्पुनः”
- **SIMANTONNAYANA-P8-010** (simantonnayana, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Sīmantonnayana, printed p.821): SRM2 p.821: the month here is the sāvana month (Vasiṣṭha: 4th or 8th sāvana month). CONFLICT: Bṛhaspati says the solar month (next record). — quote: “सीमन्तः सावने मासि चतुर्थेऽप्यथवाऽष्टमे”
- **SIMANTONNAYANA-P8-011** (simantonnayana, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Sīmantonnayana, printed p.821): SRM2 p.821 (Bṛhaspati): by the solar month: 4th, 6th or 8th. CONFLICT with Vasiṣṭha (sāvana), kept verbatim. — quote: “सौरेणैव चतुर्थे स्यान्मासे षष्ठेऽष्टमेऽपि वा”
- **SIMANTONNAYANA-P8-014** (simantonnayana, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Sīmantonnayana, printed p.821): SRM2 p.821 (Vasiṣṭha): the pakṣacchidras are 14, 4, 8, 9, 6 and 12; in them avoid the first 5, 8, 14, 25, 9 and 10 ghaṭikās respectively (bhūta-aṣṭa-manu-tattva-aṅka-daśa), the rest being good. CONFLICT: Kaśyapa (next record). — quote: “चतुर्दशी चतुर्थी च अष्टमी नवमी तथा । षष्ठी च द्वादशी चैव पक्षच्छिद्राह्वया इमाः”
- **SIMANTONNAYANA-P8-015** (simantonnayana, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Sīmantonnayana, printed p.821): SRM2 p.821 (Kaśyapa): only 8, 12 and 6 are pakṣacchidra, and in auspicious rites always avoid at least 10 nāḍikās of them. CONFLICT with Vasiṣṭha's six-tithi list, kept verbatim. — quote: “अष्टमी द्वादशी षष्ठी पक्षच्छिद्रास्तु तासु च । मङ्गले सर्वदा त्याज्या न्यूनं हि दश नाडिकाः”
- **SIMANTONNAYANA-P8-016** (simantonnayana, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Sīmantonnayana, printed p.822): SRM2 p.822 (Kālanirṇaya): some praise 4, 14 and pūrṇimā for sīmanta when the Moon is well placed; the text says 4 and 14 are of the bright fortnight only. CONFLICT with the riktā/pakṣacchidra ban (p.821). — quote: “शुभसंस्थे निशानाथे चतुर्थी च चतुर्दशीम् । पौर्णमासीं प्रशंसन्ति केचित्सीमन्तकर्मणि”
- **SIMANTONNAYANA-P8-019** (simantonnayana, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Sīmantonnayana, printed p.822): SRM2 p.822 (Kālavidhāna): in a benefic aṃśa and benefic lagna; avoid Cancer, Leo ("mṛga" glossed as Siṃha) and Virgo. CONFLICT: Bṛhaspati avoids Cancer, Gemini and Virgo (next record). — quote: “सीमन्तोन्नयनं कार्यं शुभांशे शुभलग्नके । कुलीरमृगकन्याश्च वर्ज्याः शेषाश्च शोभनाः”
- **SIMANTONNAYANA-P8-020** (simantonnayana, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Sīmantonnayana, printed p.822): SRM2 p.822 (Bṛhaspati): avoid Cancer, Gemini and Virgo; the others are good. CONFLICT (Gemini vs Leo) with Kālavidhāna, kept verbatim. — quote: “कुलीरं मिथुनं कन्यां हित्वा शेषाः शुभावहाः”
- **KARNAVEDHA-P8-011** (karnavedha, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Karṇavedha, printed p.873): SRM2 p.873 (Garga): in the 6th, 7th or 8th month, or the 8th year (printed "aṣṭame" twice, W); in Kārttika, Pauṣa, Caitra or Phālguna; bright fortnight, auspicious day. CONFLICT: Vyavahāroccaya bans Caitra and Pauṣa (next record). — quote: “मासेऽष्टमे सप्तमे वाऽप्यष्टमे वत्सरेऽथ वा । कार्तिके पौषमासे वा चैत्रे वा फाल्गुनेऽपि वा”
- **KARNAVEDHA-P8-022** (karnavedha, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Karṇavedha, printed p.874): SRM2 p.874 (Gṛhyapariśiṣṭa): karṇavedha in the 3rd or 5th year, in Puṣya, Mṛgaśiras, Citrā, Śravaṇa or Revatī, in the forenoon. CONFLICT on age with Bṛhaspati (days/months), kept verbatim. — quote: “अथ कर्णवेधो वर्षे तृतीये पञ्चमे वा पुष्येन्दुचित्राहरिरेवतीषु पूर्वाह्णे”
- **NISHKRAMANA-P8-013** (nishkramana, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Niṣkramaṇa, printed p.886): SRM2 p.886 (Vārāha): niṣkramaṇa on the 12th day. CONFLICT: Yama says the 4th sāvana month (next record). — quote: “द्वादशेऽहनि कर्तव्यं शिशोर्निष्क्रमणं गृहात्”
- **ANNAPRASHANA-P8-028** (annaprashana, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Annaprāśana, printed p.893): SRM2 p.893 (Jyotirarṇava): feeding in the child's janma nakṣatra brings loss of wealth; in the karma nakṣatra (10th) or ādhāna nakṣatra (19th) it removes disease. CONFLICT: the Nārada verse saying janma nakṣatra is auspicious for annaprāśana is limited to kṣatriyas, per the text; the textual variant is discussed in the footnote. — quote: “जन्मर्क्षे श्रीक्षयं विद्यात्कर्मर्क्षे चापि सौम्यदृक् । आधानर्क्षे च बालानां भोजनं रोगनाशनम्”
- **MUNDAN_CHUDAKARANA-P8-047** (mundan_chudakarana, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Cūḍākarma, printed p.899): SRM2 p.899 (Vyāsa): avoid pratipad, riktā, viṣṭi, Saturday, Sunday, Tuesday and night. CONFLICT: Bṛhaspati allows Sunday for brāhmaṇas, Tuesday for kṣatriyas and Saturday for vaiśyas and śūdras (next record). — quote: “तिथिं प्रतिपदं रिक्तां विष्टिं चैव विवर्जयेत् । वारं शनैश्चरादित्यभौमानां रात्रिमेव च”
- **MUNDAN_CHUDAKARANA-P8-051** (mundan_chudakarana, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Cūḍākarma, printed p.899): SRM2 p.899 (Vasiṣṭha): Taurus, Cancer, Gemini, Virgo, Libra, Aquarius ("ghaṭa"), Capricorn and Pisces are commended; Aries, Leo, Scorpio and Sagittarius bad (Sagittarius not bad if joined by a benefic). CONFLICT: Jyotirnibandha "kumbhaḥ kulavināśāya" (Aquarius ruins the family); the text says Aquarius applies only when no other lagna is available. — quote: “वृषभश्च कुलीरश्च यमकन्यातुलाघटाः । मकरश्चैव मीनश्च क्षुरकर्मणि पूजिताः”
- **PUMSAVANA-P8-028** (pumsavana, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Puṃsavana, printed p.811): SRM2 p.811 (Bṛhaspati): the 3rd month except for a first pregnancy (gṛṣṭi), which takes the 4th, 6th or 8th. CONFLICT with Yājñavalkya "before quickening" (spandana), kept verbatim. — quote: “तृतीये मासि कर्तव्यं गृष्टेरन्यत्र शोभनम् । गृष्टेश्चतुर्थमासे तु षष्ठे वाऽप्यथ वाऽष्टमे”
- **BRIDE_ENTRY-P8-004** (bride_entry, Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vivāha: Vadhūpraveśa, printed p.567): SRM p.567 (Smṛtisāgara): the bride's entry is not good by day; entry into a new house is not good at night; entry into a repaired (old) house may be night or day. Three kinds of entry. CONFLICT: Muhūrtasaṃgraha allows day entry if night is impossible. — quote: “वधूप्रवेशो न दिवा प्रशस्तो नवप्रवेशो न निशि प्रशस्तः । रात्रौ दिवा स्यात्तु गृहप्रवेशः स कीर्तितः स्यात्त्रिविधः प्रवेशः”
- **PUMSAVANA-P8-037** (pumsavana, Samskara Kaustubha (Anantadeva) Puṃsavana-kāla, image n130): SK n130 (Garga): in a masculine-named nakṣatra: Śravaṇa, Puṣya, Svāti, Hasta, Punarvasu, Mūla, (Pūrva)proṣṭhapadā, Anurādhā, Mṛgaśiras, Aśvinī. CONFLICT with SRM Kālavidhāna (Puṣya or Śravaṇa only) is between works, recorded only. — quote: “कुर्यात्पुंसवनाख्यं तु पुंनामर्क्षे शुभे दिने । पुंनामा श्रवणं तिष्यः स्वाती हस्तपुनर्वसू । मूलं प्रोष्ठपदं चानूराधा मृगशिरोऽश्विनी”
- **SIMANTONNAYANA-P8-030** (simantonnayana, Samskara Kaustubha (Anantadeva) Sīmantonnayana-kāla, image n131, margin folio 55): SK n131 (Jayanta): masculine nakṣatras: Śravaṇa, Puṣya, Hasta, Punarvasu, Abhijit, Proṣṭhapadā, Anurādhā, Aśvinī (Bṛhaspati's ten-star list is also quoted). CONFLICT with Bṛhaspati's list (Rohiṇī, Mṛga, Uttarās, Revatī), kept verbatim. — quote: “पुंनामा श्रवणस्तिष्यो हस्तश्चैव पुनर्वसुः । अभिजित्प्रोष्ठपाच्चैव अनुराधा तथाश्वयुक्”
- **ANNAPRASHANA-P8-030** (annaprashana, Samskara Kaustubha (Anantadeva) Annaprāśana, image n236): SK n236 (Nārada): 2, 3, 5, 7, 13 and 10 are good for annaprāśana. CONFLICT: SRM2 p.892 Nārada says odd tithis except the 9th and parvans, and of the even ones only the 10th and 2nd. These are different verses attributed to Nārada, kept verbatim. — quote: “द्वितीया च तृतीया च पञ्चमी सप्तमी तथा । त्रयोदशी च दशमी प्राशने तिथयः शुभाः”
- **KARNAVEDHA-P8-025** (karnavedha, Samskara Kaustubha (Anantadeva) Karṇavedha, image n241, margin folio 110): SK n241 (Bṛhaspati): 2, 10, 6, 7, 13, 12, 5 and 3 are good for karṇavedha. CONFLICT: SRM2 p.873 Bṛhaspati (avoid 11, 8, parvan, riktā) and Nṛsiṃha (same page). The SK list includes the 6th and 12th, which the Ratnamālā sīmanta and caula sections treat as pakṣacchidra. — quote: “द्वितीया दशमी षष्ठी सप्तमी च त्रयोदशी । द्वादशी पञ्चमी शस्ता तृतीया कर्णवेधने”
- **MUNDAN_CHUDAKARANA-P8-059** (mundan_chudakarana, Samskara Kaustubha (Anantadeva) Caula (cūḍākarma), image n246): SK n246 (Parāśara): Friday, Thursday and Wednesday in either fortnight; Monday only in the bright fortnight; the others are not good. CONFLICT: Bṛhaspati in SRM2 p.899 allows Sunday, Tuesday and Saturday by varṇa. — quote: “सितेज्यसौम्यवारेषु चौलं पक्षद्वयेऽहितम्”
- **MUNDAN_CHUDAKARANA-P8-062** (mundan_chudakarana, Samskara Kaustubha (Anantadeva) Caula (cūḍākarma), image n246): SK n246 (Rājamārtaṇḍa): Capricorn, Sagittarius, Pisces, Virgo, Scorpio, Aquarius, Gemini and Taurus are good for kṣaura. Garga says Aquarius applies only when no other lagna is available. CONFLICT: Vasiṣṭha (SRM2 p.899) calls Scorpio and Sagittarius bad. — quote: “क्षौरं प्रशस्तं मृगचापमीनकन्याऽलिकुम्भे मिथुने वृषे चेति”
- **UPANAYANA-P8-107** (upanayana, Samskara Kaustubha (Anantadeva) Upanayana-kāla, image n260): SK n260 (Bṛhaspati): Sun in Capricorn or Aquarius middling(?), Pisces or Aries middling, Taurus or Gemini best. W: the verse puts "madhyamam" after both pairs; "atyadhamam" scope uncertain. CONFLICT with the next record (Caitra with the Sun in Pisces best). — quote: “मृगकुम्भगते भानौ मध्यमं मीनमेषयोः । उत्तमं गोयुगस्थेऽर्केऽत्यधमं चोपनायनमिति”
- **DVIRAGAMANA-P8-004** (dviragamana, Samskara Kaustubha (Anantadeva) Dvirāgamana, image n480): SK n480: in the stated cases (lines on Venus in Revatī-Kṛttikā etc.; W) pratiśukra does not apply at dvirāgamana. CONFLICT with the preceding line, resolved in the source by special conditions not transcribed. — quote: “द्विरागमनकाले च प्रतिशुक्रो न विद्यते”

## 5. W (unverified) items

- SIMANTONNAYANA-P8-005 (Manava Grhyasutra ManGS_1,15.1): ManGS 1.15.1: "in the third month of pregnancy, having fetched the araṇis, in the sixth or eighth (month)" … he parts her hair. Reading of the month clause is W.
- MUNDAN_CHUDAKARANA-P8-029 (Manava Grhyasutra ManGS_1,21.1): ManGS 1.21.1: on an auspicious nakshatra, other than the "two nine" (navābhyām; meaning W — perhaps the 9th tithis).
- VEDARAMBHA-P8-022 (Vaikhanasa Grhyasutra 1.2.9): VaikhGS 1.2.9: the pārāyaṇa vows in the fourth, fifth or seventh (W: month/year unspecified), on an auspicious masculine nakshatra.
- NISHKRAMANA-P8-008 (Agnivesya Grhyasutra 2.2.3.1): AgnGS 2.2.3.1: going out in the fourth month (or sixth or eighth: W whether "ṣaṣṭʰe 'ṣṭame vā" belongs here).
- VIVAH-P8-038 (Kathaka Grhyasutra (Laugaksi) KGS 21.1 (TITUS; LGS_21,1 per TITUS apparatus)): KGS 21.1: on the night before the second night on which he will marry (W), after midnight, the bride's bath-and-offering rite.
- PUMSAVANA-P8-023 (Kathaka Grhyasutra (Laugaksi) KGS 32.2 (TITUS; LGS_32,2 per TITUS apparatus)): KGS 32.2: when most of the pregnancy months have passed (W), three sthālīpākas.
- TRAVEL-P8-023 (Atharvaveda Parisistas (Naksatrakalpa, Paris. 1) avparis_1,27.3): AVPariś 1.27.1–3: Kṛttikā, Rohiṇī, Mṛgaśiras, Ārdrā, Punarvasu, Puṣya, Āśleṣā are the east-door nakṣatras; departing under each after a set food (e.g. curd-rice under Kṛttikā), one returns successful. Interp. (W): the text pairs the group with setting out east (27.4) but does not say in words "go east only under these".
- TRAVEL-P8-024 (Atharvaveda Parisistas (Naksatrakalpa, Paris. 1) avparis_1,28.3): AVPariś 1.28.1–3: Maghā, both Phalgunīs, Hasta, Citrā, Svāti, Viśākhā are the south-door nakṣatras (same W as 1.27.3).
- TRAVEL-P8-025 (Atharvaveda Parisistas (Naksatrakalpa, Paris. 1) avparis_1,29.3): AVPariś 1.29.1–3: Anurādhā, Jyeṣṭhā, Mūla, both Āṣāḍhās, Abhijit, Śravaṇa are the west-door nakṣatras (Pūrvāṣāḍhā and Śravaṇa items are editorial restorations [[ ]] — W).
- TRAVEL-P8-026 (Atharvaveda Parisistas (Naksatrakalpa, Paris. 1) avparis_1,30.3): AVPariś 1.30.1–3: Śraviṣṭhā, Śatabhiṣaj, both Proṣṭhapadās, Revatī, Aśvinī, Bharaṇī are the north-door nakṣatras (same W as 1.27.3).
- TRAVEL-P8-030 (Atharvaveda Parisistas (Naksatrakalpa, Paris. 1) avparis_1,10.8): AVPariś 1.10.8: under Pūrva-Proṣṭhapadā he should march (rest of the pāda lost: "...", W).
- ROYAL_CORONATION-P8-005 (Atharvaveda Parisistas (Naksatrakalpa, Paris. 1) avparis_1,10.4): AVPariś 1.10.4: under Jyeṣṭhā (the king) should inspect the elephant and have consecrations (abhiṣeka) performed. W: plural "abhiṣekāḥ" may mean ritual baths, not the coronation itself.
- VIVAH-P8-046 (Atharvaveda Parisistas (Naksatrakalpa, Paris. 1) avparis_1,10.2): AVPariś 1.10.2: under Svāti make a girl fast; she quickly gets a husband (marriage-seeking rite, not wedding timing; "[kanyām]" editorial — W).
- UPANAYANA-P8-075 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Upanayana-prakarana, printed p.171): SRM p.171 (Bṛhaspati): grading of upanayana by the Sun's sign among Makara-Kumbha, Mīna-Meṣa, Vṛṣa-Mithuna (madhyama / uttama / adhama). W: the pāda parse is ambiguous — read with the preceding prose "mīnameṣayos tu praśastataraḥ", Mīna-Meṣa is uttama.
- UPANAYANA-P8-087 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Upanayana-prakarana, printed p.174): SRM p.174 (Muhūrtatattva): DEFINITION — the 8 galagraha days to be avoided: the four from the 13th (13, 14, 15/30, 1), the three from the 7th (7, 8, 9), and the 4th; Garga adds the 6th. W: which "15th" (pūrṇimā or amāvāsyā) the text does not say.
- UPANAYANA-P8-098 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Upanayana-prakarana, printed p.178): SRM p.178 ("Manu"): forenoon is the main time; midday middling; afternoon condemned. (The verse is not in the Manusmṛti vulgate — attribution as given by SRM; W.)
- VIVAH-P8-051 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vivaha-prakarana, printed p.457): SRM p.457: a girl is not to be married within six years (of age) … (W: "vatsaradvayam" — two years each enjoyed by Soma, Gandharva and Agni — the six-year period is the sum).
- ANNAPRASHANA-P8-019 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vivaha-prakarana, printed p.466): SRM p.466: Sun in Mīna, Dhanus, Siṃha — no "anna" (Interp.: annaprāśana) — W.
- VIVAH-P8-078 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vivaha-prakarana, printed p.470): SRM p.470 (Dīpikā): in all kāmya etc. acts avoid the kṣaya-māsa and the (month) after the saṃkrānti — W on exact scope.
- GARBHADHANA-P8-044 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Garbhādhāna-prayoga, printed p.694): SRM p.694: in Śravaṇa, Rohiṇī, Hasta, Anurādhā, Svāti, Revatī, the three Uttarās or Śatatārakā (Śatabhiṣaj); the text also lists fallback nakṣatras (Puṣya, Dhaniṣṭhā, Mṛgaśiras, Aśvinī, Citrā, Punarvasu) when no janma-nakṣatra or utpāta fault applies (W: fallback clause read from the scan only, not quoted).
- KARNAVEDHA-P8-010 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Karṇavedha, printed p.873): SRM2 p.873 (Madanaratna): in the 1st, 7th, 8th, 10th or 12th (month/year; unit not stated, W).
- KARNAVEDHA-P8-011 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Karṇavedha, printed p.873): SRM2 p.873 (Garga): in the 6th, 7th or 8th month, or the 8th year (printed "aṣṭame" twice, W); in Kārttika, Pauṣa, Caitra or Phālguna; bright fortnight, auspicious day. CONFLICT: Vyavahāroccaya bans Caitra and Pauṣa (next record).
- KARNAVEDHA-P8-017 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Karṇavedha, printed p.873): SRM2 p.873 (Bṛhaspati): Mṛgaśiras, Puṣya ("āryo gurus tasya nakṣatraṃ"), the Uttarās, Punarvasu, Hasta, Citrā, Aśvinī, Śravaṇa, Dhaniṣṭhā and Revatī. Caṇḍeśvara also allows Svāti (Hasta, Aśvinī, Svāti, Punarvasu, Mṛga, Puṣya, Citrā, Śravaṇa, Revatī). W: reading "sauma/āditya" from the gloss.
- UPAVESHANA-P8-001 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Bhūmyupaveśana, printed p.891): SRM2 p.891 (prayoga): bhūmyupaveśana in the 5th month, in the bright fortnight (or the dark one except the five days from its 11th), not on a riktā tithi; in the Uttarās, Mṛgaśiras, Puṣya, Kṛttikā, Jyeṣṭhā, Rohiṇī, Hasta, Uttarāṣāḍhā, Anurādhā, Uttarabhādrapadā or Aśvinī (nakṣatra list read from the scan, W); especially on a Tuesday, in the forenoon, in an auspicious lagna.
- MUNDAN_CHUDAKARANA-P8-055 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Cūḍākarma, printed p.900): SRM2 p.900 (Kātyāyana): within three seasons of a festivity (maṇḍana, i.e. a marriage) in the family, no tonsure; departure soon after entry is undesirable; do not do three auspicious rites (together). W: the scope of "maṅgalatraya".
- TRAVEL-P8-039 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Cūḍākarma, printed p.900): SRM2 p.900 (Kātyāyana): departure (nirgama) soon after entry (praveśa) is not desirable (period not stated; context: three seasons, W).
- VIDYARAMBHA-P8-016 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, Akṣarasvīkāra, printed p.905): SRM2 p.905 (Rājamārtaṇḍa): vidyārambha is commended when Madhuripu (Viṣṇu) has woken, with a strong Moon, Jupiter and Venus unafflicted (W: rest of verse paraphrased from the scan).
- TRAVEL-P8-040 (Baudhayana GS 3.5.2): BGS 3.5.2–4: when one who has dwelt (somewhere) ten (nights) or more is about to set out, with his wife and his fires, he offers the vāstoṣpatīya and then departs; some say this applies to every āhitāgni, others to the yāyāvara. W: the object of "daśa" (nights/days) is unstated.
- GRIHA_PRAVESH_NEW-P8-008 (Hiranyakesi Grhyasutra 1.8.27.9): HGS 1.8.27.9–10: the new house is pacified under Anurādhā, and then at night a fire is kindled inside the house. W: the text does not use a word for "entry"; reading 27.10 as first occupation is Interp.
- GRIHA_PRAVESH_AFTER_TRAVEL-P8-001 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Gṛhapraveśa, printed p.809): SRM p.808–809: some apply the house-entry rite only to a new house, others only to return from another village; Gopīnātha rejects both and concludes it serves both purposes (ĀśvGS supports the return use). So the entry rite (and its p.807 timing) is stated for return from travel as well. Interp.: whether the p.807 timing rules carry over is not said explicitly (W).
- GRIHA_PRAVESH_NEW-P8-016 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Gṛhapraveśa, printed p.807): SRM p.807 (Mārtaṇḍa, with gloss): counting from the Sun's nakṣatra, the first five and the eight from the 14th are bad for entry; the rest are good. W: gloss arithmetic read from the scan.
- GRIHA_PRAVESH_NEW-P8-017 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Gṛhapraveśa, printed p.807): SRM p.807 (Vasiṣṭha): entry by day is auspicious; at night by the strength of Sun and Moon it increases sons and grandsons; the second half (matsyadhvaja = Kāma, his day = trayodaśī) excludes certain nights (W: parse uncertain). Conflicting day/night readings kept verbatim.
- GRIHA_PRAVESH_NEW-P8-019 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Gṛhapraveśa, printed p.807): SRM p.807 (Nārada): do not enter a house without doors, without a roof, or before bali and feeding (Brahmins) are done. W: the reading of "anācchanna" is uncertain.
- PUMSAVANA-P8-036 (Samskara Kaustubha (Anantadeva) Puṃsavana-kāla, image n129, margin folio 54): SK n129 (Lalla, on Moon strength): in the bright fortnight the Moon is of middling strength for the first ten days from pratipad (continuation on the next image, W).
- PUMSAVANA-P8-040 (Samskara Kaustubha (Anantadeva) Puṃsavana-kāla, image n130): SK n130 (Bṛhaspati, in Pārijāta): drekkāṇa, weekday, aṃśa, lagna and horā of Jupiter, Venus, Mercury and Moon are good for puṃsavana. W: printed "titubhāvahāḥ" read as śubhāvahāḥ.
- PUMSAVANA-P8-042 (Samskara Kaustubha (Anantadeva) Puṃsavana-kāla, image n130): SK n130: puṃsavana etc., pretakarma, monthly and regular rites may be done in the adhika month (W: first words of the verse read from the scan).
- SIMANTONNAYANA-P8-029 (Samskara Kaustubha (Anantadeva) Sīmantonnayana-kāla, image n131, margin folio 55): SK n131 attributes this verse to Vyāsa; SRM2 p.822 attributes the same verse to Bṛhaspati (attribution conflict between works, W). Male planets' weekdays (Sun, Mars, Jupiter) good; female (Moon, Venus) middling; avoid Mercury and Saturn.
- MUNDAN_CHUDAKARANA-P8-057 (Samskara Kaustubha (Anantadeva) Caula (cūḍākarma), image n246): SK n246: tonsure in an adhika month, in the birth month or under the birth star is inauspicious. W: the first word is printed "रक्षौरं" (= kṣauraṃ?).
- MUNDAN_CHUDAKARANA-P8-061 (Samskara Kaustubha (Anantadeva) Caula (cūḍākarma), image n246): SK n246 (Lalla): leaving aside the janma nakṣatra itself, the tārā called janma is auspicious for marriage, upanayana, travel, annaprāśana and tonsure. W: the verse is difficult; "hetāre" may be read as "he tāre".
- UPANAYANA-P8-107 (Samskara Kaustubha (Anantadeva) Upanayana-kāla, image n260): SK n260 (Bṛhaspati): Sun in Capricorn or Aquarius middling(?), Pisces or Aries middling, Taurus or Gemini best. W: the verse puts "madhyamam" after both pairs; "atyadhamam" scope uncertain. CONFLICT with the next record (Caitra with the Sun in Pisces best).
- VIVAH-P8-092 (Samskara Kaustubha (Anantadeva) Vivāha-kāla, image n418): SK n418 (Bṛhaspati, in Pārijāta): Mṛgaśiras, Maghā, Hasta, Aśvinī(?), Anurādhā, Mūla, Aśvinī, Svāti, the three Uttarās, Revatī and Rohiṇī; all others always excluded. W: "aśva" and "aśvi" both appear in the printed text.
- BRIDE_ENTRY-P8-017 (Samskara Kaustubha (Anantadeva) Vadhūpraveśa, image n479, margin folio 229): SK n479 (Saṃgraha): entry on an even tithi within 16 days of the wedding; after that, in odd months/years (per the following line, W, not transcribed).
- DVIRAGAMANA-P8-004 (Samskara Kaustubha (Anantadeva) Dvirāgamana, image n480): SK n480: in the stated cases (lines on Venus in Revatī-Kṛttikā etc.; W) pratiśukra does not apply at dvirāgamana. CONFLICT with the preceding line, resolved in the source by special conditions not transcribed.

## 6. Sources

**Obtained and used this pass (beyond the pass-5/7 corpus):**
- **Saṃskāra Ratnamālā, ASS 39 (1899):**
  - Part 1 archive.org item `samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u`: page images and hOCR search text.
  - Part 2 item `…part2anandasram391_625_j`: page images, djvu text and hOCR.
  - Second Part 1 copy `samskararatnamal01bhat`, used for pp.806–807, which are missing from the main scan.
  - Page-image ↔ printed-page offsets:
    - Part 1: n = p+3 near p.170–480; n = p+7 from about p.560 to the end.
    - Part 2: n = p−784.
  - Images are saved in `sources/pass8/rm/`. Short excerpts are in `sources/pass8/rm/transcriptions_pass8_rm.txt` (the local_copy for all Ratnamālā records).
- **Epics and Purāṇa:** GRETIL Mahābhārata, Rāmāyaṇa and Brahma Purāṇa (pass-5 copies).
- **AV Pariśiṣṭas:** GRETIL `sa_atharvavedapariziSTas.txt`.

**Located but not yet worked (they exist on archive.org; the earlier "not obtained" status is superseded):**
- Saṃskāra Kaustubha (Anantadeva, NSP 1916), now WORKED in B41–B47 (images and excerpts in `sources/pass8/sk/`): `samskarakaustubhaanatadevaed.wasudevalakshmanashastripaniskarnirnayasagarpress1916`.
- Saṃskāra Gaṇapati (Rāmakṛṣṇa, Chowkhamba 1938); its OCR and page index were fetched to `sources/pass8/sg/`: `kuob-samskara-ganapati-by-yagnika-sri-rama-krishna-shar`, with DLI copies `in.ernet.dli.2015.485512` and `in.ernet.dli.2015.352278`.

**Not obtained or not swept:**
- Śrauta Sūtras and Brāhmaṇas: not swept, apart from Taittirīya Brāhmaṇa 1.5.2.7, used in B21 for the devanakṣatra definition.
- Naiṣadhīyacarita with commentary: a 7 MB OCR copy exists at `sources/pass7/ia_texts/naishadha_rgfb.txt`, but the OCR is poor and it has not been swept.
- Yama smṛti: not obtained.
- Ratnamālā Part 1: vāgdāna (~pp.520–530) and the sāgnika pravāsa section (pp.791–803, travel by an āhitāgni; the OCR shows little timing content) have not been read from images.


### 6.1 Texts checked with nothing found

See `nothing_found_pass8.md` for every entry (what was searched, where and how). Counts by text:

| text | nothing-found pairs |
|---|---|
| Vaikhanasa Dharmasutra | 14 |
| Narada Smrti | 14 |
| Parasara Smrti | 14 |
| Angirasa Smrti | 14 |
| Katyayana Smrti | 14 |
| Brhaspati Smrti | 14 |
| Apastamba Dharmasutra | 13 |
| Rgveda Samhita | 13 |
| Atharvaveda Samhita (Saunaka) | 13 |
| Kumarasambhava (Kalidasa) | 13 |
| Baudhayana Dharmasutra | 12 |
| Vasistha Dharmasutra | 12 |
| Mahabharata | 12 |
| Valmiki Ramayana | 12 |
| Brahma Purana | 11 |
| Atharvaveda Parisistas (Naksatrakalpa, Paris. 1) | 11 |
| Gobhila Grhyasutra | 10 |
| Khadira Grhyasutra | 10 |
| Jaiminiya Grhyasutra | 9 |
| Apastamba Grhyasutra | 8 |
| Hiranyakesi Grhyasutra | 8 |
| Varaha Grhyasutra | 8 |
| Agnivesya Grhyasutra | 8 |
| Sankhayana Grhyasutra | 7 |
| Kathaka Grhyasutra (Laugaksi) | 7 |
| Asvalayana Grhyasutra | 6 |
| Paraskara Grhyasutra (with Parisista) | 6 |
| Bharadvaja Grhyasutra | 6 |
| Manava Grhyasutra | 6 |
| Vaikhanasa Grhyasutra | 6 |
| Kausitaki Grhyasutra | 5 |
| Baudhayana Grhyasutra | 4 |
| Samskara Kaustubha (Anantadeva) | 3 |

## 7. Impacts on the Rule Architect

1. **Type of entry is a required input for griha_pravesh.** SRM p.567 sets different day/night rules for three kinds of entry: bride entry, a new house, and a repaired old house. SRM p.809 applies the entry rite to both a new house and return from travel. The DSL needs `entry_type ∈ {new, old_repaired, after_travel, bride}`, and day/night must be gated per type.
2. **Exemptions that switch off general gates** must be supported per activity, scoped to the source, and must not be generalised:
   - garbhādhāna: no asta or malamāsa gate (SRM p.694);
   - nāmakaraṇa inside its prescribed window: no asta, malamāsa, tithi or nakṣatra quality gate (SRM p.850);
   - Bṛhaspati (p.851): fixed-time acts are not barred by combustion or retrogression;
   - Māṇḍavya (p.569): no combustion bar for daily travel, an old house, rites up to annaprāśana, or bride entry;
   - adhika-māsa permitted for sīmanta, puṃsavana and jātakarma (p.833).
3. **Window precedence:**
   - SRM p.850 and Nārada (p.851): quality checks apply only after the primary window has been missed.
   - SRM p.179: the own-śākhā rule is primary and others are for emergencies.
   
   Both need a "primary window vs fallback" construct.
4. **Pratikūla, a family-death embargo (SRM pp.480–482):** the period depends on the relation (father 1 year, mother ½, wife 3 months, brother or son 1½ months, other sapiṇḍa 1 month). The sources conflict: one month with a śānti, three seasons, or no marriage. It also covers praveśa, nirgama, muṇḍana and maṇḍana (Medhātithi), and Kātyāyana p.900 adds a three-season bar on tonsure after a family festivity. This needs a family-event input that the current schema does not have.
5. **Pakṣacchidra ghaṭī-level exclusions** (sīmanta p.821, Vasiṣṭha vs Kaśyapa) need sub-tithi spans.
6. **Varṇa-dependent rules:** Bṛhaspati's weekdays for cūḍā (p.899), the nāmakaraṇa day by varṇa (p.850) and Nārada's day/night rule for sīmanta (p.822). The DSL needs `varna` as an input, or these must stay non-executable.
7. **Lagna and navāṃśa sets** for karṇavedha, sīmanta, cūḍā, garbhādhāna and puṃsavana need lagna computation, which is not in the pass-4 DSL; 373 of the 406 not-formalized records are blocked for the same reason (`NOT_FORMALIZED_IN_PASS4_ARCHITECTURE`).
8. **Puṇya-nakṣatra:** the gṛhya "puṇye nakṣatre" still has no single definition. The candidates are Baudhāyana Paribhāṣā 1.2.14 with TB 1.5.2.7 (devanakṣatras Kṛttikā–Viśākhā, B21), the Sudarśana and Mātṛdatta glosses, and the Ratnamālā lists given activity by activity. Keep the lists per work and do not merge them.


## 8. What is left (resume plan)

Resume from `pass8_work/ledger.json`. The last batch is **B47**, and the next is **B48: Saṃskāra Gaṇapati**. In order:

1. **Core-29, priority 2, still open:**
   - **Saṃskāra Gaṇapati (13 pairs).** The archive.org item `kuob-samskara-ganapati-by-yagnika-sri-rama-krishna-shar` is now on the box: hOCR search text, page index and page_numbers are in `sources/pass8/sg/`, but no images have been fetched yet. The table of contents (leaves 10–60) gives printed pages for the kāla subsections, read from OCR only (W):
     - garbhādhāna muhūrta: tithis p.225, nakṣatras p.421(?);
     - niṣkramaṇa and upaveśana: p.572;
     - cūḍā: tithis p.610, nakṣatras p.611;
     - upanayana: tithis p.627, varjya nakṣatras p.652;
     - vivāha: tithis, vāras and nakṣatras p.732, kāla p.736;
     - vadhūpraveśa kāla: in the vivāha part.
     Leaf ≈ printed page +63 (near leaf 100–300) to +73 (near leaf 500–900). Verify each image against its printed page number. The yātrā hits are at leaves 589–593.
   - **Naiṣadhīya (14):** the OCR is poor.
   - **Śrauta Sūtras (14) and Brāhmaṇas (14):** sweep, or record as nothing-found.
2. **Core-29, Ratnamālā leftovers:** vāgdāna (~pp.520–530) and sāgnika pravāsa (pp.791–803).
3. **Priority 3, the 406 not-formalized records:** this is an architecture issue (section 7), and no research is needed.
4. **Priority 4, the 258 non-gating records (69 core):** the recheck has not started.
5. **Extended sweep (source_set="extended_list"):** only B01 (Muhūrta Cintāmaṇi ch.1, 48 records) is done. The 140 extended priority-1 records are untouched. Next are MC ch.2–13, Nārada Purāṇa, Nārada Saṃhitā and Agni 121, then the Gṛhya/Dharma/Smṛti, Nibandha and Purāṇa sections, then the Vāstu works.
6. After each batch, re-run `python3 pass8_work/make_reports.py`.

