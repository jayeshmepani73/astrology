# Rajayoga (Garga - Libra Lagna Specific)  (batch G)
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
| 1 | All 8 placements | T0 | Garga Hora 57-58 |
| 2 | Balarishta flag | T0 | GH 59 |
| 3 | DB rule (Libra + Moon/Mercury 9th) | T3 | engine DB |

## 4. Pseudocode

```
FUNCTION EVALUATE_GLIBRA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GLIBRA.MISSING") END IF
    IF SIGN(lagna)=Libra AND SIGN(Saturn)=Libra AND SIGN(Jupiter)=Taurus AND SIGN(Moon)=Gemini AND SIGN(Mars)=Capricorn AND SIGN(Venus)=Leo AND SIGN(Mercury)=Virgo AND SIGN(Sun)=Virgo
        THEN RETURN RESULT("FORMED", TRUE, "balarishta flag: 8th or 12th year (GH 59)", "GLIBRA.F") END IF     # GH 57-58
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GLIBRA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GLIBRA.MISSING | any required input missing | both | INPUT_MISSING |
| GLIBRA.F | all | both | FORMED |
| GLIBRA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | exact chart | all | FORMED | FORMED |
| T2 | partial | Saturn in Sc | N | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → GLIBRA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
