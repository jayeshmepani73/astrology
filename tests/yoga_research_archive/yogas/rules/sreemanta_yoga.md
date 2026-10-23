# Sreemanta Yoga  (batch D)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P10, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| arudha_dual_lord | "stronger" | "primary" | P10 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | 11th from AL occupied or aspected → wealthy | T0 | BPHS 29.8-9 "पदादेकादशे स्थाने ग्रहैर्युक्तोऽथवेक्षिते"; JS 1.3.2 |
| 2 | Aspect = rasi drishti | T1 | Jaimini context |
| 3 | Name Sreemanta | T3 | DB label |
| 4 | DB "2nd from AL" (JUS 1.3.15) | T3 | engine DB |

## 4. Pseudocode

```
FUNCTION EVALUATE_SREEMANTA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SREEMANTA.MISSING") END IF
    AL = ARUDHA(1)                                                     # P10
    IF EXISTS p with HOUSE_FROM(AL, p)=11 OR EXISTS p RASI_ASPECTS(AL+10) THEN RETURN RESULT("FORMED", TRUE, NONE, "SREEMANTA.F") END IF   # BPHS 29.8-9; JS 1.3.2
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "SREEMANTA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| SREEMANTA.MISSING | any required input missing | both | INPUT_MISSING |
| SREEMANTA.F | rule true | both | FORMED |
| SREEMANTA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | occupied | AL Ar; Sa Aq | 11th | FORMED | FORMED |
| T2 | none | 11th from AL empty and unaspected | N | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → SREEMANTA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
