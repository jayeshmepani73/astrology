# Saraswati Yoga (Nadi)  (batch G)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P2, STRONG(q09), P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| shadbala virupas per graha | STRONG (q09) | INPUT_MISSING when strength_mode = "shadbala" |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| strength_mode | "shadbala" (BPHS 27.32-33 minimums; q09) | "positional" (own/MT/exalted, or kendra; not combust) — T2 | q09 — T0 |
| saraswati_strength | "shadbala" (q09) | "sthana_165" (audit_G), "dignity_proxy" | T0/T3 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Jup, Ven, Mer each in kendra, kona or 2nd | T0 | PD 6.26-27 (library grep: only PD) |
| 2 | Jupiter own/exalted/friend | T0 | PD 6.26 |
| 3 | Jupiter strong: sthana ≥165 (audit_G) — here STRONG per q09 | T0 | BPHS 27.32-35 |
| 4 | BNN "linked" form | T3 | unverifiable |

## 4. Pseudocode

```
FUNCTION EVALUATE_SARASWATI(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon Jupiter/Venus/Mercury, shadbala] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SARASWATI.MISSING") END IF
    IF ANY p IN [Jupiter,Venus,Mercury] with H(p) NOT IN [1,2,4,5,7,9,10] THEN RETURN RESULT("NOT_FORMED", FALSE, p, "SARASWATI.N") END IF   # PD 6.26
    IF DIGNITY(Jupiter) NOT IN [exalted, MT, own, friend, great friend] THEN RETURN RESULT("NOT_FORMED", FALSE, "Jupiter dignity", "SARASWATI.N2") END IF
    IF NOT STRONG(Jupiter) THEN RETURN RESULT("NOT_FORMED", FALSE, "Jupiter weak", "SARASWATI.N3") END IF
    RETURN RESULT("FORMED", TRUE, NONE, "SARASWATI.F")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| SARASWATI.MISSING | any required input missing | both | INPUT_MISSING |
| SARASWATI.N | placement fails | both | NOT_FORMED |
| SARASWATI.N2 | dignity fails | both | NOT_FORMED |
| SARASWATI.N3 | weak | both | NOT_FORMED |
| SARASWATI.F | else | both | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Cn; Ju Cn (H1 exalted, strong); Ve Sc (H5); Me Le (H2) | all | FORMED | FORMED |
| T2 | placement | Me Ge (H12) | N | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → SARASWATI.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
