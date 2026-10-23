# Rajayoga (Garga - Moon/Saturn 2nd, Jupiter Aries)  (batch G)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P4.1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| lon_rahu, lon_ketu | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
None — no text in the input set gives an alternate.

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Mo+Sa 2nd, Jupiter Aries, Rahu+Venus 10th | T0 | Garga Hora 35 |
| 2 | DB fixed Libra lagna | T3 | unsupported |

## 4. Pseudocode

```
FUNCTION EVALUATE_GMS2(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 9 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GMS2.MISSING") END IF
    IF H(Moon)=2 AND H(Saturn)=2 AND SIGN(Jupiter)=Aries AND H(Rahu)=10 AND H(Venus)=10 THEN RETURN RESULT("FORMED", TRUE, NONE, "GMS2.F") END IF   # GH 35
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GMS2.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GMS2.MISSING | any required input missing | both | INPUT_MISSING |
| GMS2.F | all | both | FORMED |
| GMS2.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Li; Mo, Sa Sc; Ju Ar; Ra, Ve Cn | all | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → GMS2.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
