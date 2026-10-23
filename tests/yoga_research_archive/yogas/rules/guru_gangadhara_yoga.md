# Guru Gangadhara Yoga  (batch D)
- **Status:** NO SOURCE (T3)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P4.1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| lon_rahu, lon_ketu | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| allow_unsourced_rules | FALSE (NOT_EVALUABLE_NO_SOURCE) | TRUE (evaluate the DB rule, T3) | no verse in the library |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | DB rule: Saturn, Moon, Jupiter conjunct or mutual trines | T3 (no source) | engine DB (inventory.md) |
| 2 | Library recheck 2026-10-23 | no source | DB only (D-21); engine dispatched to Hara |

## 4. Pseudocode

```
FUNCTION EVALUATE_GANGADHARA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 9 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GANGADHARA.MISSING") END IF
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "Saturn, Moon, Jupiter conjunct or mutual trines", "GANGADHARA.P0") END IF
    IF all three same sign OR mutually in 1/5/9 THEN RETURN RESULT("FORMED", TRUE, NONE, "GANGADHARA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GANGADHARA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GANGADHARA.MISSING | any required input missing | both | INPUT_MISSING |
| GANGADHARA.P0 | allow_unsourced_rules = FALSE (default) | both | NOT_EVALUABLE_NO_SOURCE |
| GANGADHARA.F | DB rule true | both | FORMED (T3) |
| GANGADHARA.N | DB rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T0 | default | any chart | allow FALSE → P0 | NOT_EVALUABLE_NO_SOURCE | NOT_EVALUABLE_NO_SOURCE |
| T1 | allow TRUE | chart satisfying the DB condition literally | DB rule | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → GANGADHARA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP: DB only (D-21); engine dispatched to Hara. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.
