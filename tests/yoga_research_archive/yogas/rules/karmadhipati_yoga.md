# karmadhipati yoga  (batch C)
- **Status:** NO SOURCE in input set (Unverifiable); DB/engine rule recorded at T3; default NOT_EVALUABLE
- **Engine method / dispatch (audit):** see audit_C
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
| 1 | Engine/DB rule: L10 in a kendra | T3 (no source) | audit_C §29–31, §36 |
| 2 | Classical source | no source | searched BPHS, Raman 1947 OCR, PD, JP, web — not found (audit_C) |

## 4. Pseudocode

```
FUNCTION EVALUATE_KARMADHIPATI(chart, config, mode)
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "L10 in a kendra", "KARMADHIPATI.P0n") END IF
    IF NOT PRESENT(lagna_lon) OR NOT PRESENT(lon_of(LORD_OF_HOUSE(10))) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KARMADHIPATI.P0") END IF
    IF H(LORD_OF_HOUSE(10)) IN KENDRA THEN RETURN RESULT("FORMED", TRUE, "", "KARMADHIPATI.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "KARMADHIPATI.P2")
END FUNCTION
# No cancellation attested: WITH = WITHOUT.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| KARMADHIPATI.P0n | default | both | NOT_EVALUABLE_NO_SOURCE |
| KARMADHIPATI.P0 | inputs missing | both | INPUT_MISSING |
| KARMADHIPATI.P1 | rule true | both | FORMED (T3) |
| KARMADHIPATI.P2 | rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | default | any chart | P0n | NOT_EVALUABLE_NO_SOURCE | same |
| T2 | construct | allow; Lagna Aries, Saturn in Libra | 7th | FORMED | same |
| T-MISS | missing input | allow TRUE; lagna missing | P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).
