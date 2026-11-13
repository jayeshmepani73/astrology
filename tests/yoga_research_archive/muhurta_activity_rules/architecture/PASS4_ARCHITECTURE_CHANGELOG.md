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

## PASS4C (2026-11-12, local only; no repo writes, no messages)

Backup of pass-4B outputs: `../architecture_pass4b_backup_20261112/` (frozen_* trees hash-referenced, not copied). Deltas below are 4B → 4C (definitions, J answers) → 4C+PASS7C (separate step). Independent primary-source verification in this run: 0.

### Step 1: J's answers (relayed by J) and the definitions registry

- J-1..J-6, J-9 kept; J-7 REJECTED → पूर्वरात्रे extent reverted to NOT_STATED, modelled as within-source variant `P4C-ALT-CHHATHI-022-SCOPE` ((i) governs SIX_ONLY option only, (ii) governs both), default ALL_UNRESOLVED; J-8 confirmed → P7-EDGE-001 guard = VIVAH-187 conjunction AND girl.is_praudha (TRUE→guard UNKNOWN because मासमंतरात् NOT_STATED, FALSE→guard FALSE, missing→MISSING_FACT); J-10 confirmed (Raman modern, off by default).
- New `definitions.json` + `build_scripts/definitions.py`: 89 definitions (82 USABLE, 2 READING_UNCERTAIN, 5 OCR_LACUNA) from 21 frozen witnesses; every quote re-read and sha-pinned by validate.py (tamper and missing-file tests). Modern sources never define. Conflicts kept as selectable DEFINITION_VARIANT groups (5).
- J-5 bug fix: strip of "X (quoted):" prefixes now matches the agreed rule.
- Reference points (b): 0 unlocked (see SPEC §0.2d). Hedged rules (c): unchanged.
- New judgment calls for J: J-11 (cyclic tithi classes), J-12 (deity-name/OCR decoding), J-13 (Abhijit NOT_STATED member of MC kshipra), J-14 (NS 6.33-34 label alignment).

### Step 2: PASS7C (separate step)

- PASS7C_REPORT.md appeared 11:18 IST; frozen with its files into `frozen_pass7c/` (FROZEN_PASS7C_MANIFEST sha256 `30fb954a7edbd7fef595c12db78f83f11eea152ea6193dbf65f48e7cd5cc67ca`). `build_scripts/apply_pass7c.py` moved 562 of the 583 PASS7B-unresolved records into tags (493 direct_activity, 51 contextual, 14 GE, 3 RR, 1 GA); 21 stay unresolved. Pre-step outputs in `pass4c_before_pass7c/`.
- New judgment call J-15 (CHHATHI-006/-010 conjunctive REQUIREs).

### Counts (4B → 4C → 4C+PASS7C)

| quantity | value |
|---|---|
| records | 1886 |
| deciding | 886→886→1363 |
| latent | 559→559→19 |
| profiles | 439 |
| edges | 52 |
| edges_exec | 16 |
| groups | 79→85→85 |
| deciding EXECUTABLE | 166→185→283 |
| latent EXECUTABLE | 111→124→2 |
| deciding PARTIAL | 8→11→28 |
| latent PARTIAL | 7→18→0 |
| deciding NON_EXECUTABLE | 109→106→116 |
| latent NON_EXECUTABLE | 13→13→1 |
| deciding NOT_FORMALIZED | 603→584→936 |
| latent NOT_FORMALIZED | 428→404→16 |
| certificate COMPLETE | 34→34→39 |
| certificate PARTIAL | 61→64→95 |
| certificate UNRESOLVED | 171→168→210 |
| certificate NO_GATING_CONDITION | 40→40→36 |
| certificate NO_RESOLVING_EVIDENCE | 37→37→53 |
| certificate NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED | 96→96→6 |
| COMPLETE, default (modern off) | 30→30→34 |

