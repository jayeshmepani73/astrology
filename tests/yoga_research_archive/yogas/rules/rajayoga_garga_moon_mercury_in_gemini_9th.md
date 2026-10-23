# Rajayoga (Garga - Moon & Mercury in Gemini 9th)  (batch G)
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
| 1 | Moon+Mercury in Gemini as 9th (implies Libra lagna) | T0 | Garga Hora 54(c) |

## 4. Pseudocode

```
FUNCTION EVALUATE_GMM9(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon Moon/Mercury] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GMM9.MISSING") END IF
    IF SIGN(Moon)=Gemini AND SIGN(Mercury)=Gemini AND H(Moon)=9 THEN RETURN RESULT("FORMED", TRUE, NONE, "GMM9.F") END IF   # GH 54(c)
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GMM9.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GMM9.MISSING | any required input missing | both | INPUT_MISSING |
| GMM9.F | rule | both | FORMED |
| GMM9.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Li; Mo, Me Ge | H9 | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → GMM9.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
