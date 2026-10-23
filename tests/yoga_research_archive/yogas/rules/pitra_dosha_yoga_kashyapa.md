# Pitra-Dosha Yoga (Kashyapa)  (batch G)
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
| 1 | DB rule: Sun and Rahu "planetary pair" (Kashyapa) | T3 (no source) | engine DB (inventory.md) |
| 2 | Library recheck 2026-10-23 | no source | Kashyapa Hora/Samhita not found (web, archive.org) |

## 4. Pseudocode

```
FUNCTION EVALUATE_KPIT(chart, config, mode)
    IF ANY input NOT PRESENT IN [lon Sun/Rahu] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KPIT.MISSING") END IF
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "Sun and Rahu "planetary pair" (Kashyapa)", "KPIT.P0") END IF
    IF SIGN(Sun) = SIGN(Rahu) OR (config.kashyapa_opposition AND HOUSE_FROM(Sun,Rahu) = 7) THEN RETURN RESULT("FORMED", TRUE, NONE, "KPIT.F") END IF   # uniform rule (audit_G)
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KPIT.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| KPIT.MISSING | any required input missing | both | INPUT_MISSING |
| KPIT.P0 | allow_unsourced_rules = FALSE (default) | both | NOT_EVALUABLE_NO_SOURCE |
| KPIT.F | DB rule true | both | FORMED (T3) |
| KPIT.N | DB rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T0 | default | any chart | allow FALSE → P0 | NOT_EVALUABLE_NO_SOURCE | NOT_EVALUABLE_NO_SOURCE |
| T1 | allow TRUE | Sun, Rahu same sign | conjunction | FORMED | FORMED |
| T-MISS | missing input | lon Sun/Rahu missing | P8 → KPIT.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP: Kashyapa Hora/Samhita not found (web, archive.org). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.
- Engine dhana-karma accepts opposition, others conjunction only; uniform kashyapa_opposition option (default FALSE).
