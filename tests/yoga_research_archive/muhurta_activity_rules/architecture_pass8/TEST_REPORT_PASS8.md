# TEST_REPORT_PASS8 (8-CORE-1.0.0)

Command: `/workspace/.venv-muhurta-schema/bin/python validate_pass8.py`

- Result: **PASS**
- Checks: 18 total, 0 failed
- Fixtures: 79 total, 0 failed
- 1.0.2 baseline re-run in memory: 80 checks, 2157 fixtures
- UC-1.0.0 parity comparisons: 1072; 1.0.2 ev differential comparisons: 3972

| check | ok |
|---|---|
| read_only_inputs_unchanged | True |
| baseline_1_0_2_checks_pass_in_memory | True |
| baseline_1_0_2_fixtures_pass_in_memory | True |
| architecture_dir_has_no_new_files | True |
| frozen_pass8_inputs_hashes | True |
| quote_pin_sources_unchanged | True |
| every_pass8_record_formalized | True |
| no_unknown_pass8_ids | True |
| extended_marker_consistent | True |
| record_counts_951_core_48_extended | True |
| corrections_82_logged_with_reason | True |
| artifact_has_no_floats | True |
| every_variant_group_has_2_options | True |
| only_direct_activity_records_decide | True |
| rebuild_twice_byte_identical | True |
| rebuild_equals_committed_artifacts | True |
| uc_1_0_0_port_parity | True |
| ev_differential_vs_1_0_2 | True |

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
| unified: extended clauses excluded by default, included when on | exclusion | True |
| modern switch: no pass-8 record is modern | flag | True |
| D default support never in vetoes/true (keshanta) | default_support | True |
| not_formalizable ids == corpus NOT_FORMALIZED gating records | consistency | True |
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
| extended_list profile excluded by default | exclusion | True |
| extended_list profile evaluated when switched on | exclusion | True |
| D clauses never vote (all 31) | default_support | True |
| D-only record decides nothing in the spec layer | default_support | True |
| conditional E @when=night exempts vara at night only | exemption | True |
| spec: SRM Mandavya asta exemption (BRIDE_ENTRY-P8-014) does not reach MC's asta rule (BRIDE_ENTRY-P8-001) | exemption | True |
| spec: inside its own source the asta clause is exempted | exemption | True |
| unified: the same exemption is global (UC-1.0.0 policy) -> MC asta clause not a veto | exemption | True |
| vivah unified with all groups unresolved -> 'variant' or single status, never a default option | variant | True |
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
