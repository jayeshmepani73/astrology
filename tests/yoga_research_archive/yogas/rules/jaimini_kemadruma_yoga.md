# Jaimini Kemadruma Yoga  (batch E)
- **Status:** NO SOURCE (T3)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P4.1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| allow_unsourced_rules | FALSE (NOT_EVALUABLE_NO_SOURCE) | TRUE (evaluate the DB rule, T3) | no verse in the library |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | DB rule: Equal number (>0) of natural malefics in 2nd and 8th from AL; benefic there cancels (JUS 1.2.119-121 claimed) | T3 (no source) | engine DB (inventory.md) |
| 2 | Library recheck 2026-10-23 | no source | BPHS 29/30/37 and JUS 1.3 searched; DB sutra not found |
| 3 | DB cancellation: benefic in 2nd or 8th from AL | T3 (no source) | engine DB |

## 4. Pseudocode

```
FUNCTION EVALUATE_JKEM(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 9 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "JKEM.MISSING") END IF
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "Equal number (>0) of natural malefics in 2nd and 8th from AL; benefic there cancels (JUS 1", "JKEM.P0") END IF
    AL = ARUDHA(1); m2 = COUNT malefics in AL+1; m8 = COUNT malefics in AL+7
    IF m2 = m8 AND m2 > 0 THEN
        IF mode = "WITH" AND benefic in AL+1 or AL+7 THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "benefic", "JKEM.C") END IF
        RETURN RESULT("FORMED", TRUE, m2, "JKEM.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, [m2,m8], "JKEM.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| JKEM.MISSING | any required input missing | both | INPUT_MISSING |
| JKEM.P0 | allow_unsourced_rules = FALSE (default) | both | NOT_EVALUABLE_NO_SOURCE |
| JKEM.F | DB rule true | WITHOUT; WITH if no DB cancellation | FORMED (T3) |
| JKEM.C | DB rule true AND DB cancellation true | WITH | FORMED_CANCELLED (T3) |
| JKEM.N | DB rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T0 | default | any chart | allow FALSE → P0 | NOT_EVALUABLE_NO_SOURCE | NOT_EVALUABLE_NO_SOURCE |
| T1 | allow TRUE | AL Ar; Sa in Ta, Ma in Sc | 1=1 | FORMED | FORMED |
| T2 | allow TRUE + benefic | T1 plus Ju in Ta | WITH cancels | FORMED | FORMED_CANCELLED |
| T-MISS | missing input | lagna_lon missing | P8 → JKEM.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP: BPHS 29/30/37 and JUS 1.3 searched; DB sutra not found. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.
