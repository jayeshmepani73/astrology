# Vishnu  (batch D)
- **Status:** DEFINED (T2)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P4.1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| D9 of L9 | amsa lord | INPUT_MISSING |

## 2. Configuration options (named alternates)
None — no text in the input set gives an alternate.

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | L9 and L10 in 2nd combined with the Amsa lord | T2 | Raman 300 #62 (OCR, D-17) |
| 2 | Amsa lord = navamsa dispositor of L9 | T1 | reading |
| 3 | DB "benefics in kendras" | T3 | engine DB |

## 4. Pseudocode

```
FUNCTION EVALUATE_VISHNU(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas, D9] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "VISHNU.MISSING") END IF
    a = LORD_OF_SIGN(D9SIGN(LORD(9)))                                              # "Amsa lord" read as navamsa dispositor of L9 (T1)
    IF H(LORD(9))=2 AND H(LORD(10))=2 AND H(a)=2 THEN RETURN RESULT("FORMED", TRUE, NONE, "VISHNU.F") END IF       # Raman #62
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "VISHNU.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| VISHNU.MISSING | any required input missing | both | INPUT_MISSING |
| VISHNU.F | rule true | both | FORMED |
| VISHNU.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; Ju (L9), Sa (L10) Ta (H2); Ju D9 Li → Venus, Ve Ta | all | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → VISHNU.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
