# Shared primitives for yoga rule architectures (batches A–G)

Every yoga file refers to the primitives below **by name**. A primitive used by a yoga is never redefined inside that yoga file.

**Sources.** Only the project inputs were used: `/workspace/research/yogas/inventory.md`, `audit_A.md`, `audit_A_trees.md`, `progress_A_pass1.md`, `audit_B.md`, `audit_C.md`, `audit_E.md`, `audit_F.md`, `audit_G.md`, and the downloads in `/workspace/research/yoga_sources/`. `/workspace/research/yoga_sources/index.md` **did not exist** when this was written; the source library only had `map.tsv`, `downloads.tsv` and raw OCR/PDFs for Hora Sara, Manasagari, Sarvartha Chintamani, Uttara Kalamrita and Jaimini. A citation below means "as quoted or located in the named audit". "no source" means nothing in the input set states it.

**Evidence tiers.** T0 = primary verse, read (audit marked [V] / "Read"). T1 = necessary inference: a number that operationalises qualitative text. T2 = secondary: a verse quoted by a secondary site, a translator note, a modern author (Raman, Rangacharya), or a verse located but not read ([S]/[L]). T3 = convention: an engine constant or project convention with no verse. T4 = contested: texts disagree and the owner must decide.

---

## P0. Evaluation-mode contract (owner rule)

```
FUNCTION EVALUATE_BOTH(yoga_function, chart, config)
    SET with_result TO yoga_function(chart, config, "WITH_CANCELLATIONS")
    SET without_result TO yoga_function(chart, config, "WITHOUT_CANCELLATIONS")
    RETURN REPORT(with_result, without_result, LIST_OF_FIRED_CANCELLATIONS(with_result))
END FUNCTION
```
- WITHOUT_CANCELLATIONS: formation conditions only. Every node tagged CANCELLATION / BHANGA / EXCEPTION / OVERRIDE is skipped.
- WITH_CANCELLATIONS: every cancellation whose `config` switch is on is evaluated, in the numbered priority order given in the yoga file.
- **Formation exclusions are not cancellations.** They run in both modes. Examples: GK "Jupiter not debilitated" (BPHS 36.4) and Kendra-Kona "lord also owns 6/8/12" (BPHS 34.15). The yoga file says which kind each node is.
- RESULT(status, valid, computed_value, reason)
  - status ∈ {FORMED, FORMED_CANCELLED, NOT_FORMED, INPUT_MISSING, NOT_EVALUABLE_NO_SOURCE, SUPPRESSED_BY_PRECEDENCE}
  - valid is TRUE only for FORMED.
  - computed_value holds the yoga's own payload (houses, planets, grade). Nothing is rounded.
  - reason is a unique path ID such as `ADHI.P3`.

## P1. Longitude, sign, house (0° and 360° handling)

