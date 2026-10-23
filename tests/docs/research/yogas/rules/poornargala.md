# poornargala  (batch C)
- **Status:** BLOCKED — only modern source (Rangacharya, T2); "Yogada" definition (Lesson 3) not retrieved; not evaluable
- **Engine method / dispatch (audit):** argala family (audit_C §24–28: not patched)
- **Primitives used:** HOUSE_FROM, argala 2/4/11, virodha 12/10/3 (JUS 1.1.5-9) (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| Yogada (aspecting planet across D1/D9/D3) | formation | NOT DEFINED in inputs |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| allow_unsourced_rules | FALSE | no evaluable alternate exists | — |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Rule: Yogada in movable sign, 3 occupied argala signs covering movable/fixed/dual | T2 | I. Rangacharya, Lessons in Jaimini Astrology 4 (audit_C §24–28) |
| 2 | virodhargala signs empty; reverse count from even signs | T2 | Rangacharya (audit_C) |
| 3 | JUS 1.1.5-9 argala/virodha houses | T0 | audit_C — but JUS names no such yogas |
| 4 | Yogada definition | no source | Lesson 3 not retrieved |

## 4. Pseudocode

```
FUNCTION EVALUATE_POORNARGALA(chart, config, mode)
    RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "Yogada undefined in input set; only modern source", "POORNARGALA.P0")
END FUNCTION
# Decision tree withheld rather than invented (audit_C §24–28). Skeleton once Yogada is supplied:
#   IF NOT PRESENT(yogada) THEN INPUT_MISSING
#   count direction: forward from odd sign, reverse from even sign (Rangacharya)
#   argala houses [2, 4, 11] from yogada sign; virodha [12, 10, 3] must be empty
#   apply the family-specific threshold: Yogada in movable sign, 3 occupied argala signs covering movable/fixed/dual
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| POORNARGALA.P0 | always | both | NOT_EVALUABLE_NO_SOURCE |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | default | any | P0 | NOT_EVALUABLE_NO_SOURCE | same |

## 7. Gaps / owner decisions
- Owner: supply Rangacharya Lesson 3 (Yogada) or an Arsha source; until then not evaluable.
- Old engine logic (any planet as Yogada; occupation of 2/4/11) disagrees with the only source.
