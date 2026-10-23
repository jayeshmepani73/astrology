# Mridanga  (batch D)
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
| mridanga_min | 2 | 1 | T1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | L1 strong; planets own/exalted in kendra/kona | T0 | BPHS 36.17 |
| 2 | Minimum count 2 (plural) | T1 | D-6 |
| 3 | JP 7.142 | T0 alt | JP |

## 4. Pseudocode

```
FUNCTION EVALUATE_MRIDANGA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas, shadbala] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "MRIDANGA.MISSING") END IF
    k = COUNT p IN 7 grahas with H(p) IN [1,4,5,7,9,10] AND (OWN(p) OR EXALTED(p))        # BPHS 36.17 खेटाः … स्वभोच्चगाः
    IF STRONG(LORD(1)) AND k >= config.mridanga_min THEN RETURN RESULT("FORMED", TRUE, k, "MRIDANGA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, k, "MRIDANGA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| MRIDANGA.MISSING | any required input missing | both | INPUT_MISSING |
| MRIDANGA.F | rule true | both | FORMED |
| MRIDANGA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; Mars strong; Ju Cn exalted H4; Sa Li exalted H7 | k=2 | FORMED | FORMED |
| T2 | one | only Ju | k=1 | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → MRIDANGA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
