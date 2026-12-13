# Terminal architecture paths 2.0.0

Terminal identity is the pair (status, reason[0].id), where reason[0].id = entity_id + terminal_path. Shared status vocabulary is not claimed unique by itself. Source-set membership is predicate data, not a dispatch table of religious verdicts.

| Path | Status | Condition |
|---|---|---|
| T01_INVALID_INPUT | INVALID_INPUT | Malformed schema/type/range/selection; all diagnostics gathered before terminal return. |
| T02_BUNDLE_EXCLUDED | NOT_SELECTED | Source bundle retained as provenance, never an active predicate. |
| T03_RULE_DISABLED | NOT_SELECTED | Explicit optional rule or tradition mask rejected; reason retained. |
| T04_SCOPE_UNKNOWN | UNKNOWN | Applicability data missing; never assume applicable. |
| T05_OUTSIDE_SCOPE | NOT_APPLICABLE | Applicability predicate proven false. |
| T06_UNFORMALIZED | UNKNOWN | Natural-language predicate/effect unresolved. |
| T07_PREDICATE_UNKNOWN | UNKNOWN | Required fact absent/unknown; all child diagnostics retained. |
| T08_FORBID_MATCH | FORBID | Explicit sourced prohibition matches. |
| T09_ALLOW_MATCH | ALLOW | Explicit sourced permission matches, clause scope only. |
| T10_REQUIRE_MATCH | SATISFIED | Stated requirement satisfied; not universal permission. |
| T11_RECOMMEND_MATCH | RECOMMENDED | Source recommendation; not a requirement or allowlist complement. |
| T12_ORDINARY_MATCH | ORDINARY | Source middling grade preserved. |
| T13_DISFAVOUR_MATCH | DISFAVOURED | Disapproval not silently promoted to universal prohibition. |
| T14_EXEMPTION_DECLARED | EXEMPTION_DECLARED | No-special-muhurta wording; no unnamed target cancelled. |
| T15_FORBID_MISS | PASS | This prohibition did not trigger; no global approval. |
| T16_POSITIVE_MISS | UNKNOWN | Positive permission/recommendation/requirement not matched; no invented forbidden complement. |
| T17_PARTIAL_RECORD | UNKNOWN | Retain known signal and unresolved residual. |
| T18_EXCEPTION_PENDING | UNKNOWN | Potentially negating exact edge trigger unresolved; base forbid retained. |
| T19_EXACT_TARGET_CANCELLED | CANCELLED | Only exact named prohibition suppressed; original reason kept. |
| T20_ACTIVITY_INCOMPLETE | UNKNOWN | Every activity/factor record scanned; no universal complete profile. |
| T21_PROFILE_LOCAL_FORBID | FORBID | Selected source-clause profile only, not complete activity. |
| T22_PROFILE_LOCAL_ALLOW | ALLOW | Positive explicit source-clause permission only. |
| T23_PROFILE_LOCAL_UNKNOWN | UNKNOWN | Selected profile has gaps; no closed-world complement. |
| T24_WINDOW_BOUNDS | COMPUTED | Exact interval bounds; source endpoints still unknown. |
| T25_WINDOW_MAPPING | COMPUTED | Absolute direction/loka/combination mapping, not auspiciousness. |
| T26_WINDOW_UNRESOLVED | UNKNOWN | Code/data exists but semantics incomplete. |
| T27_WINDOW_ENDPOINT_UNKNOWN | UNKNOWN | Exact endpoint is undecidable under source endpoint policy. |
| T28_WINDOW_ACTIVE | COMPUTED | Strict interior membership, or explicit T3 half-open option. |
| T29_CANDIDATES_UNRANKED | UNKNOWN | No invented source/tradition precedence. |
| T30_MODES_IDENTICAL | UNCHANGED | Domain effects same; does not mean no cancellations exist. |
| T31_MODES_DIFFERENT | DIFFERENT | Exact evidenced exception edges changed local effects. |
| T32_ARITHMETIC_ONLY | COMPUTED | Exact numeric result, source tithi semantics not inferred. |

Aggregation and three-state ANY/ALL semantics are specified in SPEC.md; all record paths retain rejection/missing/scope reasons.
