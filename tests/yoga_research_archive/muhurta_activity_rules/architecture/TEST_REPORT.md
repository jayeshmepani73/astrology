# TEST_REPORT (pass-4C architecture on frozen pass-7 corpus + frozen PASS7B pair-support tags + definitions.json)

Command: `/workspace/.venv-muhurta-schema/bin/python validate.py` (run from architecture/)

- Result: **FAIL**
- Checks: 105 total, 1 failed
- Fixtures: 1564 total, 0 failed
- Generated fixture stats: {"switch_specialisations": 282, "generated": 1042, "fail_synthesized_by_exhaustive_search": 4, "endpoint_nodes": 1, "unsynthesizable_fail_documented": 3}
- Terminal (status, reason) paths required: 37; all reached: True
- Max variant combinations in any profile: 4 (limit 4096)
- Independent primary-source verification in this run: 0 (all source claims are as recorded in the frozen corpus).

## Fixture categories

| category | count |
|---|---|
| candidate | 3 |
| cradling_hold | 13 |
| dni | 5 |
| empty_set | 5 |
| endpoint | 8 |
| endpoint_barely_fail | 13 |
| endpoint_barely_pass | 13 |
| exclusion | 3 |
| flag | 5 |
| generated_rule_fail | 288 |
| generated_rule_missing | 290 |
| generated_rule_not_applicable | 173 |
| generated_rule_pass | 291 |
| hora | 4 |
| j18_sign_length | 20 |
| j20 | 14 |
| malformed | 33 |
| missing | 53 |
| negative | 6 |
| not_stated | 1 |
| out_of_scope | 5 |
| pass4c_cross_source | 4 |
| pass4c_definition_conflict | 1 |
| pass4c_definition_predicate | 123 |
| pass4c_definition_variant | 6 |
| pass4c_j7 | 7 |
| pass4c_j8 | 7 |
| pass4c_not_stated | 3 |
| pass7b | 16 |
| pass7c | 6 |
| pass7d | 1 |
| pass7d:j15 | 9 |
| pass7d_adjacent | 4 |
| pass7d_bharani | 3 |
| pass7d_definition_conflict | 2 |
| pass7d_deity_tables | 2 |
| pass7d_j14 | 9 |
| pass7d_ocr | 10 |
| pass7d_overlap | 3 |
| pass7d_split | 3 |
| pass7d_synonym_gloss | 9 |
| pass7d_tag_changes | 10 |
| pass7d_variants | 2 |
| precedence_within_source | 10 |
| priority:griha | 4 |
| priority:sagai | 4 |
| priority:simanta | 3 |
| priority:travel | 5 |
| priority:vivah | 2 |
| retain | 3 |
| subtype | 5 |
| support | 1 |
| synthetic_terminal | 3 |
| terminal | 8 |
| unsynthesizable_fail_documented | 3 |
| variant | 4 |
| variant_selection | 15 |
| zero | 8 |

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
| schema:definitions | True |
| frozen_inputs_unchanged_vs_FROZEN_MANIFEST | False |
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
| variant_verbatim:P7D-C01 | True |
| variant_verbatim:P7D-C02 | True |
| variant_verbatim:P7D-C03 | True |
| modern_factor_without_retain_is_out_of_scope | True |
| no_executable_modern_factor_without_retain | True |
| non_resolving_support_never_gates | True |
| certificates_recomputed | True |
| applied_edges_are_same_source_only | True |
| chhathi_no_deciding_panchang_condition_003_narrative | True |
| pair_tags_valid | True |
| pair_tags_681_plus_18_unresolved_eq_699_untagged_in_frozen_pass7 | True |
| frozen_pass7c_unchanged | True |
| frozen_pass7d_unchanged_vs_FROZEN_PASS7D_MANIFEST | True |
| pair_tags_provenance_matches_frozen_pass7d | True |
| pass7d_tags_equal_frozen_pass7d_values | True |
| pass7d_unresolved_count_18_all_active | True |
| pass7d_unresolved_never_deciding | True |
| no_active_record_left_untagged_without_status | True |
| pass7d_tag_values_applied | True |
| frozen_pass7b_unchanged | True |
| pass7b_research_drift_reported | True |
| pair_tags_provenance_matches_frozen_pass7b | True |
| modern_profiles_default_false | True |
| every_pass4b_model_traced_T1 | True |
| every_new_executable_predicate_has_generated_fixtures | True |
| unsynthesizable_fail_resolved | True |
| pass4c_every_definition_quote_re_read_from_frozen_file | True |
| pass4c_no_modern_or_documentary_definer | True |
| pass4c_definition_scope_tags_consistent | True |
| pass4c_unlocked_records_listed | True |
| pass7d_deity_tables_re_read_and_hash_pinned | True |
| pass7d_deity_table_quotes_are_contiguous_in_frozen_span (5 PASS7D tables) | True |
| pass7d_per_switch_record_states_recomputed | True |
| pass7d_per_switch_certificates_recomputed | True |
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

## Failures

- frozen_inputs_unchanged_vs_FROZEN_MANIFEST: {"files": 1997, "drifted": ["__pycache__/finalize_pass3.cpython-313.pyc", "__pycache__/finalize_pass4.cpython-313.pyc", "__pycache__/pass2_update.cpython-313.pyc", "__pycache__/pass3_atomicity.cpython-313.pyc", "__pycache__/pass3_evidence.cpython-313.pyc", "__pycache__/pass3_narada_extra.cpython-313.pyc", "__pycache__/pass3_update.cpython-313.pyc", "__pycache__/pass4_update.cpython-313.pyc", "__pycache__/pass5_update.cpython-313.pyc", "__pycache__/pass6_update.cpython-313.pyc", "__pycache__/pass7_update.cpython-313.pyc", "pass5_work/__pycache__/ev_batch1_vp_by.cpython-313.pyc", "pass5_work/__p
