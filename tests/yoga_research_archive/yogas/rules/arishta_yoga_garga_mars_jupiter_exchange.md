# Arishta Yoga (Garga - Mars/Jupiter Exchange)  (batch G)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P4.1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| lon_rahu, lon_ketu | formation | INPUT_MISSING |
| sthana bala | GH21 | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| strength_mode | "sthana_bphs27" | "dignity_proxy" | G-3 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Mars-Jupiter sign exchange → death at 12 | T0 | Garga Hora 6 (Santhanam) |
| 2 | Taurus lagna stronger | T2 | Santhanam note |
| 3 | Bhanga GH20 Jupiter in 1/4/7/10/5/9 (or lagna Sg/Pi/Cn) | T0 | Garga Hora 20 (Santhanam) |
| 4 | GH21 Jup/Ven/Mer in kendra with sthana bala ≥ minimum | T0 | GH 21; BPHS 27.34-35 (G-3); ALT dignity proxy |
| 5 | GH22 Saturn 1/3/6 in Li/Aq/Cp | T0 | GH 22 |
| 6 | GH24 Sun Le/Ar in 6/11 aspected by friend | T0 (house restriction T1) | GH 24 |
| 7 | GH25 Rahu in lagna Ar/Ta/Cn aspected by benefic | T0 | GH 25; Moon per P3 |

## 4. Pseudocode

```
FUNCTION EVALUATE_GMJ(chart, config, mode)
    IF ANY input NOT PRESENT IN [lon Mars/Jupiter, lagna_lon, bhanga inputs] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GMJ.MISSING") END IF
    IF NOT (LORD_OF_SIGN(SIGN(Mars)) = Jupiter AND LORD_OF_SIGN(SIGN(Jupiter)) = Mars) THEN RETURN RESULT("NOT_FORMED", FALSE, NONE, "GMJ.N") END IF   # GH 6
    IF mode = "WITH" THEN bh = GARGA_BHANGA(chart)                 # GH 20,21,22,24,25 (see below)
        IF bh NOT EMPTY THEN RETURN RESULT("FORMED_CANCELLED", FALSE, bh, "GMJ.C") END IF END IF
    RETURN RESULT("FORMED", TRUE, "death at 12", "GMJ.F")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GMJ.MISSING | any required input missing | both | INPUT_MISSING |
| GMJ.N | no exchange | both | NOT_FORMED |
| GMJ.C | bhanga | WITH | FORMED_CANCELLED |
| GMJ.F | else | both | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ta; Ma Sg (H8), Ju Sc (H7: kendra → GH20 bhanga) | exchange; GH20 | FORMED | FORMED_CANCELLED |
| T2 | no bhanga | Lagna Ge; Ma Pi (H10), Ju Ar (H11); Venus, Mercury not in kendra with strength; Saturn, Sun, Rahu clauses false | exchange, no bhanga | FORMED | FORMED |
| T-MISS | missing input | lon Mars/Jupiter missing | P8 → GMJ.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