| activity | gating | exec | partial | unres | profiles | complete | partial | unres | no-gating | pair-unres-only | latent |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sagai_vagdana | 32→32→35 | 12→12→13 | 2 | 18→18→20 | 14 | 6 | 4→4→5 | 1 | 2 | 1→1→0 | 3→3→0 |
| simantonnayana | 116→116→142 | 50→58→70 | 0→0→1 | 66→58→71 | 35 | 12→12→13 | 11→11→15 | 9→9→6 | 1 | 2→2→0 | 29→29→2 |
| chhathi_shashthi_puja | 17→17→20 | 16→16→19 | 0 | 1 | 13 | 6 | 1 | 0 | 6 | 0 | 3→3→0 |
| griha_pravesh_new | 62→62→73 | 16→19→25 | 3→3→4 | 43→40→44 | 29 | 1 | 7→7→9 | 8→8→7 | 11→11→12 | 2→2→0 | 25→25→0 |
| griha_pravesh_after_travel | 40 | 2 | 0 | 38 | 27 | 1 | 1 | 10 | 15 | 0 | 1→1→0 |
| griha_pravesh_old | 26→26→29 | 3→3→6 | 0 | 23 | 14 | 0 | 2→2→3 | 6→6→5 | 6 | 0 | 3→3→0 |
| vivah | 145→145→173 | 27→29→41 | 2 | 116→114→130 | 31 | 5 | 11→11→13 | 7→7→5 | 7→7→8 | 1→1→0 | 36→36→0 |
| travel | 78→78→101 | 16→16→24 | 1→1→5 | 61→61→72 | 20 | 2→2→3 | 7 | 3 | 6 | 2→2→1 | 27→27→1 |
| **all 59** | 886→886→1363 | 166→185→283 | 8→11→28 | 712→690→1052 | 439 | 34→34→39 | 61→64→95 | 171→168→210 | 77→77→89 | 96→96→6 | 559→559→19 |

COMPLETE profiles after PASS7C (39; 34 with modern switch off):

- boat_building::Nirnayasindhu::single::root
- chhathi_shashthi_puja::Baudhayaniya Brahmakarmasamuccaya::single::root
- chhathi_shashthi_puja::Drik::single::root (modern/documentary: excluded by default)
- chhathi_shashthi_puja::Gujarati Vishwakosh, Samskara::single::root (modern/documentary: excluded by default)
- chhathi_shashthi_puja::Muhurta Ganapati::1910_claimed_typed::root
- chhathi_shashthi_puja::Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga)::single::root
- chhathi_shashthi_puja::Samskara Kaustubha (Anantadeva)::single::root
- grain_storage::Nirnayasindhu::single::root
- griha_pravesh_after_travel::Muhurta Ganapati::1910_claimed_typed::root
- griha_pravesh_new::Sankhayana Grhyasutra::single::root
- new_grain_eating::Muhurta Ganapati::1910_claimed_typed::root
- sagai_vagdana::Kathaka Grhyasutra (Laugaksi)::single::root
- sagai_vagdana::Manava Grhyasutra::single::root
- sagai_vagdana::Muhurta Martanda (Narayana)::single::commentary
- sagai_vagdana::Muhurta Prakasha (Chaturthi Lal, with Bhashatika)::single::commentary
- sagai_vagdana::Nirnayasindhu::single::root
- sagai_vagdana::Varaha Grhyasutra::single::root
- simantonnayana::Baudhayana Grhyasutra::single::root
- simantonnayana::Garuda Purana::single::root
- simantonnayana::Gobhila Grhyasutra::single::root
- simantonnayana::Jyotirnibandha::single::root
- simantonnayana::Kausitaki Grhyasutra::single::root
- simantonnayana::Kauthuma Grhyasutra::single::root
- simantonnayana::Khadira Grhyasutra::single::root
- simantonnayana::Paraskara Grhyasutra (with Parisista)::single::root
- simantonnayana::Saam TV: Dohale Jevan History::single::root (modern/documentary: excluded by default)
- simantonnayana::Sankhayana Grhyasutra::single::root
- simantonnayana::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root
- simantonnayana::Vidyamadhaviya (Vidyamadhava)::single::root
- simantonnayana::Yajnavalkya Smrti::single::root
- starting_medicine::Nirnayasindhu::single::root
- travel::Muhurtha (B.V.Raman)::single::root (modern/documentary: excluded by default)
- travel::Narada Samhita (Jyotisha)::single::root
- travel::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root
- vivah::Bharadvaja Grhyasutra::single::root
- vivah::Drik::single::root (modern/documentary: excluded by default)
- vivah::Garuda Purana::single::root
- vivah::Kathaka Grhyasutra (Laugaksi)::single::root
- vivah::Muhurta Ganapati::1885_naval_kishore_scan::root

