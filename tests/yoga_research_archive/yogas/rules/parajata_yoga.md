# Parajata Yoga  (batch E)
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
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| parajata_mode | "bj_5_6" | "karakamsa" (T3) | BJ 5.6 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Jupiter not aspecting lagna and Moon; or Sun-Moon unaspected by Jupiter; or with malefic | T0 | BJ 5.6 (audit_E_trees §22) |
| 2 | Joined counted as occupying for clause a | T1 | convention |
| 3 | Karakamsa form | T3 (no source) | DB JUS 1.4.44-49 not found |

## 4. Pseudocode

```
FUNCTION EVALUATE_PARAJATA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lon Sun/Moon/Jupiter, lagna_lon, malefics] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "PARAJATA.MISSING") END IF
    a = NOT (ASPECTS(Jupiter, 1) OR H(Jupiter)=1) OR NOT (ASPECTS(Jupiter, H(Moon)) OR JOINED(Jupiter,Moon))   # BJ 5.6 clause 1
    b = JOINED(Sun,Moon) AND NOT ASPECTS(Jupiter, H(Sun))
    c = JOINED(Sun,Moon) AND JOINED_MALEFIC(Sun)
    IF config.parajata_mode = "karakamsa" THEN use DB rule (NO SOURCE) END IF
    IF a OR b OR c THEN RETURN RESULT("FORMED", TRUE, [a,b,c], "PARAJATA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "PARAJATA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| PARAJATA.MISSING | any required input missing | both | INPUT_MISSING |
| PARAJATA.F | a OR b OR c | both | FORMED |
| PARAJATA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | a | Lagna Ar; Ju Ge (aspects Li, Sg, Aq); Moon Le | Ju aspects neither H1 nor Moon | FORMED | FORMED |
| T2 | none | Ju Li (aspects Ar=H1, Aq, Ge); Moon Ge; Su Le | a false; Su ≠ Mo sign | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lon Sun/Moon/Jupiter missing | P8 → PARAJATA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
