# lagnadhi yoga  (batch A)
- **Status:** DEFINED (T0); ALT readings T0
- **Engine method / dispatch (audit):** _check_lagnadhi (audit_A row 18)
- **Primitives used:** SIGN, HOUSE_FROM, IS_BENEFIC, IS_MALEFIC, JOINED, GRAHA_ASPECTS (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | occupancy tests (P8) | INPUT_MISSING |
| lon_rahu, lon_ketu | malefic conjunction/aspect | treated per G-PRIM-6 (nodes cast no aspect); conjunction needs lon → INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| lagnadhi_mode | "bphs": benefics in 7 and 8 from Lagna | "jp": benefics in 6/7/8, unafflicted, AND 4th free of malefics (JP 7.114); "raman_678": 6/7/8 without 4th test | audit_A row 18; progress_A_pass1 — T0/T2 |
| lagnadhi_require_all_houses | FALSE (any benefic in the set) | TRUE (each listed house holds a benefic) | resolved T1 (collective plural); red-team A-7 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Benefics in 7th and 8th from Lagna | T0 | BPHS 36.37 (audit_A row 18) |
| 2 | free of malefic conjunction or aspect | T0 | BPHS 36.37 |
| 3 | ALT 6/7/8 + 4th free of malefics | T0 | JP 7.114-115 (progress_A_pass1) |
| 4 | ALT 6/7/8 | T2 | Raman-style (audit_A row 18) |

## 4. Pseudocode

```
FUNCTION EVALUATE_LAGNADHI(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "LAGNADHI.P0") END IF
    IF config.lagnadhi_mode = "bphs" THEN SET houses TO [7, 8] ELSE SET houses TO [6, 7, 8] END IF
    SET members TO ALL p IN SEVEN_GRAHAS WITH IS_BENEFIC(p) AND H(p) IN houses
    IF COUNT(members) = 0 THEN RETURN RESULT("NOT_FORMED", FALSE, "no benefic", "LAGNADHI.P1") END IF
    IF config.lagnadhi_require_all_houses AND NOT (EVERY h IN houses HAS SOME m IN members WITH H(m) = h) THEN RETURN RESULT("NOT_FORMED", FALSE, "house unfilled", "LAGNADHI.P2") END IF
    IF config.lagnadhi_mode IN ["bphs", "jp"] THEN
        SET afflicted TO EXISTS m IN members, q WITH IS_MALEFIC(q) AND (JOINED(m, q) OR GRAHA_ASPECTS(q, m))
        IF afflicted THEN RETURN RESULT("NOT_FORMED", FALSE, "benefic joined/aspected by malefic", "LAGNADHI.P3") END IF
    END IF
    IF config.lagnadhi_mode = "jp" AND EXISTS q WITH IS_MALEFIC(q) AND H(q) = 4 THEN RETURN RESULT("NOT_FORMED", FALSE, "malefic in 4th", "LAGNADHI.P4") END IF
    RETURN RESULT("FORMED", TRUE, members, "LAGNADHI.P5")
END FUNCTION
# Affliction tests are FORMATION conditions in the verse ("free of"), so they run in both modes. WITH = WITHOUT.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| LAGNADHI.P0 | missing | both | INPUT_MISSING |
| LAGNADHI.P1 | no benefic in houses | both | NOT_FORMED |
| LAGNADHI.P2 | require_all and a house empty | both | NOT_FORMED |
| LAGNADHI.P3 | benefic joined/aspected by malefic | both | NOT_FORMED |
| LAGNADHI.P4 | jp mode AND malefic in 4th | both | NOT_FORMED |
| LAGNADHI.P5 | else | both | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | 0°/360 | Lagna 180.0 Libra; Jupiter 0.0 Aries (7th); Saturn 300 Aquarius; others non-afflicting | Saturn special 3rd aspect: HOUSE_FROM(10,0)=3 → aspects Aries → Jupiter afflicted | NOT_FORMED P3 | same |
| T2 | clean | Lagna 180; Jupiter 0.0 Aries (7th); Venus 225 Scorpio (8th); Sun 245, Mars 250, Saturn 255, Mercury 260 (all Sagittarius); Moon 80 Gemini (elong 195 → waning, malefic) | Sag aspects: Sun/Mercury/Saturn-7th Gemini, Saturn 3rd Aquarius,10th Virgo, Mars 4th Pisces,8th Cancer; Moon in Gemini aspects Sag. None hits Aries/Scorpio; no malefic joined J or V | FORMED P5 members {Jupiter, Venus} | same |
| T3 | cusp | Lagna 179.9999 Virgo; Jupiter 0.0 Aries | Lagna sign 5 → Aries is 8th → in houses | depends on affliction; formation candidate | same |
| T4 | jp mode 4th | T2 + Mars in Capricorn (4th) with lagnadhi_mode=jp | malefic in 4th | NOT_FORMED P4 | same |
| T-MISS | missing input | lagna_lon missing | P8 → LAGNADHI.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RESOLVED (T1): any benefic in the house set suffices (plural "śubhaiḥ" collective; Raman). Option lagnadhi_require_all_houses.
- RESOLVED (T1): nodes cast no aspect (P4.1).
- RESOLVED (T0): BPHS 26.2-5 full aspects (P4.1).
- No retrograde, combustion, degree/orb, nakshatra/pada or avastha qualifier is stated for this yoga in any text read (audit qualifier sweep); such nodes are deliberately absent and tests pin that they are ignored.
