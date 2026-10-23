# Amsavatara Yoga  (batch D)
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
None — no text in the input set gives an alternate.

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Venus, Jupiter in kendras; exalted Saturn in kendra; movable lagna | T0 | JP 7.160 (V.S. Sastri, read: audit_D jp7_128_163.txt l.380) |
| 2 | CKN 5374 chart-specific variant | T2 | not implemented |

## 4. Pseudocode

```
FUNCTION EVALUATE_AMSA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon Venus/Jupiter/Saturn] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "AMSA.MISSING") END IF
    IF H(Venus) IN [1,4,7,10] AND H(Jupiter) IN [1,4,7,10] AND SIGN(Saturn)=Libra AND H(Saturn) IN [1,4,7,10] AND SIGN(lagna) IN movable THEN
        RETURN RESULT("FORMED", TRUE, NONE, "AMSA.F") END IF                              # JP 7.160
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "AMSA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| AMSA.MISSING | any required input missing | both | INPUT_MISSING |
| AMSA.F | rule true | both | FORMED |
| AMSA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Cn; Sa Li (H4); Ju Cn (H1); Ve Cp (H7) | all | FORMED | FORMED |
| T2 | fixed lagna | Lagna Le | N | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → AMSA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
