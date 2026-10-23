# brahma yoga (specific)  (batch C)
- **Status:** DEFINED (T2 — Raman 1947 #65); BPHS no source
- **Engine method / dispatch (audit):** _check_brahma_specific (C08)
- **Primitives used:** LORD_OF_HOUSE, HOUSE_FROM, KENDRA (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs, lordship | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | lordship / placement | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| brahma_mercury_ref | "l1_or_l10" | "l1","l10" | Raman #65 — T2 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Jupiter in kendra from L9 AND Venus in kendra from L11 AND Mercury in kendra from L1 or L10 | T2 | Raman 1947 #65 (audit_C §7) |
| 2 | BPHS | no source | audit_C §7 |

## 4. Pseudocode

```
FUNCTION EVALUATE_BRAHMA_SPECIFIC(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "BRAHMA_S.P0") END IF
    SET k(x, y) TO HOUSE_FROM(SIGN(lon_of(y)), SIGN(lon_x)) IN KENDRA
    IF NOT k(Jupiter, LORD_OF_HOUSE(9)) THEN RETURN RESULT("NOT_FORMED", FALSE, "Jupiter", "BRAHMA_S.P1") END IF
    IF NOT k(Venus, LORD_OF_HOUSE(11)) THEN RETURN RESULT("NOT_FORMED", FALSE, "Venus", "BRAHMA_S.P2") END IF
    IF NOT (k(Mercury, LORD_OF_HOUSE(1)) OR k(Mercury, LORD_OF_HOUSE(10))) THEN RETURN RESULT("NOT_FORMED", FALSE, "Mercury", "BRAHMA_S.P3") END IF
    RETURN RESULT("FORMED", TRUE, "", "BRAHMA_S.P4")
END FUNCTION
# When Jupiter is itself L9, it is in house 1 from itself → kendra → condition TRUE (T1, literal).
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| BRAHMA_S.P0 | missing | both | INPUT_MISSING |
| BRAHMA_S.P1 | Jupiter fails | both | NOT_FORMED |
| BRAHMA_S.P2 | Venus fails | both | NOT_FORMED |
| BRAHMA_S.P3 | Mercury fails | both | NOT_FORMED |
| BRAHMA_S.P4 | all | both | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | self-reference | Lagna Aries: L9 Jupiter → Jupiter kendra from itself | TRUE | continues | same |
| T2 | 0°/360 | Venus 0.0 Aries, L11 Saturn 270 Capricorn | HOUSE_FROM(9,0)=4 kendra | Venus OK | same |
| T-MISS | missing input | lagna_lon missing | P8 → BRAHMA_S.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Self-reference when the planet is the lord (T1).
- Qualifier sweep (audit_C "Qualifiers asked for"): no verse fetched for these yogas (BPHS 34/36/39/40, PD 6.57 & 7.26-30, JP 7.13 & 7.156, JUS 1.3.24/31-36, Raman) states retrograde, combustion, orb, nakshatra/pada, avastha or shadbala thresholds; none modelled. Only qualifiers found: PD 7.28 (strength+), BPHS 34.15 (dual evil lordship), UK 4.22 (no link with other lords).
