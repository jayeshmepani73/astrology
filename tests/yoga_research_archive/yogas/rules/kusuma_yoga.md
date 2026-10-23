# Kusuma Yoga  (batch D)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P4.1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| kusuma_school | "bphs" | "raman" | D-12 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Fixed lagna, Venus kendra, Moon kona with benefic, Saturn 10th | T0 | BPHS 36.29 "लग्ने स्थिरे भृगौ केन्द्रे चन्द्रकोणे शुभान्विते । मानस्थानगते सौरे" |
| 2 | Raman version | T2 | Raman 300 |

## 4. Pseudocode

```
FUNCTION EVALUATE_KUSUMA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KUSUMA.MISSING") END IF
    IF config.kusuma_school = "raman" THEN f = H(Jupiter)=1 AND H(Moon)=7 AND H(Sun)=2                  # Raman variant
    ELSE f = SIGN(lagna) IN fixed AND H(Venus) IN [1,4,7,10] AND H(Moon) IN [1,5,9] AND JOINED_BENEFIC(Moon) AND H(Saturn)=10   # BPHS 36.29
    IF f THEN RETURN RESULT("FORMED", TRUE, NONE, "KUSUMA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KUSUMA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| KUSUMA.MISSING | any required input missing | both | INPUT_MISSING |
| KUSUMA.F | rule true | both | FORMED |
| KUSUMA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ta; Ve Le (H4); Mo + Ju Vi (H5); Sa Aq (H10) | all | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → KUSUMA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
