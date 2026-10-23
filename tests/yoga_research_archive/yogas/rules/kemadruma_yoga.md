# kemadruma yoga  (batch A)
- **Status:** DEFINED (T0) with cancellations (bhanga) T0; engine-only options T1
- **Engine method / dispatch (audit):** _check_kemadruma (audit_A row 17, 0011)
- **Primitives used:** SIGN, HOUSE_FROM, KENDRA, NON_SUN, GRAHA_ASPECTS, JOINED, IS_BENEFIC, IS_MALEFIC, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon_moon | formation | INPUT_MISSING |
| lagna_lon | house refs | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | occupancy tests (P8) | INPUT_MISSING |
| lon_rahu, lon_ketu | only if include_nodes | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| kema_formation | "bphs": no planet (ex-Sun) conj Moon, in 2/12 from Moon, or in kendra from Lagna | "saravali": no 2/12, no kendra-from-Moon planet AND Moon unaspected (Saravali 13.2); "hs": no 2/12, no kendra from Moon (HS 19.8); "jp71": Moon in 1st/7th unaspected by Jupiter (JP 7.71) | audit_A row 17; audit_A_trees — T4 |
| kema_kendra_from_moon_cancels | TRUE in WITH mode | FALSE | PD 6.5 e-text l.427-430 "kathitaH" (own voice, not "some"); BJ 13.3 — T0 |
| kema_moon_in_kendra_cancels | TRUE in WITH mode | FALSE | BJ 13.3 GRETIL l.671 "kendre shItakare … kemadrumo neShyate"; PD 6.5 — T0 |
| kema_jp80_bhanga | TRUE in WITH mode | FALSE | JP 7.80 e-text l.1764-1765 (typed; was T2 via vedicpupil) — T0 |
| include_nodes | FALSE | TRUE | Raman excludes nodes — T2 |
| kema_aspect_on_moon_cancels | FALSE | TRUE | Saravali 13.2 (engine citation, OCR only; not re-verified — T1) |
| kema_aspected_by_all_cancels | FALSE | TRUE | Manasagari 4.13.1 (engine citation, OCR only; not re-verified — T1) |
| kema_all_four_kendras_cancels | FALSE | TRUE | JB 13.14 (engine citation, OCR only; not re-verified — T1) |
| kema_jb_13_15 | FALSE | TRUE | JB 13.15 (engine citation, OCR only; not re-verified — T1) |
| kema_mode | "parashari" | "jaimini" | JU 1.2.119 (engine citation, OCR only; not re-verified — T1) |
| kema_navamsa_kendra | FALSE | TRUE (planets in kendra navamsas cancel) | BJ 13.3 "kechit … na te" (rejected by Varahamihira) — T0 negative |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | No planet (ex-Sun, ex-nodes) in 2nd/12th from Moon | T0 | BPHS 37.11; Saravali 13.2; HS 19.8 (audit_A_trees) |
| 2 | No planet conjunct Moon | T0 | BPHS 37.11-13 |
| 3 | No planet (ex-Sun) in kendra from Lagna | T0 | BPHS 37.11-13 |
| 4 | ALT no planet in kendra from Moon | T0 | PD 6.5; Saravali 13.2; HS 19.8 |
| 5 | ALT Moon unaspected by all planets | T0 | Saravali 13.2 (conjunctive Sanskrit reading) |
| 6 | ALT formation Moon in 1/7 unaspected by Jupiter | T2 | JP 7.71 via vedicpupil |
| 7 | BHANGA-1 Moon or Venus in kendra aspected by Jupiter | T2 | JP 7.80 via vedicpupil |
| 8 | BHANGA-2 Moon with benefics, or between malefics, aspected by Jupiter | T2 | JP 7.80 via vedicpupil |
| 9 | BHANGA-3 planet in kendra from Moon | T0 (alt) | PD 6.5 "some" |
| 10 | BHANGA-4 Moon in kendra from Lagna | no source | audit_A_trees 7 |
| 11 | Bhanga: Moon or planets in kendra (from lagna / Moon) | T0/T2 | PD 6.5 (redteam/A.md A-11) |
| 12 | Moon in kendra or joined by a planet → no Kemadruma | T0 | BJ 13.3 (GRETIL l.670-671), quoted JP l.1772-1774 |
| 13 | Planet in kendra from Moon → no Kemadruma | T0 | PD 6.5 e-text l.429-430 |
| 14 | Jupiter-aspect bhangas | T0 | JP 7.80 e-text l.1764-1765 |

