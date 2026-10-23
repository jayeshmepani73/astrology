# Kuttha Yoga  (batch F)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P5, P9, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| speed_deg_per_day per graha | SWIFTER (P9) | mean order used, RESULT flagged UNVERIFIED |
| karya house (default 10) | K | default 10 |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| moon_paksha_threshold | "paksha" (0 ≤ e < 180 benefic) | "ashtami" (90 ≤ e < 270); benefic_association | moon_paksha/report.md — T0/T1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Dignified, angular, benefic contact, no malefic, direct, not set | T0 | TBh 4.29a |
| 2 | Mercury/Moon benefic | T1 | convention; Moon per P3 |
| 3 | Kala-bala | no source | not evaluated |

## 4. Pseudocode

```
FUNCTION EVALUATE_KUTTHA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KUTTHA.MISSING") END IF
    FOR p IN 7 grahas:
        IF DIGNIFIED_T(p) AND H(p) IN [1,4,7,10] AND (joined or aspected by Jupiter/Venus/Mercury/Moon) AND NO malefic contact AND NOT COMBUST(p) AND NOT RETRO(p)
           THEN RETURN RESULT("FORMED", TRUE, p, "KUTTHA.F") END IF          # TBh 4.29a
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KUTTHA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| KUTTHA.MISSING | any required input missing | both | INPUT_MISSING |
| KUTTHA.F | some planet | both | FORMED |
| KUTTHA.N | none | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; Ma 10 Ar (own, direct); Su 40 Ta (count 2, no aspect; 30° > 17 not combust); Sa 160 Vi (count 6); Ju 250 Sg (Sg→Ar count 5 aspect) | benefic aspect, no malefic | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → KUTTHA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
