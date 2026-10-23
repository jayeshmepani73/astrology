# gauri yoga  (batch C)
- **Status:** DEFINED (T2 — Raman 1947 #28, verified)
- **Engine method / dispatch (audit):** _check_gauri (C05)
- **Primitives used:** LORD_OF_HOUSE, NAVAMSA_SIGN, LORD, H, EXALTED, JOINED, OWN, KENDRA, TRIKONA (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs, lordship | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | lordship / placement | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| gauri_school | "raman" | "raman_alternate": L9 and Moon both in own/exaltation signs that are kendra or trikona ("another school") | Raman 1947 #28 — T2 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | NL = lord of navamsa sign of L10; NL in 10th AND NL exalted AND L1 joined NL | T2 | Raman 1947 #28 (audit_C §13) |
| 2 | ALT another school | T2 | Raman #28 |
| 3 | navamsa = FLOOR(lon×9/30) MOD 12 | T0 formula | audit_C §13 |

## 4. Pseudocode

```
FUNCTION EVALUATE_GAURI(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GAURI.P0") END IF
    IF config.gauri_school = "raman_alternate" THEN
        SET ok(x) TO (OWN(x) OR EXALTED(x)) AND (H(x) IN KENDRA OR H(x) IN TRIKONA)
        IF ok(LORD_OF_HOUSE(9)) AND ok(Moon) THEN RETURN RESULT("FORMED", TRUE, "alt school", "GAURI.A1") END IF
        RETURN RESULT("NOT_FORMED", FALSE, "", "GAURI.A2")
    END IF
    SET NL TO LORD(NAVAMSA_SIGN(lon_of(LORD_OF_HOUSE(10))))
    IF H(NL) <> 10 THEN RETURN RESULT("NOT_FORMED", FALSE, "NL not in 10", "GAURI.P1") END IF
    IF NOT EXALTED(NL) THEN RETURN RESULT("NOT_FORMED", FALSE, "NL not exalted", "GAURI.P2") END IF
    IF NOT (JOINED(LORD_OF_HOUSE(1), NL) OR LORD_OF_HOUSE(1) = NL) THEN RETURN RESULT("NOT_FORMED", FALSE, "L1 not with NL", "GAURI.P3") END IF
    RETURN RESULT("FORMED", TRUE, NL, "GAURI.P4")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GAURI.P0 | missing | both | INPUT_MISSING |
| GAURI.P1 | NL not in 10 | both | NOT_FORMED |
| GAURI.P2 | NL not exalted | both | NOT_FORMED |
| GAURI.P3 | L1 not joined | both | NOT_FORMED |
| GAURI.P4 | all | both | FORMED |
| GAURI.A1 | alt pass | both | FORMED |
| GAURI.A2 | alt fail | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | navamsa cusp | L10 at 3.3333 vs 3.3334 (navamsa boundary 10/3°) | exact rational boundary closed-lower → NL may change | recompute | same |
| T2 | construct | Lagna Cancer: L10 Mars; Mars navamsa → Aries (Mars at 0.0–3.3333 Aries) → NL Mars; Mars needs Aries=10th from Cancer ✓ but exalted only in Capricorn ✗ | P2 | NOT_FORMED | same |
| T-MISS | missing input | lagna_lon missing | P8 → GAURI.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Qualifier sweep (audit_C "Qualifiers asked for"): no verse fetched for these yogas (BPHS 34/36/39/40, PD 6.57 & 7.26-30, JP 7.13 & 7.156, JUS 1.3.24/31-36, Raman) states retrograde, combustion, orb, nakshatra/pada, avastha or shadbala thresholds; none modelled. Only qualifiers found: PD 7.28 (strength+), BPHS 34.15 (dual evil lordship), UK 4.22 (no link with other lords).
