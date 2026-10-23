# Kantaka Yoga (Nadi)  (batch G)
- **Status:** NO SOURCE (T3)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P4.1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon of the 7 grahas | formation | INPUT_MISSING |
| lon_rahu, lon_ketu | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| allow_unsourced_rules | FALSE (NOT_EVALUABLE_NO_SOURCE) | TRUE (evaluate the DB rule, T3) | no verse in the library |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | DB rule: Mars + Ketu in the same sign (Tamil mullu) | T3 (no source) | engine DB (inventory.md) |
| 2 | Library recheck 2026-10-23 | no source | BNN worked charts only; Chandra Kala Nadi Mars-Ketu section unread |

## 4. Pseudocode

```
FUNCTION EVALUATE_KANTAKA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lon Mars/Ketu] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KANTAKA.MISSING") END IF
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "Mars + Ketu in the same sign (Tamil mullu)", "KANTAKA.P0") END IF
    IF SIGN(Mars) = SIGN(Ketu) THEN RETURN RESULT("FORMED", TRUE, NONE, "KANTAKA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KANTAKA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| KANTAKA.MISSING | any required input missing | both | INPUT_MISSING |
| KANTAKA.P0 | allow_unsourced_rules = FALSE (default) | both | NOT_EVALUABLE_NO_SOURCE |
| KANTAKA.F | DB rule true | both | FORMED (T3) |
| KANTAKA.N | DB rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T0 | default | any chart | allow FALSE → P0 | NOT_EVALUABLE_NO_SOURCE | NOT_EVALUABLE_NO_SOURCE |
| T1 | allow TRUE | Ma 100, Ke 115 | same sign | FORMED | FORMED |
| T-MISS | missing input | lon Mars/Ketu missing | P8 → KANTAKA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP: BNN worked charts only; Chandra Kala Nadi Mars-Ketu section unread. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.
