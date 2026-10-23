# Jaimini Ayu Yoga  (batch E)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| hora lagna lon | pair 3 | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| jaimini_kakshya | TRUE | FALSE | BPHS 43.47-50 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Three pairs and modality table | T0 | BPHS 43.33-38 |
| 2 | Moon 1/7 → Saturn-Moon pair | T0 | BPHS 43.40 |
| 3 | Majority / all differ → lagna-HL | T0 | BPHS 43.39 |
| 4 | Kakshya shifts | T0 (Saturn exception wording T1) | BPHS 43.47-50 |
| 5 | Formed = long span | T1 | yes/no convention (audit_E) |

## 4. Pseudocode

```
FUNCTION EVALUATE_JAYU(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas, hora lagna] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "JAYU.MISSING") END IF
    T(a,b) = table 43.36-38 on modalities of the two signs: mov+mov|fix+dual → LONG; mov+fix|dual+dual → MED; mov+dual|fix+fix → SHORT
    p1 = T(SIGN(LORD(1)), SIGN(LORD(8))); p2 = T(SIGN(Saturn), SIGN(Moon)); p3 = T(SIGN(lagna), SIGN(HL))
    IF H(Moon) IN [1,7] THEN r = p2                              # BPHS 43.40
    ELSE IF two of p1,p2,p3 equal THEN r = that ELSE r = p3       # 43.39
    IF config.jaimini_kakshya THEN r = r -1 step if Saturn yogahetu (exceptions 43.47); r = r +1 if Jupiter H1/H7 benefic-only (43.48-49) END IF
    IF r IN [LONG, BEYOND] THEN RETURN RESULT("FORMED", TRUE, r, "JAYU.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, r, "JAYU.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| JAYU.MISSING | any required input missing | both | INPUT_MISSING |
| JAYU.F | final r long or beyond | both | FORMED |
| JAYU.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | majority | p1 LONG, p2 LONG, p3 MED; Moon H3; kakshya off | r=LONG | FORMED | FORMED |
| T2 | all differ | p1 LONG, p2 SHORT, p3 MED | r=MED | NOT_FORMED | NOT_FORMED |
| T3 | Moon in 7 | p2 SHORT, p1=p3=LONG, Moon H7 | r=SHORT | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → JAYU.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
