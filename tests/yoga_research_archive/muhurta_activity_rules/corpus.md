# Muhurta activity corpus — pass7

2026-11-12 09:57 IST

Targeted research, not a complete classifier. All 1797 pass6 IDs retained unchanged; 89 new records; architecture untouched; no commits.

## Current counts

```json

{
  "activities": 59,
  "activity_records": 1886,
  "pass6_baseline_records": 1797,
  "existing_ids_retained": 1797,
  "new_evidence_records_pass7": 89,
  "new_status_counts": {
    "T": 86,
    "P": 3
  },
  "changed_existing_records": 33,
  "precedence_edges_pass7": 3,
  "source_activity_cells": 245,
  "scan_supported_source_activity_cells": 92,
  "full_activity_certificates": 0
}

```

## Pass7 blocker deltas (research items)

|Activity|not found p6→p7|partial p6→p7|nf→partial (general-only)|
|---|---|---|---|
|sagai_vagdana|26→25|23→24|2 (0)|
|simantonnayana|21→22|73→72|0 (0)|
|chhathi_shashthi_puja|35→35|20→20|0 (0)|
|griha_pravesh_new|20→21|59→58|0 (0)|
|griha_pravesh_old|25→26|26→25|0 (0)|
|griha_pravesh_after_travel|26→25|24→25|1 (1)|
|vivah|15→15|60→60|1 (0)|
|travel|21→18|52→55|3 (0)|

## Pass7 sources

Muhurta Martanda (IA 202112 page images; root + Martandavallabha; 1904 Khemraj and Gangavishnu scans as OCR concordance), Pramitakshara on MC 13.2 rows 7-9, Vidyamadhaviya with Muhurtadipika (DLI vols II-III, first obtained), Hemadri Caturvargacintamani Kalanirnaya simanta section (DLI 405504), Sankhayana GS 1.6 (chased from Kane). Kane HDH II.1, Sen dictionary, SBE 29/30 used as locators only. See text_checklist_pass7.md.

## Pass7 deliverables

[blocker_resolution_pass7.md](blocker_resolution_pass7.md), [precedence_pass7.json](precedence_pass7.json), [conflicts_pass7.md](conflicts_pass7.md), [application_scope_pass7.json](application_scope_pass7.json), [text_checklist_pass7.md](text_checklist_pass7.md), [PASS7_REPORT.md](PASS7_REPORT.md).

## Master activity × factor matrix

Evidence presence only: A=typed/scan; O=secondary/unverified; U=unindexed, not permission.

|Activity|tithi|paksha|vara|nakshatra|tara_bala|chandra_bala|yoga|karana|lagna|lagna_shuddhi|masa|ayana|ritu|guru_shukra_asta|adhika_masa|kharmas|holashtak|pitru_paksha|chaturmas|panchaka|bhadra|hora|choghadiya|abhijit|rahu_kala|yamaganda|gulika|dur_muhurta|varjyam|dwi_tri_pushkara|ganda_moola|eclipses|other_doshas|apavada|regional|chandra_vasa|age|calendar_recording|deity|disha_shool|event_relative_day|procedure|ritual_direction|ritual_location|sequence|time_of_day|scope|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|sagai_vagdana|A|A|A|A|A|A|A|A|A|U|A|A|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|A|A|U|U|A|U|A|U|A|A|A|A|A|A|U|
|vivah|A|A|A|A|A|A|A|A|A|A|A|A|A|A|U|U|U|U|A|A|A|U|U|A|U|U|U|A|A|A|A|A|A|A|A|U|A|U|A|U|A|A|U|A|A|A|A|
|simantonnayana|A|A|A|A|A|A|A|A|A|A|A|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|A|A|A|U|U|A|A|U|A|A|A|A|A|A|A|
|pumsavana|A|A|A|A|U|U|U|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|garbhadhana|A|U|A|A|U|A|A|U|A|A|A|U|U|A|A|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|U|U|A|A|U|
|jatakarma|A|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|A|A|U|U|A|U|U|
|chhathi_shashthi_puja|A|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|A|U|A|A|A|A|A|A|A|
|namkarana|A|U|A|A|A|A|A|U|A|A|A|A|U|A|A|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|A|A|A|U|U|U|U|U|U|A|A|U|U|U|U|U|
|nishkramana|U|U|A|A|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|
|annaprashana|A|A|A|A|A|A|U|U|A|A|A|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|mundan_chudakarana|A|A|A|A|A|A|U|U|A|A|A|A|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|A|U|U|U|U|U|U|A|U|U|U|
|karnavedha|U|U|A|A|A|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|U|U|U|U|A|U|
|vidyarambha|A|U|U|A|A|U|U|U|A|U|A|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|A|U|U|U|U|U|
|upanayana|A|A|A|A|A|A|U|U|U|A|A|A|A|A|U|U|U|U|U|A|U|A|U|A|U|U|U|U|U|U|U|U|A|A|A|U|A|U|U|U|U|U|U|A|U|A|U|
|keshanta|U|A|U|A|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|A|U|U|U|U|U|U|A|U|U|U|
|samavartana|A|U|A|A|A|A|U|U|U|U|U|A|U|A|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|U|U|U|U|U|
|griha_pravesh_new|A|A|A|A|A|A|A|A|A|A|A|A|U|A|A|U|U|U|U|A|A|U|U|U|U|U|U|A|U|U|U|A|A|A|U|U|U|U|U|U|A|A|A|A|A|A|A|
|griha_pravesh_old|A|A|A|A|A|A|A|U|A|A|A|A|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|A|A|A|U|U|U|U|U|U|U|A|A|U|A|A|A|
|griha_pravesh_after_travel|A|A|A|A|A|A|A|U|A|A|A|A|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|A|A|A|U|U|U|U|U|U|A|A|A|U|A|A|A|
|bhoomi_pujan_shilanyas|A|A|U|A|U|U|U|U|U|A|A|U|U|U|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|A|A|A|U|U|
|vastu_shanti|U|A|U|A|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|U|U|A|U|U|
|property_purchase|A|U|A|A|A|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|vehicle_purchase|U|U|U|A|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|
|gold_jewellery_purchase|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|business_shop_opening|A|U|A|A|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|new_job|U|U|A|A|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|contracts|A|U|A|A|U|U|U|A|U|A|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|O|U|U|U|U|A|U|U|U|A|U|U|U|U|U|
|travel|A|A|A|A|A|A|A|A|A|A|A|A|A|A|A|U|U|U|U|A|A|A|U|A|U|U|A|U|U|U|A|U|A|A|A|A|U|U|A|A|A|A|A|U|A|A|A|
|surgery_medical|A|A|A|A|U|A|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|starting_medicine|U|U|A|A|A|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|sowing|U|U|A|A|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|harvest|A|U|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|well_digging|A|U|A|A|U|A|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|idol_pratishtha|A|A|A|A|A|A|U|U|A|A|A|A|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|A|A|A|U|U|
|yajna_havan|A|U|U|A|A|U|U|U|U|A|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|A|U|A|U|
|diksha|A|U|A|A|A|U|U|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|A|
|loans|A|U|A|A|U|U|A|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|legal_matters|U|U|A|A|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|cradling|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|U|U|U|U|U|A|
|upaveshana|A|U|U|A|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|
|tree_planting|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|ploughing|A|U|A|A|U|A|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|grain_storage|U|U|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|
|new_grain_eating|A|U|A|A|U|U|U|U|A|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|
|new_clothes|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|jewellery_wearing|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|jewellery_manufacture|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|cattle_trade|A|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|debt_repayment|U|U|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|shaving|A|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|medicine_preparation|A|U|A|A|A|U|A|A|A|A|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|bath_after_illness|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|bride_entry|A|U|A|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|A|U|U|U|U|A|U|
|dviragamana|U|U|A|A|U|U|U|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|royal_coronation|A|U|A|A|A|U|U|U|A|A|A|A|U|A|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|vedarambha|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|upakarma|A|U|U|A|U|U|U|U|U|U|A|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|A|A|U|U|U|U|U|A|A|U|U|A|U|U|
|boat_building|U|U|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|coin_minting|A|U|A|A|U|U|U|U|U|A|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

## Earlier passes (pass6 corpus overview retained below verbatim)

# Muhurta activity corpus — pass6

2026-11-12 08:22 IST

Targeted research, not a complete classifier. All 1603 pass5 IDs retained unchanged; 194 new records; architecture untouched; no commits.

## Current counts

```json

{
  "activities": 59,
  "activity_records": 1797,
  "pass5_baseline_records": 1603,
  "existing_ids_retained": 1603,
  "new_evidence_records_pass6": 194,
  "new_status_counts": {
    "P": 110,
    "W": 1,
    "T": 83
  },
  "changed_existing_records": 0,
  "precedence_edges_pass6": 6,
  "source_activity_cells": 229,
  "scan_supported_source_activity_cells": 77,
  "full_activity_certificates": 0
}

```

## Pass6 blocker deltas (research items)

|Activity|not found p5→p6|partial p5→p6|nf→partial (general-only)|
|---|---|---|---|
|sagai_vagdana|26→26|23→23|0 (0)|
|simantonnayana|27→21|67→73|6 (0)|
|chhathi_shashthi_puja|35→35|20→20|0 (0)|
|griha_pravesh_new|21→20|58→59|1 (0)|
|griha_pravesh_old|39→25|12→26|14 (8)|
|griha_pravesh_after_travel|40→26|10→24|14 (3)|
|vivah|15→15|60→60|0 (0)|
|travel|21→21|52→52|0 (0)|

