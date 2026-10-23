# amala  (batch A)
- **Status:** DEFINED (T0)
- **Engine method / dispatch (audit):** _check_amala (audit_A row 2, patch 0002)
- **Primitives used:** SIGN, HOUSE_FROM, IS_BENEFIC (see `primitives.md`)
- **Mode contract:** P0 EVALUATE_BOTH — this file is evaluated WITH and WITHOUT cancellations and both results are reported.

## 1. Inputs
| Input | Required by | Missing → |
|---|---|---|
| lagna_lon | house refs | INPUT_MISSING |
| lon_moon | formation | INPUT_MISSING |
| lon of all SEVEN_GRAHAS | occupancy tests (P8) | INPUT_MISSING |
| lon_rahu, lon_ketu | occupancy when amala_occupants = grahas_plus_nodes | INPUT_MISSING |

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| amala_exclusive | TRUE (≥1 benefic, no malefic) | FALSE (JP: any benefic) | BPHS kevala — red-team A-3 Confirmed, T0 |
| amala_reference | "lagna_or_moon" | "lagna", "moon" | JP 7.119 "lagnAdvA chandralagnAdvA"; BPHS 36.5 "tathA" — T0 (default), options T2 |
| amala_moon_as_benefic | FALSE (Moon by paksha, P3; waning Moon is krura) | TRUE (Moon always benefic) — no source, T3 | BPHS 3.11; PD l.192; JP 2.9; BJ 2.5 — T0 |
| amala_reference_combiner | "or" | "and" (both lagna and moon) | JP 7.119 explicit vA — T0 default; "and" red-team A-3, T2 |
| amala_occupants | "grahas_plus_nodes" (Rahu/Ketu in the 10th break exclusivity) | "seven_grahas" (BJ 2.5 papa list omits nodes — T1) | BPHS 36.5 "kevalaiH shubhaiH" + BPHS 3.11 "rAhuketavaH krUrAH" — T0 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Only benefic(s) in 10th from Lagna or Moon | T0 | BPHS 36.5-6; PD 6.19 (audit_A row 2) |
| 2 | ALT: a benefic in 10th (no "exclusively") | T0 | JP 7.118-119 (progress_A_pass1) |
| 3 | Moon-as-benefic switch | T3 | audit_A 0002 |
| 4 | Waning Moon is a malefic | T0 | BPHS 3.11 (par0110 l.139-140); PD l.192; JP 2.9 (l.234); BJ 2.5 (GRETIL l.124) |
| 5 | Rahu and Ketu are krura, so a node in the 10th breaks "kevala" | T0 | BPHS 3.11 + 36.5 (par3140 l.547-548) |
| 6 | Mercury malefic when joined with a malefic | T0 | BPHS 3.11 "krUraH krUrayuto budhaH" |
| 7 | JP: any benefic in the 10th (nodes irrelevant) | T0 | JP 7.118-119 (l.1857-1859) |

## 4. Pseudocode

```
FUNCTION EVALUATE_AMALA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR NOT PRESENT(lon_moon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "AMALA.P0") END IF
    SET refs TO reference signs per config.amala_reference
    FOR EACH r IN refs (Lagna first, then Moon)
        SET occ TO ALL p IN (SEVEN_GRAHAS + ([Rahu, Ketu] IF config.amala_occupants = "grahas_plus_nodes")) WITH p <> body_of(r) AND HOUSE_FROM(r, SIGN(lon_p)) = 10
        SET ben TO ALL p IN occ WITH (IS_BENEFIC(p) OR (p = Moon AND config.amala_moon_as_benefic))
        IF COUNT(ben) >= 1 AND (config.amala_exclusive = FALSE OR COUNT(ben) = COUNT(occ)) THEN
            RETURN RESULT("FORMED", TRUE, (r, ben), "AMALA.P1_" + r)
        END IF
    END FOR
    IF ANY r HAD COUNT(ben) >= 1 THEN RETURN RESULT("NOT_FORMED", FALSE, "malefic shares the 10th", "AMALA.P2") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "no benefic in 10th", "AMALA.P3")
END FUNCTION
# Exclusivity is a formation condition. No cancellation verse: WITH = WITHOUT.
```

## 5. Decision table (every terminal path)
| Path | Conditions (in priority order) | Mode | RESULT |
|---|---|---|---|
| AMALA.P0 | missing | both | INPUT_MISSING |
| AMALA.P1_lagna | benefic(s) in 10th from Lagna and (non-exclusive or no malefic) | both | FORMED |
| AMALA.P1_moon | same from Moon | both | FORMED |
| AMALA.P2 | benefic present but malefic too, exclusive on | both | NOT_FORMED |
| AMALA.P3 | no benefic in any 10th | both | NOT_FORMED |

## 6. Edge-case tests with hand traces
Charts list longitudes in sidereal degrees; signs 0=Aries. Unlisted planets are placed so as not to interfere and are stated in the trace when relevant.

| Test | Category | Chart | Hand trace | Expected WITHOUT | Expected WITH |
|---|---|---|---|---|---|
| T1 | 0°/360 | Lagna 270.0 Capricorn; Venus 180.0 Libra; Moon 0.0 Aries; no other planet in Libra | Libra = HOUSE_FROM(9,6)=10 → Venus benefic, alone | FORMED P1_lagna | same |
| T2 | exclusive | T1 + Saturn 200 Libra | occ={V,Sa}, exclusive → fail from Lagna; check Moon ref | NOT_FORMED P2 unless Moon ref passes | same |
| T3 | exclusive off | T2, amala_exclusive=FALSE | ben≥1 | FORMED P1_lagna | same |
| T4 | cusp | Lagna 269.9999 Sagittarius; Venus 180.0 Libra | HOUSE_FROM(8,6)=11 → not 10th from Lagna | NOT_FORMED (from Lagna) | same |
| T5 | Mercury association | Mercury alone in 10th but joined Mars there | Mercury malefic, Mars malefic → ben empty | NOT_FORMED P3 | same |
| T-MISS | missing input | lagna_lon missing | P8 → AMALA.P0 | INPUT_MISSING | INPUT_MISSING |
| T-NODE | node in 10th | Lagna Ar; Ju Cp (H10); Ra Cp; Moon elsewhere with no benefic in its 10th | default grahas_plus_nodes → Rahu breaks; seven_grahas → FORMED | NOT_FORMED | NOT_FORMED |
| T-KSHINA | waning Moon in 10th | Lagna Ar; Ve + waning Moon in Cp | default: Moon krura → breaks | NOT_FORMED | NOT_FORMED |

## 7. Gaps / owner decisions
- RESOLVED: BPHS default (only benefics, ≥1, no malefic — red-team A-3 Confirmed); JP "any" is option; reference lagna OR moon default, AND as option (A-3 Downgrade).
- No retrograde, combustion, degree/orb, nakshatra/pada or avastha qualifier is stated for this yoga in any text read (audit qualifier sweep); such nodes are deliberately absent and tests pin that they are ignored.
- Engine: Moon and nodes handled as in this rule (q30 M1-M2); engine Mercury is static benefic (should follow BPHS 3.11); engine lacks reference/combiner options.
- No PD or Saravali Amala definition verse found (q30).
