# damini (dama) yoga — not in DB  (batch B)
- **Status:** DEFINED (T0); precedence T0; MISSING from engine DB (audit_B)
- **Engine method / dispatch (audit):** _check_damini added, needs DB entry
- **Primitives used:** SIGN, SEVEN_GRAHAS (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon of all SEVEN_GRAHAS | N0 gate (all 7 known) | INPUT_MISSING |
| lagna_lon | house refs | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| sankhya_precedence | TRUE: suppressed when any Dala or Akriti yoga forms | FALSE (Saravali 21.19 silent; PyJHora) | BJ 12.10; JP 7.173; PD 6.39-41; Raman (audit_B) — T0 |
| include_ashraya_in_precedence | FALSE | TRUE (literal; then every 1-sign chart is Rajju/Musala/Nala and Gola is impossible) | audit_B decision 6 — T4 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | N0: seven grahas only; all positions known | T0 | Raman 1947 Nabhasa note; BJ 12.10 (red-team B-5 re-cite) |
| 2 | Whole-sign houses from Lagna | T0 | audit_B N0 |
| 3 | Dama/Damini: grahas occupy exactly 6 distinct sign(s) | T0 | BPHS 35.16-17; BJ 12.10 |
| 4 | only if no earlier Nabhasa yoga forms | T0 | BPHS 35.16-17 "vihāyānyān"; BJ 12.10; JP 7.173; PD 6.39-41; Raman |
| 5 | Ashraya excluded from precedence check | T4 | audit_B decision 6 / OPEN-B1 |

## 4. Pseudocode

```
FUNCTION EVALUATE_DAMINI(chart, config, mode)
    IF ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "DAMINI.P0") END IF
    SET k TO COUNT(DISTINCT SIGN(lon_p) FOR p IN SEVEN_GRAHAS)
    IF k <> 6 THEN RETURN RESULT("NOT_FORMED", FALSE, k, "DAMINI.P1") END IF
    IF config.sankhya_precedence = TRUE THEN
        IF NOT PRESENT(lagna_lon) THEN RETURN RESULT("INPUT_MISSING", FALSE, "lagna_lon (precedence)", "DAMINI.P0p") END IF
        SET blockers TO ALL Dala/Akriti yogas (Maala, Sarpa, Gada, Sakata, Vihaga, Sringataka, Hala, Vajra, Yava, Kamala, Vapi, Yupa, Sara, Shakti, Danda, Nauka, Koota, Chatra, Chapa, Ardhachandra, Chakra, Samudra) FORMED in WITHOUT mode
        IF config.include_ashraya_in_precedence THEN ADD formed Rajju/Musala/Nala TO blockers END IF
        IF COUNT(blockers) > 0 THEN RETURN RESULT("SUPPRESSED_BY_PRECEDENCE", FALSE, blockers, "DAMINI.P2") END IF
    END IF
    RETURN RESULT("FORMED", TRUE, k, "DAMINI.P3")
END FUNCTION
# Precedence is part of the DEFINITION (BPHS 35.17), not a cancellation, so it applies in BOTH modes. BPHS 35.50: Nabhasa yogas have no classical cancellation clause; the DB "reduced if weak/afflicted" text is non-classical boilerplate (audit_B decision 8). WITH = WITHOUT except the optional BJ 12.12 / Saravali 21.7 Ashraya-suppression (OPEN-B1), which is modelled as a named precedence override.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| DAMINI.P0/P0p | missing | both | INPUT_MISSING |
| DAMINI.P1 | distinct signs ≠ 6 | both | NOT_FORMED |
| DAMINI.P2 | a Dala/Akriti yoga formed | both | SUPPRESSED_BY_PRECEDENCE |
| DAMINI.P3 | else | both | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | count | seven grahas in exactly 6 sign(s) not forming any Akriti/Dala | k=6 | FORMED P3 | same |
| T2 | precedence | grahas filling 1,3,5,7,9,11 (Chakra) | Akriti formed (Sakata/Sringataka/Kamala/Chakra/Nauka) → suppressed | SUPPRESSED_BY_PRECEDENCE | same |
| T3 | sign cusp | one graha at 29.9999 vs 30.0 of a sign | 30.0 adds a new distinct sign → k changes | count-dependent | same |
| T4 | 0°/360 | two grahas at 359.9999 and 0.0 | different signs (11, 0) | k counts both | same |
| T5 | precedence off | T2 with sankhya_precedence=FALSE | no suppression | FORMED | same |
| T-MISS | missing input | Mars missing | P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- IMPLEMENTATION NOTE: engine DB should add a Damini row; rule file complete.
- RESOLVED: Ashraya suppression applies in WITH mode (BJ 12.12; Saravali 21.7).
- Qualifier sweep (audit_B Task 3): no text in BPHS 35/36, BJ 12, Saravali 21, JP 7, PD 6, HS 19, Raman 71–107 attaches retrograde, combustion, debilitation, strength, degree, aspect, nakshatra/pada or dasha conditions to any Nabhasa yoga or Subha; none are modelled and tests pin that planetary_states are ignored. Results operate in all dashas (BPHS 35.50; Saravali 21.20).
