# Lakshmi Yoga  (batch D)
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
| lakshmi_school | "bphs" | "phaladeepika", "jataka_parijata" | D-11 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | L9 in kendra in MT/own/exalted, L1 strong | T0 | BPHS 36.27 "केन्द्रे मूलत्रिकोणस्ते भाग्येशे वा स्वभोच्चगे । लग्नाधिपे बलाढ्ये" |
| 2 | Kendra/kona | T0 alt | PD 6.21 |
| 3 | JP 7.152 | T0 alt | JP |

## 4. Pseudocode

```
FUNCTION EVALUATE_LAKSHMI(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas, shadbala] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "LAKSHMI.MISSING") END IF
    l9 = LORD(9)
    IF config.lakshmi_school = "phaladeepika" THEN hs = [1,4,5,7,9,10] ELSE hs = [1,4,7,10] END IF
    IF H(l9) IN hs AND (MT(l9) OR OWN(l9) OR EXALTED(l9)) AND STRONG(LORD(1)) THEN RETURN RESULT("FORMED", TRUE, NONE, "LAKSHMI.F") END IF   # BPHS 36.27
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "LAKSHMI.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| LAKSHMI.MISSING | any required input missing | both | INPUT_MISSING |
| LAKSHMI.F | rule true | both | FORMED |
| LAKSHMI.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; Ju (L9) Cn H4 exalted; Mars strong | all | FORMED | FORMED |
| T2 | trine | Ju Sg (H9 own) | default N; PD F | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → LAKSHMI.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
