# Shared primitives for yoga rule architectures (batches A–G; rechecked 2026-10-23)

Every yoga file refers to the primitives below **by name**. A primitive used by a yoga is never redefined inside that yoga file.

**Sources.** Only the project inputs were used: `/workspace/research/yogas/inventory.md`, `audit_A.md`, `audit_A_trees.md`, `progress_A_pass1.md`, `audit_B.md`, `audit_C.md`, `audit_E.md`, `audit_F.md`, `audit_G.md`, and the downloads in `/workspace/research/yoga_sources/`. **Recheck 2026-10-23:** `/workspace/research/yoga_sources/index.md` now exists (BPHS Santhanam OCR, Garga Hora, PD, JP, Saravali, BJ, Tajika texts, Rangacharya). Citations were re-tiered against it plus `redteam/`, `open_questions/q09–q13` and `moon_paksha/report.md`. A citation below means "as quoted or located in the named audit". "no source" means nothing in the input set states it.

**Evidence tiers.** T0 = primary verse, read (audit marked [V] / "Read"). T1 = necessary inference: a number that operationalises qualitative text. T2 = secondary: a verse quoted by a secondary site, a translator note, a modern author (Raman, Rangacharya), or a verse located but not read ([S]/[L]). T3 = convention: an engine constant or project convention with no verse. T4 = contested: texts disagree; per the recheck every T4 now has a default (textually closest) plus labelled alternates — no owner decision is left open.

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
  - **RESOLVED (recheck 2026-10-23).** Default `moon_paksha_threshold = "paksha"`: benefic (Shukla) ⇔ 0 ≤ e < 180; malefic (Krishna) ⇔ 180 ≤ e < 360. e = 0 → benefic (start of Shukla Pratipada); e = 180 → malefic (start of Krishna Pratipada). This **replaces** the earlier `0 < e ≤ 180` default.
  - Tier: binary waxing/waning rule **T0** (BPHS 3.11 "kṣīṇendu" / Santhanam ch.3 OCR l.1115-1119 note "decreasing Moon and increasing Moon are respectively a malefic and a benefic"); edge assignment **T1** (tithi definition, `/workspace/research/moon_paksha/report.md`).
  - ALT `"ashtami"`: benefic ⇔ 90 ≤ e < 270 (Shukla Ashtami to Krishna Ashtami; commentarial convention per moon_paksha/report.md) — **T2**.
  - ALT `"benefic_association"` (boolean, default FALSE): a waning Moon joined by a benefic counts as benefic (JP 2.10 via moon_paksha/report.md) — **T2**.
  - The old ALT `"kshina_near_amavasya"` is withdrawn: report.md finds no numeric limit in any text.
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
- Tier **T0** (recheck): BPHS 26.2-5 (Santhanam, OCR `yoga_sources/bphs` l.14666-14670): "All planets aspect the 7th fully. Saturn, Jupiter and Mars have special aspects respectively on 3rd and 10th, 5th and 9th, and 4th and 8th." Only full aspects are used; the quarter-slab values of the same verse are not formation inputs.
- Rahu/Ketu aspects — **RESOLVED T1**: default none. BPHS 26.2-5 lists special aspects for Saturn, Jupiter and Mars only, and Santhanam's ch.7 note (l.7484) calls the nodes "only mathematical points". Option `node_aspects` (5/7/9 like Jupiter, the modern convention) — **T3**, default FALSE.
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
- Orb rule — **RESOLVED** (q12 + q12b): each planet's own orb (TN 1.81-82; Tājika Bhūṣaṇa 2.9-10), and of the two own orbs the **swifter planet's** governs: default `orb_mode = "swifter_own"`, inclusive (gap ≤ orb_swift). Basis: TN 2.5-6 commentary ("शीघ्रके दीप्तांश") and Hāyanaratna 3.3/3.4 strength formulas built on the swifter's orb (q12b) — **T2** (commentary + formula; TN verse itself does not say whose orb). ALTs: `either_own` = max (q12; fits the TYS 6.21 Venus–Jupiter example) T2; `moiety` (half-sum, modern, no Sanskrit source) T3; `tajikatilaka_12` T2.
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
- **RESOLVED (recheck, T0).** Default `combust_orbs = "surya_siddhanta"`: Surya Siddhanta 9.6-9 and 10.1 (Burgess tr., open_questions/q16): Moon 12, Mars 17, Mercury 14 (12 retrograde), Jupiter 11, Venus 10 (8 retrograde), Saturn 15. Restated for jataka by Uttara Kalamrita (P.S. Sastri notes, q16). Strict `<` (SS 9.9 "at less distances they become invisible").
- ALT `"santhanam_bphs7"` (T2 translator table, BPHS Santhanam ch.7 notes, OCR l.7440-7480): same except Mars retro 8, Jupiter retro 11, Saturn 16. ALT `"engine"` (T3). Tajika deeptamsa is **not** a combustion table (q16).
- Bhadra: Mercury 14° (SS); the DB's 7° conflates the Tajika deeptamsa (q16) — DB value is wrong.
- Santhanam (same note) says nodes are never combust — matches line 1 of the function (T2).
- Endpoint: the open boundary (`<`) follows the engine. A closed alternative is **no source**.
- RETROGRADE(p) is taken from `planetary_states`. Sun and Moon are never retrograde. Nodes are always retrograde in mean motion, but this is irrelevant here.

