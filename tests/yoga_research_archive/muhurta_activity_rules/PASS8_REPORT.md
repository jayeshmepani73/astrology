# PASS 8 REPORT — INTERIM

Generated 2026-11-27 12:04 IST. Interim report: the run stopped at a clean batch boundary (after batch B85). Core-29 work (priorities 1 and 2 and the core non-gating recheck) is complete. Extended sweep: all 140 extended priority-1 records are dispositioned (B59–B65), all 189 extended non-gating records are rechecked (B66), and the new-pair sweep has covered Muhūrta Cintāmaṇi (B67) and Nārada Purāṇa 1.56 (B68–B69), Nārada Saṃhitā (B70), the Agni Purāṇa (B72–B73), Vivāhapaṭala (B74), Ṭikanikayātrā (B75), Yogayātrā (B76), Bṛhadyātrā (B77) the Kauthuma Gṛhyasūtra (B78), the Kauśika-paddhati (B79), the Bṛhatsaṃhitā (B80) and the Kālaprakāśikā (B81–B85); the pass-8 conflicts register `conflicts_pass8.json` was opened (P8-C01); work names were normalized in a working map (B71, `pass8_work/work_name_map.json`, rules.json untouched). The rest of the new-pair sweep is left (see section 8). Every count below is computed from the output files as they stand. The ledger `pass8_work/ledger.json` is ready to resume: finished batches are marked `done` and are skipped if re-run.

Outputs (all valid JSON, re-checked after B69 at 2026-11-27 12:04 IST; every pass-8 quote and context_quote re-verified in its local_copy; none was truncated, and the batch counts in the ledger match the records, corrections and nothing-found entries in the files):

- `rules_pass8_additions.json`: **1431** records
- `corrections_pass8.json`: **411** corrections
- `nothing_found_pass8.json`: **792** entries (and `nothing_found_pass8.md`)
- ledger: **122** finished batches
- `rules.json` not modified: sha256 212bf16b825ab0ff… unchanged. Its mtime now reads 2026-11-20 16:40 IST because the box filesystem was restored from a snapshot at about 16:39–16:44 IST (every project file was rewritten then); its content is identical. `architecture/` not touched; nothing committed.

## 1. Counts

### 1.1 Records by source_set and witness status

| source_set | records |
|---|---|
| core_29 | 951 |
| extended_list | 480 |

Status: P = 946, T = 485 (P = typed witness VQ; T = transcribed from a checked scan image).

W items (where the interpretation flags a reading or parse as unverified): 167 records.

### 1.2 Records per activity

| activity | records | of which core_29 | extended_list |
|---|---|---|---|
| upanayana | 161 | 133 | 28 |
| vivah | 138 | 116 | 22 |
| mundan_chudakarana | 99 | 75 | 24 |
| namkarana | 87 | 65 | 22 |
| travel | 70 | 49 | 21 |
| upakarma | 66 | 57 | 9 |
| garbhadhana | 64 | 47 | 17 |
| pumsavana | 58 | 42 | 16 |
| annaprashana | 58 | 42 | 16 |
| simantonnayana | 48 | 42 | 6 |
| karnavedha | 47 | 35 | 12 |
| vidyarambha | 39 | 29 | 10 |
| griha_pravesh_new | 37 | 28 | 9 |
| vedarambha | 34 | 26 | 8 |
| samavartana | 29 | 16 | 13 |
| jatakarma | 28 | 20 | 8 |
| bride_entry | 26 | 21 | 5 |
| bhoomi_pujan_shilanyas | 24 | 11 | 13 |
| nishkramana | 21 | 16 | 5 |
| idol_pratishtha | 20 | 6 | 14 |
| royal_coronation | 17 | 6 | 11 |
| keshanta | 17 | 15 | 2 |
| sagai_vagdana | 17 | 13 | 4 |
| bath_after_illness | 17 | 0 | 17 |
| shaving | 12 | 1 | 11 |
| ploughing | 12 | 0 | 12 |
| jewellery_wearing | 11 | 0 | 11 |
| vastu_shanti | 10 | 7 | 3 |
| griha_pravesh_old | 10 | 8 | 2 |
| sowing | 10 | 1 | 9 |
| vehicle_purchase | 10 | 0 | 10 |
| well_digging | 9 | 1 | 8 |
| new_clothes | 9 | 1 | 8 |
| cattle_trade | 9 | 0 | 9 |
| business_shop_opening | 9 | 0 | 9 |
| tree_planting | 8 | 0 | 8 |
| new_grain_eating | 8 | 0 | 8 |
| starting_medicine | 8 | 2 | 6 |
| chhathi_shashthi_puja | 7 | 7 | 0 |
| griha_pravesh_after_travel | 7 | 4 | 3 |
| grain_storage | 7 | 0 | 7 |
| harvest | 7 | 0 | 7 |
| diksha | 6 | 1 | 5 |
| yajna_havan | 6 | 0 | 6 |
| upaveshana | 5 | 1 | 4 |
| cradling | 4 | 2 | 2 |
| dviragamana | 4 | 4 | 0 |
| new_job | 4 | 0 | 4 |
| jewellery_manufacture | 3 | 0 | 3 |
| loans | 3 | 0 | 3 |
| surgery_medical | 2 | 1 | 1 |
| debt_repayment | 2 | 0 | 2 |
| medicine_preparation | 2 | 0 | 2 |
| property_purchase | 2 | 0 | 2 |
| legal_matters | 2 | 0 | 2 |
| boat_building | 1 | 0 | 1 |

### 1.3 Records per text

| text (core-29 group, or the work for extended_list) | records |
|---|---|
| Samskara Ratnamala (Gopinatha Dikshita, ASS 39, 1899) | 256 |
| Kalaprakasika [extended] | 151 |
| Samskara Ganapati (Pandit Sri Rama Krsna 1938) | 116 |
| Samskara Kaustubha (Anantadeva, NSP 1916) | 85 |
| Smritis / Dharmasutras (Manu, Yajnavalkya, Narada, Visnu, Katyayana, Parasara, Angirasa, Yama; Apastamba, Gautama, Baudhayana, Vasistha, Vaikhanasa DhS) | 78 |
| Muhurta Chintamani [extended] | 64 |
| Narada Purana (Purvabhaga 1.56, jyotisha) [extended] | 62 |
| Muhurta Martanda (Narayana) [extended] | 58 |
| Agni Purana [extended] | 53 |
| Brahmanas | 35 |
| Brhat Samhita (Varahamihira) [extended] | 32 |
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
| Narada Samhita (Jyotisha) [extended] | 19 |
| Apastamba Grhyasutra | 18 |
| Kathaka (Laugaksi) Grhyasutra | 18 |
| Bharadvaja Grhyasutra | 17 |
| Kausika-paddhati (Kesava) on Kausika Sutra [extended] | 16 |
| Mahabharata | 15 |
| Kauthuma Grhyasutra [extended] | 14 |
| Asvalayana Grhyasutra | 10 |
| Yogayatra (Varahamihira) [extended] | 8 |
| Ramayana (Valmiki) | 6 |
| Naishadhiyacharita with commentary (Mallinatha/Narayana) | 6 |
| Brahma Purana | 4 |
| Brhadyatra (Varahamihira) [extended] | 2 |
| Tikanikayatra (Varahamihira) [extended] | 1 |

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
| B48_ganapati_vivah_vagdana | 34 | 0 | 0 |
| B49_ganapati_simanta_namakarana | 22 | 0 | 0 |
| B50_ganapati_karnavedha_annaprashana | 20 | 0 | 0 |
| B51_ganapati_chudakarana | 11 | 0 | 0 |
| B52_ganapati_aksharambha_upanayana | 15 | 0 | 0 |
| B53_ganapati_griha_travel | 14 | 0 | 0 |
| B54_ratnamala_vagdana | 4 | 0 | 0 |
| B55_naishadhiya | 6 | 0 | 13 |
| B56a_taittiriya_brahmana | 31 | 0 | 0 |
| B56b_satapatha_brahmana | 3 | 0 | 0 |
| B56c_kausitaki_brahmana | 1 | 0 | 0 |
| B57_core_nongating_recheck | 0 | 69 | 0 |
| B58_srauta_sutras_nf | 0 | 0 | 14 |
| B59_ext_mc_p1 | 0 | 37 | 0 |
| B60_ext_np156_p1 | 0 | 20 | 0 |
| B61_ext_ns_p1 | 0 | 17 | 0 |
| B62_ext_varaha_p1 | 0 | 21 | 0 |
| B63_ext_agni_misc_p1 | 0 | 12 | 0 |
| B64_ext_kp_vm_p1 | 0 | 15 | 0 |
| B65_ext_rest_p1 | 0 | 18 | 0 |
| B66_ext_nongating_recheck | 0 | 189 | 0 |
| B67_newpair_mc | 16 | 0 | 3 |
| B68_newpair_np156 | 48 | 0 | 0 |
| B69_newpair_np156b | 14 | 0 | 24 |
| B70_newpair_ns | 19 | 0 | 19 |
| B71_worknorm | 0 | 0 | 0 |
| B72_newpair_agni121 | 40 | 0 | 0 |
| B73_newpair_agni_rest | 13 | 0 | 22 |
| B74_nf_vivahapatala | 0 | 0 | 58 |
| B75_tikanikayatra | 1 | 0 | 57 |
| B76_yogayatra | 8 | 0 | 56 |
| B77_brhadyatra | 2 | 0 | 54 |
| B78_kauthuma | 14 | 0 | 50 |
| B79_kausikapaddhati | 16 | 0 | 44 |
| B80_brhatsamhita | 32 | 0 | 35 |
| B81_kalaprakasika_samskaras | 34 | 0 | 0 |
| B82_kalaprakasika_vivah_garbha | 22 | 0 | 0 |
| B83_kalaprakasika_agri_goods | 40 | 0 | 0 |
| B84_kalaprakasika_house_king_deity | 30 | 0 | 0 |
| B85_kalaprakasika_travel_rest | 25 | 0 | 11 |
| B86_mm_samskara | 25 | 0 | 0 |
| B87_mm_rest | 33 | 0 | 9 |

## 2. Gap-list progress (extraction_gaps_pass8, generated 15:07 IST)

Categories in the gap file: partial 104, non_gating 258, unresolved 41, non_executable 406, ocr_damaged 8; 817 records with gaps.

| priority / category | total in gap file | core-29 | core-29 dispositioned in pass 8 | extended-list | extended dispositioned |
|---|---|---|---|---|---|
| 1. damaged + unresolved + partial | 153 | 13 | 13 | 140 | 140 |
| 3. non_executable | 406 | 12 | 0 | 394 | 0 |
| 4. non_gating | 258 | 69 | 69 | 189 | 189 |

