# PASS 8 REPORT — FINAL

Generated 2026-11-27 13:57 IST. Final report: every batch in the ledger is done (last batch B120_ext_kamika) and no open pair is left: all core-29 text × 59-activity pairs and all extended primary work × 59-activity pairs have a pass-8 record, an earlier record, or a nothing-found entry (exact counts in section 8). Core-29 work (priorities 1 and 2 and the core non-gating recheck) is complete. Extended sweep: all 140 extended priority-1 records are dispositioned (B59–B65), all 189 extended non-gating records are rechecked (B66), and the new-pair sweep covered Muhūrta Cintāmaṇi (B67), Nārada Purāṇa 1.56 (B68–B69), Nārada Saṃhitā (B70), the Agni Purāṇa (B72–B73), Vivāhapaṭala (B74), Ṭikanikayātrā (B75), Yogayātrā (B76), Bṛhadyātrā (B77), the Kauthuma Gṛhyasūtra (B78), the Kauśika-paddhati (B79), the Bṛhatsaṃhitā (B80), the Kālaprakāśikā (B81–B85), Muhūrta Mārtaṇḍa (B86–B87), Muhūrta Gaṇapati (B88 page re-read, B94 sweep), Vidyāmādhavīya (B89–B90), Muhūrta Prakāśa (B91–B93), Vasiṣṭha Saṃhitā (B95–B96), Jyotirnibandha (B97–B99), Śīghrabodha (B100), the core-29 Smṛtis / Dharmasūtras group (B101, 13 GRETIL texts), the 16 core-29 Gṛhya Sūtras (B102_core_grhya_00–15), the remaining core-29 groups: Brāhmaṇas (B103), Ṛgveda and Atharvaveda (B104a–b), Śrauta Sūtras (B105–B105d), Kumārasambhava and Naiṣadhīya (B106a–b), Rāmāyaṇa, Mahābhārata and Brahma Purāṇa (B107a–d), Saṃskāra Gaṇapati, Kaustubha and Ratnamālā (B108a–c, OCR-level, W); then the extended Viṣṇu Purāṇa (B109a), Garuḍa Purāṇa (B109b–c), Bṛhadāraṇyaka Upaniṣad (B109d), Nirṇayasindhu (B110, full NSP 1901 OCR), Dharmasindhu (B111, DLI OCR), Viśvakarma Prakāśa ch.10 (B112, śl. 1–105), Vīramitrodaya Saṃskāra-prakāśa (B113, OCR), Caturvarga-cintāmaṇi Kālanirṇaya (B114, Bibliotheca Indica OCR), Baudhāyanīya Brahmakarmasamuccaya (B115, Gokarṇa ed. OCR), and the complete Sanskrit Wikisource texts of the Matsya (B116), Mārkaṇḍeya (B117), Brahmavaivarta (B118) and Devībhāgavata (B119) Purāṇas and the Kāmika Āgama Pūrvabhāga (B120). The pass-8 conflicts register `conflicts_pass8.json` holds P8-C01, P8-C02, P8-C03, P8-C04, P8-C05 (all unresolved, as stated); work names were normalized in a working map (B71, `pass8_work/work_name_map.json`, rules.json untouched). Every count below is computed from the output files as they stand.

Outputs (all valid JSON, re-checked after B69 at 2026-11-27 13:57 IST; every pass-8 quote and context_quote re-verified in its local_copy; none was truncated, and the batch counts in the ledger match the records, corrections and nothing-found entries in the files):

- `rules_pass8_additions.json`: **2375** records
- `corrections_pass8.json`: **415** corrections
- `nothing_found_pass8.json`: **2477** entries (and `nothing_found_pass8.md`)
- ledger: **186** finished batches
- `rules.json` not modified: sha256 212bf16b825ab0ff… unchanged. Its mtime now reads 2026-11-20 16:40 IST because the box filesystem was restored from a snapshot at about 16:39–16:44 IST (every project file was rewritten then); its content is identical. `architecture/` not touched; nothing committed.

## 1. Counts

### 1.1 Records by source_set and witness status

| source_set | records |
|---|---|
| extended_list | 1238 |
| core_29 | 1137 |

Status: P = 1879, T = 496 (P = typed witness VQ; T = transcribed from a checked scan image).

W items (where the interpretation flags a reading or parse as unverified): 771 records.

### 1.2 Records per activity

| activity | records | of which core_29 | extended_list |
|---|---|---|---|
| upanayana | 188 | 133 | 55 |
| vivah | 160 | 116 | 44 |
| mundan_chudakarana | 132 | 75 | 57 |
| namkarana | 109 | 65 | 44 |
| garbhadhana | 106 | 53 | 53 |
| upakarma | 88 | 64 | 24 |
| pumsavana | 82 | 49 | 33 |
| travel | 80 | 49 | 31 |
| karnavedha | 79 | 35 | 44 |
| annaprashana | 77 | 42 | 35 |
| vidyarambha | 60 | 29 | 31 |
| simantonnayana | 59 | 42 | 17 |
| samavartana | 55 | 25 | 30 |
| shaving | 55 | 18 | 37 |
| idol_pratishtha | 54 | 12 | 42 |
| bhoomi_pujan_shilanyas | 50 | 16 | 34 |
| bride_entry | 48 | 23 | 25 |
| griha_pravesh_new | 45 | 28 | 17 |
| nishkramana | 45 | 22 | 23 |
| vedarambha | 44 | 29 | 15 |
| keshanta | 39 | 23 | 16 |
| jatakarma | 38 | 22 | 16 |
| royal_coronation | 37 | 11 | 26 |
| yajna_havan | 36 | 14 | 22 |
| well_digging | 35 | 5 | 30 |
| new_grain_eating | 30 | 11 | 19 |
| bath_after_illness | 30 | 2 | 28 |
| ploughing | 28 | 2 | 26 |
| diksha | 26 | 10 | 16 |
| new_clothes | 26 | 3 | 23 |
| jewellery_wearing | 24 | 2 | 22 |
| sagai_vagdana | 23 | 13 | 10 |
| dviragamana | 23 | 7 | 16 |
| vastu_shanti | 22 | 11 | 11 |
| tree_planting | 21 | 3 | 18 |
| sowing | 21 | 3 | 18 |
| cattle_trade | 21 | 2 | 19 |
| business_shop_opening | 21 | 3 | 18 |
| starting_medicine | 20 | 4 | 16 |
| cradling | 20 | 7 | 13 |
| vehicle_purchase | 19 | 2 | 17 |
| upaveshana | 17 | 3 | 14 |
| grain_storage | 17 | 2 | 15 |
| new_job | 15 | 2 | 13 |
| harvest | 15 | 2 | 13 |
| griha_pravesh_old | 14 | 8 | 6 |
| chhathi_shashthi_puja | 12 | 7 | 5 |
| jewellery_manufacture | 12 | 2 | 10 |
| griha_pravesh_after_travel | 11 | 4 | 7 |
| debt_repayment | 11 | 2 | 9 |
| medicine_preparation | 11 | 2 | 9 |
| loans | 11 | 2 | 9 |
| legal_matters | 11 | 3 | 8 |
| boat_building | 9 | 2 | 7 |
| surgery_medical | 8 | 3 | 5 |
| property_purchase | 7 | 2 | 5 |
| contracts | 7 | 2 | 5 |
| gold_jewellery_purchase | 6 | 2 | 4 |
| coin_minting | 5 | 2 | 3 |

### 1.3 Records per text

| text (core-29 group, or the work for extended_list) | records |
|---|---|
| Samskara Ratnamala (Gopinatha Dikshita, ASS 39, 1899) | 262 |
| Kalaprakasika [extended] | 151 |
| Samskara Ganapati (Pandit Sri Rama Krsna 1938) | 143 |
| Brahmanas | 126 |
| Garuda Purana [extended] | 104 |
| Samskara Kaustubha (Anantadeva, NSP 1916) | 90 |
| Jyotirnibandha (Shivaraja) [extended] | 86 |
| Smritis / Dharmasutras (Manu, Yajnavalkya, Narada, Visnu, Katyayana, Parasara, Angirasa, Yama; Apastamba, Gautama, Baudhayana, Vasistha, Vaikhanasa DhS) | 85 |
| Muhurta Chintamani [extended] | 64 |
| Narada Purana (Purvabhaga 1.56, jyotisha) [extended] | 62 |
| Kamika Agama, Purva [extended] | 62 |
| Dharmasindhu [extended] | 60 |
| Muhurta Martanda (Narayana) [extended] | 58 |
| Nirnayasindhu (Kamalakara) [extended] | 58 |
| Baudhayaniya Brahmakarmasamuccaya [extended] | 54 |
| Agni Purana [extended] | 53 |
| Vidyamadhaviya (Vidyamadhava) [extended] | 53 |
| Shighrabodha (with Hindi commentary) [extended] | 53 |
| Viramitrodaya, Samskara Prakasha (Mitra Mishra) [extended] | 52 |
| Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) [extended] | 47 |
| Muhurta Prakasha (Chaturthi Lal, with Bhashatika) [extended] | 44 |
| Baudhayana Grhyasutra + Grhyasesasutra | 32 |
| Brhat Samhita (Varahamihira) [extended] | 32 |
| Vaikhanasa Grhyasutra | 30 |
| Agnivesya Grhyasutra | 28 |
| Sankhayana Grhyasutra | 26 |
| Hiranyakesi Grhyasutra | 25 |
| Kausitaki Grhyasutra | 24 |
| Paraskara Grhyasutra | 24 |
| Matsya Purana [extended] | 24 |
| Manava Grhyasutra | 23 |
| Khadira Grhyasutra | 21 |
| Jaiminiya Grhyasutra | 21 |
| Bharadvaja Grhyasutra | 21 |
| Gobhila Grhyasutra | 20 |
| Varaha Grhyasutra | 19 |
| Kathaka (Laugaksi) Grhyasutra | 19 |
| Atharvaveda Samhita (Saunaka) | 19 |
| Narada Samhita (Jyotisha) [extended] | 19 |
| Apastamba Grhyasutra | 18 |
| Mahabharata | 18 |
| Kausika-paddhati (Kesava) on Kausika Sutra [extended] | 16 |
| Srauta Sutras | 16 |
| Chaturvarga Chintamani (Hemadri), Kalanirnaya portion [extended] | 16 |
| Kauthuma Grhyasutra [extended] | 14 |
| Muhurta Ganapati [extended] | 11 |
| Asvalayana Grhyasutra | 10 |
| Yogayatra (Varahamihira) [extended] | 8 |
| Ramayana (Valmiki) | 7 |
| Vishnu Purana [extended] | 7 |
| Markandeya Purana [extended] | 7 |
| Naishadhiyacharita with commentary (Mallinatha/Narayana) | 6 |
| Brahmavaivarta Purana [extended] | 6 |
| Vishvakarma Prakasha (ch.10 Grihapravesha) [extended] | 5 |
| Devibhagavata Purana [extended] | 5 |
| Brahma Purana | 4 |
| Brhadaranyaka Upanisad [extended] | 4 |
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
| B88_mg_pages | 1 | 4 | 0 |
| B89_vm_samskara | 14 | 0 | 0 |
| B90_vm_rest | 39 | 0 | 13 |
| B91_mp_nana | 17 | 0 | 0 |
| B92_mp_samskara | 22 | 0 | 0 |
| B93_mp_rest | 5 | 0 | 18 |
| B95_vs_samskara | 17 | 0 | 0 |
| B94_mg_sweep | 10 | 0 | 5 |
| B96_vs_rest | 30 | 0 | 17 |
| B97_jn_samskara | 39 | 0 | 0 |
| B98_jn_nana | 24 | 0 | 0 |
| B99_jn_rest | 23 | 0 | 9 |
| B100_sb | 53 | 0 | 29 |
| B101_core_smrti | 4 | 0 | 31 |
| B101a_core_smrti_manu | 2 | 0 | 0 |
| B101b_core_smrti_katyayana | 1 | 0 | 0 |
| B102_core_grhya_00 | 4 | 0 | 33 |
| B102_core_grhya_01 | 0 | 0 | 35 |
| B102_core_grhya_02 | 0 | 0 | 36 |
| B102_core_grhya_03 | 8 | 0 | 34 |
| B102_core_grhya_04 | 4 | 0 | 37 |
| B102_core_grhya_05 | 1 | 0 | 35 |
| B102_core_grhya_06 | 1 | 0 | 36 |
| B102_core_grhya_07 | 1 | 0 | 36 |
| B102_core_grhya_08 | 1 | 0 | 36 |
| B102_core_grhya_09 | 0 | 0 | 36 |
| B102_core_grhya_10 | 1 | 0 | 38 |
| B102_core_grhya_11 | 2 | 0 | 35 |
| B102_core_grhya_12 | 4 | 0 | 32 |
| B102_core_grhya_13 | 1 | 0 | 35 |
| B102_core_grhya_14 | 2 | 0 | 36 |
| B102_core_grhya_15 | 0 | 0 | 36 |
| B103_core_brahmana | 91 | 0 | 0 |
| B104a_core_rgveda | 0 | 0 | 45 |
| B104b_core_atharvaveda | 0 | 0 | 40 |
| B105_core_srauta | 4 | 0 | 39 |
| B105a_core_srauta | 6 | 0 | 0 |
| B105b_core_srauta | 2 | 0 | 0 |
| B105c_core_srauta | 3 | 0 | 0 |
| B105d_core_srauta | 1 | 0 | 0 |
| B106a_core_kumarasambhava | 0 | 0 | 45 |
| B106b_core_naishadhiya | 0 | 0 | 45 |
| B107a_core_ramayana | 1 | 0 | 43 |
| B107b_core_mahabharata | 2 | 0 | 40 |
| B107c_core_mahabharata | 1 | 0 | 0 |
| B107d_core_brahmapurana | 0 | 0 | 43 |
| B108a_core_sg | 27 | 0 | 31 |
| B108b_core_sk | 5 | 0 | 38 |
| B108c_core_rm | 6 | 0 | 27 |
| B109a_ext_vishnu | 7 | 0 | 55 |
| B109b_ext_garuda | 10 | 0 | 0 |
| B109c_ext_garuda_general | 94 | 0 | 0 |
| B109d_ext_brhadaranyaka | 4 | 0 | 55 |
| B110_ext_nirnayasindhu | 58 | 0 | 12 |
| B111_ext_dharmasindhu | 60 | 0 | 37 |
| B112_ext_vishvakarma | 5 | 0 | 51 |
| B113_ext_viramitrodaya | 52 | 0 | 44 |
| B114_ext_caturvarga | 16 | 0 | 49 |
| B115_ext_bks | 54 | 0 | 39 |
| B116_ext_matsya | 24 | 0 | 54 |
| B117_ext_markandeya | 7 | 0 | 56 |
| B118_ext_bvp | 6 | 0 | 56 |
| B119_ext_dbp | 5 | 0 | 53 |
| B120_ext_kamika | 62 | 0 | 0 |

### 1.5 Per-text count table (every text checked in pass 8, including those that yielded nothing)

Records = pass-8 records; corrections = pass-8 corrections to earlier records (counted by the work of the corrected record in rules.json); nothing-found = pass-8 nothing-found entries; conflicts = `conflicts_pass8.json` entries that cite a pass-8 record from the text. Core-29 texts are counted by core-29 group.

| text | records | corrections | nothing-found | conflicts |
|---|---|---|---|---|
| Agni Purana | 53 | 16 | 22 | P8-C01 |
| Agnivesya Grhyasutra | 28 | 0 | 41 | 0 |
| Apastamba Grhyasutra | 18 | 11 | 43 | 0 |
| Asvalayana Grhyasutra | 10 | 18 | 42 | 0 |
| Atharvaveda Samhita (Saunaka) | 19 | 1 | 64 | 0 |
| Baudhayana Grhyasutra + Grhyasesasutra | 32 | 6 | 38 | 0 |
| Baudhayaniya Brahmakarmasamuccaya | 54 | 1 | 39 | 0 |
| Bharadvaja Grhyasutra | 21 | 2 | 43 | 0 |
| Brahma Purana | 4 | 1 | 54 | 0 |
| Brahmanas | 126 | 0 | 0 | 0 |
| Brahmavaivarta Purana | 6 | 5 | 56 | 0 |
| Brhadaranyaka Upanisad | 4 | 4 | 55 | 0 |
| Brhadyatra (Varahamihira) | 2 | 11 | 54 | 0 |
| Brhat Samhita (Varahamihira) | 32 | 3 | 35 | 0 |
| Chaturvarga Chintamani (Hemadri), Kalanirnaya portion | 16 | 1 | 49 | 0 |
| Devibhagavata Purana | 5 | 0 | 53 | 0 |
| Dharmasindhu | 60 | 0 | 37 | P8-C05 |
| Editorial disambiguation based on MC2.16–17 | 0 | 1 | 0 | 0 |
| Garuda Purana | 104 | 0 | 0 | 0 |
| Gobhila Grhyasutra | 20 | 5 | 45 | 0 |
| Hiranyakesi Grhyasutra | 25 | 3 | 44 | 0 |
| Jaiminiya Grhyasutra | 21 | 0 | 45 | 0 |
| Jyotirnibandha (Shivaraja) | 86 | 5 | 9 | P8-C02 |
| Kalaprakasika | 151 | 12 | 11 | 0 |
| Kamika Agama, Purva | 62 | 9 | 0 | 0 |
| Kathaka (Laugaksi) Grhyasutra | 19 | 0 | 43 | 0 |
| Kausika-paddhati (Kesava) on Kausika Sutra | 16 | 3 | 44 | 0 |
| Kausitaki Grhyasutra | 24 | 2 | 41 | 0 |
| Kauthuma Grhyasutra | 14 | 1 | 50 | 0 |
| Khadira Grhyasutra | 21 | 1 | 48 | 0 |
| Kumarasambhava (Kalidasa) | 0 | 2 | 58 | 0 |
| Mahabharata | 18 | 2 | 52 | 0 |
| Manava Grhyasutra | 23 | 3 | 41 | 0 |
| Markandeya Purana | 7 | 2 | 56 | 0 |
| Matsya Purana | 24 | 2 | 54 | 0 |
| Muhurta Chintamani | 64 | 63 | 3 | P8-C01, P8-C04, P8-C05 |
| Muhurta Ganapati | 11 | 17 | 5 | 0 |
| Muhurta Martanda (Narayana) | 58 | 15 | 9 | 0 |
| Muhurta Prakasha (Chaturthi Lal, with Bhashatika) | 44 | 6 | 18 | 0 |
| Naishadhiyacharita with commentary (Mallinatha/Narayana) | 6 | 0 | 58 | 0 |
| Narada Purana (Purvabhaga 1.56, jyotisha) | 62 | 31 | 24 | P8-C01 |
| Narada Samhita (Jyotisha) | 19 | 24 | 19 | P8-C01 |
| Nirnayasindhu (Kamalakara) | 58 | 9 | 12 | P8-C04 |
| Paraskara Grhyasutra | 24 | 4 | 38 | 0 |
| Ramayana (Valmiki) | 7 | 4 | 55 | 0 |
| Rgveda Samhita | 0 | 1 | 58 | 0 |
| Samskara Ganapati (Pandit Sri Rama Krsna 1938) | 143 | 15 | 31 | P8-C04 |
| Samskara Kaustubha (Anantadeva, NSP 1916) | 90 | 3 | 41 | P8-C05 |
| Samskara Ratnamala (Gopinatha Dikshita, ASS 39, 1899) | 262 | 11 | 27 | P8-C05 |
| Sankhayana Grhyasutra | 26 | 12 | 42 | 0 |
| Shighrabodha (with Hindi commentary) | 53 | 1 | 29 | P8-C03 |
| Smritis / Dharmasutras (Manu, Yajnavalkya, Narada, Visnu, Katyayana, Parasara, Angirasa, Yama; Apastamba, Gautama, Baudhayana, Vasistha, Vaikhanasa DhS) | 85 | 10 | 152 | P8-C03 |
| Srauta Sutras | 16 | 0 | 53 | P8-C03 |
| Tikanikayatra (Varahamihira) | 1 | 1 | 57 | 0 |
| Unidentified travel compilation vv27–34 | 0 | 3 | 0 | 0 |
| Vaikhanasa Grhyasutra | 30 | 0 | 42 | 0 |
| Varaha Grhyasutra | 19 | 2 | 44 | 0 |
| Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) | 47 | 11 | 17 | P8-C02 |
| Vidyamadhaviya (Vidyamadhava) | 53 | 10 | 13 | P8-C03 |
| Viramitrodaya, Samskara Prakasha (Mitra Mishra) | 52 | 1 | 44 | 0 |
| Vishnu Purana | 7 | 2 | 55 | 0 |
| Vishvakarma Prakasha (ch.10 Grihapravesha) | 5 | 17 | 51 | P8-C05 |
| Vivahapatala (Varahamihira) | 0 | 8 | 58 | 0 |
| Yogayatra (Varahamihira) | 8 | 1 | 56 | 0 |
| **total** | 2375 | 415 | 2477 | 5 conflicts |

Texts with 0 records are texts that were checked and yielded nothing (or only corrections); each has its nothing-found entries in `nothing_found_pass8.md`.


## 2. Gap-list progress (extraction_gaps_pass8, generated 15:07 IST)

Categories in the gap file: partial 104, non_gating 258, unresolved 41, non_executable 406, ocr_damaged 8; 817 records with gaps.

| priority / category | total in gap file | core-29 | core-29 dispositioned in pass 8 | extended-list | extended dispositioned |
|---|---|---|---|---|---|
| 1. damaged + unresolved + partial | 153 | 13 | 13 | 140 | 140 |
| 3. non_executable | 406 | 12 | 0 | 394 | 0 |
| 4. non_gating | 258 | 69 | 69 | 189 | 189 |

Priority 1 status-after values (core-29 and extended): unresolved_same_work ×8; partially_resolved: bālya/vārdhaka days stated; asta orb not stated (astronomical input) ×4; partially_resolved: as NAMKARANA-020 ×4; unresolved_same_work; cross-work candidates W ×4; unresolved_same_work; cross_work_candidates_listed ×2; not_research_blocked: architecture formalization ×2; resolved_same_work ×2; partially_resolved: as VIVAH-117 ×2; partially_resolved: as VIVAH-015 ×2; unresolved_same_work: scan obstructed / term undefined ×2; resolved_by_reading: observational input ×2; resolved_by_translation_W ×1; partially_resolved: season known, lunar-month mapping still needs a source ×1; resolved_same_corpus: definition explicit; star list from the śruti it quotes (TB 1.5.2.7) ×1; unresolved_same_work; cross_work_candidate_W ×1; resolved_by_reading: no constraint (free choice) ×1; resolved_by_reading: exemption (alternative view) ×1; resolved_by_reading: deferral to custom (not computable by design) ×1; resolved_by_reading: after-sunset, open end; alternative "or at the Brahmins' word" ×1; unresolved_same_work; cross_verse_candidate_W ×1; resolved_by_print_witness: numeric table decoded ×1; not_research_blocked: architecture formalization; scopes per verse ×1; resolved_same_work: subject explicit in root text ×1; partially_resolved: span given by commentary (two views, custom-selected) ×1; resolved_by_commentary: pair support (sīmanta included) ×1; resolved_by_commentary: scope note confirmed ×1; resolved_by_commentary: cross-reference target = MC 5.8 (tithi, vara, nakshatra, lagna) ×1; partially_resolved: same-work span (3 nāḍīs) from another chapter, W ×1; unresolved_same_work: aspect and male-planet set need a horā source ×1; not_research_blocked: architecture (varṇa, birth-order inputs) ×1; not_research_blocked: architecture (door-orientation input) ×1; resolved_by_commentary: Rāhu-mukha table; vatsa-cakra counts in root text (Abhijit W) ×1; resolved_by_reading: generic purchase scope (contextual) ×1; resolved_by_reading: purchase-side only ×1; resolved_same_work: both lists stated; side-keyed ×1; confirmed_scope_note ×1; partially_resolved: same-work definition from marriage chapter (W for travel) ×1; partially_resolved: point (midnight) known; width not stated ×1; not_research_blocked: architecture (deity input) ×1; resolved_by_commentary: sattanau = lagna joined/aspected by benefics (aspect rule external) ×1; resolved_by_commentary: cross-reference to MC 6.49–51 (decoded) ×1; not_research_blocked: architecture (direction input) ×1; resolved_by_commentary: Mon/Wed/Thu/Fri ×1; resolved_by_commentary: śīrṣodaya = Ge, Le, Vi, Li, Sc, Aq ×1; resolved_by_commentary: lists decoded; activity scope = upanayana (re-map) ×1; resolved_by_commentary: as NEW_GRAIN_EATING-001-P3C02 ×1; resolved_by_commentary_source: weekday ≠ Mon, Sat ×1; resolved_by_reading_W: saumya = Mercury (Wednesday) ×1; unresolved_same_work: benefic-sign vs Mercury-sign reading W ×1; partially_resolved: term defined (5 limbs); limb lists from the chapter, Interp. ×1; partially_resolved: term defined; yoga exclusions from 425, Interp. ×1; partially_resolved: term defined; karaṇa list from 220, Interp. ×1; unresolved_same_work; cross-work parallel (MC 6.10) W ×1; unresolved: text reading (emendation candidate unverified) ×1; partially_resolved: bālya/vṛddha days stated; asta orb not stated ×1; resolved_by_second_witness: vṛddhaḥ; anchor = heliacal rising/setting (astronomical) ×1; resolved_by_reading: anchors = eclipse/portent day (Interp.) ×1; resolved_same_work + cross-work confirmation (MC 6.54); Thu/Sat NP readings W ×1; resolved_same_work (see VIVAH-131) ×1; resolved_same_work: decoded (Interp.); 3 entries W; 2 differ from MC ×1; partially_resolved: Abhijit span = 1/15 day (8th muhūrta); godhūli span not in NP ×1; resolved_by_reading: observational (omen) input, not computable from calendar ×1; resolved_by_reading + cross-work confirmation (MC 11.10, 11.36, 11.38) ×1; unresolved_same_work; parallel MC 11.39 also silent ×1; resolved_same_work: table present (night order W) ×1; partially_resolved: Abhijit = midday muhūrta (1/15 day per NP 1.56.226, W for NS); Abhijit-lagna also defined ×1; resolved_by_reading: regional input ×1; resolved_by_parallel: positive weekday reading (Tue/Thu/Sun) ×1; confirmed_conflict: commentary layer against root and parallels ×1; unresolved_same_work: sūtaka length external ×1; unresolved_same_work: sūtaka length and family custom external ×1; partially_resolved: bālya/vṛddha days by Nārada attribution (W for NS page); asta orb astronomical ×1; partially_resolved: clauses read; "cāpe/pāpe" variant W (NP 1.56.577 reads pāpe) ×1; partially_resolved: Moon clause = 6th/11th from lagna (NS root + Hindi); NP variant kept ×1; resolved_same_work: good = Wed/Thu/Fri; Saturday variant retained ×1; unresolved_same_work: aspect rules external ×1; unresolved: reading ×1; resolved_same_work: 11 stars enumerated ×1; partially_resolved: viṣṭi = karaṇa, 8 per lunar month (Interp.); positions external ×1; resolved_same_work: forward reference to VP_17–19, 74 (Interp.) ×1; confirmed_scope: royal subtype (contextual) ×1; partially_resolved: same-work definitions by cross-reference (Interp.) ×1; unresolved_same_work; same-author candidate W ×1; resolved_by_reading: contextual (karaṇa-act association) ×1; confirmed_conflict (source declines to resolve) ×1; resolved_by_reading + cross-work agreement (Abhijit W) ×1; resolved_by_reading + cross-work agreement ×1; not_research_blocked: architecture ×1; resolved_by_same_author_definition (W, different work) ×1; confirmed_conflict ×1; unresolved_same_work; cross-work candidate W ×1; unresolved: reading (no variant reported) ×1; partially_resolved: reading = viddha; definition external (W) ×1; unresolved: reading (MS variants recorded) ×1; not_research_blocked: architecture (eclipse-history input) ×1; unresolved_same_work: scope term ×1; unresolved_same_work (no witness); cross-work candidate W ×1; partially_resolved: Gulika period defined in same work; Gulika-point convention (start/end) W ×1; partially_resolved: as -P3C01 ×1; partially_resolved: tithi-based Pradhosham defined in same work (other chapter; applicability W) ×1; partially_resolved: Veda lord mapping resolved; asta orb astronomical input ×1; not_research_blocked: architecture (day-span nakṣatra test); meaning read ×1; confirmed_conflict: same page praises and prohibits Māgha ×1; resolved_by_reading: tithis 4, 8, 30 avoided ×1; resolved_by_reading: Tuesday rejected ×1; unresolved_same_work: lagna class not stated ×1; resolved_by_parallel: pañcāṅga-śuddhi defined in NP 1.56.440 (same Nārada text) ×1; resolved_by_parallel: tārā/Moon strength from NP 1.56.272, 285–287 ×1; unresolved_same_work: krama undefined; MC 1.44 candidate W ×1; partially_resolved: term defined in VM; sign→direction from NP 1.56.627 (W) ×1; partially_resolved: Gulika = Saturn's half-prahara moving clockwise; direction start unresolved ×1; unresolved_same_work: viṣṭi direction table not found ×1; resolved_by_commentary: ādya pakṣa = śukla (OCR, W) ×1; resolved_by_commentary: 12th and 5th free of malefics (OCR, W) ×1; partially_resolved: refers back to the puṃ-lagna rule; referent not re-read (W) ×1; not_research_blocked: architecture (occasion input) ×1; resolved_same_work: conditions enumerated in the verse ×1; resolved_by_parallel: NP 1.56.285–287 ×1; resolved_by_parallel: NP 1.56.272 ×1; resolved_by_commentary: reading ripor-jayārthinām ×1; resolved_by_commentary ×1; resolved_by_commentary: scope confirmed (enemy conquest only) ×1; partially_resolved: three-clause reading Interp. (W); punctuation collation still open ×1; resolved_by_reading: root bahula (dark fortnight); Marathi variant kept as conflict note ×1; confirmed_scope: source's own scope ×1; unresolved_same_work: horā sense; planetary-hour candidate W ×1; confirmed_conflict: no new reading in pass 8 ×1; partially_resolved: bālya/vṛddha days cross-work; asta orb astronomical input ×1; unresolved_same_work: OCR unusable; page not re-read ×1; unresolved_same_work: lagna class not stated; parallel has none ×1; confirmed_on_page_image: tension stays (stated minority view) ×1; corrected_gap_note: day-periods stated in MG 14.75-77; degree orb still not stated ×1; confirmed_on_page_image: referent still unresolved ×1; confirmed_on_page_image: good-lagna class not stated ×1.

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

