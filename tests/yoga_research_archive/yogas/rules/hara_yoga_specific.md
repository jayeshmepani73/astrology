# hara yoga (specific)  (batch C)
- **Status:** NO SOURCE in input set (Unverifiable); DB/engine rule recorded at T3; default NOT_EVALUABLE
- **Engine method / dispatch (audit):** _check_hara_specific
- **Primitives used:** H, LORD_OF_HOUSE, KENDRA, TRIKONA, JOINED (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs, lordship | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | lordship / placement | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| allow_unsourced_rules | FALSE → NOT_EVALUABLE_NO_SOURCE | TRUE → evaluate engine/DB rule (T3) | owner |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Engine/DB rule: engine _check_hara_specific rule | T3 (no source) | audit_C §8–9: likely invented; also dispatched for guru gangadhara (wrong-dispatch risk) |
| 2 | Classical source | no source | searched BPHS, Raman 1947 OCR, PD, JP, web — not found (audit_C) |

## 4. Pseudocode

```
FUNCTION EVALUATE_HARA_S(chart, config, mode)
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "engine _check_hara_specific rule", "HARA_S.P0n") END IF
    RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "engine rule not specified in inputs", "HARA_S.P0n")
END FUNCTION
# No cancellation attested: WITH = WITHOUT.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| HARA_S.P0n | default | both | NOT_EVALUABLE_NO_SOURCE |
| HARA_S.P0 | inputs missing | both | INPUT_MISSING |
| HARA_S.P1 | rule true | both | FORMED (T3) |
| HARA_S.P2 | rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | default | any chart | P0n | NOT_EVALUABLE_NO_SOURCE | same |
| T-MISS | missing input | allow TRUE; lagna missing | P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).
- Distinct from BPHS Hara (batch A).