Priority 1 status-after values (core-29 and extended): unresolved_same_work ×8; partially_resolved: bālya/vārdhaka days stated; asta orb not stated (astronomical input) ×4; partially_resolved: as NAMKARANA-020 ×4; unresolved_same_work; cross-work candidates W ×4; unresolved_same_work; cross_work_candidates_listed ×2; not_research_blocked: architecture formalization ×2; resolved_same_work ×2; partially_resolved: as VIVAH-117 ×2; partially_resolved: as VIVAH-015 ×2; unresolved_same_work: scan obstructed / term undefined ×2; resolved_by_reading: observational input ×2; resolved_by_translation_W ×1; partially_resolved: season known, lunar-month mapping still needs a source ×1; resolved_same_corpus: definition explicit; star list from the śruti it quotes (TB 1.5.2.7) ×1; unresolved_same_work; cross_work_candidate_W ×1; resolved_by_reading: no constraint (free choice) ×1; resolved_by_reading: exemption (alternative view) ×1; resolved_by_reading: deferral to custom (not computable by design) ×1; resolved_by_reading: after-sunset, open end; alternative "or at the Brahmins' word" ×1; unresolved_same_work; cross_verse_candidate_W ×1; resolved_by_print_witness: numeric table decoded ×1; not_research_blocked: architecture formalization; scopes per verse ×1; resolved_same_work: subject explicit in root text ×1; partially_resolved: span given by commentary (two views, custom-selected) ×1; resolved_by_commentary: pair support (sīmanta included) ×1; resolved_by_commentary: scope note confirmed ×1; resolved_by_commentary: cross-reference target = MC 5.8 (tithi, vara, nakshatra, lagna) ×1; partially_resolved: same-work span (3 nāḍīs) from another chapter, W ×1; unresolved_same_work: aspect and male-planet set need a horā source ×1; not_research_blocked: architecture (varṇa, birth-order inputs) ×1; not_research_blocked: architecture (door-orientation input) ×1; resolved_by_commentary: Rāhu-mukha table; vatsa-cakra counts in root text (Abhijit W) ×1; resolved_by_reading: generic purchase scope (contextual) ×1; resolved_by_reading: purchase-side only ×1; resolved_same_work: both lists stated; side-keyed ×1; confirmed_scope_note ×1; partially_resolved: same-work definition from marriage chapter (W for travel) ×1; partially_resolved: point (midnight) known; width not stated ×1; not_research_blocked: architecture (deity input) ×1; resolved_by_commentary: sattanau = lagna joined/aspected by benefics (aspect rule external) ×1; resolved_by_commentary: cross-reference to MC 6.49–51 (decoded) ×1; not_research_blocked: architecture (direction input) ×1; resolved_by_commentary: Mon/Wed/Thu/Fri ×1; resolved_by_commentary: śīrṣodaya = Ge, Le, Vi, Li, Sc, Aq ×1; resolved_by_commentary: lists decoded; activity scope = upanayana (re-map) ×1; resolved_by_commentary: as NEW_GRAIN_EATING-001-P3C02 ×1; resolved_by_commentary_source: weekday ≠ Mon, Sat ×1; resolved_by_reading_W: saumya = Mercury (Wednesday) ×1; unresolved_same_work: benefic-sign vs Mercury-sign reading W ×1; partially_resolved: term defined (5 limbs); limb lists from the chapter, Interp. ×1; partially_resolved: term defined; yoga exclusions from 425, Interp. ×1; partially_resolved: term defined; karaṇa list from 220, Interp. ×1; unresolved_same_work; cross-work parallel (MC 6.10) W ×1; unresolved: text reading (emendation candidate unverified) ×1; partially_resolved: bālya/vṛddha days stated; asta orb not stated ×1; resolved_by_second_witness: vṛddhaḥ; anchor = heliacal rising/setting (astronomical) ×1; resolved_by_reading: anchors = eclipse/portent day (Interp.) ×1; resolved_same_work + cross-work confirmation (MC 6.54); Thu/Sat NP readings W ×1; resolved_same_work (see VIVAH-131) ×1; resolved_same_work: decoded (Interp.); 3 entries W; 2 differ from MC ×1; partially_resolved: Abhijit span = 1/15 day (8th muhūrta); godhūli span not in NP ×1; resolved_by_reading: observational (omen) input, not computable from calendar ×1; resolved_by_reading + cross-work confirmation (MC 11.10, 11.36, 11.38) ×1; unresolved_same_work; parallel MC 11.39 also silent ×1; resolved_same_work: table present (night order W) ×1; partially_resolved: Abhijit = midday muhūrta (1/15 day per NP 1.56.226, W for NS); Abhijit-lagna also defined ×1; resolved_by_reading: regional input ×1; resolved_by_parallel: positive weekday reading (Tue/Thu/Sun) ×1; confirmed_conflict: commentary layer against root and parallels ×1; unresolved_same_work: sūtaka length external ×1; unresolved_same_work: sūtaka length and family custom external ×1; partially_resolved: bālya/vṛddha days by Nārada attribution (W for NS page); asta orb astronomical ×1; partially_resolved: clauses read; "cāpe/pāpe" variant W (NP 1.56.577 reads pāpe) ×1; partially_resolved: Moon clause = 6th/11th from lagna (NS root + Hindi); NP variant kept ×1; resolved_same_work: good = Wed/Thu/Fri; Saturday variant retained ×1; unresolved_same_work: aspect rules external ×1; unresolved: reading ×1; resolved_same_work: 11 stars enumerated ×1; partially_resolved: viṣṭi = karaṇa, 8 per lunar month (Interp.); positions external ×1; resolved_same_work: forward reference to VP_17–19, 74 (Interp.) ×1; confirmed_scope: royal subtype (contextual) ×1; partially_resolved: same-work definitions by cross-reference (Interp.) ×1; unresolved_same_work; same-author candidate W ×1; resolved_by_reading: contextual (karaṇa-act association) ×1; confirmed_conflict (source declines to resolve) ×1; resolved_by_reading + cross-work agreement (Abhijit W) ×1; resolved_by_reading + cross-work agreement ×1; not_research_blocked: architecture ×1; resolved_by_same_author_definition (W, different work) ×1; confirmed_conflict ×1; unresolved_same_work; cross-work candidate W ×1; unresolved: reading (no variant reported) ×1; partially_resolved: reading = viddha; definition external (W) ×1; unresolved: reading (MS variants recorded) ×1; not_research_blocked: architecture (eclipse-history input) ×1; unresolved_same_work: scope term ×1; unresolved_same_work (no witness); cross-work candidate W ×1; partially_resolved: Gulika period defined in same work; Gulika-point convention (start/end) W ×1; partially_resolved: as -P3C01 ×1; partially_resolved: tithi-based Pradhosham defined in same work (other chapter; applicability W) ×1; partially_resolved: Veda lord mapping resolved; asta orb astronomical input ×1; not_research_blocked: architecture (day-span nakṣatra test); meaning read ×1; confirmed_conflict: same page praises and prohibits Māgha ×1; resolved_by_reading: tithis 4, 8, 30 avoided ×1; resolved_by_reading: Tuesday rejected ×1; unresolved_same_work: lagna class not stated ×1; resolved_by_parallel: pañcāṅga-śuddhi defined in NP 1.56.440 (same Nārada text) ×1; resolved_by_parallel: tārā/Moon strength from NP 1.56.272, 285–287 ×1; unresolved_same_work: krama undefined; MC 1.44 candidate W ×1; partially_resolved: term defined in VM; sign→direction from NP 1.56.627 (W) ×1; partially_resolved: Gulika = Saturn's half-prahara moving clockwise; direction start unresolved ×1; unresolved_same_work: viṣṭi direction table not found ×1; resolved_by_commentary: ādya pakṣa = śukla (OCR, W) ×1; resolved_by_commentary: 12th and 5th free of malefics (OCR, W) ×1; partially_resolved: refers back to the puṃ-lagna rule; referent not re-read (W) ×1; not_research_blocked: architecture (occasion input) ×1; resolved_same_work: conditions enumerated in the verse ×1; resolved_by_parallel: NP 1.56.285–287 ×1; resolved_by_parallel: NP 1.56.272 ×1; resolved_by_commentary: reading ripor-jayārthinām ×1; resolved_by_commentary ×1; resolved_by_commentary: scope confirmed (enemy conquest only) ×1; partially_resolved: three-clause reading Interp. (W); punctuation collation still open ×1; resolved_by_reading: root bahula (dark fortnight); Marathi variant kept as conflict note ×1; confirmed_scope: source's own scope ×1; unresolved_same_work: horā sense; planetary-hour candidate W ×1; confirmed_conflict: no new reading in pass 8 ×1; partially_resolved: bālya/vṛddha days cross-work; asta orb astronomical input ×1; unresolved_same_work: OCR unusable; page not re-read ×1; unresolved_same_work: lagna class not stated; parallel has none ×1.

**Priority 3 (non_executable)** is not research-blocked: 373 of the 406 carry blocker `NOT_FORMALIZED_IN_PASS4_ARCHITECTURE`, i.e. the evidence exists and the gap is in the architecture DSL, which this pass may not edit. No pass-8 work was done on them; they are listed for the Rule Architect (section 7).

Priority 4 recheck status-after values: confirmed_non_gating ×123; confirmed_non_resolving ×101; confirmed_non_gating_not_reverified ×32; confirmed_non_resolving_not_reverified ×1; reclass_candidate: computable with astronomical input ×1.

**Priority 4 (non_gating recheck)**: core done in B57 (69 of 69 core records rechecked, all kept); extended done in B66 (189 of 189; 33 kept on the record text but not re-verifiable because no local copy holds the quote or the record has none; 1 flagged as a reclassification candidate, PROPERTY_PURCHASE-001-P3C02).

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
| Naishadhiyacharita with commentary (Mallinatha/Narayana) | 14 | 0 | 1 | 13 | 0 |
| Srauta Sutras | 14 | 0 | 0 | 14 | 0 |
| Brahmanas | 14 | 0 | 14 | 0 | 0 |
| Smritis / Dharmasutras (Manu, Yajnavalkya, Narada, Visnu, Katyayana, Parasara, Angirasa, Yama; Apastamba, Gautama, Baudhayana, Vasistha, Vaikhanasa DhS) | 14 | 6 | 5 | 9 | 0 |
| Samskara Ganapati (Pandit Sri Rama Krsna 1938) | 14 | 1 | 13 | 0 | 0 |
| Samskara Ratnamala (Gopinatha Dikshita, ASS 39, 1899) | 14 | 1 | 14 | 0 | 0 |
| Samskara Kaustubha (Anantadeva, NSP 1916) | 14 | 1 | 10 | 3 | 0 |
| **total** | 406 | 84 | 156 | 209 | 0 |

