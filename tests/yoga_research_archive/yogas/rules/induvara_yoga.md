# Induvara Yoga  (batch F)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
None — no text in the input set gives an alternate.

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | All 7 planets in cadents 3,6,9,12 | T0 | ST 2.17 (engine Moon-benefic test is Wrong) |

## 4. Pseudocode

```
FUNCTION EVALUATE_INDU(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "INDU.MISSING") END IF
    IF ALL p IN 7 grahas: H(p) IN [3,6,9,12] THEN RETURN RESULT("FORMED", TRUE, NONE, "INDU.F") END IF     # ST 2.17
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "INDU.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| INDU.MISSING | any required input missing | both | INPUT_MISSING |
| INDU.F | all cadent | both | FORMED |
| INDU.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; planets only in Ge, Vi, Sg, Pi | all cadent | FORMED | FORMED |
| T2 | one angular | + Ma in Ar | fails | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → INDU.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