Register `conflicts_pass8.json` (5, all as stated):

- **P8-C01** [UNRESOLVED] Bath after illness: Agni Purana 121.14-15 prescribes stars and weekdays that the Narada texts and MC 2.40 exclude. Records: BATH_AFTER_ILLNESS-P8-011, BATH_AFTER_ILLNESS-P8-012, BATH_AFTER_ILLNESS-P8-009, BATH_AFTER_ILLNESS-P8-010, BATH_AFTER_ILLNESS-P8-007, BATH_AFTER_ILLNESS-P8-008, BATH_AFTER_ILLNESS-P8-001, BATH_AFTER_ILLNESS-P8-004. AP 121.14cd-15ab prescribes the bath after recovery (snātavyaṃ rogamuktitaḥ) in the three Pūrvas, Maghā, Bharaṇī (yāmya), pāvana (Svātī? W) and the Śravaṇa triad, on Tuesday, Sunday or Saturday. NS 6.45 and NP 1.56.189 forbid it in the sthira stars, Punarvasu, Āśleṣā, Revatī, Maghā and Svātī and on Monday/Friday; MC 2.40 excludes the same nine stars and the Venus/Moon days (with the Pīyūṣadhārā). Overlap: Maghā (and Svātī if pāvana = Svātī) is prescribed by AP and forbidden by NS/NP/MC; the AP weekdays do not clash with the NS/NP forbidden days. Unresolved; no ranking imposed.
- **P8-C02** [UNRESOLVED] Karnavedha weekdays: Vasishtha Samhita 14.41 allows every weekday except Saturday; Jyotirnibandha quoting Brhaspati excludes Saturday, Tuesday and Sunday. Records: KARNAVEDHA-P8-050, KARNAVEDHA-P8-056. Recorded verbatim, not resolved. Both readings are OCR-level (W); the VS reading depends on "vyarkaja". No precedence is inferred.
- **P8-C03** [UNRESOLVED] Shaving on parva days: Baudhāyana Dharmasūtra prescribes cutting hair, beard and nails on the parva days; Muhūrta Cintāmaṇi, Vidyāmādhavīya and Śīghrabodha exclude parva / full-moon / new-moon days for shaving. Records: SHAVING-P8-030, SHAVING-P8-031, SHAVING-001, SHAVING-P8-014, SHAVING-P8-027, SHAVING-P8-038, SHAVING-P8-039, SHAVING-P8-040, SHAVING-P8-041. Recorded verbatim, not resolved. The BaudhDhS rules are snātaka / householder observances; the muhūrta texts give general kṣaura timing. The scope may differ, but no precedence is inferred. BaudhDhS readings are VQ (GRETIL); MC is from rules.json; VM and SB readings are as recorded in pass 8 (SB OCR-level, W). B105 added the Śrautasūtra readings (ĀpŚS, BaudhŚS, HirŚS, MānŚS), which also prescribe shaving on parva / new-moon days for the sacrificer.
- **P8-C04** [UNRESOLVED] Upākarma while Venus (or Jupiter) is set: Muhūrta Cintāmaṇi 1.46–47 and Saṃskāra Gaṇapati list upākarma among acts avoided while Jupiter/Venus is set; Nirṇayasindhu says the (annual) upākarma is done even while Venus is set (only the very first one is not). Records: UPAKARMA-P8-001, UPAKARMA-P8-078, UPAKARMA-P8-081. Recorded verbatim; unresolved. NirS distinguishes the first upākarma (prathamārambha) from the annual one; MC and SG do not state that distinction in the quoted lists. Exposed by B110.
- **P8-C05** [UNRESOLVED] Bride's entry (vadhū-praveśa) while Jupiter or Venus is set: Muhūrta Cintāmaṇi 1.46–47 lists vadhū-praveśana among acts given up while Jupiter/Venus is combust, old or infant; Saṃskāra Ratnamālā, Saṃskāra Kaustubha, Viśvakarma Prakāśa 10.28 say combustion is no fault for vadhū-praveśa, and Dharmasindhu says so within the 16 days after the wedding. Records: BRIDE_ENTRY-P8-001, BRIDE_ENTRY-P8-014, BRIDE_ENTRY-P8-019, BRIDE_ENTRY-P8-042, BRIDE_ENTRY-P8-047. Recorded verbatim; unresolved. DhS limits the exemption to the first 16 days after the wedding; the other exempting texts state no such limit in the quoted lines; MC states no exemption in the quoted list. Exposed by B111/B112.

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
- GARBHADHANA-P8-065 (Vidyamadhaviya vol.II ch.6 niṣeka comm. (djvu OCR line 1713)): VM comm. (niṣeka): the first four nights of the ṛtu are not for niṣeka. The nights from the 5th to the 16th are approved, and the even nights (6th, 8th, 10th, ...) are best. OCR-level reading, not checked against the page image (W).
- PUMSAVANA-P8-059 (Vidyamadhaviya vol.II ch.6 puṃsavana verse (djvu OCR line 2275)): VM (puṃsavana): perform puṃsavana in Śravaṇa (the star of Ramāramaṇa, Viṣṇu) or in Puṣya, with benefics strong. OCR-level reading, not checked against the page image (W).
- JATAKARMA-P8-030 (Vidyamadhaviya vol.II ch.6 jātakarma comm. (djvu OCR line 2501)): VM comm., quoting Nārada: jātakarma at the moment of birth, or after the birth impurity (sūtaka), preceded by worship of the ancestors. OCR-level reading, not checked against the page image (W).
- NAMKARANA-P8-089 (Vidyamadhaviya vol.II ch.6 nāmakaraṇa comm. (djvu OCR line 2612)): VM (nāmakaraṇa): naming in the Uttarās, Revatī, Hasta, Mūla, Puṣya, Śravaṇa, Punarvasu (āditya), Svāti and Mṛgaśiras (the star list is OCR-damaged). OCR-level reading, not checked against the page image (W).
- NISHKRAMANA-P8-023 (Vidyamadhaviya vol.II ch.6 niṣkramaṇa comm. (djvu OCR line 2907)): VM comm.: the first outing (upaniṣkramaṇa) of the child in the 4th month. OCR-level reading, not checked against the page image (W).
- NISHKRAMANA-P8-024 (Vidyamadhaviya vol.II ch.6 niṣkramaṇa comm. (quoted verse) (djvu OCR line 2908)): VM comm., quoting a verse: niṣkramaṇa in the stars, weekdays and rising signs given for annaprāśana. OCR-level reading, not checked against the page image (W).
- ANNAPRASHANA-P8-060 (Vidyamadhaviya vol.II ch.6 annaprāśana verse (djvu OCR line 2926)): VM (annaprāśana): the 6th or 8th solar month from birth; some take civil (sāvana) months, and the two agree. OCR-level reading, not checked against the page image (W).
- KARNAVEDHA-P8-048 (Vidyamadhaviya vol.II ch.6 v.18 (djvu OCR line 3477)): VM v.18 (karṇavedha): in Dhaniṣṭhā (vasu), Śravaṇa (?), Mṛgaśiras (indu) and the three after it, Revatī (pauṣṇa), Anurādhā (mitra) and others (the list is OCR-damaged). OCR-level reading, not checked against the page image (W).
- MUNDAN_CHUDAKARANA-P8-101 (Vidyamadhaviya vol.II ch.6 cūḍākarma (quoted verse) (djvu OCR line 3764)): VM, quoting a verse: cūḍā in the 3rd or 5th year from birth, or by family custom. OCR-level reading, not checked against the page image (W).
- MUNDAN_CHUDAKARANA-P8-102 (Vidyamadhaviya vol.II ch.6 cūḍākarma comm. (quoted verse) (djvu OCR line 4098)): VM comm., quoting a verse: up to the muñja-tying (upanayana), no auspicious rite falls in the birth month, on the birth day or in the birth star (janma-traya). Others allow caula together with upanayana. OCR-level reading, not checked against the page image (W).
- UPANAYANA-P8-163 (Vidyamadhaviya vol.II upanayana-prakaraṇa comm. (Laugākṣi quoted) (djvu OCR line 4778)): VM comm., quoting Laugākṣi: upanayana for a brāhmaṇa in the 7th or 8th year; "garbhāṣṭama" is discussed. OCR-level reading, not checked against the page image (W).
- VIDYARAMBHA-P8-040 (Vidyamadhaviya vol.II vidyārambha section comm. (Guru quoted) (djvu OCR line 7607)): VM comm., quoting Guru (Bṛhaspati): the letters are begun before the second birth (upanayana); the great sciences come after upanayana. OCR-level reading, not checked against the page image (W).
- VEDARAMBHA-P8-035 (Vidyamadhaviya vol.II vidyārambha section comm. (djvu OCR line 7605)): VM comm.: Veda study is remembered as coming after upanayana, so only an initiated boy begins the Veda; the other sciences may be begun even before initiation. OCR-level reading, not checked against the page image (W).
- UPAKARMA-P8-067 (Vidyamadhaviya vol.II upākarma comm. (gṛhya quoted) (djvu OCR line 8314)): VM comm., quoting the gṛhya rule: after the vratas comes upākarma, in Śrāvaṇa (on the full moon or in Śravaṇa), or on the 5th or in Hasta; Bhādrapada is also given. OCR-level reading, not checked against the page image (W).
- WELL_DIGGING-P8-010 (Vidyamadhaviya vol.I nakṣatra-karma list (quoted verses) (djvu OCR line 11431)): VM (quoted): in Pūrvāṣāḍhā (āpya), wells, bridges and water works, and tanks, ponds and moats, are begun. OCR-level reading, not checked against the page image (W).
- CONTRACTS-P8-001 (Vidyamadhaviya vol.I nakṣatra-karma list (quoted verses) (djvu OCR line 11425)): VM (quoted): in Anurādhā (maitra), sandhi and vigraha (treaty and war), along with travel, sowing and vāstu. OCR-level reading, not checked against the page image (W).
- JEWELLERY_WEARING-P8-012 (Vidyamadhaviya vol.I nakṣatra-karma list (quoted verses) (djvu OCR line 11443)): VM (quoted): in Dhaniṣṭhā (vasu), vāstu, sīmanta, entry, horse work and ornaments. OCR-level reading, not checked against the page image (W).
- VASTU_SHANTI-P8-011 (Vidyamadhaviya vol.I nakṣatra-karma list (quoted verses) (djvu OCR line 11443)): VM (quoted): in Dhaniṣṭhā, vāstu work is listed (vāstu-karma, taken here for the vāstu rite; Interp.). OCR-level reading, not checked against the page image (W).
- SOWING-P8-011 (Vidyamadhaviya vol.I nakṣatra-karma list (quoted verses) (djvu OCR line 11418)): VM (quoted): in Svāti (samīra), sowing, horse and elephant work and the like, and shaving. OCR-level reading, not checked against the page image (W).
- SHAVING-P8-013 (Vidyamadhaviya vol.I nakṣatra-karma list (quoted verses) (djvu OCR line 11418)): VM (quoted): shaving (kṣaura-karma) in Svāti (samīra). OCR-level reading, not checked against the page image (W).
- SHAVING-P8-014 (Vidyamadhaviya vol.I tithi-karma list (quoted) (djvu OCR line 11340)): VM (quoted): on the full moon, everything is good except oil, women, meat, travel, the tooth-stick, upanayana and shaving. OCR-level reading, not checked against the page image (W).
- ROYAL_CORONATION-P8-018 (Vidyamadhaviya vol.I nakṣatra-class verse (quoted) (djvu OCR line 5397)): VM (quoted): in the fixed stars (the three Uttarās and Rohiṇī), abhiṣeka, śānti, trees, towns, dharma, seeds and lasting works. OCR-level reading, not checked against the page image (W).
- TREE_PLANTING-P8-009 (Vidyamadhaviya vol.I nakṣatra-class verse (quoted) (djvu OCR line 5397)): VM (quoted): trees (taru) are among the works for the fixed stars, the three Uttarās and Rohiṇī. OCR-level reading, not checked against the page image (W).
- JEWELLERY_MANUFACTURE-P8-004 (Vidyamadhaviya vol.I yoga-karma list (quoted) (djvu OCR line 11487)): VM (quoted): in the Dhruva yoga, have ornaments and many gems made. OCR-level reading, not checked against the page image (W).
- PLOUGHING-P8-013 (Vidyamadhaviya vol.I nakṣatra-pāda list (quoted) (djvu OCR line 16157)): VM (quoted): in the first quarter of Aśvinī, ploughing (karṣaṇa) is to be done. OCR-level reading, not checked against the page image (W).
- BUSINESS_SHOP_OPENING-P8-010 (Vidyamadhaviya vol.I nakṣatra-pāda list (quoted) (djvu OCR line 16159)): VM (quoted): in the second quarter of Aśvinī, buying, selling and trade (vāṇijya). OCR-level reading, not checked against the page image (W).
- BHOOMI_PUJAN_SHILANYAS-P8-025 (Vidyamadhaviya vol.II gṛha ch., gṛhārambha comm. (djvu OCR line 13572)): VM comm.: with the Sun in each group of signs, the house is begun facing the matching direction. In the four solar months named for the other group, gṛhārambha is to be avoided. OCR-level reading, not checked against the page image (W).
- SOWING-P8-012 (Vidyamadhaviya vol.II kṛṣi section verse (djvu OCR line 17809)): VM (bījavāpa): stars for sowing seed. Kṛttikā, Ārdrā, Bharaṇī, Jyeṣṭhā, Āśleṣā and the three Pūrvās are bad; the others are graded middling and good (the list is OCR-damaged). OCR-level reading, not checked against the page image (W).
- NEW_GRAIN_EATING-P8-009 (Vidyamadhaviya vol.II annaprāśana section comm. (Vasiṣṭha quoted) (djvu OCR line 3010)): VM comm., quoting Vasiṣṭha, on the new-food meal (navānna-bhojana): Mūla, Jyeṣṭhā (indra) and others are praised. The context also covers the child's first food (Interp., W). OCR-level reading, not checked against the page image (W).
- DIKSHA-P8-007 (Vidyamadhaviya vol.III dīkṣā section (djvu OCR line 12274)): VM comm.: in mantra-dīkṣā, Āṣāḍha, Mārgaśīrṣa and Māgha are avoided (another view is quoted). OCR-level reading, not checked against the page image (W).
- DIKSHA-P8-008 (Vidyamadhaviya vol.III dīkṣā section (quoted verse) (djvu OCR line 12279)): VM (quoted): for dīkṣā, the three Uttarās, Rohiṇī, Puṣya, Dhaniṣṭhā, Svāti, Anurādhā, Maghā, Citrā, Mūla, Mṛgaśiras, Ārdrā, Jyeṣṭhā, Śravaṇa and Hasta are good, and movable signs; Tuesday is avoided. OCR-level reading, not checked against the page image (W).
- DIKSHA-P8-009 (Vidyamadhaviya vol.III dīkṣā section (quoted verse) (djvu OCR line 12285)): VM (quoted): with Venus and Jupiter strong, dīkṣā is good in the bright or the dark fortnight; the dark 8th and 14th and other days are then restricted. OCR-level reading, not checked against the page image (W).
- IDOL_PRATISHTHA-P8-021 (Vidyamadhaviya vol.III pratiṣṭhā section comm. (djvu OCR line 1413)): VM comm. (quoted): pratiṣṭhā is avoided even in Kumbha (the Sun in Aquarius), though it is in uttarāyaṇa; dakṣiṇāyana is discussed for Viṣṇu. OCR-level reading, not checked against the page image (W).
- JEWELLERY_WEARING-P8-013 (Vidyamadhaviya vol.III bhūṣaṇa section (Jyotiṣārṇava quoted) (djvu OCR line 8532)): VM, quoting the Jyotiṣārṇava: wear ornaments in Dhaniṣṭhā, Rohiṇī, Puṣya, Citrā, Śatabhiṣaj, Svāti, Punarvasu, Maghā, Revatī, Aśvinī, Mṛgaśiras, Ārdrā and the three Uttarās; no planet in the 8th. OCR-level reading, not checked against the page image (W).
- JEWELLERY_MANUFACTURE-P8-005 (Vidyamadhaviya vol.III bhūṣaṇa section (quoted) (djvu OCR line 8531)): VM (quoted): under the stated planetary placements, make good gold ornaments and wear them. OCR-level reading, not checked against the page image (W).
- MEDICINE_PREPARATION-P8-003 (Vidyamadhaviya vol.III auṣadha section comm. (djvu OCR line 10966)): VM comm.: in a light, fixed or soft star, on a benefic day and in a benefic sign, aspected by benefics, a strengthening (rasāyana) medicine is prepared; others say a good star, tithi or yoga is enough. OCR-level reading, not checked against the page image (W).
- STARTING_MEDICINE-P8-009 (Vidyamadhaviya vol.III auṣadha section comm. (djvu OCR line 10719)): VM comm.: here medicine is given in Ārdrā and the other listed stars to destroy every disease; elsewhere this is given case by case. OCR-level reading, not checked against the page image (W).
- SURGERY_MEDICAL-P8-003 (Vidyamadhaviya vol.III vāra-karma comm. (from the apavāda ch.) (djvu OCR line 10225)): VM comm.: blood-letting (rakta-apanayana) with leeches and the like, and similar works, on Tuesday or with Mars rising. OCR-level reading, not checked against the page image (W).
- BATH_AFTER_ILLNESS-P8-018 (Vidyamadhaviya vol.III roga-pratikriyā section (quoted) (djvu OCR line 11136)): VM (quoted): for those freed from illness, the bath on Saturday and the like is middling; Monday and Friday are avoided (agrees with the NS/MM avoid-days). OCR-level reading, not checked against the page image (W).
- STARTING_MEDICINE-P8-010 (Vidyamadhaviya vol.III auṣadha section comm. (djvu OCR line 10831)): VM comm.: taking medicine is done only on benefic weekdays, stars, navāṃśas and lagnas, not on cruel days; the birth triad and the birthday are prohibited for medicine. OCR-level reading, not checked against the page image (W).
- GOLD_JEWELLERY_PURCHASE-P8-001 (Vidyamadhaviya vol.III hema-saṅgraha section (djvu OCR line 8736)): VM: the yoga for acquiring new gold: Jupiter in lagna, in its own navāṃśa, in a favourable sign; the gold is then said to multiply. Acquisition is taken as purchase (Interp., W). OCR-level reading, not checked against the page image (W).
- LEGAL_MATTERS-P8-003 (Vidyamadhaviya vol.III vivāda yogas (v.24 comm.) (djvu OCR line 9545)): VM v.24 comm.: three lagna yogas in which taking earth from, or using, disputed land makes it one's own; this is used for land disputes (Interp., W). OCR-level reading, not checked against the page image (W).
- NEW_JOB-P8-005 (Vidyamadhaviya vol.III svāmi-darśana yogas (djvu OCR line 9022)): VM: Jupiter in a kendra or exalted, or in its own sign, and the Moon likewise: the yoga for seeing the master, favourable between servant and master. Sevā is taken as a new job (Interp., W). OCR-level reading, not checked against the page image (W).
- VIVAH-P8-139 (Vidyamadhaviya vol.II vivāha ch., māsa-vicāra (Vasiṣṭha quoted) (djvu OCR line 11916)): VM, quoting Vasiṣṭha: a bride married in Śrāvaṇa becomes a widow without sons or wealth; results are given for the other months. OCR-level reading, not checked against the page image (W).
- VIVAH-P8-140 (Vidyamadhaviya vol.II vivāha ch., nakṣatra results (djvu OCR line 11134)): VM: a girl married in Āśleṣā brings ruin to her father-in-law (OCR "pitṛ") and is ill-behaved; results are given by star. OCR-level reading, not checked against the page image (W).
- VEHICLE_PURCHASE-P8-011 (Vidyamadhaviya vol.III gajāśva-ārohaṇa comm. (djvu OCR line 2430)): VM comm.: the rule for first riding newly acquired elephants and horses, in light, movable and fixed stars; others add Kṛttikā for taming and Mūla for elephant riding. Animal mounts are taken as vehicles (Interp., W). OCR-level reading, not checked against the page image (W).
- DEBT_REPAYMENT-P8-003 (Vidyamadhaviya vol.III ṛṇa-mocana section (quoted) (djvu OCR line 11180)): VM (quoted): on Tuesday, Sunday or Saturday at the rising of Gulika, pay a little and the debt is destroyed; the comm. says the times for treating disease also serve for release from debt. OCR-level reading, not checked against the page image (W).
- CATTLE_TRADE-P8-010 (Vidyamadhaviya vol.III go-karma section (quoted) (djvu OCR line 9893)): VM (quoted): for buying and selling cows, Mṛgaśiras (saumya), Hasta and Pūrva Phalgunī (bhaga). OCR-level reading, not checked against the page image (W).
- CATTLE_TRADE-P8-011 (Vidyamadhaviya vol.III go-karma section v.33-34 comm. (djvu OCR line 9898)): VM v.33 comm.: acquire cows on a Saturday in the vaṇij karaṇa, with Svāti, Anurādhā and the other stars, and Taurus rising. v.34: in all cow work (buying, selling, travel, keeping) the weekday and karaṇa come first. OCR-level reading, not checked against the page image (W).
- GRAIN_STORAGE-P8-008 (Vidyamadhaviya vol.II kṛṣi section (quoted) (djvu OCR line 19068)): VM (quoted): grain is gathered and stored (dhānya-saṅgraha) in Śatabhiṣaj (vāruṇa) and others; a yoga called Dhānyārṇava follows. OCR-level reading, not checked against the page image (W).
- HARVEST-P8-008 (Vidyamadhaviya vol.II kṛṣi section (quoted) (djvu OCR line 19067)): VM (quoted): for reaping (lavana; OCR "khvana") and eating, Svāti and the stars from Pūrvāṣāḍhā (āpya) are best or middling (OCR-damaged, W). OCR-level reading, not checked against the page image (W).
- NEW_CLOTHES-P8-010 (Vidyamadhaviya vol.III vastra-dhāraṇa section (quoted) (djvu OCR line 8318)): VM (quoted): results of first wearing new clothes by the lagna sign: Leo is ruin, Virgo wealth, Libra much good, Scorpio great trouble, and so on; others call Capricorn, Aquarius, Sagittarius and Pisces middling. OCR-level reading, not checked against the page image (W).
- NEW_CLOTHES-P8-011 (Vidyamadhaviya vol.III vastra-dhāraṇa section (Śrīpati quoted) (djvu OCR line 8324)): VM, quoting Śrīpati: weekday results of putting on new clothes. Monday wetness, Tuesday grief, Wednesday and Friday wealth, Thursday knowledge, Saturday dirt (OCR, W). OCR-level reading, not checked against the page image (W).
- NEW_CLOTHES-P8-012 (Muhurta Prakasha nānā-muhūrta-prakaraṇa v.8 (djvu OCR line 2858)): MP v.8 (washing new clothes for the first time): in Punarvasu-2, Aśvinī, Dhaniṣṭhā and the five from Hasta, leaving out Sunday, Saturday and Wednesday and the riktā tithis. OCR-level reading, not checked against the page image (W).
- SHAVING-P8-015 (Muhurta Prakasha nānā-muhūrta-prakaraṇa v.22 (djvu OCR line 2917)): MP v.22 (nitya-kṣaura): shave in Punarvasu-2, Śravaṇa-3, Hasta-3, Revatī-2, Jyeṣṭhā and Mṛgaśiras. OCR-level reading, not checked against the page image (W).
- SHAVING-P8-016 (Muhurta Prakasha nānā-muhūrta-prakaraṇa v.23 (djvu OCR line 2919)): MP v.23: for shaving, avoid Bharaṇī, Maghā, Citrā, Rohiṇī, the Uttarās and Kṛttikā, and Sunday, Tuesday and Saturday. OCR-level reading, not checked against the page image (W).
- ROYAL_CORONATION-P8-019 (Muhurta Prakasha nānā-muhūrta-prakaraṇa v.38 (djvu OCR line 3001)): MP v.38 (rājyābhiṣecana): in Revatī-2, Puṣya, Rohiṇī, Mṛgaśiras, Anurādhā, Śravaṇa, the Uttarās and Hasta. OCR-level reading, not checked against the page image (W).
- ROYAL_CORONATION-P8-020 (Muhurta Prakasha nānā-muhūrta-prakaraṇa v.39 (djvu OCR line 3003)): MP v.39: in uttarāyaṇa, with Jupiter strong, not set and not old (vṛddha). OCR-level reading, not checked against the page image (W).
- VEHICLE_PURCHASE-P8-012 (Muhurta Prakasha nānā-muhūrta-prakaraṇa v.50-51 (djvu OCR line 3063)): MP v.50-51 (ratha-kṛtya, chariot work): in Puṣya, Jyeṣṭhā (?), Anurādhā, Revatī-2, Śravaṇa-3, Hasta, Citrā, Rohiṇī and Mṛgaśiras, on a benefic day, in a benefic lagna. Chariot work is taken as a vehicle (Interp., W). OCR-level reading, not checked against the page image (W).
- CATTLE_TRADE-P8-012 (Muhurta Prakasha nānā-muhūrta-prakaraṇa v.53 (djvu OCR line 3066)): MP v.53 (buying and selling cows and animals): in the listed stars, Revatī, Hasta and Punarvasu-2. OCR-level reading, not checked against the page image (W).
- CATTLE_TRADE-P8-013 (Muhurta Prakasha nānā-muhūrta-prakaraṇa v.54 (djvu OCR line 3068)): MP v.54 (paśu-nirgama, animals leaving): avoid the new moon, the 8th, the full moon and the 14th, and Sunday. v.55: Citrā, the Uttarās, Rohiṇī and Śravaṇa are also bad for animals. OCR-level reading, not checked against the page image (W).
- BUSINESS_SHOP_OPENING-P8-011 (Muhurta Prakasha nānā-muhūrta-prakaraṇa v.61 (djvu OCR line 3117)): MP v.61 (vipaṇi-vāṇijya, the shop): in Anurādhā, the Uttarās, Puṣya, Revatī, Rohiṇī, Mṛgaśiras, Hasta, Citrā and Aśvinī, on a good day; v.62 leaves out a Kumbha lagna. The Hindi gloss reads "dukān kholne kā". OCR-level reading, not checked against the page image (W).
- GRAIN_STORAGE-P8-009 (Muhurta Prakasha nānā-muhūrta-prakaraṇa v.66 (djvu OCR line 3131)): MP v.66 (koṣṭha, putting grain in the granary): in Punarvasu, Mṛgaśiras, Revatī, Anurādhā, Śravaṇa-3, Hasta, Aśvinī, Puṣya, Rohiṇī and the Uttarās, on Thursday, Friday or Monday. OCR-level reading, not checked against the page image (W).
- PLOUGHING-P8-014 (Muhurta Prakasha nānā-muhūrta-prakaraṇa v.67 (djvu OCR line 3150)): MP v.67 (hala-pravāha, the first ploughing): in Anurādhā-4, Śravaṇa and others, Revatī and the Uttarās, on a good day. OCR-level reading, not checked against the page image (W).
- PLOUGHING-P8-015 (Muhurta Prakasha nānā-muhūrta-prakaraṇa v.68 (djvu OCR line 3152)): MP v.68: for ploughing, Saturday and Tuesday are avoided, and the 6th, the riktā tithis, the 12th, the 2nd and the 15th. OCR-level reading, not checked against the page image (W).
- DIKSHA-P8-010 (Muhurta Prakasha nānā-muhūrta-prakaraṇa v.77 (djvu OCR line 3196)): MP v.77 (dīkṣā): mantra-dīkṣā in Rohiṇī, the Uttarās and the stars for muñjī-bandhana, on a good day, and also in an eclipse, as the Āgamas say. OCR-level reading, not checked against the page image (W).
- NEW_JOB-P8-006 (Muhurta Prakasha nānā-muhūrta-prakaraṇa v.110-112 (sevā-cakra) (djvu OCR line 3379)): MP v.110-112 (sevā-cakra): the stars counted from the master's star to the servant's are placed on a figure, and the results of service are read from where they fall (OCR, W). OCR-level reading, not checked against the page image (W).
- MEDICINE_PREPARATION-P8-004 (Muhurta Prakasha nānā-muhūrta (auṣadha-karaṇa) (djvu OCR line 3257)): MP (auṣadha-karaṇa and sevana): make medicine and begin taking it in Hasta-3, Anurādhā and the other listed stars. The Hindi gloss lists Hasta, Citrā, Svāti, Anurādhā, Mūla, Puṣya and Śravaṇa. OCR-level reading, not checked against the page image (W).
- STARTING_MEDICINE-P8-011 (Muhurta Prakasha nānā-muhūrta (auṣadha-sevana), Hindi gloss (djvu OCR line 3271)): MP Hindi gloss ("oṣadh lene kā muhūrt"): take medicine in Hasta, Citrā, Svāti, Anurādhā, Mūla, Puṣya, Śravaṇa and the others listed. OCR-level reading, not checked against the page image (W).
- WELL_DIGGING-P8-011 (Muhurta Prakasha kūpa-vāpī-cakra (djvu OCR line 6698)): MP (kūpa-vāpī-cakra): a star-wheel for digging wells and step-wells, read from the Sun's star; a muhūrta table for beginning wells and tanks follows. OCR-level reading, not checked against the page image (W).
- PUMSAVANA-P8-060 (Muhurta Prakasha saṃskāra-prakaraṇa v.7 (djvu OCR line 3444)): MP v.7: puṃsavana in the listed (early) month; sīmanta in the 6th or 8th. The Hindi gloss says sīmanta is best in the 8th month. OCR-level reading, not checked against the page image (W).
- PUMSAVANA-P8-061 (Muhurta Prakasha saṃskāra-prakaraṇa v.9 comm. (djvu OCR line 3445)): MP v.9: puṃsavana is done in the first pregnancy only; once a woman is consecrated by sīmanta, every later child counts as consecrated. OCR-level reading, not checked against the page image (W).
- SIMANTONNAYANA-P8-049 (Muhurta Prakasha saṃskāra-prakaraṇa v.9 (djvu OCR line 3445)): MP v.9 (quoted): twice-born women consecrated once by sīmanta need not repeat it; every child they bear is consecrated. The Hindi gloss says sīmanta belongs to the first pregnancy. OCR-level reading, not checked against the page image (W).
- SIMANTONNAYANA-P8-050 (Muhurta Prakasha saṃskāra-prakaraṇa v.7 Hindi gloss (djvu OCR line 3457)): MP Hindi gloss on v.7: sīmantonnayana is best in the 8th month. OCR-level reading, not checked against the page image (W).
- NAMKARANA-P8-090 (Muhurta Prakasha saṃskāra-prakaraṇa v.30 (djvu OCR line 3575)): MP v.30: for nāmakarma, leave out the pakṣa-chidra tithis, the 9th and the 15th; the other tithis are approved. The pakṣa-chidras (4th, 6th, 8th, 9th, 12th, 14th) are listed after. OCR-level reading, not checked against the page image (W).
- NISHKRAMANA-P8-025 (Muhurta Prakasha saṃskāra-prakaraṇa niṣkramaṇa, Hindi gloss (djvu OCR line 3598)): MP Hindi gloss (niṣkramaṇa): in Anurādhā (?), Puṣya, Aśvinī, Revatī, Hasta, Jyeṣṭhā and Mṛgaśiras, with good Moon and tārā, on Wednesday, Thursday or Friday, leaving out the riktā tithis. OCR-level reading, not checked against the page image (W).
- ANNAPRASHANA-P8-061 (Muhurta Prakasha saṃskāra-prakaraṇa v.36 (djvu OCR line 3607)): MP v.36: for the first food, leave out the three Pūrvās, Ārdrā, Āśleṣā, Śatabhiṣaj (vāruṇa) and Bharaṇī (yama), and Tuesday and Saturday; v.37 leaves out the 12th, 7th, riktā, parva and nandā tithis. OCR-level reading, not checked against the page image (W).
- KARNAVEDHA-P8-049 (Muhurta Prakasha saṃskāra-prakaraṇa v.41 Hindi gloss (djvu OCR line 3628)): MP Hindi gloss on v.41: karṇavedha is prohibited in the listed stars, in cāturmāsya, on riktā tithis, in bhadrā and in even years. OCR-level reading, not checked against the page image (W).
- MUNDAN_CHUDAKARANA-P8-103 (Muhurta Prakasha saṃskāra-prakaraṇa v.42 (djvu OCR line 3616)): MP v.42 (caula): in Punarvasu-2, Jyeṣṭhā, Mṛgaśiras, Śravaṇa-2, Hasta and others. The Hindi gloss adds the bright fortnight, uttarāyaṇa and the listed lagnas. OCR-level reading, not checked against the page image (W).
- VIDYARAMBHA-P8-041 (Muhurta Prakasha saṃskāra-prakaraṇa v.46 Hindi gloss (djvu OCR line 3652)): MP Hindi gloss on v.46 (akṣarārambha): in Hasta, Citrā, Svāti, Śravaṇa, Dhaniṣṭhā, the three Pūrvās, Aśvinī, Mṛgaśiras, Ārdrā, Punarvasu, Puṣya, Āśleṣā, Mūla and Revatī, on Wednesday, Sunday, Friday or Thursday. OCR-level reading, not checked against the page image (W).
- VIDYARAMBHA-P8-042 (Muhurta Prakasha saṃskāra-prakaraṇa v.47 Hindi gloss (djvu OCR line 3654)): MP Hindi gloss on v.47: vidyārambha after the gods wake (devotthāna), in a Pisces or Sagittarius lagna, in the 5th year, leaving out the 6th, anadhyāya days and riktā tithis. OCR-level reading, not checked against the page image (W).
- UPANAYANA-P8-164 (Muhurta Prakasha saṃskāra-prakaraṇa v.52 Hindi gloss (djvu OCR line 3682)): MP Hindi gloss on v.52: upanayana is best when the lord of the varṇa, the lord of the śākhā, the Sun, Jupiter and the Moon are strong. Varṇa lords: brāhmaṇa Jupiter and Venus, kṣatriya Sun and Mars, vaiśya the Moon, śūdra Mercury. OCR-level reading, not checked against the page image (W).
- LOANS-P8-004 (Muhurta Prakasha nānā-muhūrta v.65 (djvu OCR line 3123)): MP v.65: do not take a loan on Tuesday, and do not lend on Wednesday. v.64 (ṛṇādāna): not at saṅkrānti, in the vṛddhi yoga, in Hasta, or on Sunday or Tuesday, or the debt stays in the family. OCR-level reading, not checked against the page image (W).
- DEBT_REPAYMENT-P8-004 (Muhurta Prakasha nānā-muhūrta v.65 (djvu OCR line 3124)): MP v.65: clear a debt (ṛṇa-cheda) on Tuesday, not on Wednesday (somanandana). OCR-level reading, not checked against the page image (W).
- DVIRAGAMANA-P8-005 (Muhurta Prakasha vivāha-prakaraṇa v.204 (djvu OCR line 5277)): MP v.204 (dvirāgamana): in an odd year from the wedding, with the Sun in Aquarius, Aries or Scorpio, the Moon and Jupiter strong, on a good day, in Aśvinī, Mṛgaśiras, Revatī, Rohiṇī, Puṣya, the Uttarās and others. OCR-level reading, not checked against the page image (W).
- BHOOMI_PUJAN_SHILANYAS-P8-026 (Muhurta Prakasha gṛha-prakaraṇa v.7 (djvu OCR line 6234)): MP v.7 (gṛhārambha tithis): the 2nd, 3rd, 5th, 6th, 7th, 10th, 11th, 12th, 13th and 15th. OCR-level reading, not checked against the page image (W).
- BHOOMI_PUJAN_SHILANYAS-P8-027 (Muhurta Prakasha gṛha-prakaraṇa v.10 (djvu OCR line 6244)): MP v.10 (gṛhārambha stars): the Uttarās, Rohiṇī, Puṣya, Anurādhā, Mṛgaśiras, Dhaniṣṭhā-2 and Revatī; a Viśvakarmaprakāśa variant follows. OCR-level reading, not checked against the page image (W).
- VASTU_SHANTI-P8-012 (Muhurta Prakasha gṛha-prakaraṇa v.137 (djvu OCR line 6878)): MP v.137: one who enters a new house without vāstu-pūjā suffers many diseases and troubles; where the vāstu deities are not worshipped, harm follows. OCR-level reading, not checked against the page image (W).
- IDOL_PRATISHTHA-P8-022 (Muhurta Prakasha pratiṣṭhā-prakaraṇa v.161 (djvu OCR line 7004)): MP v.161-162 (pratiṣṭhā of all gods): in Caitra, Phālguna, Jyeṣṭha, Vaiśākha (mādhava) or Māgha, in the bright fortnight. OCR-level reading, not checked against the page image (W).
- TREE_PLANTING-P8-010 (Muhurta Prakasha nānā-muhūrta v.58 (djvu OCR line 3098)): MP v.58 (planting trees and creepers): in Rohiṇī, the Uttarās, Citrā, Anurādhā, Puṣya, Mūla, Mṛgaśiras, Revatī, Śatabhiṣaj, Aśvinī and Viśākhā, on a good day, in a fixed lagna. OCR-level reading, not checked against the page image (W).
- JEWELLERY_WEARING-P8-014 (Muhurta Prakasha nānā-muhūrta v.2 Hindi gloss (djvu OCR line 2832)): MP Hindi gloss: new clothes and ornaments of gold, silver and gems are worn on Wednesday, Friday or Thursday. OCR-level reading, not checked against the page image (W).
- YAJNA_HAVAN-P8-007 (Muhurta Prakasha nānā-muhūrta v.79 (djvu OCR line 3217)): MP v.79 (agni-vāsa for homa): count from the tithi with the weekday added. When the remainder puts the fire on earth, homa brings happiness; in the sky or the underworld it harms life and wealth. OCR-level reading, not checked against the page image (W).
- GARBHADHANA-P8-066 (Muhurta Prakasha saṃskāra-prakaraṇa v.5 (djvu OCR line 3417)): MP v.5 (niṣeka): leaving out the listed tithis, the rest are good, and the weekdays of the Moon, Jupiter, Venus and Mercury. OCR-level reading, not checked against the page image (W).
- JATAKARMA-P8-031 (Muhurta Prakasha saṃskāra-prakaraṇa v.10 Hindi gloss (djvu OCR line 3461)): MP Hindi gloss on v.10: the father performs jātakarma right after the birth, or on the 11th or 12th day from birth, as prescribed. OCR-level reading, not checked against the page image (W).
- BRIDE_ENTRY-P8-027 (Muhurta Prakasha vivāha-prakaraṇa v.200-201 Hindi gloss (djvu OCR line 5270)): MP Hindi gloss on v.200-201 (vadhū-praveśa): within the even days of the first period it is good; after five years at will. The stars are Śravaṇa, Dhaniṣṭhā, Mūla, Anurādhā, Rohiṇī, Mṛgaśiras, Hasta, Citrā, Svāti, Maghā, Puṣya, the Uttarās, Revatī and Aśvinī, on the listed weekdays (OCR, W). OCR-level reading, not checked against the page image (W).
- BATH_AFTER_ILLNESS-P8-019 (Muhurta Prakasha roga section v.101 Hindi gloss (djvu OCR line 3338)): MP Hindi gloss (roga-mukta snāna): do not take the bath in Maghā, Punarvasu, Svāti, Rohiṇī (?), the Uttarās, Āśleṣā or Revatī; nor on Friday or Monday, nor with a bad Moon; nor on riktā tithis, at night, and so on. This agrees with the NS 6.45 avoid list; no new conflict. OCR-level reading, not checked against the page image (W).
- GRIHA_PRAVESH_AFTER_TRAVEL-P8-008 (Muhurta Prakasha yātrā-prakaraṇa v.88 (djvu OCR line 5856)): MP v.88: when departure and re-entry fall on the same day, pratiśukra, vāra-śūla, yoginī and the like are not considered for the entry; the Hindi gloss says to take the entry muhūrta for such a trip. OCR-level reading, not checked against the page image (W).
- JATAKARMA-P8-032 (Vasishtha Samhita 26.1 (djvu OCR line 3691)): VS 26.1: jātakarma is done in the very muhūrta in which the boy is born. OCR-level reading, not checked against the page image (W).
- NAMKARANA-P8-091 (Vasishtha Samhita 26.1 (djvu OCR line 3692)): VS 26.1: the naming is done on the day the birth impurity (sūtaka) has passed. OCR-level reading, not checked against the page image (W).
- JATAKARMA-P8-033 (Vasishtha Samhita 26.3 (djvu OCR line 3695)): VS 26.3: rites whose time has passed are done when the Sun is in uttarāyaṇa and Venus and Jupiter are visible, on a day sound in all five limbs of the pañcāṅga. OCR-level reading, not checked against the page image (W).
- NAMKARANA-P8-092 (Vasishtha Samhita 26.4 (djvu OCR line 3697)): VS 26.4: jātakarma (when delayed) and the naming in the soft, fixed, light and movable stars, on days without riktā or parva tithis, on benefic days and in benefic lagnas. OCR-level reading, not checked against the page image (W).
- SAMAVARTANA-P8-030 (Vasishtha Samhita 30.1 (djvu OCR line 4027)): VS 30.1: after studying the Vedas and their sciences, with the teacher's leave, perform samāvartana after godāna and before marriage. OCR-level reading, not checked against the page image (W).
- SAMAVARTANA-P8-031 (Vasishtha Samhita 30.2 (djvu OCR line 4028)): VS 30.2: in uttarāyaṇa, with Jupiter and Venus clear (not set), in the bright fortnight, leaving out riktā, kṣaya tithis and the 8th, and the vaināśika and other bad stars. OCR-level reading, not checked against the page image (W).
- SAMAVARTANA-P8-032 (Vasishtha Samhita 30.3 (djvu OCR line 4030)): VS 30.3: the snātaka rite in the five from Hasta, Punarvasu-2, Aśvinī, the Śravaṇa triad, the Uttarās, Revatī and Mṛgaśiras, on benefic days. OCR-level reading, not checked against the page image (W).
- KESHANTA-P8-018 (Vasishtha Samhita 30.1 (djvu OCR line 4027)): VS 30.1: godāna (keśānta) comes before samāvartana, and both before marriage. Godāna is taken as keśānta (Interp.). OCR-level reading, not checked against the page image (W).
- SHAVING-P8-017 (Vasishtha Samhita 14.66 (djvu OCR line 2125)): VS 14.66: a king shaves every fifth day, in the stars given for it; if none is available, at the rising of such a star. OCR-level reading, not checked against the page image (W).
- SHAVING-P8-018 (Vasishtha Samhita 14.67 (djvu OCR line 2130)): VS 14.67: one who wants prosperity never shaves on a journey or in battle, after eating, at night or at twilight. OCR-level reading, not checked against the page image (W).
- SHAVING-P8-019 (Vasishtha Samhita 14.68 (djvu OCR line 2133)): VS 14.68: at the command of a brāhmaṇa or a king, on release from bonds, in death impurity, and at the ādhāna (fire-setting), shaving is done even in a blamed star. OCR-level reading, not checked against the page image (W).
- SHAVING-P8-020 (Vasishtha Samhita 15.37 (djvu OCR line 2379)): VS 15.37: caula, upanayana and shaving in the Brahma yoga. OCR-level reading, not checked against the page image (W).
- BHOOMI_PUJAN_SHILANYAS-P8-028 (Vasishtha Samhita 28.5 (djvu OCR line 3750)): VS 28.5: the husband of a pregnant woman should not build a house, bathe in the sea, hold his son's caula, go on pilgrimage or shave. OCR-level reading, not checked against the page image (W).
- IDOL_PRATISHTHA-P8-023 (Vasishtha Samhita 40.1 (djvu OCR line 6919)): VS 40.1: the pratiṣṭhā of Śiva, Viṣṇu and the other gods in uttarāyaṇa, with Jupiter and Venus visible. OCR-level reading, not checked against the page image (W).
- IDOL_PRATISHTHA-P8-024 (Vasishtha Samhita 40.2-3 (djvu OCR line 6920)): VS 40.2-3: pratiṣṭhā in Phālguna and Māgha gives wealth, life and health. Caitra brings illness and fear; Jyeṣṭha and Vaiśākha bring sons and wealth; the four from Āṣāḍha bring loss of wife and children; the later months bring death or suffering (OCR, W). OCR-level reading, not checked against the page image (W).
- IDOL_PRATISHTHA-P8-025 (Vasishtha Samhita 40.4 (djvu OCR line 6926)): VS 40.4: the whole bright fortnight is good, except its first day. OCR-level reading, not checked against the page image (W).
- NEW_CLOTHES-P8-013 (Vasishtha Samhita 44.2 (djvu OCR line 8210)): VS 44.2: the results of wearing new clothes go star by star from Aśvinī; the weekday results follow. OCR-level reading, not checked against the page image (W).
- GARBHADHANA-P8-067 (Vasishtha Samhita 24.40 (djvu OCR line 3589)): VS 24.40 (ādhāna): not in the Revatī pair, Maghā, Bharaṇī, Āśleṣā, the Śravaṇa pair, the naidhana (7th) and janma stars, days spoiled by portents, or an inauspicious lagna. OCR-level reading, not checked against the page image (W).
- GARBHADHANA-P8-068 (Vasishtha Samhita 24.41 (djvu OCR line 3592)): VS 24.41: avoid an eclipse (upaplava), vaidhṛti, vyatīpāta, viṣṭi, the daytime and the first part of parigha. OCR-level reading, not checked against the page image (W).
- GARBHADHANA-P8-069 (Vasishtha Samhita 24.41 (djvu OCR line 3594)): VS 24.41: going to the wife is avoided at the twilights, on parva days and on the death-day of mother or father. OCR-level reading, not checked against the page image (W).
- GARBHADHANA-P8-070 (Vasishtha Samhita 24.42 (djvu OCR line 3595)): VS 24.42: one wanting a son approaches his wife on the even days (of the season), with the yogas to be described; one wanting a daughter on the odd days, avoiding the gaṇḍas of tithi, lagna and star. OCR-level reading, not checked against the page image (W).
- GARBHADHANA-P8-071 (Vasishtha Samhita 24.37 (djvu OCR line 3566)): VS 24.37: the menstruating woman is pure on the fifth day for offerings to gods and ancestors; on the sixth a bath with pots of water is prescribed. OCR-level reading, not checked against the page image (W).
- KARNAVEDHA-P8-050 (Vasishtha Samhita 14.41 (djvu OCR line 2047)): VS 14.41: ear-piercing is auspicious in Puṣya, Dhaniṣṭhā, Punarvasu, Śravaṇa (?), Citrā, Hasta, Revatī, the three Uttarās, Mṛgaśiras and Anurādhā, on days other than Saturday ("vyarkaja"). Star list partly uncertain in OCR. OCR-level reading, not checked against the page image (W).
- SOWING-P8-013 (Vasishtha Samhita 14.42 (djvu OCR line 2052)): VS 14.42: sowing (bījopti) gives the best fruit in Rohiṇī-Mṛga (dhātṛ pair), Mūla, Maghā, Puṣya, the three from Hasta, the three Uttarās, Anurādhā, Revatī, Dhaniṣṭhā and Aśvinī. Star names partly uncertain in OCR. OCR-level reading, not checked against the page image (W).
- VIDYARAMBHA-P8-043 (Vasishtha Samhita 14.43 (djvu OCR line 2054)): VS 14.43: the beginning of all learning is good in Svātī, Mūla, the five from Mṛgaśiras, Aśvinī, the three from Hasta and Śravaṇa, on benefic weekdays. OCR-level reading, not checked against the page image (W).
- WELL_DIGGING-P8-012 (Vasishtha Samhita 14.45 (djvu OCR line 2060)): VS 14.45: all water-works (jalāśaya) are begun in Anurādhā, Mṛgaśiras, Revatī, the Uttarās, Rohiṇī and the other listed stars, in a Venus or Jupiter (?) navāṃśa, weekday or lagna. Part of the list is uncertain in OCR. OCR-level reading, not checked against the page image (W).
- WELL_DIGGING-P8-013 (Vasishtha Samhita 14.20 (djvu OCR line 1974)): VS 14.20 (Mūla): farming, building, forest work, step-wells and wells, and sowing. OCR-level reading, not checked against the page image (W).
- PLOUGHING-P8-016 (Vasishtha Samhita 14.24 (djvu OCR line 1983)): VS 14.24 (Dhaniṣṭhā): upanayana, caula, and also farming (kṛṣi), building, battle, clothes, forest and garden work, stone and ornaments. OCR-level reading, not checked against the page image (W).
- PLOUGHING-P8-017 (Vasishtha Samhita 23.2 (djvu OCR line 3288)): VS 23.2: in a Taurus lagna, all starting of field work (kṣetrārambhaṇa), ornaments, crafts and the like. OCR-level reading, not checked against the page image (W).
- CATTLE_TRADE-P8-014 (Vasishtha Samhita 14.26 (djvu OCR line 1987)): VS 14.26 (Pūrvabhādrapadā, "ajacaraṇa"): bold deeds, machines and crafts, earth and metal work, cutting, farming, and the sale of buffaloes, camels, goats and elephants. OCR-level reading, not checked against the page image (W).
- BOAT_BUILDING-P8-002 (Vasishtha Samhita 14.25 (djvu OCR line 1984)): VS 14.25 (Śatabhiṣaj, "varuṇa"): starting battle, ornaments, elephants, horses, camels, weapons, boats (nāva) and the like; pearl, silver and vāstu work. OCR-level reading, not checked against the page image (W).
- JEWELLERY_WEARING-P8-015 (Vasishtha Samhita 14.27 (djvu OCR line 1995)): VS 14.27 (Uttarabhādrapadā): ornaments, clothes, house entry and abhiṣeka. OCR-level reading, not checked against the page image (W).
- JEWELLERY_WEARING-P8-016 (Vasishtha Samhita 13.6 (djvu OCR line 1854)): VS 13.6 (Friday): women, song, pearls, diamonds, silver, perfume, beds, ornaments (ābharaṇa) and clothes. OCR-level reading, not checked against the page image (W).
- JEWELLERY_MANUFACTURE-P8-006 (Vasishtha Samhita 13.4 (djvu OCR line 1850)): VS 13.4 (Wednesday): metal work, coral, ornaments and the like, and calculation. OCR-level reading, not checked against the page image (W).
- STARTING_MEDICINE-P8-012 (Vasishtha Samhita 14.17 (djvu OCR line 1965)): VS 14.17 (Viśākhā): medicine (bheṣaja), weapons, crafts and varied work, with taking up things of increase, ornaments and new clothes. OCR-level reading, not checked against the page image (W).
- MEDICINE_PREPARATION-P8-005 (Vasishtha Samhita 14.14 (djvu OCR line 1944)): VS 14.14 (Hasta, "arka-nakṣatra"): medicine, vessels, learning, marriage, crafts, vows, clothes and ornaments, the installation of gods and the start of building. OCR-level reading, not checked against the page image (W).
- NEW_JOB-P8-007 (Vasishtha Samhita 23.3 (djvu OCR line 3290)): VS 23.3: in a Gemini lagna, service of the king (kṣitipati-sevā) and the like. OCR-level reading, not checked against the page image (W).
- NEW_JOB-P8-008 (Vasishtha Samhita 13.1 (djvu OCR line 1843)): VS 13.1 (Sunday): royal consecration, festivals, service (sevā), medicine, painting, metal work, ornaments, grain and the like. OCR-level reading, not checked against the page image (W).
- BUSINESS_SHOP_OPENING-P8-012 (Vasishtha Samhita 13.4 (djvu OCR line 1849)): VS 13.4 (Wednesday): trade goods (paṇya), crafts, treaties, exercise, all writing and the like. OCR-level reading, not checked against the page image (W).
- GRAIN_STORAGE-P8-010 (Vasishtha Samhita 14.5 (djvu OCR line 1922)): VS 14.5 (Rohiṇī): building houses for gods and men, marriage, gathering wealth and grain (dhana-dhānya-saṃgraha), upanayana, festivals and ornaments. OCR-level reading, not checked against the page image (W).
- TREE_PLANTING-P8-011 (Vasishtha Samhita 13.6 (djvu OCR line 1855)): VS 13.6 (Friday): gardens, farming, water, creepers, trade, auspicious things and flowers. OCR-level reading, not checked against the page image (W).
- VEHICLE_PURCHASE-P8-014 (Vasishtha Samhita 14.35 (djvu OCR line 2015)): VS 14.35: the movable (cara) group, Punarvasu, the three from Śravaṇa and Svātī, serves vehicle work, ornaments, movable tasks, gardens and mantra-siddhi. Purchase not stated. OCR-level reading, not checked against the page image (W).
- SAGAI_VAGDANA-P8-020 (Vasishtha Samhita 23.2 (djvu OCR line 3287)): VS 23.2: in a Taurus lagna, all fixed and movable work, marriage, vāstu and the choosing of a bride (kanyakā-varaṇa). OCR-level reading, not checked against the page image (W).
- BRIDE_ENTRY-P8-028 (Vasishtha Samhita 32 (vivāha) (djvu OCR line 4909)): VS vivāha chapter: the bride's entry is on the sixth, eighth or tenth day counted from the wedding. OCR-level reading, not checked against the page image (W).
- NEW_GRAIN_EATING-P8-010 (Vasishtha Samhita 42.69-70 (djvu OCR line 7388)): VS 42.69-70 (pañca-doṣa from Caturmukha): when the five doṣas fall together, the results are widowhood in marriage, ruin of the family in pratiṣṭhā, failure in upanayana, miscarriage at sīmanta, death at navānna-bhojana and illness at caula. OCR-level reading, not checked against the page image (W).
- VASTU_SHANTI-P8-013 (Vasishtha Samhita 39.96-97 (djvu OCR line 6812)): VS 39.96-97: vāstu-pūjā is to be done at the building of houses and at all three kinds of entry; the 81-square maṇḍala follows. OCR-level reading, not checked against the page image (W).
- YAJNA_HAVAN-P8-008 (Vasishtha Samhita 13.5 (djvu OCR line 1851)): VS 13.5 (Thursday): sacrifice (yajña), auspicious and puṣṭi rites, learning, gold, clothes, gardens and ornaments. OCR-level reading, not checked against the page image (W).
- GARBHADHANA-P8-072 (Jyotirnibandha garbhādhāna v.1 (Nārada) (djvu OCR line 6980)): JN quoting Nārada: from the appearance of menses the first four days of the woman are excluded; after that she is pure for these rites. JN then quotes the VS 24.40-42 avoid list. OCR-level reading, not checked against the page image (W).
- PUMSAVANA-P8-062 (Jyotirnibandha puṃsavana v.1 (Nārada) (djvu OCR line 6999)): JN quoting Nārada: puṃsavana when the pregnancy is manifest, in the third month or later (OCR partly garbled). OCR-level reading, not checked against the page image (W).
- PUMSAVANA-P8-063 (Jyotirnibandha puṃsavana v.2 (Jātūkarṇya) (djvu OCR line 7000)): JN quoting Jātūkarṇya: puṃsavana in the second or third month. OCR-level reading, not checked against the page image (W).
- PUMSAVANA-P8-064 (Jyotirnibandha puṃsavana v.2-3 comm. (djvu OCR line 7002)): JN comment and quotation: because the time is fixed by the month of pregnancy, puṃsavana is done even in a mala-māsa (and, per the quoted verse, the asta of Jupiter and Venus is no fault). OCR-level reading, not checked against the page image (W).
- JATAKARMA-P8-034 (Jyotirnibandha jātakarma v.1 (djvu OCR line 7086)): JN jātakarma v.1: performed right at birth, or at the end of the sūtaka, with worship of the ancestors first. OCR-level reading, not checked against the page image (W).
- JATAKARMA-P8-035 (Jyotirnibandha jātakarma v.3 (Vasiṣṭha) (djvu OCR line 7089)): JN quoting Vasiṣṭha (= VS 26.3): rites whose time has passed are done with the Sun in uttarāyaṇa. OCR-level reading, not checked against the page image (W).
- NAMKARANA-P8-093 (Jyotirnibandha nāmakarma v.3 (Bṛhaspati) (djvu OCR line 7116)): JN quoting Bṛhaspati: the naming on the 12th (?), 16th, 20th or 22nd day from birth, by varṇa in order. OCR-level reading, not checked against the page image (W).
- NAMKARANA-P8-094 (Jyotirnibandha nāmakarma v.7 (djvu OCR line 7122)): JN nāmakarma v.7: the forenoon is best, midday middling; the afternoon and the night are avoided. OCR-level reading, not checked against the page image (W).
- NAMKARANA-P8-095 (Jyotirnibandha nāmakarma v.5-6 comm. (djvu OCR line 7119)): JN comment with Bṛhaspati: since the day is fixed, the asta (and retrogression) of Jupiter and Venus is no fault for the naming. OCR-level reading, not checked against the page image (W).
- NAMKARANA-P8-096 (Jyotirnibandha nāmakarma v.9 (Nārada) (djvu OCR line 7124)): JN quoting Nārada: if the time is missed, the naming is done in uttarāyaṇa in movable, fixed, soft or light stars, on a benefic weekday with Moon and tārā strength. OCR-level reading, not checked against the page image (W).
- NAMKARANA-P8-097 (Jyotirnibandha nāmakarma v.10 (Nṛsiṃha) (djvu OCR line 7125)): JN quoting Nṛsiṃha: avoid the evening, a bad yoga, Saturday and Tuesday, riktā and parva tithis and viṣṭi. OCR-level reading, not checked against the page image (W).
- NAMKARANA-P8-098 (Jyotirnibandha nāmakarma v.12 (djvu OCR line 7128)): JN nāmakarma v.12: śakuni and the other fixed karaṇas and viṣṭi are avoided. OCR-level reading, not checked against the page image (W).
- NAMKARANA-P8-099 (Jyotirnibandha nāmakarma v.13 (Bṛhaspati) (djvu OCR line 7129)): JN quoting Bṛhaspati: fixed signs are best for the naming, dual signs middling. OCR-level reading, not checked against the page image (W).
- CRADLING-P8-005 (Jyotirnibandha khaṭvārohaṇa v.1 (Bṛhaspati) (djvu OCR line 7140)): JN quoting Bṛhaspati: putting the child in the cradle (khaṭvārohaṇa) on the 10th, 12th, 16th or 22nd day. OCR-level reading, not checked against the page image (W).
- CRADLING-P8-006 (Jyotirnibandha khaṭvārohaṇa v.2 (djvu OCR line 7142)): JN khaṭvārohaṇa v.2: on an auspicious day with Moon and tārā strength, in soft, fixed or light stars; the mother or another woman lays the child down. OCR-level reading, not checked against the page image (W).
- KARNAVEDHA-P8-051 (Jyotirnibandha karṇavedha v.1 (Garga) (djvu OCR line 7216)): JN quoting Garga: ear-piercing in the 6th, 7th, 8th or 12th month. OCR-level reading, not checked against the page image (W).
- KARNAVEDHA-P8-052 (Jyotirnibandha karṇavedha v.2 (Bṛhaspati) (djvu OCR line 7217)): JN quoting Bṛhaspati: on the 10th, 12th or 16th day from birth, or in the 7th or 8th month. OCR-level reading, not checked against the page image (W).
- KARNAVEDHA-P8-053 (Jyotirnibandha karṇavedha v.3 (Garga) (djvu OCR line 7219)): JN quoting Garga: in Kārttika, Pauṣa, Caitra or Phālguna, in the bright fortnight, on a good day. OCR-level reading, not checked against the page image (W).
- KARNAVEDHA-P8-054 (Jyotirnibandha karṇavedha v.4 (Agastya) (djvu OCR line 7221)): JN quoting Agastya: no ear-piercing at the twilights, at night, during an eclipse, at tithi junctions or on parva days, or the ear may be cut. OCR-level reading, not checked against the page image (W).
- KARNAVEDHA-P8-055 (Jyotirnibandha karṇavedha v.9 (Bṛhannārada) (djvu OCR line 7227)): JN quoting Bṛhannārada: lagnas Taurus, Gemini, Pisces, Cancer (?), Virgo and Libra; Aries and Sagittarius (?) middling; Leo, Scorpio and Aquarius avoided. OCR-level reading, not checked against the page image (W).
- KARNAVEDHA-P8-056 (Jyotirnibandha karṇavedha v.11 (Bṛhaspati) (djvu OCR line 7229)): JN quoting Bṛhaspati: Saturday, Tuesday and Sunday are avoided; Jupiter, Venus, Mercury and Moon weekdays, navāṃśas and lagnas are honoured. OCR-level reading, not checked against the page image (W).
- NISHKRAMANA-P8-026 (Jyotirnibandha niṣkramaṇa v.2 (Yama) (djvu OCR line 7280)): JN quoting Yama: showing the Sun in the 3rd month, the Moon in the 4th; the niṣkramaṇa in the 4th (sāvana) month. OCR-level reading, not checked against the page image (W).
- UPAVESHANA-P8-006 (Jyotirnibandha bhūmy-upaveśana v.1 (djvu OCR line 7303)): JN bhūmy-upaveśana v.1: the child is seated on the ground in the fifth month. OCR-level reading, not checked against the page image (W).
- UPAVESHANA-P8-007 (Jyotirnibandha bhūmy-upaveśana v.2 (djvu OCR line 7304)): JN bhūmy-upaveśana v.2: riktā tithis are avoided; Hasta, the three Uttarās, Mṛgaśiras, Puṣya and others are commended. OCR-level reading, not checked against the page image (W).
- MUNDAN_CHUDAKARANA-P8-104 (Jyotirnibandha cūḍākaraṇa v.1 (Nārada) (djvu OCR line 7377)): JN quoting Nārada: caula in the 3rd or 5th year, or by family custom. OCR-level reading, not checked against the page image (W).
- MUNDAN_CHUDAKARANA-P8-105 (Jyotirnibandha cūḍākaraṇa v.2 (djvu OCR line 7378)): JN cūḍākaraṇa v.2: in the five months from Māgha (?), leaving out the waning Moon and Caitra, cruel weekdays, night, parva days, the twilight and the birth star (OCR partly garbled). OCR-level reading, not checked against the page image (W).
- MUNDAN_CHUDAKARANA-P8-106 (Jyotirnibandha cūla-niṣedha v.1-2 (djvu OCR line 7437)): JN cūla-niṣedha: no caula while the mother is pregnant (else the foetus is lost); also not in the 6th or 16th year or the year of marriage. OCR-level reading, not checked against the page image (W).
- MUNDAN_CHUDAKARANA-P8-107 (Jyotirnibandha cūḍākaraṇa v.8 (Bṛhaspati) (djvu OCR line 7387)): JN quoting Bṛhaspati: among the malefic weekdays, Sunday is good for brāhmaṇas, Tuesday for kṣatriyas and Saturday for śūdras. OCR-level reading, not checked against the page image (W).
- SHAVING-P8-023 (Jyotirnibandha kṣaura-niṣedha v.1 (djvu OCR line 7466)): JN kṣaura-niṣedha v.1: the husband of a pregnant wife should not bathe in the sea, cut nails and hair, and the like. OCR-level reading, not checked against the page image (W).
- SHAVING-P8-024 (Jyotirnibandha kṣaura-niṣedha v.3-4 (djvu OCR line 7468)): JN kṣaura-niṣedha v.3-4: occasional (naimittika) shaving is done even where prohibited: at the Gaṅgā, at Bhāskara-kṣetra, on the death of parents, at ādhāna and soma rites. OCR-level reading, not checked against the page image (W).
- VIDYARAMBHA-P8-044 (Jyotirnibandha akṣarārambha v.1 (Śrīdhara) (djvu OCR line 7502)): JN quoting Śrīdhara: the child begins letters in the fifth year when the Sun has gone north, after worshipping Sarasvatī and Vināyaka. OCR-level reading, not checked against the page image (W).
- VIDYARAMBHA-P8-045 (Jyotirnibandha akṣarārambha v.4 (Nṛsiṃha) (djvu OCR line 7507)): JN quoting Nṛsiṃha: akṣara-svīkṛti in the fifth year in uttarāyaṇa, avoiding the Kumbha solar month. OCR-level reading, not checked against the page image (W).
- VIDYARAMBHA-P8-046 (Jyotirnibandha akṣarārambha v.5 (Viśvāmitra) (djvu OCR line 7508)): JN quoting Viśvāmitra: vidyārambha in the fifth year when Janārdana is not asleep (outside cāturmāsya). OCR-level reading, not checked against the page image (W).
- UPANAYANA-P8-165 (Jyotirnibandha upanayana v.5 (Nārada) (djvu OCR line 7550)): JN quoting Nārada: brāhmaṇas in the 8th year from conception or birth; kṣatriyas in the 11th; vaiśyas (later). OCR-level reading, not checked against the page image (W).
- UPAKARMA-P8-068 (Jyotirnibandha upākaraṇa v.1 (djvu OCR line 7767)): JN upākaraṇa v.1: upākarma on the Śrāvaṇa full moon with Śravaṇa, or on the fifth with Hasta in that month. OCR-level reading, not checked against the page image (W).
- UPAKARMA-P8-069 (Jyotirnibandha upākaraṇa v.2 (djvu OCR line 7769)): JN upākaraṇa v.2: if the herbs have not appeared that month, it is done in Bhādrapada with Śravaṇa. OCR-level reading, not checked against the page image (W).
- KESHANTA-P8-019 (Jyotirnibandha keśānta v.1 (djvu OCR line 7844)): JN keśānta v.1: keśānta in the sixteenth year, in the stars and other limbs given for caula; without Jupiter strength, at the time given for the vow. OCR-level reading, not checked against the page image (W).
- SAMAVARTANA-P8-033 (Jyotirnibandha samāvartana v.3 (Nārada) (djvu OCR line 7846)): JN quoting Nārada: samāvartana in uttarāyaṇa with Venus and Jupiter visible. OCR-level reading, not checked against the page image (W).
- SAMAVARTANA-P8-034 (Jyotirnibandha samāvartana v.5 (djvu OCR line 7849)): JN samāvartana v.5: avoid pratipad, parva, riktā and amāvāsyā tithis, the eighth and a kṣaya day. OCR-level reading, not checked against the page image (W).
- JEWELLERY_WEARING-P8-017 (Jyotirnibandha maṇidhāraṇa v.1 (djvu OCR line 13026)): JN maṇidhāraṇa v.1: gems, pearls and the like are worn in the light, soft, fixed and movable stars, on Monday and Friday. OCR-level reading, not checked against the page image (W).
- JEWELLERY_WEARING-P8-018 (Jyotirnibandha alaṅkṛti v.1 (Bādarāyaṇa) (djvu OCR line 12296)): JN alaṅkṛti v.1, quoting Bādarāyaṇa: ornaments are put on in Hasta, Anurādhā, Puṣya, Revatī (?), Dhaniṣṭhā, Viśākhā (?) and the Uttarās, in a fixed lagna, on Monday (?), Wednesday or Thursday (OCR garbled). OCR-level reading, not checked against the page image (W).
- JEWELLERY_MANUFACTURE-P8-007 (Jyotirnibandha bhūṣaṇa-nirmāṇa v.1 (djvu OCR line 13021)): JN bhūṣaṇa-nirmāṇa v.1: ornaments are made in light, movable and soft stars (and one more class, OCR uncertain), on days other than riktā tithis and amāvāsyā. OCR-level reading, not checked against the page image (W).
- NEW_GRAIN_EATING-P8-011 (Jyotirnibandha navānna-bhojana v.1 (djvu OCR line 12960)): JN navānna-bhojana v.1: eating the new grain gives what is wished in the listed stars (Puṣya, Aśvinī, Revatī, the five from Hasta, others; OCR garbled) on benefic weekdays. OCR-level reading, not checked against the page image (W).
- BATH_AFTER_ILLNESS-P8-021 (Jyotirnibandha roga-mukti-snāna v.1 (djvu OCR line 12659)): JN roga-mukti-snāna v.1: Hasta (?), Puṣya, Jyeṣṭhā, Śravaṇa and Mṛgaśiras are good for the bath of one freed from illness. OCR-level reading, not checked against the page image (W).
- BATH_AFTER_ILLNESS-P8-022 (Jyotirnibandha roga-mukti-snāna v.2 (djvu OCR line 12661)): JN roga-mukti-snāna v.2: on Monday and Friday, in the fixed stars, Āśleṣā (?), Revatī and the others listed, the bath after illness is never taken (OCR garbled; cf. NS 6.45). OCR-level reading, not checked against the page image (W).
- BATH_AFTER_ILLNESS-P8-023 (Jyotirnibandha roga-mukti-snāna v.4 (djvu OCR line 12664)): JN roga-mukti-snāna v.4: pratipad, dvitīyā (?) … daśamī and trayodaśī, with good Moon and tārā, for the bath after illness. OCR-level reading, not checked against the page image (W).
- STARTING_MEDICINE-P8-013 (Jyotirnibandha auṣadha-grahaṇa v.2 (djvu OCR line 12644)): JN auṣadha-grahaṇa v.2: taking medicine is good in Mūla, Anurādhā, Dhaniṣṭhā, Puṣya, Punarvasu, Revatī and others, on Thursday, Friday, Monday and Wednesday (?). OCR-level reading, not checked against the page image (W).
- MEDICINE_PREPARATION-P8-006 (Jyotirnibandha auṣadha-niṣpādana v.1 (djvu OCR line 12638)): JN auṣadha-niṣpādana v.1: medicine is prepared on a weekday other than Saturday, in movable, light, soft or fixed stars, with Sun and benefics in kendras (OCR partly garbled). OCR-level reading, not checked against the page image (W).
- WELL_DIGGING-P8-014 (Jyotirnibandha vāpī-kūpa-ārambha v.1 (djvu OCR line 12412)): JN vāpī-kūpa v.1: digging step-wells, wells and tanks is good in Citrā, Svātī, Punarvasu, Mṛgaśiras, Mūla, Aśvinī, Rohiṇī, Hasta, Puṣya, Dhaniṣṭhā, Śatabhiṣaj, the Uttarās (?) and Revatī, with Śravaṇa, the Moon in Capricorn, Taurus or Aquarius, on a good day. OCR-level reading, not checked against the page image (W).
- WELL_DIGGING-P8-015 (Jyotirnibandha vāpī-kūpa v.5-7 (djvu OCR line 12419)): JN vāpī-kūpa v.5-7: a well in the east and the other directions gives prosperity, nourishment, loss of a son and so on in order; a well in the middle of the house site destroys wealth, so the middle is avoided. OCR-level reading, not checked against the page image (W).
- TREE_PLANTING-P8-012 (Jyotirnibandha vṛkṣa-ropa v.1 (djvu OCR line 12426)): JN vṛkṣa-ropa v.1: planting trees is commended in Hasta, Puṣya, Aśvinī, the fixed stars, Viśākhā, the soft stars, Mūla and Śatabhiṣaj. OCR-level reading, not checked against the page image (W).
- PLOUGHING-P8-018 (Jyotirnibandha kṛṣi v.1 (djvu OCR line 12432)): JN kṛṣi v.1: ploughing (pravartana of the plough) is commended in Maghā (?), Aśvinī, Puṣya, Hasta, Punarvasu, Rohiṇī, Revatī, the Uttarās, Mṛgaśiras, Viśākhā and others (OCR garbled). OCR-level reading, not checked against the page image (W).
- PLOUGHING-P8-019 (Jyotirnibandha kṛṣi v.3 (djvu OCR line 12436)): JN kṛṣi v.3: tṛtīyā, trayodaśī, saptamī, pañcamī and pratipad (?) are good for ploughing. OCR-level reading, not checked against the page image (W).
- SOWING-P8-014 (Jyotirnibandha bījopti v.1 (djvu OCR line 12482)): JN bījopti v.1: sowing in Rohiṇī, Revatī, Hasta, Puṣya, Anurādhā (?), the Uttarās and the others listed. OCR-level reading, not checked against the page image (W).
- HARVEST-P8-009 (Jyotirnibandha dhānya-chedana v.1 (djvu OCR line 12519)): JN dhānya-chedana v.1: reaping grain; all tithis except riktā are good. OCR-level reading, not checked against the page image (W).
- HARVEST-P8-010 (Jyotirnibandha dhānya-chedana v.2 (djvu OCR line 12520)): JN dhānya-chedana v.2: reaping in Revatī, Hasta, Mūla, Śravaṇa, Pūrvaphalgunī, Rohiṇī (?), Maghā (?) and the soft stars. OCR-level reading, not checked against the page image (W).
- GRAIN_STORAGE-P8-011 (Jyotirnibandha dhānya-saṃgraha v.1-2 (djvu OCR line 12526)): JN dhānya-saṃgraha v.1-2: gathering in the crop in Rohiṇī, the Uttarās, Puṣya, Bharaṇī, Jyeṣṭhā (?), Revatī, and the others listed, on Thursday, Friday or Monday (?), on non-riktā tithis. OCR-level reading, not checked against the page image (W).
- GRAIN_STORAGE-P8-012 (Jyotirnibandha dhānya-sthāpana v.1 (djvu OCR line 12547)): JN dhānya-sthāpana v.1: storing grain in Bharaṇī, Punarvasu, Maghā, Jyeṣṭhā and the Uttarās, in a Pisces lagna. OCR-level reading, not checked against the page image (W).
- BUSINESS_SHOP_OPENING-P8-013 (Jyotirnibandha paṇya-kraya-vikraya v.1 (djvu OCR line 12384)): JN paṇya-kraya-vikraya v.1: profit always comes from buying and selling in the listed stars (Mūla, Aśvinī, the Uttarās, Revatī, Śatabhiṣaj, Hasta, Anurādhā and others; OCR garbled). OCR-level reading, not checked against the page image (W).
- CONTRACTS-P8-002 (Jyotirnibandha sandhi v.1 (djvu OCR line 12398)): JN sandhi v.1: a treaty or alliance (sandhi) is made in the taitila karaṇa, in Pūrvaphalgunī, Puṣya and the others listed (OCR garbled). OCR-level reading, not checked against the page image (W).
- NEW_JOB-P8-009 (Jyotirnibandha sevā v.1 (djvu OCR line 12339)): JN sevā v.1: one should enter the service of a master in Rohiṇī, the Uttarās, Revatī, Dhaniṣṭhā and Śatabhiṣaj, at the rising of a good sign. OCR-level reading, not checked against the page image (W).
- DIKSHA-P8-011 (Jyotirnibandha dīkṣā v.1 (djvu OCR line 12364)): JN dīkṣā v.1: dīkṣā in soft, fixed, movable or light stars, and on the tithis of one's chosen deity. OCR-level reading, not checked against the page image (W).
- BOAT_BUILDING-P8-003 (Jyotirnibandha naukā v.1 (djvu OCR line 12758)): JN naukā v.1: building a boat (ghaṭana) in Pūrvaphalgunī, Śatabhiṣaj, Anurādhā, Aśvinī (?) and the others listed; launching it (cālana) in the stars that follow (OCR garbled). OCR-level reading, not checked against the page image (W).
- NEW_CLOTHES-P8-016 (Jyotirnibandha nakṣatra-prakaraṇa v.23 (djvu OCR line 3757)): JN nakṣatra-prakaraṇa v.23 (star probably Dhaniṣṭhā, OCR "वस्मे" for vasubhe, W): clothes, upanayana, shaving, pratiṣṭhā, travel and medicine. OCR-level reading, not checked against the page image (W).
- IDOL_PRATISHTHA-P8-026 (Jyotirnibandha sura-pratiṣṭhā v.1 (Nārada) (djvu OCR line 12089)): JN quoting Nārada: installing the gods (gīrvāṇa-sthāpana) in uttarāyaṇa, with Jupiter and Venus visible. OCR-level reading, not checked against the page image (W).
- IDOL_PRATISHTHA-P8-027 (Jyotirnibandha sura-pratiṣṭhā v.3-4 (Vasiṣṭha) (djvu OCR line 12091)): JN quoting Vasiṣṭha (= VS 40.2-3): pratiṣṭhā in Phālguna and Māgha gives wealth and health; Caitra brings great fear; the four months from Āṣāḍha destroy wife and offspring. OCR-level reading, not checked against the page image (W).
- IDOL_PRATISHTHA-P8-028 (Jyotirnibandha sura-pratiṣṭhā v.28 (Śrīpati) (djvu OCR line 12152)): JN quoting Śrīpati: Viṣṇu is installed in Rohiṇī, the Uttarās, Revatī, Śravaṇa, Hasta, Punarvasu, Anurādhā and others; v.28 continues with stars for other deities. OCR-level reading, not checked against the page image (W).
- BRIDE_ENTRY-P8-029 (Jyotirnibandha vadhū-praveśa v.2 (djvu OCR line 9699)): JN vadhū-praveśa v.2: the bride enters within sixteen days of the wedding, on an odd day; after that, in an odd month or year. OCR-level reading, not checked against the page image (W).
- BRIDE_ENTRY-P8-030 (Jyotirnibandha vadhū-praveśa v.3 (Bṛhannārada) (djvu OCR line 9700)): JN quoting Bṛhannārada: if the woman goes to the house in an even year or even month, she dies (OCR partly garbled). OCR-level reading, not checked against the page image (W).
- DVIRAGAMANA-P8-006 (Jyotirnibandha vadhū-praveśa v.2 (djvu OCR line 9699)): JN vadhū-praveśa v.2: after the first sixteen days, the (second) entry of the bride is in an odd month or an odd year. OCR-level reading, not checked against the page image (W).
- SAGAI_VAGDANA-P8-021 (Jyotirnibandha kanyā-varaṇa v.3 (djvu OCR line 8733)): JN kanyā-varaṇa v.3: the choosing of the bride is done when Jupiter is well placed (OCR garbled). OCR-level reading, not checked against the page image (W).
- VIVAH-P8-141 (Jyotirnibandha vivāha māsa-nirṇaya v.2 (Nārada) (djvu OCR line 8847)): JN quoting Nārada: Māgha, Phālguna, Vaiśākha and Jyeṣṭha are good for marriage; Kārttika and Mārgaśīrṣa middling; the rest are condemned. OCR-level reading, not checked against the page image (W).
- VIVAH-P8-142 (Jyotirnibandha vivāha māsa-nirṇaya v.6 (djvu OCR line 8852)): JN māsa-nirṇaya v.6: in Jyeṣṭha the marriage of two eldest children is not done; with only one eldest, some allow it. OCR-level reading, not checked against the page image (W).
- VIVAH-P8-143 (Jyotirnibandha vivāha tithi-śuddhi v.1 (Nārada) (djvu OCR line 8862)): JN quoting Nārada: avoid the last five days of the month, riktā tithis, the eighth, vyatīpāta and vaidhṛti. OCR-level reading, not checked against the page image (W).
- VIVAH-P8-144 (Jyotirnibandha vivāha v.4 (Garga) (djvu OCR line 8867)): JN quoting Garga: marriage in the first pāda of Maghā or Mūla, or the last of Revatī, destroys life. OCR-level reading, not checked against the page image (W).
- YAJNA_HAVAN-P8-009 (Jyotirnibandha agnyādhāna-prakaraṇa v.1 (djvu OCR line 9724)): JN agnyādhāna v.1: agnyādhāna is to be done at the time of marriage; some say at the time of the partition of inheritance (OCR garbled). OCR-level reading, not checked against the page image (W).
- BHOOMI_PUJAN_SHILANYAS-P8-029 (Jyotirnibandha vāstu-niveśa v.7 (Nārada) (djvu OCR line 10062)): JN quoting Nārada: the listed months, Śrāvaṇa (?), Phālguna, Kārttika and others, give sons, grandsons and wealth when house building is begun. OCR-level reading, not checked against the page image (W).
- BHOOMI_PUJAN_SHILANYAS-P8-030 (Jyotirnibandha vāstu-niveśa v.5 (Ratnamālā) (djvu OCR line 10058)): JN quoting Ratnamālā: building in Āṣāḍha, Caitra, Āśvina, Māgha (?), Jyeṣṭha and Bhādrapada is forbidden in the view of Yogeśvarācārya. OCR-level reading, not checked against the page image (W).
- VASTU_SHANTI-P8-014 (Jyotirnibandha vāstu-pūjā v.1 (djvu OCR line 10287)): JN vāstu-pūjā v.1: whoever enters a new house without performing the vāstu-pūjā suffers many diseases and troubles, so the pūjā comes before entry. OCR-level reading, not checked against the page image (W).
- ROYAL_CORONATION-P8-021 (Jyotirnibandha rājyābhiṣeka v.1-2 (djvu OCR line 10419)): JN rājyābhiṣeka v.2: consecration of a king in soft and fixed stars, excluding riktā tithis and cruel days, in a fixed lagna or one of increase. OCR-level reading, not checked against the page image (W).
- ROYAL_CORONATION-P8-022 (Jyotirnibandha rājyābhiṣeka v.1 (Vasiṣṭha) (djvu OCR line 10418)): JN quoting Vasiṣṭha: consecration of rulers when the lords of conception, birth and the running daśā, and the Sun, Moon, Mercury, Jupiter and Venus are strong (OCR garbled). OCR-level reading, not checked against the page image (W).
- TRAVEL-P8-071 (Jyotirnibandha yātrā v.22 (Garga) (djvu OCR line 10608)): JN quoting Garga: travel in all directions is good in Puṣya, Anurādhā, Hasta and Aśvinī; travel is beneficial in Hasta, Puṣya, Mṛgaśiras and Śravaṇa. OCR-level reading, not checked against the page image (W).
- DEBT_REPAYMENT-P8-005 (Jyotirnibandha dravyārpaṇa v.5 (djvu OCR line 12571)): JN dravyārpaṇa v.5: repaying a debt (ṛṇaccheda) on Tuesday; saving on Wednesday. OCR-level reading, not checked against the page image (W).
- DEBT_REPAYMENT-P8-006 (Jyotirnibandha dravyārpaṇa v.6 (djvu OCR line 12572)): JN dravyārpaṇa v.6: in the vṛddhi yoga, the debt is to be repaid (OCR partly garbled). OCR-level reading, not checked against the page image (W).
- LOANS-P8-005 (Jyotirnibandha dravyārpaṇa v.5 (djvu OCR line 12570)): JN dravyārpaṇa v.5: a loan should not be taken on Tuesday and should not be given on Wednesday (OCR "कणं भामेन", read as ṛṇaṃ bhaume na, W). OCR-level reading, not checked against the page image (W).
- LOANS-P8-006 (Jyotirnibandha dravyārpaṇa v.6 (djvu OCR line 12572)): JN dravyārpaṇa v.6: a debt taken in Hasta, on Sunday or at a saṅkrānti stays in the family. OCR-level reading, not checked against the page image (W).
- VIVAH-P8-145 (Shighrabodha 1.2 (djvu OCR line 611)): SB 1.2: Rohiṇī, the Uttarās, Revatī, Mūla, Svātī, Mṛgaśiras, Maghā, Anurādhā and Hasta are auspicious for marriage. OCR-level reading, not checked against the page image (W).
- VIVAH-P8-146 (Shighrabodha 1.3-4 (djvu OCR line 625)): SB 1.3-4: Māgha, Phālguna, Vaiśākha, Jyeṣṭha and Āṣāḍha (with its stated result) are the marriage months; others are excluded, though some allow Mārgaśīrṣa. OCR-level reading, not checked against the page image (W).
- VIVAH-P8-147 (Shighrabodha 1.5 (djvu OCR line 638)): SB 1.5 (faults avoided in all good works, marriage included): amāvāsyā, riktā tithis, vāra-velā, the birth star, gaṇḍānta and cruel weekdays. OCR-level reading, not checked against the page image (W).
- DVIRAGAMANA-P8-007 (Shighrabodha 2.2 (djvu OCR line 2351)): SB 2.2: dvirāgamana in an odd year, in Mārgaśīrṣa, Vaiśākha or Phālguna; lagna Virgo, Libra, Pisces, Sagittarius, Taurus or Capricorn (Hindi gloss). OCR-level reading, not checked against the page image (W).
- DVIRAGAMANA-P8-008 (Shighrabodha 2.3 (djvu OCR line 2355)): SB 2.3: all weekdays except Tuesday and Saturday are taken for dvirāgamana. OCR-level reading, not checked against the page image (W).
- DVIRAGAMANA-P8-009 (Shighrabodha 2.3 (djvu OCR line 2356)): SB 2.3: ṣaṣṭhī, the riktā tithis, dvādaśī and amāvāsyā are excluded. OCR-level reading, not checked against the page image (W).
- PUMSAVANA-P8-065 (Shighrabodha 2.4 (djvu OCR line 2368)): SB 2.4: puṃsavana in Ārdrā, Punarvasu, Puṣya, the two Bhādrapadās, Mṛgaśiras, Revatī, Śravaṇa, Hasta and the Mūla group, on Tuesday, Sunday or Thursday, on any tithi except riktā. OCR-level reading, not checked against the page image (W).
- PUMSAVANA-P8-066 (Shighrabodha 2.5 (djvu OCR line 2369)): SB 2.5: in the first three months of pregnancy (Hindi gloss: second or third), in a lagna other than a movable one. OCR-level reading, not checked against the page image (W).
- GARBHADHANA-P8-073 (Shighrabodha 2.6 (djvu OCR line 2394)): SB 2.6: garbhādhāna in Rohiṇī, Anurādhā, Dhaniṣṭhā, Svātī, Mṛgaśiras, Hasta, the Uttarās and Śatabhiṣaj, on good tithis. OCR-level reading, not checked against the page image (W).
- GARBHADHANA-P8-074 (Shighrabodha 2.7 (djvu OCR line 2396)): SB 2.7: with benefics in kendra or trikoṇa, one who wants a son goes to his wife on the even nights; the Hindi gloss leaves out the first four nights after menses. OCR-level reading, not checked against the page image (W).
- NAMKARANA-P8-100 (Shighrabodha 2.8 (djvu OCR line 2412)): SB 2.8: naming on the 11th or 12th day, in Punarvasu, Puṣya, the three from Hasta, Anurādhā, Jyeṣṭhā, Mṛgaśiras, Mūla, the Uttarās and Dhaniṣṭhā. OCR-level reading, not checked against the page image (W).
- NAMKARANA-P8-101 (Shighrabodha 2.9 (djvu OCR line 2416)): SB 2.9: otherwise in a good star and yoga, on Wednesday, Monday, Sunday or Thursday, in a fixed lagna. OCR-level reading, not checked against the page image (W).
- NISHKRAMANA-P8-027 (Shighrabodha 2.11 (djvu OCR line 2445)): SB 2.10-11: niṣkramaṇa in the third or fourth month, in the listed fifteen stars, in a Leo, Virgo, Libra or Aquarius lagna, on the travel tithis. OCR-level reading, not checked against the page image (W).
- NISHKRAMANA-P8-028 (Shighrabodha 2.11 (djvu OCR line 2447)): SB 2.11: the child is never taken out on Saturday or Tuesday. OCR-level reading, not checked against the page image (W).
- NEW_CLOTHES-P8-017 (Shighrabodha 2.14 (djvu OCR line 2477)): SB 2.14: a woman puts on new clothes on Friday, Wednesday or Thursday, in the five from Hasta, Aśvinī, Revatī and Dhaniṣṭhā; the gloss adds the rules for men. OCR-level reading, not checked against the page image (W).
- NEW_GRAIN_EATING-P8-012 (Shighrabodha 2.19 (djvu OCR line 2508)): SB 2.19: navānna-bhojana in the stars and lagnas given for clothes, with Sunday and Monday and the stars Śravaṇa and Mṛgaśiras added. OCR-level reading, not checked against the page image (W).
- ANNAPRASHANA-P8-062 (Shighrabodha 2.20 (djvu OCR line 2515)): SB 2.20: annaprāśana leaves out Ārdrā, the Pūrvās, Āśleṣā, Śatabhiṣaj and Bharaṇī, and the weekdays of Mars and Saturn. OCR-level reading, not checked against the page image (W).
- ANNAPRASHANA-P8-063 (Shighrabodha 2.21 (djvu OCR line 2516)): SB 2.21: dvādaśī, saptamī, the riktā tithis, parva days and the nandā tithis are excluded; the lagnas Pisces, Taurus, Virgo and Gemini are taken. OCR-level reading, not checked against the page image (W).
- ANNAPRASHANA-P8-064 (Shighrabodha 2.22 (djvu OCR line 2519)): SB 2.22: the sixth or eighth month for boys, the seventh or fifth for girls, in the bright fortnight, on a good yoga and with a good Moon. OCR-level reading, not checked against the page image (W).
- MUNDAN_CHUDAKARANA-P8-108 (Shighrabodha 2.23 (djvu OCR line 2530)): SB 2.23: cūḍākarma in Punarvasu, Puṣya, Jyeṣṭhā, Mṛgaśiras, Śravaṇa, Dhaniṣṭhā, the three from Hasta and Revatī, in the bright fortnight and uttarāyaṇa. OCR-level reading, not checked against the page image (W).
- MUNDAN_CHUDAKARANA-P8-109 (Shighrabodha 2.24 (djvu OCR line 2531)): SB 2.24: lagnas Taurus, Virgo, Sagittarius, Aquarius, Capricorn and Gemini, on benefic weekdays and in a good yoga. OCR-level reading, not checked against the page image (W).
- VIDYARAMBHA-P8-047 (Shighrabodha 2.25 (djvu OCR line 2549)): SB 2.25: vidyārambha in the three from Hasta, Punarvasu and Puṣya, the three from Śravaṇa, Mṛgaśiras, the five Pūrvā-group stars (?), Mūla and Revatī, on Wednesday, Sunday, Thursday and Friday. OCR-level reading, not checked against the page image (W).
- VIDYARAMBHA-P8-048 (Shighrabodha 2.26 (djvu OCR line 2553)): SB 2.26: ṣaṣṭhī, anadhyāya days, riktā, amāvāsyā and pratipad are especially avoided for vidyārambha. OCR-level reading, not checked against the page image (W).
- UPANAYANA-P8-166 (Shighrabodha 2.30 (djvu OCR line 2592)): SB 2.29-30: vratabandha on the 2nd, 3rd, 5th and 10th-12th tithis, on Sunday, Wednesday, Monday, Thursday or Friday, in the listed stars. OCR-level reading, not checked against the page image (W).
- UPANAYANA-P8-167 (Shighrabodha 2.31 (djvu OCR line 2595)): SB 2.31: lagnas Taurus, Sagittarius, Leo, Virgo and Gemini, in a good yoga, for brāhmaṇas, kṣatriyas and vaiśyas. OCR-level reading, not checked against the page image (W).
- KARNAVEDHA-P8-057 (Shighrabodha 2.33 (djvu OCR line 2618)): SB 2.33: karṇavedha in Śravaṇa and the two after it, Punarvasu and Puṣya, Anurādhā, the three from Hasta, the Uttarās, Pūrvaphalgunī, Rohiṇī and Mṛgaśiras, Mūla and Revatī, on benefic weekdays, in a dual lagna or Aquarius. OCR-level reading, not checked against the page image (W).
- KARNAVEDHA-P8-058 (Shighrabodha 2.34 (djvu OCR line 2621)): SB 2.34: avoid Caitra and Pauṣa, Hari's sleep (cāturmāsya) and even years. OCR-level reading, not checked against the page image (W).
- BHOOMI_PUJAN_SHILANYAS-P8-031 (Shighrabodha 2.35 (djvu OCR line 2634)): SB 2.35 (vāstukarma, the start of house building): Pūrvāṣāḍhā (?), Punarvasu and Puṣya, Rohiṇī and Mṛgaśiras, the Uttarās, the three from Hasta, Mūla and Revatī. OCR-level reading, not checked against the page image (W).
- BHOOMI_PUJAN_SHILANYAS-P8-032 (Shighrabodha 2.37 (djvu OCR line 2644)): SB 2.37: Śrāvaṇa, Vaiśākha, Kārttika, Phālguna and also Mārgaśīrṣa are commended for vāstukarma. OCR-level reading, not checked against the page image (W).
- BHOOMI_PUJAN_SHILANYAS-P8-033 (Shighrabodha 2.36 (djvu OCR line 2640)): SB 2.36: lagnas Leo, Virgo, Aquarius, Taurus, Gemini and Capricorn for vāstukarma. OCR-level reading, not checked against the page image (W).
- IDOL_PRATISHTHA-P8-029 (Shighrabodha 2.40 (djvu OCR line 2675)): SB 2.40: the deity image is installed in a fixed lagna in uttarāyaṇa. OCR-level reading, not checked against the page image (W).
- IDOL_PRATISHTHA-P8-030 (Shighrabodha 2.39 (djvu OCR line 2672)): SB 2.39: pratipad and the weekdays of Saturn and Mars are avoided for pratiṣṭhā. OCR-level reading, not checked against the page image (W).
- PLOUGHING-P8-020 (Shighrabodha 2.43 (djvu OCR line 2693)): SB 2.43 (hala-pravahaṇa): ploughing in the four from Anurādhā, Maghā, Punarvasu and Puṣya, Hasta, Svātī, Śravaṇa, Rohiṇī and Mṛgaśiras, Revatī and the Uttarās. OCR-level reading, not checked against the page image (W).
- PLOUGHING-P8-021 (Shighrabodha 2.44 (djvu OCR line 2696)): SB 2.44: the plough is yoked in a Taurus lagna (?); Sunday (?), Saturday and Tuesday are avoided. OCR-level reading, not checked against the page image (W).
- PLOUGHING-P8-022 (Shighrabodha 2.44 (djvu OCR line 2700)): SB 2.44: ṣaṣṭhī, riktā, dvādaśī and parva tithis are avoided for ploughing. OCR-level reading, not checked against the page image (W).
- TRAVEL-P8-072 (Shighrabodha 2.46 (djvu OCR line 2731)): SB 2.46: travel is good in the three from Anurādhā, Hasta, Mṛgaśiras, Aśvinī, Punarvasu and Puṣya, and Revatī; Ārdrā, Bharaṇī and Kṛttikā are condemned. OCR-level reading, not checked against the page image (W).
- TRAVEL-P8-073 (Shighrabodha 2.47 (djvu OCR line 2739)): SB 2.47: ṣaṣṭhī, riktā, dvādaśī, pūrṇimā and amāvāsyā are avoided for travel. OCR-level reading, not checked against the page image (W).
- TRAVEL-P8-074 (Shighrabodha 2.49 (djvu OCR line 2754)): SB 2.49 (diś-śūla): the east is avoided on Saturday and Monday, the south on Thursday, the west on Sunday and Friday, and the north on Wednesday and Tuesday. OCR-level reading, not checked against the page image (W).
- BUSINESS_SHOP_OPENING-P8-014 (Shighrabodha 2.75-76 (djvu OCR line 3064)): SB 2.75-76: buying and selling in Pūrvabhādrapadā, Puṣya, Anurādhā, Aśvinī, Śravaṇa, Hasta, Uttara, Mṛgaśiras, Svātī, Āśleṣā and Revatī, on Monday, Friday or Thursday, with a good omen. OCR-level reading, not checked against the page image (W).
- BRIDE_ENTRY-P8-031 (Shighrabodha 2.80 (djvu OCR line 3109)): SB 2.80: the bride's entry in the three from Hasta, Rohiṇī and Mṛgaśiras, Maghā, Puṣya, Dhaniṣṭhā, Śravaṇa, the Uttarās, Mūla, Anurādhā, Aśvinī and Revatī, in fixed lagnas. OCR-level reading, not checked against the page image (W).
- BATH_AFTER_ILLNESS-P8-024 (Shighrabodha 2.81 (djvu OCR line 3117)): SB 2.81: for the bath after illness, Āśleṣā (?), Svātī, Rohiṇī, Punarvasu, Revatī and the three Uttarās are excluded. OCR-level reading, not checked against the page image (W).
- BATH_AFTER_ILLNESS-P8-025 (Shighrabodha 2.82 (djvu OCR line 3118)): SB 2.82: the sick person bathes on a riktā tithi, in a movable lagna, on Sunday or Tuesday, followed by feeding brāhmaṇas. OCR-level reading, not checked against the page image (W).
- SHAVING-P8-025 (Shighrabodha 2.208 (djvu OCR line 4300)): SB 2.208 (kṣaura): Punarvasu and Puṣya, Śravaṇa and Dhaniṣṭhā, the three from Hasta, Revatī and Aśvinī, Jyeṣṭhā and Mṛgaśiras are taken for shaving. OCR-level reading, not checked against the page image (W).
- SHAVING-P8-026 (Shighrabodha 2.209 (djvu OCR line 4302)): SB 2.209: Maghā, Anurādhā, Rohiṇī, the Uttarās and Kṛttikā take life, as do Sunday, Tuesday and Saturday; all are avoided for shaving. OCR-level reading, not checked against the page image (W).
- SHAVING-P8-027 (Shighrabodha 2.210 (djvu OCR line 4303)): SB 2.210: riktā tithis, ṣaṣṭhī, aṣṭamī, amāvāsyā (candra-kṣaya) and the night are avoided for shaving. OCR-level reading, not checked against the page image (W).
- ROYAL_CORONATION-P8-023 (Shighrabodha 2.211 (djvu OCR line 4318)): SB 2.211: a king's consecration is in Revatī and Aśvinī, Puṣya, Rohiṇī, Mṛgaśiras, Anurādhā, Śravaṇa, the Uttarās and Jyeṣṭhā (?). OCR-level reading, not checked against the page image (W).
- TREE_PLANTING-P8-013 (Shighrabodha 2.212-213 (djvu OCR line 4331)): SB 2.212-213: in the tiryaṅmukha stars (with Punarvasu and the others listed), tree planting, trade, vehicles, machines, road building and travel succeed. OCR-level reading, not checked against the page image (W).
- WELL_DIGGING-P8-016 (Shighrabodha 2.214-215 (djvu OCR line 4342)): SB 2.214-215: in the adhomukha stars (the three Pūrvās, Maghā, Āśleṣā, Viśākhā, Kṛttikā, Bharaṇī, Mūla), work in the ground and the digging of pits succeed. OCR-level reading, not checked against the page image (W).
- STARTING_MEDICINE-P8-014 (Shighrabodha 2.218 (djvu OCR line 4373)): SB 2.218 (bhaiṣajya-sevana): taking medicine in Punarvasu and Puṣya, Revatī, Mṛgaśiras, Aśvinī, the three from Hasta, Mūla, the three from Śravaṇa and Anurādhā. OCR-level reading, not checked against the page image (W).
- STARTING_MEDICINE-P8-015 (Shighrabodha 2.219 (djvu OCR line 4374)): SB 2.219: on Monday, Friday or Thursday, with a good omen; lagnas Sagittarius, Pisces, Taurus and Libra. OCR-level reading, not checked against the page image (W).
- CATTLE_TRADE-P8-015 (Shighrabodha 2.223 (djvu OCR line 4398)): SB 2.223: buying and selling cattle in the Pūrvās (?), Anurādhā and Jyeṣṭhā, Mūla, Dhaniṣṭhā, Revatī, Hasta, Punarvasu and Puṣya. OCR-level reading, not checked against the page image (W).
- DIKSHA-P8-012 (Shighrabodha mantra-grahaṇa v.71-73 (djvu OCR line 6028)): SB mantra-grahaṇa: taking a mantra (dīkṣā) brings much suffering in Caitra; gain of jewels in Vaiśākha; death in Jyeṣṭha; loss of kin in Āṣāḍha; good in Śrāvaṇa; loss of offspring in Bhādrapada; happiness in Āśvina; wealth in Kārttika; good in Mārgaśīrṣa; loss of knowledge in Pauṣa; growth of intellect in Māgha; happiness in Phālguna. OCR-level reading, not checked against the page image (W).
- LEGAL_MATTERS-P8-005 (Shighrabodha 2.100 (djvu OCR line 3346)): SB 2.99-100 (vatsa-gati): in travel, a dispute (vivāda), a house door, meeting the king and war, the vatsa is not to be faced; the Hindi gloss names lawsuits (mukadamebājī) and royal audiences. OCR-level reading, not checked against the page image (W).
- NEW_GRAIN_EATING-P8-013 (Agnivesya Grhyasutra (local copy line 3715)): ĀgnGS: the rice first-fruits offering on the full moon of Āśvayuja or of Kārttika, or under Śatabhiṣaj. Sūtra number from the e-text is not checked against a printed edition (W).
- NEW_GRAIN_EATING-P8-014 (Agnivesya Grhyasutra (local copy line 3715)): ĀgnGS: rice āgrayaṇa in Āśvayuja or Kārttika. Sūtra number from the e-text is not checked against a printed edition (W).
- YAJNA_HAVAN-P8-011 (Agnivesya Grhyasutra (local copy line 6356)): ĀgnGS: the long-life homa is done on the birth nakṣatra, yearly, every six or four months, or monthly. Sūtra number from the e-text is not checked against a printed edition (W).
- SHAVING-P8-032 (Agnivesya Grhyasutra (local copy line 5263)): ĀgnGS: on the new or full moon, after shaving hair, beard, body hair and nails, he takes up the vow. Sūtra number from the e-text is not checked against a printed edition (W).
- YAJNA_HAVAN-P8-012 (Baudhayana Grhyasutra + Grhyasesasutra (local copy line 5466)): BaudhGŚS: the nakṣatra-homa is done yearly, six-monthly, four-monthly, seasonally or monthly on the child's birth nakṣatra. Sūtra number from the e-text is not checked against a printed edition (W).
- YAJNA_HAVAN-P8-013 (Baudhayana Grhyasutra + Grhyasesasutra (local copy line 4645)): BaudhGS: the parva rite of the gods: homas every half-month. Sūtra number from the e-text is not checked against a printed edition (W).
- SHAVING-P8-033 (Baudhayana Grhyasutra + Grhyasesasutra (local copy line 119)): BaudhGS: in the northern course, waxing fortnight, under an auspicious nakṣatra, he has hair and beard shaved before the rite. Sūtra number from the e-text is not checked against a printed edition (W).
- IDOL_PRATISHTHA-P8-031 (Baudhayana Grhyasutra + Grhyasesasutra (local copy line 7286)): BaudhGŚS: installation of a Viṣṇu image on the twelfth or eleventh tithi, or under Śroṇā (Śravaṇa), or other auspicious nakṣatras. Sūtra number from the e-text is not checked against a printed edition (W).
- IDOL_PRATISHTHA-P8-032 (Baudhayana Grhyasutra + Grhyasesasutra (local copy line 7286)): BaudhGŚS: Viṣṇu installation under Śroṇā or other auspicious nakṣatras. Sūtra number from the e-text is not checked against a printed edition (W).
- IDOL_PRATISHTHA-P8-033 (Baudhayana Grhyasutra + Grhyasesasutra (local copy line 7800)): BaudhGŚS: re-installation under the nakṣatras named before, in the bright fortnight, northern course, from spring onward. Sūtra number from the e-text is not checked against a printed edition (W).
- BHOOMI_PUJAN_SHILANYAS-P8-034 (Baudhayana Grhyasutra + Grhyasesasutra (local copy line 6309)): BaudhGŚS gṛhaśānti (house pacification) in the waxing fortnight; recorded as contextual for bhūmi-pūjana. Sūtra number from the e-text is not checked against a printed edition (W).
- KESHANTA-P8-020 (Baudhayana Grhyasutra + Grhyasesasutra (local copy line 2160)): BaudhGS: the godāna (keśānta, first shaving of the beard) in the sixteenth year. Sūtra number from the e-text is not checked against a printed edition (W).
- DIKSHA-P8-013 (Bharadvaja Grhyasutra (local copy line 4229)): BhārGS: the intermediate consecration (avāntaradīkṣā, a Vedic-study vow) is taken on a parva day, in the northern course, in the waxing fortnight, under an auspicious nakṣatra, in the afternoon. Sūtra number from the e-text is not checked against a printed edition (W).
- DIKSHA-P8-014 (Bharadvaja Grhyasutra (local copy line 4229)): BhārGS avāntaradīkṣā: same sūtra, ayana component. Sūtra number from the e-text is not checked against a printed edition (W).
- DIKSHA-P8-015 (Bharadvaja Grhyasutra (local copy line 4229)): BhārGS avāntaradīkṣā: same sūtra, paksha component. Sūtra number from the e-text is not checked against a printed edition (W).
- DIKSHA-P8-016 (Bharadvaja Grhyasutra (local copy line 4229)): BhārGS avāntaradīkṣā: same sūtra, time_of_day component. Sūtra number from the e-text is not checked against a printed edition (W).
- YAJNA_HAVAN-P8-014 (Gobhila Grhyasutra (local copy line 508)): GobhGS: three times are allowed for the full-moon offering: at the junction (sandhyā), when the moon has risen after sunset, or when it is high. Sūtra number from the e-text is not checked against a printed edition (W).
- KESHANTA-P8-021 (Hiranyakesi Grhyasutra (local copy line 1551)): HirGS: the godāna rite (keśānta), performed as laid down, in the sixteenth year. Sūtra number from the e-text is not checked against a printed edition (W).
- BHOOMI_PUJAN_SHILANYAS-P8-035 (Jaiminiya Grhyasutra (local copy line 602)): JaimGS (e-text reads ūtāv- for ṛtāv-) house rite in the waxing fortnight; contextual for bhūmi-pūjana. Sūtra number from the e-text is not checked against a printed edition (W).
- YAJNA_HAVAN-P8-015 (Kathaka (Laugaksi) Grhyasutra (local copy line 8150)): KāṭhGS: after the Āgrahāyaṇī full moon come three dark fortnights; on their eighth tithis the Aṣṭakā offerings are made. Sūtra number from the e-text is not checked against a printed edition (W).
- GARBHADHANA-P8-075 (Khadira Grhyasutra (local copy line 465)): KhādGS: in the fertile period (ṛtukāla) he touches her with his right hand (garbhādhāna rite). Sūtra number from the e-text is not checked against a printed edition (W).
- NEW_GRAIN_EATING-P8-015 (Manava Grhyasutra (local copy line 894)): MānGS: the first-fruits rite (āgrayaṇa) is done on a parva day: barley in spring, rice in autumn. Sūtra number from the e-text is not checked against a printed edition (W).
- NEW_GRAIN_EATING-P8-016 (Manava Grhyasutra (local copy line 894)): MānGS: āgrayaṇa on a parva day (new or full moon). Sūtra number from the e-text is not checked against a printed edition (W).
- WELL_DIGGING-P8-017 (Paraskara Grhyasutra (local copy line 4138)): PārGS pariśiṣṭa: consecration of step-wells, wells, tanks, gardens and temples in the northern course, waxing fortnight, on an auspicious day with good tithi, weekday, nakṣatra and karaṇa. Sūtra number from the e-text is not checked against a printed edition (W).
- WELL_DIGGING-P8-018 (Paraskara Grhyasutra (local copy line 4138)): PārGS pariśiṣṭa: well consecration in the waxing fortnight. Sūtra number from the e-text is not checked against a printed edition (W).
- TREE_PLANTING-P8-014 (Paraskara Grhyasutra (local copy line 4138)): PārGS pariśiṣṭa: consecration of gardens (ārāma) in the northern course, waxing fortnight, auspicious day. Sūtra number from the e-text is not checked against a printed edition (W).
- IDOL_PRATISHTHA-P8-034 (Paraskara Grhyasutra (local copy line 4138)): PārGS pariśiṣṭa: consecration of temples (devatāyatana) in the northern course, waxing fortnight, auspicious day. Sūtra number from the e-text is not checked against a printed edition (W).
- YAJNA_HAVAN-P8-016 (Sankhayana Grhyasutra (local copy line 71)): ŚāṅkhGS 1.3.2: in the morning, when the sun shines on the tops of the great trees, that is the time for the homa. Sūtra number from the e-text is not checked against a printed edition (W).
- VASTU_SHANTI-P8-015 (Vaikhanasa Grhyasutra (local copy line 323)): VaikhGS: the house-site offering (vāstusavana) is made in a new dwelling, and also after the impurity of birth or death has been passed in it. Sūtra number from the e-text is not checked against a printed edition (W).
- YAJNA_HAVAN-P8-017 (Vaikhanasa Grhyasutra (local copy line 408)): VaikhGS: the piṇḍa-pitṛyajña is offered on the new-moon day. Sūtra number from the e-text is not checked against a printed edition (W).
- YAJNA_HAVAN-P8-021 (Baudhāyana Śrautasūtra (local copy line 3644)): BaudhŚS (agnyādheya): one should set up the sacred fires under Kṛttikā. Sūtra number not checked against a printed edition (W).
- NEW_GRAIN_EATING-P8-020 (Baudhāyana Śrautasūtra (local copy line 5756)): BaudhŚS: the āgrayaṇa of rice is done in autumn (and of śyāmāka in the rains, of barley in spring). Sūtra number not checked against a printed edition (W).
- SHAVING-P8-038 (Baudhāyana Śrautasūtra (local copy line 84094)): BaudhŚS: optionally he has hair, beard, body hair and nails shaved on the parva days. Sūtra number not checked against a printed edition (W).
- GARBHADHANA-P8-078 (Baudhāyana Śrautasūtra (local copy line 84062)): BaudhŚS: (during a vow) he may approach his wife in her season (ṛtu) if he has no son yet. Sūtra number not checked against a printed edition (W).
- YAJNA_HAVAN-P8-022 (Hiraṇyakeśi Śrautasūtra (local copy line 5760)): HirŚS (agnyādheya): one who wishes to be foremost and to have Vedic lustre should set up the fires under Kṛttikā. Sūtra number not checked against a printed edition (W).
- NEW_GRAIN_EATING-P8-021 (Hiraṇyakeśi Śrautasūtra (local copy line 7978)): HirŚS: or he need not perform the āgrayaṇa-iṣṭi but offers with the new grain on the new- or full-moon day. Sūtra number not checked against a printed edition (W).
- ROYAL_CORONATION-P8-026 (Hiraṇyakeśi Śrautasūtra (local copy line 28390)): HirŚS (rājasūya): the consecrations for the Abhiṣecanīya (the royal consecration rite) begin on the Taiṣī (Pauṣa) full moon. Sūtra number not checked against a printed edition (W).
- ROYAL_CORONATION-P8-027 (Hiraṇyakeśi Śrautasūtra (local copy line 28390)): HirŚS (rājasūya): Abhiṣecanīya consecrations start in the month of Taiṣa (Pauṣa). Sūtra number not checked against a printed edition (W).
- DIKSHA-P8-022 (Hiraṇyakeśi Śrautasūtra (local copy line 28390)): HirŚS (rājasūya): the soma consecrations (dīkṣā) begin on the Taiṣī full moon. Sūtra number not checked against a printed edition (W).
- SHAVING-P8-039 (Hiraṇyakeśi Śrautasūtra (local copy line 11530)): HirŚS: on the parva day the sacrificer has his hair and beard shaved. Sūtra number not checked against a printed edition (W).
- NEW_GRAIN_EATING-P8-022 (Āpastamba Śrautasūtra (local copy line 17350)): ĀpŚS (āgrayaṇa): in the rains one offers with śyāmāka millet, in autumn with rice, in spring with barley, and bamboo seed in its season. Sūtra number not checked against a printed edition (W).
- SHAVING-P8-040 (Āpastamba Śrautasūtra (local copy line 8170)): ĀpŚS (darśapūrṇamāsa context): on the parva day he also has his hair and beard shaved. Sūtra number not checked against a printed edition (W).
- SHAVING-P8-041 (Mānava Śrautasūtra (local copy line 27444)): MānŚS: on the new-moon day the sacrificer, after having hair and beard shaved, (bathes and puts on new linen garments). Sūtra number not checked against a printed edition (W).
- SAMAVARTANA-P8-039 (SamskKaus, OCR line 2726): SK gloss: samāvartana in the eleven nakṣatras Puṣya, Punarvasu, Mṛga(śiras), Revatī, Hasta, Anurādhā, the three Uttarās, Rohiṇī and Śravaṇa. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- SAMAVARTANA-P8-040 (SamskKaus, OCR line 2726): SK gloss: on Monday, Sunday, Thursday, (Wednesday) and Friday (OCR garbled). OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- SAMAVARTANA-P8-041 (SamskKaus, OCR line 2726): SK verse: avoiding the riktā tithis, parvan days, the 8th and the pratipad. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- SAMAVARTANA-P8-042 (SamskKaus, OCR line 2726): SK verse: avoiding Aries, Scorpio and Leo as lagna. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- SAMAVARTANA-P8-043 (SamskKaus, OCR line 2726): SK gloss: on a day free of the fault of Jupiter or Venus being set (OCR गुरुशुक्रास्तादिदोषशून्य). OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- KESHANTA-P8-026 (SamskRatn, OCR line 2495): RM (godāna = keśānta): its time is settled as for caula; Śrīdhara: the planets, nakṣatra, weekday, aṃśa, varga and rising sign are examined as stated for caula. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- KESHANTA-P8-027 (SamskRatn, OCR line 2495): RM: the weekday for godāna (keśānta) is chosen as for caula. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- SHAVING-P8-046 (SamskRatn, OCR line 3247): RM quoting Caṇḍeśvara: in Mārgaśīrṣa, Māgha and Pauṣa, shaving (kṣaura), marriage and the vow are carefully avoided for an eldest son or daughter ("क्षीरं" is OCR for क्षौरं). Scope: eldest child only. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- DVIRAGAMANA-P8-012 (SamskRatn, OCR line 3896): RM (bride's entry): for a woman led by her husband there is no pratiśukra fault (Venus in front). Read here for the bride's later journey with her husband (Interp). OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- UPAKARMA-P8-075 (SamskRatn, OCR line 2119): RM: having done the first upākarma of the Veda on the Śrāvaṇa full moon. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- UPAKARMA-P8-076 (SamskRatn, OCR line 2119): RM: upākarma in Śrāvaṇa. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- PUMSAVANA-P8-070 (SamskGan, OCR line 4914): SG quoting the Pāraskara sūtra on puṃsavana: on the day the moon is joined with a male nakṣatra ("पुला" is OCR for पुंसा). OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- PUMSAVANA-P8-071 (SamskGan, OCR line 4914): SG quoting the Pāraskara sūtra: puṃsavana in the second or third month (of pregnancy), before the foetus quickens. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- PUMSAVANA-P8-072 (SamskGan, OCR line 4937): SG (puṃsavana commentary): the male nakṣatras are Tiṣya (Puṣya), Hasta, Punarvasu, Abhijit, Proṣṭhapadā, Anurādhā and Aśvinī. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- PUMSAVANA-P8-073 (SamskGan, OCR line 4937): SG quoting Jyotirnibandha: Hasta, Mūla, Śravaṇa, Punarvasu, Mṛgaśiras and Puṣya are the good nakṣatras for male-named rites (puṃsavana). OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- NISHKRAMANA-P8-031 (SamskGan, OCR line 6391): SG quoting Yama: perform the going-out (upaniṣkramaṇa) in the fourth month, counted in civil (sāvana) months. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- NISHKRAMANA-P8-032 (SamskGan, OCR line 6384): SG quoting Muhūrtasaṅgraha: or perform niṣkramaṇa at the time of annaprāśana (the sixth month, as SG explains). OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- NISHKRAMANA-P8-033 (SamskGan, OCR line 6391): SG quoting Rājamārtaṇḍa: niṣkramaṇa in the third month, in the fortnight when the moon waxes (śukla). OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- NISHKRAMANA-P8-034 (SamskGan, OCR line 6391): SG quoting Muhūrtasaṅgraha: the bright fortnight is good; the dark fortnight too, except its last three days. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- GARBHADHANA-P8-080 (SamskGan, OCR line 9440): SG garbhādhāna text: do it at night; (those born) if intercourse is by day are weak and short-lived, so it is avoided by day. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- CRADLING-P8-009 (SamskGan, OCR line 6366): SG quoting the Bhaviṣya Purāṇa: the mother or a woman of the family should put the child in the cradle in the mṛdu, dhruva or kṣipra nakṣatras (the gloss then lists them). OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- CRADLING-P8-010 (SamskGan, OCR line 6366): SG quoting the Bhaviṣya Purāṇa: on a holy day with the strength of the moon and the star. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- CRADLING-P8-011 (SamskGan, OCR line 6366): SG quoting the Bhaviṣya Purāṇa: with tārā-bala (and candra-bala). OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- SHAVING-P8-042 (SamskGan, OCR line 6819): SG quoting Vasiṣṭha (in the caula section): shaving on the 2nd, 3rd, 5th, 7th, 11th, 10th and 13th tithis. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- SHAVING-P8-043 (SamskGan, OCR line 6912): SG: in shaving avoid a śrāddha day, the pratipad and the riktā tithis (and bhadrā). OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- SHAVING-P8-044 (SamskGan, OCR line 6912): SG: in shaving avoid bhadrā (viṣṭi karaṇa). OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- SHAVING-P8-045 (SamskGan, OCR line 6912): SG: avoid shaving at night, at a (vyatī)pāta and on a vow day. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- SAMAVARTANA-P8-044 (SamskGan, OCR line 7985): SG samāvartana prayoga: do the samāvartana in the teacher's house at an auspicious time stated by jyotiṣa. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- KESHANTA-P8-028 (SamskGan, OCR line 7861): SG quoting another smṛti: godāna (keśānta) is done like the caula, in the sixteenth year. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- UPAKARMA-P8-074 (SamskGan, OCR line 9190): SG quoting Baudhāyana: having done the upākarma on the Śrāvaṇa or Āṣāḍha full moon (SG: for Taittirīyas). OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- UPAKARMA-P8-077 (SamskGan, OCR line 9190): SG quoting Baudhāyana: upākarma in Śrāvaṇa or Āṣāḍha. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- VEDARAMBHA-P8-039 (SamskGan, OCR line 3053): SG (section on the combustion/infancy/old age of Jupiter and Venus): vedārambha is listed among the acts to be put off while Venus is young or old or Jupiter is set. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- BHOOMI_PUJAN_SHILANYAS-P8-038 (SamskGan, OCR line 3053): SG (section on the combustion/infancy/old age of Jupiter and Venus): the start of a house (gṛhārambha) is listed among the acts to be put off while Venus is young or old or Jupiter is set. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- KESHANTA-P8-029 (SamskGan, OCR line 3053): SG (section on the combustion/infancy/old age of Jupiter and Venus): godāna (keśānta) is listed among the acts to be put off while Venus is young or old or Jupiter is set. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- SAMAVARTANA-P8-045 (SamskGan, OCR line 3053): SG (section on the combustion/infancy/old age of Jupiter and Venus): the snātaka rite (samāvartana) is listed among the acts to be put off while Venus is young or old or Jupiter is set. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- VASTU_SHANTI-P8-018 (SamskGan, OCR line 3053): SG (section on the combustion/infancy/old age of Jupiter and Venus): vāstu-karma is listed among the acts to be put off while Venus is young or old or Jupiter is set. Vāstu-karma is read as vāstu-śānti here (Interp). OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- YAJNA_HAVAN-P8-023 (SamskGan, OCR line 3053): SG (section on the combustion/infancy/old age of Jupiter and Venus): a great sacrifice (mahāyajña) is listed among the acts to be put off while Venus is young or old or Jupiter is set. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- UPAKARMA-P8-078 (SamskGan, OCR line 3053): SG (section on the combustion/infancy/old age of Jupiter and Venus): upākaraṇa is listed among the acts to be put off while Venus is young or old or Jupiter is set. OCR-level reading (archive.org OCR search text; not checked against the page image): W.
- GARBHADHANA-P8-088 (NirS (NSP 1901), OCR line 12676): NirS: garbhādhāna is done even in an intercalary (mala) month. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- GARBHADHANA-P8-089 (NirS (NSP 1901), OCR line 12676): NirS: garbhādhāna is done even while Venus (or Jupiter) is set. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SIMANTONNAYANA-P8-051 (NirS (NSP 1901), OCR line 12677): NirS: (Bhṛgu) in sīmanta, the season rite and birth rites the fault of Jupiter or Venus being set does not apply. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SIMANTONNAYANA-P8-052 (NirS (NSP 1901), OCR line 12787): NirS: (Baijavāpa) sīmanta in the 4th, 5th or 6th month (of pregnancy). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SIMANTONNAYANA-P8-053 (NirS (NSP 1901), OCR line 12793): NirS: (Nārada) sīmanta on a day that is not riktā or parvan. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SIMANTONNAYANA-P8-054 (NirS (NSP 1901), OCR line 12794): NirS: (Kālavidhāna) for sīmanta: Tiṣya (Puṣya), Hasta, Aditi (Punarvasu), Hari (Śravaṇa), Śaśi (Mṛgaśiras) ... (rest garbled in OCR). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NAMKARANA-P8-102 (NirS (NSP 1901), OCR line 13272): NirS: (Gṛhyapariśiṣṭa) naming after ten nights from birth have passed, or at a hundred nights, or at a year. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NAMKARANA-P8-103 (NirS (NSP 1901), OCR line 13273): NirS: (Garga) not on the new moon, a saṃkrānti, viṣṭi etc., even when the proper time has come. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- CRADLING-P8-014 (NirS (NSP 1901), OCR line 13305): NirS: putting in the cradle (āndolā-śayana): the 12th day is good for a boy, the 13th for a girl; the nakṣatra need not be examined. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-061 (NirS (NSP 1901), OCR line 13309): NirS: ears are pierced in the 6th, 7th or 8th month. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-062 (NirS (NSP 1901), OCR line 13310): NirS: or on the 12th or 16th day. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-063 (NirS (NSP 1901), OCR line 13311): NirS: the birth month is avoided for karṇavedha. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-110 (NirS (NSP 1901), OCR line 13484): NirS: (Bṛhaspati) caula in the child's 3rd year (or 5th, 7th). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-111 (NirS (NSP 1901), OCR line 13488): NirS: with the sun in uttarāyaṇa, especially in the northern hemisphere. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-112 (NirS (NSP 1901), OCR line 13488): NirS: the bright fortnight is auspicious (the dark fortnight except its last third). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-113 (NirS (NSP 1901), OCR line 13503): NirS: (Vasiṣṭha) the days of the Sun, Mars and Saturn are condemned for shaving; the others are effective. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-114 (NirS (NSP 1901), OCR line 13506): NirS: (Bṛhaspati) Śravaṇa, Revatī, Dhaniṣṭhā, Punarvasu, Puṣya, Mṛgaśiras and Citrā are best for the first shaving. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-115 (NirS (NSP 1901), OCR line 13511): NirS: (Vṛddha-Gārgya) if the mother is pregnant at the son's cūḍā (he dies by a weapon), so the shaving is avoided (exceptions follow). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-171 (NirS (NSP 1901), OCR line 13618): NirS: upanayana in the 8th year from conception or birth, or the 5th or 7th. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-172 (NirS (NSP 1901), OCR line 13734): NirS: (Bṛhaspati) the three Uttarās, Rohiṇī, Hasta ... (the verse continues on the next OCR line) are best for upanayana. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-173 (NirS (NSP 1901), OCR line 13744): NirS: (Nārada) Thursday, Friday and Wednesday are good for the vow (upanayana); Monday and Sunday middling. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-174 (NirS (NSP 1901), OCR line 13719): NirS: (Garga) after an earthquake, a comet, meteors and such portents, (the upanayana is put off) for ten days. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VEDARAMBHA-P8-042 (NirS (NSP 1901), OCR line 13753): NirS: (Jyotirnibandha) if an anadhyāya falls after the nāndī-śrāddha, the upanayana is done but vedārambha is not. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KESHANTA-P8-033 (NirS (NSP 1901), OCR line 14095): NirS: (Śrīdhara) for the vratas including godāna (keśānta) the tithi, nakṣatra, weekday, aṃśa, varga and rising sign are examined as for caula. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- BRIDE_ENTRY-P8-036 (NirS (NSP 1901), OCR line 15578): NirS: (Jayatuṅga) the bride's entry in Mārgaśīrṣa, Māgha, Mādhava (Vaiśākha) and Jyeṣṭha. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- BRIDE_ENTRY-P8-037 (NirS (NSP 1901), OCR line 15580): NirS: (Nārada) counting from the wedding day, the bride's entry on the 6th, 8th or 10th day, an even day, brings prosperity. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- BRIDE_ENTRY-P8-038 (NirS (NSP 1901), OCR line 15596): NirS: (Vyavahāratattva) Revatī, Hasta, Śravaṇa and the next of each, the three from Hasta, Mūla, Maghā, the Uttarās, Puṣya, Anurādhā. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- BRIDE_ENTRY-P8-039 (NirS (NSP 1901), OCR line 15597): NirS: on a non-riktā tithi and on a day not of the Sun or Mars. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- BRIDE_ENTRY-P8-040 (NirS (NSP 1901), OCR line 15590): NirS: (Lalla) when the new bride goes to the house there is no examination of pratiśukra (Venus in front). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- DVIRAGAMANA-P8-015 (NirS (NSP 1901), OCR line 15600): NirS: dvirāgamana in Māgha, Phālguna or Vaiśākha. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- DVIRAGAMANA-P8-016 (NirS (NSP 1901), OCR line 15600): NirS: in the bright fortnight, on an auspicious day. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- DVIRAGAMANA-P8-017 (NirS (NSP 1901), OCR line 15594): NirS: (Jyotiḥprakāśa) the fault of Venus in front (bride's widowhood) applies only to the dvirāgamana. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPAKARMA-P8-081 (NirS (NSP 1901), OCR line 8014): NirS: upākarma is done even while Venus is set (the very first one is not). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPAKARMA-P8-082 (NirS (NSP 1901), OCR line 8021): NirS: it is not done in an intercalary month. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPAKARMA-P8-083 (NirS (NSP 1901), OCR line 8026): NirS: it is done in the afternoon (for Sāmagas the forenoon, as discussed). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NEW_GRAIN_EATING-P8-027 (NirS (NSP 1901), OCR line 17432): NirS: new rice is not eaten on a Thursday or Tuesday or on a riktā tithi. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NEW_GRAIN_EATING-P8-028 (NirS (NSP 1901), OCR line 17432): NirS: not on a riktā tithi. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NEW_GRAIN_EATING-P8-029 (NirS (NSP 1901), OCR line 17433): NirS: new grain is praised in the bright fortnight (so not the dark, say the Gauḍas). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NEW_GRAIN_EATING-P8-030 (NirS (NSP 1901), OCR line 16872): NirS: (Śrīpati) Revatī, Śravaṇa, Punarvasu, Hasta, Rohiṇī and the next of each for new grain. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SHAVING-P8-049 (NirS (NSP 1901), OCR line 14881): NirS: (Śaunaka) while Jupiter or Venus is set (and in vyatīpāta, adhimāsa etc.) shaving is carefully avoided. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- TRAVEL-P8-075 (NirS (NSP 1901), OCR line 14880): NirS: (Śaunaka) while Jupiter or Venus is set, marriage, vows, journeys etc. are avoided. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SHAVING-P8-050 (NirS (NSP 1901), OCR line 16811): NirS: (Śrīpati) shaving in Puṣya, Revatī, Aśvinī, Mṛgaśiras, Jyeṣṭhā, the three from Hasta, Punarvasu and the three from Śravaṇa. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SHAVING-P8-051 (NirS (NSP 1901), OCR line 16811): NirS: avoiding Tuesday, Sunday and Saturday. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SHAVING-P8-052 (NirS (NSP 1901), OCR line 16813): NirS: not at night or at the twilights. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SHAVING-P8-053 (NirS (NSP 1901), OCR line 16854): NirS: no shaving in the birth month or on the birth nakṣatra. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SHAVING-P8-054 (NirS (NSP 1901), OCR line 16855): NirS: (Bṛhaspati) for those in royal service there is no examination of time for cutting beard, hair and nails. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- PLOUGHING-P8-027 (NirS (NSP 1901), OCR line 16701): NirS: (Rājamārtaṇḍa) in the Uttarās, Revatī, Śravaṇa, Maghā, Mūla, Anurādhā, Aśvinī, Rohiṇī, Hasta, Viśākhā, Puṣya ... the ploughman, after offering to the lord of the field, ploughs. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NEW_CLOTHES-P8-023 (NirS (NSP 1901), OCR line 16712): NirS: (Śrīpati) new clothes in Rohiṇī, the five from Hasta, Aśvinī, the Uttarās, Punarvasu, Puṣya, Revatī and Dhaniṣṭhā. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NEW_CLOTHES-P8-024 (NirS (NSP 1901), OCR line 16714): NirS: (Śrīpati) new clothes on Saturday bring dirt (the weekday fruits are given). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- JEWELLERY_WEARING-P8-023 (NirS (NSP 1901), OCR line 16733): NirS: (Jyotirnibandha) wearing gold etc. in Hasta, Anurādhā, Mṛga, Revatī, Dhaniṣṭhā, Citrā, the Uttarās, Punarvasu and Rohiṇī, in a fixed lagna. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NEW_JOB-P8-014 (NirS (NSP 1901), OCR line 16749): NirS: (Caṇḍeśvara) enter a master's service in Rohiṇī, the Uttarās, Revatī, Dhaniṣṭhā or Śatabhiṣaj, on a good weekday. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- BUSINESS_SHOP_OPENING-P8-020 (NirS (NSP 1901), OCR line 16774): NirS: buying and selling in the listed nakṣatras always brings profit (trade, read here for business: Interp). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- CATTLE_TRADE-P8-020 (NirS (NSP 1901), OCR line 16793): NirS: (Caṇḍeśvara) buying animals is best in Hasta, Mūla, Viśākhā, Revatī, Śravaṇa, Anurādhā and Śatabhiṣaj. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- GRIHA_PRAVESH_OLD-P8-013 (NirS (NSP 1901), OCR line 17068): NirS: (Vṛddha-Gārgya) enter the house avoiding Sunday and Tuesday, the nine bad yogas and riktā tithis. The source does not separate new and old houses (contextual, Interp). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- DIKSHA-P8-025 (NirS (NSP 1901), OCR line 5138): NirS: (Kālottara) for mantra-dīkṣā no time equals a solar eclipse; no month, tithi or weekday checks are needed then. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- DIKSHA-P8-026 (NirS (NSP 1901), OCR line 11088): NirS: dīkṣā taken in Kārttika frees men from rebirth. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- CHHATHI_SHASHTHI_PUJA-P8-010 (NirS (NSP 1901), OCR line 13162): NirS: (Mārkaṇḍeya) the sixth night (after birth) is specially guarded, with a vigil and offerings to the Janmadā goddesses. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- CHHATHI_SHASHTHI_PUJA-P8-011 (NirS (NSP 1901), OCR line 13162): NirS: the rite is at night (a night vigil). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- YAJNA_HAVAN-P8-031 (DhS (NSP, DLI OCR), OCR line 3043): DhS: the (śrauta) fire-setting (ādhāna) is on a parvan and under the stated nakṣatra. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- YAJNA_HAVAN-P8-032 (DhS (NSP, DLI OCR), OCR line 3046): DhS: the coincidence of spring, the parvan and the stated nakṣatra is best; without the season, middling; parvan or nakṣatra alone, lowest. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- YAJNA_HAVAN-P8-033 (DhS (NSP, DLI OCR), OCR line 3047): DhS: the nakṣatras (Āśvalāyana) are Kṛttikā, Rohiṇī, Viśākhā, the Phalgunīs, Mṛgaśiras and Uttarabhādrapadā. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPAKARMA-P8-084 (DhS (NSP, DLI OCR), OCR line 3867): DhS: for Ṛgvedins three times: Śravaṇa nakṣatra in the bright half of Śrāvaṇa, the 5th, or Hasta; Śravaṇa is the main one. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPAKARMA-P8-085 (DhS (NSP, DLI OCR), OCR line 3867): DhS: in Śrāvaṇa, bright fortnight. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- CRADLING-P8-015 (DhS (NSP, DLI OCR), OCR line 7384): DhS: cradling on the 12th day for a boy, the 13th for a girl, without examining the nakṣatra. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- CRADLING-P8-016 (DhS (NSP, DLI OCR), OCR line 7386): DhS: on another day: the Uttarās, Rohiṇī, Hasta, Aśvinī, Puṣya, Revatī, Anurādhā, Mṛga, Citrā, Punarvasu, Śravaṇa and Svāti, on a good weekday, a non-riktā tithi, with moon- and star-strength. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- CRADLING-P8-017 (DhS (NSP, DLI OCR), OCR line 7386): DhS: on a tithi other than riktā. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- CRADLING-P8-018 (DhS (NSP, DLI OCR), OCR line 7386): DhS: with candra- and tārā-bala. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NISHKRAMANA-P8-035 (DhS (NSP, DLI OCR), OCR line 7401): DhS: niṣkramaṇa in the 4th month or at the time of annaprāśana (sun-viewing in the 3rd). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NISHKRAMANA-P8-036 (DhS (NSP, DLI OCR), OCR line 7401): DhS: the bright fortnight is good, the dark one except its last three days. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NISHKRAMANA-P8-037 (DhS (NSP, DLI OCR), OCR line 7402): DhS: riktā, the 6th, the 8th, the new moon and the 12th are avoided. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NISHKRAMANA-P8-038 (DhS (NSP, DLI OCR), OCR line 7402): DhS: Thursday, Friday and Wednesday are good. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NISHKRAMANA-P8-039 (DhS (NSP, DLI OCR), OCR line 7403): DhS: Aśvinī, Rohiṇī, Mṛga, Puṣya, the Uttarās, Hasta, Dhaniṣṭhā, Śravaṇa, Revatī, Punarvasu and Anurādhā are praised. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPAVESHANA-P8-012 (DhS (NSP, DLI OCR), OCR line 7405): DhS: sitting on the ground (upaveśana) in the 5th month, on the tithis etc. given for niṣkramaṇa, when Mars is strong. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPAVESHANA-P8-013 (DhS (NSP, DLI OCR), OCR line 7405): DhS: on the tithis (and nakṣatras, weekdays) stated for niṣkramaṇa. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- ANNAPRASHANA-P8-065 (DhS (NSP, DLI OCR), OCR line 7406): DhS: for a boy annaprāśana in the 6th, 8th, 10th or 12th month or at a full year; for girls the 5th, 7th or 9th. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- ANNAPRASHANA-P8-066 (DhS (NSP, DLI OCR), OCR line 7408): DhS: the 2nd, 3rd, 5th, 7th, 13th and 10th tithis are good. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- ANNAPRASHANA-P8-067 (DhS (NSP, DLI OCR), OCR line 7408): DhS: Wednesday, Friday and Thursday are good; Sunday and Monday per some. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- ANNAPRASHANA-P8-068 (DhS (NSP, DLI OCR), OCR line 7409): DhS: Aśvinī, Rohiṇī, Mṛga, Punarvasu, Puṣya, the Uttarās, Hasta, Citrā, Svāti, Anurādhā, Śravaṇa, Dhaniṣṭhā, Śatabhiṣaj and Revatī. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- ANNAPRASHANA-P8-069 (DhS (NSP, DLI OCR), OCR line 7410): DhS: bhadrā, vaidhṛti, vyatīpāta, gaṇḍa, atigaṇḍa, vajra, śūla and parigha are avoided. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- ANNAPRASHANA-P8-070 (DhS (NSP, DLI OCR), OCR line 7417): DhS: for the rites up to annaprāśana, mala-māsa and Jupiter/Venus combustion are no fault, but only when a clean time is impossible (so with a 6th-month fault, use the 8th month). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NISHKRAMANA-P8-040 (DhS (NSP, DLI OCR), OCR line 7417): DhS: for the rites up to annaprāśana (incl. niṣkramaṇa), combustion is no fault only if a clean time is impossible. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-064 (DhS (NSP, DLI OCR), OCR line 7421): DhS: ear-piercing on the 10th, 12th or 16th day (or the 6th, 7th, 8th month or odd years). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-065 (DhS (NSP, DLI OCR), OCR line 7423): DhS: from the 3rd year on, in Kārttika, Pauṣa, Caitra or Phālguna. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-066 (DhS (NSP, DLI OCR), OCR line 7424): DhS: the bright fortnight is good; the birth month is forbidden. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-067 (DhS (NSP, DLI OCR), OCR line 7424): DhS: avoid ear-piercing in bhadrā and during Viṣṇu's sleep (cāturmāsya). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-068 (DhS (NSP, DLI OCR), OCR line 7426): DhS: the 2nd, 10th, 6th, 7th, 13th, 12th, 5th and 3rd tithis are praised for ear-piercing. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-069 (DhS (NSP, DLI OCR), OCR line 7427): DhS: Puṣya, Punarvasu, Mṛga, the Uttarās, Hasta, Citrā, Aśvinī, Śravaṇa, Revatī, Dhaniṣṭhā. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-070 (DhS (NSP, DLI OCR), OCR line 7427): DhS: Wednesday, Thursday and Friday are good (the previous OCR line ends with चन्द्र, i.e. Monday is listed too). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIDYARAMBHA-P8-051 (DhS (NSP, DLI OCR), OCR line 7528): DhS: beginning letters in the 5th year. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIDYARAMBHA-P8-052 (DhS (NSP, DLI OCR), OCR line 7528): DhS: in uttarāyaṇa; the sun in Kumbha is avoided. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIDYARAMBHA-P8-053 (DhS (NSP, DLI OCR), OCR line 7529): DhS: bright fortnight; dark except its last three days. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIDYARAMBHA-P8-054 (DhS (NSP, DLI OCR), OCR line 7529): DhS: the 2nd, 3rd, 5th, 10th, 11th, 12th and 13th are best. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIDYARAMBHA-P8-055 (DhS (NSP, DLI OCR), OCR line 7531): DhS: Aśvinī, Mṛga, Ārdrā, Punarvasu, Puṣya, Hasta, Citrā, Svāti, Anurādhā, Śravaṇa, Dhaniṣṭhā, Śatabhiṣaj, Revatī; weekdays other than (Tuesday and Saturday) are good. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-175 (DhS (NSP, DLI OCR), OCR line 7558): DhS: for a brāhmaṇa in the 5th or 8th year from conception or birth. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-176 (DhS (NSP, DLI OCR), OCR line 7573): DhS: for brāhmaṇa and kṣatriya the girdle-tying in uttarāyaṇa (for a vaiśya even dakṣiṇāyana). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-177 (DhS (NSP, DLI OCR), OCR line 7574): DhS: a brāhmaṇa in spring, a kṣatriya in summer, a vaiśya in autumn. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-178 (DhS (NSP, DLI OCR), OCR line 7574): DhS: the five months from Māgha to Śukra (Jyeṣṭha) are common to all. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KESHANTA-P8-034 (DhS (NSP, DLI OCR), OCR line 8124): DhS: the four vratas (mahānāmnī, mahāvrata, upaniṣad, godāna) are done in order from the 13th year, in uttarāyaṇa, on the tithis, nakṣatras and weekdays stated for caula. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KESHANTA-P8-035 (DhS (NSP, DLI OCR), OCR line 8124): DhS: godāna on the caula nakṣatras (cross-reference). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIVAH-P8-148 (DhS (NSP, DLI OCR), OCR line 9609): DhS: Māgha, Phālguna, Vaiśākha and Jyeṣṭha are good for marriage (Mārgaśīrṣa per some). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SAGAI_VAGDANA-P8-022 (DhS (NSP, DLI OCR), OCR line 9784): DhS: on a day with the marriage nakṣatra etc., the groom's father goes to the girl's house (for the vāgdāna). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- BRIDE_ENTRY-P8-041 (DhS (NSP, DLI OCR), OCR line 10070): DhS: within 16 days of the wedding, on even days, or the 5th, 7th, 9th days. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- BRIDE_ENTRY-P8-042 (DhS (NSP, DLI OCR), OCR line 10073): DhS: within the 16 days, even without nakṣatra, tithi and moon strength, and even with Jupiter/Venus set, there is no fault. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- BRIDE_ENTRY-P8-043 (DhS (NSP, DLI OCR), OCR line 10074): DhS: (but) vyatīpāta, kṣaya-tithi, eclipse, vaidhṛti, new moon, saṃkrānti, viṣṭi are avoided even at the due time. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- BRIDE_ENTRY-P8-044 (DhS (NSP, DLI OCR), OCR line 10078): DhS: after the 16 days: Aśvinī, Rohiṇī, Mṛga, Puṣya, Maghā, the Uttarās, Hasta, Citrā, Svāti, Anurādhā, Mūla, Śravaṇa, Dhaniṣṭhā, Revatī. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- BRIDE_ENTRY-P8-045 (DhS (NSP, DLI OCR), OCR line 10079): DhS: after a month: Mārgaśīrṣa, Māgha, Phālguna, Vaiśākha, Jyeṣṭha. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- BRIDE_ENTRY-P8-046 (DhS (NSP, DLI OCR), OCR line 10079): DhS: the 4th, 9th, 14th and others are avoided (tithis other than these good). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- DVIRAGAMANA-P8-018 (DhS (NSP, DLI OCR), OCR line 10082): DhS: Māgha, Phālguna, Vaiśākha. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- DVIRAGAMANA-P8-019 (DhS (NSP, DLI OCR), OCR line 10082): DhS: bright fortnight. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- DVIRAGAMANA-P8-020 (DhS (NSP, DLI OCR), OCR line 10089): DhS: on Monday, Wednesday, Thursday, Friday, without Jupiter/Venus combustion, in a fixed lagna. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- DVIRAGAMANA-P8-021 (DhS (NSP, DLI OCR), OCR line 10088): DhS: Aśvinī, Rohiṇī, Punarvasu, Puṣya, the Uttarās, Anurādhā, Jyeṣṭhā, Hasta, Svāti, Citrā, Śravaṇa, Śatabhiṣaj. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- DVIRAGAMANA-P8-022 (DhS (NSP, DLI OCR), OCR line 10090): DhS: in dvirāgamana avoid the adhimāsa, the months of Viṣṇu's sleep, even years and pratiśukra. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- WELL_DIGGING-P8-024 (DhS (NSP, DLI OCR), OCR line 11445): DhS: dedication of wells and tanks in uttarāyaṇa, in the six months from Māgha, bright fortnight. Dedication, not digging (contextual). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- WELL_DIGGING-P8-025 (DhS (NSP, DLI OCR), OCR line 11449): DhS: the dedication of water is good under the listed nakṣatras and tithis and on Wednesday, Thursday, Friday and Monday. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- WELL_DIGGING-P8-026 (DhS (NSP, DLI OCR), OCR line 11447): DhS: it is avoided in the four months of Viṣṇu's sleep and while Venus is set. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- TREE_PLANTING-P8-019 (DhS (NSP, DLI OCR), OCR line 11454): DhS: planting trees in Aśvinī, Rohiṇī, Mṛga, Puṣya, Maghā, the Uttarās, Hasta, Citrā, Viśākhā, Anurādhā, Mūla, Śatabhiṣaj and Revatī on good tithis and weekdays. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- IDOL_PRATISHTHA-P8-040 (DhS (NSP, DLI OCR), OCR line 11458): DhS: installation of all gods in Vaiśākha, Jyeṣṭha, Phālguna (and Caitra, Māgha as options). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- IDOL_PRATISHTHA-P8-041 (DhS (NSP, DLI OCR), OCR line 11459): DhS: good in uttarāyaṇa, condemned in dakṣiṇāyana (some goddesses excepted). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- GARBHADHANA-P8-090 (VMS (Chowkhamba, archive.org OCR), OCR line 1295): VMS: sixteen nights from the onset of menses are the season; approach on the even nights. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- GARBHADHANA-P8-091 (VMS (Chowkhamba, archive.org OCR), OCR line 1575): VMS: for niṣeka the remaining tithis are good (after excluding those just listed: the 6th, 15th, 4th, 14th, 8th etc.). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- GARBHADHANA-P8-092 (VMS (Chowkhamba, archive.org OCR), OCR line 1576): VMS: the weekdays of the Moon, Jupiter, Venus and Mercury (gloss follows). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- GARBHADHANA-P8-093 (VMS (Chowkhamba, archive.org OCR), OCR line 1581): VMS: Śravaṇa, Rohiṇī, Hasta, Anurādhā, Svāti, Revatī, Mūla, the Uttarās and Śatabhiṣaj are revered for niṣeka; six are middling; the rest fruitless. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- PUMSAVANA-P8-074 (VMS (Chowkhamba, archive.org OCR), OCR line 1909): VMS: puṃsavana in the 3rd month (in the 4th if the pregnancy is not yet evident). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- PUMSAVANA-P8-075 (VMS (Chowkhamba, archive.org OCR), OCR line 1970): VMS: puṃsavana (and anavalobhana) in the bright fortnight, on a day the moon is joined with a male (puṃ-) nakṣatra. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- PUMSAVANA-P8-076 (VMS (Chowkhamba, archive.org OCR), OCR line 1971): VMS: on the day the moon is joined with a male nakṣatra. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NAMKARANA-P8-104 (VMS (Chowkhamba, archive.org OCR), OCR line 4600): VMS: leaving out the chidra tithis (4, 6, 8, 12, 14), the parvan and the 9th, the rest are good. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NAMKARANA-P8-105 (VMS (Chowkhamba, archive.org OCR), OCR line 4614): VMS: the naming is praised on the days of Mercury, the Moon, Venus and Jupiter. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NAMKARANA-P8-106 (VMS (Chowkhamba, archive.org OCR), OCR line 4627): VMS: naming in Dhaniṣṭhā, Revatī, Hasta, Puṣya, Śravaṇa and others (OCR garbled). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- CRADLING-P8-019 (VMS (Chowkhamba, archive.org OCR), OCR line 5054): VMS: placing in the cradle (dolā) on the 10th or the 12th day (OCR garbled). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NISHKRAMANA-P8-041 (VMS (Chowkhamba, archive.org OCR), OCR line 5259): VMS: the first outing in the 4th (civil) month. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NISHKRAMANA-P8-042 (VMS (Chowkhamba, archive.org OCR), OCR line 5285): VMS: riktā, the 6th, the 8th, the new moon and the 12th are avoided. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NISHKRAMANA-P8-043 (VMS (Chowkhamba, archive.org OCR), OCR line 5288): VMS: the outing is praised on the days of Jupiter, Venus and Mercury. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NISHKRAMANA-P8-044 (VMS (Chowkhamba, archive.org OCR), OCR line 5296): VMS: Aśvinī, Revatī, Hasta, Dhaniṣṭhā, Rohiṇī, Śravaṇa, Puṣya, Mṛga, Uttaraphalgunī, Anurādhā, Uttarāṣāḍhā and Punarvasu. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPAVESHANA-P8-014 (VMS (Chowkhamba, archive.org OCR), OCR line 5476): VMS: seat the child on the ground in the 5th month. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPAVESHANA-P8-015 (VMS (Chowkhamba, archive.org OCR), OCR line 5480): VMS: avoid the riktā tithis. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPAVESHANA-P8-016 (VMS (Chowkhamba, archive.org OCR), OCR line 5482): VMS: the three Uttarās, Mṛgaśiras, Puṣya, Jyeṣṭhā, Rohiṇī, Hasta, Aśvinī and Anurādhā are praised. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-071 (VMS (Chowkhamba, archive.org OCR), OCR line 5584): VMS: ear-piercing in Kārttika, Pauṣa, Caitra or Phālguna. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-072 (VMS (Chowkhamba, archive.org OCR), OCR line 5585): VMS: in the bright fortnight on an auspicious day. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-073 (VMS (Chowkhamba, archive.org OCR), OCR line 5587): VMS: not in the birth month, not in Caitra or Pauṣa (sun in Mīna/Dhanus), not while Hari sleeps, nor on riktā tithis. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-074 (VMS (Chowkhamba, archive.org OCR), OCR line 5593): VMS: whoever does tonsure or ear-piercing in the birth month suffers loss; the birth month stands also for the birth nakṣatra. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-075 (VMS (Chowkhamba, archive.org OCR), OCR line 7311): VMS: cūḍā, vrata, marriage and ear-piercing are not done on galagraha days. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-116 (VMS (Chowkhamba, archive.org OCR), OCR line 7311): VMS: cūḍā is not done on galagraha days. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIVAH-P8-149 (VMS (Chowkhamba, archive.org OCR), OCR line 7311): VMS: marriage is not done on galagraha days. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- ANNAPRASHANA-P8-072 (VMS (Chowkhamba, archive.org OCR), OCR line 5996): VMS: the first feeding in the 6th month, when the moon is favourable, in the bright fortnight. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- ANNAPRASHANA-P8-073 (VMS (Chowkhamba, archive.org OCR), OCR line 5999): VMS: in both fortnights; in the dark one except its last three days. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- ANNAPRASHANA-P8-074 (VMS (Chowkhamba, archive.org OCR), OCR line 6001): VMS: the odd tithis except the 9th and parvan are best; among the even, the 10th and 2nd. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- ANNAPRASHANA-P8-075 (VMS (Chowkhamba, archive.org OCR), OCR line 6057): VMS: sixteen nakṣatras from Revatī, Aśvinī, Mṛga, Hasta … Rohiṇī, Anurādhā, Puṣya, Śatabhiṣaj, the Uttarās and Śraviṣṭhā are good for feeding. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-117 (VMS (Chowkhamba, archive.org OCR), OCR line 7288): VMS: the 5th, 7th, 10th, 11th, 13th and 3rd tithis are auspicious for caula. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-118 (VMS (Chowkhamba, archive.org OCR), OCR line 7296): VMS: the 6th, 8th, 4th, 9th, 14th, 12th, new and full moon and pratipad are condemned. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-119 (VMS (Chowkhamba, archive.org OCR), OCR line 7314): VMS: caula on the days of Jupiter, Venus and Mercury is good in both fortnights; Monday in the bright one; the rest are not good. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-120 (VMS (Chowkhamba, archive.org OCR), OCR line 9485): VMS: citing Āśvalāyana: caula, upanayana, godāna and vivāha in uttarāyaṇa, in the bright fortnight, under an auspicious nakṣatra. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-121 (VMS (Chowkhamba, archive.org OCR), OCR line 9485): VMS: citing Āśvalāyana: caula, upanayana, godāna and vivāha in uttarāyaṇa, in the bright fortnight, under an auspicious nakṣatra. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KESHANTA-P8-036 (VMS (Chowkhamba, archive.org OCR), OCR line 9485): VMS: citing Āśvalāyana: caula, upanayana, godāna and vivāha in uttarāyaṇa, in the bright fortnight, under an auspicious nakṣatra (godāna = keśānta). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KESHANTA-P8-037 (VMS (Chowkhamba, archive.org OCR), OCR line 9485): VMS: citing Āśvalāyana: caula, upanayana, godāna and vivāha in uttarāyaṇa, in the bright fortnight, under an auspicious nakṣatra (godāna = keśānta). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KESHANTA-P8-038 (VMS (Chowkhamba, archive.org OCR), OCR line 9485): VMS: citing Āśvalāyana: caula, upanayana, godāna and vivāha in uttarāyaṇa, in the bright fortnight, under an auspicious nakṣatra (godāna = keśānta). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIVAH-P8-150 (VMS (Chowkhamba, archive.org OCR), OCR line 9485): VMS: citing Āśvalāyana: caula, upanayana, godāna and vivāha in uttarāyaṇa, in the bright fortnight, under an auspicious nakṣatra. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIVAH-P8-151 (VMS (Chowkhamba, archive.org OCR), OCR line 9485): VMS: citing Āśvalāyana: caula, upanayana, godāna and vivāha in uttarāyaṇa, in the bright fortnight, under an auspicious nakṣatra. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-179 (VMS (Chowkhamba, archive.org OCR), OCR line 9485): VMS: citing Āśvalāyana: caula, upanayana, godāna and vivāha in uttarāyaṇa, in the bright fortnight, under an auspicious nakṣatra. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-180 (VMS (Chowkhamba, archive.org OCR), OCR line 9490): VMS: upanayana is done while the sun is in uttarāyaṇa. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-181 (VMS (Chowkhamba, archive.org OCR), OCR line 9555): VMS: spring for brāhmaṇas, summer for kings, autumn (for vaiśyas). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-182 (VMS (Chowkhamba, archive.org OCR), OCR line 9761): VMS: the 2nd, 5th, 6th, 7th, 10th, 13th and 3rd in the bright fortnight are best. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-183 (VMS (Chowkhamba, archive.org OCR), OCR line 9966): VMS: the days of Jupiter, Venus and Mercury are best; Monday lowest, Sunday middling. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPAKARMA-P8-086 (VMS (Chowkhamba, archive.org OCR), OCR line 15677): VMS: the upākarma of the Vedic texts on the Śrāvaṇa full moon or under Śravaṇa, or under Hasta, or on the 5th of Śrāvaṇa. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPAKARMA-P8-087 (VMS (Chowkhamba, archive.org OCR), OCR line 15677): VMS: in Śrāvaṇa. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPAKARMA-P8-088 (VMS (Chowkhamba, archive.org OCR), OCR line 15725): VMS: the upākarma is not done when the parvan, Śravaṇa or Hasta is spoiled by an eclipse or saṃkrānti. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SAMAVARTANA-P8-048 (VMS (Chowkhamba, archive.org OCR), OCR line 18302): VMS: in uttarāyaṇa while Jupiter and Venus are visible. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SAMAVARTANA-P8-049 (VMS (Chowkhamba, archive.org OCR), OCR line 18302): VMS: only while Jupiter and Venus are visible (not set). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SAMAVARTANA-P8-050 (VMS (Chowkhamba, archive.org OCR), OCR line 18317): VMS: the bath on tithis that are neither chidra nor riktā. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SAMAVARTANA-P8-051 (VMS (Chowkhamba, archive.org OCR), OCR line 18328): VMS: the three Uttarās, Maghā, Mṛga, Rohiṇī, Punarvasu, Puṣya, Hasta, Śravaṇa and Revatī are revered for the bath. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIVAH-P8-152 (VMS (Chowkhamba, archive.org OCR), OCR line 25670): VMS: a man of thirty marries a girl of twelve (and so on). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- YAJNA_HAVAN-P8-034 (CVC Kālanirṇaya (Bibl. Indica, archive.org OCR), OCR line 3122): CVC: citing a group of authorities incl. Paiṭhīnasi and Parāśara (names partly OCR-garbled): agnyādheya, pratiṣṭhā, yajña, dāna, vrata, the vedavrata, vṛṣotsarga, cūḍākaraṇa, the girdle (upanayana), auspicious rites and abhiṣeka are avoided in mala-māsa. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- IDOL_PRATISHTHA-P8-042 (CVC Kālanirṇaya (Bibl. Indica, archive.org OCR), OCR line 3122): CVC: citing a group of authorities incl. Paiṭhīnasi and Parāśara (names partly OCR-garbled): agnyādheya, pratiṣṭhā, yajña, dāna, vrata, the vedavrata, vṛṣotsarga, cūḍākaraṇa, the girdle (upanayana), auspicious rites and abhiṣeka are avoided in mala-māsa. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-122 (CVC Kālanirṇaya (Bibl. Indica, archive.org OCR), OCR line 3123): CVC: citing a group of authorities incl. Paiṭhīnasi and Parāśara (names partly OCR-garbled): agnyādheya, pratiṣṭhā, yajña, dāna, vrata, the vedavrata, vṛṣotsarga, cūḍākaraṇa, the girdle (upanayana), auspicious rites and abhiṣeka are avoided in mala-māsa. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-184 (CVC Kālanirṇaya (Bibl. Indica, archive.org OCR), OCR line 3123): CVC: citing a group of authorities incl. Paiṭhīnasi and Parāśara (names partly OCR-garbled): agnyādheya, pratiṣṭhā, yajña, dāna, vrata, the vedavrata, vṛṣotsarga, cūḍākaraṇa, the girdle (upanayana), auspicious rites and abhiṣeka are avoided in mala-māsa (mekhalā = upanayana). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VEDARAMBHA-P8-043 (CVC Kālanirṇaya (Bibl. Indica, archive.org OCR), OCR line 3123): CVC: citing a group of authorities incl. Paiṭhīnasi and Parāśara (names partly OCR-garbled): agnyādheya, pratiṣṭhā, yajña, dāna, vrata, the vedavrata, vṛṣotsarga, cūḍākaraṇa, the girdle (upanayana), auspicious rites and abhiṣeka are avoided in mala-māsa (vedavrata). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- ROYAL_CORONATION-P8-033 (CVC Kālanirṇaya (Bibl. Indica, archive.org OCR), OCR line 3124): CVC: citing a group of authorities incl. Paiṭhīnasi and Parāśara (names partly OCR-garbled): agnyādheya, pratiṣṭhā, yajña, dāna, vrata, the vedavrata, vṛṣotsarga, cūḍākaraṇa, the girdle (upanayana), auspicious rites and abhiṣeka are avoided in mala-māsa (abhiṣeka). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIVAH-P8-153 (CVC Kālanirṇaya (Bibl. Indica, archive.org OCR), OCR line 3124): CVC: citing a group of authorities incl. Paiṭhīnasi and Parāśara (names partly OCR-garbled): agnyādheya, pratiṣṭhā, yajña, dāna, vrata, the vedavrata, vṛṣotsarga, cūḍākaraṇa, the girdle (upanayana), auspicious rites and abhiṣeka are avoided in mala-māsa (māṅgalya: auspicious rites). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- YAJNA_HAVAN-P8-035 (CVC Kālanirṇaya (Bibl. Indica, archive.org OCR), OCR line 3129): CVC: the same acts are avoided, as in mala-māsa, when Venus is young, old or set. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- IDOL_PRATISHTHA-P8-043 (CVC Kālanirṇaya (Bibl. Indica, archive.org OCR), OCR line 3129): CVC: the same acts are avoided, as in mala-māsa, when Venus is young, old or set. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-123 (CVC Kālanirṇaya (Bibl. Indica, archive.org OCR), OCR line 3129): CVC: the same acts are avoided, as in mala-māsa, when Venus is young, old or set. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-185 (CVC Kālanirṇaya (Bibl. Indica, archive.org OCR), OCR line 3129): CVC: the same acts are avoided, as in mala-māsa, when Venus is young, old or set. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- ROYAL_CORONATION-P8-034 (CVC Kālanirṇaya (Bibl. Indica, archive.org OCR), OCR line 3129): CVC: the same acts are avoided, as in mala-māsa, when Venus is young, old or set. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- ROYAL_CORONATION-P8-035 (CVC Kālanirṇaya (Bibl. Indica, archive.org OCR), OCR line 3197): CVC: citing the Kāṭhaka-gṛhya: cūḍā, mauñjī-bandhana, agnyādheya and the royal consecration are not done in mala-māsa. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- WELL_DIGGING-P8-027 (CVC Kālanirṇaya (Bibl. Indica, archive.org OCR), OCR line 3154): CVC: the dedication (pratiṣṭhā) of step-wells, wells, tanks etc., yajña, great gifts and vratas are not done in mala-māsa (dedication, not digging). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIVAH-P8-154 (CVC Kālanirṇaya (Bibl. Indica, archive.org OCR), OCR line 3244): CVC: in the month without saṃkrānti: no sacrifice (OCR "याजं"), no marriage, no vāstu-niveśana, no installation of gods, temples, villages or houses. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- GRIHA_PRAVESH_NEW-P8-039 (CVC Kālanirṇaya (Bibl. Indica, archive.org OCR), OCR line 3244): CVC: in the month without saṃkrānti: no vāstu-niveśana (settling a new dwelling). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- GARBHADHANA-P8-094 (BKS (Gokarṇa ed., archive.org OCR), OCR line 15609): BKS: of the sixteen nights the first four, the 11th and the 13th are condemned; the other ten are praised, the even ones more so. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- PUMSAVANA-P8-077 (BKS (Gokarṇa ed., archive.org OCR), OCR line 16181): BKS: puṃsavana once the pregnancy is known, in the 3rd month, on a weekday of a benefic, on a tithi other than riktā. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- PUMSAVANA-P8-078 (BKS (Gokarṇa ed., archive.org OCR), OCR line 16181): BKS: on the weekday of a benefic (footnote: Monday, Wednesday, Thursday, Friday). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- PUMSAVANA-P8-079 (BKS (Gokarṇa ed., archive.org OCR), OCR line 16181): BKS: on a tithi other than riktā. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- PUMSAVANA-P8-080 (BKS (Gokarṇa ed., archive.org OCR), OCR line 16181): BKS: under one of Mṛgaśiras, Puṣya, Hasta, Śravaṇa. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- PUMSAVANA-P8-081 (BKS (Gokarṇa ed., archive.org OCR), OCR line 16181): BKS: in a lagna other than Mithuna, Karka, Kanyā, with a clean 8th. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SIMANTONNAYANA-P8-055 (BKS (Gokarṇa ed., archive.org OCR), OCR line 16250): BKS: for the first pregnancy, sīmantonnayana in the 4th month. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SIMANTONNAYANA-P8-056 (BKS (Gokarṇa ed., archive.org OCR), OCR line 16269): BKS: avoiding the pakṣa-chidra (6, 8, 12) and riktā (4, 9, 14) tithis, on the others. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SIMANTONNAYANA-P8-057 (BKS (Gokarṇa ed., archive.org OCR), OCR line 16272): BKS: on the weekdays of the Moon, Mercury, Jupiter and Venus. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SIMANTONNAYANA-P8-058 (BKS (Gokarṇa ed., archive.org OCR), OCR line 16272): BKS: under Puṣya, Hasta, Punarvasu, Śravaṇa, Mṛgaśiras, Revatī, Rohiṇī and the three Uttarās. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NAMKARANA-P8-107 (BKS (Gokarṇa ed., archive.org OCR), OCR line 16895): BKS: naming on the 10th or 12th day, on a meritorious tithi, muhūrta or nakṣatra. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NAMKARANA-P8-108 (BKS (Gokarṇa ed., archive.org OCR), OCR line 16896): BKS: Anurādhā, Punarvasu, Maghā, the Uttarās, Śatabhiṣaj, Svāti, Dhaniṣṭhā, Śravaṇa, Rohiṇī, Aśvinī, Mṛga, Revatī, Hasta, Puṣya. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NAMKARANA-P8-109 (BKS (Gokarṇa ed., archive.org OCR), OCR line 16897): BKS: leaving out the chidra tithis, the 15th and the 9th. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- NISHKRAMANA-P8-045 (BKS (Gokarṇa ed., archive.org OCR), OCR line 17119): BKS: the first outing in the 4th month. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- ANNAPRASHANA-P8-076 (BKS (Gokarṇa ed., archive.org OCR), OCR line 17193): BKS: the first feeding in the 6th month. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-076 (BKS (Gokarṇa ed., archive.org OCR), OCR line 17264): BKS: ear-piercing in the 7th or 8th month. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-077 (BKS (Gokarṇa ed., archive.org OCR), OCR line 17270): BKS: in the 6th, 7th or 8th month, or on the 12th or 16th day. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KARNAVEDHA-P8-078 (BKS (Gokarṇa ed., archive.org OCR), OCR line 17276): BKS: the birth month is avoided. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-124 (BKS (Gokarṇa ed., archive.org OCR), OCR line 17466): BKS: summary (niṣkarṣa) for caula: in the 2nd, 3rd, 5th or 7th year, in uttarāyaṇa, bright fortnight, avoiding Jupiter/Venus combustion, mala-māsa and the birth month, tithi and nakṣatra, on good weekdays and tithis, under Aśvinī … Revatī, in Vṛṣa, Mithuna, Karka, Kanyā, Tulā, Makara, Mīna lagnas with a clean 8th and 9th. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-125 (BKS (Gokarṇa ed., archive.org OCR), OCR line 17466): BKS: in uttarāyaṇa. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-126 (BKS (Gokarṇa ed., archive.org OCR), OCR line 17466): BKS: in the bright fortnight. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-127 (BKS (Gokarṇa ed., archive.org OCR), OCR line 17467): BKS: avoiding Jupiter/Venus combustion. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-128 (BKS (Gokarṇa ed., archive.org OCR), OCR line 17467): BKS: avoiding mala-māsa. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-129 (BKS (Gokarṇa ed., archive.org OCR), OCR line 17467): BKS: avoiding the birth month (and birth tithi and nakṣatra). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-130 (BKS (Gokarṇa ed., archive.org OCR), OCR line 17468): BKS: Aśvinī, Rohiṇī, Mṛgaśiras, Punarvasu, Puṣya, the Uttarās, Hasta, Citrā, Svāti, Śravaṇa, Dhaniṣṭhā, Śatabhiṣaj, Revatī. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- MUNDAN_CHUDAKARANA-P8-131 (BKS (Gokarṇa ed., archive.org OCR), OCR line 17468): BKS: in Vṛṣa, Mithuna, Karka, Kanyā, Tulā, Makara, Mīna lagnas with a clean 9th and 8th. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIDYARAMBHA-P8-056 (BKS (Gokarṇa ed., archive.org OCR), OCR line 18164): BKS: in uttarāyaṇa, in months other than (the sun in) Kumbha, in the bright fortnight. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIDYARAMBHA-P8-057 (BKS (Gokarṇa ed., archive.org OCR), OCR line 18164): BKS: bright fortnight. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIDYARAMBHA-P8-058 (BKS (Gokarṇa ed., archive.org OCR), OCR line 18167): BKS: under Hasta, Punarvasu, Svāti, Anurādhā, Ārdrā, Revatī, Aśvinī, Citrā, Śravaṇa. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIDYARAMBHA-P8-059 (BKS (Gokarṇa ed., archive.org OCR), OCR line 18163): BKS: begun on the days of the Sun, Venus and Jupiter even a dull child becomes learned; on Tuesday and Saturday, ruin. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-186 (BKS (Gokarṇa ed., archive.org OCR), OCR line 18243): BKS: a brāhmaṇa in the 8th year from conception, a kṣatriya in the 11th (a vaiśya in the 12th). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-187 (BKS (Gokarṇa ed., archive.org OCR), OCR line 18315): BKS: for brāhmaṇa and kṣatriya the girdle in uttarāyaṇa; for vaiśyas in dakṣiṇāyana. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPANAYANA-P8-188 (BKS (Gokarṇa ed., archive.org OCR), OCR line 18317): BKS: no auspicious rites in Jyeṣṭha for the first-born son or daughter. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIVAH-P8-155 (BKS (Gokarṇa ed., archive.org OCR), OCR line 18317): BKS: no auspicious rites (incl. marriage) in Jyeṣṭha for the first-born. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KESHANTA-P8-039 (BKS (Gokarṇa ed., archive.org OCR), OCR line 20807): BKS: godāna in the 16th year, in uttarāyaṇa, at a good muhūrta suited to vidyārambha. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- KESHANTA-P8-040 (BKS (Gokarṇa ed., archive.org OCR), OCR line 20807): BKS: in uttarāyaṇa. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SAMAVARTANA-P8-052 (BKS (Gokarṇa ed., archive.org OCR), OCR line 21090): BKS: samāvartana in uttarāyaṇa before the marriage, on tithis other than parvan, pratipad, the 8th and riktā. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SAMAVARTANA-P8-053 (BKS (Gokarṇa ed., archive.org OCR), OCR line 21090): BKS: on tithis other than parvan, pratipad, the 8th and riktā. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SAMAVARTANA-P8-054 (BKS (Gokarṇa ed., archive.org OCR), OCR line 21090): BKS: on Sunday, Monday, Thursday and Friday. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SAMAVARTANA-P8-055 (BKS (Gokarṇa ed., archive.org OCR), OCR line 21090): BKS: Rohiṇī, Mṛgaśiras, Punarvasu, Puṣya, the Uttarās, Hasta, Anurādhā, Śravaṇa, Revatī. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- SAMAVARTANA-P8-056 (BKS (Gokarṇa ed., archive.org OCR), OCR line 21091): BKS: in lagnas other than Meṣa, Siṃha, Vṛścika. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIVAH-P8-156 (BKS (Gokarṇa ed., archive.org OCR), OCR line 21997): BKS: marriage in an even year from birth is good for girls, in an odd year for men. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIVAH-P8-157 (BKS (Gokarṇa ed., archive.org OCR), OCR line 22178): BKS: all months are fit for marriage; some exclude Śuci, Tapas and Tapasya. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- VIVAH-P8-158 (BKS (Gokarṇa ed., archive.org OCR), OCR line 22179): BKS: Rohiṇī, Mṛgaśīrṣa, Uttaraphalgunī and Svāti are the marriage nakṣatras. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- GRIHA_PRAVESH_NEW-P8-040 (BKS (Gokarṇa ed., archive.org OCR), OCR line 31747): BKS: entry is middling in Saumya (Mārgaśīrṣa) and Kārttika, good in Māgha, Phālguna, Vaiśākha, Jyeṣṭha. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- GRIHA_PRAVESH_NEW-P8-041 (BKS (Gokarṇa ed., archive.org OCR), OCR line 31748): BKS: house entry under Puṣya, Dhaniṣṭhā, Mṛga, Śatabhiṣaj, Rohiṇī and the three Uttarās, with the moon not waning, on a non-riktā tithi. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- GRIHA_PRAVESH_NEW-P8-042 (BKS (Gokarṇa ed., archive.org OCR), OCR line 31748): BKS: on a tithi other than riktā. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- GRIHA_PRAVESH_NEW-P8-043 (BKS (Gokarṇa ed., archive.org OCR), OCR line 31749): BKS: citing a jyotiṣa work: sacrifice, house entry, installation of gods and kings and other meritorious acts are not done while the Lord of the world (Viṣṇu) sleeps. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- YAJNA_HAVAN-P8-036 (BKS (Gokarṇa ed., archive.org OCR), OCR line 31749): BKS: citing a jyotiṣa work: sacrifice, house entry, installation of gods and kings and other meritorious acts are not done while the Lord of the world (Viṣṇu) sleeps. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- IDOL_PRATISHTHA-P8-044 (BKS (Gokarṇa ed., archive.org OCR), OCR line 31749): BKS: citing a jyotiṣa work: sacrifice, house entry, installation of gods and kings and other meritorious acts are not done while the Lord of the world (Viṣṇu) sleeps. OCR-level reading (archive.org OCR text; not checked against the page image): W.
- ROYAL_CORONATION-P8-036 (BKS (Gokarṇa ed., archive.org OCR), OCR line 31749): BKS: citing a jyotiṣa work: sacrifice, house entry, installation of gods and kings and other meritorious acts are not done while the Lord of the world (Viṣṇu) sleeps (installation of kings). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- WELL_DIGGING-P8-028 (BKS (Gokarṇa ed., archive.org OCR), OCR line 33317): BKS: dedicate step-wells, wells, tanks etc. in uttarāyaṇa, bright fortnight, under a meritorious nakṣatra, on a good weekday (dedication, not digging). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- WELL_DIGGING-P8-029 (BKS (Gokarṇa ed., archive.org OCR), OCR line 33317): BKS: bright fortnight (dedication, not digging). OCR-level reading (archive.org OCR text; not checked against the page image): W.
- UPAKARMA-P8-089 (BKS (Gokarṇa ed., archive.org OCR), OCR line 19354): BKS: if the upākarma is on the Āṣāḍha full moon, the release is on the Pauṣa full moon; on the Śrāvaṇa (or Bhādrapada) full moon per others. OCR-level reading (archive.org OCR text; not checked against the page image): W.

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
- Muhūrta Mārtaṇḍa: `sources/pass8/mm/mm_djvu.txt`. This is the djvu OCR of archive.org crzy-muhurta-martanda-with-martanda-vallabha-commentary and is poor. Quotes are verbatim OCR strings, all W. The Devanagari stems are in `pass8_work/dkw.py`, because `lib8.translit` does not read Devanagari.
- Muhūrta Gaṇapati page images: https://archive.org/download/MuhurtaGanapati1885NavalKishorePress/page/n<N>_w1000.jpg. Leaf nN = printed p.N+1. The images are cached in `sources/pass8/mg/pages/` and `sources/pass8/mg/leaves/`, and the tesseract san+hin OCR of every leaf is in `sources/pass8/mg/leaves/n*.txt` (made by `sources/pass8/mg/fetch_ocr.sh`).
- Vidyāmādhavīya djvu OCR texts: `sources/pass7/ia_texts/in.ernet.dli.2015.325850__djvu.txt` (vol. I), `in.ernet.dli.2015.485552__djvu.txt` (vol. II) and `in.ernet.dli.2015.485553__djvu.txt` (vol. III).
- Muhūrta Prakāśa: `sources/pass8/mp/mp_djvu.txt` (IA djvu OCR of muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal). The djvu texts for Śīghrabodha, Jyotirnibandha and Vasiṣṭha Saṃhitā are downloaded to `sources/pass8/sb/sb_djvu.txt`, `sources/pass8/jn/jn_djvu.txt` and `sources/pass8/vs/vs_djvu.txt` for the next batches.
- Vasiṣṭha Saṃhitā: `sources/pass8/vs/vs_djvu.txt` (IA djvu OCR; good, laid out by chapter). Quotes are verbatim OCR strings, all W. MG B94 transcriptions are appended to `sources/pass8/mg/transcriptions_mg_pass8.txt`.
- Jyotirnibandha (Śivarāja, Ānandāśrama ed.): `sources/pass8/jn/jn_djvu.txt` (IA djvu OCR; the archive.org item id was not recorded at download, W). The saṃskāra section is at OCR lines 6977–7860, and the vivāha-prakaraṇa starts at line 7952.
- Śīghrabodha: `sources/pass8/sb/sb_djvu.txt` (IA djvu OCR, Chowkhamba ed. with Saralā ṭīkā; the archive.org item id was not recorded at download, W).
- Smṛtis / Dharmasūtras (B101): 13 GRETIL e-texts under `sources/pass5/gretil_txt/` (Manu, Yājñavalkya, Nārada, Viṣṇu, Kātyāyana, Parāśara, Āṅgirasa, Yama; Āpastamba, Gautama, Baudhāyana, Vasiṣṭha, Vaikhānasa DhS). Quotes are verbatim (VQ).
- Gṛhya Sūtras (B102): the local copies listed in `pass8_work/gmap.py` (TITUS under `sources/pass5/titus/`, GRETIL under `sources/pass5/`). Quotes are VQ; TITUS aspirate superscripts are normalised to h for matching.
- Brāhmaṇas (B103): `sources/pass8/vedic/{aitareya,daivata,gopatha,mantra,pancavimsa,satapatha,vamsa}_br.txt`, `sources/pass5/titus/taittiriya_br.txt`, GRETIL Kauṣītaki Brāhmaṇa. Ṛgveda (B104a): GRETIL Aufrecht ed.; Atharvaveda (B104b): GRETIL avs___u.htm.
- Śrauta Sūtras (B105): `sources/pass8/vedic/{apastamba,baudhayana,hiranyakesi,katyayana,manava,vaitana}_ss.txt`, GRETIL Āśvalāyana and Śāṅkhāyana ŚS. Sūtra numbers not checked against printed editions (W).
- Kāvya (B106): GRETIL Kumārasambhava; Wikisource Naiṣadhīya cantos `sources/pass8/naish/naish_c01–22.txt` (mūla only).
- Epics / Brahma Purāṇa (B107): GRETIL Rāmāyaṇa, Mahābhārata (18 parvan htm files), Brahma Purāṇa 1–246.
- Saṃskāra nibandhas (B108): archive.org OCR search texts `sources/pass8/sg/sg_search.txt`, `sources/pass8/sk/sk_search.txt`, `sources/pass8/rm/p1_search.txt` and `p2_djvu.txt`; quotes are VQ against the OCR (OCR-level, W).
- Viṣṇu and Garuḍa Purāṇa (B109a–c): GRETIL `sa_viSNupurANa.txt`, `sa_garuDapurANa.txt`. Bṛhadāraṇyaka (B109d): GRETIL Kāṇva mūla `sources/pass2/brhadaranyaka.txt`.
- Sweep tool: `pass8_work/xg.py` (B103 on). From B105 rerun on, in .txt files it strips only short one-line <...> tags, because a full tag strip ate text in OCR files with stray angle brackets. B105 and B106b were rerun with this fix; the only new hits were mantra text in <...>.
- Nirṇayasindhu (B110): archive.org `xqwn_nirnaya-sindhu-by-shri-kamalakara-bhatta-mumbai-1901-nirnaya-sagara-press` djvu OCR → `sources/pass8/nis/nis1901_djvu.txt` (full text; DLI 313781 vol. 1 covers paricchedas 1–2 only and was not used). OCR-level, W.
- Dharmasindhu (B111): archive.org `in.ernet.dli.2015.513461` djvu OCR (NSP ed.) → `sources/pass8/dhs/dhs_djvu.txt` (full; OCR runs words together). OCR-level, W.
- Viśvakarma Prakāśa ch.10 (B112): TransLiteral typed text, śl. 1–60 (`sources/pass5/vishvakarma_sanskrit_*.txt`) plus śl. 61–80 and 81–105 fetched in pass 8 (`sources/pass8/vkp/vk_61_80.txt`, `vk_81_105.txt`).
- Vīramitrodaya Saṃskāra-prakāśa (B113): `sources/pass6/ia_texts/viramitrodaya__viramitrodaya_02_djvu.txt` (Chowkhamba ed., archive.org OCR). OCR-level, W.
- Caturvarga-cintāmaṇi Kālanirṇaya (B114): Bibliotheca Indica vol. 3 pt. 2 (Yajñeśvara Smṛtiratna, Kāmākhyānātha Tarkaratna), archive.org `chaturvargachintamanihemadriyajneshvarasmrtiratnakamakhyanathatarkaratnavol3part2kalaasiatic_20_44_O` djvu OCR → `sources/pass8/cvc/cvc_kala_djvu.txt`. The earlier local eGangotri 1985 scan has no Devanagari OCR layer. OCR-level, W.
- Baudhāyanīya Brahmakarmasamuccaya (B115): Gokarṇa, Śrī Medhā Dakṣiṇāmūrti Saṃskṛta Vidyāpīṭha ed., archive.org `goyj_atha-bodhayaniya-brahmakarmasamucchaya-gokarnam-shri-medha-dakshina-murti-samskruta-vidyapeeth` djvu OCR → `sources/pass8/bks/bks_djvu.txt` (full volume). OCR-level, W.
- Matsya, Mārkaṇḍeya, Brahmavaivarta and Devībhāgavata Purāṇas and Kāmika Āgama (B116–B120): Sanskrit Wikisource typed texts, raw wikitext of every subpage fetched through the MediaWiki API on 2026-11-27 (`pass8_work/wsdl.py`) → `sources/pass8/ws/ws_matsya.txt` (adhy. 1–291, complete), `ws_markandeya.txt` (adhy. 1–134 as divided on Wikisource), `ws_bvp.txt` (4 khaṇḍas, 30+67+46+133 adhy.), `ws_dbp.txt` (skandhas 1–12, 318 adhy., plus Māhātmya), `ws_kamika_purva.txt` (Pūrvabhāga, 75 paṭalas, ends "पूर्वकामिकं समाप्तम्"; split from `ws_kamika.txt`, which also holds the Uttarabhāga). The print editions behind these e-texts are not stated (U). No portion of the six works was inaccessible.


### 6.1 Texts checked with nothing found

See `nothing_found_pass8.md` for every entry (what was searched, where and how). Counts by text:

| text | nothing-found pairs |
|---|---|
| Rgveda Samhita | 58 |
| Kumarasambhava (Kalidasa) | 58 |
| Vivahapatala (Varahamihira) | 58 |
| Tikanikayatra (Varahamihira) | 57 |
| Yogayatra (Varahamihira) | 56 |
| Markandeya Purana | 56 |
| Brahmavaivarta Purana | 56 |
| Vishnu Purana | 55 |
| Brhadaranyaka Upanisad | 55 |
| Brahma Purana | 54 |
| Brhadyatra (Varahamihira) | 54 |
| Matsya Purana | 54 |
| Atharvaveda Samhita (Saunaka) | 53 |
| Srauta Sutras | 53 |
| Devibhagavata Purana | 53 |
| Mahabharata | 52 |
| Vishvakarma Prakasha (ch.10 Grihapravesha) | 51 |
| Kauthuma Grhyasutra | 50 |
| Chaturvarga Chintamani (Hemadri), Kalanirnaya portion | 49 |
| Khadira Grhyasutra | 48 |
| Gobhila Grhyasutra | 45 |
| Jaiminiya Grhyasutra | 45 |
| Naishadhiyacharita with commentary (Mallinatha/Narayana) | 45 |
| Hiranyakesi Grhyasutra | 44 |
| Varaha Grhyasutra | 44 |
| Kausika-paddhati (Kesava) on Kausika Sutra | 44 |
| Viramitrodaya, Samskara Prakasha (Mitra Mishra) | 44 |
| Apastamba Grhyasutra | 43 |
| Bharadvaja Grhyasutra | 43 |
| Ramayana (Valmiki) | 43 |
| Asvalayana Grhyasutra | 42 |
| Sankhayana Grhyasutra | 42 |
| Vaikhanasa Grhyasutra | 42 |
| Kausitaki Grhyasutra | 41 |
| Manava Grhyasutra | 41 |
| Agnivesya Grhyasutra | 41 |
| Baudhayaniya Brahmakarmasamuccaya | 39 |
| Samskara Kaustubha (Anantadeva, NSP 1916) | 38 |
| Dharmasindhu | 37 |
| Kathaka (Laugaksi) Grhyasutra | 36 |
| Brhat Samhita (Varahamihira) | 35 |
| Baudhayana Grhyasutra + Grhyasesasutra | 34 |
| Paraskara Grhyasutra | 32 |
| Smritis / Dharmasutras (Manu, Yajnavalkya, Narada, Visnu, Katyayana, Parasara, Angirasa, Yama; Apastamba, Gautama, Baudhayana, Vasistha, Vaikhanasa DhS) | 31 |
| Samskara Ganapati (Pandit Sri Rama Krsna 1938) | 31 |
| Shighrabodha (with Hindi commentary) | 29 |
| Samskara Ratnamala (Gopinatha Dikshita, ASS 39, 1899) | 27 |
| Narada Purana (Purvabhaga 1.56, jyotisha) | 24 |
| Agni Purana | 22 |
| Narada Samhita (Jyotisha) | 19 |
| Muhurta Prakasha (Chaturthi Lal, with Bhashatika) | 18 |
| Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) | 17 |
| Vaikhanasa Dharmasutra | 14 |
| Narada Smrti | 14 |
| Parasara Smrti | 14 |
| Angirasa Smrti | 14 |
| Katyayana Smrti | 14 |
| Brhaspati Smrti | 14 |
| Apastamba Dharmasutra | 13 |
| Naishadhiyacharita (Sriharsa) with Naisadhiyaprakasa (Narayana) | 13 |
| Vidyamadhaviya (Vidyamadhava) | 13 |
| Baudhayana Dharmasutra | 12 |
| Vasistha Dharmasutra | 12 |
| Valmiki Ramayana | 12 |
| Nirnayasindhu (Kamalakara) | 12 |
| Atharvaveda Parisistas (Naksatrakalpa, Paris. 1) | 11 |
| Kalaprakasika | 11 |
| Muhurta Martanda (Narayana) | 9 |
| Jyotirnibandha (Shivaraja) | 9 |
| Kathaka Grhyasutra (Laugaksi) | 7 |
| Paraskara Grhyasutra (with Parisista) | 6 |
| Muhurta Ganapati | 5 |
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

Resume from `pass8_work/ledger.json`. The last batch is **B120_ext_kamika**; the next batch is **FINAL** (nothing left to sweep). Done and left:

1. **Core-29, priority 1 and 2: DONE.** All 406 core-29 text × main-activity pairs have a record or a nothing-found entry (0 open).
2. **Core non-gating recheck (69 records): DONE** in B57.
3. **Priority 3, the 406 not-formalized records:** an architecture issue (section 7); no research needed.
4. **Extended sweep (source_set="extended_list"):**
   - the **140 extended priority-1 records: DONE** (B59–B65); the **189 extended non-gating records: DONE** (B66);
   - **work-name normalization: DONE (B71)** in `pass8_work/work_name_map.json` (built by `pass8_work/worknorm.py`; rules.json unchanged): 168 raw names → 29 core-29 groups, 33 extended primary works, 11 modern/secondary and 2 editorial names (not swept);
   - **new-pair sweep: DONE.** Works at 0 open pairs: Agni Purana; Baudhayaniya Brahmakarmasamuccaya; Brahmavaivarta Purana; Brhadaranyaka Upanisad; Brhadyatra (Varahamihira); Brhat Samhita (Varahamihira); Chaturvarga Chintamani (Hemadri), Kalanirnaya portion; Devibhagavata Purana; Dharmasindhu; Garuda Purana; Jyotirnibandha (Shivaraja); Kalaprakasika; Kamika Agama, Purva; Kausika-paddhati (Kesava) on Kausika Sutra; Kauthuma Grhyasutra; Markandeya Purana; Matsya Purana; Muhurta Chintamani; Muhurta Ganapati; Muhurta Martanda (Narayana); Muhurta Prakasha (Chaturthi Lal, with Bhashatika); Narada Purana (Purvabhaga 1.56, jyotisha); Narada Samhita (Jyotisha); Nirnayasindhu (Kamalakara); Shighrabodha (with Hindi commentary); Tikanikayatra (Varahamihira); Vasishtha Samhita (Vriddha-Vasishtha, jyotisha); Vidyamadhaviya (Vidyamadhava); Viramitrodaya, Samskara Prakasha (Mitra Mishra); Vishnu Purana; Vishvakarma Prakasha (ch.10 Grihapravesha); Vivahapatala (Varahamihira); Yogayatra (Varahamihira).
   - **Exact open pairs now** (59 activities in rules.json; open = no record and no NF entry for the work): extended primary works **0** in 0 works; core-29 texts × all 59 activities **0**; total **0**.
     - per extended work: .
     - per core-29 group: Agnivesya Grhyasutra 0; Apastamba Grhyasutra 0; Asvalayana Grhyasutra 0; Atharvaveda Samhita 0; Baudhayana Grhyasutra + Grhyasesasutra 0; Bharadvaja Grhyasutra 0; Brahma Purana 0; Brahmanas 0; Gobhila Grhyasutra 0; Hiranyakesi Grhyasutra 0; Jaiminiya Grhyasutra 0; Kathaka 0; Kausitaki Grhyasutra 0; Khadira Grhyasutra 0; Kumarasambhava 0; Mahabharata 0; Manava Grhyasutra 0; Naishadhiyacharita with commentary 0; Paraskara Grhyasutra 0; Ramayana 0; Rgveda Samhita 0; Samskara Ganapati 0; Samskara Kaustubha 0; Samskara Ratnamala 0; Sankhayana Grhyasutra 0; Smritis / Dharmasutras 0; Srauta Sutras 0; Vaikhanasa Grhyasutra 0; Varaha Grhyasutra 0.
   - **Left:** nothing. Core-29 is complete (B101–B108) and every extended primary work is at 0 open pairs; the last 11 extended works were swept in B110–B120 (Nirṇayasindhu, Dharmasindhu, Viśvakarma Prakāśa ch.10, Vīramitrodaya, Caturvarga-cintāmaṇi Kālanirṇaya, Brahmakarmasamuccaya, and the complete Wikisource Matsya, Mārkaṇḍeya, Brahmavaivarta, Devībhāgavata and Kāmika Pūrvabhāga). Optional follow-ups only: OCR-level (W) records could be re-read against page images.
   - Method for whole-text sweeps (B74 on): `pass8_work/kw59.py` keyword regexes per activity, `pass8_work/xsweep.py` to list hits, `pass8_work/nfb.py` to build NF entries; for very noisy texts only the hits that also hold a time term (kw59.TIME) are read, and the NF `searched` field says so.
   - Optional: **Muhūrta Gaṇapati page images not yet tried** (archive.org MuhurtaGanapati1885NavalKishorePress, 328 MB PDF; range-fetch like `pass8_work/ns_fetch_pages.py`; re-read the 4 MG records).
5. After each batch: `python3 pass8_work/make_reports.py`, then `python3 pass8_work/worknorm.py` and `python3 pass8_work/write_left.py`.


