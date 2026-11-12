# Second-pass report — PARTIAL, not exhaustive

2026-11-07 08:36 IST

{
  "activities": 59,
  "activity_records": 462,
  "baseline_records": 214,
  "existing_ids_retained": 214,
  "existing_records_metadata_enriched": 214,
  "new_evidence_records": 166,
  "split_children": 82,
  "split_parents": 21,
  "original_verification_upgrades": 25,
  "original_interpretation_changes": 3,
  "factors": 46,
  "matrix_rows": 59,
  "status_counts": {
    "P": 288,
    "T": 161,
    "W": 4,
    "O": 9
  },
  "source_class_counts": {
    "jyotisha": 326,
    "smriti": 73,
    "nibandha": 50,
    "shruti": 5,
    "purana": 7,
    "custom": 1
  },
  "window_profiles": 17,
  "regional_profiles": 4,
  "collation_cells": 354,
  "selected_verified_collation_cells": 15,
  "new_conflicts": 11,
  "atomicity_not_reviewed": 192
}

## Main outcomes

- Chhathi12 records, including direct Brahmavaivarta/Devibhagavata neonatal witnesses; sixth-day versus customary6/7 preserved.
- Contract subtypes now explicit; Hari=Dvadashi in Piyushadhara, not Leo lagna; modern Mercury hora expressly covers written agreements; Yajnavalkya records document-form/date fields, not favourable timing.
- All25 baseline Raman OCR activity records now visually checked; upanayana5 (not OCR6), Dhruva and medicine common-sign contradiction confirmed.
- Selected Piyushadhara, Martanda, VrddhaVasistha and Jyotirnibandha passages;17 shared window profiles; primary Grhya/Dharma/Smriti/Upanisad ritual prescriptions added.

## Main conflicts kept unresolved

Medicine dual/common internal contradiction; upanayana11/12 rejection versus MC list; printed Raman varjyam digits versus MC; simanta4/6/8 versus5/7 and school-specific4/7; durmuhurta Thursday Toya/Rakshasa versus quoted Narada Rakshasa/Sarpa; natal-star nuptials versus marriage wording; Shashthi Devaseṇa versus modern Katyayani account. Existing Tuesday land-purchase conflict now scan-checked on both sides. Full register: conflicts_pass2.md plus corpus C01–C19.

## Remaining gaps

Only selected passages, NOT full354-cell collation. Ganapati/Narada direct scan extraction remains unfinished; broad Veda/Brahmana/Purana/Agama/nibandha/custom scope largely backlog. Regional ceremonial presets and192 original records atomicity review remain unfinished.9 non-Raman OCR records remain. No executable predicate AST or ephemeris supplied. Narada full scan transfer was stopped after slow16.5min; OCR/XML saved, no source-unavailable claim.

## Rule Architect integration

- All214 original IDs stable. New IDs append; split children use-Cnn suffix and split_from.
-21 retained split parents are source_bundle records, NOT extra atomic conditions; do not double-count. Child conditions inherit full parent context.
- source_class/text_type/edition/chapter_verse added; U locators are explicit. Every interpretation is Interp.; T only indicates its source assertion was visually checked.
- Scope rules, documentary/ritual prescriptions and election rules must remain distinct. Matrices do not inherit shared windows as approvals.
- New factors: age,calendar_recording,deity,disha_shool,event_relative_day,procedure,ritual_direction,ritual_location,sequence,time_of_day.
- Existing architecture/ was not modified; reconcile its original214-record caches intentionally. Rebuild using pass2_windows.py and finalize_pass2.py, NOT old first-pass generators.

## Per-activity coverage