Open pairs (no record before pass 8, and neither a pass-8 record nor a nothing-found entry):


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
- **VIVAH-P8-105** (vivah, Samskara Ganapati (Ramakrishna) Vivāha-kāla (1.4), image n297, p.228): SG p.228 (Vasiṣṭha): marriage, sacrifice, upanayana, consecration, tithi-vratas, tonsure, festivals, parvan rites and vāstu/house entry are all reckoned by the lunar month. CONFLICT: Ṛṣyaśṛṅga (same page) prefers the solar month for marriage, vrata and yajña; regional rule (Jyotirnibandha) follows. — quote: “उद्वाहयज्ञोपनयप्रतिष्ठातिथिव्रतक्षौरमहोत्सवाद्यम् । पर्वक्रिया वास्तुगृहप्रवेशः सर्वं हि चान्द्रेण विगृह्यमेतत्”
- **UPANAYANA-P8-122** (upanayana, Samskara Ganapati (Ramakrishna) Vivāha-kāla (1.4), image n297, p.228): SG p.228 (Vasiṣṭha): marriage, sacrifice, upanayana, consecration, tithi-vratas, tonsure, festivals, parvan rites and vāstu/house entry are all reckoned by the lunar month. CONFLICT: Ṛṣyaśṛṅga (same page) prefers the solar month for marriage, vrata and yajña; regional rule (Jyotirnibandha) follows. — quote: “उद्वाहयज्ञोपनयप्रतिष्ठातिथिव्रतक्षौरमहोत्सवाद्यम् । पर्वक्रिया वास्तुगृहप्रवेशः सर्वं हि चान्द्रेण विगृह्यमेतत्”
- **GRIHA_PRAVESH_NEW-P8-023** (griha_pravesh_new, Samskara Ganapati (Ramakrishna) Vivāha-kāla (1.4), image n297, p.228): SG p.228 (Vasiṣṭha): marriage, sacrifice, upanayana, consecration, tithi-vratas, tonsure, festivals, parvan rites and vāstu/house entry are all reckoned by the lunar month. CONFLICT: Ṛṣyaśṛṅga (same page) prefers the solar month for marriage, vrata and yajña; regional rule (Jyotirnibandha) follows. — quote: “उद्वाहयज्ञोपनयप्रतिष्ठातिथिव्रतक्षौरमहोत्सवाद्यम् । पर्वक्रिया वास्तुगृहप्रवेशः सर्वं हि चान्द्रेण विगृह्यमेतत्”
- **VIVAH-P8-111** (vivah, Samskara Ganapati (Ramakrishna) Vivāha-kāla (1.4), image n300, p.231): SG p.231 (Vṛddhagarga): Sunday, Saturday or Tuesday makes the bride quarrelsome; Monday brings a co-wife. CONFLICT with Vyāsa (Monday good). — quote: “अर्कार्किभौमवाराणां दिनेषु कलहप्रिया”
- **SIMANTONNAYANA-P8-036** (simantonnayana, Samskara Ganapati (Ramakrishna) Sīmantonnayana-kāla (1.15), image n493, p.420): SG p.420 (Bṛhaspati): all tithis except pakṣacchidra (6, 8, 12 per the author) and riktā; the 15th is good; the 14th and 4th occasionally good. Kālanirṇaya: some allow the 4th, 14th and full moon if the Moon is well placed. CONFLICT with Nārada (no parvan). — quote: “पक्षच्छिद्रां च रिक्तां च विना पञ्चदशी शुभाः । चतुर्दशी चतुर्थी च कदाचित्स्युः शुभप्रदाः”
- **NAMKARANA-P8-051** (namkarana, Samskara Ganapati (Ramakrishna) Nāmakaraṇa-kāla (1.17), image n632, p.555): SG p.555 (Vasiṣṭha): by varṇa in order, the 12th or 10th, 16th, 20th and 22nd day. Varṇa input needed. CONFLICT with the other day lists on the same page. — quote: “द्वादशे दशमे वापि जन्मतो दिवसे शुभे । षोडशे विंशतौ चैव द्वाविंशे वर्णतः क्रमात्”
- **NAMKARANA-P8-056** (namkarana, Samskara Ganapati (Ramakrishna) Nāmakaraṇa-kāla (1.17), image n633, p.556): SG p.556 (Dharmapravṛtti): up to one year, Jupiter/Venus combustion is no defect, and the rite may be done even in malamāsa at its stated time. Source-scoped EXEMPTION; CONFLICT with Nārada above for a missed time. — quote: “आवत्सरं नैव दोषो मूढयोर्गुरुशुक्रयोः । मलमासेऽपि तत्कुर्यादुक्तकाले न दोषकृत्”
- **ANNAPRASHANA-P8-036** (annaprashana, Samskara Ganapati (Ramakrishna) Annaprāśana (1.19), image n659, p.582): SG p.582 (Vīramitrodaya): first feeding on the five parvans, riktā or nandā tithis destroys strength, life and fame; some add the 7th. CONFLICT with Laghunārada (7th good). — quote: “पञ्चपर्वसु रिक्तायां नन्दायामाद्यभोजनम् । बलमायुर्यशो हन्ति सप्तम्यां चेति के चन”
- **ANNAPRASHANA-P8-038** (annaprashana, Samskara Ganapati (Ramakrishna) Annaprāśana (1.19), image n659, p.582): SG p.582 (Nārada): the birth star is auspicious for "padabandhana" (W: meaning not settled), caula, annaprāśana and upanayana, inauspicious for other acts. CONFLICT: Nṛsiṃha (same page) and Vidhiratna (p.583: "janmabhaṃ mṛtyudaṃ") forbid it. — quote: “पदबन्धनचौलान्नप्राशने चोपनायने । शुभदं जन्मनक्षत्रमशुभं त्वन्यकर्मणि”
- **ANNAPRASHANA-P8-039** (annaprashana, Samskara Ganapati (Ramakrishna) Annaprāśana (1.19), image n660, p.583): SG p.583 (Vidhiratna): for annaprāśana the birth star brings death. CONFLICT with Nārada p.582. — quote: “अन्नप्राशनकार्ये तु जन्मभं मृत्युदं भवेत्”
- **MUNDAN_CHUDAKARANA-P8-072** (mundan_chudakarana, Samskara Ganapati (Ramakrishna) Cūḍākaraṇa-kāla (2.1), image n686, p.609): SG p.609 (Sārasaṃgraha): for the first-born in Jyeṣṭha only when the Sun is not in Kṛttikā; tonsure in an adhika month, the birth month or the birth star is not auspicious. CONFLICT with Nārada p.582 (birth star good for caula). — quote: “कृत्तिकास्थं रविं त्यक्त्वा ज्येष्ठे ज्येष्ठस्य कारयेत् । अधिमासेऽथ यत्क्षौरं जन्ममासेऽथ जन्मभे ॥ न भवेत्तत्र कल्याणमिति शंसन्ति सूरयः”
- **MUNDAN_CHUDAKARANA-P8-076** (mundan_chudakarana, Samskara Ganapati (Ramakrishna) Cūḍākaraṇa-kāla (2.1), image n688, p.611): SG p.611 (Bṛhaspati): best nine: Hasta, Aśvinī, Śravaṇa, Revatī, Dhaniṣṭhā, Punarvasu, Puṣya, Mṛgaśiras and Citrā; middling six: the three Uttarās, Svāti, Rohiṇī and Śatabhiṣaj; the other twelve are censured. CONFLICT: Śrīpati (same page) forbids the Uttarās and Rohiṇī (OCR context, W). — quote: “हस्ताश्विविष्णुपौष्णाश्च श्रविष्ठादित्यपुष्यभम् । सौम्यचित्रे नवक्षौरे उत्तमा नवतारकाः ॥ त्रीण्युत्तराणि वायव्यं रोहिणी वारुणं तथा । क्षौरे षण्मध्यमाः प्रोक्ताः शेषा द्वादश गर्हिताः”
- **UPANAYANA-P8-133** (upanayana, Samskara Ganapati (Ramakrishna) Upanayana-kāla (2.2), image n728, p.651): SG p.651 (Bṛhaspati in Pārijāta): Ṛgvedins on Thursday, Yajurvedins on Wednesday, Sāmavedins on Tuesday, Atharvavedins on Sunday. Śākhā input needed. CONFLICT with Nārada and Varāha on the same page, who give other Veda-lord lists (read in OCR only, W). — quote: “बह्वृचानां गुरोर्वारे यजुर्वेदजुषां बुधे । सामगानां धरासूनोरथर्ववेदुषां रवेः”
- **VIVAH-P8-114** (vivah, Samskara Ganapati (Ramakrishna) Janmacandra-vicāra (1.4), image n277, p.210): SG p.210: janma-candra in marriage widows the bride. CONFLICT with Varāha (same page) who commends janma-candra for marriage. — quote: “प्रयाणे प्राणसन्देहो भैषज्ये मरणं ध्रुवम् । विवाहे विधवा नारी जन्मेन्दुफलमीदृशम्”

Register `conflicts_pass8.json` (1, all as stated):

