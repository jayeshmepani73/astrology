# Ithasala Yoga  (batch F)
- **Status:** DEFINED (T0; orb T1)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P9, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| speed_deg_per_day per graha | SWIFTER (P9) | mean order used, RESULT flagged UNVERIFIED |
| karya house (default 10) | K | default 10 |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| tajika_orb_mode | "swifter_own", inclusive — the faster planet's own orb | "either_own" (max of the two orbs; TYS 6.20-22 example), "slower_own" (TBh 4.13 per red-team; not verified in library), "moiety" (modern, T3), "tilaka12" | Interp. (T1): no typed Tajika e-text settles it (q30 M6) |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Applying swifter within orb, sign aspect | T0 | ST; Tajikalamkara (HR 3.3) |
| 2 | Perfected ≤ 0°30′ | T0 | TYS 6.7 |
| 3 | Swifter retrograde → none | T0 | HR 3.3 (tradition) |
| 4 | <1° past still ithasala | T2 | ancient commentator on TBh 4.10 |
| 5 | Cross-sign future | T0 | Vamana (HR quote) |
| 6 | Strength, days | T0 | HR 3.3; TYS 6.35 |
| 7 | Orb owner | T2 | q12b |
| 8 | Ithasala orb = faster planet's own orb | T1 (interpretation) | TN comm. 2.5-6 (l.2952); HR 3.3, 3.4 (q12b); not stated as a verse rule |
| 9 | Alternative evidence: TYS 6.20-22 Venus-Jupiter example presupposes ithasala at an 8° gap | T1 | HR quoting TYS 6.20-22 (q12b) — supports either_own |

## 4. Pseudocode

```
FUNCTION EVALUATE_ITHA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "ITHA.MISSING") END IF
    L = LORD(1); K = LORD(config.karya_house)                    # G1 significators (audit_F)
    IF L = K THEN RETURN RESULT("NOT_EVALUABLE", FALSE, "L = K", "ITHA.NE") END IF
    f, s = SWIFTER(L,K), the other                                # P9; tie → NOT_EVALUABLE
    IF NOT T_ASPECT(f,s) AND NOT boundary case THEN RETURN RESULT("NOT_FORMED", FALSE, "no sign aspect", "ITHA.N0") END IF
    IF RETRO(f) THEN RETURN RESULT("NOT_FORMED", FALSE, "swifter retrograde", "ITHA.N1") END IF        # HR 3.3
    d = DEG(s) - DEG(f)
    IF T_ASPECT AND 0 <= d <= 0.5 THEN RETURN RESULT("FORMED", TRUE, ["perfected", STRENGTH], "ITHA.F1") END IF   # TYS 6.7
    IF T_ASPECT AND 0.5 < d <= ORB THEN RETURN RESULT("FORMED", TRUE, ["ongoing", (ORB-d)/ORB*20, d*12 days], "ITHA.F2") END IF
    IF T_ASPECT AND -1 < d < 0 THEN RETURN RESULT("FORMED", TRUE, "within 1° past", "ITHA.F3") END IF         # TBh 4.10 comm.
    IF SIGN(s) = SIGN(f)+1 AND (30 - DEG f) + DEG s <= ORB THEN RETURN RESULT("FORMED", TRUE, "future boundary", "ITHA.F4") END IF   # Vamana
    RETURN RESULT("NOT_FORMED", FALSE, "future beyond orb / separated", "ITHA.N2")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| ITHA.MISSING | any required input missing | both | INPUT_MISSING |
| ITHA.NE | L = K, speed tie | both | NOT_EVALUABLE |
| ITHA.N0 | no aspect, no boundary | both | NOT_FORMED |
| ITHA.N1 | swifter retro | both | NOT_FORMED |
| ITHA.F1 | perfected | both | FORMED |
| ITHA.F2 | ongoing | both | FORMED |
| ITHA.F3 | <1° past | both | FORMED |
| ITHA.F4 | future boundary | both | FORMED |
| ITHA.N2 | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | ongoing | Lagna Sc (L=Mars), K=L10=Sun; Ma 10 Ar (speed 0.6), Su 15 Le (speed 1.0) → f = Sun | f=Sun DEG 15 > s=Mars 10: d = −5 → not applying; separated | NOT_FORMED | NOT_FORMED |
| T2 | ongoing | Lagna Sc; Ma 15 Ar (0.6), Su 10 Le (1.0); Ar→Le count 5 | f=Sun 10, s=Mars 15, d=5 ≤ 15 → strength (15−5)/15×20 = 13.333… | FORMED | FORMED |
| T3 | orb edge inclusive | TYS 6.21: Ve 8, Ju 16 Pisces (same sign), Venus swifter orb 7 | d = 8 > 7 → default N2; either_own (9) → F2 | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → ITHA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT.
