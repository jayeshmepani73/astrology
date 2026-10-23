# Shashta-Varsha Mrityu Yoga  (batch E)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P3, P4.1, P8 (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | houses (whole sign) | INPUT_MISSING |
| lon of the 7 grahas | formation | INPUT_MISSING |
| D9 Saturn | s2 | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| shashta_mode | "garga_1_7" | "saravali_10_8" (literal never fires), "jp_4_44", "any" | GH 1.7 = Pathak 1.5 — T0, only satisfiable verified verse (q30 M10) |
| shashta_garga_houses | [2,6,8] (Sanskrit "dvitIyakaH") | [6,8,12] (Pathak Hindi) | GH Pathak l.308-309 vs l.313-315 — T0 vs T2 |
| saravali_benefics | "all" (literal) | "capable" (Jupiter, plus Moon by paksha — emendation, Interp.) | q30 M10 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Venus Cn/Le aspected by Jupiter and Mercury, in 6/8/12 | T0 (literal reading impossible: Mercury cannot aspect Venus) | Saravali 10.8 = JB 15.17 |
| 2 | Saturn in Cancer navamsa aspected by Moon, L1 aspected by Moon | T0 | JP 4.44 |
| 3 | Jupiter in Mars sign in 2/6/8 | T0 | Garga Hora 1.7 (verifies DB rule) |
| 4 | Jupiter in a Mars sign in 2/6/8 → death in 6th year | T0 | Garga Hora Pathak 1.5 (l.308-309, OCR); English 1.7 (l.380-382, PDF p.7) |
| 5 | Saravali verse number | T1 | 10.9 in Nirnaya Sagar 1907 (l.1722-1723); Santhanam numbering not checked |

## 4. Pseudocode

```
FUNCTION EVALUATE_SHASHTA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lagna_lon, lon of 7 grahas, D9] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SHASHTA.MISSING") END IF
    s1 = SIGN(Venus) IN [Cancer,Leo] AND ASPECTS(Jupiter, H(Venus)) AND ASPECTS(Mercury, H(Venus)) AND H(Venus) IN [6,8,12]   # Saravali 10.8 engine = 10.9 (1907 ed.); literal "all benefics" incl. Mercury: impossible
    s2 = D9SIGN(Saturn)=Cancer AND ASPECTS(Moon, H(Saturn)) AND ASPECTS(Moon, H(LORD(1)))          # JP 4.44
    s3 = SIGN(Jupiter) IN [Aries,Scorpio] AND H(Jupiter) IN config.shashta_garga_houses                # Garga Hora 1.7 (English) = 1.5 (Pathak) "ShaShThAShTama dvitIyakaH"
    pick by config.shashta_mode: "saravali_10_8" → s1; "jp_4_44" → s2; "garga_1_7" → s3; "any" → s1 OR s2 OR s3
    IF picked THEN RETURN RESULT("FORMED", TRUE, which, "SHASHTA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "SHASHTA.N")
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| SHASHTA.MISSING | any required input missing | both | INPUT_MISSING |
| SHASHTA.F | selected branch true | both | FORMED |
| SHASHTA.N | else | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | garga | Lagna Ge; Ju 215 (Sc=H6); mode garga_1_7 | s3 | FORMED | FORMED |
| T2 | default saravali | same chart, default mode | s1 false | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lagna_lon missing | P8 → SHASHTA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Owner decision resolved: default changed to garga_1_7 because Saravali 10.8 read literally can never fire (T0 fact); DB rule matches GH 1.7.
- Engine default still saravali_10_8; code must change to garga_1_7 (q30 M10).
- Saravali renaming 10.8 → 10.9 pending a Santhanam numbering check.
