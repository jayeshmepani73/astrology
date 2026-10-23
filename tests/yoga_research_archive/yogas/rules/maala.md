# maala  (batch B)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_dala / _check_sarpa (audit_B)
- **Primitives used:** H, KENDRA, IS_BENEFIC, SEVEN_GRAHAS, MOON_WAXING, MERCURY_JOINED_MALEFIC (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | N0 gate (all 7 known) | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| dala_min_kendras | 3 (distinct kendras) | 1 (Saravali/BJ give no "three"); "exactly_3" (PyJHora — software, not a source) | BPHS 35.8; BJ 12.2 Garga (audit_B) — T4 |
| dala_exclusive_kendras | TRUE (no planet of the other group in any kendra — Badarayana) | FALSE | BJ 12.2 note (audit_B decision 4) — T2 |
| benefic_scheme | "bphs_3_11" | "static"; "garga_bj12_2" (Me/Ju/Ve only); "raman_no_moon" (Moon excluded from both groups) | audit_B decision 3, Task 3 — T0/T2 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | N0: seven grahas only; all positions known | T0 | Raman 1947 Nabhasa note; BJ 12.10 (red-team B-5 re-cite) |
| 2 | Whole-sign houses from Lagna | T0 | audit_B N0 |
| 3 | Benefics in three kendras | T0 | BPHS 35.8 (audit_B key verses) |
| 4 | three kendras | T2 | Garga via BJ 12.2 note |
| 5 | none of other group in kendras | T2 | Badarayana via BJ 12.2 note |
| 6 | benefic/malefic by BPHS 3.11 incl. waning Moon, Mercury association | T0 | BPHS 3.11 (audit_B Task 3) |
| 7 | Moon excluded | T2 | Raman 300 (audit_B addendum) |

## 4. Pseudocode

```
FUNCTION EVALUATE_MAALA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "MAALA.P0") END IF
    SET occupied TO SET OF H(p) FOR p IN SEVEN_GRAHAS          # Rahu/Ketu excluded (Raman 1947; BJ 12.10 — red-team B-5)
    SET g_kendras TO SET OF H(p) FOR p IN SEVEN_GRAHAS WITH IS_BENEFIC(p) AND H(p) IN KENDRA AND NOT EXCLUDED_BY_SCHEME(p)
    SET o_in_kendra TO EXISTS p IN SEVEN_GRAHAS WITH NOT IS_BENEFIC(p) AND H(p) IN KENDRA AND NOT EXCLUDED_BY_SCHEME(p)
    IF config.dala_min_kendras = "exactly_3" THEN SET count_ok TO COUNT(g_kendras) = 3 ELSE SET count_ok TO COUNT(g_kendras) >= config.dala_min_kendras END IF
    IF NOT count_ok THEN RETURN RESULT("NOT_FORMED", FALSE, g_kendras, "MAALA.P1") END IF
    IF config.dala_exclusive_kendras AND o_in_kendra THEN RETURN RESULT("NOT_FORMED", FALSE, "malefic in a kendra", "MAALA.P2") END IF
    RETURN RESULT("FORMED", TRUE, g_kendras, "MAALA.P3")
END FUNCTION
# EXCLUDED_BY_SCHEME(p) is TRUE only for p = Moon under benefic_scheme = "raman_no_moon". BPHS 35.50: Nabhasa yogas have no classical cancellation clause; the DB "reduced if weak/afflicted" text is non-classical boilerplate (audit_B decision 8). WITH = WITHOUT except the optional BJ 12.12 / Saravali 21.7 Ashraya-suppression (OPEN-B1), which is modelled as a named precedence override.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| MAALA.P0 | missing | both | INPUT_MISSING |
| MAALA.P1 | fewer than required distinct kendras | both | NOT_FORMED |
| MAALA.P2 | other group in kendra (exclusive) | both | NOT_FORMED |
| MAALA.P3 | else | both | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | distinct kendras | Lagna Aries; Jupiter, Venus, Mercury all at 5–15 Aries; Moon (waxing) at 100 Cancer; Sun 330, Mars 300, Saturn 60 | benefic kendras {1,4}=2 → fail (old code counted 3 planets) | NOT_FORMED P1 | same |
| T2 | waning Moon flips group | Lagna Aries; Jupiter 5 Aries, Venus 95 Cancer, Moon 185 Libra with Sun 300 (elong 245 → waning, malefic); Mercury 320 Aquarius with Sun → malefic; Mars 60, Saturn 150 | benefic kendras {1,4}; Moon (malefic) in Libra kendra → fail | NOT_FORMED P1 | same |
| T3 | scheme static | T2 with benefic_scheme=static | Moon benefic → {1,4,7}, malefics none in kendra (Sun Aquarius 11, Mars Gemini 3, Saturn Virgo 6, Mercury benefic in 11) | FORMED P3 | same |
| T4 | 0°/360 | Lagna 359.99 Pisces vs 0.0 Aries changes every H() | SIGN boundary closed-lower | recompute | same |
| T5 | states ignored | all combust/retro | no node | unchanged | same |
| T-MISS | missing input | Venus missing | P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RESOLVED (T0, red-team B-1): three kendras (BPHS 35 "kendratraya"); BJ 12.2 "kendraiḥ" is the alternate.
- RESOLVED (T2): exclusive default kept.
- RESOLVED (T0/T1): paksha rule 0 ≤ e < 180 (P3).
- Qualifier sweep (audit_B Task 3): no text in BPHS 35/36, BJ 12, Saravali 21, JP 7, PD 6, HS 19, Raman 71–107 attaches retrograde, combustion, debilitation, strength, degree, aspect, nakshatra/pada or dasha conditions to any Nabhasa yoga or Subha; none are modelled and tests pin that planetary_states are ignored. Results operate in all dashas (BPHS 35.50; Saravali 21.20).
