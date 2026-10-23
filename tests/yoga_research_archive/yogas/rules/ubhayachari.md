# ubhayachari  (batch A)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_vesi/_check_vasi/_check_ubhayachari (audit_A rows 21–23)
- **Primitives used:** PRESENT, SIGN, HOUSE_FROM, SEVEN_GRAHAS, IS_BENEFIC, OWN/EXALTED, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon_sun | formation | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | occupancy tests (P8) | INPUT_MISSING |
| dignity table | quality detail | dignified = UNKNOWN |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| sun_yoga_min_planets | 1 | 3 (HS 19.9 translator parenthesis "3 or more", unconfirmed in Sanskrit) | audit_A source table — T4 |
| sun_yoga_exclusive | TRUE (Vesi/Vasi exclusive of Ubhayachari) | FALSE | T1 inference from the three-way split in BPHS 38.1-4 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Non-Moon planet in house(s) [2, 12] from Sun | T0 | BPHS 38.1-4; PD 6.8; HS 19.9 (audit_A rows 21–23) |
| 2 | Moon excluded (nodes excluded) | T0 | BPHS 38.1-4; HS 19.9 "Moon excluded" (audit_A) |
| 3 | Quality: benefic → subha, malefic → papa, both → mishra | T0 | JP 7.121-124 (progress_A_pass1) |
| 4 | Planets in own/friend/exalted → "king-like" detail | T0 | JP 7.121-124 (progress_A_pass1) |
| 5 | "3 or more planets" threshold | T4 | HS 19.9 translator note only (audit_A) |

## 4. Pseudocode

```
FUNCTION EVALUATE_UBHAYACHARI(chart, config, mode)
    IF NOT PRESENT(lon_sun) THEN RETURN RESULT("INPUT_MISSING", FALSE, "lon_sun", "UBHAYACHARI.P0") END IF
    IF ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "UBHAYACHARI.P0b") END IF
    SET set_2 TO ALL p IN SEVEN_GRAHAS WITH p NOT IN [Sun, Moon] AND HOUSE_FROM(SIGN(lon_sun), SIGN(lon_p)) = 2
    SET set_12 TO ALL p IN SEVEN_GRAHAS WITH p NOT IN [Sun, Moon] AND HOUSE_FROM(SIGN(lon_sun), SIGN(lon_p)) = 12
    SET occ_2 TO COUNT(set_2) >= config.sun_yoga_min_planets
    SET occ_12 TO COUNT(set_12) >= config.sun_yoga_min_planets
    IF config.sun_yoga_exclusive = FALSE THEN SET pattern TO occ_2 AND occ_12
    ELSE SET pattern TO occ_2 AND occ_12
    END IF
    IF NOT pattern THEN RETURN RESULT("NOT_FORMED", FALSE, counts, "UBHAYACHARI.P3") END IF
    SET members TO set_2 UNION set_12
    IF ALL p IN members WITH IS_BENEFIC(p) THEN SET quality TO "SUBHA"
    ELSE IF ALL p IN members WITH NOT IS_BENEFIC(p) THEN SET quality TO "PAPA"
    ELSE SET quality TO "MISHRA"
    END IF
    SET dignified TO ALL p IN members WITH (OWN(p) OR EXALTED(p) OR FRIEND_SIGN(p))
    IF quality = "SUBHA" THEN RETURN RESULT("FORMED", TRUE, (quality, dignified, members), "UBHAYACHARI.P1")
    ELSE IF quality = "PAPA" THEN RETURN RESULT("FORMED", TRUE, (quality, dignified, members), "UBHAYACHARI.P2")
    ELSE RETURN RESULT("FORMED", TRUE, (quality, dignified, members), "UBHAYACHARI.P2m")
    END IF
END FUNCTION
# No cancellation in BPHS 38 / JP 7.121-124: WITH = WITHOUT.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| UBHAYACHARI.P0/P0b | Sun or a graha missing | both | INPUT_MISSING |
| UBHAYACHARI.P3 | pattern false | both | NOT_FORMED |
| UBHAYACHARI.P1 | pattern AND all members benefic | both | FORMED quality SUBHA |
| UBHAYACHARI.P2 | pattern AND all malefic | both | FORMED quality PAPA |
| UBHAYACHARI.P2m | pattern AND mixed | both | FORMED quality MISHRA |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | 0°/360 | Sun 359.0 Pisces; Mercury 0.0 Aries; Venus 340 Pisces (same sign as Sun, house 1); Moon 330 (ignored) | Mercury HOUSE_FROM(11,0)=2 → set_2={Mercury}; set_12 empty | VESI FORMED (SUBHA if Mercury not joined malefic); VASI NOT; UBHAYACHARI NOT | same |
| T2 | Moon excluded | Sun 100 Cancer; Moon 130 Leo only planet in 2nd | Moon excluded → set_2 empty | all NOT_FORMED | same |
| T3 | cusp | Sun 59.99 Taurus; Mars 60.0 Gemini; Saturn 29.99 Aries | Mars house 2; Saturn house 12 → occ_2 AND occ_12 | UBHAYACHARI FORMED PAPA; VESI/VASI NOT (exclusive) | same |
| T4 | threshold alt | T3 with sun_yoga_min_planets=3 | counts 1,1 <3 | all NOT_FORMED | same |
| T5 | retrograde/combust ignored | T3 with Mars retrograde & combust | no such node | as T3 | as T3 |
| T-MISS | missing input | lon_sun missing | P8 → UBHAYACHARI.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RESOLVED (T0 default): one planet suffices (BPHS 38.1-4 "any planet other than the Moon"); HS 19.9 "3 or more" kept as option, T4.
- RESOLVED (T1): exclusive (default) — BPHS 38.1-4 names Ubhayachari when both sides are occupied.
- RESOLVED (T0): friendship = BPHS 3.55 naisargika table (Santhanam OCR l.1773); engine table identical.
- No retrograde, combustion, degree/orb, nakshatra/pada or avastha qualifier is stated for this yoga in any text read (audit qualifier sweep); such nodes are deliberately absent and tests pin that they are ignored.
