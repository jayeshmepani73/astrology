# ardhachandra  (batch B)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_ardhachandra (audit_B)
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

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | N0: seven grahas only; all positions known | T0 | Raman 1947 Nabhasa note; BJ 12.10 (red-team B-5 re-cite) |
| 2 | Whole-sign houses from Lagna | T0 | audit_B N0 |
| 3 | Pattern: occupied = {2,3,4,5,6,7,8} OR occupied = {3,4,5,6,7,8,9} OR occupied = {5,6,7,8,9,10,11} OR occupied = {6,7,8,9,10,11,12} OR occupied = {8,9,10,11,12,1,2} OR occupied = {9,10,11,12,1,2,3} OR occupied = {11,12,1,2,3,4,5} OR occupied = {12,1,2,3,4,5,6} | T0 | BJ 12.8 अर्धचन्द्रस्तु नावाद्यैः…; Raman lists 8 variants; BPHS 35.5 names, 35.40 effects, no defining verse found |
| 4 | Every listed house occupied (equality reading) | T1 | audit_B decision 2: Santhanam "seven continuous houses"; structural argument (subset makes Gola impossible) |
| 5 | BPHS defining verse | no source | audit_B key verses |

## 4. Pseudocode

```
FUNCTION EVALUATE_ARDHACHANDRA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "ARDHACHANDRA.P0") END IF
    SET occupied TO SET OF H(p) FOR p IN SEVEN_GRAHAS          # Rahu/Ketu excluded (Raman 1947; BJ 12.10 — red-team B-5)
    IF config.akriti_reading = "subset" THEN
        IF occupied IS SUBSET OF [2,3,4,5,6,7,8] THEN RETURN RESULT("FORMED", TRUE, "subset of [2,3,4,5,6,7,8] (alt)", "ARDHACHANDRA.S1") END IF
        IF occupied IS SUBSET OF [3,4,5,6,7,8,9] THEN RETURN RESULT("FORMED", TRUE, "subset of [3,4,5,6,7,8,9] (alt)", "ARDHACHANDRA.S2") END IF
        IF occupied IS SUBSET OF [5,6,7,8,9,10,11] THEN RETURN RESULT("FORMED", TRUE, "subset of [5,6,7,8,9,10,11] (alt)", "ARDHACHANDRA.S3") END IF
        IF occupied IS SUBSET OF [6,7,8,9,10,11,12] THEN RETURN RESULT("FORMED", TRUE, "subset of [6,7,8,9,10,11,12] (alt)", "ARDHACHANDRA.S4") END IF
        IF occupied IS SUBSET OF [8,9,10,11,12,1,2] THEN RETURN RESULT("FORMED", TRUE, "subset of [8,9,10,11,12,1,2] (alt)", "ARDHACHANDRA.S5") END IF
        IF occupied IS SUBSET OF [9,10,11,12,1,2,3] THEN RETURN RESULT("FORMED", TRUE, "subset of [9,10,11,12,1,2,3] (alt)", "ARDHACHANDRA.S6") END IF
        IF occupied IS SUBSET OF [11,12,1,2,3,4,5] THEN RETURN RESULT("FORMED", TRUE, "subset of [11,12,1,2,3,4,5] (alt)", "ARDHACHANDRA.S7") END IF
        IF occupied IS SUBSET OF [12,1,2,3,4,5,6] THEN RETURN RESULT("FORMED", TRUE, "subset of [12,1,2,3,4,5,6] (alt)", "ARDHACHANDRA.S8") END IF
        RETURN RESULT("NOT_FORMED", FALSE, occupied, "ARDHACHANDRA.N")
    END IF
    IF occupied = [2,3,4,5,6,7,8] THEN RETURN RESULT("FORMED", TRUE, "[2,3,4,5,6,7,8]", "ARDHACHANDRA.P1") END IF
    IF occupied = [3,4,5,6,7,8,9] THEN RETURN RESULT("FORMED", TRUE, "[3,4,5,6,7,8,9]", "ARDHACHANDRA.P2") END IF
    IF occupied = [5,6,7,8,9,10,11] THEN RETURN RESULT("FORMED", TRUE, "[5,6,7,8,9,10,11]", "ARDHACHANDRA.P3") END IF
    IF occupied = [6,7,8,9,10,11,12] THEN RETURN RESULT("FORMED", TRUE, "[6,7,8,9,10,11,12]", "ARDHACHANDRA.P4") END IF
    IF occupied = [8,9,10,11,12,1,2] THEN RETURN RESULT("FORMED", TRUE, "[8,9,10,11,12,1,2]", "ARDHACHANDRA.P5") END IF
    IF occupied = [9,10,11,12,1,2,3] THEN RETURN RESULT("FORMED", TRUE, "[9,10,11,12,1,2,3]", "ARDHACHANDRA.P6") END IF
    IF occupied = [11,12,1,2,3,4,5] THEN RETURN RESULT("FORMED", TRUE, "[11,12,1,2,3,4,5]", "ARDHACHANDRA.P7") END IF
    IF occupied = [12,1,2,3,4,5,6] THEN RETURN RESULT("FORMED", TRUE, "[12,1,2,3,4,5,6]", "ARDHACHANDRA.P8") END IF
    RETURN RESULT("NOT_FORMED", FALSE, occupied, "ARDHACHANDRA.N")
END FUNCTION
# Variants are tested in the listed order; at most one can match under equality because the sets differ. BPHS 35.50: Nabhasa yogas have no classical cancellation clause; the DB "reduced if weak/afflicted" text is non-classical boilerplate (audit_B decision 8). WITH = WITHOUT except the optional BJ 12.12 / Saravali 21.7 Ashraya-suppression (OPEN-B1), which is modelled as a named precedence override.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| ARDHACHANDRA.P0 | missing | both | INPUT_MISSING |
| ARDHACHANDRA.P1 | occupied = {2,3,4,5,6,7,8} | both | FORMED |
| ARDHACHANDRA.P2 | occupied = {3,4,5,6,7,8,9} | both | FORMED |
| ARDHACHANDRA.P3 | occupied = {5,6,7,8,9,10,11} | both | FORMED |
| ARDHACHANDRA.P4 | occupied = {6,7,8,9,10,11,12} | both | FORMED |
| ARDHACHANDRA.P5 | occupied = {8,9,10,11,12,1,2} | both | FORMED |
| ARDHACHANDRA.P6 | occupied = {9,10,11,12,1,2,3} | both | FORMED |
| ARDHACHANDRA.P7 | occupied = {11,12,1,2,3,4,5} | both | FORMED |
| ARDHACHANDRA.P8 | occupied = {12,1,2,3,4,5,6} | both | FORMED |
| ARDHACHANDRA.S1 | subset reading, occupied ⊆ {2,3,4,5,6,7,8} | both | FORMED (alt) |
| ARDHACHANDRA.S2 | subset reading, occupied ⊆ {3,4,5,6,7,8,9} | both | FORMED (alt) |
| ARDHACHANDRA.S3 | subset reading, occupied ⊆ {5,6,7,8,9,10,11} | both | FORMED (alt) |
| ARDHACHANDRA.S4 | subset reading, occupied ⊆ {6,7,8,9,10,11,12} | both | FORMED (alt) |
| ARDHACHANDRA.S5 | subset reading, occupied ⊆ {8,9,10,11,12,1,2} | both | FORMED (alt) |
| ARDHACHANDRA.S6 | subset reading, occupied ⊆ {9,10,11,12,1,2,3} | both | FORMED (alt) |
| ARDHACHANDRA.S7 | subset reading, occupied ⊆ {11,12,1,2,3,4,5} | both | FORMED (alt) |
| ARDHACHANDRA.S8 | subset reading, occupied ⊆ {12,1,2,3,4,5,6} | both | FORMED (alt) |
| ARDHACHANDRA.N | no variant matches | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | exact pattern | Lagna Aries (0.0); grahas spread so occupied = {2,3,4,5,6,7,8} exactly (Lagna graha at 0.0 Aries) | H uses SIGN(0.0)=0; occupied equals set | FORMED ARDHACHANDRA.P1 | same |
| T2 | one house empty | all grahas in {2,3,4,5,6,7} only | equality fails; subset passes | NOT_FORMED (equality) / FORMED S1 (subset alt) | same |
| T3 | one graha outside | pattern filled plus one graha in house 1 | not equal | NOT_FORMED | same |
| T4 | Lagna cusp | same planets, Lagna moved from 0.0 Aries to 359.9999 Pisces | every H shifts +1 → pattern breaks | NOT_FORMED | same |
| T5 | states ignored | pattern exact, Mercury combust and Saturn retrograde | no node | FORMED | same |
| T-MISS | missing input | Moon missing | P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Qualifier sweep (audit_B Task 3): no text in BPHS 35/36, BJ 12, Saravali 21, JP 7, PD 6, HS 19, Raman 71–107 attaches retrograde, combustion, debilitation, strength, degree, aspect, nakshatra/pada or dasha conditions to any Nabhasa yoga or Subha; none are modelled and tests pin that planetary_states are ignored. Results operate in all dashas (BPHS 35.50; Saravali 21.20).
