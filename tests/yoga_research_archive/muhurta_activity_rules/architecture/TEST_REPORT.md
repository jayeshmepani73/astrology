# TEST_REPORT (pass-4B architecture on frozen pass-7 corpus + frozen PASS7B pair-support tags)

Command: `/workspace/.venv-muhurta-schema/bin/python validate.py` (run from architecture/)

- Result: **PASS**
- Checks: 88 total, 0 failed
- Fixtures: 1166 total, 0 failed
- Generated fixture stats: {"generated": 1005, "fail_synthesized_by_exhaustive_search": 1, "endpoint_nodes": 1, "unsynthesizable_fail_documented": 3}
- Terminal (status, reason) paths required: 36; all reached: True
- Max variant combinations in any profile: 4 (limit 4096)
- Independent primary-source verification in this run: 0 (all source claims are as recorded in the frozen corpus).

## Fixture categories

| category | count |
|---|---|
| candidate | 3 |
| dni | 5 |
| empty_set | 3 |
| endpoint | 6 |
| endpoint_barely_fail | 1 |
| endpoint_barely_pass | 1 |
| exclusion | 3 |
| flag | 5 |
| generated_rule_fail | 275 |
| generated_rule_missing | 277 |
| generated_rule_not_applicable | 175 |
| generated_rule_pass | 278 |
| hora | 4 |
| malformed | 22 |
| missing | 10 |
| negative | 2 |
| not_stated | 1 |
| out_of_scope | 5 |
| pass7b | 24 |
| precedence_within_source | 10 |
| priority:griha | 4 |
| priority:sagai | 4 |
| priority:simanta | 3 |
| priority:travel | 5 |
| priority:vivah | 2 |
| retain | 3 |
| subtype | 5 |
| support | 1 |
| synthetic_terminal | 2 |
| terminal | 8 |
| unsynthesizable_fail_documented | 3 |
| variant | 4 |
| variant_selection | 8 |
| zero | 4 |

## Checks

| check | ok |
|---|---|
| schema:normalized_corpus | True |
| schema:profiles | True |
| schema:precedence | True |
| schema:variants | True |
| schema:config | True |
| schema:input_fields | True |
| schema:evaluation_spec | True |
| frozen_inputs_unchanged_vs_FROZEN_MANIFEST | True |
| no_floats_in_models_edges_fields | True |
| every_model_field_registered | True |
| ast_ops_whitelisted | True |
| count_total_records | True |
| count_activities | True |
| count_exclusions | True |
| count_bundles | True |
| count_active | True |
| excluded_records_kept_as_provenance | True |
| count_text_tied_retain | True |
| hora_filed_records | True |
| hora_time_of_day_reinterpreted_count_9 | True |
| hora_d2_varga_VIVAH_076_129 | True |
| hora_ambiguous_SAMAVARTANA_003 | True |
| dni_flags_exact | True |
| SIMANTONNAYANA_151_executable | True |
| variant_verbatim:P6-C01 | True |
| variant_verbatim:P6-C02 | True |
| variant_verbatim:P6-C03 | True |
| variant_verbatim:P6-C04 | True |
| variant_verbatim:P6-C05 | True |
| variant_verbatim:P6-C06 | True |
| variant_verbatim:P6-C07 | True |
| variant_verbatim:P6-C08 | True |
| variant_verbatim:P6-C09 | True |
| variant_verbatim:P7-C01 | True |
| variant_verbatim:P7-C02 | True |
| variant_verbatim:P7-C03 | True |
| variant_verbatim:P7-C04 | True |
| variant_verbatim:P7-C05 | True |
| variant_verbatim:P7-C06 | True |
| variant_verbatim:P7-C07 | True |
| variant_verbatim:P7-C08 | True |
| variant_verbatim:P7-C09 | True |
| variant_verbatim:P7-C10 | True |
| modern_factor_without_retain_is_out_of_scope | True |
| no_executable_modern_factor_without_retain | True |
| non_resolving_support_never_gates | True |
| certificates_recomputed | True |
| applied_edges_are_same_source_only | True |
| chhathi_no_deciding_panchang_condition_003_narrative | True |
| pair_tags_valid | True |
| pair_tags_116_plus_583_eq_699 | True |
| no_active_record_left_untagged_without_status | True |
| pass7b_unresolved_never_deciding | True |
| pass7b_tag_values_applied | True |
| frozen_pass7b_unchanged | True |
| pass7b_research_drift_reported | True |
| pair_tags_provenance_matches_frozen_pass7b | True |
| modern_profiles_default_false | True |
| every_pass4b_model_traced_T1 | True |
| every_new_executable_predicate_has_generated_fixtures | True |
| unsynthesizable_fail_resolved | True |
| every_terminal_path_reached | True |
| terminal_pairs_unique | True |
| variant_combinations_within_limit | True |
| every_activity_has_gating_text_latent | True |
| fixture_category_present:malformed | True |
| fixture_category_present:zero | True |
| fixture_category_present:negative | True |
| fixture_category_present:endpoint | True |
| fixture_category_present:endpoint_barely_pass | True |
| fixture_category_present:endpoint_barely_fail | True |
| fixture_category_present:empty_set | True |
| fixture_category_present:missing | True |
| fixture_category_present:variant | True |
| fixture_category_present:variant_selection | True |
| fixture_category_present:precedence_within_source | True |
| fixture_category_present:dni | True |
| fixture_category_present:hora | True |
| fixture_category_present:exclusion | True |
| fixture_category_present:retain | True |
| fixture_category_present:out_of_scope | True |
| fixture_category_present:not_stated | True |
| fixture_category_present:subtype | True |
| fixture_category_present:flag | True |
| fixture_category_present:candidate | True |
| unknown_is_not_allow_empty_facts | True |
| deterministic_forward_pass | True |
| all_fixtures_pass | True |
