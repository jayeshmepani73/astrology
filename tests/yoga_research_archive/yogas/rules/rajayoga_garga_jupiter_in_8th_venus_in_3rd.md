# Rajayoga (Garga - Jupiter in 8th, Venus in 3rd)  (batch G)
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
| 1 | Jupiter H8, Venus H3, others between | T0 | Garga Hora 56 (Santhanam) |
| 2 | "Between" = zodiacal arc Venus→Jupiter | T2 | Santhanam note |
| 3 | Nodes excluded | T1 | 7 grahas |

## 4. Pseudocode

```
FUNCTION EVALUATE_GJ8V3(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GJ8V3.MISSING") END IF
    IF NOT (H(Jupiter)=8 AND H(Venus)=3) THEN RETURN RESULT("NOT_FORMED", FALSE, NONE, "GJ8V3.N0") END IF
    span = (lon Jupiter - lon Venus) mod 360
    IF ALL p IN [Sun,Moon,Mars,Mercury,Saturn]: 0 < (lon p - lon Venus) mod 360 < span THEN RETURN RESULT("FORMED", TRUE, NONE, "GJ8V3.F") END IF   # Santhanam note
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GJ8V3.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GJ8V3.MISSING | any required input missing | both | INPUT_MISSING |
| GJ8V3.N0 | placements fail | both | NOT_FORMED |
| GJ8V3.F | all between | both | FORMED |
| GJ8V3.N | someone outside | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; Ve 65, Ju 230; others inside the arc | all inside | FORMED | FORMED |
| T2 | outside | one planet 1° behind Venus | N | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → GJ8V3.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
