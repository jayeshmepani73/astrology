# vasumati yoga  (batch A)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_vasumati (audit_A row 24, 0014)
- **Primitives used:** HOUSE_FROM, UPACHAYA, IS_BENEFIC (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs | INPUT_MISSING |
| lon_moon | formation | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | occupancy tests (P8) | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| vasumati_min_benefics | 3 (all benefics, i.e. Jupiter, Venus, Mercury) | 1/2 grade by count (Raman; BPHS 37.6 graded) | audit_A row 24 — T2 |
| vasumati_reference | "lagna_or_moon" | "lagna","moon" (BPHS 37.6 from Moon) | PD 6.19; BPHS 37.6 — T0 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | All benefics in upachayas from Lagna or Moon | T0 | PD 6.19 (audit_A row 24) |
| 2 | graded by count | T2 | Raman; BPHS 37.6 (audit_A row 24) |
| 3 | UPACHAYA set {3,6,10,11} | T3 | primitives P1 |

## 4. Pseudocode

```
FUNCTION EVALUATE_VASUMATI(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR NOT PRESENT(lon_moon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "VASUMATI.P0") END IF
    SET ben TO ALL p IN [Mercury, Jupiter, Venus] WITH IS_BENEFIC(p)
    SET best TO 0
    FOR EACH r IN refs per config.vasumati_reference
        SET k TO COUNT(p IN ben WITH HOUSE_FROM(r, SIGN(lon_p)) IN UPACHAYA)
        SET best TO MAX(best, k)
    END FOR
    IF best >= config.vasumati_min_benefics AND best >= 1 THEN RETURN RESULT("FORMED", TRUE, (best, ref), "VASUMATI.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, best, "VASUMATI.P2")
END FUNCTION
# Moon itself is the reference in the Moon frame and is not counted as a member (T1).
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| VASUMATI.P0 | missing | both | INPUT_MISSING |
| VASUMATI.P1 | count ≥ threshold | both | FORMED |
| VASUMATI.P2 | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | 0°/360 | Lagna 300 Aquarius; Jupiter 0.0 Aries (3rd); Venus 210 Scorpio (10th); Mercury 330 Pisces? (2nd)  | 2 in upachaya | NOT_FORMED (min 3) | same |
| T2 | alt min | T1 with min=2 | 2≥2 | FORMED | same |
| T3 | Mercury malefic | Mercury joined Saturn | ben excludes Mercury → max 2 | NOT_FORMED at min 3 | same |
| T-MISS | missing input | lagna_lon missing | P8 → VASUMATI.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- "All benefics" — whether Moon is a benefic member in the Lagna frame is not stated (T4).
- No retrograde, combustion, degree/orb, nakshatra/pada or avastha qualifier is stated for this yoga in any text read (audit qualifier sweep); such nodes are deliberately absent and tests pin that they are ignored.
