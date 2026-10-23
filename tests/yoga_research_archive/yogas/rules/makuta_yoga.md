# Makuta Yoga  (batch D)
- **Status:** NO SOURCE (T3)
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
| allow_unsourced_rules | FALSE (NOT_EVALUABLE_NO_SOURCE) | TRUE (evaluate the DB rule, T3) | no verse in the library |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | DB rule: Jupiter in 9th from L9 AND benefic in 9th from Jupiter AND Saturn in 10th | T3 (no source) | engine DB (inventory.md) |
| 2 | Library recheck 2026-10-23 | no source | not in BPHS 36, JP 7, Saravali, HS (audit_D; D-21) |

## 4. Pseudocode

```
FUNCTION EVALUATE_MAKUTA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "MAKUTA.MISSING") END IF
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "Jupiter in 9th from L9 AND benefic in 9th from Jupiter AND Saturn in 10th", "MAKUTA.P0") END IF
    IF HOUSE_FROM(LORD(9), Jupiter)=9 AND EXISTS benefic with HOUSE_FROM(Jupiter, p)=9 AND H(Saturn)=10 THEN RETURN RESULT("FORMED", TRUE, NONE, "MAKUTA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "MAKUTA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| MAKUTA.MISSING | any required input missing | both | INPUT_MISSING |
| MAKUTA.P0 | allow_unsourced_rules = FALSE (default) | both | NOT_EVALUABLE_NO_SOURCE |
| MAKUTA.F | DB rule true | both | FORMED (T3) |
| MAKUTA.N | DB rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T0 | default | any chart | allow FALSE → P0 | NOT_EVALUABLE_NO_SOURCE | NOT_EVALUABLE_NO_SOURCE |
| T1 | allow TRUE | Lagna Ta; L9 Saturn Aq (H10); Ju Li (9th from Aq); Ve Ge (9th from Li) | all | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → MAKUTA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP: not in BPHS 36, JP 7, Saravali, HS (audit_D; D-21). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.
