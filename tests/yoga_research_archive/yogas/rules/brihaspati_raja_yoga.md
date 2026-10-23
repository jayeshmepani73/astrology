# Brihaspati Raja Yoga  (batch G)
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
| 1 | DB rule: Saturn in 10th AND Moon in 4th in Cancer/Capricorn | T3 (no source) | engine DB (inventory.md) |
| 2 | Library recheck 2026-10-23 | no source | no classical source found (audit_G #28) |

## 4. Pseudocode

```
FUNCTION EVALUATE_BRIHASPATI(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon Saturn/Moon] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "BRIHASPATI.MISSING") END IF
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "Saturn in 10th AND Moon in 4th in Cancer/Capricorn", "BRIHASPATI.P0") END IF
    IF H(Saturn)=10 AND H(Moon)=4 AND SIGN(Moon) IN [Cancer,Capricorn] THEN RETURN RESULT("FORMED", TRUE, NONE, "BRIHASPATI.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "BRIHASPATI.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| BRIHASPATI.MISSING | any required input missing | both | INPUT_MISSING |
| BRIHASPATI.P0 | allow_unsourced_rules = FALSE (default) | both | NOT_EVALUABLE_NO_SOURCE |
| BRIHASPATI.F | DB rule true | both | FORMED (T3) |
| BRIHASPATI.N | DB rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T0 | default | any chart | allow FALSE → P0 | NOT_EVALUABLE_NO_SOURCE | NOT_EVALUABLE_NO_SOURCE |
| T1 | allow TRUE | Lagna Ar; Sa Cp; Mo Cn | all | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → BRIHASPATI.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP: no classical source found (audit_G #28). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.
