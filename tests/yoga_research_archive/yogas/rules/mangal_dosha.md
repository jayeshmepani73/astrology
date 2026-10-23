# Mangal Dosha  (batch F)
- **Status:** DEFINED (T0 houses; T0/T1 cancellations)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| mangal_scheme | "A" | "B" | q11 — T0 |
| mangal_refs | "lagna" | "lagna_moon_venus" | R-KJ-02 |
| mangal_mg_options | FALSE | TRUE | q11b — T1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Scheme A houses 1,12,4,7,8 | T0 | anonymous verse in Piyushadhara comm. on MC 6.7 (q11b; RULESET R-KJ-01) |
| 2 | Scheme B 2,12,4,7,8 | T0 variant | Raman Muhurtha p98 (Kerala verse) |
| 3 | From lagna, Moon, Venus | T0 | Raman Muhurtha p98-99 (R-KJ-02) |
| 4 | Sign exceptions | T0 (secondary) | Raman Muhurtha p99-100; Muhurta Ganapati 63 (R-KJ-03/08) |
| 5 | Mars with Jupiter/Moon cancels | T0 | Raman Muhurtha p100 (R-KJ-04) |
| 6 | Saturn 7/1/5/8/10; strong Ju/Ve in 1/7; Mars retro/debilitated/enemy/combust | T1 | Muhurta Ganapati 62, 64, 66 (R-KJ-07/09), options off |
| 7 | Mutual dosha (R-KJ-05) | T0 | matchmaking only, not natal |
| 8 | Houses 1,4,7,8,12 (Scheme A) default | T0 | anonymous verse quoted in Piyushadhara on Muhurta Chintamani 6.7; Raman p98-100 |

## 4. Pseudocode

```
FUNCTION EVALUATE_MANGAL(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon Mars/Moon/Venus/Jupiter] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "MANGAL.MISSING") END IF
    hs = [1,4,7,8,12] IF config.mangal_scheme = "A" ELSE [2,4,7,8,12]          # R-KJ-01 (q11, q11b)
    refs = [lagna] + ([Moon, Venus] IF config.mangal_refs = "lagna_moon_venus" ELSE [])   # R-KJ-02
    hit = [r IN refs with HOUSE_FROM(r, Mars) IN hs]
    IF hit EMPTY THEN RETURN RESULT("NOT_FORMED", FALSE, NONE, "MANGAL.N") END IF
    IF mode = "WITH" THEN
        IF sign exception (R-KJ-03 table for the house) THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "R-KJ-03", "MANGAL.C1") END IF
        IF JOINED(Mars, Jupiter) OR JOINED(Mars, Moon) THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "R-KJ-04", "MANGAL.C2") END IF
        IF config.mangal_mg_options AND (R-KJ-07 OR R-KJ-09) THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "Muhurta Ganapati", "MANGAL.C3") END IF
    END IF
    RETURN RESULT("FORMED", TRUE, hit, "MANGAL.F")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| MANGAL.MISSING | any required input missing | both | INPUT_MISSING |
| MANGAL.N | Mars not in houses | both | NOT_FORMED |
| MANGAL.C1 | sign exception | WITH | FORMED_CANCELLED |
| MANGAL.C2 | Mars with Ju/Mo | WITH | FORMED_CANCELLED |
| MANGAL.C3 | MG option | WITH | FORMED_CANCELLED |
| MANGAL.F | else | both | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ge; Ma 250 Sg (H7) | H7; Sg not a 7th exception (Cp/Cn) | FORMED | FORMED |
| T2 | exception | Lagna Cn; Ma 280 Cp (H7) | R-KJ-03 7th Cp | FORMED | FORMED_CANCELLED |
| T3 | scheme B | Lagna Ar; Ma 40 Ta (H2) | A: N; B: F | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → MANGAL.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- doshas/engine.py uses {1,2,4,7,8,12} (union, no source) — default here is Scheme A.
- Engine union [1,2,4,7,8,12] from Lagna OR Moon and always-on exception list have no source (mismatches #18).