Added by PASS7C: boat_building::Nirnayasindhu::single::root, grain_storage::Nirnayasindhu::single::root, simantonnayana::Sankhayana Grhyasutra::single::root, simantonnayana::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root, starting_medicine::Nirnayasindhu::single::root, travel::Muhurtha (B.V.Raman)::single::root
Removed by PASS7C: simantonnayana::Asvalayana Grhyasutra::single::root (SIMANTONNAYANA-015 "masculine star" now deciding; male nakshatra undefined → NON_EXECUTABLE).

Validation: 96 checks, 1446 fixtures, 0 failed (`/workspace/.venv-muhurta-schema/bin/python validate.py`). Rebuild byte-reproducible.

## PASS7D (2026-11-13, local only; no research-input edits, no generators, no repo writes, no messages)

Single clean rebuild on `frozen_pass7d/` (FROZEN_PASS7D_MANIFEST sha256 `15e4d86a89594d7477bdc00af15e9e53e41fe0c39e9399e04881157409a20117`). Baseline = 4C+7C outputs backed up in `../architecture_pass4c_backup_20261113/`. Independent primary verification = 0.

- J-11..J-15 answers and the adjacent-verse / modern switch decisions recorded in SPEC §0.2e as relayed by J; new judgment calls J-16..J-20 (open for J).
- New evidence switches (default ON): include_adjacent_verse_tags, include_cross_source_definitions, include_cross_source_readings, include_synonym_gloss_decodings; per-switch record states (records[].by_switch) and certificates (profiles[].certificate_by_switch).
- Definitions: star classes decoded token by token from sha-pinned deity tables; Bharani (NS) never decides; unconfirmed OCR never decides; VM dual-sign split (CMP on lagna.degree_in_sign, boundary 15/1, point NOT_STATED).
- Mediated quotations are separate profiles (J-15). P7D-N02 overlap counted once (J-19). P7D-C01..C03 added as variant groups. EVALUATION_SPEC.md / evaluation_spec.json FINAL for pass 7D (spec 7D-FINAL-1.0.0).

### Counts (4C+7C → 7D)

| quantity | value |
|---|---|
| records | 1886 |
| deciding | 1363→1368 |
| latent | 19→16 |
| profiles | 439→441 |
| edges | 52 |
| edges_exec | 16 |
| groups | 85→92 |
| checks | 96→105 |
| fixtures | 1446→1529 |
| deciding EXECUTABLE | 283→281 |
| deciding PARTIAL | 28→33 |
| deciding NON_EXECUTABLE | 116 |
| deciding NOT_FORMALIZED | 936→938 |
| certificate COMPLETE | 39→40 |
| certificate PARTIAL | 95→98 |
| certificate UNRESOLVED | 210→209 |
| certificate NO_GATING_CONDITION | 36 |
| certificate NO_RESOLVING_EVIDENCE | 53 |
| certificate NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED | 6→5 |
| certificate NO_DECIDING_EVIDENCE_ADJACENT_VERSE_TAGS_OFF | 0 |
| COMPLETE, default (modern off) | 34→35 |
| COMPLETE, all switches on, modern off (default) | 40 total; 35 voting |
| COMPLETE, adjacent-verse off | 40 total; 35 voting |
| COMPLETE, synonym-gloss off | 40 total; 35 voting |
| COMPLETE, cross-source definitions off | 40 total; 35 voting |
| COMPLETE, cross-source readings (J-14) off | 40 total; 35 voting |
| COMPLETE, all four evidence switches off | 40 total; 35 voting |
| COMPLETE, modern on (evidence switches default) | 40 total; 40 voting |