| Name | Definition | Tier | Citation |
|---|---|---|---|
| PRESENT(x) | TRUE when the value **is not missing**. A longitude of exactly 0.0 is PRESENT. A falsy test (`if not lon`) is forbidden | T0 (defect) | audit_A Systemic 1; audit_C G2 (a missing planet defaulted to 0.0) |
| NORM(lon) | lon − 360 × FLOOR(lon / 360), giving a value in [0, 360) (closed at 0, open at 360). An input of 360.0 → 0.0; −0.0 → 0.0 | T1 | no source (arithmetic) |
| SIGN(lon) | FLOOR(NORM(lon) / 30), an integer 0..11, 0 = Aries. Cusp: 29.999…° → 0 (Aries); 30.0° → 1 (Taurus). The lower bound of a sign is closed and the upper bound open | T1 | no source (arithmetic) |
| DEG_IN_SIGN(lon) | NORM(lon) − 30 × SIGN(lon), in [0, 30) | T1 | audit_F G6 (degrees within sign, no rounding) |
| HOUSE_FROM(ref_sign, sign) | ((sign − ref_sign) MOD 12) + 1, giving 1..12. Whole-sign, inclusive count | T0 | audit_C notation "H(p) = house from lagna (inclusive count)"; audit_B N0 (whole-sign) |
| H(p) | HOUSE_FROM(SIGN(lagna_lon), SIGN(lon_p)) | T0 | audit_C |
| ANG_SEP(a, b) | d = NORM(a − b); RETURN MIN(d, 360 − d), in [0, 180]. So 359.5° to 0.5° is 1.0° | T1 | no source (arithmetic) |
| ELONGATION(moon, sun) | NORM(moon − sun), in [0, 360) | T1 | audit_B OPEN-B2 |
| NAKSHATRA(lon) | FLOOR(NORM(lon) / (360/27)), 0..26. Each span is exactly 13°20' (40/3°). Use exact rationals; never 13.33 | T1 | no source |
| PADA(lon) | FLOOR(NORM(lon) / (10/3)) MOD 4 + 1. Span exactly 3°20' | T1 | no source |
| NAVAMSA_SIGN(lon) | FLOOR(NORM(lon) × 9 / 30) MOD 12 | T0 (formula) | audit_C §13 (old fallback `lon % 30` was wrong) |
| KENDRA | houses {1,4,7,10} | T0 | audit_C notation |
| TRIKONA | {1,5,9} | T0 | audit_C notation |
| PANAPHARA / APOKLIMA | {2,5,8,11} / {3,6,9,12} | T0 | audit_B BPHS 35.12 (Santhanam), BJ 12.5 |
| DUSTHANA | {6,8,12} (the default for BPHS 34.15). ALT `evil_houses = {3,6,8,11,12}` | T4 | audit_C §3 open point; C17 |
| UPACHAYA | {3,6,10,11} | T3 | audit_A row 24 (PD 6.19 says "upachayas"; the set itself is not quoted in the input) |
| MOVABLE / FIXED / DUAL signs | sign MOD 3 = 0 / 1 / 2 | T0 | audit_B BPHS 35.7 |
| LORD(sign) | Sun Leo; Moon Cancer; Mars Aries, Scorpio; Mercury Gemini, Virgo; Jupiter Sagittarius, Pisces; Venus Taurus, Libra; Saturn Capricorn, Aquarius. Nodes own no sign by default | T3 | no source in set (engine convention) |
| LORD_OF_HOUSE(n) | LORD((SIGN(lagna) + n − 1) MOD 12) | T1 | follows from the above |

## P2. Planet sets

| Name | Definition | Tier | Citation |
|---|---|---|---|
| SEVEN_GRAHAS | Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn | T0 | audit_B N0 (BPHS 35 "sapta"); audit_F G2 |
| NODES | Rahu, Ketu. Excluded from Sunapha, Anapha, Durudhara and Kemadruma by default (Raman) | T2 | audit_A row 3 |
| NON_SUN(p) | p ∈ SEVEN_GRAHAS AND p ≠ Sun | T0 | BPHS 37.7-10 via audit_A |

## P3. Natural benefic / malefic

```
FUNCTION IS_BENEFIC(p, chart, config)
    IF config.benefic_scheme = "static" THEN
        RETURN p IN {Moon, Mercury, Jupiter, Venus}                              # T3 engine constants.py:137-138
    END IF
    IF config.benefic_scheme = "garga_bj12_2" THEN
        RETURN p IN {Mercury, Jupiter, Venus}                                    # T2 Garga via BJ 12.2 note (audit_B decision 3)
    END IF
    # default "bphs_3_11"                                                        # T0 BPHS 3.11 (vedicpupil numbering) via audit_B Task 3
    IF p IN {Jupiter, Venus} THEN RETURN TRUE END IF
    IF p IN {Sun, Mars, Saturn, Rahu, Ketu} THEN RETURN FALSE END IF
    IF p = Moon THEN RETURN MOON_WAXING(chart, config) END IF
    IF p = Mercury THEN RETURN NOT MERCURY_JOINED_MALEFIC(chart, config) END IF
    RETURN FALSE                                                                 # fallback: unknown body is not benefic
END FUNCTION
```
- MOON_WAXING(chart, config): SET e TO ELONGATION(moon, sun).
  - Default `moon_paksha_threshold = "krishna_gt_180"`: waxing ⇔ 0 < e ≤ 180 (open at 0, closed at 180). e = 0 (Amavasya) → waning. e = 180 → waxing (end of Shukla).
  - **T1/T4**: BPHS 3.11 gives no degree threshold (audit_B OPEN-B2).
  - ALT `"kshina_near_amavasya"`: no numeric limit is in the input set. Marked **no source**; it cannot be evaluated until the owner supplies the limit.
  - If Moon or Sun is missing → INPUT_MISSING. Do not guess.
