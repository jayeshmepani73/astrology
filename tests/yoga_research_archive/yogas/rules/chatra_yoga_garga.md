# Chatra Yoga (Garga)  (batch G)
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
| chatra_include_nodes | FALSE | TRUE | G-4 |
| chatra_all_occupied | FALSE | TRUE | no source |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | All planets in 7, 12, 2, 1 | T0 | Garga Hora 32 (Santhanam; astrojyoti 30) |
| 2 | "Planets" = 7 grahas | T1 | G-4 |
| 3 | All four occupied | no source | ALT |

## 4. Pseudocode

```
FUNCTION EVALUATE_GCHATRA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GCHATRA.MISSING") END IF
    ps = 7 grahas + ([Rahu,Ketu] IF config.chatra_include_nodes)
    IF ALL p IN ps: H(p) IN [1,2,7,12] AND (NOT config.chatra_all_occupied OR each of 1,2,7,12 occupied) THEN RETURN RESULT("FORMED", TRUE, NONE, "GCHATRA.F") END IF     # GH 32
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GCHATRA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GCHATRA.MISSING | any required input missing | both | INPUT_MISSING |
| GCHATRA.F | rule | both | FORMED |
| GCHATRA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; grahas in Ar, Ta, Li, Pi only; Ra Ge | nodes excluded | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → GCHATRA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