| activity | gating | exec | partial | unres | profiles | complete | partial | unres | no-gating | pair-unres-only | latent |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sagai_vagdana | 35 | 13 | 2 | 20 | 14 | 6 | 5 | 1 | 2 | 0 | 0 |
| simantonnayana | 142 | 70→68 | 1→3 | 71 | 35→36 | 13→14 | 15 | 6 | 1 | 0 | 2 |
| chhathi_shashthi_puja | 20 | 19 | 0 | 1 | 13→14 | 6→7 | 1 | 0 | 6 | 0 | 0 |
| griha_pravesh_new | 73→75 | 25 | 4→5 | 44→45 | 29 | 1 | 9 | 7 | 12 | 0 | 0 |
| griha_pravesh_after_travel | 40 | 2 | 0 | 38 | 27 | 1 | 1 | 10 | 15 | 0 | 0 |
| griha_pravesh_old | 29 | 6 | 0 | 23 | 14 | 0 | 3 | 5 | 6 | 0 | 0 |
| vivah | 173 | 41 | 2 | 130 | 31 | 5 | 13 | 5 | 8 | 0 | 0 |
| travel | 101 | 24 | 5 | 72 | 20 | 3 | 7 | 3 | 6 | 1 | 1 |
| **all 59** | 1363→1368 | 283→281 | 28→33 | 1052→1054 | 439→441 | 39→40 | 95→98 | 210→209 | 89 | 6→5 | 19→16 |

Added COMPLETE: chhathi_shashthi_puja::Baudhayaniya Brahmakarmasamuccaya quoting Samskararatnamala::single::root, simantonnayana::Jyotirnibandha quoting Kaladipika::single::root, simantonnayana::Jyotirnibandha quoting Narada (work not specified in quotation)::single::root
Removed COMPLETE: grain_storage::Nirnayasindhu::single::root, simantonnayana::Jyotirnibandha::single::root


## 7D-FINAL-1.0.1 (2026-11-13, J's answers relayed by J at 18:28 IST; local only; no research-input edits, no generators, no repo writes, no messages)

Patch to spec 7D-FINAL-1.0.0. Baseline = `../architecture_7dfinal_1.0.0_backup_20261113/` (BACKUP_MANIFEST.json sha256 `60e9ab7a2c067bcad86ca540dccbd8829cfab56f9e1bcdaa4302a713d41805f7`; frozen trees referenced by hash). Independent primary verification = 0. SPEC §0.2f records the answers and the search results.

- Spec version 7D-FINAL-1.0.0 -> 7D-FINAL-1.0.1; 1.0.0 backed up in ../architecture_7dfinal_1.0.0_backup_20261113/ (frozen trees referenced by hash). J answers recorded in SPEC.md §0.2f as relayed by J.
- J-16, J-17, J-19: agreed by J (relayed by J); kept as implemented; no data change.
- J-18: corpus search FOUND a 30-bhaga sign: Martandavallabha (Narayana, commentary on Muhurta Martanda) "राशिभागास्त्रिंशत् ३०" in three frozen OCR copies, hora = first/other 15 bhagas, and Vriddha-Vasishtha Samhita shadvarga v.95 "त्रंशदभागं लग्नमितं"; 5 witnesses added and sha256-pinned (W-MM-comm-rashi30, W-MM-comm-rashi30-kh1904, W-MM-comm-rashi30-ia2021, W-MM-comm-hora15-ia2021, W-VVS-6.95); definitions.json gains sign_length_basis.
- J-18: DEF-SIGN-STHIRA_SIGN-VM-SPLIT and DEF-SIGN-CHARA_SIGN-VM-SPLIT: split.sign_length 30/1 with its basis; boundary 15/1 = 30/2 (unchanged value); the dual-half part (CMP on lagna.degree_in_sign) now sits behind SWITCH include_cross_source_definitions (OFF -> NOT_STATED for every dual-sign degree); boundary point 15 stays NOT_STATED. Models of GRIHA_PRAVESH_NEW-077, HARVEST-001-P3C02, GRAIN_STORAGE-002-P3C03, SIMANTONNAYANA-086 re-derived (still PARTIAL under every switch key).
- J-18: input field lagna.degree_in_sign: note now cites the pinned 30-bhaga basis; type, minimum 0 and exclusive_maximum 30 unchanged.
- J-20: agreed by J (relayed by J): surgery tithis stay ALLOW tithi.ordinal in {4,9,14}; no "only" word (only/solely/exclusively/एव/केवल/ही/मात्र) in SURGERY_MEDICAL-001-P3C05 or -005; no data change.
- CRADLING-001-P3C01: held at UNKNOWN as instructed by J (relayed by J): EXECUTABLE -> NON_EXECUTABLE, blocker DAY_COUNT_ORIGIN_NOT_STATED; no corpus text states the day-count origin; the hand model is kept in formalization_trace.held_model and never executed. Profile cradling::Muhurta Chintamani PARTIAL -> UNRESOLVED (all 16 switch keys).
- Other day-count records using the caller convention listed for J (SPEC §0.2f; validation_report.json reported_for_j), not changed: 14 CHHATHI_SHASHTHI_PUJA records, TRAVEL-093, TRAVEL-094.
- Counts 1.0.0 -> 1.0.1: deciding EXECUTABLE 281 -> 280, NON_EXECUTABLE 116 -> 117; certificates PARTIAL 98 -> 97, UNRESOLVED 209 -> 210; COMPLETE 40 (default 35) unchanged in every switch scenario; records 1886, profiles 441, edges 52 (16 executable), variant groups 92, checks 105 unchanged; fixtures 1529 -> 1564 (+47 new: J-18 sign length and cross-source-off split, CRADLING hold, J-20; -12 CRADLING execution fixtures removed).
- validate.py: new fixture categories j18_sign_length, cradling_hold, j20; split fixtures evaluate the switch-specialised predicate; report adds reported_for_j.

