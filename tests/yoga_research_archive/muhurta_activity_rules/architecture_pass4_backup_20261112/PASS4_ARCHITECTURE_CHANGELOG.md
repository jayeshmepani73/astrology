# PASS4_ARCHITECTURE_CHANGELOG — pass-4 architecture on the frozen pass-7 corpus (schema 4.0.0)

Supersedes the pass-3 architecture (backup: `../architecture_pass3_backup_20261112/`). Frozen input: `frozen_pass7/` (FROZEN_MANIFEST sha256 0a56eb3e827d7680ae9b61a2c2594bfbe4bdb87f8c76007459131fbb9643360e). No research input modified, no research generator run.

## Owner decisions (relayed by J, 2026-11-12)
- rule_architect_exclusion=true → provenance only (8 records).
- Modern factors computed only for text_tied_to_activity_retain records; others `modern_factor_out_of_scope` (distinct from NOT_STATED_IN_TEXTS and UNKNOWN).
- 9 hora-filed records → time_of_day; VIVAH-076/129 hora = D2 varga; SAMAVARTANA-003 / -003-P3C01 ambiguous.
- source_activity_pair_support gates resolution; general / cross-reference / narrative / related / contextual records are NON_RESOLVING_EVIDENCE.
- DNI on SAGAI_VAGDANA-041 and SIMANTONNAYANA-092 kept; SIMANTONNAYANA-151 used.
- Griha pravesh subtypes kept separate; P7-C01 selectable.
- P6-C01..09 and P7-C01..10 verbatim as selectable variants; precedence only within the stating source.
- Silence → explicit NOT_STATED_IN_TEXTS. Chhathi panchang check performed; ritual records kept.
- Profile completeness = every text-stated condition of that activity in that source executable.

## Structural changes vs pass 3
- Profiles: activity × normalized work key × edition family (Muhurta Ganapati 1885 scan vs 1910 claimed typed) × layer (root/commentary). 439 profiles.
- Roles: PROVENANCE_ONLY, NON_RESOLVING_EVIDENCE, SUBTYPE_UNBOUND_EVIDENCE, NON_GATING:* (ritual instruction, definition, scope note, remedy-not-permission, negative finding, calendar recording, cancellation without in-profile target), MODERN_FACTOR_OUT_OF_SCOPE, GATING_CONDITION.
- Execution states: EXECUTABLE, PARTIAL, NON_EXECUTABLE (coded), NOT_FORMALIZED.
- Predicate AST extended with NOT, GE (closed), GT (open, exact rational input), CONTAINS (named-segment sets).
- New verdict QUALIFIED; new terminal paths for uncertified profiles, modern-profile exclusion, activity voting, candidate comparison, factor status, record status, griha subtype resolution (35 required (status, reason) pairs).
- Variant groups: 80 (43 pass1-3 carried + 37 pass4–7 registers and architecture groups); each tagged IN_SOURCE (expanded inside the profile) or CROSS_SOURCE (never resolved inside a profile; disagreement surfaces at activity level; caller selection disables other options' members).
- New architecture groups: P7A-ALT-CHHATHI-021 (two alternatives stated inside the record), P7A-ALT-P5-EDGE-010 (Bharadvaja attributed alternative, no winner), P7A-ALT-CHHATHI-BKS-WINDOW (pradosha vs first yama; in-source unstated precedence recorded by CHHATHI_SHASHTHI_PUJA-019). Joint option EDGE:P7-EDGE-001 in P7-C09.
- Edges: 52 (49 frozen effective + legacy EX-RAMAN-SHORT-TRAVEL-PANCHAKA; EX-RAMAN-NEWENTRY-NAVAMSHA retired → P4-EDGE-007). 17 executable; 7 executable cancellation/restriction edges (P4-EDGE-007, -021, -022, -023, -025, P7-EDGE-001, EX-RAMAN-SHORT-TRAVEL-PANCHAKA). P4-EDGE-013 cross-source and P4-EDGE-006 cross-edition are never applied.
- P7-EDGE-001 runtime reading: VIVAH-186 is cancelled only if praudha ∧ parent died ∧ VIVAH-187 matched.
- Flags: added apply_in_source_edges, apply_dikshula_remedy_cancellations, include_modern_and_documentary_profiles; kept apply_newentry_navamsha_exception, apply_short_travel_panchaka_exception, enable_profile_local_permissions; retired enable_modern_secondary_windows, enable_inferred_durmuhurta_indices, use_engineering_half_open_endpoints.

## Model changes
- 126 pass-3 models carried (raw changed only in metadata); GRIHA_PRAVESH_NEW-007-C03 became a bundle and is replaced by -P4C01 (FORBID movable lagna) and -P4C02 (CANCEL_GUARD Taurus navamsha). CONTRACTS-002 excluded.
- GRIHA_PRAVESH_NEW-030/031/032 pass-3 models overridden → SUBTYPE_UNBOUND_EVIDENCE.
- TRAVEL-008 (status W) → PARTIAL.
- CHHATHI_SHASHTHI_PUJA-018: time clause removed (represented by -006 under the variant); CHHATHI_SHASHTHI_PUJA-021 read as REQUIRE ("is done on", same reading as -001/-004/-015/-017).
- New pass-4 architecture models for chhathi (all sources), sagai, simanta (incl. Hemadri month records 139–154), griha pravesh, vivah and travel incl. Disha Shool (TRAVEL-020..024, -028, -061). Total gating EXECUTABLE 197, PARTIAL 17, NON_EXECUTABLE 124, NOT_FORMALIZED 1118.

## Housekeeping
- Pass-3-only artifacts (decision table, rule appendix, window profiles, fixtures, inspections, diagnostics, edition registry, example input, observed changes) moved to `superseded_pass3_artifacts/` after byte-compare with the backup.
- Build scripts kept in `build_scripts/` (architecture only; they read frozen_pass7 and write architecture/ files).