## 4. Pseudocode

```
FUNCTION EVALUATE_KEMADRUMA(chart, config, mode)
    IF NOT PRESENT(lon_moon) OR NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KEMA.P0") END IF
    SET others TO ALL p IN SEVEN_GRAHAS WITH p NOT IN [Moon, Sun]            # nodes added only if include_nodes
    SET occ_2_12 TO EXISTS p IN others WITH HOUSE_FROM(SIGN(lon_moon), SIGN(lon_p)) IN [2, 12]
    SET conj_moon TO EXISTS p IN others WITH SIGN(lon_p) = SIGN(lon_moon)
    SET kendra_lagna TO EXISTS p IN others WITH H(p) IN KENDRA
    SET kendra_moon TO EXISTS p IN others WITH HOUSE_FROM(SIGN(lon_moon), SIGN(lon_p)) IN [4, 7, 10]
    SET moon_aspected TO EXISTS p IN SEVEN_GRAHAS WITH p <> Moon AND GRAHA_ASPECTS(p, Moon)
    # ---- formation (both modes)
    IF config.kema_formation = "bphs" THEN SET formed TO NOT occ_2_12 AND NOT conj_moon AND NOT kendra_lagna
    ELSE IF config.kema_formation = "saravali" THEN SET formed TO NOT occ_2_12 AND NOT kendra_moon AND NOT moon_aspected
    ELSE IF config.kema_formation = "hs" THEN SET formed TO NOT occ_2_12 AND NOT kendra_moon
    ELSE IF config.kema_formation = "jp71" THEN SET formed TO H(Moon) IN [1, 7] AND NOT GRAHA_ASPECTS(Jupiter, Moon)
    ELSE RETURN RESULT("INPUT_MISSING", FALSE, "unknown kema_formation", "KEMA.P0c")
    END IF
    IF NOT formed THEN RETURN RESULT("NOT_FORMED", FALSE, (occ_2_12, conj_moon, kendra_lagna), "KEMA.P1") END IF
    IF mode = "WITHOUT_CANCELLATIONS" THEN RETURN RESULT("FORMED", TRUE, "no bhanga evaluated", "KEMA.P2") END IF
    # ---- cancellations, numbered priority (WITH mode); first firing rule is reported, all firing rules are listed
    SET fired TO EMPTY
    IF config.kema_jp80_bhanga AND ((H(Moon) IN KENDRA AND GRAHA_ASPECTS(Jupiter, Moon)) OR (H(Venus) IN KENDRA AND GRAHA_ASPECTS(Jupiter, Venus))) THEN APPEND "B1_JP7.80a" TO fired END IF
    SET moon_with_benefic TO EXISTS b WITH b <> Moon AND IS_BENEFIC(b) AND JOINED(b, Moon)
    SET moon_hemmed TO EXISTS q1 WITH IS_MALEFIC(q1) AND HOUSE_FROM(SIGN(lon_moon), SIGN(lon_q1)) = 2 AND EXISTS q2 WITH IS_MALEFIC(q2) AND HOUSE_FROM(SIGN(lon_moon), SIGN(lon_q2)) = 12
    IF config.kema_jp80_bhanga AND (moon_with_benefic OR moon_hemmed) AND GRAHA_ASPECTS(Jupiter, Moon) THEN APPEND "B2_JP7.80b" TO fired END IF
    IF config.kema_kendra_from_moon_cancels AND kendra_moon THEN APPEND "B3_PD6.5" TO fired END IF
    IF config.kema_moon_in_kendra_cancels AND H(Moon) IN KENDRA THEN APPEND "B4_BJ13.3_PD6.5" TO fired END IF
    IF COUNT(fired) > 0 THEN RETURN RESULT("FORMED_CANCELLED", FALSE, fired, "KEMA.P3_" + FIRST(fired)) END IF
    RETURN RESULT("FORMED", TRUE, "no bhanga fired", "KEMA.P4")
END FUNCTION
# Note: under kema_formation="bphs", B2 (Moon with benefic) can never fire because conj_moon is already FALSE; B2 hemmed needs 2/12 occupied, also excluded. Recorded, not hidden (chain-consistency note).
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| KEMA.P0/P0c | missing / bad config | both | INPUT_MISSING |
| KEMA.P1 | formation false | both | NOT_FORMED |
| KEMA.P2 | formed | WITHOUT | FORMED |
| KEMA.P3_B1_JP7.80a | formed AND (Moon or Venus in kendra aspected by Jupiter) | WITH | FORMED_CANCELLED |
| KEMA.P3_B2_JP7.80b | formed AND Moon with benefic/hemmed AND Jupiter aspect | WITH | FORMED_CANCELLED |
| KEMA.P3_B3_PD6.5 | formed AND planet in kendra from Moon (default ON in WITH) | WITH | FORMED_CANCELLED |
| KEMA.P3_B4_BJ13.3_PD6.5 | formed AND Moon in kendra (default ON in WITH) | WITH | FORMED_CANCELLED |
| KEMA.P4 | formed, no bhanga | WITH | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | 0° present (old false positive) + bhanga | Lagna 15 Aries; Moon 0.0 Aries; Sun 270 Capricorn (elong 90, waxing); Mars 60 Gemini; Jupiter 120 Leo; Mercury 250, Venus 240 Sagittarius; Saturn 300 Aquarius | Moon PRESENT at 0.0. Taurus/Pisces empty → occ_2_12 F; nothing else in Aries → conj F; kendras Cancer/Libra empty, Capricorn holds only Sun (excluded) → kendra_lagna F → formed. WITH: H(Moon)=1 kendra; Jupiter in Leo 9th aspect HOUSE_FROM(4,0)=9 → aspects Moon → B1 | FORMED P2 | FORMED_CANCELLED P3_B1_JP7.80a |
| T2 | 0°/360 2nd | Moon 359.9 Pisces; Saturn 0.0 Aries | HOUSE_FROM(11,0)=2 → occ_2_12 | NOT_FORMED P1 | NOT_FORMED P1 |
| T3 | Sun excluded | Moon 100 Cancer alone; Sun 130 Leo (2nd); Lagna such that no kendra planet | Sun ignored | FORMED P2 | FORMED P4 if no bhanga |
| T4 | cancellation chain | formed chart where B1 and B3 both true (options on) | fired=[B1,B3], first=B1 | FORMED | FORMED_CANCELLED P3_B1 (lists both) |
| T5 | formation alt | kema_formation=saravali, Moon aspected by Saturn 3rd | moon_aspected TRUE | NOT_FORMED | same |
| T6 | retro/combust | planets retrograde/combust | no node | unchanged | unchanged |
| T-MISS | missing input | lon_moon missing | P8 → KEMA.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RESOLVED (q23; red-team A-10): form if no planet (excl. Sun, nodes) in 2nd/12th from Moon; cancellations C1-C4 default in WITH mode, JP set behind kemadruma_jp.
- RECHECK: JP Vol II (Adh.7) is in the library (yoga_sources/jataka_parijata); tier T2 kept until the verse line is read.
- OVERTURNED by red-team A-11: PD 6.5 sources the kendra cancellation; now default ON in WITH mode (T0; lagna-kendra clause T2 edition note).
- RESOLVED (T1): documented; B2 is reachable only under the alternate formation readings.
- Engine labels these cancellations "non-Arsha, default False"; BJ 13.3 and PD 6.5 state them in their own voice (q30 M4) — code should flip defaults and add WITH/WITHOUT.
