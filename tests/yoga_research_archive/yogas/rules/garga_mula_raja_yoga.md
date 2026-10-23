# Garga Mula Raja Yoga  (batch G)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P4.1, P8 (see `primitives.md`)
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
| 1 | Sa+Mo in lagna; Sun, Jupiter in trines; Mars 10th | T0 | Garga Hora 26 (astrojyoti 24) |
| 2 | Sun and Jupiter may share a trine | T1 | text ambiguous |

## 4. Pseudocode

```
FUNCTION EVALUATE_GMULA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GMULA.MISSING") END IF
    IF H(Saturn)=1 AND H(Moon)=1 AND H(Sun) IN [5,9] AND H(Jupiter) IN [5,9] AND H(Mars)=10 THEN RETURN RESULT("FORMED", TRUE, NONE, "GMULA.F") END IF   # GH 26
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GMULA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GMULA.MISSING | any required input missing | both | INPUT_MISSING |
| GMULA.F | all | both | FORMED |
| GMULA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; Sa, Mo Ar; Su Le; Ju Sg; Ma Cp | all | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → GMULA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
