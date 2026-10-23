# guru-chandra yoga  (batch A)
- **Status:** NO SOURCE in input set (Unverifiable) — rule recorded from engine DB only; config default = NOT_EVALUABLE
- **Engine method / dispatch (audit):** _check_guru_chandra (0018)
- **Primitives used:** JOINED, HOUSE_FROM, TRIKONA (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon_jupiter | formation | INPUT_MISSING |
| lon_moon | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| allow_unsourced_rules | FALSE (return NOT_EVALUABLE_NO_SOURCE) | TRUE (evaluate the DB rule, tier T3) | owner — no verse found |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | DB rule: Jupiter and Moon in the same sign or mutually 1/5/9 | T3 (no source) | audit_A row 27 (BNN per DB) |
| 2 | Classical source | no source | BNN not found. Saravali 31.34-37 gives results of Jupiter+Moon conjunct in kendras but names no yoga (progress_A_pass1) — supports only the conjunction branch, results-level, T2. |

## 4. Pseudocode

```
FUNCTION EVALUATE_GURU_CHANDRA(chart, config, mode)
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "Jupiter and Moon in the same sign or mutually 1/5/9", "GURU_CHANDRA.P0") END IF
    IF NOT PRESENT(lon_jupiter) OR NOT PRESENT(lon_moon) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GURU_CHANDRA.P1") END IF
    SET n TO HOUSE_FROM(SIGN(lon_moon), SIGN(lon_jupiter))
    IF n IN [1, 5, 9] THEN RETURN RESULT("FORMED", TRUE, n, "GURU_CHANDRA.P2") END IF
    RETURN RESULT("NOT_FORMED", FALSE, n, "GURU_CHANDRA.P3")
END FUNCTION
# No cancellation is attested. WITH = WITHOUT.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GURU_CHANDRA.P0 | allow_unsourced_rules = FALSE | both | NOT_EVALUABLE_NO_SOURCE |
| GURU_CHANDRA.P1 | inputs missing | both | INPUT_MISSING |
| GURU_CHANDRA.P2 | DB rule true | both | FORMED (T3) |
| GURU_CHANDRA.P3 | DB rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | default | any | no source | NOT_EVALUABLE_NO_SOURCE | same |
| T2 | 0°/360 | allow; Moon 359.9 Pisces, Jupiter 120.0 Leo | HOUSE_FROM(11,4)=6 | NOT_FORMED | same |
| T3 | trine | Moon 359.9, Jupiter 119.9 Cancer | HOUSE_FROM(11,3)=5 | FORMED P2 | same |
| T4 | missing | Moon missing | P1 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).
- BNN not found. Saravali 31.34-37 gives results of Jupiter+Moon conjunct in kendras but names no yoga (progress_A_pass1) — supports only the conjunction branch, results-level, T2.
