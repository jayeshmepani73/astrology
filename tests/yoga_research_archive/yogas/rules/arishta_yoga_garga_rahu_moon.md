# Arishta Yoga (Garga - Rahu/Moon)  (batch G)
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

## 2. Configuration options (named alternates)
None — no text in the input set gives an alternate.

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | GH 8, 9, 10, 18, 14 | T0 | Garga Hora (Santhanam numbering) |
| 2 | Aspect = graha drishti (Moon 7th) | T1 | BPHS 26; ALT rasi drishti not adopted |
| 3 | Bare Rahu-Moon conjunction | no source | DB rule rejected |
| 4 | Bhanga GH20 Jupiter in 1/4/7/10/5/9 (or lagna Sg/Pi/Cn) | T0 | Garga Hora 20 (Santhanam) |
| 5 | GH21 Jup/Ven/Mer in kendra with sthana bala ≥ minimum | T0 | GH 21; BPHS 27.34-35 (G-3); ALT dignity proxy |
| 6 | GH22 Saturn 1/3/6 in Li/Aq/Cp | T0 | GH 22 |
| 7 | GH24 Sun Le/Ar in 6/11 aspected by friend | T0 (house restriction T1) | GH 24 |
| 8 | GH25 Rahu in lagna Ar/Ta/Cn aspected by benefic | T0 | GH 25; Moon per P3 |

## 4. Pseudocode

```
FUNCTION EVALUATE_GRM(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon Rahu/Moon] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GRM.MISSING") END IF
    r = []
    r.add("GH8 ≤20 days" IF H(Rahu)=1 AND H(Moon) IN [6,9])
    r.add("GH9 ≤20 days" + (mother_excepted IF H(Moon)≠4) IF H(Rahu)=4 AND H(Moon) IN [1,4,7,10])
    r.add("GH10 10th year" IF H(Rahu)=7 AND H(Moon)=1)
    r.add("GH18 instant" IF (H(Rahu)=1 AND H(Moon)=7) OR (H(Rahu)=8 AND H(Moon)=2))        # Moon's 7th aspect only
    r.add("GH14 disease" IF (H(Rahu)=1 AND H(Moon)=6) OR (H(Rahu)=6 AND H(Moon)=6))
    IF r EMPTY THEN RETURN RESULT("NOT_FORMED", FALSE, "bare conjunction is not a rule", "GRM.N") END IF
    IF mode = "WITH" THEN bh = GARGA_BHANGA(chart)                 # GH 20,21,22,24,25 (see below)
        IF bh NOT EMPTY THEN RETURN RESULT("FORMED_CANCELLED", FALSE, bh, "GRM.C") END IF END IF
    RETURN RESULT("FORMED", TRUE, r, "GRM.F")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GRM.MISSING | any required input missing | both | INPUT_MISSING |
| GRM.N | no sutra | both | NOT_FORMED |
| GRM.C | bhanga | WITH | FORMED_CANCELLED |
| GRM.F | else | both | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | GH8 | Lagna Ar; Ra Ar; Mo Vi (H6); Jupiter H2, no other bhanga | GH8 and GH14 (both list) | FORMED | FORMED |
| T2 | conjunction only | Ra, Mo both H3 | none | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → GRM.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
