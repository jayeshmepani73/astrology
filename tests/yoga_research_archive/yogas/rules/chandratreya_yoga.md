# chandratreya yoga  (batch A)
- **Status:** NO SOURCE in input set (Unverifiable) — rule recorded from engine DB only; config default = NOT_EVALUABLE
- **Engine method / dispatch (audit):** _check_chandratreya (0018; one dead statement)
- **Primitives used:** JOINED, HOUSE_FROM, TRIKONA (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon_moon | formation | INPUT_MISSING |
| lon_mercury | formation | INPUT_MISSING |
| lon_jupiter | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| allow_unsourced_rules | FALSE (return NOT_EVALUABLE_NO_SOURCE) | TRUE (evaluate the DB rule, tier T3) | owner — no verse found |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | DB rule: Moon in trine (5/9, or 1/5/9) to Mercury and Jupiter | T3 (no source) | audit_A row 28 (Atri per DB) |
| 2 | Classical source | no source | Atri searched, not found (audit_A). |

## 4. Pseudocode

```
FUNCTION EVALUATE_CHANDRATREYA(chart, config, mode)
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "Moon in trine (5/9, or 1/5/9) to Mercury and Jupiter", "CHANDRATREYA.P0") END IF
    IF NOT PRESENT(lon_moon) OR NOT PRESENT(lon_mercury) OR NOT PRESENT(lon_jupiter) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "CHANDRATREYA.P1") END IF
    SET a TO HOUSE_FROM(SIGN(lon_moon), SIGN(lon_mercury))
    SET b TO HOUSE_FROM(SIGN(lon_moon), SIGN(lon_jupiter))
    IF a IN [1, 5, 9] AND b IN [1, 5, 9] THEN RETURN RESULT("FORMED", TRUE, (a, b), "CHANDRATREYA.P2") END IF
    RETURN RESULT("NOT_FORMED", FALSE, (a, b), "CHANDRATREYA.P3")
    # whether house 1 (conjunction) counts as "trine" is no source (T4)
END FUNCTION
# No cancellation is attested. WITH = WITHOUT.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| CHANDRATREYA.P0 | allow_unsourced_rules = FALSE | both | NOT_EVALUABLE_NO_SOURCE |
| CHANDRATREYA.P1 | inputs missing | both | INPUT_MISSING |
| CHANDRATREYA.P2 | DB rule true | both | FORMED (T3) |
| CHANDRATREYA.P3 | DB rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | default | any | no source | NOT_EVALUABLE_NO_SOURCE | same |
| T2 | trine | allow; Moon 0.0, Mercury 120.0, Jupiter 240.0 | 5 and 9 | FORMED P2 | same |
| T3 | cusp | Jupiter 239.9999 | HOUSE 8 | NOT_FORMED | same |
| T4 | missing | Mercury missing | P1 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).
- Atri searched, not found (audit_A).
