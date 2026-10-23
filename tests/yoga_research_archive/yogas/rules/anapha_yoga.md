# anapha yoga  (batch A)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_sunapha/_check_anapha/_check_durudhara (deduped, audit_A 0016)
- **Primitives used:** PRESENT, SIGN, HOUSE_FROM, NON_SUN, SEVEN_GRAHAS, NODES, MOON_WAXING, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon_moon | formation | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | occupancy tests (P8) | INPUT_MISSING |
| lon_sun | MOON_WAXING (grade only) | formation unaffected; grade reported FULL with flag SUN_MISSING_GRADE_UNVERIFIED |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| include_nodes | FALSE | TRUE (count Rahu/Ketu) | Raman excludes nodes (audit_A row 3) — T2 |
| waning_moon_weakens | TRUE (report grade) | FALSE | Hora Sara 19.7 (audit_A source table) — T0 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Non-Sun planet(s) in house(s) [12] from Moon | T0 | BPHS 37.7-10; PD 6.5; Saravali 13.1; HS 19.1 (audit_A row 3) |
| 2 | Sun excluded | T0 | BPHS 37.7-10; Saravali 13.1; HS 19.1 (audit_A) |
| 3 | Nodes excluded by default | T2 | Raman 300 (audit_A row 3) |
| 4 | Waning Moon weakens (grade, not cancellation) | T0 | Hora Sara 19.7 (audit_A) |
| 5 | 0.0° longitude is present | T0 (defect fix) | audit_A Systemic 1 |

## 4. Pseudocode

```
FUNCTION EVALUATE_ANAPHA(chart, config, mode)
    IF NOT PRESENT(lon_moon) THEN RETURN RESULT("INPUT_MISSING", FALSE, "lon_moon", "ANAPHA.P0") END IF
    IF ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "ANAPHA.P0b") END IF
    SET occupied_2 TO EXISTS p IN SEVEN_GRAHAS WITH NON_SUN(p) AND p <> Moon AND HOUSE_FROM(SIGN(lon_moon), SIGN(lon_p)) = 2
    SET occupied_12 TO EXISTS p IN SEVEN_GRAHAS WITH NON_SUN(p) AND p <> Moon AND HOUSE_FROM(SIGN(lon_moon), SIGN(lon_p)) = 12
    IF config.include_nodes = TRUE THEN
        SET occupied_2 TO occupied_2 OR node_in_house_2_from_moon
        SET occupied_12 TO occupied_12 OR node_in_house_12_from_moon
    END IF
    IF occupied_12 AND NOT occupied_2 THEN
        IF config.waning_moon_weakens = TRUE AND PRESENT(lon_sun) AND NOT MOON_WAXING(chart, config) THEN
            RETURN RESULT("FORMED", TRUE, grade = "WEAKENED_WANING_MOON", "ANAPHA.P1")
        ELSE
            RETURN RESULT("FORMED", TRUE, grade = "FULL", "ANAPHA.P2")
        END IF
    ELSE
        RETURN RESULT("NOT_FORMED", FALSE, occupancy_2_12, "ANAPHA.P3")
    END IF
END FUNCTION
# No cancellation node exists in the cited texts; WITH and WITHOUT modes are identical.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| ANAPHA.P0/P0b | Moon or any graha missing | both | INPUT_MISSING |
| ANAPHA.P1 | pattern holds AND Moon waning | both | FORMED, grade WEAKENED_WANING_MOON |
| ANAPHA.P2 | pattern holds AND (Moon waxing OR option off OR Sun missing) | both | FORMED, grade FULL |
| ANAPHA.P3 | pattern fails | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | 0°/360 boundary | Moon 359.9 (Pisces); Mars 0.0 (Aries); others in houses 4–10 from Moon; Sun 200 | SIGN(359.9)=11, SIGN(0.0)=0 → HOUSE_FROM(11,0)=2 → occupied_2=T; Mars 0.0 PRESENT (not missing) | NOT_FORMED | NOT_FORMED |
| T2 | sign cusp | Moon 29.999 Aries; Venus 30.0 (Taurus); others houses 4–10; Sun 300 | SIGN(29.999)=0, SIGN(30.0)=1 → Venus house 2 from Moon → occupied_2=T | NOT_FORMED | NOT_FORMED |
| T3 | 12th only | Moon 45 (Taurus); Saturn 10 (Aries); others 4–10 from Moon | HOUSE_FROM(1,0)=12 → occupied_12=T, occupied_2=F | FORMED | FORMED |
| T4 | Sun excluded | Moon 45 (Taurus); Sun 75 (Gemini) only planet adjacent; others 4–10 | Sun in 2nd but NON_SUN fails → occupied_2=F | NOT_FORMED | NOT_FORMED |
| T5 | node excluded | Moon 45; Rahu 75 only in 2nd; include_nodes=FALSE | occupied_2=F | NOT_FORMED | NOT_FORMED |
| T6 | waning grade | Moon 45, Sun 100 (elong 305 → waning); Mars 75; Saturn 15 | MOON_WAXING: e=NORM(45−100)=305 >180 → FALSE → grade WEAKENED if formed | grade WEAKENED where FORMED | same |
| T7 | retrograde/combust ignored | as T1 but Mars retrograde and combust | no retrograde/combust node → identical to T1 | NOT_FORMED | NOT_FORMED |
| T8 | missing input | lon_moon missing | P0 | INPUT_MISSING | INPUT_MISSING |
| T9 | missing other graha | Saturn missing | P0b (not treated as absent) | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Sunapha/Anapha exclusivity: whether Sunapha requires the 12th to be EMPTY (else Durudhara) is implied by the three-way BPHS 37.7-10 split; T1. Engine reports Durudhara separately — confirm whether Sunapha/Anapha should also fire when Durudhara fires (default here: NO, mutually exclusive).
- Waning-Moon threshold = G-PRIM-3.
- No retrograde, combustion, degree/orb, nakshatra/pada or avastha qualifier is stated for this yoga in any text read (audit qualifier sweep); such nodes are deliberately absent and tests pin that they are ignored.
