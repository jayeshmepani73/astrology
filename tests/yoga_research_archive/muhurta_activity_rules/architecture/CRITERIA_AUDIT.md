# CRITERIA_AUDIT (exact 15 criteria)

| # | criterion (verbatim) | status | evidence |
|---|---|---|---|
| 1 | Forward chain deterministic top-down pass no backtracking. | PASS | validate.py evaluate_* single pass; check deterministic_forward_pass; variant combinations enumerated, never backtracked. |
| 2 | Explicit IF/ELSE IF/ELSE not lookup tables. | PASS | SPEC §3 pseudocode and validate.py use IF/ELIF chains for verdicts. Data tables (records/edges/groups) are corpus data, not decision logic. Note: outcome→verdict mapping in EXPECT is test-only. |
| 3 | Precompute named AND/OR/NOT booleans; no complex inline tests. | PASS | evaluate_rule/evaluate_combination name is_not_applicable, is_app_unknown, has_forbid, has_missing, has_qualified, has_positive, has_cancelled, cancel_true, cancel_unknown. |
| 4 | Name thresholds/arithmetic no magic numbers. | PASS | SAFE_INT, MAX_VARIANT_COMBINATIONS, ALL_UNRESOLVED, ALL_PROFILES; thresholds live in model AST with field names; input ranges in input_fields.json. |
| 5 | Number priorities in comments; justify N over N+1; match execution. | PASS | SPEC §1 P1–P9 with N-over-N+1 justification; comments in evaluate_combination follow the same order. |
| 6 | Per check open/closed/half-open endpoints; flag mixed boundaries. | PASS (with flags) | Every executable model has endpoints; GE closed, GT open; mixed boundary flagged for CHHATHI_SHASHTHI_PUJA-049; PASS7D CMP on exact rationals: dual-sign split decides below 15/1 (first half) and above it (second half), the point 15/1 itself is NOT_STATED (flagged, never defaulted); unstated endpoints marked NOT_STATED_IN_TEXTS rather than defaulted. |
| 7 | Separate selection/evaluation/candidate-comparison functions. | PASS | select_profiles / variant_dimensions (selection), evaluate_rule / evaluate_combination / evaluate_profile / evaluate_activity (evaluation), compare_candidates (comparison). |
| 8 | Every branch fallback named NONE/null unless EXTRACT lacks it. | PASS | Fallbacks: NOT_STATED/ALL_APPLICABLE_RULES_SILENT, NONE/NO_CANDIDATES, NONE/NO_ELIGIBLE_CANDIDATE, computed_value null by default. |
| 9 | Boolean flags for optional rules. | PASS | 10 optional flags in config.json (6 rule flags + 4 PASS7D evidence switches, each with per-switch certificates); 3 retired flags documented. |
| 10 | Branch by differing category/tier/jurisdiction/tradition. | PASS | Profiles split by work, edition family (Muhurta Ganapati 1885 vs 1910), layer (root/commentary); stages by scope.stage; variant groups IN_SOURCE vs CROSS_SOURCE; tiers T0–T4 recorded per record. |
| 11 | Early RETURN when higher-priority terminal rule fires. | PASS | Each terminal RETURNs immediately (INVALID_* first, then profile/activity order). |
| 12 | RESULT status/valid/computed_value/reason, rejected candidates/reasons. | PASS | result() always yields status, valid, computed_value, reason, rejected_candidates; FORBIDDEN carries rejected record ids + citations; candidate comparison lists rejected candidates. |
| 13 | Unique status and reason per terminal path including rejection/null. | PASS | 38 (status, reason) pairs, uniqueness checked; all reached by fixtures. |
| 14 | Name later overrides negating earlier qualification. | PASS | Edges in precedence.json named by id with runtime mode (CANCEL, RESTRICT, NON_CANCELLATION_ASSERTION, …); cancelled outcomes record cancelled_by. |
| 15 | Test missing/malformed, zero/negative,endpoints,barely-pass/fail,empty sets. | PASS | Fixture categories: empty_set 5, endpoint 11, endpoint_barely_fail 13, endpoint_barely_pass 13, malformed 42, missing 53, negative 9, zero 7 |
