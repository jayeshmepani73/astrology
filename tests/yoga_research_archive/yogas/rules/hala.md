# hala  (batch B)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_hala (audit_B)
- **Primitives used:** H, SEVEN_GRAHAS, KENDRA (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | N0 gate (all 7 known) | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| akriti_reading | "equality": every listed house occupied and no graha elsewhere | "subset": all grahas within the listed houses, occupancy not required (PyJHora — software only) | audit_B decision 2 — T1 (Santhanam 35.14 explicit; Vijnanananda table) |
| hala_variant | "bphs" | "hora_sara": Lagna and 12th hold all planets (HS 19, Santhanam; OCR unclear) | audit_B addendum — T4 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | N0: seven grahas only; all positions known | T0 | Raman 1947 Nabhasa note; BJ 12.10 (red-team B-5 re-cite) |
| 2 | Whole-sign houses from Lagna | T0 | audit_B N0 |
| 3 | Pattern: occupied = {2,6,10} OR occupied = {3,7,11} OR occupied = {4,8,12} | T0 | BPHS 35.10 |
| 4 | Every listed house occupied (equality reading) | T1 | audit_B decision 2: Santhanam "seven continuous houses"; structural argument (subset makes Gola impossible) |

## 4. Pseudocode

```
FUNCTION EVALUATE_HALA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "HALA.P0") END IF
    SET occupied TO SET OF H(p) FOR p IN SEVEN_GRAHAS          # Rahu/Ketu excluded (Raman 1947; BJ 12.10 — red-team B-5)
    IF config.akriti_reading = "subset" THEN
        IF occupied IS SUBSET OF [2,6,10] THEN RETURN RESULT("FORMED", TRUE, "subset of [2,6,10] (alt)", "HALA.S1") END IF
        IF occupied IS SUBSET OF [3,7,11] THEN RETURN RESULT("FORMED", TRUE, "subset of [3,7,11] (alt)", "HALA.S2") END IF
        IF occupied IS SUBSET OF [4,8,12] THEN RETURN RESULT("FORMED", TRUE, "subset of [4,8,12] (alt)", "HALA.S3") END IF
        RETURN RESULT("NOT_FORMED", FALSE, occupied, "HALA.N")
    END IF
    IF occupied = [2,6,10] THEN RETURN RESULT("FORMED", TRUE, "[2,6,10]", "HALA.P1") END IF
    IF occupied = [3,7,11] THEN RETURN RESULT("FORMED", TRUE, "[3,7,11]", "HALA.P2") END IF
    IF occupied = [4,8,12] THEN RETURN RESULT("FORMED", TRUE, "[4,8,12]", "HALA.P3") END IF
    RETURN RESULT("NOT_FORMED", FALSE, occupied, "HALA.N")
END FUNCTION
# Variants are tested in the listed order; at most one can match under equality because the sets differ. BPHS 35.50: Nabhasa yogas have no classical cancellation clause; the DB "reduced if weak/afflicted" text is non-classical boilerplate (audit_B decision 8). WITH = WITHOUT except the optional BJ 12.12 / Saravali 21.7 Ashraya-suppression (OPEN-B1), which is modelled as a named precedence override.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| HALA.P0 | missing | both | INPUT_MISSING |
| HALA.P1 | occupied = {2,6,10} | both | FORMED |
| HALA.P2 | occupied = {3,7,11} | both | FORMED |
| HALA.P3 | occupied = {4,8,12} | both | FORMED |
| HALA.S1 | subset reading, occupied ⊆ {2,6,10} | both | FORMED (alt) |
| HALA.S2 | subset reading, occupied ⊆ {3,7,11} | both | FORMED (alt) |
| HALA.S3 | subset reading, occupied ⊆ {4,8,12} | both | FORMED (alt) |
| HALA.N | no variant matches | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | exact pattern | Lagna Aries (0.0); grahas spread so occupied = {2,6,10} exactly (Lagna graha at 0.0 Aries) | H uses SIGN(0.0)=0; occupied equals set | FORMED HALA.P1 | same |
| T2 | one house empty | all grahas in {2,6} only | equality fails; subset passes | NOT_FORMED (equality) / FORMED S1 (subset alt) | same |
| T3 | one graha outside | pattern filled plus one graha in house 1 | not equal | NOT_FORMED | same |
| T4 | Lagna cusp | same planets, Lagna moved from 0.0 Aries to 359.9999 Pisces | every H shifts +1 → pattern breaks | NOT_FORMED | same |
| T5 | states ignored | pattern exact, Mercury combust and Saturn retrograde | no node | FORMED | same |
| T-MISS | missing input | Moon missing | P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Hora Sara variant conflicts with every other text; recorded only.
- Qualifier sweep (audit_B Task 3): no text in BPHS 35/36, BJ 12, Saravali 21, JP 7, PD 6, HS 19, Raman 71–107 attaches retrograde, combustion, debilitation, strength, degree, aspect, nakshatra/pada or dasha conditions to any Nabhasa yoga or Subha; none are modelled and tests pin that planetary_states are ignored. Results operate in all dashas (BPHS 35.50; Saravali 21.20).
