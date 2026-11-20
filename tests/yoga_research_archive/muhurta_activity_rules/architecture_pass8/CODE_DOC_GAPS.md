# Code/doc gaps: UC-1.0.0 classifier.py / windows.py vs docs/Muhurta_Activity_Unified_Classifier.md

The merge policy is kept exactly as the code implements it (evaluator_pass8 reproduces classifier.verdict:
1072/1072 parity comparisons in validate_pass8). Gaps where the doc says something else or nothing:

| # | Doc | Code | Effect |
|---|---|---|---|
| 1 | Gate 3 / §4: "Exemption clauses (E) **true** → drop month faults" | `Plan.__init__`: exemptions are set by the **presence** of an E clause in the plan; the E clause's AST is never evaluated | An E with a condition exempts always. Pass-8 conditional E use `@when` (J-37). |
| 2 | Flowchart: exemption decided per instant, after votes | Exemption fixed at plan build, before votes | Same as 1. |
| 3 | §2: "unknown — a personal fact is missing" | `_vote`: an unknown (None) on a **non-personal** clause is silently dropped (F and A/R) | A non-computable sky clause neither votes nor shows as condition. |
| 4 | §1: personal families "… direction, **circumstance**" | `PERSONAL_FAMILIES` has `condition`; compiler sets `circumstance.*` (ABSENT_PREFIXES) to **false** | Circumstance clauses are never conditions in UC (pass-8 J-42 makes caller facts personal). |
| 5 | §5: override unknown → conditional | Loop over overrides: a later True wins over an earlier unknown; a non-personal None counts as no override; condition lists `p.overrides[0]` even if another override was unknown | Only matters with >1 override (travel has 1). |
| 6 | §8: "A on `time`" is support | Any A whose factor key **contains** `time` (e.g. `nakshatra+time`) becomes support | A combined clause loses its vote on its other factor. |
| 7 | Exact windows: "indices computed with exact rationals" | `yghat`/`yfrac` compare floats (`g/60.0`, `ys+(ye-ys)*n/d`); forenoon/Abhijit/yoga-part cut points are float expressions; `best_upcoming` share is float | Boundaries can differ by one ulp. Pass-8 evaluator uses Fraction(x) (exact). |
| 8 | §3: factor results | a+f=0 with only unlisted → result `unlisted` (forces grade C); with nothing → row dropped | Documented implicitly; grade C can come from one unlisted own factor. |
| 9 | "What is left out" counts | Verified from unified_classifier.json totals: modern 141, not computable 523, not gating 258, NOT_DECIDING 7, special occasion 9, cancel guard 5, stage outside 13 | **No gap** (resolved). |
| 10 | Not stated | `hari` (Vishnu's sleep) = amanta Ashadha shukla 11 … Kartika shukla 10, whole months 4–7 when adhika | Boundary decoding has no cited table in the doc. |
| 11 | Not stated | `ritu` from sidereal Sun sign (`RITU_OF_SIGN`, repo RITU_MONTH_MAPPING) | 1.0.2 keeps VIVAH-104 blocked as RITU_MONTH_MAPPING_NOT_STATED; UC uses a repo mapping. |
| 12 | Not stated | `sankranti` = Sun sign at sunrise ≠ at next sunrise (sunrise-day holds the ingress) | Day convention implicit. |
| 13 | Not stated | yoga-part cut points only for g ∈ {3,5,6,7,9} and the half | Pass-8 scanner adds cuts for every ghatika value its clauses use. |
