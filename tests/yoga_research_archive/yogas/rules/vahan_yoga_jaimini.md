# Vahan Yoga (Jaimini)  (batch G)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| lon_rahu, lon_ketu | formation | INPUT_MISSING |
| D9 signs | KK | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| vahan_reading | "prasada" (JS/BPHS) | "db_or" | T3 alt |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Moon AND Venus (occupy/aspect) or exalted planet in 4th from KK | T0 | JS 4th-from-KK sutras (Rao numbering, sutra no. UNVERIFIED); BPHS Karakamsa 33-35 |
| 2 | Topic is residence (prasada), not vehicle | T0 | same |
| 3 | Malefics change material, not cancel | T0 | same |
| 4 | Exaltation by D1 dignity | T1 | text silent |
| 5 | DB "OR" reading; malefic cancellation | T3 | engine DB |

## 4. Pseudocode

```
FUNCTION EVALUATE_VAHAN(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, D9 of AK, lon of 9 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "VAHAN.MISSING") END IF
    KK = D9SIGN(AK); h4 = KK + 3
    pr = ((Moon occupies or RASI_ASPECTS h4) AND (Venus occupies or RASI_ASPECTS h4)) OR EXISTS exalted planet in h4      # JS ~1.2.45-50; BPHS Karakamsa 33-35
    IF config.vahan_reading = "db_or" THEN pr = Moon OR Venus in h4 END IF
    IF pr THEN RETURN RESULT("FORMED", TRUE, material(Ra/Sa stone; Ma/Ke brick; Ju wood; Su grass), "VAHAN.F") END IF   # malefics modify, never cancel
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "VAHAN.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| VAHAN.MISSING | any required input missing | both | INPUT_MISSING |
| VAHAN.F | prasada rule | both | FORMED |
| VAHAN.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | KK Ar; h4 Cn; Moon in Cn; Venus in Cp (movable Cp rasi-aspects Ta, Le, Sc, not Cn); Jupiter in Cn (exalted) | Moon+Venus branch fails; exalted-planet branch true | FORMED | FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → VAHAN.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Vehicle (yana) sutra belongs to Arudha pada (JS 1.3), number UNVERIFIED; not built.
