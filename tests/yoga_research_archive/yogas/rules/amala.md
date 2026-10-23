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

## 2. Configuration options (named alternates)
| Option | Default (Arsha unless stated) | Alternates | Basis |
|---|---|---|---|
| amala_exclusive | TRUE (≥1 benefic, no malefic) | FALSE (JP: any benefic) | BPHS kevala — red-team A-3 Confirmed, T0 |
| amala_reference | "lagna_or_moon" | "lagna","moon" | BPHS 36.5-6; PD 6.19 — T0 |
| amala_moon_as_benefic | TRUE | FALSE (Moon by paksha per P3) | engine option (audit_A 0002) — T3 |
| amala_reference_combiner | "or" | "and" (both lagna and moon) | red-team A-3 edition choice — T2 |
| amala_include_nodes | FALSE (SEVEN_GRAHAS) | TRUE (nodes in the 10th break exclusivity; engine PLANETS_LIST) | undetermined, no verse — T3 |

## 3. Evidence table
| # | Rule / node | Tier | Citation |
|---|---|---|---|
| 1 | Only benefic(s) in 10th from Lagna or Moon | T0 | BPHS 36.5-6; PD 6.19 (audit_A row 2) |
| 2 | ALT: a benefic in 10th (no "exclusively") | T0 | JP 7.118-119 (progress_A_pass1) |
| 3 | Moon-as-benefic switch | T3 | audit_A 0002 |
| 4 | Waning (kshina) Moon is a malefic | T0 | BPHS 3.11 — supports paksha test for the Moon (mismatches #1) |

## 4. Pseudocode

```
FUNCTION EVALUATE_AMALA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR NOT PRESENT(lon_moon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "AMALA.P0") END IF
    SET refs TO reference signs per config.amala_reference
    FOR EACH r IN refs (Lagna first, then Moon)
        SET occ TO ALL p IN SEVEN_GRAHAS WITH p <> body_of(r) AND HOUSE_FROM(r, SIGN(lon_p)) = 10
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

## 7. Gaps / owner decisions
- RESOLVED: BPHS default (only benefics, ≥1, no malefic — red-team A-3 Confirmed); JP "any" is option; reference lagna OR moon default, AND as option (A-3 Downgrade).
- No retrograde, combustion, degree/orb, nakshatra/pada or avastha qualifier is stated for this yoga in any text read (audit qualifier sweep); such nodes are deliberately absent and tests pin that they are ignored.
- Engine: Moon benefic only if waxing; nodes counted; Mercury unconditionally benefic (BPHS 3.11 supports the rule); no reference/combiner options (mismatches #1-3).