### Counts (7D-FINAL-1.0.0 → 1.0.1)

| quantity | value |
|---|---|
| records | 1886 |
| deciding | 1368 |
| latent | 16 |
| profiles | 441 |
| edges | 52 |
| edges_exec | 16 |
| groups | 92 |
| checks | 105 |
| fixtures | 1529→1564 |
| deciding EXECUTABLE | 281→280 |
| deciding PARTIAL | 33 |
| deciding NON_EXECUTABLE | 116→117 |
| deciding NOT_FORMALIZED | 938 |
| certificate COMPLETE | 40 |
| certificate PARTIAL | 98→97 |
| certificate UNRESOLVED | 209→210 |
| certificate NO_GATING_CONDITION | 36 |
| certificate NO_RESOLVING_EVIDENCE | 53 |
| certificate NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED | 5 |
| certificate NO_DECIDING_EVIDENCE_ADJACENT_VERSE_TAGS_OFF | 0 |
| COMPLETE, default (modern off) | 35 |
| COMPLETE, all switches on, modern off (default) | 40 total; 35 voting |
| COMPLETE, adjacent-verse off | 40 total; 35 voting |
| COMPLETE, synonym-gloss off | 40 total; 35 voting |
| COMPLETE, cross-source definitions off | 40 total; 35 voting |
| COMPLETE, cross-source readings (J-14) off | 40 total; 35 voting |
| COMPLETE, all four evidence switches off | 40 total; 35 voting |
| COMPLETE, modern on (evidence switches default) | 40 total; 40 voting |

| activity | gating | exec | partial | unres | profiles | complete | partial | unres | no-gating | pair-unres-only | latent |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sagai_vagdana | 35 | 13 | 2 | 20 | 14 | 6 | 5 | 1 | 2 | 0 | 0 |
| simantonnayana | 142 | 68 | 3 | 71 | 36 | 14 | 15 | 6 | 1 | 0 | 2 |
| chhathi_shashthi_puja | 20 | 19 | 0 | 1 | 14 | 7 | 1 | 0 | 6 | 0 | 0 |
| griha_pravesh_new | 75 | 25 | 5 | 45 | 29 | 1 | 9 | 7 | 12 | 0 | 0 |
| griha_pravesh_after_travel | 40 | 2 | 0 | 38 | 27 | 1 | 1 | 10 | 15 | 0 | 0 |
| griha_pravesh_old | 29 | 6 | 0 | 23 | 14 | 0 | 3 | 5 | 6 | 0 | 0 |
| vivah | 173 | 41 | 2 | 130 | 31 | 5 | 13 | 5 | 8 | 0 | 0 |
| travel | 101 | 24 | 5 | 72 | 20 | 3 | 7 | 3 | 6 | 1 | 1 |
| cradling | 5 | 1→0 | 0 | 4→5 | 2 | 0 | 1→0 | 1→2 | 0 | 0 | 0 |
| surgery_medical | 20 | 4 | 0 | 16 | 3 | 0 | 2 | 1 | 0 | 0 | 0 |
| **all 59** | 1368 | 281→280 | 33 | 1054→1055 | 441 | 40 | 98→97 | 209→210 | 89 | 5 | 16 |

Added COMPLETE: none
Removed COMPLETE: none


