# venus-node raja yoga  (batch C)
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
| 1 | Engine/DB rule: code: Venus with a node in kendra/trikona; DB: node in 6/8 with Venus in Lagna (code and DB disagree) | T3 (no source) | audit_C §29–31, §36 |
| 2 | Classical source | no source | searched BPHS, Raman 1947 OCR, PD, JP, web — not found (audit_C) |

## 4. Pseudocode

```
FUNCTION EVALUATE_VENUS_NODE(chart, config, mode)
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "code: Venus with a node in kendra/trikona; DB: node in 6/8 with Venus in Lagna (code and DB disagree)", "VENUS_NODE.P0n") END IF
    IF NOT PRESENT(lagna_lon) OR NOT PRESENT(lon_venus) OR NOT PRESENT(lon_rahu) OR NOT PRESENT(lon_ketu) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "VENUS_NODE.P0") END IF
    IF config.venus_node_variant = "db" THEN
        IF H(Venus) = 1 AND (H(Rahu) IN [6, 8] OR H(Ketu) IN [6, 8]) THEN RETURN RESULT("FORMED", TRUE, "DB", "VENUS_NODE.P1") END IF
    ELSE
        IF (JOINED(Venus, Rahu) OR JOINED(Venus, Ketu)) AND (H(Venus) IN KENDRA OR H(Venus) IN TRIKONA) THEN RETURN RESULT("FORMED", TRUE, "code", "VENUS_NODE.P1") END IF
    END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "VENUS_NODE.P2")
END FUNCTION
# No cancellation attested: WITH = WITHOUT.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| VENUS_NODE.P0n | default | both | NOT_EVALUABLE_NO_SOURCE |
| VENUS_NODE.P0 | inputs missing | both | INPUT_MISSING |
| VENUS_NODE.P1 | rule true | both | FORMED (T3) |
| VENUS_NODE.P2 | rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | default | any chart | P0n | NOT_EVALUABLE_NO_SOURCE | same |
| T2 | variant | allow; Venus+Rahu in Lagna | code variant FORMED; db variant NOT | FORMED (code default) | same |
| T-MISS | missing input | allow TRUE; lagna missing | P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).
- SOURCE GAP: both variants unsourced; default "code" kept behind allow_unsourced_rules.
