# Parvata Yoga  (batch D)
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
| parvata_houses | "bphs" (7,8) | "jp" (6,8) | D-3 |
| parvata_lord_variant | FALSE | TRUE | T2 |
| parvata_school | "bphs" | "phaladeepika", "hora_sara" | T0 alt |
| moon_paksha_threshold | "paksha" (0 ≤ e < 180 benefic) | "ashtami" (90 ≤ e < 270); benefic_association | moon_paksha/report.md — T0/T1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Benefics in kendras; 7th and 8th pure (empty or benefic) | T0 | BPHS 36.7 "सप्तमे चाऽष्टमे शुद्धे शुभग्रहयुतेऽथवा । केन्द्रेषु शुभयुक्तेषु" |
| 2 | No malefic in kendras | T1 | scope of "kendras with benefics" |
| 3 | 6/8 | T0 alt | JP 7.128; Raman #14 |
| 4 | L1/L12 mutual kendras | T2 | Raman "some" |
| 5 | PD 6.35; HS 19.19 | T0 alt | options |

## 4. Pseudocode

```
FUNCTION EVALUATE_PARVATA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 9 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "PARVATA.MISSING") END IF
    sh(h) = h empty OR only benefics in h
    k = (≥1 benefic in kendras) AND (NO malefic in kendras)                          # केन्द्रेषु शुभयुक्तेषु (T1 scope)
    hs = [7,8] IF config.parvata_houses = "bphs" ELSE [6,8]
    a = k AND sh(hs[0]) AND sh(hs[1])                                               # BPHS 36.7
    b = config.parvata_lord_variant AND HOUSE_FROM(LORD(1), LORD(12)) IN [1,4,7,10]   # "according to some" (Raman)
    IF a OR b THEN RETURN RESULT("FORMED", TRUE, [a,b], "PARVATA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "PARVATA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| PARVATA.MISSING | any required input missing | both | INPUT_MISSING |
| PARVATA.F | rule true | both | FORMED |
| PARVATA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; Ju Cn (H4); H7, H8 empty; malefics in 3, 11 | a | FORMED | FORMED |
| T2 | 8th malefic | Sa Sc (H8) | N | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → PARVATA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