- **P8-C01** [UNRESOLVED] Bath after illness: Agni Purana 121.14-15 prescribes stars and weekdays that the Narada texts and MC 2.40 exclude. Records: BATH_AFTER_ILLNESS-P8-011, BATH_AFTER_ILLNESS-P8-012, BATH_AFTER_ILLNESS-P8-009, BATH_AFTER_ILLNESS-P8-010, BATH_AFTER_ILLNESS-P8-007, BATH_AFTER_ILLNESS-P8-008, BATH_AFTER_ILLNESS-P8-001, BATH_AFTER_ILLNESS-P8-004. AP 121.14cd-15ab prescribes the bath after recovery (snātavyaṃ rogamuktitaḥ) in the three Pūrvas, Maghā, Bharaṇī (yāmya), pāvana (Svātī? W) and the Śravaṇa triad, on Tuesday, Sunday or Saturday. NS 6.45 and NP 1.56.189 forbid it in the sthira stars, Punarvasu, Āśleṣā, Revatī, Maghā and Svātī and on Monday/Friday; MC 2.40 excludes the same nine stars and the Venus/Moon days (with the Pīyūṣadhārā). Overlap: Maghā (and Svātī if pāvana = Svātī) is prescribed by AP and forbidden by NS/NP/MC; the AP weekdays do not clash with the NS/NP forbidden days. Unresolved; no ranking imposed.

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
- VIVAH-P8-099 (Samskara Ganapati (Ramakrishna) Vivāha-kāla (1.4), image n278): SG n278 (Śaunaka): marriage is to be avoided in guru-āditya, vyatīpāta, Jupiter retrograde/aticāra, Moon or Venus "lost" (combust), Venus or Jupiter infant/old, Pauṣa, Caitra, the rains, śarad(?), an adhika month, a comet, the Sun without aṃśa (W) and Jupiter in Leo.
- UPANAYANA-P8-119 (Samskara Ganapati (Ramakrishna) Vivāha-kāla (1.4), image n278): SG n278 (Śaunaka): vrata (upanayana) is to be avoided in guru-āditya, vyatīpāta, Jupiter retrograde/aticāra, Moon or Venus "lost" (combust), Venus or Jupiter infant/old, Pauṣa, Caitra, the rains, śarad(?), an adhika month, a comet, the Sun without aṃśa (W) and Jupiter in Leo.
- TRAVEL-P8-045 (Samskara Ganapati (Ramakrishna) Vivāha-kāla (1.4), image n278): SG n278 (Śaunaka): travel is to be avoided in guru-āditya, vyatīpāta, Jupiter retrograde/aticāra, Moon or Venus "lost" (combust), Venus or Jupiter infant/old, Pauṣa, Caitra, the rains, śarad(?), an adhika month, a comet, the Sun without aṃśa (W) and Jupiter in Leo.
- GRIHA_PRAVESH_NEW-P8-021 (Samskara Ganapati (Ramakrishna) Vivāha-kāla (1.4), image n278): SG n278 (Śaunaka): "punar harmyagṛhādikam" (house matters; entry type not stated) is to be avoided in guru-āditya, vyatīpāta, Jupiter retrograde/aticāra, Moon or Venus "lost" (combust), Venus or Jupiter infant/old, Pauṣa, Caitra, the rains, śarad(?), an adhika month, a comet, the Sun without aṃśa (W) and Jupiter in Leo.
- MUNDAN_CHUDAKARANA-P8-064 (Samskara Ganapati (Ramakrishna) Vivāha-kāla (1.4), image n278): SG n278 (Śaunaka): kṣaura is to be avoided in guru-āditya, vyatīpāta, Jupiter retrograde/aticāra, Moon or Venus "lost" (combust), Venus or Jupiter infant/old, Pauṣa, Caitra, the rains, śarad(?), an adhika month, a comet, the Sun without aṃśa (W) and Jupiter in Leo.
- VIDYARAMBHA-P8-021 (Samskara Ganapati (Ramakrishna) Vivāha-kāla (1.4), image n278): SG n278 (Śaunaka): vidyā/upavidyā (learning) is to be avoided in guru-āditya, vyatīpāta, Jupiter retrograde/aticāra, Moon or Venus "lost" (combust), Venus or Jupiter infant/old, Pauṣa, Caitra, the rains, śarad(?), an adhika month, a comet, the Sun without aṃśa (W) and Jupiter in Leo.
- SAGAI_VAGDANA-P8-005 (Samskara Ganapati (Ramakrishna) Vāgdāna, image n284): SG n284 (Cūḍāratna): betrothal and phaladāna in a marriage month, and in Caitra, Pauṣa and Kārttika in the dark fortnight. W: "bahule dale" read as the dark half.
- UPANAYANA-P8-123 (Samskara Ganapati (Ramakrishna) Vivāha-kāla (1.4), image n298, p.229): SG p.229: no upanayana (vrata) of the first-born in Mārgaśīrṣa or Jyeṣṭha. W: "vrata" read as upanayana.
- NAMKARANA-P8-061 (Samskara Ganapati (Ramakrishna) Nāmakaraṇa-kāla (1.17), image n633, p.556): SG p.556–557 (Bṛhaspati): forenoon best, midday middling; afternoon and night to be avoided (next page, read in OCR only, W).
- KARNAVEDHA-P8-027 (Samskara Ganapati (Ramakrishna) Karṇavedha (1.17 end), image n651, p.574): SG p.574 (Garga): in the 6th, 7th or 8th month, or on the 12th day. Bṛhaspati (same page): 10th, 12th or 16th day, or 7th or 10th month. Pariśiṣṭa: 3rd or 5th year in Puṣya, Mṛgaśiras, Citrā, Śravaṇa or Revatī(?), forenoon (OCR only, W).
- ANNAPRASHANA-P8-038 (Samskara Ganapati (Ramakrishna) Annaprāśana (1.19), image n659, p.582): SG p.582 (Nārada): the birth star is auspicious for "padabandhana" (W: meaning not settled), caula, annaprāśana and upanayana, inauspicious for other acts. CONFLICT: Nṛsiṃha (same page) and Vidhiratna (p.583: "janmabhaṃ mṛtyudaṃ") forbid it.
- ANNAPRASHANA-P8-040 (Samskara Ganapati (Ramakrishna) Annaprāśana (1.19), image n660, p.583): SG p.583 (Bṛhaspati): not in vaidhṛti, vyatīpāta, viṣṭi, gaṇḍa, atigaṇḍa, "mūla" (printed; śūla? W), vajra or parigha.
- ANNAPRASHANA-P8-041 (Samskara Ganapati (Ramakrishna) Annaprāśana (1.19), image n660, p.583): SG p.583 (Kaśyapa): Taurus, Sagittarius(?), Aquarius, Libra, Virgo, Leo, Cancer and Gemini are good; not Aries, Pisces or Scorpio. W: "aśvi" read as Sagittarius.
- MUNDAN_CHUDAKARANA-P8-076 (Samskara Ganapati (Ramakrishna) Cūḍākaraṇa-kāla (2.1), image n688, p.611): SG p.611 (Bṛhaspati): best nine: Hasta, Aśvinī, Śravaṇa, Revatī, Dhaniṣṭhā, Punarvasu, Puṣya, Mṛgaśiras and Citrā; middling six: the three Uttarās, Svāti, Rohiṇī and Śatabhiṣaj; the other twelve are censured. CONFLICT: Śrīpati (same page) forbids the Uttarās and Rohiṇī (OCR context, W).
- UPANAYANA-P8-133 (Samskara Ganapati (Ramakrishna) Upanayana-kāla (2.2), image n728, p.651): SG p.651 (Bṛhaspati in Pārijāta): Ṛgvedins on Thursday, Yajurvedins on Wednesday, Sāmavedins on Tuesday, Atharvavedins on Sunday. Śākhā input needed. CONFLICT with Nārada and Varāha on the same page, who give other Veda-lord lists (read in OCR only, W).
- GRIHA_PRAVESH_NEW-P8-025 (Samskara Ganapati (Ramakrishna) Vadhūpraveśa / pratiśukra (1.8), image n399, p.326): SG p.326 (Jyotirnibandha): a house (W: building/entry) and a marriage are never to be done in the same year; do not bring a newly married bride into a new house.
- SAGAI_VAGDANA-P8-008 (Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vivāha: Vāgdānavidhi, printed p.529): SRM p.529 (Kaśyapasaṃhitā): choosing the bride (kanyāvaraṇa) on a day of pañcāṅga purity, with Moon and tārā strength, in the marriage nakṣatras, not on Tuesday, avoiding the first day of the month(?), riktā, 8th and 9th tithis. W: "māsādyadivasam" read as pratipad.
- TRAVEL-P8-052 (Taittirīya Brāhmaṇa 1.5.2.4): TB 1.5.2.4: whom one wishes to win unconquerably, one should send out (to fight) under Abhijit (between the Aṣāḍhās and Śroṇā). W: "yātayet" read as "cause to march/fight"; this is a conquest expedition, not travel in general.
- GRIHA_PRAVESH_NEW-P8-027 (Taittirīya Brāhmaṇa 1.5.2.6): TB 1.5.2.6: since the bright things (citrāṇi) of the earth are the nakṣatras, one should not settle (āvasyet) nor sacrifice at an ill-named "citra" — it is like acting on an unlucky day (pāpāhe). W: "āvasyet" read as settling/taking up residence; the rule concerns the place (its name), not the time. New vs old house not stated.
- DEBT_REPAYMENT-P8-002 (Piyushadhara on MC 2.27 quoting Jyotihprakasha): Jyotiḥprakāśa (quoted): a debt taken on Hasta with Sunday, at a saṅkrānti or in vṛddhi yoga stays in the family; "ṛṇacchedaṃ tu kārayet" — so clear it (Interp.: whether this means "repay on those days" or "repay such a debt promptly" is not settled, W).
- GARBHADHANA-P8-050 (Narada Purana 1.56.319): NP 1.56.319: on an even ("yugma") tithi (Interp.: may mean even night; W).
- PUMSAVANA-P8-044 (Narada Purana 1.56.322): NP 1.56.322: on a day that is not riktā or parvan. Scope: 320 says sīmanta is done "in the same way" ("yathā tathā"); whether 321-325 also bind puṃsavana is Interp. (W).
- PUMSAVANA-P8-045 (Narada Purana 1.56.322): NP 1.56.322: on Tuesday, Thursday or Sunday (as for sīmanta; scope W).
- PUMSAVANA-P8-046 (Narada Purana 1.56.322): NP 1.56.322: avoid the tīkṣṇa and miśra stars and "ārka" (Interp.: Hasta, W); with the Moon in a male star/aṃśa (scope W).
- UPANAYANA-P8-143 (Narada Purana 1.56.355): NP 1.56.355-356: bright 2, 3, 5, 13, 10, 7 for vratabandha; 356 "śreṣṭhā tv ekādaśī ṣaṣṭhī dvādaśy anyās tu madhyamāḥ" (whether śreṣṭhā refers back to the 355 list or to 11, 6, 12 is unclear, W); in the dark fortnight 2, 3, 5 (Interp. of dvi-tri-iṣu); other tithis very censured.
- UPANAYANA-P8-144 (Narada Purana 1.56.357): NP 1.56.357: Hasta and the next two (arka-traya), Revatī, Puṣya, Ārdrā, Punarvasu, the three Uttaras, Śravaṇa and the next two, Aśvinī (e-text "aṃśvi"), Anurādhā and "abjayoni" (Brahmā's star, Interp. Rohiṇī, W).
- KARNAVEDHA-P8-038 (Narada Purana 1.56.179): NP 1.56.179-180: karṇavedha in Citrā, Punarvasu, Śravaṇa, Revatī, Anurādhā, Dhaniṣṭhā, Mṛgaśirā and Puṣya, and "ambu" (Interp.: Pūrvāṣāḍhā or Śatabhiṣā, W); the e-text is corrupt here ("ṃbu…ṃbāntyādhi").
- SAMAVARTANA-P8-023 (Narada Purana 1.56.393): NP 1.56.393-394: avoid pratipad, parvan, riktā and aṣṭamī, and "dinatrayam" (three days; referent unclear, W).
- KARNAVEDHA-P8-039 (Narada Samhita 6.35 (Hindi gloss) (Khemraj 1906, PDF p.85)): NS 6.35: children's ears are pierced in Citrā, Punarvasu, Aśvinī, Śravaṇa, Revatī, Hasta, Anurādhā, Dhaniṣṭhā and Mṛgaśiras. The quote is the Bhāṣāṭīkā gloss; the root verse (PDF 84) is hidden in the scan (OCR only; W for the root wording).
- BRIDE_ENTRY-P8-025 (Narada Samhita 29.162 (Khemraj 1906, PDF p.195)): NS 29.162: the wedding journey (bringing the bride home, per gloss) is good even with Venus in front (pratiśukra), after leaving the two ayanas(?) and the couple's birth month and day (W: "dvyayanaṃ dvitayam" unclear).
- GRIHA_PRAVESH_AFTER_TRAVEL-P8-005 (Narada Samhita navavāstupraveśa v.1 (Hindi gloss) (Khemraj 1906, PDF p.241)): NS navavāstupraveśa v.1 (gloss): a king's entry on returning from a journey, and the couple's entry, follow the same muhūrta as new-house entry (uttarāyaṇa; vv.2-4). Root verse is on PDF 240 (not read). Chapter number not legible (W).
- JEWELLERY_MANUFACTURE-P8-001 (Narada Samhita 4.12 (Khemraj 1906, PDF p.67)): NS 4.12: ornaments (bhūṣaṇa) among the acts for the 8th tithi. Bhūṣaṇa is also listed for the 2nd (4.6), 6th (4.10), 7th (4.11) and 11th (4.14). Whether this means making or wearing is not stated (Interp., W).
- PROPERTY_PURCHASE-P8-002 (Narada Samhita 4.10 (Khemraj 1906, PDF p.66)): NS 4.10: land (mahī, gloss "पृथ्वीके काम") and buying and selling on the 6th tithi. It is not clear that kraya-vikraya governs mahī (Interp., W).
- ANNAPRASHANA-P8-050 (Agni Purana 121.12ab): AP 121.12ab: annaprāśana on Friday or Thursday; the rest of the line ("mṛge ca maunake", variant "jīve makaramīnake") is unclear (W).
- MUNDAN_CHUDAKARANA-P8-087 (Agni Purana 121.27ab): AP 121.27ab: cūḍākaraṇa and the like are not praised from Śravaṇa on (W: star group or the month Śrāvaṇa onward).
- UPANAYANA-P8-150 (Agni Purana 121.9): AP 121.9: avoid a viddha nakṣatra for "vrata" (Interp.: vrata = vratabandha / upanayana, W).
- BUSINESS_SHOP_OPENING-P8-003 (Agni Purana 121.33): AP 121.33-34: goods bought in Bharaṇī, Āśleṣā, Dhaniṣṭhā, the three Pūrvas and Śatabhiṣā bring loss, sold there bring gain; the reverse in Aśvinī, Svātī, Citrā, Revatī, Śatabhiṣā(?) and Śravaṇa. Trade, not shop opening (W).
- SOWING-P8-004 (Agni Purana 121.49ab): AP 121.48cd-49ab: sow seeds in Revatī, Rohiṇī, Viśākhā, Hasta, Anurādhā and the Uttaras, avoiding Saturday and Tuesday. 121.46cd-48ab (stars, Thu/Fri/Mon/Sun, Taurus/Virgo/Gemini, tithis 2,5,10,7,3,13) may belong to sowing or to farm work (W).
- HARVEST-P8-001 (Agni Purana 121.50ab): AP 121.49cd-50ab: cutting grain in Revatī, Hasta, Mūla, Śravaṇa, Pūrvaphalgunī, Anurādhā, Maghā and Mṛgaśiras; "mṛgodaye" unclear (W).
- GRAIN_STORAGE-P8-002 (Agni Purana 121.51cd): AP 121.50cd-51: bringing (grain) in, after the cutting in 121.50ab: Hasta, Citrā, Punarvasu, Svātī, Revatī, the Śravaṇa triad, in a fixed lagna, on Thu/Fri/Wed; 51cd adds Bharaṇī, Punarvasu, Maghā, Jyeṣṭhā and the Uttaras (Interp., W: object of "praveśayet" not stated).
- TREE_PLANTING-P8-003 (Agni Purana 121.53cd): AP 121.53cd: dedication of gardens (ārāma) in uttarāyaṇa (Interp.: dedication, not planting; W).
- BATH_AFTER_ILLNESS-P8-011 (Agni Purana 121.14cd): AP 121.14cd-15ab: bathing after recovery in the three Pūrvas, Maghā, Bharaṇī, Svātī(?) ("pāvana", W) and the Śravaṇa triad. This differs from NS 6.45 and NP 1.56.189 (avoid lists).
- NEW_GRAIN_EATING-P8-003 (Agni Purana 121.13ab): AP 121.12cd-13ab: eating new grain and fruit in the five from Hasta, Puṣya, the three from Kṛttikā, Aśvinī and Revatī (Interp.: 12cd goes with 13ab, W).
- NISHKRAMANA-P8-018 (Agni Purana 121.11ab): AP 121.11ab: "niṣkṛti" in Hasta, Mūla, Mṛgaśiras and Revatī, on Wednesday or Friday. Its place between puṃsavana and annaprāśana suggests the child's going out (niṣkramaṇa); Interp., W.
- SIMANTONNAYANA-P8-043 (Agni Purana 153.3ab): AP 153.3ab: sīmanta in the 6th or 8th month (of pregnancy, Interp.); "putrīyaṃ nāmabhaṃ śubham" is unclear (W).
- UPAKARMA-P8-060 (Agni Purana 162.9cd): AP 162.9cd: upākarma of Vedic study on the Śrāvaṇa full moon (śrāvaṇī) with the Śravaṇa star; or (162.10ab) in Hasta, on the "auṣadhi" day (Interp.: Monday, W), or on the 5th of Śrāvaṇa.
- UPAKARMA-P8-062 (Agni Purana 162.10ab): AP 162.10ab: on the day of the lord of plants (Interp.: Monday; W).
- TREE_PLANTING-P8-004 (Agni Purana 281.4ab): AP 281.3cd-4ab (vṛkṣāyurveda): for planting trees the dhruva stars, Svātī, Hasta, Rohiṇī, Śravaṇa and Mūla are praised ("pañca" unclear, W); worship brahmins and the Moon first.
- TRAVEL-P8-055 (Yogayatra 5.3): YY 5.3: one seeking victory avoids, for the march, the second half of Citrā, Bharaṇī and Āśleṣā, the first half of Kṛttikā, Maghā and Svātī (as printed), and Svātī and Maghā entirely for Venus(?) ("co 'śanasaḥ", W).
- YAJNA_HAVAN-P8-004 (Brhadyatra 15.1): BY 15.1: in the seven days before the march: guhyaka worship for three days, then the victory bath for three days, and the "gṛhayajña" on the seventh day (W: gṛha- or graha-yajña; tied to the march only).
- GARBHADHANA-P8-054 (Kauthuma Grhyasutra kauthgs_8): KauthGS 8: from the sixth (day) of union on, on even days/nights sons are born, on odd nights daughters (Interp.: "maithunaṣaṣṭhe" unclear, W).
- NAMKARANA-P8-078 (Kauthuma Grhyasutra kauthgs_11): KauthGS 11: after ten nights from birth, or two (nights) later, in that (birth) star; "cāma kuryāt" read as "nāma kuryāt" (Interp., W: e-text corrupt).
- NAMKARANA-P8-079 (Kauthuma Grhyasutra kauthgs_11): KauthGS 11: in "that star" (Interp.: the birth star; W).
- NISHKRAMANA-P8-019 (Kauthuma Grhyasutra kauthgs_12): KauthGS 12 candropasthāna (worship of the Moon), placed between naming and annaprāśana: bright-fortnight 3rd, 5th or 7th, (or) 6th or 8th, in the 3rd or 6th month, on a day of pañcāṅga purity. Link to the child's first going out is Interp. (W).
- KESHANTA-P8-016 (Kausika-paddhati on KauśS 53.1): Kesava on KauśS 53.1: the godāna "in the year" (saṃvatsare) or by family custom. Which year is not stated, and in the Kauśika tradition godāna is a shaving rite that models cūḍākaraṇa; identity with keśānta is Interp. (W).
- DIKSHA-P8-004 (Kausika-paddhati on KauśS 47.12): Kesava on KauśS 47.12: the "dīkṣā" of the Āṅgirasa (abhicāra) rite, cutting the staff, on the bright 13th in the forenoon. This is the consecration for a sorcery rite, not guru-initiation (Interp., W).
- VEHICLE_PURCHASE-P8-007 (Brhat Samhita 97.9): BS 97.9cd: light stars for yāna (vehicles, conveyance). Whether this means buying, making or setting out is not said (Interp., W).
- TRAVEL-P8-061 (Brhat Samhita 97.11): BS 97.11: Śravaṇa, Dhaniṣṭhā, Śatabhiṣaj, Punarvasu and Svāti are good for "movable work" (carakarman); taking this as including journeys is Interp. (W).
- CATTLE_TRADE-P8-003 (Brhat Samhita 99.5): BS 99.5b: in Catuṣpada karaṇa, matters of cattle (gokārya); buying or selling is not specified (Interp., W).
- VIVAH-P8-128 (Brhat Samhita 99.8): BS 99.8d: not in the cruel (southern?) ayana, Pauṣa or Caitra; the navāṃśa of a human sign. The reading of "krūrāhāyana" is Interp. (W).
- NEW_JOB-P8-003 (Kalaprakasika ch. XXI, printed p110 / PDF p140 (text line 5341)): KP XXI: hire servants on a Thursday with Jupiter in the lagna. This is from the employer's side, so it fits new_job only by Interp. (W).
- LEGAL_MATTERS-P8-001 (Kalaprakasika ch. XXI, printed p111 / PDF p141 (text line 5375)): KP XXI: to win contested land, take a handful of its earth when Cancer rises in the 4th quarter of Bharaṇī, Ārdrā, Viśākhā or Hasta. A disputed claim, not a lawsuit as such (Interp., W).
- VEHICLE_PURCHASE-P8-008 (Kalaprakasika ch. XXIV, printed p117 / PDF p147 (text line 5632)): KP XXIV: to use a new vehicle (like a new cloth or jewel), Venus should be in a kendra or trine in her own, exaltation or friendly sign; 119 also sends a car (and umbrella, throne, etc.) to the new-clothes rules. "Using", not buying (Interp., W).
- VEHICLE_PURCHASE-P8-009 (Kalaprakasika ch. XXVII, printed p134 / PDF p164 (text line 6234)): KP XXVII: first riding of a horse or other conveyance in Aśvinī, Rohiṇī, Mṛgaśiras, Punarvasu, Maghā, Uttaraphalgunī, Hasta, Citrā, Svāti, Anurādhā, Uttarāṣāḍhā, Śravaṇa, Uttarabhādrapadā and Revatī; tithis except 1, 6, 11 and the full moon; not Sunday or Tuesday. Riding, not buying (Interp., W).
- WELL_DIGGING-P8-008 (Kalaprakasika ch. XXV, printed p122 / PDF p152 (text line 5784)): KP XXV: Anurādhā, Mūla and Revatī to build a water trough or any water receptacle; a well is not named (Interp., W).
- BATH_AFTER_ILLNESS-P8-014 (Kalaprakasika ch. XXXI, printed p163 / PDF p193 (text line 7381)): KP XXXI: avoid Chandrāṣṭama, the birth star and the 3rd, 5th, 7th, 10th, 11th(?), 14th, 16th and 22nd from it (OCR unclear, W).
- GARBHADHANA-P8-063 (Muhurta Martanda saṃskāra-prakaraṇa v.1 comm. (djvu OCR line 953)): MM saṃskāra v.1 (garbhādhāna) with comm.: within the ṛtu (from the first sight of menses; Manu: 16 nights) the first four nights are left out. OCR-level reading, not checked against the page image (W).
- GARBHADHANA-P8-064 (Muhurta Martanda saṃskāra-prakaraṇa v.1 comm. (djvu OCR line 956)): MM v.1 comm.: Mūla, Maghā and Revatī (antya) are to be avoided for garbhādhāna. OCR-level reading, not checked against the page image (W).
- JATAKARMA-P8-028 (Muhurta Martanda saṃskāra-prakaraṇa v.3 comm. (djvu OCR line 1038)): MM v.3 comm.: jātakarma at birth (when the child is born). OCR-level reading, not checked against the page image (W).
- JATAKARMA-P8-029 (Muhurta Martanda saṃskāra-prakaraṇa v.3 comm. (djvu OCR line 1044)): MM v.3 comm.: if another impurity (sūtaka) overlaps, it does not block jātakarma. OCR-level reading, not checked against the page image (W).
- NAMKARANA-P8-088 (Muhurta Martanda saṃskāra-prakaraṇa v.3 comm. (djvu OCR line 1076)): MM v.3 comm.: naming on the 12th day for a brāhmaṇa, the 16th for a kṣatriya, the 20th for a vaiśya and the 22nd for a śūdra (Bṛhaspati quoted). OCR-level reading, not checked against the page image (W).
- CRADLING-P8-004 (Muhurta Martanda saṃskāra-prakaraṇa v.4 comm. (djvu OCR line 1128)): MM v.4 comm. (pālakārohaṇa): the child is put in the cradle on the 12th day from birth; if that is missed, in fixed or other stars; Bṛhaspati gives the 10th, 12th or 22nd day. OCR-level reading, not checked against the page image (W).
- UPAVESHANA-P8-004 (Muhurta Martanda saṃskāra-prakaraṇa v.4 comm. (djvu OCR line 1143)): MM v.4 comm. (bhūmy-upaveśana): seat the child on the ground in the 5th month from birth, on a day that is not riktā. OCR-level reading, not checked against the page image (W).
- UPAVESHANA-P8-005 (Muhurta Martanda saṃskāra-prakaraṇa v.4 comm. (djvu OCR line 1142)): MM v.4 comm.: in Mṛgaśiras, Aśvinī, Puṣya, the fixed stars and Jyeṣṭhā (OCR list, W). OCR-level reading, not checked against the page image (W).
- NISHKRAMANA-P8-022 (Muhurta Martanda saṃskāra-prakaraṇa v.4 comm. (djvu OCR line 1176)): MM v.4: niṣkramaṇa in the 4th month. OCR-level reading, not checked against the page image (W).
- KARNAVEDHA-P8-047 (Muhurta Martanda saṃskāra-prakaraṇa v.5 comm. (djvu OCR line 1233)): MM v.5 comm. (gṛhya-pariśiṣṭa quoted): ear-boring in the 3rd or 5th year, in Puṣya, Mṛgaśiras (indu) or Śravaṇa (hari). OCR-level reading, not checked against the page image (W).
- ANNAPRASHANA-P8-058 (Muhurta Martanda saṃskāra-prakaraṇa v.6 comm. (djvu OCR line 1279)): MM v.6: annaprāśana in the 6th or 8th month for a boy; the 5th or 7th for a girl. OCR-level reading, not checked against the page image (W).
- ANNAPRASHANA-P8-059 (Muhurta Martanda saṃskāra-prakaraṇa v.6 comm. (djvu OCR line 1285)): MM v.6 comm.: the sages leave out the nandā tithis (1, 6, 11), the 12th (hari), the 8th (vasu), the new moon and the riktā tithis; some also the birth star. OCR-level reading, not checked against the page image (W).
- MUNDAN_CHUDAKARANA-P8-098 (Muhurta Martanda caula section comm. (verse no. not read) (djvu OCR line 1386)): MM (caula) (caula): cūḍā in the five months from Māgha (Nārada quoted). OCR-level reading, not checked against the page image (W).
- MUNDAN_CHUDAKARANA-P8-099 (Muhurta Martanda caula section comm. (verse no. not read) (djvu OCR line 1390)): MM (caula) comm. (Kātyāyana quoted): cūḍākaraṇa in the 3rd year, or by family custom; keśānta in the 16th. OCR-level reading, not checked against the page image (W).
- MUNDAN_CHUDAKARANA-P8-100 (Muhurta Martanda saṃskāra-prakaraṇa v.7 comm. (djvu OCR line 1358)): MM v.7 comm.: the combustion (asta) of Jupiter or Venus is to be avoided for cūḍā and the rites after it (not for those before annaprāśana). OCR-level reading, not checked against the page image (W).
- SHAVING-P8-011 (Muhurta Martanda kṣaura section root (verse no. not read) (djvu OCR line 1501)): MM: ordinary shaving under the stars etc. stated for caula. OCR-level reading, not checked against the page image (W).
- SHAVING-P8-012 (Muhurta Martanda kṣaura section root (verse no. not read) (djvu OCR line 1503)): MM: for agnyādhāna, a parent's death, or at the word of brāhmaṇas or the king, shaving is always allowed (cf. BS 97.14). OCR-level reading, not checked against the page image (W).
- VIDYARAMBHA-P8-038 (Muhurta Martanda akṣarārambha section comm. (verse no. not read) (djvu OCR line 1558)): MM (akṣarārambha): begin letters in the 5th year from birth, in Anurādhā and the other listed stars. OCR-level reading, not checked against the page image (W).
- VIDYARAMBHA-P8-039 (Muhurta Martanda akṣarārambha section comm. (verse no. not read) (djvu OCR line 1561)): MM comm.: in the northern course (saumya ayana), with the Sun not in Aquarius (aghaṭa). OCR-level reading, not checked against the page image (W).
- UPANAYANA-P8-161 (Muhurta Martanda upanayana-prakaraṇa, vratabandha comm. (verse no. not read) (djvu OCR line 1712)): MM comm. (quoted): Maghā, Bharaṇī, Jyeṣṭhā(?), Citrā and Kṛttikā (OCR "स्ठाचिञासाचैवक्का्तिका"), five stars the wise do not use for vratabandha. OCR-level reading, not checked against the page image (W).
- UPANAYANA-P8-162 (Muhurta Martanda upanayana-prakaraṇa, vratabandha comm. (verse no. not read) (djvu OCR line 1714)): MM: the Veda lord (Jupiter for Ṛg, Venus for Yajus, Mars for Sāma, Mercury for Atharva) must be strong at upanayana. OCR-level reading, not checked against the page image (W).
- VEDARAMBHA-P8-033 (Muhurta Martanda saṃskāra-prakaraṇa v.7 (djvu OCR line 1326)): MM v.7: when the lord of one's śākhā (the Veda lord) is set (asta), do not do vrata or the start of Veda study (nigamārambha). OCR-level reading, not checked against the page image (W).
- VEDARAMBHA-P8-034 (Muhurta Martanda upanayana-prakaraṇa, vidyārambha comm. (verse no. not read) (djvu OCR line 1764)): MM comm.: after the mauñjī (upanayana), at the time stated for it, Veda study (vidyā = veda-sāra per comm.) is begun after worshipping Gaṇeśa, Gir and Sarasvatī. OCR-level reading, not checked against the page image (W).
- KESHANTA-P8-017 (Muhurta Martanda keśānta section after upanayana-prakaraṇa v.17, comm. (djvu OCR line 1789)): MM (after the upanayana-prakaraṇa) comm. (quoted): keśānta in the 16th year for a brāhmaṇa, later (+2 years each) for kṣatriya and vaiśya; done like caula. OCR-level reading, not checked against the page image (W).
- SAMAVARTANA-P8-029 (Muhurta Martanda keśānta section after upanayana-prakaraṇa v.17 (djvu OCR line 1782)): MM (after the upanayana-prakaraṇa): mauñjī-vimokṣa (release from the girdle, i.e. samāvartana, Interp.) at the time stated for the vrata (upanayana); Jupiter strength to be checked. OCR-level reading, not checked against the page image (W).
- PUMSAVANA-P8-057 (Muhurta Martanda saṃskāra-prakaraṇa v.2 (djvu OCR line 986)): MM v.2 (puṃsavana and sīmanta): in a male star, on a Sunday, Thursday or Tuesday, with an odd (non-Gemini) navāṃśa and a male lagna. OCR-level reading, not checked against the page image (W).
- PUMSAVANA-P8-058 (Muhurta Martanda saṃskāra-prakaraṇa v.2 (djvu OCR line 988)): MM v.2: the first (puṃsavana) in the 2nd or 3rd month; the other (sīmanta) in the 4th, 6th or 8th. OCR-level reading, not checked against the page image (W).
- BRIDE_ENTRY-P8-026 (Muhurta Martanda vivāha-prakaraṇa v.40ff comm. (djvu OCR line 3120)): MM (vadhū-praveśa): the bride enters within 16 days from the wedding, on even days or the 7th, 5th or 9th; after the 16th day, in odd months or years. OCR-level reading, not checked against the page image (W).
- YAJNA_HAVAN-P8-006 (Muhurta Martanda agnyādhāna comm. (djvu OCR line 3771)): MM (agnyādhāna) comm., quoting a gṛhya text: setting up the domestic fire (āvasathya) at marriage or at the division of inheritance. OCR-level reading, not checked against the page image (W).
- VASTU_SHANTI-P8-010 (Muhurta Martanda vivāha-prakaraṇa, siṃhastha-guru comm. (djvu OCR line 3637)): MM comm., quoting Māṇḍavya: iṣṭa-pūrta works, saṃskāras such as cūḍā, vāstu-karma and other auspicious acts are not done while Jupiter is in Leo. OCR-level reading, not checked against the page image (W).
- BHOOMI_PUJAN_SHILANYAS-P8-023 (Muhurta Martanda gṛha-prakaraṇa comm. (djvu OCR line 4104)): MM gṛha comm., quoting Māṇḍavya: in the pañcaka stars (Moon in Aquarius or Pisces) do not raise pillars or begin the field-string, foundation stone (śilānyāsa), walls and the like. OCR-level reading, not checked against the page image (W).
- BHOOMI_PUJAN_SHILANYAS-P8-024 (Muhurta Martanda gṛha-prakaraṇa (djvu OCR line 4666)): MM gṛha: the house is begun in the months stated after Nārada, from Māgha (the list is OCR-damaged, W). OCR-level reading, not checked against the page image (W).
- ROYAL_CORONATION-P8-017 (Muhurta Martanda samiśra-prakaraṇa v.1 comm. (djvu OCR line 5340)): MM samiśra v.1 (rājābhiṣeka): the king's installation on a day without Tuesday and Saturday, with strong planets in the birth chart. OCR-level reading, not checked against the page image (W).
- IDOL_PRATISHTHA-P8-019 (Muhurta Martanda samiśra-prakaraṇa v.1 comm. (djvu OCR line 5344)): MM samiśra v.1 (devasthāpana): in Māgha and Phālguna, and in Vaiśākha and Jyeṣṭha. OCR-level reading, not checked against the page image (W).
- IDOL_PRATISHTHA-P8-020 (Muhurta Martanda samiśra-prakaraṇa v.1 comm. (djvu OCR line 5346)): MM comm.: in the forenoon, on a day free of Tuesday (OCR). OCR-level reading, not checked against the page image (W).
- NEW_JOB-P8-004 (Muhurta Martanda samiśra-prakaraṇa v.4 comm. (djvu OCR line 5436)): MM samiśra v.4 (sevā, entering service): in the fixed and other listed stars, with the Sun in the 10th or 11th. OCR-level reading, not checked against the page image (W).
- PLOUGHING-P8-011 (Muhurta Martanda samiśra-prakaraṇa v.5 comm. (djvu OCR line 2226)): MM samiśra v.5 (kṛṣikarma): in the marriage stars, the movable stars and others listed. OCR-level reading, not checked against the page image (W).
- PLOUGHING-P8-012 (Muhurta Martanda samiśra-prakaraṇa v.5 comm. (djvu OCR line 5458)): MM comm.: on a day other than Saturday, Wednesday or Tuesday; lagna Pisces, Taurus, Virgo or Gemini. OCR-level reading, not checked against the page image (W).
- SOWING-P8-009 (Muhurta Martanda samiśra-prakaraṇa v.6 (djvu OCR line 5529)): MM v.6: sowing is good in the agriculture stars except Śatabhiṣaj, Śravaṇa and Jyeṣṭhā. OCR-level reading, not checked against the page image (W).
- SOWING-P8-010 (Muhurta Martanda samiśra-prakaraṇa v.6 comm. (djvu OCR line 5549)): MM v.6 comm. (phaṇi-cakra): counting from the Sun's star, the 3rd and the next eight are good; others are given. OCR-level reading, not checked against the page image (W).
- HARVEST-P8-007 (Muhurta Martanda samiśra-prakaraṇa v.6 comm. (djvu OCR line 5576)): MM v.6: reap the grain in the sowing stars. OCR-level reading, not checked against the page image (W).
- NEW_GRAIN_EATING-P8-008 (Muhurta Martanda samiśra-prakaraṇa v.7 (djvu OCR line 5582)): MM v.7: the new-grain meal in spring and autumn, with the stars used for annaprāśana. OCR-level reading, not checked against the page image (W).
- CATTLE_TRADE-P8-009 (Muhurta Martanda samiśra-prakaraṇa v.8 comm. (djvu OCR line 5632)): MM comm. (nānā-paśu-karma): buying and selling of animals on Sunday, Monday, Tuesday or Wednesday in Rohiṇī, the Uttarās and others; avoid the new moon, riktā and aṣṭamī (OCR, W). OCR-level reading, not checked against the page image (W).
- VEHICLE_PURCHASE-P8-010 (Muhurta Martanda samiśra-prakaraṇa v.10 comm. (djvu OCR line 5663)): MM (aśva-karma): horse business in Punarvasu, the fixed stars, Aśvinī, Svāti and Hasta (list OCR-damaged). Horse as a vehicle (Interp., as for NS 6.37). OCR-level reading, not checked against the page image (W).
- NEW_CLOTHES-P8-009 (Muhurta Martanda samiśra-prakaraṇa v.3 comm. (djvu OCR line 5368)): MM (vastra-paridhāna): new clothes in Dhaniṣṭhā, Punarvasu, the five from Hasta, Aśvinī, Revatī and the fixed stars. OCR-level reading, not checked against the page image (W).
- JEWELLERY_WEARING-P8-010 (Muhurta Martanda samiśra-prakaraṇa v.3 comm. (djvu OCR line 5410)): MM (bhūṣaṇa-dhāraṇa): new ornaments in the stars given for clothes, with a fixed lagna. OCR-level reading, not checked against the page image (W).
- JEWELLERY_WEARING-P8-011 (Muhurta Martanda samiśra-prakaraṇa v.3 comm. (djvu OCR line 5415)): MM comm.: at a brāhmaṇa's word, or at a festival or wedding, clothes and ornaments may be put on regardless of the star (Vyāsa: also when given by the king). OCR-level reading, not checked against the page image (W).
- BUSINESS_SHOP_OPENING-P8-009 (Muhurta Martanda samiśra-prakaraṇa v.3 comm. (djvu OCR line 5421)): MM comm. (paṇya-vikraya): sell goods (areca, dates, etc.) on a riktā tithi with an upacaya lagna; buy in Revatī, Aśvinī, the Uttarās and others. OCR-level reading, not checked against the page image (W).
- MEDICINE_PREPARATION-P8-002 (Muhurta Martanda samiśra-prakaraṇa v.11 comm. (djvu OCR line 5797)): MM (auṣadha-niṣpādana): prepare medicine on a day other than Saturday or Tuesday, in the bright fortnight, under a good yoga. OCR-level reading, not checked against the page image (W).
- STARTING_MEDICINE-P8-008 (Muhurta Martanda samiśra-prakaraṇa v.11 comm. (djvu OCR line 5802)): MM (auṣadha-dāna): give medicine in the stars stated just after, on a day free of Wednesday and Sunday (OCR, W). OCR-level reading, not checked against the page image (W).
- SURGERY_MEDICAL-P8-002 (Muhurta Martanda samiśra-prakaraṇa v.12 comm. (djvu OCR line 5808)): MM v.12 comm. (rakta-srāva, vraṇa): blood-letting and wound treatment on Tuesday or Sunday, with the Sun and Mars in kendras, in movable, light and fixed stars. OCR-level reading, not checked against the page image (W).
- BATH_AFTER_ILLNESS-P8-017 (Muhurta Martanda samiśra-prakaraṇa v.13 (djvu OCR line 5814)): MM v.13: the bath on recovery is not taken in Punarvasu, Āśleṣā, Svāti, the fixed stars, Revatī, Maghā or Jyeṣṭhā, nor on Friday or Monday (consistent with NS 6.45 and NP 1.56; differs from AP 121.14-15, see P8-C01). OCR-level reading, not checked against the page image (W).
- LEGAL_MATTERS-P8-002 (Muhurta Martanda samiśra-prakaraṇa divya comm. (djvu OCR line 5979)): MM (divya, the judicial ordeal): no ordeal in a fixed lagna; Jupiter and Venus must not be set. OCR-level reading, not checked against the page image (W).
- WELL_DIGGING-P8-009 (Muhurta Martanda samiśra-prakaraṇa v.16 comm. (djvu OCR line 5947)): MM v.16 (vāpī, kūpa, taḍāga): in the marriage stars, the Śravaṇa triad, Aśvinī and Puṣya, on a benefic's day. OCR-level reading, not checked against the page image (W).
- TREE_PLANTING-P8-008 (Muhurta Martanda samiśra-prakaraṇa v.15 comm. (djvu OCR line 5935)): MM v.15 (vṛkṣāropaṇa): plant trees in the fixed and soft stars, Aśvinī, Śatabhiṣaj and others, with a watery lagna and benefics in the 4th and 10th. OCR-level reading, not checked against the page image (W).
- DIKSHA-P8-006 (Muhurta Martanda samiśra-prakaraṇa, mantra-sādhana comm. (djvu OCR line 5929)): MM (Nṛsiṃha and other mantra-vidyā sādhana): on the tithi and star of one's own deity, in the stars for Veda study. Mantra-sādhana is treated as dīkṣā here (Interp., W). OCR-level reading, not checked against the page image (W).
- UPAKARMA-P8-065 (Muhurta Martanda anadhyāya-prakaraṇa comm. (djvu OCR line 6292)): MM anadhyāya comm., quoting Āpastamba: upākaraṇa of study on the Śrāvaṇa full moon. OCR-level reading, not checked against the page image (W).
- UPAKARMA-P8-066 (Muhurta Martanda anadhyāya-prakaraṇa comm. (djvu OCR line 6294)): MM comm. (quoted): upākarma on the Śrāvaṇī (full moon) or in Śravaṇa. OCR-level reading, not checked against the page image (W).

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
- Saṃskāra Gaṇapati (Rāmakṛṣṇa, Chowkhamba 1938), now WORKED in B48–B53 (page images and excerpts in `sources/pass8/sg/`, local_copy `transcriptions_pass8_sg.txt`): `kuob-samskara-ganapati-by-yagnika-sri-rama-krishna-shar`; DLI copies `in.ernet.dli.2015.485512` and `in.ernet.dli.2015.352278` not used.

**Not obtained or not swept:**
- **Śrauta Sūtras and Brāhmaṇas, now swept (B56, B58):** TITUS typed texts fetched 2026-11-20 to `sources/pass8/vedic/` (crawl.py; titus_fetch_log.json): Āpastamba, Baudhāyana, Hiraṇyakeśi, Mānava, Kātyāyana and Vaitāna ŚS; Aitareya, Śatapatha (Mādhyandina), Pañcaviṃśa, Mantra, Daivata, Vaṃśa and Gopatha Brāhmaṇas. Plus the local Taittirīya Br. (TITUS), Kauṣītaki and Gopatha Br., Āśvalāyana and Śāṅkhāyana ŚS (GRETIL). Sweep scripts: `pass8_work/titus_ref.py`, `vedic_narrow.py`, `vedic_ref_sweep.py`. Not fetched: Jaiminīya Br.; Lāṭyāyana, Drāhyāyaṇa, Jaiminīya, Vārāha, Vādhūla, Bhāradvāja and Vaikhānasa ŚS.
- **Naiṣadhīyacarita, now worked (B55):** sa.wikisource cantos 1–22 via `action=raw` (`sources/pass8/naish/naish_c01–22.txt`, `naish_cantos.json`); NSP 1933 edition with Nārāyaṇa's Prakāśa, archive.org `uvuh_naishadhiya-charita-by-shri-harsha-naishadhiya-prakasha-by-narayana-edited-by-si` (hOCR search text + images n565, n582, n592, n614, n648). Mallinātha's Jīvātu (Chowkhamba 1954 items, Jivananda 1898 cantos 1–11) located on archive.org but not used. The old `naishadha_rgfb.txt` OCR was used only to locate the 15.8 commentary.
- Yama smṛti: a GRETIL copy exists at `sources/pass5/gretil_txt/sa_yamasmRti-s.txt` (earlier "not obtained" is superseded); not swept this pass.
- Ratnamālā Part 1: vāgdāna now worked from the image (p.529, n536, B54); the sāgnika pravāsa section (pp.792–803) was read in OCR only (procedure, no timing).
- Pass-8 additions this turn (all under `sources/pass8/`): Muhūrta Mārtaṇḍa with Mārtaṇḍa-vallabha, IA djvu text `mm/mm_djvu.txt` (archive.org `crzy-muhurta-martanda-with-martanda-vallabha-commentary`, fetched 2026-11-20 17:19 IST); Muhūrta Gaṇapati 1885 IA djvu text `mg/mg_djvu.txt` (unusable OCR); Joshi-edition Pīyūṣadhārā page images PDF 149, 160, 293 transcribed into `mc/transcriptions_pass8_mc.txt`.

### B70–B72
- NS Khemraj 1906: PDF pages 87 and 241 were also range-fetched (sources/pass3/Narada_source_pdfpage{87,241}.pdf). Images read: PDF 66, 67, 81, 85, 87, 154, 195, 241.
- Agni Purāṇa: GRETIL `sources/pass5/gretil_txt/sa_agnipurANa.txt`, ch.121 (ap_121.009–053).
- Working map: `pass8_work/work_name_map.json` (worknorm.py), not part of rules.json.

### B73–B78
- Agni Purāṇa, GRETIL `sa_agnipurANa.txt`, whole text searched (B73).
- Vivāhapaṭala: `sources/pass5/sa_varAhamihira-vivAhapaTala.txt`.
- Ṭikanikayātrā: `sources/pass5/gretil_txt/sa_varAhamihira-tikanikayAtra.txt`.
- Yogayātrā (ed. Jha): `sources/pass5/gretil_txt/sa_varAhamihira-yogayAtrA-edjha.txt`.
- Bṛhadyātrā (ed. Pingree): `sources/pass5/sa_varAhamihira-yogayAtrA-edpingree.txt`.
- Kauthuma GS: `sources/pass5/gretil_txt/sa_kauthumagRhyasUtra.txt`.
- Each of these was swept over its full text with `pass8_work/kw59.py`.
- Kauśika-paddhati (Keśava): `sources/pass5/gretil_txt/sa_kezava-kauzikapaddhati.txt`.
- Bṛhatsaṃhitā (GRETIL, Tripathi ed. with Kern variants): `sources/pass5/gretil_txt/sa_varAhamihira-bRhatsaMhitA.txt`.
- Kālaprakāśikā: `sources/kalaprakashika_pdf_text.txt` (pdftotext layer of `sources/kalaprakashika.pdf`; the printed page is the bare number at the top of each page, and PDF page = printed + 30, checked against PDF p60). The `pass8_work/kpq.py` helper locates each quote, asserts that it occurs only once, and gives its page, chapter and line.


### 6.1 Texts checked with nothing found

See `nothing_found_pass8.md` for every entry (what was searched, where and how). Counts by text:

| text | nothing-found pairs |
|---|---|
| Vivahapatala (Varahamihira) | 58 |
| Tikanikayatra (Varahamihira) | 57 |
| Yogayatra (Varahamihira) | 56 |
| Brhadyatra (Varahamihira) | 54 |
| Kauthuma Grhyasutra | 50 |
| Kausika-paddhati (Kesava) on Kausika Sutra | 44 |
| Brhat Samhita (Varahamihira) | 35 |
| Narada Purana (Purvabhaga 1.56, jyotisha) | 24 |
| Agni Purana | 22 |
| Narada Samhita (Jyotisha) | 19 |
| Vaikhanasa Dharmasutra | 14 |
| Narada Smrti | 14 |
| Parasara Smrti | 14 |
| Angirasa Smrti | 14 |
| Katyayana Smrti | 14 |
| Brhaspati Smrti | 14 |
| Srauta Sutras | 14 |
| Apastamba Dharmasutra | 13 |
| Rgveda Samhita | 13 |
| Atharvaveda Samhita (Saunaka) | 13 |
| Kumarasambhava (Kalidasa) | 13 |
| Naishadhiyacharita (Sriharsa) with Naisadhiyaprakasa (Narayana) | 13 |
| Baudhayana Dharmasutra | 12 |
| Vasistha Dharmasutra | 12 |
| Mahabharata | 12 |
| Valmiki Ramayana | 12 |
| Brahma Purana | 11 |
| Atharvaveda Parisistas (Naksatrakalpa, Paris. 1) | 11 |
| Kalaprakasika | 11 |
| Gobhila Grhyasutra | 10 |
| Khadira Grhyasutra | 10 |
| Jaiminiya Grhyasutra | 9 |
| Muhurta Martanda (Narayana) | 9 |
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
| Muhurta Chintamani | 3 |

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
9. **More inputs from Saṃskāra Gaṇapati:** varṇa (season, day counts, time of day), birth order (first-born not in Jyeṣṭha/Mārgaśīrṣa), the child's sex (annaprāśana months), and śākhā/Veda (weekdays for upanayana). A brāhmaṇa's upanayana in Caitra/Pisces is exempt from asta. Re-initiation is a consequence rule (an upanayana at a barred time must be repeated), not a gate.
10. **Cross-event constraint:** Jyotirnibandha (Gaṇapati n399): house entry and a marriage should not fall in the same year. This needs a household event history input.
11. **Venus direction for travel** (pratiśukra, with Lalla's exemptions) needs the Venus position against the travel direction.
12. **Vedic general rules (TB 1.5.2.1, 1.5.2.7–9):** "whatever one is about to do" under the deva-nakṣatras (Kṛttikā–Viśākhā) and at dawn while the nakṣatra is visible. These are general-scope records (`general_scope_only=true`) for all 14 main activities; the Rule Architect should treat them as defaults below any activity-specific rule, not as gates on their own. TB 1.5.2.3 (marriage under Niṣṭyā/Svāti) carries a stated side-effect ("she does not come back"), so it is a wish-bound choice, not a plain permission.
13. **Interval after upanayana (ŚB 11.5.4.6–12):** the Sāvitrī teaching can follow the initiation after a year, 6 months, 24/12/6/3 days, or at once for a brāhmaṇa — an event-relative window anchored to the upanayana itself.
14. **Kāvya narratives (Naiṣadhīya 15.8, Kumārasambhava 7.1/7.6):** they attest practice (lagna/navāṃśa chosen by astrologers, jāmitra, guru–śukra asta) through the commentary layer. Keep them as narrative_attestation_not_rule; never let them gate.
15. **Asta orb is an astronomical input.** The bālya/vṛddha day counts are stated (Nārada via the Pīyūṣadhārā on MC 5.27), but no work gives the combustion orb; take it from the ephemeris layer.
16. **Observational inputs:** omens at entry/departure (Bṛhadyātrā), yoginī and Venus direction need the direction of travel.
17. **Regional inputs:** Prācya/Kaliṅga prefer godhūli (NS 29.145); keep as a user region flag, not a computed preset.
18. **Door-orientation, deity and direction inputs:** MC 13.5 pūrṇā tithi for an east door, MC 12 door stars, rāśi-candra and Gulika directions (VM).
19. **Viṣa-ghaṭī variants between works:** NP 1.56.464–467 differs from MC for Rohiṇī (54 vs 40) and Mṛgaśirā (13 vs 14); keep per-work tables.
20. **MC 5.57 should be re-mapped to upanayana** (the Veda lists decoded in B59 are upanayana scope).
21. **Day-span nakṣatra tests** ("a day ruled by two asterisms", KP) and the Gulika point convention (start or end of Saturn's period) need a DSL decision.
22. **PROPERTY_PURCHASE-001-P3C02** (weekday lord in the lagna) is computable; reclassify from non-resolving.


## 8. What is left (resume plan)

Resume from `pass8_work/ledger.json`. The last batch is **B85_kalaprakasika_travel_rest**, a clean boundary; the next batch is **B86_muhurtamartanda**. Done and left:

1. **Core-29, priority 1 and 2: DONE.** All 406 core-29 text × main-activity pairs have a record or a nothing-found entry (0 open).
2. **Core non-gating recheck (69 records): DONE** in B57.
3. **Priority 3, the 406 not-formalized records:** an architecture issue (section 7); no research needed.
4. **Extended sweep (source_set="extended_list"):**
   - the **140 extended priority-1 records: DONE** (B59–B65); the **189 extended non-gating records: DONE** (B66);
   - **work-name normalization: DONE (B71)** in `pass8_work/work_name_map.json` (built by `pass8_work/worknorm.py`; rules.json unchanged): 168 raw names → 29 core-29 groups, 33 extended primary works, 11 modern/secondary and 2 editorial names (not swept);
   - **new-pair sweep: PARTLY DONE.** Works at 0 open pairs: Agni Purana; Brhadyatra (Varahamihira); Brhat Samhita (Varahamihira); Kalaprakasika; Kausika-paddhati (Kesava) on Kausika Sutra; Kauthuma Grhyasutra; Muhurta Chintamani; Narada Purana (Purvabhaga 1.56, jyotisha); Narada Samhita (Jyotisha); Tikanikayatra (Varahamihira); Vivahapatala (Varahamihira); Yogayatra (Varahamihira).
   - **Exact open pairs now** (59 activities in rules.json; open = no record and no NF entry for the work): extended primary works **1094** in 21 works; core-29 texts × all 59 activities **1129**; total **2223**.
     - per extended work: Viramitrodaya, Samskara Prakasha (Mitra Mishra) 58; Matsya Purana 58; Markandeya Purana 58; Devibhagavata Purana 58; Chaturvarga Chintamani (Hemadri), Kalanirnaya portion 58; Brahmavaivarta Purana 58; Baudhayaniya Brahmakarmasamuccaya 58; Shighrabodha (with Hindi commentary) 57; Vishnu Purana 56; Kamika Agama, Purva 56; Brhadaranyaka Upanisad 56; Vishvakarma Prakasha (ch.10 Grihapravesha) 55; Vidyamadhaviya (Vidyamadhava) 54; Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 54; Jyotirnibandha (Shivaraja) 54; Dharmasindhu 54; Muhurta Martanda (Narayana) 50; Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 47; Garuda Purana 47; Nirnayasindhu (Kamalakara) 36; Muhurta Ganapati 12.
     - per core-29 group: Agnivesya Grhyasutra 36; Apastamba Grhyasutra 35; Asvalayana Grhyasutra 36; Atharvaveda Samhita 40; Baudhayana Grhyasutra + Grhyasesasutra 39; Bharadvaja Grhyasutra 38; Brahma Purana 43; Brahmanas 45; Gobhila Grhyasutra 36; Hiranyakesi Grhyasutra 37; Jaiminiya Grhyasutra 37; Kathaka 37; Kausitaki Grhyasutra 36; Khadira Grhyasutra 39; Kumarasambhava 45; Mahabharata 42; Manava Grhyasutra 36; Naishadhiyacharita with commentary 45; Paraskara Grhyasutra 35; Ramayana 44; Rgveda Samhita 45; Samskara Ganapati 43; Samskara Kaustubha 39; Samskara Ratnamala 31; Sankhayana Grhyasutra 36; Smritis / Dharmasutras 35; Srauta Sutras 45; Vaikhanasa Grhyasutra 38; Varaha Grhyasutra 36.
   - **Left, in this order:** Kauśika-paddhati (B79), the other muhūrta works (Bṛhatsaṃhitā, Kālaprakāśikā, Muhūrta Mārtaṇḍa, Muhūrta Gaṇapati, Vidyāmādhavīya, Muhūrta Prakāśa, Jyotirnibandha, Śīghrabodha, Vasiṣṭha Saṃhitā), then the Gṛhya Sūtras, Dharma Sūtras, Smṛtis (incl. GRETIL Yama smṛti `sources/pass5/gretil_txt/sa_yamasmRti-s.txt`), Nibandhas (Nirṇayasindhu, Dharmasindhu, Caturvarga-cintāmaṇi, Vīramitrodaya, Brahmakarmasamuccaya), Purāṇa sections (Garuḍa, Viṣṇu, Matsya, Mārkaṇḍeya, Brahmavaivarta, Devībhāgavata) and Vāstu works (Viśvakarma Prakāśa, Kāmika Āgama).
   - Method for whole-text sweeps (B74 on): `pass8_work/kw59.py` keyword regexes per activity, `pass8_work/xsweep.py` to list hits, `pass8_work/nfb.py` to build NF entries; for very noisy texts only the hits that also hold a time term (kw59.TIME) are read, and the NF `searched` field says so.
   - **Muhūrta Gaṇapati page images: NOT YET TRIED** (archive.org MuhurtaGanapati1885NavalKishorePress, 328 MB PDF; range-fetch like `pass8_work/ns_fetch_pages.py`; re-read the 4 MG records).
5. After each batch: `python3 pass8_work/make_reports.py`, then `python3 pass8_work/worknorm.py` and `python3 pass8_work/write_left.py`.


