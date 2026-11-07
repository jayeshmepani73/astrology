# Validation report

Artifact/schema/fixture consistency checks passed: **True** (not religious completeness or full criteria compliance).

Counts: `{"activities": 59, "categorical_clauses": 7, "checks": 87, "complete_categorical_records": 3, "conflict_sections": 19, "coverage_cells": 2124, "executable_cancellation_edges": 0, "factors": 36, "fixtures": 56, "fixtures_passed": 56, "partial_records": 3, "primary_verified_this_extract": 0, "priority_activities": 8, "priority_records": 49, "records": 214, "shared_sections": 19, "unresolved_records": 208, "variant_groups": 21}`.

## Checks

- PASS — schema_meta_validation: Draft 2020-12 accepted by jsonschema 4.26.0
- PASS — schema:config.json
- PASS — schema:coverage.json
- PASS — schema:criteria_audit.json
- PASS — schema:decision_table.json
- PASS — schema:direction_diagnostics.json
- PASS — schema:example_input.json
- PASS — schema:fixtures.json
- PASS — schema:manifest.json
- PASS — schema:normalized_corpus.json
- PASS — schema:variants.json
- PASS — exact_source_roundtrip: All 59 activity scopes/titles and all 214 raw records compare equal, without coercion.
- PASS — source_id_uniqueness
- PASS — activity_order_retained
- PASS — every_source_pointer_reversible
- PASS — counts
- PASS — coverage_cartesian_product
- PASS — coverage_primary_links
- PASS — chhathi_confirmed
- PASS — no_fabricated_primary_verification
- PASS — no_executable_O_W
- PASS — no_guessed_cancellation_edges
- PASS — all_shared_and_conflicts_retained
- PASS — section_pointer:G01
- PASS — section_pointer:G02
- PASS — section_pointer:G03
- PASS — section_pointer:G04
- PASS — section_pointer:G05
- PASS — section_pointer:G06
- PASS — section_pointer:G07
- PASS — section_pointer:G08
- PASS — section_pointer:G09
- PASS — section_pointer:G10
- PASS — section_pointer:G11
- PASS — section_pointer:G12
- PASS — section_pointer:G13
- PASS — section_pointer:G14
- PASS — section_pointer:G15
- PASS — section_pointer:G16
- PASS — section_pointer:G17
- PASS — section_pointer:G18
- PASS — section_pointer:G19
- PASS — section_pointer:C01
- PASS — section_pointer:C02
- PASS — section_pointer:C03
- PASS — section_pointer:C04
- PASS — section_pointer:C05
- PASS — section_pointer:C06
- PASS — section_pointer:C07
- PASS — section_pointer:C08
- PASS — section_pointer:C09
- PASS — section_pointer:C10
- PASS — section_pointer:C11
- PASS — section_pointer:C12
- PASS — section_pointer:C13
- PASS — section_pointer:C14
- PASS — section_pointer:C15
- PASS — section_pointer:C16
- PASS — section_pointer:C17
- PASS — section_pointer:C18
- PASS — section_pointer:C19
- PASS — snapshot_checksums
- PASS — source_payloads_unchanged
- PASS — source_top_files_unchanged
- PASS — variant_rule_links
- PASS — no_full_activity_completeness_claim
- PASS — exact_duplicate_payload_audit: [['SOWING-004', 'HARVEST-003']]
- PASS — fixture_assertions: 56/56
- PASS — disha_marker_true_true
- PASS — disha_marker_false_false
- PASS — schema:example_output.json
- PASS — all_36_factor_gaps_retained
- PASS — unknown_not_true_schema
- PASS — no_activity_allow:WITH_CANCELLATIONS
- PASS — no_activity_allow:WITHOUT_CANCELLATIONS
- PASS — exact_15_parent_criteria_verbatim
- PASS — criteria_ids_exactly_1_to_15
- PASS — all_exact_criteria_present_in_spec_and_audit
- PASS — audit_failures_reported_honestly
- PASS — audit_partial_ids_consistent
- PASS — corpus_preserved_this_revision
- PASS — unresolved_partial_complete_partition
- PASS — pseudocode_no_inline_compound_branches: []
- PASS — every_pseudocode_function_has_numbered_priority_comment: 13 functions / 13 comments
- PASS — candidate_comparison_separate
- PASS — terminal_input_guard_returns_before_domain_checks
- PASS — no_stale_criteria_unavailable_claim

## Exact parent criteria audit

All audit ideals satisfied: **False**.
FAIL_AUDIT_IDEAL: [9, 13].
PARTIAL_EXTRACT_GAP: [2, 4, 5, 6, 8, 10, 14, 15].
PASS_ENGINEERING: [1, 3, 7, 11, 12].
Verbatim mapping, locations and candid gaps: CRITERIA_AUDIT.md / criteria_audit.json / SPEC.md Section 5.

Corpus partition: **208 fully unresolved + 3 partial + 3 complete = 214**.

## Scope limitations

- No independent primary-text, edition or religious semantic verification.
- No ephemeris/date/window generation or Dart runtime test.
- Only three complete local categorical prohibition checks; no complete activity decision.
- No executable cancellation edges can be sourced safely yet.
- Exact parent criteria mapped verbatim; criteria 9 and 13 fail the audit ideal and eight criteria remain partial. Artifact validation is not 15/15 certification.
