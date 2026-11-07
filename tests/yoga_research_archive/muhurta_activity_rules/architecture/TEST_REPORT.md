# Pass-three architecture validation

Artifact/schema/fixture consistency passed: **True**. This is not universal religious completeness or all-criteria certification.

Counts: `{"active_ledger": 1050, "activities": 59, "cells": 2773, "complete_clause_models": 112, "consistency_checks": 92, "declared_atomic_conditions": 957, "exception_edges": 2, "excluded_bundles": 123, "factors": 47, "fixtures": 325, "fixtures_passed": 325, "full_activity_classifiers": 0, "fully_unresolved_active": 918, "live_added_files": 0, "live_changed_files": 0, "live_missing_files": 0, "local_allow_clause_models": 7, "local_forbid_clause_models": 34, "other_active_records": 93, "partial_models": 20, "primary_verified_this_run": 0, "priority_active_records": 223, "priority_complete_clause_models": 106, "priority_fully_unresolved_records": 97, "priority_partial_models": 20, "profile_local_classifiers": 112, "source_records": 1173, "split_children": 437, "universal_full_activity_classifiers": 0, "window_models_with_execution": 14, "window_profiles": 18}`.

## Actual checks

- PASS schema_meta
- PASS schema:PRIORITY_BLOCKERS.json
- PASS exact_transport:PRIORITY_BLOCKERS.json
- PASS schema:config.json
- PASS exact_transport:config.json
- PASS schema:coverage.json
- PASS exact_transport:coverage.json
- PASS schema:criteria_audit.json
- PASS exact_transport:criteria_audit.json
- PASS schema:decision_table.json
- PASS exact_transport:decision_table.json
- PASS schema:direction_diagnostics.json
- PASS exact_transport:direction_diagnostics.json
- PASS schema:edition_registry.json
- PASS exact_transport:edition_registry.json
- PASS schema:example_input.json
- PASS exact_transport:example_input.json
- PASS schema:fixtures.json
- PASS exact_transport:fixtures.json: Fixture inputs intentionally include malformed transport to test rejection.
- PASS schema:input_fields.json
- PASS exact_transport:input_fields.json
- PASS schema:manifest.json
- PASS exact_transport:manifest.json
- PASS schema:normalized_corpus.json
- PASS exact_transport:normalized_corpus.json
- PASS schema:profiles.json
- PASS exact_transport:profiles.json
- PASS schema:variants.json
- PASS exact_transport:variants.json
- PASS schema:window_profiles.json
- PASS exact_transport:window_profiles.json
- PASS exact_roundtrip
- PASS unique_source_ids
- PASS bundle_active_disjoint
- PASS exact_child_lists
- PASS parent_child_reverse_links
- PASS source_pointer_reversibility
- PASS parent_context_exact
- PASS no_active_bundle_predicates
- PASS active_type_counts
- PASS formalization_partition
- PASS original_baseline_ids_retained
- PASS source_class_counts
- PASS no_independent_primary_claim
- PASS supplied_scan_links_exist: 256 record-to-image links; no visual re-verification claim
- PASS coverage_cartesian
- PASS coverage_exact_active_links
- PASS no_bundle_active_cell_links
- PASS chhathi_and_contracts_counts
- PASS all_18_window_raw_payloads_retained
- PASS window018_always_gated
- PASS window018_gated_despite_mislabel
- PASS window018_gated_despite_raw_status
- PASS edition_registry_exact_partition
- PASS edition_registry_matches_raw
- PASS ganapati_editions_separate
- PASS kamika_text_type_preserved
- PASS schema_rejects_kamika_retyping
- PASS schema_rejects_cross_edition_laundering
- PASS all_bundles_evaluation_excluded
- PASS supporting_definition_ids_valid
- PASS pass3_delta_462_ids_retained
- PASS pass3_changed_records_actual
- PASS pass3_change_event_count
- PASS pass3_exact_event_id_coverage
- PASS pass3_field_change_payloads_match
- PASS priority_blockers_exact_47_factors
- PASS priority_blockers_each_active_record
- PASS blocker_crosslinks_citations
- PASS no_full_activity_certificate_invented
- PASS blocker_counts_exact
- PASS edge_targets_active
- PASS optional_flags_boolean
- PASS edge_flags_exist
- PASS variant_refs_not_bundles
- PASS profile_complete_clause_exact_links
- PASS all_factors_in_coverage
- PASS frozen_hashes
- PASS manifest_self_hash
- PASS fixtures: 325/325
- PASS terminal_table_unique
- PASS terminal_root_identity_all_outputs
- PASS terminal_paths_in_table
- PASS terminal_status_matches_path
- PASS valid_status_contract
- PASS terminal_path_fixture_coverage: Covered 32/32 terminal paths; uncovered=[]
- PASS all_59_full_activity_unknown
- PASS model_witness_fixture_coverage
- PASS full_and_local_classifier_counts
- PASS exact_criteria_ids
- PASS criteria_verbatim_matches_supplied_parent_list
- PASS exact_criteria_in_spec

## Exact parent criteria

All ideals satisfied: False. Partial/gap IDs: [2, 4, 5, 6, 8, 10, 14, 15]. Criteria 9 and 13 addressed at engineering level only.

## Source drift

{
  "changed": [],
  "added": [],
  "missing": []
}

## Limits

- Zero independent primary verification this run; supplied source assertions retained.
- 1050 active records:957 tagged atomic conditions/evidence plus93 other evidence. Tags do not prove semantic completeness.
- No complete 47-factor full-activity ALLOW/FORBID; local source permissions/prohibitions explicitly scoped.
- Windows are definitions, not executable activity approval merely by code existence.
- Exact source endpoints unknown; optional half-open convention is T3 only.
