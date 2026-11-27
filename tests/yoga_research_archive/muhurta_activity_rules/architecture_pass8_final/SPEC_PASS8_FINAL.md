# SPEC_PASS8_FINAL — judgment calls J-52 … J-63 (8-FINAL-1.0.0)

J-1…J-31 (1.0.2) and J-32…J-51 (8-CORE-1.0.0, `architecture_pass8/SPEC_PASS8.md`) are unchanged and still apply.
Every new call is minimal. It never adds a rule that a text does not state. Where a text is silent, the result stays
NOT_STATED in the spec layer, "no vote" in the unified layer, or X with a reason code.

## Decision relayed by J (2026-11-27, 14:05 IST)

**J-62: `include_extended_list_texts` is ON by default** in this spec, in `evaluation_spec_pass8_final.json`,
`EVALUATION_SPEC_PASS8_FINAL.md`, `evaluator_pass8_final.py` (`DEFAULT_CFG`), `scan_pass8_final.py` and `ui_text_lists.json`.
The toggle stays: callers pass `include_extended_list_texts = false` to run on the core-29 texts only. Both modes are
validated with exact counts (TEST_REPORT_PASS8_FINAL.md). This decision was relayed by J. It is not a text rule and it
reverses the 8-CORE default (false).

## Calls

| J | Call | Why it is conservative |
|---|---|---|
| J-52 | Commentary glosses are wrapped in `syn()` (switch `include_synonym_gloss_decodings`). Limb lists taken from another verse of the same work are wrapped in `adj()` (`include_adjacent_verse_tags`). Parallels from another work are wrapped in `xs()` (`include_cross_source_definitions`). Each wrapper may hold a full `&`/`|` expression. Switch OFF gives NOT_STATED. | Each decoding that is not in the root verse can be switched off, and OFF never allows. |
| J-53 | Classes defined by another work (dhruva/chara/kshipra/mridu/ugra/mishra/tikshna stars, Baudhayana deva stars, rikta/parva/nanda tithis, sign classes) are the xs macros `@xdhruva`… `@xnanda`. Their members are the USABLE 1.0.2 definitions. | This is the J-36 rule, extended to the new class names only. |
| J-54 | A ritu named without a month mapping in the text is X `RITU_MONTH_MAPPING_NOT_STATED`. `pmo`/`amo` (month ordinals) are caller-declared solar-month counts only where the text says "solar month". | No ritu–month table is invented. |
| J-55 | `seg=a,b` means any of the named segments (OR). 8-CORE compiled it as a single segment named "a,b". This affects 4 clauses: NAMKARANA-P8-041a/048a, UPANAYANA-P8-098a, VIVAH-P8-030. | It fixes a parser defect so the clauses read the way the text does. |
| J-56 | A reference to another rite's rules ("as for the upanayana") is not copied. It is X `CROSS_ACTIVITY_REFERENCE_NOT_RESOLVED` / `CROSS_REFERENCE_*`. | Rules are not transplanted between activities. |
| J-57 | Counts from the janma Moon or janma star (`jr`/`jt`) are inclusive: house = ((Moon − janma) mod 12) + 1, and tara = ((Δstar mod 27) mod 9) + 1. A missing birth fact gives unknown (a personal condition). | Inclusive counting is the texts' own usage, and no birth data is defaulted. |
| J-58 | Tests that span a whole day (the day touched by two nakshatras or two tithis, tithi kshaya, a tithi touching three days, pradosha) are caller-declared booleans. | The texts do not state how the span is computed against sunrise. |
| J-59 | The Gulika point is X `GULIKA_CONVENTION_NOT_STATED`. | No text gives the day-part convention. |
| J-60 | `sunn+a..b` counts places after the Sun's nakshatra, mod 27, with the Sun's star = 0 (the 8-CORE convention). Records that say "the Sun's star is the 1st" are shifted by one in their own clause. | The origin is the one each text states. |
| J-61 | Abhijit = the 8th of 15 day muhurtas (`dm=7-8/15`, NP 1.56.224-226). Muhurtas are 1/15 of sunrise→sunset (day) or sunset→next sunrise (night), half-open. Matsya Purana 264.6-7 "two Uttaras" is read as Uttara Phalguni and Uttara Bhadrapada next to the Ashadhas (W). | The arithmetic is the one NP states. The MtP reading is flagged W. |
| J-63 | `MAX_COMBINATIONS` is raised from 4096 to 16384. Vivah now has 10240 combinations (ON) and 5120 (OFF) because the VIVAH-054 and VIVAH-SB overlays add variant groups. Above the cap the status is still `variant_unenumerated` and no default option is chosen. UC-1.0.0 parity is checked against the classifier pinned by 8-CORE (astro_muhurta git 729c309 / 3a69542), because the working-tree files changed after 8-CORE. | This is an enumeration limit only. No option is preferred. |

## report_ra items 15–22 (implemented strictly from the texts)

| item | implementation |
|---|---|
| 15 | asta and bala/vrddha states are caller-declared `planet.*` booleans (e.g. UPAKARMA-013 Veda-lord asta). No orb is computed. |
| 16 | Omens and observational facts are caller-declared (`omens.favourable_at_entry`, etc.). |
| 17 | VIVAH-033 is `N NON_GATING:REGIONAL_PREFERENCE`. `region.name` is a caller flag, and no N/S preset is applied. |
| 18 | Direction, door and deity are caller inputs (`dir`, `direction.*`, `deity.*`). Example: TRAVEL-034 nakshatra-shula. |
| 19 | The visha-ghati tables are kept per work. The MC 6.49-51 table is executable as `nfrac`, scaled by the star's span. The NP 1.56.464-468 table is recorded, and VIVAH-139 is X `ARITHMETIC_NOT_FULLY_STATED`. |
| 20 | The MC 5.57 Veda star lists are remapped to upanayana (VEDARAMBHA-001a-d, keyed by `veda`, behind syn). |
| 21 | Day-span tests are caller-declared (J-58). Gulika is X (J-59). |
| 22 | PROPERTY_PURCHASE-001-P3C02 is `A f:planet.vara_lord_in_lagna=true`. Its support stays contextual (NON_RESOLVING), so it never decides. |

## Conflicts P8-C01…P8-C05

These are kept as competing votes, with no tie-breaker and no merged option. The register is
`variants_pass8_final.json → conflicts_register`: C01 bath after illness, C02 karnavedha 050/056, C03 shaving on
parva, C04 upakarma 001/078/081, C05 bride entry 001/014/019/042/047.
