# Pass6 report

2026-11-12 08:22 IST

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

## Blocker deltas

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


Still not found per activity: see blocker_resolution_pass6.md.

## Rule Architect impacts

- 194 new atomic records appended with new stable IDs (ACTIVITY-NNN continuing pass5 counters); no existing record changed; no splits.

- New support flags: general_entry_rule_entry_type_not_specified (house-entry verse that names no entry type, attached to old/return profiles), related_rite_context_not_activity_named (return-from-journey greeting rites), related_neonatal_period_not_day_named (lying-in room). All count as general-scope partial only.

- Three-way entry typology now source-stated (Rajamartanda, Jyotishprakasha via Jyotirnibandha; Vasishtha Samhita 38.3): apurva (new), sapurva (end of journey), dvandva (fire-fear etc.). MC 13.2 jirna (old/other-built house) is a separate category; mapping dvandva/jirna onto the griha_pravesh_old profile needs an explicit subtype guard.

- Vasishtha Samhita 38.2: kalashuddhi not required for sapurva/dvandva (P6 edge, source-local; components of kalashuddhi not enumerated). Vishvakarma 10.13 same-day departure/entry precedence. Both source_local_only.

- New `pass6_scope` contracts on new priority records; pass4/pass5 scope contracts unchanged.

- 6 P6 edges, all source_local_only; unresolved placeholders listed in the edge.

- 9 new unresolved conflicts (conflicts_pass6).

- Most royal return-entry evidence (MC 13.1, YY 16.12-13, Vishvakarma 10.11-13, Vrittashata, Ratnakosha) is royal-scope; ordinary-householder use is Interp.

- Modern almanac factors (choghadiya, rahu_kala, yamaganda, gulika, hora, holashtak, varjyam, dur_muhurta, dwi/tri-pushkara) remain unattested for the priority rites in every classical text read; do not infer.

- Status T records cite page images in sources/pass6/scan_checks; transcriptions in transcriptions_pass6.txt. W records must not be computed.

- Architecture files unchanged (checksum manifests validated); no commits.
