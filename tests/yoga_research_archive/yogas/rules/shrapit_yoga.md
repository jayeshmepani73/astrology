# Shrapit Yoga  (batch E)
- **Status:** NO SOURCE (T3)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P4.1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon_rahu, lon_ketu | formation | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| allow_unsourced_rules | FALSE (NOT_EVALUABLE_NO_SOURCE) | TRUE (evaluate the DB rule, T3) | no verse in the library |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | DB rule: Saturn and Rahu in the same sign | T3 (no source) | engine DB (inventory.md) |
| 2 | Library recheck 2026-10-23 | no source | ~30 library texts searched (audit_E pass 4): not found; modern |

## 4. Pseudocode

```
FUNCTION EVALUATE_SHRAPIT(chart, config, mode)
    IF ANY input NOT PRESENT IN [lon_saturn, lon_rahu] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SHRAPIT.MISSING") END IF
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "Saturn and Rahu in the same sign", "SHRAPIT.P0") END IF
    IF SIGN(Saturn) = SIGN(Rahu) THEN RETURN RESULT("FORMED", TRUE, SIGN(Saturn), "SHRAPIT.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "SHRAPIT.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| SHRAPIT.MISSING | any required input missing | both | INPUT_MISSING |
| SHRAPIT.P0 | allow_unsourced_rules = FALSE (default) | both | NOT_EVALUABLE_NO_SOURCE |
| SHRAPIT.F | DB rule true | both | FORMED (T3) |
| SHRAPIT.N | DB rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T0 | default | any chart | allow FALSE → P0 | NOT_EVALUABLE_NO_SOURCE | NOT_EVALUABLE_NO_SOURCE |
| T1 | allow TRUE; Saturn 0.0 | Sa 0.0, Ra 15 | same sign (0.0 is present, not missing) | FORMED | FORMED |
| T-MISS | missing input | lon_saturn missing | P8 → SHRAPIT.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP: ~30 library texts searched (audit_E pass 4): not found; modern. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.
