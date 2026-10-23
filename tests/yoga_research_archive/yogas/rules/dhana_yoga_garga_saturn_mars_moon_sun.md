# Dhana Yoga (Garga - Saturn/Mars/Moon/Sun)  (batch G)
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
| 1 | Sa Aq, Ma Cp, Mo Ar, Sun 2nd | T0 | Garga Hora 52 |

## 4. Pseudocode

```
FUNCTION EVALUATE_GDHANA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon Saturn/Mars/Moon/Sun] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GDHANA.MISSING") END IF
    IF SIGN(Saturn)=Aquarius AND SIGN(Mars)=Capricorn AND SIGN(Moon)=Aries AND H(Sun)=2 THEN RETURN RESULT("FORMED", TRUE, NONE, "GDHANA.F") END IF   # GH 52
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GDHANA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GDHANA.MISSING | any required input missing | both | INPUT_MISSING |
| GDHANA.F | all | both | FORMED |
| GDHANA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Cp; Sa Aq, Ma Cp, Mo Ar, Su Aq (H2) | all | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → GDHANA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
