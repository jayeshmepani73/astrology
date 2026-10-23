# asubha yoga  (batch A)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_asubha (audit_A row 4, patch 0003)
- **Primitives used:** H, IS_MALEFIC (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | occupancy tests (P8) | INPUT_MISSING |
| lon_rahu, lon_ketu | malefic set | INPUT_MISSING if include_nodes |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| asubha_mode | "bphs": malefic in Lagna OR malefics in both 12 and 2 | "jp": malefic in Lagna only (JP 7.125); "require_all": 1 AND 2 AND 12 (old engine) | BPHS 36.1-2; JP 7.125 (progress_A_pass1); audit_A 0003 — T0/T3 |
| include_nodes | TRUE (BPHS 3.11 lists Rahu/Ketu as krura) | FALSE | primitives P3 — T0 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Malefic in Lagna, OR malefics in both 12th and 2nd | T0 | BPHS 36.1-2 (audit_A row 4) |
| 2 | ALT: Lagna only | T0 | JP 7.125 (progress_A_pass1) |
| 3 | old require-all | T3 | engine before 0003 |

## 4. Pseudocode

```
FUNCTION EVALUATE_ASUBHA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY needed planet NOT PRESENT THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "ASUBHA.P0") END IF
    SET m1 TO EXISTS q WITH IS_MALEFIC(q) AND H(q) = 1
    SET m2 TO EXISTS q WITH IS_MALEFIC(q) AND H(q) = 2
    SET m12 TO EXISTS q WITH IS_MALEFIC(q) AND H(q) = 12
    IF config.asubha_mode = "require_all" THEN SET formed TO m1 AND m2 AND m12
    ELSE IF config.asubha_mode = "jp" THEN SET formed TO m1
    ELSE SET formed TO m1 OR (m2 AND m12)
    END IF
    IF formed AND m1 THEN RETURN RESULT("FORMED", TRUE, "malefic in Lagna", "ASUBHA.P1") END IF
    IF formed THEN RETURN RESULT("FORMED", TRUE, "papakartari 2/12", "ASUBHA.P2") END IF
    RETURN RESULT("NOT_FORMED", FALSE, (m1, m2, m12), "ASUBHA.P3")
END FUNCTION
# No cancellation verse: WITH = WITHOUT.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| ASUBHA.P0 | missing | both | INPUT_MISSING |
| ASUBHA.P1 | malefic in Lagna (and mode condition) | both | FORMED |
| ASUBHA.P2 | malefics in 2 and 12 (bphs mode) | both | FORMED |
| ASUBHA.P3 | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | 0°/360 | Lagna 359.0 Pisces; Saturn 0.0 Aries (2nd); Mars 330 Aquarius (12th) | m2,m12 TRUE, m1 FALSE | FORMED P2 | same |
| T2 | jp mode | T1, asubha_mode=jp | m1 FALSE | NOT_FORMED | same |
| T3 | waning Moon | Lagna 100 Cancer; Moon 110 Cancer, Sun 300 (elong 170 → waxing) | Moon benefic → m1 FALSE | NOT_FORMED | same |
| T4 | waning Moon in Lagna | Moon 110, Sun 290 → elong 180 → waxing (closed 180) | benefic → NOT | NOT_FORMED | same |
| T5 | elong 180.0001 | Moon 110, Sun 289.9999 | e=180.0001 → waning → malefic in Lagna | FORMED P1 | same |
| T-MISS | missing input | lagna_lon missing | P8 → ASUBHA.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RESOLVED (T0/T1): paksha rule 0 ≤ e < 180 — decides T4/T5 by P3.
- No retrograde, combustion, degree/orb, nakshatra/pada or avastha qualifier is stated for this yoga in any text read (audit qualifier sweep); such nodes are deliberately absent and tests pin that they are ignored.
