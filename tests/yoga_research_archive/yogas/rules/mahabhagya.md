# Mahabhagya  (batch D)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P14, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| gender | branch | NOT_EVALUABLE |
| sun_altitude | P14 | fallback T1 |

## 2. Configuration options (named alternates)
None — no text in the input set gives an alternate.

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Male: day, lagna/Sun/Moon odd; female: night, even | T0 | PD 6.14 "ओजेष्वर्केन्दुलग्नान्यजनि दिवि पुमंश्चेन्महाभाग्ययोगः" |
| 2 | Day birth | T0 / T1 fallback | P14 |

## 4. Pseudocode

```
FUNCTION EVALUATE_MAHABHAGYA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon Sun/Moon, gender, day/night] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "MAHABHAGYA.MISSING") END IF
    IF gender NOT IN [male,female] THEN RETURN RESULT("NOT_EVALUABLE", FALSE, "gender", "MAHABHAGYA.NE") END IF
    odd = ALL x IN [lagna, Sun, Moon]: SIGN(x) odd; even = ALL even
    IF (gender = male AND DAY_BIRTH AND odd) OR (gender = female AND NOT DAY_BIRTH AND even) THEN RETURN RESULT("FORMED", TRUE, NONE, "MAHABHAGYA.F") END IF   # PD 6.14
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "MAHABHAGYA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| MAHABHAGYA.MISSING | any required input missing | both | INPUT_MISSING |
| MAHABHAGYA.NE | no gender | both | NOT_EVALUABLE |
| MAHABHAGYA.F | rule | both | FORMED |
| MAHABHAGYA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | male | day; Lagna Ar, Su Ge, Mo Li | odd all | FORMED | FORMED |
| T2 | female day | female, day, all even | night required | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → MAHABHAGYA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
