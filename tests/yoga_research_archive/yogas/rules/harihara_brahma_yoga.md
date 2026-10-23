# Harihara Brahma Yoga  (batch D)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| harihara_school | "bphs" | "jataka_parijata", "raman" | audit_D |
| harihara_combine | "any" | "all" (DB) | T0/T3 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Three yogas Hari, Hara, Brahma | T0 | JP 7.162 ("the following are the three yogas", read l.399); BPHS 36 trimurti (batch C) |
| 2 | Combine "any" (each is its own yoga) | T0 | JP 7.162 wording |
| 3 | DB "all three" | T3 | engine DB |
| 4 | Three separate yogas | T2 | BPHS 36.35-36 (Santhanam, engine citation) |

## 4. Pseudocode

```
FUNCTION EVALUATE_HHB(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "HHB.MISSING") END IF
    IF config.harihara_school = "bphs" THEN r = [EVALUATE_HARI, EVALUATE_HARA, EVALUATE_BRAHMA_TRIMURTI]      # batch C files, BPHS 36
    ELSE r = JP 7.162: [benefics in 2,12,8 from L2; Jupiter, Moon, Mercury in 4,9,8 from L7; Sun, Venus, Mars in 4,10,11 from L1]
    k = COUNT formed in r
    IF (config.harihara_combine = "any" AND k >= 1) OR (config.harihara_combine = "all" AND k = 3) THEN RETURN RESULT("FORMED", TRUE, r, "HHB.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, r, "HHB.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| HHB.MISSING | any required input missing | both | INPUT_MISSING |
| HHB.F | rule true | both | FORMED |
| HHB.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | any | Hari formed only | k=1 | FORMED | FORMED |
| T2 | all | harihara_combine all, k=1 | N | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → HHB.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Engine: "any" only, no "all" option; raman and jataka_parijata share one branch (mismatches #16).
