# Ikkabala Yoga  (batch F)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P9, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| ikkavala_mode | "st" | "yadava" | red-team F-1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | All 7 planets in 1,2,4,5,7,8,10,11 | T0 | ST 2.17 (HR quote; audit_F §1) |
| 2 | Pair form | T0 (rejected by Balabhadra) | TYS 6.5 |
| 3 | Whole-sign houses | T1 | bhava cusps absent; ALT HR 1.9 quadrant |

## 4. Pseudocode

```
FUNCTION EVALUATE_IKKA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "IKKA.MISSING") END IF
    st = ALL p IN 7 grahas: H(p) IN [1,2,4,5,7,8,10,11]          # ST 2.17 (kendra + panaphara)
    yad = EXISTS pair (a,b) in angles/succedents with T_ASPECT(a,b)   # TYS 6.5 (Yadava), reported always
    r = st IF config.ikkavala_mode = "st" ELSE yad
    IF r THEN RETURN RESULT("FORMED", TRUE, [st,yad], "IKKA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, [st,yad], "IKKA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| IKKA.MISSING | any required input missing | both | INPUT_MISSING |
| IKKA.F | selected form true | both | FORMED |
| IKKA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | all non-cadent | Lagna Ar; planets in Ar, Ta, Cn, Le, Li | all in 1,2,4,5,7 | FORMED | FORMED |
| T2 | one cadent | as T1 + Sa in Ge (H3) | st false | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → IKKA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
