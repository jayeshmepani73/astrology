# TEST_REPORT_PASS8_FINAL (8-FINAL-1.0.0)

Command: `/workspace/.venv-muhurta-schema/bin/python validate_pass8_final.py`

- Result: **PASS**
- Checks: 39 total, 0 failed
- Fixtures: 124 total, 0 failed
- 1.0.2 baseline re-run in memory: 80 checks, 2157 fixtures
- UC-1.0.0 parity comparisons: 1072; 1.0.2 ev differential comparisons: 11394
- Default mode: include_extended_list_texts = ON (J-62, relayed by J); OFF = core-29 only (toggle)

| exact counts | extended OFF (core-29) | extended ON (default) |
|---|---|---|
| records | 1137 | 2375 |
| formalized_executable | 724 | 1631 |
| formalized_partial | 57 | 274 |
| not_formalized | 133 | 222 |
| role GATING_CONDITION | 719 | 1587 |
| role GENERAL_DEFAULT_SUPPORT | 76 | 76 |
| role NON_GATING | 147 | 172 |
| role NON_RESOLVING_EVIDENCE | 195 | 540 |
| unified sweep (BASE facts) | {"contested": 3, "doable": 32, "not_now": 40, "variant": 2} | {"doable": 24, "not_now": 51, "variant": 2} |
| spec sweep (BASE facts) | {"ALLOWED": 16, "FORBIDDEN": 27, "NOT_STATED": 838, "UNKNOWN": 155, "VARIANT": 4} | {"ALLOWED": 77, "FORBIDDEN": 105, "NOT_STATED": 519, "UNKNOWN": 335, "VARIANT": 4} |

| check | ok |
|---|---|
| read_only_inputs_unchanged | True |
| baseline_1_0_2_checks_pass_in_memory | True |
| baseline_1_0_2_fixtures_pass_in_memory | True |
| architecture_dir_has_no_new_files | True |
| frozen_pass8_final_inputs_hashes | True |
| quote_pin_sources_unchanged | True |
| every_pass8_record_formalized | True |
| no_unknown_pass8_ids | True |
| extended_marker_consistent | True |
| record_counts_1137_core_1238_extended | True |
| corrections_415_logged_with_reason | True |
| artifact_has_no_floats | True |
| every_variant_group_has_2_options | True |
| only_direct_activity_records_decide | True |
| rebuild_twice_byte_identical | True |
| rebuild_equals_committed_artifacts | True |
| uc_1_0_0_pinned_sources_match_8_core_hashes | True |
| uc_1_0_0_port_parity | True |
| ev_differential_vs_1_0_2 | True |
| p8dsl_reproduces_8_core_corpus_except_documented | True |
| counts_recomputed_match_extended_off | True |
| counts_recomputed_match_extended_on | True |
| exact_counts_off_on | True |
| new_records_186_core_1190_extended | True |
| old_999_records_kept | True |
| no_floats_evaluation_spec_pass8_final.json | True |
| no_floats_counts_pass8_final.json | True |
| no_floats_clause_deltas.json | True |
| no_floats_variants_pass8_final.json | True |
| no_floats_profiles_pass8_final.json | True |
| no_floats_corrections_log.json | True |
| spec_json_default_extended_on | True |
| ui_default_extended_on | True |
| evaluator_default_extended_on | True |
| doc_records_default_on_SPEC_PASS8_FINAL.md | True |
| doc_records_default_on_EVALUATION_SPEC_PASS8_FINAL.md | True |
| spec_md_records_decision_relayed_by_J | True |
| sweep_no_exceptions_extended_off | True |
| sweep_no_exceptions_extended_on | True |

