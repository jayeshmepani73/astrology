# shoola yoga (arishta)  (batch B)
- **Status:** NO SOURCE (Unverifiable) — every text treats Shoola only as the 3-sign Sankhya yoga
- **Engine method / dispatch (audit):** DB: malefics incl. nodes in 6, 8 and 12 (audit_B)
- **Primitives used:** H, IS_MALEFIC (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | N0 gate (all 7 known) | INPUT_MISSING |
| lon_rahu, lon_ketu | DB rule | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| allow_unsourced_rules | FALSE → NOT_EVALUABLE_NO_SOURCE | TRUE → evaluate DB rule as T3 | owner |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | DB: malefics (incl. nodes) in each of 6, 8, 12 | T3 (no source) | audit_B per-yoga table |
| 2 | Classical source | no source | audit_B addendum: Manasagari ch.4 has no Shoola; all texts give Shoola only as Sankhya |

## 4. Pseudocode

```
FUNCTION EVALUATE_SHOOLA_ARISHTA(chart, config, mode)
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "no classical source", "SHOOLA_A.P0") END IF
    IF NOT PRESENT(lagna_lon) OR ANY needed planet NOT PRESENT THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SHOOLA_A.P1") END IF
    IF ALL h IN [6, 8, 12] HAVE EXISTS q WITH IS_MALEFIC(q) AND H(q) = h THEN RETURN RESULT("FORMED", TRUE, "DB rule T3", "SHOOLA_A.P2") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "SHOOLA_A.P3")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| SHOOLA_A.P0 | default | both | NOT_EVALUABLE_NO_SOURCE |
| SHOOLA_A.P1 | missing | both | INPUT_MISSING |
| SHOOLA_A.P2 | DB rule | both | FORMED (T3) |
| SHOOLA_A.P3 | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | default | any | P0 | NOT_EVALUABLE_NO_SOURCE | same |
| T2 | allow | Lagna Aries; Saturn 160 Virgo, Mars 220 Scorpio, Rahu 350 Pisces | all three | FORMED | same |
| T3 | missing | allow; Rahu missing | P1 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP: recheck found only Nabhasa Sula (PD 6.39-41, BPHS 35) in the library; no arishta "Shoola". Default NOT_EVALUABLE_NO_SOURCE; DB rule is a T3 option.
