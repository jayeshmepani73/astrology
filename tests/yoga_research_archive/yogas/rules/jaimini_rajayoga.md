# jaimini rajayoga  (batch C)
- **Status:** DEFINED (T0 — JUS 1.3.24); production input wiring defect G1
- **Engine method / dispatch (audit):** _check_jaimini_rajayoga (C11, C14)
- **Primitives used:** RASHI_DRISHTI (P4.2), AL/HL/GL (P7) (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs, lordship | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | lordship / placement | INPUT_MISSING |
| special_lagnas: Hora Lagna, Ghatika Lagna ("Ghati"/"Ghatika" both accepted) | formation | INPUT_MISSING (audit_C G1: main.py did not pass them) |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| jaimini_ry_mode | "any" | "all" | resolved T1 |
| jaimini_occupation_counts | FALSE | TRUE (not in text) | audit_C §16 — no source |
| karaka_scheme | 7 | 8 ("kechit"), 7_rahu_on_tie | BPHS 32.1-2 "saptaiva" (par3140 l.67-70); 32.16 MK = PK — T0 (q30 M7) |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | One graha aspecting (rashi drishti) Lagna, HL and GL | T0 | JUS 1.3.24 (audit_C §16) |
| 2 | ALT any of the three | T0 (translation) | BPHS 39.12 Santhanam |
| 3 | occupation is not aspect | T0 | audit_C §16 |
| 4 | rashi drishti table | T0 | JS 1.1 (audit_F row 34) |

## 4. Pseudocode

```
FUNCTION EVALUATE_JAIMINI_RY(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR NOT PRESENT(HL) OR NOT PRESENT(GL) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "JRY.P0") END IF
    SET targets TO [SIGN(lagna_lon), SIGN(HL), SIGN(GL)]
    FOR EACH p IN SEVEN_GRAHAS WITH PRESENT(lon_p)
        SET cover TO COUNT(t IN targets WITH RASHI_ASPECTS(SIGN(lon_p), t) OR (config.jaimini_occupation_counts AND SIGN(lon_p) = t))
        IF config.jaimini_ry_mode = "all" AND cover = 3 THEN RETURN RESULT("FORMED", TRUE, p, "JRY.P1") END IF
        IF config.jaimini_ry_mode = "any" AND cover >= 1 THEN RETURN RESULT("FORMED", TRUE, p, "JRY.P2") END IF
    END FOR
    RETURN RESULT("NOT_FORMED", FALSE, "", "JRY.P3")
END FUNCTION
# Note: if two targets share a sign, one aspect covers both (T1, literal). No karaka-pair fallback (removed, audit_C).
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| JRY.P0 | HL/GL/Lagna missing | both | INPUT_MISSING |
| JRY.P1 | all mode, one graha aspects all three | both | FORMED |
| JRY.P2 | any mode | both | FORMED |
| JRY.P3 | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | construct | Lagna Taurus, HL Leo, GL Scorpio; Jupiter in Aries (movable aspects fixed except adjacent Taurus)  | Aries aspects Leo, Scorpio, Aquarius — not Taurus → cover 2 | NOT_FORMED (all) | same |
| T2 | construct pass | Lagna Leo, HL Scorpio, GL Aquarius; Mars in Aries | Aries → Leo, Scorpio, Aquarius → 3 | FORMED P1 | same |
| T3 | occupation | planet in Lagna sign, option FALSE | no self-aspect | not counted | same |
| T4 | production defect | special_lagnas absent | P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RESOLVED (T1): "any" pair default (each JUS pair is an independent sutra); "all" option.
- Qualifier sweep (audit_C "Qualifiers asked for"): no verse fetched for these yogas (BPHS 34/36/39/40, PD 6.57 & 7.26-30, JP 7.13 & 7.156, JUS 1.3.24/31-36, Raman) states retrograde, combustion, orb, nakshatra/pada, avastha or shadbala thresholds; none modelled. Only qualifiers found: PD 7.28 (strength+), BPHS 34.15 (dual evil lordship), UK 4.22 (no link with other lords).
