# chandra mouleeswara yoga  (batch A)
- **Status:** DEFINED (T2)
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
| chandra_mouleeswara_rule | "bnn" (Moon in Leo with Ketu) | "db" (Jupiter, Moon, Ketu in one sign; T3) | Bhrigu Nandi Nadi (R.G. Rao) OCR l.15520 "If the Moon be in Leo with Ketu, then he will have Chandramouli Yoga" — T2 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | DB rule: Jupiter, Moon and Ketu in the same sign | T3 (no source) | audit_A row 26 (BNN per DB) |
| 2 | Classical source | no source | BNN / Atri searched, not found (audit_A source table). |
| 3 | Moon in Leo with Ketu | T2 | Bhrigu Nandi Nadi OCR l.15520 (yoga_sources/nadi_bhrigu_nandi) |

## 4. Pseudocode

```
FUNCTION EVALUATE_CHANDRA_MOULEESWARA(chart, config, mode)
    IF NOT PRESENT(lon_moon) OR NOT PRESENT(lon_ketu) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "CHANDRA_MOULEESWARA.MISSING") END IF
    IF config.chandra_mouleeswara_rule = "bnn" THEN
        IF SIGN(lon_moon) = 4 AND SIGN(lon_ketu) = 4 THEN RETURN RESULT("FORMED", TRUE, "Moon+Ketu in Leo (BNN)", "CHANDRA_MOULEESWARA.B1") END IF
        RETURN RESULT("NOT_FORMED", FALSE, "", "CHANDRA_MOULEESWARA.B2")
    END IF
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "db rule", "CHANDRA_MOULEESWARA.P0") END IF
    IF NOT PRESENT(lon_jupiter) THEN RETURN RESULT("INPUT_MISSING", FALSE, "jupiter", "CHANDRA_MOULEESWARA.MISSING") END IF
    IF SIGN(lon_jupiter) = SIGN(lon_moon) AND SIGN(lon_moon) = SIGN(lon_ketu) THEN RETURN RESULT("FORMED", TRUE, "DB rule (T3)", "CHANDRA_MOULEESWARA.P2") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "CHANDRA_MOULEESWARA.P3")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| CHANDRA_MOULEESWARA.MISSING | Moon or Ketu missing | both | INPUT_MISSING |
| CHANDRA_MOULEESWARA.B1 | bnn: Moon and Ketu in Leo | both | FORMED (T2) |
| CHANDRA_MOULEESWARA.B2 | bnn: otherwise | both | NOT_FORMED |
| CHANDRA_MOULEESWARA.P0 | db rule, allow FALSE | both | NOT_EVALUABLE_NO_SOURCE |
| CHANDRA_MOULEESWARA.P2 | db: Ju, Mo, Ke same sign | both | FORMED (T3) |
| CHANDRA_MOULEESWARA.P3 | db: otherwise | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | construct | Moon 125.0 Leo, Ketu 130.0 Leo | SIGN 4 = 4 → B1 | FORMED | FORMED (no cancellation in source) |
| T2 | 0° boundary | Moon 120.0 (Leo 0°), Ketu 149.999 | both sign 4 → B1 | FORMED | FORMED |
| T3 | DB-only chart | Moon, Ketu, Jupiter all in Cancer (90-119) | bnn: Moon not in Leo → B2 | NOT_FORMED | NOT_FORMED |
| T4 | missing | Ketu absent | P8 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- BNN is a Nadi (R.G. Rao English); results-level "father a wanderer" — formation T2. DB rule differs (Jupiter added) and is the T3 option.
