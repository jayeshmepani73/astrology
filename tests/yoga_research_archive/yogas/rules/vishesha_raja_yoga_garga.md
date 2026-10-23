# Vishesha Raja Yoga (Garga)  (batch G)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P4.1, P8 (see `primitives.md`)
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
| moon_malefic | FALSE | TRUE (P3) | T1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Venus lagna, Mercury 12th, malefic 2nd | T0 | Garga Hora 33 |
| 2 | Sun in 12th → penury | T0 | GH 33 second clause |
| 3 | Waning Moon as malefic | T1 | GH silent; P3 |
| 4 | 0.0° longitude is present | T0 | audit_G bug |

## 4. Pseudocode

```
FUNCTION EVALUATE_GVISH(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon Venus/Mercury/Sun, malefics] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GVISH.MISSING") END IF
    base = H(Venus)=1 AND H(Mercury)=12 AND EXISTS m IN [Mars,Saturn,Rahu,Ketu] (+ waning Moon IF config.moon_malefic) with H(m)=2
    IF base AND H(Sun)≠12 THEN RETURN RESULT("FORMED", TRUE, "rajayoga", "GVISH.F") END IF       # GH 33a
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GVISH.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GVISH.MISSING | any required input missing | both | INPUT_MISSING |
| GVISH.F | rule | both | FORMED |
| GVISH.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | base | Lagna Ar; Ve Ar; Me Pi; Sa Ta; Su Aq | base + Sun | FORMED | FORMED |
| T2 | Sun flips | Su Pi | N | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → GVISH.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
