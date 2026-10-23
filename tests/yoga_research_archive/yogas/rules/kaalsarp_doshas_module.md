# Kaalsarp (doshas module)  (batch F)
- **Status:** ALIAS → Kaal Sarp Yoga (batch E)
- **Engine method / dispatch (audit):** doshas.check_kaalsarp
- **Primitives used:** P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

> Routes to kaal_sarp_yoga.md; same rule, same NO SOURCE status.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon of the 7 grahas | formation | INPUT_MISSING |
| lon_rahu, lon_ketu | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
None — no text in the input set gives an alternate.

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Same rule as Kaal Sarp Yoga | T3 (no source) | audit_F #36; audit_E pass 4 |

## 4. Pseudocode

```
FUNCTION EVALUATE_KAALSARP_ALIAS(chart, config, mode)
    RETURN EVALUATE_KAALSARP(chart, config, mode)
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| ALIAS | delegates | both | as kaal_sarp_yoga.md |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | alias | any | delegates | = Kaal Sarp | = Kaal Sarp |

## 7. Gaps / owner decisions
- none
