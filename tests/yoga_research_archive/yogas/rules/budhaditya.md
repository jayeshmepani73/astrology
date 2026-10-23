# budhaditya  (batch A)
- **Status:** DEFINED (T2 — Raman only; BPHS 38 citation unverifiable)
- **Engine method / dispatch (audit):** _check_budhaditya (audit_A row 10, 0005)
- **Primitives used:** JOINED, ANG_SEP, COMBUST (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon_sun | formation | INPUT_MISSING |
| lon_mercury | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| budhaditya_min_separation | NONE (same sign suffices) | 10 (Mercury must be ≥ 10° from Sun — "about 10°", Raman) | audit_A row 10 — T2; numeric = T1 |
| budhaditya_max_sep | none (same sign) | degrees | Raman gives no number — T1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Sun and Mercury in the same sign | T2 | Raman 300 (audit_A row 10) |
| 2 | BPHS 38 citation | — | unverifiable (audit_A row 10) |
| 3 | ALT Mercury not within ~10° of Sun | T2/T1 | Raman (audit_A); "about" → threshold 10 inclusive-excluded is T1 |

## 4. Pseudocode

```
FUNCTION EVALUATE_BUDHADITYA(chart, config, mode)
    IF NOT PRESENT(lon_sun) OR NOT PRESENT(lon_mercury) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "BUDHADITYA.P0") END IF
    IF SIGN(lon_sun) <> SIGN(lon_mercury) THEN RETURN RESULT("NOT_FORMED", FALSE, "different signs", "BUDHADITYA.P1") END IF
    SET sep TO ANG_SEP(lon_sun, lon_mercury)
    IF config.budhaditya_min_separation IS NOT NONE AND sep < config.budhaditya_min_separation THEN
        RETURN RESULT("NOT_FORMED", FALSE, sep, "BUDHADITYA.P2")
    END IF
    RETURN RESULT("FORMED", TRUE, sep, "BUDHADITYA.P3")
END FUNCTION
# Separation threshold endpoint: sep = threshold → FORMED (closed lower bound). T1.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| BUDHADITYA.P0 | missing | both | INPUT_MISSING |
| BUDHADITYA.P1 | signs differ | both | NOT_FORMED |
| BUDHADITYA.P2 | option set and sep < threshold | both | NOT_FORMED |
| BUDHADITYA.P3 | else | both | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | 0°/360 | Sun 0.5 Aries, Mercury 359.5 Pisces | signs differ (0 vs 11) though ANG_SEP=1 | NOT_FORMED P1 | same |
| T2 | cusp | Sun 29.99, Mercury 0.01 Aries | same sign, sep 29.98 | FORMED P3 | same |
| T3 | threshold endpoint | Sun 10, Mercury 20, threshold 10 | sep=10, not <10 | FORMED P3 | same |
| T4 | combust | Sun 10, Mercury 12, threshold NONE | no combust node in Raman default | FORMED | same |
| T5 | retrograde | Mercury retrograde | no node | as non-retro | same |
| T-MISS | missing input | lon_mercury missing | P8 → BUDHADITYA.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- No classical (Arsha) source in input set; Raman only (T2).
- RESOLVED (T1): Raman gives no number; default no degree limit (same-sign conjunction); option budhaditya_max_sep (degrees).
