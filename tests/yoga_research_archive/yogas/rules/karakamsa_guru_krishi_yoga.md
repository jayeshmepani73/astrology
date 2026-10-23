# Karakamsa-Guru Krishi Yoga  (batch G)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| D9 signs | KK | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| krishi_chart | "d9" (changed from engine D1) | "d1" | T1 |
| krishi_reading | "ninth" | "3_6" | T1 |
| karaka_scheme | 7 | 7_rahu_on_tie, 8 | BPHS 32.1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Jupiter 9th from KK ("same") | T0 (reading T1) | JS 1.2.67 (siva.sh) |
| 2 | ALT "same" = 3rd/6th continuing 1.2.66 | T1 | JS 1.2.66 |
| 3 | Planets read in navamsa around KK | T1 | classical practice (audit_G #1) |

## 4. Pseudocode

```
FUNCTION EVALUATE_KRISHI(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, D9 of AK, lon Jupiter] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KRISHI.MISSING") END IF
    KK = D9SIGN(AK)                                                # AK per karaka_scheme (default 7, BPHS 32.1)
    j = D9SIGN(Jupiter) IF config.krishi_chart = "d9" ELSE SIGN(Jupiter)
    n = [9] IF config.krishi_reading = "ninth" ELSE [3,6]
    IF HOUSE_FROM(KK, j) IN n THEN RETURN RESULT("FORMED", TRUE, NONE, "KRISHI.F") END IF     # JS 1.2.66-67
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KRISHI.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| KRISHI.MISSING | any required input missing | both | INPUT_MISSING |
| KRISHI.F | Jupiter in n from KK | both | FORMED |
| KRISHI.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | KK Ar; Jupiter D9 Sg | 9th | FORMED | FORMED |
| T2 | reading | Jupiter D9 Ge (3rd); reading 3_6 | default N, ALT F | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → KRISHI.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