## Pass6 sources

Vishvakarma Prakasha ch.10, Muhurta Chintamani ch.13 (Wikisource) + Pramitakshara on 13.2 (scan), Yogayatra, Brhatsamhita, Tikanikayatra, AV Parisista, Kauthuma GS, Yajnavalkya, Visnu Smrti, Manu, Gautama, Kausika-paddhati, Brahma/Visnu/Markandeya Puranas, Grhya simanta/return passages, and page-image-checked Samskara Ganapati, Samskara Kaustubha, Jyotirnibandha, Viramitrodaya Samskara Prakasha, Vriddha-Vasishtha Samhita. See source_editions_pass6.md and text_checklist_pass6.md.

## Pass6 deliverables

[blocker_resolution_pass6.md](blocker_resolution_pass6.md), [precedence_pass6.json](precedence_pass6.json), [conflicts_pass6.md](conflicts_pass6.md), [application_scope_pass6.json](application_scope_pass6.json), [text_checklist_pass6.md](text_checklist_pass6.md), [PASS6_REPORT.md](PASS6_REPORT.md).

## Master activity × factor matrix

Evidence presence only: A=typed/scan; O=secondary/unverified; U=unindexed, not permission.

|Activity|tithi|paksha|vara|nakshatra|tara_bala|chandra_bala|yoga|karana|lagna|lagna_shuddhi|masa|ayana|ritu|guru_shukra_asta|adhika_masa|kharmas|holashtak|pitru_paksha|chaturmas|panchaka|bhadra|hora|choghadiya|abhijit|rahu_kala|yamaganda|gulika|dur_muhurta|varjyam|dwi_tri_pushkara|ganda_moola|eclipses|other_doshas|apavada|regional|chandra_vasa|age|calendar_recording|deity|disha_shool|event_relative_day|procedure|ritual_direction|ritual_location|sequence|time_of_day|scope|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|sagai_vagdana|A|A|A|A|A|A|A|A|A|U|A|A|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|A|U|U|U|A|U|A|U|U|A|A|A|A|A|U|
|vivah|A|A|A|A|A|A|A|A|A|A|A|A|A|A|U|U|U|U|A|A|A|U|U|A|U|U|U|A|A|A|A|A|A|A|A|U|A|U|A|U|U|A|U|A|A|A|A|
|simantonnayana|A|A|A|A|A|A|A|A|A|A|A|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|A|A|A|U|U|A|A|U|A|A|A|A|A|A|A|
|pumsavana|A|A|A|A|U|U|U|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|garbhadhana|A|U|A|A|U|A|A|U|A|A|A|U|U|A|A|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|U|U|A|A|U|
|jatakarma|A|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|A|A|U|U|A|U|U|
|chhathi_shashthi_puja|A|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|A|U|A|A|A|A|A|A|A|
|namkarana|A|U|A|A|A|A|A|U|A|A|A|A|U|A|A|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|A|A|A|U|U|U|U|U|U|A|A|U|U|U|U|U|
|nishkramana|U|U|A|A|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|
|annaprashana|A|A|A|A|A|A|U|U|A|A|A|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|mundan_chudakarana|A|A|A|A|A|A|U|U|A|A|A|A|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|A|U|U|U|U|U|U|A|U|U|U|
|karnavedha|U|U|A|A|A|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|U|U|U|U|A|U|
|vidyarambha|A|U|U|A|A|U|U|U|A|U|A|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|A|U|U|U|U|U|
|upanayana|A|A|A|A|A|A|U|U|U|A|A|A|A|A|U|U|U|U|U|A|U|A|U|A|U|U|U|U|U|U|U|U|A|A|A|U|A|U|U|U|U|U|U|A|U|A|U|
|keshanta|U|A|U|A|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|A|U|U|U|U|U|U|A|U|U|U|
|samavartana|A|U|A|A|A|A|U|U|U|U|U|A|U|A|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|U|U|U|U|U|
|griha_pravesh_new|A|A|A|A|A|A|A|A|A|A|A|A|U|A|A|U|U|U|U|A|A|U|U|U|U|U|U|A|U|U|U|A|A|A|U|U|U|U|U|U|A|A|A|A|A|A|A|
|griha_pravesh_old|A|A|A|A|A|A|A|U|A|A|A|A|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|A|A|A|U|U|U|U|U|U|U|A|A|U|A|A|A|
|griha_pravesh_after_travel|A|A|A|A|A|A|A|U|A|A|A|A|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|A|U|U|U|U|U|U|A|A|A|U|A|A|A|
|bhoomi_pujan_shilanyas|A|A|U|A|U|U|U|U|U|A|A|U|U|U|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|A|A|A|U|U|
|vastu_shanti|U|A|U|A|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|U|U|A|U|U|
|property_purchase|A|U|A|A|A|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|vehicle_purchase|U|U|U|A|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|
|gold_jewellery_purchase|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|business_shop_opening|A|U|A|A|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|new_job|U|U|A|A|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|contracts|A|U|A|A|U|U|U|A|U|A|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|O|U|U|U|U|A|U|U|U|A|U|U|U|U|U|
|travel|A|A|A|A|A|A|A|A|A|A|A|A|A|A|A|U|U|U|U|A|U|A|U|A|U|U|U|U|U|U|A|U|A|A|A|O|U|U|A|A|A|A|A|U|A|A|A|
|surgery_medical|A|A|A|A|U|A|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|starting_medicine|U|U|A|A|A|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|sowing|U|U|A|A|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|harvest|A|U|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|well_digging|A|U|A|A|U|A|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|idol_pratishtha|A|A|A|A|A|A|U|U|A|A|A|A|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|A|A|A|U|U|
|yajna_havan|A|U|U|A|A|U|U|U|U|A|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|A|U|A|U|
|diksha|A|U|A|A|A|U|U|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|A|
|loans|A|U|A|A|U|U|A|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|legal_matters|U|U|A|A|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|cradling|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|U|U|U|U|U|A|
|upaveshana|A|U|U|A|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|
|tree_planting|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|ploughing|A|U|A|A|U|A|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|grain_storage|U|U|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|
|new_grain_eating|A|U|A|A|U|U|U|U|A|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|
|new_clothes|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|jewellery_wearing|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|jewellery_manufacture|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|cattle_trade|A|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|debt_repayment|U|U|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|shaving|A|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|medicine_preparation|A|U|A|A|A|U|A|A|A|A|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|bath_after_illness|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|bride_entry|A|U|A|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|A|U|U|U|U|A|U|
|dviragamana|U|U|A|A|U|U|U|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|royal_coronation|A|U|A|A|A|U|U|U|A|A|A|A|U|A|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|vedarambha|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|upakarma|A|U|U|A|U|U|U|U|U|U|A|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|A|A|U|U|U|U|U|A|A|U|U|A|U|U|
|boat_building|U|U|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|coin_minting|A|U|A|A|U|U|U|U|U|A|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

## Earlier passes (pass5 corpus overview retained below verbatim)

# Muhurta activity corpus — pass5

2026-11-12 07:50 IST

Targeted research, not a complete classifier. All 1228 pass4 IDs retained unchanged; 375 new records; architecture untouched; no commits.

## Current counts

```json

{
  "activities": 59,
  "activity_records": 1603,
  "pass4_baseline_records": 1228,
  "existing_ids_retained": 1228,
  "new_evidence_records_pass5": 375,
  "new_status_counts": {
    "P": 322,
    "W": 2,
    "T": 51
  },
  "changed_existing_records": 0,
  "precedence_edges_pass5": 17,
  "source_activity_cells": 190,
  "scan_supported_source_activity_cells": 65,
  "full_activity_certificates": 0
}

```

## Pass5 blocker deltas (research items)

|Activity|not found p4→p5|partial p4→p5|nf→partial (general-only)|
|---|---|---|---|
|sagai_vagdana|42→26|7→23|16 (4)|
|simantonnayana|32→27|62→67|5 (4)|
|chhathi_shashthi_puja|39→35|16→20|4 (1)|
|griha_pravesh_new|31→21|48→58|10 (4)|
|griha_pravesh_old|43→39|8→12|4 (4)|
|griha_pravesh_after_travel|44→40|6→10|4 (1)|
|vivah|30→15|45→60|15 (1)|
|travel|39→21|34→52|18 (0)|

## Pass5 sources

Grhya Sutras (GRETIL/TITUS, 17 witnesses), Vivahapatala, Brhadyatra, Narada Purana 1.56, Agni Purana, Garuda Purana, RV/AV/Ramayana/MBh/Kumarasambhava (narrative only), and page-image-checked Samskara Ganapati, Samskara Ratnamala, Muhurta Prakasha, Shighrabodha. See source_editions_pass5.md and text_checklist_pass5.md.

## Pass5 deliverables

[blocker_resolution_pass5.md](blocker_resolution_pass5.md), [precedence_pass5.json](precedence_pass5.json), [conflicts_pass5.md](conflicts_pass5.md), [application_scope_pass5.json](application_scope_pass5.json), [text_checklist_pass5.md](text_checklist_pass5.md), [PASS5_REPORT.md](PASS5_REPORT.md).

