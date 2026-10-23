# Shankha Yoga  (batch D)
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
| shankha_lords_together | FALSE | TRUE | T1 |
| shankha_school | "bphs" | "phaladeepika" | PD 6.37 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | L5 & L6 mutual kendras with strong L1; OR L1 & L10 in movable sign with strong L9 | T0 | BPHS 36.13 |
| 2 | PD 6.37 | T0 alt | option |

## 4. Pseudocode

```
FUNCTION EVALUATE_SHANKHA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas, shadbala] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SHANKHA.MISSING") END IF
    a = HOUSE_FROM(LORD(5), LORD(6)) IN [1,4,7,10] AND STRONG(LORD(1))                    # सबले लग्नपे पुत्रषष्ठपौ केन्द्रगौ मिथः
    b = SIGN(LORD(1)) IN movable AND SIGN(LORD(10)) IN movable AND STRONG(LORD(9))        # लग्नकर्मेशौ चरे बलिनि भाग्यपे
    IF config.shankha_lords_together THEN b = b AND JOINED(LORD(1), LORD(10)) END IF
    IF a OR b THEN RETURN RESULT("FORMED", TRUE, [a,b], "SHANKHA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "SHANKHA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| SHANKHA.MISSING | any required input missing | both | INPUT_MISSING |
| SHANKHA.F | rule true | both | FORMED |
| SHANKHA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | a | Lagna Ar; L5 Sun Le, L6 Mercury Sc (Le→Sc 4); Mars strong | a | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → SHANKHA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