## P6. Dignity and strength

| Name | Definition | Tier | Citation |
|---|---|---|---|
| EXALTED / DEBILITATED / OWN / MOOLATRIKONA | engine dignity table; the string for own sign is `"Own"` | T3 | audit_C §36 (the string bug) |
| NATURAL_FRIEND / ENEMY | BPHS 3.55 naisargika table (Santhanam OCR l.1773) | T0 | recheck (was T3 engine table) |
| ENEMY_SIGN(p) — **RESOLVED** (q17) | viewpoint = occupant ("guest"); relation = compound (panchadha) p → lord(sign p) ∈ {Enemy, Bitter enemy}; own/exalted/MT sign is never enemy; nodes excluded | T1 | open_questions/q17 (no yoga verse fixes the basis; compound per BPHS 3.56-57, Santhanam l.7241); ALT `enemy_basis = "natural"` (BPHS 3.55), ALT viewpoint `"host"` (T4) |
| STRONG(p) — **RESOLVED** (q09) | shadbala(p) ≥ BPHS 27.32-33 minimum, in virupas: Sun 390, Moon 360, Mars 300, Mercury 420, Jupiter 390, Venus 330, Saturn 300. Missing shadbala → INPUT_MISSING. | T0 | open_questions/q09; ALT `strength_mode = "positional"` (exalted/own/MT/friend, or kendra; not combust) T2 (Garga; PD 4.5) |
| STHANA_STRONG(p) | sthana bala ≥ BPHS 27.34-35: Sun/Mercury/Jupiter 165, Moon/Venus 133, Mars/Saturn 96 virupas | T0 | q09; used where a text says "strong by position" (GH 21) |
| STRONG_MAHAPURUSHA(p) | = STRONG(p) (q09). Option `mahapurusha_combust_gate` (default FALSE) adds NOT COMBUST | T0 / option T1 | BPHS 75.1; q09 |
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
| AK, AmK, PK, DK (chara karakas) | **RESOLVED (T0 text; conflict noted)**: default `karaka_scheme = 7` (Sun–Saturn) — BPHS 32.1 own statement (Santhanam OCR l.22685: "obtainable from among the 7 planets viz the Sun to Saturn"); 32.2 gives "some say" Rahu on a tie (ALT `7_rahu_on_tie`) and "some say" 8 (ALT `8`). open_questions/q18 recommends 8 as default (Santhanam/SJC practice); the verse's own wording is the textually closest, so 7 stays default. Degrees compared at full precision; Rahu = 30° − degrees in sign (q18). |

## P8. Missing-input rule
If any input a node needs is missing, the yoga returns RESULT(INPUT_MISSING, FALSE, list_of_missing, "<YOGA>.MISSING"). It **never** falls back to 0°, to "not present = not in house", or to a default sign.
- Exception: in occupancy tests ("no planet in the 2nd from Moon"), a missing non-reference planet also gives INPUT_MISSING. Treating it as absent could manufacture Kemadruma (audit_A Systemic 1).

## P9. Tajika primitives (batch F)
| Name | Definition | Tier | Citation |
|---|---|---|---|
| T_ASPECT(a,b) | sign count n = HOUSE_FROM(SIGN a, SIGN b) ∈ {1,3,4,5,7,9,10,11} | T0 | Hayanaratna 2.1; TS 57 (audit_F G3) |
| DEG(p) | lon_p mod 30, unrounded | T0 | audit_F G6 |
| SWIFTER(a,b) | the one with larger absolute true daily speed; ties → NOT_EVALUABLE (no text) | T0 / tie no source | audit_F G5 |
| WITHIN_ORB(a,b) | ABS(DEG a − DEG b) ≤ ORB(SWIFTER(a,b)) (P4.3 default `swifter_own`); MAX under `either_own` | T2 | q12, q12b |
| ITHASALA(f,s) | T_ASPECT AND f swifter AND (DEG f ≤ DEG s with DEG s − DEG f ≤ ORB; OR 0 < DEG f − DEG s < 1°). Subtypes: perfected ≤ 0°30′ (TYS 6.7); vartamana (within orb); future beyond orb (reported, not formed); future-boundary: f at end of sign, s in NEXT sign, (30 − DEG f) + DEG s ≤ ORB (Vāmana). Swifter retrograde → none. | T0 (1° rule: TBh 4.10 commentary, T2) | Hayanaratna 3.3; TYS 6.7, 6.11; TBh 4.10 (audit_F §3) |
| ISHRAFA(f,s) | T_ASPECT AND DEG f − DEG s ≥ 1° AND within ORB (separating) | T0 | TBh 4.10; TBh 2.10 1° rule (q12) (audit_F §4) |
| ITHASALA_STRENGTH | (orb_f − diff) / orb_f × 20, unrounded | T2 | audit_F |

