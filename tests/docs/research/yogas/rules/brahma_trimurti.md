# brahma (trimurti)  (batch C)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** trimurti (audit_C §5–6 Correct)
- **Primitives used:** LORD_OF_HOUSE, HOUSE_FROM, IS_BENEFIC (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs, lordship | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | lordship / placement | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| trimurti_require_each_house | TRUE | FALSE | plural reading T1 |
| benefic_scheme | "bphs_3_11" | "static" (engine; G3 audit_C) | P3 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Benefics in [4, 10, 11] from L1 | T0 | BPHS 36.35-36 (audit_C §5–6) |
| 2 | No strength/combust qualifier | T0 (absence) | audit_C |

## 4. Pseudocode

```
FUNCTION EVALUATE_BRAHMA_T(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "BRAHMA_T.P0") END IF
    SET ref TO SIGN(lon_of(LORD_OF_HOUSE(1)))
    SET filled TO SET OF h IN [4,10,11] WITH EXISTS b WITH IS_BENEFIC(b) AND HOUSE_FROM(ref, SIGN(lon_b)) = h
    IF (config.trimurti_require_each_house AND COUNT(filled) = 3) OR (NOT config.trimurti_require_each_house AND COUNT(filled) >= 1) THEN RETURN RESULT("FORMED", TRUE, filled, "BRAHMA_T.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, filled, "BRAHMA_T.P2")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| BRAHMA_T.P0 | missing | both | INPUT_MISSING |
| BRAHMA_T.P1 | houses filled per option | both | FORMED |
| BRAHMA_T.P2 | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | construct | place benefics (Jupiter, Venus, waxing Moon) in [4, 10, 11] counted from L1's sign | filled = all | FORMED | same |
| T2 | Mercury malefic | Mercury the only benefic in one house but joined Mars | house unfilled | NOT_FORMED | same |
| T3 | 0°/360 | a benefic at 0.0 Aries with ref Pisces | HOUSE_FROM(11,0)=2 | counted in house 2 | same |
| T-MISS | missing input | lagna_lon missing | P8 → BRAHMA_T.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- "Hara (trimurti)" is in batch A as `hara yoga`.
- Qualifier sweep (audit_C "Qualifiers asked for"): no verse fetched for these yogas (BPHS 34/36/39/40, PD 6.57 & 7.26-30, JP 7.13 & 7.156, JUS 1.3.24/31-36, Raman) states retrograde, combustion, orb, nakshatra/pada, avastha or shadbala thresholds; none modelled. Only qualifiers found: PD 7.28 (strength+), BPHS 34.15 (dual evil lordship), UK 4.22 (no link with other lords).
