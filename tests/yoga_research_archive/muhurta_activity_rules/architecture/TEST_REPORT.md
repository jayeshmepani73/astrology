# TEST_REPORT (pass-4 architecture on frozen pass-7 corpus)

Command: `/workspace/.venv-muhurta-schema/bin/python validate.py` (run from architecture/)

- Result: **PASS**
- Checks: 76 total, 0 failed
- Fixtures: 899 total, 0 failed
- Generated fixture stats: {"generated": 761, "unsynthesizable_fail": 4, "endpoint_nodes": 1}
- Terminal (status, reason) paths required: 35; all reached: True
- Max variant combinations in any profile: 4 (limit 4096)
- Independent primary-source verification in this run: 0 (all source claims are as recorded in the frozen corpus).

## Fixture categories

| category | count |
|---|---|
| candidate | 3 |
| dni | 5 |
| empty_set | 2 |
| endpoint | 6 |
| endpoint_barely_fail | 1 |
| endpoint_barely_pass | 1 |
| exclusion | 3 |
| flag | 8 |
| generated_rule_fail | 194 |
| generated_rule_missing | 197 |
| generated_rule_not_applicable | 172 |
| generated_rule_pass | 198 |
| hora | 4 |
| malformed | 15 |
| missing | 6 |
| negative | 2 |
| not_stated | 1 |
| out_of_scope | 5 |
| precedence_within_source | 10 |
| priority:chhathi | 2 |
| priority:griha | 6 |
| priority:sagai | 4 |
| priority:simanta | 6 |
| priority:travel | 6 |
| priority:vivah | 2 |
| retain | 3 |
| subtype | 5 |
| support | 1 |
| terminal | 9 |
| variant | 7 |
| variant_selection | 10 |
| zero | 5 |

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
| chhathi_panchang_conditions_only_monthly_festival | True |
| every_terminal_path_reached | True |
| terminal_pairs_unique | True |
| variant_combinations_within_limit | True |
| every_activity_has_gating_text | True |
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
