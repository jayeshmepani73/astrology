# Sarvartha-Siddhi Yoga  (batch F)
- **Status:** DEFINED (T0, OCR-transcribed)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| vara (sunrise-based weekday) | table | INPUT_MISSING |
| nakshatra index | table | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| sarva_wed | "verse" | "commentary" | q10 |
| sarva_fri | "verse" | "commentary" | q10 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Weekday × nakshatra table | T0 (verse transcribed from OCR, q10) | MC 1.28-29 (Khemraj ed. l.934-946) |
| 2 | Mercury/Venus commentary variants | T2 | Mahidhara Hindi commentary (q10) |
| 3 | Engine table (Sun +3, Tue +12, Wed +24/25, Fri 16→10 etc.) | T3 | panchang-core "package rule mappings" (audit_F #41) |

## 4. Pseudocode

```
FUNCTION EVALUATE_SARVA(chart, config, mode)
    IF ANY input NOT PRESENT IN [vara, nakshatra index (27, 0 = Ashwini)] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SARVA.MISSING") END IF
    T = table below (MC 1.28-29)
    T[Sun] = [0,7,11,12,18,20,25]
    T[Mon] = [3,4,7,16,21]
    T[Tue] = [0,2,8,25]
    T[Wed] = [2,3,4,12,16]
    T[Thu] = [0,6,7,16,26]
    T[Fri] = [0,6,16,21,26]
    T[Sat] = [3,14,21]
    IF config.sarva_wed = "commentary" THEN T[Wed] = [2,8,12,16] END IF            # Ashlesha for Rohini/Mrigashira
    IF config.sarva_fri = "commentary" THEN T[Fri] = [0,6,10,21,26] END IF         # P.Phalguni for Anuradha
    IF nak IN T[vara] THEN RETURN RESULT("FORMED", TRUE, [vara,nak], "SARVA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "SARVA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| SARVA.MISSING | any required input missing | both | INPUT_MISSING |
| SARVA.F | nak in T[vara] | both | FORMED |
| SARVA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | Sunday Pushya | vara Sun, nak 7 | in list | FORMED | FORMED |
| T2 | Friday Anuradha | vara Fri, nak 16 | verse default in; commentary → N | FORMED | FORMED |
| T3 | Sunday Rohini | vara Sun, nak 3 | engine-only entry | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | vara missing | P8 → SARVA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Owner decision resolved: verse table default (q10); applies to panchang-core, nirnay and astrology together — change not made in those repos.
