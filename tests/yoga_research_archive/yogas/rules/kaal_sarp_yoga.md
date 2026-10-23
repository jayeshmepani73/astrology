# Kaal Sarp Yoga  (batch E)
- **Status:** NO SOURCE (T3)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P4.1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon of the 7 grahas | formation | INPUT_MISSING |
| lon_rahu, lon_ketu | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| allow_unsourced_rules | FALSE (NOT_EVALUABLE_NO_SOURCE) | TRUE (evaluate the DB rule, T3) | no verse in the library |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | DB rule: All 7 grahas strictly inside one node-to-node arc (Raman 300, App. I — modern) | T3 (no source) | engine DB (inventory.md) |
| 2 | Library recheck 2026-10-23 | no source | not in ~30 classical library texts |

## 4. Pseudocode

```
FUNCTION EVALUATE_KAALSARP(chart, config, mode)
    IF ANY input NOT PRESENT IN [lon of 7 grahas, lon_rahu] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KAALSARP.MISSING") END IF
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "All 7 grahas strictly inside one node-to-node arc (Raman 300, App. I — modern)", "KAALSARP.P0") END IF
    a = ALL p: 0 < (lon p - lon Rahu) mod 360 < 180 ; b = ALL p: 0 < (lon p - lon Ketu) mod 360 < 180
    IF config.kaalsarp_mode = "same_sign_breaks" AND any p shares a sign with a node THEN RETURN RESULT("NOT_FORMED", FALSE, "broken", "KAALSARP.N") END IF
    IF a OR b THEN RETURN RESULT("FORMED", TRUE, "anuloma" IF a ELSE "viloma", "KAALSARP.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KAALSARP.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| KAALSARP.MISSING | any required input missing | both | INPUT_MISSING |
| KAALSARP.P0 | allow_unsourced_rules = FALSE (default) | both | NOT_EVALUABLE_NO_SOURCE |
| KAALSARP.F | DB rule true | both | FORMED (T3) |
| KAALSARP.N | DB rule false | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T0 | default | any chart | allow FALSE → P0 | NOT_EVALUABLE_NO_SOURCE | NOT_EVALUABLE_NO_SOURCE |
| T1 | allow TRUE | Ra 0, Ke 180; all grahas 10-170 | a | FORMED | FORMED |
| T2 | boundary | one graha at exactly 180 (on Ketu) | not strictly inside | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lon of 7 grahas missing | P8 → KAALSARP.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- SOURCE GAP: not in ~30 classical library texts. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.
