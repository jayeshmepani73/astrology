# EVALUATION_SPEC 8-FINAL-1.0.0 (pass 8 final)

The machine-readable twin is `evaluation_spec_pass8_final.json` (built, version `8-FINAL-1.0.0`). The reference implementation is
`evaluator_pass8_final.py`. This spec builds on 8-CORE-1.0.0 (`architecture_pass8/EVALUATION_SPEC_PASS8.md`), 7D-FINAL-1.0.2
(`architecture/`) and UC-1.0.0. None of these is modified. Everything 8-CORE specifies still holds except the changes below.

## 1. Inputs
* **Frozen corpus**: `frozen_pass8_final_inputs/`, 8 files with sha256 in `FROZEN_INPUTS_MANIFEST.json`.
  * `rules_pass8_additions.json` has 2375 records: 1137 core_29 + 1238 extended_list. Of these, 999 are the 8-CORE records, and +186 core and +1190 extended records are new.
  * `corrections_pass8.json` has 415 corrections.
  * `conflicts_pass8.json` (P8-C01..C05), `report_ra.md`, `work_name_map.json`, `PASS8_REPORT.md` and `nothing_found_pass8.{json,md}` complete the set.
* **Formalization**: `formalization/*.dsl` plus `zz_corrections_overlay_final.dsl`, compiled by `buildscripts/p8dsl.py` (3032 clauses).
* **Sky facts**: the 8-CORE keys plus `day_start`, `day_end`, `next_day_start` (sunrise, sunset, next sunrise), and `nak_start`, `nak_end` (the Moon's current nakshatra).
* **Caller facts**: the 8-CORE facts plus `janma.moon_sign`, `janma.nakshatra`, `trade.side`, `region.name`, `omens.*`, `planet.*asta`, `planet.vara_lord_in_lagna` and the day-span booleans.
* **Config**:
  * Four evidence switches (default `1111`).
  * **`include_extended_list_texts`: ON by default (J-62, decision relayed by J).** Set it to `false` to evaluate the core-29 texts only. The toggle is kept, and both modes are validated.
  * `include_modern_and_documentary_profiles` (default false).
  * `variant_selection` (default: none).

## 2. Logic and arithmetic
Logic is three-valued. A missing fact or NOT_STATED is unknown and never allows. Only int and Fraction are used, and no artifact contains a float.
The new nodes are all exact and half-open:
* `dfrac` (s < sunrise + day·n/d).
* `dpart` (the a/d..b/d part of the day or night; muhurta = 1/15).
* `nfrac` (Moon star ghati a..b of 60, scaled by the star's span; the MC visha table).
* `yfrac`.
* `moonhouse` (Moon sign counted from the lagna, inclusive).
* `joff` (counts from the janma Moon sign or star, inclusive; tara mod 9).
* Wrappers `syn`/`adj`/`xs` are switch nodes, and OFF gives NOT_STATED (J-52).
* `seg=a,b` is an OR (J-55).

## 3. Spec layer
The 8-CORE spec layer is unchanged. Certificates are given per switch key × {extended_off, extended_on}. Correction overlays
(52 records, 66 gating clauses) attach to their 1.0.2 records. Overlay clauses keep the evidence class of their record, so a
contextual record such as PROPERTY_PURCHASE-001-P3C02 stays NON_RESOLVING.

## 4. Unified layer
The UC-1.0.0 merge policy is unchanged and parity-tested against the pinned UC source. The test14 merge policy and the
1.0.2 / 8-CORE compatibility are kept. Variant enumeration is capped at 16384 (J-63). Conflicts P8-C01..C05 are separate votes,
with no tie-break. Extended clauses take part when the switch is ON (the default) and are dropped when it is OFF.

## 5. Windows
`scan_pass8_final.py` (`--core29` turns the extended list OFF) adds cut points at every `dfrac`/`dpart`/`nfrac` boundary.
Its output is `example_windows_pass8_final.json` (default ON) and `example_windows_pass8_final_core29.json`: Bhuj, 2 days from 2026-11-21, times in IST. The examples cover 7 priority activities. Vivah is left out because each segment enumerates 10240 variant combinations, about 3 s per distinct segment, and a 2-day scan ran for more than 20 min. Run `--acts vivah` to scan it. Its per-instant verdict is covered by the validator.

## 6. Conformance
Run `validate_pass8_final.py` with `/workspace/.venv-muhurta-schema/bin/python`. It runs:
* every 8-CORE check;
* p8dsl reproducing the 8-CORE corpus (except the documented J-55 fix and the fams alias);
* exact counts recomputed in both modes;
* the default and toggle checks;
* a sweep of every profile and rite in both modes;
* fixtures for the new nodes, P8-C01..C05, report_ra items 15–22 and the overlays;
* a byte-identical rebuild ×2.

Fixtures are in `conformance_fixtures_pass8_final.json`.

## 7. Out of scope / limits
Choghadiya, rahu kaal and hora as a time of day are not used. Gulika is NOT_STATED. Planet states, omens and day-span
tests are caller inputs. The NP visha table is not executed, because its scaling is not stated.
