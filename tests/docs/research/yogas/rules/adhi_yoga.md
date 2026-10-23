# adhi yoga  (batch A)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_adhi_yoga (audit_A row 1)
- **Primitives used:** PRESENT, SIGN, HOUSE_FROM, IS_BENEFIC, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon_moon | formation | INPUT_MISSING |
| lon_mercury | formation | INPUT_MISSING |
| lon_jupiter | formation | INPUT_MISSING |
| lon_venus | formation | INPUT_MISSING |
| lagna_lon | house refs | INPUT_MISSING |
| lon_sun | MOON_WAXING/MERCURY association via IS_BENEFIC | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| adhi_reference | "moon" | "moon_or_lagna" (HS 19.1) | audit_A source table — T0 alt |
| adhi_min_benefics | 1 (grade by count 1/2/3) | 3 (all benefics required) | BPHS 37.5 grades by strength; Raman 1/2/3 grade (audit_A row 1) — T2 |
| benefic_scheme | "bphs_3_11" | "static","garga_bj12_2" | primitives P3 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Benefics in 6/7/8 from Moon | T0 | BPHS 37.5 (audit_A row 1); JP 7.113 = BPHS (progress_A_pass1) |
| 2 | Strength grades result (Raja/Mantri/Senapati) | T0 | BPHS 37.5 |
| 3 | ALT: one benefic suffices; grade by count | T2 | Raman (audit_A row 1) |
| 4 | ALT: from Moon or Lagna | T0 | Hora Sara 19.1 (audit_A) |
| 5 | benefic definition | T0 | BPHS 3.11 (primitives P3) |

## 4. Pseudocode

```
FUNCTION EVALUATE_ADHI(chart, config, mode)
    IF NOT PRESENT(lon_moon) THEN RETURN RESULT("INPUT_MISSING", FALSE, "lon_moon", "ADHI.P0") END IF
    IF ANY p IN [Mercury, Jupiter, Venus, Sun] WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "ADHI.P0b") END IF
    SET refs TO [SIGN(lon_moon)]
    IF config.adhi_reference = "moon_or_lagna" THEN APPEND SIGN(lagna_lon) TO refs END IF
    SET best TO EMPTY
    FOR EACH r IN refs
        SET members TO ALL p IN [Mercury, Jupiter, Venus, Moon] WITH p <> reference_body(r) AND IS_BENEFIC(p, chart, config) AND HOUSE_FROM(r, SIGN(lon_p)) IN [6, 7, 8]
        IF COUNT(members) > COUNT(best) THEN SET best TO members END IF
    END FOR
    IF COUNT(best) >= config.adhi_min_benefics AND COUNT(best) >= 1 THEN
        IF COUNT(best) >= 3 THEN RETURN RESULT("FORMED", TRUE, (best, grade = 3), "ADHI.P1")
        ELSE IF COUNT(best) = 2 THEN RETURN RESULT("FORMED", TRUE, (best, grade = 2), "ADHI.P2")
        ELSE RETURN RESULT("FORMED", TRUE, (best, grade = 1), "ADHI.P3")
        END IF
    ELSE
        RETURN RESULT("NOT_FORMED", FALSE, best, "ADHI.P4")
    END IF
END FUNCTION
# Moon can be a member only when reference is Lagna (a body is never in a house from itself in this test).
# No cancellation verse: WITH = WITHOUT. DB "reduced if weak" boilerplate has no source (audit_B decision 8).
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| ADHI.P0/P0b | missing | both | INPUT_MISSING |
| ADHI.P1 | ≥3 benefics in 6/7/8 | both | FORMED grade 3 |
| ADHI.P2 | 2 | both | FORMED grade 2 |
| ADHI.P3 | 1 (and min=1) | both | FORMED grade 1 |
| ADHI.P4 | count < min | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | 0°/360 | Moon 180.0 Libra; Jupiter 0.0 Aries (7th); Venus 359.99 Pisces (6th); Mercury 150 Virgo (12th); Sun 160 | J 7th, V 6th; Mercury not in 6–8 → 2 | FORMED P2 | FORMED P2 |
| T2 | cusp | Moon 180.0; Jupiter 29.9999 Aries; Venus 30.0 Taurus (8th); Mercury 330 Pisces (6th); Sun 335 (Mercury joined Sun → malefic) | J 7, V 8, Mercury malefic by association → 2 | FORMED P2 | same |
| T3 | Mercury association off | T2 with benefic_scheme=static | Mercury benefic → 3 | FORMED P1 | same |
| T4 | min alt | T1 with adhi_min_benefics=3 | 2<3 | NOT_FORMED P4 | same |
| T5 | combust/retro ignored | T1 with Jupiter retrograde & combust | no node | FORMED P2 | same |
| T-MISS | missing input | lon_moon missing | P8 → ADHI.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- "strength grades the result" (BPHS 37.5) is not defined numerically; grade here = count (Raman, T2).
- HS 19.1 Lagna reference is an alternate.
- No retrograde, combustion, degree/orb, nakshatra/pada or avastha qualifier is stated for this yoga in any text read (audit qualifier sweep); such nodes are deliberately absent and tests pin that they are ignored.
