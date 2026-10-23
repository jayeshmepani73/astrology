# Nakta Yoga  (batch F)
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
| 1 | No sign aspect between lords | T0 | ST 2.25 |
| 2 | Swifter mediator aspects both, transfers light | T0 | ST 2.25-27; HR 3.5 commentary (T2 for direction) |
| 3 | Ithasala orb = faster planet's own orb | T1 (interpretation) | TN comm. 2.5-6 (l.2952); HR 3.3, 3.4 (q12b); not stated as a verse rule |
| 4 | Alternative evidence: TYS 6.20-22 Venus-Jupiter example presupposes ithasala at an 8° gap | T1 | HR quoting TYS 6.20-22 (q12b) — supports either_own |

## 4. Pseudocode

```
FUNCTION EVALUATE_NAKTA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "NAKTA.MISSING") END IF
    L = LORD(1); K = LORD(config.karya_house)                    # G1 significators (audit_F)
    IF L = K THEN RETURN RESULT("NOT_EVALUABLE", FALSE, "L = K", "NAKTA.NE") END IF
    f, s = SWIFTER(L,K), the other                                # P9; tie → NOT_EVALUABLE
    IF T_ASPECT(L,K) THEN RETURN RESULT("NOT_FORMED", FALSE, "lords aspect", "NAKTA.N0") END IF          # ST 2.25 (ALT within orbs TYS 6.14)
    FOR m IN 7 grahas - [L,K]:
        IF m swifter than both AND T_ASPECT(m,L) AND T_ASPECT(m,K) AND DEG(giver) <= DEG(m) <= DEG(receiver) AND gaps within orb AND ITHASALA(m, receiver)
           AND giver = SWIFTER(L,K) THEN RETURN RESULT("FORMED", TRUE, m, "NAKTA.F") END IF          # ST 2.25-27; HR 3.5 comm.
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "NAKTA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| NAKTA.MISSING | any required input missing | both | INPUT_MISSING |
| NAKTA.NE | L = K, speed tie | both | NOT_EVALUABLE |
| NAKTA.N0 | lords aspect | both | NOT_FORMED |
| NAKTA.F | mediator found | both | FORMED |
| NAKTA.N | none | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar, karya_house 9 (L=Mars, K=Jupiter); Ma 5 Ar, Ju 12 Ta (2nd: no aspect); Mo 8 Cn (aspects Ar by 4, Ta by 3); Mars swifter than Jupiter = giver | 5 ≤ 8 ≤ 12; Moon applies to Jupiter within 12 | FORMED | FORMED |
| T2 | lords aspect | K in Le | N0 | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → NAKTA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT.
