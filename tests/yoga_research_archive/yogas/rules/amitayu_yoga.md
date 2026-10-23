# Amitayu Yoga  (batch E)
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
| 1 | Cancer lagna; Moon+Jupiter in lagna; Mercury, Venus in kendras; other planets in 3/6/11 | T0 | BPHS 43.55 (audit_E_trees §1) |
| 2 | Nodes not tested | T1 | verse silent |
| 3 | No cancellation exists | T0 | BPHS 43.55 silent |

## 4. Pseudocode

```
FUNCTION EVALUATE_AMITAYU(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon Moon/Jupiter/Mercury/Venus/Sun/Mars/Saturn] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "AMITAYU.MISSING") END IF
    f1 = SIGN(lagna) = Cancer                                   # BPHS 43.55
    f2 = H(Moon) = 1 AND H(Jupiter) = 1                         # BPHS 43.55
    f3 = H(Mercury) IN [1,4,7,10] AND H(Venus) IN [1,4,7,10]     # BPHS 43.55
    f4 = H(Sun) IN [3,6,11] AND H(Mars) IN [3,6,11] AND H(Saturn) IN [3,6,11]   # "other planets", BPHS 43.55
    IF f1 AND f2 AND f3 AND f4 THEN RETURN RESULT("FORMED", TRUE, "amita ayu", "AMITAYU.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, first_failed(f1,f2,f3,f4), "AMITAYU.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| AMITAYU.MISSING | any required input missing | both | INPUT_MISSING |
| AMITAYU.F | f1-f4 all true | both | FORMED |
| AMITAYU.N | any of f1-f4 false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Cn 5; Mo 10, Ju 20 (Cn); Me 190 (Li=H4), Ve 280 (Cp=H7); Su 155 (Vi=H3), Ma 255 (Sg=H6), Sa 50 (Ta=H11) | f1..f4 true | FORMED | FORMED |
| T2 | one malefic outside | as T1 but Sa 100 (Cn=H1) | f4 false | NOT_FORMED | NOT_FORMED |
| T3 | wrong lagna | Lagna Le 125, rest as T1 | f1 false | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → AMITAYU.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
