# Deva Mani Yoga  (batch G)
- **Status:** NO SOURCE (T3; not evaluated)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |

## 2. Configuration options (named alternates)
None — no text in the input set gives an alternate.

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Natal rule | no source | all typed and OCR library texts searched for devamaNi / jayama~Ngala (q30 M12); web: none |
| 2 | Horse-marking (Asva Shastra) origin | T3 (unverified) | audit_G #25-26; not confirmed in Brihat Samhita GRETIL (q30) |

## 4. Pseudocode

```
FUNCTION EVALUATE_DEVAMANI(chart, config, mode)
    RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "no natal verse found", "DEVAMANI.P0")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| DEVAMANI.P0 | always | both | NOT_EVALUABLE_NO_SOURCE |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | any chart | any | P0 | NOT_EVALUABLE_NO_SOURCE | NOT_EVALUABLE_NO_SOURCE |

## 7. Gaps / owner decisions
- No natal verse; engine still fires it — code should stop (q30 M12).
