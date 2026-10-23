# Isharafa Yoga  (batch F)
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
| 1 | Swifter ≥1° past slower within orb | T0 | TBh 4.10; TBh 2.10 1° rule |
| 2 | Benefic pair non-destructive (flag) | T0 | Hillaja (HR) |
| 3 | ≥12° good (flag) | T0 | TYS 6.12-13 |
| 4 | Ithasala orb = faster planet's own orb | T1 (interpretation) | TN comm. 2.5-6 (l.2952); HR 3.3, 3.4 (q12b); not stated as a verse rule |
| 5 | Alternative evidence: TYS 6.20-22 Venus-Jupiter example presupposes ithasala at an 8° gap | T1 | HR quoting TYS 6.20-22 (q12b) — supports either_own |

## 4. Pseudocode

```
FUNCTION EVALUATE_ISH(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "ISH.MISSING") END IF
    L = LORD(1); K = LORD(config.karya_house)                    # G1 significators (audit_F)
    IF L = K THEN RETURN RESULT("NOT_EVALUABLE", FALSE, "L = K", "ISH.NE") END IF
    f, s = SWIFTER(L,K), the other                                # P9; tie → NOT_EVALUABLE
    IF NOT T_ASPECT(f,s) THEN RETURN RESULT("NOT_FORMED", FALSE, "no aspect", "ISH.N") END IF
    g = DEG(f) - DEG(s)
    IF g >= 1 AND g <= ORB THEN RETURN RESULT("FORMED", TRUE, [g*20/ORB, benefic_pair_flag, yadava_12_flag], "ISH.F") END IF     # TBh 4.10
    RETURN RESULT("NOT_FORMED", FALSE, g, "ISH.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| ISH.MISSING | any required input missing | both | INPUT_MISSING |
| ISH.NE | L = K, speed tie | both | NOT_EVALUABLE |
| ISH.F | 1 ≤ g ≤ orb | both | FORMED |
| ISH.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Sc; Su 15 Le, Ma 10 Ar | g=5, strength 5×20/15 = 6.666… | FORMED | FORMED |
| T2 | <1° | Su 10.5, Ma 10 | g=0.5 → ithasala F3, not isharafa | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → ISH.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT.
