# Vimsati-Dina Mrityu Yoga  (batch E)
- **Status:** NO SOURCE (T3)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P4.1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon_rahu, lon_ketu | formation | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| allow_unsourced_rules | FALSE (NOT_EVALUABLE_NO_SOURCE) | TRUE (evaluate the DB rule, T3) | no verse in the library |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | DB rule: (Rahu in lagna AND Moon in 6/9) OR (Rahu in 4th AND Moon in a kendra) | T3 (no source) | engine DB (inventory.md) |
| 2 | Library recheck 2026-10-23 | no source | audit_E searched BPHS 9-10, Saravali 10-12, BJ 6, JP 4, PD 13, SC 10-12, JB 15; BUT Garga Hora 8-9 (audit_G) gives exactly this rule |

## 4. Pseudocode

```
FUNCTION EVALUATE_VIMSATI(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon Rahu/Moon] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "VIMSATI.MISSING") END IF
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "(Rahu in lagna AND Moon in 6/9) OR (Rahu in 4th AND Moon in a kendra)", "VIMSATI.P0") END IF
    IF (H(Rahu)=1 AND H(Moon) IN [6,9]) OR (H(Rahu)=4 AND H(Moon) IN [1,4,7,10]) THEN RETURN RESULT("FORMED", TRUE, "death ≤ 20 days", "VIMSATI.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "VIMSATI.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| VIMSATI.MISSING | any required input missing | both | INPUT_MISSING |
| VIMSATI.P0 | allow_unsourced_rules = FALSE (default) | both | NOT_EVALUABLE_NO_SOURCE |
| VIMSATI.F | DB rule true | both | FORMED (T3) |
| VIMSATI.N | DB rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T0 | default | any chart | allow FALSE → P0 | NOT_EVALUABLE_NO_SOURCE | NOT_EVALUABLE_NO_SOURCE |
| T1 | allow TRUE | Lagna Ar; Ra 10; Mo 160 (Vi=H6) | first clause | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → VIMSATI.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP: audit_E searched BPHS 9-10, Saravali 10-12, BJ 6, JP 4, PD 13, SC 10-12, JB 15; BUT Garga Hora 8-9 (audit_G) gives exactly this rule. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.
- RECHECK: Garga Hora 8-9 (Santhanam) states this rule (audit_G). Set allow_unsourced_rules TRUE or route to "Arishta Yoga (Garga - Rahu/Moon)" GH8/GH9 paths, which are T0.