|Activity|Total|New incl.split|Scan-checked assertions|Typed|Preliminary|Indexed factors|
|---|---|---|---|---|---|---|
|sagai_vagdana|2|0|0|2|0|2/46|
|vivah|36|21|15|20|1|16/46|
|simantonnayana|30|19|14|16|0|13/46|
|pumsavana|26|16|15|11|0|7/46|
|garbhadhana|7|2|0|7|0|7/46|
|jatakarma|8|4|0|8|0|5/46|
|chhathi_shashthi_puja|12|12|0|12|0|7/46|
|namkarana|15|9|3|12|0|9/46|
|nishkramana|5|1|0|5|0|3/46|
|annaprashana|23|14|7|16|0|9/46|
|mundan_chudakarana|20|11|1|19|0|12/46|
|karnavedha|10|5|1|9|0|5/46|
|vidyarambha|6|1|1|5|0|5/46|
|upanayana|27|19|6|21|0|14/46|
|keshanta|9|7|0|9|0|7/46|
|samavartana|3|0|0|3|0|3/46|
|griha_pravesh_new|17|9|9|8|0|11/46|
|griha_pravesh_old|3|0|0|3|0|3/46|
|griha_pravesh_after_travel|2|0|0|2|0|2/46|
|bhoomi_pujan_shilanyas|9|3|2|7|0|7/46|
|vastu_shanti|4|1|0|4|0|4/46|
|property_purchase|14|9|13|0|1|6/46|
|vehicle_purchase|4|0|0|4|0|4/46|
|gold_jewellery_purchase|4|2|3|1|0|3/46|
|business_shop_opening|10|8|9|1|0|6/46|
|new_job|3|1|1|2|0|3/46|
|contracts|21|20|13|7|1|9/46|
|travel|24|16|4|18|2|12/46|
|surgery_medical|14|11|13|0|1|7/46|
|starting_medicine|3|0|0|2|1|1/46|
|sowing|4|0|0|4|0|3/46|
|harvest|3|0|0|3|0|2/46|
|well_digging|4|0|0|4|0|3/46|
|idol_pratishtha|6|0|0|6|0|5/46|
|yajna_havan|6|2|1|5|0|5/46|
|diksha|4|0|1|0|3|3/46|
|loans|11|7|9|2|0|5/46|
|legal_matters|9|7|9|0|0|5/46|
|cradling|1|0|0|1|0|1/46|
|upaveshana|1|0|0|1|0|1/46|
|tree_planting|2|0|0|2|0|1/46|
|ploughing|2|0|0|2|0|2/46|
|grain_storage|2|0|0|2|0|1/46|
|new_grain_eating|2|1|0|2|0|2/46|
|new_clothes|2|0|0|2|0|2/46|
|jewellery_wearing|1|0|0|1|0|1/46|
|jewellery_manufacture|1|0|0|1|0|1/46|
|cattle_trade|3|2|2|1|0|3/46|
|debt_repayment|3|1|1|1|1|2/46|
|shaving|2|0|0|2|0|2/46|
|medicine_preparation|7|5|6|0|1|4/46|
|bath_after_illness|1|0|0|1|0|1/46|
|bride_entry|2|0|0|2|0|2/46|
|dviragamana|2|0|0|2|0|2/46|
|royal_coronation|4|2|2|2|0|3/46|
|vedarambha|1|0|0|1|0|1/46|
|upakarma|1|0|0|0|1|1/46|
|boat_building|2|0|0|2|0|1/46|
|coin_minting|2|0|0|2|0|2/46|

Detailed missing-factor list is coverage_pass2.tsv. Counts include evidence bundles and children, not unique primary passages.

## Files

Core: corpus.md; rules.json; activity_factor_matrix.tsv/json; validation.json; CHANGELOG.md; changes.json; coverage_pass2.tsv; file_inventory.tsv; sources_sha256.tsv.

New supplements: window_algorithms.md/json; regional_profiles.md/json; conflicts_pass2.md/json; collation_register.tsv/json; source_scope_register.tsv/json; PASS2_REPORT.md.

Reproducers: pass2_update.py; pass2_windows.py; finalize_pass2.py. Sources and scan checks: sources/pass2/. Frozen baseline: revisions/pass1_snapshot/.

Activity files:

- sagai_vagdana.md
- vivah.md
- simantonnayana.md
- pumsavana.md
- garbhadhana.md
- jatakarma.md
- chhathi_shashthi_puja.md
- namkarana.md
- nishkramana.md
- annaprashana.md
- mundan_chudakarana.md
- karnavedha.md
- vidyarambha.md
- upanayana.md
- keshanta.md
- samavartana.md
- griha_pravesh_new.md
- griha_pravesh_old.md
- griha_pravesh_after_travel.md
- bhoomi_pujan_shilanyas.md
- vastu_shanti.md
- property_purchase.md
- vehicle_purchase.md
- gold_jewellery_purchase.md
- business_shop_opening.md
- new_job.md
- contracts.md
- travel.md
- surgery_medical.md
- starting_medicine.md
- sowing.md
- harvest.md
- well_digging.md
- idol_pratishtha.md
- yajna_havan.md
- diksha.md
- loans.md
- legal_matters.md
- cradling.md
- upaveshana.md
- tree_planting.md
- ploughing.md
- grain_storage.md
- new_grain_eating.md
- new_clothes.md
- jewellery_wearing.md
- jewellery_manufacture.md
- cattle_trade.md
- debt_repayment.md
- shaving.md
- medicine_preparation.md
- bath_after_illness.md
- bride_entry.md
- dviragamana.md
- royal_coronation.md
- vedarambha.md
- upakarma.md
- boat_building.md
- coin_minting.md
