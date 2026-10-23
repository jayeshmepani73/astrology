# Matsya Yoga  (batch D)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P8 (see `primitives.md`)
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
| matsya_school | "bphs" | "jataka_parijata" | D-8 |
| matsya_chaturasra | "4_8" | "4_only" | T1 |
| moon_paksha_threshold | "paksha" (0 ≤ e < 180 benefic) | "ashtami" (90 ≤ e < 270); benefic_association | moon_paksha/report.md — T0/T1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Benefics 1 & 9; mixed in 5; malefics in 4 & 8 | T0 | BPHS 36.21 |
| 2 | chaturasra = 4 & 8 | T0 | standard term |
| 3 | JP 7.146 | T0 alt | JP |

## 4. Pseudocode

```
FUNCTION EVALUATE_MATSYA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 9 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "MATSYA.MISSING") END IF
    a = benefic in H1 AND benefic in H9                                   # धर्मलग्नगते सौम्ये
    b = H5 holds ≥1 benefic AND ≥1 malefic                                 # पञ्चमे सदसद्युते
    c = malefic in H4 AND malefic in H8                                     # पापे च चतुरस्रस्थे
    IF config.matsya_school = "jataka_parijata" THEN JP 7.146 tree END IF
    IF a AND b AND c THEN RETURN RESULT("FORMED", TRUE, NONE, "MATSYA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, [a,b,c], "MATSYA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| MATSYA.MISSING | any required input missing | both | INPUT_MISSING |
| MATSYA.F | rule true | both | FORMED |
| MATSYA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; Ju Ar; Ve Sg; Me + Sa Le; Ma Cn; Ra Sc | all | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → MATSYA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
