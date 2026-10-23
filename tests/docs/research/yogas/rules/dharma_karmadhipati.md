# dharma-karmadhipati  (batch C)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_dharma_karmadhipati (C04)
- **Primitives used:** LORD_OF_HOUSE, JOINED, MUTUAL_ASPECT (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs, lordship | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | lordship / placement | INPUT_MISSING |

## 2. Configuration options (named alternates)
None — no text in the input set gives an alternate.

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | L9 = L10, or conjunct, or full mutual aspect, or exchange | T0/T2 | BPHS 34.11, 39.37; Raman (audit_C §4) |
| 2 | "mutual kendra/trikona" removed | — | no classical support (audit_C §4) |

## 4. Pseudocode

```
FUNCTION EVALUATE_DHARMA_KARMADHIPATI(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "DK.P0") END IF
    SET a TO LORD_OF_HOUSE(9)
    SET b TO LORD_OF_HOUSE(10)
    IF a = b THEN RETURN RESULT("FORMED", TRUE, "same planet", "DK.P1") END IF
    IF JOINED(a, b) THEN RETURN RESULT("FORMED", TRUE, "conjunct", "DK.P2") END IF
    IF MUTUAL_ASPECT(a, b) THEN RETURN RESULT("FORMED", TRUE, "mutual aspect", "DK.P3") END IF
    IF EXCHANGE(a, b) THEN RETURN RESULT("FORMED", TRUE, "exchange", "DK.P4") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "DK.P5")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| DK.P0 | missing | both | INPUT_MISSING |
| DK.P1 | L9 = L10 | both | FORMED |
| DK.P2 | joined | both | FORMED |
| DK.P3 | mutual aspect | both | FORMED |
| DK.P4 | exchange | both | FORMED |
| DK.P5 | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | same planet | Lagna Taurus (Saturn L9+L10) | P1 | FORMED | same |
| T2 | mutual special aspect | Lagna Aries: L9 Jupiter, L10 Saturn; Jupiter Aries, Saturn Libra | 7th both ways | FORMED P3 | same |
| T3 | one-way | Jupiter Aries, Saturn Leo (Jupiter 5th aspect Leo; Saturn from Leo 3rd=Libra,7th=Aquarius,10th=Taurus) | not mutual | NOT_FORMED (unless joined/exchange) | same |
| T4 | 0° present | Jupiter 0.0 | PRESENT | evaluated | same |
| T-MISS | missing input | lagna_lon missing | P8 → DK.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Qualifier sweep (audit_C "Qualifiers asked for"): no verse fetched for these yogas (BPHS 34/36/39/40, PD 6.57 & 7.26-30, JP 7.13 & 7.156, JUS 1.3.24/31-36, Raman) states retrograde, combustion, orb, nakshatra/pada, avastha or shadbala thresholds; none modelled. Only qualifiers found: PD 7.28 (strength+), BPHS 34.15 (dual evil lordship), UK 4.22 (no link with other lords).
