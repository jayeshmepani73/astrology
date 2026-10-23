# Gulika Dosha  (batch E)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon_gulika | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| gulika_houses | "1" | "1,7" | BPHS 25.68 — T0 alt |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Gulika in lagna adverse | T0 | BPHS 25.62; PD 25.8 |
| 2 | 10th favourable (excluded) | T0 | BPHS 25.71 |
| 3 | 7th adverse (option) | T0 | BPHS 25.68; PD 25.12 |
| 4 | PD 25.30 lord strength: reported, not a bhanga | T1 | audit_E pass 5 |

## 4. Pseudocode

```
FUNCTION EVALUATE_GULIKA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon_gulika] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GULIKA.MISSING") END IF
    hs = [1] IF config.gulika_houses = "1" ELSE [1,7]          # BPHS 25.62; ALT 25.68 / PD 25.12
    IF H(Gulika) IN hs THEN RETURN RESULT("FORMED", TRUE, H(Gulika) + "; PD 25.30 lord report", "GULIKA.F") END IF   # 10th favourable, 25.71
    RETURN RESULT("NOT_FORMED", FALSE, H(Gulika), "GULIKA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GULIKA.MISSING | any required input missing | both | INPUT_MISSING |
| GULIKA.F | Gulika in configured houses | both | FORMED |
| GULIKA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | lagna | Lagna Ar 10, Gulika 20 | H1 | FORMED | FORMED |
| T2 | 10th | Gulika 280 (Cp=H10) | excluded | NOT_FORMED | NOT_FORMED |
| T3 | 7th option | Gulika 190, gulika_houses=1,7 | H7 | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → GULIKA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
