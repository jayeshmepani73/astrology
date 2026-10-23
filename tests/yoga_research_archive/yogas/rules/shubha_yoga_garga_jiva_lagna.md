# Shubha Yoga (Garga - Jiva Lagna)  (batch G)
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
| shubha_strict | FALSE | TRUE | T1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Jupiter in lagna AND GH 63 yoga absent | T0 | Garga Hora 63-65 |
| 2 | Strict (any member cancels) | T1 | dead engine method |
| 3 | Benefic conjunction | T3 | DB, invented |

## 4. Pseudocode

```
FUNCTION EVALUATE_GSHUBHA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon Jupiter/Mars/Venus/Sun] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GSHUBHA.MISSING") END IF
    g63 = H(Mars)=7 AND H(Venus)=8 AND H(Sun)=9
    IF config.shubha_strict THEN g63 = H(Mars)=7 OR H(Venus)=8 OR H(Sun)=9 END IF
    IF H(Jupiter)=1 AND NOT g63 THEN RETURN RESULT("FORMED", TRUE, NONE, "GSHUBHA.F") END IF      # GH 64-65
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GSHUBHA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| GSHUBHA.MISSING | any required input missing | both | INPUT_MISSING |
| GSHUBHA.F | rule | both | FORMED |
| GSHUBHA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; Ju Ar; Ma Li (H7) only | full GH63 absent | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → GSHUBHA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
