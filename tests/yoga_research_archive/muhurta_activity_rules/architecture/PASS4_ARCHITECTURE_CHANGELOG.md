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

## PASS4B (2026-11-12, Asia/Calcutta) — untagged non-deciding, modern switch off, text-only formalization, PASS7B applied

Backup before changes: `../architecture_pass4_backup_20261112/` (27 files, nonrecursive).

### J decisions (relayed by J)
- (4) untagged records not deciding until tagged; tag apply path `pair_support_tags.json` + `build_scripts/pair_tags.py`.
- (5) `include_modern_and_documentary_profiles` default FALSE; switch kept.
- (3) dvandva/jirna remain under griha_pravesh_old via P7-C01 options (unchanged).

### PASS7B (consumed after it landed mid-run, per parent steering message)
- Frozen to `frozen_pass7b/` (PASS7B_REPORT.md sha256 b6a8fd23…, pass7b_answers.json 133ca6ef…, research rules.json post-PASS7B as rules_post_pass7b.json 9d626b6b…; manifest FROZEN_PASS7B_MANIFEST.json). Only source_activity_pair_support* fields differ from frozen_pass7/rules.json.
- 116 decided tags written to pair_support_tags.json (values from rules_post_pass7b.json; answers.json gives them only as counts — matched exactly); 583 unresolved listed (ids and reasons identical to answers.json) → NOT_STATED evidence, never deciding. 116+583=699 verified by validate.py.
- CHHATHI-021: two within-source options kept (P7A-ALT-CHHATHI-021); पूर्वरात्रे is CHHATHI-022 (extent NOT_STATED).
- P7A-ALT-CHHATHI-BKS-WINDOW dropped; CHHATHI-006/-010 retained, unranked; both PASS7B-unresolved.
- P7-EDGE-001 guard = VIVAH-187 conjunction (death after vagdana, मासमंतरात् NOT_STATED, shanti, cow, vagdana redone); praudha/parent_died conjuncts removed; new AST op NOT_STATED (always UNKNOWN); VIVAH-187 now PARTIAL (MONTH_INTERVAL_NOT_STATED); edge not certifiable, applied three-state (FALSE → VIVAH-186 stands; otherwise MISSING_FACT).
- CHHATHI-003 tagged narrative_attestation_not_rule → NON_RESOLVING_EVIDENCE.

### Formalization
- `build_scripts/formalize.py`: deterministic parser; accepts only fully parsed single-factor enumerations (no hedge tokens anywhere in the interpretation); MC star classes only for MC root from frozen star_class_bindings_pass4.json. `build_scripts/models_4b.py`: 14 hand formalizations (priority activities) with rationale and judgment calls J-1..J-9.
- Every new model carries `formalization_trace` (record id, quote span, interpretation span, citation, rationale, judgment calls, tier T1, superseded state); rejected records carry `formalization_attempt` (grouped reason).
- Of the 1,118 pass-7 NOT_FORMALIZED gating records: 82 now EXECUTABLE (39 deciding, 43 latent/not deciding), 5 became non-resolving via PASS7B tags, 1,031 remain NOT_FORMALIZED. Of the 124 NON_EXECUTABLE: 2 now EXECUTABLE (SAGAI_VAGDANA-001-P3C02 via MC dhruva binding; 1 latent), 122 remain. 3 pass-3 PARTIAL upgraded to EXECUTABLE.

### Before/after counts

| metric | pass-7 build (before 4B) | 4B before PASS7B tags | 4B after PASS7B |
|---|---|---|---|
| deciding gating | 1456 | 793 | 886 |
| executable | 197 | 150 | 166 |
| partial | 17 | 7 | 8 |
| non-executable | 124 | 104 | 109 |
| not formalized | 1118 | 532 | 603 |
| latent not-deciding gating | 0 | 663 | 559 |
| profiles COMPLETE | 39 | 30 | 34 (30 non-modern counted by default) |
| PARTIAL / UNRESOLVED | 48 / 279 | 56 / 141 | 61 / 171 |
| NO_GATING + NO_RESOLVING | 39 + 34 | 39 + 34 | 40 + 37 |
| NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED | — | 139 | 96 |
| edges / executable | 52 / 17 | 52 / 17 | 52 / 16 (P7-EDGE-001 not certifiable) |
| variant groups | 80 (21 IN / 59 CROSS) | 80 | 79 (20 IN / 59 CROSS) |
| validate checks / fixtures | 76 / 899 | — | 88 / 1166 (all pass) |

### Per-activity (after)

| activity | gating | exec | partial | unresolved | profiles | complete | partial | unresolved | no-gating | pair-support-unresolved-only | latent not-deciding gating |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sagai_vagdana | 32 | 12 | 2 | 18 | 14 | 6 | 4 | 1 | 2 | 1 | 3 |
| simantonnayana | 116 | 50 | 0 | 66 | 35 | 12 | 11 | 9 | 1 | 2 | 29 |
| chhathi_shashthi_puja | 17 | 16 | 0 | 1 | 13 | 6 | 1 | 0 | 6 | 0 | 3 |
| griha_pravesh_new | 62 | 16 | 3 | 43 | 29 | 1 | 7 | 8 | 11 | 2 | 25 |
| griha_pravesh_after_travel | 40 | 2 | 0 | 38 | 27 | 1 | 1 | 10 | 15 | 0 | 1 |
| griha_pravesh_old | 26 | 3 | 0 | 23 | 14 | 0 | 2 | 6 | 6 | 0 | 3 |
| vivah | 145 | 27 | 2 | 116 | 31 | 5 | 11 | 7 | 7 | 1 | 36 |
| travel | 78 | 16 | 1 | 61 | 20 | 2 | 7 | 3 | 6 | 2 | 27 |
| **all 59** | 886 | 166 | 8 | 712 | 439 | 34 | 61 | 171 | 77 | 96 | 559 |

