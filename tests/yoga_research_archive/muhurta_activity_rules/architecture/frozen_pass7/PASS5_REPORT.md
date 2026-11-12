# Pass5 report

2026-11-12 07:50 IST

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

## Blocker deltas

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


Still not found per activity: see blocker_resolution_pass5.md.

## Rule Architect impacts

- 375 new atomic records appended with new stable IDs (ACTIVITY-NNN continuing pass4 counters); no existing record changed; no new splits.

- New field `source_activity_pair_support`: direct_activity vs general_rule_all_acts_scope_stated_by_source / general_rule_auspicious_acts_scope_stated_by_source / general_rule_no_activity_scope_stated / general_grhya_paribhasha_not_activity_named / cross_reference_interp / narrative_attestation_not_rule. Filter on it; many not-found→partial lifts are general-scope only (see table).

- New `pass5_scope` contracts on new priority records; pass4_scope contracts unchanged.

- 17 P5 edges, all source_local_only; targets resolved only to records of the winner's own work; unresolved placeholders listed in the edge.

- Source-stated precedence statements (NP 1.56.429–432, 440, 490, 650–651, 676–677; VP_72/84; BY 4.2) are in precedence_pass5.json, scoped to their source.

- 9 new unresolved conflicts (conflicts_pass5). Simanta month and griha-pravesh month lists differ materially across sources.

- Status T records cite page images in sources/pass5/scan_checks; quotes transcribed by eye. W records (2) must not be computed.

- Muhurta Prakasha 5.146 (sagai age) is a historical child-age rule tagged safety_scope=historical_child_age_rule_do_not_implement.

- Architecture files unchanged (checksum manifest validated); no commits.
