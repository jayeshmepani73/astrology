# subhakartari yoga  (batch A)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_subhakartari (audit_A row 25, 0015)
- **Primitives used:** H, IS_BENEFIC, IS_MALEFIC (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | occupancy tests (P8) | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| subhakartari_pure | FALSE | TRUE (no malefic may share 2/12) | old engine (audit_A row 25) — T3 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Benefics in 12th and 2nd from Lagna | T0 | PD 6.8; BPHS 36.1; JP 7.125 Saumya-kartari (audit_A row 25; progress_A_pass1) |
| 2 | old: only benefics there | T3 | engine before 0015 |

## 4. Pseudocode

```
FUNCTION EVALUATE_SUBHAKARTARI(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SUBHAKARTARI.P0") END IF
    SET b2 TO EXISTS p WITH IS_BENEFIC(p) AND H(p) = 2
    SET b12 TO EXISTS p WITH IS_BENEFIC(p) AND H(p) = 12
    IF NOT (b2 AND b12) THEN RETURN RESULT("NOT_FORMED", FALSE, (b2, b12), "SUBHAKARTARI.P1") END IF
    IF config.subhakartari_pure AND EXISTS q WITH IS_MALEFIC(q) AND H(q) IN [2, 12] THEN RETURN RESULT("NOT_FORMED", FALSE, "malefic shares", "SUBHAKARTARI.P2") END IF
    RETURN RESULT("FORMED", TRUE, (b2, b12), "SUBHAKARTARI.P3")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| SUBHAKARTARI.P0 | missing | both | INPUT_MISSING |
| SUBHAKARTARI.P1 | not both | both | NOT_FORMED |
| SUBHAKARTARI.P2 | pure AND malefic shares | both | NOT_FORMED |
| SUBHAKARTARI.P3 | else | both | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | 0°/360 | Lagna 359.9 Pisces; Venus 0.0 Aries (2nd); Jupiter 330 Aquarius (12th) | both | FORMED | same |
| T2 | pure | T1 + Saturn 10 Aries; pure TRUE | P2 | NOT_FORMED | same |
| T3 | cusp | Venus 30.0 Taurus | 3rd | NOT_FORMED | same |
| T-MISS | missing input | lagna_lon missing | P8 → SUBHAKARTARI.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- No retrograde, combustion, degree/orb, nakshatra/pada or avastha qualifier is stated for this yoga in any text read (audit qualifier sweep); such nodes are deliberately absent and tests pin that they are ignored.