| fixture | category | ok |
|---|---|---|
| kshaya: 13-day paksha forbids (VIVAH-P8-077) | kshaya_paksha | True |
| kshaya: 14-day paksha not triggered | kshaya_paksha | True |
| kshaya: missing paksha day count -> MISSING_FACT | missing | True |
| W: day 4/3 after marriage with even tithi suspends nakshatra,tithi,vara,yoga | suspending_window | True |
| W: odd tithi -> no suspension | suspending_window | True |
| W: candidate before the marriage -> no day count holds (J-44) | zero | True |
| savitri_upadesha is its own rite of upanayana | stage | True |
| dual reading: YajnS 'd:birth=11' on elapsed 10 -> VARIANT (A day 11, B day 10) | variant | True |
| fallback clause present in its source profile | fallback | True |
| savitri: 6 days after upanayana (elapsed 5) -> VARIANT (A day 6 / B day 5) | savitri_interval | True |
| savitri: at once for a brahmana on the upanayana day -> allow | savitri_interval | True |
| savitri: kshatriya on the day -> not matched | savitri_interval | True |
| savitri stage evaluates with its interval group enumerated | savitri_interval | True |
| fallback: dark-fortnight clause undeclared -> MISSING_FACT | fallback | True |
| fallback: primary declared impossible -> allow | fallback | True |
| fallback: primary declared possible -> not applicable | fallback | True |
| fallback: inside the primary window (bright half) -> off in its profile | fallback | True |
| W prescribed: on the prescribed day tithi/nakshatra are suspended | suspending_window | True |
| W prescribed: day 41 -> no suspension | suspending_window | True |
| unified: extended clauses excluded when OFF, included when ON | exclusion | True |
| 8-FINAL default: include_extended_list_texts is ON (J-62) | exclusion | True |
| toggle: cfg_with(include_extended_list_texts=False) turns it OFF | exclusion | True |
| modern switch: no pass-8 record is modern | flag | True |
| D default support never in vetoes/true (keshanta) | default_support | True |
| not_formalizable ids == corpus NOT_FORMALIZED gating records (extended_off) | consistency | True |
| not_formalizable ids == corpus NOT_FORMALIZED gating records (extended_on) | consistency | True |
| ui_text_lists: core/extended record totals match corpus | consistency | True |
| counts: roles sum to records (extended off/on) | consistency | True |
| every construct has supporting records or says NO_TEXT_SUPPORTS_IT | constructs | True |
| pratikula: Medhatithi one year, death 0.5 y ago -> forbid | pratikula | True |
| pratikula: 1 year elapsed -> not triggered (exact boundary <1) | endpoint_barely_pass | True |
| pratikula: other option selected -> Medhatithi clause disabled | variant_selection | True |
| yr unstated, both bases inside 7..12 -> ALLOW | year_basis | True |
| yr unstated, birth 12 / conception 13 -> VARIANT (no default basis) | variant | True |
| dual reading at clause level: NAMKARANA-P8-005 elapsed 10 -> VARIANT | variant | True |
| dual reading agree: el-free d:birth=11 on elapsed 11 under A only... elapsed 12 -> both readings miss | variant | True |
| sex: male, even month -> allow (ANNAPRASHANA-P8-022) | sex_input | True |
| sex: female, even month -> not matched | sex_input | True |
| shakha: Rgvedin, Mula -> allow (UPANAYANA-P8-093b) | shakha_input | True |
| shakha: Samavedin -> not matched | shakha_input | True |
| birth order: eldest daughter in Jyeshtha -> forbid (MUNDAN-P8-044a) | birth_order_input | True |
| birth order: eldest son, Sun not in Krittika -> not triggered | birth_order_input | True |
| performer state: husband of a pregnant wife -> forbid (VIVAH-P8-098) | performer_state | True |
| performer state missing -> MISSING_FACT | missing | True |
| contextual record (VIVAH-P8-098) never decides its profile | non_resolving | True |
| entry type new + day -> allow (GRIHA_PRAVESH_NEW-P8-020) | entry_type | True |
| entry type old -> not applicable | entry_type | True |
| entry type missing -> MISSING_FACT | missing | True |
| venus in front, same-source unconditional exemption (Lalla) -> EXEMPTED | venus_direction | True |
| venus behind -> not triggered | venus_direction | True |
| lagna set: Scorpio -> forbid (GARBHADHANA-P8-045) | lagna_sets | True |
| lagna missing -> MISSING_FACT | missing | True |
| REQUIRE first pregnancy for dvija, second pregnancy -> REQUIREMENT_UNMET | require | True |
| REQUIRE not applicable for shudra | require | True |
| @bdeva on (cross-source definitions) Krittika -> allow (VIDYARAMBHA-P8-003) | flag | True |
| @bdeva off -> MISSING_FACT (term undefined without the cross-work list) | flag | True |
| @bdeva off, Uttara Phalguni still allowed by the stated star | flag | True |
| extended_list profile excluded when switched OFF (core-29 mode) | exclusion | True |
| extended_list profile evaluated by default (8-FINAL: ON) | exclusion | True |
| D clauses never vote (all 76) | default_support | True |
| D-only record decides nothing in the spec layer | default_support | True |
| conditional E @when=night exempts vara at night only | exemption | True |
| spec: SRM Mandavya asta exemption (BRIDE_ENTRY-P8-014) does not reach MC's asta rule (BRIDE_ENTRY-P8-001) | exemption | True |
| spec: inside its own source the asta clause is exempted | exemption | True |
| unified: the same exemption is global (UC-1.0.0 policy) -> MC asta clause not a veto | exemption | True |
| vivah unified with all groups unresolved -> 'variant' or single status, never a default option | variant | True |
| vivah ext ON, no selection: all 10240 combinations enumerated (MAX 16384, J-63), no default option | variant | True |
| vivah ext OFF, no selection: all combinations enumerated | variant | True |
| vivah unified with every group selected -> only the year-basis dimension remains | variant_selection | True |
| NISHKRAMANA-P8-016 follows the quote (Swati included) | quote_over_interp | True |
| yghat exact: s == start + 3 ghatikas -> outside (half-open) | endpoint_barely_fail | True |
| yghat exact: 1e-12 day earlier -> inside | endpoint_barely_pass | True |
| tghat exact: first 5 ghatikas of tithi | endpoint | True |
| sunoff: Moon 13 places after Sun | endpoint | True |
| negative count (before event) -> false | negative | True |
| el:birth=0 on birth day (reading-free) | zero | True |
| empty facts never ALLOWED (all profiles) | not_stated | True |
| spec terminal status reached: ALLOWED | terminal | True |
| spec terminal status reached: FORBIDDEN | terminal | True |
| spec terminal status reached: UNKNOWN | terminal | True |
| spec terminal status reached: NOT_STATED | terminal | True |
| spec terminal status reached: EXEMPTED | terminal | True |
| spec terminal status reached: VARIANT | terminal | True |
| deterministic unified evaluation | determinism | True |
| seg comma fix: NAMKARANA-P8-041a compiles to an OR of segments | seg_fix | True |
| dpart: Sunday at 13/15 of the day -> forbid (inclusive start) | dpart | True |
| dpart: Sunday at 14/15 of the day -> not triggered (exclusive end) | dpart | True |
| dpart: barely before 14/15 -> forbid | dpart | True |
| dpart: night muhurta (Saturday 1st night muhurta) at sunset -> forbid | dpart | True |
| dpart: missing sunrise/sunset -> MISSING_FACT | dpart | True |
| dpart: xs switch off -> wrapped reading NOT_STATED (missing) | dpart | True |
| dfrac: s = sunrise + 1/3 day - eps -> allow | dfrac | True |
| dfrac: s = sunrise + exactly 1/3 day -> not matched (strict <) | dfrac | True |
| nfrac: Revati ghati 30/60 of span -> forbid (VIVAH-005) | nfrac | True |
| nfrac: Revati ghati 34/60 -> not triggered (end exclusive) | nfrac | True |
| nfrac: Rohini ghati 30 -> not triggered (Rohini 40-44) | nfrac | True |
| nfrac: missing star bounds -> MISSING_FACT | nfrac | True |
| NP visha table (VIVAH-139): X, scaling NOT_STATED | item_19 | True |
| visha tables kept per work, NP scaling NOT_STATED | item_19 | True |
| moonhouse: Moon 6th from lagna -> allow (BHOOMI_PUJAN_SHILANYAS-015a) | moonhouse | True |
| moonhouse: Moon 7th -> not matched | moonhouse | True |
| moonhouse: wrap Pisces lagna, Moon Libra = 8th? no: 8 -> not matched; Leo = 6th -> allow | moonhouse | True |
| joff rashi: Moon 7th from janma Moon -> allow | joff | True |
| joff rashi: 2nd -> not matched | joff | True |
| joff rashi: janma Moon unknown -> MISSING_FACT | joff | True |
| joff tara: 10th star from janma = tara 1 -> forbid (SAGAI_VAGDANA-017) | joff | True |
| joff tara: 2nd star = tara 2 -> not triggered | joff | True |
| yfrac: first half of Parigha -> forbid (SAGAI_VAGDANA-014b, adj on) | yfrac | True |
| yfrac: exactly half -> not triggered | yfrac | True |
| item 15: Veda-lord asta is a caller-declared planet.* fact (UPAKARMA-013) | item_15 | True |
| item 15: no asta fact -> MISSING_FACT (no orb computed) | item_15 | True |
| item 16: omen at entry is caller-declared (after_travel 011) | item_16 | True |
| item 17: VIVAH-033 regional preference is non-gating | item_17 | True |
| item 18: nakshatra-shula needs the direction (TRAVEL-034) | item_18 | True |
| item 20: MC 5.57 Veda lists remapped to upanayana | item_20 | True |
| item 21: Gulika point X GULIKA_CONVENTION_NOT_STATED | item_21 | True |
| item 22: PROPERTY_PURCHASE-001-P3C02 allow on declared vara lord in lagna; contextual (never decides) | item_22 | True |
| conflicts register lists P8-C01..C05 | conflicts | True |
| every conflict vote is a corpus clause, >= 2 works, resolution NONE | conflicts | True |
| unified verdict has no tie-break field | conflicts | True |
| corrections: 415 applied / 0 rejected | corrections | True |
| corrections: every OVERLAY entry has its clauses in the corpus | corrections | True |
| overlay keyed by side (CONTRACTS-009c): buy -> forbid in Krittika; sell -> not applicable; unknown -> missing | corrections | True |
| travel: extended ON uses more clauses than OFF | exclusion | True |
