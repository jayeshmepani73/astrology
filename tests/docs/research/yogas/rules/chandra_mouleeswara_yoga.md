# chandra mouleeswara yoga  (batch A)
- **Status:** NO SOURCE in input set (Unverifiable) — rule recorded from engine DB only; config default = NOT_EVALUABLE
- **Engine method / dispatch (audit):** _check_chandra_mouleeswara (0018 0.0 fix)
- **Primitives used:** JOINED, HOUSE_FROM, TRIKONA (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon_jupiter | formation | INPUT_MISSING |
| lon_moon | formation | INPUT_MISSING |
| lon_ketu | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| allow_unsourced_rules | FALSE (return NOT_EVALUABLE_NO_SOURCE) | TRUE (evaluate the DB rule, tier T3) | owner — no verse found |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | DB rule: Jupiter, Moon and Ketu in the same sign | T3 (no source) | audit_A row 26 (BNN per DB) |
| 2 | Classical source | no source | BNN / Atri searched, not found (audit_A source table). |

## 4. Pseudocode

```
FUNCTION EVALUATE_CHANDRA_MOULEESWARA(chart, config, mode)
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "Jupiter, Moon and Ketu in the same sign", "CHANDRA_MOULEESWARA.P0") END IF
    IF NOT PRESENT(lon_jupiter) OR NOT PRESENT(lon_moon) OR NOT PRESENT(lon_ketu) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "CHANDRA_MOULEESWARA.P1") END IF
    IF SIGN(lon_jupiter) = SIGN(lon_moon) AND SIGN(lon_moon) = SIGN(lon_ketu) THEN RETURN RESULT("FORMED", TRUE, SIGN(lon_moon), "CHANDRA_MOULEESWARA.P2") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "CHANDRA_MOULEESWARA.P3")
END FUNCTION
# No cancellation is attested. WITH = WITHOUT.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| CHANDRA_MOULEESWARA.P0 | allow_unsourced_rules = FALSE | both | NOT_EVALUABLE_NO_SOURCE |
| CHANDRA_MOULEESWARA.P1 | inputs missing | both | INPUT_MISSING |
| CHANDRA_MOULEESWARA.P2 | DB rule true | both | FORMED (T3) |
| CHANDRA_MOULEESWARA.P3 | DB rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | default | any | no source | NOT_EVALUABLE_NO_SOURCE | same |
| T2 | 0.0 present | allow TRUE; Jupiter 0.0, Moon 5, Ketu 29.99 | all sign 0; 0.0 not missing | FORMED P2 | same |
| T3 | cusp | Ketu 30.0 | sign 1 | NOT_FORMED | same |
| T4 | missing | Ketu missing | P1 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Owner must supply a verse or drop the yoga.
- BNN / Atri searched, not found (audit_A source table).
