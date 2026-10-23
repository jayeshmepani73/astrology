# Bheri Yoga  (batch D)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P2, P4.1, STRONG(q09), P8 (see `primitives.md`)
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
| bheri_exclusive | FALSE | TRUE | D-5 |
| bheri_include_nodes | FALSE | TRUE | T1 |
| bheri_school | "bphs" | "jataka_parijata" | JP 7.140 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | L9 strong AND (planets in 2,12,1,7 OR Venus, Jupiter, L1 in kendras) | T0 | BPHS 36.15 "सबले भाग्यपे भेरी खगैः स्वान्त्योदयास्तगैः …" |
| 2 | "each house occupied" vs exclusive | T1 | red-team D-5; option |
| 3 | 7 grahas only | T1 | Raman 1947 |
| 4 | STRONG | T0 | q09 |
| 5 | JP 7.140 (L10 in occupancy branch) | T0 alt | JP 7.140 |

## 4. Pseudocode

```
FUNCTION EVALUATE_BHERI(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas, shadbala] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "BHERI.MISSING") END IF
    IF NOT STRONG(LORD(9)) THEN RETURN RESULT("NOT_FORMED", FALSE, "L9 weak", "BHERI.N0") END IF          # भाग्यपे सबले, BPHS 36.15
    ps = 7 grahas + ([Rahu,Ketu] IF config.bheri_include_nodes)
    occ = each of houses 1,2,7,12 holds ≥1 of ps; IF config.bheri_exclusive THEN occ = occ AND ALL p IN ps: H(p) IN [1,2,7,12] END IF
    kv = H(Venus) IN [1,4,7,10] AND H(Jupiter) IN [1,4,7,10] AND H(LORD(1)) IN [1,4,7,10]
    IF occ OR kv THEN RETURN RESULT("FORMED", TRUE, [occ,kv], "BHERI.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "BHERI.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| BHERI.MISSING | any required input missing | both | INPUT_MISSING |
| BHERI.N0 | L9 weak | both | NOT_FORMED |
| BHERI.F | branch true | both | FORMED |
| BHERI.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | kendra branch | Lagna Ar; L9 Jupiter strong in H4 (Cn); Ve H7; Ma (L1) H1 | kv | FORMED | FORMED |
| T2 | weak L9 | same, Jupiter below 390 virupas | N0 | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → BHERI.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
