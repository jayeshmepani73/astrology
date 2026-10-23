# indra yoga  (batch C)
- **Status:** DEFINED (T2 — Raman 1947 #66, OCR verified)
- **Engine method / dispatch (audit):** _check_indra (C07)
- **Primitives used:** LORD_OF_HOUSE, H (see `primitives.md`)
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
| 1 | L5 in 11 AND L11 in 5 AND Moon in 5 | T2 | Raman 1947 #66 (audit_C §12) |
| 2 | old Mars/Jupiter rule | no source | audit_C |

## 4. Pseudocode

```
FUNCTION EVALUATE_INDRA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "INDRA.P0") END IF
    IF H(LORD_OF_HOUSE(5)) = 11 AND H(LORD_OF_HOUSE(11)) = 5 AND H(Moon) = 5 THEN RETURN RESULT("FORMED", TRUE, "", "INDRA.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "INDRA.P2")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| INDRA.P0 | missing | both | INPUT_MISSING |
| INDRA.P1 | all | both | FORMED |
| INDRA.P2 | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | construct | Lagna Aries: Sun in Aquarius, Saturn (L11) in Leo, Moon in Leo | all | FORMED | same |
| T2 | Moon cusp | Moon at 149.9999 (Leo) vs 150.0 (Virgo) | 150.0 fails | FORMED vs NOT_FORMED | same |
| T-MISS | missing input | lagna_lon missing | P8 → INDRA.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Qualifier sweep (audit_C "Qualifiers asked for"): no verse fetched for these yogas (BPHS 34/36/39/40, PD 6.57 & 7.26-30, JP 7.13 & 7.156, JUS 1.3.24/31-36, Raman) states retrograde, combustion, orb, nakshatra/pada, avastha or shadbala thresholds; none modelled. Only qualifiers found: PD 7.28 (strength+), BPHS 34.15 (dual evil lordship), UK 4.22 (no link with other lords).
