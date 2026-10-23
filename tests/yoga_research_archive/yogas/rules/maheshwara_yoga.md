# Maheshwara Yoga  (batch E)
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
| 1 | DB rule: 8th lord from Karakamsa (significator, q27) | T3 (no source) | engine DB (inventory.md) |
| 2 | Library recheck 2026-10-23 | no source | Raman Studies in Jaimini §38 (secondary) defines a significator, no formation; BPHS 44-48 no महेश्वर |

## 4. Pseudocode

```
FUNCTION EVALUATE_MAHESH(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas, D9 of AK] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "MAHESH.MISSING") END IF
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "8th lord from Karakamsa (significator, q27)", "MAHESH.P0") END IF
    m = LORD(8th from KK)                                          # significator only (q27); formation = DB convention
    IF DIGNIFIED(m) THEN RETURN RESULT("FORMED", TRUE, m, "MAHESH.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, m, "MAHESH.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| MAHESH.MISSING | any required input missing | both | INPUT_MISSING |
| MAHESH.P0 | allow_unsourced_rules = FALSE (default) | both | NOT_EVALUABLE_NO_SOURCE |
| MAHESH.F | DB rule true | both | FORMED (T3) |
| MAHESH.N | DB rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T0 | default | any chart | allow FALSE → P0 | NOT_EVALUABLE_NO_SOURCE | NOT_EVALUABLE_NO_SOURCE |
| T1 | allow TRUE | KK Ar; L8 from KK = Mars, placed in Cp (exalted) | dignified | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → MAHESH.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP: Raman Studies in Jaimini §38 (secondary) defines a significator, no formation; BPHS 44-48 no महेश्वर. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.
- q27: Maheshwara is a significator; "formed" has no source.
- Engine returns False always; no allow_unsourced option (mismatches #21).
