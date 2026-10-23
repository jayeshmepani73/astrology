# Rudda Yoga  (batch F)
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
| 1 | Ithasala with significator retro/set/6-8-12 | T0 | TYS 6.28 |
| 2 | Combustion (set) orbs | T0 | P5 (Surya Siddhanta) |
| 3 | Timing | T0 | TBh 4.26 |
| 4 | "Approaching rays", "overcome" | no source | not evaluated |
| 5 | Ithasala orb = faster planet's own orb | T1 (interpretation) | TN comm. 2.5-6 (l.2952); HR 3.3, 3.4 (q12b); not stated as a verse rule |
| 6 | Alternative evidence: TYS 6.20-22 Venus-Jupiter example presupposes ithasala at an 8° gap | T1 | HR quoting TYS 6.20-22 (q12b) — supports either_own |

## 4. Pseudocode

```
FUNCTION EVALUATE_RUDDA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "RUDDA.MISSING") END IF
    L = LORD(1); K = LORD(config.karya_house)                    # G1 significators (audit_F)
    IF L = K THEN RETURN RESULT("NOT_EVALUABLE", FALSE, "L = K", "RUDDA.NE") END IF
    f, s = SWIFTER(L,K), the other                                # P9; tie → NOT_EVALUABLE
    IF NOT ITHASALA(f,s) THEN RETURN RESULT("NOT_FORMED", FALSE, NONE, "RUDDA.N0") END IF
    IF EXISTS x IN [L,K]: RETRO(x) OR COMBUST(x) OR H(x) IN [6,8,12] THEN RETURN RESULT("FORMED", TRUE, [x, TBh 4.26 timing], "RUDDA.F") END IF   # TYS 6.28
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "RUDDA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| RUDDA.MISSING | any required input missing | both | INPUT_MISSING |
| RUDDA.NE | L = K, speed tie | both | NOT_EVALUABLE |
| RUDDA.N0 | no ithasala | both | NOT_FORMED |
| RUDDA.F | spoiler | both | FORMED |
| RUDDA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Ithasala T2 with Mars retrograde | spoiler | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → RUDDA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT.
