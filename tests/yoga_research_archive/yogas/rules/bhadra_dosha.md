# Bhadra Dosha  (batch E)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P12, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon_sun, lon_moon | karana | INPUT_MISSING |
| lagna_lon | houses (whole sign) | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| bhadra_jupiter_cancel | FALSE (BPHS 85.1 forbids nullification) | TRUE (DB, T3) | BPHS 85.1 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Birth in Vishti karana | T0 | BPHS 85.1-2 (audit_E_trees §2) |
| 2 | Good lagna/benefics do NOT nullify | T0 | BPHS 85.1 |
| 3 | Jupiter cancellation | T3 (no source) | engine DB only |
| 4 | Karana index | T0 | P12, BPHS 85.1-2 |

## 4. Pseudocode

```
FUNCTION EVALUATE_BHADRA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lon_sun, lon_moon] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "BHADRA.MISSING") END IF
    k = KARANA_NUMBER(lon_moon - lon_sun)                       # P12
    IF IS_VISHTI(k) THEN                                         # k IN [8,15,22,29,36,43,50,57]; BPHS 85.1-2
        IF mode = "WITH" AND config.bhadra_jupiter_cancel = TRUE AND H(Jupiter) IN [1,4,7,10] THEN
            RETURN RESULT("FORMED_CANCELLED", FALSE, "Vishti; DB Jupiter cancel (T3)", "BHADRA.C") END IF
        RETURN RESULT("FORMED", TRUE, "Vishti karana", "BHADRA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, k, "BHADRA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| BHADRA.MISSING | any required input missing | both | INPUT_MISSING |
| BHADRA.F | Vishti | both (WITH if option off) | FORMED |
| BHADRA.C | Vishti AND option on AND Jupiter in kendra | WITH | FORMED_CANCELLED |
| BHADRA.N | not Vishti | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | vishti | Su 0, Mo 45 (e=45 → k = floor(45/6)+1 = 8) | k=8 Vishti | FORMED | FORMED |
| T2 | boundary | Su 0, Mo 48 (k=9 Kaulava) | not Vishti | NOT_FORMED | NOT_FORMED |
| T3 | option | T1 with bhadra_jupiter_cancel TRUE, Ju H4 | WITH cancels | FORMED | FORMED_CANCELLED |
| T-MISS | missing input | lon_sun missing | P8 → BHADRA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- none beyond the tiers shown.
