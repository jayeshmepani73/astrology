# kalpadruma yoga  (batch A)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_kalpadruma (audit_A row 16, 0010)
- **Primitives used:** LORD, LORD_OF_HOUSE, NAVAMSA_SIGN, H, KENDRA, TRIKONA, EXALTED, OWN (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | occupancy tests (P8) | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| kalpadruma_accept_own | FALSE (exaltation only) | TRUE (own or exalted) | "svatuṅga" tatpurusha = own exaltation; Santhanam English "or are exalted" (open_questions/q22) — T0/T1. red-team A-2 asked for both readings: own sign is the labelled ALT |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Chain A=L1; B=dispositor of A; C=dispositor of B; D=navamsa dispositor of C | T0 | BPHS 36.33-34 (audit_A row 16) |
| 2 | each of A..D in kendra or kona or exalted | T0 | BPHS 36.33-34 |
| 3 | ALT own sign | T2 | SJC (audit_A row 16) |

## 4. Pseudocode

```
FUNCTION EVALUATE_KALPADRUMA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KALPADRUMA.P0") END IF
    SET A TO LORD_OF_HOUSE(1)
    SET B TO LORD(SIGN(lon_A))
    SET C TO LORD(SIGN(lon_B))
    SET D TO LORD(NAVAMSA_SIGN(lon_C))
    FOR EACH x IN [A, B, C, D]
        SET ok TO H(x) IN KENDRA OR H(x) IN TRIKONA OR EXALTED(x) OR (config.kalpadruma_accept_own AND OWN(x))
        IF NOT ok THEN RETURN RESULT("NOT_FORMED", FALSE, (x, H(x)), "KALPADRUMA.P1") END IF
    END FOR
    RETURN RESULT("FORMED", TRUE, [A, B, C, D], "KALPADRUMA.P2")
END FUNCTION
# Duplicates in the chain (e.g. A = B when L1 is in own sign) are evaluated once each position; T1.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| KALPADRUMA.P0 | missing | both | INPUT_MISSING |
| KALPADRUMA.P1 | some chain member fails | both | NOT_FORMED |
| KALPADRUMA.P2 | all four pass | both | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | navamsa cusp | C at 3.3333… vs 3.3334 within a sign | NAVAMSA_SIGN uses exact FLOOR(lon×9/30); 3°20′ boundary closed-lower | D may change at exactly 10/3° | same |
| T2 | 0° navamsa | C at 0.0 Aries → NAVAMSA_SIGN 0 (Aries) → D Mars | exact | depends on Mars | same |
| T3 | own option | B in own sign in 11th, option FALSE | fails | NOT_FORMED | same |
| T-MISS | missing input | lagna_lon missing | P8 → KALPADRUMA.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RESOLVED (q22; red-team A-2): chain L1 → dispositor → its dispositor → navamsha dispositor; each in kendra/kona or exalted. Own sign is the ALT.
- No retrograde, combustion, degree/orb, nakshatra/pada or avastha qualifier is stated for this yoga in any text read (audit qualifier sweep); such nodes are deliberately absent and tests pin that they are ignored.
