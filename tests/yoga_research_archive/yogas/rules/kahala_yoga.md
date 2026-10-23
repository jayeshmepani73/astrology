# Kahala Yoga  (batch D)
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
| kahala_school | "bphs" | "jataka_parijata", "phaladeepika" | D-2 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | L4 & Jupiter mutual kendras, L1 strong; OR L4 own/exalted joined L10 | T0 | BPHS 36.9 |
| 2 | L4 & L9 | T0 alt | JP 7.130; Raman #15 |
| 3 | PD 6.35 | T0 alt | PD 6.35 |

## 4. Pseudocode

```
FUNCTION EVALUATE_KAHALA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas, shadbala] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KAHALA.MISSING") END IF
    x = Jupiter IF config.kahala_school = "bphs" ELSE LORD(9)
    a = HOUSE_FROM(LORD(4), x) IN [1,4,7,10] AND STRONG(LORD(1))                     # BPHS 36.9 सुखेशेज्यौ मिथः केन्द्रगतौ बलिनि लग्नपे
    b = (OWN(LORD(4)) OR EXALTED(LORD(4))) AND JOINED(LORD(4), LORD(10))      # स्वभोच्चस्थे सुखेशे कर्मपान्विते (Raman: or aspected)
    IF a OR b THEN RETURN RESULT("FORMED", TRUE, [a,b], "KAHALA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KAHALA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| KAHALA.MISSING | any required input missing | both | INPUT_MISSING |
| KAHALA.F | rule true | both | FORMED |
| KAHALA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | a | Lagna Ar; L4 Moon Cn, Jupiter Li (4th from Cn… Cn→Li = 4); Mars strong | a | FORMED | FORMED |
| T2 | b | Moon in Ta (exalted) with Saturn (L10) | b | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → KAHALA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
