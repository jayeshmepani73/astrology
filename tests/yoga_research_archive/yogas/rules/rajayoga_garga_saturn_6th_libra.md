# Rajayoga (Garga - Saturn 6th Libra)  (batch G)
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
| 1 | Saturn in Libra as 6th (Taurus lagna) | T0 | Garga Hora 54(b); DB Taurus lagna is consistent |

## 4. Pseudocode

```
FUNCTION EVALUATE_GS6L(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon Saturn] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GS6L.MISSING") END IF
    IF SIGN(Saturn)=Libra AND H(Saturn)=6 THEN RETURN RESULT("FORMED", TRUE, NONE, "GS6L.F") END IF     # GH 54(b)
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GS6L.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GS6L.MISSING | any required input missing | both | INPUT_MISSING |
| GS6L.F | rule | both | FORMED |
| GS6L.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ta; Sa Li | H6 | FORMED | FORMED |
| T2 | not 6th | Lagna Pi; Sa Li (H8) | N | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → GS6L.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
