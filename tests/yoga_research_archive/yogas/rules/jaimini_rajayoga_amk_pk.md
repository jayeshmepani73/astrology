# jaimini rajayoga (amk-pk)  (batch C)
- **Status:** NO SOURCE in input set (Unverifiable); DB/engine rule recorded at T3; default NOT_EVALUABLE
- **Engine method / dispatch (audit):** _check_jaimini_karaka_pair
- **Primitives used:** H, LORD_OF_HOUSE, KENDRA, TRIKONA, JOINED (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| AMK, PK | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| allow_unsourced_rules | FALSE → NOT_EVALUABLE_NO_SOURCE | TRUE → evaluate engine/DB rule (T3) | owner |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Engine/DB rule: AMK and PK conjunct or in Jaimini aspect | T3 (no source) | audit_C §18–22: matches modern Jaimini practice; BPHS 39 / JUS searched, not found |
| 2 | Classical source | no source | searched BPHS, Raman 1947 OCR, PD, JP, web — not found (audit_C) |

## 4. Pseudocode

```
FUNCTION EVALUATE_AMK_PK(chart, config, mode)
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "AMK and PK conjunct or in Jaimini aspect", "AMK_PK.P0n") END IF
    IF NOT PRESENT(AMK) OR NOT PRESENT(PK) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "AMK_PK.P0") END IF
    IF SIGN(lon_AMK) = SIGN(lon_PK) THEN RETURN RESULT("FORMED", TRUE, "conjunction", "AMK_PK.P1") END IF
    IF RASHI_ASPECTS(SIGN(lon_AMK), SIGN(lon_PK)) THEN RETURN RESULT("FORMED", TRUE, "rashi drishti", "AMK_PK.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "AMK_PK.P2")
END FUNCTION
# No cancellation attested: WITH = WITHOUT.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| AMK_PK.P0n | default | both | NOT_EVALUABLE_NO_SOURCE |
| AMK_PK.P0 | inputs missing | both | INPUT_MISSING |
| AMK_PK.P1 | rule true | both | FORMED (T3) |
| AMK_PK.P2 | rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | default | any chart | P0n | NOT_EVALUABLE_NO_SOURCE | same |
| T2 | 0°/360 | allow TRUE; AMK at 359.9 Pisces, PK at 0.0 Aries | different signs; Pisces(dual) aspects only dual → no | NOT_FORMED | same |
| T3 | aspect | allow TRUE; AMK Aries, PK Leo | movable→fixed non-adjacent | FORMED P1b | same |
| T-MISS | missing input | allow TRUE; lagna missing | P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).
