# Bahistree Yoga  (batch E)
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
| 1 | DB rule: Moon aspects/occupies 4th AND ≥2 malefics join/aspect 10th; Jupiter on 4th or lagna cancels (Lomasa) | T3 (no source) | engine DB (inventory.md) |
| 2 | Library recheck 2026-10-23 | no source | Lomasa Samhita not found |
| 3 | DB cancellation: Jupiter aspects 4th or lagna | T3 (no source) | engine DB |

## 4. Pseudocode

```
FUNCTION EVALUATE_BAHISTREE(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 9 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "BAHISTREE.MISSING") END IF
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "Moon aspects/occupies 4th AND ≥2 malefics join/aspect 10th; Jupiter on 4th or lagna cancel", "BAHISTREE.P0") END IF
    f = (H(Moon)=4 OR ASPECTS(Moon,4)) AND COUNT malefics joining or aspecting H10 >= 2
    IF f THEN
        IF mode = "WITH" AND (ASPECTS(Jupiter,4) OR ASPECTS(Jupiter,1) OR H(Jupiter) IN [1,4]) THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "Jupiter", "BAHISTREE.C") END IF
        RETURN RESULT("FORMED", TRUE, NONE, "BAHISTREE.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "BAHISTREE.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| BAHISTREE.MISSING | any required input missing | both | INPUT_MISSING |
| BAHISTREE.P0 | allow_unsourced_rules = FALSE (default) | both | NOT_EVALUABLE_NO_SOURCE |
| BAHISTREE.F | DB rule true | WITHOUT; WITH if no DB cancellation | FORMED (T3) |
| BAHISTREE.C | DB rule true AND DB cancellation true | WITH | FORMED_CANCELLED (T3) |
| BAHISTREE.N | DB rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T0 | default | any chart | allow FALSE → P0 | NOT_EVALUABLE_NO_SOURCE | NOT_EVALUABLE_NO_SOURCE |
| T1 | allow TRUE | Moon H10 (aspects H4); Sa H10, Ma H10; Ju H11 | f, no Jupiter | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → BAHISTREE.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP: Lomasa Samhita not found. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.
