# neechabhanga  (batch C)
- **Status:** DEFINED (T0, PD/JP); BPHS no source
- **Engine method / dispatch (audit):** _check_neechabhanga (C02, C16)
- **Primitives used:** DEBILITATED, LORD, H, HOUSE_FROM, KENDRA, DUSTHANA, GRAHA_ASPECTS, SEVEN_GRAHAS (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

> This yoga IS a cancellation (bhanga) of debilitation. Mode semantics: WITHOUT_CANCELLATIONS reports the debilitated planets and returns NOT_FORMED (no bhanga is evaluated, because the bhanga rules are what form the yoga); WITH_CANCELLATIONS evaluates the bhanga rules. This follows the owner rule literally; owner may prefer to treat the bhanga as formation (then both modes = WITH) — gap NB-1.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs, lordship | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | lordship / placement | INPUT_MISSING |
| dignity table | debilitation/exaltation signs | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| nb_include_exalted_here_variant | FALSE | TRUE: the planet exalted in p's sign is in kendra ("according to some", translator note — old engine rule 2) | audit_C §2 OPT a, C16 — T2 |
| nb_include_self_in_kendra | FALSE | TRUE: p itself in kendra from Lagna/Moon (translator note) | audit_C §2 OPT b, C16 — T2 |
| nb_kendra_reference | "lagna_or_moon" | "lagna","moon" | PD 7.26 — T0 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Applies to grahas Sun..Saturn with dignity Debilitated; nodes excluded | T0 (absence) | audit_C §2: no classical node neechabhanga |
| 2 | R1 lord of debilitation sign in kendra from Lagna or Moon | T0 | PD 7.26, 7.29, 7.30; JP 7.13 |
| 3 | R2 lord of p's exaltation sign in kendra from Lagna or Moon | T0 | PD 7.26, 7.29, 7.30; JP 7.13 |
| 4 | R3 debilitation-sign lord and exaltation-sign lord in mutual kendra ("chakravarti") | T0 | PD 7.27 |
| 5 | R4 p aspected by its sign lord | T0 | PD 7.28 |
| 6 | strength+: p not in 6/8/12 | T0 | PD 7.28 second half |
| 7 | OPT a planet exalted in p's sign in kendra | T2 | translator note |
| 8 | OPT b p itself in kendra | T2 | translator note |
| 9 | BPHS | no source | audit_C §2 |

## 4. Pseudocode

```
FUNCTION EVALUATE_NEECHABHANGA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "NB.P0") END IF
    SET deb TO ALL p IN SEVEN_GRAHAS WITH DEBILITATED(p)
    IF COUNT(deb) = 0 THEN RETURN RESULT("NOT_FORMED", FALSE, "no debilitated graha", "NB.P1") END IF
    IF mode = "WITHOUT_CANCELLATIONS" THEN RETURN RESULT("NOT_FORMED", FALSE, (deb, "bhanga not evaluated"), "NB.P2") END IF
    SET out TO EMPTY
    FOR EACH p IN deb
        SET dl TO LORD(SIGN(lon_p))                       # lord of debilitation sign
        SET xl TO LORD(EXALTATION_SIGN(p))                # lord of exaltation sign
        SET fired TO EMPTY
        IF IN_KENDRA_REF(dl, config.nb_kendra_reference) THEN APPEND "R1" TO fired END IF
        IF IN_KENDRA_REF(xl, config.nb_kendra_reference) THEN APPEND "R2" TO fired END IF
        IF HOUSE_FROM(SIGN(lon_dl), SIGN(lon_xl)) IN KENDRA THEN APPEND "R3" TO fired END IF
        IF dl <> p AND GRAHA_ASPECTS(dl, p) THEN APPEND "R4" TO fired END IF
        IF config.nb_include_exalted_here_variant AND IN_KENDRA_REF(PLANET_EXALTED_IN(SIGN(lon_p)), config.nb_kendra_reference) THEN APPEND "OPT_A" TO fired END IF
        IF config.nb_include_self_in_kendra AND IN_KENDRA_REF(p, config.nb_kendra_reference) THEN APPEND "OPT_B" TO fired END IF
        SET strength_plus TO "R4" IN fired AND H(p) NOT IN DUSTHANA
        APPEND (p, fired, strength_plus) TO out
    END FOR
    IF EXISTS entry IN out WITH COUNT(entry.fired) > 0 THEN RETURN RESULT("FORMED", TRUE, out, "NB.P3") END IF
    RETURN RESULT("NOT_FORMED", FALSE, out, "NB.P4")
END FUNCTION
# IN_KENDRA_REF(x, "lagna_or_moon") = H(x) IN KENDRA OR HOUSE_FROM(SIGN(lon_moon), SIGN(lon_x)) IN KENDRA.
# PLANET_EXALTED_IN(sign) may be none (e.g. Leo, Scorpio as used by the engine table) → OPT_A cannot fire.
# Finding (audit_C): R1 OR R2 OR R3 covers every sign whenever both lords are present — literal PD 7.27 makes bhanga near-universal. Reported, not altered.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| NB.P0 | missing | both | INPUT_MISSING |
| NB.P1 | no debilitated graha | both | NOT_FORMED |
| NB.P2 | debilitated graha(s), bhanga not evaluated | WITHOUT | NOT_FORMED |
| NB.P3 | ≥1 rule fires for some graha | WITH | FORMED (per-graha rule list, strength+ flag) |
| NB.P4 | none fires | WITH | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | construct R1 | Lagna Aries; Sun 190 Libra (debilitated); Venus 280 Capricorn (10th, kendra) | R1 dl=Venus in kendra | NOT_FORMED P2 | FORMED P3 [Sun: R1,…] |
| T2 | 0° debilitation boundary | Saturn 0.0 Aries (debilitated); Mars (dl) and Venus? xl = Venus (Libra)  | SIGN(0.0)=0 → debilitated; R1 if Mars in kendra | NOT_FORMED P2 | depends: compute R1–R4 |
| T3 | sign cusp | Sun 179.9999 Virgo (not debilitated) vs 180.0 Libra | only 180.0 debilitated | P1 vs P2 | P1 vs P3/P4 |
| T4 | chain | Moon 220 Scorpio debilitated; Mars (dl) aspects Moon by 7th from Taurus; Mars in 2nd (not kendra) | R4 fires; strength_plus if Moon not in 6/8/12 | NOT_FORMED P2 | FORMED P3 |
| T5 | node | Rahu in "debilitation" sign | nodes excluded | NOT_FORMED P1 | same |
| T6 | retro | debilitated Jupiter retrograde | no retro node (some traditions treat retro-debilitated as exalted — not in inputs, no source) | unchanged | unchanged |
| T-MISS | missing input | lagna_lon missing | P8 → NB.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- NB-1: mode semantics for a yoga that is itself a cancellation.
- Near-universal bhanga under literal PD 7.27 (audit_C).
- Retrograde-debilitated = strong — no source in inputs.
- Qualifier sweep (audit_C "Qualifiers asked for"): no verse fetched for these yogas (BPHS 34/36/39/40, PD 6.57 & 7.26-30, JP 7.13 & 7.156, JUS 1.3.24/31-36, Raman) states retrograde, combustion, orb, nakshatra/pada, avastha or shadbala thresholds; none modelled. Only qualifiers found: PD 7.28 (strength+), BPHS 34.15 (dual evil lordship), UK 4.22 (no link with other lords).
