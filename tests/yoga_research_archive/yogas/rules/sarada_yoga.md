# Sarada Yoga  (batch D)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P2, P4.1, STRONG(q09), P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| shadbala virupas per graha | STRONG (q09) | INPUT_MISSING when strength_mode = "shadbala" |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| strength_mode | "shadbala" (BPHS 27.32-33 minimums; q09) | "positional" (own/MT/exalted, or kendra; not combust) — T2 | q09 — T0 |
| sarada_split | FALSE | TRUE | audit_D |
| sarada_school | "bphs" | "jataka_parijata" | JP 7.144 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | L10 in 5; Mercury in kendra; Sun strong in own; Jupiter or Mercury in trine from Moon; Mars in 11 | T0 | BPHS 36.19 "कर्मेशे सुतगे केन्द्रे बुधेऽर्के सबले स्वभे । चन्द्रात् कोणे गुरौ ज्ञे वा कुजे लाभे च शारदः" |
| 2 | Split / JP 7.144 | T0 alt | options |

## 4. Pseudocode

```
FUNCTION EVALUATE_SARADA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas, shadbala] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SARADA.MISSING") END IF
    f = H(LORD(10))=5 AND H(Mercury) IN [1,4,7,10] AND STRONG(Sun) AND SIGN(Sun)=Leo
        AND (HOUSE_FROM(Moon, Jupiter) IN [1,5,9] OR HOUSE_FROM(Moon, Mercury) IN [1,5,9]) AND H(Mars)=11          # BPHS 36.19 single list
    IF config.sarada_split THEN f = split reading (audit_D option) END IF
    IF f THEN RETURN RESULT("FORMED", TRUE, NONE, "SARADA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "SARADA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| SARADA.MISSING | any required input missing | both | INPUT_MISSING |
| SARADA.F | rule true | both | FORMED |
| SARADA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; L10 Saturn Le (H5); Su Le strong; Me Cn (H4); Mo Ar; Ju Sg (9th from Mo); Ma Aq (H11) | all | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → SARADA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
