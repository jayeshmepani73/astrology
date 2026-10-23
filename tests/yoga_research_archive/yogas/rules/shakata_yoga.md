# shakata yoga  (batch A)
- **Status:** DEFINED (T0/T2) with cancellation
- **Engine method / dispatch (audit):** _check_shakata (audit_A row 19, 0013)
- **Primitives used:** HOUSE_FROM, H, KENDRA (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon_moon | formation | INPUT_MISSING |
| lon_jupiter | formation | INPUT_MISSING |
| lagna_lon | house refs | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| shakata_lagna_kendra_cancels | TRUE (in WITH mode) | FALSE | PD 6.14; Raman (audit_A row 19) — T0/T2 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Moon in 6th, 8th or 12th from Jupiter | T0 | PD 6.14 (audit_A row 19); Raman |
| 2 | CANCELLATION: Moon in kendra from Lagna | T0/T2 | PD 6.14; Raman |
| 3 | Not the Nabhasa Sakata (BPHS 35) | T0 | audit_A row 19 |

## 4. Pseudocode

```
FUNCTION EVALUATE_SHAKATA(chart, config, mode)
    IF NOT PRESENT(lon_moon) OR NOT PRESENT(lon_jupiter) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SHAKATA.P0") END IF
    SET n TO HOUSE_FROM(SIGN(lon_jupiter), SIGN(lon_moon))
    IF n NOT IN [6, 8, 12] THEN RETURN RESULT("NOT_FORMED", FALSE, n, "SHAKATA.P1") END IF
    IF mode = "WITHOUT_CANCELLATIONS" OR config.shakata_lagna_kendra_cancels = FALSE THEN RETURN RESULT("FORMED", TRUE, n, "SHAKATA.P2") END IF
    IF NOT PRESENT(lagna_lon) THEN RETURN RESULT("INPUT_MISSING", FALSE, "lagna_lon (cancellation)", "SHAKATA.P0c") END IF
    IF H(Moon) IN KENDRA THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "Moon in kendra from Lagna", "SHAKATA.P3") END IF
    RETURN RESULT("FORMED", TRUE, n, "SHAKATA.P4")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| SHAKATA.P0/P0c | missing | both / WITH | INPUT_MISSING |
| SHAKATA.P1 | Moon not 6/8/12 from Jupiter | both | NOT_FORMED |
| SHAKATA.P2 | formed | WITHOUT (or option off) | FORMED |
| SHAKATA.P3 | formed AND Moon kendra | WITH | FORMED_CANCELLED |
| SHAKATA.P4 | formed, Moon not kendra | WITH | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | 0°/360 | Jupiter 359.9 Pisces; Moon 150.0 Virgo; Lagna 60 Gemini | HOUSE_FROM(11,5)=7 → not | NOT_FORMED | NOT_FORMED |
| T2 | cusp | Jupiter 359.9; Moon 149.99 Leo | HOUSE_FROM(11,4)=6 → formed; H(Moon) from Gemini=3 | FORMED P2 | FORMED P4 |
| T3 | cancellation | Jupiter 0 Aries; Moon 160 Virgo (6th); Lagna 70 Gemini → Moon H=4 | kendra | FORMED P2 | FORMED_CANCELLED P3 |
| T4 | missing Lagna | T3 without lagna | WITHOUT ok; WITH needs Lagna | FORMED P2 | INPUT_MISSING P0c |
| T-MISS | missing input | lon_moon missing | P8 → SHAKATA.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Only cancellation sourced (PD 6.14). DB generic boilerplate not used.
- No retrograde, combustion, degree/orb, nakshatra/pada or avastha qualifier is stated for this yoga in any text read (audit qualifier sweep); such nodes are deliberately absent and tests pin that they are ignored.
