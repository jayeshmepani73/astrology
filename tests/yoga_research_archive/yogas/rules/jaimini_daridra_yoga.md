# Jaimini Daridra Yoga  (batch E)
- **Status:** DEFINED (T0 partial; T3 branch b)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P10, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| lon_rahu, lon_ketu | formation | INPUT_MISSING |
| D9 of AK (branch b only) | b | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| jaimini_daridra_mode | "jus_1_3" | "bphs_29_32" | T0 both |
| allow_unsourced_rules | FALSE | TRUE | branch b |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Sun/Rahu/Venus or Mercury in 12th from AL | T0 (meaning "expense", not poverty, T1) | JUS 1.3.7, 1.3.9 (astrojyoti) |
| 2 | Branch b | T3 (no source) | DB "1.2.34" not found |
| 3 | ALT A7 in 6/8/12 from AL | T0 | BPHS 29.32 |
| 4 | Arudha | T0 | P10, BPHS 29.1-7 |

## 4. Pseudocode

```
FUNCTION EVALUATE_JDAR(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 9 grahas, AL] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "JDAR.MISSING") END IF
    AL = ARUDHA(1)                                                 # P10
    IF config.jaimini_daridra_mode = "bphs_29_32" THEN
        IF HOUSE_FROM(AL, ARUDHA(7)) IN [6,8,12] THEN RETURN RESULT("FORMED", TRUE, "A7 in 6/8/12 from AL", "JDAR.F2") END IF
        RETURN RESULT("NOT_FORMED", FALSE, NONE, "JDAR.N") END IF
    a = EXISTS p IN [Sun,Venus,Rahu,Mercury] with HOUSE_FROM(AL, p) = 12        # JUS 1.3.7, 1.3.9 (loss/expense)
    b = config.allow_unsourced_rules AND kendra lords from karakamsa debilitated or in 6/8/12   # NO SOURCE
    IF a OR b THEN RETURN RESULT("FORMED", TRUE, [a,b], "JDAR.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "JDAR.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| JDAR.MISSING | any required input missing | both | INPUT_MISSING |
| JDAR.F | a (or b if allowed) | both | FORMED |
| JDAR.F2 | bphs_29_32 mode and A7 in 6/8/12 from AL | both | FORMED |
| JDAR.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | a | AL = Le; Ve in Cn | 12th from AL | FORMED | FORMED |
| T2 | clean | AL = Le; none of the four in Cn | a false | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → JDAR.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
