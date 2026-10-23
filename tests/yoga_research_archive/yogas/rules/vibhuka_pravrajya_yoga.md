# Vibhuka Pravrajya Yoga  (batch E)
- **Status:** DEFINED (T1)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

> Vibhuka is a Gada form (BJ 12.6 notes), not a Pravrajya. File name kept for lookup; engine name is now "Vibhuka" (Nabhasa, audit_B).

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses | INPUT_MISSING |
| lon of the 7 grahas | occupancy | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| akriti_reading | "equality" | "subset" | audit_B decision 2 — T1 |
| vibhuka_db_alias | "gada_7_10" | "pravrajya_strongest" (DB alias to Pravrajya of the strongest planet, no fixed planet — Interp.) | q30 M9 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Gada (all grahas in two successive kendras) — variant 7th and 10th | T0 | BPHS 35.9; BJ 12.6 |
| 2 | Yavanas name the 7-10 variant "Vibhuka" | T1 | BJ 12.6 notes, Sastri 2nd ed. l.16590-16597; Chidambaram Iyer l.8417-8423; JP Sastri l.26999; Raman 300 l.9295-9306 (q29) |
| 3 | Every listed house occupied (equality reading) | T1 | audit_B decision 2 |
| 4 | "Vibhuka Pravrajya" with a planet (Saturn/Venus) | no source | label conflation in engine DB; no text links Vibhuka to Pravrajya (q29) |
| 5 | Pravrajya planet names: Venus = Cakradhara, Saturn = Nirgranthika; no "Vibhuka" | T0 | BPHS 79.2-3 (par7180 l.387-389); BJ 15.1; JP 15.15 |

## 4. Pseudocode

```
FUNCTION EVALUATE_VIBHUKA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "VIBHUKA.MISSING") END IF
    occupied = set of H(p) for p IN 7 grahas                         # nodes excluded as for all Nabhasa (batch B)
    IF occupied = [7,10] THEN RETURN RESULT("FORMED", TRUE, "Gada form 7-10 (Yavana name Vibhuka)", "VIBHUKA.F") END IF     # BJ 12.6 notes
    IF config.akriti_reading = "subset" AND occupied IS SUBSET OF [7,10] THEN RETURN RESULT("FORMED", TRUE, "subset (alt)", "VIBHUKA.S") END IF
    RETURN RESULT("NOT_FORMED", FALSE, occupied, "VIBHUKA.N")
END FUNCTION
# Not a Pravrajya yoga. The Pravrajya orders use the BJ 15.1 names (Saturn = Nirgrantha, Venus = Caraka); see the other Pravrajya files.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| VIBHUKA.MISSING | missing | both | INPUT_MISSING |
| VIBHUKA.F | grahas exactly in 7 and 10 | both | FORMED |
| VIBHUKA.S | subset option | both | FORMED (alt) |
| VIBHUKA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | Lagna Ar; Su, Me, Ve, Sa in Li (H7); Mo, Ma, Ju in Cp (H10) | occupied = [7,10] | FORMED | FORMED |
| T2 | one outside | same but Mercury in Sc (H8) | N | NOT_FORMED | NOT_FORMED |
| T3 | only H10 | all in Cp | equality N; subset S | NOT_FORMED | NOT_FORMED |
| T-MISS | missing | lagna_lon missing | MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Bhattotpala Vivriti Sanskrit for the Yavana names not in the library (q29).
- Engine (q29): Pravrajya dispatch and _check_vibhuka_pravrajya removed from audit_E and the DB entry dropped; audit_B adds _check_vibhuka (Gada 7-10, dispatch "vibhuka"/"vibhuka yoga") and replaces the DB entry with Nabhasa "Vibhuka". vibhuka_planet retired.
