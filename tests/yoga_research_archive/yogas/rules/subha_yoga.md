# subha yoga  (batch B)
- **Status:** DEFINED (T0); mixed-Lagna case T4
- **Engine method / dispatch (audit):** _check_subha (audit_B)
- **Primitives used:** H, IS_BENEFIC, IS_MALEFIC (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | N0 gate (all 7 known) | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| subha_malefic_in_lagna_blocks | FALSE | TRUE (PyJHora requires unafflicted Lagna — software only) | OPEN-B3 — T4 |
| benefic_scheme | "bphs_3_11" | "static" | P3 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Benefic in Lagna, OR benefics in both 2nd and 12th | T0 | BPHS 36.1 लग्ने शुभयुते योगः शुभः … व्ययस्वगैः शुभैः; JP 7.125 (audit_B) |
| 2 | mixed Lagna (benefic + malefic) undefined | T4 | JP "शुभाशुभाढ्ये" (OPEN-B3) |

## 4. Pseudocode

```
FUNCTION EVALUATE_SUBHA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SUBHA.P0") END IF
    SET b1 TO EXISTS p WITH IS_BENEFIC(p) AND H(p) = 1
    SET b2 TO EXISTS p WITH IS_BENEFIC(p) AND H(p) = 2
    SET b12 TO EXISTS p WITH IS_BENEFIC(p) AND H(p) = 12
    SET m1 TO EXISTS p WITH IS_MALEFIC(p) AND H(p) = 1
    IF NOT (b1 OR (b2 AND b12)) THEN RETURN RESULT("NOT_FORMED", FALSE, (b1, b2, b12), "SUBHA.P1") END IF
    IF config.subha_malefic_in_lagna_blocks AND m1 THEN RETURN RESULT("NOT_FORMED", FALSE, "malefic in Lagna (alt)", "SUBHA.P2") END IF
    IF b1 THEN RETURN RESULT("FORMED", TRUE, "benefic in Lagna", "SUBHA.P3") END IF
    RETURN RESULT("FORMED", TRUE, "benefics in 2 and 12", "SUBHA.P4")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| SUBHA.P0 | missing | both | INPUT_MISSING |
| SUBHA.P1 | neither branch | both | NOT_FORMED |
| SUBHA.P2 | option AND malefic in Lagna | both | NOT_FORMED |
| SUBHA.P3 | benefic in Lagna | both | FORMED |
| SUBHA.P4 | benefics in 2 and 12 | both | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | 0°/360 | Lagna 359.9 Pisces; Venus 0.0 Aries (2nd); Jupiter 300 Aquarius (12th) | b2,b12 | FORMED P4 | same |
| T2 | waning Moon | Lagna Aries; only Moon in Lagna, elong 200 | Moon malefic | NOT_FORMED | same |
| T3 | mixed Lagna | Jupiter and Saturn in Lagna | default FORMED P3; option → P2 | FORMED P3 | same |
| T4 | Mercury+Rahu | Mercury in Lagna with Rahu | Mercury malefic (BPHS 3.11 joined krura) | NOT_FORMED | same |
| T-MISS | missing input | Jupiter missing | P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RESOLVED (T1): benefic-only occupancy required; a malefic also in Lagna → not Subha (option subha_allow_mixed).
- Qualifier sweep (audit_B Task 3): no text in BPHS 35/36, BJ 12, Saravali 21, JP 7, PD 6, HS 19, Raman 71–107 attaches retrograde, combustion, debilitation, strength, degree, aspect, nakshatra/pada or dasha conditions to any Nabhasa yoga or Subha; none are modelled and tests pin that planetary_states are ignored. Results operate in all dashas (BPHS 35.50; Saravali 21.20).