## Master activity × factor matrix

Evidence presence only: A=typed/scan; O=secondary/unverified; U=unindexed, not permission.

|Activity|tithi|paksha|vara|nakshatra|tara_bala|chandra_bala|yoga|karana|lagna|lagna_shuddhi|masa|ayana|ritu|guru_shukra_asta|adhika_masa|kharmas|holashtak|pitru_paksha|chaturmas|panchaka|bhadra|hora|choghadiya|abhijit|rahu_kala|yamaganda|gulika|dur_muhurta|varjyam|dwi_tri_pushkara|ganda_moola|eclipses|other_doshas|apavada|regional|chandra_vasa|age|calendar_recording|deity|disha_shool|event_relative_day|procedure|ritual_direction|ritual_location|sequence|time_of_day|scope|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|sagai_vagdana|A|A|A|A|A|A|A|A|A|U|A|A|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|A|U|U|U|A|U|A|U|U|A|A|A|A|A|U|
|vivah|A|A|A|A|A|A|A|A|A|A|A|A|A|A|U|U|U|U|A|A|A|U|U|A|U|U|U|A|A|A|A|A|A|A|A|U|A|U|A|U|U|A|U|A|A|A|A|
|simantonnayana|A|A|A|A|A|A|A|A|A|A|A|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|A|A|A|U|U|U|U|U|U|U|U|A|U|A|A|
|pumsavana|A|A|A|A|U|U|U|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|garbhadhana|A|U|A|A|U|A|A|U|A|A|A|U|U|A|A|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|U|U|A|A|U|
|jatakarma|A|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|A|A|U|U|A|U|U|
|chhathi_shashthi_puja|A|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|A|U|A|A|A|A|A|A|A|
|namkarana|A|U|A|A|A|A|A|U|A|A|A|A|U|A|A|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|A|A|A|U|U|U|U|U|U|A|A|U|U|U|U|U|
|nishkramana|U|U|A|A|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|
|annaprashana|A|A|A|A|A|A|U|U|A|A|A|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|mundan_chudakarana|A|A|A|A|A|A|U|U|A|A|A|A|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|A|U|U|U|U|U|U|A|U|U|U|
|karnavedha|U|U|A|A|A|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|U|U|U|U|A|U|
|vidyarambha|A|U|U|A|A|U|U|U|A|U|A|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|A|U|U|U|U|U|
|upanayana|A|A|A|A|A|A|U|U|U|A|A|A|A|A|U|U|U|U|U|A|U|A|U|A|U|U|U|U|U|U|U|U|A|A|A|U|A|U|U|U|U|U|U|A|U|A|U|
|keshanta|U|A|U|A|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|A|U|U|U|U|U|U|A|U|U|U|
|samavartana|A|U|A|A|A|A|U|U|U|U|U|A|U|A|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|U|U|U|U|U|
|griha_pravesh_new|A|A|A|A|A|A|A|A|A|A|A|A|U|A|A|U|U|U|U|A|A|U|U|U|U|U|U|A|U|U|U|U|A|A|U|U|U|U|U|U|A|A|A|A|A|A|A|
|griha_pravesh_old|U|U|U|A|U|A|A|U|U|U|A|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|
|griha_pravesh_after_travel|U|U|U|A|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|U|A|U|A|
|bhoomi_pujan_shilanyas|A|A|U|A|U|U|U|U|U|A|A|U|U|U|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|A|A|A|U|U|
|vastu_shanti|U|A|U|A|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|U|U|A|U|U|
|property_purchase|A|U|A|A|A|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|vehicle_purchase|U|U|U|A|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|
|gold_jewellery_purchase|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|business_shop_opening|A|U|A|A|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|new_job|U|U|A|A|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|contracts|A|U|A|A|U|U|U|A|U|A|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|O|U|U|U|U|A|U|U|U|A|U|U|U|U|U|
|travel|A|A|A|A|A|A|A|A|A|A|A|A|A|A|A|U|U|U|U|A|U|A|U|A|U|U|U|U|U|U|A|U|A|A|A|O|U|U|A|A|A|A|A|U|A|A|A|
|surgery_medical|A|A|A|A|U|A|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|starting_medicine|U|U|A|A|A|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|sowing|U|U|A|A|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|harvest|A|U|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|well_digging|A|U|A|A|U|A|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|idol_pratishtha|A|A|A|A|A|A|U|U|A|A|A|A|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|A|A|A|U|U|
|yajna_havan|A|U|U|A|A|U|U|U|U|A|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|A|U|A|U|
|diksha|A|U|A|A|A|U|U|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|A|
|loans|A|U|A|A|U|U|A|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|legal_matters|U|U|A|A|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|cradling|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|U|U|U|U|U|A|
|upaveshana|A|U|U|A|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|
|tree_planting|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|ploughing|A|U|A|A|U|A|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|grain_storage|U|U|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|
|new_grain_eating|A|U|A|A|U|U|U|U|A|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|
|new_clothes|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|jewellery_wearing|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|jewellery_manufacture|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|cattle_trade|A|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|debt_repayment|U|U|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|shaving|A|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|medicine_preparation|A|U|A|A|A|U|A|A|A|A|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|bath_after_illness|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|bride_entry|A|U|A|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|A|U|U|U|U|A|U|
|dviragamana|U|U|A|A|U|U|U|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|
|royal_coronation|A|U|A|A|A|U|U|U|A|A|A|A|U|A|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|vedarambha|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|upakarma|A|U|U|A|U|U|U|U|U|U|A|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|A|A|U|U|U|U|U|A|A|U|U|A|U|U|
|boat_building|U|U|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|
|coin_minting|A|U|A|A|U|U|U|U|U|A|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

## Earlier passes (pass4 corpus overview retained below verbatim)

# Muhurta activity corpus — pass4

2026-11-07 09:44 IST

Targeted research, not a complete classifier. All1173 pass3 IDs retained; architecture untouched. Primary scope/exception/precedence findings are separate from implementation.

## Current counts

```json

{
  "activities": 59,
  "activity_records": 1228,
  "pass3_baseline_records": 1173,
  "existing_ids_retained": 1173,
  "new_evidence_records": 45,
  "new_split_children": 10,
  "new_records": 55,
  "changed_existing_records": 223,
  "record_change_events_pass4": 278,
  "source_bundle_parents_total": 126,
  "precedence_exception_edges": 25,
  "source_activity_cells": 87,
  "scan_supported_source_activity_cells": 56,
  "full_activity_certificates": 0,
  "blocker_summary": {
    "research_items": 599,
    "implementation_items": 11,
    "total_items": 610,
    "by_activity_research_only": {
      "sagai_vagdana": {
        "not found": 42,
        "partial": 7,
        "unstated in the sources": 2,
        "resolved": 0
      },
      "simantonnayana": {
        "partial": 62,
        "not found": 32,
        "unstated in the sources": 7,
        "resolved": 2
      },
      "chhathi_shashthi_puja": {
        "partial": 16,
        "not found": 39,
        "unstated in the sources": 9,
        "resolved": 0
      },
      "griha_pravesh_new": {
        "partial": 48,
        "not found": 31,
        "unstated in the sources": 19,
        "resolved": 1
      },
      "griha_pravesh_old": {
        "not found": 43,
        "partial": 8,
        "unstated in the sources": 2,
        "resolved": 0
      },
      "griha_pravesh_after_travel": {
        "not found": 44,
        "partial": 6,
        "resolved": 0,
        "unstated in the sources": 0
      },
      "vivah": {
        "partial": 45,
        "not found": 30,
        "unstated in the sources": 21,
        "resolved": 2
      },
      "travel": {
        "partial": 34,
        "not found": 39,
        "unstated in the sources": 8,
        "resolved": 0
      }
    },
    "research_status_counts": {
      "not found": 300,
      "partial": 226,
      "unstated in the sources": 68,
      "resolved": 5
    },
    "implementation_status_counts": {
      "partial": 11
    }
  }
}

```

## Main targeted findings

-Sagai: MC6.10 kanya-varana differs from6.11 vara-vriti; auspicious-day/performer clause belongs to groom selection. Modern ring engagement equivalence remains unverified.

-Simanta: source-specific month, first/every-pregnancy and hardship/postpartum branches preserved;6/8/12 omitted-ghatika anchor remains unstated. Raman month-over-combustion is explicit and limited.

-Chhathi: neonatal sixth/seventh-night family custom differs from monthly lunar Shashthi and fifth-day Jivanti. Paddhati first-yama and quoted pradosha priority is unstated; no invented planetary cancellations.

-House entry: new/old/rebuilt/return/emergency branches separate. Asta waiver does not silently remove roof/door/Vastu or all tithi rules. Taurus-navamsha Raman exception is distinct from Ganapati good-navamsa/upachaya exception.

-Vivah: exact Venus6/Mars8/Moon6/8 targets linked. Piyushadhara explicitly argues specific-over-general for godhuli; other sources not forced to agree. Nirnayasindhu’s historical category/school month hierarchy remains scoped to that discussion.

