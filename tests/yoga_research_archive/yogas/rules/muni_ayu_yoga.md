# Muni Ayu Yoga  (batch E)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P5, P13, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| D1/2/3/7/9/10/12/16/30/60 signs | DV counts | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| muni_varga_count | "exact" | "at_least" | audit_E §9 — T1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Jupiter in lagna in Simhasana (5), Mars Paravata (6), Saturn Devaloka (7) | T0 | BPHS 43.58; 6.45-47 |
| 2 | Dashavarga counts | T0 | P13 (BPHS Santhanam l.6681) |
| 3 | Combust/debilitated spoils the varga yoga | T0 | BPHS 6.53 |

## 4. Pseudocode

```
FUNCTION EVALUATE_MUNI(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, dashavarga signs of Jupiter/Mars/Saturn] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "MUNI.MISSING") END IF
    cmp = "=" IF config.muni_varga_count = "exact" ELSE ">="
    f = H(Jupiter)=1 AND DV(Jupiter) cmp 5 AND DV(Mars) cmp 6 AND DV(Saturn) cmp 7        # BPHS 43.58; P13
    IF NOT f THEN RETURN RESULT("NOT_FORMED", FALSE, [DV(Jupiter),DV(Mars),DV(Saturn)], "MUNI.N") END IF
    IF mode = "WITH" AND ANY p IN [Jupiter,Mars,Saturn] (COMBUST(p) OR DEBILITATED(p)) THEN
        RETURN RESULT("FORMED_CANCELLED", FALSE, "combust/debilitated", "MUNI.C") END IF               # BPHS 6.53
    RETURN RESULT("FORMED", TRUE, "muni ayu", "MUNI.F")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| MUNI.MISSING | any required input missing | both | INPUT_MISSING |
| MUNI.F | counts met, no spoiler | both | FORMED |
| MUNI.C | counts met, a spoiler | WITH | FORMED_CANCELLED |
| MUNI.N | counts not met | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Ju H1 DV=5, Ma DV=6, Sa DV=7, none combust | f true | FORMED | FORMED |
| T2 | exact vs at_least | Ju DV=6 | exact fails; at_least passes | NOT_FORMED (exact) | NOT_FORMED (exact) |
| T3 | spoiler | T1 with Ma debilitated in D1 | WITH cancels | FORMED | FORMED_CANCELLED |
| T-MISS | missing input | lagna_lon missing | P8 → MUNI.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
