# tripadargala  (batch C)
- **Status:** NO SOURCE (T3 threshold on T2 base)
- **Engine method / dispatch (audit):** argala family (audit_C §24–28); unblocked by Rangacharya Lesson 3 / Argala Application 1
- **Primitives used:** P11 YOGADA/ARGALA, P4.2 rashi drishti, P3, P6 EXALTED (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon, all 9 longitudes | formation | INPUT_MISSING |
| d9_lagna, d3_lagna | AP-5/AP-6 | INPUT_MISSING if yogada_min_order ≥ 5 |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| yogada_min_order | 4 (Moon-sign lord aspecting Moon and Lagna; texts' "Yogada") | 1..6 | Rangacharya AP list — T2 |
| argala_strength_concession | FALSE | TRUE (weaker virodha planets do not obstruct) | Rangacharya rule 1 concession — T2 |
| judge_reverse_from_even | TRUE | FALSE | Rangacharya "Reckoning principles" 2 — T2 |
| yogada_occupation_counts | FALSE | TRUE (planet occupying the Lagna counts as aspecting it, as in Rangacharya chart 4) | P4.2 / JUS: occupation is not drishti — T4 resolved to FALSE |
| allow_unsourced_rules | FALSE | TRUE (evaluate engine threshold, T3) | threshold has no source |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Aspecting-planet orders AP-1..6; Yogada = AP-4/AP-5 | T2 | Rangacharya, Argala Application 1 §V (yoga_sources/rangacharya_yogada) |
| 2 | Primary argala 2/4/11, virodha 12/10/3 | T0/T2 | JUS 1.1.5-6 via Rangacharya |
| 3 | 3rd with >2 malefics unobstructed | T2 | Rangacharya §IV.2 |
| 4 | 5th/9th benefic-only, exalted malefic allowed | T2 | Rangacharya §IV.3 |
| 5 | Nodes in argala signs do not count | T2 | Rangacharya N.B.1 |
| 6 | Rahu with AP destroys; Ketu reverses | T2 | Rangacharya demerit 1; JUS 1.1.9 "viparītaṁ ketoḥ" |
| 7 | Family threshold: engine: Yogada in fixed sign, 2 argala signs | T3 | engine |

## 4. Pseudocode

```
FUNCTION EVALUATE_TRIPADARGALA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY lon_p MISSING FOR p IN SEVEN_GRAHAS + NODES THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "TRIPADARGALA.MISSING") END IF
    IF config.yogada_min_order >= 5 AND (NOT PRESENT(d9_lagna) OR NOT PRESENT(d3_lagna)) THEN RETURN RESULT("INPUT_MISSING", FALSE, "D9/D3 lagna", "TRIPADARGALA.MISSING") END IF
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "family threshold unsourced", "TRIPADARGALA.P0") END IF
    SET aps TO [ (p, AP_ORDER(p)) FOR p IN SEVEN_GRAHAS WHERE AP_ORDER(p) >= config.yogada_min_order ]   # P11; AP_ORDER uses Jaimini rashi drishti (P4.2)
    IF aps IS EMPTY THEN RETURN RESULT("NOT_FORMED", FALSE, "no aspecting planet of required order", "TRIPADARGALA.N0") END IF
    SET best TO NONE
    FOR EACH (ap, order) IN aps DO
        FOR EACH dir IN ["forward"] + (["reverse"] IF SIGN(lon_ap) IS EVEN-NUMBERED SIGN (Taurus, Cancer, ...) ELSE []) DO
            SET hits TO []
            FOR EACH (a, v) IN [(2, 12), (4, 10), (11, 3)] DO          # primary argala / virodha (JUS 1.1.5-6; Rangacharya)
                SET ga TO GRAHAS_IN(COUNT_FROM(ap, a, dir)) EXCLUDING NODES
                SET gv TO GRAHAS_IN(COUNT_FROM(ap, v, dir)) EXCLUDING NODES
                IF ga NOT EMPTY AND (gv EMPTY OR COUNT(gv) < COUNT(ga) OR (config.argala_strength_concession AND WEAKER(gv, ga))) THEN APPEND a TO hits END IF
            END FOR
            SET g3 TO GRAHAS_IN(COUNT_FROM(ap, 3, dir)) EXCLUDING NODES
            IF COUNT(MALEFICS IN g3) > 2 THEN APPEND 3 TO hits END IF           # nirabhasa (Rangacharya rule 2)
            FOR EACH (a, v) IN [(5, 9), (9, 5)] DO                               # secondary, benefic-only (rule 3)
                SET ga TO GRAHAS_IN(COUNT_FROM(ap, a, dir)) EXCLUDING NODES
                IF ga NOT EMPTY AND ALL x IN ga WITH (IS_BENEFIC(x) OR EXALTED(x)) AND GRAHAS_IN(COUNT_FROM(ap, v, dir)) EXCLUDING NODES IS EMPTY THEN APPEND a TO hits END IF
            END FOR
            SET q TO COUNT(hits ∩ [2,4,11]) >= 2 AND SIGN(lon_ap) IN FIXED
            IF q THEN SET best TO (ap, order, dir, hits) END IF
        END FOR
    END FOR
    IF best IS NONE THEN RETURN RESULT("NOT_FORMED", FALSE, "no qualifying argala", "TRIPADARGALA.N1") END IF
    IF mode = "WITH" AND JOINED(best.ap, Rahu) THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "Rahu with Yogada destroys (Rangacharya demerit 1)", "TRIPADARGALA.C1") END IF
    IF mode = "WITH" AND JOINED(best.ap, Ketu) THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "Ketu with Yogada: viparitam ketoh (JUS 1.1.9)", "TRIPADARGALA.C2") END IF
    RETURN RESULT("FORMED", TRUE, best, "TRIPADARGALA.F")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| TRIPADARGALA.P0 | allow_unsourced_rules FALSE | both | NOT_EVALUABLE_NO_SOURCE |
| TRIPADARGALA.MISSING | any input missing | both | INPUT_MISSING |
| TRIPADARGALA.N0 | no planet of order ≥ min | both | NOT_FORMED |
| TRIPADARGALA.N1 | no direction/AP satisfies the threshold | both | NOT_FORMED |
| TRIPADARGALA.C1 | formed; Rahu joined to AP | WITH | FORMED_CANCELLED |
| TRIPADARGALA.C2 | formed; Ketu joined to AP | WITH | FORMED_CANCELLED |
| TRIPADARGALA.F | formed (WITHOUT: always when threshold met) | both | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | construct | Lagna Aries 10.0; Moon Capricorn 280.0 (lord Saturn); Saturn Scorpio 215.0; Jupiter Sagittarius 250.0; Venus Pisces 340.0; Libra, Cancer, Taurus, Virgo empty; Rahu Gemini 70.0, Ketu Sagittarius 250.0 (node — excluded from argala counts) | Saturn (fixed sign) aspects Capricorn and Aries (movable, non-adjacent) → AP-4 Yogada. Forward: 2nd = Sagittarius holds Jupiter (Ketu excluded), 12th Libra empty → hit 2; 5th Pisces holds benefic Venus, 9th Cancer empty → hit 5 | subhargala FORMED; padargala FORMED; ardha/tripad/poorna: P0 (allow FALSE) | same (Saturn not joined to Rahu/Ketu) |
| T2 | virodha block | AP Mars in Aries; Jupiter in Taurus (2nd), Venus+Mercury in Pisces (12th) | 2nd: ga=1, gv=2 → blocked; no other hits | NOT_FORMED (N1) | NOT_FORMED |
| T3 | Rahu poison | as T1 plus Rahu in Scorpio with Saturn | formed in WITHOUT; WITH → C1 | FORMED | FORMED_CANCELLED |
| T4 | nodes only | AP Venus; only Rahu in 2nd from Venus | nodes excluded → no hit | NOT_FORMED | NOT_FORMED |
| T5 | 0° boundary | AP at 30.0 (Taurus 0°, even sign) → reverse count also judged | SIGN(30.0)=1 even → both directions tried | per chart | per chart |
| T-MISS | missing | Ketu missing | P8 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Tier T2 throughout (modern author interpreting JUS 1.1.5-9 and 1.3.22-23); no Arsha verse names the argala yoga family.
- Rangacharya chart 4 treats a planet occupying the Lagna as aspecting it; P4.2 says occupation is not aspect — option yogada_occupation_counts (default FALSE, T4 → textually closest JUS: FALSE).
- Family threshold (dual/fixed/movable, count) is engine-only — NO SOURCE; evaluated only with allow_unsourced_rules.
