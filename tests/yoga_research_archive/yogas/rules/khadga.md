# Khadga  (batch D)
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
None — no text in the input set gives an alternate.

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | L9 in 2, L2 in 9, L1 in kendra/kona | T0 | BPHS 36.25 "भाग्येशे धनभावास्थे … लग्नेशे केन्द्रकोणस्थे"; JP 7.150 |

## 4. Pseudocode

```
FUNCTION EVALUATE_KHADGA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KHADGA.MISSING") END IF
    IF H(LORD(9))=2 AND H(LORD(2))=9 AND H(LORD(1)) IN [1,4,5,7,9,10] THEN RETURN RESULT("FORMED", TRUE, NONE, "KHADGA.F") END IF    # BPHS 36.25
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KHADGA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| KHADGA.MISSING | any required input missing | both | INPUT_MISSING |
| KHADGA.F | rule true | both | FORMED |
| KHADGA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; Ju (L9) Ta; Ve (L2) Sg; Ma Ar | all | FORMED | FORMED |
| T2 | no L1 | Ma in Ge (H3) | N | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → KHADGA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
