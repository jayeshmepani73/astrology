# Srinatha Yoga  (batch D)
- **Status:** DEFINED (T0)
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
| srinatha_school | "bphs" | "phaladeepika", "raman", "jataka_parijata" | D-13 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | L7 exalted in 10th, L10 with L9 | T0 | BPHS 36.18 |
| 2 | PD 6.28 trio | T0 alt | PD 6.28 |
| 3 | Raman #32 | T2 | D-13 |
| 4 | JP 7.143 | T0 alt | JP |

## 4. Pseudocode

```
FUNCTION EVALUATE_SRINATHA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SRINATHA.MISSING") END IF
    s = config.srinatha_school
    IF s = "bphs" THEN f = EXALTED(LORD(7)) AND H(LORD(7))=10 AND JOINED(LORD(10), LORD(9))           # BPHS 36.18 कामेशे कर्मगे तुङ्गे कर्मेशे भाग्यपान्विते
    ELSE IF s = "phaladeepika" THEN f = Venus, LORD(9), Mercury in kendra/kona own/exalted/friend   # PD 6.28
    ELSE IF s = "raman" THEN f = EXALTED(LORD(7)) AND H(LORD(7))=10 AND H(LORD(10))=9              # Raman #32 (only Sg lagna; cannot form)
    ELSE f = JP 7.143 tree
    IF f THEN RETURN RESULT("FORMED", TRUE, NONE, "SRINATHA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "SRINATHA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| SRINATHA.MISSING | any required input missing | both | INPUT_MISSING |
| SRINATHA.F | rule true | both | FORMED |
| SRINATHA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Sg; L7 = L10 = Mercury in Vi (H10, exalted); L9 Sun in Vi with it | f | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → SRINATHA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Engine has two def _check_srinatha; Python keeps the last (mismatches #23).
