# parama raja yoga (jaimini)  (batch C)
- **Status:** ALIAS of Jaimini Rajayoga (audit_C §17); dead BPHS-39.48-like version unused
- **Engine method / dispatch (audit):** delegates to jaimini rajayoga (C11)
- **Primitives used:** see jaimini_rajayoga.md (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| as jaimini rajayoga | all | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| as jaimini rajayoga |  |  |  |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Same rule as Jaimini Rajayoga | T0 | JUS 1.3.24 (audit_C §17) |
| 2 | dead version: benefics in kendras, malefics in 3/6/11 | T2 (resembles BPHS 39.48; thresholds wrong) | audit_C §17 — not used |

## 4. Pseudocode

```
FUNCTION EVALUATE_PARAMA_RAJA(chart, config, mode)
    SET r TO EVALUATE_JAIMINI_RY(chart, config, mode)
    RETURN RESULT(r.status, r.valid, r.computed_value, "PARAMA." + r.reason)
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| PARAMA.JRY.* | as jaimini rajayoga | both | same as JRY |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | delegation | any | mirrors JRY | = JRY | = JRY |

## 7. Gaps / owner decisions
- Owner: should "Parama Raja" instead map to BPHS 39.48 (benefics in kendras, malefics 3/6/11)? Verse not read in inputs.