-Travel: urgent parigha exception PRESERVES Disha Shool; royal same-day entry/departure has a separately stated waiver and entry-time priority. Ganapati supplies independent Shool remedies and distance classes; Raman’s ordinary short trip is not automatically12yojanas.

## Blocker status by activity

Counts below cover599 research items.11 implementation items are separately partial. Resolved means the listed source questions, not full activity closure.

|Activity|Resolved|Partial|Unstated|Not found|

|---|---:|---:|---:|---:|

|sagai_vagdana|0|7|2|42|

|simantonnayana|2|62|7|32|

|chhathi_shashthi_puja|0|16|9|39|

|griha_pravesh_new|1|48|19|31|

|griha_pravesh_old|0|8|2|43|

|griha_pravesh_after_travel|0|6|0|44|

|vivah|2|45|21|30|

|travel|0|34|8|39|

## Applicability / apavada / precedence deliverables

[application_scope_pass4.json](application_scope_pass4.json); [precedence_pass4.json](precedence_pass4.json); [blocker_resolution_pass4.md](blocker_resolution_pass4.md) and JSON/TSV. No source silence is treated as approval. Numeric windows and operational tradition binding remain unknown unless separately cited.

## General/shared rules — retained prior text

The following earlier shared-rule/proposed architecture sections are historical evidence/context, not an endorsement of resolving conflicts. New pass3 witness distinctions and gaps govern current completeness statements.

## 2. Proposed lossless rule architecture (Interp.; design, not historical quotation)

Store evidence before decisions. Separate (1) source witness/edition, (2) exact passage, (3) attributed authority, (4) proposed reading, (5) activity/stage/person/region applicability, (6) astronomical inputs, (7) logical predicate, (8) effect: require/prefer/forbid/neutral, (9) exception and precise target, (10) conflicts. Keep versioned assertions rather than one blended allowlist.

Minimum future atomic record: `rule_id, activity_id, stage, factor_tags[], source_work, witness_id, edition, chapter, verse, printed_page, pdf_page, url, quote_kind, quote_language, short_quote, interpretation, verification_level, predicate_ast, effect, subject, prerequisites, region_as_written, regional_mapping_status, calendar_convention, alternative_group, cancels_rule_ids[], conflict_ids[], uncertainty, reviewer`. The present JSON preserves source/reading but is **not yet atomized or type-complete**.

Use a nonbinary evaluation: **pass / fail / unknown / conflicting / not-applicable**. No source = unknown, never pass. Do not turn `prefer` into `require`. Do not combine competing authorities by union or intersection without an explicit user-selected school. `some authors` is a separate alternative group. An apavada cancels named defects only; it does not erase every other factor. Distinguish mandatory event-triggered rites from elective/postponed rites. Preserve both a quoting work and its quoted authority: Nirnayasindhu quoting Vasishtha is not direct verification of Vasishtha-samhita.

Astronomical calculations are a separate clean-room layer. Define location, timezone, sunrise/day boundary, sunrise model, ayanamsha, lunar-month convention (amanta/purnimanta), solar vs lunar month, 27/28-star mode, tithi numbering, endpoint inclusivity, fixed vs proportional ghati and interval splitting before coding. Compute actual factor-change boundaries; a printed calendar date is not an all-day approval. No ephemeris or licensed implementation was used here.

Do not conflate: Abhijit nakshatra / midday Abhijit; vara / planetary hora / rashi hora; natal chandrabala / travel chandra-vasa; dishashula / parigha / yogini / facing Venus; upanayana / samavartana; gold buying / wearing / manufacture; surgery / starting drugs / preparing drugs; well digging / water consecration; new-house / old-house / return-entry; civil / royal military travel; Dhanishtha-panchaka / arithmetic panchaka / five-arrow bāṇa.

## 3. Shared-rule register

All prose in this section is **Interp.** unless explicitly introduced as VQ. MC citations refer to [Muhurttacintamani, typed Wikisource witness](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः), printed edition unspecified. BS refers to the [GRETIL Brhatsamhita](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm), chapter numbering as that witness, not assumed identical to Kern.

### G01. Tithi classes, paksha, vara
MC1.4: nanda/bhadra/jaya/rikta/purna classes; corresponding auspicious weekday association Friday/Wednesday/Tuesday/Saturday/Thursday. The same verse ranks groups differently in bright/dark fortnight; the exact group subdivision requires commentary, not a single all-purpose list. Bhadra **tithi class** is not Vishti/Bhadra **karana**. Activity-specific rikta exclusions are not universal: surgery/debt repayment and hostile acts can prefer them. BS98 gives deity/activity-specific tithi uses. No universal auspicious tithi/paksha/weekday whitelist is justified.

MC1.20–22 distinguish combined tithi–weekday–star defects and activity-specific combinations: Tuesday Ashvini for house-entry, Saturday Rohini for travel, Thursday Pushya for marriage. MC1.31 assigns geographical scope to compound kuyogas; exact scope and readings require print/commentary verification. Generic weekday bans in modern compilations must not override these activity rules silently.