## P10. Arudha (pada)
- ARUDHA(house h) = count from h to its lord L, then count the same distance from L. Exceptions: if the result falls in h or the 7th from h, take the 10th from that result (BPHS 29.1-7, audit_G).
- Dual lordship (Scorpio, Aquarius) — **RESOLVED T1**: default `arudha_dual_lord = "stronger"` (BPHS 29 text says take the stronger); strength tie-break per audit_G (more conjoined planets, then exaltation, then higher degree) T2. ALT `"primary"` (Mars/Saturn) T3.

## P11. Yogada (Jaimini argala family)
- Six orders of aspecting planet AP-1..AP-6 (Rangacharya, *Argala Application 1*, `yoga_sources/rangacharya_yogada/`): AP-1 aspects Janma Lagna; AP-2 aspects Lagna and its 7th; AP-3 Moon-sign lord aspects Lagna ("Kevala"); AP-4 Moon-sign lord aspects Moon and Lagna ("Yogada"); AP-5 aspects Lagna in D1 and Navamsa Lagna in D9, or Lagna in D1 and Drekkana Lagna in D3 ("Yogada"); AP-6 aspects all three lagnas. Aspect = Jaimini rashi drishti (P4.2). **T2** (modern author; JUS 1.1.5-9 and 1.3.22-23 are the sutra basis).
- Default `yogada_min_order = 4` (the texts call AP-4/AP-5 "Yogada"); ALT 1..6.
- ARGALA(from AP): primary 2/4/11 with virodha 12/10/3; 3rd with more than two malefics is unobstructed (nirabhasa); secondary 5 (virodha 9) and 9 (virodha 5) benefic-only, exalted malefic allowed; nodes in argala signs do not count; reverse count when AP is in an even sign (judged also); Rahu joined to AP destroys the yoga; Ketu reverses ("viparītaṁ ketoḥ"). Virodha concession: fewer or weaker planets in the virodha sign do not obstruct. **T2**.

## P12. Panchanga / karana
- KARANA index k = FLOOR(e / 6) (e = Moon−Sun elongation, unrounded comparisons), 60 half-tithis. Vishti (Bhadra) = movable karana #7 in the repeating cycle Bava…Vishti (k ≥ 1, (k−1) mod 7 = 6). BPHS 85.1-2 (audit_E) **T0**.

## P13. Dashavarga varga counts (Vaisheshikamsha)
- GOOD_VARGA_COUNT(p) over dashavarga D1,D2,D3,D7,D9,D10,D12,D16,D30,D60: count of vargas where p is exalted, MT or own. Names: 2 Parijata, 3 Uttama, 4 Gopura, 5 Simhasana, 6 Paravata, 7 Devaloka, 8 Brahmaloka, 9 Shakravahana (Airavata), 10 Shridhama. BPHS 6.42-53 (Santhanam OCR l.6681) **T0**. Option `varga_count_include_friend` (T2) and `varga_scheme = "shadvarga"/"saptavarga"` (BPHS 6, T0 alternate lists).

## P14. Day/night birth
- DAY_BIRTH = Sun above the horizon: input `sun_altitude > 0` (exact). If absent, fallback Sun in houses 7–12 from Lagna (whole sign) — **T1** approximation, flagged in RESULT.

## Primitive-level gaps — status after recheck (2026-10-23)
- **G-PRIM-1** combustion orbs — RESOLVED T0 (Surya Siddhanta 9.6-9, 10.1 via q16; Santhanam table as ALT).
- **G-PRIM-2** karaka scheme — RESOLVED T0 (BPHS 32.1; default 7; q18's 8 is ALT — conflict recorded).
- **Nabhasa precedence** (q01/q21): Akriti/Dala suppress Ashraya and Sankhya; Gola suppresses Ashraya; Ashraya suppresses Kedara/Shula/Yuga — WITH mode only; flag `nabhasa_precedence = bhattotpala | none`.
- **G-PRIM-3** waning-Moon threshold — RESOLVED (paksha 0 ≤ e < 180 benefic; T0 rule / T1 edge; moon_paksha/report.md).
- **G-PRIM-4** enemy-sign basis — RESOLVED T1 (guest viewpoint, compound relation; q17).
- **G-PRIM-5** drishti and lordship tables — RESOLVED T0 (BPHS 26.2-5; sign lords BPHS ch.4, Santhanam l.2484ff; exaltation BPHS 3.49-50 l.1719).
- **G-PRIM-6** node aspects — RESOLVED T1 (none; q19 options 7_only / 5_7_9 / jyotistattva_full, T3).
- **G-PRIM-7** `yoga_sources/index.md` now exists; citations rechecked (see index.md "Citation recheck").
- New: STRONG resolved by q09 (T0).