- MERCURY_JOINED_MALEFIC: Mercury shares a SIGN with any of Sun, Mars, Saturn, Rahu, Ketu, or with a waning Moon.
  - "Joined" = same sign (T1, audit_B Task 3).
  - Recursion guard: when Mercury's status is the question, the Moon's status depends only on paksha, never on Mercury, so there is no loop.
- Special per-yoga switches override the scheme only where the yoga file says so: `amala_moon_as_benefic`, `gk_moon_counts_as_benefic`, Raman's "Moon excluded" for Mala/Sarpa.
- IS_MALEFIC(p) = p ∈ SEVEN_GRAHAS ∪ NODES AND NOT IS_BENEFIC(p). Nabhasa yogas use SEVEN_GRAHAS only.

## P4. Aspects

### P4.1 Parashari graha drishti
```
FUNCTION GRAHA_ASPECTS(a, b)        # does planet a aspect the sign of b
    SET n TO HOUSE_FROM(SIGN(lon_a), SIGN(lon_b))
    IF n = 7 THEN RETURN TRUE END IF
    IF a = Mars AND n IN {4, 8} THEN RETURN TRUE END IF
    IF a = Jupiter AND n IN {5, 9} THEN RETURN TRUE END IF
    IF a = Saturn AND n IN {3, 10} THEN RETURN TRUE END IF
    RETURN FALSE
END FUNCTION
```
- Sign-based full aspect only; no partial (padadrishti) values.
- Tier **T3**. audit_C §3 uses "full mutual graha drishti (special aspects too)", but no drishti verse is quoted in the input set.
- Rahu/Ketu aspects: **no source**. Default: nodes cast no aspect.
- MUTUAL_ASPECT(a, b) = GRAHA_ASPECTS(a, b) AND GRAHA_ASPECTS(b, a).
- JOINED(a, b) = SIGN(a) = SIGN(b). Degree orb: none in Parashari texts (audit_A/B/C qualifier sweeps found none).

### P4.2 Jaimini rashi drishti
- Movable signs aspect the fixed signs except the adjacent one.
- Fixed signs aspect the movable signs except the adjacent one.
- Dual signs aspect the other dual signs.
- A sign does not aspect itself.
- Tier T0: JS 1.1 rashi-drishti table, verified correct in audit_F row 34 (`jaimini.check_rashi_aspect`). Occupation is **not** an aspect (audit_C §16: "occupation_counts not in the text").

### P4.3 Tajika aspects and orbs (for batch F; listed here for completeness)
- Sign count:
  - 3/11 friendly (secret); 5/9 friendly (open); 4/10 inimical (secret); 7 inimical (open).
  - 1 = conjunction, counted as an aspect.
  - 2/6/8/12 = no aspect.
  - T0: Hayanaratna 2.1; TS 57 (audit_F G3).
- Orbs (deeptamsa): Sun 15, Moon 12, Mars 8, Mercury 7, Venus 7, Jupiter 9, Saturn 9. T0: Daivajnalamkrti 8.9; TS 88 (audit_F G4).
- Orb rule, default `orb_mode = "either_own"`: diff ≤ MAX(own orbs) (ST 2.14). ALTs: `swifter_own`, `moiety` (no Sanskrit source; T4), `tajikatilaka_12`.
- Degrees compare within the sign, with no rounding (G6). Swiftness uses true speed (G5).

## P5. Combustion

