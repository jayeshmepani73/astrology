# gurumangala yoga  (batch A)
- **Status:** NO SOURCE in input set (Unverifiable) — rule recorded from engine DB only; config default = NOT_EVALUABLE
- **Engine method / dispatch (audit):** dispatch _check_gurumangala; dead duplicate _check_guru_mangala deleted (0017)
- **Primitives used:** JOINED, HOUSE_FROM, TRIKONA (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon_jupiter | formation | INPUT_MISSING |
| lon_mars | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| allow_unsourced_rules | FALSE (return NOT_EVALUABLE_NO_SOURCE) | TRUE (evaluate the DB rule, tier T3) | owner — no verse found |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | DB rule: Jupiter and Mars conjunct (DB) or mutual 7th (code) | T3 (no source) | audit_A row 29 |
| 2 | Classical source | no source | No classical source found (audit_A source table). DB says conjunction only; code also allows mutual 7th — option gurumangala_mutual_7th (default FALSE per DB). |

## 4. Pseudocode

```
FUNCTION EVALUATE_GURUMANGALA(chart, config, mode)
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "Jupiter and Mars conjunct (DB) or mutual 7th (code)", "GURUMANGALA.P0") END IF
    IF NOT PRESENT(lon_jupiter) OR NOT PRESENT(lon_mars) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GURUMANGALA.P1") END IF
    IF JOINED(Jupiter, Mars) THEN RETURN RESULT("FORMED", TRUE, "conjunction (T3)", "GURUMANGALA.P2") END IF
    IF config.gurumangala_mutual_7th = TRUE AND HOUSE_FROM(SIGN(lon_jupiter), SIGN(lon_mars)) = 7 THEN RETURN RESULT("FORMED", TRUE, "mutual 7th (T3)", "GURUMANGALA.P2b") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "GURUMANGALA.P3")
END FUNCTION
# No cancellation is attested. WITH = WITHOUT.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GURUMANGALA.P0 | allow_unsourced_rules = FALSE | both | NOT_EVALUABLE_NO_SOURCE |
| GURUMANGALA.P1 | inputs missing | both | INPUT_MISSING |
| GURUMANGALA.P2 | DB rule true | both | FORMED (T3) |
| GURUMANGALA.P3 | DB rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | default | any chart | allow_unsourced_rules FALSE | NOT_EVALUABLE_NO_SOURCE | same |
| T2 | 0°/360 | allow TRUE; Jupiter 359.9, Mars 0.0 | different signs; 7th? no | NOT_FORMED | same |
| T3 | opposition | allow TRUE, mutual_7th TRUE; Jupiter 10, Mars 190 | 7th | FORMED P2b | same |
| T4 | missing | allow TRUE; Mars missing | P1 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).
- No classical source found (audit_A source table). DB says conjunction only; code also allows mutual 7th — option gurumangala_mutual_7th (default FALSE per DB).
