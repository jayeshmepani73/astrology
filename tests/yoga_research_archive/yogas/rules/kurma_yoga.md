# Kurma Yoga  (batch D)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P2, P3, P6, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| D9 signs | amsa dignity | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| kurma_benefic_dignity | "amsa" | "chart" | D-9 |
| kurma_each_house | FALSE | TRUE | T1 |
| moon_paksha_threshold | "paksha" (0 ≤ e < 180 benefic) | "ashtami" (90 ≤ e < 270); benefic_association | moon_paksha/report.md — T0/T1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Benefics in 5,6,7 in own/exalted/friendly amsa; malefics in 3,11,1 own/exalted | T0 | BPHS 36.23 |
| 2 | "All benefics" scope, amsa scope | T1 | D-9; option |
| 3 | JP 7.148-149 (rasi or amsa) | T0 alt | JP 7.148 (l.267) |

## 4. Pseudocode

```
FUNCTION EVALUATE_KURMA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas, D9] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KURMA.MISSING") END IF
    B = natural benefics (Jupiter, Venus, Mercury; Moon per P3); M = [Sun, Mars, Saturn]
    bd(p) = D9 dignity own/exalted/friend IF config.kurma_benefic_dignity = "amsa" ELSE D1 dignity
    b = ALL p IN B: H(p) IN [5,6,7] AND bd(p)          # कुर्म: पुत्रारिमदगाः सौम्याः स्वभोच्चसुहृदंशगाः
    m = ALL p IN M: H(p) IN [1,3,11] AND (OWN(p) OR EXALTED(p))          # त्रिलाभोदयगाः पापाः … स्वभोच्चगाः
    IF config.kurma_each_house THEN b = b AND each of 5,6,7 occupied; m = m AND each of 1,3,11 occupied END IF
    IF b AND m THEN RETURN RESULT("FORMED", TRUE, NONE, "KURMA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, [b,m], "KURMA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| KURMA.MISSING | any required input missing | both | INPUT_MISSING |
| KURMA.F | rule true | both | FORMED |
| KURMA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; Ma Ar (own H1), Su Ar (exalted H1), Sa Aq (own H11); Ju H5 friendly D9, Ve Li (H7), Me Vi (H6); waning Moon (malefic per P3) in Ar | all | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → KURMA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
