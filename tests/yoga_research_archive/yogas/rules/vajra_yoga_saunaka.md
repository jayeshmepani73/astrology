# vajra yoga (saunaka)  (batch B)
- **Status:** ALIAS of Vajra; Saunaka source no source
- **Engine method / dispatch (audit):** _check_vajra_yava (audit_B)
- **Primitives used:** H, IS_BENEFIC, SEVEN_GRAHAS (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | N0 gate (all 7 known) | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| vajra_yava_reading | "exclusive": the benefics occupy exactly {1,7} (both filled) and the malefics exactly {4,10} (both filled) | "presence": ≥1 benefic in 1 and in 7, ≥1 malefic in 4 and in 10 (PyJHora — software only) | audit_B decision 7 — T1/T4 |
| benefic_scheme | "bphs_3_11" | "static","garga_bj12_2" | P3 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | N0: seven grahas only; all positions known | T0 | Raman 1947 Nabhasa note; BJ 12.10 (red-team B-5 re-cite) |
| 2 | Whole-sign houses from Lagna | T0 | audit_B N0 |
| 3 | Benefics in 1 and 7, malefics in 4 and 10 | T0 | BPHS 35.11 |
| 4 | Doubt the yoga can occur (Mercury/Venus never 4th from Sun) | T0 | BJ 12.6 (audit_B addendum citation fix) |
| 5 | Brihat Saunaka source | no source | audit_B |

## 4. Pseudocode

```
FUNCTION EVALUATE_VAJRA_SAUNAKA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "VAJRA_SAUNAKA.P0") END IF
    SET occupied TO SET OF H(p) FOR p IN SEVEN_GRAHAS          # Rahu/Ketu excluded (Raman 1947; BJ 12.10 — red-team B-5)
    SET A TO SET OF H(p) FOR p WITH IS_BENEFIC(p)
    SET Bset TO SET OF H(p) FOR p WITH NOT IS_BENEFIC(p)
    IF config.vajra_yava_reading = "presence" THEN
        IF [1, 7] IS SUBSET OF A AND [4, 10] IS SUBSET OF Bset THEN RETURN RESULT("FORMED", TRUE, "presence reading", "VAJRA_SAUNAKA.P2") END IF
        RETURN RESULT("NOT_FORMED", FALSE, (A, Bset), "VAJRA_SAUNAKA.P3")
    END IF
    IF A = [1, 7] AND Bset = [4, 10] THEN RETURN RESULT("FORMED", TRUE, "exclusive", "VAJRA_SAUNAKA.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, (A, Bset), "VAJRA_SAUNAKA.P3")
END FUNCTION
# Under the exclusive reading with standard ephemerides this never fires (Sun in a kendra square to Mercury/Venus is impossible). BPHS 35.50: Nabhasa yogas have no classical cancellation clause; the DB "reduced if weak/afflicted" text is non-classical boilerplate (audit_B decision 8). WITH = WITHOUT except the optional BJ 12.12 / Saravali 21.7 Ashraya-suppression (OPEN-B1), which is modelled as a named precedence override.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| VAJRA_SAUNAKA.P0 | missing | both | INPUT_MISSING |
| VAJRA_SAUNAKA.P1 | exclusive sets match | both | FORMED |
| VAJRA_SAUNAKA.P2 | presence reading matches | both | FORMED (alt) |
| VAJRA_SAUNAKA.P3 | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | synthetic (non-physical) chart | Lagna Aries; Jupiter 0.0 Aries, Venus 180 Libra, Mercury 185 Libra (Sun not in Libra), Moon 10 Aries waxing; Sun 90 Cancer, Mars 95 Cancer, Saturn 270 Capricorn | A={1,7}, B={4,10} (Moon waxing check: synthetic, assume elong in (0,180]) | FORMED P1 | same |
| T2 | physical chart | any real ephemeris chart | Mercury within 28°, Venus within 47° of Sun → cannot be square | NOT_FORMED | same |
| T3 | presence alt | T1 plus Saturn moved to 30 Taurus, reading=presence | exclusive fails, presence passes | NOT_FORMED (default) | same |
| T-MISS | missing input | Sun missing | P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RESOLVED (T0): keep the literal reading (yoga never forms with Mercury/Venus elongation limits — BJ 12.6 itself doubts it); presence reading is an option.
- SOURCE GAP: Brihat Saunaka Hora not found on archive.org (yoga_sources/index.md "Not found"); routed to Kamala.
- Qualifier sweep (audit_B Task 3): no text in BPHS 35/36, BJ 12, Saravali 21, JP 7, PD 6, HS 19, Raman 71–107 attaches retrograde, combustion, debilitation, strength, degree, aspect, nakshatra/pada or dasha conditions to any Nabhasa yoga or Subha; none are modelled and tests pin that planetary_states are ignored. Results operate in all dashas (BPHS 35.50; Saravali 21.20).
