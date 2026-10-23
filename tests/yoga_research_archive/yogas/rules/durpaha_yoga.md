# Durpaha Yoga  (batch F)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P5, P9, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| speed_deg_per_day per graha | SWIFTER (P9) | mean order used, RESULT flagged UNVERIFIED |
| karya house (default 10) | K | default 10 |

## 2. Configuration options (named alternates)
None — no text in the input set gives an alternate.

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Any of six afflictions | T0 | TBh 4.30 |
| 2 | Rahu mouth/tail, ST 2.73-74 Moon rules | no source | not evaluated |

## 4. Pseudocode

```
FUNCTION EVALUATE_DURPHA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "DURPHA.MISSING") END IF
    FOR p IN 7 grahas:
        IF COMBUST(p) OR RETRO(p) OR malefic contact OR H(p) IN [6,8,12] OR SIGN(p) = 7th from own domicile OR ITHASALA with a fallen planet
           THEN collect p END IF                                   # TBh 4.30
    IF collected THEN RETURN RESULT("FORMED", TRUE, collected, "DURPHA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "DURPHA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| DURPHA.MISSING | any required input missing | both | INPUT_MISSING |
| DURPHA.F | any planet afflicted (reported per planet) | both | FORMED |
| DURPHA.N | none | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Sa retrograde | retro | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → DURPHA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
