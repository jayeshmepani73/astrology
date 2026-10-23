# bhadra yoga  (batch A)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_mahapurusha (single implementation, audit_A 0004)
- **Primitives used:** PRESENT, SIGN, HOUSE_FROM, KENDRA, OWN/EXALTED/MOOLATRIKONA, COMBUST, RETROGRADE, STRONG_MAHAPURUSHA (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lon_mercury | formation | INPUT_MISSING |
| lagna_lon | house refs | INPUT_MISSING |
| lon_moon | only if mahapurusha_from_moon | INPUT_MISSING |
| lon_sun | COMBUST | if mahapurusha_combust_gate: INPUT_MISSING |
| planetary_states (combust, retrograde, speed) | COMBUST / RETROGRADE | fallback to P5 orb computation; if lon_sun missing → INPUT_MISSING |
| shadbala (virupas) of the planet | STRONG (q09) | INPUT_MISSING when strength_mode = shadbala |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| mahapurusha_from_moon | FALSE (kendra from Lagna only) | TRUE: kendra from Lagna OR Moon | PD 6.4 [V] (audit_A) — T0 alt |
| mahapurusha_combust_gate | FALSE | TRUE (combust ⇒ not "bali") | option per red-team A-12 — T1 |
| include_moolatrikona | TRUE | FALSE | JP 7.59 [V]; no practical effect (every MT sign is also own) — T0 |
| strength_mode | "shadbala" (STRONG: BPHS 27.32-33 minimums) | "positional"; "none" (kendra+dignity only) | q09 — T0 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Mercury in own or exaltation sign | T2/T0 | BPHS 75.1 [S, secondary only]; PD 6.1 [V]; JP 7.59 [V] (audit_A rows 5–9) |
| 2 | in kendra from Lagna | T0 | PD 6.1 [V]; JP 7.59 [V] |
| 3 | ALT kendra from Moon | T0 | PD 6.4 [V] |
| 4 | "strong" (bali / balishtha) | T2/T0 | BPHS 75.1 [S]; JP 7.59 [V] |
| 5 | strong := NOT COMBUST | T1/T4 | audit_A_trees MP node 3 — "interpretation, no verse for combust per se" |
| 6 | combust orb values incl. retrograde orbs (Mercury 12, Venus 8) | T3 | engine constants; no verse (primitives P5) |
| 7 | Retrograde: no formation effect except via retrograde combust orb | T3 | audit_A_trees MP node 4 |

## 4. Pseudocode

```
FUNCTION EVALUATE_BHADRA(chart, config, mode)
    IF NOT PRESENT(lon_mercury) OR NOT PRESENT(lagna_lon) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "BHADRA.P0") END IF
    SET dignity_ok TO OWN(Mercury) OR EXALTED(Mercury) OR (config.include_moolatrikona AND MOOLATRIKONA(Mercury))
    IF NOT dignity_ok THEN RETURN RESULT("NOT_FORMED", FALSE, sign_of_mercury, "BHADRA.P1") END IF
    SET kendra_lagna TO HOUSE_FROM(SIGN(lagna_lon), SIGN(lon_mercury)) IN KENDRA
    SET kendra_moon TO FALSE
    IF config.mahapurusha_from_moon = TRUE THEN
        IF NOT PRESENT(lon_moon) THEN RETURN RESULT("INPUT_MISSING", FALSE, "lon_moon", "BHADRA.P0m") END IF
        SET kendra_moon TO HOUSE_FROM(SIGN(lon_moon), SIGN(lon_mercury)) IN KENDRA
    END IF
    IF NOT (kendra_lagna OR kendra_moon) THEN RETURN RESULT("NOT_FORMED", FALSE, houses, "BHADRA.P2") END IF
    IF config.mahapurusha_combust_gate = TRUE THEN
        IF NOT PRESENT(lon_sun) AND state_combust_missing THEN RETURN RESULT("INPUT_MISSING", FALSE, "lon_sun", "BHADRA.P0s") END IF
        IF COMBUST(Mercury, chart, config) THEN RETURN RESULT("NOT_FORMED", FALSE, "not strong: combust", "BHADRA.P3") END IF
    END IF
    IF kendra_lagna THEN RETURN RESULT("FORMED", TRUE, (dignity, house_from_lagna), "BHADRA.P4")
    ELSE RETURN RESULT("FORMED", TRUE, (dignity, house_from_moon), "BHADRA.P5")
    END IF
END FUNCTION
# The combust gate is a FORMATION condition ("balibhih"), not a cancellation: it runs in both modes.
# No cancellation verse exists in the input set; WITH = WITHOUT.
# Recheck 2026-10-23: STRONG_MAHAPURUSHA(p) = STRONG(p) (shadbala ≥ BPHS 27.32-33 minimum, q09);
#   AND NOT COMBUST(p) only if config.mahapurusha_combust_gate = TRUE.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| BHADRA.P0/P0m/P0s | required longitude missing | both | INPUT_MISSING |
| BHADRA.P1 | not own/exalted/MT | both | NOT_FORMED |
| BHADRA.P2 | not in kendra (Lagna, or Moon if option) | both | NOT_FORMED |
| BHADRA.P3 | combust AND gate on | both | NOT_FORMED (not strong) |
| BHADRA.P4 | dignity AND kendra from Lagna AND (not combust OR gate off) | both | FORMED (from Lagna) |
| BHADRA.P5 | dignity AND kendra only from Moon (option) | both | FORMED (from Moon) |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | sign cusp | Lagna 0.0 Aries; Mercury at last degree of an own/exalt sign that is a kendra (e.g. 29.9999 of that sign); Sun 120° away | dignity_ok TRUE; kendra TRUE; not combust | FORMED P4 | FORMED P4 |
| T2 | cusp just past | same but Mercury at next sign 0.0 | SIGN changes → dignity or kendra fails (unless next sign also qualifies) | NOT_FORMED P1/P2 | same |
| T3 | combust borderline | qualifying placement; ANG_SEP(planet,Sun) = orb exactly | COMBUST uses strict <  → FALSE | FORMED P4 | FORMED P4 |
| T4 | combust inside | ANG_SEP = orb − 0.0001 | COMBUST TRUE, gate on | NOT_FORMED P3 | NOT_FORMED P3 |
| T5 | retrograde orb | retrograde Mercury (retro orb 12) ANG_SEP between retro and direct orbs | orb switches when RETROGRADE and table has entry | depends on table: NOT_FORMED if retro orb larger and sep inside | same |
| T6 | 0°/360 combust wrap | planet 359.5, Sun 0.5 | ANG_SEP=1.0 (not 359.0) → combust | NOT_FORMED P3 if placement qualifies | same |
| T7 | from-Moon option | planet in own sign in 11th from Lagna but 4th from Moon; option TRUE | kendra_moon TRUE | FORMED P5 | FORMED P5 |
| T-MISS | missing input | lon_mercury missing | P8 → BHADRA.P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- RECHECK: BPHS Santhanam OCR is in the library (yoga_sources/bphs); Mahapurusha chapter located — tier stays T0 for the kendra+own/exalted rule.
- RESOLVED (T0): "bali/balishtha" = STRONG(p) by BPHS 27.32-33 shadbala minimums (q09); combust gate is an option (default FALSE).
- RESOLVED (T0): Mercury orb 14° (Surya Siddhanta 9.8; q16) — the DB 7° is the Tajika deeptamsa, not a combustion orb. Only used if the combust option is on.
- No dignity cancellation (e.g. neecha-bhanga interplay) in source; none modelled.
