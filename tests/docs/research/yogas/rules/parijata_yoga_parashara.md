# parijata yoga (parashara)  (batch C)
- **Status:** DEFINED (T0 — JP 7.156) — DB label "Parashara" has no BPHS source
- **Engine method / dispatch (audit):** _check_parijata (C10)
- **Primitives used:** LORD, LORD_OF_HOUSE, NAVAMSA_SIGN, H, KENDRA, TRIKONA, EXALTED, OWN, MOOLATRIKONA (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs, lordship | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | lordship / placement | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| parijata_allow_own_sign | FALSE | TRUE: own sign / MT also counts (Raman 1947 #49; OCR partly truncated) | audit_C §14–15 — T2 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | L1 in S1; D1 = lord(S1); D2 = lord of sign of D1; N = lord of navamsa of D1; D2 or N in kendra/trikona or exalted | T0 | JP 7.156 verse text fetched (audit_C §14–15) |
| 2 | ALT own/MT | T2 | Raman #49 |
| 3 | BPHS ch.36 | no source | "Parijatamsa" there is a varga dignity |

## 4. Pseudocode

```
FUNCTION EVALUATE_PARIJATA_P(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "PARIJATA_P.P0") END IF
    SET D1 TO LORD(SIGN(lon_of(LORD_OF_HOUSE(1))))
    SET D2 TO LORD(SIGN(lon_D1))
    SET N TO LORD(NAVAMSA_SIGN(lon_D1))
    FOR EACH c IN [D2, N]
        IF H(c) IN KENDRA OR H(c) IN TRIKONA OR EXALTED(c) OR (config.parijata_allow_own_sign AND (OWN(c) OR MOOLATRIKONA(c))) THEN RETURN RESULT("FORMED", TRUE, c, "PARIJATA_P.P1") END IF
    END FOR
    RETURN RESULT("NOT_FORMED", FALSE, (D2, N), "PARIJATA_P.P2")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| PARIJATA_P.P0 | missing | both | INPUT_MISSING |
| PARIJATA_P.P1 | D2 or N qualifies | both | FORMED |
| PARIJATA_P.P2 | neither | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | navamsa cusp | D1 at exactly 10.0° of a sign (navamsa boundary 3×10/3) | closed-lower: 10.0 → 4th navamsa of that sign | N changes at boundary | same |
| T2 | 0°/360 | D1 at 0.0 Aries → navamsa Aries → N Mars | exact | evaluate Mars | same |
| T-MISS | missing input | lagna_lon missing | P8 → PARIJATA_P.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Alias of Parijata; "Parashara" attribution unsupported.
- Qualifier sweep (audit_C "Qualifiers asked for"): no verse fetched for these yogas (BPHS 34/36/39/40, PD 6.57 & 7.26-30, JP 7.13 & 7.156, JUS 1.3.24/31-36, Raman) states retrograde, combustion, orb, nakshatra/pada, avastha or shadbala thresholds; none modelled. Only qualifiers found: PD 7.28 (strength+), BPHS 34.15 (dual evil lordship), UK 4.22 (no link with other lords).