before (pass-7 build) -> pre-PASS7B tags -> after, priorities: gating/exec/partial/unres ; complete
sagai_vagdana 35/12/2/21 c6 -> 32/12/2/18 c6 -> 32/12/2/18 c6
simantonnayana 145/57/2/86 c12 -> 106/43/0/63 c10 -> 116/50/0/66 c12
chhathi_shashthi_puja 24/23/0/1 c8 -> 16/15/0/1 c5 -> 17/16/0/1 c6
griha_pravesh_new 91/26/6/59 c2 -> 62/16/3/43 c1 -> 62/16/3/43 c1
griha_pravesh_after_travel 41/2/0/39 c1 -> 39/2/0/37 c1 -> 40/2/0/38 c1
griha_pravesh_old 29/5/1/23 c0 -> 26/3/0/23 c0 -> 26/3/0/23 c0
vivah 181/41/1/139 c7 -> 140/26/1/113 c4 -> 145/27/2/116 c5
travel 105/26/5/74 c3 -> 75/16/1/58 c2 -> 78/16/1/61 c2

COMPLETE 34 modern 4
- chhathi_shashthi_puja::Baudhayaniya Brahmakarmasamuccaya::single::root 
- chhathi_shashthi_puja::Drik::single::root (modern/documentary: excluded by default)
- chhathi_shashthi_puja::Gujarati Vishwakosh, Samskara::single::root (modern/documentary: excluded by default)
- chhathi_shashthi_puja::Muhurta Ganapati::1910_claimed_typed::root 
- chhathi_shashthi_puja::Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga)::single::root 
- chhathi_shashthi_puja::Samskara Kaustubha (Anantadeva)::single::root 
- griha_pravesh_after_travel::Muhurta Ganapati::1910_claimed_typed::root 
- griha_pravesh_new::Sankhayana Grhyasutra::single::root 
- new_grain_eating::Muhurta Ganapati::1910_claimed_typed::root 
- sagai_vagdana::Kathaka Grhyasutra (Laugaksi)::single::root 
- sagai_vagdana::Manava Grhyasutra::single::root 
- sagai_vagdana::Muhurta Martanda (Narayana)::single::commentary 
- sagai_vagdana::Muhurta Prakasha (Chaturthi Lal, with Bhashatika)::single::commentary 
- sagai_vagdana::Nirnayasindhu::single::root 
- sagai_vagdana::Varaha Grhyasutra::single::root 
- simantonnayana::Asvalayana Grhyasutra::single::root 
- simantonnayana::Baudhayana Grhyasutra::single::root 
- simantonnayana::Garuda Purana::single::root 
- simantonnayana::Gobhila Grhyasutra::single::root 
- simantonnayana::Jyotirnibandha::single::root 
- simantonnayana::Kausitaki Grhyasutra::single::root 
- simantonnayana::Kauthuma Grhyasutra::single::root 
- simantonnayana::Khadira Grhyasutra::single::root 
- simantonnayana::Paraskara Grhyasutra (with Parisista)::single::root 
- simantonnayana::Saam TV: Dohale Jevan History::single::root (modern/documentary: excluded by default)
- simantonnayana::Vidyamadhaviya (Vidyamadhava)::single::root 
- simantonnayana::Yajnavalkya Smrti::single::root 
- travel::Narada Samhita (Jyotisha)::single::root 
- travel::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root 
- vivah::Bharadvaja Grhyasutra::single::root 
- vivah::Drik::single::root (modern/documentary: excluded by default)
- vivah::Garuda Purana::single::root 
- vivah::Kathaka Grhyasutra (Laugaksi)::single::root 
- vivah::Muhurta Ganapati::1885_naval_kishore_scan::root 
pre7b complete 30
lost vs pass7: ['chhathi_shashthi_puja::Brahmavaivartapurana::single::root', 'chhathi_shashthi_puja::Devibhagavatapurana::single::root', 'griha_pravesh_new::Drik::single::root', 'simantonnayana::Sankhayana Grhyasutra::single::root', 'simantonnayana::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root', 'travel::Muhurtha (B.V.Raman)::single::root', 'vivah::Muhurta Martanda (Narayana)::single::commentary', 'vivah::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root']
gained: ['new_grain_eating::Muhurta Ganapati::1910_claimed_typed::root', 'simantonnayana::Asvalayana Grhyasutra::single::root', 'simantonnayana::Vidyamadhaviya (Vidyamadhava)::single::root']
edges 52 Counter({('SAME_SOURCE', False): 34, ('SAME_SOURCE', True): 16, ('CROSS_EDITION_OR_LAYER_NOT_APPLIED', False): 1, ('CROSS_SOURCE_NOT_APPLIED', False): 1}) exec ['P4-EDGE-007', 'P4-EDGE-017', 'P4-EDGE-018', 'P4-EDGE-019', 'P4-EDGE-020', 'P4-EDGE-021', 'P4-EDGE-022', 'P4-EDGE-023', 'P4-EDGE-025', 'P5-EDGE-009', 'P5-EDGE-010', 'P5-EDGE-011', 'P6-EDGE-003', 'P6-EDGE-006', 'P7-EDGE-003', 'EX-RAMAN-SHORT-TRAVEL-PANCHAKA']
groups 79 Counter({'CROSS_SOURCE': 59, 'IN_SOURCE': 20})