```
FUNCTION COMBUST(p, chart, config)
    IF p IN {Sun, Rahu, Ketu} THEN RETURN FALSE END IF
    IF chart.planetary_states[p].combust IS PRESENT THEN RETURN chart.planetary_states[p].combust END IF   # T3 audit_A Systemic 3: states first
    SET orb TO COMBUSTION_ORBS[p]
    IF RETROGRADE(p) AND p IN COMBUSTION_ORBS_RETRO THEN SET orb TO COMBUSTION_ORBS_RETRO[p] END IF
    RETURN ANG_SEP(lon_p, lon_sun) < orb          # strict: separation equal to the orb is NOT combust (engine used `diff < orb`)
END FUNCTION
```
- Tier T3. The orbs are engine constants, and the input set cites **no verse** for any orb (audit_A_trees GK node 5: "orb source: engine constants (no verse cited)").
- The only values recorded in the input are the retrograde orbs (Mercury 12°, Venus 8°) and a DB note that Bhadra uses 7° while the code uses 14°. Owner gap G-PRIM-1.
- Endpoint: the open boundary (`<`) follows the engine. A closed alternative is **no source**.
- RETROGRADE(p) is taken from `planetary_states`. Sun and Moon are never retrograde. Nodes are always retrograde in mean motion, but this is irrelevant here.

## P6. Dignity and strength

| Name | Definition | Tier | Citation |
|---|---|---|---|
| EXALTED / DEBILITATED / OWN / MOOLATRIKONA | engine dignity table; the string for own sign is `"Own"` | T3 | audit_C §36 (the string bug) |
| ENEMY_SIGN(p) default `enemy_sign_basis = "guest"` | the lord of p's sign is one of **p's** natural enemies | T4 | audit_A Systemic 5 (the host-centric basis makes Jupiter never inimical); owner decision |
| STRONG_MAHAPURUSHA(p) | "balibhih / balishthah", operationalised as NOT COMBUST(p) when `mahapurusha_combust_gate = TRUE` | T1/T4 | BPHS 75.1 [S], JP 7.59 [V]; audit_A_trees MP node 3 ("interpretation, no verse for combust per se") |
| SHADBALA | not used by any batch A–C yoga text in the input. In batch E, the strongest planet is chosen by Shadbala (audit_E row 4) | — | audit_E |
| AVASTHA | no batch A–C text in the input uses an avastha | — | audit_A/B/C qualifier sweeps |
| "strong lagna lord" (BPHS 10.4) | own/MT/exalted AND not combust, as a project convention | T3 | audit_E line 183 (flagged) |

## P7. House-from references

| Name | Reference sign |
|---|---|
| FROM_LAGNA | SIGN(lagna) |
| FROM_MOON | SIGN(moon) |
| FROM_SUN | SIGN(sun) |
| FROM_PLANET(x) | SIGN(x), e.g. "from the 7th lord" for Hara (BPHS 36.35-36) |
| AL (arudha lagna), HL, GL (hora/ghatika lagna) | taken from `special_lagnas`; the key "Ghatika Lagna" is also accepted for "Ghati Lagna" (audit_C G1) |
| AK, AmK, PK, DK (chara karakas) | engine input. The karaka scheme (7 vs 8) is **no source** in the input set; owner gap G-PRIM-2 |

## P8. Missing-input rule
If any input a node needs is missing, the yoga returns RESULT(INPUT_MISSING, FALSE, list_of_missing, "<YOGA>.MISSING"). It **never** falls back to 0°, to "not present = not in house", or to a default sign.
- Exception: in occupancy tests ("no planet in the 2nd from Moon"), a missing non-reference planet also gives INPUT_MISSING. Treating it as absent could manufacture Kemadruma (audit_A Systemic 1).

## Primitive-level gaps (owner)
- **G-PRIM-1:** the combustion orb table has no verse in the input set.
- **G-PRIM-2:** the chara karaka scheme.
- **G-PRIM-3:** the waning-Moon threshold (OPEN-B2).
- **G-PRIM-4:** enemy-sign basis, guest vs host (audit_A open 1).
- **G-PRIM-5:** graha drishti and lordship tables are T3 (not verse-cited in the inputs).
- **G-PRIM-6:** node aspects — no source.
- **G-PRIM-7:** `yoga_sources/index.md` does not exist yet; re-check the citations when it lands.
