# musala  (batch B)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_musala (audit_B: Correct)
- **Primitives used:** PRESENT, SIGN, HOUSE_FROM, FIXED, SEVEN_GRAHAS (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon of all SEVEN_GRAHAS | N0 gate (all 7 known) | INPUT_MISSING |
| lagna_lon / lon_moon | only for ashraya_reference | not needed: sign-based |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| ashraya_suppressed_by_dala_akriti | FALSE | TRUE (Ashraya gives no result when a Dala/Akriti yoga coexists — BJ 12.12; Saravali 21.7) | OPEN-B1 — T4 |
| ashraya_require_all_group_signs | FALSE | TRUE (all 4 signs of the group occupied — "some commentators"; Garga per Raman rejects) | audit_B Task 3 — T2 |
| ashraya_reference | "sign" (sign quality is reference-free) | "moon" (HS 19 note) | audit_B addendum — T2 (no effect: sign quality does not depend on reference) |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | N0: seven grahas only; all positions known | T0 | Raman 1947 Nabhasa note; BJ 12.10 (red-team B-5 re-cite) |
| 2 | Whole-sign houses from Lagna | T0 | audit_B N0 |
| 3 | All 7 grahas in fixed signs | T0 | BPHS 35.7; BJ 12.2; Saravali 21 (audit_B) |
| 4 | Ashraya mixed with other yoga gives no result | T0 (alt text) | BJ 12.12; Saravali 21.7 (audit_B OPEN-B1) |
| 5 | All 4 signs occupied | T2 | commentators via Raman; Garga rejects |

## 4. Pseudocode

```
FUNCTION EVALUATE_MUSALA(chart, config, mode)
    IF ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "MUSALA.P0") END IF
    SET all_in TO ALL p IN SEVEN_GRAHAS WITH FIXED(SIGN(lon_p))
    IF NOT all_in THEN RETURN RESULT("NOT_FORMED", FALSE, "a graha outside fixed signs", "MUSALA.P1") END IF
    IF config.ashraya_require_all_group_signs AND COUNT(DISTINCT SIGN(lon_p) FOR p IN SEVEN_GRAHAS) < 4 THEN RETURN RESULT("NOT_FORMED", FALSE, "not all 4 fixed signs occupied", "MUSALA.P2") END IF
    IF mode = "WITH_CANCELLATIONS" AND config.ashraya_suppressed_by_dala_akriti = TRUE THEN
        IF ANY_DALA_OR_AKRITI_FORMED(chart, config) THEN RETURN RESULT("SUPPRESSED_BY_PRECEDENCE", FALSE, list_of_coexisting, "MUSALA.P3") END IF
    END IF
    RETURN RESULT("FORMED", TRUE, distinct_signs, "MUSALA.P4")
END FUNCTION
# ANY_DALA_OR_AKRITI_FORMED = OR over Maala, Sarpa and every Akriti file (Gada…Samudra, Vajra, Yava, Kamala, Vapi, Ardhachandra), each in WITHOUT mode.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| MUSALA.P0 | missing | both | INPUT_MISSING |
| MUSALA.P1 | a graha not in group | both | NOT_FORMED |
| MUSALA.P2 | option all-4 and fewer occupied | both | NOT_FORMED |
| MUSALA.P3 | OPEN-B1 option AND Dala/Akriti coexists | WITH | SUPPRESSED_BY_PRECEDENCE |
| MUSALA.P4 | else | both / WITH when not suppressed | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | 0° start of group sign | all seven in Taurus/Leo/Scorpio/Aquarius, Sun at exactly 30.0 (Taurus 0°) | closed lower bound: SIGN(0.0)=0, SIGN(30.0)=1, SIGN(60.0)=2 → all in group | FORMED P4 | FORMED P4 (default option) |
| T2 | sign cusp | six in group; seventh at 29.9999 of a group sign vs 30.0 (next sign, other group) | 30.0 leaves the group | NOT_FORMED | same |
| T3 | OPEN-B1 chain | all seven in two opposite group signs that are Lagna and 7th (also Sakata) with option TRUE | Sakata formed → suppression | FORMED | SUPPRESSED_BY_PRECEDENCE (option TRUE) / FORMED (default) |
| T4 | nodes ignored | Rahu in another group | nodes excluded | unchanged | same |
| T5 | states ignored | all retrograde/combust | no node | unchanged | same |
| T-MISS | missing input | Saturn missing | P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RESOLVED (T0): applied in WITH mode, off in WITHOUT mode — BJ 12.12 / Saravali 21.7; owner rule [t1u] "apply cancellations wherever applicable".
- RESOLVED (T0, red-team B-4): Sankhya yields to every previously stated yoga ("vihāyānyān udīritān", BPHS 35.17), Ashraya included.
- Qualifier sweep (audit_B Task 3): no text in BPHS 35/36, BJ 12, Saravali 21, JP 7, PD 6, HS 19, Raman 71–107 attaches retrograde, combustion, debilitation, strength, degree, aspect, nakshatra/pada or dasha conditions to any Nabhasa yoga or Subha; none are modelled and tests pin that planetary_states are ignored. Results operate in all dashas (BPHS 35.50; Saravali 21.20).
