# Rajayoga (Garga - Venus/Jupiter/Moon Pisces)  (batch G)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P4.1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon of the 7 grahas | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
None — no text in the input set gives an alternate.

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Ve+Ju+Mo in Pisces | T0 | Garga Hora 2 |

## 4. Pseudocode

```
FUNCTION EVALUATE_GPISCES(chart, config, mode)
    IF ANY input NOT PRESENT IN [lon Venus/Jupiter/Moon] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GPISCES.MISSING") END IF
    IF SIGN(Venus)=Pisces AND SIGN(Jupiter)=Pisces AND SIGN(Moon)=Pisces THEN RETURN RESULT("FORMED", TRUE, NONE, "GPISCES.F") END IF   # GH 2
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GPISCES.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GPISCES.MISSING | any required input missing | both | INPUT_MISSING |
| GPISCES.F | rule | both | FORMED |
| GPISCES.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Ve 340, Ju 345, Mo 359.9 | all Pi | FORMED | FORMED |
| T2 | boundary | Mo 0.0 (Aries) | N | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lon Venus/Jupiter/Moon missing | P8 → GPISCES.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
