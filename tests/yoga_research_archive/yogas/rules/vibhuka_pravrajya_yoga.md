# Vibhuka Pravrajya Yoga  (batch E)
- **Status:** DEFINED (T0 rule; T3 label)
- **Engine method / dispatch (audit):** see inventory.md
- **Primitives used:** P1, P5, P8, STRONG(q09) (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon of the 7 grahas | formation | INPUT_MISSING |
| shadbala virupas per graha | STRONG (q09) | INPUT_MISSING when strength_mode = "shadbala" |
| combust/war flags | WITH mode | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| strength_mode | "shadbala" (BPHS 27.32-33 minimums; q09) | "positional" (own/MT/exalted, or kendra; not combust) — T2 | q09 — T0 |
| pravrajya_kendra_trikona | FALSE | TRUE (group in kendra/trikona, JP 15.15; PD 27.8) | T0 alt |
| pravrajya_war_mode | "bphs_79_10" | "bj_15_2" (defeated AND aspected) | T0 alt |
| pravrajya_jataka_tattva | FALSE | TRUE (JT bhangas, OCR-garbled sutra nos.) | T2 |
| vibhuka_planet | "Saturn" (engine DB key) | "Venus" (audit_E label) | no text names Vibhuka; T3 either way |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | ≥4 strong grahas in one sign | T0 | BPHS 79.2; BJ 15.1; Saravali 20.1 |
| 2 | Type = strongest member | T0 | BPHS 79.3 |
| 3 | Label "Vibhuka" ↔ Saturn | T3 (no source) | DB key only; audit_E pass 5 E-3 |
| 4 | Combust strongest → not formed | T0 | BPHS 79.4; BJ 15.2 |
| 5 | War-defeated → not formed | T0 | BPHS 79.10; ALT BJ 15.2 |
| 6 | STRONG | T0 | q09; BPHS 27.32-33 |

## 4. Pseudocode

```
FUNCTION EVALUATE_VIBHUKA(chart, config, mode)
    IF ANY input NOT PRESENT IN [lon of 7 grahas, shadbala] THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "VIBHUKA.MISSING") END IF
    target = Saturn (or config.vibhuka_planet)
    FOR EACH sign s: G = [p IN 7 grahas with SIGN(p)=s AND STRONG(p)]        # BPHS 79.2; BJ 15.1 order; q14
    pick s with COUNT(G) >= 4; IF none THEN RETURN RESULT("NOT_FORMED", FALSE, "no 4-strong group", "VIBHUKA.N0") END IF
    IF config.pravrajya_kendra_trikona AND H(s) NOT IN [1,4,5,7,9,10] THEN RETURN RESULT("NOT_FORMED", FALSE, "group not kendra/kona", "VIBHUKA.N1") END IF
    top = argmax shadbala over G                                  # BPHS 79.3; tie → multiple_orders (79.12-13)
    IF target NOT IN top THEN RETURN RESULT("NOT_FORMED", FALSE, top, "VIBHUKA.N2") END IF
    IF mode = "WITH" THEN
        IF COMBUST(target) THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "combust: devoted, uninitiated", "VIBHUKA.C1") END IF     # BPHS 79.4; BJ 15.2
        IF WAR_DEFEATED(target) AND (config.pravrajya_war_mode = "bphs_79_10" OR ASPECTED_BY_OTHERS(target)) THEN
            RETURN RESULT("FORMED_CANCELLED", FALSE, "defeated in war", "VIBHUKA.C2") END IF                                         # BPHS 79.10
    END IF
    RETURN RESULT("FORMED", TRUE, ORDER(target), "VIBHUKA.F")      # BPHS 79.2-3 order names
END FUNCTION
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| VIBHUKA.MISSING | any required input missing | both | INPUT_MISSING |
| VIBHUKA.N0 | no sign with ≥4 strong grahas | both | NOT_FORMED |
| VIBHUKA.N1 | kendra/kona option fails | both | NOT_FORMED |
| VIBHUKA.N2 | target not strongest | both | NOT_FORMED |
| VIBHUKA.C1 | target combust | WITH | FORMED_CANCELLED |
| VIBHUKA.C2 | target war-defeated | WITH | FORMED_CANCELLED |
| VIBHUKA.F | else | both | FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | formed | 4 strong grahas in Sg incl. Saturn with the highest shadbala; Saturn not combust | gate, top, no cancel | FORMED | FORMED |
| T2 | combust | as T1 but Saturn within its combustion orb (P5) | WITHOUT ignores; WITH C1 | FORMED | FORMED_CANCELLED |
| T3 | three only | 3 strong grahas in one sign | N0 | NOT_FORMED | NOT_FORMED |
| T-MISS | missing input | lon of 7 grahas missing | P8 → VIBHUKA.MISSING | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- Name ↔ planet mapping is not textual (E-3); the order name (BPHS 79.2-3) is reported instead.
