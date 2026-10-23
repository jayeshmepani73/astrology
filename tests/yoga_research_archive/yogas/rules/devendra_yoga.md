# Devendra Yoga  (batch D)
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
| 1 | DB rule: Fixed lagna AND L1-L11 exchange AND L2-L10 exchange | T3 (no source) | engine DB (inventory.md) |
| 2 | Library recheck 2026-10-23 | no source | BPHS 36 (Sanskrit) has no Devendra; Saravali 1907 OCR, JP 7, HS 19 searched (audit_D) |

## 4. Pseudocode

```
FUNCTION EVALUATE_DEVENDRA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "DEVENDRA.MISSING") END IF
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "Fixed lagna AND L1-L11 exchange AND L2-L10 exchange", "DEVENDRA.P0") END IF
    IF SIGN(lagna) IN fixed AND EXCHANGE(LORD(1),LORD(11)) AND EXCHANGE(LORD(2),LORD(10)) THEN RETURN RESULT("FORMED", TRUE, NONE, "DEVENDRA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "DEVENDRA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| DEVENDRA.MISSING | any required input missing | both | INPUT_MISSING |
| DEVENDRA.P0 | allow_unsourced_rules = FALSE (default) | both | NOT_EVALUABLE_NO_SOURCE |
| DEVENDRA.F | DB rule true | both | FORMED (T3) |
| DEVENDRA.N | DB rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T0 | default | any chart | allow FALSE → P0 | NOT_EVALUABLE_NO_SOURCE | NOT_EVALUABLE_NO_SOURCE |
| T1 | allow TRUE | Lagna Ta; Ve in Pi, Ju in Ta; Me in Aq, Sa in Ge | both exchanges | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → DEVENDRA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP: BPHS 36 (Sanskrit) has no Devendra; Saravali 1907 OCR, JP 7, HS 19 searched (audit_D). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.