### G02. Nakshatra classes and activities
MC2.2–8: **dhruva** Rohini + three Uttaras; **chara** Swati/Punarvasu/Shravana/Dhanishtha/Shatabhisha; **ugra** three Purvas/Bharani/Magha; **mishra** Vishakha/Krittika; **kshipra** Hasta/Ashvini/Pushya/**Abhijit**; **mrdu** Mrigashira/Revati/Chitra/Anuradha; **tikshna** Mula/Jyeshtha/Ardra/Ashlesha. Corresponding weekday natures Sun/Mon/Tue/Wed/Thu/Fri/Sat are given there. Fixed work, motion, hostile work, mixed/fire, quick/trade/arts, friendly/ornamental and harsh work have different uses; no single good/bad-star boolean is lossless.

BS97.6–13 has analogous classes, but BS97.9 lists only Hasta/Ashvini/Pushya as kshipra. Abhijit inclusion is a witness difference (C01). MC2.9 additionally classifies upward/downward/transverse activities. Detailed application of that second classification is not yet extracted.

### G03. Tara-bala and chandra-bala
MC4.11–13: ninefold cycle from natal star, repeated three times: janma/sampat/vipat/kshema/pratyari/sadhaka/vadha/maitra/atimitra. The verse has round-specific exclusions, partial restrictions and remedies. Do not implement `reject 1,3,5,7 forever` as if that were the complete text. MC5.32 gives a Moon-strength tara exception for shaving/travel; MC5.45 explicitly favours janma factors for a scoped upanayana case. NS annaprashana quotes Vasishtha favouring janma-star in annaprashana/upanayana/coronation. Naming at its principal prescribed time has a distinct exemption in DS.

Raman III pp17–23 (OCR preliminary): count natal-to-election star inclusively, ninefold remainder; Moon6/8/12 from natal sign adverse, partial tara intervals/remedies and female-marriage birth-star exception. OCR contains `0` for `9` and `G` for `6`: never execute raw OCR. MC4.7–8 also qualify lunar strength by conjunction, aspect, dignity and fortnight; no universal chandra-bala truth table has been fully collated. MC5.9 distinguishes woman's Moon for marriage/pregnancy rites versus husband's for other rites. Which person's birth data applies is an explicit rule input.

### G04. Nitya yoga and other meanings of yoga
MC1.34–35 rejects vyatipata/vaidhriti and specifies partial periods: Vishkambha and Vajra first3 ghatis, Shula5, Ganda/Atiganda6, Vyaghata9, Parigha first half. Preserve units and offsets. These are not the same as Anandadi yogas (MC1.23–26), Raviyoga1.27, Sarvarthasiddhi1.28–29, compound weekday–tithi–star yogas, or planetary yogas. A `yoga` field needs a namespace.

MC1.41–42 explicitly preserves opinions about cancellation, good Moon, waiting a yama, journey-only condemnation and lagna purity. VQ MC1.42: “अयोगे सुयोगोऽपि चेत्”. This does not justify an unscoped global priority switch. Raman marriage scan confirms printed **Dhruva** in the rejected-yoga list; not an OCR-only issue. No correction to Vaidhriti is made.

### G05. Karana: activity-specific, not blanket fixed-karana rejection
BS99.3–5: Bava stable/movable/pushti; Balava dharmic works; Kaulava friendship/choice; Taitila household support; Gara agriculture/sowing/house-related work; Vanij trade/stable work. Vishti unsuitable for auspicious work but usable in hostile/poison/fire/enemy actions. **Fixed karanas also have positive scopes**: Shakuni medicine/root/mantra; Chatushpada cattle/ancestral; Naga stable/harsh; Kimstughna auspicious/ishti/pushti. VQ BS99.5: “auṣadhādi śakunau mūlāni mantrās tathā” (typed encoding retained). A blanket rejection of all fixed karanas loses classical rules.

### G06. Bhadra / Vishti halves, face/tail and locus
MC1.43 places Vishti in Shukla8/full Moon first half,4/11 second; Krishna3/10 second,7/14 first. MC1.44 distinguishes face/tail and day/night placement; its numeric face/tail schedule is NOT yet safely decoded. MC1.45 assigns loka by Moon-sign groups; **the sign-group cryptogram remains uncollated**, so no executable locus table is supplied. Do not infer face/tail exemption from karana name alone, nor import funeral use into marriage. Narada's general karana chapter supplies a stricter maxim, but the electronic dump is corrupt and not an edition-verified contradiction.

### G07. Lagna and lagna-shuddhi
MC2.44 is a broad commencement combination: lagna in upachaya, strength/benefic relationship,12/8 purity, Moon3/6/10/11. Its wording is not a substitute for each activity's lagna-shuddhi: annaprashana10 clear (5.18), karnavedha8 clear(5.25), marriage jamitra/Mars8/Venus6 and exceptions(6.67,86–91), house-entry4/8 clear(13.4), medicine12/7/8 clear(2.15), loans5/8/9 clear(2.27). Fixed, movable and dual preferences differ by act. Do not make `empty8` a universal predicate.

MC6.43 has three gandantas;6.44 kartari;6.46–48 natal8/12/navamsha issues;6.81–83 blind/deaf/crippled lagnas with alternative descriptions and cancellation. MC1.18–19 geographically limit empty-month/tithi/lagna and blind/deaf/crippled-lagna rules. Exact lagna-tyajya numeric windows in Raman II p14 remain OCR-only and are not yet executable.

### G08. Masa, ayana, ritu, adhika and kshaya
MC3.20 defines adhika lunar month by absence of solar ingress and kshaya by two ingresses. Do not infer month identity from a civil calendar month. MC5.26 names rites barred in dakshinayana, including deity/water consecration, marriage, initial fire establishment, house-entry, chaula, coronation and upanayana. MC2.61 prescribes uttarayana/Shukla for deity/water consecration, with own-deity star/tithi exceptions. NS quotes Vaikhanasa allowing named deities also in dakshinayana; it is a scoped exception, not wholesale repeal.

DS [adhikamasa section](https://www.transliteral.org/pages/z80422022058/view), Marathi typed edition unspecified: elective/postponed rites differ from immediate naimittika acts; delayed naimittika acts may require clean month; famine agrayana exception. MC1.46–47 lists affected rites rather than saying every activity is prohibited. No complete ritu table has been extracted. NS house-building explicitly distinguishes solar/lunar months and building type; copy the author's scope explanation, not a guessed modern kharmas policy.

### G09. Guru/Shukra asta, infancy and old age
MC1.46–47: specifically enumerated reservoir/garden/building start, consecration, vrata start/end, bride-entry, major gifts, agrayana/upakarma/Veda-vrata, delayed infant samskaras, diksha, upanayana, marriage, mundan, first deity/pilgrimage, sannyasa/agni acceptance, royal encounter/coronation, travel, samavartana, ear piercing and other named rites are subject to Guru/Shukra infancy/old age/asta and deficient/intercalary month restrictions. The exact compound list needs commentary; do not broaden it to every purchase.

MC5.27–28 gives alternative infancy/old-age margins and urgent concessions (10/7/3-day alternatives appear). The full planet/direction/margin mapping is NOT safely normalized here. MC5.26 also mentions Ketu rising and author variants. **Asta is not identical to retrogression, debility or planetary war**, which have separate clauses. No angular combustion model is derived or supplied. Raman simanta and annaprashana combustion exemptions are now scan-checked; Piyushadhara simanta commentary independently quotes the month-prescribed-rite exemption. MC13.2 old/emergency entry exemption is directly typed.

### G10. Kharmas, Holashtak, Pitru Paksha, Chaturmas
No source-verified universal four-period blackout applies to all59 activities in this tranche. MC1.40 gives Holika-preceding eight days for marriage and similar work **on Vipasha/Iravati/Shutudru banks and at Tripushkara**. VQ: “विपाशेरावतीतीरे”. Do not silently expand ancient named geography to all North India or all India. Exact modern geographical mapping remains U.

MC references to **pitrdina/parents' shraddha day** do not establish a fortnight-wide Pitru Paksha prohibition for every activity. Drik's vehicle page explicitly withholds dates in Pitru Paksha; preserve as that modern activity rule. Hari-sleep exclusions occur in particular samskara/consecration passages; Chaturmasya can also mean a ritual named in the asta list, not automatically the four-month blackout. Kharmas term/complete regional calendar not independently verified; NS building-start [section](https://www.transliteral.org/pages/z130731000349/view) quotes rejection of Sun in Sagittarius/Pisces/Gemini/Virgo for that building context, which is not proof of the same rule for all activities.

### G11. Panchaka is not one phenomenon
MC2.48 concerns funeral/death-context five stars when Moon Aquarius/Pisces, with construction/roofing/bed and other named restrictions in a compound list needing commentary. MC6.72–74 explicitly calls its arithmetic **bāṇa** South-famous and gives activity/time-dependent uses. Raman III pp19–22 arithmetic panchaka is now scan-checked (WINDOW-017), with source-specific activity avoidances; Krishna/month tithi indexing still needs clarification. These are distinct named algorithms with indexing issues; do not merge them into a single `is_panchaka` switch. Death-rite urgency/ashaucha conditions must not be reused for elective housewarming.

### G12. Dwi/tri-pushkara
MC2.50: Bhadra tithis2/7/12 + Sunday/Tuesday/Saturday + Vishakha/Uttara Phalguni/Purva Bhadrapada/Punarvasu/Krittika/Uttara Ashadha constitute tripushkara; Dhanishtha/Chitra/Mrigashira under the same weekday/tithi conditions give double. The verse describes repetition of death/loss/growth; this is not universally good. MC2.19 specifically permits tripushkara in ornament manufacture. Delayed symbolic funeral has a separate rejection in2.51. Exact boundary handling and alternatives remain uncollated.

### G13. Ganda-mula / gandanta
MC6.43 defines nakshatra junction end/start two ghatis, rashi junction half-ghati, fulla-end/nanda-start tithi one ghati. MC2.53 attributes different **abhukta-mula** extents to Narada,Vasishtha,Brhaspati;2.54 adds another opinion. These must not be collapsed into the6-star popular ganda-mula birth category. MC marriage explicitly accepts Mula/Magha under other conditions; a blanket ban loses source rules. Harmful historical infant-abandonment statements are not adopted as advice or application behaviour.

### G14. Eclipses and other celestial disturbances
MC1.32–33: pre-eclipse3-day restriction, surrounding-day conditions for eclipsed rise/set, and eclipse-star exclusion6/3/1 month for full/half/quarter obscuration. Preserve exact astronomy and scope; these are not the same as modern visibility-dependent sutak hours. MC6.108–110 marriage list additionally names eclipse/war/comet/afflicted/utpata stars and other doshas. MC1.32 includes utpata-specific days. Site-specific visibility, obscuration endpoint interpretation and separate sutak rules are U here.

### G15. Hora, choghadiya, Abhijit
MC1.55–56 gives planetary-hora computation and weekday/star-lord analogies; it retains directional shula/parigha. Full algorithm not normalized here. Distinguish planetary hora from varga hora in6.40–42.

[Drik choghadiya notes](https://www.drikpanchang.com/muhurat/choghadiya.html): divide sunrise-to-sunset and sunset-to-next-sunrise into8 each, not fixed90-minute intervals. Amrit/Shubh/Labh/Char broadly good, Rog/Kaal/Udveg broadly adverse, but government/Udveg, wealth-accumulation/Kaal, war/enemy-defeat/Rog are explicit activity exceptions. Vaar Vela/Kaal Vela/Kaal Ratri overlap is rejected even in an auspicious slot. Complete day/night arrays and observed VaarVela/KaalVela/KaalRatri indices are now serialized in WINDOW-004/005; Saturday carries two indices in two tables. No pan-Gujarati universal inheritance is claimed.

[Drik Abhijit notes](https://www.drikpanchang.com/muhurat/daily/abhijit-muhurat.html): eighth of15 equal daytime intervals around solar midday, duration variable. Not Wednesday and not marriage/upanayana per this modern page. MC6.54 independently prohibits Wednesday Abhijit muhurta; MC6.55's Abhijit **star** is different. Narada blog permits marriage in Abhijit (C07). The Drik prose example has an arithmetic inconsistency (C09), not a reason to change the astronomical formula silently.

### G16. Rahu-kala, yamaganda, gulika, durmuhurta
[Drik Rahu notes](https://www.drikpanchang.com/tutorials/panchang-utilities/rahu-kalam.html) describe daytime-only duration and several methods, most commonly yamardha=1/8 daylight, emphasizing South India. It disputes simple overlap priority while its choghadiya page recommends rejecting overlap (C08). Modern secondary weekday arrays are now recorded in WINDOW-001/002/003, explicitly1-based Sun→Sat; no new classical attribution is claimed. Do not mistake MC yamaghanta, kulika, kala-vela, half-yama calculations for identical modern time windows solely from similar names.

MC6.52–54 names15 day and15 night muhurtas and weekday prohibited ones: Sun Aryaman; Mon Brahma/Rakshasa; Tue Pitrya/Agneya; Wed Abhijit; Thu Apa/Rakshasa; Fri Brahma/Pitrya; Sat Isha/Sarpa. Need map each name to day/night sequence and proportional duration before generating clock windows; a hardcoded12:00 slot is not justified. MC1.37–39 and6.64–65 contain further weekday interval rules not decoded. NS debt repayment can use kulika; this is an activity exception to generic adverse language.

### G17. Varjyam / visha-ghati
MC6.49–51 encoded offsets are broken in the typed witness;6.51 specifies4-nadi base windows scaled by actual star duration divided60. Raman II p15 table is now scan-checked: printed Bharani4/Uttara1/Mula20 and other differences are preserved in WINDOW-016/P2-C09, not repaired. MC/Piyushadhara numeric offsets and proportional formula now scan-checked in WINDOW-008. Raman printed table separately checked in WINDOW-016; its unusual digits and conflicts are preserved, not repaired. Preserve star-start, elapsed fraction, duration, formula/witness and endpoints as separate data. A blanket whole-star exclusion is not equivalent.

### G18. Travel direction: dishashula, yogini, chandra-vasa
MC11.10 shula: E Jyeshtha/Mon/Sat; S Purva Bhadrapada/Thu; W Rohini/Sun/Fri; N Uttara Phalguni/Tue/Wed. MC11.37–38 have necessary-travel and all-direction star exceptions,11.54 time-of-day direction exceptions,11.80–81 same-day royal departure-entry exemption. Retain royal/civil distinction.

Unidentified [typed travel compilation vv27–34](https://www.transliteral.org/pages/z130617044118/view), W attribution only: yogini tithi1/9 E,2/10 N,3/11 SE,4/12 SW,5/13 S,6/14 W,7/15 NW,8/amavasya NE. Civil travel left/behind good; conquest travel may accept right. This is not direct Jyotirnibandha collation. A modern institutional Chandra-vasa direction table is now recorded in WINDOW-012 (not a primary-text validation), separate from natal chandra-bala. Travel chapter's vāma/prstha Moon clause is located atMC11.111 but not normalized into a chandra-vasa table.

### G19. Region and apavada must be first-class
Explicit ancient regions include Madhyadesha,Gauda,Malava,Huna,Vanga,Khasha,Kalinga,Gurjara,Kuru/Bahlika,Saurashtra/Shalva and river-bounded areas (MC1.18–19,31,40,49–53;4.5;6.63,69). Preserve **as written**, not guessed modern states. Gujarati is a language/modern practice profile, not synonymous with all ancient Gurjara or Saurashtra rules. Tamil/Andhra/Karnataka marriage-month differences in VIVAH-010 are now Raman scan-checked. A North/South/Gujarati fully validated profile remains U. Every regional/apavada item needs a target rule and subject; no universal precedence list is extracted.





## Master activity × factor matrix

Evidence presence only: A=typed/scan; O=secondary; U=unindexed, not permission.

|Activity|tithi|paksha|vara|nakshatra|tara_bala|chandra_bala|yoga|karana|lagna|lagna_shuddhi|masa|ayana|ritu|guru_shukra_asta|adhika_masa|kharmas|holashtak|pitru_paksha|chaturmas|panchaka|bhadra|hora|choghadiya|abhijit|rahu_kala|yamaganda|gulika|dur_muhurta|varjyam|dwi_tri_pushkara|ganda_moola|eclipses|other_doshas|apavada|regional|chandra_vasa|age|calendar_recording|deity|disha_shool|event_relative_day|procedure|ritual_direction|ritual_location|sequence|time_of_day|scope|

|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

|sagai_vagdana|U|U|A|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|A|U|U|

|vivah|A|A|A|A|A|U|A|U|U|A|A|A|A|U|U|U|U|U|U|A|U|U|U|A|U|U|U|U|A|U|U|U|A|A|A|U|U|U|U|U|U|U|U|A|U|U|A|

|simantonnayana|A|A|A|A|A|A|U|U|A|A|A|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|A|U|U|U|U|U|U|U|U|A|U|U|A|

|pumsavana|A|A|A|A|U|U|U|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|

|garbhadhana|A|U|A|A|U|A|A|U|A|A|A|U|U|A|A|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|U|U|A|A|U|

|jatakarma|A|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|A|A|U|U|A|U|U|

|chhathi_shashthi_puja|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|A|U|A|A|U|A|U|A|A|

|namkarana|A|U|A|A|A|A|A|U|A|A|A|A|U|A|A|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|A|A|A|U|U|U|U|U|U|A|A|U|U|U|U|U|

|nishkramana|U|U|A|A|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|

|annaprashana|A|U|A|A|A|A|U|U|A|A|A|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|

|mundan_chudakarana|A|A|A|A|A|A|U|U|A|A|A|A|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|A|U|U|U|U|U|U|A|U|U|U|

|karnavedha|U|U|A|A|A|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|U|U|U|U|A|U|

|vidyarambha|A|U|U|A|A|U|U|U|A|U|A|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|A|U|U|U|U|U|

|upanayana|A|A|A|A|A|A|U|U|U|A|A|A|A|A|U|U|U|U|U|A|U|A|U|A|U|U|U|U|U|U|U|U|A|A|A|U|A|U|U|U|U|U|U|A|U|A|U|

|keshanta|U|A|U|A|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|A|U|U|U|U|U|U|A|U|U|U|

|samavartana|A|U|A|A|A|A|U|U|U|U|U|A|U|A|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|U|U|U|U|U|

|griha_pravesh_new|A|U|A|A|A|A|U|U|A|A|A|A|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|A|U|U|A|

|griha_pravesh_old|U|U|U|A|U|U|U|U|U|U|A|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|

|griha_pravesh_after_travel|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|A|

|bhoomi_pujan_shilanyas|U|U|U|A|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|A|A|U|U|

|vastu_shanti|U|U|U|A|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|U|U|A|U|U|

|property_purchase|A|U|A|A|A|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|vehicle_purchase|U|U|U|A|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|

|gold_jewellery_purchase|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|business_shop_opening|A|U|A|A|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|new_job|U|U|A|A|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|contracts|A|U|A|A|U|U|U|A|U|A|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|O|U|U|U|U|A|U|U|U|A|U|U|U|U|U|

|travel|A|U|U|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|A|U|A|U|A|U|U|U|U|U|U|U|U|O|A|A|O|U|U|U|A|U|U|A|U|U|U|A|

|surgery_medical|A|A|A|A|U|A|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|starting_medicine|U|U|A|A|A|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|sowing|U|U|A|A|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|harvest|A|U|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|well_digging|A|U|A|A|U|A|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|

|idol_pratishtha|A|A|A|A|A|A|U|U|A|A|A|A|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|A|A|A|U|U|

|yajna_havan|A|U|U|A|A|U|U|U|U|A|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|A|U|A|U|A|U|

|diksha|A|U|A|A|A|U|U|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|A|

|loans|A|U|A|A|U|U|A|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|legal_matters|U|U|A|A|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|

|cradling|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|A|U|U|U|U|U|A|

|upaveshana|A|U|U|A|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|

|tree_planting|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|ploughing|A|U|A|A|U|A|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|grain_storage|U|U|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|

|new_grain_eating|A|U|A|A|U|U|U|U|A|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|

|new_clothes|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|

|jewellery_wearing|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|

|jewellery_manufacture|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|cattle_trade|A|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|debt_repayment|U|U|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|

|shaving|A|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|

|medicine_preparation|A|U|A|A|A|U|A|A|A|A|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|bath_after_illness|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|bride_entry|A|U|A|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|U|U|U|U|U|U|A|U|U|U|U|U|U|

|dviragamana|U|U|A|A|U|U|U|U|A|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|

|royal_coronation|A|U|A|A|A|U|U|U|A|A|A|A|U|A|A|U|U|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|vedarambha|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|upakarma|A|U|U|A|U|U|U|U|U|U|A|U|U|A|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|A|A|A|A|U|U|U|U|U|A|A|U|U|A|U|U|

|boat_building|U|U|A|A|U|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

|coin_minting|A|U|A|A|U|U|U|U|U|A|U|U|U|A|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|U|

## Earlier conflicts and editions — preserved verbatim

Historical C01–C19 and S01–S13 are retained below without resolution. Confidence/completeness statements are supplemented by the current pass3 register; earlier statements that Ganapati/Narada were not extracted are historical only.

## 6. Conflicts and variants register — do not resolve

Quoted spans are intentionally short. VQ is the wording of the named electronic witness, not a claim of print collation. “Variant” can mean explicit alternative, scoped exception, textual difference or translation discrepancy, not necessarily a contradiction in the underlying tradition. OCR-only pairs are labelled preliminary and are NOT counted as verbatim scan verification.

### C01. Abhijit inclusion in kshipra stars (textual difference)
- VQ [MC2.6](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः): “हस्ताश्विपुष्याभिजितः”.
- VQ [BS97.9](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm): “hasta^aśvina^puṣyāḥ”.
- Interp.: the first includes Abhijit; the second lists3. Preserve27/28-star convention and edition apparatus; no union default.

### C02. Simanta month and weekdays (source differences)
- VQ MC5.8: “सीमन्तोऽष्टमषष्ठमासि”; “जीवार्कारदिने”.
- Interp. Raman VII pp57–58, OCR only:5/7 months, Mon/Wed/Thu/Fri, unlike MC6/8 and Sun/Tue/Thu. **No verified verbatim Raman quote yet.**
- DS typed Marathi simanta section gives4/8/6/5/9-month options and postbirth fallback; a separate alternative family, not forced reconciliation. [DS witness](https://www.transliteral.org/pages/z80512015839/view).

### C03. Samavartana weekday (direct alternative)
- VQ MC5.60: “व्रतोक्तदिवसादौ हि समावर्तनमिष्यते”. MC5.40 listsSun/Wed/Thu/Fri/Mon.
- VQ [NS III, Samavartana, Sureshvara](https://www.transliteral.org/pages/z130726003514/view): “भौमभानुजयोर्वारेनक्षत्रेचव्रतोदिते”.
- Interp.: NS's quoted authority saysTue/Sat; MC imports upanayana day. Preserve both and the quotation chain.

### C04. Annaprashana janma-star (explicit some-authors vs quoted Vasishtha)
- VQ MC5.18: “मैत्राम्बुपानिलजनुर्भमसच्च केचित्”.
- VQ [NS III, Annaprashana, Vasishtha](https://www.transliteral.org/pages/z130710001733/view): “राजाभिषेकेखलुजन्मधिष्ण्यं शुभं”.
- Interp.: MC reports **some** reject birth-star; quoted Vasishtha permits for first food/upanayana/coronation. Do not turn MC's `kecit` into consensus.

### C05. Annaprashana Krishna last3 vs last5 (same-page translation discrepancy)
- VQ Sanskrit, [NS III annaprashana](https://www.transliteral.org/pages/z130710001733/view): “कृष्णेचांत्यत्रिकंविना”.
- VQ Marathi same section: “कृष्ण पक्षांतील शेवटचे पांच दिवस टाकून”.
- Interp.:3 vs5; Sanskrit context follows Monday-praise. Exact scope of exclusion requires syntax/commentary; preserve language layers, do not silently choose.

### C06. Recovery bath Krishna vs Shukla (same-page translation discrepancy)
- VQ Sanskrit, [NS III medicine/recovery-bath, Shripati](https://www.transliteral.org/pages/z130731000107/view): “स्याद्बहुलेचपक्षे”.
- VQ Marathi: “व शुक्लपक्ष अशा कालीं”.
- Interp.: bahula=dark fortnight versus translation bright fortnight. The typed translation has whitespace normalization in the quotation. No correction silently made.

### C07. Abhijit for marriage (modern vs attributed witness)
- VQ [Drik Abhijit notes](https://www.drikpanchang.com/muhurat/daily/abhijit-muhurat.html): “not suitable for Manglik activities like marriage and Upanayana ceremonies”.
- VQ [Narada blog27.144](https://ptvaishnavi.blogspot.com/2022/02/Narad-samhita-adhyay-27.html): “गोधूलिकं तदुभयं विवाहे पुत्रपौत्रदम्”.
- Interp.: the preceding half-verse names Abhijit; attributed Narada permits it. **Narada edition/numbering unresolved** (blog27 vs1906 contents29); this is W-level, not a verified Narada print disagreement.

### C08. Rahu-kala overlap priority (two modern pages)
- VQ [Drik choghadiya](https://www.drikpanchang.com/muhurat/choghadiya.html): “better to abandon that auspicious Choghadiya Muhurta which overlaps with Rahu Kala”.
- VQ [Drik Rahu notes](https://www.drikpanchang.com/tutorials/panchang-utilities/rahu-kalam.html): “the results of benefic Yogas will prevail”.
- Interp.: second page calls overlap debatable and attributes benefic precedence to MC. Keep both recommendations; MC1.42 itself needs scope interpretation. No universal override chosen.

### C09. Abhijit example arithmetic (internal modern error)
- VQ [Drik same page](https://www.drikpanchang.com/muhurat/daily/abhijit-muhurat.html): “24 minutes before midday”; separately “11:40 a.m. to 12:20 p.m.”.
- Interp.: under stated06:00–18:00 sunrise/sunset,15-way division gives48 minutes,11:36–12:24, not40 minutes. Store discrepancy as an editorial arithmetic check, not a historical rule variant.

### C10. Magha for mantra initiation (scan-verified internal tension)
- TRANSCRIBED [Kalaprakasika X printed61/PDF91](https://archive.org/details/Kalaprakashika): “Magha tends to intellectual growth”.
- TRANSCRIBED same page: “No Manthra should be commenced during the months of Ashada, Badhrapadha, Margasira and Magha”.
- Interp.: same printed translation both praises and excludes Magha. No repair proposed. Visual evidence: `sources/verified_scan_pages/KP_print61_pdf91.png`.

### C11. Tuesday land purchase (both source sides now scan-verified)
- TRANSCRIBED Kalaprakasika XXI printed112/PDF142: “Monday, Tuesday, Wednesday and Saturday are good.” [scan](https://archive.org/details/Kalaprakashika).
- TRANSCRIBED Raman XII printed137/PDF130: “Tuesday should be rejected.” Interp. Mon/Wed/Thu/Sat; some ancients permitTue but author rejects it. Local visual evidence for first side: `sources/verified_scan_pages/KP_print112_pdf142.png`.

### C12. Chaitra deity installation (explicit conflict inside a quoting work)
- VQ [NS III Murtipratishtha, Matsya](https://www.transliteral.org/pages/z130727004730/view): “चैत्रेवाफाल्गुनेवापि”.
- VQ same page, Narada: “नारदस्तुचैत्रंनिषेधति”.
- Interp.: the compiler explicitly calls this optionality. Preserve Matsya approval/Narada rejection as quoted by NS; neither original independently checked. Magha also receives a Vishnu-specific exclusion there.

### C13. Uttarayana general rule / deity-specific dakshinayana exception
- VQ MC2.61: “सौम्यायने”.
- VQ [NS Murtipratishtha, Vaikhanasa via Madhaviya](https://www.transliteral.org/pages/z130727004730/view): “स्थाप्यावैदक्षिणायने”.
- Interp.: latter applies named deities (Matrka,Bhairava,Varaha,Narasimha,Trivikrama,Mahishasuramardini). Classified **scoped exception**, not disagreement for every deity.

### C14. Reservoir consecration: seasonal rule / water-triggered condition
- VQ MC2.61: “सौम्यायने”; “पक्षे सिते”.
- VQ [NS Kshudrakala, Bhavishya via Hemadri](https://www.transliteral.org/pages/z130727004009/view): “नकालनियमस्तत्रसलिलंतत्रकारणम्‍”.
- Interp.: water-filled reservoir and especiallyKartika/no fixed time versus seasonal election. Same NS section also quotes Dipika seasonal limits. Keep all and their conditions.

### C15. Abhukta-mula extents (MC's mediated quotations)
- VQ MC2.53, Narada attribution: “घटिकाचतुष्टयं”.
- VQ same verse, Vasishtha: “एकद्विघटीमितं”; Brhaspati: “एकघटीप्रमाणकम्”.
- Interp.:4 vs1/2 vs1-ghati descriptions; exact split at Jyeshtha/Mula junction must be commentator-collated. Direct Narada/Vasishtha/Brhaspati editions not checked.

### C16. Godhuli blanket freedom / immediately following restrictions
- VQ MC6.100: “गोधूलिः सा मुनिभिरुदिता सर्वकार्येषु शस्ता”.
- VQ MC6.102: “अस्तं याते गुरुदिवसे”; “लग्नान्मृत्यौ रिपुभवने लग्ने चेन्दौ”.
- Interp.: retain the subsequent weekday/Moon/Mars qualifications. This is intra-work qualification, not a license to skip all chart checks.

### C17. New-house / old-emergency entry combustion (scope, not universal contradiction)
- MC1.46–47 lists entry among restricted activities.
- VQ MC13.2: “जीर्णे गृहेऽग्न्यादिभयान्नवेऽपि”; “नावश्यमस्तादिविचारणाऽत्र”.
- Interp.: explicit scoped exemption for old/emergency entry. A modern new-entry calendar does not invalidate it; separate activity types.

### C18. Additional preliminary discrepancies requiring scan checks
First-pass preliminary list retained below. Second-pass overrides: medicine dual/common and marriage Dhruva are now printed-scan confirmed (P2-C03/04); typhoid comparison remains unverified. Other entries retain their stated scope.
1. Raman XV p168 medicine preparation first permits movable/dual then rejects `common` signs; Kalaprakasika XXXI p163 says movable best/dual neutral/fixed reject.
2. Raman XV p164 typhoid saysSun4/9/14 **not** Ardra/Bharani/Vishakha; Kalaprakasika XXXI pp160–161 gives those stars affirmatively. Check negatives, disease labels, edition and scan.
3. Raman marriage p102 rejected-yoga **Dhruva** could be OCR or printed text; do not normalize it without a scan.
4. Pumsavana pregnancy-month and simanta-month families differ across MC/DS/NS/Raman; some are conditioned on prior pregnancy or alternate/terminal performance and must not be flattened.
5. Mundan age: MC5.29 odd years from3; DS chaula1/2/3/5 or family custom/with upanayana. Conditions need full commentary.

### C19. Rejected would-be conflict (audit correction)
MC2.20 weekday cryptogram `वीन्दुसौरे` was initially liable to be read as excludingTuesday. It is left U; **no MC-vs-NS Tuesday coin-minting conflict is claimed**. NS excludesSat/Mon. The generator was corrected before delivery. Likewise sowingMC2.29's `एतेषु` must not be turned into an unsupported subtractive star list, and the similar-looking fever verseMC2.45 must not be imported into loan verse2.27.

## 7. Sources, witnesses, editions and local provenance

### S01. Muhurta Chintamani / मुहूर्त्तचिन्तामणि, Rama Daivajna
- Used typed witness: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः .13 prakaranas; section/verse cited in activity files and register. Page says source `muhurta chintamani.txt`; printed edition unspecified. Visible encoding damage in several passages, particularly6.49–51. **Not verified as the Piyushadhara text.**
- Located Piyushadhara-associated Kedar Datt Joshi archive item: https://archive.org/details/muhurta-chintamani-kedar-datt-joshi ; metadata saved as `sources/mc_piyushadhara_meta.json`. Title/year/publisher and commentary boundaries not visually verified. No false claim of commentary extraction.
- Reused scan available: `/workspace/research/yoga_sources/muhurta_chintamani/MC_Mahidhara.pdf` and associated OCR. Not collated in this tranche; Mahidhara and Piyushadhara are not assumed identical.

### S02. Brhatsamhita / बृहत्संहिता, Varahamihira
- Used GRETIL Sanskrit: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm . Local text: `/workspace/research/yoga_sources/brihat_samhita/GRETIL_sa_varAhamihira-bRhatsaMhitA.txt`.
- Header basis: A.V.Tripathi, Sarasvati Bhavan Granthamala; apparatus includes Kern/Utpala variants. Yano/Sugita digitization v4.3,8May1998; TEI conversion31July2020. Print year not independently verified. Chapters97/98/99/103 used/located. Parallel Kern numbering in apparatus is not an extra independent verse.
- GRETIL TEI declares CC BY-NC-SA4.0. This research uses brief attributed quotations and paraphrases; **do not copy the electronic text into an MIT repository or assume this entire corpus is MIT-licensed**.

### S03. B.V.Raman, Muhurtha or Electional Astrology
- https://archive.org/details/in.ernet.dli.2015.128092 ; archive metadata date1948; OCR front saysFIRST EDITION1948. Publisher not visually verified; do not infer from damaged OCR.
- Local `sources/raman.pdf`, `raman_edition_ia_ocr.txt`, `raman_meta.json`. Printed chapter/page references supplied. All Raman evidence remains OCR-only, no VQ/TRANSCRIBED claims.
- PDF203 pages. OCR jumps printed61→64 and137→140; whether scan leaves are absent or OCR omitted them remains unverified. Do not cite absent transitions as continuous proof.

### S04. Kalaprakasika / कालप्रकाशिका, N.P.Subramonia Iyer translation
- https://archive.org/details/Kalaprakashika ; local `kalaprakashika.pdf`, `kalaprakashika_ocr.txt`, `kalaprakashika_pdf_text.txt`, `kalaprakashika_meta.json`.
- Title names translator. Introduction datedJanuary1917 in OCR; exact reprint publisher/year not visually verified. Archive uploader metadata creator/date (including1800) is **not reliable edition evidence**. Alternative1917 item located: https://archive.org/details/in.ernet.dli.2015.45999 ; not separately downloaded/collated.
- Scan280PDF pages. Printed61=PDF91 and112=PDF142 directly inspected and rendered locally. Only those short quotations count TRANSCRIBED. The Sanskrit archetype/verse mapping is not verified; English chapter+printed page used honestly.

### S05. Nirnayasindhu / निर्णयसिन्धु, quoting-work typed Sanskrit+Marathi witness
- Used TransLiteral sections linked in activity files, chiefly III purvardha; `sources/sections_manifest.json`, rawHTML and extracted `_body.txt` preserve the witness. Example index https://www.transliteral.org/pages/z130624051105/view . Printed editor/year/page unknown. Named internal authorities are **mediated quotations**, not directly checked independent works.
- Separate archive edition located: https://archive.org/details/in.ernet.dli.2015.313781 , catalogue titleNirnaya Sindhu-1, metadata creatorPandit Gopal Shstri,1930. `nirnayasindhu_meta.json`; not collated to typed Marathi/Sanskrit witness.

### S06. Dharmasindhu / धर्मसिन्धु
- Used TransLiteral sections individually cited. Pumsavana/simanta/naming witnesses chiefly Marathi translation; chaula includes Sanskrit. Do not label Marathi as Sanskrit original. Exact printed translation edition unspecified.
- Located archive https://archive.org/details/in.ernet.dli.2015.513461 , metadata1888, Krishnajee Ramachandra Shastri editor. `dharmasindhu_meta.json`. Not collated to TransLiteral. DS jatakarma section was opened but not included in downloaded section set: https://www.transliteral.org/pages/z80512021020/view .

### S07. Naradasamhita / नारदसंहिता
- https://sa.wikisource.org/wiki/नारदसंहिता located/opened:1906Khemraj,SriVenkateshvara-associated witness with Hindi commentary attribution, but text resembles corruptOCR; contents numbering differs from blog. Edition collation needed.
- Marriage blog https://ptvaishnavi.blogspot.com/2022/02/Narad-samhita-adhyay-27.html used only asW evidence27.144–148. Do not promote to print-verified Narada.

### S08. Vasishthasamhita / वसिष्ठसंहिता
- Second pass directly checked selected VrddhaVasistha Raina volume1/2 pages; see rules.json locators. Earlier MC/NS/Jyotirnibandha quotations remain mediated. Identity between these Vasistha works/recensions is not assumed; imprint/year stillU.

### S09–S11. Martanda, Ganapati, Jyotirnibandha (available; selected passages only)
Verified Archive metadata identifiers (not title-page collation):
- https://archive.org/details/crzy-muhurta-martanda-with-martanda-vallabha-commentary — catalogue title identifies Narayana and Martanda-vallabha, Mumbai Gangavishnu Shrikrishnadass; yearU.
- https://archive.org/details/MuhurtaGanapati1885NavalKishorePress — catalogue title1885NavalKishorePress; uploader is not the classical author.
- https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H — catalogue title Shivaraja / Ranganatha Shastri Vaidya / Anand Ashram85; actual edition yearU.
- https://archive.org/details/Jyotirnibandh — second available witness; author/editionU. Metadata for these4 is saved under`sources/*_metadata.json`.
- `/workspace/research/yoga_sources/muhurta_martanda/crzy-muhurta-martanda-with-martanda-vallabha-commentary_djvu.txt` — Muhurta Martanda with Martanda-vallabha commentary OCR. Not extracted systematically here; edition metadata/scan references U. **Rajamartanda quoted inNS agriculture is not automatically this work.**
- `/workspace/research/yoga_sources/muhurta_ganapati/MuhurtaGanapati1885NavalKishorePress_djvu.txt` — filename suggests1885NavalKishorePress, not independently title-page verified; do not treat filename as final bibliography.
- `/workspace/research/yoga_sources/jyotirnibandha/` OCR witnesses — available, not collated to quotations. No claim of exhaustive extraction from these three requested sources.

### S12. Drik Panchang modern notes (opened7Nov2026 IST)
- https://www.drikpanchang.com/muhurat/choghadiya.html
- https://www.drikpanchang.com/tutorials/panchang-utilities/rahu-kalam.html
- https://www.drikpanchang.com/muhurat/daily/abhijit-muhurat.html
- https://www.drikpanchang.com/shubh-dates/griha-pravesh-dates-with-muhurat.html?year=2026
- https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026
Dynamic displayed dates are not timeless rule evidence. Minimum5-minute windows and omission of vehicle windows starting after21:00 are website presentation filters, not necessarily shastric doshas.

### S13. Unidentified TransLiteral compilations
- https://www.transliteral.org/pages/z130617044118/view travel14–34, W attribution. Not securely identified as Martanda/MC.
- https://www.transliteral.org/pages/z130614055523/view samskara1–12, located but not used as a securely identified named primary work.
- https://www.transliteral.org/pages/z80513013938/view has garbhadhana heading but opened paragraph actually concerns **first menstruation**. Do not import it as garbhadhana timing.

### Search-surface audit
Archive.org, Wikisource, TransLiteral, Drik and existing GRETIL research supplied evidence. The requested **sanskritdocuments and Google Books have not yielded a directly collated source in this tranche**; no negative existence claim is made. Search presence is not verification. Public-source fetch problems were not treated as proof that an edition does not exist. No accounts, private data or outbound messages were used.





## Current source/edition list

See source_editions_pass4.md/.json. Typed print claims remain unverified where stated; source_class and exact chapter/verse retained for every record.

## Conflicts

Earlier C01–C19, conflicts_pass2 and conflicts_pass3 are unchanged/unresolved. Additional differences in conflicts_pass4.md/.json remain unresolved. A commentator’s source-local hierarchy is not cross-source reconciliation.

## Gaps

No full activity certificates. Most of354 source/activity cells remain without a selected direct passage; every covered cell is still partial. Expanded Veda/Grhya/Smriti/Purana/Agama/nibandha work is not exhausted. Calendar day/yama boundaries, strengths, source-local class/vedha bindings and unknown applicability parameters must not be guessed. Regional presets/windows remain partial; no geographic defaults inferred.

## Rebuild / migration

Use python3 finalize_pass4.py. Do not rerun older builders. changes.json → pass4.record_changes is the exact delta. Three newly split parents are non-executable; nested source-bundle links now occur. architecture/ was read only, no commits, no prohibited astrological code. Source quotations do not become MIT-licensed code.



