# senadhipa yoga  (batch C)
- **Status:** DEFINED (T0 — BPHS 40.7; ALT JUS 1.3.36)
- **Engine method / dispatch (audit):** _check_senadhipa (C12)
- **Primitives used:** HOUSE_FROM, IS_MALEFIC, AL (P7), chara karakas (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs, lordship | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | lordship / placement | INPUT_MISSING |
| AK, AL | refs | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| senadhipa_refs | {AK, AL, Lagna} | {L1, L7} (JUS 1.3.36) | audit_C §23 — T0 alt |
| senadhipa_need_both | TRUE: malefic in 3rd AND in 6th | FALSE: 3rd OR 6th ("karmaṇi dāse vā"; katapayadi karma=3, dāsa=6) | audit_C §23 — T0 alt |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | malefic in 3rd AND 6th from any ref (AK, AL, Lagna) | T0 | BPHS 40.7 (audit_C §23) |
| 2 | ALT refs L1/L7, 3rd OR 6th | T0 | JUS 1.3.36 |
| 3 | related JUS 1.3.31-35 rajayogas | T0 (other yoga) | audit_C §23 → dead _check_rajalakshana |

## 4. Pseudocode

```
FUNCTION EVALUATE_SENADHIPA(chart, config, mode)
    IF ANY ref IN config.senadhipa_refs WITH NOT PRESENT(ref) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SENA.P0") END IF
    FOR EACH r IN config.senadhipa_refs
        SET m3 TO EXISTS q WITH IS_MALEFIC(q) AND HOUSE_FROM(SIGN(r), SIGN(lon_q)) = 3
        SET m6 TO EXISTS q WITH IS_MALEFIC(q) AND HOUSE_FROM(SIGN(r), SIGN(lon_q)) = 6
        IF (config.senadhipa_need_both AND m3 AND m6) OR (NOT config.senadhipa_need_both AND (m3 OR m6)) THEN RETURN RESULT("FORMED", TRUE, r, "SENA.P1") END IF
    END FOR
    RETURN RESULT("NOT_FORMED", FALSE, "", "SENA.P2")
END FUNCTION
# Malefic definition: P3 (BPHS 3.11) — not stated in 40.7 itself (T1).
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| SENA.P0 | missing | both | INPUT_MISSING |
| SENA.P1 | some ref satisfies | both | FORMED |
| SENA.P2 | none | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | construct | Lagna Aries; Mars Gemini (3rd), Saturn Virgo (6th) | Lagna ref passes | FORMED | same |
| T2 | OR alt | only Mars in 3rd, need_both FALSE | passes | FORMED (alt) / NOT (default) | same |
| T3 | waning Moon malefic | Moon waning in 6th, Mars in 3rd | m6 via Moon | FORMED | same |
| T-MISS | missing input | AL missing | P8 → SENA.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RESOLVED (T1): natural malefics per P3 (paksha Moon).
- Qualifier sweep (audit_C "Qualifiers asked for"): no verse fetched for these yogas (BPHS 34/36/39/40, PD 6.57 & 7.26-30, JP 7.13 & 7.156, JUS 1.3.24/31-36, Raman) states retrograde, combustion, orb, nakshatra/pada, avastha or shadbala thresholds; none modelled. Only qualifiers found: PD 7.28 (strength+), BPHS 34.15 (dual evil lordship), UK 4.22 (no link with other lords).
