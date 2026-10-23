# Deva Mani Yoga  (batch G)
- **Status:** NOT APPLICABLE — not natal (Asva Shastra horse markings)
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
| 1 | DB source is Asva Shastra (horse whorls) | T0 (category fact) | audit_G #25-26 |
| 2 | Engine natal rule | no source | — |

## 4. Pseudocode

```
FUNCTION EVALUATE_DEVAMANI(chart, config, mode)
    RETURN RESULT("NOT_APPLICABLE", FALSE, "horse-marking yoga, not natal", "DEVAMANI.NA")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| DEVAMANI.NA | always | both | NOT_APPLICABLE |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | any | any chart | constant | NOT_APPLICABLE | NOT_APPLICABLE |

## 7. Gaps / owner decisions
- Recommend removing from natal DB; engine bug .get(l11, 0) → 0° Aries.
- Engine still dispatches it; .get(l11,0) bug (mismatches #20).
