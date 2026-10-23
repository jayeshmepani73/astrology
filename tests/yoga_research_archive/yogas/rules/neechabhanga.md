# neechabhanga  (batch C)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_neechabhanga (C02, C16)
- **Primitives used:** DEBILITATED, LORD, H, HOUSE_FROM, KENDRA, DUSTHANA, GRAHA_ASPECTS, SEVEN_GRAHAS (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

> DEFINED from PD 7.26-30. A formation, evaluated identically WITH and WITHOUT (q20). Debility-lifting for OTHER yogas is a WITH-mode flag. JP 7.13/7.14 in Sastri numbering = e-text 7.23/7.24.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs, lordship | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | lordship / placement | INPUT_MISSING |
| dignity table | debilitation/exaltation signs | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| nb_include_exalted_here_variant | FALSE | TRUE: the planet exalted in p's sign is in kendra ("according to some", translator note — old engine rule 2) | audit_C §2 OPT a, C16 — T2 |
| nb_include_self_in_kendra | FALSE | TRUE: p itself in kendra from Lagna/Moon (translator note) | audit_C §2 OPT b, C16 — T2 |
| nb_include_r4 | FALSE | TRUE (PD 7.28 general raja-yoga verse applied to NB) | red-team C-2 Downgrade — T2 |
| nb_retro_counts | FALSE | TRUE | no bhanga verse — T3 |
| pd727_reference | "lagna_or_moon" (Interp.: reference stated by neighbouring PD 7.26/7.29) | "lagna" (q20 conservative reading), "mutual" (Sastri English, T2) | PD 7.27 e-text l.709-710 states no reference — Interp. (q30 M8, supersedes q20) |
| include_pd_7_30 | FALSE | TRUE (both or one lord in kendra; reference = pd727_reference) | PD 7.30 e-text l.717-718 — T0 verse; reference Interp. |
| include_jp_7_14 | FALSE | TRUE (navamsa-lord variant) | JP 7.14 in Sastri numbering = e-text jAtakapArijAtaH.itx 7.24 (l.1579-1580) — T0 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Applies to grahas Sun..Saturn with dignity Debilitated; nodes excluded | T0 (absence) | audit_C §2 |
| 2 | R1 debilitation-sign lord OR exaltation-sign lord in kendra from Moon or Lagna | T0 | PD 7.26 (e-text l.707-708), 7.29 (l.713-716); JP 7.13 = e-text 7.23 (l.1577-1578, same verse as PD 7.26) |
| 3 | R2 both lords in kendra (chakravarti); reference unstated → Lagna or Moon | T0 verse / Interp. reference | PD 7.27 e-text l.709-710 — no "mutual", no reference point; default from PD 7.26/7.29 (q30 M8) |
| 4 | "Mutual kendra" reading | T2 | Sastri English translation only (option) |
| 5 | PD 7.30 both-or-one variant | T0 | PD 7.30 e-text l.717-718 (option) |
| 6 | JP 7.14 navamsa-lord variant | T0 | JP 7.14 (Sastri numbering) = e-text 7.24, l.1579-1580 (option) |
| 7 | R4 p aspected by its sign lord (option) | T2 | PD 7.28 — extension (red-team C-2) |
| 8 | strength+: p not in 6/8/12 | T0 | PD 7.28 second half "susthAna" |
| 9 | OPT a/b | T2 | translator note on PD 7.26 |
| 10 | Formation, both modes | T1 | q20 |
| 11 | BPHS / Saravali | no source | q20 OCR search |

## 4. Pseudocode

```
FUNCTION EVALUATE_NEECHABHANGA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "NB.P0") END IF
    SET deb TO ALL p IN SEVEN_GRAHAS WITH DEBILITATED(p)
    IF COUNT(deb) = 0 THEN RETURN RESULT("NOT_FORMED", FALSE, "no debilitated graha", "NB.P1") END IF
    # q20: a raja yoga FORMATION (each verse ends "rAjA / chakravartI bhavet") → identical in WITH and WITHOUT
    SET out TO EMPTY
    FOR EACH p IN deb
        SET dl TO LORD(SIGN(lon_p))                       # lord of the debilitation sign
        SET xl TO LORD(EXALTATION_SIGN(p))                # lord of p's exaltation sign
        SET fired TO EMPTY
        IF IN_KENDRA_REF(dl, "lagna_or_moon") OR IN_KENDRA_REF(xl, "lagna_or_moon") THEN APPEND "R1" TO fired END IF      # PD 7.26, 7.29 "chandralagnAd ... kendravartI"
        IF IN_KENDRA_REF(dl, config.pd727_reference) AND IN_KENDRA_REF(xl, config.pd727_reference) THEN APPEND "R2" TO fired END IF   # PD 7.27 both lords "kendre" (chakravarti grade)
        IF config.include_pd_7_30 AND (IN_KENDRA_REF(dl, config.pd727_reference) OR IN_KENDRA_REF(xl, config.pd727_reference)) THEN APPEND "R1_PD730" TO fired END IF  # PD 7.30 "dvAv eka eva vA"
        IF config.include_jp_7_14 AND (H(LORD(D9SIGN(p))) IN [1,5,9,4,7,10] OR SIGN(lagna) IN movable) THEN APPEND "JP714" TO fired END IF  # JP 7.14 (Sastri) = e-text 7.24: navamsa lord in kona/kendra, or movable lagna
        IF config.nb_include_r4 AND dl <> p AND GRAHA_ASPECTS(dl, p) THEN APPEND "R4" TO fired END IF              # PD 7.28 extension (red-team C-2)
        IF config.nb_include_exalted_here_variant AND IN_KENDRA_REF(PLANET_EXALTED_IN(SIGN(lon_p)), "lagna_or_moon") THEN APPEND "OPT_A" TO fired END IF
        IF config.nb_include_self_in_kendra AND IN_KENDRA_REF(p, "lagna_or_moon") THEN APPEND "OPT_B" TO fired END IF
        SET strength_plus TO "R4" IN fired AND H(p) NOT IN DUSTHANA                                                 # PD 7.28 second half
        APPEND (p, fired, strength_plus) TO out
    END FOR
    IF EXISTS entry IN out WITH COUNT(entry.fired) > 0 THEN RETURN RESULT("FORMED", TRUE, out, "NB.P3") END IF
    RETURN RESULT("NOT_FORMED", FALSE, out, "NB.P4")
END FUNCTION
# IN_KENDRA_REF(x, "lagna") = H(x) IN KENDRA; "moon" = HOUSE_FROM(SIGN(lon_moon), SIGN(lon_x)) IN KENDRA; "lagna_or_moon" = either;
# "mutual" = HOUSE_FROM(SIGN(lon_dl), SIGN(lon_xl)) IN KENDRA (Sastri's English only).
# Output flag debility_cancelled(p) = COUNT(fired) > 0, consumed by other yogas only in WITH mode (q20, nb_lifts_debility_gates).
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| NB.P0 | missing | both | INPUT_MISSING |
| NB.P1 | no debilitated graha | both | NOT_FORMED |
| NB.P3 | ≥1 rule fires for some graha | both | FORMED (per-graha rule list; R2 = chakravarti grade) |
| NB.P4 | none fires | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | R1 + R2 | Lagna Ar; Sun 190 Li (debilitated); dl Venus 280 Cp (H10); xl Mars 100 Cn (H4); Moon 10 Ar | R1; R2 both in kendra from Lagna | FORMED P3 [Sun: R1,R2] | same |
| T2 | R1 via Moon only | Lagna Ar; Sun 190 Li; Venus 70 Ge (H3); Mars 40 Ta (H2); Moon 160 Vi | Venus is 10th from Moon → R1; R2 (lagna) fails | FORMED P3 [R1] | same |
| T2b | R2 from Moon only | Lagna Ar; Sun 190 Li; Moon 160 Vi; Venus 70 Ge (10th from Vi); Mars 250 Sg (4th from Vi) | both lords in kendra from Moon, not from Lagna → default R2 fires; pd727_reference = lagna → R1 only | FORMED P3 [R1,R2] | same |
| T3 | mutual only | Lagna Ar; Sun 190 Li; Venus 70 Ge (H3), Mars 340 Pi (H12); Moon 10 Ar | Ge→Pi = 10 (mutual kendra); neither lord in kendra from Lagna or Moon → R1 no, R2 no; pd727_reference = mutual → R2 | NOT_FORMED P4 (default) / FORMED P3 (mutual) | same |
| T4 | 0° boundary | Saturn 0.0 Ar (debilitated); Mars 95 Cn (H4); Venus 200 Li (H7) | SIGN(0.0)=0; R1, R2 | FORMED P3 | same |
| T5 | node | Rahu in "debilitation" sign | nodes excluded | NOT_FORMED P1 | same |
| T6 | cusp | Sun 179.9999 Vi vs 180.0 Li | only 180.0 debilitated | P1 vs rules | same |
| T-MISS | missing | lagna_lon missing | P0 | INPUT_MISSING | INPUT_MISSING |

## 7. Gaps / owner decisions
- JP 7.14 option: the second half ("tadbhAvape charagR^ihAMshasamanvite") is modelled loosely; refine if enabled.
- RESOLVED: no bhanga verse; option nb_retro_counts (default FALSE). PD 4.5 calls retrograde planets strong but names no bhanga — T2.
- Engine pd727_reference default "lagna" now differs from the rule default lagna_or_moon (q30 M8).
