# Manau Yoga  (batch F)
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
| 1 | Ithasala present | T0 | TYS 6.19 |
| 2 | Mars/Saturn inimical aspect (1/4/7/10) on swifter within malefic own orb | T0 | TYS 6.19; Samarasimha MJ 3.8 |
| 3 | Haribhatta variant | T2 | reported |
| 4 | Ithasala orb = faster planet's own orb | T1 (interpretation) | TN comm. 2.5-6 (l.2952); HR 3.3, 3.4 (q12b); not stated as a verse rule |
| 5 | Alternative evidence: TYS 6.20-22 Venus-Jupiter example presupposes ithasala at an 8° gap | T1 | HR quoting TYS 6.20-22 (q12b) — supports either_own |

## 4. Pseudocode

```
FUNCTION EVALUATE_MANAU(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "MANAU.MISSING") END IF
    L = LORD(1); K = LORD(config.karya_house)                    # G1 significators (audit_F)
    IF L = K THEN RETURN RESULT("NOT_EVALUABLE", FALSE, "L = K", "MANAU.NE") END IF
    f, s = SWIFTER(L,K), the other                                # P9; tie → NOT_EVALUABLE
    IF NOT ITHASALA(f,s) THEN RETURN RESULT("NOT_FORMED", FALSE, NONE, "MANAU.N0") END IF
    FOR m IN [Mars,Saturn] - [L,K]: IF HOUSE_FROM(m,f) IN [1,4,7,10] AND ABS(DEG m - DEG f) <= ORB(m) THEN RETURN RESULT("FORMED", TRUE, m, "MANAU.F") END IF   # TYS 6.19; MJ 3.8
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "MANAU.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| MANAU.MISSING | any required input missing | both | INPUT_MISSING |
| MANAU.NE | L = K, speed tie | both | NOT_EVALUABLE |
| MANAU.N0 | no ithasala | both | NOT_FORMED |
| MANAU.F | malefic cut | both | FORMED |
| MANAU.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | T2 of Ithasala (f=Sun 10 Le) + Sa 12 Sc (4th from Le) | \|12−10\|=2 ≤ 9 | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → MANAU.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT.
