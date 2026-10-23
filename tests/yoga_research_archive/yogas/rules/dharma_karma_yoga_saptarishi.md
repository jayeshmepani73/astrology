# Dharma-Karma Yoga (Saptarishi)  (batch G)
- **Status:** NO SOURCE (T3)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P4.1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| lon_rahu, lon_ketu | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| allow_unsourced_rules | FALSE (NOT_EVALUABLE_NO_SOURCE) | TRUE (evaluate the DB rule, T3) | no verse in the library |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | DB rule: Rahu in 2nd (Taurus) + Mercury & Jupiter in 11th + Saturn in 5th (Saptarishi Nadi, "Jatakam 36") | T3 (no source) | engine DB (inventory.md) |
| 2 | Library recheck 2026-10-23 | no source | Saptarishi Nadi located (MGOS) but not read |

## 4. Pseudocode

```
FUNCTION EVALUATE_DKSAP(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 9 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "DKSAP.MISSING") END IF
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "Rahu in 2nd (Taurus) + Mercury & Jupiter in 11th + Saturn in 5th (Saptarishi Nadi, "Jataka", "DKSAP.P0") END IF
    IF SIGN(lagna)=Aries AND SIGN(Rahu)=Taurus AND H(Mercury)=11 AND H(Jupiter)=11 AND H(Saturn)=5 THEN RETURN RESULT("FORMED", TRUE, NONE, "DKSAP.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "DKSAP.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| DKSAP.MISSING | any required input missing | both | INPUT_MISSING |
| DKSAP.P0 | allow_unsourced_rules = FALSE (default) | both | NOT_EVALUABLE_NO_SOURCE |
| DKSAP.F | DB rule true | both | FORMED (T3) |
| DKSAP.N | DB rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T0 | default | any chart | allow FALSE → P0 | NOT_EVALUABLE_NO_SOURCE | NOT_EVALUABLE_NO_SOURCE |
| T1 | allow TRUE | Lagna Ar; Ra Ta; Me, Ju Aq; Sa Le | all | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → DKSAP.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP: Saptarishi Nadi located (MGOS) but not read. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.
