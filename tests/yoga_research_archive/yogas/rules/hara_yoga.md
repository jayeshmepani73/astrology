# hara yoga  (batch A)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_hara_bphs (audit_A row 14, 0008)
- **Primitives used:** LORD_OF_HOUSE, HOUSE_FROM, IS_BENEFIC (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | occupancy tests (P8) | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| hara_require_each_house | TRUE (benefic in each of 4, 9, 8 from L7) | FALSE (any) | BPHS 36.35-36 plural reading T1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Benefics in 4th, 9th and 8th from the 7th lord's sign | T0 | BPHS 36.35-36 (audit_A row 14; audit_C §5–6) |
| 2 | No strength/combust qualifier | T0 (absence) | audit_C §5–6 |

## 4. Pseudocode

```
FUNCTION EVALUATE_HARA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "HARA.P0") END IF
    SET l7 TO LORD_OF_HOUSE(7)
    SET ref TO SIGN(lon_l7)
    SET filled TO SET OF h IN [4, 9, 8] WITH EXISTS b WITH IS_BENEFIC(b) AND HOUSE_FROM(ref, SIGN(lon_b)) = h
    IF config.hara_require_each_house AND COUNT(filled) = 3 THEN RETURN RESULT("FORMED", TRUE, filled, "HARA.P1") END IF
    IF NOT config.hara_require_each_house AND COUNT(filled) >= 1 THEN RETURN RESULT("FORMED", TRUE, filled, "HARA.P2") END IF
    RETURN RESULT("NOT_FORMED", FALSE, filled, "HARA.P3")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| HARA.P0 | missing | both | INPUT_MISSING |
| HARA.P1 | each of 4/9/8 holds a benefic | both | FORMED |
| HARA.P2 | option any | both | FORMED |
| HARA.P3 | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | construct | Lagna Aries → L7 Venus; Venus 180 Libra; Moon 270 Capricorn (4th from Libra, waxing with Sun 200); Jupiter 60 Gemini (9th); Mercury 30 Taurus (8th, Sun not in Taurus) | filled {4,9,8} | FORMED P1 | same |
| T2 | 0°/360 | as T1 but Mercury 0.0 Aries | HOUSE_FROM(6,0)=7 → 8th empty | NOT_FORMED P3 | same |
| T3 | Mercury association | T1 with Mars 40 Taurus | Mercury malefic → 8th empty | NOT_FORMED | same |
| T-MISS | missing input | lagna_lon missing | P8 → HARA.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RESOLVED (T1): any (plural collective).
- Name collision: "hara yoga (specific)" (batch C) is a different, unsourced rule.
- No retrograde, combustion, degree/orb, nakshatra/pada or avastha qualifier is stated for this yoga in any text read (audit qualifier sweep); such nodes are deliberately absent and tests pin that they are ignored.