## 7D-FINAL-1.0.2 (2026-11-13, J's decisions relayed by J at 18:41 IST and 18:50 IST; local only; no research-input edits, no generators, no repo writes, no messages)

Patch to spec 7D-FINAL-1.0.1. Baseline = `../architecture_7dfinal_1.0.1_backup_20261113/` (BACKUP_MANIFEST.json sha256 `6dce5803a82e9002b5327293f4fe39ec7656f9b3af9b5589eb52206c98d26eae`; frozen trees referenced by hash). Independent primary verification = 0. SPEC §0.2g records the decisions, the per-record origin search, the sign table and the tithi conclusion.

- Spec version 7D-FINAL-1.0.1 -> 7D-FINAL-1.0.2; 1.0.1 backed up in ../architecture_7dfinal_1.0.1_backup_20261113/ (frozen trees referenced by hash). J decisions recorded in SPEC.md §0.2g as relayed by J.
- J-18 CONFIRMED by J as built (sign length / dual-sign split behind include_cross_source_definitions, default ON); no data change.
- Day-count origin (J): 17 records (CRADLING-001-P3C01; CHHATHI_SHASHTHI_PUJA-005, -007, -013, -015, -017, -018, -021, -032, -039, -040, -044, -046, -049, -050; TRAVEL-093, TRAVEL-094). Own-text search: no record states whether the event day is day 0 or day 1 (8 name the event only, pinned); all are DUAL_READING: reading A event day = day 1, reading B next day = day 1; different outcomes -> VARIANT "counting origin not stated in text", both outcomes, no default. CRADLING hold lifted (NON_EXECUTABLE -> EXECUTABLE). 31 other day-counting records checked and listed, none included (not formalized, non-resolving, or not a count from an event).
- Inputs: new civil_date fields birth.civil_date, travel.previous_departure_civil_date, travel.return_entry_civil_date, candidate.civil_date (YYYY-MM-DD, proleptic Gregorian; candidate before event -> INVALID_FACTS); derived ordinals birth.day_ordinal, travel.day_ordinal_from_previous_departure, travel.day_ordinal_from_return_entry (input_fields.json derived_fields) replace the caller-convention fields birth.relative_day, travel.days_since_previous_departure, travel.days_since_return_entry (removed). Day boundary NOT_STATED_IN_TEXTS (caller-declared civil dates).
- Evaluator: evaluate_rule evaluates dual-reading records under A and B; evaluate_profile adds one DAY_COUNT_ORIGIN dimension per profile (J-21) and returns VARIANT.COUNTING_ORIGIN_NOT_STATED (new terminal) with origin_outcomes when the certified per-reading results differ. Certificates: dual-reading records are EXECUTABLE; no new certificate status (J-26).
- Sign-category table (J): definitions.json sign_category_table from the corpus only — Vidyamadhaviya 1.17 root (12 signs), Muhurtadipika split (dual signs by half), Jyotirnibandha quoting Jyotishprakasha (12 signs, J-31), Muhurta Chintamani Piyushadhara (movable and dual stated; fixed NOT_STATED, J-27); 10 new witnesses pinned; new definitions DEF-SIGN-{CHARA,STHIRA,UBHAYA}_SIGN-JN, DEF-SIGN-CHARA_SIGN-PD, DEF-SIGN-UBHAYA_SIGN-PD; navamsha application stated only for the movable class (Piyushadhara "उपलक्षणत्वात्तदंशा अपि", J-28). No new conflict; the split stays the only definition variant.
- Wiring: GRIHA_PRAVESH_NEW-022 (Muhurta Ganapati 22.11) now reads lagna.sign / navamsha.sign through the table (cross_source, alternatives chara_sign=JN+PD+VM / chara_sign=SPLIT, group P4C-DEFVAR-GRIHA_PRAVESH_NEW-022): EXECUTABLE -> PARTIAL (DEFINITION_MEMBER_NOT_STATED, the split's point 15), as every record resolving chara via the split. Raman records keep caller lagna.category (J-29); navamsha.category input removed (no model reads it).
- Tithi (J): the pass-3 note on VIVAH-011-C01 / TRAVEL-002 governs formalization only; reworded. definitions.json/input_fields.json tithi_input: the port may convert a panchang tithi number n (1..30): n<=15 Shukla ordinal n, else Krishna ordinal n-15; is_purnima = n==15, is_amavasya = n==30 (Muhurta Prakasha vv.10-11 pinned; numerals 15/30 from the modern gloss and the printed "पर्वाणि १५।३०" — flagged). The evaluator never derives the booleans.
- New judgment calls J-21..J-31 opened for J (SPEC §0.2g).
- Box restore (~18:50 IST): 34 frozen_pass7 __pycache__/*.pyc entries of FROZEN_MANIFEST.json were not restored; validate.py now checks all other entries strictly and reports these by path in a separate check; nothing recreated.
- Counts vs 1.0.1: gating records EXECUTABLE 280 (CRADLING-001-P3C01 +1, GRIHA_PRAVESH_NEW-022 -1), PARTIAL 33->34, NON_EXECUTABLE 117->116; certificates COMPLETE 40 (unchanged; default 35), PARTIAL 97->98, UNRESOLVED 210->209 (cradling Muhurta Chintamani profile UNRESOLVED->PARTIAL); variant groups 92->93; edges 52 unchanged; definitions 91->96; witnesses 31->41; checks 105->107; fixtures 1564->2157 (PASS4_ARCHITECTURE_CHANGELOG.md).

### Counts (7D-FINAL-1.0.1 → 1.0.2)

| quantity | value |
|---|---|
| records | 1886 |
| deciding | 1368 |
| latent | 16 |
| profiles | 441 |
| edges | 52 |
| edges_exec | 16 |
| groups | 92→93 |
| checks | 105→107 |
| fixtures | 1564→2157 |
| deciding EXECUTABLE | 280 |
| deciding PARTIAL | 33→34 |
| deciding NON_EXECUTABLE | 117→116 |
| deciding NOT_FORMALIZED | 938 |
| certificate COMPLETE | 40 |
| certificate PARTIAL | 97→98 |
| certificate UNRESOLVED | 210→209 |
| certificate NO_GATING_CONDITION | 36 |
| certificate NO_RESOLVING_EVIDENCE | 53 |
| certificate NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED | 5 |
| certificate NO_DECIDING_EVIDENCE_ADJACENT_VERSE_TAGS_OFF | 0 |
| COMPLETE, default (modern off) | 35 |
| COMPLETE, all switches on, modern off (default) | 40 total; 35 voting |
| COMPLETE, adjacent-verse off | 40 total; 35 voting |
| COMPLETE, synonym-gloss off | 40 total; 35 voting |
| COMPLETE, cross-source definitions off | 40 total; 35 voting |
| COMPLETE, cross-source readings (J-14) off | 40 total; 35 voting |
| COMPLETE, all four evidence switches off | 40 total; 35 voting |
| COMPLETE, modern on (evidence switches default) | 40 total; 40 voting |

| activity | gating | exec | partial | unres | profiles | complete | partial | unres | no-gating | pair-unres-only | latent |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sagai_vagdana | 35 | 13 | 2 | 20 | 14 | 6 | 5 | 1 | 2 | 0 | 0 |
| simantonnayana | 142 | 68 | 3 | 71 | 36 | 14 | 15 | 6 | 1 | 0 | 2 |
| chhathi_shashthi_puja | 20 | 19 | 0 | 1 | 14 | 7 | 1 | 0 | 6 | 0 | 0 |
| griha_pravesh_new | 75 | 25→24 | 5→6 | 45 | 29 | 1 | 9 | 7 | 12 | 0 | 0 |
| griha_pravesh_after_travel | 40 | 2 | 0 | 38 | 27 | 1 | 1 | 10 | 15 | 0 | 0 |
| griha_pravesh_old | 29 | 6 | 0 | 23 | 14 | 0 | 3 | 5 | 6 | 0 | 0 |
| vivah | 173 | 41 | 2 | 130 | 31 | 5 | 13 | 5 | 8 | 0 | 0 |
| travel | 101 | 24 | 5 | 72 | 20 | 3 | 7 | 3 | 6 | 1 | 1 |
| cradling | 5 | 0→1 | 0 | 5→4 | 2 | 0 | 0→1 | 2→1 | 0 | 0 | 0 |
| **all 59** | 1368 | 280 | 33→34 | 1055→1054 | 441 | 40 | 97→98 | 210→209 | 89 | 5 | 16 |

Added COMPLETE: none
Removed COMPLETE: none

