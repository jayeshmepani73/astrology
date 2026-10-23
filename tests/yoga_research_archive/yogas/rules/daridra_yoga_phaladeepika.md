# Daridra Yoga (Phaladeepika)  (batch E)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P2, P4.1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| lon_rahu, lon_ketu | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| pd_bhava_mode | "full" (lord OR join OR aspect) | "lord_only" (DB) | PD 6.57 |
| node_aspects | FALSE | TRUE (q19) | T1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Lord of H11 in 6/8/12, or H11 joined/aspected by malefic | T0 | PD 6.57 (audit_E_trees §10-17) |
| 2 | OR (not AND) of the three | T0 | PD 6.57 vā |
| 3 | No cancellation | T0 | PD 6.57-69 silent |
| 4 | Replaces DB "lord in dusthana" (DB = lord_only option) | T1 | audit_E |

## 4. Pseudocode

```
FUNCTION EVALUATE_DARIDRA_PD(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 9 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "DARIDRA_PD.MISSING") END IF
    h = 11                                                       # PD 6.57 bhava list
    a = H(LORD(h)) IN [6,8,12]
    b = EXISTS malefic p (Sun,Mars,Saturn,Rahu,Ketu) with H(p) = h
    c = EXISTS p IN [Sun,Mars,Saturn] with ASPECTS(p, h)      # nodes only if config.node_aspects
    IF config.pd_bhava_mode = "lord_only" THEN b = FALSE; c = FALSE END IF
    IF a OR b OR c THEN RETURN RESULT("FORMED", TRUE, [a,b,c], "DARIDRA_PD.F") END IF      # no bhanga, PD 6.57-69
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "DARIDRA_PD.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| DARIDRA_PD.MISSING | any required input missing | both | INPUT_MISSING |
| DARIDRA_PD.F | a OR b OR c | both | FORMED |
| DARIDRA_PD.N | none | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | lord only | lord of H11 in H8, H11 empty and unaspected | a true | FORMED | FORMED |
| T2 | aspect only | Saturn 3rd/7th/10th aspect on H11, lord well placed | c true; lord_only → N | FORMED | FORMED |
| T3 | clean | lord in kendra, no malefic contact | none | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → DARIDRA_PD.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
