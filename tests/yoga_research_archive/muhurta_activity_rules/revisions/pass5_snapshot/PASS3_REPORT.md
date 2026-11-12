# Pass3 report

2026-11-07 09:06 IST

```json

{
  "activities": 59,
  "activity_records": 1173,
  "pass2_baseline_records": 462,
  "existing_ids_retained": 462,
  "new_evidence_records": 356,
  "new_split_children": 355,
  "new_records": 711,
  "changed_existing_records": 192,
  "record_change_events_pass3": 903,
  "originals_reviewed": 192,
  "original_review_outcomes": {
    "split_parent": 102,
    "scope_reference": 16,
    "single_predicate": 43,
    "reviewed_unresolved": 30,
    "source_index": 1
  },
  "original_O_to_T_upgrades": 9,
  "remaining_O_records": 0,
  "selected_source_activity_cells": 86,
  "scan_supported_source_activity_cells": 55,
  "source_activity_cells_total": 354,
  "fully_collated_cells": 0,
  "new_conflicts": 11,
  "source_bundle_parents_total": 123,
  "window_profiles": 18,
  "regional_presets": 4,
  "regional_presets_complete": 0,
  "source_classes": {
    "jyotisha": 900,
    "smriti": 84,
    "nibandha": 140,
    "shruti": 5,
    "purana": 36,
    "custom": 8
  }
}

```

## Resolved/improved

-Direct Narada PDF page retrieval succeeded by public range reads; selected original pages visually read. Direct Ganapati Sanskrit evidence added with separate1885-scan/claimed1910-typed provenance.

-Primary Ganapati14.42 explicitly distinguishes fifth-day Jivanti at night and sixth birth-relative-day Shashthika with songs/vigil. Not monthly lunar shashthi and not a source for all later Chhathi customs.

-Treaties, loans, repayment, land purchase/sale and legal dispute stages now have more activity-specific witnesses; enemy treaty is not generalized to every modern contract.

-Nine original unchecked Kalaprakasika OCR records upgraded O→T.192 remaining originals manually reviewed; no original IDs removed.

## Remaining gaps

See corpus.md current gap list, source_scope_register.json and coverage_pass3.tsv. Full primary literature, full354-cell collation,30 old compounds, additional new ambiguous readings and complete regional defaults are not resolved. Typed1910 Ganapati claim remains uncorroborated by its print scan.

## Rule Architect migration

-All462 pass2 IDs remain. New numeric evidence IDs append; split IDs use -P3Cnn.102 newly split source_bundle parents are non-executable; do not double-count them with children.

-changes.json is append-only history; use changes.pass3.record_changes for this delta. Same stable ID can occur in different historical events.

-New source_class on every record; Kamika requires preserving text_type=shaiva_agama despite broad administrative smriti mapping.

-Keep authority, stage, source witness, regional qualification, AND/OR scope and exception guards. Evidence presence and verification tags are not production AST confidence.

-Do not merge Ganapati1885 scan with claimed1910 typed witness. Do not automatically translate historical service/vehicle/ornament work into modern job/purchase rules.

-architecture/ untouched by this pass. Do not rerun older builders. No production AST or astronomical engine provided.
