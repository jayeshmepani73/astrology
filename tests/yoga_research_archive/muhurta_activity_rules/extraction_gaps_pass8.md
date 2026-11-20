# Extraction gaps — pass 8 research brief

Generated 2026-11-20 15:07 IST by `astro_muhurta/scripts/muhurta_unified/extraction_gaps.py` from the vendored corpus (spec 7D-FINAL-1.0.2), the compiled unified classifier (UC-1.0.0), its DSL and `text_checklist_pass7.json`. JSON twin: `extraction_gaps_pass8.json`.

Purpose: a deep extraction pass over every text for every activity. Nothing has been removed from the app yet; texts that still yield nothing after this pass will be dropped from the UI.

## Summary

* Active records: 1753; executable in the unified classifier: 797; modern (excluded by policy): 141; **records with gaps: 817**.
  * OCR / witness damaged: 8
  * Reading unresolved: 41
  * Partial (a list, span, class or table is missing): 104
  * Not formalized / not computable yet: 406
  * Filed as not a timing rule (re-check): 258
* Activity × text pairs with gaps (all 80 works): 263.
* Jayesh's 29 primary texts × 59 activities: extracted 45, partial 26, records_not_executable 44, unextracted 1596.

Witness: P = typed witness, T = visually checked scan, W = unverified. Categories are assigned in the order OCR → unresolved → partial → not formalized; a record carries all its flags in the JSON.

## 1. Primary texts × activities

`·` unextracted (no record), `E` extracted, `P` partial, `N` records not executable. Checklist status from pass 7.

| Text | Checklist | E | P | N | · | Activities with P / N |
|---|---|---:|---:|---:|---:|---|
| Rgveda Samhita | full_text_reviewed_for_timing | 0 | 0 | 1 | 58 | vivah (N) |
| Atharvaveda Samhita (Saunaka) | full_text_reviewed_for_timing | 1 | 0 | 1 | 57 | vivah (N) |
| Asvalayana Grhyasutra | full_text_reviewed_for_timing | 3 | 6 | 5 | 45 | annaprashana (P), griha_pravesh_after_travel (N), griha_pravesh_new (N), jatakarma (N), keshanta (P), mundan_chudakarana (P), namkarana (N), simantonnayana (P), travel (N), upanayana (P), vivah (P) |
| Sankhayana Grhyasutra | full_text_reviewed_for_timing | 2 | 2 | 7 | 48 | griha_pravesh_after_travel (N), griha_pravesh_new (N), keshanta (N), mundan_chudakarana (N), sagai_vagdana (N), simantonnayana (P), travel (N), upanayana (N), vivah (P) |
| Kausitaki Grhyasutra | full_text_reviewed_for_timing | 3 | 0 | 2 | 54 | griha_pravesh_after_travel (N), griha_pravesh_new (N) |
| Gobhila Grhyasutra | full_text_reviewed_for_timing | 0 | 2 | 2 | 55 | bhoomi_pujan_shilanyas (N), griha_pravesh_after_travel (N), simantonnayana (P), vivah (P) |
| Khadira Grhyasutra | full_text_reviewed_for_timing | 1 | 0 | 1 | 57 | griha_pravesh_after_travel (N) |
| Jaiminiya Grhyasutra | full_text_reviewed_for_timing | 3 | 0 | 0 | 56 | — |
| Paraskara Grhyasutra | full_text_reviewed_for_timing | 3 | 2 | 3 | 51 | bhoomi_pujan_shilanyas (N), chhathi_shashthi_puja (P), griha_pravesh_after_travel (N), griha_pravesh_new (N), simantonnayana (P) |
| Apastamba Grhyasutra | full_text_reviewed_for_timing | 2 | 4 | 7 | 46 | bhoomi_pujan_shilanyas (N), griha_pravesh_after_travel (N), griha_pravesh_new (N), keshanta (N), mundan_chudakarana (P), namkarana (P), new_grain_eating (N), simantonnayana (P), travel (N), vastu_shanti (N), vivah (P) |
| Baudhayana Grhyasutra + Grhyasesasutra | full_text_reviewed_for_timing | 1 | 2 | 0 | 56 | sagai_vagdana (P), vivah (P) |
| Bharadvaja Grhyasutra | full_text_reviewed_for_timing | 5 | 1 | 1 | 52 | griha_pravesh_after_travel (N), griha_pravesh_new (P) |
| Hiranyakesi Grhyasutra | full_text_reviewed_for_timing | 2 | 1 | 1 | 55 | griha_pravesh_after_travel (N), simantonnayana (P) |
| Manava Grhyasutra | full_text_reviewed_for_timing | 3 | 1 | 1 | 54 | bride_entry (P), griha_pravesh_new (N) |
| Varaha Grhyasutra | full_text_reviewed_for_timing | 3 | 1 | 1 | 54 | bride_entry (P), griha_pravesh_after_travel (N) |
| Vaikhanasa Grhyasutra | full_text_reviewed_for_timing | 4 | 0 | 0 | 55 | — |
| Agnivesya Grhyasutra | full_text_reviewed_for_timing | 1 | 0 | 0 | 58 | — |
| Kathaka (Laugaksi) Grhyasutra | full_text_reviewed_for_timing | 5 | 0 | 0 | 54 | — |
| Ramayana (Valmiki) | full_text_reviewed_for_timing | 0 | 0 | 2 | 57 | travel (N), vivah (N) |
| Mahabharata | passage_only | 0 | 0 | 2 | 57 | bride_entry (N), vivah (N) |
| Brahma Purana | full_text_reviewed_for_timing | 0 | 0 | 1 | 58 | chhathi_shashthi_puja (N) |
| Kumarasambhava (Kalidasa) | full_text_reviewed_for_timing | 0 | 0 | 1 | 58 | vivah (N) |
| Naishadhiyacharita with commentary (Mallinatha/Narayana) | full_text_reviewed_for_timing | 0 | 0 | 0 | 59 | — |
| Srauta Sutras | full_text_reviewed_for_timing | 0 | 0 | 0 | 59 | — |
| Brahmanas | full_text_reviewed_for_timing | 0 | 0 | 0 | 59 | — |
| Smritis / Dharmasutras (Manu, Yajnavalkya, Narada, Visnu, Katyayana, Parasara, Angirasa, Yama; Apastamba, Gautama, Baudhayana, Vasistha, Vaikhanasa DhS) | full_text_reviewed_for_timing | 3 | 1 | 5 | 50 | contracts (N), griha_pravesh_after_travel (N), jatakarma (N), mundan_chudakarana (N), simantonnayana (P), upanayana (N) |
| Samskara Ganapati (Pandit Sri Rama Krsna 1938) | passage_only | 0 | 1 | 0 | 58 | chhathi_shashthi_puja (P) |
| Samskara Ratnamala (Gopinatha Dikshita, ASS 39, 1899) | passage_only | 0 | 1 | 0 | 58 | sagai_vagdana (P) |
| Samskara Kaustubha (Anantadeva, NSP 1916) | passage_only | 0 | 1 | 0 | 58 | chhathi_shashthi_puja (P) |

Per-activity cells (including every unextracted pair) are in the JSON under `primary_text_matrix[].activities`.

## 2. Activity × text pairs with gaps (every work in the corpus)

| Activity | Text | Executable | Gaps | State |
|---|---|---:|---|---|
| annaprashana | Asvalayana Grhyasutra | 1 | Not formalized / not computable yet 1 | partial |
| annaprashana | Muhurta Chintamani | 9 | Not formalized / not computable yet 5 | partial |
| annaprashana | Muhurta Ganapati | 5 | Not formalized / not computable yet 1 | partial |
| annaprashana | Narada Samhita (Jyotisha) | 4 | Not formalized / not computable yet 3 | partial |
| annaprashana | Nirnayasindhu | 3 | Not formalized / not computable yet 1, Filed as not a timing rule 2 | partial |
| annaprashana | Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) | 2 | Filed as not a timing rule 1 | partial |
| bath_after_illness | Nirnayasindhu | 2 | Reading unresolved 1 | partial |
| bhoomi_pujan_shilanyas | Apastamba Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| bhoomi_pujan_shilanyas | Gobhila Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| bhoomi_pujan_shilanyas | Muhurta Chintamani | 1 | Reading unresolved 3 | partial |
| bhoomi_pujan_shilanyas | Narada Samhita (Jyotisha) | 2 | Filed as not a timing rule 2, Reading unresolved 2 | partial |
| bhoomi_pujan_shilanyas | Nirnayasindhu | 1 | Reading unresolved 1 | partial |
| bhoomi_pujan_shilanyas | Paraskara Grhyasutra (with Parisista) | 0 | Not formalized / not computable yet 1 | records_not_executable |
| boat_building | Muhurta Chintamani | 1 | Not formalized / not computable yet 1, Partial 1 | partial |
| boat_building | Muhurta Ganapati | 1 | Partial 1 | partial |
| bride_entry | Mahabharata | 0 | Filed as not a timing rule 1 | records_not_executable |
| bride_entry | Manava Grhyasutra | 1 | Partial 2 | partial |
| bride_entry | Muhurta Chintamani | 5 | Not formalized / not computable yet 1 | partial |
| bride_entry | Varaha Grhyasutra | 1 | Partial 1 | partial |
| business_shop_opening | Muhurta Chintamani | 4 | Not formalized / not computable yet 3 | partial |
| cattle_trade | Jyotirnibandha | 1 | Not formalized / not computable yet 1 | partial |
| chhathi_shashthi_puja | Baudhayaniya Brahmakarmasamuccaya | 3 | Filed as not a timing rule 1 | partial |
| chhathi_shashthi_puja | Brahma Purana | 0 | Filed as not a timing rule 1 | records_not_executable |
| chhathi_shashthi_puja | Brahmavaivartapurana | 1 | Filed as not a timing rule 5 | partial |
| chhathi_shashthi_puja | Markandeya Purana | 0 | Filed as not a timing rule 2 | records_not_executable |
| chhathi_shashthi_puja | Muhurta Ganapati | 1 | Not formalized / not computable yet 2, Filed as not a timing rule 1 | partial |
| chhathi_shashthi_puja | Samskara Ganapati (Ramakrishna Pandit) | 4 | Not formalized / not computable yet 2, Filed as not a timing rule 5 | partial |
| chhathi_shashthi_puja | Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) | 2 | Not formalized / not computable yet 1, Filed as not a timing rule 10 | partial |
| chhathi_shashthi_puja | Samskara Kaustubha (Anantadeva) | 1 | Not formalized / not computable yet 1, Filed as not a timing rule 3 | partial |
| chhathi_shashthi_puja | Vishnu Purana | 0 | Filed as not a timing rule 1 | records_not_executable |
| coin_minting | Muhurta Chintamani | 2 | Not formalized / not computable yet 1, Partial 1, Reading unresolved 1 | partial |
| contracts | Brhat Samhita (Varahamihira) | 0 | Reading unresolved 1 | records_not_executable |
| contracts | Editorial disambiguation based on MC | 0 | Reading unresolved 1 | records_not_executable |
| contracts | Muhurta Chintamani | 3 | Not formalized / not computable yet 1, Filed as not a timing rule 1, Partial 1, Reading unresolved 2 | partial |
| contracts | Muhurta Ganapati | 4 | Not formalized / not computable yet 1 | partial |
| contracts | Yajnavalkya Smrti | 0 | Filed as not a timing rule 5 | records_not_executable |
| cradling | Muhurta Chintamani | 2 | Not formalized / not computable yet 1 | partial |
| cradling | Muhurta Ganapati | 1 | Not formalized / not computable yet 1 | partial |
| debt_repayment | Kalaprakasika | 0 | Not formalized / not computable yet 1, Partial 3 | records_not_executable |
| debt_repayment | Muhurta Ganapati | 0 | Not formalized / not computable yet 1 | records_not_executable |
| debt_repayment | Nirnayasindhu | 0 | Reading unresolved 1 | records_not_executable |
| diksha | Kalaprakasika | 6 | Not formalized / not computable yet 5, OCR / witness damaged 1 | partial |
| diksha | Muhurta Ganapati | 1 | Not formalized / not computable yet 1 | partial |
| dviragamana | Muhurta Chintamani | 4 | Not formalized / not computable yet 1, Partial 1, Reading unresolved 1 | partial |
| dviragamana | Muhurta Ganapati | 3 | Not formalized / not computable yet 1 | partial |
| dviragamana | Narada Purana (Purvabhaga 1.56, jyotisha) | 0 | Not formalized / not computable yet 1 | records_not_executable |
| garbhadhana | BrhadaranyakaUpanisad | 0 | Not formalized / not computable yet 1, Filed as not a timing rule 1 | records_not_executable |
| garbhadhana | Garuda Purana | 0 | Not formalized / not computable yet 1 | records_not_executable |
| garbhadhana | Muhurta Chintamani | 8 | Not formalized / not computable yet 9, Partial 2 | partial |
| garbhadhana | Muhurta Ganapati | 8 | Not formalized / not computable yet 6 | partial |
| gold_jewellery_purchase | Muhurta Chintamani | 0 | Reading unresolved 1 | records_not_executable |
| grain_storage | Muhurta Chintamani | 2 | Not formalized / not computable yet 1 | partial |
| griha_pravesh_after_travel | Apastamba Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_after_travel | Asvalayana Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_after_travel | Bharadvaja Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_after_travel | Brhadyatra (Varahamihira) | 0 | Partial 1 | records_not_executable |
| griha_pravesh_after_travel | Brhat Samhita (Varahamihira) | 1 | Partial 1 | partial |
| griha_pravesh_after_travel | Gautama Dharmasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_after_travel | Gobhila Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_after_travel | Hiranyakesi Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_after_travel | Jyotirnibandha | 8 | Not formalized / not computable yet 3, Filed as not a timing rule 2 | partial |
| griha_pravesh_after_travel | Kausitaki Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_after_travel | Khadira Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_after_travel | Manusmrti | 0 | Filed as not a timing rule 2 | records_not_executable |
| griha_pravesh_after_travel | Muhurta Chintamani | 6 | Not formalized / not computable yet 1, Filed as not a timing rule 7 | partial |
| griha_pravesh_after_travel | Muhurta Ganapati | 1 | Filed as not a timing rule 1 | partial |
| griha_pravesh_after_travel | Muhurta Martanda (Narayana) | 2 | Filed as not a timing rule 3 | partial |
| griha_pravesh_after_travel | Narada Purana (Purvabhaga 1.56, jyotisha) | 1 | Partial 1 | partial |
| griha_pravesh_after_travel | Paraskara Grhyasutra (with Parisista) | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_after_travel | Sankhayana Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_after_travel | Tikanikayatra (Varahamihira) | 0 | Partial 1 | records_not_executable |
| griha_pravesh_after_travel | Varaha Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_after_travel | Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) | 7 | Not formalized / not computable yet 4, Filed as not a timing rule 3 | partial |
| griha_pravesh_after_travel | Vishvakarma Prakasha (ch.10 Grihapravesha) | 4 | Not formalized / not computable yet 6, Filed as not a timing rule 8 | partial |
| griha_pravesh_after_travel | Yogayatra (Varahamihira) | 4 | Not formalized / not computable yet 2, Partial 1 | partial |
| griha_pravesh_new | Agni Purana | 2 | Filed as not a timing rule 1, Reading unresolved 1 | partial |
| griha_pravesh_new | Apastamba Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_new | Asvalayana Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_new | Bharadvaja Grhyasutra | 1 | Partial 1 | partial |
| griha_pravesh_new | Brhadyatra (Varahamihira) | 0 | Partial 1 | records_not_executable |
| griha_pravesh_new | Kausika-paddhati (Kesava) on Kausika Sutra | 0 | Filed as not a timing rule 2 | records_not_executable |
| griha_pravesh_new | Kausitaki Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_new | Manava Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_new | Muhurta Chintamani | 8 | Filed as not a timing rule 6, Partial 1 | partial |
| griha_pravesh_new | Muhurta Ganapati | 10 | Not formalized / not computable yet 8, Filed as not a timing rule 4, Partial 1, Reading unresolved 1 | partial |
| griha_pravesh_new | Muhurta Martanda (Narayana) | 2 | Filed as not a timing rule 2 | partial |
| griha_pravesh_new | Muhurta Prakasha (Chaturthi Lal, with Bhashatika) | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_new | Narada Purana (Purvabhaga 1.56, jyotisha) | 11 | Not formalized / not computable yet 3, Filed as not a timing rule 3, Partial 1 | partial |
| griha_pravesh_new | Narada Samhita (Jyotisha) | 0 | Filed as not a timing rule 3 | records_not_executable |
| griha_pravesh_new | Paraskara Grhyasutra (with Parisista) | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_new | Sankhayana Grhyasutra | 0 | Not formalized / not computable yet 1, Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_new | Shighrabodha (with Hindi commentary) | 6 | Filed as not a timing rule 1 | partial |
| griha_pravesh_new | Vidyamadhaviya (Vidyamadhava) | 6 | Not formalized / not computable yet 3, Filed as not a timing rule 3 | partial |
| griha_pravesh_new | Vishvakarma Prakasha (ch.10 Grihapravesha) | 1 | Filed as not a timing rule 1, Reading unresolved 1 | partial |
| griha_pravesh_old | Brhat Samhita (Varahamihira) | 1 | Filed as not a timing rule 1 | partial |
| griha_pravesh_old | Jyotirnibandha | 7 | Filed as not a timing rule 3 | partial |
| griha_pravesh_old | Kausika-paddhati (Kesava) on Kausika Sutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_old | Muhurta Chintamani | 6 | Not formalized / not computable yet 1, Filed as not a timing rule 5 | partial |
| griha_pravesh_old | Muhurta Chintamani with Pramitakshara commentary | 6 | Not formalized / not computable yet 2 | partial |
| griha_pravesh_old | Muhurta Ganapati | 3 | Not formalized / not computable yet 1, Filed as not a timing rule 1 | partial |
| griha_pravesh_old | Muhurta Martanda (Narayana) | 2 | Filed as not a timing rule 2 | partial |
| griha_pravesh_old | Muhurta Prakasha (Chaturthi Lal, with Bhashatika) | 0 | Filed as not a timing rule 1 | records_not_executable |
| griha_pravesh_old | Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) | 5 | Filed as not a timing rule 1 | partial |
| griha_pravesh_old | Vishvakarma Prakasha (ch.10 Grihapravesha) | 6 | Not formalized / not computable yet 5, Filed as not a timing rule 6 | partial |
| harvest | Muhurta Chintamani | 4 | Not formalized / not computable yet 1 | partial |
| harvest | Nirnayasindhu | 2 | Filed as not a timing rule 1 | partial |
| idol_pratishtha | Agni Purana | 4 | Not formalized / not computable yet 3, Filed as not a timing rule 2, Partial 1 | partial |
| idol_pratishtha | Kamika Agama, Purva | 0 | Not formalized / not computable yet 2, Filed as not a timing rule 6, Partial 1 | records_not_executable |
| idol_pratishtha | Matsya Purana | 4 | Not formalized / not computable yet 1, Filed as not a timing rule 2 | partial |
| idol_pratishtha | Muhurta Chintamani | 5 | Filed as not a timing rule 2, Partial 1, Reading unresolved 1 | partial |
| idol_pratishtha | Muhurta Ganapati | 6 | Not formalized / not computable yet 1 | partial |
| idol_pratishtha | Narada Samhita (Jyotisha) | 7 | Not formalized / not computable yet 5, Partial 2, Reading unresolved 1 | partial |
| idol_pratishtha | Nirnayasindhu | 3 | Not formalized / not computable yet 2 | partial |
| jatakarma | Asvalayana Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| jatakarma | BrhadaranyakaUpanisad | 0 | Filed as not a timing rule 2 | records_not_executable |
| jatakarma | Dharmasindhu | 0 | Not formalized / not computable yet 3 | records_not_executable |
| jatakarma | Manusmrti | 0 | Filed as not a timing rule 1 | records_not_executable |
| jatakarma | Narada Samhita (Jyotisha) | 0 | Filed as not a timing rule 1, Partial 1 | records_not_executable |
| jatakarma | Nirnayasindhu | 0 | Not formalized / not computable yet 1 | records_not_executable |
| jatakarma | Vishnu Purana | 0 | Filed as not a timing rule 1 | records_not_executable |
| jewellery_wearing | Muhurta Chintamani | 0 | Not formalized / not computable yet 1 | records_not_executable |
| karnavedha | Muhurta Chintamani | 7 | Not formalized / not computable yet 6 | partial |
| karnavedha | Muhurta Ganapati | 5 | Not formalized / not computable yet 1 | partial |
| keshanta | Apastamba Grhyasutra | 0 | Not formalized / not computable yet 2 | records_not_executable |
| keshanta | Asvalayana Grhyasutra | 2 | Not formalized / not computable yet 1, Filed as not a timing rule 1 | partial |
| keshanta | Muhurta Chintamani | 0 | Not formalized / not computable yet 3 | records_not_executable |
| keshanta | Muhurta Ganapati | 0 | Not formalized / not computable yet 2 | records_not_executable |
| keshanta | Sankhayana Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| loans | Muhurta Chintamani | 5 | Not formalized / not computable yet 3 | partial |
| loans | Muhurta Ganapati | 5 | Not formalized / not computable yet 1 | partial |
| medicine_preparation | Kalaprakasika | 6 | Not formalized / not computable yet 2 | partial |
| medicine_preparation | Muhurta Ganapati | 0 | Not formalized / not computable yet 1 | records_not_executable |
| mundan_chudakarana | Apastamba Grhyasutra | 1 | Not formalized / not computable yet 2 | partial |
| mundan_chudakarana | Asvalayana Grhyasutra | 2 | Not formalized / not computable yet 2, Filed as not a timing rule 1 | partial |
| mundan_chudakarana | Dharmasindhu | 6 | Not formalized / not computable yet 1 | partial |
| mundan_chudakarana | Garuda Purana | 0 | Not formalized / not computable yet 1 | records_not_executable |
| mundan_chudakarana | Manusmrti | 0 | Not formalized / not computable yet 1 | records_not_executable |
| mundan_chudakarana | Muhurta Chintamani | 6 | Not formalized / not computable yet 9 | partial |
| mundan_chudakarana | Muhurta Ganapati | 5 | Not formalized / not computable yet 2 | partial |
| mundan_chudakarana | Narada Samhita (Jyotisha) | 3 | Not formalized / not computable yet 4, Partial 1 | partial |
| mundan_chudakarana | Sankhayana Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| mundan_chudakarana | Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) | 0 | Filed as not a timing rule 1 | records_not_executable |
| namkarana | Apastamba Grhyasutra | 1 | Filed as not a timing rule 2 | partial |
| namkarana | Asvalayana Grhyasutra | 0 | Filed as not a timing rule 2 | records_not_executable |
| namkarana | BrhadaranyakaUpanisad | 0 | Filed as not a timing rule 1 | records_not_executable |
| namkarana | Dharmasindhu | 9 | Not formalized / not computable yet 5 | partial |
| namkarana | Narada Samhita (Jyotisha) | 2 | Not formalized / not computable yet 3, Partial 2 | partial |
| new_clothes | Muhurta Chintamani | 1 | Not formalized / not computable yet 1 | partial |
| new_grain_eating | Apastamba Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| new_grain_eating | Muhurta Chintamani | 4 | Partial 2 | partial |
| new_job | Muhurta Chintamani | 2 | Not formalized / not computable yet 2, Partial 1 | partial |
| nishkramana | Muhurta Chintamani | 1 | Not formalized / not computable yet 1 | partial |
| nishkramana | Muhurta Ganapati | 2 | Not formalized / not computable yet 1 | partial |
| nishkramana | Nirnayasindhu | 3 | Not formalized / not computable yet 5 | partial |
| ploughing | Muhurta Chintamani | 4 | Not formalized / not computable yet 3 | partial |
| property_purchase | Kalaprakasika | 2 | Filed as not a timing rule 1 | partial |
| pumsavana | Dharmasindhu | 6 | Not formalized / not computable yet 3 | partial |
| pumsavana | Garuda Purana | 0 | Not formalized / not computable yet 1 | records_not_executable |
| pumsavana | Muhurta Chintamani | 1 | Not formalized / not computable yet 1, Partial 1 | partial |
| pumsavana | Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) | 5 | Not formalized / not computable yet 1 | partial |
| royal_coronation | Muhurta Chintamani | 7 | Not formalized / not computable yet 3, Partial 2 | partial |
| royal_coronation | Narada Samhita (Jyotisha) | 0 | Not formalized / not computable yet 1 | records_not_executable |
| royal_coronation | Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) | 0 | Filed as not a timing rule 1 | records_not_executable |
| sagai_vagdana | Baudhayana Grhyasutra | 2 | Filed as not a timing rule 1, Partial 1 | partial |
| sagai_vagdana | Muhurta Chintamani | 2 | Filed as not a timing rule 2, Partial 1 | partial |
| sagai_vagdana | Muhurta Martanda (Narayana) | 0 | Not formalized / not computable yet 2 | records_not_executable |
| sagai_vagdana | Muhurta Prakasha (Chaturthi Lal, with Bhashatika) | 3 | Not formalized / not computable yet 1, Partial 2 | partial |
| sagai_vagdana | Narada Purana (Purvabhaga 1.56, jyotisha) | 2 | Filed as not a timing rule 2, Partial 5, Reading unresolved 1 | partial |
| sagai_vagdana | Samskara Ratnamala (Bhatta Gopinatha Dikshita) | 5 | Filed as not a timing rule 9, Partial 2 | partial |
| sagai_vagdana | Sankhayana Grhyasutra | 0 | Filed as not a timing rule 3 | records_not_executable |
| sagai_vagdana | Vidyamadhaviya (Vidyamadhava) | 3 | Partial 3 | partial |
| samavartana | Muhurta Chintamani | 0 | Not formalized / not computable yet 1 | records_not_executable |
| samavartana | Muhurta Ganapati | 0 | Not formalized / not computable yet 1 | records_not_executable |
| samavartana | Narada Samhita (Jyotisha) | 4 | Not formalized / not computable yet 1, Filed as not a timing rule 1, Partial 1 | partial |
| samavartana | Nirnayasindhu | 2 | Not formalized / not computable yet 3, Reading unresolved 1 | partial |
| shaving | Brhat Samhita (Varahamihira) | 0 | Not formalized / not computable yet 1 | records_not_executable |
| simantonnayana | Apastamba Grhyasutra | 2 | Not formalized / not computable yet 1, Filed as not a timing rule 3 | partial |
| simantonnayana | Asvalayana Grhyasutra | 3 | Filed as not a timing rule 4 | partial |
| simantonnayana | Chaturvarga Chintamani (Hemadri), Kalanirnaya portion | 11 | Not formalized / not computable yet 4, Partial 1 | partial |
| simantonnayana | Dharmasindhu | 4 | Not formalized / not computable yet 9 | partial |
| simantonnayana | Gobhila Grhyasutra | 3 | Filed as not a timing rule 2 | partial |
| simantonnayana | Hiranyakesi Grhyasutra | 1 | Filed as not a timing rule 2 | partial |
| simantonnayana | Kauthuma Grhyasutra | 1 | Not formalized / not computable yet 2, Filed as not a timing rule 1 | partial |
| simantonnayana | Muhurta Chintamani | 6 | Not formalized / not computable yet 4, Reading unresolved 2 | partial |
| simantonnayana | Muhurta Ganapati | 1 | Not formalized / not computable yet 1 | partial |
| simantonnayana | Muhurta Martanda (Narayana) | 4 | Partial 2, Reading unresolved 1 | partial |
| simantonnayana | Narada Purana (Purvabhaga 1.56, jyotisha) | 8 | Not formalized / not computable yet 3 | partial |
| simantonnayana | Narada Samhita (Jyotisha) | 4 | Not formalized / not computable yet 7, Reading unresolved 2 | partial |
| simantonnayana | Paraskara Grhyasutra (with Parisista) | 1 | Filed as not a timing rule 2 | partial |
| simantonnayana | Sankhayana Grhyasutra | 1 | Filed as not a timing rule 1 | partial |
| simantonnayana | Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) | 0 | Not formalized / not computable yet 1, Filed as not a timing rule 1 | records_not_executable |
| simantonnayana | Viramitrodaya, Samskara Prakasha (Mitra Mishra) | 9 | Not formalized / not computable yet 5, Filed as not a timing rule 1 | partial |
| simantonnayana | Visnu Smrti | 0 | OCR / witness damaged 1 | records_not_executable |
| sowing | Muhurta Chintamani | 2 | Not formalized / not computable yet 1 | partial |
| sowing | Muhurta Ganapati | 2 | Not formalized / not computable yet 1 | partial |
| sowing | Nirnayasindhu | 2 | Filed as not a timing rule 1 | partial |
| starting_medicine | Muhurta Chintamani | 3 | Not formalized / not computable yet 2 | partial |
| starting_medicine | Muhurta Ganapati | 3 | Not formalized / not computable yet 2 | partial |
| surgery_medical | Kalaprakasika | 4 | Not formalized / not computable yet 2 | partial |
| surgery_medical | Muhurta Ganapati | 2 | Not formalized / not computable yet 1 | partial |
| travel | Agni Purana | 3 | OCR / witness damaged 1 | partial |
| travel | Apastamba Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| travel | Asvalayana Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| travel | Brhadyatra (Varahamihira) | 10 | Not formalized / not computable yet 8, Filed as not a timing rule 1, Partial 6, Reading unresolved 2 | partial |
| travel | Garuda Purana | 2 | Not formalized / not computable yet 2 | partial |
| travel | Muhurta Chintamani | 8 | Not formalized / not computable yet 13, Filed as not a timing rule 1, Partial 3 | partial |
| travel | Muhurta Ganapati | 5 | Not formalized / not computable yet 5 | partial |
| travel | Muhurta Martanda (Narayana) | 0 | Filed as not a timing rule 3 | records_not_executable |
| travel | Muhurta Prakasha (Chaturthi Lal, with Bhashatika) | 0 | Filed as not a timing rule 1 | records_not_executable |
| travel | Narada Purana (Purvabhaga 1.56, jyotisha) | 8 | Not formalized / not computable yet 8, Filed as not a timing rule 3, Partial 3, Reading unresolved 1 | partial |
| travel | Sankhayana Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| travel | Unidentified travel compilation vv | 0 | Reading unresolved 3 | records_not_executable |
| travel | Valmiki Ramayana | 0 | Filed as not a timing rule 2 | records_not_executable |
| travel | Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) | 1 | Filed as not a timing rule 1 | partial |
| travel | Vidyamadhaviya (Vidyamadhava) | 1 | Not formalized / not computable yet 1, Partial 4 | partial |
| travel | Vishvakarma Prakasha (ch.10 Grihapravesha) | 1 | Partial 1 | partial |
| upakarma | Kalaprakasika | 12 | Not formalized / not computable yet 18, Filed as not a timing rule 3, Partial 2 | partial |
| upanayana | Asvalayana Grhyasutra | 2 | Not formalized / not computable yet 1, Filed as not a timing rule 3 | partial |
| upanayana | BaudhayanaDharmasutra | 1 | Not formalized / not computable yet 3 | partial |
| upanayana | Manusmrti | 0 | Not formalized / not computable yet 3 | records_not_executable |
| upanayana | Muhurta Chintamani | 8 | Not formalized / not computable yet 8, Reading unresolved 1 | partial |
| upanayana | Muhurta Ganapati | 6 | Not formalized / not computable yet 1, Reading unresolved 1 | partial |
| upanayana | Narada Samhita (Jyotisha) | 8 | Not formalized / not computable yet 5, Partial 2 | partial |
| upanayana | Sankhayana Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| upanayana | Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) | 0 | Filed as not a timing rule 1 | records_not_executable |
| upaveshana | Muhurta Chintamani | 3 | Not formalized / not computable yet 1, Filed as not a timing rule 1 | partial |
| upaveshana | Muhurta Ganapati | 1 | Not formalized / not computable yet 1, Filed as not a timing rule 1 | partial |
| vastu_shanti | Apastamba Grhyasutra | 0 | Filed as not a timing rule 1 | records_not_executable |
| vastu_shanti | Kamika Agama, Purva | 0 | Filed as not a timing rule 1 | records_not_executable |
| vastu_shanti | Muhurta Chintamani | 1 | Not formalized / not computable yet 2 | partial |
| vastu_shanti | Muhurta Ganapati | 1 | Filed as not a timing rule 1 | partial |
| vastu_shanti | Nirnayasindhu | 0 | Not formalized / not computable yet 1 | records_not_executable |
| vedarambha | Muhurta Chintamani | 0 | Reading unresolved 1 | records_not_executable |
| vidyarambha | Muhurta Chintamani | 4 | Filed as not a timing rule 1 | partial |
| vidyarambha | Muhurta Ganapati | 2 | Not formalized / not computable yet 1 | partial |
| vivah | Agni Purana | 12 | Not formalized / not computable yet 3, Filed as not a timing rule 2, OCR / witness damaged 1, Partial 5 | partial |
| vivah | Apastamba Grhyasutra | 3 | Not formalized / not computable yet 1 | partial |
| vivah | Asvalayana Grhyasutra | 2 | Filed as not a timing rule 1, Partial 2 | partial |
| vivah | Atharvaveda Samhita (Saunaka) | 0 | Filed as not a timing rule 1 | records_not_executable |
| vivah | Baudhayana Grhyasesasutra | 0 | Filed as not a timing rule 2 | records_not_executable |
| vivah | Baudhayana Grhyasutra | 2 | Filed as not a timing rule 1, Partial 1 | partial |
| vivah | Gobhila Grhyasutra | 1 | Partial 1 | partial |
| vivah | Kumarasambhava (Kalidasa) | 0 | Filed as not a timing rule 2 | records_not_executable |
| vivah | Mahabharata | 0 | Filed as not a timing rule 1 | records_not_executable |
| vivah | Muhurta Chintamani | 3 | Not formalized / not computable yet 16, Filed as not a timing rule 1, OCR / witness damaged 1, Reading unresolved 2 | partial |
| vivah | Muhurta Chintamani with Piyushadhara and Pitambara | 0 | Not formalized / not computable yet 1, Partial 2 | records_not_executable |
| vivah | Muhurta Martanda (Narayana) | 0 | Not formalized / not computable yet 2, Filed as not a timing rule 1, Partial 1 | records_not_executable |
| vivah | Muhurta Prakasha (Chaturthi Lal, with Bhashatika) | 0 | Filed as not a timing rule 1 | records_not_executable |
| vivah | Narada Purana (Purvabhaga 1.56, jyotisha) | 11 | Not formalized / not computable yet 18, Filed as not a timing rule 3, OCR / witness damaged 1, Partial 7 | partial |
| vivah | Narada Samhita (Jyotisha) | 2 | Partial 2, Reading unresolved 1 | partial |
| vivah | Nirnayasindhu | 4 | Not formalized / not computable yet 4 | partial |
| vivah | Rgveda Samhita | 0 | Filed as not a timing rule 1 | records_not_executable |
| vivah | Sankhayana Grhyasutra | 2 | Filed as not a timing rule 1, Partial 1 | partial |
| vivah | Valmiki Ramayana | 0 | Filed as not a timing rule 2 | records_not_executable |
| vivah | Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) | 0 | Filed as not a timing rule 1 | records_not_executable |
| vivah | Vivahapatala (Varahamihira) | 11 | Not formalized / not computable yet 18, Filed as not a timing rule 1, Partial 5, Reading unresolved 2 | partial |
| well_digging | Muhurta Chintamani | 1 | Not formalized / not computable yet 4 | partial |
| well_digging | Nirnayasindhu | 5 | Not formalized / not computable yet 1, Filed as not a timing rule 1 | partial |
| yajna_havan | Agni Purana | 0 | Filed as not a timing rule 2 | records_not_executable |
| yajna_havan | Kamika Agama, Purva | 0 | Filed as not a timing rule 1 | records_not_executable |
| yajna_havan | Muhurta Chintamani | 3 | Not formalized / not computable yet 4 | partial |
| yajna_havan | Muhurta Ganapati | 0 | Not formalized / not computable yet 2 | records_not_executable |
| yajna_havan | Nirnayasindhu | 0 | Not formalized / not computable yet 1 | records_not_executable |

## 3. Records, by activity and text

### annaprashana

#### Asvalayana Grhyasutra

* **ANNAPRASHANA-013** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Same ritual procedure for a girl; sutra does not establish an odd-month rule.  
  Quote: “āvṛtā.eva.kumāryai.”  
  Location: Asvalayana Grhyasutra1.16.6; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; research file `annaprashana.md#annaprashana-013`

#### Muhurta Chintamani

* **ANNAPRASHANA-005-P3C01** — Not formalized / not computable yet; factor `lagna`; witness typed witness.  
  Why: not computable: natal lagna is personal.  
  Text: Avoid the eighth of birth lagna, including amsha.  
  Quote: “रिक्तानन्दाष्टदर्शं हरिदिवसमथो सौरिभौमार्कवारान् लग्नं जन्मर्क्षलग्नाष्टमगृहलवगं मीनमेषालिकं च हित्वा षष्ठात्समे मास्यथ हि मृगदृशां पञ्चमादोजमासे नक्षत्रैः स्यात् स्थिराख्यैः समृदुलघुचरैर्बालकाऽन्नाशनं सत् १७”  
  Location: MC 5.17; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `annaprashana.md#annaprashana-005-p3c01`
* **ANNAPRASHANA-006-P3C01** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Tenth house empty.  
  Quote: “केन्द्रत्रिकोणसहजेषु शुभैः खशुद्धे लग्ने त्रिलाभरिपुगैश्च वदन्ति पापैः लग्नाष्टषष्ठरहितं शशिनं प्रशस्तं मैत्राम्बुपानिलजनुर्भमसच्च केचित् १८”  
  Location: MC 5.18; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `annaprashana.md#annaprashana-006-p3c01`
* **ANNAPRASHANA-006-P3C02** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Benefics kendra/trikona/third.  
  Quote: “केन्द्रत्रिकोणसहजेषु शुभैः खशुद्धे लग्ने त्रिलाभरिपुगैश्च वदन्ति पापैः लग्नाष्टषष्ठरहितं शशिनं प्रशस्तं मैत्राम्बुपानिलजनुर्भमसच्च केचित् १८”  
  Location: MC 5.18; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `annaprashana.md#annaprashana-006-p3c02`
* **ANNAPRASHANA-006-P3C03** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Malefics 3/6/11.  
  Quote: “केन्द्रत्रिकोणसहजेषु शुभैः खशुद्धे लग्ने त्रिलाभरिपुगैश्च वदन्ति पापैः लग्नाष्टषष्ठरहितं शशिनं प्रशस्तं मैत्राम्बुपानिलजनुर्भमसच्च केचित् १८”  
  Location: MC 5.18; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `annaprashana.md#annaprashana-006-p3c03`
* **ANNAPRASHANA-006-P3C04** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Moon not in 1/6/8.  
  Quote: “केन्द्रत्रिकोणसहजेषु शुभैः खशुद्धे लग्ने त्रिलाभरिपुगैश्च वदन्ति पापैः लग्नाष्टषष्ठरहितं शशिनं प्रशस्तं मैत्राम्बुपानिलजनुर्भमसच्च केचित् १८”  
  Location: MC 5.18; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `annaprashana.md#annaprashana-006-p3c04`

#### Muhurta Ganapati

* **ANNAPRASHANA-021** — Not formalized / not computable yet; factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: exemption note (asta not computed).  
  Text: Infant annaprashana included in exemption from Guru/Shukra asta.  
  Quote: “तथाऽन्नप्राशने शिशोः”  
  Location: Muhurta Ganapati 14.20; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `annaprashana.md#annaprashana-021`

#### Narada Samhita (Jyotisha)

* **ANNAPRASHANA-032** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Tenth clear.  
  Location: Narada Samhita (Jyotisha) 21.3; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `annaprashana.md#annaprashana-032`
* **ANNAPRASHANA-033** — Not formalized / not computable yet; factor `chandra_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Moon not12/6/8.  
  Location: Narada Samhita (Jyotisha) 21.5–6; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `annaprashana.md#annaprashana-033`
* **ANNAPRASHANA-034** — Not formalized / not computable yet; factor `tara_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Birth star explicitly favourable for chaula/pattabandha/annaprashana/upanayana; this record indexes only the named activity. Other rites adverse in same verse, not a universal janma-tara allowance.  
  Quote: “शुभदं जन्मनक्षत्र”  
  Location: Narada Samhita (Jyotisha) 22.4; printed126/PDF136; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `annaprashana.md#annaprashana-034`

#### Nirnayasindhu

* **ANNAPRASHANA-007-P3C02** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Laugakshi permits after teeth appear.  
  Quote: “षष्ठेन्नप्राशनंजातेषुदंतेषुवेति”  
  Location: Nirnayasindhu III purvardha, Annaprashana (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130710001733/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `annaprashana.md#annaprashana-007-p3c02`
* **ANNAPRASHANA-008-P3C01** — Filed as not a timing rule (re-check); factor `tara_bala`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Quoted Vasishtha: birth star favourable for annaprashana/upanayana/coronation; activity scope retained.  
  Quote: “बालान्नभुक्तौव्रतबंधनेचराजाभिषेकेखलुजन्मधिष्ण्यं शुभं”  
  Location: Nirnayasindhu III purvardha, Vasishtha (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130710001733/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `annaprashana.md#annaprashana-008-p3c01`
* **ANNAPRASHANA-008-P3C02** — Filed as not a timing rule (re-check); factor `tara_bala`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Same quoted authority: birth star unfavourable for marriage/simanta/travel; contrasting scope evidence, not annaprashana ban.  
  Quote: “बालान्नभुक्तौव्रतबंधनेचराजाभिषेकेखलुजन्मधिष्ण्यं शुभं”  
  Location: Nirnayasindhu III purvardha, Vasishtha (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130710001733/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `annaprashana.md#annaprashana-008-p3c02`

#### Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)

* **ANNAPRASHANA-019** — Filed as not a timing rule (re-check); factor `tara_bala`; witness visually checked scan.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Birth star favourable in the four explicitly named rites (annabhukti/chaula/vratabandha/coronation).  
  Quote: “शुभं”  
  Location: VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42; https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina; edition: VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; research file `annaprashana.md#annaprashana-019`

### bath_after_illness

#### Nirnayasindhu

* **BATH_AFTER_ILLNESS-001-P3C03** — Reading unresolved; factor `paksha`; witness typed witness.  
  Why: not computable: translation conflict.  
  Text: Next Sanskrit reads bahula, Marathi reads Shukla; unresolved translation conflict, not an implementable choice.  
  Quote: “चरेविलग्नेरविभौमवारेरिक्तेतिथौस्याद्बहुलेचपक्षे”  
  Location: Nirnayasindhu III purvardha, Arogya-snana (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130731000107/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `bath_after_illness.md#bath_after_illness-001-p3c03`

### bhoomi_pujan_shilanyas

#### Apastamba Grhyasutra

* **BHOOMI_PUJAN_SHILANYAS-007** — Filed as not a timing rule (re-check); factor `ritual_location`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: House-site slope south/west in this house-building rite; record as ritual prescription, not engineering advice.  
  Quote: “dakṣiṇāpratyakpravaṇam”  
  Location: Apastamba Grhyasutra17.1; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm; edition: GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; research file `bhoomi_pujan_shilanyas.md#bhoomi_pujan_shilanyas-007`

#### Gobhila Grhyasutra

* **BHOOMI_PUJAN_SHILANYAS-020** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Gobhila: door to the east for fame/strength, north for sons and cattle, south for all desires; not a west-facing door. Building orientation, not entry direction.  
  Quote: “na pratyagdvāraṃ kurvīta”  
  Location: Gobhila Grhyasutra 4.7.15–18; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/sv/gobhgs/gobhg.htm; edition: TITUS typed e-text, F. Knauer ed.; TITUS numbering; no print-page collation; research file `bhoomi_pujan_shilanyas.md#bhoomi_pujan_shilanyas-020`

#### Muhurta Chintamani

* **BHOOMI_PUJAN_SHILANYAS-002** — Reading unresolved; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Reject Sun/Tue,rikta,amavasya; lagna not movable; no panchaka; benefics exclude8/12, malefics3/6/11. Full exact compound in 12.18 merits commentary collation.  
  Quote: “भौमार्करिक्तामाद्यूने चरोनेऽङ्गे विपञ्चके”  
  Location: MC 12.18; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `bhoomi_pujan_shilanyas.md#bhoomi_pujan_shilanyas-002`
* **BHOOMI_PUJAN_SHILANYAS-003** — Reading unresolved; factor `masa`; witness typed witness.  
  Why: not computable: door orientation input not modelled.  
  Text: Door orientation conditioned by solar and lunar month, with alternative authors in12.16. Do NOT reduce these verses to month-only whitelist.  
  Quote: “कुम्भेऽर्के फाल्गुने प्रागपरमुखगृहं श्रावणे सिंहककर्योः पौषे नक्रे च याम्योत्तरमुखसदनं गोजगेऽर्के च राधे मार्गे जूकालिगे सद् ध्रुवमृदुवरुणस्वातिवस्वर्कपुष्यैः सूतीगेहं त्वदित्यां हरिभविधिभयोस्तत्र शस्तः प्रवेशः १५”  
  Location: MC 12.15–17; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `bhoomi_pujan_shilanyas.md#bhoomi_pujan_shilanyas-003`
* **BHOOMI_PUJAN_SHILANYAS-004** — Reading unresolved; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Rahu-mukha direction and digging side in12.19; vrsavastu chakra12.13–14. Diagram and index expansion U.  
  Quote: “देवालये गेहविधौ जलाशये राहोर्मुखं शम्भुदिशो विलोमतः मीनार्कसिंहार्कमगार्कतस्त्रिभे खाते मुखात् पृष्ठविदिक्शुभा भवेत् १९”  
  Location: MC 12.13–14,19; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `bhoomi_pujan_shilanyas.md#bhoomi_pujan_shilanyas-004`

#### Narada Samhita (Jyotisha)

* **BHOOMI_PUJAN_SHILANYAS-013** — Reading unresolved; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Stake-installation/house commencement: Sun/Mars not lagna; Moon not eighth; the root additionally mentions ayuh-sthana and the Hindi differs in house wording. Keep this as an unresolved bundled house-purity assertion, not three guessed executable predicates.  
  Location: Narada Samhita (Jyotisha) 31.42; printed199/PDF209; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `bhoomi_pujan_shilanyas.md#bhoomi_pujan_shilanyas-013`
* **BHOOMI_PUJAN_SHILANYAS-014** — Filed as not a timing rule (re-check); factor `sequence`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Install the stake under benefic aspect, then perform punyahavachana and auspicious songs. Stage-sequence only.  
  Location: Narada Samhita (Jyotisha) 31.43; printed199/PDF209; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `bhoomi_pujan_shilanyas.md#bhoomi_pujan_shilanyas-014`
* **BHOOMI_PUJAN_SHILANYAS-015** — Reading unresolved; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: House commencement: benefics in kendras/dhana (2), with11 also named by Hindi; malefics3/6/11. Moon-house clause is UNVERIFIED and not numerically decoded here. This witness-interpretation table is not silently corrected from other house rules.  
  Location: Narada Samhita (Jyotisha) 31.44; printed199/PDF209; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `bhoomi_pujan_shilanyas.md#bhoomi_pujan_shilanyas-015`
* **BHOOMI_PUJAN_SHILANYAS-016** — Filed as not a timing rule (re-check); factor `ritual_location`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: House allocation: kitchen SE, sleeping S, weapons SW in31.60. Remaining bath/storage/grain/money/shrine sequence of31.60–62 requires further compound/direction collation and is UNVERIFIED here. No complete room plan or building-safety standard asserted.  
  Location: Narada Samhita (Jyotisha) 31.60–62; printed201/PDF211; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `bhoomi_pujan_shilanyas.md#bhoomi_pujan_shilanyas-016`

#### Nirnayasindhu

* **BHOOMI_PUJAN_SHILANYAS-006** — Reading unresolved; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Pausha/Ashadha prohibitions scoped to principal house; allowed road-house/mathas. Kumbha month allowed buildings except granary; kitchen/dining have separate months. This is the source’s own scope interpretation, not corpus reconciliation.  
  Quote: “पौषाषाढनिषेधस्तुप्रधानगृहपरः नप्रधानगृहारंभंकुर्यात्पौषेशुचावपीतितत्रैवोक्तेः”  
  Location: Nirnayasindhu III purvardha, Kaladarsha / Karanatantra (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130731000349/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `bhoomi_pujan_shilanyas.md#bhoomi_pujan_shilanyas-006`

#### Paraskara Grhyasutra (with Parisista)

* **BHOOMI_PUJAN_SHILANYAS-019** — Not formalized / not computable yet; factor `tithi`; witness typed witness.  
  Why: not computable: punya day: no classical definition.  
  Text: Paraskara: build the house on a puṇya day (tithi/day class not specified).  
  Quote: “puṇyāhe śālāṃ kārayet”  
  Location: Paraskara Grhyasutra (with Parisista) 3.4.2; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvw/pargs/pargs.htm; edition: TITUS typed e-text, M.G. Bakre ed.; TITUS numbering; no print-page collation; research file `bhoomi_pujan_shilanyas.md#bhoomi_pujan_shilanyas-019`

### boat_building

#### Muhurta Chintamani

* **BOAT_BUILDING-001-P3C01** — Not formalized / not computable yet; factor `nakshatra`; witness typed witness.  
  Why: not computable: exclusion expression unparsed.  
  Text: Unexpanded exclusion expression yamya-traya-vishakhendra-sarpa-pitryesha retained; exact parsing unresolved.  
  Quote: “याम्यत्रयविशाखेन्द्रसार्पपित्र्येशभिन्नभे भृग्वीज्यार्कदिने नौकाघटनं सत्तनौ शुभम् ३८”  
  Location: MC 2.38; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `boat_building.md#boat_building-001-p3c01`
* **BOAT_BUILDING-001-P3C03** — Partial (a list, span, class or table is missing); factor `lagna`; witness typed witness.  
  Why: not computable: good lagna class not stated.  
  Text: Good lagna.  
  Quote: “याम्यत्रयविशाखेन्द्रसार्पपित्र्येशभिन्नभे भृग्वीज्यार्कदिने नौकाघटनं सत्तनौ शुभम् ३८”  
  Location: MC 2.38; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `boat_building.md#boat_building-001-p3c03`

#### Muhurta Ganapati

* **BOAT_BUILDING-004** — Partial (a list, span, class or table is missing); factor `lagna`; witness typed witness.  
  Why: not computable: good lagna class not stated.  
  Text: Good lagna for making/launching boat; not a modern navigational safety rule.  
  Quote: “नावो घट्टनं तारणं”  
  Location: Muhurta Ganapati 11.110; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-11?page=2; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `boat_building.md#boat_building-004`

### bride_entry

#### Mahabharata

* **BRIDE_ENTRY-013** — Filed as not a timing rule (re-check); factor `other_doshas`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Star-passage (insertion @107 after 1.199.22, not constituted text): Kunti with the bride to be taken to Pandu's residence on an auspicious karana, muhurta, nakshatra and tithi.  
  Quote: “karaṇena muhūrtena nakṣatreṇa tithau śubhe”  
  Location: Mahabharata 1.199.22@107_0012; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/mbh_01_u.htm; edition: GRETIL/BORI electronic text 1999 (Tokunaga et al., rev. J. Smith) of the Critical Edition; star-passages (*/@ numbers) are NOT constituted text; research file `bride_entry.md#bride_entry-013`

#### Manava Grhyasutra

* **BRIDE_ENTRY-006** — Partial (a list, span, class or table is missing); factor `time_of_day`; witness typed witness.  
  Why: not computable: evening junction span not stated.  
  Text: Manava: at the junction of the latter part of the day (evening twilight) he should bring (the bride) into the house.  
  Quote: “aparasminnahaḥ saṃdhau gṛhānpratipādayīta”  
  Location: Manava Grhyasutra ManGS_1,14.1; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_mAnavagRhyasUtra-maitrAyaNIyamAnavagRhyasUtra.htm; edition: GRETIL typed e-text, Sansknet input from R.H. Sastri ed.; GRETIL labels (labels follow the sutra in the e-text); research file `bride_entry.md#bride_entry-006`
* **BRIDE_ENTRY-011** — Partial (a list, span, class or table is missing); factor `time_of_day`; witness typed witness.  
  Why: not computable: sunset arrival (instant, not a span).  
  Text: Manava: they enter the village with the cows at sunset, or according to the word of Brahmins.  
  Quote: “gobhiḥ sahāstāmite grāmaṃ praviśanti brāhmaṇavacanādvā”  
  Location: Manava Grhyasutra ManGS_1,13.19; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_mAnavagRhyasUtra-maitrAyaNIyamAnavagRhyasUtra.htm; edition: GRETIL typed e-text, Sansknet input from R.H. Sastri ed.; GRETIL labels (labels follow the sutra in the e-text); research file `bride_entry.md#bride_entry-011`

#### Muhurta Chintamani

* **BRIDE_ENTRY-001-P3C03** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: After fifth year unrestricted by this particular elapsed-time rule.  
  Quote: “समाद्रिपञ्चाङ्कदिने विवाहाद्वधूप्रवेशोऽष्टिदिनान्तराले शुभः परस्ताद्विषमाद्बमासदिनेऽक्षवर्षात्परतो यथेष्टम् १”  
  Location: MC 7.1; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `bride_entry.md#bride_entry-001-p3c03`

#### Varaha Grhyasutra

* **BRIDE_ENTRY-009** — Partial (a list, span, class or table is missing); factor `time_of_day`; witness typed witness.  
  Why: not computable: evening junction span not stated.  
  Text: Varaha: the bride is brought into the house at the junction of the latter part of the day.  
  Quote: “aparasyāhnaḥ saṃdhikāle gṛhān prapādayet”  
  Location: Varaha Grhyasutra VGrs_15.14; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_vArAhagRhyasUtra.htm; edition: GRETIL typed e-text, input O. Hellwig from Raghu Vira ed.; GRETIL labels (labels follow the sutra in the e-text); research file `bride_entry.md#bride_entry-009`

### business_shop_opening

#### Muhurta Chintamani

* **BUSINESS_SHOP_OPENING-001-P3C05** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Moon/Venus in lagna.  
  Quote: “विपणिर्मित्रध्रुवक्षिग्रभैः”  
  Location: MC 2.17; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `business_shop_opening.md#business_shop_opening-001-p3c05`
* **BUSINESS_SHOP_OPENING-001-P3C06** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Malefics not in 8/12.  
  Quote: “विपणिर्मित्रध्रुवक्षिग्रभैः”  
  Location: MC 2.17; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `business_shop_opening.md#business_shop_opening-001-p3c06`
* **BUSINESS_SHOP_OPENING-001-P3C07** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Benefics in 2/11/10.  
  Quote: “विपणिर्मित्रध्रुवक्षिग्रभैः”  
  Location: MC 2.17; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `business_shop_opening.md#business_shop_opening-001-p3c07`

### cattle_trade

#### Jyotirnibandha

* **CATTLE_TRADE-003** — Not formalized / not computable yet; factor `other_doshas`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Cattle-work section excludes sankranti; no universal ban on all activities inferred.  
  Quote: “संक्रान्ति”  
  Location: Jyotirnibandha Go-kraya-vikraya-adi section v2, printed228/PDF253; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U (U or unnumbered section — retain literal citation); https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H; edition: Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U; research file `cattle_trade.md#cattle_trade-003`

### chhathi_shashthi_puja

#### Baudhayaniya Brahmakarmasamuccaya

* **CHHATHI_SHASHTHI_PUJA-019** — Filed as not a timing rule (re-check); factor `scope`; witness typed witness.  
  Why: not a gating rule: NON_GATING:SCOPE_NOTE.  
  Text: Within this paddhati, pradosha is quoted from Samskararatnamala and first yama appears in the operative procedure; precedence between the two named windows is unstated. Do not substitute a universal48-minute interval.  
  Location: Baudhayaniya Brahmakarmasamuccaya Samskarakanda21 quoted ratnamala + operative procedure; https://vishvasa.github.io/vedAH_yajuH/taittirIyam/sUtram/baudhAyanaH/gRhyam/paddhatiH/brahma-karma-samuchchayaH/2_saMskArakANDam/21_ShaShThIpUjA/; edition: Vishvasa typed Samskarakanda21; print imprint U; not direct Baudhayana Grhyasutra; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-019`

#### Brahma Purana

* **CHHATHI_SHASHTHI_PUJA-034** — Filed as not a timing rule (re-check); factor `event_relative_day`; witness typed witness.  
  Why: not a gating rule: narrative attestation, not a rule.  
  Text: Brahma Purana narrative: on the sixth day after birth Pradyumna was taken from the lying-in room by Shambara (narrative attestation of sixth-day danger, not a rule).  
  Quote: “ṣaṣṭhe 'hni jātamātre tu pradyumnaṃ sūtikāgṛhāt”  
  Location: Brahma Purana BrP_200.2; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_brahmapurANa-1-246.htm; edition: GRETIL e-text, data entry P. Schreiner and R. Soehnen-Thieme; GRETIL labels; not print-collated; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-034`

#### Brahmavaivartapurana

* **CHHATHI_SHASHTHI_PUJA-002** — Filed as not a timing rule (re-check); factor `event_relative_day`; witness typed witness.  
  Why: not a gating rule: distinct event (21st day).  
  Text: The same verse also prescribes worship on the twenty-first day; distinct event from neonatal sixth-day worship.  
  Quote: “चैकविंशतिवासरे”  
  Location: Brahmavaivartapurana2.43.46; https://www.satsangdhara.net/brahmaV/adhyaya-02-43.htm; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-002`
* **CHHATHI_SHASHTHI_PUJA-003** — Filed as not a timing rule (re-check); factor `tithi`; witness typed witness.  
  Why: not a gating rule: monthly festival, not the neonatal rite.  
  Text: Monthly Shukla Shashthi festival is separately prescribed; do not transfer this lunar-tithi condition to the neonatal sixth-day clause.  
  Quote: “प्रतिमासेषु शुक्लषष्ठ्यां”  
  Location: Brahmavaivartapurana2.43.45; https://www.satsangdhara.net/brahmaV/adhyaya-02-43.htm; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-003`
* **CHHATHI_SHASHTHI_PUJA-008** — Filed as not a timing rule (re-check); factor `ritual_location`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Neonatal rite in the lying-in room (location clause separate from day6).  
  Quote: “सूतिकागारे”  
  Location: Brahmavaivartapurana2.43.46; typed edition unspecified; https://www.satsangdhara.net/brahmaV/adhyaya-02-43.htm; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-008`
* **CHHATHI_SHASHTHI_PUJA-009** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Puja representation may be on salagrama, pot, banyan base OR a wall doll; alternatives preserved, not jointly required.  
  Quote: “शालग्रामे घटे वाऽथ वटमूले”  
  Location: Brahmavaivartapurana2.43.49; https://www.satsangdhara.net/brahmaV/adhyaya-02-43.htm; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-009`
* **CHHATHI_SHASHTHI_PUJA-011** — Filed as not a timing rule (re-check); factor `deity`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Purana identifies Shashthi as Devaseṇa, wife of Skanda; preserve named identity without harmonizing with modern Katyayani description.  
  Quote: “देवसेनाभिधा च सा”  
  Location: Brahmavaivartapurana2.43.4–6; typed edition U; https://www.satsangdhara.net/brahmaV/adhyaya-02-43.htm; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-011`

#### Markandeya Purana

* **CHHATHI_SHASHTHI_PUJA-036** — Filed as not a timing rule (re-check); factor `ritual_location`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: The lying-in room must not lack fire, water, incense, lamp, weapon, pestle, ashes and mustard; otherwise the Jataharini takes the child — protect it carefully (neonatal period generally; the 6th day is not named).  
  Quote: “tasmāt saṃrakṣaṇaṃ kāryaṃ yatnataḥ sūtikāgṛhe”  
  Location: Markandeya Purana markp_51.105–107; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_mArkaNDeyapurANa1-93.htm; edition: GRETIL e-text, Sansknet input; source field blank; GRETIL labels; not print-collated; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-036`
* **CHHATHI_SHASHTHI_PUJA-037** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Same Markandeya passage: required items in the lying-in room (fire, water, incense, lamp, weapon, pestle, ashes, mustard).  
  Quote: “agnyambuśūnye ca tathā vidhūpe sūtikāgṛhe”  
  Location: Markandeya Purana markp_51.105; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_mArkaNDeyapurANa1-93.htm; edition: GRETIL e-text, Sansknet input; source field blank; GRETIL labels; not print-collated; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-037`

#### Muhurta Ganapati

* **CHHATHI_SHASHTHI_PUJA-013** — Not formalized / not computable yet; factor `event_relative_day`; witness typed witness.  
  Why: stage outside the activity's main rite: jivanti_fifth_day.  
  Text: Fifth day from birth: worship Jivanti; distinguish from sixth-day Shashthi.  
  Quote: “जन्मतः पंचमे घस्रे”  
  Location: Muhurta Ganapati 14.42; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-013`
* **CHHATHI_SHASHTHI_PUJA-014** — Not formalized / not computable yet; factor `time_of_day`; witness typed witness.  
  Why: stage outside the activity's main rite: jivanti_fifth_day.  
  Text: Fifth-day Jivanti worship at night.  
  Quote: “जीवंत्याः पूजनं निशि”  
  Location: Muhurta Ganapati 14.42; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-014`
* **CHHATHI_SHASHTHI_PUJA-016** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Sixth-day observance includes songs and vigil; the night modifier is explicit for fifth-day clause, while vigil is prescribed for sixth.  
  Quote: “गीतैर्जागरणादिभिः”  
  Location: Muhurta Ganapati 14.42; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-016`

#### Samskara Ganapati (Ramakrishna Pandit)

* **CHHATHI_SHASHTHI_PUJA-038** — Filed as not a timing rule (re-check); factor `deity`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Janmada goddesses dwelling in the lying-in room; purity is declared at birth for their worship (Vyasa, quoted).  
  Quote: “सूतिकावासनिलया जन्मदा नाम देवताः”  
  Location: Samskara Ganapati (Ramakrishna Pandit) pdf 506 (p.448); https://archive.org/details/in.ernet.dli.2015.485512; edition: Digital Library of India scan 2015.485512 (archive.org); pdf 506-507 = printed pp.448-449; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-038`
* **CHHATHI_SHASHTHI_PUJA-039** — Not formalized / not computable yet; factor `event_relative_day`; witness visually checked scan.  
  Why: stage outside the activity's main rite: birth_impurity_exemption.  
  Text: On the 1st, 6th and 10th day there is no birth-impurity for a son's birth (for the stated acts).  
  Quote: “प्रथमे दिवसे षष्ठे दशमे चैव सर्वदा”  
  Location: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449); https://archive.org/details/in.ernet.dli.2015.485512; edition: Digital Library of India scan 2015.485512 (archive.org); pdf 506-507 = printed pp.448-449; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-039`
* **CHHATHI_SHASHTHI_PUJA-040** — Not formalized / not computable yet; factor `event_relative_day`; witness visually checked scan.  
  Why: stage outside the activity's main rite: gold_gift, bali_and_food_gift.  
  Text: Gold gift on the 1st, 6th or 7th; bali and food-gift on the 10th.  
  Quote: “दद्यात्तु प्रथमे हेम षष्ठे वा सप्तमेऽपि वा”  
  Location: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449); https://archive.org/details/in.ernet.dli.2015.485512; edition: Digital Library of India scan 2015.485512 (archive.org); pdf 506-507 = printed pp.448-449; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-040`
* **CHHATHI_SHASHTHI_PUJA-042** — Filed as not a timing rule (re-check); factor `deity`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Worship the eight dikpalas at the 6th-night bali (Nibandhasara, quoted).  
  Quote: “अर्चयेदष्टदिक्पालान्”  
  Location: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449); https://archive.org/details/in.ernet.dli.2015.485512; edition: Digital Library of India scan 2015.485512 (archive.org); pdf 506-507 = printed pp.448-449; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-042`
* **CHHATHI_SHASHTHI_PUJA-043** — Filed as not a timing rule (re-check); factor `procedure`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Vigil with lamps and peace-recitations; figures/collyrium at the door (Nibandhasara, quoted).  
  Quote: “कृत्वा जागरणं दीपैः सूक्तैश्च शान्तिपाठकैः”  
  Location: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449); https://archive.org/details/in.ernet.dli.2015.485512; edition: Digital Library of India scan 2015.485512 (archive.org); pdf 506-507 = printed pp.448-449; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-043`
* **CHHATHI_SHASHTHI_PUJA-045** — Filed as not a timing rule (re-check); factor `procedure`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Men with weapons and women with dance/song keep vigil at night (same quotation; reading "janmadanam tatha balih" noted as variant).  
  Quote: “पुरुषाः शस्त्रहस्ताश्च नृत्यगीतैश्च योषितः”  
  Location: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449); https://archive.org/details/in.ernet.dli.2015.485512; edition: Digital Library of India scan 2015.485512 (archive.org); pdf 506-507 = printed pp.448-449; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-045`
* **CHHATHI_SHASHTHI_PUJA-048** — Filed as not a timing rule (re-check); factor `deity`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Vighnesha (Ganesha) worshipped on the 7th-day protection (Narada, quoted).  
  Quote: “सायाह्ने पूज्य विघ्नेशमपूपैश्च पृथग्विधैः”  
  Location: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449); https://archive.org/details/in.ernet.dli.2015.485512; edition: Digital Library of India scan 2015.485512 (archive.org); pdf 506-507 = printed pp.448-449; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-048`

#### Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga)

* **CHHATHI_SHASHTHI_PUJA-023** — Filed as not a timing rule (re-check); factor `sequence`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Sequence opens with Ganapati puja and kalasha-sthapana as subsidiary steps, then Kshetrapala and other deities with bali.  
  Quote: “तदङ्गतया निर्विघ्नार्थं गणपतिपूजनं कलशस्थापनं च करिष्ये”  
  Location: Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) Prathama kanda 16, printed p.454; https://archive.org/details/in.ernet.dli.2015.485512; edition: Pandit Sri Rama Krsna, 1938 (DLI 2015.485512 catalogue data; imprint not title-page collated). Prathama kanda, sodasi kandika (Shashthi-puja), printed pp.454-46; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-023`
* **CHHATHI_SHASHTHI_PUJA-024** — Filed as not a timing rule (re-check); factor `ritual_location`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: After washing hands and feet, Ganapati is worshipped at the house door.  
  Quote: “गृहद्वारमागत्य गणपतिं पूजयेत्”  
  Location: Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) Prathama kanda 16, printed p.456; https://archive.org/details/in.ernet.dli.2015.485512; edition: Pandit Sri Rama Krsna, 1938 (DLI 2015.485512 catalogue data; imprint not title-page collated). Prathama kanda, sodasi kandika (Shashthi-puja), printed pp.454-46; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-024`
* **CHHATHI_SHASHTHI_PUJA-025** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Kshetrapala is worshipped on the right side of the door and Durga on the left side (relative to the door, not a compass direction).  
  Quote: “ततो द्वारदक्षिणप्रदेशे क्षेत्रपालं पूजयेत्”  
  Location: Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) Prathama kanda 16, printed p.456; https://archive.org/details/in.ernet.dli.2015.485512; edition: Pandit Sri Rama Krsna, 1938 (DLI 2015.485512 catalogue data; imprint not title-page collated). Prathama kanda, sodasi kandika (Shashthi-puja), printed pp.454-46; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-025`
* **CHHATHI_SHASHTHI_PUJA-026** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Durga on the left side of the door (pairs with S5).  
  Quote: “ततो वामद्वारप्रदेशे दुर्गां पूजयेत्”  
  Location: Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) Prathama kanda 16, printed p.456; https://archive.org/details/in.ernet.dli.2015.485512; edition: Pandit Sri Rama Krsna, 1938 (DLI 2015.485512 catalogue data; imprint not title-page collated). Prathama kanda, sodasi kandika (Shashthi-puja), printed pp.454-46; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-026`
* **CHHATHI_SHASHTHI_PUJA-027** — Filed as not a timing rule (re-check); factor `sequence`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Then the seven mothers beginning with Nandini at the door; afterwards the worshipper enters the house to worship Shashthi.  
  Quote: “ततो द्वारे नन्दिन्यादिसप्तमातृपूजनम्”  
  Location: Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) Prathama kanda 16, printed pp.456-457; https://archive.org/details/in.ernet.dli.2015.485512; edition: Pandit Sri Rama Krsna, 1938 (DLI 2015.485512 catalogue data; imprint not title-page collated). Prathama kanda, sodasi kandika (Shashthi-puja), printed pp.454-46; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-027`
* **CHHATHI_SHASHTHI_PUJA-028** — Filed as not a timing rule (re-check); factor `ritual_location`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Shashthi Devi is worshipped inside the house (gṛhamadhya); the new lying-in room is to be decorated.  
  Quote: “ततो गृहमध्ये प्रविश्य षष्ठीं देवीं पूजयेत्”  
  Location: Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) Prathama kanda 16, printed p.457; https://archive.org/details/in.ernet.dli.2015.485512; edition: Pandit Sri Rama Krsna, 1938 (DLI 2015.485512 catalogue data; imprint not title-page collated). Prathama kanda, sodasi kandika (Shashthi-puja), printed pp.454-46; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-028`
* **CHHATHI_SHASHTHI_PUJA-029** — Filed as not a timing rule (re-check); factor `ritual_location`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: The new lying-in room (sūtikāgṛha) is to be adorned.  
  Quote: “नवसूतिकागृहं भूषितं कार्यम्”  
  Location: Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) Prathama kanda 16, printed p.457; https://archive.org/details/in.ernet.dli.2015.485512; edition: Pandit Sri Rama Krsna, 1938 (DLI 2015.485512 catalogue data; imprint not title-page collated). Prathama kanda, sodasi kandika (Shashthi-puja), printed pp.454-46; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-029`
* **CHHATHI_SHASHTHI_PUJA-030** — Filed as not a timing rule (re-check); factor `regional`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:SCOPE_NOTE.  
  Text: The source itself says that the worship of these (preceding door deities etc.) is a certain local custom (deśācāra); no region named.  
  Quote: “एतेषां पूजनादि कश्चिद्देशाचारः”  
  Location: Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) Prathama kanda 16, printed p.457; https://archive.org/details/in.ernet.dli.2015.485512; edition: Pandit Sri Rama Krsna, 1938 (DLI 2015.485512 catalogue data; imprint not title-page collated). Prathama kanda, sodasi kandika (Shashthi-puja), printed pp.454-46; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-030`
* **CHHATHI_SHASHTHI_PUJA-031** — Filed as not a timing rule (re-check); factor `deity`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: The deities of the main sankalpa are Shashthi Devi and Jivantika.  
  Quote: “षष्ठीदेव्याः जीवन्तिकायाश्च”  
  Location: Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) Prathama kanda 16, printed p.457; https://archive.org/details/in.ernet.dli.2015.485512; edition: Pandit Sri Rama Krsna, 1938 (DLI 2015.485512 catalogue data; imprint not title-page collated). Prathama kanda, sodasi kandika (Shashthi-puja), printed pp.454-46; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-031`
* **CHHATHI_SHASHTHI_PUJA-032** — Not formalized / not computable yet; factor `apavada`; witness visually checked scan.  
  Why: stage outside the activity's main rite: birth_impurity_gift_exchange.  
  Text: During birth impurity, giving and receiving gifts is not faulty on the 1st, 5th, 6th and 10th days; food is excluded.  
  Quote: “जननाशौचमध्ये प्रथमपञ्चमषष्ठदशमदिनेषु दाने प्रतिग्रहे च न दोषः”  
  Location: Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) Prathama kanda 16, printed p.460; https://archive.org/details/in.ernet.dli.2015.485512; edition: Pandit Sri Rama Krsna, 1938 (DLI 2015.485512 catalogue data; imprint not title-page collated). Prathama kanda, sodasi kandika (Shashthi-puja), printed pp.454-46; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-032`
* **CHHATHI_SHASHTHI_PUJA-033** — Filed as not a timing rule (re-check); factor `sequence`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: After Shashthi puja, dakshina to Brahmins "for completeness of the Shashthi-puja done this night".  
  Quote: “अस्यां रात्रौ कृतषष्ठीपूजनसाङ्गतासिद्ध्यर्थं”  
  Location: Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) Prathama kanda 16, printed p.460; https://archive.org/details/in.ernet.dli.2015.485512; edition: Pandit Sri Rama Krsna, 1938 (DLI 2015.485512 catalogue data; imprint not title-page collated). Prathama kanda, sodasi kandika (Shashthi-puja), printed pp.454-46; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-033`

#### Samskara Kaustubha (Anantadeva)

* **CHHATHI_SHASHTHI_PUJA-050** — Not formalized / not computable yet; factor `event_relative_day`; witness visually checked scan.  
  Why: stage outside the activity's main rite: birth_impurity_exemption.  
  Text: The "ca" extends the no-impurity days to the 5th and 8th as well (commentary on the 1st/6th/10th rule).  
  Quote: “चकारात्पंचमाष्टमयोरपि”  
  Location: Samskara Kaustubha (Anantadeva) pdf 144 (f.61); https://archive.org/details/samskarakaustubhaanatadevaed.wasudevalakshmanashastripaniskarnirnayasagarpress1916; edition: Nirnayasagar Press 1916, ed. Wasudev Laxman Shastri Panshikar; pdf 144 = folio 61; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-050`
* **CHHATHI_SHASHTHI_PUJA-051** — Filed as not a timing rule (re-check); factor `deity`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Janmada deities: Skanda, Raka etc., and Jivantika; Shashthi also called Jivanti, Skanda, Raka, Anumati, Sinivali, Kuhu, Bhagavati on the sword etc.  
  Quote: “स्कंदस्वराकादीनांजन्मदानांजीवंतिकायाश्चपूजनंकरिष्ये”  
  Location: Samskara Kaustubha (Anantadeva) pdf 144 (f.61); https://archive.org/details/samskarakaustubhaanatadevaed.wasudevalakshmanashastripaniskarnirnayasagarpress1916; edition: Nirnayasagar Press 1916, ed. Wasudev Laxman Shastri Panshikar; pdf 144 = folio 61; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-051`
* **CHHATHI_SHASHTHI_PUJA-052** — Filed as not a timing rule (re-check); factor `ritual_location`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Images drawn on the wall (or on rice heaps) for the Janmada worship.  
  Quote: “ततःकुड्यादिलिखितप्रतिमासुतंदुलपुंजेषुवाजन्मदाः”  
  Location: Samskara Kaustubha (Anantadeva) pdf 144 (f.61); https://archive.org/details/samskarakaustubhaanatadevaed.wasudevalakshmanashastripaniskarnirnayasagarpress1916; edition: Nirnayasagar Press 1916, ed. Wasudev Laxman Shastri Panshikar; pdf 144 = folio 61; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-052`
* **CHHATHI_SHASHTHI_PUJA-053** — Filed as not a timing rule (re-check); factor `procedure`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Father etc. of the child performs achamana and desha-kala sankirtana, then worships (procedure start).  
  Quote: “कुमारस्यपित्रादिराचमनादिदेशकालसंकीर्तनांते”  
  Location: Samskara Kaustubha (Anantadeva) pdf 144 (f.61); https://archive.org/details/samskarakaustubhaanatadevaed.wasudevalakshmanashastripaniskarnirnayasagarpress1916; edition: Nirnayasagar Press 1916, ed. Wasudev Laxman Shastri Panshikar; pdf 144 = folio 61; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-053`

#### Vishnu Purana

* **CHHATHI_SHASHTHI_PUJA-035** — Filed as not a timing rule (re-check); factor `event_relative_day`; witness typed witness.  
  Why: not a gating rule: narrative attestation, not a rule.  
  Text: Visnu Purana parallel narrative (5.27.3).  
  Quote: “ṣaṣṭhehni jātamātraṃ tu pradyumnaṃ sūtikāgṛhāt”  
  Location: Visnu Purana vip_5,27.3; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_viSNupurANa.htm; edition: GRETIL e-text, Sansknet input; source field blank; GRETIL labels; not print-collated; research file `chhathi_shashthi_puja.md#chhathi_shashthi_puja-035`

### coin_minting

#### Muhurta Chintamani

* **COIN_MINTING-001-P3C02** — Reading unresolved; factor `vara`; witness typed witness.  
  Why: not computable: cryptogram unresolved.  
  Text: Weekday cryptogram vindusaure remains unresolved; do not infer Tuesday.  
  Quote: “मुद्राणां पातनं सद्ध्रुवमृदुचरभक्षिप्रभैर्वीन्दुसौरे घस्रे पूर्णाजयाख्ये न च गुरुभृगुजास्ते विलग्ने शुभैः स्यात् वस्त्राणां क्षालनं सद्वसुहयदिनकृत्पञ्चकादित्यपुष्ये नो रिक्तापर्वषष्ठीपितृदिनरविजज्ञेषु कार्यं कदापि २०”  
  Location: MC 2.20; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `coin_minting.md#coin_minting-001-p3c02`
* **COIN_MINTING-001-P3C04** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: Jupiter/Venus setting: orb not stated in corpus.  
  Text: Not Jupiter/Venus asta.  
  Quote: “मुद्राणां पातनं सद्ध्रुवमृदुचरभक्षिप्रभैर्वीन्दुसौरे घस्रे पूर्णाजयाख्ये न च गुरुभृगुजास्ते विलग्ने शुभैः स्यात् वस्त्राणां क्षालनं सद्वसुहयदिनकृत्पञ्चकादित्यपुष्ये नो रिक्तापर्वषष्ठीपितृदिनरविजज्ञेषु कार्यं कदापि २०”  
  Location: MC 2.20; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `coin_minting.md#coin_minting-001-p3c04`
* **COIN_MINTING-001-P3C05** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Benefics in lagna.  
  Quote: “मुद्राणां पातनं सद्ध्रुवमृदुचरभक्षिप्रभैर्वीन्दुसौरे घस्रे पूर्णाजयाख्ये न च गुरुभृगुजास्ते विलग्ने शुभैः स्यात् वस्त्राणां क्षालनं सद्वसुहयदिनकृत्पञ्चकादित्यपुष्ये नो रिक्तापर्वषष्ठीपितृदिनरविजज्ञेषु कार्यं कदापि २०”  
  Location: MC 2.20; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `coin_minting.md#coin_minting-001-p3c05`

### contracts

#### Brhat Samhita (Varahamihira)

* **CONTRACTS-001** — Reading unresolved; factor `karana`; witness typed witness.  
  Why: NOT_DECIDING: pair support unresolved in the spec.  
  Text: BS kaulava promotes friendship/choice of friends, vanij commerce; these are thematic support, not proof of a contract-signature rule.  
  Quote: “samprīti^mitra^varaṇāni ca kaulave[k.kaulabe] syuḥ”  
  Location: BS99.3–4; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `contracts.md#contracts-001`

#### Editorial disambiguation based on MC

* **CONTRACTS-010** — Reading unresolved; factor `other_doshas`; witness unverified.  
  Why: NOT_DECIDING: pair support unresolved in the spec.  
  Text: Vyavahara is polysemous: legal procedure, commercial dealing and lending are not automatically a single modern contract activity. No election inferred from a dharma-law document-form prescription.  
  Location: Editorial disambiguation based on MC2.16–17,27,42 and Manu8.4–7; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `contracts.md#contracts-010`

#### Muhurta Chintamani

* **CONTRACTS-006** — Partial (a list, span, class or table is missing); factor `vara`; witness visually checked scan.  
  Why: not computable: benefic weekday class not defined.  
  Text: For sandhana, a benefic weekday; no new decoded numerical whitelist inferred here.  
  Quote: “सुरेज्यमित्रभाग्येषु चाष्टम्यां तैतिले हरौ शुक्रदृष्टतनौ सौम्यवारे सन्धानमिष्यते ४२”  
  Location: MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162; https://archive.org/details/muhurta-chintamani-kedar-datt-joshi; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `contracts.md#contracts-006`
* **CONTRACTS-007** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: For sandhana, lagna aspected by Venus in the root; commentary additionally quotes Venus in lagna as an alternative authority.  
  Quote: “सुरेज्यमित्रभाग्येषु चाष्टम्यां तैतिले हरौ शुक्रदृष्टतनौ सौम्यवारे सन्धानमिष्यते ४२”  
  Location: MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162; https://archive.org/details/muhurta-chintamani-kedar-datt-joshi; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `contracts.md#contracts-007`
* **CONTRACTS-008** — Reading unresolved; factor `nakshatra`; witness visually checked scan.  
  Why: NOT_DECIDING: pair support unresolved in the spec.  
  Text: Generic purchasing: Revati,Shatabhisha,Ashvini,Swati,Shravana,Chitra (MC2.16).  
  Location: MC2.16 with Piyushadhara/Pitambara, printed84–85/PDF138–139; https://archive.org/details/muhurta-chintamani-kedar-datt-joshi; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `contracts.md#contracts-008`
* **CONTRACTS-009** — Reading unresolved; factor `nakshatra`; witness visually checked scan.  
  Why: NOT_DECIDING: pair support unresolved in the spec.  
  Text: Do not sell in buying-stars or buy in selling-stars; preserve transaction side rather than intersecting the lists (MC2.16).  
  Location: MC2.16 with Piyushadhara/Pitambara, printed84–85/PDF138–139; https://archive.org/details/muhurta-chintamani-kedar-datt-joshi; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `contracts.md#contracts-009`
* **CONTRACTS-021** — Filed as not a timing rule (re-check); factor `procedure`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Piyushadhara/Pitambara2.16 discusses distinct purchasing/selling roles and the apparent impossibility of simultaneous opposite-side timing. Do not mechanically turn these into a universal daily prohibition on all signatures; full commentarial logical normalization remains unfinished.  
  Location: MC2.16 commentary printed84–85/PDF138–139; https://archive.org/details/muhurta-chintamani-kedar-datt-joshi; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `contracts.md#contracts-021`

#### Muhurta Ganapati

* **CONTRACTS-025** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Enemy peace treaty: lagna benefic-aspected.  
  Quote: “लग्ने सद्दृष्टिगे”  
  Location: Muhurta Ganapati 11.95; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-11?page=2; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `contracts.md#contracts-025`

#### Yajnavalkya Smrti

* **CONTRACTS-012** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Mutually agreed transaction recorded in writing with witnesses. This is documentary law, not election.  
  Quote: “lekhyaṃ tu sākṣimat kāryaṃ”  
  Location: Yajnavalkyasmrti Lekhyaprakarana2.84; Narayan Ram Acharya, Nirnayasagara Press Bombay1949 with Mitaksara; GRETIL Tokunaga/Ikari plain root; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/smrti/yajn2_pu.htm; edition: Narayan Ram Acharya, Nirnayasagara Press Bombay1949 with Mitaksara; GRETIL Tokunaga/Ikari plain root; research file `contracts.md#contracts-012`
* **CONTRACTS-013** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Document begins with creditor; scope financial transaction, not every modern contract.  
  Quote: “dhanikapūrvakam”  
  Location: Yajnavalkyasmrti Lekhyaprakarana2.84; Narayan Ram Acharya, Nirnayasagara Press Bombay1949 with Mitaksara; GRETIL Tokunaga/Ikari plain root; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/smrti/yajn2_pu.htm; edition: Narayan Ram Acharya, Nirnayasagara Press Bombay1949 with Mitaksara; GRETIL Tokunaga/Ikari plain root; research file `contracts.md#contracts-013`
* **CONTRACTS-014** — Filed as not a timing rule (re-check); factor `calendar_recording`; witness typed witness.  
  Why: not a gating rule: NON_GATING:CALENDAR_RECORDING_NOT_SELECTION.  
  Text: Record year/month/half-month/day in instrument; recording date is NOT a favourable-date selection rule.  
  Quote: “samāmāsatadardhāhar-”  
  Location: Yajnavalkyasmrti Lekhyaprakarana2.85; Narayan Ram Acharya, Nirnayasagara Press Bombay1949 with Mitaksara; GRETIL Tokunaga/Ikari plain root; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/smrti/yajn2_pu.htm; edition: Narayan Ram Acharya, Nirnayasagara Press Bombay1949 with Mitaksara; GRETIL Tokunaga/Ikari plain root; research file `contracts.md#contracts-014`
* **CONTRACTS-015** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Borrower writes own name after the agreed matter; consent statement specified.  
  Quote: “ṛṇī nāma svahastena niveśayet”  
  Location: Yajnavalkyasmrti Lekhyaprakarana2.86; Narayan Ram Acharya, Nirnayasagara Press Bombay1949 with Mitaksara; GRETIL Tokunaga/Ikari plain root; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/smrti/yajn2_pu.htm; edition: Narayan Ram Acharya, Nirnayasagara Press Bombay1949 with Mitaksara; GRETIL Tokunaga/Ikari plain root; research file `contracts.md#contracts-015`
* **CONTRACTS-016** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Witnesses write attestation in their own hand with paternal identity.  
  Quote: “sākṣiṇaś ca svahastena”  
  Location: Yajnavalkyasmrti Lekhyaprakarana2.87; Narayan Ram Acharya, Nirnayasagara Press Bombay1949 with Mitaksara; GRETIL Tokunaga/Ikari plain root; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/smrti/yajn2_pu.htm; edition: Narayan Ram Acharya, Nirnayasagara Press Bombay1949 with Mitaksara; GRETIL Tokunaga/Ikari plain root; research file `contracts.md#contracts-016`

### cradling

#### Muhurta Chintamani

* **CRADLING-001-P3C03** — Not formalized / not computable yet; factor `scope`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (scope).  
  Text: Solar-star cradle chakra is separate, not decoded in this parent.  
  Quote: “दोलारोहेऽर्कभात् पञ्चशरपञ्चेषुसप्तभैः नैरुज्यं मरणं कार्श्यं व्याधिः सौख्यं क्रमाच्छिशोः १४ दन्तार्कभूपधृतिदिङ्मितवासरे स्याद् द्वारे शुभे मृदुलघुध्रुवभैः शिशूनाम् दोलाधिरूढिरथ निष्क्रमणं चतुर्थ मासे गमोक्तसमयेऽर्कमितेऽह्नि वा स्यात् १५”  
  Location: MC 5.14–15; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `cradling.md#cradling-001-p3c03`

#### Muhurta Ganapati

* **CRADLING-003** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Solar-star cradle count: first5 good, next15 bad, remaining7 good; Sun-star inclusive counting is interpretation requiring implementation guard.  
  Quote: “ततः पंचदशस्व १५”  
  Location: Muhurta Ganapati 14.53; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `cradling.md#cradling-003`

### debt_repayment

#### Kalaprakasika

* **DEBT_REPAYMENT-002-P3C01** — Partial (a list, span, class or table is missing); factor `gulika`; witness visually checked scan.  
  Why: not computable: DEFINITION_NOT_IN_RECORD (gulika).  
  Text: KP good conjunction: Gulika lagna AND one paired combination Tue+ninth OR Sat+fourteenth OR Sun+fourth. Do not split weekday from its tithi.  
  Quote: “on a Tuesday, Saturday or Sunday, coinciding with Navami, Chathurdhasi and Chathurthi respectively.”  
  Location: Kalaprakasika, N. P. Subramonia Iyer translation, XXXII p.165 (U or unnumbered section — retain literal citation); https://archive.org/details/Kalaprakashika; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `debt_repayment.md#debt_repayment-002-p3c01`
* **DEBT_REPAYMENT-002-P3C02** — Partial (a list, span, class or table is missing); factor `bhadra`; witness visually checked scan.  
  Why: not computable: Gulika conjunct (modern factor not text-tied here).  
  Text: KP adverse conjunction: Vishti AND Gulika with the same paired weekday/tithi combinations. Vishti is an additional conjunct, not a universal contradiction.  
  Quote: “Vishti Karana ruled by Gulika on Sunday, Tuesday or Saturday, coinciding with Chathurthi, Navami or Chathurdhasi is a very unfortunate time for starting to liquidate a debt.”  
  Location: Kalaprakasika, N. P. Subramonia Iyer translation, XXXII p.165 (U or unnumbered section — retain literal citation); https://archive.org/details/Kalaprakashika; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `debt_repayment.md#debt_repayment-002-p3c02`
* **DEBT_REPAYMENT-005** — Not formalized / not computable yet; factor `nakshatra`; witness visually checked scan.  
  Why: not computable: Moon-in-lagna conjunct not formalized.  
  Text: Maitra muhurta: Anuradha OR Ashvini, WITH Moon in lagna. A conjunction-sensitive named combination, not two independent permissions.  
  Quote: “Moon holds the rising sign”  
  Location: Kalaprakasika XXXII printed165/PDF195; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `debt_repayment.md#debt_repayment-005`
* **DEBT_REPAYMENT-006** — Partial (a list, span, class or table is missing); factor `lagna`; witness visually checked scan.  
  Why: not computable: pradosha span not stated.  
  Text: Movable lagna WITH Saturday AND pradosha favourable for paying debt. Keep all three conjuncts as guard.  
  Quote: “A Movable sign on a Saturday”  
  Location: Kalaprakasika XXXII printed165/PDF195; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `debt_repayment.md#debt_repayment-006`

#### Muhurta Ganapati

* **DEBT_REPAYMENT-004** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Rna-ccheda at the previously named times by anaphoric tatha; exact antecedent range remains U, not a decoded weekday permission.  
  Quote: “ऋणच्छेदं तथा कुर्यात्”  
  Location: Muhurta Ganapati 11.127; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-11?page=3; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `debt_repayment.md#debt_repayment-004`

#### Nirnayasindhu

* **DEBT_REPAYMENT-001** — Reading unresolved; factor `vara`; witness typed witness.  
  Why: not computable: logical grouping requires punctuation collation.  
  Text: Shridhara: Guru/Shani days/signs/amshas,rikta,on Saturday kulika rising; Anuradha second pada and Maitra muhurta. Exact AND/OR logical grouping requires punctuation collation, do not assume all simultaneous.  
  Quote: “रिक्तासुमंददिवसेकुलिकोदयेच”  
  Location: Nirnayasindhu III purvardha, Rnamoksha (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130730235453/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `debt_repayment.md#debt_repayment-001`

### diksha

#### Kalaprakasika

* **DIKSHA-004** — OCR / witness damaged; factor `masa`; witness visually checked scan.  
  Why: not computable: Magha both praised and prohibited in one page.  
  Text: The printed translation itself both praises and prohibits Magha in one page; this is not merely OCR noise.  
  Quote: “No Manthra should be commenced during the months of Ashada, Badhrapadha, Margasira and Magha which are known as Pithur-Masa.”  
  Location: Kalaprakasika X printed61 / PDF91 (U or unnumbered section — retain literal citation); https://archive.org/details/Kalaprakashika; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `diksha.md#diksha-004`
* **DIKSHA-002-P3C02** — Not formalized / not computable yet; factor `tara_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Birth/10th/19th stars beneficial for diksha in KP.  
  Quote: “and the 10th and 19th asterisms therefrom, the Sankaranthi day, i.e., the day of the Sun's transit from one sign into another, are beneficial, as also Wednesday.”  
  Location: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–62 (U or unnumbered section — retain literal citation); https://archive.org/details/Kalaprakashika; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `diksha.md#diksha-002-p3c02`
* **DIKSHA-002-P3C03** — Not formalized / not computable yet; factor `other_doshas`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Sankranti beneficial for diksha in KP.  
  Quote: “and the 10th and 19th asterisms therefrom, the Sankaranthi day, i.e., the day of the Sun's transit from one sign into another, are beneficial, as also Wednesday.”  
  Location: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–62 (U or unnumbered section — retain literal citation); https://archive.org/details/Kalaprakashika; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `diksha.md#diksha-002-p3c03`
* **DIKSHA-003-P3C01** — OCR / witness damaged; factor `tithi`; witness visually checked scan (executes today; witness needs re-reading).  
  Why: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE.  
  Text: Reject fourth/eighth/amavasya for diksha.  
  Quote: “Ashtami and New-Moon ; reject Tuesday.”  
  Location: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64 (U or unnumbered section — retain literal citation); https://archive.org/details/Kalaprakashika; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `diksha.md#diksha-003-p3c01`
* **DIKSHA-003-P3C02** — OCR / witness damaged; factor `vara`; witness visually checked scan (executes today; witness needs re-reading).  
  Why: GATING_CONDITION.  
  Text: Reject Tuesday.  
  Quote: “Ashtami and New-Moon ; reject Tuesday.”  
  Location: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64 (U or unnumbered section — retain literal citation); https://archive.org/details/Kalaprakashika; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `diksha.md#diksha-003-p3c02`
* **DIKSHA-003-P3C04** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Eighth house empty.  
  Quote: “The 8th house from the rising sign at the time of initiation should be vacant.”  
  Location: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64 (U or unnumbered section — retain literal citation); https://archive.org/details/Kalaprakashika; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `diksha.md#diksha-003-p3c04`
* **DIKSHA-003-P3C05** — Not formalized / not computable yet; factor `scope`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (scope).  
  Text: Mantra-siddha four-square test is a separate compatibility procedure; table not fully encoded.  
  Quote: “Before starting to learn a Manthra the devotee should make use of the following diagram in order to understand whether the Manthra that he is to recite will produce the desired result”  
  Location: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64 (U or unnumbered section — retain literal citation); https://archive.org/details/Kalaprakashika; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `diksha.md#diksha-003-p3c05`
* **DIKSHA-003-P3C06** — Not formalized / not computable yet; factor `apavada`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: For Narasimha, Sun, Adi-Varaha, Devi (Parah Prasadam/Navavarnam), or Sapindakshari mantras, four-square test may be dispensed with; KP p64 printed names retained.  
  Quote: “the test of the squares may be dispensed with.”  
  Location: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64 (U or unnumbered section — retain literal citation); https://archive.org/details/Kalaprakashika; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `diksha.md#diksha-003-p3c06`

#### Muhurta Ganapati

* **DIKSHA-006** — Not formalized / not computable yet; factor `eclipses`; witness typed witness.  
  Why: not computable: eclipse not modelled.  
  Text: Eclipse mantra initiation explicitly allowed, attributed to Agama; this verifies Ganapati attribution, not a separately identified Agama passage.  
  Quote: “ग्रहणेप्यागमोदिता”  
  Location: Muhurta Ganapati 11.154; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-11?page=3; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `diksha.md#diksha-006`

### dviragamana

#### Muhurta Chintamani

* **DVIRAGAMANA-002** — Reading unresolved; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Facing/right Venus prohibited for child,pregnant,newly married; city-entry,emergency,marriage,first deity/pilgrimage,royal harassment,bride-entry exemptions and lineage exemptions.  
  Quote: “दैत्येज्यो ह्यभिमुखदक्षिणे यदि स्याद् गच्छेयुर्न हि शिशुगर्भिणीनवोढाः बालश्चेद्व्रजति विपद्यते नवोढा चेद्वन्ध्या भवति च गर्भिणी त्वगर्भा २ नगरप्रवेशविषयाद्यपद्रवे करपीडने विबुधतीर्थयात्रयोः नृपपीडने नववधूप्रवेशने प्रतिभार्गवो भवति दोषकृन्न हि ३”  
  Location: MC 8.2–4; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `dviragamana.md#dviragamana-002`
* **DVIRAGAMANA-001-P3C03** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Sun/Jupiter shuddhi.  
  Quote: “चरेदथौजहायने घटालिमेषगे रवौ रवीज्यशुद्धियोगतः शुभग्रहस्य वासरे नृयुग्ममीनकन्यकातुलावृषे विलग्नके द्विरागमं लघुध्रुवे चरेऽस्रपे मृदूडुनि १”  
  Location: MC 8.1; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `dviragamana.md#dviragamana-001-p3c03`
* **DVIRAGAMANA-001-P3C04** — Partial (a list, span, class or table is missing); factor `vara`; witness typed witness.  
  Why: not computable: benefic weekday class not defined.  
  Text: Benefic weekday.  
  Quote: “चरेदथौजहायने घटालिमेषगे रवौ रवीज्यशुद्धियोगतः शुभग्रहस्य वासरे नृयुग्ममीनकन्यकातुलावृषे विलग्नके द्विरागमं लघुध्रुवे चरेऽस्रपे मृदूडुनि १”  
  Location: MC 8.1; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `dviragamana.md#dviragamana-001-p3c04`

#### Muhurta Ganapati

* **DVIRAGAMANA-006** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Festival-of-lamps bride-entry exception includes Jupiter in Leo and facing Venus; event-specific, not a permanent cancellation.  
  Quote: “शुभो दीपोत्सवे”  
  Location: Muhurta Ganapati 17.6; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-17; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `dviragamana.md#dviragamana-006`

#### Narada Purana (Purvabhaga 1.56, jyotisha)

* **DVIRAGAMANA-007** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: The marriage-related journey (yatra vaivahiki) is auspicious even with Venus facing (atishukra), after leaving two years(?) and the birth star/lagna/day. Reading Interp.  
  Quote: “yātrā vaivāhikī śubhā”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.523; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `dviragamana.md#dviragamana-007`

### garbhadhana

#### BrhadaranyakaUpanisad

* **GARBHADHANA-006** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Ritual bathing after three nights from onset of menstruation in conception-rite context; historical prescription, not a claim about fertility timing.  
  Quote: “trirātrānta āplutya”  
  Location: BrhadaranyakaUpanisad6.4.13; Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958 and TITUS; scan not collated here; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/4_upa/brup___u.htm; edition: Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958; research file `garbhadhana.md#garbhadhana-006`
* **GARBHADHANA-007** — Not formalized / not computable yet; factor `time_of_day`; witness typed witness.  
  Why: not computable: ritual instruction.  
  Text: Preliminary cooked-offering performed early in the morning in this conception rite; not a general hora whitelist.  
  Quote: “athābhiprātar eva”  
  Location: BrhadaranyakaUpanisad6.4.19; Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958 and TITUS; scan not collated here; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/4_upa/brup___u.htm; edition: Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958; research file `garbhadhana.md#garbhadhana-007`

#### Garuda Purana

* **GARBHADHANA-022** — Not formalized / not computable yet; factor `event_relative_day`; witness typed witness.  
  Why: not computable: rtu period is personal.  
  Text: Garbhadhana during rtu; clinical fertility timing is not inferred.  
  Quote: “गर्भाधानमृतौ”  
  Location: Garuda Purana 93.11; https://sa.wikisource.org/wiki/गरुडपुराणम्/आचारकाण्डः/अध्यायः_९३; edition: Sanskrit Wikisource Acara-kanda typed witness; underlying printed edition U; research file `garbhadhana.md#garbhadhana-022`

#### Muhurta Chintamani

* **GARBHADHANA-002-P3C03** — Partial (a list, span, class or table is missing); factor `time_of_day`; witness typed witness.  
  Why: not computable: sandhya span not stated.  
  Text: Avoid sandhya for garbhadhana; this is time-of-day, not planetary hora.  
  Quote: “भद्राषष्ठीपर्वरिक्ताश्च सन्ध्याभौमार्कार्कीनाद्यरात्रीश्चतस्रः गर्भाधानं त्र्युत्तरेन्द्वर्कमैत्रब्राह्मस्वातीविष्णुवस्वम्बुपे सत् ६”  
  Location: MC 5.5–7; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `garbhadhana.md#garbhadhana-002-p3c03`
* **GARBHADHANA-002-P3C04** — Not formalized / not computable yet; factor `masa`; witness typed witness.  
  Why: not computable: menstrual-night count is personal and not an input.  
  Text: Exclude the first four menstrual nights; do not turn this historical ritual rule into medical advice.  
  Quote: “भद्राषष्ठीपर्वरिक्ताश्च सन्ध्याभौमार्कार्कीनाद्यरात्रीश्चतस्रः गर्भाधानं त्र्युत्तरेन्द्वर्कमैत्रब्राह्मस्वातीविष्णुवस्वम्बुपे सत् ६”  
  Location: MC 5.5–7; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `garbhadhana.md#garbhadhana-002-p3c04`
* **GARBHADHANA-004-P3C01** — Not formalized / not computable yet; factor `eclipses`; witness typed witness.  
  Why: not computable: eclipse days not modelled.  
  Text: Avoid eclipse days for garbhadhana.  
  Quote: “गण्डान्तं त्रिविधं त्यजेन्निधनजन्मर्क्षे च मूलान्तकं दास्रं पौष्णमघोपरागदिवसान् पातं तथा वैधृतिम् पित्रोः श्राद्धदिनं दिवा च परिघाद्यर्धं स्वपत्नीगमे भान्युत्पातहतानि मृत्युभवनं जन्मर्क्षतः पापभम् ५ भद्राषष्ठीपर्वरिक्ताश्च सन्ध्याभौमार्कार्कीनाद्यरात्रीश्चतस्रः गर्भाधानं त्र्युत्तरेन्द्वर्कमैत्रब्राह्मस्वातीविष्णुवस्वम्बुपे सत् ६”  
  Location: MC 5.5–6; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `garbhadhana.md#garbhadhana-004-p3c01`
* **GARBHADHANA-004-P3C04** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Avoid parents’ shraddha day.  
  Quote: “गण्डान्तं त्रिविधं त्यजेन्निधनजन्मर्क्षे च मूलान्तकं दास्रं पौष्णमघोपरागदिवसान् पातं तथा वैधृतिम् पित्रोः श्राद्धदिनं दिवा च परिघाद्यर्धं स्वपत्नीगमे भान्युत्पातहतानि मृत्युभवनं जन्मर्क्षतः पापभम् ५ भद्राषष्ठीपर्वरिक्ताश्च सन्ध्याभौमार्कार्कीनाद्यरात्रीश्चतस्रः गर्भाधानं त्र्युत्तरेन्द्वर्कमैत्रब्राह्मस्वातीविष्णुवस्वम्बुपे सत् ६”  
  Location: MC 5.5–6; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `garbhadhana.md#garbhadhana-004-p3c04`
* **GARBHADHANA-004-P3C06** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Avoid gandanta.  
  Quote: “गण्डान्तं त्रिविधं त्यजेन्निधनजन्मर्क्षे च मूलान्तकं दास्रं पौष्णमघोपरागदिवसान् पातं तथा वैधृतिम् पित्रोः श्राद्धदिनं दिवा च परिघाद्यर्धं स्वपत्नीगमे भान्युत्पातहतानि मृत्युभवनं जन्मर्क्षतः पापभम् ५ भद्राषष्ठीपर्वरिक्ताश्च सन्ध्याभौमार्कार्कीनाद्यरात्रीश्चतस्रः गर्भाधानं त्र्युत्तरेन्द्वर्कमैत्रब्राह्मस्वातीविष्णुवस्वम्बुपे सत् ६”  
  Location: MC 5.5–6; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `garbhadhana.md#garbhadhana-004-p3c06`
* **GARBHADHANA-004-P3C07** — Not formalized / not computable yet; factor `nakshatra`; witness typed witness.  
  Why: not computable: birth star is personal (needs natal nakshatra).  
  Text: Avoid birth and eighth stars as specified in the parent citation.  
  Quote: “गण्डान्तं त्रिविधं त्यजेन्निधनजन्मर्क्षे च मूलान्तकं दास्रं पौष्णमघोपरागदिवसान् पातं तथा वैधृतिम् पित्रोः श्राद्धदिनं दिवा च परिघाद्यर्धं स्वपत्नीगमे भान्युत्पातहतानि मृत्युभवनं जन्मर्क्षतः पापभम् ५ भद्राषष्ठीपर्वरिक्ताश्च सन्ध्याभौमार्कार्कीनाद्यरात्रीश्चतस्रः गर्भाधानं त्र्युत्तरेन्द्वर्कमैत्रब्राह्मस्वातीविष्णुवस्वम्बुपे सत् ६”  
  Location: MC 5.5–6; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `garbhadhana.md#garbhadhana-004-p3c07`
* **GARBHADHANA-005-P3C01** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Benefics in kendra/trikona.  
  Quote: “केन्द्रत्रिकोणेषु शुभैश्च पापैस्त्र्यायारिगैः पुंग्रहदृष्टलग्ने ओजांशगेऽब्जेऽपि च युग्मरात्रौ चित्रादितीज्याश्विषु मध्यमं स्यात् ७”  
  Location: MC 5.7; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `garbhadhana.md#garbhadhana-005-p3c01`
* **GARBHADHANA-005-P3C02** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Malefics in 3/6/11.  
  Quote: “केन्द्रत्रिकोणेषु शुभैश्च पापैस्त्र्यायारिगैः पुंग्रहदृष्टलग्ने ओजांशगेऽब्जेऽपि च युग्मरात्रौ चित्रादितीज्याश्विषु मध्यमं स्यात् ७”  
  Location: MC 5.7; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `garbhadhana.md#garbhadhana-005-p3c02`
* **GARBHADHANA-005-P3C03** — Partial (a list, span, class or table is missing); factor `lagna`; witness typed witness.  
  Why: not computable: aspect not defined in corpus.  
  Text: Lagna aspected by male planets.  
  Quote: “केन्द्रत्रिकोणेषु शुभैश्च पापैस्त्र्यायारिगैः पुंग्रहदृष्टलग्ने ओजांशगेऽब्जेऽपि च युग्मरात्रौ चित्रादितीज्याश्विषु मध्यमं स्यात् ७”  
  Location: MC 5.7; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `garbhadhana.md#garbhadhana-005-p3c03`
* **GARBHADHANA-005-P3C04** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Moon in odd navamsha, as read in this source; preserve against differing witnesses.  
  Quote: “केन्द्रत्रिकोणेषु शुभैश्च पापैस्त्र्यायारिगैः पुंग्रहदृष्टलग्ने ओजांशगेऽब्जेऽपि च युग्मरात्रौ चित्रादितीज्याश्विषु मध्यमं स्यात् ७”  
  Location: MC 5.7; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `garbhadhana.md#garbhadhana-005-p3c04`
* **GARBHADHANA-005-P3C05** — Not formalized / not computable yet; factor `masa`; witness typed witness.  
  Why: not computable: menstrual-night count is personal and not an input.  
  Text: Even menstrual night; counting epoch remains menstrual commencement, not civil date parity.  
  Quote: “केन्द्रत्रिकोणेषु शुभैश्च पापैस्त्र्यायारिगैः पुंग्रहदृष्टलग्ने ओजांशगेऽब्जेऽपि च युग्मरात्रौ चित्रादितीज्याश्विषु मध्यमं स्यात् ७”  
  Location: MC 5.7; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `garbhadhana.md#garbhadhana-005-p3c05`

#### Muhurta Ganapati

* **GARBHADHANA-011** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Exclude parents’ shraddha day.  
  Quote: “पित्रोः श्राद्धदिनं”  
  Location: Muhurta Ganapati 14.10; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `garbhadhana.md#garbhadhana-011`
* **GARBHADHANA-013** — Not formalized / not computable yet; factor `event_relative_day`; witness typed witness.  
  Why: not computable: menstrual-day count is personal and not an input.  
  Text: Exclude the first four menstrual days.  
  Quote: “आर्त्तवाहश्चतुष्कं”  
  Location: Muhurta Ganapati 14.10; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `garbhadhana.md#garbhadhana-013`
* **GARBHADHANA-015** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Exclude solar ingress.  
  Quote: “अर्कसंक्रमान्”  
  Location: Muhurta Ganapati 14.10; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `garbhadhana.md#garbhadhana-015`
* **GARBHADHANA-017** — Not formalized / not computable yet; factor `event_relative_day`; witness typed witness.  
  Why: not computable: menstrual-night count is personal and not an input.  
  Text: Even menstrual nights prescribed; keep menstrual counting epoch.  
  Quote: “समरात्रिषु”  
  Location: Muhurta Ganapati 14.12; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `garbhadhana.md#garbhadhana-017`
* **GARBHADHANA-018** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Moon in yugamsha: own reading even navamsha; preserve against MC odd-navamsa interpretation without reconciliation.  
  Quote: “शस्ते चंद्रे युगांशके”  
  Location: Muhurta Ganapati 14.12; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `garbhadhana.md#garbhadhana-018`
* **GARBHADHANA-020** — Not formalized / not computable yet; factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: exemption note (asta not computed).  
  Text: Garbhadhana-adi pregnancy rites exempted from Guru/Shukra asta defect in this witness.  
  Quote: “न तत्र गुरुशुक्रास्त”  
  Location: Muhurta Ganapati 14.20; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `garbhadhana.md#garbhadhana-020`

### gold_jewellery_purchase

#### Muhurta Chintamani

* **GOLD_JEWELLERY_PURCHASE-002** — Reading unresolved; factor `nakshatra`; witness typed witness.  
  Why: NOT_DECIDING: pair support unresolved in the spec.  
  Text: Generic BUYING stars MC2.16: Revati,Shatabhisha,Ashvini,Swati,Shravana,Chitra. This is generic purchase, not a gold-specific auspicious-festival rule.  
  Quote: “पौष्णाम्बुपाश्विनीवातश्रवश्चित्राः क्रये शुभाः”  
  Location: MC 2.16; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `gold_jewellery_purchase.md#gold_jewellery_purchase-002`

### grain_storage

#### Muhurta Chintamani

* **GRAIN_STORAGE-001-P3C03** — Not formalized / not computable yet; factor `scope`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (scope).  
  Text: Separate grain-growth star list is not silently inherited by storage; see retained parent for dhruva/Pushya/Vishakha/Jyeshtha/Ashvini/chara.  
  Quote: “मिश्रोग्ररौद्रभुजगेन्द्रविभिन्नभेषु कर्काजतौलिरहिते च तनौ शुभाहे धान्यस्थितिः शुभकरी गदिता ध्रुवेज्य द्वीशेन्द्रदस्र चरभेषु च धान्यवृद्धिः ३३”  
  Location: MC 2.33; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `grain_storage.md#grain_storage-001-p3c03`

### griha_pravesh_after_travel

#### Apastamba Grhyasutra

* **GRIHA_PRAVESH_AFTER_TRAVEL-057** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Apastamba: on return from a journey address the son, smell his head, mutter in his right ear.  
  Quote: “pravāsādetya putrasyottarābʰyāmabʰimantraṇaṃ mūrdʰanyavagʰrāṇaṃ”  
  Location: Apastamba Grhyasutra 15.12 (TITUS Khanda 15); https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/apgs/apgs.htm; edition: TITUS typed e-text, U.C. Pandey ed.; TITUS numbering; no print-page collation; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-057`

#### Asvalayana Grhyasutra

* **GRIHA_PRAVESH_AFTER_TRAVEL-010** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Asvalayana: on return from a journey the father takes the son's head and mutters "aṅgād aṅgāt…" (parallels GGS 2.8.21, KhGS 2.3.13, ApGS 6.15.12, VGS 3.9). Sequence only.  
  Quote: “pravāsād.etya.putrasya.śiraḥ.parigṛhya”  
  Location: Asvalayana Grhyasutra AsvGS_1.15.9; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: GRETIL typed e-text, input M. Tokunaga 1995 from A.F. Stenzler 1864; GRETIL labels (labels follow the sutra in the e-text); research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-010`

#### Bharadvaja Grhyasutra

* **GRIHA_PRAVESH_AFTER_TRAVEL-054** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Returning from a journey he approaches the house holding two harini/durva stalks with "grha ma bibhita".  
  Quote: “viproṣya hariṇī dūrve ādāya gr̥hānupodeti”  
  Location: Bharadvaja Grhyasutra TITUS Adhyaya 27.1; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/bhargs/bharg.htm; edition: TITUS typed e-text, H.J.W. Salomons ed.; TITUS numbering; no print-page collation; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-054`

#### Brhadyatra (Varahamihira)

* **GRIHA_PRAVESH_AFTER_TRAVEL-005** — Partial (a list, span, class or table is missing); factor `other_doshas`; witness typed witness.  
  Why: not computable: UNDEFINED_EVALUATIVE_TERM (other_doshas).  
  Text: Royal return/victory: if no portents occur at the end of victory the king enjoys the land; after returning, he settles on an auspicious tithi, day and star (in conquered city); offerings to deities on returning to own territory. Royal expedition branch only, not ordinary return home.  
  Quote: “chubhatithidivasarkṣe hṛṣṭasainyo vaśec ca”  
  Location: Brhadyatra (Varahamihira) BY_34.4–34.5; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-005`

#### Brhat Samhita (Varahamihira)

* **GRIHA_PRAVESH_AFTER_TRAVEL-052** — Partial (a list, span, class or table is missing); factor `other_doshas`; witness typed witness.  
  Why: not computable: UNDEFINED_EVALUATIVE_TERM (other_doshas).  
  Text: Omens at entry are taken as for departure for the king-audience, but at entry the reading is reversed (praveśe tad-viparyayāt, 85.55).  
  Quote: “sukhena siddhim ācaṣṭe praveśe tad^viparyayāt”  
  Location: Brhat Samhita (Varahamihira) 85.50, 85.55; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm; edition: GRETIL e-text, data entry M. Yano and M. Sugita from A.V. Tripathi (Sarasvati Bhavan) with Kern readings; GRETIL labels; not print-collated; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-052`

#### Gautama Dharmasutra

* **GRIHA_PRAVESH_AFTER_TRAVEL-074** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Gautama: (clasping the feet) on approaching after a journey.  
  Quote: “abhigamya tu viproṣya”  
  Location: Gautama Dharmasutra GautSt_6.2; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_gautama-dharmasUtra.htm; edition: GRETIL e-text, data entry N. Watase from Gokhale ed., AnSS 61, Pune 1910; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-074`

#### Gobhila Grhyasutra

* **GRIHA_PRAVESH_AFTER_TRAVEL-055** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Returned from a journey: grasp the head of the eldest son first, then the others in order of age.  
  Quote: “viproṣya jyeṣṭhasya putrasyo 'bʰābʰyāṃ pāṇibʰyāṃ mūrdʰānaṃ parigr̥hya”  
  Location: Gobhila Grhyasutra 2.8.21 (TITUS Paragraph 8); https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/sv/gobhgs/gobhg.htm; edition: TITUS typed e-text, F. Knauer ed.; TITUS numbering; no print-page collation; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-055`

#### Hiranyakesi Grhyasutra

* **GRIHA_PRAVESH_AFTER_TRAVEL-058** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Hiranyakesin: on return touch the son with "somasya tva dyumnena".  
  Quote: “pravāsādetyāgataṃ vā putramabʰimr̥śati”  
  Location: Hiranyakesi Grhyasutra TITUS Khanda 4.16 (prasna II); https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/hirgs/hirgs.htm; edition: TITUS typed e-text, J. Kirste ed.; TITUS numbering; no print-page collation; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-058`

#### Jyotirnibandha

* **GRIHA_PRAVESH_AFTER_TRAVEL-059** — Not formalized / not computable yet; factor `scope`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (scope).  
  Text: Rajamartanda (quoted): entry into a new house is apurva; sapurva is entry at the end of a journey; the other is called purvapurva(?).  
  Quote: “सपूर्वस्तु प्रयाणान्ते पूर्वापूर्वोऽन्य उच्यते”  
  Location: Jyotirnibandha (Shivaraja) p.177 v.13; https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H; edition: Anandashrama Sanskrit Series 85 (IA scan; editor/year not read from title page); printed pp.176-177; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-059`
* **GRIHA_PRAVESH_AFTER_TRAVEL-060** — Not formalized / not computable yet; factor `scope`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (scope).  
  Text: Jyotishprakasha (quoted): three kinds of house entry — apurva (first), sapurva (at the end of a journey), dvandva (arising from fire-fear etc.).  
  Quote: “यात्रावसाने च सपूर्वमेतम्”  
  Location: Jyotirnibandha (Shivaraja) p.177 v.14; https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H; edition: Anandashrama Sanskrit Series 85 (IA scan; editor/year not read from title page); printed pp.176-177; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-060`
* **GRIHA_PRAVESH_AFTER_TRAVEL-067** — Filed as not a timing rule (re-check); factor `guru_shukra_asta`; witness visually checked scan.  
  Why: not a gating rule: Jupiter/Venus visibility: orb not stated in corpus.  
  Text: Same Narada clause for return-entry.  
  Quote: “शुभः प्रवेशो देवेज्यशुक्रयोर्दृश्यमानयोः”  
  Location: Jyotirnibandha (Shivaraja) p.176 v.4; https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H; edition: Anandashrama Sanskrit Series 85 (IA scan; editor/year not read from title page); printed pp.176-177; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-067`
* **GRIHA_PRAVESH_AFTER_TRAVEL-069** — Not formalized / not computable yet; factor `event_relative_day`; witness visually checked scan.  
  Why: not computable: ritual instruction (previous day).  
  Text: Shripati (quoted): vastu-archana and bhutabali on the previous day (royal return-entry and new house).  
  Quote: “पूर्वदिने विधेयं वास्त्वर्चनं भूतबलिश्च सम्यक्”  
  Location: Jyotirnibandha (Shivaraja) p.176 v.1; https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H; edition: Anandashrama Sanskrit Series 85 (IA scan; editor/year not read from title page); printed pp.176-177; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-069`
* **GRIHA_PRAVESH_AFTER_TRAVEL-071** — Filed as not a timing rule (re-check); factor `nakshatra`; witness visually checked scan.  
  Why: not a gating rule: planet-free star not formalized.  
  Text: Ratnakosha (quoted): the entry star should be free of all planets; some sages call it auspicious when joined with benefics (attributed alternative).  
  Quote: “सर्वग्रहैर्विमुक्तं प्रवेशभं शस्यते प्रयत्नेन”  
  Location: Jyotirnibandha (Shivaraja) p.177 v.20; https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H; edition: Anandashrama Sanskrit Series 85 (IA scan; editor/year not read from title page); printed pp.176-177; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-071`

#### Kausitaki Grhyasutra

* **GRIHA_PRAVESH_AFTER_TRAVEL-007** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Kausitaki parallel: returning from a journey, he looks at the house.  
  Quote: “proṣyāyan gṛhān samīkṣate”  
  Location: Kausitaki Grhyasutra 3.4.5; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/rv/kausgs/kausg.htm; edition: TITUS typed e-text, T.R. Chintamani ed.; TITUS numbering; no print-page collation; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-007`

#### Khadira Grhyasutra

* **GRIHA_PRAVESH_AFTER_TRAVEL-056** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Khadira parallel: on return grasp the son's head with "angad angat".  
  Quote: “viproṣyaṅgādaṅgāditi putrasya mūrdʰānaṃ parigr̥hṇīyāt”  
  Location: Khadira Grhyasutra 2.3.13; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/sv/khadgs/khadg.htm; edition: TITUS typed e-text, Th. U. N. Singh ed.; TITUS numbering; no print-page collation; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-056`

#### Manusmrti

* **GRIHA_PRAVESH_AFTER_TRAVEL-072** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: On return from a journey, the feet of the female relatives (jnati/sambandhi) are to be clasped.  
  Quote: “viproṣya tūpasaṃgrāhyā jñātisaṃbandhiyoṣitaḥ”  
  Location: Manusmrti Manu_2.132; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_manusmRti.htm; edition: GRETIL e-text, data entry M. Yano and Y. Ikari (Kulluka/Medhatithi eds.); not print-collated; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-072`
* **GRIHA_PRAVESH_AFTER_TRAVEL-073** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: On return from a journey, clasp the feet of the teacher's wives (daily salutation otherwise).  
  Quote: “viproṣya pādagrahaṇam anvahaṃ cābhivādanam”  
  Location: Manusmrti Manu_2.217; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_manusmRti.htm; edition: GRETIL e-text, data entry M. Yano and Y. Ikari (Kulluka/Medhatithi eds.); not print-collated; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-073`

#### Muhurta Chintamani

* **GRIHA_PRAVESH_AFTER_TRAVEL-034** — Not formalized / not computable yet; factor `scope`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (scope).  
  Text: MC 13.1 explicitly covers the king's entry after return from a journey together with a new house (e-text spelling यत्रानिवृतौ). Royal scope (nṛpateḥ); ordinary householder application Interp.  
  Quote: “यत्रानिवृतौ नृपतेर्नवे गृहे”  
  Location: Muhurta Chintamani 13.1; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness (raw wikitext fetched 2026-11-12); print edition/imprint U; source-local chapters/verses; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-034`
* **GRIHA_PRAVESH_AFTER_TRAVEL-035** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Same vastu-archana/bhuta-bali clause for return-entry.  
  Quote: “वास्त्वर्चनं भूतबलिं च कारयेत्”  
  Location: Muhurta Chintamani 13.3; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness (raw wikitext fetched 2026-11-12); print edition/imprint U; source-local chapters/verses; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-035`
* **GRIHA_PRAVESH_AFTER_TRAVEL-036** — Filed as not a timing rule (re-check); factor `lagna_shuddhi`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Same lagna rule for return-entry.  
  Quote: “त्रिकोणकेन्द्रायधनत्रिगैः शुभैर्लग्ने त्रिषष्ठायगतैश्च पापकैः”  
  Location: Muhurta Chintamani 13.3; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness (raw wikitext fetched 2026-11-12); print edition/imprint U; source-local chapters/verses; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-036`
* **GRIHA_PRAVESH_AFTER_TRAVEL-039** — Filed as not a timing rule (re-check); factor `tara_bala`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Same birth-star exclusion for return-entry.  
  Quote: “शुद्धाम्बुरन्ध्रे विजनुर्भमृत्यौ”  
  Location: Muhurta Chintamani 13.4; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness (raw wikitext fetched 2026-11-12); print edition/imprint U; source-local chapters/verses; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-039`
* **GRIHA_PRAVESH_AFTER_TRAVEL-040** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Same water-pot procedure for return-entry.  
  Quote: “अग्रेऽम्बुपूर्णं कलशं द्विजांश्च कृत्वा विशेद्वेश्म भकूटशुद्धम्”  
  Location: Muhurta Chintamani 13.4; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness (raw wikitext fetched 2026-11-12); print edition/imprint U; source-local chapters/verses; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-040`
* **GRIHA_PRAVESH_AFTER_TRAVEL-041** — Filed as not a timing rule (re-check); factor `chandra_bala`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Bhakuta (Moon-sign relation) purity required at entry; computation not defined here (Interp.).  
  Quote: “विशेद्वेश्म भकूटशुद्धम्”  
  Location: Muhurta Chintamani 13.4; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness (raw wikitext fetched 2026-11-12); print edition/imprint U; source-local chapters/verses; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-041`
* **GRIHA_PRAVESH_AFTER_TRAVEL-042** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Same Sun-on-left rule for return-entry.  
  Quote: “वामो रविमृत्युसुतार्थलाभतोऽ”  
  Location: Muhurta Chintamani 13.5; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness (raw wikitext fetched 2026-11-12); print edition/imprint U; source-local chapters/verses; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-042`
* **GRIHA_PRAVESH_AFTER_TRAVEL-043** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Royal entry: having entered his own house in a good lagna, the king honours artisans, astrologers, ritualists and citizens with land, gold and cloth. Royal scope (nṛpateḥ); ordinary householder application Interp.  
  Quote: “एवं सुलग्ने स्वगृहं प्रविश्य”  
  Location: Muhurta Chintamani 13.7; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness (raw wikitext fetched 2026-11-12); print edition/imprint U; source-local chapters/verses; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-043`

#### Muhurta Ganapati

* **GRIHA_PRAVESH_AFTER_TRAVEL-004** — Filed as not a timing rule (re-check); factor `scope`; witness typed witness.  
  Why: not a gating rule: NON_GATING:DEFINITION.  
  Text: Ganapati22.22 distinguishes sapurva = entry after residence abroad/travel. Use ritual subtype selector, not a union of all three star lists.  
  Quote: “सपूर्वस्तु प्रवासांते”  
  Location: Muhurta Ganapati 22.22; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22; edition: Typed Sanskrit, VedicPupil publisher-claimed1910 Venkateshvara print; ancestry not independently scan-collated; separate from1885 scan; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-004`

#### Muhurta Martanda (Narayana)

* **GRIHA_PRAVESH_AFTER_TRAVEL-090** — Filed as not a timing rule (re-check); factor `scope`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:DEFINITION.  
  Text: Martandavallabha: sapurva = the entry made at the end of a journey.  
  Quote: “सपूर्वोनामयात्रावसानेयःक्रियते”  
  Location: Muhurta Martanda (Narayana) 6.20 (p.197, n214); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112, Martandavallabha Sanskrit commentary layer; leaf n = printed page + 17; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-090`
* **GRIHA_PRAVESH_AFTER_TRAVEL-092** — Filed as not a timing rule (re-check); factor `nakshatra`; witness visually checked scan.  
  Why: not a gating rule: Sun-star count chakra not formalized.  
  Text: Same Sun-star-counted exclusion for entry.  
  Quote: “सूर्यर्क्षादिभपंचकं मनुमितादष्ट प्रवेशे न सत्”  
  Location: Muhurta Martanda (Narayana) 6.20 (p.197, n214); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112 (with Martandavallabha and Hindi Martandapriya; imprint not recorded); leaf n = printed page + 17; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-092`
* **GRIHA_PRAVESH_AFTER_TRAVEL-093** — Filed as not a timing rule (re-check); factor `apavada`; witness visually checked scan.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Garga (quoted): while the Moon is from Revati to the first quarter of Krittika Venus is blind, auspicious for entry and departure (entry type not specified).  
  Quote: “तावदंधोभवेच्छुक्रःप्रवेशेनिर्गमेशुभः”  
  Location: Muhurta Martanda (Narayana) 7.13 comm. (p.218, n235); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112, Martandavallabha Sanskrit commentary layer; leaf n = printed page + 17; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-093`

#### Narada Purana (Purvabhaga 1.56, jyotisha)

* **GRIHA_PRAVESH_AFTER_TRAVEL-011** — Partial (a list, span, class or table is missing); factor `other_doshas`; witness typed witness.  
  Why: not computable: UNDEFINED_EVALUATIVE_TERM (other_doshas).  
  Text: Omens: what is auspicious when seen at departure is reversed at entry (praveśane); a corpse with weeping at entry is fatal.  
  Quote: “dṛṣṭamātreṇa yātrāyāṃ vyastaṃ sarvaṃ praveśane”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.702–703; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-011`

#### Paraskara Grhyasutra (with Parisista)

* **GRIHA_PRAVESH_AFTER_TRAVEL-008** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Paraskara: having returned from a journey he approaches (worships) the house as before.  
  Quote: “proṣyetya gṛhānupatiṣṭhate pūrvavat”  
  Location: Paraskara Grhyasutra (with Parisista) 1.18.1; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvw/pargs/pargs.htm; edition: TITUS typed e-text, M.G. Bakre ed.; TITUS numbering; no print-page collation; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-008`

#### Sankhayana Grhyasutra

* **GRIHA_PRAVESH_AFTER_TRAVEL-006** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Sankhayana: on returning from a journey he looks at the house (gṛhān samīkṣate) with the verse "gṛhā mā bibhīta…", worships the domestic fire and speaks auspicious words (3.7.1–4). No timing stated.  
  Quote: “atha.proṣya.āyan.gṛhān.samīkṣate”  
  Location: Sankhayana Grhyasutra ŚGS_3.7.1; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm; edition: GRETIL typed e-text, from H. Oldenberg, Indische Studien XV; GRETIL labels (labels follow the sutra in the e-text); research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-006`

#### Tikanikayatra (Varahamihira)

* **GRIHA_PRAVESH_AFTER_TRAVEL-053** — Partial (a list, span, class or table is missing); factor `other_doshas`; witness typed witness.  
  Why: not computable: UNDEFINED_EVALUATIVE_TERM (other_doshas).  
  Text: Tikanikayatra parallel: at entry the auspicious omen positions are the reverse of departure.  
  Quote: “nṛpadarśane gamaṇa(na)vat tadviparītā praveśe tu”  
  Location: Tikanikayatra (Varahamihira) TY_9.23; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-tikanikayAtra.htm; edition: GRETIL e-text, data entry M. Sugita; source field blank; GRETIL labels; not print-collated; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-053`

#### Varaha Grhyasutra

* **GRIHA_PRAVESH_AFTER_TRAVEL-009** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Varaha: having been abroad, he should approach (worship) the house.  
  Quote: “viproṣya gṛhānupatiṣṭhet”  
  Location: Varaha Grhyasutra VGrs_17.22; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_vArAhagRhyasUtra.htm; edition: GRETIL typed e-text, input O. Hellwig from Raghu Vira ed.; GRETIL labels (labels follow the sutra in the e-text); research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-009`

#### Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)

* **GRIHA_PRAVESH_AFTER_TRAVEL-075** — Not formalized / not computable yet; factor `scope`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (scope).  
  Text: Three entry types: apurva = first entry; supurva (sapurva) = at the end of a journey; dvandva = arising from fire-fear etc.  
  Quote: “यात्रावसाने च सुपूर्वसंज्ञः”  
  Location: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.3; https://archive.org/details/zvcn-vasishtha-samhita-vasishtha; edition: Gangavishnu Shrikrishnadas, Lakshmi Venkateshwar Steam Press, Kalyan-Bombay (year not read); IA scan; printed pp.36, 154-155; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-075`
* **GRIHA_PRAVESH_AFTER_TRAVEL-076** — Not formalized / not computable yet; factor `apavada`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Kalashuddhi (the seasonal/period purity, i.e. ayana, month, Jupiter-Venus strength of v.1 — Interp.) is required for new entry but never for dvandva and sapurva entries; for them, a day with pure panchanga for entry and a good lagna, with vastu worship as before.  
  Quote: “नवप्रवेशेऽप्यथ कालशुद्धिर्न द्वंद्वसौपूर्वकयोः कदाचित्”  
  Location: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.2; https://archive.org/details/zvcn-vasishtha-samhita-vasishtha; edition: Gangavishnu Shrikrishnadas, Lakshmi Venkateshwar Steam Press, Kalyan-Bombay (year not read); IA scan; printed pp.36, 154-155; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-076`
* **GRIHA_PRAVESH_AFTER_TRAVEL-077** — Filed as not a timing rule (re-check); factor `procedure`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: For dvandva/sapurva: on an entry day with pure panchanga and a good lagna, vastu worship as before.  
  Quote: “प्रवेशपंचांगदिने सुलग्ने वास्त्वर्चनं पूर्ववदत्र कार्य्यम्”  
  Location: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.2; https://archive.org/details/zvcn-vasishtha-samhita-vasishtha; edition: Gangavishnu Shrikrishnadas, Lakshmi Venkateshwar Steam Press, Kalyan-Bombay (year not read); IA scan; printed pp.36, 154-155; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-077`
* **GRIHA_PRAVESH_AFTER_TRAVEL-081** — Not formalized / not computable yet; factor `nakshatra`; witness visually checked scan.  
  Why: not computable: malefic-occupied star not formalized.  
  Text: In all three entries avoid a star occupied or pierced by a malefic.  
  Quote: “क्रूरग्रहाधिष्ठितविद्धभं च”  
  Location: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.7; https://archive.org/details/zvcn-vasishtha-samhita-vasishtha; edition: Gangavishnu Shrikrishnadas, Lakshmi Venkateshwar Steam Press, Kalyan-Bombay (year not read); IA scan; printed pp.36, 154-155; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-081`
* **GRIHA_PRAVESH_AFTER_TRAVEL-083** — Not formalized / not computable yet; factor `tara_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Entry in the three types judged by the rising sign's place from the doer's birth sign (results by position).  
  Quote: “प्रवेशे सदैव नूनं त्रिविधे विचिन्त्यम्”  
  Location: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.14–15; https://archive.org/details/zvcn-vasishtha-samhita-vasishtha; edition: Gangavishnu Shrikrishnadas, Lakshmi Venkateshwar Steam Press, Kalyan-Bombay (year not read); IA scan; printed pp.36, 154-155; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-083`
* **GRIHA_PRAVESH_AFTER_TRAVEL-084** — Filed as not a timing rule (re-check); factor `chandra_bala`; witness visually checked scan.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Moon strength (nishisha) and tara strength on a panchanga-pure day; Moon not in lagna, 12th, 6th, 8th (vv.12, 16; type not named).  
  Quote: “पंचांगसंशुद्धदिने निशीशताराबले”  
  Location: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.12; https://archive.org/details/zvcn-vasishtha-samhita-vasishtha; edition: Gangavishnu Shrikrishnadas, Lakshmi Venkateshwar Steam Press, Kalyan-Bombay (year not read); IA scan; printed pp.36, 154-155; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-084`
* **GRIHA_PRAVESH_AFTER_TRAVEL-086** — Filed as not a timing rule (re-check); factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Benefics in kendra/trikona/3/2/11, malefics in 3/6/11, Moon not in lagna/12/6/8 (type not named).  
  Quote: “केंद्रत्रिकोणत्रिधनायसंस्थैः शुभैस्त्रिषष्ठायगतैः खलैश्च”  
  Location: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.16; https://archive.org/details/zvcn-vasishtha-samhita-vasishtha; edition: Gangavishnu Shrikrishnadas, Lakshmi Venkateshwar Steam Press, Kalyan-Bombay (year not read); IA scan; printed pp.36, 154-155; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-086`

#### Vishvakarma Prakasha (ch.10 Grihapravesha)

* **GRIHA_PRAVESH_AFTER_TRAVEL-013** — Not formalized / not computable yet; factor `nakshatra`; witness typed witness.  
  Why: not computable: same rule as entry v.31-32 (malefic-star) not formalized.  
  Text: Same v.31-32 rule for return-entry (one of the three entries; the identification of the three types with return-entry is Interp.).  
  Quote: “क्रूरयुक्तं क्रूरविद्धं मुक्तं क्रूरग्रहेण च”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.31–32; https://www.transliteral.org/pages/z100409053001/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 21-40); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-013`
* **GRIHA_PRAVESH_AFTER_TRAVEL-014** — Not formalized / not computable yet; factor `eclipses`; witness typed witness.  
  Why: not computable: eclipse star history not modelled.  
  Text: Same eclipse-star rule for return-entry (three-entry scope).  
  Quote: “प्रवेशे त्रिविधे त्याज्यं ग्रहणेनाभिदूषितम”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.32; https://www.transliteral.org/pages/z100409053001/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 21-40); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-014`
* **GRIHA_PRAVESH_AFTER_TRAVEL-015** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Same latta / kranti-samya rule for return-entry.  
  Quote: “लत्तया निहतं यच्च क्रान्तिसाम्येन दूषितम”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.32; https://www.transliteral.org/pages/z100409053001/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 21-40); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-015`
* **GRIHA_PRAVESH_AFTER_TRAVEL-019** — Filed as not a timing rule (re-check); factor `yoga`; witness typed witness.  
  Why: not a gating rule: kuyoga list not given.  
  Text: Same kuyoga clause for return-entry.  
  Quote: “शुभकर्मणि ये वर्ज्यास्ते वर्ज्यास्मिन प्रवेशने”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.20; https://www.transliteral.org/pages/z100409052847/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 1-20); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-019`
* **GRIHA_PRAVESH_AFTER_TRAVEL-020** — Filed as not a timing rule (re-check); factor `lagna_shuddhi`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Same lagna-purity rule for return-entry.  
  Quote: “त्रिकोणकेन्द्रगैः सौम्यैः स्थिरे व्द्यंगे खलग्रहैः”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.29; https://www.transliteral.org/pages/z100409053001/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 21-40); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-020`
* **GRIHA_PRAVESH_AFTER_TRAVEL-021** — Filed as not a timing rule (re-check); factor `tara_bala`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Same birth-star-count exclusions (auspicious acts).  
  Quote: “जन्मभादृशमं कर्मसांघातर्क्ष तु षोडशम”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.33–34; https://www.transliteral.org/pages/z100409053001/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 21-40); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-021`
* **GRIHA_PRAVESH_AFTER_TRAVEL-022** — Filed as not a timing rule (re-check); factor `chandra_bala`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Same Moon rule for return-entry.  
  Quote: “अष्टमस्थे निशानाथे यदि योगशतैरपि”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.39–40; https://www.transliteral.org/pages/z100409053001/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 21-40); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-022`
* **GRIHA_PRAVESH_AFTER_TRAVEL-023** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Same Sun-on-left entry direction for return-entry.  
  Quote: “पूर्वादिशादि मुखं गेहाद्विशेद्वामो भवेद्यत”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.43; https://www.transliteral.org/pages/z100409053111/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 41-60); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-023`
* **GRIHA_PRAVESH_AFTER_TRAVEL-024** — Filed as not a timing rule (re-check); factor `other_doshas`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Same Sun-sign exclusion (applies to entering a house, village or city).  
  Quote: “कुलीरकन्यकाकुंभे दिनेशे न विशेद्गृहम”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.15; https://www.transliteral.org/pages/z100409052847/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 1-20); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-024`
* **GRIHA_PRAVESH_AFTER_TRAVEL-025** — Not formalized / not computable yet; factor `masa`; witness typed witness.  
  Why: not computable: royal long-absence solar-month purity undefined.  
  Text: After a very long absence, for the king's entry: solar-month (bhanu) purity is to be ensured, entry in a lunar month. Royal scope (nrpati / manujadhipa); application to ordinary householders is Interp.  
  Quote: “भानुशुद्धिःप्रकर्तव्या चान्द्रमासे प्रवेशनम”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.11; https://www.transliteral.org/pages/z100409052847/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 1-20); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-025`
* **GRIHA_PRAVESH_AFTER_TRAVEL-027** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: If the king's entry and departure fall on the same day, the entry (praveshika) rules are considered, not the travel rules (source-local precedence). Royal scope (nrpati / manujadhipa); application to ordinary householders is Interp.  
  Quote: “तदा प्रावेशिकं चिन्त्यं बुधैर्नैव तु यात्रिकम”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.13; https://www.transliteral.org/pages/z100409052847/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 1-20); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-027`
* **GRIHA_PRAVESH_AFTER_TRAVEL-028** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: For kings returning from travel: vastu worship and bhuta-bali on the previous day (reading v.2-3 as one sentence is Interp.). Royal scope (nrpati / manujadhipa); application to ordinary householders is Interp.  
  Quote: “यात्रानिवृत्तौ मनुजाधिपानां वास्तवर्चनं भूतबलिं च पूर्वे”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.2–3; https://www.transliteral.org/pages/z100409052847/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 1-20); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-028`
* **GRIHA_PRAVESH_AFTER_TRAVEL-029** — Not formalized / not computable yet; factor `event_relative_day`; witness typed witness.  
  Why: not computable: ritual instruction (previous day).  
  Text: Vastu worship/bali on the day before the return-entry (same v.2-3, day-offset reading). Royal scope (nrpati / manujadhipa); application to ordinary householders is Interp.  
  Quote: “यात्रानिवृत्तौ मनुजाधिपानां वास्तवर्चनं भूतबलिं च पूर्वे”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.2–3; https://www.transliteral.org/pages/z100409052847/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 1-20); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-029`
* **GRIHA_PRAVESH_AFTER_TRAVEL-030** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Bali offered in the four directions with the "ye bhutani" mantra (procedure continuing v.2). Royal scope (nrpati / manujadhipa); application to ordinary householders is Interp.  
  Quote: “ये भूतानीतिमन्त्रेण चतूर्दिक्षु बलिं हरेत”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.3; https://www.transliteral.org/pages/z100409052847/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 1-20); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-030`

#### Yogayatra (Varahamihira)

* **GRIHA_PRAVESH_AFTER_TRAVEL-044** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Benefics in kendras, Jupiter or Venus in lagna, malefics outside kendras and the 8th. Context: king entering his house at the end of the expedition chapter (YY 16.9-16.15); royal return-entry; ordinary use Interp.  
  Quote: “kendreṣu saumyair guruśukralagne pāpeṣu kendrāṣṭamavarjitesu”  
  Location: Yogayatra (Varahamihira) YY_16.12; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edjha.htm; edition: GRETIL e-text, data entry M. Sugita; GRETIL file "edjha" (ed. Jha per file name; source field blank); GRETIL labels; not print-collated; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-044`
* **GRIHA_PRAVESH_AFTER_TRAVEL-046** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Enter the house when the Moon is favourable (e-text "chrītakare" read as śītakare, Interp.). Context: king entering his house at the end of the expedition chapter (YY 16.9-16.15); royal return-entry; ordinary use Interp.  
  Quote: “gṛhaṃ viśec chrītakare 'nukūle”  
  Location: Yogayatra (Varahamihira) YY_16.12; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edjha.htm; edition: GRETIL e-text, data entry M. Sugita; GRETIL file "edjha" (ed. Jha per file name; source field blank); GRETIL labels; not print-collated; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-046`
* **GRIHA_PRAVESH_AFTER_TRAVEL-049** — Partial (a list, span, class or table is missing); factor `vara`; witness typed witness.  
  Why: not computable: weekday list not given.  
  Text: On an auspicious weekday (not listed). Context: king entering his house at the end of the expedition chapter (YY 16.9-16.15); royal return-entry; ordinary use Interp.  
  Quote: “akṣīṇacandre śubhavāsare ca tithāv arikte ca gṛhapraveśaḥ”  
  Location: Yogayatra (Varahamihira) YY_16.13; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edjha.htm; edition: GRETIL e-text, data entry M. Sugita; GRETIL file "edjha" (ed. Jha per file name; source field blank); GRETIL labels; not print-collated; research file `griha_pravesh_after_travel.md#griha_pravesh_after_travel-049`

### griha_pravesh_new

#### Agni Purana

* **GRIHA_PRAVESH_NEW-068** — Filed as not a timing rule (re-check); factor `panchaka`; witness typed witness.  
  Why: not a gating rule: NON_GATING:NOTE_NEGATIVE_FINDING.  
  Text: Panchaka-related: the source's Shravana-panchaka ban in 121.41ab is stated for gathering grass and wood (fire, fear, disease…); the very next half-verse names Dhanishtha and Shatabhisha (panchaka stars) for house entry. No panchaka ban on house entry is stated here.  
  Quote: “saṅgrahe tṛṇakāṣṭhānāṃ kṛte śravaṇapañcake”  
  Location: Agni Purana 121.41; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm; edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha r; research file `griha_pravesh_new.md#griha_pravesh_new-068`
* **GRIHA_PRAVESH_NEW-070** — Reading unresolved + partial; factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: Venus setting: orb not stated in corpus.  
  Text: 121.40: avoid gṛhakarma when Venus is child, old or set (entry inclusion Interp.).  
  Quote: “bāle vṛddhe 'stage śukre gṛhakarma vivarjayet”  
  Location: Agni Purana 121.40ab; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm; edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha r; research file `griha_pravesh_new.md#griha_pravesh_new-070`

#### Apastamba Grhyasutra

* **GRIHA_PRAVESH_NEW-010** — Filed as not a timing rule (re-check); factor `ritual_location`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Domestic fire installed in the northeast part of house.  
  Quote: “uttarapūrvadeśe”  
  Location: Apastamba Grhyasutra17.7; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm; edition: GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; research file `griha_pravesh_new.md#griha_pravesh_new-010`

#### Asvalayana Grhyasutra

* **GRIHA_PRAVESH_NEW-045** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Asvalayana: house entry (grhaprapadana) — one should enter the house carrying seeds.  
  Quote: “bījavato.gṛhān.prapadyeta”  
  Location: Asvalayana Grhyasutra AsvGS_2.10.1–2; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: GRETIL typed e-text, input M. Tokunaga 1995 from A.F. Stenzler 1864; GRETIL labels (labels follow the sutra in the e-text); research file `griha_pravesh_new.md#griha_pravesh_new-045`

#### Bharadvaja Grhyasutra

* **GRIHA_PRAVESH_NEW-041** — Partial (a list, span, class or table is missing); factor `nakshatra`; witness typed witness.  
  Why: not computable: punya nakshatra: no classical definition.  
  Text: Bharadvaja: house entry under a puṇya nakshatra (list not given in this sutra).  
  Quote: “āpūryamāṇapakṣe puṇye nakṣatre 'ntarāgāre”  
  Location: Bharadvaja Grhyasutra 2.4.1; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/bhargs/bharg.htm; edition: TITUS typed e-text, H.J.W. Salomons ed.; TITUS numbering; no print-page collation; research file `griha_pravesh_new.md#griha_pravesh_new-041`

#### Brhadyatra (Varahamihira)

* **GRIHA_PRAVESH_NEW-039** — Partial (a list, span, class or table is missing); factor `lagna`; witness typed witness.  
  Why: not computable: royal conquered-city subtype.  
  Text: Captured city/fort: with malefics in 3/6/11, kendras/8th/12th free, Jupiter or Venus in kendra, a fixed or own-village sign rising, building of a good house or entry may be done. Royal conquered-city subtype; not ordinary griha pravesh.  
  Quote: “svagrāmyasthirabhodaye subhavanaṃ kāryaṃ praveśo 'pi vā”  
  Location: Brhadyatra (Varahamihira) BY_33.1; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `griha_pravesh_new.md#griha_pravesh_new-039`

#### Kausika-paddhati (Kesava) on Kausika Sutra

* **GRIHA_PRAVESH_NEW-083** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: After punyahavacana the wife carrying the water pot is made to enter, the sacrificer carrying the fire, then the others.  
  Quote: “ityṛcodakumbhasahitāṃ patnīmabhimantrya bāhyato gṛhaṃ praveśayanti”  
  Location: Kausika-paddhati (Kesava) on Kausika Sutra kauśs_5,7{43}.10; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_kezava-kauzikapaddhati.htm; edition: GRETIL e-text, data entry K. Gokhale; source field blank; GRETIL labels; not print-collated; research file `griha_pravesh_new.md#griha_pravesh_new-083`
* **GRIHA_PRAVESH_NEW-084** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Shraddha: some do it after, some before (attributed alternatives; no ranking).  
  Quote: “śrāddhaṃ ca kecit paścāt kurvanti kecit pūrvaṃ kurvanti”  
  Location: Kausika-paddhati (Kesava) on Kausika Sutra kauśs_5,7{43}.15; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_kezava-kauzikapaddhati.htm; edition: GRETIL e-text, data entry K. Gokhale; source field blank; GRETIL labels; not print-collated; research file `griha_pravesh_new.md#griha_pravesh_new-084`

#### Kausitaki Grhyasutra

* **GRIHA_PRAVESH_NEW-044** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Kausitaki parallel: enters with the eldest son and the wife, with grain.  
  Quote: “jyeṣṭhaṃ putramādāya jāyayā saddadhānyāḥ prapadyate”  
  Location: Kausitaki Grhyasutra 3.3.6; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/rv/kausgs/kausg.htm; edition: TITUS typed e-text, T.R. Chintamani ed.; TITUS numbering; no print-page collation; research file `griha_pravesh_new.md#griha_pravesh_new-044`

#### Manava Grhyasutra

* **GRIHA_PRAVESH_NEW-047** — Filed as not a timing rule (re-check); factor `nakshatra`; witness typed witness.  
  Why: not a gating rule: back-reference scope is interpretive.  
  Text: Manava house (avasana) rite: he enters "as explained before" (yathā purastād vyākhyātam), i.e. by back-reference to ManGS 1.14.6 (entry on Rohini or Mula or a puṇya star). Whether the back-reference imports the star clause or only the procedure is Interp.  
  Quote: “prapadyate yathā purastādvyākhyātam”  
  Location: Manava Grhyasutra ManGS_2,11.16; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_mAnavagRhyasUtra-maitrAyaNIyamAnavagRhyasUtra.htm; edition: GRETIL typed e-text, Sansknet input from R.H. Sastri ed.; GRETIL labels (labels follow the sutra in the e-text); research file `griha_pravesh_new.md#griha_pravesh_new-047`

#### Muhurta Chintamani

* **GRIHA_PRAVESH_NEW-003-P3C01** — Filed as not a timing rule (re-check); factor `lagna_shuddhi`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Fourth/eighth clear.  
  Quote: “शुद्धाम्बुरन्ध्रे विजनुर्भमृत्यौ”  
  Location: MC 13.3–4; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `griha_pravesh_new.md#griha_pravesh_new-003-p3c01`
* **GRIHA_PRAVESH_NEW-003-P3C02** — Filed as not a timing rule (re-check); factor `tara_bala`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Avoid natal star/eighth in the cited entry prescription.  
  Quote: “शुद्धाम्बुरन्ध्रे विजनुर्भमृत्यौ”  
  Location: MC 13.3–4; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `griha_pravesh_new.md#griha_pravesh_new-003-p3c02`
* **GRIHA_PRAVESH_NEW-004-P3C01** — Filed as not a timing rule (re-check); factor `tithi`; witness typed witness.  
  Why: not a gating rule: door-facing input; fulla not a defined class.  
  Text: East-facing door: fulla group.  
  Quote: “पूर्णे तिथौ प्राग्वदने गृहे शुभो”  
  Location: MC 13.5; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `griha_pravesh_new.md#griha_pravesh_new-004-p3c01`
* **GRIHA_PRAVESH_NEW-004-P3C02** — Filed as not a timing rule (re-check); factor `tithi`; witness typed witness.  
  Why: not a gating rule: door-facing input not modelled.  
  Text: South-facing door: nanda group.  
  Quote: “नन्दादिके याम्यजलोत्तरानने”  
  Location: MC 13.5; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `griha_pravesh_new.md#griha_pravesh_new-004-p3c02`
* **GRIHA_PRAVESH_NEW-004-P3C03** — Filed as not a timing rule (re-check); factor `tithi`; witness typed witness.  
  Why: not a gating rule: door-facing input not modelled.  
  Text: West-facing door: bhadra tithi group, not Vishti karana.  
  Quote: “नन्दादिके याम्यजलोत्तरानने”  
  Location: MC 13.5; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `griha_pravesh_new.md#griha_pravesh_new-004-p3c03`
* **GRIHA_PRAVESH_NEW-004-P3C04** — Filed as not a timing rule (re-check); factor `tithi`; witness typed witness.  
  Why: not a gating rule: door-facing input not modelled.  
  Text: North-facing door: jaya group.  
  Quote: “नन्दादिके याम्यजलोत्तरानने”  
  Location: MC 13.5; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `griha_pravesh_new.md#griha_pravesh_new-004-p3c04`
* **GRIHA_PRAVESH_NEW-033** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: Jupiter/Venus setting: orb not stated in corpus.  
  Text: MC5.26 includes house entry among named rites barred during Jupiter/Venus balya/asta/vrddha. MC13.2 supplies a scoped old/emergency-entry exception; no universal exemption for ordinary first entry.  
  Quote: “नो वा बाल्यास्तवार्धे”  
  Location: Muhurta Chintamani 5.26–28 +13.2; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained; research file `griha_pravesh_new.md#griha_pravesh_new-033`

#### Muhurta Ganapati

* **GRIHA_PRAVESH_NEW-012** — Not formalized / not computable yet; factor `ayana`; witness typed witness.  
  Why: applies only in a special occasion (absent by default).  
  Text: Uttarayana for new-house entry; verse addresses king.  
  Quote: “नवगेहस्य”  
  Location: Muhurta Ganapati 22.1; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `griha_pravesh_new.md#griha_pravesh_new-012`
* **GRIHA_PRAVESH_NEW-013** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Vastu worship before entry.  
  Quote: “कृत्वा प्राग्वास्तुपूजनम्”  
  Location: Muhurta Ganapati 22.1; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `griha_pravesh_new.md#griha_pravesh_new-013`
* **GRIHA_PRAVESH_NEW-023** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Movable lagna permitted with good amsha and upachaya placement; referent of upachaya requires birth-frame verification.  
  Quote: “चरेपि सत्”  
  Location: Muhurta Ganapati 22.11; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `griha_pravesh_new.md#griha_pravesh_new-023`
* **GRIHA_PRAVESH_NEW-024** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Benefics kendra/trikona/11/2.  
  Quote: “शुभैः केंद्रत्रिकोणायद्विगैः”  
  Location: Muhurta Ganapati 22.12; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `griha_pravesh_new.md#griha_pravesh_new-024`
* **GRIHA_PRAVESH_NEW-025** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Malefics 11/3/6.  
  Quote: “आयत्रिषष्ठगैः पापैः”  
  Location: Muhurta Ganapati 22.12; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `griha_pravesh_new.md#griha_pravesh_new-025`
* **GRIHA_PRAVESH_NEW-026** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Eighth and fourth clear.  
  Quote: “शुद्धेऽष्टमे तुर्ये”  
  Location: Muhurta Ganapati 22.12; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `griha_pravesh_new.md#griha_pravesh_new-026`
* **GRIHA_PRAVESH_NEW-027** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Do not enter roofless new house.  
  Quote: “अनाच्छन्नं नवं गृहम्”  
  Location: Muhurta Ganapati 22.25; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `griha_pravesh_new.md#griha_pravesh_new-027`
* **GRIHA_PRAVESH_NEW-028** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Do not enter new house without doors.  
  Quote: “कपाटरहितं”  
  Location: Muhurta Ganapati 22.25; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `griha_pravesh_new.md#griha_pravesh_new-028`
* **GRIHA_PRAVESH_NEW-029** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Do not enter without Vastu worship.  
  Quote: “वास्तुपूजनवर्जितम्”  
  Location: Muhurta Ganapati 22.25; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `griha_pravesh_new.md#griha_pravesh_new-029`
* **GRIHA_PRAVESH_NEW-034** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: Jupiter/Venus setting: orb not stated in corpus.  
  Text: Ganapati14.73–74 names first new-house entry among rites not done with Jupiter/Venus absent or in infancy/old age. Urgent-entry22.3 waives asta inquiry specifically; other predicates not expressly cancelled.  
  Quote: “नवगेहप्रवेशादीन्न कुर्याद्दक्षिणायने”  
  Location: Muhurta Ganapati 14.73–74; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14?page=2; edition: Typed Sanskrit, VedicPupil publisher-claimed1910 Venkateshvara print; ancestry not independently scan-collated; separate from1885 scan; research file `griha_pravesh_new.md#griha_pravesh_new-034`
* **GRIHA_PRAVESH_NEW-035** — Not formalized / not computable yet; factor `scope`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (scope).  
  Text: Ganapati22.22 distinguishes apurva = first entry into new house. Use ritual subtype selector, not a union of all three star lists.  
  Quote: “सपूर्वस्तु प्रवासांते”  
  Location: Muhurta Ganapati 22.22; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22; edition: Typed Sanskrit, VedicPupil publisher-claimed1910 Venkateshvara print; ancestry not independently scan-collated; separate from1885 scan; research file `griha_pravesh_new.md#griha_pravesh_new-035`
* **GRIHA_PRAVESH_NEW-036** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Ganapati22.10 also excludes dagdha, mrti and bad Moon. Exact algorithms for these tokens not defined in this verse; do not discard them because earlier extracted record only listed rikta/new Moon.  
  Quote: “रिक्ता दग्धास्त्वमा मृतिः”  
  Location: Muhurta Ganapati 22.10; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22; edition: Typed Sanskrit, VedicPupil publisher-claimed1910 Venkateshvara print; ancestry not independently scan-collated; separate from1885 scan; research file `griha_pravesh_new.md#griha_pravesh_new-036`
* **GRIHA_PRAVESH_NEW-037** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Ganapati22.15 door-facing tithi groups include15 for east, while22.10 rejects amavasya. Whether15 means full Moon only in this overlap is unstated here; preserve explicit amavasya prohibition without inventing general positivity-over-negativity hierarchy.  
  Quote: “भद्रा प्रत्यङ्मुखे”  
  Location: Muhurta Ganapati 22.10,15; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22; edition: Typed Sanskrit, VedicPupil publisher-claimed1910 Venkateshvara print; ancestry not independently scan-collated; separate from1885 scan; research file `griha_pravesh_new.md#griha_pravesh_new-037`
* **GRIHA_PRAVESH_NEW-038** — Reading unresolved; factor `lagna`; witness typed witness.  
  Why: not computable: natal referent unverified.  
  Text: Ganapati22.12 ends vijanurbhashtamengake. Exact natal star/rashi/lagna referent remains unverified; do not silently equate it to Raman’s favourable natal-entry placements.  
  Quote: “विजनुर्भाष्टमेंगके”  
  Location: Muhurta Ganapati 22.12; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22; edition: Typed Sanskrit, VedicPupil publisher-claimed1910 Venkateshvara print; ancestry not independently scan-collated; separate from1885 scan; research file `griha_pravesh_new.md#griha_pravesh_new-038`

#### Muhurta Martanda (Narayana)

* **GRIHA_PRAVESH_NEW-090** — Filed as not a timing rule (re-check); factor `scope`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:DEFINITION.  
  Text: Martandavallabha: apurva = the first entry into a new house.  
  Quote: “अपूर्वोनामनूतनगृहेप्रथमःप्रवेश”  
  Location: Muhurta Martanda (Narayana) 6.20 (p.197, n214); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112, Martandavallabha Sanskrit commentary layer; leaf n = printed page + 17; research file `griha_pravesh_new.md#griha_pravesh_new-090`
* **GRIHA_PRAVESH_NEW-092** — Filed as not a timing rule (re-check); factor `nakshatra`; witness visually checked scan.  
  Why: not a gating rule: Sun-star count chakra not formalized.  
  Text: Kalasha-chakra type exclusion: five stars from the Sun's star, and eight counted from the 14th, are not good for entry.  
  Quote: “सूर्यर्क्षादिभपंचकं मनुमितादष्ट प्रवेशे न सत्”  
  Location: Muhurta Martanda (Narayana) 6.20 (p.197, n214); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112 (with Martandavallabha and Hindi Martandapriya; imprint not recorded); leaf n = printed page + 17; research file `griha_pravesh_new.md#griha_pravesh_new-092`

#### Muhurta Prakasha (Chaturthi Lal, with Bhashatika)

* **GRIHA_PRAVESH_NEW-072** — Filed as not a timing rule (re-check); factor `chandra_bala`; witness visually checked scan.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: For house (gṛhe), village, country, war, service and dealings the name-rashi is primary, not the birth rashi. Applying "gṛhe" to griha pravesh is Interp. CONFLICTS with 5.152 ("sarvamāṅgalye" -> birth rashi) — unresolved.  
  Quote: “देशे ग्रामे गृहे युद्धे सेवायां व्यवहारके । नामराशेः प्रधानत्वं”  
  Location: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.150, printed p.79; https://archive.org/details/muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal; edition: archive.org scan "Muhurta Prakasha or Chaturthi Lal Prakash"; imprint/date U (not title-page collated); Prakarana 5, vv.144-152, pdf 92-93 (printed 78 inferred ; research file `griha_pravesh_new.md#griha_pravesh_new-072`

#### Narada Purana (Purvabhaga 1.56, jyotisha)

* **GRIHA_PRAVESH_NEW-049** — Not formalized / not computable yet; factor `event_relative_day`; witness typed witness.  
  Why: not computable: ritual instruction (previous day).  
  Text: Perform vastu-puja and bali on the previous day (before entry).  
  Quote: “vidhāya pūrvadivase vāstupūjābalikriyām”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.713; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `griha_pravesh_new.md#griha_pravesh_new-049`
* **GRIHA_PRAVESH_NEW-052** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: Jupiter/Venus visibility: orb not stated in corpus.  
  Text: Entry auspicious when Jupiter and Venus are visible.  
  Quote: “devejyaśukrayorddṛśyamānayoḥ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.715; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `griha_pravesh_new.md#griha_pravesh_new-052`
* **GRIHA_PRAVESH_NEW-058** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Benefics in trikona/kendra, malefics in 3/11/6; lagna/12/8/6 free of the Moon(?) (718b reading Interp.).  
  Quote: “trikoṇakendrasaṃsthaiś saumyaistryāyārigaiḥ paraiḥ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.718; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `griha_pravesh_new.md#griha_pravesh_new-058`
* **GRIHA_PRAVESH_NEW-059** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: If the entry lagna is the doer's janma rashi/lagna or upachaya from them — prosperity; otherwise grief and poverty.  
  Quote: “karturṣā janmabhe lagne tābhyāmupacaye”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.719; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `griha_pravesh_new.md#griha_pravesh_new-059`
* **GRIHA_PRAVESH_NEW-060** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Enter keeping the Sun on the left, with a water-vessel (bhṛṅgāra) in front, after decorating the house, with auspicious sounds.  
  Quote: “kṛtvārkaṃ vāmato vidvānbhṛṅgāraṃ cāgrato viśet”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.720; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `griha_pravesh_new.md#griha_pravesh_new-060`
* **GRIHA_PRAVESH_NEW-061** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Vastu-puja for entering a new house (600–617); one who enters without vastu-puja suffers.  
  Quote: “akṛtvā vāstupūjāṃ yaḥ praviśennavamandiram”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.618; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `griha_pravesh_new.md#griha_pravesh_new-061`
* **GRIHA_PRAVESH_NEW-062** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Do not enter a house without door-leaves, without roof, or without bali and feeding.  
  Quote: “akapāṭamanācchannamadattabalibhojanam”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.619; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `griha_pravesh_new.md#griha_pravesh_new-062`

#### Narada Samhita (Jyotisha)

* **GRIHA_PRAVESH_NEW-030** — Filed as not a timing rule (re-check); factor `nakshatra`; witness visually checked scan.  
  Why: not a gating rule: SUBTYPE_UNBOUND_EVIDENCE.  
  Text: Anuradha supports entry in the general activity list; new/old subtype not distinguished here.  
  Location: Narada Samhita (Jyotisha) 6.19; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `griha_pravesh_new.md#griha_pravesh_new-030`
* **GRIHA_PRAVESH_NEW-031** — Filed as not a timing rule (re-check); factor `nakshatra`; witness visually checked scan.  
  Why: not a gating rule: SUBTYPE_UNBOUND_EVIDENCE.  
  Text: Dhanishtha permits griha-pravesha in the list; new/old subtype unspecified.  
  Location: Narada Samhita (Jyotisha) 6.23; printed72/PDF82; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `griha_pravesh_new.md#griha_pravesh_new-031`
* **GRIHA_PRAVESH_NEW-032** — Filed as not a timing rule (re-check); factor `nakshatra`; witness visually checked scan.  
  Why: not a gating rule: SUBTYPE_UNBOUND_EVIDENCE.  
  Text: Revati permits pravesha in this list; new/old subtype unspecified.  
  Location: Narada Samhita (Jyotisha) 6.25; printed72/PDF82; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `griha_pravesh_new.md#griha_pravesh_new-032`

#### Paraskara Grhyasutra (with Parisista)

* **GRIHA_PRAVESH_NEW-046** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Paraskara salakarman: the house is built on a puṇya day (3.4.2); he enters with permission of the Brahman (3.4.6); when finished he enters (niṣṭhitāṃ prapadyate, 3.4.18). Entry has no separate time in 3.4.  
  Quote: “niṣṭhitāṃ prapadyate”  
  Location: Paraskara Grhyasutra (with Parisista) 3.4.18; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvw/pargs/pargs.htm; edition: TITUS typed e-text, M.G. Bakre ed.; TITUS numbering; no print-page collation; research file `griha_pravesh_new.md#griha_pravesh_new-046`

#### Sankhayana Grhyasutra

* **GRIHA_PRAVESH_NEW-042** — Not formalized / not computable yet; factor `time_of_day`; witness typed witness.  
  Why: stage outside the activity's main rite: rathantara_oblations, vamadevya_oblations, brhat_oblations.  
  Text: Sankhayana house-entry rite (gṛhapraveśa): oblations with Rathantara verses in the forenoon, Vamadevya at midday, Brhat in the afternoon. Times of the oblation sets within the rite, not an entry-time window.  
  Quote: “bṛhato.apara.ahṇe”  
  Location: Sankhayana Grhyasutra ŚGS_3.4.5–7; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm; edition: GRETIL typed e-text, from H. Oldenberg, Indische Studien XV; GRETIL labels (labels follow the sutra in the e-text); research file `griha_pravesh_new.md#griha_pravesh_new-042`
* **GRIHA_PRAVESH_NEW-043** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Sankhayana: after the oblations he enters taking the eldest son and the wife, carrying grain (sahadhanyah).  
  Quote: “jyeṣṭham.putram.ādāya.jāyām.ca.sahadhānyaḥ.prapadyeta”  
  Location: Sankhayana Grhyasutra ŚGS_3.4.9; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm; edition: GRETIL typed e-text, from H. Oldenberg, Indische Studien XV; GRETIL labels (labels follow the sutra in the e-text); research file `griha_pravesh_new.md#griha_pravesh_new-043`

#### Shighrabodha (with Hindi commentary)

* **GRIHA_PRAVESH_NEW-079** — Filed as not a timing rule (re-check); factor `chandra_bala`; witness visually checked scan.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: With an auspicious Moon (śubhe candre); criteria not defined here.  
  Quote: “शुभे चन्द्रे”  
  Location: Shighrabodha (with Hindi commentary) v.42, printed p.53 (inferred); https://archive.org/details/shighrabodha; edition: archive.org scan id "shighrabodha"; author attribution, commentator and imprint U (not title-page collated); pdf 57 and 65 (printed 45 / 53 inferred); research file `griha_pravesh_new.md#griha_pravesh_new-079`

#### Vidyamadhaviya (Vidyamadhava)

* **GRIHA_PRAVESH_NEW-097** — Filed as not a timing rule (re-check); factor `scope`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:DEFINITION.  
  Text: Commentary on v.18 states the rule for a new house (navagṛha); no other entry type is defined here.  
  Quote: “नवगृहस्य प्रवेशे स्थिराख्या मृद्वाख्याश्चाष्टौ ताराश्शस्ताः”  
  Location: Vidyamadhaviya (Vidyamadhava) vol.II v.18 comm. (p.283, n297); https://archive.org/details/in.ernet.dli.2015.485552; edition: DLI scan 2015.485552, vol. II, Muhurtadipika commentary layer; research file `griha_pravesh_new.md#griha_pravesh_new-097`
* **GRIHA_PRAVESH_NEW-100** — Filed as not a timing rule (re-check); factor `time_of_day`; witness visually checked scan.  
  Why: not a gating rule: conditional night entry (benefic rising) not formalized.  
  Text: Jyotisharnava (quoted): some praise night entry with a benefic rising; at night with Moon strength, by day with Sun strength; by day or night with a very auspicious rising. CONFLICT with MM "kvacit" and NP 717 forenoon (P7-C03).  
  Quote: “रात्रौ चन्द्रबले कुर्याद्दिवा सूर्यबले सति”  
  Location: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.288, n302); https://archive.org/details/in.ernet.dli.2015.485552; edition: DLI scan 2015.485552, vol. II, Muhurtadipika commentary layer; research file `griha_pravesh_new.md#griha_pravesh_new-100`
* **GRIHA_PRAVESH_NEW-101** — Filed as not a timing rule (re-check); factor `yoga`; witness visually checked scan.  
  Why: not a gating rule: amrita-siddhi table not extracted.  
  Text: Commentary: amrita-siddhi combinations of tithi, weekday and star are very auspicious at entry.  
  Quote: “वरा अमृतसिद्धाख्याः तिथिवारर्क्षयोगाश्च प्रवेशे अतिशुभाः”  
  Location: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.288, n302); https://archive.org/details/in.ernet.dli.2015.485552; edition: DLI scan 2015.485552, vol. II, Muhurtadipika commentary layer; research file `griha_pravesh_new.md#griha_pravesh_new-101`
* **GRIHA_PRAVESH_NEW-103** — Not formalized / not computable yet; factor `other_doshas`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Root: Venus best when to the right or behind the entrant; elsewhere (left/front) avoided. (Venus position, not combustion.)  
  Quote: “श्रेष्ठो दक्षिणपृष्ठभागनिरतः शुक्रोऽत्र वर्ज्योऽन्यगः”  
  Location: Vidyamadhaviya (Vidyamadhava) vol.II (p.288, n302); https://archive.org/details/in.ernet.dli.2015.485552; edition: DLI scan 2015.485552, vol. II (ch.6-10), IA date 1925, with Muhurtadipika; series/editor not read from title page; research file `griha_pravesh_new.md#griha_pravesh_new-103`
* **GRIHA_PRAVESH_NEW-104** — Not formalized / not computable yet; factor `chandra_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Root: upachaya places (from the doer's birth sign/lagna) are auspicious for entry.  
  Quote: “कर्तुस्तत्र शुभप्रदान्युपचयस्थानान्यथो नूतने”  
  Location: Vidyamadhaviya (Vidyamadhava) vol.II (p.288, n302); https://archive.org/details/in.ernet.dli.2015.485552; edition: DLI scan 2015.485552, vol. II (ch.6-10), IA date 1925, with Muhurtadipika; series/editor not read from title page; research file `griha_pravesh_new.md#griha_pravesh_new-104`
* **GRIHA_PRAVESH_NEW-105** — Not formalized / not computable yet; factor `event_relative_day`; witness visually checked scan.  
  Why: not computable: departure-relative count (travel input) not applicable to new entry.  
  Text: Root: for a new house avoid the 9th month and the 9th day counted from the departure etc. (reference point "nirgamana" = leaving; Interp.).  
  Quote: “त्याज्यो निर्गमनादिकोऽत्र नवमो मासस्तथा वासरः”  
  Location: Vidyamadhaviya (Vidyamadhava) vol.II (p.288, n302); https://archive.org/details/in.ernet.dli.2015.485552; edition: DLI scan 2015.485552, vol. II (ch.6-10), IA date 1925, with Muhurtadipika; series/editor not read from title page; research file `griha_pravesh_new.md#griha_pravesh_new-105`

#### Vishvakarma Prakasha (ch.10 Grihapravesha)

* **GRIHA_PRAVESH_NEW-080** — Reading unresolved; factor `eclipses`; witness typed witness.  
  Why: not computable: eclipse star history not modelled.  
  Text: Same eclipse-star rule for new-house entry (three-entry scope).  
  Quote: “प्रवेशे त्रिविधे त्याज्यं ग्रहणेनाभिदूषितम”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.32; https://www.transliteral.org/pages/z100409053001/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 21-40); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_new.md#griha_pravesh_new-080`
* **GRIHA_PRAVESH_NEW-081** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: A lamp is given on the previous day, then vastu-puja.  
  Quote: “दद्याद्दीपं पूर्वदिने वास्तुपूजां ततश्चरेत”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.4; https://www.transliteral.org/pages/z100409052847/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 1-20); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_new.md#griha_pravesh_new-081`

### griha_pravesh_old

#### Brhat Samhita (Varahamihira)

* **GRIHA_PRAVESH_OLD-040** — Filed as not a timing rule (re-check); factor `lagna_shuddhi`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: For all undertakings: 12th, kendras and 8th free of malefics, malefics in 3/6/11, Jupiter or Venus in a kendra or lagna.  
  Quote: “śuddhair dvādaśa^kendra^naidhanagṛhaiḥ pāpais triṣaṣṭhāyagair”  
  Location: Brhat Samhita (Varahamihira) 97.16a-c; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm; edition: GRETIL e-text, data entry M. Yano and M. Sugita from A.V. Tripathi (Sarasvati Bhavan) with Kern readings; GRETIL labels; not print-collated; research file `griha_pravesh_old.md#griha_pravesh_old-040`

#### Jyotirnibandha

* **GRIHA_PRAVESH_OLD-047** — Filed as not a timing rule (re-check); factor `scope`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:DEFINITION.  
  Text: Same verse: dvandva entry arises from fire-fear etc. Scope: dvandva entry (arising from fire-fear etc.), the emergency branch — must be distinguished from ordinary old-house (jirna) entry; linking dvandva to the old-house profile is Interp.  
  Quote: “द्वन्द्वाह्वयं चाग्निभयादिजातं”  
  Location: Jyotirnibandha (Shivaraja) p.177 v.14; https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H; edition: Anandashrama Sanskrit Series 85 (IA scan; editor/year not read from title page); printed pp.176-177; research file `griha_pravesh_old.md#griha_pravesh_old-047`
* **GRIHA_PRAVESH_OLD-054** — Filed as not a timing rule (re-check); factor `guru_shukra_asta`; witness visually checked scan.  
  Why: not a gating rule: Jupiter/Venus visibility: orb not stated in corpus.  
  Text: Narada (quoted): entry auspicious when Jupiter and Venus are visible (not combust). CONFLICTS with Vishvakarma 10.28 (no maudhya for old house).  
  Quote: “शुभः प्रवेशो देवेज्यशुक्रयोर्दृश्यमानयोः”  
  Location: Jyotirnibandha (Shivaraja) p.176 v.4; https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H; edition: Anandashrama Sanskrit Series 85 (IA scan; editor/year not read from title page); printed pp.176-177; research file `griha_pravesh_old.md#griha_pravesh_old-054`
* **GRIHA_PRAVESH_OLD-056** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness visually checked scan.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Enter by the star of the direction the door faces (dvara-nakshatra).  
  Quote: “यद्दिङ्मुखं गृहद्वारं तद्द्वारर्क्षे गृहं विशेत्”  
  Location: Jyotirnibandha (Shivaraja) p.176 v.5; https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H; edition: Anandashrama Sanskrit Series 85 (IA scan; editor/year not read from title page); printed pp.176-177; research file `griha_pravesh_old.md#griha_pravesh_old-056`

#### Kausika-paddhati (Kesava) on Kausika Sutra

* **GRIHA_PRAVESH_OLD-042** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Shanti for a house (or field, cow-pen) afflicted by the flesh-eating (funeral) fire: palasha amulet with "ye agnayah". Relevance to re-entry of an old house is Interp.  
  Quote: “atha kravyādopahatagṛhe kṣetre vānyatra goṣṭhe vā yatra kvacit tatra śāntirucyate”  
  Location: Kausika-paddhati (Kesava) on Kausika Sutra kauśs_5,7{43}.16; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_kezava-kauzikapaddhati.htm; edition: GRETIL e-text, data entry K. Gokhale; source field blank; GRETIL labels; not print-collated; research file `griha_pravesh_old.md#griha_pravesh_old-042`

#### Muhurta Chintamani

* **GRIHA_PRAVESH_OLD-003** — Not formalized / not computable yet; factor `guru_shukra_asta`; witness typed witness.  
  Why: cancel guard (no in-profile target).  
  Text: No necessary asta etc consideration in this scoped old/emergency clause, NOT blanket exemption for all new entries.  
  Quote: “नावश्यमस्तादिविचारणाऽत्र”  
  Location: MC 13.2; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `griha_pravesh_old.md#griha_pravesh_old-003`
* **GRIHA_PRAVESH_OLD-031** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Vastu worship and bhuta-bali on mridu, dhruva, kshipra, chara stars or Mula (before entry; entry type not named).  
  Quote: “वास्त्वर्चनं भूतबलिं च कारयेत्”  
  Location: Muhurta Chintamani 13.3; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness (raw wikitext fetched 2026-11-12); print edition/imprint U; source-local chapters/verses; research file `griha_pravesh_old.md#griha_pravesh_old-031`
* **GRIHA_PRAVESH_OLD-032** — Filed as not a timing rule (re-check); factor `lagna_shuddhi`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Lagna: benefics in trikona, kendra, 11th, 2nd, 3rd; malefics in 3, 6, 11.  
  Quote: “त्रिकोणकेन्द्रायधनत्रिगैः शुभैर्लग्ने त्रिषष्ठायगतैश्च पापकैः”  
  Location: Muhurta Chintamani 13.3; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness (raw wikitext fetched 2026-11-12); print edition/imprint U; source-local chapters/verses; research file `griha_pravesh_old.md#griha_pravesh_old-032`
* **GRIHA_PRAVESH_OLD-036** — Filed as not a timing rule (re-check); factor `tara_bala`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Not the birth star or the 8th from birth sign (vijanurbha-mrtyu).  
  Quote: “शुद्धाम्बुरन्ध्रे विजनुर्भमृत्यौ”  
  Location: Muhurta Chintamani 13.4; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness (raw wikitext fetched 2026-11-12); print edition/imprint U; source-local chapters/verses; research file `griha_pravesh_old.md#griha_pravesh_old-036`
* **GRIHA_PRAVESH_OLD-037** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Enter with a water-filled pot and Brahmins in front.  
  Quote: “अग्रेऽम्बुपूर्णं कलशं द्विजांश्च कृत्वा विशेद्वेश्म भकूटशुद्धम्”  
  Location: Muhurta Chintamani 13.4; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness (raw wikitext fetched 2026-11-12); print edition/imprint U; source-local chapters/verses; research file `griha_pravesh_old.md#griha_pravesh_old-037`
* **GRIHA_PRAVESH_OLD-038** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Sun on the left by house facing (5-house groups from 8th/5th/2nd/11th).  
  Quote: “वामो रविमृत्युसुतार्थलाभतोऽ”  
  Location: Muhurta Chintamani 13.5; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness (raw wikitext fetched 2026-11-12); print edition/imprint U; source-local chapters/verses; research file `griha_pravesh_old.md#griha_pravesh_old-038`

#### Muhurta Chintamani with Pramitakshara commentary

* **GRIHA_PRAVESH_OLD-043** — Not formalized / not computable yet; factor `scope`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (scope).  
  Text: Pramitakshara: jirna = an old house or one built by another; repair after fire, heavy rain, royal wrath etc.  
  Quote: “जीर्णे पुरातने ऽन्येनिर्मिते गृहे”  
  Location: Muhurta Chintamani with Pramitakshara commentary pdf 236 (on 13.2); https://archive.org/details/in.ernet.dli.2015.344819; edition: Digital Library of India scan 2015.344819 (lithograph; imprint not yet read); pdf 236, commentary on 13.2; research file `griha_pravesh_old.md#griha_pravesh_old-043`
* **GRIHA_PRAVESH_OLD-070** — Not formalized / not computable yet; factor `guru_shukra_asta`; witness visually checked scan.  
  Why: not computable: exemption note (asta not computed).  
  Text: Root 13.2 as embedded in this lithograph: for the old house there is no necessary consideration of (planetary) setting etc.  
  Quote: “नावश्यमस्तादिविचारणात्र”  
  Location: Muhurta Chintamani with Pramitakshara commentary pdf 236 row 7 (root 13.2); https://archive.org/details/in.ernet.dli.2015.344819; edition: Digital Library of India scan 2015.344819 (lithograph; imprint not yet read); pdf 236, commentary on 13.2, rows 7-9; research file `griha_pravesh_old.md#griha_pravesh_old-070`

#### Muhurta Ganapati

* **GRIHA_PRAVESH_OLD-005** — Not formalized / not computable yet; factor `guru_shukra_asta`; witness typed witness.  
  Why: cancel guard (no in-profile target).  
  Text: Urgent entry: do not examine asta; urgency qualifier retained.  
  Quote: “आवश्यके प्रवेशे”  
  Location: Muhurta Ganapati 22.3; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `griha_pravesh_old.md#griha_pravesh_old-005`
* **GRIHA_PRAVESH_OLD-007** — Filed as not a timing rule (re-check); factor `scope`; witness typed witness.  
  Why: not a gating rule: NON_GATING:DEFINITION.  
  Text: Ganapati22.22 distinguishes purva-apurva = other/rebuilt-house entry, contextual identification. Use ritual subtype selector, not a union of all three star lists.  
  Quote: “सपूर्वस्तु प्रवासांते”  
  Location: Muhurta Ganapati 22.22; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22; edition: Typed Sanskrit, VedicPupil publisher-claimed1910 Venkateshvara print; ancestry not independently scan-collated; separate from1885 scan; research file `griha_pravesh_old.md#griha_pravesh_old-007`

#### Muhurta Martanda (Narayana)

* **GRIHA_PRAVESH_OLD-064** — Filed as not a timing rule (re-check); factor `scope`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:DEFINITION.  
  Text: Martandavallabha: dvyatmaka = the entry made again into a house destroyed by fire etc.  
  Quote: “द्व्यात्मकोनाम अग्न्यादिनानष्टगृहे पुनर्यःक्रियते”  
  Location: Muhurta Martanda (Narayana) 6.20 (p.197, n214); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112, Martandavallabha Sanskrit commentary layer; leaf n = printed page + 17; research file `griha_pravesh_old.md#griha_pravesh_old-064`
* **GRIHA_PRAVESH_OLD-066** — Filed as not a timing rule (re-check); factor `nakshatra`; witness visually checked scan.  
  Why: not a gating rule: Sun-star count chakra not formalized.  
  Text: Same Sun-star-counted exclusion for entry.  
  Quote: “सूर्यर्क्षादिभपंचकं मनुमितादष्ट प्रवेशे न सत्”  
  Location: Muhurta Martanda (Narayana) 6.20 (p.197, n214); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112 (with Martandavallabha and Hindi Martandapriya; imprint not recorded); leaf n = printed page + 17; research file `griha_pravesh_old.md#griha_pravesh_old-066`

#### Muhurta Prakasha (Chaturthi Lal, with Bhashatika)

* **GRIHA_PRAVESH_OLD-012** — Filed as not a timing rule (re-check); factor `chandra_bala`; witness visually checked scan.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Same as S36 for an old/re-entered house (gṛhe is not sub-typed by the source; Interp.). Conflict with 5.152 kept.  
  Quote: “देशे ग्रामे गृहे युद्धे सेवायां व्यवहारके । नामराशेः प्रधानत्वं”  
  Location: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.150, printed p.79; https://archive.org/details/muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal; edition: archive.org scan "Muhurta Prakasha or Chaturthi Lal Prakash"; imprint/date U (not title-page collated); Prakarana 5, vv.144-152, pdf 92-93 (printed 78 inferred ; research file `griha_pravesh_old.md#griha_pravesh_old-012`

#### Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)

* **GRIHA_PRAVESH_OLD-057** — Filed as not a timing rule (re-check); factor `apavada`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:SCOPE_NOTE.  
  Text: Same v.2 for dvandva entry: no kalashuddhi requirement. Dvandva = entry arising from fire-fear etc. (v.3); linking it to the old-house profile is Interp.  
  Quote: “नवप्रवेशेऽप्यथ कालशुद्धिर्न द्वंद्वसौपूर्वकयोः कदाचित्”  
  Location: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.2; https://archive.org/details/zvcn-vasishtha-samhita-vasishtha; edition: Gangavishnu Shrikrishnadas, Lakshmi Venkateshwar Steam Press, Kalyan-Bombay (year not read); IA scan; printed pp.36, 154-155; research file `griha_pravesh_old.md#griha_pravesh_old-057`

#### Vishvakarma Prakasha (ch.10 Grihapravesha)

* **GRIHA_PRAVESH_OLD-014** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Same clause read as a source-local exception: month restrictions of vv.9-10 do not apply to dvandva/sapurvika entry.  
  Quote: “द्वन्द्वसौपूर्विकगृहे मासदोषो न विद्यते”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.10; https://www.transliteral.org/pages/z100409052847/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 1-20); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_old.md#griha_pravesh_old-014`
* **GRIHA_PRAVESH_OLD-016** — Not formalized / not computable yet; factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: exemption note (asta not computed).  
  Text: Jupiter/Venus combustion (maudhya) is not considered for an old house (also daily travel, first feeding, new clothes, bride entry, mangala).  
  Quote: “नित्ययाने गृहे जीर्णे प्राशने परिधानके”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.28; https://www.transliteral.org/pages/z100409053001/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 21-40); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_old.md#griha_pravesh_old-016`
* **GRIHA_PRAVESH_OLD-017** — Not formalized / not computable yet; factor `nakshatra`; witness typed witness.  
  Why: not computable: malefic-joined star not formalized.  
  Text: In all three kinds of entry avoid a star joined with, pierced by or just left by a malefic, or spoiled by the three portents.  
  Quote: “क्रूरयुक्तं क्रूरविद्धं मुक्तं क्रूरग्रहेण च”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.31–32; https://www.transliteral.org/pages/z100409053001/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 21-40); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_old.md#griha_pravesh_old-017`
* **GRIHA_PRAVESH_OLD-018** — Not formalized / not computable yet; factor `eclipses`; witness typed witness.  
  Why: not computable: eclipse star history not modelled.  
  Text: In the three kinds of entry avoid a star spoiled by an eclipse (also latta and kranti-samya).  
  Quote: “प्रवेशे त्रिविधे त्याज्यं ग्रहणेनाभिदूषितम”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.32; https://www.transliteral.org/pages/z100409053001/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 21-40); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_old.md#griha_pravesh_old-018`
* **GRIHA_PRAVESH_OLD-019** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Three kinds of entry: avoid stars hit by latta and spoiled by kranti-samya (mahapata).  
  Quote: “लत्तया निहतं यच्च क्रान्तिसाम्येन दूषितम”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.32; https://www.transliteral.org/pages/z100409053001/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 21-40); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_old.md#griha_pravesh_old-019`
* **GRIHA_PRAVESH_OLD-023** — Filed as not a timing rule (re-check); factor `yoga`; witness typed witness.  
  Why: not a gating rule: kuyoga list not given.  
  Text: Entry: avoid a bad yoga (kuyoga); which yogas is not listed (cross-reference to general auspicious-act rules).  
  Quote: “शुभकर्मणि ये वर्ज्यास्ते वर्ज्यास्मिन प्रवेशने”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.20; https://www.transliteral.org/pages/z100409052847/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 1-20); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_old.md#griha_pravesh_old-023`
* **GRIHA_PRAVESH_OLD-024** — Filed as not a timing rule (re-check); factor `lagna_shuddhi`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Enter with benefics in trikona/kendra, fixed or dual lagna, malefics excluded from 2nd, trikona, kendra and 8th.  
  Quote: “त्रिकोणकेन्द्रगैः सौम्यैः स्थिरे व्द्यंगे खलग्रहैः”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.29; https://www.transliteral.org/pages/z100409053001/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 21-40); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_old.md#griha_pravesh_old-024`
* **GRIHA_PRAVESH_OLD-025** — Filed as not a timing rule (re-check); factor `tara_bala`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Avoid the star counted 10th (karma), 16th (sanghata), 18th (samudaya), 23rd (vainashika) and 25th (manasa) from the birth star for auspicious acts.  
  Quote: “जन्मभादृशमं कर्मसांघातर्क्ष तु षोडशम”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.33–34; https://www.transliteral.org/pages/z100409053001/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 21-40); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_old.md#griha_pravesh_old-025`
* **GRIHA_PRAVESH_OLD-026** — Filed as not a timing rule (re-check); factor `chandra_bala`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Moon in the 8th nullifies all good yogas; waning Moon in 12/6/8 or lagna harms the wife.  
  Quote: “अष्टमस्थे निशानाथे यदि योगशतैरपि”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.39–40; https://www.transliteral.org/pages/z100409053001/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 21-40); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_old.md#griha_pravesh_old-026`
* **GRIHA_PRAVESH_OLD-027** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Entry direction by the Sun's position (Sun to be on the left), per house-facing; computation of the five-house groups is Interp.  
  Quote: “पूर्वादिशादि मुखं गेहाद्विशेद्वामो भवेद्यत”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.43; https://www.transliteral.org/pages/z100409053111/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 41-60); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_old.md#griha_pravesh_old-027`
* **GRIHA_PRAVESH_OLD-029** — Filed as not a timing rule (re-check); factor `other_doshas`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Do not enter a house, village or town while the Sun is in Cancer, Virgo or Aquarius.  
  Quote: “कुलीरकन्यकाकुंभे दिनेशे न विशेद्गृहम”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.15; https://www.transliteral.org/pages/z100409052847/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 1-20); print edition/imprint U; verse numbers as in e-text; research file `griha_pravesh_old.md#griha_pravesh_old-029`

### harvest

#### Muhurta Chintamani

* **HARVEST-001-P3C01** — Not formalized / not computable yet; factor `nakshatra`; witness typed witness.  
  Why: not computable: compact list subject to commentary collation.  
  Text: MC 2.31 compact list as retained in parent; expansion remains subject to commentary collation.  
  Quote: “तीक्ष्णाजपादकरवह्निवसुश्रुतीन्दु स्वातीमघोत्तरजलान्तकतक्षपुष्ये मन्दाररिक्तरहिते दिवसेऽतिशस्ता धान्यच्छिदा निगदिता स्थिरभे विलग्ने ३१”  
  Location: MC 2.31; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `harvest.md#harvest-001-p3c01`

#### Nirnayasindhu

* **HARVEST-003-P3C03** — Filed as not a timing rule (re-check); factor `lagna`; witness typed witness.  
  Why: not a gating rule: good lagna class not stated.  
  Text: Good lagna for harvesting in the shared sowing/planting/harvesting prescription.  
  Quote: “जीवार्केंदुसितेंदुनंदनदिनेलग्नेचसौम्योदयेसस्यानांवपनेतथैवलवनेशस्तास्तथारोपणे”  
  Location: Nirnayasindhu III purvardha, Krshi, Rajamartanda (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130730234637/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `harvest.md#harvest-003-p3c03`

### idol_pratishtha

#### Agni Purana

* **IDOL_PRATISHTHA-021** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Linga installation for liberation can be at all times; bhoga branch uses devadina, whose precise calendar meaning is not decoded here.  
  Quote: “ताञ्चरेत् सर्वदा मुक्तौ”  
  Location: Agni Purana 95.1; https://sa.wikisource.org/wiki/अग्निपुराणम्/अध्यायः_९५; edition: Sanskrit Wikisource typed witness; underlying printed edition U; research file `idol_pratishtha.md#idol_pratishtha-021`
* **IDOL_PRATISHTHA-023** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: Jupiter/Venus rising: orb not stated in corpus.  
  Text: Jupiter and Venus risen.  
  Quote: “गुरुशुक्रोदये”  
  Location: Agni Purana 95.2; https://sa.wikisource.org/wiki/अग्निपुराणम्/अध्यायः_९५; edition: Sanskrit Wikisource typed witness; underlying printed edition U; research file `idol_pratishtha.md#idol_pratishtha-023`
* **IDOL_PRATISHTHA-027** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Benefics in kendras.  
  Quote: “गुरुशुक्रबुधास्तत्र”  
  Location: Agni Purana 95.15; https://sa.wikisource.org/wiki/अग्निपुराणम्/अध्यायः_९५; edition: Sanskrit Wikisource typed witness; underlying printed edition U; research file `idol_pratishtha.md#idol_pratishtha-027`
* **IDOL_PRATISHTHA-028** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Malefics in3/11/4 as printed; do not repair fourth to sixth.  
  Quote: “त्रयेकादशचतुर्थस्था”  
  Location: Agni Purana 95.15; https://sa.wikisource.org/wiki/अग्निपुराणम्/अध्यायः_९५; edition: Sanskrit Wikisource typed witness; underlying printed edition U; research file `idol_pratishtha.md#idol_pratishtha-028`
* **IDOL_PRATISHTHA-029** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Lakshmi installation uses eight kalashas on bhadrapitha.  
  Quote: “स्थापयेदष्ट वै घटा”  
  Location: Agni Purana 62.2; https://sa.wikisource.org/wiki/अग्निपुराणम्/अध्यायः_६२; edition: Sanskrit Wikisource typed witness; underlying printed edition U; research file `idol_pratishtha.md#idol_pratishtha-029`
* **IDOL_PRATISHTHA-030** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Lakshmi eye-opening uses Hiranyavarnam harinim mantra.  
  Quote: “नेत्रे चोन्मीलयेच्छ्रियाः”  
  Location: Agni Purana 62.3; https://sa.wikisource.org/wiki/अग्निपुराणम्/अध्यायः_६२; edition: Sanskrit Wikisource typed witness; underlying printed edition U; research file `idol_pratishtha.md#idol_pratishtha-030`

#### Kamika Agama, Purva

* **IDOL_PRATISHTHA-031** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: The icon-consecration sequence starts with material collection, then icon making; one precedence relation.  
  Quote: “द्रव्यसङ्ग्रहणं पूर्वं”  
  Location: Kamika Agama, Purva 68/70.1; https://vishvasa.github.io/AgamaH_shaivaH/sampradAyaH/28-Agama-sampradAyaH/AgamaH/28/kAmikAgamaH/1/68_pratimApratiShThAvidhiH/; edition: Vishvasa typed witness, printed pages 190–193 markers; imprint U. Header/colophon calls patala68; internal verses numbered70.x; BOTH retained; research file `idol_pratishtha.md#idol_pratishtha-031`
* **IDOL_PRATISHTHA-032** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Mandapa construction follows icon making in the enumerated sequence.  
  Quote: “पश्चान्मण्डपनिर्माणं”  
  Location: Kamika Agama, Purva 68/70.1–2; https://vishvasa.github.io/AgamaH_shaivaH/sampradAyaH/28-Agama-sampradAyaH/AgamaH/28/kAmikAgamaH/1/68_pratimApratiShThAvidhiH/; edition: Vishvasa typed witness, printed pages 190–193 markers; imprint U. Header/colophon calls patala68; internal verses numbered70.x; BOTH retained; research file `idol_pratishtha.md#idol_pratishtha-032`
* **IDOL_PRATISHTHA-033** — Not formalized / not computable yet; factor `lagna`; witness typed witness.  
  Why: not computable: sub-rite (material acquisition).  
  Text: Material acquisition for icon: good lagna; no numeric sign whitelist supplied here.  
  Quote: “सुमुहूर्ते सुलग्ने”  
  Location: Kamika Agama, Purva 68/70.8; https://vishvasa.github.io/AgamaH_shaivaH/sampradAyaH/28-Agama-sampradAyaH/AgamaH/28/kAmikAgamaH/1/68_pratimApratiShThAvidhiH/; edition: Vishvasa typed witness, printed pages 190–193 markers; imprint U. Header/colophon calls patala68; internal verses numbered70.x; BOTH retained; research file `idol_pratishtha.md#idol_pratishtha-033`
* **IDOL_PRATISHTHA-034** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: During making, guru faces north.  
  Quote: “उत्तराभिमुखो गुरुः”  
  Location: Kamika Agama, Purva 68/70.14; https://vishvasa.github.io/AgamaH_shaivaH/sampradAyaH/28-Agama-sampradAyaH/AgamaH/28/kAmikAgamaH/1/68_pratimApratiShThAvidhiH/; edition: Vishvasa typed witness, printed pages 190–193 markers; imprint U. Header/colophon calls patala68; internal verses numbered70.x; BOTH retained; research file `idol_pratishtha.md#idol_pratishtha-034`
* **IDOL_PRATISHTHA-035** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Image mula-mantra japa108 at making stage.  
  Quote: “अष्टोत्तरं शतम्”  
  Location: Kamika Agama, Purva 68/70.15; https://vishvasa.github.io/AgamaH_shaivaH/sampradAyaH/28-Agama-sampradAyaH/AgamaH/28/kAmikAgamaH/1/68_pratimApratiShThAvidhiH/; edition: Vishvasa typed witness, printed pages 190–193 markers; imprint U. Header/colophon calls patala68; internal verses numbered70.x; BOTH retained; research file `idol_pratishtha.md#idol_pratishtha-035`
* **IDOL_PRATISHTHA-036** — Partial (a list, span, class or table is missing); factor `nakshatra`; witness typed witness.  
  Why: not computable: two-eyed star class not enumerated.  
  Text: Eye-opening in a two-eyed nakshatra; exact enumeration requires another source, not guessed.  
  Quote: “नेत्रद्वययुतर्क्षे”  
  Location: Kamika Agama, Purva 68/70.32; https://vishvasa.github.io/AgamaH_shaivaH/sampradAyaH/28-Agama-sampradAyaH/AgamaH/28/kAmikAgamaH/1/68_pratimApratiShThAvidhiH/; edition: Vishvasa typed witness, printed pages 190–193 markers; imprint U. Header/colophon calls patala68; internal verses numbered70.x; BOTH retained; research file `idol_pratishtha.md#idol_pratishtha-036`
* **IDOL_PRATISHTHA-037** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Image faces east on the prepared sthandila.  
  Quote: “बिम्बं प्राङ्मुखं”  
  Location: Kamika Agama, Purva 68/70.34; https://vishvasa.github.io/AgamaH_shaivaH/sampradAyaH/28-Agama-sampradAyaH/AgamaH/28/kAmikAgamaH/1/68_pratimApratiShThAvidhiH/; edition: Vishvasa typed witness, printed pages 190–193 markers; imprint U. Header/colophon calls patala68; internal verses numbered70.x; BOTH retained; research file `idol_pratishtha.md#idol_pratishtha-037`
* **IDOL_PRATISHTHA-038** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Eye opening: right eye first, left second.  
  Quote: “प्रथमं दक्षिणं नेत्रं”  
  Location: Kamika Agama, Purva 68/70.35; https://vishvasa.github.io/AgamaH_shaivaH/sampradAyaH/28-Agama-sampradAyaH/AgamaH/28/kAmikAgamaH/1/68_pratimApratiShThAvidhiH/; edition: Vishvasa typed witness, printed pages 190–193 markers; imprint U. Header/colophon calls patala68; internal verses numbered70.x; BOTH retained; research file `idol_pratishtha.md#idol_pratishtha-038`
* **IDOL_PRATISHTHA-039** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: For exterior accessory images, water-immersion/gem-deposit/circumambulation/bed-preparation may be omitted as specified; do not cancel main-icon prerequisites.  
  Quote: “जलाधिवासनं रत्नन्यासं”  
  Location: Kamika Agama, Purva 68/70.102–103; https://vishvasa.github.io/AgamaH_shaivaH/sampradAyaH/28-Agama-sampradAyaH/AgamaH/28/kAmikAgamaH/1/68_pratimApratiShThAvidhiH/; edition: Vishvasa typed witness, printed pages 190–193 markers; imprint U. Header/colophon calls patala68; internal verses numbered70.x; BOTH retained; research file `idol_pratishtha.md#idol_pratishtha-039`

#### Matsya Purana

* **IDOL_PRATISHTHA-018** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Lagna and star aspected by Mercury/Jupiter/Venus praised.  
  Quote: “एभिर्निरीक्षितं लग्नं”  
  Location: Matsya Purana 264.8; https://sa.wikisource.org/wiki/मत्स्यपुराणम्/अध्यायः_२६४; edition: Sanskrit Wikisource typed witness; underlying printed edition U; research file `idol_pratishtha.md#idol_pratishtha-018`
* **IDOL_PRATISHTHA-019** — Filed as not a timing rule (re-check); factor `ritual_location`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Mandapa north or east of prasada.  
  Quote: “उत्तरेवापि पूर्वे वा”  
  Location: Matsya Purana 264.13; https://sa.wikisource.org/wiki/मत्स्यपुराणम्/अध्यायः_२६४; edition: Sanskrit Wikisource typed witness; underlying printed edition U; research file `idol_pratishtha.md#idol_pratishtha-019`
* **IDOL_PRATISHTHA-020** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Adhivasana alternatives one/three/five/seven nights.  
  Quote: “त्रिरात्रमेकरात्रं वा”  
  Location: Matsya Purana 264.24–25; https://sa.wikisource.org/wiki/मत्स्यपुराणम्/अध्यायः_२६४; edition: Sanskrit Wikisource typed witness; underlying printed edition U; research file `idol_pratishtha.md#idol_pratishtha-020`

#### Muhurta Chintamani

* **IDOL_PRATISHTHA-003** — Reading unresolved; factor `lagna`; witness typed witness.  
  Why: not computable: deity input not modelled.  
  Text: Sun idol Leo,Vishnu Aquarius/Virgo/Gemini,Shiva Gemini,Devi dual,minor deities movable,all fixed; planet-installation Pushya,other entities Revati,Jina Shravana. The text compact mapping needs commentary check for punctuation/scope.  
  Quote: “शिवो नृयुग्मे द्वितनौ च देव्यः क्षुद्राश्चरे सर्व इमे स्थिरर्क्षे पुष्ये ग्रहा विघ्नपयक्षसर्पभूतादयोऽन्त्ये श्रवणे जिनश्च ६३”  
  Location: MC 2.62–63; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `idol_pratishtha.md#idol_pratishtha-003`
* **IDOL_PRATISHTHA-001-P3C02** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: planet visibility: orb not stated in corpus.  
  Text: Jupiter/Moon/Venus visible in the source prescription; lunar visibility not reduced to Guru/Shukra combustion.  
  Quote: “जलाशयारामसुरप्रतिष्ठा सौम्यायने जीवशशाङ्कशुक्रे दृश्ये”  
  Location: MC 2.61; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `idol_pratishtha.md#idol_pratishtha-001-p3c02`
* **IDOL_PRATISHTHA-002-P3C03** — Filed as not a timing rule (re-check); factor `lagna_shuddhi`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Malefics/Moon in houses 3/11.  
  Quote: “रिक्तारवर्ज्ये दिवसेऽतिशस्ता शशाङ्कपापैस्त्रिभवाङ्गसंस्थैः व्यन्त्याष्टगैः सत्खचरैर्मृगेन्द्रे सूर्यो घटे को युवतौ च विष्णुः ६२”  
  Location: MC 2.62; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `idol_pratishtha.md#idol_pratishtha-002-p3c03`
* **IDOL_PRATISHTHA-002-P3C04** — Filed as not a timing rule (re-check); factor `lagna_shuddhi`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Benefics not in 2/12/8; preserve source reading, not normalized to a common alternative.  
  Quote: “रिक्तारवर्ज्ये दिवसेऽतिशस्ता शशाङ्कपापैस्त्रिभवाङ्गसंस्थैः व्यन्त्याष्टगैः सत्खचरैर्मृगेन्द्रे सूर्यो घटे को युवतौ च विष्णुः ६२”  
  Location: MC 2.62; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `idol_pratishtha.md#idol_pratishtha-002-p3c04`

#### Muhurta Ganapati

* **IDOL_PRATISHTHA-012** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Dakshinayana allowed for Varaha/Matrs/Bhairava/Vamana/Mahishasura-hantri/Narasimha; Vamana differs from the mediated Trivikrama name and is not silently equated.  
  Quote: “याम्यायनेपि”  
  Location: Muhurta Ganapati 23.12; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-23; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `idol_pratishtha.md#idol_pratishtha-012`

#### Narada Samhita (Jyotisha)

* **IDOL_PRATISHTHA-042** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness visually checked scan.  
  Why: not computable: Jupiter/Venus visibility: orb not stated in corpus.  
  Text: Jupiter and Venus visible.  
  Location: Narada Samhita (Jyotisha) 30.1; printed185/PDF195; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `idol_pratishtha.md#idol_pratishtha-042`
* **IDOL_PRATISHTHA-048** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Sun strong, as expressly qualified in the weekday/star passage.  
  Location: Narada Samhita (Jyotisha) 30.5; printed186/PDF196; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `idol_pratishtha.md#idol_pratishtha-048`
* **IDOL_PRATISHTHA-049** — Not formalized / not computable yet; factor `chandra_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Chandra strength required.  
  Location: Narada Samhita (Jyotisha) 30.6; printed186/PDF196; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `idol_pratishtha.md#idol_pratishtha-049`
* **IDOL_PRATISHTHA-050** — Not formalized / not computable yet; factor `tara_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Tara strength required.  
  Location: Narada Samhita (Jyotisha) 30.6; printed186/PDF196; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `idol_pratishtha.md#idol_pratishtha-050`
* **IDOL_PRATISHTHA-051** — Partial (a list, span, class or table is missing); factor `lagna`; witness visually checked scan.  
  Why: not computable: benefic aspect not defined in corpus.  
  Text: Favourable lagna/rashi with benefic aspect, rather than a supplied exhaustive sign list.  
  Location: Narada Samhita (Jyotisha) 30.7; printed186/PDF196; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `idol_pratishtha.md#idol_pratishtha-051`
* **IDOL_PRATISHTHA-052** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Eighth clear.  
  Location: Narada Samhita (Jyotisha) 30.9; printed187/PDF197; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `idol_pratishtha.md#idol_pratishtha-052`
* **IDOL_PRATISHTHA-053** — Reading unresolved; factor `apavada`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Verse30.8 discusses lunar strength despite a weak/adversely aspected sign. Exact cancellation domain and compound reading UNVERIFIED; no executable cancellation rule asserted.  
  Location: Narada Samhita (Jyotisha) 30.8–9; printed186/PDF196; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `idol_pratishtha.md#idol_pratishtha-053`
* **IDOL_PRATISHTHA-054** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Sun/Moon/Rahu/Saturn in lagna or kendras adverse; other planets praised there. One house-occupancy predicate with planet alternatives.  
  Location: Narada Samhita (Jyotisha) 30.10; printed187/PDF197; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `idol_pratishtha.md#idol_pratishtha-054`

#### Nirnayasindhu

* **IDOL_PRATISHTHA-005** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Vaikhanasa via Madhaviya permits also dakshinayana for Matrka,Bhairava,Varaha,Narasimha,Trivikrama,Mahishasuramardini. These are deity-scoped exceptions to generic uttarayana.  
  Quote: “मातृभैरववाराहनरसिंहत्रिविक्रमाः”  
  Location: Nirnayasindhu III purvardha, Vaikhanasa via Madhaviya (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130727004730/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `idol_pratishtha.md#idol_pratishtha-005`
* **IDOL_PRATISHTHA-004-P3C03** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Hemadri, citing Vishnudharma, restricts Magha approval to non-Vishnu installation.  
  Quote: “नारदस्तुचैत्रंनिषेधति”  
  Location: Nirnayasindhu III purvardha, Murtipratishtha, Matsya/Narada/Hemadri (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130727004730/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `idol_pratishtha.md#idol_pratishtha-004-p3c03`

### jatakarma

#### Asvalayana Grhyasutra

* **JATAKARMA-005** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: At birth, before handling by others; historical rite only, no neonatal feeding advice.  
  Quote: “kumāram.jātam.purā.anyair.ālambhāt”  
  Location: Asvalayana Grhyasutra1.15.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; research file `jatakarma.md#jatakarma-005`

#### BrhadaranyakaUpanisad

* **JATAKARMA-007** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Birth triggers lighting the fire and offering while holding the newborn; historical household rite, not neonatal clinical advice.  
  Quote: “jāte 'gnim”  
  Location: BrhadaranyakaUpanisad6.4.24; Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958 and TITUS; scan not collated here; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/4_upa/brup___u.htm; edition: Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958; research file `jatakarma.md#jatakarma-007`
* **JATAKARMA-008** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Speak vak three times close to right ear in birth-rite sequence; no planetary election supplied.  
  Quote: “dakṣiṇaṃ karṇam abhinidhāya vāg vāg iti triḥ”  
  Location: BrhadaranyakaUpanisad6.4.25; Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958 and TITUS; scan not collated here; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/4_upa/brup___u.htm; edition: Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958; research file `jatakarma.md#jatakarma-008`

#### Dharmasindhu

* **JATAKARMA-004-P3C01** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Father under Jyotishtoma initiation: defer until avabhrtha.  
  Quote: “ज्योतिष्टोम यज्ञाची जर दीक्षा घेतलेली असेल, तर ती घेणारानें स्वतः अथवा दुसर्‍याकडून जातकर्म करुं किंवा करवूं नये. यज्ञाच्या शेवटीं अवमृथस्नान होऊन दीक्षा संपल्यावर स्वतःच तें (जातकर्म) करावें.”  
  Location: Dharmasindhu, Jatakarma-samskara-vidhi (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80512021020/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `jatakarma.md#jatakarma-004-p3c01`
* **JATAKARMA-004-P3C02** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Some authorities defer under death impurity until it ends.  
  Quote: “मृताशौच (सुतक) असतांना जर जनन होईल, तर सुतक फिटल्यावर जातकर्म करावें असें कांहीं ग्रंथकार सांगतात.”  
  Location: Dharmasindhu, Jatakarma-samskara-vidhi (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80512021020/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `jatakarma.md#jatakarma-004-p3c02`
* **JATAKARMA-004-P3C03** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Birth impurity has an immediate-purification provision; distinguish from death impurity.  
  Quote: “सपिंडाचें सोयर असतांनाच जर जनन होईल, तर पित्याला-स्नान, दान व जातकर्म करण्यास तत्काळ शुद्धि आहे.”  
  Location: Dharmasindhu, Jatakarma-samskara-vidhi (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80512021020/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `jatakarma.md#jatakarma-004-p3c03`

#### Manusmrti

* **JATAKARMA-006** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Jatakarma before nabhivardhana (cord-cutting); historical ritual relation, not clinical management.  
  Quote: “prāṅ nābhivardhanāt”  
  Location: Manusmrti2.29; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992); https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_manusmRti.htm; edition: GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992); research file `jatakarma.md#jatakarma-006`

#### Narada Samhita (Jyotisha)

* **JATAKARMA-014** — Partial (a list, span, class or table is missing); factor `event_relative_day`; witness visually checked scan.  
  Why: not computable: alternative: birth time or end of sutaka (sutaka length not stated here).  
  Text: Birth-time OR end of sutaka are alternatives.  
  Location: Narada Samhita (Jyotisha) 19.1; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `jatakarma.md#jatakarma-014`
* **JATAKARMA-015** — Filed as not a timing rule (re-check); factor `sequence`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Pitri-pujana precedes birth rite in this verse.  
  Quote: “पितृपूजनपूर्वकम्”  
  Location: Narada Samhita (Jyotisha) 19.1; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `jatakarma.md#jatakarma-015`

#### Nirnayasindhu

* **JATAKARMA-003** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Birth-time rite and ritual-impurity handling must be separated from postponed rite. This section contains birth-triggered purification and delayed performance conditions; not a blanket auspicious-day scheduler.  
  Quote: “जन्मतोनंतरंकार्यंजातकर्मयथाविधि दैवादतीतकालंचेदतीतेसूतकेभवेत्”  
  Location: Nirnayasindhu III purvardha, Jatakarma (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130624051529/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `jatakarma.md#jatakarma-003`

#### Vishnu Purana

* **JATAKARMA-013** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Father performs birth rites and abhyudaya shraddha; ritual prerequisite, not lunar election filter.  
  Quote: “श्राद्धं चाभ्युदयात्मकम्”  
  Location: Vishnu Purana 3.10.4; https://sa.wikisource.org/wiki/विष्णुपुराणम्/तृतीयांशः/अध्यायः_१०; edition: Sanskrit Wikisource typed witness; underlying printed edition U; research file `jatakarma.md#jatakarma-013`

### jewellery_wearing

#### Muhurta Chintamani

* **JEWELLERY_WEARING-001** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: MC2.10 includes coral,teeth,conch,gold with clothes; wearing not purchase.  
  Quote: “पौष्णध्रुवाश्विकरपञ्चकवासवेज्या दित्ये प्रवालरदशङ्खसुवर्णवस्त्रम् धार्यं विरक्तशनिचन्द्रकुजेऽह्नि रक्तं भौमे ध्रुवादितियुगे सुभगा न दध्यात् १०”  
  Location: MC 2.10; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `jewellery_wearing.md#jewellery_wearing-001`

### karnavedha

#### Muhurta Chintamani

* **KARNAVEDHA-004-C01** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: MC karnavedha eighthclear.  
  Quote: “संशुद्धे मृतिभवने त्रिकोणकेन्द्रत्र्यायस्थैः शुभखचरैः कवीज्यलग्ने पापाख्यैररिसहजायगेहसंस्थैर्लग्नस्थे त्रिदशगुरौ शुभावहः स्यात् २५”  
  Location: MC 5.25; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `karnavedha.md#karnavedha-004-c01`
* **KARNAVEDHA-004-C02** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: MC karnavedha beneficskendra/trikona/3/11.  
  Quote: “संशुद्धे मृतिभवने त्रिकोणकेन्द्रत्र्यायस्थैः शुभखचरैः कवीज्यलग्ने पापाख्यैररिसहजायगेहसंस्थैर्लग्नस्थे त्रिदशगुरौ शुभावहः स्यात् २५”  
  Location: MC 5.25; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `karnavedha.md#karnavedha-004-c02`
* **KARNAVEDHA-004-C03** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: MC karnavedha malefics3/6/11.  
  Quote: “संशुद्धे मृतिभवने त्रिकोणकेन्द्रत्र्यायस्थैः शुभखचरैः कवीज्यलग्ने पापाख्यैररिसहजायगेहसंस्थैर्लग्नस्थे त्रिदशगुरौ शुभावहः स्यात् २५”  
  Location: MC 5.25; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `karnavedha.md#karnavedha-004-c03`
* **KARNAVEDHA-004-C04** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: MC karnavedha Jupiterlagnaespeciallygood.  
  Quote: “संशुद्धे मृतिभवने त्रिकोणकेन्द्रत्र्यायस्थैः शुभखचरैः कवीज्यलग्ने पापाख्यैररिसहजायगेहसंस्थैर्लग्नस्थे त्रिदशगुरौ शुभावहः स्यात् २५”  
  Location: MC 5.25; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `karnavedha.md#karnavedha-004-c04`
* **KARNAVEDHA-001-P3C03** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Avoid avama.  
  Quote: “हित्वैतांश्चैत्रपौषावमहरिशयनं जन्ममासं च रिक्तां युग्माब्दं जन्मतारामृतुमुनिवसुभिः सम्मिते मास्यथो वा जन्माहात्सूर्यभूपैः परिमितदिवसे ज्ञेज्यशुक्रेन्दुवारेऽ थौजाब्दे विष्णुयुग्मादितिमृदुलघुभैः कर्णवेधः प्रशस्तः २४”  
  Location: MC 5.24; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `karnavedha.md#karnavedha-001-p3c03`
* **KARNAVEDHA-003-P3C02** — Not formalized / not computable yet; factor `tara_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Exclude birth star.  
  Quote: “हित्वैतांश्चैत्रपौषावमहरिशयनं जन्ममासं च रिक्तां युग्माब्दं जन्मतारामृतुमुनिवसुभिः सम्मिते मास्यथो वा जन्माहात्सूर्यभूपैः परिमितदिवसे ज्ञेज्यशुक्रेन्दुवारेऽ थौजाब्दे विष्णुयुग्मादितिमृदुलघुभैः कर्णवेधः प्रशस्तः २४”  
  Location: MC 5.24; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `karnavedha.md#karnavedha-003-p3c02`

#### Muhurta Ganapati

* **KARNAVEDHA-012** — Not formalized / not computable yet; factor `tara_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Exclude birth star.  
  Quote: “जन्मतारां विहाय”  
  Location: Muhurta Ganapati 14.68; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14?page=2; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `karnavedha.md#karnavedha-012`

### keshanta

#### Apastamba Grhyasutra

* **KESHANTA-007** — Not formalized / not computable yet; factor `age`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (age).  
  Text: Godana in sixteenth year.  
  Quote: “ṣoḍaśe varṣe”  
  Location: Apastamba Grhyasutra16.12; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm; edition: GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; research file `keshanta.md#keshanta-007`
* **KESHANTA-008** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Godana may be in another star, unlike caula Punarvasu prescription.  
  Quote: “anyasminnapi nakṣatre”  
  Location: Apastamba Grhyasutra16.12; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm; edition: GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; research file `keshanta.md#keshanta-008`

#### Asvalayana Grhyasutra

* **KESHANTA-005** — Filed as not a timing rule (re-check); factor `nakshatra`; witness typed witness.  
  Why: not a gating rule: no star list.  
  Text: An auspicious star required, but this sutra gives no exhaustive named-star list.  
  Quote: “kalyāṇe.nakṣatre”  
  Location: Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; research file `keshanta.md#keshanta-005`
* **KESHANTA-006** — Not formalized / not computable yet; factor `age`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (age).  
  Text: Godana/first beard-shaving in sixteenth year; not a generic cattle-gift election.  
  Quote: “ṣoḍaśe.varṣe.”  
  Location: Asvalayana Grhyasutra1.18.1–3; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; research file `keshanta.md#keshanta-006`

#### Muhurta Chintamani

* **KESHANTA-002** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Cross-reference mundan_chudakarana only for choulokta-divasa, not all age/child-specific conditions.  
  Quote: “केशान्तं षोडशे वर्षे चौलोक्तदिवसे शुभम् व्रतोक्तदिवसादौ हि समावर्तनमिष्यते ६०”  
  Location: MC 5.60; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `keshanta.md#keshanta-002`
* **KESHANTA-001-P3C01** — Not formalized / not computable yet; factor `age`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (age).  
  Text: Sixteenth year.  
  Quote: “केशान्तं षोडशे वर्षे चौलोक्तदिवसे शुभम्”  
  Location: MC 5.60; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `keshanta.md#keshanta-001-p3c01`
* **KESHANTA-001-P3C02** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Use chaula-prescribed days by explicit cross-reference; not childhood age.  
  Quote: “केशान्तं षोडशे वर्षे चौलोक्तदिवसे शुभम्”  
  Location: MC 5.60; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `keshanta.md#keshanta-001-p3c02`

#### Muhurta Ganapati

* **KESHANTA-010** — Not formalized / not computable yet; factor `age`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (age).  
  Text: Sixteenth year.  
  Quote: “षोडशेऽब्दके”  
  Location: Muhurta Ganapati 14.116; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14?page=2; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `keshanta.md#keshanta-010`
* **KESHANTA-011** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Use chaula-prescribed times; do not import childhood age as well.  
  Quote: “चौलोक्तसमये”  
  Location: Muhurta Ganapati 14.116; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14?page=2; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `keshanta.md#keshanta-011`

#### Sankhayana Grhyasutra

* **KESHANTA-009** — Filed as not a timing rule (re-check); factor `ritual_location`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: These five rites performed outside the hall/house (bahih-salayam); no automatic application to unnamed rites.  
  Quote: “pañcasu.bahiḥ.śālāyām.”  
  Location: Sankhayana Grhyasutra1.5.2; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9); https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm; edition: H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9); research file `keshanta.md#keshanta-009`

### loans

#### Muhurta Chintamani

* **LOANS-001-P3C01** — Not formalized / not computable yet; factor `nakshatra`; witness typed witness.  
  Why: not computable: star list provisional (karna-traya expansion).  
  Text: Lending/investing star list in parent; karna-traya expansion remains provisional, not silently finalized.  
  Quote: “स्वात्यादित्यमृदुद्विदैवगुरुभे कर्णत्रयाश्वे चरे लग्ने धर्मसुताष्टशुद्धिसहिते द्रव्यप्रयोगः शुभः नारे ग्राह्यमृणं तु संक्रमदिने वृद्धौ करेऽर्केऽह्नि यत् तद्वंशेषु भवेदृणं न च बुधे देयं कदाचिद्धनम् २७”  
  Location: MC 2.27; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `loans.md#loans-001-p3c01`
* **LOANS-001-P3C03** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Houses 5/8/9 clear for lending/investing.  
  Quote: “स्वात्यादित्यमृदुद्विदैवगुरुभे कर्णत्रयाश्वे चरे लग्ने धर्मसुताष्टशुद्धिसहिते द्रव्यप्रयोगः शुभः नारे ग्राह्यमृणं तु संक्रमदिने वृद्धौ करेऽर्केऽह्नि यत् तद्वंशेषु भवेदृणं न च बुधे देयं कदाचिद्धनम् २७”  
  Location: MC 2.27; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `loans.md#loans-001-p3c03`
* **LOANS-002-P3C02** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Do not borrow on sankranti.  
  Quote: “न च बुधे देयं कदाचिद्धनम्”  
  Location: MC 2.27; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `loans.md#loans-002-p3c02`

#### Muhurta Ganapati

* **LOANS-008** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Do not borrow on sankranti.  
  Quote: “संक्रांतौ”  
  Location: Muhurta Ganapati 11.126; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-11?page=3; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `loans.md#loans-008`

### medicine_preparation

#### Kalaprakasika

* **MEDICINE_PREPARATION-001-P3C05** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Houses 6/7/8 empty.  
  Quote: “The 6th, 7th, and 8th houses, from the rising sign, should be vacant”  
  Location: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163 (U or unnumbered section — retain literal citation); https://archive.org/details/Kalaprakashika; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `medicine_preparation.md#medicine_preparation-001-p3c05`
* **MEDICINE_PREPARATION-001-P3C07** — Not formalized / not computable yet; factor `yoga`; witness visually checked scan.  
  Why: not computable: nitya yoga class undefined.  
  Text: Nitya yogas good in this source.  
  Quote: “All Sthira Karanas and Nithya-Yogas are good.”  
  Location: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163 (U or unnumbered section — retain literal citation); https://archive.org/details/Kalaprakashika; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `medicine_preparation.md#medicine_preparation-001-p3c07`

#### Muhurta Ganapati

* **MEDICINE_PREPARATION-006** — Not formalized / not computable yet; factor `tara_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Same explicit medicine-making/taking heading: exclude birth star.  
  Quote: “विजन्मभे”  
  Location: Muhurta Ganapati 11.159; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-11?page=3; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `medicine_preparation.md#medicine_preparation-006`

### mundan_chudakarana

#### Apastamba Grhyasutra

* **MUNDAN_CHUDAKARANA-015** — Not formalized / not computable yet; factor `age`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (age).  
  Text: Third year counted from birth.  
  Quote: “janmano 'dhi tṛtīye varṣe”  
  Location: Apastamba Grhyasutra16.3; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm; edition: GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; research file `mundan_chudakarana.md#mundan_chudakarana-015`
* **MUNDAN_CHUDAKARANA-017** — Not formalized / not computable yet; factor `regional`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: Hair arrangement according to family practice, root following Rshi-pattern clause.  
  Quote: “kuladharmaḥ syāt”  
  Location: Apastamba Grhyasutra16.6–7; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm; edition: GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; research file `mundan_chudakarana.md#mundan_chudakarana-017`

#### Asvalayana Grhyasutra

* **MUNDAN_CHUDAKARANA-012** — Filed as not a timing rule (re-check); factor `nakshatra`; witness typed witness.  
  Why: not a gating rule: no star list.  
  Text: An auspicious star required, but this sutra gives no exhaustive named-star list.  
  Quote: “kalyāṇe.nakṣatre”  
  Location: Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; research file `mundan_chudakarana.md#mundan_chudakarana-012`
* **MUNDAN_CHUDAKARANA-013** — Not formalized / not computable yet; factor `age`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (age).  
  Text: Third year OR according to family custom.  
  Quote: “tṛjīye.varṣe.caulam.yathā.kula.dharmam.vā.”  
  Location: Asvalayana Grhyasutra1.17.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; research file `mundan_chudakarana.md#mundan_chudakarana-013`
* **MUNDAN_CHUDAKARANA-014** — Not formalized / not computable yet; factor `regional`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: Arrange hair according to family custom.  
  Quote: “yathā.kula.dharmam.keśa.veśān.kārayet.”  
  Location: Asvalayana Grhyasutra1.17.18; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; research file `mundan_chudakarana.md#mundan_chudakarana-014`

#### Dharmasindhu

* **MUNDAN_CHUDAKARANA-007-P3C05** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: For eldest child avoid Jyeshtha month.  
  Quote: “जन्ममासेऽधिमासेनज्येष्ठेज्येष्ठस्यनोभवेत्”  
  Location: Dharmasindhu, Atha chaulam (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80513225817/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `mundan_chudakarana.md#mundan_chudakarana-007-p3c05`

#### Garuda Purana

* **MUNDAN_CHUDAKARANA-028** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Chaula according to family tradition.  
  Quote: “चूडां कुर्य्याद्यथाकुलम्”  
  Location: Garuda Purana 93.12; https://sa.wikisource.org/wiki/गरुडपुराणम्/आचारकाण्डः/अध्यायः_९३; edition: Sanskrit Wikisource Acara-kanda typed witness; underlying printed edition U; research file `mundan_chudakarana.md#mundan_chudakarana-028`

#### Manusmrti

* **MUNDAN_CHUDAKARANA-019** — Not formalized / not computable yet; factor `age`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (age).  
  Text: First OR third year for the named dvijati population; the verse cites sruti but remains direct Smriti evidence here.  
  Quote: “prathame 'bde tṛtīye vā”  
  Location: Manusmrti2.35; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992); https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_manusmRti.htm; edition: GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992); research file `mundan_chudakarana.md#mundan_chudakarana-019`

#### Muhurta Chintamani

* **MUNDAN_CHUDAKARANA-002-P3C02** — Not formalized / not computable yet; factor `lagna`; witness typed witness.  
  Why: not computable: natal lagna matching is personal.  
  Text: Favourable matching lagna and amsha.  
  Quote: “चूडा वर्षात्तृतीयात्प्रभवति विषमेऽष्टार्करिक्ताद्यषष्ठी पर्वोनाहे विचैत्रोदगयनसमये ज्ञेन्दुशुक्रेज्यकानाम् वारे लग्नांशयोश्चास्वभनिधनतनौ नैधने शुद्धियुक्ते शाक्रोपेतैर्विमैत्रैर्मृदुचरलघुभैरायषट्त्रिस्थपापैः २९”  
  Location: MC 5.29; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `mundan_chudakarana.md#mundan_chudakarana-002-p3c02`
* **MUNDAN_CHUDAKARANA-004-P3C02** — Not formalized / not computable yet; factor `tara_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Do not use birth star in this witness.  
  Quote: “चूडा वर्षात्तृतीयात्प्रभवति विषमेऽष्टार्करिक्ताद्यषष्ठी पर्वोनाहे विचैत्रोदगयनसमये ज्ञेन्दुशुक्रेज्यकानाम् वारे लग्नांशयोश्चास्वभनिधनतनौ नैधने शुद्धियुक्ते शाक्रोपेतैर्विमैत्रैर्मृदुचरलघुभैरायषट्त्रिस्थपापैः २९”  
  Location: MC 5.29; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `mundan_chudakarana.md#mundan_chudakarana-004-p3c02`
* **MUNDAN_CHUDAKARANA-005-P3C01** — Not formalized / not computable yet; factor `lagna`; witness typed witness.  
  Why: not computable: natal lagna is personal.  
  Text: Avoid natal-lagna eighth.  
  Quote: “चूडा वर्षात्तृतीयात्प्रभवति विषमेऽष्टार्करिक्ताद्यषष्ठी पर्वोनाहे विचैत्रोदगयनसमये ज्ञेन्दुशुक्रेज्यकानाम् वारे लग्नांशयोश्चास्वभनिधनतनौ नैधने शुद्धियुक्ते शाक्रोपेतैर्विमैत्रैर्मृदुचरलघुभैरायषट्त्रिस्थपापैः २९ क्षीणचन्द्रकुजसौरिभास्करैर्मृत्युशस्त्रमृतिपङ्गुताज्वराः स्युः क्रमेण बुधजीवभार्गवैः केन्द्रगैश्च शुभमिष्टतारया ३०”  
  Location: MC 5.29–30; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `mundan_chudakarana.md#mundan_chudakarana-005-p3c01`
* **MUNDAN_CHUDAKARANA-005-P3C02** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Eighth house empty.  
  Quote: “चूडा वर्षात्तृतीयात्प्रभवति विषमेऽष्टार्करिक्ताद्यषष्ठी पर्वोनाहे विचैत्रोदगयनसमये ज्ञेन्दुशुक्रेज्यकानाम् वारे लग्नांशयोश्चास्वभनिधनतनौ नैधने शुद्धियुक्ते शाक्रोपेतैर्विमैत्रैर्मृदुचरलघुभैरायषट्त्रिस्थपापैः २९ क्षीणचन्द्रकुजसौरिभास्करैर्मृत्युशस्त्रमृतिपङ्गुताज्वराः स्युः क्रमेण बुधजीवभार्गवैः केन्द्रगैश्च शुभमिष्टतारया ३०”  
  Location: MC 5.29–30; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `mundan_chudakarana.md#mundan_chudakarana-005-p3c02`
* **MUNDAN_CHUDAKARANA-005-P3C03** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Malefics 3/6/11.  
  Quote: “चूडा वर्षात्तृतीयात्प्रभवति विषमेऽष्टार्करिक्ताद्यषष्ठी पर्वोनाहे विचैत्रोदगयनसमये ज्ञेन्दुशुक्रेज्यकानाम् वारे लग्नांशयोश्चास्वभनिधनतनौ नैधने शुद्धियुक्ते शाक्रोपेतैर्विमैत्रैर्मृदुचरलघुभैरायषट्त्रिस्थपापैः २९ क्षीणचन्द्रकुजसौरिभास्करैर्मृत्युशस्त्रमृतिपङ्गुताज्वराः स्युः क्रमेण बुधजीवभार्गवैः केन्द्रगैश्च शुभमिष्टतारया ३०”  
  Location: MC 5.29–30; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `mundan_chudakarana.md#mundan_chudakarana-005-p3c03`
* **MUNDAN_CHUDAKARANA-006-P3C01** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Mother pregnant beyond fifth month prohibits haircut for young child.  
  Quote: “पञ्चमासाधिके मातुर्गर्भे चौलं शिशोर्न सत् षञ्चवर्षाधिकस्येष्टं गर्भिण्यामपि मातरि ३१”  
  Location: MC 5.31–33; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `mundan_chudakarana.md#mundan_chudakarana-006-p3c01`
* **MUNDAN_CHUDAKARANA-006-P3C02** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Child older than fifth year exempted from the maternal-pregnancy prohibition.  
  Quote: “पञ्चमासाधिके मातुर्गर्भे चौलं शिशोर्न सत् षञ्चवर्षाधिकस्येष्टं गर्भिण्यामपि मातरि ३१”  
  Location: MC 5.31–33; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `mundan_chudakarana.md#mundan_chudakarana-006-p3c02`
* **MUNDAN_CHUDAKARANA-006-P3C03** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Menstruating/puerperal mother prohibition retained separately.  
  Quote: “ऋतुमत्याः सूतिकायाः सूनोश्चौलादि नाऽऽचरेत् ज्येष्ठापत्यस्य न ज्येष्ठे कैश्चिन्मार्गेऽपि नेष्यते ३३”  
  Location: MC 5.31–33; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `mundan_chudakarana.md#mundan_chudakarana-006-p3c03`
* **MUNDAN_CHUDAKARANA-006-P3C04** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Taradosha mitigation by Moon strength under MC 5.32; do not extend to every defect.  
  Quote: “तारादौष्ट्येऽब्जे त्रिकोणोच्चगे वा क्षौरं सत्स्यात्सौम्यमित्रस्ववर्गे सौम्ये भेऽब्जे शोभने दुष्टतारा शस्ता ज्ञेया क्षौरयात्रादिकृत्ये ३२”  
  Location: MC 5.31–33; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `mundan_chudakarana.md#mundan_chudakarana-006-p3c04`

#### Muhurta Ganapati

* **MUNDAN_CHUDAKARANA-026** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Mother beyond five months pregnant prohibits for young child; exception child over five years is a separate record.  
  Quote: “पंचमासाधिके”  
  Location: Muhurta Ganapati 14.85; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14?page=2; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `mundan_chudakarana.md#mundan_chudakarana-026`
* **MUNDAN_CHUDAKARANA-027** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Child older than five years exempted from maternal-pregnancy prohibition.  
  Quote: “पंचवर्षाधिकस्येष्टं”  
  Location: Muhurta Ganapati 14.85; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14?page=2; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `mundan_chudakarana.md#mundan_chudakarana-027`

#### Narada Samhita (Jyotisha)

* **MUNDAN_CHUDAKARANA-029** — Not formalized / not computable yet; factor `age`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (age).  
  Text: Third/fifth year OR family convention.  
  Location: Narada Samhita (Jyotisha) 22.1; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `mundan_chudakarana.md#mundan_chudakarana-029`
* **MUNDAN_CHUDAKARANA-031** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness visually checked scan.  
  Why: not computable: Jupiter/Venus setting: orb not stated in corpus.  
  Text: Jupiter/Venus not set.  
  Location: Narada Samhita (Jyotisha) 22.2; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `mundan_chudakarana.md#mundan_chudakarana-031`
* **MUNDAN_CHUDAKARANA-034** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Eighth clear.  
  Location: Narada Samhita (Jyotisha) 22.5; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `mundan_chudakarana.md#mundan_chudakarana-034`
* **MUNDAN_CHUDAKARANA-035** — Not formalized / not computable yet; factor `chandra_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Moon not6/8/12.  
  Location: Narada Samhita (Jyotisha) 22.5; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `mundan_chudakarana.md#mundan_chudakarana-035`
* **MUNDAN_CHUDAKARANA-036** — Not formalized / not computable yet; factor `tara_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Birth star explicitly favourable for chaula/pattabandha/annaprashana/upanayana; this record indexes only the named activity. Other rites adverse in same verse, not a universal janma-tara allowance.  
  Quote: “शुभदं जन्मनक्षत्र”  
  Location: Narada Samhita (Jyotisha) 22.4; printed126/PDF136; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `mundan_chudakarana.md#mundan_chudakarana-036`

#### Sankhayana Grhyasutra

* **MUNDAN_CHUDAKARANA-018** — Filed as not a timing rule (re-check); factor `ritual_location`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: These five rites performed outside the hall/house (bahih-salayam); no automatic application to unnamed rites.  
  Quote: “pañcasu.bahiḥ.śālāyām.”  
  Location: Sankhayana Grhyasutra1.5.2; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9); https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm; edition: H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9); research file `mundan_chudakarana.md#mundan_chudakarana-018`

#### Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)

* **MUNDAN_CHUDAKARANA-020** — Filed as not a timing rule (re-check); factor `tara_bala`; witness visually checked scan.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Birth star favourable in the four explicitly named rites (annabhukti/chaula/vratabandha/coronation).  
  Quote: “शुभं”  
  Location: VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42; https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina; edition: VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; research file `mundan_chudakarana.md#mundan_chudakarana-020`

### namkarana

#### Apastamba Grhyasutra

* **NAMKARANA-011** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Birth-star name is declared at birth.  
  Quote: “nakṣatranāma ca nirdiśati”  
  Location: Apastamba Grhyasutra15.2; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm; edition: GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; research file `namkarana.md#namkarana-011`
* **NAMKARANA-012** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Birth-star name is secret.  
  Quote: “tadrahasyaṃ bhavati”  
  Location: Apastamba Grhyasutra15.3; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm; edition: GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; research file `namkarana.md#namkarana-012`

#### Asvalayana Grhyasutra

* **NAMKARANA-009** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: A name is assigned in the birth-rite sequence; do not confuse this with a universally mandated public naming date.  
  Quote: “nāma.ca.asmai.dadyur”  
  Location: Asvalayana Grhyasutra1.15.4; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; research file `namkarana.md#namkarana-009`
* **NAMKARANA-010** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Male name may have two OR four syllables; alternatives not cumulative.  
  Quote: “catur.akṣaram.vā.”  
  Location: Asvalayana Grhyasutra1.15.4–5; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; research file `namkarana.md#namkarana-010`

#### BrhadaranyakaUpanisad

* **NAMKARANA-015** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Secret birth-rite name Veda; distinct from later public name and not a conflicting10/12-day public ceremony rule.  
  Quote: “tad asyaitad guhyam eva nāma bhavati”  
  Location: BrhadaranyakaUpanisad6.4.26; Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958 and TITUS; scan not collated here; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/4_upa/brup___u.htm; edition: Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958; research file `namkarana.md#namkarana-015`

#### Dharmasindhu

* **NAMKARANA-002-P3C01** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: At the main prescribed time, ordinary auspicious tithi/nakshatra/chandrabala need not be checked.  
  Quote: “मुख्य काळ जर टळेल, तर शुभनक्षत्रादिक अवश्य पाहावींत.”  
  Location: Dharmasindhu, Namakarana (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80517015359/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `namkarana.md#namkarana-002-p3c01`
* **NAMKARANA-002-P3C02** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: After the main prescribed time, ordinary auspicious-time checks apply.  
  Quote: “मुख्य काळ जर टळेल, तर शुभनक्षत्रादिक अवश्य पाहावींत.”  
  Location: Dharmasindhu, Namakarana (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80517015359/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `namkarana.md#namkarana-002-p3c02`
* **NAMKARANA-002-P3C04** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Even at the main time, sankranti remains prohibited.  
  Quote: “मुख्य काळ जर टळेल, तर शुभनक्षत्रादिक अवश्य पाहावींत.”  
  Location: Dharmasindhu, Namakarana (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80517015359/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `namkarana.md#namkarana-002-p3c04`
* **NAMKARANA-002-P3C05** — Not formalized / not computable yet; factor `eclipses`; witness typed witness.  
  Why: not computable: eclipse not modelled.  
  Text: Even at the main time, eclipse remains prohibited.  
  Quote: “मुख्य काळ जर टळेल, तर शुभनक्षत्रादिक अवश्य पाहावींत.”  
  Location: Dharmasindhu, Namakarana (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80517015359/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `namkarana.md#namkarana-002-p3c05`
* **NAMKARANA-002-P3C09** — Not formalized / not computable yet; factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: exemption note (asta not computed).  
  Text: Jupiter/Venus setting does not constitute a naming defect in this source.  
  Quote: “मुख्य काळ जर टळेल, तर शुभनक्षत्रादिक अवश्य पाहावींत.”  
  Location: Dharmasindhu, Namakarana (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80517015359/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `namkarana.md#namkarana-002-p3c09`

#### Narada Samhita (Jyotisha)

* **NAMKARANA-019** — Partial (a list, span, class or table is missing); factor `event_relative_day`; witness visually checked scan.  
  Why: not computable: sutaka length not stated here.  
  Text: Naming at end of sutaka, according to family convention; exact numbered day not supplied by root20.1.  
  Location: Narada Samhita (Jyotisha) 20.1; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `namkarana.md#namkarana-019`
* **NAMKARANA-020** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness visually checked scan.  
  Why: not computable: Jupiter/Venus setting: orb not stated in corpus.  
  Text: For delayed naming after country/time interruption: Jupiter and Venus not set. Scope is postponed performance.  
  Location: Narada Samhita (Jyotisha) 20.2; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `namkarana.md#namkarana-020`
* **NAMKARANA-023** — Not formalized / not computable yet; factor `chandra_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Chandra strength required for delayed naming.  
  Quote: “चंद्रताराबलोपेते”  
  Location: Narada Samhita (Jyotisha) 20.3; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `namkarana.md#namkarana-023`
* **NAMKARANA-024** — Not formalized / not computable yet; factor `tara_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Tara strength required for delayed naming.  
  Quote: “चंद्रताराबलोपेते”  
  Location: Narada Samhita (Jyotisha) 20.3; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `namkarana.md#namkarana-024`
* **NAMKARANA-025** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Eighth clear.  
  Location: Narada Samhita (Jyotisha) 20.4; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `namkarana.md#namkarana-025`

### new_clothes

#### Muhurta Chintamani

* **NEW_CLOTHES-002** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: At marriage, Brahmana’s instruction or king’s affectionate gift, clothes may be worn on otherwise rejected star/day.  
  Quote: “निन्द्येऽपि धिष्ण्ये वारादौ वस्त्रं धार्यं”  
  Location: MC 2.12; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `new_clothes.md#new_clothes-002`

### new_grain_eating

#### Apastamba Grhyasutra

* **NEW_GRAIN_EATING-002** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Agrayana before eating new grain in the non-Ahitagni procedure; keep ritual population scope.  
  Quote: “anāhitāgnerāgrayaṇam”  
  Location: Apastamba Grhyasutra19.6–7; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm; edition: GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; research file `new_grain_eating.md#new_grain_eating-002`

#### Muhurta Chintamani

* **NEW_GRAIN_EATING-001-P3C02** — Partial (a list, span, class or table is missing); factor `lagna`; witness typed witness.  
  Why: not computable: good lagna class not stated.  
  Text: Good lagna.  
  Quote: “नवान्नं स्याच्चरक्षिप्रमृदुभे सत्तनौ शुभम् विना नन्दाविषघटीमधुपौषाऽर्किभूमिजान् ३७”  
  Location: MC 2.37; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `new_grain_eating.md#new_grain_eating-001-p3c02`
* **NEW_GRAIN_EATING-001-P3C04** — Partial (a list, span, class or table is missing); factor `varjyam`; witness typed witness.  
  Why: not computable: TABLE_NOT_EXTRACTED (varjyam).  
  Text: Avoid visha-ghati.  
  Quote: “नवान्नं स्याच्चरक्षिप्रमृदुभे सत्तनौ शुभम् विना नन्दाविषघटीमधुपौषाऽर्किभूमिजान् ३७”  
  Location: MC 2.37; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `new_grain_eating.md#new_grain_eating-001-p3c04`

### new_job

#### Muhurta Chintamani

* **NEW_JOB-002-P3C02** — Partial (a list, span, class or table is missing); factor `lagna`; witness typed witness.  
  Why: not computable: benefic lagna class not defined in corpus.  
  Text: Benefic lagna.  
  Quote: “क्षिप्रे मैत्रे वित्सितार्केज्यवारे सौम्ये लग्नेऽर्के कुजे वा खलाभे योनेर्मैत्र्यां राशिपोश्चापि मैत्र्यां सेवा कार्या स्वामिनः सेवकेन २६”  
  Location: MC 2.26; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `new_job.md#new_job-002-p3c02`
* **NEW_JOB-002-P3C03** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Sun or Mars in house 11 (disjunction retained).  
  Quote: “क्षिप्रे मैत्रे वित्सितार्केज्यवारे सौम्ये लग्नेऽर्के कुजे वा खलाभे योनेर्मैत्र्यां राशिपोश्चापि मैत्र्यां सेवा कार्या स्वामिनः सेवकेन २६”  
  Location: MC 2.26; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `new_job.md#new_job-002-p3c03`
* **NEW_JOB-002-P3C04** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Master/servant yoni and sign-lord friendship; historical service scope retained.  
  Quote: “क्षिप्रे मैत्रे वित्सितार्केज्यवारे सौम्ये लग्नेऽर्के कुजे वा खलाभे योनेर्मैत्र्यां राशिपोश्चापि मैत्र्यां सेवा कार्या स्वामिनः सेवकेन २६”  
  Location: MC 2.26; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `new_job.md#new_job-002-p3c04`

### nishkramana

#### Muhurta Chintamani

* **NISHKRAMANA-001-P3C02** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Travel-time rules are imported by explicit cross-reference, not all journey-specific rituals.  
  Quote: “निष्क्रमणं चतुर्थमासे गमोक्तसमयेऽर्कमितेऽह्नि वा स्यात्”  
  Location: MC 5.15; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `nishkramana.md#nishkramana-001-p3c02`

#### Muhurta Ganapati

* **NISHKRAMANA-008** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Use travel-prescribed day factors by explicit cross-reference.  
  Quote: “यात्रोक्तदिवसे”  
  Location: Muhurta Ganapati 14.56; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `nishkramana.md#nishkramana-008`

#### Nirnayasindhu

* **NISHKRAMANA-002-P3C02** — Not formalized / not computable yet; factor `masa`; witness typed witness.  
  Why: not computable: sub-rite (sun sighting).  
  Text: Sun sighting is prescribed in the third month.  
  Quote: “ततस्तृतीये कर्तव्यंमासिसूर्यस्यदर्शनं”  
  Location: Nirnayasindhu III purvardha, Nishkramana, Yama / Vyasa / Madanaratna (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130710000944/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `nishkramana.md#nishkramana-002-p3c02`
* **NISHKRAMANA-002-P3C03** — Not formalized / not computable yet; factor `masa`; witness typed witness.  
  Why: not computable: sub-rite (moon sighting).  
  Text: Moon sighting is prescribed in the fourth month.  
  Quote: “चतुर्थेमासिकर्तव्यंशिशोश्चंद्रस्यदर्शनं”  
  Location: Nirnayasindhu III purvardha, Nishkramana, Yama / Vyasa / Madanaratna (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130710000944/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `nishkramana.md#nishkramana-002-p3c03`
* **NISHKRAMANA-002-P3C04** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Madanaratna alternatively permits outing at annaprashana.  
  Quote: “अन्नप्राशनकालेवाकुर्यान्निष्क्रमणक्रियां”  
  Location: Nirnayasindhu III purvardha, Nishkramana, Yama / Vyasa / Madanaratna (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130710000944/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `nishkramana.md#nishkramana-002-p3c04`
* **NISHKRAMANA-003-P3C02** — Not formalized / not computable yet; factor `tara_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Favourable tara strength required.  
  Quote: “मैत्रेपुष्यपुनर्वसुप्रथमभेपौष्णेनुकूलेविधौहस्तेचैवसुरेश्वरेचमृगभेतारासुशस्तासुच”  
  Location: Nirnayasindhu III purvardha, Vyasa (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130710000944/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `nishkramana.md#nishkramana-003-p3c02`
* **NISHKRAMANA-003-P3C03** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Favourable Moon strength required.  
  Quote: “मैत्रेपुष्यपुनर्वसुप्रथमभेपौष्णेनुकूलेविधौहस्तेचैवसुरेश्वरेचमृगभेतारासुशस्तासुच”  
  Location: Nirnayasindhu III purvardha, Vyasa (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130710000944/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `nishkramana.md#nishkramana-003-p3c03`

### ploughing

#### Muhurta Chintamani

* **PLOUGHING-001-P3C03** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Weak malefics.  
  Quote: “मूलद्वीशमघाचरध्रुवमृदुक्षिप्रैर्विनाऽर्क शनिं पापैर्हीनबलैर्विधौ जललवे शुक्रे विधौ मांसले लग्ने देवगुरौ हलप्रवहणं शस्तं न सिंहे घटे कर्काजैणधटे तनौ क्षयकरं रिक्तासु षष्ठ्यां तथा २८”  
  Location: MC 2.28; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `ploughing.md#ploughing-001-p3c03`
* **PLOUGHING-001-P3C04** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Well-grown Moon in watery navamsha.  
  Quote: “मूलद्वीशमघाचरध्रुवमृदुक्षिप्रैर्विनाऽर्क शनिं पापैर्हीनबलैर्विधौ जललवे शुक्रे विधौ मांसले लग्ने देवगुरौ हलप्रवहणं शस्तं न सिंहे घटे कर्काजैणधटे तनौ क्षयकरं रिक्तासु षष्ठ्यां तथा २८”  
  Location: MC 2.28; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `ploughing.md#ploughing-001-p3c04`
* **PLOUGHING-001-P3C05** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Jupiter in lagna.  
  Quote: “मूलद्वीशमघाचरध्रुवमृदुक्षिप्रैर्विनाऽर्क शनिं पापैर्हीनबलैर्विधौ जललवे शुक्रे विधौ मांसले लग्ने देवगुरौ हलप्रवहणं शस्तं न सिंहे घटे कर्काजैणधटे तनौ क्षयकरं रिक्तासु षष्ठ्यां तथा २८”  
  Location: MC 2.28; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `ploughing.md#ploughing-001-p3c05`

### property_purchase

#### Kalaprakasika

* **PROPERTY_PURCHASE-001-P3C02** — Filed as not a timing rule (re-check); factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Weekday lord should occupy lagna at the transaction.  
  Quote: “The lord of the day, in question, should occupy the rising sign at the moment of the transaction.”  
  Location: Kalaprakasika, N. P. Subramonia Iyer translation, XXI p.112 (U or unnumbered section — retain literal citation); https://archive.org/details/Kalaprakashika; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `property_purchase.md#property_purchase-001-p3c02`

### pumsavana

#### Dharmasindhu

* **PUMSAVANA-003-P3C02** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: This source prescribes pumsavana in every pregnancy.  
  Quote: “पुंसवन व अनवलोभन हे गर्भसंस्कार असल्यानें प्रत्येक गर्भारपणांत करावेत.”  
  Location: Dharmasindhu, Pumsavana (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80512015706/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `pumsavana.md#pumsavana-003-p3c02`
* **PUMSAVANA-006-P3C02** — Not formalized / not computable yet; factor `nakshatra`; witness typed witness.  
  Why: not computable: priority order (used only for ranking text).  
  Text: Priority order among preferred stars: Pushya, then Shravana, then Hasta.  
  Quote: “यांतलें पुष्यनक्षत्र मुख्य आहे. त्याच्या अभावीं श्रवण, त्याच्या अभावीं हस्त असा क्रम घ्यावा.”  
  Location: Dharmasindhu, Pumsavana (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80512015706/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `pumsavana.md#pumsavana-006-p3c02`
* **PUMSAVANA-029** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Dharmasindhu Pumsavana explicitly ranks Pushya first, Shravana if absent, Hasta if that too absent. Simantakala imports auspicious stars; whether the whole ranking is obligatorily inherited is unstated.  
  Quote: “त्याच्या अभावीं श्रवण”  
  Location: Dharmasindhu Pumsavana ranked-star paragraph; https://www.transliteral.org/pages/z80512015706/view; edition: TransLiteral Marathi witness, Simantakala / Pumsavana sections; original Sanskrit and print edition not independently collated; research file `pumsavana.md#pumsavana-029`

#### Garuda Purana

* **PUMSAVANA-027** — Not formalized / not computable yet; factor `masa`; witness typed witness.  
  Why: not computable: before quickening: personal condition without month number.  
  Text: Before fetal movement (spandana), not a fixed numbered month in THIS Garuda witness.  
  Quote: “स्पन्दनात्पुरा”  
  Location: Garuda Purana 93.11; https://sa.wikisource.org/wiki/गरुडपुराणम्/आचारकाण्डः/अध्यायः_९३; edition: Sanskrit Wikisource Acara-kanda typed witness; underlying printed edition U; research file `pumsavana.md#pumsavana-027`

#### Muhurta Chintamani

* **PUMSAVANA-002** — Partial (a list, span, class or table is missing); factor `nakshatra`; witness typed witness.  
  Why: not computable: cross-reference only (MC 5.8 list formalized under its own record).  
  Text: Explicit previous-rule cross-reference to MC 5.8, not a modern universal list.  
  Quote: “पूर्वोदितैः पुंसवनं विधेयं मासे तृतीये त्वथ विष्णुपूजा मासेऽष्टमे विष्णुविधातृजीवैर्लग्ने शुभे मृत्युगृहे च शुद्धे १०”  
  Location: MC 5.8–10; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `pumsavana.md#pumsavana-002`
* **PUMSAVANA-001-P3C02** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Other simanta factors are imported by explicit cross-reference, not by assumed identity of rites.  
  Quote: “पूर्वोदितैः पुंसवनं विधेयं मासे तृतीये”  
  Location: MC 5.10; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `pumsavana.md#pumsavana-001-p3c02`

#### Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)

* **PUMSAVANA-021** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Eighth house pure in pumsavana.  
  Quote: “शुद्धे नैधनधाम्नि”  
  Location: VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33; https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina; edition: VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; research file `pumsavana.md#pumsavana-021`

### royal_coronation

#### Muhurta Chintamani

* **ROYAL_CORONATION-001-P3C02** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: planet visibility: orb not stated in corpus.  
  Text: Jupiter/Moon/Venus risen/strong.  
  Quote: “राजाभिषेकः शुभ उत्तरायणे गुर्विन्दुशुक्रैरुदितैर्बलान्वितैः भौमार्कलग्नेशदशेशजन्मपैर्नो चैत्ररिक्तारनिशामलिम्लुचे १”  
  Location: MC 10.1–4; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `royal_coronation.md#royal_coronation-001-p3c02`
* **ROYAL_CORONATION-001-P3C03** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Mars/Sun/lagna, dasha and natal lords strong; strength-family predicate retains full subject set.  
  Quote: “राजाभिषेकः शुभ उत्तरायणे गुर्विन्दुशुक्रैरुदितैर्बलान्वितैः भौमार्कलग्नेशदशेशजन्मपैर्नो चैत्ररिक्तारनिशामलिम्लुचे १”  
  Location: MC 10.1–4; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `royal_coronation.md#royal_coronation-001-p3c03`
* **ROYAL_CORONATION-002-P3C02** — Partial (a list, span, class or table is missing); factor `lagna`; witness typed witness.  
  Why: not computable: shirshodaya class not defined in corpus definitions.  
  Text: Shirsodaya or natal-upachaya lagna (alternatives retained).  
  Quote: “शाक्रश्रवः क्षिप्रमृदुध्रुवोडुभिः शीर्षोदये वोयचये शुभे तनौ पापैस्त्रिषष्ठायगतैः शुभग्रहैः केन्द्रत्रिकोणायधनत्रिसंस्थितैः २”  
  Location: MC 10.2; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `royal_coronation.md#royal_coronation-002-p3c02`
* **ROYAL_CORONATION-002-P3C03** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Malefics 3/6/11.  
  Quote: “शाक्रश्रवः क्षिप्रमृदुध्रुवोडुभिः शीर्षोदये वोयचये शुभे तनौ पापैस्त्रिषष्ठायगतैः शुभग्रहैः केन्द्रत्रिकोणायधनत्रिसंस्थितैः २”  
  Location: MC 10.2; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `royal_coronation.md#royal_coronation-002-p3c03`
* **ROYAL_CORONATION-002-P3C04** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Benefics kendra/trikona/11/2/3.  
  Quote: “शाक्रश्रवः क्षिप्रमृदुध्रुवोडुभिः शीर्षोदये वोयचये शुभे तनौ पापैस्त्रिषष्ठायगतैः शुभग्रहैः केन्द्रत्रिकोणायधनत्रिसंस्थितैः २”  
  Location: MC 10.2; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `royal_coronation.md#royal_coronation-002-p3c04`

#### Narada Samhita (Jyotisha)

* **ROYAL_CORONATION-006** — Not formalized / not computable yet; factor `tara_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Birth star explicitly favourable for chaula/pattabandha/annaprashana/upanayana; this record indexes only the named activity. Other rites adverse in same verse, not a universal janma-tara allowance.  
  Quote: “शुभदं जन्मनक्षत्र”  
  Location: Narada Samhita (Jyotisha) 22.4; printed126/PDF136; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `royal_coronation.md#royal_coronation-006`

#### Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)

* **ROYAL_CORONATION-003** — Filed as not a timing rule (re-check); factor `tara_bala`; witness visually checked scan.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Birth star favourable in the four explicitly named rites (annabhukti/chaula/vratabandha/coronation).  
  Quote: “शुभं”  
  Location: VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42; https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina; edition: VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; research file `royal_coronation.md#royal_coronation-003`

### sagai_vagdana

#### Baudhayana Grhyasutra

* **SAGAI_VAGDANA-011** — Partial (a list, span, class or table is missing); factor `nakshatra`; witness typed witness.  
  Why: not computable: punya nakshatra: no classical definition (definitions.json excluded token).  
  Text: Baudhayana: wooers are sent under a puṇya (auspicious) nakshatra; the list is not given in this sutra. Scope: wooing/varana (sending wooers / choosing), not automatically a modern ring engagement; transfer to sagai is Interp.  
  Quote: “puṇye nakṣatre yugmān brāhmaṇān varān prahiṇoti”  
  Location: Baudhayana Grhyasutra 1.1.14; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/baudhgs/baudh.htm; edition: TITUS typed e-text, L. Srinivasachar and R.S. Sastri ed. (Grhyasutra proper, Prasnas 1-4); TITUS numbering; no print-page collation; research file `sagai_vagdana.md#sagai_vagdana-011`
* **SAGAI_VAGDANA-012** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Baudhayana: an even number (yugman) of Brahmins are sent as wooers; if the girl is given together with gifts (dakshina), no wooers are sent (1.1.16). Scope: wooing/varana (sending wooers / choosing), not automatically a modern ring engagement; transfer to sagai is Interp.  
  Quote: “atha yadi dakṣiṇābhissaha dattā syānnātra varān prahiṇuyāt”  
  Location: Baudhayana Grhyasutra 1.1.14–16; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/baudhgs/baudh.htm; edition: TITUS typed e-text, L. Srinivasachar and R.S. Sastri ed. (Grhyasutra proper, Prasnas 1-4); TITUS numbering; no print-page collation; research file `sagai_vagdana.md#sagai_vagdana-012`

#### Muhurta Chintamani

* **SAGAI_VAGDANA-002** — Partial (a list, span, class or table is missing); factor `vara`; witness typed witness.  
  Why: not computable: no weekday list stated.  
  Text: MC6.11 requires an auspicious day specifically for vara-vriti (groom selection). It supplies no numeric weekday whitelist; do not silently extend its performer/stage clause to every modern sagai.  
  Quote: “धरणिदेवोऽथवा कन्यकासोदरः शुभदिने गीतवाद्यादिभिः संवृतः”  
  Location: MC 6.11; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `sagai_vagdana.md#sagai_vagdana-002`
* **SAGAI_VAGDANA-004** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Kanya-varana6.10 follows first satisfying/presenting clothes, ornaments, fruit and flowers; not the wedding hand-taking itself. No universal equation to modern sagai is supplied.  
  Quote: “वस्त्रालङ्कारादिसमेतैः फलपुष्पैः”  
  Location: Muhurta Chintamani 6.10; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained; research file `sagai_vagdana.md#sagai_vagdana-004`
* **SAGAI_VAGDANA-005** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Vara-vriti6.11 is performed by a Brahmin or the girl’s brother, with clothing/sacred-thread gifts, songs and instruments on an auspicious day. Performer alternatives are not concurrent requirements.  
  Quote: “धरणिदेवोऽथवा कन्यकासोदरः”  
  Location: Muhurta Chintamani 6.11; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained; research file `sagai_vagdana.md#sagai_vagdana-005`

#### Muhurta Martanda (Narayana)

* **SAGAI_VAGDANA-047** — Not formalized / not computable yet; factor `event_relative_day`; witness visually checked scan.  
  Why: stage outside the activity's main rite: marriage_after_vagdana.  
  Text: Same Bhrigu quote: a death in either family after vagdana blocks the marriage (betrothal-relative condition).  
  Quote: “वाग्दानानंतरंयत्रकुलयोःकस्यचिन्मृतिः”  
  Location: Muhurta Martanda (Narayana) 4.51 comm. (p.142, n159); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112, Martandavallabha Sanskrit commentary layer; leaf n = printed page + 17; research file `sagai_vagdana.md#sagai_vagdana-047`
* **SAGAI_VAGDANA-048** — Not formalized / not computable yet; factor `apavada`; witness visually checked scan.  
  Why: stage outside the activity's main rite: re_vagdana_after_death.  
  Text: Same Jyotishprakasha quote: after shanti and gift of a cow, the vagdana etc. are performed again (re-betrothal).  
  Quote: “शान्तिंविधायगांदत्त्वावाग्दानादिचरेत्पुनः”  
  Location: Muhurta Martanda (Narayana) 4.51 comm. (p.144, n161); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112, Martandavallabha Sanskrit commentary layer; leaf n = printed page + 17; research file `sagai_vagdana.md#sagai_vagdana-048`

#### Muhurta Prakasha (Chaturthi Lal, with Bhashatika)

* **SAGAI_VAGDANA-041** — Not formalized / not computable yet; factor `age`; witness visually checked scan.  
  Why: not computable: DO_NOT_IMPLEMENT (age).  
  Text: Kumari-varana (and gift, mekhala-bandha) is auspicious after the 5th year from birth or conception. HISTORICAL source statement only; must not be operationalised (modern legal marriage-age law governs).  
  Quote: “जन्मतो गर्भाधानाद्वा पंचमाब्दात्परं शुभम्”  
  Location: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.146, printed p.78 (inferred); https://archive.org/details/muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal; edition: archive.org scan "Muhurta Prakasha or Chaturthi Lal Prakash"; imprint/date U (not title-page collated); Prakarana 5, vv.144-152, pdf 92-93 (printed 78 inferred ; research file `sagai_vagdana.md#sagai_vagdana-041`
* **SAGAI_VAGDANA-044** — Partial (a list, span, class or table is missing); factor `tara_bala`; witness visually checked scan.  
  Why: not computable: UNDEFINED_EVALUATIVE_TERM (tara_bala).  
  Text: Parallel of S15: Moon and tara strength.  
  Quote: “चन्द्रताराबलान्विते”  
  Location: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.147, printed p.79; https://archive.org/details/muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal; edition: archive.org scan "Muhurta Prakasha or Chaturthi Lal Prakash"; imprint/date U (not title-page collated); Prakarana 5, vv.144-152, pdf 92-93 (printed 78 inferred ; research file `sagai_vagdana.md#sagai_vagdana-044`
* **SAGAI_VAGDANA-045** — Partial (a list, span, class or table is missing); factor `chandra_bala`; witness visually checked scan.  
  Why: not computable: UNDEFINED_EVALUATIVE_TERM (chandra_bala).  
  Text: Parallel of S16: Moon strength.  
  Quote: “चन्द्रताराबलान्विते”  
  Location: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.147, printed p.79; https://archive.org/details/muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal; edition: archive.org scan "Muhurta Prakasha or Chaturthi Lal Prakash"; imprint/date U (not title-page collated); Prakarana 5, vv.144-152, pdf 92-93 (printed 78 inferred ; research file `sagai_vagdana.md#sagai_vagdana-045`

#### Narada Purana (Purvabhaga 1.56, jyotisha)

* **SAGAI_VAGDANA-013** — Partial (a list, span, class or table is missing); factor `tithi`; witness typed witness.  
  Why: not computable: panchanga-shuddhi without list.  
  Text: Kanya-varana (formal choosing of the girl) on a day of panchanga purity (tithi, vara, nakshatra, yoga, karana pure); specific tithi list not given. Scope: varana, not automatically modern ring sagai.  
  Quote: “pañcāṅgaśuddhidivase candratārābalānvite”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `sagai_vagdana.md#sagai_vagdana-013`
* **SAGAI_VAGDANA-014** — Partial (a list, span, class or table is missing); factor `yoga`; witness typed witness.  
  Why: not computable: panchanga-shuddhi without list.  
  Text: Same: panchanga purity includes yoga (no list).  
  Quote: “pañcāṅgaśuddhidivase”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `sagai_vagdana.md#sagai_vagdana-014`
* **SAGAI_VAGDANA-015** — Partial (a list, span, class or table is missing); factor `karana`; witness typed witness.  
  Why: not computable: panchanga-shuddhi without list.  
  Text: Same: panchanga purity includes karana (no list).  
  Quote: “pañcāṅgaśuddhidivase”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `sagai_vagdana.md#sagai_vagdana-015`
* **SAGAI_VAGDANA-016** — Partial (a list, span, class or table is missing); factor `chandra_bala`; witness typed witness.  
  Why: not computable: UNDEFINED_EVALUATIVE_TERM (chandra_bala).  
  Text: Kanya-varana with Moon strength.  
  Quote: “candratārābalānvite”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `sagai_vagdana.md#sagai_vagdana-016`
* **SAGAI_VAGDANA-017** — Partial (a list, span, class or table is missing); factor `tara_bala`; witness typed witness.  
  Why: not computable: UNDEFINED_EVALUATIVE_TERM (tara_bala).  
  Text: Kanya-varana with tara strength.  
  Quote: “candratārābalānvite”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `sagai_vagdana.md#sagai_vagdana-017`
* **SAGAI_VAGDANA-018** — Reading unresolved; factor `lagna`; witness typed witness.  
  Why: not computable: reading of udaya not settled.  
  Text: Or at the rising of a marriage star/lagna ("vivāhabhasyodaye"); reading Interp.  
  Quote: “vivāhabhasyodaye vā kanyāvaraṇamanvayaiḥ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `sagai_vagdana.md#sagai_vagdana-018`
* **SAGAI_VAGDANA-019** — Filed as not a timing rule (re-check); factor `ritual_location`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: The groom has the varana done at the girl's house with ornaments, flowers, betel, fruits, scents, white cloth, music and blessings; then her father gives her.  
  Quote: “kārayetkanyakāgehe varaḥ praṇavapūrvakam”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.408–409; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `sagai_vagdana.md#sagai_vagdana-019`
* **SAGAI_VAGDANA-020** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Varana materials: ornaments, flowers, betel, fruit, scent, akshata, white cloths, songs and instruments, blessings.  
  Quote: “bhūṣaṇaiḥ puṣpatāṃbūlaphalairgandhākṣatādibhiḥ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.408; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `sagai_vagdana.md#sagai_vagdana-020`

#### Samskara Ratnamala (Bhatta Gopinatha Dikshita)

* **SAGAI_VAGDANA-026** — Partial (a list, span, class or table is missing); factor `tara_bala`; witness visually checked scan.  
  Why: not computable: UNDEFINED_EVALUATIVE_TERM (tara_bala).  
  Text: Requires a day with Moon and tara strength. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.  
  Quote: “चन्द्रताराबलान्विते”  
  Location: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529; https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u; edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-53; research file `sagai_vagdana.md#sagai_vagdana-026`
* **SAGAI_VAGDANA-027** — Partial (a list, span, class or table is missing); factor `chandra_bala`; witness visually checked scan.  
  Why: not computable: UNDEFINED_EVALUATIVE_TERM (chandra_bala).  
  Text: Requires Moon strength (same clause as S15). Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.  
  Quote: “चन्द्रताराबलान्विते”  
  Location: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529; https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u; edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-53; research file `sagai_vagdana.md#sagai_vagdana-027`
* **SAGAI_VAGDANA-028** — Filed as not a timing rule (re-check); factor `yoga`; witness visually checked scan.  
  Why: not a gating rule: cross-reference, list not given.  
  Text: Requires a day pure in the five limbs (pañcāṅgaśuddhi); which yogas are impure is NOT listed here (cross-reference). Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.  
  Quote: “पञ्चाङ्गशुद्धिदिवसे”  
  Location: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529; https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u; edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-53; research file `sagai_vagdana.md#sagai_vagdana-028`
* **SAGAI_VAGDANA-029** — Filed as not a timing rule (re-check); factor `karana`; witness visually checked scan.  
  Why: not a gating rule: cross-reference, list not given.  
  Text: Same pañcāṅgaśuddhi clause; karana purity criteria are NOT listed here (cross-reference). Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.  
  Quote: “पञ्चाङ्गशुद्धिदिवसे”  
  Location: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529; https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u; edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-53; research file `sagai_vagdana.md#sagai_vagdana-029`
* **SAGAI_VAGDANA-032** — Filed as not a timing rule (re-check); factor `procedure`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: The girl is chosen (varayet) together with a group of elderly Brahmins, with fragrances, garlands, rice and fruit. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.  
  Quote: “सहवृद्धद्विजगणो वरयेत्कन्यकां सतीम्”  
  Location: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529; https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u; edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-53; research file `sagai_vagdana.md#sagai_vagdana-032`
* **SAGAI_VAGDANA-033** — Filed as not a timing rule (re-check); factor `deity`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Shachi (Indrani) is worshipped first. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.  
  Quote: “आदौ कृत्वा शचीपूजां पश्चात्सर्वं समाचरेत्”  
  Location: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529; https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u; edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-53; research file `sagai_vagdana.md#sagai_vagdana-033`
* **SAGAI_VAGDANA-034** — Filed as not a timing rule (re-check); factor `sequence`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Shachi puja comes first, then everything else. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.  
  Quote: “आदौ कृत्वा शचीपूजां पश्चात्सर्वं समाचरेत्”  
  Location: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529; https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u; edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-53; research file `sagai_vagdana.md#sagai_vagdana-034`
* **SAGAI_VAGDANA-036** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: The chooser faces west and chooses the girl, who faces east, with fruit etc. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.  
  Quote: “प्रत्यङ्मुखस्तां वरयेत्कुमारीं फलादिभिः प्राग्वदनां सुवेषाम्”  
  Location: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Jyotirnibandha quoted), printed p.530; https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u; edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-53; research file `sagai_vagdana.md#sagai_vagdana-036`
* **SAGAI_VAGDANA-038** — Filed as not a timing rule (re-check); factor `time_of_day`; witness visually checked scan.  
  Why: not a gating rule: no clock time stated.  
  Text: Prayoga: at an auspicious muhurta indicated by an astrologer; no clock-time stated. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.  
  Quote: “ज्योतिर्विदादिष्टे शुभे मुहूर्ते”  
  Location: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanaprayoga, printed p.530; https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u; edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-53; research file `sagai_vagdana.md#sagai_vagdana-038`
* **SAGAI_VAGDANA-039** — Filed as not a timing rule (re-check); factor `ritual_location`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Prayoga: the groom's father and party go to the girl's house after seeing omens and sit in the courtyard. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.  
  Quote: “कन्यागृहमेत्य प्राङ्गण उपविशेत्”  
  Location: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanaprayoga, printed p.530; https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u; edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-53; research file `sagai_vagdana.md#sagai_vagdana-039`
* **SAGAI_VAGDANA-040** — Filed as not a timing rule (re-check); factor `other_doshas`; witness visually checked scan.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Prayoga: omens are observed before setting out (śakuna-darśana); which omens count is not stated here. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.  
  Quote: “शकुनदर्शनपूर्वकं”  
  Location: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanaprayoga, printed p.530; https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u; edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-53; research file `sagai_vagdana.md#sagai_vagdana-040`

#### Sankhayana Grhyasutra

* **SAGAI_VAGDANA-055** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: SGS 1.6.4: when the words are uttered they ask for the girl, the householders facing east and the visitors facing west.  
  Quote: “prān.mukhā.gṛhyāḥ.pratyan.mukhā.āvahamānā”  
  Location: Sankhayana Grhyasutra 1.6.4; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm; edition: GRETIL TEI transformation (local copy sources/pass5/sa_zAGkhAyanagRhyasUtra.txt); research file `sagai_vagdana.md#sagai_vagdana-055`
* **SAGAI_VAGDANA-056** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: SGS 1.6.2: on arrival they carry flowers, fruit, barley and a water-pot.  
  Quote: “abhigamane.puṣpa.phala.yavān.ādāya.uda.kumbhaś.ca”  
  Location: Sankhayana Grhyasutra 1.6.2; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm; edition: GRETIL TEI transformation (local copy sources/pass5/sa_zAGkhAyanagRhyasUtra.txt); research file `sagai_vagdana.md#sagai_vagdana-056`
* **SAGAI_VAGDANA-057** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: SGS 1.6.5: when both sides agree they touch a full vessel mixed with flowers, unhusked grain, barley and gold.  
  Quote: “ubhayato.rucite.pūrṇa.pātrīm.abhimṛśanti”  
  Location: Sankhayana Grhyasutra 1.6.5; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm; edition: GRETIL TEI transformation (local copy sources/pass5/sa_zAGkhAyanagRhyasUtra.txt); research file `sagai_vagdana.md#sagai_vagdana-057`

#### Vidyamadhaviya (Vidyamadhava)

* **SAGAI_VAGDANA-049** — Partial (a list, span, class or table is missing); factor `lagna`; witness visually checked scan.  
  Why: not computable: lagna class not stated.  
  Text: Saptarshis (quoted): for the acts preceding marriage — enquiry, omen, varana (choosing), giving, Shachi worship etc. — the lagna at performance must be auspicious.  
  Quote: “प्रयोगलग्नं शुभं कार्यम्”  
  Location: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.173, n189); https://archive.org/details/in.ernet.dli.2015.485552; edition: DLI scan 2015.485552, vol. II, Muhurtadipika commentary layer; research file `sagai_vagdana.md#sagai_vagdana-049`
* **SAGAI_VAGDANA-050** — Partial (a list, span, class or table is missing); factor `tithi`; witness visually checked scan.  
  Why: not computable: panchanga-shuddhi without list.  
  Text: Narada (quoted): kanya-varana on a day pure in the five limbs (panchanga-shuddha).  
  Quote: “पञ्चाङ्गशुद्धदिवसे चन्द्रताराबलान्विते”  
  Location: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.173, n189); https://archive.org/details/in.ernet.dli.2015.485552; edition: DLI scan 2015.485552, vol. II, Muhurtadipika commentary layer; research file `sagai_vagdana.md#sagai_vagdana-050`
* **SAGAI_VAGDANA-051** — Partial (a list, span, class or table is missing); factor `tara_bala`; witness visually checked scan.  
  Why: not computable: UNDEFINED_EVALUATIVE_TERM (tara_bala).  
  Text: Narada (quoted): with Moon and tara strength.  
  Quote: “पञ्चाङ्गशुद्धदिवसे चन्द्रताराबलान्विते”  
  Location: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.173, n189); https://archive.org/details/in.ernet.dli.2015.485552; edition: DLI scan 2015.485552, vol. II, Muhurtadipika commentary layer; research file `sagai_vagdana.md#sagai_vagdana-051`

### samavartana

#### Muhurta Chintamani

* **SAMAVARTANA-001** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Upanayana-prescribed day and related factors explicitly imported.  
  Quote: “व्रतोक्तदिवसादौ हि समावर्तनमिष्यते”  
  Location: MC 5.60; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `samavartana.md#samavartana-001`

#### Muhurta Ganapati

* **SAMAVARTANA-004** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Use vratabandha-prescribed times by explicit cross-reference.  
  Quote: “व्रतबंधोक्तकाले”  
  Location: Muhurta Ganapati 14.116; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14?page=2; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `samavartana.md#samavartana-004`

#### Narada Samhita (Jyotisha)

* **SAMAVARTANA-005** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness visually checked scan.  
  Why: not computable: Jupiter/Venus visibility: orb not stated in corpus.  
  Text: Jupiter and Venus visible in the samavartana opening condition.  
  Location: Narada Samhita (Jyotisha) 26.1; printed140/PDF150; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `samavartana.md#samavartana-005`
* **SAMAVARTANA-006** — Filed as not a timing rule (re-check); factor `procedure`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Guru-directed permission and the observant/pure state of the dvija are part of the samavartana opening condition. Precise compound reading requires further philological work; no timing exemption is inferred.  
  Location: Narada Samhita (Jyotisha) 26.1; printed140/PDF150; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `samavartana.md#samavartana-006`
* **SAMAVARTANA-010** — Not formalized / not computable yet; factor `apavada`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Use the star/day/navamsha prescription of upanayana by explicit cross-reference, unless the present samavartana clause overrides; do not duplicate this as a fresh star list.  
  Location: Narada Samhita (Jyotisha) 26.3; printed140/PDF150; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `samavartana.md#samavartana-010`

#### Nirnayasindhu

* **SAMAVARTANA-002-P3C03** — Not formalized / not computable yet; factor `tara_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Tara shuddhi required in that prescription.  
  Quote: “भौमभानुजयोर्वारेनक्षत्रेचव्रतोदिते”  
  Location: Nirnayasindhu III purvardha, Samavartana, Sureshvara (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130726003514/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `samavartana.md#samavartana-002-p3c03`
* **SAMAVARTANA-002-P3C04** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Chandra shuddhi required in that prescription.  
  Quote: “भौमभानुजयोर्वारेनक्षत्रेचव्रतोदिते”  
  Location: Nirnayasindhu III purvardha, Samavartana, Sureshvara (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130726003514/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `samavartana.md#samavartana-002-p3c04`
* **SAMAVARTANA-003-P3C01** — Reading unresolved; factor `hora`; witness typed witness.  
  Why: not computable: AMBIGUOUS_TERM (hora).  
  Text: Vasishtha: midday auspicious hora; failing that forenoon (explicit fallback).  
  Quote: “स्नानंमध्याह्नकालेतुहोरायांकारयेच्छुभं पूर्वाह्णेतदभावेतुकुर्यात्स्नानंयथाविधि”  
  Location: Nirnayasindhu III purvardha, Vasishtha / Sudarshana (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130726003514/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `samavartana.md#samavartana-003-p3c01`
* **SAMAVARTANA-003-P3C02** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Sudarshana bhashya permits dakshinayana where followed by dakshinayana marriage.  
  Quote: “यदादक्षिणायनेविवाहस्तदासमावर्तनमपितत्रैव”  
  Location: Nirnayasindhu III purvardha, Vasishtha / Sudarshana (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130726003514/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `samavartana.md#samavartana-003-p3c02`

### shaving

#### Brhat Samhita (Varahamihira)

* **SHAVING-002** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Royal order,brahmana consent,marriage,death impurity,release from bonds,sacrificial initiation permit all stars.  
  Quote: “sarveṣu śastaṃ kṣurakarma bheṣu//”  
  Location: BS97.14; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `shaving.md#shaving-002`

### simantonnayana

#### Apastamba Grhyasutra

* **SIMANTONNAYANA-102** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Feed Brahmins and have blessings pronounced before the fire is laid.  
  Quote: “brāhmaṇānbʰojayitvāśiṣo vācayitvāgnerupasamādʰānād”  
  Location: Apastamba Grhyasutra 14.2; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/apgs/apgs.htm; edition: TITUS typed e-text, U.C. Pandey ed.; TITUS numbering; no print-page collation; research file `simantonnayana.md#simantonnayana-102`
* **SIMANTONNAYANA-103** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Wife seated west of the fire facing east.  
  Quote: “pariṣecanāntaṃ kr̥tvāpareṇāgniṃ prācīnamupaveśya”  
  Location: Apastamba Grhyasutra 14.3; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/apgs/apgs.htm; edition: TITUS typed e-text, U.C. Pandey ed.; TITUS numbering; no print-page collation; research file `simantonnayana.md#simantonnayana-103`
* **SIMANTONNAYANA-104** — Not formalized / not computable yet; factor `time_of_day`; witness typed witness.  
  Why: not computable: ritual instruction (silence until stars appear).  
  Text: She keeps silence until the stars appear; when the stars have risen she goes out to the east or north and releases speech.  
  Quote: “vācaṃ yaccʰatyānakṣatrebʰyaḥ”  
  Location: Apastamba Grhyasutra 14.7–8; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/apgs/apgs.htm; edition: TITUS typed e-text, U.C. Pandey ed.; TITUS numbering; no print-page collation; research file `simantonnayana.md#simantonnayana-104`
* **SIMANTONNAYANA-105** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: After star-rise: go out east/north, touch a calf, mutter vyahrtis, release speech (closing sequence).  
  Quote: “uditeṣu nakṣatreṣu prācīmudīcīṃ vā diśamupaniṣkramya vatsamanvārabʰya”  
  Location: Apastamba Grhyasutra 14.8; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/apgs/apgs.htm; edition: TITUS typed e-text, U.C. Pandey ed.; TITUS numbering; no print-page collation; research file `simantonnayana.md#simantonnayana-105`

#### Asvalayana Grhyasutra

* **SIMANTONNAYANA-016** — Filed as not a timing rule (re-check); factor `regional`; witness typed witness.  
  Why: not a gating rule: NON_GATING:SCOPE_NOTE.  
  Text: Follow detailed guidance given by elder women whose husbands and offspring live; records ritual authority as written, not an endorsement of exclusion.  
  Quote: “yad.yad.upadiśeyus.tat.tat.kuryuḥ.”  
  Location: Asvalayana Grhyasutra1.14.8; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; research file `simantonnayana.md#simantonnayana-016`
* **SIMANTONNAYANA-093** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Bull-hide spread west of the fire, neck to the east, hair upward; the wife sits on it.  
  Quote: “paścād.asya.anaḍuham.carma.āstīrya.prāg.grīvam.uttara.loma”  
  Location: Asvalayana Grhyasutra 1.14.3; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: GRETIL typed e-text, input M. Tokunaga 1995 from A.F. Stenzler 1864; GRETIL labels (labels follow the sutra in the e-text); research file `simantonnayana.md#simantonnayana-093`
* **SIMANTONNAYANA-094** — Filed as not a timing rule (re-check); factor `deity`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Oblations with the Dhatr and Raka verses and to Prajapati (AGS 1.14.3).  
  Quote: “dhātā.dadātu.dāśuṣa.iti.dvābhyām.rākām.aham.iti.dvābhyām”  
  Location: Asvalayana Grhyasutra 1.14.3; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: GRETIL typed e-text, input M. Tokunaga 1995 from A.F. Stenzler 1864; GRETIL labels (labels follow the sutra in the e-text); research file `simantonnayana.md#simantonnayana-094`
* **SIMANTONNAYANA-095** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Whatever aged Brahmin women with living husbands and children instruct, that they should do (custom deferred to by the source).  
  Quote: “brāhmaṇyaś.ca.vṛddhā.jīva.patyo.jīva.prajā.yad.yad.upadiśeyus.tat.tat.kuryuḥ”  
  Location: Asvalayana Grhyasutra 1.14.8; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: GRETIL typed e-text, input M. Tokunaga 1995 from A.F. Stenzler 1864; GRETIL labels (labels follow the sutra in the e-text); research file `simantonnayana.md#simantonnayana-095`

#### Chaturvarga Chintamani (Hemadri), Kalanirnaya portion

* **SIMANTONNAYANA-143** — Not formalized / not computable yet; factor `masa`; witness visually checked scan.  
  Why: applies only in a special occasion (absent by default).  
  Text: Shankha (quoted): from the quickening of the foetus until delivery (Kane's "Sankha via Smrticandrika" now located in Hemadri). CONFLICTS with fixed-month rules (P7-C07).  
  Quote: “गर्भस्पन्दने सीमन्तोन्नयनं यावद्वा न प्रसवः”  
  Location: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala); https://archive.org/details/in.ernet.dli.2015.405504; edition: DLI scan 2015.405504 "Chaturvarga Chintamani Vol-iii-part-ii" (IA date 1895); leaves n768-769, header p.715; low-resolution scan; research file `simantonnayana.md#simantonnayana-143`
* **SIMANTONNAYANA-147** — Partial (a list, span, class or table is missing); factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: UNDEFINED_CLASS_IN_SOURCE (lagna_shuddhi).  
  Text: Same verse: Jupiter in a kendra or trikona; malefics outside kendra, trikona, 12th and 8th; month-lord strong; Moon aspected by benefics.  
  Quote: “क्रूरैः केन्द्र-त्रिकोण-व्यय-निधनबहिर्गर्भपुष्टिं करोति”  
  Location: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala); https://archive.org/details/in.ernet.dli.2015.405504; edition: DLI scan 2015.405504 "Chaturvarga Chintamani Vol-iii-part-ii" (IA date 1895); leaves n768-769, header p.715; low-resolution scan; research file `simantonnayana.md#simantonnayana-147`
* **SIMANTONNAYANA-148** — Not formalized / not computable yet; factor `scope`; witness visually checked scan.  
  Why: applies only in a special occasion (absent by default).  
  Text: Harita (quoted): if simanta is a samskara of the woman it is done once only — the woman once purified, every child she bears is purified.  
  Quote: “सकृत्संस्कृतसंस्काराः सीमन्तेन द्विजस्त्रियः”  
  Location: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala); https://archive.org/details/in.ernet.dli.2015.405504; edition: DLI scan 2015.405504 "Chaturvarga Chintamani Vol-iii-part-ii" (IA date 1895); leaves n768-769, header p.715; low-resolution scan; research file `simantonnayana.md#simantonnayana-148`
* **SIMANTONNAYANA-149** — Not formalized / not computable yet; factor `scope`; witness visually checked scan.  
  Why: applies only in a special occasion (absent by default).  
  Text: Vishnu (quoted): simanta is not a samskara of the woman; some, as a samskara of the foetus, repeat it in each pregnancy. CONFLICT with H10 (P7-C08); Hemadri states the vyavastha: once under the woman-samskara view, every pregnancy under the foetus-samskara view.  
  Quote: “केचिद्गर्भस्य संस्काराद्गर्भे गर्भे प्रयुञ्जते”  
  Location: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala); https://archive.org/details/in.ernet.dli.2015.405504; edition: DLI scan 2015.405504 "Chaturvarga Chintamani Vol-iii-part-ii" (IA date 1895); leaves n768-769, header p.715; low-resolution scan; research file `simantonnayana.md#simantonnayana-149`
* **SIMANTONNAYANA-150** — Not formalized / not computable yet; factor `apavada`; witness visually checked scan.  
  Why: stage outside the activity's main rite: simanta_postpartum_missed.  
  Text: Satyavrata (quoted): if a woman delivers without simanta, she is to have the rite later, holding the child.  
  Quote: “स्त्री यदाऽकृतसीमन्ता प्रसूयेत कथञ्चन”  
  Location: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala); https://archive.org/details/in.ernet.dli.2015.405504; edition: DLI scan 2015.405504 "Chaturvarga Chintamani Vol-iii-part-ii" (IA date 1895); leaves n768-769, header p.715; low-resolution scan; research file `simantonnayana.md#simantonnayana-150`

#### Dharmasindhu

* **SIMANTONNAYANA-010-P3C02** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Delivery is the terminal ordinary time for this rite.  
  Quote: “याचा मर्यादा काल पोटांतून गर्भ बाहेर येईपर्यंतचा (गर्भविमोचन) आहे.”  
  Location: Dharmasindhu, Simantakala (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80512015839/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `simantonnayana.md#simantonnayana-010-p3c02`
* **SIMANTONNAYANA-010-P3C03** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: stage outside the activity's main rite: simanta_postpartum_missed.  
  Text: If omitted before birth, performance holding the son is allowed in this source.  
  Quote: “हा सीमन्तोन्नयनसंस्कार केल्यावांचून जर स्त्री बाळंत होईल तर तिला हातांत पुत्र घेऊन यथाविधि संस्कार करण्याची योग्यता येते.”  
  Location: Dharmasindhu, Simantakala (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80512015839/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `simantonnayana.md#simantonnayana-010-p3c03`
* **SIMANTONNAYANA-011-P4C01** — Not formalized / not computable yet; factor `scope`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (scope).  
  Text: Dharmasindhu Simantakala explicitly imports the auspicious paksha/tithi/vara/nakshatra prescriptions from its own Pumsavana section, not all factors from every pumsavana source.  
  Quote: “या संस्कारासाठीं पक्ष तिथि, वार व नक्षत्रें--जीं पुंसवनासाठीं (मागें) सांगितलीं तीच प्रशस्त होत.”  
  Location: Dharmasindhu, Simantakala (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80512015839/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `simantonnayana.md#simantonnayana-011-p4c01`
* **SIMANTONNAYANA-011-P4C03** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Under difficulty, allow tithis6/8/12/14/full Moon; source-local hardship branch only.  
  Quote: “षष्ठी, अष्टमी, द्वादशी, चतुर्दशी व पौर्णिमा या तिथि अडचणीच्या वेळीं घ्याव्या.”  
  Location: Dharmasindhu, Simantakala (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80512015839/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `simantonnayana.md#simantonnayana-011-p4c03`
* **SIMANTONNAYANA-011-P4C04** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: For that6/8/12 concession omit8/14/10 ghatikas respectively. Reviewed Marathi says omit these durations but does not explicitly identify an astronomical start anchor or endpoint convention.  
  Quote: “षष्ठी, अष्टमी आणि द्वादशी या तिथि अनुक्रमें ८,१४ व १० घटका वर्ज्य करुन घ्याव्या.”  
  Location: Dharmasindhu, Simantakala (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80512015839/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `simantonnayana.md#simantonnayana-011-p4c04`
* **SIMANTONNAYANA-011-P4C05** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: If masculine stars unavailable, use Rohini/Revati/three Uttaras as fallback; source-local unavailability guard.  
  Quote: “पुरुषनक्षत्रें जर न मिळतील, तर रोहिणी, रेवती व तीन उत्तरा-हीं नक्षत्रें घ्यावींत.”  
  Location: Dharmasindhu, Simantakala (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80512015839/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `simantonnayana.md#simantonnayana-011-p4c05`
* **SIMANTONNAYANA-011-P4C06** — Not formalized / not computable yet; factor `nakshatra`; witness typed witness.  
  Why: not computable: pada scope requires collation.  
  Text: For the stated stars take middle padas2/3, leaving padas1/4; antecedent’s exact scope across the imported/fallback lists requires further collation.  
  Quote: “उक्त नक्षत्रांचा पहिला व चौथा असे दोन पाद सोडून मधले दोन पाद घेण्यास सांगितले आहे.”  
  Location: Dharmasindhu, Simantakala (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z80512015839/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `simantonnayana.md#simantonnayana-011-p4c06`
* **SIMANTONNAYANA-050** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: This Marathi Simantakala passage says rite once only, then reports Katyayana treating it as a fetal rite each pregnancy. Preserve two authority branches; no winner supplied.  
  Quote: “हा संस्कार एकदांच”  
  Location: Dharmasindhu Simantakala frequency sentences; https://www.transliteral.org/pages/z80512015839/view; edition: TransLiteral Marathi witness, Simantakala / Pumsavana sections; original Sanskrit and print edition not independently collated; research file `simantonnayana.md#simantonnayana-050`
* **SIMANTONNAYANA-051** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Katyayana attribution within Simantakala calls for every pregnancy, unlike the adjacent once-only branch. Not independent Katyayana-edition verification.  
  Quote: “प्रत्येक गर्भारपणांत”  
  Location: Dharmasindhu Simantakala Katyayana sentence; https://www.transliteral.org/pages/z80512015839/view; edition: TransLiteral Marathi witness, Simantakala / Pumsavana sections; original Sanskrit and print edition not independently collated; research file `simantonnayana.md#simantonnayana-051`

#### Gobhila Grhyasutra

* **SIMANTONNAYANA-100** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: She sits west of the fire facing east on darbha with tips to the north.  
  Quote: “paścād agner udagagreṣu darbʰeṣu prācy upaviśati”  
  Location: Gobhila Grhyasutra 2.7.3; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/sv/gobhgs/gobhg.htm; edition: TITUS typed e-text, F. Knauer ed.; TITUS numbering; no print-page collation; research file `simantonnayana.md#simantonnayana-100`
* **SIMANTONNAYANA-101** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: The husband parts the hair upward with darbha bunches, with bhuh, bhuvah, svah successively.  
  Quote: “sīmantam ūrdʰvam unnayati bʰūr iti darbʰapiñjūlībʰir eva pratʰamaṃ”  
  Location: Gobhila Grhyasutra 2.7.5; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/sv/gobhgs/gobhg.htm; edition: TITUS typed e-text, F. Knauer ed.; TITUS numbering; no print-page collation; research file `simantonnayana.md#simantonnayana-101`

#### Hiranyakesi Grhyasutra

* **SIMANTONNAYANA-106** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Husband stands east of her facing west (purastat pratyan) while parting; wife seated facing east in a circular enclosure.  
  Quote: “maṇḍalāgāre prācīmupaveśya”  
  Location: Hiranyakesi Grhyasutra 2.1.1.3 (TITUS Patala 1 Khanda 1.3); https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/hirgs/hirgs.htm; edition: TITUS typed e-text, J. Kirste ed.; TITUS numbering; no print-page collation; research file `simantonnayana.md#simantonnayana-106`
* **SIMANTONNAYANA-107** — Filed as not a timing rule (re-check); factor `deity`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Raka verses at the parting.  
  Quote: “rākāmaham \ yāste rāke”  
  Location: Hiranyakesi Grhyasutra 2.1.1.3 (TITUS Patala 1 Khanda 1.3); https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/hirgs/hirgs.htm; edition: TITUS typed e-text, J. Kirste ed.; TITUS numbering; no print-page collation; research file `simantonnayana.md#simantonnayana-107`

#### Kauthuma Grhyasutra

* **SIMANTONNAYANA-088** — Not formalized / not computable yet; factor `event_relative_day`; witness typed witness.  
  Why: applies only in a special occasion (absent by default).  
  Text: Nandimukha (ancestral offering) on the previous day; simanta on the next day.  
  Quote: “nāndīmukhaṃ pūrve 'hani tataḥ pare 'hanyuṣasi snātvā”  
  Location: Kauthuma Grhyasutra kauthgs_9; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_kauthumagRhyasUtra.htm; edition: GRETIL e-text, data entry J.S. Nair; no source given (cf. Suryakanta ed., Bibl. Indica 279, 1956); GRETIL labels; not print-collated; research file `simantonnayana.md#simantonnayana-088`
* **SIMANTONNAYANA-089** — Not formalized / not computable yet; factor `time_of_day`; witness typed witness.  
  Why: stage outside the activity's main rite: simanta_day_bath.  
  Text: The sacrificer bathes at dawn (uṣasi) on the day of the rite.  
  Quote: “pare 'hanyuṣasi snātvā”  
  Location: Kauthuma Grhyasutra kauthgs_9; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_kauthumagRhyasUtra.htm; edition: GRETIL e-text, data entry J.S. Nair; no source given (cf. Suryakanta ed., Bibl. Indica 279, 1956); GRETIL labels; not print-collated; research file `simantonnayana.md#simantonnayana-089`
* **SIMANTONNAYANA-090** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Order: nandimukha (previous day) -> dawn bath -> rite as for pumsavana -> Brahmin feeding at the end.  
  Quote: “tato brāhmaṇabhojanaṃ tato brāhmaṇabhojanam”  
  Location: Kauthuma Grhyasutra kauthgs_9; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_kauthumagRhyasUtra.htm; edition: GRETIL e-text, data entry J.S. Nair; no source given (cf. Suryakanta ed., Bibl. Indica 279, 1956); GRETIL labels; not print-collated; research file `simantonnayana.md#simantonnayana-090`

#### Muhurta Chintamani

* **SIMANTONNAYANA-012** — Not formalized / not computable yet; factor `guru_shukra_asta`; witness visually checked scan.  
  Why: not computable: note: combustion no fault for month-prescribed rite.  
  Text: Piyushadhara on MC 5.8: for the simanta muhurta "शुक्रास्तादिदोषविचारो नास्ति, नियतमासविहितत्वात्", quoting Guru that combustion of Guru/Shukra is no fault in month-prescribed rites. LIMIT (same commentary): where simanta has a choice of three times (4th/6th/8th month), a time free of Venus-combustion etc. is to be taken where possible ("तत्र शुक्रास्तादिदोषरहितः कालो ग्राह्यः सम्भवात्"); there is no fault only when family custom fixes a single time ("कुलाचारवशात् … नियत एव कालो … तदा न दोषः").  
  Quote: “एवं निर्णीते सीमन्तोन्नयनमुहूर्ते शुक्रास्तादिदोषविचारो नास्ति, नियतमासविहितत्वात् ।”  
  Location: MC Samskaraprakarana5.8 commentary, Piyushadhara printed234/PDF288; https://archive.org/details/muhurta-chintamani-kedar-datt-joshi; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `simantonnayana.md#simantonnayana-012`
* **SIMANTONNAYANA-001-P3C02** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: The lord of the pregnancy month should be strong.  
  Quote: “सीमन्तोऽष्टमषष्ठमासि”  
  Location: MC 5.8–10; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `simantonnayana.md#simantonnayana-001-p3c02`
* **SIMANTONNAYANA-005-P3C01** — Reading unresolved; factor `chandra_bala`; witness typed witness.  
  Why: NOT_DECIDING: pair support unresolved in the spec.  
  Text: For marriage and pregnancy samskaras, examine the woman’s Moon strength.  
  Quote: “स्त्रीणां विधोर्बलमुशन्ति विवाहगर्भसंस्कारयोः”  
  Location: MC 5.9; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `simantonnayana.md#simantonnayana-005-p3c01`
* **SIMANTONNAYANA-005-P3C02** — Reading unresolved; factor `chandra_bala`; witness typed witness.  
  Why: NOT_DECIDING: pair support unresolved in the spec.  
  Text: The source contrasts other works, for which it prescribes husband’s Moon strength; this is scope evidence, not a pregnancy permission.  
  Quote: “स्त्रीणां विधोर्बलमुशन्ति विवाहगर्भसंस्कारयोः”  
  Location: MC 5.9; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `simantonnayana.md#simantonnayana-005-p3c02`
* **SIMANTONNAYANA-006-P3C01** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Benefics in kendra/trikona for simanta.  
  Quote: “सीमन्तोऽष्टमषष्ठमासि शुभदैः केन्द्रत्रिकोणे खलै”  
  Location: MC 5.8; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `simantonnayana.md#simantonnayana-006-p3c01`
* **SIMANTONNAYANA-006-P3C02** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Malefics in houses 3/6/11 for simanta.  
  Quote: “र्लाभारित्रिषु वा ध्रुवान्त्यसदहे लग्ने च पुंभांशके”  
  Location: MC 5.8; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `simantonnayana.md#simantonnayana-006-p3c02`

#### Muhurta Ganapati

* **SIMANTONNAYANA-029** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Pregnancy month lord and Moon strong in joint pumsavana/simanta section.  
  Quote: “मासेशे सबले चंद्रे”  
  Location: Muhurta Ganapati 14.17; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `simantonnayana.md#simantonnayana-029`

#### Muhurta Martanda (Narayana)

* **SIMANTONNAYANA-125** — Partial (a list, span, class or table is missing); factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: UNDEFINED_CLASS_IN_SOURCE (lagna_shuddhi).  
  Text: Simanta with benefics in the 12th and 5th houses.  
  Quote: “सीमंताख्यंच सत्सुव्ययसुतगृहयोः”  
  Location: Muhurta Martanda (Narayana) 3.4 (p.24, n41); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112 (with Martandavallabha and Hindi Martandapriya; imprint not recorded); leaf n = printed page + 17; research file `simantonnayana.md#simantonnayana-125`
* **SIMANTONNAYANA-127** — Partial (a list, span, class or table is missing); factor `lagna`; witness visually checked scan.  
  Why: not computable: lagna class not stated.  
  Text: For both rites (anayoḥ) lagna and planetary strength are to be applied (lagna sign class not further stated in this verse).  
  Quote: “प्रोक्तंपुङ्भलग्नं ग्रहबलमनयोर्योज्यमाद्यश्च पक्षः”  
  Location: Muhurta Martanda (Narayana) 3.4 (p.24, n41); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112 (with Martandavallabha and Hindi Martandapriya; imprint not recorded); leaf n = printed page + 17; research file `simantonnayana.md#simantonnayana-127`
* **SIMANTONNAYANA-128** — Reading unresolved + partial; factor `paksha`; witness visually checked scan.  
  Why: not computable: first fortnight not defined.  
  Text: For both rites the "first" (ādya) fortnight; which fortnight is first is not defined in the verse (Interp. left open).  
  Quote: “योज्यमाद्यश्च पक्षः”  
  Location: Muhurta Martanda (Narayana) 3.4 (p.24, n41); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112 (with Martandavallabha and Hindi Martandapriya; imprint not recorded); leaf n = printed page + 17; research file `simantonnayana.md#simantonnayana-128`

#### Narada Purana (Purvabhaga 1.56, jyotisha)

* **SIMANTONNAYANA-070** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: With Moon strength of the couple.  
  Quote: “daṃpatyoścandratārābalānvite”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.321; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `simantonnayana.md#simantonnayana-070`
* **SIMANTONNAYANA-071** — Not formalized / not computable yet; factor `tara_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: With tara strength of the couple.  
  Quote: “candratārābalānvite”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.321; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `simantonnayana.md#simantonnayana-071`
* **SIMANTONNAYANA-076** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: 8th pure from the couple's janma lagna; not the 8th as lagna; benefics in 5/9/kendras, malefics in 3/6/11; a strong malefic in 12/5/8 from lagna kills the pregnant woman or the fetus.  
  Quote: “krūragrahāṇāmekopi lagnādantyātmajāṣṭagaḥ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.323–325; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `simantonnayana.md#simantonnayana-076`

#### Narada Samhita (Jyotisha)

* **SIMANTONNAYANA-036** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Pregnancy month lord strong.  
  Location: Narada Samhita (Jyotisha) 18.1; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `simantonnayana.md#simantonnayana-036`
* **SIMANTONNAYANA-037** — Not formalized / not computable yet; factor `chandra_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Couple’s Chandra strength required; both spouses, not woman-only silently imposed.  
  Location: Narada Samhita (Jyotisha) 18.1; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `simantonnayana.md#simantonnayana-037`
* **SIMANTONNAYANA-038** — Not formalized / not computable yet; factor `tara_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Couple’s Tara strength required.  
  Location: Narada Samhita (Jyotisha) 18.1; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `simantonnayana.md#simantonnayana-038`
* **SIMANTONNAYANA-039** — Reading unresolved; factor `vara`; witness visually checked scan.  
  Why: not computable: root/commentary readings conflict.  
  Text: Root18.2 contains unnegated locative Tue/Thu/Sun. Own reading positive weekday branch; Hindi translation rejects the same days. Unresolved, not executable permission.  
  Quote: “कुजजीवार्कवासरे”  
  Location: Narada Samhita (Jyotisha) 18.2 root; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `simantonnayana.md#simantonnayana-039`
* **SIMANTONNAYANA-040** — Reading unresolved; factor `vara`; witness visually checked scan.  
  Why: not computable: root/commentary readings conflict.  
  Text: Hindi commentary on18.2 includes Tue/Thu/Sun in items to reject, unlike root’s positive-looking locative. Preserve both readings.  
  Location: Narada Samhita (Jyotisha) 18.2 Hindi tika; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `simantonnayana.md#simantonnayana-040`
* **SIMANTONNAYANA-042** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Eighth house clear.  
  Location: Narada Samhita (Jyotisha) 18.3; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `simantonnayana.md#simantonnayana-042`
* **SIMANTONNAYANA-043** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Benefics in5/9/kendras.  
  Location: Narada Samhita (Jyotisha) 18.5; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `simantonnayana.md#simantonnayana-043`
* **SIMANTONNAYANA-044** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Malefics in3/6/11.  
  Location: Narada Samhita (Jyotisha) 18.5; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `simantonnayana.md#simantonnayana-044`
* **SIMANTONNAYANA-045** — Not formalized / not computable yet; factor `chandra_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Moon not12/8/1 in this simanta witness.  
  Location: Narada Samhita (Jyotisha) 18.5; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `simantonnayana.md#simantonnayana-045`

#### Paraskara Grhyasutra (with Parisista)

* **SIMANTONNAYANA-096** — Filed as not a timing rule (re-check); factor `deity`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Having offered to Prajapati (rice-pot with sesame and mung).  
  Quote: “prajāpaterhutvā”  
  Location: Paraskara Grhyasutra (with Parisista) 1.15.4; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvw/pargs/pargs.htm; edition: TITUS typed e-text, M.G. Bakre ed.; TITUS numbering; no print-page collation; research file `simantonnayana.md#simantonnayana-096`
* **SIMANTONNAYANA-097** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Wife seated west of the fire on a bhadrapitha.  
  Quote: “paścādagnerbʰadrapīṭʰa upaviṣṭāyā”  
  Location: Paraskara Grhyasutra (with Parisista) 1.15.4; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvw/pargs/pargs.htm; edition: TITUS typed e-text, M.G. Bakre ed.; TITUS numbering; no print-page collation; research file `simantonnayana.md#simantonnayana-097`

#### Sankhayana Grhyasutra

* **SIMANTONNAYANA-020** — Filed as not a timing rule (re-check); factor `ritual_location`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: These five rites performed outside the hall/house (bahih-salayam); no automatic application to unnamed rites.  
  Quote: “pañcasu.bahiḥ.śālāyām.”  
  Location: Sankhayana Grhyasutra1.5.2; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9); https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm; edition: H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9); research file `simantonnayana.md#simantonnayana-020`

#### Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)

* **SIMANTONNAYANA-021** — Not formalized / not computable yet; factor `masa`; witness visually checked scan.  
  Why: applies only in a special occasion (absent by default).  
  Text: After pumsavana in first pregnancy, month4/6/8 for simanta.  
  Quote: “विहितमथ चतुर्थे मासि षष्ठाष्टमे वा।।”  
  Location: VrddhaVasisthaSamhita25.4; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed20/PDF34; https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina; edition: VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; research file `simantonnayana.md#simantonnayana-021`
* **SIMANTONNAYANA-022** — Filed as not a timing rule (re-check); factor `tara_bala`; witness visually checked scan.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: VVS 27.5: the birth star ("जन्मधिष्ण्यम्") is auspicious for chaula, annaprashana, vratabandha and coronation, "शुभं त्वनिष्टं सततं विवाहसीमन्तयात्रादिषु मंगलेषु" — but always inauspicious (अनिष्टं) in marriage, simanta, travel and similar auspicious acts; preserve named scope.  
  Quote: “शुभं त्वनिष्टं सततं विवाहसीमन्तयात्रादिषु मंगलेषु।।५।।”  
  Location: VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42; https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina; edition: VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; research file `simantonnayana.md#simantonnayana-022`

#### Viramitrodaya, Samskara Prakasha (Mitra Mishra)

* **SIMANTONNAYANA-112** — Filed as not a timing rule (re-check); factor `sequence`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Baudhayana (quoted): nandimukha etc. in the 4th, 5th or 6th month for a first pregnancy.  
  Quote: “कुर्यान्नान्दीमुखादिकम्”  
  Location: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.173; https://archive.org/details/viramitrodaya; edition: IA item viramitrodaya (12 vols), file viramitrodaya_02 = Samskara Prakasha (Chowkhamba print; editor/year not read); printed pp.173-175; research file `simantonnayana.md#simantonnayana-112`
* **SIMANTONNAYANA-113** — Not formalized / not computable yet; factor `calendar_recording`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (calendar_recording).  
  Text: The month (of pregnancy) here is solar or savana; of these, the solar month (is taken).  
  Quote: “मासश्चात्र सौरः सावनो वा । तत्र सौरः”  
  Location: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.174; https://archive.org/details/viramitrodaya; edition: IA item viramitrodaya (12 vols), file viramitrodaya_02 = Samskara Prakasha (Chowkhamba print; editor/year not read); printed pp.173-175; research file `simantonnayana.md#simantonnayana-113`
* **SIMANTONNAYANA-114** — Not formalized / not computable yet; factor `calendar_recording`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (calendar_recording).  
  Text: Kalavidhana (quoted): in the 4th, 6th or 8th month reckoned by the solar month, first pregnancy; Vishnubali in the 8th.  
  Quote: “सौरेण गर्भे प्रथमे विधेयम्”  
  Location: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.174; https://archive.org/details/viramitrodaya; edition: IA item viramitrodaya (12 vols), file viramitrodaya_02 = Samskara Prakasha (Chowkhamba print; editor/year not read); printed pp.173-175; research file `simantonnayana.md#simantonnayana-114`
* **SIMANTONNAYANA-115** — Not formalized / not computable yet; factor `calendar_recording`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (calendar_recording).  
  Text: Barhaspatya (quoted): by the solar month only, 4th, 6th or 8th.  
  Quote: “सौरेणैव चतुर्थे स्यान्मासे षष्ठाष्टमेऽपि वा”  
  Location: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.174; https://archive.org/details/viramitrodaya; edition: IA item viramitrodaya (12 vols), file viramitrodaya_02 = Samskara Prakasha (Chowkhamba print; editor/year not read); printed pp.173-175; research file `simantonnayana.md#simantonnayana-115`
* **SIMANTONNAYANA-118** — Not formalized / not computable yet; factor `tithi`; witness visually checked scan.  
  Why: not computable: attributed alternative with undefined Moon condition.  
  Text: Kalanirnaya (quoted): some praise 4th, 14th and purnima when the Moon is well placed (attributed alternative).  
  Quote: “पौर्णमासीं प्रशंसन्ति केचित् सीमन्तकर्मणि”  
  Location: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.175; https://archive.org/details/viramitrodaya; edition: IA item viramitrodaya (12 vols), file viramitrodaya_02 = Samskara Prakasha (Chowkhamba print; editor/year not read); printed pp.173-175; research file `simantonnayana.md#simantonnayana-118`
* **SIMANTONNAYANA-120** — Not formalized / not computable yet; factor `tara_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Nrsimha (quoted): avoid night(?), Moon in 8th, and the naidhana, tri-janma, vipat and ari stars.  
  Quote: “रात्रिश्चन्द्रोऽष्टमो नाशत्रिजन्मविपदारयः”  
  Location: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.175; https://archive.org/details/viramitrodaya; edition: IA item viramitrodaya (12 vols), file viramitrodaya_02 = Samskara Prakasha (Chowkhamba print; editor/year not read); printed pp.173-175; research file `simantonnayana.md#simantonnayana-120`

#### Visnu Smrti

* **SIMANTONNAYANA-092** — OCR / witness damaged + unresolved; factor `masa`; witness unverified.  
  Why: not computable: month number missing in e-text.  
  Text: Visnu Smrti 27.3: "… or in the 8th month, simantonnayana"; the first month number is missing in the e-text line (UNVERIFIED; commonly read 6th or 8th).  
  Quote: “'ṣṭame vā māsi sīmantonnayanam”  
  Location: Visnu Smrti ViS_27.3; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_viSNusmRti.htm; edition: GRETIL e-text, data entry I. Shima from V. Krishnamacharya ed., Adyar 1964; GRETIL labels; not print-collated; research file `simantonnayana.md#simantonnayana-092`

### sowing

#### Muhurta Chintamani

* **SOWING-002** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Solar-star relative sowing/ploughing chakra in2.29 encoded numbers; not decoded here, executable table U.  
  Quote: “एतेषु श्रुतिवारुणादितिविशाखोडूनि भौमं विना बीजोप्तिर्गदिता शुभा त्वगुभतोऽष्टाग्नीन्दुरामेन्दवः रामेन्द्वग्नियुगान्यसच्छुभकराण्युप्तौ हलेऽर्कोज्झिताद् भाद्रामाष्टनवाष्टभानि मुनिभिः प्रोक्तान्यसत्सन्ति च २९”  
  Location: MC 2.29; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `sowing.md#sowing-002`

#### Muhurta Ganapati

* **SOWING-007** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Rahu-star seed wheel numeric groups printed in133 total27 when initial number read8; word-number typography conflicts. Keep arithmetic candidate non-executable pending scan.  
  Quote: “असच्छुभं क्रमाज्ज्ञेयं”  
  Location: Muhurta Ganapati 11.133–134; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-11?page=3; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `sowing.md#sowing-007`

#### Nirnayasindhu

* **SOWING-004-P3C03** — Filed as not a timing rule (re-check); factor `lagna`; witness typed witness.  
  Why: not a gating rule: good lagna class not stated.  
  Text: Good lagna for sowing/planting/harvesting; source’s multi-activity scope retained.  
  Quote: “जीवार्केंदुसितेंदुनंदनदिनेलग्नेचसौम्योदयेसस्यानांवपनेतथैवलवनेशस्तास्तथारोपणे”  
  Location: Nirnayasindhu III purvardha, Krshi, Rajamartanda (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130730234637/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `sowing.md#sowing-004-p3c03`

### starting_medicine

#### Muhurta Chintamani

* **STARTING_MEDICINE-001-P3C04** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Houses 12/7/8 clear.  
  Quote: “भैषज्यं सल्लघुमृदुचरे मूलभे द्व्यङ्गलग्ने”  
  Location: MC 2.15; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `starting_medicine.md#starting_medicine-001-p3c04`
* **STARTING_MEDICINE-001-P3C05** — Not formalized / not computable yet; factor `tara_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Not birth star.  
  Quote: “भैषज्यं सल्लघुमृदुचरे मूलभे द्व्यङ्गलग्ने”  
  Location: MC 2.15; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `starting_medicine.md#starting_medicine-001-p3c05`

#### Muhurta Ganapati

* **STARTING_MEDICINE-005** — Not formalized / not computable yet; factor `tara_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Exclude birth star in historical medicine preparation/taking section.  
  Quote: “विजन्मभे”  
  Location: Muhurta Ganapati 11.159; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-11?page=3; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `starting_medicine.md#starting_medicine-005`
* **STARTING_MEDICINE-008** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Houses7/8/12 clear.  
  Quote: “शुद्धे द्यूनमृतिव्यये”  
  Location: Muhurta Ganapati 11.160; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-11?page=3; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `starting_medicine.md#starting_medicine-008`

### surgery_medical

#### Kalaprakasika

* **SURGERY_MEDICAL-001-P3C02** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Mars strong.  
  Quote: “operations with surgical instruments should commence on Tuesday or Saturday when Mars is powerful, when the 8th house is unoccupied, and when the ruling asterism is Ardhra, Jyeshta, Aslesha or Mula, coinciding with Chathurthi, Navami, or Chathurdhasi. Aries, Cancer, Virgo, Taurus—any of these signs should be chosen.”  
  Location: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.162 (U or unnumbered section — retain literal citation); https://archive.org/details/Kalaprakashika; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `surgery_medical.md#surgery_medical-001-p3c02`
* **SURGERY_MEDICAL-001-P3C03** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Eighth house empty.  
  Quote: “operations with surgical instruments should commence on Tuesday or Saturday when Mars is powerful, when the 8th house is unoccupied, and when the ruling asterism is Ardhra, Jyeshta, Aslesha or Mula, coinciding with Chathurthi, Navami, or Chathurdhasi. Aries, Cancer, Virgo, Taurus—any of these signs should be chosen.”  
  Location: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.162 (U or unnumbered section — retain literal citation); https://archive.org/details/Kalaprakashika; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `surgery_medical.md#surgery_medical-001-p3c03`

#### Muhurta Ganapati

* **SURGERY_MEDICAL-009** — Not formalized / not computable yet; factor `vara`; witness typed witness.  
  Why: not computable: purging subtype.  
  Text: Purging/vomiting has the adjacent Fri/Mon weekday clause; scope distinct from bloodletting. Historical evidence only, not medical advice.  
  Location: Muhurta Ganapati 11.165 purging/vomiting; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-11?page=3; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `surgery_medical.md#surgery_medical-009`

### travel

#### Agni Purana

* **TRAVEL-084** — OCR / witness damaged + unresolved; factor `nakshatra`; witness unverified.  
  Why: not computable: reading unverified.  
  Text: Purva triad, Dhanishtha, Ardra, Krittika, Mrigashira, Vishakha, Ashlesha, Ashvini: "yātrāsiddhi" — list as in the e-text; conflicts with 126.14 and with the common bans on Ardra/Ashlesha/Krittika; reading/sense UNVERIFIED.  
  Quote: “yātrāsiddhistu sampadā”  
  Location: Agni Purana 121.43; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm; edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha r; research file `travel.md#travel-084`

#### Apastamba Grhyasutra

* **TRAVEL-009** — Filed as not a timing rule (re-check); factor `ritual_direction`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: After mounting the chariot first move east OR north, then go where required; not a dishashula prohibition on the final destination.  
  Quote: “prācīmudīcīṃ vā diśamabhiprayāya yathārtha yāyāt”  
  Location: Apastamba Grhyasutra22.14–15; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm; edition: GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; research file `travel.md#travel-009`

#### Asvalayana Grhyasutra

* **TRAVEL-057** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Asvalayana: before a long or dangerous journey, recite "sam pūṣann adhvanaḥ…".  
  Quote: “mahāntam.adhvānam.eṣyan.pratibhayam.vā”  
  Location: Asvalayana Grhyasutra AsvGS_3.7.10; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: GRETIL typed e-text, input M. Tokunaga 1995 from A.F. Stenzler 1864; GRETIL labels (labels follow the sutra in the e-text); research file `travel.md#travel-057`

#### Brhadyatra (Varahamihira)

* **TRAVEL-031** — Reading unresolved; factor `tithi`; witness typed witness.  
  Why: not computable: conflict retained verbatim (pratipad/15th).  
  Text: Some say pratipad and the 15th give no result / are not desired; experts call it tolerable (yapya); BY comments that such divergent statements leave no clear consistency. Conflict retained verbatim.  
  Quote: “pratipadi phalam eke pañcadaśyāṃ ca neṣṭaṃ”  
  Location: Brhadyatra (Varahamihira) BY_3.3; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `travel.md#travel-031`
* **TRAVEL-032** — Partial (a list, span, class or table is missing); factor `disha_shool`; witness typed witness.  
  Why: not computable: UNDEFINED_CLASS_IN_SOURCE (disha_shool).  
  Text: Directional star groups: seven stars per direction starting from Krittika (bahula) eastward; the danda (rod) line across the wind/fire directions; even Indra suffers crossing it. Star membership per direction not listed here explicitly.  
  Quote: “diśi diśi bahulādyāḥ saptakāḥ prākpravṛttāḥ”  
  Location: Brhadyatra (Varahamihira) BY_4.1; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `travel.md#travel-032`
* **TRAVEL-033** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: A king may cross the danda at will, EXCEPT the shula (spear), provided direction-face and lagna are pure. Same guard as MC 11.37: shula remains excluded.  
  Quote: “ullaṃghya daṇḍam api kāmam iyān narendraḥ śūlaṃ vihāya yadi diṅmukhalagnaśuddhiḥ”  
  Location: Brhadyatra (Varahamihira) BY_4.2; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `travel.md#travel-033`
* **TRAVEL-034** — Partial (a list, span, class or table is missing); factor `disha_shool`; witness typed witness.  
  Why: not computable: UNDEFINED_EVALUATIVE_TERM (disha_shool).  
  Text: Star-shula exemplars: Jyeshtha facing east (Bali bound), Purva Bhadrapada (ajapada) south, Rohini west, Uttara Phalguni (aryaman) north — mythic exemplars matching the later star-shula list. Weekday-shula not stated in this verse.  
  Quote: “jyeṣṭhāyāṃ puruhūtadiṅmukhagataḥ prāpto balir bandhanaṃ”  
  Location: Brhadyatra (Varahamihira) BY_4.3; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `travel.md#travel-034`
* **TRAVEL-036** — Partial (a list, span, class or table is missing); factor `time_of_day`; witness typed witness.  
  Why: not computable: composite table needs split.  
  Text: Star-specific day/night parts: e.g. in Mula, Mrigashira(?), Ashlesha, Ardra go to kill enemies except midday; Rohini, three Uttaras, Vishakha good for victory except first part of the day (Garga). Composite table; split needed before execution.  
  Quote: “tyaktvā vāsarapūrvabhāgam avadad gargo 'dhirājyārthinaḥ”  
  Location: Brhadyatra (Varahamihira) BY_4.6; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `travel.md#travel-036`
* **TRAVEL-038** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: PRECEDENCE (Bhrigu): if tithi is good but star bad, going by day is beneficial; if star good but tithi faulty, travel by night is praised; one going contrary incurs the faults stated for star and tithi.  
  Quote: “guṇavati tithāv ṛkṣe 'niṣṭe divā gamanaṃ hitaṃ niśi ca bhagane śastaṃ yānaṃ tithau guṇavarjite”  
  Location: Brhadyatra (Varahamihira) BY_4.30; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `travel.md#travel-038`
* **TRAVEL-040** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Weekday override: a praised day becomes unfavourable if its lord is in anupachaya; a malefic day becomes good when its lord is in upachaya. Target: weekday results only.  
  Quote: “anupacayagato 'haḥ śastam apy apraśastaṃ”  
  Location: Brhadyatra (Varahamihira) BY_5.4; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `travel.md#travel-040`
* **TRAVEL-043** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Satya: Moon in janma rashi is harmful for travel; but if the Moon is purified by ashtakavarga it is praised even in janma. Attributed variants.  
  Quote: “janmago 'pi hi tadā praśasyate yo 'ṣṭavargaśubhadaḥ sa śobhanaḥ”  
  Location: Brhadyatra (Varahamihira) BY_7.1–7.3; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `travel.md#travel-043`
* **TRAVEL-044** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Moon in 7th, 11th, 10th, 6th, 3rd, 1st is good unless planets in 2nd/8th...; and Moon in 4th/12th/9th/5th good if in reverse (Interp. U; complex verse).  
  Quote: “saptamāyadaśaṣaṭtrijanmago neṣṭado”  
  Location: Brhadyatra (Varahamihira) BY_7.4; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `travel.md#travel-044`
* **TRAVEL-045** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Even a waning Moon in anupachaya: travel confidently if Moon is in a friend's/vashya/karaka sign; if not, do not travel even with full Moon in upachaya from lagna/janma. Target: Moon-strength condition.  
  Quote: “prakṣīṇe 'pya anupacayasthite 'pe yāyād viśrabdhaṃ yadi sakhivaśyakārakarkṣe”  
  Location: Brhadyatra (Varahamihira) BY_7.9; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `travel.md#travel-045`
* **TRAVEL-046** — Partial (a list, span, class or table is missing); factor `lagna`; witness typed witness.  
  Why: not computable: shirshodaya and direction-facing lagna classes not defined in corpus definitions.  
  Text: Shirshodaya lagna gives success, prishthodaya fruitlessness; lagna facing the direction of travel is good, contrary lagna gives wasted effort.  
  Quote: “śīrṣodaye samabhivāṃchitakāryasiddhiḥ pṛṣṭhodaye viphalatāṃ”  
  Location: Brhadyatra (Varahamihira) BY_8.3; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `travel.md#travel-046`
* **TRAVEL-050** — Partial (a list, span, class or table is missing); factor `ayana`; witness typed witness.  
  Why: not computable: junction width not stated.  
  Text: No departure at the junction (apti) of ritu, ayana or yuga for a king seeking victory.  
  Quote: “ṛtvayanayugasyāptau na vijayakāṅkṣī nṛpaḥ pravaset”  
  Location: Brhadyatra (Varahamihira) BY_12.2; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `travel.md#travel-050`
* **TRAVEL-051** — Partial (a list, span, class or table is missing); factor `ritu`; witness typed witness.  
  Why: not computable: junction width not stated.  
  Text: Same verse: ritu-junction prohibition.  
  Quote: “ṛtvayanayugasyāptau”  
  Location: Brhadyatra (Varahamihira) BY_12.2; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `travel.md#travel-051`
* **TRAVEL-052** — Reading unresolved; factor `event_relative_day`; witness typed witness.  
  Why: not computable: conflict verbatim.  
  Text: After staying at one place: Atri, Gautama and Cyavana say re-yoke the journey with an auspicious (time) after 3, 5 or 7 days; horashastra experts call this improper — the journey ends when its desired goal is attained. CONFLICT verbatim, unresolved.  
  Quote: “yātrāṃ tripañcasaptāhāt punarbhadreṇa yojayet”  
  Location: Brhadyatra (Varahamihira) BY_29.3–29.4; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `travel.md#travel-052`
* **TRAVEL-053** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Departure: placing the direction-lord in the heart, the king first puts forward the right foot; after 32 paces ... set out (prasthanika). Royal procedure.  
  Quote: “visarjayed dakṣiṇapādam ādau”  
  Location: Brhadyatra (Varahamihira) BY_20.1–20.3; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `travel.md#travel-053`
* **TRAVEL-054** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: For siege acts: malefic lagna, vyatipata, rikta tithi, ritu-ends, vaidhriti, tikshna/ugra stars and dark fortnight bring success to fire/poison/violent acts (inverse election). Recorded to prevent misuse as ordinary travel permission.  
  Quote: “krūrodaye tadahani vyatipātayoge rikte tithāv ṛtusamāptiṣu vaidhṛte vā”  
  Location: Brhadyatra (Varahamihira) BY_33.2; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `travel.md#travel-054`
* **TRAVEL-055** — Not formalized / not computable yet; factor `scope`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (scope).  
  Text: BY addresses a king's military expedition (yatra) and asks the astrologer to judge from the nativity; even without known birth time a praśna lagna may be used (Vasishtha). Scope: royal expedition; transfer to ordinary travel unstated.  
  Quote: “anye vadanty avidite (tva)pi janmakāle yogyaḥ prayāṇasamayo manujeśvarāṇām”  
  Location: Brhadyatra (Varahamihira) BY_2.1–2.3; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-yogayAtrA-edpingree.htm; edition: GRETIL e-text (input M. Sugita 1998) of D. Pingree ed., Brhadyatra, Government of Tamil Nadu 1972 (GRETIL file name yogayAtrA-edpingree); labels BY_chapter.vers; research file `travel.md#travel-055`

#### Garuda Purana

* **TRAVEL-086** — Not formalized / not computable yet; factor `disha_shool`; witness typed witness.  
  Why: not computable: CYCLE_NOT_STATED (disha_shool).  
  Text: Directional star groups: seven from Krittika go east, from Magha south, from Anuradha west; north travel praised in the seven from Dhanishtha.  
  Quote: “kṛttikādau ca pūrveṇa saptarkṣāṇi ca vai vrajet”  
  Location: Garuda Purana 1,61.10–11; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_garuDapurANa.htm; edition: GRETIL e-text sa_garuDapurANa (Sansknet input; GRETIL source: Bombay Venkatesvara Steam Press or reprint); labels garp_1,ch.verse; not print-collated; research file `travel.md#travel-086`
* **TRAVEL-087** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: SUBJECT_SCOPE_INTERP (chandra_bala).  
  Text: Moon from the janma rashi: 1st contentment, 2nd no peace, 3rd royal honour, 4th quarrel, 5th gain of woman, 6th wealth, 7th pleasure, 8th danger to life, 9th treasury, 10th success, 11th victory, 12th death. Context is the travel/yatra section (activity-scope of this list Interp.).  
  Quote: “aṣṭame prāṇasandeho navame kośasañcayaḥ”  
  Location: Garuda Purana 1,61.6–9; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_garuDapurANa.htm; edition: GRETIL e-text sa_garuDapurANa (Sansknet input; GRETIL source: Bombay Venkatesvara Steam Press or reprint); labels garp_1,ch.verse; not print-collated; research file `travel.md#travel-087`

#### Muhurta Chintamani

* **TRAVEL-006-C01** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Travel beneficskendra/trikona.  
  Quote: “केन्द्रे कोणे सौम्यखेटाः शुभाः स्युर्याने”  
  Location: MC 11.56; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#travel-006-c01`
* **TRAVEL-006-C02** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Travel malefics3/6/10/11.  
  Quote: “पापास्त्र्यायषट्खेषु”  
  Location: MC 11.56; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#travel-006-c02`
* **TRAVEL-006-C03** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Travel Moonnot1/6/8/12.  
  Quote: “नेष्टो लग्नान्त्यारिरन्ध्रे”  
  Location: MC 11.56; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#travel-006-c03`
* **TRAVEL-006-C04** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Travel Saturnnot10.  
  Quote: “शनिःखे”  
  Location: MC 11.56; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#travel-006-c04`
* **TRAVEL-006-C05** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Travel Venusnot7.  
  Quote: “ऽस्ते शुक्रो”  
  Location: MC 11.56; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#travel-006-c05`
* **TRAVEL-006-C06** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Travel lagnalordnot7/6/8/12.  
  Quote: “लग्नेट् नगान्त्यारिरन्ध्रे”  
  Location: MC 11.56; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#travel-006-c06`
* **TRAVEL-004-P3C02** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: MC11.37 urgency permits crossing parigha ONLY while leaving shula aside and retaining direction/lagna purity. It is NOT a Disha Shool cancellation.  
  Quote: “आवश्यकेऽपि परिघं प्रविलङ्घ्य गच्छे”  
  Location: MC 11.37–38; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#travel-004-p3c02`
* **TRAVEL-005-P3C01** — Partial (a list, span, class or table is missing); factor `time_of_day`; witness typed witness.  
  Why: not computable: dawn span not stated.  
  Text: Dawn journey: except east.  
  Quote: “उषःकालो विना पूर्वां गोधूलिः पश्चिमां विना”  
  Location: MC 11.54; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#travel-005-p3c01`
* **TRAVEL-005-P3C02** — Partial (a list, span, class or table is missing); factor `time_of_day`; witness typed witness.  
  Why: not computable: godhuli span not stated.  
  Text: Godhuli journey: except west.  
  Quote: “उषःकालो विना पूर्वां गोधूलिः पश्चिमां विना”  
  Location: MC 11.54; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#travel-005-p3c02`
* **TRAVEL-005-P3C03** — Partial (a list, span, class or table is missing); factor `time_of_day`; witness typed witness.  
  Why: not computable: midnight span not stated.  
  Text: Midnight journey: except north.  
  Quote: “उषःकालो विना पूर्वां गोधूलिः पश्चिमां विना”  
  Location: MC 11.54; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#travel-005-p3c03`
* **TRAVEL-007-P3C01** — Not formalized / not computable yet; factor `regional`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: Garga departure boundary: house to house.  
  Quote: “गेहाद्गेहान्तरमपि गमस्तर्हि यात्रेति गर्गः”  
  Location: MC 11.93–95; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#travel-007-p3c01`
* **TRAVEL-007-P3C02** — Not formalized / not computable yet; factor `regional`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: Bhrgu departure boundary: boundary to boundary.  
  Quote: “सीम्नः सीमन्तरमपि भृगुर्”  
  Location: MC 11.93–95; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#travel-007-p3c02`
* **TRAVEL-007-P3C03** — Not formalized / not computable yet; factor `regional`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: Bharadvaja departure boundary: arrow distance.  
  Quote: “बाणविक्षेपमात्रम्”  
  Location: MC 11.93–95; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#travel-007-p3c03`
* **TRAVEL-007-P3C04** — Not formalized / not computable yet; factor `regional`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: Vasishtha departure boundary: outside town.  
  Quote: “यात्रा कार्या बहिरिह पुरात्स्याद्वसिष्ठो ब्रवीति”  
  Location: MC 11.93–95; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#travel-007-p3c04`
* **TRAVEL-018** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: MC11.37 urgent parigha crossing expressly says shulam vihaya: direction spear remains excluded. Direction/lagna purity is an additional guard, not a waiver.  
  Quote: “च्छूलं विहाय”  
  Location: Muhurta Chintamani 11.37; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained; research file `travel.md#travel-018`
* **TRAVEL-019** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: cancel guard (no in-profile target).  
  Text: MC11.80 same-day king’s departure from one town and entry into another omits star/weekday-shula, pratishukra and yogini consideration;11.81 judges entry time rather than departure. Not every short or ordinary commuter trip.  
  Quote: “प्रवेशकालो न यात्रिकस्तत्र”  
  Location: Muhurta Chintamani 11.80–81; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained; research file `travel.md#travel-019`
* **GRIHA_PRAVESH_AFTER_TRAVEL-002** — Filed as not a timing rule (re-check); factor `apavada`; witness typed witness.  
  Why: not a gating rule: NON_GATING:SAME_SOURCE_OVERLAP_P7D_N02.  
  Text: MC 11.80–82: when a king's departure from one city and entry into another fall on the same day ("महीपतेरेकदिने पुरात् पुरे यदा भवेतां गमनप्रवेशकौ"), vara/star-shula, pratishukra and yogini are not considered; the entry time is examined, not the departure ("विचार्यः सुधिया प्रवेशकालो न यात्रिकस्तत्र"). City entry (पुरप्रवेश) by a king, not house entry; royal same-day case, not every journey.  
  Quote: “यद्येकस्मिन् दिवसे महीपतेर्निर्गमप्रवेशौ स्तः”  
  Location: MC 11.80–82; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#griha_pravesh_after_travel-002`

#### Muhurta Ganapati

* **TRAVEL-024** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: cancel guard (no in-profile target).  
  Text: Ganapati20.38–39: when necessary, prescribed weekday food removes dikshula fault: Sun ghee, Mon milk, Tue jaggery, Wed sesame, Thu curd, Fri barley, Sat black gram. Historical ritual assertion only, not empirical journey safety or medical advice.  
  Quote: “संप्राश्यावश्यके गच्छन्”  
  Location: Muhurta Ganapati 20.38–39; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-20; edition: Typed Sanskrit, VedicPupil publisher-claimed1910 Venkateshvara print; ancestry not independently scan-collated; separate from1885 scan; research file `travel.md#travel-024`
* **TRAVEL-025** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: SCOPE_RELATION_NOT_STATED (apavada).  
  Text: Ganapati20.39–40 gives a separate weekday object list (Sun betel, Mon sandal, Tue earth, Wed flower, Thu curd, Fri ghee, Sat sesame) with giving/eating/wearing alternatives and shula relief. Historical evidence only: do NOT ingest earth/sandal or treat this as practical safety guidance. Scope relationship to necessity guard in preceding branch is unstated.  
  Quote: “दत्त्वा भुक्त्वाथ धृत्वा वा”  
  Location: Muhurta Ganapati 20.39–40; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-20; edition: Typed Sanskrit, VedicPupil publisher-claimed1910 Venkateshvara print; ancestry not independently scan-collated; separate from1885 scan; research file `travel.md#travel-025`
* **TRAVEL-026** — Not formalized / not computable yet; factor `scope`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (scope).  
  Text: Ganapati20.196 defines mita journey up to12yojanas, sama above12 through25;20.197–198 applies yogini/panchanga/time faults to mita and additionally lagna faults to sama, then further yogayatra faults to brhat. Yojana-to-km conversion not supplied. Do not import this threshold into Raman’s ordinary short journey exception.  
  Quote: “यावद्वादशयोजनम्”  
  Location: Muhurta Ganapati 20.196–198; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-20?page=4; edition: Typed Sanskrit, VedicPupil publisher-claimed1910 Venkateshvara print; ancestry not independently scan-collated; separate from1885 scan; research file `travel.md#travel-026`
* **TRAVEL-027** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Ganapati20.201 explicitly ranks clear mind above nimitta/shakuna, and says do not go without it. It does NOT expressly cancel Disha Shool or every other election prohibition.  
  Quote: “चेतोविशुद्धिः प्रबला”  
  Location: Muhurta Ganapati 20.201; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-20?page=4; edition: Typed Sanskrit, VedicPupil publisher-claimed1910 Venkateshvara print; ancestry not independently scan-collated; separate from1885 scan; research file `travel.md#travel-027`
* **TRAVEL-028** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: cancel guard (no in-profile target).  
  Text: Ganapati20.208 royal village-to-village same-day journey omits weekday/star shula and pratishukra;20.209 uses entry rather than departure time if both same day. Yogini is not explicitly named here as it is in MC11.80.  
  Quote: “न तु यात्रिकः”  
  Location: Muhurta Ganapati 20.208–209; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-20?page=4; edition: Typed Sanskrit, VedicPupil publisher-claimed1910 Venkateshvara print; ancestry not independently scan-collated; separate from1885 scan; research file `travel.md#travel-028`

#### Muhurta Martanda (Narayana)

* **TRAVEL-095** — Filed as not a timing rule (re-check); factor `apavada`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:CANCELLATION_WITHOUT_IN_PROFILE_TARGET.  
  Text: Facing Venus/Mercury is not harmful: within one's own village, one city, own house, a four-faced/four-hall house, marriages, bride's entry, royal fear, famine, pilgrimage, on the master's order, and for Bhrigu, Vasishtha, Atri, Angiras, Kashyapa, Bharadvaja and Vatsa gotras.  
  Quote: “हितकरं यानं सितज्ञोन्मुखम्”  
  Location: Muhurta Martanda (Narayana) 7.12 (p.216, n233); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112 (with Martandavallabha and Hindi Martandapriya; imprint not recorded); leaf n = printed page + 17; research file `travel.md#travel-095`
* **TRAVEL-096** — Filed as not a timing rule (re-check); factor `apavada`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:CANCELLATION_WITHOUT_IN_PROFILE_TARGET.  
  Text: When the Moon is in Revati (pūṣabha)–Aries portion Venus is "blind" and travel facing Venus is good (Garga, quoted: from Revati to the first quarter of Krittika).  
  Quote: “चंद्रे पूषभमेषगे सति सितोऽन्धःस्यात्तदा संमुखं यानं सत्”  
  Location: Muhurta Martanda (Narayana) 7.13 (p.218, n235); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112 (with Martandavallabha and Hindi Martandapriya; imprint not recorded); leaf n = printed page + 17; research file `travel.md#travel-096`
* **TRAVEL-097** — Filed as not a timing rule (re-check); factor `apavada`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:CANCELLATION_WITHOUT_IN_PROFILE_TARGET.  
  Text: In necessity, travel west/east by reversing Venus (go west when Venus is in the east half, and vice versa) — urgent-travel branch.  
  Quote: “परपूर्वयोःसितविपर्यासात्सदाऽऽवश्यके”  
  Location: Muhurta Martanda (Narayana) 7.13 (p.218, n235); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112 (with Martandavallabha and Hindi Martandapriya; imprint not recorded); leaf n = printed page + 17; research file `travel.md#travel-097`

#### Muhurta Prakasha (Chaturthi Lal, with Bhashatika)

* **TRAVEL-091** — Filed as not a timing rule (re-check); factor `chandra_bala`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:DEFINITION.  
  Text: For travel (yātrādau) the birth rashi is primary for Moon/transit evaluation.  
  Quote: “विवाहे सर्वमांगल्ये यात्रादौ ग्रहगोचरे । जन्मराशेः प्रधानत्वं”  
  Location: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.152, printed p.79; https://archive.org/details/muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal; edition: archive.org scan "Muhurta Prakasha or Chaturthi Lal Prakash"; imprint/date U (not title-page collated); Prakarana 5, vv.144-152, pdf 92-93 (printed 78 inferred ; research file `travel.md#travel-091`

#### Narada Purana (Purvabhaga 1.56, jyotisha)

* **TRAVEL-060** — Not formalized / not computable yet; factor `tara_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Excluding the 7th, 5th, 3rd and 1st (tara) — reading Interp.  
  Quote: “asaptapañcatryādyeṣu”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.623; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `travel.md#travel-060`
* **TRAVEL-062** — Reading unresolved; factor `disha_shool`; witness typed witness.  
  Why: not computable: TEXT_READING_UNCERTAIN (disha_shool).  
  Text: Nakshatra-shula: Jyeshtha, Purva Bhadrapada, Rohini, Uttara Phalguni are shula in the directions counted from east (east, south, west, north respectively — order Interp.); Anuradha, Hasta, Pushya, Ashvini "all-door" stars; 7-star direction groups from Krittika; parigha crossing (626) — decoding Interp.  
  Quote: “śūlāni sarvadvārāṇi mitrārkejyāśvabhāni ca”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.625–626; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `travel.md#travel-062`
* **TRAVEL-063** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Lalata (planet on the forehead of the direction): Sun in lagna for east, Venus 11/12 for SE, Mars 10th for south, Rahu 8/9 SW, Saturn 7th west, Moon 5/6 NW, Mercury 4th north, Jupiter 2/3 NE; avoid lalata.  
  Quote: “lalāṭaṃ tu parityajya jīvitecchurvrajennaraḥ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.628–632; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `travel.md#travel-063`
* **TRAVEL-064** — Partial (a list, span, class or table is missing); factor `ayana`; witness typed witness.  
  Why: not computable: ayana-direction rule not formalized (Moon ayana not defined).  
  Text: The ayana of Sun and Moon favourable to the direction is auspicious; if absent, travel by day (Sun) or night (Moon) accordingly.  
  Quote: “ravīndvayanayoryātamanukūlaṃ śubhapradam”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.634; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `travel.md#travel-064`
* **TRAVEL-065** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: Venus setting: orb not stated in corpus.  
  Text: Venus set — failure; pratishukra (Venus facing) — defeat, not removable by other planets.  
  Quote: “mūḍhe śukre kāryahāniḥ pratiśukre parājayaḥ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.635; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `travel.md#travel-065`
* **TRAVEL-066** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Pratishukra does not apply to the five gotras Vasishtha, Kashyapa, Atri, Bharadvaja, Gautama; nor within one village, at marriage, famine, royal conflict, disturbance of Brahmins or king.  
  Quote: “ekagrāme vivāhe ca durbhikṣe rājavigrahe”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.636–637; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `travel.md#travel-066`
* **TRAVEL-070** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Vijaya: the tenth of the bright fortnight in Ashvina (Ishe) — travellers get victory, or a treaty, not defeat.  
  Quote: “vijayastatra yātṝṇāṃ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.675–676; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `travel.md#travel-070`
* **TRAVEL-071** — Not formalized / not computable yet; factor `masa`; witness typed witness.  
  Why: not computable: single festival day (Vijaya day).  
  Text: Vijaya day is Ashvina (Isha) Shukla 10 (reading "balakṣaya-pakṣa" as bright fortnight is Interp.).  
  Quote: “daśamīmāsīṣe vijayābhidhā”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.675; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `travel.md#travel-071`
* **TRAVEL-072** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: PRECEDENCE stated (NP-local): mental resolve (manodaya) is principal over nimitta and shakuna.  
  Quote: “nimittaśakunādibhyaḥ pradhānaṃ hi manodayaḥ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.676–677; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `travel.md#travel-072`
* **TRAVEL-073** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Do not travel while a festival, upanayana, marriage, installation or impurity (death/birth) is unfinished.  
  Quote: “asamāpte na kurvīta yātrāṃ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.677–678; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `travel.md#travel-073`
* **TRAVEL-074** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Before setting out the king eats foods prescribed by direction (679–680), weekday (681–682) and star (682–684).  
  Quote: “prāgādikramaśo bhuktvā yāti rājā jayatyarīn”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.679–684; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `travel.md#travel-074`
* **TRAVEL-075** — Filed as not a timing rule (re-check); factor `deity`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Offer sesame into fire and worship the lord of the direction (Indra, Agni, Yama, Nirrti, Varuna, Vayu, Kubera, Ishana: 686–694) before departure.  
  Quote: “hutvā pūjayeta digīśvaram”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.685; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `travel.md#travel-075`
* **TRAVEL-076** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: On untimely lightning, thunder, rain and the three kinds of portents, the king should not travel for seven nights.  
  Quote: “utpāteṣu trividheṣu saptarātraṃ tu na vrajet”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.697–698; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `travel.md#travel-076`
* **TRAVEL-077** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: On a first adverse omen remember the chosen deity; on a second, worship Brahmins and return.  
  Quote: “kṛtvā pūjāṃ nivartayet”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.710; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `travel.md#travel-077`
* **TRAVEL-079** — Partial (a list, span, class or table is missing); factor `time_of_day`; witness typed witness.  
  Why: not computable: substitution rule (muhurta deity table) not extracted.  
  Text: Acts prescribed for a nakshatra may also be done in the muhurta whose deity is that nakshatra's deity — e.g. travel (substitution rule).  
  Quote: “taddaivatye muhūrte 'pi kāryaṃ yātrādikaṃ sadā”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.229; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `travel.md#travel-079`

#### Sankhayana Grhyasutra

* **TRAVEL-056** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Sankhayana: one without the srauta fires, about to travel, looks at the house (gṛhān samīkṣate).  
  Quote: “anāhita.agniḥ.pravatsyan.gṛhān.samīkṣate”  
  Location: Sankhayana Grhyasutra ŚGS_3.6.1; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm; edition: GRETIL typed e-text, from H. Oldenberg, Indische Studien XV; GRETIL labels (labels follow the sutra in the e-text); research file `travel.md#travel-056`

#### Unidentified travel compilation vv

* **TRAVEL-008-P3C01** — Reading unresolved; factor `other_doshas`; witness unverified.  
  Why: not computable: TEXT_READING_UNCERTAIN (other_doshas).  
  Text: Yogini directions: 1/9 E, 2/10 N, 3/11 SE, 4/12 SW, 5/13 S, 6/14 W, 7/full NW, 8/new NE; secondary witness attribution retained.  
  Quote: “रिपोर्ज यार्थिनां याने योगिनी दक्षिणे शुभा । व्यवहारार्थिनां याने वामे शस्ता समीरिता ॥३४॥”  
  Location: Unidentified travel compilation vv27–34 (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130617044118/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#travel-008-p3c01`
* **TRAVEL-008-P3C02** — Reading unresolved; factor `apavada`; witness unverified.  
  Why: not computable: TEXT_READING_UNCERTAIN (apavada).  
  Text: Ordinary civil travel: yogini left/behind favourable; front/right prohibited.  
  Quote: “रिपोर्ज यार्थिनां याने योगिनी दक्षिणे शुभा । व्यवहारार्थिनां याने वामे शस्ता समीरिता ॥३४॥”  
  Location: Unidentified travel compilation vv27–34 (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130617044118/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#travel-008-p3c02`
* **TRAVEL-008-P3C03** — Reading unresolved; factor `apavada`; witness unverified.  
  Why: not computable: TEXT_READING_UNCERTAIN (apavada).  
  Text: Enemy-conquest travel permits yogini on right; do not apply to ordinary travel.  
  Quote: “रिपोर्ज यार्थिनां याने योगिनी दक्षिणे शुभा । व्यवहारार्थिनां याने वामे शस्ता समीरिता ॥३४॥”  
  Location: Unidentified travel compilation vv27–34 (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130617044118/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `travel.md#travel-008-p3c03`

#### Valmiki Ramayana

* **TRAVEL-089** — Filed as not a timing rule (re-check); factor `time_of_day`; witness typed witness.  
  Why: not a gating rule: narrative attestation, not a rule.  
  Text: Rama: departure (prayana) in this very muhurta — the Vijaya muhurta has come, the Sun is at midday.  
  Quote: “yukto muhūrto vijayaḥ prāpto madhyaṃ divākaraḥ”  
  Location: Valmiki Ramayana R_6,004.003; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_rAmAyaNa.htm; edition: GRETIL e-text (data entry Muneo Tokunaga; GRETIL source field blank — edition U), labels R_k,sss.vvv; research file `travel.md#travel-089`
* **TRAVEL-090** — Filed as not a timing rule (re-check); factor `nakshatra`; witness typed witness.  
  Why: not a gating rule: narrative attestation, not a rule.  
  Text: Today is Uttara Phalguni; tomorrow (the Moon) joins Hasta — let us set out.  
  Quote: “uttarā phalgunī hy adya śvas tu hastena yokṣyate”  
  Location: Valmiki Ramayana R_6,004.004; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_rAmAyaNa.htm; edition: GRETIL e-text (data entry Muneo Tokunaga; GRETIL source field blank — edition U), labels R_k,sss.vvv; research file `travel.md#travel-090`

#### Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)

* **TRAVEL-011** — Filed as not a timing rule (re-check); factor `tara_bala`; witness visually checked scan.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: VVS 27.5: the birth star ("जन्मधिष्ण्यम्") is auspicious for chaula, annaprashana, vratabandha and coronation, "शुभं त्वनिष्टं सततं विवाहसीमन्तयात्रादिषु मंगलेषु" — but always inauspicious (अनिष्टं) in marriage, simanta, travel and similar auspicious acts; preserve named scope.  
  Quote: “शुभं त्वनिष्टं सततं विवाहसीमन्तयात्रादिषु मंगलेषु।।५।।”  
  Location: VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42; https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina; edition: VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; research file `travel.md#travel-011`

#### Vidyamadhaviya (Vidyamadhava)

* **TRAVEL-099** — Partial (a list, span, class or table is missing); factor `bhadra`; witness visually checked scan.  
  Why: not computable: vishti order not defined.  
  Text: Guru (quoted): vishti (bhadra) arriving in regular order is always to be avoided; vishti arriving out of order is auspicious everywhere.  
  Quote: “विष्टिस्तु सर्वदा वर्ज्या क्रमेणैवागता तु या”  
  Location: Vidyamadhaviya (Vidyamadhava) vol.III comm. (p.66, n83); https://archive.org/details/in.ernet.dli.2015.485553; edition: DLI scan 2015.485553, vol. III, Muhurtadipika commentary layer; research file `travel.md#travel-099`
* **TRAVEL-100** — Partial (a list, span, class or table is missing); factor `chandra_vasa`; witness visually checked scan.  
  Why: not computable: UNDEFINED_EVALUATIVE_TERM (chandra_vasa).  
  Text: Narapati (quoted): the direction in which the Moon stands by sign is the rashi-chandra; a Moon on the left or in front gives victory at the start of travel.  
  Quote: “वामसम्मुखगश्चन्द्रो यात्रादौ विजयप्रदः”  
  Location: Vidyamadhaviya (Vidyamadhava) vol.III comm. (p.75, n92); https://archive.org/details/in.ernet.dli.2015.485553; edition: DLI scan 2015.485553, vol. III, Muhurtadipika commentary layer; research file `travel.md#travel-100`
* **TRAVEL-101** — Partial (a list, span, class or table is missing); factor `gulika`; witness visually checked scan.  
  Why: not computable: UNDEFINED_CLASS_IN_SOURCE (gulika).  
  Text: Root (as printed): do not travel toward the direction where gulika, Saturn (arkaja) and vishti stand; behind they are auspicious. Commentary: gulika = kala, the half-prahara portion ruled by Saturn moving round the directions. TEXT-TIED to travel (direction rule); retained under the user's Nov-12 decision; not the modern clock-table "gulika kaal".  
  Quote: “यस्यां दिशि स्थिता नित्या गुळिकार्कजविष्टयः । न तां प्रति दिशं यायात् पृष्ठगास्ते शुभप्रदाः”  
  Location: Vidyamadhaviya (Vidyamadhava) vol.III (p.75, n92); https://archive.org/details/in.ernet.dli.2015.485553; edition: DLI scan 2015.485553, vol. III (ch.11-15), IA date 1926, with Muhurtadipika; series/editor not read from title page; research file `travel.md#travel-101`
* **TRAVEL-102** — Not formalized / not computable yet; factor `gulika`; witness visually checked scan.  
  Why: not computable: DEFINITION_INCOMPLETE (gulika).  
  Text: Commentary (quoting Sangramavijaya): where Saturn's son stands is the "kala" called gulika, ruling a half-prahara, counted round the directions.  
  Quote: “यत्रास्ते सूर्यसुतः तत्रासौ कालसंज्ञितो गुळिकः”  
  Location: Vidyamadhaviya (Vidyamadhava) vol.III comm. (p.76, n93); https://archive.org/details/in.ernet.dli.2015.485553; edition: DLI scan 2015.485553, vol. III, Muhurtadipika commentary layer; research file `travel.md#travel-102`
* **TRAVEL-103** — Partial (a list, span, class or table is missing); factor `bhadra`; witness visually checked scan.  
  Why: not computable: vishti direction not defined.  
  Text: Unnamed quote: vishti in front or on the left is to be avoided in travel and battle.  
  Quote: “सम्मुखी वामगा वर्ज्या यात्रायां समरे तथा”  
  Location: Vidyamadhaviya (Vidyamadhava) vol.III comm. (p.77, n94); https://archive.org/details/in.ernet.dli.2015.485553; edition: DLI scan 2015.485553, vol. III, Muhurtadipika commentary layer; research file `travel.md#travel-103`

#### Vishvakarma Prakasha (ch.10 Grihapravesha)

* **TRAVEL-092** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: exemption note (asta not computed).  
  Text: Daily/routine travel (nityayana): Jupiter/Venus combustion is not considered (same verse). Scope of nityayana undefined.  
  Quote: “नित्ययाने गृहे जीर्णे प्राशने परिधानके”  
  Location: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.28; https://www.transliteral.org/pages/z100409053001/view; edition: TransLiteral typed Sanskrit with Hindi translation (shloka 21-40); print edition/imprint U; verse numbers as in e-text; research file `travel.md#travel-092`

### upakarma

#### Kalaprakasika

* **UPAKARMA-001** — Not formalized / not computable yet; factor `masa`; witness visually checked scan.  
  Why: not computable: source index.  
  Text: Chapter IX printed57–60/PDF87–90 visually read in pass3. This retained ID is a SOURCE INDEX, not an election condition; extracted individual prescriptions are new pass3 records.  
  Quote: “Yajur-Vedis should perform Upakarma on the Full-Moon day, succeeding the New-Moon of the month of Ashada”  
  Location: Kalaprakasika, N. P. Subramonia Iyer translation, IX pp.57–60 (U or unnumbered section — retain literal citation); https://archive.org/details/Kalaprakashika; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `upakarma.md#upakarma-001`
* **UPAKARMA-007** — Not formalized / not computable yet; factor `eclipses`; witness visually checked scan.  
  Why: not computable: eclipse not modelled.  
  Text: Initial chapter rule prohibits eclipse coincidence.  
  Quote: “Eclipse and Surya Sankaranthi”  
  Location: Kalaprakasika IX printed p57; PDF p87; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-007`
* **UPAKARMA-008** — Not formalized / not computable yet; factor `other_doshas`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Initial chapter rule prohibits solar-ingress coincidence.  
  Quote: “should not synchronise”  
  Location: Kalaprakasika IX printed p57; PDF p87; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-008`
* **UPAKARMA-011** — Not formalized / not computable yet; factor `eclipses`; witness visually checked scan.  
  Why: not computable: eclipse not modelled.  
  Text: General rule rejects eclipse day.  
  Quote: “on the day of (1) eclipse”  
  Location: Kalaprakasika IX printed p58; PDF p88; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-011`
* **UPAKARMA-012** — Not formalized / not computable yet; factor `other_doshas`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: General rule rejects king’s death day or invasion.  
  Quote: “King's death”  
  Location: Kalaprakasika IX printed p58; PDF p88; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-012`
* **UPAKARMA-013** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness visually checked scan.  
  Why: not computable: Veda-lord combustion: orb not stated in corpus.  
  Text: No rite when the planetary lord of one’s Veda is moudhya; not equivalent to always testing both Jupiter and Venus.  
  Quote: “Lord of your Veda”  
  Location: Kalaprakasika IX printed p58; PDF p88; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-013`
* **UPAKARMA-014** — Not formalized / not computable yet; factor `apavada`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Choose less-defective of Shravana/Proshthapada.  
  Quote: “less number of adverse elements”  
  Location: Kalaprakasika IX printed p58; PDF p88; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-014`
* **UPAKARMA-015** — Not formalized / not computable yet; factor `apavada`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: If Ashadha/Shravana/Proshthapada all defective, choose Shravana.  
  Quote: “should be done in the month of Sravana”  
  Location: Kalaprakasika IX printed p58; PDF p88; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-015`
* **UPAKARMA-016** — Not formalized / not computable yet; factor `regional`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: South of printed river-name Nirbadha: Sun Cancer; river identity/geographic mapping UNVERIFIED.  
  Quote: “south of the river Nirbadha”  
  Location: Kalaprakasika IX printed p58; PDF p88; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-016`
* **UPAKARMA-017** — Not formalized / not computable yet; factor `regional`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: Other side of printed river-name Nirbadha: Sun Leo; do not silently geocode as Narmada.  
  Quote: “on the other side of her”  
  Location: Kalaprakasika IX printed p58; PDF p88; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-017`
* **UPAKARMA-018** — Not formalized / not computable yet; factor `apavada`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Eclipse/ingress BEFORE midnight blocks that day; AFTER midnight does not, in this source’s own rule.  
  Quote: “after midnight does not matter”  
  Location: Kalaprakasika IX printed p58; PDF p88; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-018`
* **UPAKARMA-021** — Partial (a list, span, class or table is missing); factor `nakshatra`; witness visually checked scan.  
  Why: not computable: day-span conjunction not formalized.  
  Text: Day spanning BOTH Uttara Ashadha and Shravana is adverse in this passage.  
  Quote: “two asterisms”  
  Location: Kalaprakasika IX printed p59; PDF p89; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-021`
* **UPAKARMA-023** — Filed as not a timing rule (re-check); factor `procedure`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Annual sacred-thread renewal on Upakarma day.  
  Quote: “sacred thread”  
  Location: Kalaprakasika IX printed p59; PDF p89; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-023`
* **UPAKARMA-024** — Filed as not a timing rule (re-check); factor `sequence`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Prescribed eclipse prayashcitta homa/mantras precede Upakarma; historical ritual, not protection from physical eclipse effects.  
  Quote: “before commencing Upakarma”  
  Location: Kalaprakasika IX printed p59; PDF p89; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-024`
* **UPAKARMA-025** — Not formalized / not computable yet; factor `apavada`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: If full Moon ends/pratipada begins 12 ghatikas after sunrise, Upakarma and Gayatri homa same day. The printed boundary equality is retained, not silently changed to >=.  
  Quote: “12 ghatikas after sunrise”  
  Location: Kalaprakasika IX printed p59; PDF p89; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-025`
* **UPAKARMA-026** — Not formalized / not computable yet; factor `apavada`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: If that transition occurs BEFORE12 ghatikas after sunrise, Upakarma that day and Gayatri homa next day.  
  Quote: “before the Sanghava Kala”  
  Location: Kalaprakasika IX printed p59; PDF p89; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-026`
* **UPAKARMA-029** — Not formalized / not computable yet; factor `eclipses`; witness visually checked scan.  
  Why: not computable: permission despite eclipse (eclipse not modelled).  
  Text: Source ALSO permits Shravana full Moon despite eclipse/ingress because Vedic study is essential. Preserve against prohibitions on57/58/60.  
  Quote: “the recitation of the Vedas, being the essential”  
  Location: Kalaprakasika IX printed p60; PDF p90; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-029`
* **UPAKARMA-030** — Not formalized / not computable yet; factor `guru_shukra_asta`; witness visually checked scan.  
  Why: not computable: combustion not computed.  
  Text: One of Jupiter/Venus combust allowed in this clause.  
  Quote: “Jupiter or Venus is combust”  
  Location: Kalaprakasika IX printed p60; PDF p90; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-030`
* **UPAKARMA-031** — Not formalized / not computable yet; factor `guru_shukra_asta`; witness visually checked scan.  
  Why: not computable: combustion not computed.  
  Text: Both Jupiter/Venus combust: postpone.  
  Quote: “If both the planets be combust”  
  Location: Kalaprakasika IX printed p60; PDF p90; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-031`
* **UPAKARMA-032** — Filed as not a timing rule (re-check); factor `sequence`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: If one planet exalted/own/friendly and other combust, propitiate combust planet BEFORE rite; Brhaspati attribution in KP, not separately verified original.  
  Quote: “prior to Upakarma”  
  Location: Kalaprakasika IX printed p60; PDF p90; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-032`
* **UPAKARMA-033** — Not formalized / not computable yet; factor `eclipses`; witness visually checked scan.  
  Why: not computable: eclipse not modelled.  
  Text: Same page again rejects eclipses; internal contradiction remains unresolved.  
  Quote: “Eclipses, Rajya-Kshayam”  
  Location: Kalaprakasika IX printed p60; PDF p90; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-033`
* **UPAKARMA-034** — Not formalized / not computable yet; factor `other_doshas`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Reject Andha-Pournami, defined as lunar eclipse at twilight OR both Jupiter/Venus combust; do not reduce to ordinary full Moon.  
  Quote: “lunar eclipse at twilight time”  
  Location: Kalaprakasika IX printed p60; PDF p90; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-034`
* **UPAKARMA-035** — Not formalized / not computable yet; factor `eclipses`; witness visually checked scan.  
  Why: not computable: eclipse not modelled.  
  Text: Lunar eclipse continuing beyond dawn: do not perform Upakarma on ensuing day.  
  Quote: “does not terminate before dawn”  
  Location: Kalaprakasika IX printed p60; PDF p90; https://archive.org/details/Kalaprakashika; edition: N.P.Subramonia Iyer English translation, existing downloaded witness; imprint details remain as pass1 source list; research file `upakarma.md#upakarma-035`

### upanayana

#### Asvalayana Grhyasutra

* **UPANAYANA-012** — Filed as not a timing rule (re-check); factor `nakshatra`; witness typed witness.  
  Why: not a gating rule: no star list.  
  Text: An auspicious star required, but this sutra gives no exhaustive named-star list.  
  Quote: “kalyāṇe.nakṣatre”  
  Location: Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; research file `upanayana.md#upanayana-012`
* **UPANAYANA-013** — Not formalized / not computable yet; factor `age`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (age).  
  Text: Brahmana eighth year, with conception-eighth alternative; birth/conception anchors remain explicit. Historical social scope not normative.  
  Quote: “garbha.aṣṭame.vā.”  
  Location: Asvalayana Grhyasutra1.19.1–2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; research file `upanayana.md#upanayana-013`
* **UPANAYANA-014** — Filed as not a timing rule (re-check); factor `ritual_location`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Teacher stands north of the fire facing east.  
  Quote: “uttarato.agneḥ.prān.mukha.ācāryo”  
  Location: Asvalayana Grhyasutra1.20.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; research file `upanayana.md#upanayana-014`
* **UPANAYANA-015** — Filed as not a timing rule (re-check); factor `ritual_location`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Pupil stands east of the fire facing west (paired with teacher position).  
  Quote: “purastāt.pratyan.mukha.itaraḥ.”  
  Location: Asvalayana Grhyasutra1.20.3; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; research file `upanayana.md#upanayana-015`

#### BaudhayanaDharmasutra

* **UPANAYANA-020** — Not formalized / not computable yet; factor `age`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (age).  
  Text: Year count begins at conception; eighth for Brahmana,11thKshatriya,12thVaishya (latter numerical readings are context expansion of next two sutras). Historical social scope retained, not endorsed.  
  Quote: “garbha.ādiḥ saṃkhyā varṣāṇām”  
  Location: BaudhayanaDharmasutra1.2.3.7–9; GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/sutra/baudhd_u.htm; edition: GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions; research file `upanayana.md#upanayana-020`
* **UPANAYANA-022** — Not formalized / not computable yet; factor `ritu`; witness typed witness.  
  Why: not computable: Kshatriya-scoped.  
  Text: Initiation season summer for historically scoped Kshatriya, according to sequential mapping in the sutra.  
  Quote: “vasanto grīṣmaḥ śarad”  
  Location: BaudhayanaDharmasutra1.2.3.10; GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/sutra/baudhd_u.htm; edition: GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions; research file `upanayana.md#upanayana-022`
* **UPANAYANA-023** — Not formalized / not computable yet; factor `ritu`; witness typed witness.  
  Why: not computable: Vaishya-scoped.  
  Text: Initiation season autumn for historically scoped Vaishya, according to sequential mapping in the sutra.  
  Quote: “vasanto grīṣmaḥ śarad”  
  Location: BaudhayanaDharmasutra1.2.3.10; GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/sutra/baudhd_u.htm; edition: GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions; research file `upanayana.md#upanayana-023`

#### Manusmrti

* **UPANAYANA-017** — Not formalized / not computable yet; factor `age`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (age).  
  Text: Brahmana eighth year from conception; historical social scope, not current inclusion policy.  
  Quote: “garbhāṣṭame 'bde”  
  Location: Manusmrti2.36; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992); https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_manusmRti.htm; edition: GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992); research file `upanayana.md#upanayana-017`
* **UPANAYANA-018** — Not formalized / not computable yet; factor `age`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (age).  
  Text: Kshatriya eleventh year from conception, historical scope.  
  Quote: “garbhād ekādaśe rājño”  
  Location: Manusmrti2.36; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992); https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_manusmRti.htm; edition: GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992); research file `upanayana.md#upanayana-018`
* **UPANAYANA-019** — Not formalized / not computable yet; factor `age`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (age).  
  Text: Vaishya twelfth year from conception, historical scope.  
  Quote: “garbhāt tu dvādaśe viśaḥ”  
  Location: Manusmrti2.36; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992); https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_manusmRti.htm; edition: GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992); research file `upanayana.md#upanayana-019`

#### Muhurta Chintamani

* **UPANAYANA-006** — Reading unresolved; factor `tara_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Birth star/month/lagna expressly favourable for specified first-born Brahmana case; other categories not first-born in 5.45.  
  Quote: “जन्मर्क्षमासलग्नादौ व्रते विद्याधिको व्रती आद्यगर्भेऽपि विप्राणां क्षत्रादीनामनादिमे ४५”  
  Location: MC 5.45; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `upanayana.md#upanayana-006`
* **UPANAYANA-007** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Anadhyaya/utpata arising after brahmaudana preparation / commencement can continue after shanti.  
  Quote: “प्राग्ब्रह्मौदनपाकाद् व्रतबन्धानन्तरं यदि चेत् उत्पातानध्ययनोत्पत्तावपि शान्!तिपूर्वकं तत्स्यात् ५६”  
  Location: MC 5.56; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `upanayana.md#upanayana-007`
* **UPANAYANA-003-P3C04** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Anadhyaya prohibited in MC 5.48.  
  Quote: “क्षिप्रध्रुवाहिचरमूलमृदुत्रिपूर्वारौद्रेऽर्कविद्गुरुसितेन्दुदिने व्रतं सत् द्वित्रीषुरुद्ररविदिक्प्रमिते तिथौ च कृष्णादिमत्रिलवकेऽपि न चापराह्णे ४०”  
  Location: MC 5.40,48; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `upanayana.md#upanayana-003-p3c04`
* **UPANAYANA-005-P3C01** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Benefics not in 6/8/12.  
  Quote: “व्रतबन्धेऽष्टषड्रिष्फवर्जिताः शोभनाः शुभाः त्रिषडाये खलाः पूर्णो गोकर्कस्थो विधुस्तनौ ४२”  
  Location: MC 5.41–47; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `upanayana.md#upanayana-005-p3c01`
* **UPANAYANA-005-P3C02** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Malefics in 3/6/11.  
  Quote: “व्रतबन्धेऽष्टषड्रिष्फवर्जिताः शोभनाः शुभाः त्रिषडाये खलाः पूर्णो गोकर्कस्थो विधुस्तनौ ४२”  
  Location: MC 5.41–47; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `upanayana.md#upanayana-005-p3c02`
* **UPANAYANA-005-P3C03** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Venus/Moon not in house 12.  
  Quote: “कवीज्यचन्द्रलग्नपा रिपौ मृतौ व्रतेऽधमाः व्ययेऽब्जभार्गवौ तथा तनौ मृतौ सुते खलाः ४१”  
  Location: MC 5.41–47; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `upanayana.md#upanayana-005-p3c03`
* **UPANAYANA-005-P3C04** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Malefics not in 1/5/8.  
  Quote: “कवीज्यचन्द्रलग्नपा रिपौ मृतौ व्रतेऽधमाः व्ययेऽब्जभार्गवौ तथा तनौ मृतौ सुते खलाः ४१”  
  Location: MC 5.41–47; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `upanayana.md#upanayana-005-p3c04`
* **UPANAYANA-005-P3C05** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Full Moon in Taurus/Cancer lagna permitted in this scoped clause.  
  Quote: “व्रतबन्धेऽष्टषड्रिष्फवर्जिताः शोभनाः शुभाः त्रिषडाये खलाः पूर्णो गोकर्कस्थो विधुस्तनौ ४२”  
  Location: MC 5.41–47; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `upanayana.md#upanayana-005-p3c05`
* **UPANAYANA-005-P3C06** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Jupiter dignity exception for placement in 4/8/12 from natal Moon; retain original scope.  
  Quote: “स्वोच्चे स्वभे स्वमैत्रे वा स्वांशे वर्गोत्तमे गुरुः रिष्फाष्टतुर्यगोऽपीष्टो नीचारिस्थः शुभोऽप्यसन् ४७”  
  Location: MC 5.41–47; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `upanayana.md#upanayana-005-p3c06`

#### Muhurta Ganapati

* **UPANAYANA-032** — Reading unresolved; factor `paksha`; witness typed witness.  
  Why: not computable: unresolved tension within witness.  
  Text: Verse106 prohibits Krishna, in tension with96/98; unresolved.  
  Quote: “कृष्णपक्षे”  
  Location: Muhurta Ganapati 14.106; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14?page=2; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `upanayana.md#upanayana-032`
* **UPANAYANA-035** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Chaitra with Sun Pisces permits rite even with weak Jupiter.  
  Quote: “विबलेपि गुरौ”  
  Location: Muhurta Ganapati 14.115; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14?page=2; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `upanayana.md#upanayana-035`

#### Narada Samhita (Jyotisha)

* **UPANAYANA-036** — Not formalized / not computable yet; factor `apavada`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Weak Jupiter can be made favourable through shanti in the stated-year case; not a blanket cancellation of every combustion restriction.  
  Quote: “शान्त्या जीवो बलप्रदः”  
  Location: Narada Samhita (Jyotisha) 24.3; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `upanayana.md#upanayana-036`
* **UPANAYANA-037** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness visually checked scan.  
  Why: not computable: Jupiter/Venus visibility: orb not stated in corpus.  
  Text: Jupiter/Venus visible in main upanayana prescription.  
  Quote: “दृश्यमाने गुरौ शुक्रे”  
  Location: Narada Samhita (Jyotisha) 24.4; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `upanayana.md#upanayana-037`
* **UPANAYANA-039** — Not formalized / not computable yet; factor `tara_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Birth star explicitly favourable for chaula/pattabandha/annaprashana/upanayana; this record indexes only the named activity. Other rites adverse in same verse, not a universal janma-tara allowance.  
  Quote: “शुभदं जन्मनक्षत्र”  
  Location: Narada Samhita (Jyotisha) 22.4; printed126/PDF136; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `upanayana.md#upanayana-039`
* **UPANAYANA-041** — Partial (a list, span, class or table is missing); factor `abhijit`; witness visually checked scan.  
  Why: not computable: Abhijit/godhuli spans not stated.  
  Text: Abhijit and godhulika are expressly said auspicious for marriage AND maunjibandhana in29.144. They are named windows, not a duration algorithm. Direct scan evidence; retain conflict with modern blanket bans.  
  Location: Narada Samhita (Jyotisha) 29.144; printed181/PDF191; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `upanayana.md#upanayana-041`
* **UPANAYANA-042** — Not formalized / not computable yet; factor `regional`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: Godhulika especially praised for Prachya and Kalinga; Abhijit praised in all countries. Ancient territory names are not silently mapped to present-day North/South presets.  
  Location: Narada Samhita (Jyotisha) 29.145; printed181/PDF191; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `upanayana.md#upanayana-042`
* **UPANAYANA-048** — Not formalized / not computable yet; factor `tara_bala`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Birth star said auspicious for upanayana in this text; other election sources may differ.  
  Location: Narada Samhita (Jyotisha) 24.11; printed131/PDF141; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `upanayana.md#upanayana-048`
* **UPANAYANA-049** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Eighth house clear in the prescribed lagna.  
  Location: Narada Samhita (Jyotisha) 24.12; printed131/PDF141; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `upanayana.md#upanayana-049`

#### Sankhayana Grhyasutra

* **UPANAYANA-016** — Filed as not a timing rule (re-check); factor `ritual_location`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: These five rites performed outside the hall/house (bahih-salayam); no automatic application to unnamed rites.  
  Quote: “pañcasu.bahiḥ.śālāyām.”  
  Location: Sankhayana Grhyasutra1.5.2; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9); https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm; edition: H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9); research file `upanayana.md#upanayana-016`

#### Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)

* **UPANAYANA-024** — Filed as not a timing rule (re-check); factor `tara_bala`; witness visually checked scan.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Birth star favourable in the four explicitly named rites (annabhukti/chaula/vratabandha/coronation).  
  Quote: “शुभं”  
  Location: VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42; https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina; edition: VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; research file `upanayana.md#upanayana-024`

### upaveshana

#### Muhurta Chintamani

* **UPAVESHANA-001-P3C02** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Worship Earth/Varaha before seating child.  
  Quote: “पृथ्वीं वराहमभिपूज्य कुजे विशुद्धे ऽरिक्ते तिथौ व्रजति पञ्चममासि बालम् बद्धा शुभेऽह्नि काटसूत्रमथ ध्रुवेन्दु ज्येष्ठर्क्षमैत्रलघुभैरुपवेशयेत्कौ २१”  
  Location: MC 5.21; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `upaveshana.md#upaveshana-001-p3c02`
* **UPAVESHANA-001-P3C03** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Mars favourable.  
  Quote: “पृथ्वीं वराहमभिपूज्य कुजे विशुद्धे ऽरिक्ते तिथौ व्रजति पञ्चममासि बालम् बद्धा शुभेऽह्नि काटसूत्रमथ ध्रुवेन्दु ज्येष्ठर्क्षमैत्रलघुभैरुपवेशयेत्कौ २१”  
  Location: MC 5.21; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `upaveshana.md#upaveshana-001-p3c03`

#### Muhurta Ganapati

* **UPAVESHANA-003** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Mars pure for seating rite.  
  Quote: “कुजे शुद्धे”  
  Location: Muhurta Ganapati 14.59; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `upaveshana.md#upaveshana-003`
* **UPAVESHANA-004** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Worship Varaha and Earth before seating child.  
  Quote: “वाराहं धरणीं”  
  Location: Muhurta Ganapati 14.59; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `upaveshana.md#upaveshana-004`

### vastu_shanti

#### Apastamba Grhyasutra

* **VASTU_SHANTI-004** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: House/site sprinkled three times clockwise in this house-establishment rite; not a lunar election.  
  Quote: “triḥ pradakṣiṇamantarato 'gāraṃ niveśanaṃ vā pariṣicya”  
  Location: Apastamba Grhyasutra17.13; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm; edition: GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries; research file `vastu_shanti.md#vastu_shanti-004`

#### Kamika Agama, Purva

* **VASTU_SHANTI-007** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: After punyaha proclamation perform Vastu homa in installation sequence; not a universal house-entry rule.  
  Quote: “वास्तुहोमं तु कारयेत्”  
  Location: Kamika Agama, Purva 68/70.62; https://vishvasa.github.io/AgamaH_shaivaH/sampradAyaH/28-Agama-sampradAyaH/AgamaH/28/kAmikAgamaH/1/68_pratimApratiShThAvidhiH/; edition: Vishvasa typed witness, printed pages 190–193 markers; imprint U. Header/colophon calls patala68; internal verses numbered70.x; BOTH retained; research file `vastu_shanti.md#vastu_shanti-007`

#### Muhurta Chintamani

* **VASTU_SHANTI-002-P3C01** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Benefics in1/2/3/4/5/7/9/10/11.  
  Quote: “मृदु ध्रुवक्षिप्रचरेषु मूलभे वास्त्वर्चनं भूतबलिं च कारयेत् त्रिकोणकेन्द्रायधनत्रिगैः शुभैर्लग्ने त्रिषष्ठायगतैश्च पापकैः ३”  
  Location: MC 13.3; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vastu_shanti.md#vastu_shanti-002-p3c01`
* **VASTU_SHANTI-002-P3C02** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Malefics in3/6/11.  
  Quote: “मृदु ध्रुवक्षिप्रचरेषु मूलभे वास्त्वर्चनं भूतबलिं च कारयेत् त्रिकोणकेन्द्रायधनत्रिगैः शुभैर्लग्ने त्रिषष्ठायगतैश्च पापकैः ३”  
  Location: MC 13.3; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vastu_shanti.md#vastu_shanti-002-p3c02`

#### Muhurta Ganapati

* **VASTU_SHANTI-006** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Bali offering precedes Vastu worship in this prescription.  
  Quote: “बलिदानपुरःसरम्”  
  Location: Muhurta Ganapati 22.27; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `vastu_shanti.md#vastu_shanti-006`

#### Nirnayasindhu

* **VASTU_SHANTI-003** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Matsya quoted: vastu-shamana before renovation,garden,house-entry,new-prasada,building transformation,door transformation. Separate ritual prerequisite, not new-day filter.  
  Quote: “जीर्णोद्धारेतथोद्यानेतथा गृहनिवेशने नवप्रासादभवनेप्रासादपरिवर्तने द्वाराभिवर्तनेतद्वत्”  
  Location: Nirnayasindhu III purvardha, Matsya quote (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130731000521/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vastu_shanti.md#vastu_shanti-003`

### vedarambha

#### Muhurta Chintamani

* **VEDARAMBHA-001** — Reading unresolved; factor `nakshatra`; witness typed witness.  
  Why: not computable: Veda-specific cryptogram lists unresolved.  
  Text: Veda-specific lists in5.57 (not one universal study list); broader study5.38; exact cryptogram expansions U.  
  Quote: “वेदक्रमाच्छशिशिवाहिकरत्रिमूलपूर्वासु पौष्णकरमैत्रमृगादितीज्ये ध्रौवेषु चाश्विवसुपुष्यकरोत्तरेशकर्णे मृगान्त्यलघुमैत्रधनादितौ सत् ५७”  
  Location: MC 5.38,54–57; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vedarambha.md#vedarambha-001`

### vidyarambha

#### Muhurta Chintamani

* **VIDYARAMBHA-001-P3C03** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Worship Ganesh/Vishnu/Sarasvati/Lakshmi before the learning rite; prerequisite list, not separate elections.  
  Quote: “गणेशविष्णुवाग्रमाः प्रपूज्य पञ्चमाब्दके तिथौ शिवार्कदिग्द्विषट्शरत्रिके रवावुदक् लघुश्रवोऽनिलान्त्यभादितीशतक्षमित्रभे चरोनसत्तनौ शिशोर्लिपिग्रहः सतां दिने ३७”  
  Location: MC 5.37; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vidyarambha.md#vidyarambha-001-p3c03`

#### Muhurta Ganapati

* **VIDYARAMBHA-009** — Not formalized / not computable yet; factor `age`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (age).  
  Text: Fifth year for starting letters.  
  Quote: “पंचमाब्दे”  
  Location: Muhurta Ganapati 14.88; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-14?page=2; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `vidyarambha.md#vidyarambha-009`

### vivah

#### Agni Purana

* **VIVAH-153** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: Jupiter/Venus setting: orb not stated in corpus.  
  Text: When Jupiter or Venus is set (at marriage) the man or woman dies.  
  Quote: “jīve bhṛgau cāstamite mriyate ca pumān striyā”  
  Location: Agni Purana 121.4cd; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm; edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha r; research file `vivah.md#vivah-153`
* **VIVAH-154** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Marriage not praised when the Sun is in Jupiter's sign or Jupiter in the Sun's sign (Leo) — causes the girl's widowhood.  
  Quote: “gurukṣetragate sūrye sūryakṣetragate gurau”  
  Location: Agni Purana 121.5; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm; edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha r; research file `vivah.md#vivah-154`
* **VIVAH-155** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Jupiter's aticara: three fortnights; retrograde: four months — no vrata or marriage (anchor of the windows not defined).  
  Quote: “vratodvāhau na kurvīta gurorvakrāticārayoḥ”  
  Location: Agni Purana 121.6; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm; edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha r; research file `vivah.md#vivah-155`
* **VIVAH-161** — Partial (a list, span, class or table is missing); factor `time_of_day`; witness typed witness.  
  Why: not computable: sandhya span not stated.  
  Text: Twilight time (sandhyakala) is auspicious (for marriage, in this verse context).  
  Quote: “sandhyākālaḥ śubhāvahaḥ”  
  Location: Agni Purana 121.7cd; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm; edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha r; research file `vivah.md#vivah-161`
* **VIVAH-163** — OCR / witness damaged + unresolved; factor `lagna`; witness typed witness.  
  Why: not computable: reading unresolved.  
  Text: 121.8cd "tule na mithune śasto vivāhaḥ" — either "in Libra and Gemini marriage is praised" or a negation; reading UNRESOLVED (possible e-text corruption of "tulena"?). Do not compute.  
  Quote: “tule na mithune śasto vivāhaḥ parikīrtitaḥ”  
  Location: Agni Purana 121.8cd; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm; edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha r; research file `vivah.md#vivah-163`
* **VIVAH-164** — Partial (a list, span, class or table is missing); factor `nakshatra`; witness typed witness.  
  Why: not computable: viddha (pierced) star not defined.  
  Text: Avoid a pierced (viddha) star in marriage, karnavedha, vrata, pumsavana, annaprashana and first chuda.  
  Quote: “biddharkṣañca vivarjayet”  
  Location: Agni Purana 121.9; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm; edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha r; research file `vivah.md#vivah-164`
* **VIVAH-167** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: Jupiter/Venus setting: orb not stated in corpus.  
  Text: Not when Venus or Jupiter is set; not when the Moon is afflicted by a planet.  
  Quote: “na śukrajīve 'stamite na śaśāṅke grahārdite”  
  Location: Agni Purana 154.14ab; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm; edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha r; research file `vivah.md#vivah-167`
* **VIVAH-170** — Partial (a list, span, class or table is missing); factor `lagna`; witness typed witness.  
  Why: not computable: manusha sign class not enumerated.  
  Text: A "human" (manusha) lagna and navamsha is auspicious (sign classes not enumerated here).  
  Quote: “mānuṣākhyas tathā lagno mānuṣākhyāṃśakaḥ śubhaḥ”  
  Location: Agni Purana 154.16ab; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm; edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha r; research file `vivah.md#vivah-170`
* **VIVAH-171** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Sun, Saturn, Mercury praised in 3/6/10/11/8(?); Mars not in 8th; Venus in the 6th not praised.  
  Quote: “ṣaṣṭhaḥ śukro na śasyate”  
  Location: Agni Purana 154.16cd–18ab; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm; edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha r; research file `vivah.md#vivah-171`
* **VIVAH-172** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: The fourth-day rite (caturthika) is likewise done under the marriage star.  
  Quote: “vaivāhike bhe kartavyā tathaiva ca caturthikā”  
  Location: Agni Purana 154.18cd; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm; edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha r; research file `vivah.md#vivah-172`
* **VIVAH-173** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: On the wedding day a (figure of a) woman made of potter's clay is worshipped at a water body with music etc. (reading of 154.12 Interp.).  
  Quote: “vaivāhike 'hni(1) kurvīta kumbhakāramṛdā śucīṃ”  
  Location: Agni Purana 154.12; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm; edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha r; research file `vivah.md#vivah-173`

#### Apastamba Grhyasutra

* **VIVAH-100** — Not formalized / not computable yet; factor `nakshatra`; witness typed witness.  
  Why: stage outside the activity's main rite: bride_gift_cows_taken, bride_carried_away.  
  Text: Apastamba: cows (the bride-gift) are taken under Magha; the bride is carried away (vyuhyate) under the Phalgunis (cf. RV 10.85.13).  
  Quote: “phalgunībhyāṃ vyūhyate”  
  Location: Apastamba Grhyasutra 1.3.1–2; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/apgs/apgs.htm; edition: TITUS typed e-text, U.C. Pandey ed.; TITUS numbering; no print-page collation; research file `vivah.md#vivah-100`

#### Asvalayana Grhyasutra

* **VIVAH-018** — Filed as not a timing rule (re-check); factor `nakshatra`; witness typed witness.  
  Why: not a gating rule: no star list.  
  Text: An auspicious star required, but this sutra gives no exhaustive named-star list.  
  Quote: “kalyāṇe.nakṣatre”  
  Location: Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; research file `vivah.md#vivah-018`
* **VIVAH-019** — Partial (a list, span, class or table is missing); factor `apavada`; witness typed witness.  
  Why: not computable: UNDEFINED_EVALUATIVE_TERM (apavada).  
  Text: Some authorities allow marriage at all times; retained as a separate authorial alternative, not a cancellation of every later dosha.  
  Quote: “sārvakālam.eke.vivāham.”  
  Location: Asvalayana Grhyasutra1.4.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; research file `vivah.md#vivah-019`
* **VIVAH-020** — Partial (a list, span, class or table is missing); factor `regional`; witness typed witness.  
  Why: not computable: UNDEFINED_EVALUATIVE_TERM (regional).  
  Text: Marriage must take account of high/low local and village customs; no modern state mapping is supplied.  
  Quote: “jana.pada.dharmā.grāma.dharmāś.ca”  
  Location: Asvalayana Grhyasutra1.7.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm; edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; research file `vivah.md#vivah-020`

#### Atharvaveda Samhita (Saunaka)

* **VIVAH-179** — Filed as not a timing rule (re-check); factor `nakshatra`; witness typed witness.  
  Why: not a gating rule: narrative attestation, not a rule.  
  Text: Atharvaveda parallel: cows driven in Magha, (the bride) carried away in the Phalgunis.  
  Quote: “maghāsu hanyante gāvaḥ phalgunīṣu vy uhyate”  
  Location: Atharvaveda Samhita (Saunaka) AVŚ_14,1.13; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/1_sam/avs___u.htm; edition: GRETIL 1_sanskr archive file avs___u.htm (Saunaka recension, unaccented; based on C. Orlandi transliteration, Pisa 1991, collated with Roth–Whitney 1856; input ; research file `vivah.md#vivah-179`

#### Baudhayana Grhyasesasutra

* **VIVAH-109** — Filed as not a timing rule (re-check); factor `eclipses`; witness typed witness.  
  Why: not a gating rule: NON_GATING:REMEDY_NOT_PERMISSION.  
  Text: Baudhayana Sesasutra: for marriage, chaula, upanayana, samavartana, simanta, agnyadhana and other auspicious rites, a shanti water (shantyudaka) is made; and on eclipse (grahoparaga) or planetary portent, one begins a shanti. Remedy, not a prohibition window; duration unstated.  
  Quote: “grahoparāge grahotpāte vā”  
  Location: Baudhayana Grhyasesasutra 1.14.2; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/baudhgs/baudh.htm; edition: TITUS typed e-text, L. Srinivasachar and R.S. Sastri ed. (Sesasutra section of the same TITUS file); TITUS numbering; no print-page collation; research file `vivah.md#vivah-109`
* **VIVAH-110** — Filed as not a timing rule (re-check); factor `apavada`; witness typed witness.  
  Why: not a gating rule: NON_GATING:REMEDY_NOT_PERMISSION.  
  Text: Baudhayana Sesasutra: people marry in the dark fortnight, on an inauspicious day, or impure; if one thinks he does not prosper by that marriage, he should perform the marriage again (punarvivaha). Remedial branch, not a permission.  
  Quote: “vivāhaṃ kurvantyaparapakṣe 'śubhe dine vā”  
  Location: Baudhayana Grhyasesasutra 2.12.1; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/baudhgs/baudh.htm; edition: TITUS typed e-text, L. Srinivasachar and R.S. Sastri ed. (Sesasutra section of the same TITUS file); TITUS numbering; no print-page collation; research file `vivah.md#vivah-110`

#### Baudhayana Grhyasutra

* **VIVAH-104** — Partial (a list, span, class or table is missing); factor `masa`; witness typed witness.  
  Why: not computable: month equivalents not stated.  
  Text: Baudhayana: some (eke) exclude Shuci, Tapas and Tapasya (month names; month equivalents not stated in the sutra). Attributed alternative to 1.1.18; no winner.  
  Quote: “śucitapastapasyavarjamityeke”  
  Location: Baudhayana Grhyasutra 1.1.19; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/baudhgs/baudh.htm; edition: TITUS typed e-text, L. Srinivasachar and R.S. Sastri ed. (Grhyasutra proper, Prasnas 1-4); TITUS numbering; no print-page collation; research file `vivah.md#vivah-104`
* **VIVAH-106** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Baudhayana: on the other puṇya stars, Brahmins (even number) are fed on the previous day for the prosperity rites (nandimukha/abhyudaya preliminary).  
  Quote: “teṣu pūrvedyurevarddhipūrteṣu yugmān brāhmaṇān bhojayet”  
  Location: Baudhayana Grhyasutra 1.1.22; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/baudhgs/baudh.htm; edition: TITUS typed e-text, L. Srinivasachar and R.S. Sastri ed. (Grhyasutra proper, Prasnas 1-4); TITUS numbering; no print-page collation; research file `vivah.md#vivah-106`

#### Gobhila Grhyasutra

* **VIVAH-096** — Partial (a list, span, class or table is missing); factor `nakshatra`; witness typed witness.  
  Why: not computable: no star list.  
  Text: Gobhila: take a wife (dārān kurvīta) under a puṇya nakshatra; list not given here.  
  Quote: “puṇye nakṣatre dārān kurvīta”  
  Location: Gobhila Grhyasutra 2.1.1; https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/sv/gobhgs/gobhg.htm; edition: TITUS typed e-text, F. Knauer ed.; TITUS numbering; no print-page collation; research file `vivah.md#vivah-096`

#### Kumarasambhava (Kalidasa)

* **VIVAH-183** — Filed as not a timing rule (re-check); factor `paksha`; witness typed witness.  
  Why: not a gating rule: narrative attestation, not a rule.  
  Text: Himavat began Parvati's marriage rites in the waxing of the Moon (lord of plants), on a tithi endowed with jamitra-guna.  
  Quote: “athauṣadhīnām adhipasya vṛddhau tithau ca jāmitraguṇānvitāyām”  
  Location: Kumarasambhava (Kalidasa) Ks_7.1; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_kAlidAsa-kumArasaMbhava.htm; edition: GRETIL e-text sa_kAlidAsa-kumArasaMbhava, labels Ks_c.v; research file `vivah.md#vivah-183`
* **VIVAH-184** — Filed as not a timing rule (re-check); factor `nakshatra`; witness typed witness.  
  Why: not a gating rule: narrative attestation, not a rule.  
  Text: In the Maitra muhurta, when the Moon had joined the Uttara Phalgunis, the kinswomen dressed her.  
  Quote: “maitre muhūrte śaśalāñchanena yogaṃ gatāsūttaraphalgunīṣu”  
  Location: Kumarasambhava (Kalidasa) Ks_7.6; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_kAlidAsa-kumArasaMbhava.htm; edition: GRETIL e-text sa_kAlidAsa-kumArasaMbhava, labels Ks_c.v; research file `vivah.md#vivah-184`

#### Mahabharata

* **VIVAH-182** — Filed as not a timing rule (re-check); factor `nakshatra`; witness typed witness.  
  Why: not a gating rule: narrative attestation, not a rule.  
  Text: Vyasa to Yudhishthira: today is an auspicious day; the Moon joins Pushya; take Krishna's (Draupadi's) hand today first. CONFLICTS with NP 1.56.200–201 (Pushya excluded from marriage) — narrative vs rule, kept.  
  Quote: “adya pauṣyaṃ yogam upaiti candramāḥ”  
  Location: Mahabharata 1.190.5; https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/mbh_01_u.htm; edition: GRETIL/BORI electronic text 1999 (Tokunaga et al., rev. J. Smith) of the Critical Edition; star-passages (*/@ numbers) are NOT constituted text; research file `vivah.md#vivah-182`

#### Muhurta Chintamani

* **VIVAH-004** — Reading unresolved; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Three gandantas, kartari, Moon conjunction, birth-lagna/rashi eighth and twelfth amsha issues; vedha/lata/pata/upagraha; rising/setting/navamsha defects.  
  Quote: “ज्येष्ठापौष्णभसार्पभान्त्यघटिकायुग्मं च मूलाश्विनी”  
  Location: MC 6.43–51,56–71,81–88,108–110; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vivah.md#vivah-004`
* **VIVAH-005** — OCR / witness damaged + partial, unresolved; factor `varjyam`; witness typed witness.  
  Why: not computable: TABLE_NOT_EXTRACTED (varjyam).  
  Text: Visha-nadi starts are encoded by star in 6.49–51; length four nadis scaled by actual star duration /60. Numeric table not decoded here because typed witness is visibly broken; U for executable offsets.  
  Quote: “वर्ज्याः शुभेऽथो विषनाडिका ध्रुवाः”  
  Location: MC 6.49–51; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vivah.md#vivah-005`
* **VIVAH-006** — Reading unresolved; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Budha/Shukra/Guru in kendra/trikona cancel specified defect groups in 6.89, not every imaginable ban. Additional cancellation claims in 6.68,90–91; keep all scopes distinct.  
  Quote: “नश्यन्ति विद्गुरुसितेष्विह केन्द्रकोणे”  
  Location: MC 6.68,88–91; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vivah.md#vivah-006`
* **VIVAH-009** — Filed as not a timing rule (re-check); factor `apavada`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Godhuli declared free of many election checks in 6.100, yet 6.102 gives restrictions. Preserve both.  
  Quote: “नास्यामृक्षं न तिथिकरणं नैव लग्नस्य चिन्ता”  
  Location: MC 6.100–102; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vivah.md#vivah-009`
* **VIVAH-003-C01** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: MC marriage: no planet7from lagna orMoon (jamitra).  
  Quote: “लग्नाच्चन्द्रान्मदनभवनगे खेटे न स्यादिह परिणयनम्”  
  Location: MC 6.67,86–88; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vivah.md#vivah-003-c01`
* **VIVAH-003-C02** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: MC marriage: Mars8 disfavoured, exceptions in6.88 remain.  
  Quote: “मृतौ ग्लौर्लग्नेट्शुभाराश्च”  
  Location: MC 6.67,86–88; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vivah.md#vivah-003-c02`
* **VIVAH-003-C03** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: MC marriage: Venus6 disfavoured, exceptions in6.88 remain.  
  Quote: “लग्नेट् कविर्ग्लौश्च रिपौ”  
  Location: MC 6.67,86–88; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vivah.md#vivah-003-c03`
* **VIVAH-001-P3C02** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: The marriage-star prescription is qualified by absence of vedha.  
  Quote: “निर्वेधैः शशिकरमूलमैत्रपित्र्यब्राह्मान्त्योत्तरपवनैः शुभो विवाहः”  
  Location: MC 6.55–58; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vivah.md#vivah-001-p3c02`
* **VIVAH-008-P3C01** — Not formalized / not computable yet; factor `regional`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: Upagraha consideration is specified for Kuru/Bahlika.  
  Quote: “उपग्रहर्क्षं कुरुबाह्लिकेषु”  
  Location: MC 6.63,69; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vivah.md#vivah-008-p3c01`
* **VIVAH-008-P3C02** — Not formalized / not computable yet; factor `regional`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: Pata-star consideration is specified for Kalinga/Vanga.  
  Quote: “कलिङ्गवङ्गेषु च पातितं भम्”  
  Location: MC 6.63,69; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vivah.md#vivah-008-p3c02`
* **VIVAH-008-P3C03** — Not formalized / not computable yet; factor `regional`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: Lata consideration is specified for Saurashtra/Shalva.  
  Quote: “सौराष्ट्रशाल्वेषु च लत्तितं मं”  
  Location: MC 6.63,69; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vivah.md#vivah-008-p3c03`
* **VIVAH-008-P3C04** — Not formalized / not computable yet; factor `regional`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: Vedha consideration is specified for all countries.  
  Quote: “त्यजेत्तु विद्धं किल सर्व देशे”  
  Location: MC 6.63,69; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vivah.md#vivah-008-p3c04`
* **VIVAH-003-C04-P4C01** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: MC6.86: Moon not6/8; additional Moon12 occurs in cancellation6.88. Moon-only predicate; not lagna lord.  
  Quote: “कविर्ग्लौश्च रिपौ मृतौ ग्लौर्”  
  Location: MC 6.67,86–88; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vivah.md#vivah-003-c04-p4c01`
* **VIVAH-003-C04-P4C02** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: MC6.86: lagna lord not6/8; Moon’s weakening exception6.88 does NOT cancel this separate lagna-lord clause.  
  Quote: “लग्नेट् कविर्ग्लौश्च रिपौ मृतौ ग्लौर्लग्नेट्”  
  Location: MC 6.67,86–88; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vivah.md#vivah-003-c04-p4c02`
* **VIVAH-036** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: MC6.88 cancels eighth-house Mars defect when Mars is set, in enemy sign or debilitated (our Sanskrit reading of weakening alternatives). Targets Mars8 only.  
  Quote: “नहि भवेद्भौमोऽष्टमो दोषकृ”  
  Location: Muhurta Chintamani 6.88; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained; research file `vivah.md#vivah-036`
* **VIVAH-037** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: MC6.88 cancels sixth-house Venus defect for Venus in enemy/debilitated sign. Combust Venus is NOT explicitly included in this Venus clause.  
  Quote: “तत्षष्ठदोषोऽपि न”  
  Location: Muhurta Chintamani 6.88; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained; research file `vivah.md#vivah-037`
* **VIVAH-038** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: MC6.88 cancels Moon12/8/6 defect when Moon is debilitated or in debilitated navamsha (Interp. alternatives). It does not name lagna lord, jamitra7, or every natal-strength test.  
  Quote: “रिःफाष्टारिदोषोऽपि न”  
  Location: Muhurta Chintamani 6.88; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained; research file `vivah.md#vivah-038`
* **VIVAH-039** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: MC6.68 names ekargala/upagraha/vata(as typed; identity uncertain)/latta/jamitra/kartari/udaya/asta defects as cancelled by lagna endowed with Moon/Sun strength. Strength threshold and vata reading remain unverified; not a universal all-dosha cancellation.  
  Quote: “चन्द्रार्कबलोपपन्ने”  
  Location: Muhurta Chintamani 6.68; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained; research file `vivah.md#vivah-039`
* **VIVAH-040** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: MC6.89 Mercury/Jupiter/Venus in kendra/trikona cancel named year/ayana/season/tithi/month/star/paksha/dagdha/blind/deaf/etc rising-sign groups and malefic-Moon navamsha defect. Lists are source-local families, not cancellation of every rule in other books.  
  Quote: “विद्गुरुसितेष्विह केन्द्रकोणे”  
  Location: Muhurta Chintamani 6.89; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained; research file `vivah.md#vivah-040`
* **VIVAH-041** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: MC6.90–91 contain additional cancellation/yield claims with different guarded planetary placements. Their relation to every explicit prohibition is not fully bounded; retain separate claims, not universal priority.  
  Quote: “दुर्मुहूर्तांशदोषाः”  
  Location: Muhurta Chintamani 6.90–91; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained; research file `vivah.md#vivah-041`

#### Muhurta Chintamani with Piyushadhara and Pitambara

* **VIVAH-042** — Not formalized / not computable yet; factor `apavada`; witness visually checked scan.  
  Why: not computable: SCOPE_NOTE_META (apavada).  
  Text: Piyushadhara on6.102 expressly invokes specific injunction overriding general shastra when qualifying godhuli exemptions6.100. In THIS commentary profile the specific Moon/Mars/weekday restrictions still require attention; no cross-work universal hierarchy inferred.  
  Quote: “विशेषविधेः”  
  Location: Muhurta Chintamani with Piyushadhara and Pitambara 6.102 commentary printed418–419/PDF472–473; https://archive.org/details/muhurta-chintamani-kedar-datt-joshi; edition: Govinda Piyushadhara Sanskrit / Kedardatt Joshi Pitambara Hindi; existing scan witness; printed417–419/PDF471–473 directly read; research file `vivah.md#vivah-042`
* **VIVAH-043** — Partial (a list, span, class or table is missing); factor `lagna_shuddhi`; witness visually checked scan.  
  Why: not computable: SUBJECT_NOT_STATED (lagna_shuddhi).  
  Text: Pitambara Hindi6.102: at godhuli Moon1/6/8 harmful to bride; Mars1/7/8 harmful to groom; Moon11/2/3 favourable. This lookup is the Hindi commentary, not a merged rule from every godhuli source.  
  Location: Muhurta Chintamani with Piyushadhara and Pitambara Pitambara on6.102 printed419/PDF473; https://archive.org/details/muhurta-chintamani-kedar-datt-joshi; edition: Govinda Piyushadhara Sanskrit / Kedardatt Joshi Pitambara Hindi; existing scan witness; printed417–419/PDF471–473 directly read; research file `vivah.md#vivah-043`
* **VIVAH-044** — Partial (a list, span, class or table is missing); factor `vara`; witness visually checked scan.  
  Why: not computable: godhuli endpoints not stated.  
  Text: Pitambara Hindi6.102 says Thursday godhuli AFTER sunset good (before sunset ardhayama adverse), Saturday godhuli BEFORE sunset good (after sunset kulika adverse). Quantified local endpoints/ardhayama conversion not supplied here.  
  Location: Muhurta Chintamani with Piyushadhara and Pitambara Pitambara on6.102 printed419/PDF473; https://archive.org/details/muhurta-chintamani-kedar-datt-joshi; edition: Govinda Piyushadhara Sanskrit / Kedardatt Joshi Pitambara Hindi; existing scan witness; printed417–419/PDF471–473 directly read; research file `vivah.md#vivah-044`

#### Muhurta Martanda (Narayana)

* **VIVAH-186** — Not formalized / not computable yet; factor `event_relative_day`; witness visually checked scan.  
  Why: applies only in a special occasion (absent by default).  
  Text: Bhrigu (quoted in Martandavallabha on 4.51): if a death occurs in either family after the vagdana, the marriage should not be performed (fault of loss to one's side). Period not stated in this quote.  
  Quote: “वाग्दानानंतरंयत्रकुलयोःकस्यचिन्मृतिः तदोद्वाहोनैवकार्यःस्वपक्षक्षयदोषतः”  
  Location: Muhurta Martanda (Narayana) 4.51 comm. (p.142, n159); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112, Martandavallabha Sanskrit commentary layer; leaf n = printed page + 17; research file `vivah.md#vivah-186`
* **VIVAH-187** — Partial (a list, span, class or table is missing); factor `apavada`; witness visually checked scan.  
  Why: applies only in a special occasion (absent by default).  
  Text: Jyotishprakasha (quoted): even in an adverse event (pratikula) the marriage may be done within a month after performing a shanti and giving a cow, the vagdana etc. being done again; the commentator says this applies to a grown girl (praudha), even on the death of the parents (mother and father) ("पित्रोर्मरणेपि").  
  Quote: “प्रतिकूलेपिकर्तव्योविवाहोमासमंतरात्”  
  Location: Muhurta Martanda (Narayana) 4.51 comm. (p.144, n161); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112, Martandavallabha Sanskrit commentary layer; leaf n = printed page + 17; research file `vivah.md#vivah-187`
* **VIVAH-188** — Filed as not a timing rule (re-check); factor `scope`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:SCOPE_NOTE.  
  Text: Commentator on the Jyotishprakasha exception: "इत्येतत्" (this) is to be understood for a grown girl (praudha), even on the death of the parents (mother and father; पित्रोः, glossed मातापित्रोः) — "मरणेपि" is "even on the death", not "only".  
  Quote: “इत्येतत्प्रौढायांकन्यकायांपित्रोर्मरणेपिज्ञेयम्”  
  Location: Muhurta Martanda (Narayana) 4.51 comm. (p.144, n161); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112, Martandavallabha Sanskrit commentary layer; leaf n = printed page + 17; research file `vivah.md#vivah-188`
* **VIVAH-189** — Not formalized / not computable yet; factor `apavada`; witness visually checked scan.  
  Why: applies only in a special occasion (absent by default).  
  Text: Jyotihsagara (quoted): in famine, collapse of the realm or danger to the parents' life, for a grown girl one does not wait out the adverse event.  
  Quote: “दुर्भिक्षेराष्ट्रभंगेचपित्रोर्वाप्राणसंशये”  
  Location: Muhurta Martanda (Narayana) 4.51 comm. (p.144, n161); https://archive.org/details/muhurta-martanda_202112; edition: archive.org muhurta-martanda_202112, Martandavallabha Sanskrit commentary layer; leaf n = printed page + 17; research file `vivah.md#vivah-189`

#### Muhurta Prakasha (Chaturthi Lal, with Bhashatika)

* **VIVAH-185** — Filed as not a timing rule (re-check); factor `chandra_bala`; witness visually checked scan.  
  Why: not a gating rule: NON_GATING:DEFINITION.  
  Text: For marriage, all auspicious rites, travel and planetary transits the birth rashi is primary, not the name rashi.  
  Quote: “विवाहे सर्वमांगल्ये यात्रादौ ग्रहगोचरे । जन्मराशेः प्रधानत्वं”  
  Location: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.152, printed p.79; https://archive.org/details/muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal; edition: archive.org scan "Muhurta Prakasha or Chaturthi Lal Prakash"; imprint/date U (not title-page collated); Prakarana 5, vv.144-152, pdf 92-93 (printed 78 inferred ; research file `vivah.md#vivah-185`

#### Narada Purana (Purvabhaga 1.56, jyotisha)

* **VIVAH-113** — Not formalized / not computable yet; factor `age`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (age).  
  Text: Marriage gives joy for women in an even year from birth, for men in an odd year; the reverse destroys both.  
  Quote: “yugme 'bde janmataḥ strīṇāṃ pītidaṃ pāṇipīḍanam”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.415; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-113`
* **VIVAH-116** — OCR / witness damaged + unresolved; factor `other_doshas`; witness unverified.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Marriage, deity installation and upanayana are never done in a star-window counted from the Sun's entry into Ardra. E-text reads "vaśarkṣeṣu" — the number of stars is UNVERIFIED (possibly a corrupt reading); do not compute.  
  Quote: “na kadācidvaśarkṣeṣu bhānorārdrāpraveśanāt”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.417; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-116`
* **VIVAH-117** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: Jupiter/Venus setting: orb not stated in corpus.  
  Text: Not when Venus or Jupiter is set, nor in their infancy or old age.  
  Quote: “nāstaṅgate site jīve na tayorbālavṛddhayoḥ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.418; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-117`
* **VIVAH-118** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Not when Jupiter is in Leo, or in a Leo navamsha.  
  Quote: “na gurau siṃharāśisthe siṃhāṃśakagatepi vā”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.418; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-118`
* **VIVAH-119** — Partial (a list, span, class or table is missing); factor `guru_shukra_asta`; witness typed witness.  
  Why: not computable: infancy/old-age day counts depend on heliacal rising not defined.  
  Text: Infancy/old-age day counts: Venus risen in the west / east is "child" for 10 / 3 days; (old) 5 days / a fortnight; Jupiter a fortnight in all cases. Reading of "buddhaḥ" as vṛddhaḥ is Interp.; e-text unclear.  
  Quote: “paścātprāguditaḥ śukro daśatridivasaṃ śiśuḥ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.419; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-119`
* **VIVAH-120** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Not in the birth month, birth star or birth day of the first-born son or daughter (whose hand-taking).  
  Quote: “na janmamāse janmarkṣe na janmadivase”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.421; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-120`
* **VIVAH-121** — Not formalized / not computable yet; factor `masa`; witness typed witness.  
  Why: not computable: eldest-child condition.  
  Text: No mutual marriage of an eldest son and eldest daughter in Jyeshtha; with one eldest, Jyeshtha is best (reading of 422b is Interp.). CONFLICTS in part with 416 (Jyeshtha listed auspicious) — kept.  
  Quote: “naivodvāho jyeṣṭhaputrīputrayośca parasparam”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.422; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-121`
* **VIVAH-122** — Partial (a list, span, class or table is missing); factor `eclipses`; witness typed witness.  
  Why: not computable: eclipse day-count anchors not defined.  
  Text: After portents and a total eclipse avoid 7 days; for a partial eclipse 3 days; also the tithi touching three days and the kshaya tithi; 3 days before; eclipse at sunset/rise, twilight and midnight variants (424). Day-count anchors not otherwise defined.  
  Quote: “utpātagrahaṇādūrddhaṃ saptāhamakhilagrahe”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.423–424; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-122`
* **VIVAH-123** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Avoid the last five days of the month (masante).  
  Quote: “māsānte pañca divasāṃstyajed”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.425; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-123`
* **VIVAH-128** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Strength of Jupiter (bride) and Sun (groom) is necessary; if weak, worship them carefully (remedy).  
  Quote: “vivāhe balamāvaśyaṃ daṃpatyorgurusūryayoḥ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.427; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-128`
* **VIVAH-129** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: PRECEDENCE stated by source (NP-local): after Moon/tara strength, the panchanga strengths: tithi 1x, vara 2x, nakshatra 3x, yoga 4x, half-tithi (karana) 5x; then muhurta, lagna, hora, drekkana, navamsha, dvadashamsha, trimshamsha each stronger in turn.  
  Quote: “tithirekaguṇā vāro dviguṇastriguṇaṃ ca bham”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.429–432; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-129`
* **VIVAH-130** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: A lagna with a panchanga defect is useless (nirarthaka) — panchanga purity is a precondition (NP-local).  
  Quote: “yasminpañcāṅgadoṣo 'sti tasmiṃllagne nirarthakam”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.440; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-130`
* **VIVAH-131** — Partial (a list, span, class or table is missing); factor `dur_muhurta`; witness typed witness.  
  Why: not computable: TABLE_NOT_EXTRACTED (dur_muhurta).  
  Text: The 21 great doshas include durmuhurta and vara-dosha (and eclipse/utpata stars, krura-viddha stars, kunavamsha, mahapata, vaidhriti).  
  Quote: “durmuhīrto vāradoṣaḥ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.438; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-131`
* **VIVAH-132** — Partial (a list, span, class or table is missing); factor `dur_muhurta`; witness typed witness.  
  Why: not computable: TABLE_NOT_EXTRACTED (dur_muhurta).  
  Text: The muhurtas condemned on the weekdays from Sunday are to be avoided in marriage etc., even with a lakh of merits.  
  Quote: “vivāhādiṣu te varjyā apilakṣaguṇairyutāḥ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.469; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-132`
* **VIVAH-133** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Sun's sankranti: avoid 16 nadis before and after in marriage etc.  
  Quote: “vivāhādiṣu kāryeṣu nāḍyaḥ ṣoḍaśaṣoḍaśā”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.443–444; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-133`
* **VIVAH-134** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Venus in the 6th from lagna (Bhrigu-shashtha dosha) — reject the lagna always, even if exalted and with benefics; Mars in the 8th is a great dosha, but a lagna with three benefics is not rejected if Mars is exalted (446).  
  Quote: “bhṛguṣaṣṭhāhvayo doṣo lagnātṣaṣṭhagate site”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.445–446; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-134`
* **VIVAH-136** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Kartari: malefics flanking the lagna (one direct, one retrograde) — reject even with benefics.  
  Quote: “kartarīyogaduṣṭaṃ yallagnaṃ tatparivarjayet”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.450–451; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-136`
* **VIVAH-137** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Moon in the 6th, 8th or 12th from the marriage lagna is a lagna dosha; reject even with Jupiter/Venus.  
  Quote: “ṣaḍaṣṭariṣphage candre lagnadoṣaḥ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.452–453; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-137`
* **VIVAH-138** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Moon conjunct a planet (sangraha dosha): do not perform marriage; results per planet (454–458); benefic-conjunct Moon in exaltation/friend sign is a stated exception (458–459) — internal exception retained with its text.  
  Quote: “tasminsaṃgrahadoṣe tu vivāhaṃ naiva kārayet”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.454–455; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-138`
* **VIVAH-139** — Partial (a list, span, class or table is missing); factor `varjyam`; witness typed witness.  
  Why: not computable: TABLE_NOT_EXTRACTED (varjyam).  
  Text: Vishaghati: from the listed ghatika per nakshatra (464–467), the following 4 ghatikas are poison; avoid in marriage etc.  
  Quote: “vivāhādiṣu kāryeṣu viṣanāḍīṃ vivarjayet”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.468; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-139`
* **VIVAH-140** — Not formalized / not computable yet; factor `eclipses`; witness typed witness.  
  Why: not computable: eclipse star for three seasons: eclipse history not modelled.  
  Text: In auspicious rites avoid the star of an eclipse or portent for three seasons (ritu-traya).  
  Quote: “grahaṇotpātabhaṃ tyājyaṃ maṅgaleṣu ṛtutrayam”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.472; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-140`
* **VIVAH-141** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: A single Jupiter, Venus or Mercury in a kendra removes the mass of doshas. Scope (all doshas vs. the minor doshas of 478–481) is not explicit — record as an unresolved scope question; do NOT treat as a blanket cancellation without Rule Architect review.  
  Quote: “eko 'pi doṣanicayaṃ haratyeva na saṃśayaḥ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.482; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-141`
* **VIVAH-142** — Not formalized / not computable yet; factor `regional`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: Regional doshas: latta star avoided in Saurashtra and Salva; pata-star not good in Kalinga and Vanga; no fault in Bahlika, Kuru and other lands; masa-dagdha tithis and dagdha lagnas avoided in Madhyadesha, not elsewhere; certain lagnas/sunya rashis avoided in Gauda and Malava only.  
  Quote: “saurāṣṭre sālvadeśe tu lattitaṃ bhaṃ vivarjayet”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.486–489; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-142`
* **VIVAH-143** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: A time wholly free of doshas cannot be had; accept small fault with greater merit (NP-local weighting rule).  
  Quote: “doṣālpatvaṃ guṇādhikam”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.490; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-143`
* **VIVAH-144** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: The four approved forms (Prajapatya, Brahma, Daiva, Arsha) are done at the stated time; Gandharva, Asura, Paishaca, Rakshasa "always" (sarvadā).  
  Quote: “gandharvāsurapaiśācarākṣasākhyāstu sarvadā”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.510–511; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-144`
* **VIVAH-145** — Partial (a list, span, class or table is missing); factor `time_of_day`; witness typed witness.  
  Why: not computable: Abhijit/godhuli spans not stated.  
  Text: Abhijit (4th lagna?) and godhulika (when the 7th from the rising star rises) — both give sons and grandsons in marriage; godhuli chief for Prachya and Kalinga; Abhijit chief in all lands (513). Reading of 512a is Interp.  
  Quote: “godhūlikaṃ tadubhayaṃ vivāhe putrapautradam”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.512–513; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-145`
* **VIVAH-146** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: After a son's marriage, no daughter's marriage within three seasons; after marriage no vrata (upanayana) of the two; no second mangala within a mangala.  
  Quote: “putrodvāhātparaṃ putrīvivāho na ṛtutraye”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.515; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-146`
* **VIVAH-147** — Filed as not a timing rule (re-check); factor `sequence`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Marriage of two of the same family/birth within six months — one becomes a widow within three years (source claim).  
  Quote: “vivāhaścaikajanyānāṃ ṣaṇmāsābhyantare yadi”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.516; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-147`
* **VIVAH-148** — Filed as not a timing rule (re-check); factor `deity`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Before marriage the maiden worships Shachi (Indrani) praying for fortune, health and sons in marriage.  
  Quote: “devīndrāṇi namastubhyāṃ”  
  Location: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.411–414; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm; edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; ; research file `vivah.md#vivah-148`

#### Narada Samhita (Jyotisha)

* **VIVAH-015** — Reading unresolved + partial; factor `abhijit`; witness unverified.  
  Why: not computable: Abhijit span not stated.  
  Text: Narada marriage chapter in blog witness allows Abhijit and godhuli, including regional godhuli preference. Blog chapter numbering 27 differs from 1906 contents chapter 29; edition unresolved.  
  Quote: “चतुर्थमभिजिल्लग्नमुदयर्क्षात्तु सप्तमम् ।। गोधूलिकं तदुभयं विवाहे पुत्रपौत्रदम् ॥ १४४ ॥”  
  Location: Naradasamhita blog witness 27.144–148; https://ptvaishnavi.blogspot.com/2022/02/Narad-samhita-adhyay-27.html; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `vivah.md#vivah-015`
* **VIVAH-033** — Partial (a list, span, class or table is missing); factor `regional`; witness visually checked scan.  
  Why: not computable: UNDEFINED_EVALUATIVE_TERM (regional).  
  Text: Godhulika especially praised for Prachya and Kalinga; Abhijit praised in all countries. Ancient territory names are not silently mapped to present-day North/South presets.  
  Location: Narada Samhita (Jyotisha) 29.145; printed181/PDF191; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `vivah.md#vivah-033`
* **VIVAH-034** — Partial (a list, span, class or table is missing); factor `abhijit`; witness visually checked scan.  
  Why: not computable: Abhijit span not stated.  
  Text: Abhijit described at midday, with praise for removing faults. Neither a quantified interval nor automatic cancellation of every other rule is supplied here.  
  Location: Narada Samhita (Jyotisha) 29.146–147; printed181/PDF191; https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress; edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog; research file `vivah.md#vivah-034`

#### Nirnayasindhu

* **VIVAH-027** — Not formalized / not computable yet; factor `masa`; witness typed witness.  
  Why: not computable: conditional on night marriage; month system discussion.  
  Text: Nirnayasindhu quotes Kaladarsha allowing all twelve months IF marriage at night; source’s historical category discussion retained, not a modern universal permit.  
  Quote: “निशिचेत्सर्वेषुद्वादशस्वपि”  
  Location: Nirnayasindhu III, Vivaha-masa-nirnaya, Kaladarsha quotation; https://www.transliteral.org/pages/z130726005726/view; edition: TransLiteral Sanskrit+Marathi typed witness, third pariccheda Vivaha-masa-nirnaya; print edition/page U; quotation is direct from nibandha, NOT direct Narada/Va; research file `vivah.md#vivah-027`
* **VIVAH-046** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Nirnayasindhu explicitly gives Grhyasutra prescriptions priority for the historical dvija category in its month discussion, assigning differing Jyotisha month prescriptions to other named categories. Source’s historical classification, not a modern caste-selection recommendation; no universal hierarchy outside this discussion.  
  Quote: “गृह्यसूत्राणांद्विजपरत्वेन”  
  Location: Nirnayasindhu III Vivaha-masa-nirnaya, Grhyasutra/Jyotisha reconciliation; https://www.transliteral.org/pages/z130726005726/view; edition: TransLiteral III Vivaha-masa-nirnaya; print edition/page U; quoted authorities not independently verified originals; research file `vivah.md#vivah-046`
* **VIVAH-047** — Not formalized / not computable yet; factor `scope`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (scope).  
  Text: Nirnayasindhu construes the all-time-marriage saying as asura and related historical marriage types, citing Grhyaparishishta; this is a nibandha interpretation, not replacement of Asvalayana1.4.2 wording or authorization of coercive/illegal marriage.  
  Quote: “तदासुरादिविवाहविषयम्”  
  Location: Nirnayasindhu III Vivaha-masa-nirnaya, sarvakalameke interpretation; https://www.transliteral.org/pages/z130726005726/view; edition: TransLiteral III Vivaha-masa-nirnaya; print edition/page U; quoted authorities not independently verified originals; research file `vivah.md#vivah-047`
* **VIVAH-048** — Not formalized / not computable yet; factor `masa`; witness typed witness.  
  Why: not computable: month-system discriminator only.  
  Text: Nirnayasindhu concluding parenthesis says masah saurah and cites solar month for vivaha and related rites. Keep this month-system discriminator separate from Raman’s explicitly lunar months; exact conversion/name correspondence not reconstructed here.  
  Quote: “मासाः सौराः”  
  Location: Nirnayasindhu III Vivaha-masa-nirnaya concluding Sanskrit parenthesis; https://www.transliteral.org/pages/z130726005726/view; edition: TransLiteral III Vivaha-masa-nirnaya; print edition/page U; quoted authorities not independently verified originals; research file `vivah.md#vivah-048`

#### Rgveda Samhita

* **VIVAH-178** — Filed as not a timing rule (re-check); factor `nakshatra`; witness typed witness.  
  Why: not a gating rule: narrative attestation, not a rule.  
  Text: Surya's wedding: the cows (bridal gift) are driven in the Aghas (= Magha), she is carried (to the husband's home) in the Arjunis (= Phalgunis; equation Interp. via AV 14.1.13). Mantra narrative.  
  Quote: “aghāsu hanyante gāvo 'rjunyoḥ pary uhyate”  
  Location: Rgveda Samhita RV_10,085.13; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_Rgveda-edAufrecht.htm; edition: GRETIL e-text of Th. Aufrecht ed. (2nd ed. 1877), labels RV_m,sss.vv; research file `vivah.md#vivah-178`

#### Sankhayana Grhyasutra

* **VIVAH-021** — Filed as not a timing rule (re-check); factor `ritual_location`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: These five rites performed outside the hall/house (bahih-salayam); no automatic application to unnamed rites.  
  Quote: “pañcasu.bahiḥ.śālāyām.”  
  Location: Sankhayana Grhyasutra1.5.2; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9); https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm; edition: H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9); research file `vivah.md#vivah-021`
* **VIVAH-111** — Partial (a list, span, class or table is missing); factor `nakshatra`; witness typed witness.  
  Why: not computable: optional star choice.  
  Text: Sankhayana: those who wish choose a nakshatra (kāmato nakṣatra eke) — attributed optionality.  
  Quote: “kāmato.nakṣatra”  
  Location: Sankhayana Grhyasutra ŚGS_1.1.7; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm; edition: GRETIL typed e-text, from H. Oldenberg, Indische Studien XV; GRETIL labels (labels follow the sutra in the e-text); research file `vivah.md#vivah-111`

#### Valmiki Ramayana

* **VIVAH-180** — Filed as not a timing rule (re-check); factor `nakshatra`; witness typed witness.  
  Why: not a gating rule: narrative attestation, not a rule.  
  Text: Vasishtha/Vishvamitra advise: today is Magha; on the third day, under Uttara Phalguni, perform the marriage rite.  
  Quote: “phalgunyām uttare rājaṃs tasmin vaivāhikaṃ kuru”  
  Location: Valmiki Ramayana R_1,070.024; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_rAmAyaNa.htm; edition: GRETIL e-text (data entry Muneo Tokunaga; GRETIL source field blank — edition U), labels R_k,sss.vvv; research file `vivah.md#vivah-180`
* **VIVAH-181** — Filed as not a timing rule (re-check); factor `nakshatra`; witness typed witness.  
  Why: not a gating rule: narrative attestation, not a rule.  
  Text: Janaka: the wise praise marriage under the Uttara Phalgunis, whose deity is Bhaga (Prajapati).  
  Quote: “vaivāhikaṃ praśaṃsanti bhago yatra prajāpatiḥ”  
  Location: Valmiki Ramayana R_1,071.012; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_rAmAyaNa.htm; edition: GRETIL e-text (data entry Muneo Tokunaga; GRETIL source field blank — edition U), labels R_k,sss.vvv; research file `vivah.md#vivah-181`

#### Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)

* **VIVAH-022** — Filed as not a timing rule (re-check); factor `tara_bala`; witness visually checked scan.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: VVS 27.5: the birth star ("जन्मधिष्ण्यम्") is auspicious for chaula, annaprashana, vratabandha and coronation, "शुभं त्वनिष्टं सततं विवाहसीमन्तयात्रादिषु मंगलेषु" — but always inauspicious (अनिष्टं) in marriage, simanta, travel and similar auspicious acts; preserve named scope.  
  Quote: “शुभं त्वनिष्टं सततं विवाहसीमन्तयात्रादिषु मंगलेषु।।५।।”  
  Location: VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42; https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina; edition: VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; research file `vivah.md#vivah-022`

#### Vivahapatala (Varahamihira)

* **VIVAH-053** — Partial (a list, span, class or table is missing); factor `ayana`; witness typed witness.  
  Why: not computable: sandhi width not stated.  
  Text: Avoid the junction (sandhi) of the two ayanas. Width of the sandhi not stated here.  
  Quote: “tv ayanayoḥ sandhiṃ ca”  
  Location: Vivahapatala (Varahamihira) VP_17; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-053`
* **VIVAH-054** — Partial (a list, span, class or table is missing); factor `vara`; witness typed witness.  
  Why: not computable: planet-day classes not enumerated; attributed variants.  
  Text: Days of the fiery (malefic) planets bring quarrel; benefic days bring affection. Some want Saturday (stability); Monday is said to bring a co-wife. Attributed variants, no winner. CONFLICTS with VP_74 listing Sun/Mon/Mars/Sat days as inauspicious.  
  Quote: “kaiścit stharyam uṣanti sauradivase cāndre samāpatnikam”  
  Location: Vivahapatala (Varahamihira) VP_18; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-054`
* **VIVAH-057** — Not formalized / not computable yet; factor `tara_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (tara_bala).  
  Text: Tara: results follow the names of the taras counted from the birth star; Moon in upachaya, 1st or 7th gives fortune. Counting origin (bride/groom) not stated in this verse.  
  Quote: “prītir janmasu tārakāsu parataḥ sañjñānurūpaṃ phalam”  
  Location: Vivahapatala (Varahamihira) VP_21; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-057`
* **VIVAH-058** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Moon in upachaya houses, or 1st or 7th, gives saubhagya and happiness. Reference point (janma rashi of which party) not stated here; VP_86 separately requires Moon gochara purity for the bride and Sun for the groom.  
  Quote: “candre copacayā ''dyasaptamagate saubhāgyasaukhyāptayaḥ”  
  Location: Vivahapatala (Varahamihira) VP_21; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-058`
* **VIVAH-060** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Garga: the muhurtas (kshanas) named after nakshatra lords give results equal to those nakshatras. Muhurta table not given in this verse.  
  Quote: “nakṣatratulyaṃ phalam āha gargaḥ kṣeṇeṣu nakṣatrapasañjñiteṣu”  
  Location: Vivahapatala (Varahamihira) VP_22; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-060`
* **VIVAH-061** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: PRECEDENCE (attributed, conflicting): Parashara ranks strength tithi<day<karana<star<lagna in increasing order; Gargas say tithi is strong; Bhaguri says day is stronger than karana; Bhrigu says star stronger than day and karana; Jivasharma says lagna (udaya) strength. Five authority opinions recorded verbatim, NOT resolved.  
  Quote: “tithidinakaraṇarkṣalagnavīryaṃ paricayam āha parāśaraḥ krameṇa”  
  Location: Vivahapatala (Varahamihira) VP_23; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-061`
* **VIVAH-062** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: When karana, star or tithi is half-elapsed they do not give their own result; in equal case results follow quarter-division of karana, tithi, day and lagna in sequence (reading obscure; Interp. U).  
  Quote: “karaṇabhatithayo 'rdhabhuktabhogāḥ svaphalakarā na bhavanti”  
  Location: Vivahapatala (Varahamihira) VP_24; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-062`
* **VIVAH-063** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Planet placements for the marriage lagna: benefics avoid 12th, 7th, 8th; Venus also avoids 3rd and 6th; Moon placed in 3rd, 2nd or 11th; malefics in 3rd, 6th, 8th, 11th, but Mars not in 8th.  
  Quote: “pāpā triṣaḍnidhanalābhagatā vivāhe hitvā 'ṣṭamaṃ kṣitijam”  
  Location: Vivahapatala (Varahamihira) VP_39; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-063`
* **VIVAH-064** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Cancellation: if Jupiter or Venus is in the 5th, 4th, 10th, lagna or 9th, whatever inauspiciousness arises becomes auspicious and good increases. Scope of targets (which faults) not enumerated — do not treat as blanket cancellation of nakshatra/tithi bans without a further source.  
  Quote: “sutahibukaviyadvilagnadharmeṣv amaragurur yadi dānavārcito vā”  
  Location: Vivahapatala (Varahamihira) VP_40; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-064`
* **VIVAH-065** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Moon in an unfavourable house still gives good results if in a benefic navamsha and aspected by a strong adhimitra. Target: the Moon-placement condition only.  
  Quote: “aniṣṭasthānasaṃstho 'pi praśastaphaladaḥ śaśiḥ”  
  Location: Vivahapatala (Varahamihira) VP_41; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-065`
* **VIVAH-066** — Partial (a list, span, class or table is missing); factor `lagna`; witness typed witness.  
  Why: not computable: navamsha aspect rule not formalized (aspect not defined in corpus).  
  Text: Lagna navamsha not aspected by its own lord at marriage: danger to the man; similarly the 7th navamsha for the woman.  
  Quote: “vilagnāṃśaḥ svanāthena yady udvāhe na dṛśyate”  
  Location: Vivahapatala (Varahamihira) VP_44; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-066`
* **VIVAH-067** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Satya: avoid Moon in a movable sign for marriage; VP says this contradicts the munis and the sutra does not state it, except for Svati (pavana) and Uttarashadha (vaishvadeva). Attributed conflict retained.  
  Quote: “carabhavanagataṃ vihāya satyaḥ śaśinam uvāca”  
  Location: Vivahapatala (Varahamihira) VP_47; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-067`
* **VIVAH-068** — Not formalized / not computable yet; factor `regional`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: PRECEDENCE: first consider the custom of the country (deshachara); whatever practice prevails in each country is to be done; the learned avoid what people detest, and the astrologer too follows the people's way. Source-local statement; it does not define any particular regional rule.  
  Quote: “deśācāras tāvad ādau vicintyo deśe deśe yā sthiti saiva kāryā”  
  Location: Vivahapatala (Varahamihira) VP_72; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-068`
* **VIVAH-069** — Not formalized / not computable yet; factor `regional`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: Regional variant: Southerners (dakshinatyah) want Jupiter favourable in gochara for marriage; the Gaudas require the Sun favourable; in Malava gochara is not an authority.  
  Quote: “bṛhaspatau gocaraśobhanasthe vivāham icchanti ca dakṣiṇātyāḥ”  
  Location: Vivahapatala (Varahamihira) VP_73; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-069`
* **VIVAH-073** — Reading unresolved; factor `yoga`; witness typed witness.  
  Why: not computable: reading uncertain.  
  Text: Further yoga cautions: Vyatipata, Vyaghata, and with the 6th and 10th asterism Vaidhriti; Vikshobhana(?), Gandanta, Atidhriti counted with Vyaghata (reading uncertain). People of the northern region call this vyatipata. Interp. U.  
  Quote: “vyatipātavyāghātaḥ ṣaṣṭhe daśame ca vaidhṛtaṃ dhiṣṇye”  
  Location: Vivahapatala (Varahamihira) VP_76; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-073`
* **VIVAH-074** — Not formalized / not computable yet; factor `regional`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: Regional limitation: Northerners near Sakala, and in Mandavya etc.; not among Khasha, Huna, Bahlika, Kana country, nor Gopa-Bhojas (application of preceding rule restricted by region; reading uncertain).  
  Quote: “khaśeṣu hūṇeṣu na bāhlikeṣu vā”  
  Location: Vivahapatala (Varahamihira) VP_78; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-074`
* **VIVAH-075** — Partial (a list, span, class or table is missing); factor `nakshatra`; witness typed witness.  
  Why: not computable: stars not named.  
  Text: Eleven stars are declared auspicious at marriage time, the rest inauspicious; there tara, Moon strength and the 30 muhurtas are to be considered.  
  Quote: “ekādaśoktāni śubhāni bhāni śeṣāṇy aniṣṭāni vivāhakāle”  
  Location: Vivahapatala (Varahamihira) VP_79; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-075`
* **VIVAH-077** — Reading unresolved; factor `karana`; witness typed witness.  
  Why: not computable: reading obscure.  
  Text: Vishti (bhadra) stars in the month; some say night and day; Vishti in the latter half of a tithi; lunar reckoning is the cause of Vishti. Reading obscure; Interp. U.  
  Quote: “cāndraṃ mānaṃ viṣṭihetu na śeṣam”  
  Location: Vivahapatala (Varahamihira) VP_81; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-077`
* **VIVAH-078** — Not formalized / not computable yet; factor `time_of_day`; witness typed witness.  
  Why: not computable: regional/class custom.  
  Text: Easterners, mostly of lower varnas with cowherds, call twilight (sandhya) auspicious, not the rest; while the cow-dust has not settled their mind-purity in marriage holds. Regional/class-attributed custom; historical category statement, not an operational caste rule.  
  Quote: “prācyāḥ prāyoḥ nyūnavarṇāḥ sagopāḥ saṃdhyākālaṃ prāhur iṣṭaṃ na śeṣam”  
  Location: Vivahapatala (Varahamihira) VP_82; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-078`
* **VIVAH-079** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Godhuli: the dust raised by cows driven home at day's end gives brides wealth, sons, long life, health; at that time neither star, tithi, karana, lagna nor yoga is considered — the rising cow-dust removes faults. Explicit target list: nakshatra, tithi, karana, lagna, yoga.  
  Quote: “tasmin kāle na ca rkṣaṃ na ca tithikaraṇaṃ naiva lagnaṃ na yogaḥ”  
  Location: Vivahapatala (Varahamihira) VP_83; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-079`
* **VIVAH-080** — Not formalized / not computable yet; factor `regional`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (regional).  
  Text: PRECEDENCE: the mental disposition (custom) of family and country should never be broken by the learned.  
  Quote: “kulasya deśasya ca cittavṛttir na khaṇḍaniyā”  
  Location: Vivahapatala (Varahamihira) VP_84; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-080`
* **VIVAH-081** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Gochara: Moon must be carefully seen auspicious for the bride, the Sun for the groom; marriage even with the others unfavourable (Interp.).  
  Quote: “gocaraśuddhāv induṃ kanyāyā yatnataḥ śubhaṃ vīkṣya”  
  Location: Vivahapatala (Varahamihira) VP_87; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-081`
* **VIVAH-082** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: PRECEDENCE: full set of qualities is not found in a few days; join a greater number of qualities; a fault does not prevail where qualities are abundant (like a water drop on blazing fire).  
  Quote: “prabhavati na hi doṣo bhūribhāve guṇānāṃ”  
  Location: Vivahapatala (Varahamihira) VP_88; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-082`
* **VIVAH-083** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: COUNTER-PRECEDENCE: one strong fault destroys even a hundred qualities if there is no quality opposing it (like a drop of liquor spoiling a full pot of panchagavya). Kept with VP_88 as source-internal weighing, not a numerical rule.  
  Quote: “guṇaśatam api doṣaḥ kaścid eko 'pi vṛddhaḥ kṣapayati yadi nānyat tadvirodhiguṇo 'sti”  
  Location: Vivahapatala (Varahamihira) VP_89; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-083`
* **VIVAH-084** — Partial (a list, span, class or table is missing); factor `tithi`; witness typed witness.  
  Why: not computable: no list.  
  Text: Opening rule: give the girl on an auspicious tithi, day and star designated by the astrologer, after honouring Brahmins.  
  Quote: “śubhatithidivasarkṣe daivavitsaṃpradiṣṭe”  
  Location: Vivahapatala (Varahamihira) VP_8; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-084`
* **VIVAH-085** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Indrani image: on Pushya day or muhurta or in marriage stars make a clay Indrani (pre-marriage rite of the bride); worshipped until the hand-taking.  
  Quote: “puṣye divase 'thavā kṣaṇe vaivāhyeṣu ca bheṣu kārayet”  
  Location: Vivahapatala (Varahamihira) VP_9; https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm; edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; ve; research file `vivah.md#vivah-085`

### well_digging

#### Muhurta Chintamani

* **WELL_DIGGING-002-P3C01** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Weak malefics.  
  Quote: “मित्रार्कध्रुववासवाम्बुपमघातोयान्त्यपुष्येन्दुभिः पापैर्हीनबलैस्तनौ सुरगुरौ ज्ञे वा भृगौ खे विधौ आप्ये सर्वजलाशयस्य खननं व्यम्भोमघैः सेन्द्रभै स्तैर्नृत्यं हिबुके शुभैस्तनुगृहे ज्ञेऽब्जे ज्ञराशौ शुभम् २५”  
  Location: MC 2.25; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `well_digging.md#well_digging-002-p3c01`
* **WELL_DIGGING-002-P3C02** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Jupiter in lagna.  
  Quote: “मित्रार्कध्रुववासवाम्बुपमघातोयान्त्यपुष्येन्दुभिः पापैर्हीनबलैस्तनौ सुरगुरौ ज्ञे वा भृगौ खे विधौ आप्ये सर्वजलाशयस्य खननं व्यम्भोमघैः सेन्द्रभै स्तैर्नृत्यं हिबुके शुभैस्तनुगृहे ज्ञेऽब्जे ज्ञराशौ शुभम् २५”  
  Location: MC 2.25; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `well_digging.md#well_digging-002-p3c02`
* **WELL_DIGGING-002-P3C03** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Mercury/Venus in house 10.  
  Quote: “मित्रार्कध्रुववासवाम्बुपमघातोयान्त्यपुष्येन्दुभिः पापैर्हीनबलैस्तनौ सुरगुरौ ज्ञे वा भृगौ खे विधौ आप्ये सर्वजलाशयस्य खननं व्यम्भोमघैः सेन्द्रभै स्तैर्नृत्यं हिबुके शुभैस्तनुगृहे ज्ञेऽब्जे ज्ञराशौ शुभम् २५”  
  Location: MC 2.25; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `well_digging.md#well_digging-002-p3c03`
* **WELL_DIGGING-002-P3C04** — Not formalized / not computable yet; factor `chandra_bala`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (chandra_bala).  
  Text: Moon in watery amsha.  
  Quote: “मित्रार्कध्रुववासवाम्बुपमघातोयान्त्यपुष्येन्दुभिः पापैर्हीनबलैस्तनौ सुरगुरौ ज्ञे वा भृगौ खे विधौ आप्ये सर्वजलाशयस्य खननं व्यम्भोमघैः सेन्द्रभै स्तैर्नृत्यं हिबुके शुभैस्तनुगृहे ज्ञेऽब्जे ज्ञराशौ शुभम् २५”  
  Location: MC 2.25; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `well_digging.md#well_digging-002-p3c04`

#### Nirnayasindhu

* **WELL_DIGGING-004** — Filed as not a timing rule (re-check); factor `apavada`; witness typed witness.  
  Why: not a gating rule: NON_RESOLVING_EVIDENCE.  
  Text: Reservoir CONSECRATION distinct: Bhavishya via Hemadri says full of water,especially Kartika,some after uttarayana,and no fixed time because WATER is the cause. Dipika prescribes Magha-six-month Shukla excluding Vishnu sleep. Do not reconcile the water-event and seasonal rules.  
  Quote: “नकालनियमस्तत्रसलिलंतत्रकारणम्‍”  
  Location: Nirnayasindhu III purvardha, Bhavishya / Dipika (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130727004009/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `well_digging.md#well_digging-004`
* **WELL_DIGGING-003-P3C06** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Eighth clear.  
  Quote: “शंसंतिशुद्धष्टमे”  
  Location: Nirnayasindhu III purvardha, Kshudrakala, Varaha (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130727004009/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `well_digging.md#well_digging-003-p3c06`

### yajna_havan

#### Agni Purana

* **YAJNA_HAVAN-009** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Lakshmi-pratishtha homa: lotus OR karavira flowers; historical ritual materials, NOT an ingestion instruction.  
  Quote: “कुण्डेष्वब्जानि होमयेत्”  
  Location: Agni Purana 62.10; https://sa.wikisource.org/wiki/अग्निपुराणम्/अध्यायः_६२; edition: Sanskrit Wikisource typed witness; underlying printed edition U; research file `yajna_havan.md#yajna_havan-009`
* **YAJNA_HAVAN-010** — Filed as not a timing rule (re-check); factor `procedure`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Lakshmi-pratishtha oblation count alternatives1000 or100.  
  Quote: “सहस्रं शतमेव वा”  
  Location: Agni Purana 62.10; https://sa.wikisource.org/wiki/अग्निपुराणम्/अध्यायः_६२; edition: Sanskrit Wikisource typed witness; underlying printed edition U; research file `yajna_havan.md#yajna_havan-010`

#### Kamika Agama, Purva

* **YAJNA_HAVAN-011** — Filed as not a timing rule (re-check); factor `ritual_location`; witness typed witness.  
  Why: not a gating rule: NON_GATING:RITUAL_INSTRUCTION.  
  Text: Shanti homa north of the icon during construction-stage prescription.  
  Quote: “उत्तरदिग्भागे शान्तिहोमं”  
  Location: Kamika Agama, Purva 68/70.15; https://vishvasa.github.io/AgamaH_shaivaH/sampradAyaH/28-Agama-sampradAyaH/AgamaH/28/kAmikAgamaH/1/68_pratimApratiShThAvidhiH/; edition: Vishvasa typed witness, printed pages 190–193 markers; imprint U. Header/colophon calls patala68; internal verses numbered70.x; BOTH retained; research file `yajna_havan.md#yajna_havan-011`

#### Muhurta Chintamani

* **YAJNA_HAVAN-002** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Naimittika shanti/pushti in2.34 distinguished from elective auspicious works; do not impose every asta rule on obligatory daily agnihotra.  
  Quote: “क्षिप्रध्रुवान्त्यचरमैत्रमघासु शस्तं स्याच्छान्तिकं च सह मङ्गलपौष्टिकाभ्याम् खेऽर्के विधौ सुखगते तनुगे गुरौ नो मौढ्यादिदुष्टसमये शुभदं निमित्ते ३४”  
  Location: MC 2.34–36; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `yajna_havan.md#yajna_havan-002`
* **YAJNA_HAVAN-001-P3C01** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Ahuti chakra: Sun-to-Moon star count, triplets Sun/Mercury/Venus/Saturn/Moon/Mars/Jupiter/Rahu/Ketu; malefic groups adverse.  
  Quote: “सूर्यभात् त्रित्रिभे चान्द्रे सूर्यविच्छुक्रपङ्गवः चन्द्रारेज्यागुशिखिनो नेष्टा होमाहुतिः खले ३५ सैका तिथिर्वारयुता कृताप्ता शेषे गुणेऽभ्रे भुवि वह्निवासः सौख्याय होमे शशियुग्मशेषे प्राणार्थनाशौ दिवि भूतले च ३६”  
  Location: MC 2.35–36; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `yajna_havan.md#yajna_havan-001-p3c01`
* **YAJNA_HAVAN-001-P3C02** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Agnivasa: (tithi+weekday+1) mod 4; 0/3 good, 1/2 adverse. Weekday indexing remains unverified, so not executable.  
  Quote: “सूर्यभात् त्रित्रिभे चान्द्रे सूर्यविच्छुक्रपङ्गवः चन्द्रारेज्यागुशिखिनो नेष्टा होमाहुतिः खले ३५ सैका तिथिर्वारयुता कृताप्ता शेषे गुणेऽभ्रे भुवि वह्निवासः सौख्याय होमे शशियुग्मशेषे प्राणार्थनाशौ दिवि भूतले च ३६”  
  Location: MC 2.35–36; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `yajna_havan.md#yajna_havan-001-p3c02`
* **YAJNA_HAVAN-003-P3C04** — Not formalized / not computable yet; factor `lagna_shuddhi`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (lagna_shuddhi).  
  Text: Moon/Mars/Jupiter/Venus not fallen/combust/defeated/enemy in initial agnyadhana prescription.  
  Quote: “स्यादग्निहोत्रविधिरुत्तरगे दिनेशे मिश्रध्रुवान्त्यशशिशक्रसुरेज्यधिष्ण्ये रिक्तासु नो शशिकुजेज्मभृगौ न नीचे नास्तं गते न विजिते न च शत्रुगेहे १”  
  Location: MC 9.1–3; https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `yajna_havan.md#yajna_havan-003-p3c04`

#### Muhurta Ganapati

* **YAJNA_HAVAN-007** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Ahuti chakra triplets Sun/Mercury/Venus/Saturn/Moon/Mars/Jupiter/Rahu/Ketu from Sun star; malefic group adverse.  
  Quote: “प्रत्येकं भत्रयं”  
  Location: Muhurta Ganapati 11.152; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-11?page=3; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `yajna_havan.md#yajna_havan-007`
* **YAJNA_HAVAN-008** — Not formalized / not computable yet; factor `other_doshas`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (other_doshas).  
  Text: Agnivasa (tithi+weekday+1) mod4: 0/3 earth good,1 heaven adverse,2 below adverse. Weekday index origin unverified.  
  Quote: “तिथिवारयुतिं सैकां”  
  Location: Muhurta Ganapati 11.153; https://vedicpupil.in/library/books/muhurta-ganapati/chapter-11?page=3; edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated; research file `yajna_havan.md#yajna_havan-008`

#### Nirnayasindhu

* **YAJNA_HAVAN-004** — Not formalized / not computable yet; factor `apavada`; witness typed witness.  
  Why: not computable: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE (apavada).  
  Text: Kriyasara quoted: do not examine ahuti/agni chakra for nitya,naimittika,Durga and (Marathi explanatory scope) samskara homas. Explicit cancellation target is this chakra, not every muhurta factor.  
  Quote: “नित्येनैमित्तिकेदुर्गाहोमादौनविचारयेत्”  
  Location: Nirnayasindhu III purvardha, Kriyasara (U or unnumbered section — retain literal citation); https://www.transliteral.org/pages/z130730235803/view; edition: U — printed edition/imprint not independently identified; see literal citation and source register; research file `yajna_havan.md#yajna_havan-004`

