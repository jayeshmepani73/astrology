# Upapada Yoga  (batch G)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P10, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| moon_paksha_threshold | "paksha" (0 ≤ e < 180 benefic) | "ashtami" (90 ≤ e < 270); benefic_association | moon_paksha/report.md — T0/T1 |
| arudha_dual_lord | "stronger" | "primary" | BPHS 29.6-7 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | UL = arudha of 12th | T0 | BPHS 29.1-7; JUS 1.4.1 |
| 2 | Benefic on UL = "yoga" | T2 (named yoga is DB) | JUS 1.4.1-3 (KVA); Raman Studies in Jaimini |
| 3 | Rasi drishti | T0 | JS 1.1 |

## 4. Pseudocode

```
FUNCTION EVALUATE_UPAPADA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "UPAPADA.MISSING") END IF
    UL = ARUDHA(12)                                               # P10; BPHS 29.1-7
    b = EXISTS benefic (Jupiter, Venus, Mercury; Moon per P3) occupying UL or RASI_ASPECTS UL     # DB rule on JS 1.4.3 basis
    IF b THEN RETURN RESULT("FORMED", TRUE, [malefic_affliction (Sun excluded, JS 1.4.2), benefic_protection (JS 1.4.3)], "UPAPADA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "UPAPADA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| UPAPADA.MISSING | any required input missing | both | INPUT_MISSING |
| UPAPADA.F | benefic on UL | both | FORMED |
| UPAPADA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; L12 Jupiter in Pi → pada falls in the 12th itself → 10th from it = Sg; Ve in Sg | UL Sg occupied by Venus | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → UPAPADA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
