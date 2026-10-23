# chandra mangala yoga  (batch A)
- **Status:** DEFINED (T2 — Raman #6; not in BPHS)
- **Engine method / dispatch (audit):** _check_chandra_mangala (audit_A row 11, 0006)
- **Primitives used:** JOINED, MUTUAL_ASPECT (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon_moon | formation | INPUT_MISSING |
| lon_mars | formation | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| chandra_mangala_mutual_aspect | FALSE | TRUE (mutual aspect also counts — Raman's own view) | audit_A row 11 — T2 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Moon and Mars conjunct (same sign) | T2 | Raman 300 #6 (audit_A row 11) |
| 2 | ALT mutual aspect | T2 | Raman (audit_A row 11) |
| 3 | BPHS | — | searched, not found (audit_A source table) |

## 4. Pseudocode

```
FUNCTION EVALUATE_CHANDRA_MANGALA(chart, config, mode)
    IF NOT PRESENT(lon_moon) OR NOT PRESENT(lon_mars) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "CHANDRA_MANGALA.P0") END IF
    IF JOINED(Moon, Mars) THEN RETURN RESULT("FORMED", TRUE, "conjunction", "CHANDRA_MANGALA.P1") END IF
    IF config.chandra_mangala_mutual_aspect = TRUE AND MUTUAL_ASPECT(Moon, Mars) THEN RETURN RESULT("FORMED", TRUE, "mutual aspect", "CHANDRA_MANGALA.P2") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "CHANDRA_MANGALA.P3")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| CHANDRA_MANGALA.P0 | missing | both | INPUT_MISSING |
| CHANDRA_MANGALA.P1 | same sign | both | FORMED |
| CHANDRA_MANGALA.P2 | option AND mutual aspect | both | FORMED |
| CHANDRA_MANGALA.P3 | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | 0°/360 | Moon 359.9, Mars 0.1 | different signs; mutual aspect? HOUSE_FROM(11,0)=2 no | NOT_FORMED | same |
| T2 | mutual aspect | Moon 10 Aries, Mars 190 Libra, option TRUE | 7th both ways | FORMED P2 | same |
| T3 | one-way special aspect | Moon 10 Aries, Mars 100 Cancer (Mars 10th? Mars aspects 4/7/8: Cancer→Aries is HOUSE 10 → no) | not mutual | NOT_FORMED | same |
| T4 | retro/combust | Mars retrograde | no node | unchanged | same |
| T-MISS | missing input | lon_mars missing | P8 → CHANDRA_MANGALA.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- No Arsha source; Raman only.
