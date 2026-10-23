# Khallasara Yoga  (batch F)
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
| khallasara_mode | "tys" | "jirna" | T0 both |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Moon unconnected, lords in ithasala | T0 | TYS 6.27 (Balabhadra default) |
| 2 | Lords without ithasala | T0 | Jirnatajika (ALT) |
| 3 | Ithasala orb = faster planet's own orb | T1 (interpretation) | TN comm. 2.5-6 (l.2952); HR 3.3, 3.4 (q12b); not stated as a verse rule |
| 4 | Alternative evidence: TYS 6.20-22 Venus-Jupiter example presupposes ithasala at an 8° gap | T1 | HR quoting TYS 6.20-22 (q12b) — supports either_own |

## 4. Pseudocode

```
FUNCTION EVALUATE_KHALL(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KHALL.MISSING") END IF
    L = LORD(1); K = LORD(config.karya_house)                    # G1 significators (audit_F)
    IF L = K THEN RETURN RESULT("NOT_EVALUABLE", FALSE, "L = K", "KHALL.NE") END IF
    f, s = SWIFTER(L,K), the other                                # P9; tie → NOT_EVALUABLE
    IF Moon IN [L,K] THEN RETURN RESULT("NOT_EVALUABLE", FALSE, "Moon is a significator (ST 2.36)", "KHALL.NE") END IF
    m = NOT T_ASPECT(Moon,L) AND NOT T_ASPECT(Moon,K)
    lk = ITHASALA(f,s)
    IF m AND (lk IF config.khallasara_mode = "tys" ELSE NOT lk) THEN RETURN RESULT("FORMED", TRUE, NONE, "KHALL.F") END IF   # TYS 6.27; ALT Jirnatajika
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KHALL.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| KHALL.MISSING | any required input missing | both | INPUT_MISSING |
| KHALL.NE | L = K, speed tie or Moon significator | both | NOT_EVALUABLE |
| KHALL.F | conditions | both | FORMED |
| KHALL.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Ithasala T2 (Ma Ar, Su Le); Mo in Ta (2nd from Ar; Leo→Ta = 10 → aspect) | Moon aspects Sun → N | NOT_FORMED | NOT_FORMED |
| T2 | formed | Ma 15 Ar, Su 10 Le; Mo in Vi (Ar→Vi count 6, Le→Vi count 2: no aspect) | m true, lk true | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → KHALL.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT.
