# Virinchi Yoga  (batch D)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P2, P6, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| enemy_basis | "compound" (q17) | "natural" | T1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Jupiter, L5, Saturn in kendra/kona in exaltation, own or friendly sign | T0 | PD 6.28 (Sastri l.5133; Sanskrit "स्वोच्चस्वर्क्षसुहृद्गृहानुपगताः") |
| 2 | Friend = compound relation | T1 | q17 |
| 3 | DB combust/debilitation clause | T3 | engine DB |

## 4. Pseudocode

```
FUNCTION EVALUATE_VIRINCHI(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "VIRINCHI.MISSING") END IF
    IF ALL p IN [Jupiter, LORD(5), Saturn]: H(p) IN [1,4,5,7,9,10] AND (EXALTED(p) OR OWN(p) OR FRIEND_SIGN(p)) THEN RETURN RESULT("FORMED", TRUE, NONE, "VIRINCHI.F") END IF     # PD 6.28
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "VIRINCHI.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| VIRINCHI.MISSING | any required input missing | both | INPUT_MISSING |
| VIRINCHI.F | rule true | both | FORMED |
| VIRINCHI.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Srikantha: Lagna Le; Su Le (own H1), Mo Ta (exalted H10); Virinchi: Lagna Li; Ju Cn (H10), L5 Saturn Li (H1), Sa = L5 | all | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → VIRINCHI.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
