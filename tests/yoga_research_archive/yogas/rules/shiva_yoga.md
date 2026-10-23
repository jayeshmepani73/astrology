# shiva yoga  (batch C)
- **Status:** DEFINED (T2, Unverified — red-team C-7)
- **Engine method / dispatch (audit):** _check_siva (C06)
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
| 1 | H(L5)=9 AND H(L9)=10 AND H(L10)=5 | T2 | Raman 300 later edition #50 (secondary astrojyoti quote) (audit_C §11) |
| 2 | old L5–L10 conjunction/aspect | no source | audit_C |

## 4. Pseudocode

```
FUNCTION EVALUATE_SHIVA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SHIVA.P0") END IF
    IF H(LORD_OF_HOUSE(5)) = 9 AND H(LORD_OF_HOUSE(9)) = 10 AND H(LORD_OF_HOUSE(10)) = 5 THEN RETURN RESULT("FORMED", TRUE, "", "SHIVA.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "SHIVA.P2")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| SHIVA.P0 | missing | both | INPUT_MISSING |
| SHIVA.P1 | all three | both | FORMED |
| SHIVA.P2 | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | construct | Lagna Aries: Sun (L5) in Sagittarius, Jupiter (L9) in Capricorn, Saturn (L10) in Leo | all hold | FORMED | same |
| T2 | shared lord | Lagna where one planet owns two of 5/9/10 (e.g. Taurus: Saturn L9,L10) | Saturn cannot be in 10 and 5 at once → impossible | NOT_FORMED | same |
| T-MISS | missing input | lagna_lon missing | P8 → SHIVA.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RECHECK (red-team C-7): Raman 1947 OCR has only the TOC entry for #63 — Unverified, T2.
- Qualifier sweep (audit_C "Qualifiers asked for"): no verse fetched for these yogas (BPHS 34/36/39/40, PD 6.57 & 7.26-30, JP 7.13 & 7.156, JUS 1.3.24/31-36, Raman) states retrograde, combustion, orb, nakshatra/pada, avastha or shadbala thresholds; none modelled. Only qualifiers found: PD 7.28 (strength+), BPHS 34.15 (dual evil lordship), UK 4.22 (no link with other lords).
