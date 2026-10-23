# Paravata Yoga  (batch D)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P13, P5, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| dashavarga signs | DV | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| dv_count | "exact" | "at_least" | T1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | 6 good vargas in dashavarga | T0 | BPHS 6.42-53 (Santhanam l.6681); BPHS 7.20 lists D10/D16/D60 (D-19) |
| 2 | Good = exalted, MT, own | T0 | BPHS 6.42-53 |
| 3 | Combust/debilitated/defeated spoils | T0 (war: T1) | BPHS 6.53 (audit_E §9); D-19 not located by red-team |
| 4 | DB Vargottama in the list | T3 | engine DB |
| 5 | "Lomasa" attribution | T3 | name only |

## 4. Pseudocode

```
FUNCTION EVALUATE_DVPARAVATA(chart, config, mode)
    IF ANY input NOT PRESENT IN [D1/2/3/7/9/10/12/16/30/60 signs of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "DVPARAVATA.MISSING") END IF
    P = [p IN 7 grahas with DV(p) = 6]          # DV = good-varga count (P13); "exact" default
    IF config.dv_count = "at_least" THEN P = [p with DV(p) >= 6] END IF
    IF P EMPTY THEN RETURN RESULT("NOT_FORMED", FALSE, NONE, "DVPARAVATA.N") END IF
    IF mode = "WITH" THEN P2 = [p IN P with NOT COMBUST(p) AND NOT DEBILITATED(p) AND NOT WAR_DEFEATED(p)]      # BPHS 6.53
        IF P2 EMPTY THEN RETURN RESULT("FORMED_CANCELLED", FALSE, P, "DVPARAVATA.C") END IF
        RETURN RESULT("FORMED", TRUE, P2, "DVPARAVATA.F") END IF
    RETURN RESULT("FORMED", TRUE, P, "DVPARAVATA.F")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| DVPARAVATA.MISSING | any required input missing | both | INPUT_MISSING |
| DVPARAVATA.N | no planet with count | both | NOT_FORMED |
| DVPARAVATA.C | all such planets spoiled | WITH | FORMED_CANCELLED |
| DVPARAVATA.F | else | both | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | a planet with exactly 6 good vargas, direct, not combust | count | FORMED | FORMED |
| T2 | spoiled | same planet debilitated in D1 | WITH cancels | FORMED | FORMED_CANCELLED |
| T-MISS | missing input | D1/2/3/7/9/10/12/16/30/60 signs of 7 grahas missing | P8 → DVPARAVATA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
