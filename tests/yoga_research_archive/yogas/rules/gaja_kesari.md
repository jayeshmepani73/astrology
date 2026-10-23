# gaja-kesari  (batch A)
- **Status:** DEFINED (T0) with T4 alternates
- **Engine method / dispatch (audit):** _check_gaja_kesari (audit_A row 13, 0007)
- **Primitives used:** SIGN, HOUSE_FROM, KENDRA, IS_BENEFIC, JOINED, GRAHA_ASPECTS, DEBILITATED, COMBUST, ENEMY_SIGN (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon_jupiter | formation | INPUT_MISSING |
| lon_moon | formation | INPUT_MISSING |
| lagna_lon | house refs | INPUT_MISSING |
| lon_mercury, lon_venus, lon_sun, malefics | benefic link, Mercury association, combustion | INPUT_MISSING |
| planetary_states (combust, retrograde, speed) | COMBUST / RETROGRADE | fallback to P5 orb computation; if lon_sun missing → INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| gaja_kesari_mode | "bphs": Jupiter kendra from Lagna OR Moon + benefic link + 3 exclusions | "phaladeepika": kendra from Moon only, no further nodes (PD 6.14, Raman); "jp": (a) kendra from Moon OR (b) Moon aspected by Venus, Jupiter and Mercury, none debilitated/combust (JP 7.116) | audit_A row 13; progress_A_pass1 — T4 |
| gk_moon_counts_as_benefic | TRUE | FALSE (P3 paksha) | audit_A 0007 — T3 |
| gk_enemy_sign_basis | "guest" with compound relation | "host"; natural relation | open_questions/q17 — T1 (resolved) |
| gk_reject_moon_debilitated | FALSE | TRUE | no verse found (audit_A_trees GK node 7) — no source |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Jupiter in kendra from Lagna OR Moon | T0 | BPHS 36.3 [V] (audit_A_trees GK 2) |
| 2 | Jupiter joined or aspected by a benefic | T0 | BPHS 36.3 [V] |
| 3 | Mercury counts only if not joined a malefic | T0 | BPHS 34 [V] (audit_A_trees GK 3) |
| 4 | NOT Jupiter debilitated | T0 | BPHS 36.4 [V] |
| 5 | NOT Jupiter combust | T0 | BPHS 36.4 [V]; orb T3 (P5) |
| 6 | NOT Jupiter in inimical sign | T0 (rule) / T4 (basis) | BPHS 36.4 [V]; audit_A Systemic 5 |
| 7 | ALT kendra from Moon only | T0 | PD 6.14 [V]; Raman; JP 7.116(a) |
| 8 | ALT Moon aspected by Ve, Ju, Me (not debilitated/combust) | T0 | JP 7.116(b) (progress_A_pass1) |
| 9 | ALT Moon not debilitated | no source | audit_A_trees GK 7 |
| 10 | Saravali 31.34-37 | T0 (results only) | progress_A_pass1: no named yoga, no qualifier |

## 4. Pseudocode

```
FUNCTION EVALUATE_GAJA_KESARI(chart, config, mode)
    IF NOT PRESENT(lon_jupiter) OR NOT PRESENT(lon_moon) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GK.P0") END IF
    SET jup_kendra_moon TO HOUSE_FROM(SIGN(lon_moon), SIGN(lon_jupiter)) IN KENDRA
    # Priority 1: mode PD
    IF config.gaja_kesari_mode = "phaladeepika" THEN
        IF jup_kendra_moon THEN RETURN RESULT("FORMED", TRUE, "kendra from Moon", "GK.P1") ELSE RETURN RESULT("NOT_FORMED", FALSE, "", "GK.P2") END IF
    END IF
    # Priority 2: mode JP
    IF config.gaja_kesari_mode = "jp" THEN
        IF jup_kendra_moon THEN RETURN RESULT("FORMED", TRUE, "JP 7.116(a)", "GK.P3") END IF
        IF ANY p IN [Venus, Mercury, Sun] WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GK.P0j") END IF
        SET b_ok TO ALL p IN [Venus, Jupiter, Mercury] WITH GRAHA_ASPECTS(p, Moon) AND NOT DEBILITATED(p) AND NOT COMBUST(p)
        IF b_ok THEN RETURN RESULT("FORMED", TRUE, "JP 7.116(b)", "GK.P4") ELSE RETURN RESULT("NOT_FORMED", FALSE, "", "GK.P5") END IF
    END IF
    # Priority 3: default BPHS
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GK.P0b") END IF
    SET jup_kendra_lagna TO H(Jupiter) IN KENDRA
    IF NOT (jup_kendra_lagna OR jup_kendra_moon) THEN RETURN RESULT("NOT_FORMED", FALSE, "Jupiter not in kendra", "GK.P6") END IF
    SET benefic_link TO EXISTS b IN SEVEN_GRAHAS WITH b <> Jupiter AND (IS_BENEFIC(b) OR (b = Moon AND config.gk_moon_counts_as_benefic)) AND (JOINED(b, Jupiter) OR GRAHA_ASPECTS(b, Jupiter))
    IF NOT benefic_link THEN RETURN RESULT("NOT_FORMED", FALSE, "no benefic yuti/drishti", "GK.P7") END IF
    IF DEBILITATED(Jupiter) THEN RETURN RESULT("NOT_FORMED", FALSE, "Jupiter debilitated", "GK.P8") END IF
    IF COMBUST(Jupiter, chart, config) THEN RETURN RESULT("NOT_FORMED", FALSE, "Jupiter combust", "GK.P9") END IF
    IF ENEMY_SIGN(Jupiter, config.gk_enemy_sign_basis) THEN RETURN RESULT("NOT_FORMED", FALSE, "Jupiter in enemy sign", "GK.P10") END IF
    IF config.gk_reject_moon_debilitated AND DEBILITATED(Moon) THEN RETURN RESULT("NOT_FORMED", FALSE, "Moon debilitated (no source)", "GK.P11") END IF
    RETURN RESULT("FORMED", TRUE, (kendra_basis, benefic_list), "GK.P12")
END FUNCTION
# BPHS 36.4 exclusions are written as formation conditions ("not debilitated, combust or in an enemy sign") and run in BOTH modes.
# No separate cancellation clause exists: WITH = WITHOUT.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GK.P0/P0b/P0j | missing | both | INPUT_MISSING |
| GK.P1 | pd mode, Jupiter kendra from Moon | both | FORMED |
| GK.P2 | pd mode, not | both | NOT_FORMED |
| GK.P3 | jp (a) | both | FORMED |
| GK.P4 | jp (b) | both | FORMED |
| GK.P5 | jp neither | both | NOT_FORMED |
| GK.P6 | bphs: no kendra | both | NOT_FORMED |
| GK.P7 | no benefic link | both | NOT_FORMED |
| GK.P8 | Jupiter debilitated | both | NOT_FORMED |
| GK.P9 | Jupiter combust | both | NOT_FORMED |
| GK.P10 | enemy sign | both | NOT_FORMED |
| GK.P11 | option & Moon debilitated | both | NOT_FORMED |
| GK.P12 | all pass | both | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | 0°/360 | Lagna 5 Aries; Moon 359.9 Pisces (waxing: Sun 300); Jupiter 90.0 Cancer | Jupiter H=4 kendra; Moon aspects Jupiter? HOUSE_FROM(11,3)=5 no; Moon JOINED? no → check others; place Venus 95 Cancer → link | FORMED P12 (Jupiter exalted, not enemy) | same |
| T2 | debilitated | Jupiter 280 Capricorn in 10th from Aries Lagna, Venus joined | P8 | NOT_FORMED P8 | same |
| T3 | combust border | Jupiter 100, Sun at ANG_SEP = COMBUSTION_ORBS[Jupiter] exactly | strict < → not combust | FORMED if others pass | same |
| T4 | enemy basis | Jupiter in Taurus (Venus sign) in kendra with Moon joined | guest: Venus is an enemy of Jupiter → P10; host: Venus treats Jupiter neutral → passes | NOT_FORMED P10 (guest) | same |
| T5 | pd mode | Jupiter debilitated in 4th from Moon, mode=phaladeepika | no exclusions in PD | FORMED P1 | same |
| T6 | retrograde | Jupiter retrograde | no retro node; combust uses normal orb (no retro entry for Jupiter) | unchanged | same |
| T7 | Mercury link with malefic | only benefic touching Jupiter is Mercury, joined with Saturn | Mercury malefic → P7 | NOT_FORMED P7 | same |
| T-MISS | missing input | lon_jupiter missing | P8 → GK.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RESOLVED (T1, q17): occupant viewpoint, compound relation (P6); natural relation is ALT.
- RESOLVED (T0): Surya Siddhanta 9.6-9 table (P5, q16).
- RESOLVED: BPHS default (Arsha; red-team A-5 Confirmed); PD/JP Moon-only kendra rule is option.
- RESOLVED: default FALSE (no verse); option retained as T3.
