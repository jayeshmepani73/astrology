# Rajayoga (Garga - Sun in 9th Leo)  (batch G)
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
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| include_gh54a | TRUE | FALSE | audit_G #20 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Sun in Leo 9th: co-born die; survivor becomes king | T0 | Garga Hora 27 |
| 2 | Sun in Leo 10th Rajayoga | T0 | Garga Hora 54(a) |

## 4. Pseudocode

```
FUNCTION EVALUATE_GSUN9(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon Sun] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GSUN9.MISSING") END IF
    IF SIGN(Sun)=Leo AND H(Sun)=9 THEN RETURN RESULT("CONDITIONAL", FALSE, "GH 27 co-born arishta; royal only if a co-born survives", "GSUN9.K") END IF
    IF config.include_gh54a AND SIGN(Sun)=Leo AND H(Sun)=10 THEN RETURN RESULT("FORMED", TRUE, "GH 54(a)", "GSUN9.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GSUN9.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GSUN9.MISSING | any required input missing | both | INPUT_MISSING |
| GSUN9.K | GH27 | both | CONDITIONAL |
| GSUN9.F | GH54a option | both | FORMED |
| GSUN9.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | conditional | Lagna Sg; Su Le | H9 | CONDITIONAL | CONDITIONAL |
| T2 | 54a | Lagna Sc; Su Le (H10); include_gh54a | H10 | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → GSUN9.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
