# Rajayoga (Garga - Jupiter Lagna, Venus 12th)  (batch G)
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
| 1 | Jupiter H1, Venus H12, others between | T0 | Garga Hora 55 (Santhanam) |
| 2 | "Between" = zodiacal arc Venus→Jupiter | T2 | Santhanam note |
| 3 | Nodes excluded | T1 | 7 grahas |

## 4. Pseudocode

```
FUNCTION EVALUATE_GJV12(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GJV12.MISSING") END IF
    IF NOT (H(Jupiter)=1 AND H(Venus)=12) THEN RETURN RESULT("NOT_FORMED", FALSE, NONE, "GJV12.N0") END IF
    span = (lon Jupiter - lon Venus) mod 360
    IF ALL p IN [Sun,Moon,Mars,Mercury,Saturn]: 0 < (lon p - lon Venus) mod 360 < span THEN RETURN RESULT("FORMED", TRUE, NONE, "GJV12.F") END IF   # Santhanam note
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GJV12.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GJV12.MISSING | any required input missing | both | INPUT_MISSING |
| GJV12.N0 | placements fail | both | NOT_FORMED |
| GJV12.F | all between | both | FORMED |
| GJV12.N | someone outside | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; Ve 335, Ju 20; others inside the arc | all inside | FORMED | FORMED |
| T2 | outside | one planet 1° behind Venus | N | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → GJV12.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
