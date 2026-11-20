# EVALUATION_SPEC 8-CORE-1.0.0 (pass 8)

Machine-readable twin: `evaluation_spec_pass8.json` (built). Reference implementation: `evaluator_pass8.py`.
Builds on 7D-FINAL-1.0.2 (architecture/EVALUATION_SPEC.md, spec layer) and UC-1.0.0 (astro_muhurta unified
classifier, merge policy). Neither is modified.

## 1. Inputs
* **Frozen corpus**: `frozen_pass8_inputs/rules_pass8_additions.json` (999 records: 951 core_29 + 48 extended_list,
  snapshot 2026-11-20 16:56 IST) and `corrections_pass8.json` (82). Hashes in `FROZEN_INPUTS_MANIFEST.json`.
* **Formalization**: `formalization/*.dsl` (P8DSL, atoms in `00_README.dsl`), compiled by `build/p8dsl.py`.
* **Sky facts** at an instant (UC `windows.facts_at` keys + pass-8 `sunn`, `moon`, `jupnav`, `jupnavidx`, `jupq`,
  `tithi_start`). **Caller facts** (`ctx`): event civil dates (`events.birth|marriage|upanayana|menses|departure|eclipse|portent`),
  personal/caller-declared fields (list in the JSON spec), `primary_window_impossible`, janma data, year ordinals.
* **Config**: four evidence switches (default `1111`), `include_extended_list_texts` (default false),
  `include_modern_and_documentary_profiles` (default false; no effect in pass 8), `variant_selection` (default: none = ALL_UNRESOLVED).

## 2. Logic and arithmetic
Three-valued (true / false / unknown). A missing fact or an `undef` (NOT_STATED) term is unknown and never becomes allow.
Only int and Fraction; JD doubles enter through `Fraction(x)` (exact). No artifact contains a float.
Ghatika portions: `start + g/60` day, half-open. Day ordinals: A = elapsed+1, B = elapsed (dual reading, origin unstated);
before the event no count holds (J-44). Year ordinals are caller integers; unstated basis is evaluated from birth and
conception (J-32/33).

## 3. Spec layer (per source)
Profile = `activity::work::witness::root`. Only records with pair support `direct_activity` and gating role decide;
contextual, general, narrative and related-rite records are NON_RESOLVING_EVIDENCE; D-only records are
GENERAL_DEFAULT_SUPPORT. Certificates per switch key and extended mode: COMPLETE (≥1 deciding record, all EXECUTABLE),
PARTIAL, UNRESOLVED, NO_RESOLVING_EVIDENCE, NO_GATING_CONDITION(_DEFAULT_SUPPORT_ONLY), EXCLUDED_EXTENDED_LIST_OFF.
Clause outcomes follow 1.0.2 `evaluate_rule`; E (unconditional or `@when`), W (`@suspends`) and fallback windows act only
inside their own profile; a forbid switched off by them is EXEMPTED. Priority: no applicable → NOT_STATED; FORBIDDEN;
UNKNOWN; ALLOWED; EXEMPTED; NOT_STATED (silent). Reading A/B, year basis and in-profile variant groups are enumerated;
different outcomes → VARIANT with `deciding_dimensions`. `evaluate_clause` gives one clause with the same enumeration.

## 4. Unified layer (one classifier per activity)
Clauses = UC-1.0.0 clauses (verbatim) + pass-8 gating and D clauses (all pair-support classes, as UC). The UC merge
policy is ported unchanged (parity-tested): factor keys via FACTOR_OF_FAMILY, one vote per work per key
(forbid / allow / unknown / unlisted), factor result unanimous / majority / tie / fail / unlisted / condition, override on
pañcāṅga keys, status not_now > contested > doable, grade A/B/C, conditions from personal unknowns. Pass-8 additions:
caller-declared families are personal (J-42); E with tags and `@when` (J-37, global per activity as in UC, J-38); W
suspension; primary/fallback (J-51); D default support (J-39); stages (J-45); variant enumeration (J-47, cap 4096) giving
`variant` when status or grade differ; extended-list clauses only when switched on.

## 5. Windows
`scan_pass8.py` reuses the UC sky timelines read-only, cuts at every element transition (plus Sun nakshatra, Jupiter pada
and every ghatika value used), evaluates `unified_verdict` per segment and merges equal neighbours. Times are reported
in the place's zone (example: Bhuj, IST). Example: `example_windows_pass8.json` (2 days from 2026-11-21, no personal facts).

## 6. Conformance
`validate_pass8.py` (run with `/workspace/.venv-muhurta-schema/bin/python`): 1.0.2 baseline re-run in memory, input
hashes, coverage, byte-identical rebuild ×2 vs committed artifacts, UC parity, 1.0.2 `ev` differential, and the fixtures in
`conformance_fixtures_pass8.json` (every construct, switch, dual reading, variant, endpoint, terminal status).

## 7. Out of scope / limits
Choghadiya, rāhu kāla and horā are not used (no pass-8 text ties them to an activity). Planet states, Venus direction,
pratikula facts and the kshaya day count are caller inputs (J-35). Records past the frozen snapshot (the live research
files grew to 1096 records / 411 corrections at 17:41 IST) are not part of 8-CORE-1.0.0.
