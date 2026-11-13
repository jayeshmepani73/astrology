# EVALUATION_SPEC — FINAL for pass 7D (spec 7D-FINAL-1.0.2)

**Status: FINAL (pass 7D). Independent primary verification = 0.** independent primary verification = 0: citations, quotes and statuses are source-claimed by the research passes and re-read from the frozen copies; no primary source was independently verified in this run.

Porting targets: Python (`astrology`) and Dart (`nirnay`). Machine-readable twin: `evaluation_spec.json` (authoritative; this file is generated from it).

## Changelog

### 7D-FINAL-1.0.2 — PASS7D patch (J decisions relayed by J, 18:41 and 18:50 IST) (FINAL, 2026-11-13)
- Spec version 7D-FINAL-1.0.1 -> 7D-FINAL-1.0.2; 1.0.1 backed up in ../architecture_7dfinal_1.0.1_backup_20261113/ (frozen trees referenced by hash). J decisions recorded in SPEC.md §0.2g as relayed by J.
- J-18 CONFIRMED by J as built (sign length / dual-sign split behind include_cross_source_definitions, default ON); no data change.
- Day-count origin (J): 17 records (CRADLING-001-P3C01; CHHATHI_SHASHTHI_PUJA-005, -007, -013, -015, -017, -018, -021, -032, -039, -040, -044, -046, -049, -050; TRAVEL-093, TRAVEL-094). Own-text search: no record states whether the event day is day 0 or day 1 (8 name the event only, pinned); all are DUAL_READING: reading A event day = day 1, reading B next day = day 1; different outcomes -> VARIANT "counting origin not stated in text", both outcomes, no default. CRADLING hold lifted (NON_EXECUTABLE -> EXECUTABLE). 31 other day-counting records checked and listed, none included (not formalized, non-resolving, or not a count from an event).
- Inputs: new civil_date fields birth.civil_date, travel.previous_departure_civil_date, travel.return_entry_civil_date, candidate.civil_date (YYYY-MM-DD, proleptic Gregorian; candidate before event -> INVALID_FACTS); derived ordinals birth.day_ordinal, travel.day_ordinal_from_previous_departure, travel.day_ordinal_from_return_entry (input_fields.json derived_fields) replace the caller-convention fields birth.relative_day, travel.days_since_previous_departure, travel.days_since_return_entry (removed). Day boundary NOT_STATED_IN_TEXTS (caller-declared civil dates).
- Evaluator: evaluate_rule evaluates dual-reading records under A and B; evaluate_profile adds one DAY_COUNT_ORIGIN dimension per profile (J-21) and returns VARIANT.COUNTING_ORIGIN_NOT_STATED (new terminal) with origin_outcomes when the certified per-reading results differ. Certificates: dual-reading records are EXECUTABLE; no new certificate status (J-26).
- Sign-category table (J): definitions.json sign_category_table from the corpus only — Vidyamadhaviya 1.17 root (12 signs), Muhurtadipika split (dual signs by half), Jyotirnibandha quoting Jyotishprakasha (12 signs, J-31), Muhurta Chintamani Piyushadhara (movable and dual stated; fixed NOT_STATED, J-27); 10 new witnesses pinned; new definitions DEF-SIGN-{CHARA,STHIRA,UBHAYA}_SIGN-JN, DEF-SIGN-CHARA_SIGN-PD, DEF-SIGN-UBHAYA_SIGN-PD; navamsha application stated only for the movable class (Piyushadhara "उपलक्षणत्वात्तदंशा अपि", J-28). No new conflict; the split stays the only definition variant.
- Wiring: GRIHA_PRAVESH_NEW-022 (Muhurta Ganapati 22.11) now reads lagna.sign / navamsha.sign through the table (cross_source, alternatives chara_sign=JN+PD+VM / chara_sign=SPLIT, group P4C-DEFVAR-GRIHA_PRAVESH_NEW-022): EXECUTABLE -> PARTIAL (DEFINITION_MEMBER_NOT_STATED, the split's point 15), as every record resolving chara via the split. Raman records keep caller lagna.category (J-29); navamsha.category input removed (no model reads it).
- Tithi (J): the pass-3 note on VIVAH-011-C01 / TRAVEL-002 governs formalization only; reworded. definitions.json/input_fields.json tithi_input: the port may convert a panchang tithi number n (1..30): n<=15 Shukla ordinal n, else Krishna ordinal n-15; is_purnima = n==15, is_amavasya = n==30 (Muhurta Prakasha vv.10-11 pinned; numerals 15/30 from the modern gloss and the printed "पर्वाणि १५।३०" — flagged). The evaluator never derives the booleans.
- New judgment calls J-21..J-31 opened for J (SPEC §0.2g).
- Box restore (~18:50 IST): 34 frozen_pass7 __pycache__/*.pyc entries of FROZEN_MANIFEST.json were not restored; validate.py now checks all other entries strictly and reports these by path in a separate check; nothing recreated.
- Counts vs 1.0.1: gating records EXECUTABLE 280 (CRADLING-001-P3C01 +1, GRIHA_PRAVESH_NEW-022 -1), PARTIAL 33->34, NON_EXECUTABLE 117->116; certificates COMPLETE 40 (unchanged; default 35), PARTIAL 97->98, UNRESOLVED 210->209 (cradling Muhurta Chintamani profile UNRESOLVED->PARTIAL); variant groups 92->93; edges 52 unchanged; definitions 91->96; witnesses 31->41; checks 105->107; fixtures 1564->2157 (PASS4_ARCHITECTURE_CHANGELOG.md).

### 7D-FINAL-1.0.1 — PASS7D patch (J answers relayed by J, 18:28 IST) (superseded by 7D-FINAL-1.0.2, 2026-11-13)
- Spec version 7D-FINAL-1.0.0 -> 7D-FINAL-1.0.1; 1.0.0 backed up in ../architecture_7dfinal_1.0.0_backup_20261113/ (frozen trees referenced by hash). J answers recorded in SPEC.md §0.2f as relayed by J.
- J-16, J-17, J-19: agreed by J (relayed by J); kept as implemented; no data change.
- J-18: corpus search FOUND a 30-bhaga sign: Martandavallabha (Narayana, commentary on Muhurta Martanda) "राशिभागास्त्रिंशत् ३०" in three frozen OCR copies, hora = first/other 15 bhagas, and Vriddha-Vasishtha Samhita shadvarga v.95 "त्रंशदभागं लग्नमितं"; 5 witnesses added and sha256-pinned (W-MM-comm-rashi30, W-MM-comm-rashi30-kh1904, W-MM-comm-rashi30-ia2021, W-MM-comm-hora15-ia2021, W-VVS-6.95); definitions.json gains sign_length_basis.
- J-18: DEF-SIGN-STHIRA_SIGN-VM-SPLIT and DEF-SIGN-CHARA_SIGN-VM-SPLIT: split.sign_length 30/1 with its basis; boundary 15/1 = 30/2 (unchanged value); the dual-half part (CMP on lagna.degree_in_sign) now sits behind SWITCH include_cross_source_definitions (OFF -> NOT_STATED for every dual-sign degree); boundary point 15 stays NOT_STATED. Models of GRIHA_PRAVESH_NEW-077, HARVEST-001-P3C02, GRAIN_STORAGE-002-P3C03, SIMANTONNAYANA-086 re-derived (still PARTIAL under every switch key).
- J-18: input field lagna.degree_in_sign: note now cites the pinned 30-bhaga basis; type, minimum 0 and exclusive_maximum 30 unchanged.
- J-20: agreed by J (relayed by J): surgery tithis stay ALLOW tithi.ordinal in {4,9,14}; no "only" word (only/solely/exclusively/एव/केवल/ही/मात्र) in SURGERY_MEDICAL-001-P3C05 or -005; no data change.
- CRADLING-001-P3C01: held at UNKNOWN as instructed by J (relayed by J): EXECUTABLE -> NON_EXECUTABLE, blocker DAY_COUNT_ORIGIN_NOT_STATED; no corpus text states the day-count origin; the hand model is kept in formalization_trace.held_model and never executed. Profile cradling::Muhurta Chintamani PARTIAL -> UNRESOLVED (all 16 switch keys).
- Other day-count records using the caller convention listed for J (SPEC §0.2f; validation_report.json reported_for_j), not changed: 14 CHHATHI_SHASHTHI_PUJA records, TRAVEL-093, TRAVEL-094.
- Counts 1.0.0 -> 1.0.1: deciding EXECUTABLE 281 -> 280, NON_EXECUTABLE 116 -> 117; certificates PARTIAL 98 -> 97, UNRESOLVED 209 -> 210; COMPLETE 40 (default 35) unchanged in every switch scenario; records 1886, profiles 441, edges 52 (16 executable), variant groups 92, checks 105 unchanged; fixtures 1529 -> 1564 (+47 new: J-18 sign length and cross-source-off split, CRADLING hold, J-20; -12 CRADLING execution fixtures removed).
- validate.py: new fixture categories j18_sign_length, cradling_hold, j20; split fixtures evaluate the switch-specialised predicate; report adds reported_for_j.

### 7D-FINAL-1.0.0 — PASS7D (superseded by 7D-FINAL-1.0.1, 2026-11-13)
- frozen_pass7d corpus (rules, precedence_pass7, conflicts_pass7/7d, page transcriptions) replaces frozen_pass7 for those files
- 6 pair-support tag changes; 18 unresolved records stay non-deciding
- J-11..J-15 answers relayed by J; new judgment calls J-16..J-20 open for J
- evidence switches include_adjacent_verse_tags, include_cross_source_definitions, include_cross_source_readings, include_synonym_gloss_decodings (all default ON); certificates per switch combination
- star-class definitions decoded token by token from cited deity-to-nakshatra tables (sha-pinned); synonym/gloss decodings behind a switch; OCR tokens PASS7D did not confirm never decide; Bharani (NS gloss only) never decides; Abhijit span NOT_STATED
- Vidyamadhaviya commentary dual-sign split (lagna.degree_in_sign, exact boundary 15/1, boundary point NOT_STATED)
- mediated quotations ("<host> quoting <authority>") are separate profiles (J-15)
- P7D-N02 overlap: GRIHA_PRAVESH_AFTER_TRAVEL-002 kept non-gating, counted once via TRAVEL-019
- P7D-C01..C03 kept verbatim as selectable variants; CRADLING-001-P3C01 day count origin NOT_STATED
- new predicate ops CMP (exact rational comparison) and SWITCH

### 4C+7C — PASS4C + PASS7C (superseded, 2026-11-12)
- definitions registry; PASS7C pair-support tags (see PASS4_ARCHITECTURE_CHANGELOG.md)

## Conformance fixtures

- Runner: `validate.py` (`/workspace/.venv-muhurta-schema/bin/python validate.py`)
- Fixtures: validation_report.json (fixtures[]: name, category, ok, expected [status, reason], got) — 2157 fixtures, 107 checks in this build, all passing: True
- Worked examples: example_output.json

## Porting checklist

1. Load evaluation_spec.json, input_fields.json, config.json, definitions.json, profiles.json, precedence.json, variants.json; never derive data from the markdown.
2. Implement the predicate AST exactly: MEMBER, CONTAINS, GE (closed), GT (open), EQ_FIELDS, CMP (LT/EQ/GT on exact rationals), ALL, ANY, NOT, NOT_STATED (always UNKNOWN), SWITCH (replace by if_on/if_off from config.optional_flags BEFORE evaluation).
3. Three-state logic: TRUE / FALSE / UNKNOWN; ALL = FALSE if any FALSE else UNKNOWN if any UNKNOWN else TRUE; ANY = TRUE if any TRUE else UNKNOWN if any UNKNOWN else FALSE; NOT swaps TRUE/FALSE, keeps UNKNOWN.
4. Exact arithmetic only: JSON integers within +/-9007199254740991; rationals as {"numerator","denominator"} decimal strings, denominator > 0, normalised by gcd; floats and numeric strings are INVALID_INPUT. Python: int + fractions.Fraction. Dart: int (or BigInt) + a Rational class; never double.
5. Validate facts against input_fields.json first (types, enums, minimum, maximum, exclusive_maximum); any error -> INVALID_INPUT.INVALID_FACTS.
6. Evidence switches: compute key = the four flags in switch_key_order as 1/0; use profiles[].certificate_by_switch[key], gating_record_ids_by_switch[key] and records[].by_switch[key] (role, execution_state).
7. Run checks in priority order P1..P9 (single forward pass; RETURN at the first terminal); apply only executable SAME_SOURCE edges; expand variant groups as dimensions, never pick one silently.
8. Return RESULT {status, valid, computed_value, reason, rejected_candidates}; every (status, reason) pair in validate.py TERMINALS is unique.
9. Conformance: run every fixture of validation_report.json (name, category, expected [status, reason]) through the port and compare; the port is conformant only when all pass. Python reference: validate.py.
10. Iterate lists in file order; never rely on hash-map order. Keep NOT_STATED distinct from UNKNOWN and from modern_factor_out_of_scope.
11. 7D-FINAL-1.0.2 day counts: validate every civil_date field as "YYYY-MM-DD" (proleptic Gregorian, real calendar date); for each event in input_fields.json derived_fields compute elapsed = ordinal(candidate.civil_date) - ordinal(event date) with exact integers (Python date.toordinal; Dart: days from a fixed epoch in int); elapsed < 0 -> INVALID_INPUT.INVALID_FACTS. Derived ordinal: reading A = elapsed + 1, reading B = elapsed. A caller-supplied derived key is ignored (unregistered). If the event date is absent the derived ordinal is absent (UNKNOWN).
12. 7D-FINAL-1.0.2 dual reading: a record with model.day_count.evaluation = DUAL_READING is evaluated under A and under B; equal outcomes -> that outcome; different -> outcome VARIANT with reading_outcomes {A, B} and default_reading null. A profile containing a dual-reading gating record is evaluated once per reading (one reading for all its records, J-21); if the certified per-reading results differ -> VARIANT.COUNTING_ORIGIN_NOT_STATED with label "counting origin not stated in text", origin_outcomes {A, B}, no default; otherwise the common result.
13. 7D-FINAL-1.0.2 tithi: the evaluator reads paksha, tithi.ordinal, tithi.is_purnima, tithi.is_amavasya only; a port holding a panchang number n (1..30) converts it first: n <= 15 -> Shukla, ordinal n; n >= 16 -> Krishna, ordinal n - 15; is_purnima = (n == 15); is_amavasya = (n == 30) (tithi_input; flagged: the 1..30 numerals are from the modern gloss).
14. 7D-FINAL-1.0.2 signs: lagna.sign / navamsha.sign are caller inputs; categories come from definitions (sign_category_table); only the modern Raman records still read caller lagna.category.

## Verdicts, priorities, aggregation

Verdicts: ALLOWED, FORBIDDEN, QUALIFIED, VARIANT, NOT_STATED, CANCELLED, UNKNOWN, INVALID_INPUT.

Check priorities (lower number runs first; a terminal RETURNs): P1 INPUT VALIDATION (INVALID_INPUT); P2 PROFILE/STAGE APPLICABILITY; P3 VARIANT EXPANSION; P4 CANCEL_GUARD evaluation (in-source edges); P5 FORBID; P6 REQUIRE; P7 QUALIFIED; P8 ALLOW/RECOMMEND; P9 FALLBACK NOT_STATED.

Aggregation order: INVALID_INPUT > NOT_STATED.NO_APPLICABLE_RULE > FORBIDDEN > UNKNOWN > QUALIFIED > ALLOWED > CANCELLED > NOT_STATED.ALL_SILENT.

Uncertified profiles: FORBIDDEN from an executable prohibition is sound and is returned; every other outcome of an uncertified profile is UNKNOWN.PROFILE_NOT_CERTIFIED.

Portability: Predicates are a closed whitelist (MEMBER, CONTAINS, EQ_FIELDS, GE, GT, CMP, ALL, ANY, NOT, NOT_STATED, SWITCH); integers only, rationals as numerator/denominator strings; no eval. Python reference: validate.py; Dart port: same AST walk with int/BigInt and a rational class.

## Evidence switches

Switch key = the flags in this order, 1 = on: `include_adjacent_verse_tags`, `include_cross_source_definitions`, `include_cross_source_readings`, `include_synonym_gloss_decodings`. Defaults: include_adjacent_verse_tags=true, include_cross_source_definitions=true, include_cross_source_readings=true, include_synonym_gloss_decodings=true. Other flags: apply_in_source_edges=true, apply_newentry_navamsha_exception=true, apply_short_travel_panchaka_exception=true, apply_dikshula_remedy_cancellations=true, enable_profile_local_permissions=true, include_modern_and_documentary_profiles=false.

- `include_adjacent_verse_tags`: PASS7C adjacent-verse pair-support tags (evidence tier ADJACENT_VERSE_BLOCK_TOPIC) decide (relayed by J: default ON)
- `include_cross_source_definitions`: class terms resolved from another work decide
- `include_cross_source_readings`: J-14 NS 6.33-34 label alignment decides
- `include_synonym_gloss_decodings`: J-12 synonym/gloss token decodings decide

## Input fields (types and units)

| field | type | unit | domain |
|---|---|---|---|
| abhijit.active | boolean | — | — |
| ayana | string | name | enum: Uttarayana, Dakshinayana |
| birth.civil_date | civil_date | civil date YYYY-MM-DD (proleptic Gregorian) | — |
| candidate.civil_date | civil_date | civil date YYYY-MM-DD (proleptic Gregorian) | — |
| child.sex | string | name | enum: son, daughter |
| circumstance.cow_gift_performed | boolean | — | — |
| circumstance.death_in_either_family_after_vagdana | boolean | — | — |
| circumstance.famine_realm_collapse_or_parental_danger | boolean | — | — |
| circumstance.shanti_performed | boolean | — | — |
| circumstance.vagdana_redone | boolean | — | — |
| custom.prescribes_candidate | boolean | — | — |
| custom.selected_relative_day | integer | count / ordinal | min 1 |
| day.is_surya_sankranti | boolean | — | — |
| entry.is_urgent | boolean | — | — |
| gift.is_food | boolean | — | — |
| girl.is_praudha | boolean | — | — |
| godhuli.active | boolean | — | — |
| karana.name | string | name | open domain |
| lagna.category | string | name | enum: movable, fixed, dual |
| lagna.degree_in_sign | exact | degree of arc within the lagna sign (exact rational, 0 <= d < 30) | min 0 < 30 |
| lagna.sign | string | name | enum: Aries, Taurus, Gemini, Cancer, Leo, Virgo, Libra, Scorpio, Sagittarius, Capricorn, Aquarius, Pisces |
| masa.name | string | name | enum: Chaitra, Vaishakha, Jyeshtha, Ashadha, Shravana, Bhadrapada, Ashvina, Kartika, Margashirsha, Pausha, Magha, Phalguna |
| nakshatra.name | string | name | enum: Ashvini, Bharani, Krittika, Rohini, Mrigashira, Ardra, Punarvasu, Pushya, Ashlesha, Magha, PurvaPhalguni, UttaraPhalguni, Hasta, Chitra, Swati, Vishakha, Anuradha, Jyeshtha, Mula, PurvaAshadha, UttaraAshadha, Shravana, Dhanishtha, Shatabhisha, PurvaBhadrapada, UttaraBhadrapada, Revati |
| named_window.source_profile | string | name | open domain |
| navamsha.sign | string | name | enum: Aries, Taurus, Gemini, Cancer, Leo, Virgo, Libra, Scorpio, Sagittarius, Capricorn, Aquarius, Pisces |
| paksha | string | name | enum: Shukla, Krishna |
| panchaka.namespace | string | name | open domain |
| panchaka.remainder | integer | count / ordinal | min 0 max 8 |
| pregnancy.delivered | boolean | — | — |
| pregnancy.is_first | boolean | — | — |
| pregnancy.month_ordinal | integer | count / ordinal | min 1 max 10 |
| pregnancy.month_system | string | name | enum: solar, lunar, savana, unspecified_by_caller |
| pregnancy.quickening_occurred | boolean | — | — |
| remedy.weekday_food_taken | boolean | — | — |
| rite.omitted_before_birth | boolean | — | — |
| ritu | string | name | enum: Vasanta, Grishma, Varsha, Sharad, Hemanta, Shishira |
| ritual.holding_son | boolean | — | — |
| ritual.nandimukha_on_previous_day | boolean | — | — |
| ritual.pumsavana_previously_performed | boolean | — | — |
| scope.actor | string | name | enum: king, other |
| scope.performer | string | name | enum: father, other_pure_performer, other |
| scope.stage | string | name | open domain |
| simanta.performed_in_earlier_pregnancy | boolean | — | — |
| simanta.samskara_view | string | name | enum: woman_samskara, foetus_samskara |
| source.authority_branch | string | name | open domain |
| sun.sign | string | name | enum: Aries, Taurus, Gemini, Cancer, Leo, Virgo, Libra, Scorpio, Sagittarius, Capricorn, Aquarius, Pisces |
| time.day_or_night | string | name | enum: day, night |
| time.named_segments | string_set | set of named segments | open domain |
| tithi.is_amavasya | boolean | — | — |
| tithi.is_purnima | boolean | — | — |
| tithi.ordinal | integer | count / ordinal | min 1 max 15 |
| travel.direction | string | name | enum: east, south, west, north |
| travel.is_necessary | boolean | — | — |
| travel.is_same_day_town_to_town | boolean | — | — |
| travel.is_same_day_village_to_village | boolean | — | — |
| travel.months_since_previous_departure | integer | count / ordinal | min 0 |
| travel.named_departure_period | string | name | open domain |
| travel.previous_departure_civil_date | civil_date | civil date YYYY-MM-DD (proleptic Gregorian) | — |
| travel.return_entry_civil_date | civil_date | civil date YYYY-MM-DD (proleptic Gregorian) | — |
| travel.years_since_previous_departure | integer | count / ordinal | min 0 |
| vara | string | name | enum: Sunday, Monday, Tuesday, Wednesday, Thursday, Friday, Saturday |
| wife.pregnancy_months_elapsed | exact | exact rational | min 0 |
| yoga.name | string | name | open domain |
| yoga.namespace | string | name | open domain |

Derived fields (computed by the evaluator, never caller inputs): `birth.day_ordinal` = elapsed days from `birth.civil_date` to `candidate.civil_date` + 1 under reading A, + 0 under reading B; `travel.day_ordinal_from_previous_departure` = elapsed days from `travel.previous_departure_civil_date` to `candidate.civil_date` + 1 under reading A, + 0 under reading B; `travel.day_ordinal_from_return_entry` = elapsed days from `travel.return_entry_civil_date` to `candidate.civil_date` + 1 under reading A, + 0 under reading B.

## Day-count origin (7D-FINAL-1.0.2)

Each record's own source text was searched for a stated counting origin; where none is stated (or the event is named without saying whether its day is day 0 or day 1) the record is evaluated under reading A (event day = day 1) and reading B (next day = day 1); different outcomes -> VARIANT "counting origin not stated in text", both outcomes, no default. No caller convention.

- Readings: A = the event day is day 1 (ordinal = elapsed + 1); B = the next day is day 1 (the event day is day 0) (ordinal = elapsed).
- Label when they differ: "counting origin not stated in text"; default: none.
- Day boundary: NOT_STATED_IN_TEXTS: no searched text states where a civil day begins (sunrise, midnight or other) for these counts. The caller declares both civil dates under one boundary of its choice; elapsed = date(candidate) - date(event) in whole days (proleptic Gregorian day numbers, exact integers). Night-time conditions (sixth night, first watch of the night) take the civil date the caller assigns to the candidate instant (flagged).
- Certificates: A dual-reading record is EXECUTABLE (both readings fully specified). A profile whose only open item is the dual reading keeps certificate COMPLETE and returns VARIANT.COUNTING_ORIGIN_NOT_STATED with both outcomes - the same semantics as a COMPLETE profile with an unresolved IN_SOURCE variant group (VARIANT.VARIANT_OUTCOMES_DIFFER, no default). No new certificate status (J-26).
- Records (17): CHHATHI_SHASHTHI_PUJA-005 (event birth; can diverge yes); CHHATHI_SHASHTHI_PUJA-007 (event birth; can diverge yes); CHHATHI_SHASHTHI_PUJA-013 (event birth; can diverge yes); CHHATHI_SHASHTHI_PUJA-015 (event birth; can diverge yes); CHHATHI_SHASHTHI_PUJA-017 (event birth; can diverge yes); CHHATHI_SHASHTHI_PUJA-018 (event birth; can diverge yes); CHHATHI_SHASHTHI_PUJA-021 (event birth; can diverge yes); CHHATHI_SHASHTHI_PUJA-032 (event birth; can diverge yes); CHHATHI_SHASHTHI_PUJA-039 (event birth; can diverge yes); CHHATHI_SHASHTHI_PUJA-040 (event birth; can diverge yes); CHHATHI_SHASHTHI_PUJA-044 (event birth; can diverge yes); CHHATHI_SHASHTHI_PUJA-046 (event birth; can diverge yes); CHHATHI_SHASHTHI_PUJA-049 (event birth; can diverge yes); CHHATHI_SHASHTHI_PUJA-050 (event birth; can diverge yes); CRADLING-001-P3C01 (event birth; can diverge yes); TRAVEL-093 (event previous_departure; can diverge yes); TRAVEL-094 (event return_entry; can diverge yes).
- Stated-origin records: none.
- Day-counting records not included: BRIDE_ENTRY-003 (NOT_FORMALIZED (inclusive/exclusive sixteenth-day endpoint not repaired)); BRIDE_ENTRY-012 (counts days from the wedding but the quote ("…daśame saptame dine") does not carry the 6th/8th days of the interpretation; NOT_FORMALIZED); CHHATHI_SHASHTHI_PUJA-001 (counts days from birth (षष्ठाहे) but NON_RESOLVING_EVIDENCE (narrative/PASS7B tag); no model is attached); CHHATHI_SHASHTHI_PUJA-002 (counts days (एकविंशतिवासरे) but NON_RESOLVING_EVIDENCE; no model); CHHATHI_SHASHTHI_PUJA-004 (counts days (षष्ठाहे) but NON_RESOLVING_EVIDENCE; no model); CHHATHI_SHASHTHI_PUJA-034 (narrative (Brahma Purana), NON_RESOLVING_EVIDENCE); CHHATHI_SHASHTHI_PUJA-035 (narrative (Vishnu Purana), NON_RESOLVING_EVIDENCE); CRADLING-002 (counts days from birth (Muhurta Ganapati 18/12/16/10/32) but NOT_FORMALIZED (FACTOR_KIND_NOT_ENUMERABLE); formalizing it is a new modelling step (J-24)); GARBHADHANA-013 (counts menstrual days/nights from onset; NOT_FORMALIZED (night counting, menstrual epoch)); GARBHADHANA-017 (as GARBHADHANA-013); GRIHA_PRAVESH_AFTER_TRAVEL-026 (same verse as TRAVEL-093 (निर्गमान्नवमे … दिवसे) but NOT_FORMALIZED in its profile (J-24)); GRIHA_PRAVESH_AFTER_TRAVEL-088 (defines pravesha-navami (नवमदिनं निर्गमतः); the prohibited act (यात्रायाम्) is a journey, not an entry; NOT_FORMALIZED); GRIHA_PRAVESH_NEW-105 ("निर्गमनादिकः" (departure etc.) leaves the event open; NOT_FORMALIZED); JATAKARMA-010 (NOT_FORMALIZED; alternative to "at birth" (JATAKARMA-009), which is not a day count); KARNAVEDHA-001-P3C01 (जन्माहात् … दिवसे names the event, but the record is NOT_FORMALIZED (unparsed month/year/weekday/star parts)); KARNAVEDHA-008 (counts days from birth (12th/16th) but NOT_FORMALIZED; an alternative to the month option KARNAVEDHA-009 (not formalized) (J-24)); NAMKARANA-001 (NOT_FORMALIZED (varna-category day lists; historical categories)); NAMKARANA-006 (NOT_FORMALIZED (modern; "otherwise auspicious day")); NAMKARANA-013 (NOT_FORMALIZED (procedure condition)); NAMKARANA-014 (NOT_FORMALIZED (hedged second half)); NAMKARANA-016 (eleventh day, event not stated in the record; NOT_FORMALIZED (variant group P3-C04)); NAMKARANA-017 (tenth day, event not stated in the record; NOT_FORMALIZED (variant group P3-C04)); NAMKARANA-018 (NOT_FORMALIZED (custom alternative)); NAMKARANA-019 (end of sutaka, no day number); NAMKARANA-026 (NOT_FORMALIZED; "dvādaśyām" may be a tithi); NISHKRAMANA-001-P3C01 (NOT_FORMALIZED (fourth month or twelfth day)); NISHKRAMANA-007 (जन्मतो द्वादशाहे वा names the event, but NOT_FORMALIZED (alternative to the fourth month)); SAGAI_VAGDANA-047 (event-relative (death after vagdana) but no day count); SIMANTONNAYANA-088 (previous day / next day (adjacent-day order, boolean ritual.nandimukha_on_previous_day); not a count from an event); TRAVEL-052 (NOT_FORMALIZED (verbatim conflict, unresolved)); VIVAH-186 (event-relative (death after vagdana) but no day count; period not stated).

## Sign-category table (7D-FINAL-1.0.2)

| source | Aries | Taurus | Gemini | Cancer | Leo | Virgo | Libra | Scorpio | Sagittarius | Capricorn | Aquarius | Pisces |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vidyamadhaviya 1.17 (root, Vidyamadhava; PASS7D page reading) | chara_sign | sthira_sign | ubhaya_sign | chara_sign | sthira_sign | ubhaya_sign | chara_sign | sthira_sign | ubhaya_sign | chara_sign | sthira_sign | ubhaya_sign |
| Vidyamadhaviya 1.17, Muhurtadipika (commentary: dual signs split by half) | chara_sign | sthira_sign | DUAL_SPLIT: first half sthira, second half chara (boundary degree_in_sign 15/1, cross-source sign length; point 15 NOT_STATED) | chara_sign | sthira_sign | DUAL_SPLIT: first half sthira, second half chara (boundary degree_in_sign 15/1, cross-source sign length; point 15 NOT_STATED) | chara_sign | sthira_sign | DUAL_SPLIT: first half sthira, second half chara (boundary degree_in_sign 15/1, cross-source sign length; point 15 NOT_STATED) | chara_sign | sthira_sign | DUAL_SPLIT: first half sthira, second half chara (boundary degree_in_sign 15/1, cross-source sign length; point 15 NOT_STATED) |
| Jyotirnibandha (quoting Jyotishprakasha) | chara_sign | sthira_sign | ubhaya_sign | chara_sign | sthira_sign | ubhaya_sign | chara_sign | sthira_sign | ubhaya_sign | chara_sign | sthira_sign | ubhaya_sign |
| Muhurta Chintamani, Piyushadhara commentary | chara_sign | NOT_STATED | ubhaya_sign | chara_sign | NOT_STATED | ubhaya_sign | chara_sign | NOT_STATED | ubhaya_sign | chara_sign | NOT_STATED | ubhaya_sign |

- Every source that states a sign agrees with the 3-cycle from Aries (chara, sthira, dvisvabhava); the only conflict is the Muhurtadipika half-split of the dual signs, kept as the existing definition variant (DEF-SIGN-*-VM-SPLIT; J-18).
- W-PD-others "अन्यानि स्थिराणि द्विस्वभावानि च" (the rest are fixed and dual) — members of the fixed class not named in the Piyushadhara; NOT_STATED (J-27)
- Navamsha: a navamsha whose sign is Aries/Cancer/Libra/Capricorn is a movable navamsha (J-28); fixed/dual navamsha NOT_STATED.
- Wired: GRIHA_PRAVESH_NEW-022; not wired: GRIHA_PRAVESH_NEW-003-P3C05 (MC 13.3-4 "Avoid movable lagna": NON_RESOLVING_EVIDENCE (no model executes); it would resolve same_tradition to DEF-SIGN-CHARA_SIGN-PD); GRIHA_PRAVESH_NEW-007-C01 (Raman (modern_compilation): modern records do not resolve class terms; caller lagna.category kept (J-29)); GRIHA_PRAVESH_NEW-007-C02 (as -007-C01 (J-29)); GRIHA_PRAVESH_NEW-007-C03-P4C01 (as -007-C01 (J-29)).

## Tithi input (7D-FINAL-1.0.2)

The evaluator reads only these four caller fields. It never derives tithi.is_purnima / tithi.is_amavasya from tithi.ordinal (or the reverse) and never checks them against each other.

A panchang tithi number n (JSON integer 1..30, counted from Shukla pratipad) for the tithi in force at the candidate instant. The port converts it BEFORE evaluation; n itself is not an evaluator field.

| n | paksha | tithi.ordinal | is_purnima | is_amavasya |
|---|---|---|---|---|
| 1..14 | Shukla | n | false | false |
| 15 | Shukla | 15 | true | false |
| 16..29 | Krishna | n - 15 | false | false |
| 30 | Krishna | 15 | false | true |

- Basis: W-MP-tithi-10-11 (classical verse (OCR)): the fourteen tithis प्रतिपद् … चतुर्दशी, then "पूर्णिमा शुक्लपक्षेऽन्त्या कृष्णपक्षे त्वमा स्मृता": purnima is the last (15th) tithi of the Shukla paksha, amā(vasya) the last (15th) of the Krishna paksha
- Basis: W-MP-tithi-gloss (modern Hindi gloss (never supplies members; cited for the numerals only)): "शुक्लपक्षके अन्तमें पूर्णिमा १५ और कृष्णपक्षके अन्तमें अमावास्या ३० होती है"
- Basis: W-MP-parva (numerals printed in the Muhurta Prakasha line; authorial or editorial not determinable): "पर्वाणि १५।३०"
- FLAG: the continuous 1..30 numbering (Krishna tithis 16..30, amavasya = 30) is stated only in the modern gloss and in numerals of uncertain status; the classical verse gives only "last of Shukla = purnima, last of Krishna = amavasya". The mapping is the panchang convention, consistent with that verse; flagged, not text-derived.
- FLAG: when a tithi begins or ends (and whether the tithi at sunrise or at the instant governs) is NOT_STATED_IN_TEXTS; the caller declares the tithi in force at the candidate instant.
- FLAG: purnimanta vs amanta month naming does not affect this mapping (n counts tithis within the paksha pair from Shukla pratipad).
- Note scope: The pass-3 note "do not silently infer … a Krishna ordinal15→amavasya mapping" (VIVAH-011-C01; similar TRAVEL-002) governs formalization only: a text that says "amavasya" is encoded as tithi.is_amavasya, not rewritten as Krishna ∧ tithi.ordinal 15, and a text that says "Krishna 15th" would be encoded as such, not as amavasya. It does not forbid the port from setting the booleans from n = 15 / n = 30; the note wording was corrected in 7D-FINAL-1.0.2.

## Definitions used by checks

| id | term | field | status | layer | switches | citation | quote sha256 |
|---|---|---|---|---|---|---|---|
| DEF-PARVA-MP | parva | tithi.ordinal | USABLE | root | — | Muhurta Prakasha (archive.org scan) chudakarana v.44 — Sanskrit verse line with printed numerals | `e49282d141d1669a` |
| DEF-PARVA-VP | parva | tithi.ordinal | USABLE | root | — | Vishnu Purana 3.11.118 (GRETIL) | `00fb1f7cb59264a5` |
| DEF-PARVA-VVS | parva | tithi.ordinal | USABLE | root | — | Vriddha-Vasishtha Samhita (Raina ed.) vol.1 v.19 (Sanskrit only) | `0b4240b8808c7d53` |
| DEF-SIGN-CHARA_SIGN-JN | chara_sign | lagna.sign | USABLE | root | — | Jyotirnibandha (Anandashram 85), lagna section v.26, quoting Jyotishprakasha: "चरस्थिरद्विस्वभावा मेषाद्या राशयः क्रमात्" (OCR "योतिष्यकाशे-चरस्थिरद्विस्वभावा मेषाद्या रायः क्रमात्‌") | `831968c21b7c5a95` |
| DEF-SIGN-CHARA_SIGN-PD | chara_sign | lagna.sign | USABLE | commentary | — | Muhurta Chintamani with Piyushadhara (Govinda) and Pitambara, archive.org djvu OCR (frozen pass2/piyushadhara_djvu.txt) — commentary on MC 13 (griha pravesha): "चरलग्नानि मेषकर्कतुलामकराः उपलक्षणत्वात्तदंशा अपि" (OCR "मेषककतुरामकराः") | `872fb4bc215e3e01` |
| DEF-SIGN-CHARA_SIGN-VM | chara_sign | lagna.sign | USABLE | root | — | Vidyamadhaviya 1.17 root (DLI 2015.325850) | `87d5e6ce3086d63d` |
| DEF-SIGN-CHARA_SIGN-VM-SPLIT | chara_sign | lagna.sign | USABLE | commentary | include_cross_source_definitions | Vidyamadhaviya 1.17, Vishnusharma Muhurtadipika commentary, leaf 59 = printed 29 — PASS7D page transcription | `a41577714506e2fd` |
| DEF-SIGN-MALE_SIGN-VM | male_sign | lagna.sign | USABLE | root | — | Vidyamadhaviya 1.17 root (DLI 2015.325850) | `87d5e6ce3086d63d` |
| DEF-SIGN-STHIRA_SIGN-JN | sthira_sign | lagna.sign | USABLE | root | — | Jyotirnibandha (Anandashram 85), lagna section v.26, quoting Jyotishprakasha: "चरस्थिरद्विस्वभावा मेषाद्या राशयः क्रमात्" (OCR "योतिष्यकाशे-चरस्थिरद्विस्वभावा मेषाद्या रायः क्रमात्‌") | `831968c21b7c5a95` |
| DEF-SIGN-STHIRA_SIGN-VM | sthira_sign | lagna.sign | USABLE | root | — | Vidyamadhaviya 1.17 root (DLI 2015.325850) | `87d5e6ce3086d63d` |
| DEF-SIGN-STHIRA_SIGN-VM-SPLIT | sthira_sign | lagna.sign | USABLE | commentary | include_cross_source_definitions | Vidyamadhaviya 1.17, Vishnusharma Muhurtadipika commentary, leaf 59 = printed 29 — PASS7D page transcription | `a41577714506e2fd` |
| DEF-SIGN-UBHAYA_SIGN-JN | ubhaya_sign | lagna.sign | USABLE | root | — | Jyotirnibandha (Anandashram 85), lagna section v.26, quoting Jyotishprakasha: "चरस्थिरद्विस्वभावा मेषाद्या राशयः क्रमात्" (OCR "योतिष्यकाशे-चरस्थिरद्विस्वभावा मेषाद्या रायः क्रमात्‌") | `831968c21b7c5a95` |
| DEF-SIGN-UBHAYA_SIGN-PD | ubhaya_sign | lagna.sign | USABLE | commentary | — | Muhurta Chintamani with Piyushadhara (Govinda) and Pitambara, archive.org djvu OCR (frozen pass2/piyushadhara_djvu.txt) — commentary: "'मीनचाप' इत्यादिना द्विस्वभावराशयो निषिद्धाः" (by "मीनचाप…" the dual signs are prohibited) | `dc36ece01ce987c3` |
| DEF-SIGN-UBHAYA_SIGN-VM | ubhaya_sign | lagna.sign | USABLE | root | — | Vidyamadhaviya 1.17 root (DLI 2015.325850) | `87d5e6ce3086d63d` |
| DEF-STAR-CHARA-MC | chara | nakshatra.name | USABLE | root | — | MC 2.2-2.8 (Sanskrit Wikisource typed witness) | `a1ef0fc23b253a1c` |
| DEF-STAR-CHARA-NS | chara | nakshatra.name | USABLE | root | include_cross_source_readings, include_synonym_gloss_decodings | Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only) | `635bdab48beff8a8` |
| DEF-STAR-DHRUVA-MC | dhruva | nakshatra.name | USABLE | root | — | MC 2.2-2.8 (Sanskrit Wikisource typed witness) | `a1ef0fc23b253a1c` |
| DEF-STAR-DHRUVA-NS | dhruva | nakshatra.name | USABLE | root | — | Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only) | `635bdab48beff8a8` |
| DEF-STAR-KSHIPRA-MC | kshipra | nakshatra.name | USABLE | root | — | MC 2.2-2.8 (Sanskrit Wikisource typed witness) | `a1ef0fc23b253a1c` |
| DEF-STAR-KSHIPRA-NS | kshipra | nakshatra.name | USABLE | root | include_synonym_gloss_decodings | Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only) | `635bdab48beff8a8` |
| DEF-STAR-MISHRA-NS | mishra | nakshatra.name | USABLE | root | include_synonym_gloss_decodings | Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only) | `635bdab48beff8a8` |
| DEF-STAR-MRIDU-MC | mridu | nakshatra.name | USABLE | root | include_synonym_gloss_decodings | MC 2.2-2.8 (Sanskrit Wikisource typed witness) | `a1ef0fc23b253a1c` |
| DEF-STAR-MRIDU-NS | mridu | nakshatra.name | USABLE | root | include_cross_source_readings, include_synonym_gloss_decodings | Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only) | `635bdab48beff8a8` |
| DEF-STAR-TIKSHNA-NS | tikshna | nakshatra.name | USABLE | root | include_synonym_gloss_decodings | Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only) | `635bdab48beff8a8` |
| DEF-STAR-UGRA-NS | ugra | nakshatra.name | USABLE | root | include_cross_source_readings | Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only) | `635bdab48beff8a8` |
| DEF-TITHI-NANDA-MC | nanda | tithi.ordinal | USABLE | root | — | MC 1.4 (Sanskrit Wikisource typed witness, frozen pass6/typed/mc_raw.txt) | `7fa835270f656f24` |
| DEF-TITHI-RIKTA-BS | rikta | tithi.ordinal | USABLE | root | — | Brhat Samhita 98.2cd (GRETIL) | `55873b75ec72b78b` |
| DEF-TITHI-RIKTA-BY | rikta | tithi.ordinal | USABLE | root | — | Brhadyatra ch.3 (titiguna), GRETIL Pingree e-text | `3b34c00a74c9f00c` |
| DEF-TITHI-RIKTA-JN | rikta | tithi.ordinal | USABLE | root | — | Jyotirnibandha (Anandashrama 85), Shripati quoted (tithi chapter v.7) | `a8e540f21dec241e` |
| DEF-TITHI-RIKTA-MC | rikta | tithi.ordinal | USABLE | root | — | MC 1.4 (Sanskrit Wikisource typed witness, frozen pass6/typed/mc_raw.txt) | `7fa835270f656f24` |
| DEF-TITHI-RIKTA-MM | rikta | tithi.ordinal | USABLE | root | — | Muhurta Martanda, Martandavallabha commentary (archive.org martanda pdf p.11 OCR) | `b5466d1f81fbb8bd` |
| DEF-TITHI-RIKTA-NP | rikta | tithi.ordinal | USABLE | root | — | Narada Purana 1.56.136 (GRETIL) | `5e80506b60e5755b` |
| DEF-TITHI-RIKTA-NS | rikta | tithi.ordinal | OCR_LACUNA_NAMES_ONLY_IN_MODERN_GLOSS | root | — | Narada Samhita (1906 Khemraj) tithi chapter v.3 (OCR) | `2b16429d24a95c61` |
| DEF-TITHI-RIKTA-TY | rikta | tithi.ordinal | USABLE | root | — | Tikanikayatra 1.9 (GRETIL) | `d453bd9c85917cfb` |
| DEF-TITHI-RIKTA-VM | rikta | tithi.ordinal | USABLE | root | — | Vidyamadhaviya 1.38 (DLI 2015.325850, with Muhurtadipika) | `bbd199e95f8c358c` |
| DEF-TITHI-RIKTA-VVS | rikta | tithi.ordinal | USABLE | root | — | Vriddha-Vasishtha Samhita (Raina ed.) vol.1, tithi chapter v.4 (Sanskrit line only; Hindi gloss not used) | `29d63ccf986b1bd3` |

## Activities (priorities first)

## sagai_vagdana (PRIORITY)

- Inputs used by executable checks: ayana, circumstance.cow_gift_performed, circumstance.death_in_either_family_after_vagdana, circumstance.shanti_performed, masa.name, nakshatra.name, paksha, scope.stage, vara
- Complete profiles (default switches): sagai_vagdana::Kathaka Grhyasutra (Laugaksi)::single::root, sagai_vagdana::Manava Grhyasutra::single::root, sagai_vagdana::Muhurta Martanda (Narayana)::single::commentary, sagai_vagdana::Muhurta Prakasha (Chaturthi Lal, with Bhashatika)::single::commentary, sagai_vagdana::Nirnayasindhu::single::root, sagai_vagdana::Varaha Grhyasutra::single::root
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, ganda_moola, guru_shukra_asta, lagna_shuddhi, other_doshas, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, time_of_day | STATED: age, apavada, ayana, chandra_bala, event_relative_day, karana, lagna, masa, nakshatra, paksha, tara_bala, tithi, vara, yoga | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### sagai_vagdana::Kathaka Grhyasutra (Laugaksi)::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: varana_wooing
Inputs: nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)
Variant group P5-C08 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Sagai/varana stars: Grhya (Krittika, Svati, Purvas) vs Jyotirnibandha (as quoted in Samskara Ratnamala) vs Muhurta Prakasha tika vs Kasyapa (marriage stars) — options: SAGAI_VAGDANA-006=SAGAI_VAGDANA-006; SAGAI_VAGDANA-007=SAGAI_VAGDANA-007; SAGAI_VAGDANA-008=SAGAI_VAGDANA-008; SAGAI_VAGDANA-011=SAGAI_VAGDANA-011; SAGAI_VAGDANA-030=SAGAI_VAGDANA-030; SAGAI_VAGDANA-035=SAGAI_VAGDANA-035; SAGAI_VAGDANA-046=SAGAI_VAGDANA-046
Variant group P7-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Kanya-varana stars: Saptarshi view (avoid Dhanishtha, Shravana, Ashvini; approve P.Ashadha, Ardra, three Purvas) vs Yavaneshvara (includes Dhanishtha, Ashvini, Svati, Anuradha...) vs Jyotirnibandha-as-quoted in Samskara Ratnamala vs Kasyapa (marriage stars) — options: SAGAI_VAGDANA-001=; SAGAI_VAGDANA-001-P3C01=SAGAI_VAGDANA-001-P3C01; SAGAI_VAGDANA-001-P3C02=SAGAI_VAGDANA-001-P3C02; SAGAI_VAGDANA-006=SAGAI_VAGDANA-006; SAGAI_VAGDANA-007=SAGAI_VAGDANA-007; SAGAI_VAGDANA-008=SAGAI_VAGDANA-008; SAGAI_VAGDANA-011=SAGAI_VAGDANA-011; SAGAI_VAGDANA-030=SAGAI_VAGDANA-030; SAGAI_VAGDANA-035=SAGAI_VAGDANA-035; SAGAI_VAGDANA-046=SAGAI_VAGDANA-046; SAGAI_VAGDANA-052=SAGAI_VAGDANA-052; SAGAI_VAGDANA-053=SAGAI_VAGDANA-053; SAGAI_VAGDANA-054=SAGAI_VAGDANA-054

- P6 SAGAI_VAGDANA-008 [EXECUTABLE]: IF nakshatra.name ∈ {Krittika, Swati, PurvaPhalguni, PurvaAshadha, PurvaBhadrapada} THEN REQUIRE — applies when scope.stage ∈ {varana_wooing} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Kathaka Grhyasutra (Laugaksi) LGS_14,2

### sagai_vagdana::Manava Grhyasutra::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: varana_wooing
Inputs: nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)
Variant group P5-C08 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Sagai/varana stars: Grhya (Krittika, Svati, Purvas) vs Jyotirnibandha (as quoted in Samskara Ratnamala) vs Muhurta Prakasha tika vs Kasyapa (marriage stars) — options: SAGAI_VAGDANA-006=SAGAI_VAGDANA-006; SAGAI_VAGDANA-007=SAGAI_VAGDANA-007; SAGAI_VAGDANA-008=SAGAI_VAGDANA-008; SAGAI_VAGDANA-011=SAGAI_VAGDANA-011; SAGAI_VAGDANA-030=SAGAI_VAGDANA-030; SAGAI_VAGDANA-035=SAGAI_VAGDANA-035; SAGAI_VAGDANA-046=SAGAI_VAGDANA-046
Variant group P7-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Kanya-varana stars: Saptarshi view (avoid Dhanishtha, Shravana, Ashvini; approve P.Ashadha, Ardra, three Purvas) vs Yavaneshvara (includes Dhanishtha, Ashvini, Svati, Anuradha...) vs Jyotirnibandha-as-quoted in Samskara Ratnamala vs Kasyapa (marriage stars) — options: SAGAI_VAGDANA-001=; SAGAI_VAGDANA-001-P3C01=SAGAI_VAGDANA-001-P3C01; SAGAI_VAGDANA-001-P3C02=SAGAI_VAGDANA-001-P3C02; SAGAI_VAGDANA-006=SAGAI_VAGDANA-006; SAGAI_VAGDANA-007=SAGAI_VAGDANA-007; SAGAI_VAGDANA-008=SAGAI_VAGDANA-008; SAGAI_VAGDANA-011=SAGAI_VAGDANA-011; SAGAI_VAGDANA-030=SAGAI_VAGDANA-030; SAGAI_VAGDANA-035=SAGAI_VAGDANA-035; SAGAI_VAGDANA-046=SAGAI_VAGDANA-046; SAGAI_VAGDANA-052=SAGAI_VAGDANA-052; SAGAI_VAGDANA-053=SAGAI_VAGDANA-053; SAGAI_VAGDANA-054=SAGAI_VAGDANA-054

- P6 SAGAI_VAGDANA-006 [EXECUTABLE]: IF nakshatra.name ∈ {Krittika, Swati, PurvaPhalguni, PurvaAshadha, PurvaBhadrapada} THEN REQUIRE — applies when scope.stage ∈ {varana_wooing} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Manava Grhyasutra ManGS_1,7.4

### sagai_vagdana::Muhurta Martanda (Narayana)::single::commentary — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: marriage_after_vagdana, re_vagdana_after_death
Inputs: circumstance.cow_gift_performed (boolean, none); circumstance.death_in_either_family_after_vagdana (boolean, none); circumstance.shanti_performed (boolean, none); scope.stage (string, enumerated name)
Variant group P7-C09 (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Marriage after a death following vagdana: Bhrigu (not to be performed) vs Jyotishprakasha (within a month after shanti; vagdana redone) vs Jyotihsagara (no waiting in famine etc. for a grown girl) — MM commentary: JP applies to a grown girl (praudha), even on the death of the parents (पित्रोर्मरणेपि) — options: SAGAI_VAGDANA-047=SAGAI_VAGDANA-047; SAGAI_VAGDANA-048=SAGAI_VAGDANA-048; VIVAH-186=VIVAH-186; VIVAH-187=VIVAH-187; VIVAH-189=VIVAH-189; EDGE:P7-EDGE-001=SAGAI_VAGDANA-047,SAGAI_VAGDANA-048,VIVAH-186,VIVAH-187,VIVAH-189

- P5 SAGAI_VAGDANA-047 [EXECUTABLE]: IF circumstance.death_in_either_family_after_vagdana ∈ {True} THEN FORBID — applies when scope.stage ∈ {marriage_after_vagdana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Martanda (Narayana) 4.51 comm. (p.142, n159)
- P8 SAGAI_VAGDANA-048 [EXECUTABLE]: IF (circumstance.shanti_performed ∈ {True} AND circumstance.cow_gift_performed ∈ {True}) THEN ALLOW — applies when scope.stage ∈ {re_vagdana_after_death} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Martanda (Narayana) 4.51 comm. (p.144, n161)

### sagai_vagdana::Muhurta Prakasha (Chaturthi Lal, with Bhashatika)::single::commentary — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: vara_varana
Inputs: nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)
Variant group P5-C08 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Sagai/varana stars: Grhya (Krittika, Svati, Purvas) vs Jyotirnibandha (as quoted in Samskara Ratnamala) vs Muhurta Prakasha tika vs Kasyapa (marriage stars) — options: SAGAI_VAGDANA-006=SAGAI_VAGDANA-006; SAGAI_VAGDANA-007=SAGAI_VAGDANA-007; SAGAI_VAGDANA-008=SAGAI_VAGDANA-008; SAGAI_VAGDANA-011=SAGAI_VAGDANA-011; SAGAI_VAGDANA-030=SAGAI_VAGDANA-030; SAGAI_VAGDANA-035=SAGAI_VAGDANA-035; SAGAI_VAGDANA-046=SAGAI_VAGDANA-046
Variant group P7-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Kanya-varana stars: Saptarshi view (avoid Dhanishtha, Shravana, Ashvini; approve P.Ashadha, Ardra, three Purvas) vs Yavaneshvara (includes Dhanishtha, Ashvini, Svati, Anuradha...) vs Jyotirnibandha-as-quoted in Samskara Ratnamala vs Kasyapa (marriage stars) — options: SAGAI_VAGDANA-001=; SAGAI_VAGDANA-001-P3C01=SAGAI_VAGDANA-001-P3C01; SAGAI_VAGDANA-001-P3C02=SAGAI_VAGDANA-001-P3C02; SAGAI_VAGDANA-006=SAGAI_VAGDANA-006; SAGAI_VAGDANA-007=SAGAI_VAGDANA-007; SAGAI_VAGDANA-008=SAGAI_VAGDANA-008; SAGAI_VAGDANA-011=SAGAI_VAGDANA-011; SAGAI_VAGDANA-030=SAGAI_VAGDANA-030; SAGAI_VAGDANA-035=SAGAI_VAGDANA-035; SAGAI_VAGDANA-046=SAGAI_VAGDANA-046; SAGAI_VAGDANA-052=SAGAI_VAGDANA-052; SAGAI_VAGDANA-053=SAGAI_VAGDANA-053; SAGAI_VAGDANA-054=SAGAI_VAGDANA-054

- P8 SAGAI_VAGDANA-046 [EXECUTABLE] grade=best_as_stated: IF nakshatra.name ∈ {PurvaPhalguni, PurvaAshadha, PurvaBhadrapada, Krittika, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini} THEN RECOMMEND — applies when scope.stage ∈ {vara_varana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.144 Bhashatika, printed p.78 (inferred)

### sagai_vagdana::Nirnayasindhu::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: kanya_samvarana
Inputs: masa.name (string, enumerated name); scope.stage (string, enumerated name)

- P5 SAGAI_VAGDANA-003 [EXECUTABLE]: IF masa.name ∈ {Chaitra, Pausha} THEN FORBID — applies when scope.stage ∈ {kanya_samvarana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Nirnayasindhu III, same section, Acaracudamani quotation

### sagai_vagdana::Varaha Grhyasutra::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: varana_wooing
Inputs: nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)
Variant group P5-C08 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Sagai/varana stars: Grhya (Krittika, Svati, Purvas) vs Jyotirnibandha (as quoted in Samskara Ratnamala) vs Muhurta Prakasha tika vs Kasyapa (marriage stars) — options: SAGAI_VAGDANA-006=SAGAI_VAGDANA-006; SAGAI_VAGDANA-007=SAGAI_VAGDANA-007; SAGAI_VAGDANA-008=SAGAI_VAGDANA-008; SAGAI_VAGDANA-011=SAGAI_VAGDANA-011; SAGAI_VAGDANA-030=SAGAI_VAGDANA-030; SAGAI_VAGDANA-035=SAGAI_VAGDANA-035; SAGAI_VAGDANA-046=SAGAI_VAGDANA-046
Variant group P7-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Kanya-varana stars: Saptarshi view (avoid Dhanishtha, Shravana, Ashvini; approve P.Ashadha, Ardra, three Purvas) vs Yavaneshvara (includes Dhanishtha, Ashvini, Svati, Anuradha...) vs Jyotirnibandha-as-quoted in Samskara Ratnamala vs Kasyapa (marriage stars) — options: SAGAI_VAGDANA-001=; SAGAI_VAGDANA-001-P3C01=SAGAI_VAGDANA-001-P3C01; SAGAI_VAGDANA-001-P3C02=SAGAI_VAGDANA-001-P3C02; SAGAI_VAGDANA-006=SAGAI_VAGDANA-006; SAGAI_VAGDANA-007=SAGAI_VAGDANA-007; SAGAI_VAGDANA-008=SAGAI_VAGDANA-008; SAGAI_VAGDANA-011=SAGAI_VAGDANA-011; SAGAI_VAGDANA-030=SAGAI_VAGDANA-030; SAGAI_VAGDANA-035=SAGAI_VAGDANA-035; SAGAI_VAGDANA-046=SAGAI_VAGDANA-046; SAGAI_VAGDANA-052=SAGAI_VAGDANA-052; SAGAI_VAGDANA-053=SAGAI_VAGDANA-053; SAGAI_VAGDANA-054=SAGAI_VAGDANA-054

- P6 SAGAI_VAGDANA-007 [EXECUTABLE]: IF nakshatra.name ∈ {Krittika, Swati, PurvaPhalguni, PurvaAshadha, PurvaBhadrapada} THEN REQUIRE — applies when scope.stage ∈ {varana_wooing} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Varaha Grhyasutra VGrs_10.3

### sagai_vagdana::Baudhayana Grhyasutra::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: varana_wooing
Inputs: ayana (string, enumerated name); paksha (string, enumerated name); scope.stage (string, enumerated name)
Variant group P5-C08 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Sagai/varana stars: Grhya (Krittika, Svati, Purvas) vs Jyotirnibandha (as quoted in Samskara Ratnamala) vs Muhurta Prakasha tika vs Kasyapa (marriage stars) — options: SAGAI_VAGDANA-006=SAGAI_VAGDANA-006; SAGAI_VAGDANA-007=SAGAI_VAGDANA-007; SAGAI_VAGDANA-008=SAGAI_VAGDANA-008; SAGAI_VAGDANA-011=SAGAI_VAGDANA-011; SAGAI_VAGDANA-030=SAGAI_VAGDANA-030; SAGAI_VAGDANA-035=SAGAI_VAGDANA-035; SAGAI_VAGDANA-046=SAGAI_VAGDANA-046
Variant group P7-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Kanya-varana stars: Saptarshi view (avoid Dhanishtha, Shravana, Ashvini; approve P.Ashadha, Ardra, three Purvas) vs Yavaneshvara (includes Dhanishtha, Ashvini, Svati, Anuradha...) vs Jyotirnibandha-as-quoted in Samskara Ratnamala vs Kasyapa (marriage stars) — options: SAGAI_VAGDANA-001=; SAGAI_VAGDANA-001-P3C01=SAGAI_VAGDANA-001-P3C01; SAGAI_VAGDANA-001-P3C02=SAGAI_VAGDANA-001-P3C02; SAGAI_VAGDANA-006=SAGAI_VAGDANA-006; SAGAI_VAGDANA-007=SAGAI_VAGDANA-007; SAGAI_VAGDANA-008=SAGAI_VAGDANA-008; SAGAI_VAGDANA-011=SAGAI_VAGDANA-011; SAGAI_VAGDANA-030=SAGAI_VAGDANA-030; SAGAI_VAGDANA-035=SAGAI_VAGDANA-035; SAGAI_VAGDANA-046=SAGAI_VAGDANA-046; SAGAI_VAGDANA-052=SAGAI_VAGDANA-052; SAGAI_VAGDANA-053=SAGAI_VAGDANA-053; SAGAI_VAGDANA-054=SAGAI_VAGDANA-054

- P6 SAGAI_VAGDANA-009 [EXECUTABLE]: IF ayana ∈ {Uttarayana} THEN REQUIRE — applies when scope.stage ∈ {varana_wooing} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Baudhayana Grhyasutra 1.1.14
- P6 SAGAI_VAGDANA-010 [EXECUTABLE]: IF paksha ∈ {Shukla} THEN REQUIRE — applies when scope.stage ∈ {varana_wooing} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Baudhayana Grhyasutra 1.1.14
- BLOCKED SAGAI_VAGDANA-011 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Baudhayana Grhyasutra 1.1.14
- Non-gating (kept, not evaluated): SAGAI_VAGDANA-012

### sagai_vagdana::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: vara_varana
Inputs: nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)
Variant group P7-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Kanya-varana stars: Saptarshi view (avoid Dhanishtha, Shravana, Ashvini; approve P.Ashadha, Ardra, three Purvas) vs Yavaneshvara (includes Dhanishtha, Ashvini, Svati, Anuradha...) vs Jyotirnibandha-as-quoted in Samskara Ratnamala vs Kasyapa (marriage stars) — options: SAGAI_VAGDANA-001=; SAGAI_VAGDANA-001-P3C01=SAGAI_VAGDANA-001-P3C01; SAGAI_VAGDANA-001-P3C02=SAGAI_VAGDANA-001-P3C02; SAGAI_VAGDANA-006=SAGAI_VAGDANA-006; SAGAI_VAGDANA-007=SAGAI_VAGDANA-007; SAGAI_VAGDANA-008=SAGAI_VAGDANA-008; SAGAI_VAGDANA-011=SAGAI_VAGDANA-011; SAGAI_VAGDANA-030=SAGAI_VAGDANA-030; SAGAI_VAGDANA-035=SAGAI_VAGDANA-035; SAGAI_VAGDANA-046=SAGAI_VAGDANA-046; SAGAI_VAGDANA-052=SAGAI_VAGDANA-052; SAGAI_VAGDANA-053=SAGAI_VAGDANA-053; SAGAI_VAGDANA-054=SAGAI_VAGDANA-054

- P8 SAGAI_VAGDANA-001-P3C02 [EXECUTABLE]: IF nakshatra.name ∈ {Rohini, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Krittika, PurvaPhalguni, PurvaAshadha, PurvaBhadrapada} THEN ALLOW — applies when scope.stage ∈ {vara_varana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 6.10–11
- BLOCKED SAGAI_VAGDANA-001-P3C01 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 6.10–11
- BLOCKED SAGAI_VAGDANA-002 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 6.11
- Non-gating (kept, not evaluated): SAGAI_VAGDANA-004, SAGAI_VAGDANA-005

### sagai_vagdana::Muhurta Prakasha (Chaturthi Lal, with Bhashatika)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: kanya_varana, vagdana
Inputs: scope.stage (string, enumerated name); vara (string, enumerated name)

- P5 SAGAI_VAGDANA-043 [EXECUTABLE]: IF vara ∈ {Tuesday} THEN FORBID — applies when scope.stage ∈ {kanya_varana, vagdana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.147, printed p.79
- BLOCKED SAGAI_VAGDANA-041 NON_EXECUTABLE/DO_NOT_IMPLEMENT factor=age — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.146, printed p.78 (inferred)
- BLOCKED SAGAI_VAGDANA-042 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.148 with Bhashatika, printed p.79
- BLOCKED SAGAI_VAGDANA-044 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.147, printed p.79
- BLOCKED SAGAI_VAGDANA-045 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.147, printed p.79

### sagai_vagdana::Samskara Ratnamala (Bhatta Gopinatha Dikshita)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: kanya_varana, vagdana
Inputs: nakshatra.name (string, enumerated name); scope.stage (string, enumerated name); vara (string, enumerated name)
Variant group P5-C08 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Sagai/varana stars: Grhya (Krittika, Svati, Purvas) vs Jyotirnibandha (as quoted in Samskara Ratnamala) vs Muhurta Prakasha tika vs Kasyapa (marriage stars) — options: SAGAI_VAGDANA-006=SAGAI_VAGDANA-006; SAGAI_VAGDANA-007=SAGAI_VAGDANA-007; SAGAI_VAGDANA-008=SAGAI_VAGDANA-008; SAGAI_VAGDANA-011=SAGAI_VAGDANA-011; SAGAI_VAGDANA-030=SAGAI_VAGDANA-030; SAGAI_VAGDANA-035=SAGAI_VAGDANA-035; SAGAI_VAGDANA-046=SAGAI_VAGDANA-046
Variant group P7-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Kanya-varana stars: Saptarshi view (avoid Dhanishtha, Shravana, Ashvini; approve P.Ashadha, Ardra, three Purvas) vs Yavaneshvara (includes Dhanishtha, Ashvini, Svati, Anuradha...) vs Jyotirnibandha-as-quoted in Samskara Ratnamala vs Kasyapa (marriage stars) — options: SAGAI_VAGDANA-001=; SAGAI_VAGDANA-001-P3C01=SAGAI_VAGDANA-001-P3C01; SAGAI_VAGDANA-001-P3C02=SAGAI_VAGDANA-001-P3C02; SAGAI_VAGDANA-006=SAGAI_VAGDANA-006; SAGAI_VAGDANA-007=SAGAI_VAGDANA-007; SAGAI_VAGDANA-008=SAGAI_VAGDANA-008; SAGAI_VAGDANA-011=SAGAI_VAGDANA-011; SAGAI_VAGDANA-030=SAGAI_VAGDANA-030; SAGAI_VAGDANA-035=SAGAI_VAGDANA-035; SAGAI_VAGDANA-046=SAGAI_VAGDANA-046; SAGAI_VAGDANA-052=SAGAI_VAGDANA-052; SAGAI_VAGDANA-053=SAGAI_VAGDANA-053; SAGAI_VAGDANA-054=SAGAI_VAGDANA-054

- P5 SAGAI_VAGDANA-031 [EXECUTABLE]: IF vara ∈ {Tuesday} THEN FORBID — applies when scope.stage ∈ {kanya_varana, vagdana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529
- P8 SAGAI_VAGDANA-035 [PARTIAL]: IF nakshatra.name ∈ {UttaraAshadha, PurvaPhalguni, PurvaAshadha, PurvaBhadrapada, Shravana, Dhanishtha, Ashvini, Krittika, Anuradha} THEN ALLOW — applies when scope.stage ∈ {kanya_varana, vagdana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Jyotirnibandha quoted), printed p.530
- BLOCKED SAGAI_VAGDANA-025 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vivaha: Vagdanavidhi (Kasyapa Samhita quoted), printed p.529
- BLOCKED SAGAI_VAGDANA-026 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529
- BLOCKED SAGAI_VAGDANA-027 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529
- Non-gating (kept, not evaluated): SAGAI_VAGDANA-032, SAGAI_VAGDANA-033, SAGAI_VAGDANA-034, SAGAI_VAGDANA-036, SAGAI_VAGDANA-039
- Non-resolving evidence (never resolves): SAGAI_VAGDANA-028, SAGAI_VAGDANA-029, SAGAI_VAGDANA-030, SAGAI_VAGDANA-037, SAGAI_VAGDANA-038, SAGAI_VAGDANA-040

### sagai_vagdana::Vidyamadhaviya (Vidyamadhava)::single::commentary — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: kanya_varana
Inputs: nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)
Variant group P7-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Kanya-varana stars: Saptarshi view (avoid Dhanishtha, Shravana, Ashvini; approve P.Ashadha, Ardra, three Purvas) vs Yavaneshvara (includes Dhanishtha, Ashvini, Svati, Anuradha...) vs Jyotirnibandha-as-quoted in Samskara Ratnamala vs Kasyapa (marriage stars) — options: SAGAI_VAGDANA-001=; SAGAI_VAGDANA-001-P3C01=SAGAI_VAGDANA-001-P3C01; SAGAI_VAGDANA-001-P3C02=SAGAI_VAGDANA-001-P3C02; SAGAI_VAGDANA-006=SAGAI_VAGDANA-006; SAGAI_VAGDANA-007=SAGAI_VAGDANA-007; SAGAI_VAGDANA-008=SAGAI_VAGDANA-008; SAGAI_VAGDANA-011=SAGAI_VAGDANA-011; SAGAI_VAGDANA-030=SAGAI_VAGDANA-030; SAGAI_VAGDANA-035=SAGAI_VAGDANA-035; SAGAI_VAGDANA-046=SAGAI_VAGDANA-046; SAGAI_VAGDANA-052=SAGAI_VAGDANA-052; SAGAI_VAGDANA-053=SAGAI_VAGDANA-053; SAGAI_VAGDANA-054=SAGAI_VAGDANA-054

- P5 SAGAI_VAGDANA-053 [EXECUTABLE]: IF nakshatra.name ∈ {Dhanishtha, Shravana, Ashvini} THEN FORBID — applies when scope.stage ∈ {kanya_varana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.174, n190)
- P8 SAGAI_VAGDANA-054 [PARTIAL]: IF nakshatra.name ∈ {Dhanishtha, UttaraAshadha, Ardra, PurvaPhalguni, PurvaAshadha, PurvaBhadrapada, UttaraBhadrapada, Anuradha, Ashvini, Swati} THEN ALLOW — applies when scope.stage ∈ {kanya_varana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.174, n190)
- BLOCKED SAGAI_VAGDANA-049 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.173, n189)
- BLOCKED SAGAI_VAGDANA-050 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.173, n189)
- BLOCKED SAGAI_VAGDANA-051 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.173, n189)
- BLOCKED SAGAI_VAGDANA-052 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.173, n189)

### sagai_vagdana::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED SAGAI_VAGDANA-013 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407
- BLOCKED SAGAI_VAGDANA-014 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=yoga — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407
- BLOCKED SAGAI_VAGDANA-015 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=karana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407
- BLOCKED SAGAI_VAGDANA-016 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407
- BLOCKED SAGAI_VAGDANA-017 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407
- BLOCKED SAGAI_VAGDANA-018 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407
- Non-gating (kept, not evaluated): SAGAI_VAGDANA-019, SAGAI_VAGDANA-020
- Non-resolving evidence (never resolves): SAGAI_VAGDANA-022, SAGAI_VAGDANA-023

### sagai_vagdana::Garuda Purana::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): SAGAI_VAGDANA-024

### sagai_vagdana::Sankhayana Grhyasutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): SAGAI_VAGDANA-055, SAGAI_VAGDANA-056, SAGAI_VAGDANA-057

## simantonnayana (PRIORITY)

- Inputs used by executable checks: custom.prescribes_candidate, day.is_surya_sankranti, lagna.sign, nakshatra.name, navamsha.sign, paksha, pregnancy.delivered, pregnancy.is_first, pregnancy.month_ordinal, pregnancy.month_system, pregnancy.quickening_occurred, rite.omitted_before_birth, ritual.holding_son, ritual.nandimukha_on_previous_day, ritual.pumsavana_previously_performed, scope.stage, simanta.performed_in_earlier_pregnancy, simanta.samskara_view, time.named_segments, tithi.is_amavasya, tithi.is_purnima, tithi.ordinal, vara
- Complete profiles (default switches): simantonnayana::Baudhayana Grhyasutra::single::root, simantonnayana::Garuda Purana::single::root, simantonnayana::Gobhila Grhyasutra::single::root, simantonnayana::Jyotirnibandha quoting Kaladipika::single::root, simantonnayana::Jyotirnibandha quoting Narada (work not specified in quotation)::single::root, simantonnayana::Kausitaki Grhyasutra::single::root, simantonnayana::Kauthuma Grhyasutra::single::root, simantonnayana::Khadira Grhyasutra::single::root, simantonnayana::Paraskara Grhyasutra (with Parisista)::single::root, simantonnayana::Saam TV: Dohale Jevan History::single::root, simantonnayana::Sankhayana Grhyasutra::single::root, simantonnayana::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root, simantonnayana::Vidyamadhaviya (Vidyamadhava)::single::root, simantonnayana::Yajnavalkya Smrti::single::root
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, chandra_vasa, chaturmas, deity, disha_shool, eclipses, ganda_moola, karana, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, sequence, yoga | STATED: apavada, bhadra, calendar_recording, chandra_bala, event_relative_day, guru_shukra_asta, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, scope, tara_bala, time_of_day, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### simantonnayana::Baudhayana Grhyasutra::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: simanta
Inputs: pregnancy.is_first (boolean, none); pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name)
Variant group P5-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month across witnesses (Grhya 3/4/6/7/8, NP, Shighrabodha 8th only) — options: SIMANTONNAYANA-055=SIMANTONNAYANA-055; SIMANTONNAYANA-056=SIMANTONNAYANA-056; SIMANTONNAYANA-057=SIMANTONNAYANA-057; SIMANTONNAYANA-058=SIMANTONNAYANA-058; SIMANTONNAYANA-059=SIMANTONNAYANA-059; SIMANTONNAYANA-061=SIMANTONNAYANA-061; SIMANTONNAYANA-062=SIMANTONNAYANA-062; SIMANTONNAYANA-063=SIMANTONNAYANA-063; SIMANTONNAYANA-064=SIMANTONNAYANA-064; SIMANTONNAYANA-065=SIMANTONNAYANA-065; SIMANTONNAYANA-067=SIMANTONNAYANA-067; SIMANTONNAYANA-069=SIMANTONNAYANA-069; SIMANTONNAYANA-082=SIMANTONNAYANA-082

- P6 SIMANTONNAYANA-061 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {4} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Baudhayana Grhyasutra 1.10.1

### simantonnayana::Garuda Purana::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: simanta
Inputs: pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name)

- P6 SIMANTONNAYANA-030 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Garuda Purana 93.11
- Non-resolving evidence (never resolves): SIMANTONNAYANA-081

### simantonnayana::Gobhila Grhyasutra::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: simanta
Inputs: pregnancy.is_first (boolean, none); pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name); time.named_segments (string_set, set of caller-declared named segments)
Variant group P5-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month across witnesses (Grhya 3/4/6/7/8, NP, Shighrabodha 8th only) — options: SIMANTONNAYANA-055=SIMANTONNAYANA-055; SIMANTONNAYANA-056=SIMANTONNAYANA-056; SIMANTONNAYANA-057=SIMANTONNAYANA-057; SIMANTONNAYANA-058=SIMANTONNAYANA-058; SIMANTONNAYANA-059=SIMANTONNAYANA-059; SIMANTONNAYANA-061=SIMANTONNAYANA-061; SIMANTONNAYANA-062=SIMANTONNAYANA-062; SIMANTONNAYANA-063=SIMANTONNAYANA-063; SIMANTONNAYANA-064=SIMANTONNAYANA-064; SIMANTONNAYANA-065=SIMANTONNAYANA-065; SIMANTONNAYANA-067=SIMANTONNAYANA-067; SIMANTONNAYANA-069=SIMANTONNAYANA-069; SIMANTONNAYANA-082=SIMANTONNAYANA-082
Variant group P6-C08 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month (pass6 additions): Kauthuma 4; Yajnavalkya 6/8; Gobhila 4/6/8; Laugakshi 3; Baijavapa 4/5/6; Jyotir-Vasishtha 4/7/6/8; Viramitrodaya 3-10 with fallback — options: SIMANTONNAYANA-087=SIMANTONNAYANA-087; SIMANTONNAYANA-091=SIMANTONNAYANA-091; SIMANTONNAYANA-092=SIMANTONNAYANA-092; SIMANTONNAYANA-098=SIMANTONNAYANA-098; SIMANTONNAYANA-108=SIMANTONNAYANA-108; SIMANTONNAYANA-109=SIMANTONNAYANA-109; SIMANTONNAYANA-110=SIMANTONNAYANA-110; SIMANTONNAYANA-111=SIMANTONNAYANA-111
Variant group P6-C09 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta time of day: Gobhila morning, Kauthuma dawn bath, Apastamba silence until star-rise, Narada-as-quoted day only for Brahmin/Kshatriya — options: SIMANTONNAYANA-089=SIMANTONNAYANA-089; SIMANTONNAYANA-099=SIMANTONNAYANA-099; SIMANTONNAYANA-104=SIMANTONNAYANA-104; SIMANTONNAYANA-121=SIMANTONNAYANA-121

- P6 SIMANTONNAYANA-056 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {4, 6, 8} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Gobhila Grhyasutra 2.7.1–2
- P6 SIMANTONNAYANA-098 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {4, 6, 8} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Gobhila Grhyasutra 2.7.2
- P6 SIMANTONNAYANA-099 [EXECUTABLE]: IF "pratah" ∈ time.named_segments THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CALLER_DECLARED named segment membership; segment boundaries NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Gobhila Grhyasutra 2.7.3
- Non-gating (kept, not evaluated): SIMANTONNAYANA-100, SIMANTONNAYANA-101

### simantonnayana::Jyotirnibandha quoting Kaladipika::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Mediated quotation: a separate profile, never combined with the host text (J-15).
Stages: simanta
Inputs: paksha (string, enumerated name); scope.stage (string, enumerated name)

- P6 SIMANTONNAYANA-027 [EXECUTABLE]: IF paksha ∈ {Shukla} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Jyotirnibandha Simantonnayana v8 quoting Kaladipika, printed110/PDF129; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U

### simantonnayana::Jyotirnibandha quoting Narada (work not specified in quotation)::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Mediated quotation: a separate profile, never combined with the host text (J-15).
Stages: simanta
Inputs: pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name); vara (string, enumerated name)
Variant group P7-C10 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta weekdays: MM 3.4 Sun/Thu/Tue (commentary extension) and MC/NP (same) vs Raman and Narada-in-JN exclusions (existing conflict; MM joins the MC side) — options: SIMANTONNAYANA-002=SIMANTONNAYANA-002; SIMANTONNAYANA-009=SIMANTONNAYANA-009; SIMANTONNAYANA-024=SIMANTONNAYANA-024; SIMANTONNAYANA-025=SIMANTONNAYANA-025; SIMANTONNAYANA-026=SIMANTONNAYANA-026; SIMANTONNAYANA-039=SIMANTONNAYANA-039; SIMANTONNAYANA-040=SIMANTONNAYANA-040; SIMANTONNAYANA-073=SIMANTONNAYANA-073; SIMANTONNAYANA-084=SIMANTONNAYANA-084; SIMANTONNAYANA-122=SIMANTONNAYANA-122; SIMANTONNAYANA-129=SIMANTONNAYANA-129

- P5 SIMANTONNAYANA-024 [EXECUTABLE]: IF vara ∈ {Tuesday} THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Jyotirnibandha, unnumbered Simantonnayana section v1 quoting Narada, printed110/PDF129; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U
- P5 SIMANTONNAYANA-025 [EXECUTABLE]: IF vara ∈ {Sunday} THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Jyotirnibandha, unnumbered Simantonnayana section v1 quoting Narada, printed110/PDF129; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U
- P5 SIMANTONNAYANA-026 [EXECUTABLE]: IF vara ∈ {Saturday} THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Jyotirnibandha, unnumbered Simantonnayana section v1 quoting Narada, printed110/PDF129; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U
- P6 SIMANTONNAYANA-023 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {4, 6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Jyotirnibandha, unnumbered Simantonnayana section v1 quoting Narada, printed110/PDF129; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U

### simantonnayana::Kausitaki Grhyasutra::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: simanta
Inputs: pregnancy.is_first (boolean, none); pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name)
Variant group P5-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month across witnesses (Grhya 3/4/6/7/8, NP, Shighrabodha 8th only) — options: SIMANTONNAYANA-055=SIMANTONNAYANA-055; SIMANTONNAYANA-056=SIMANTONNAYANA-056; SIMANTONNAYANA-057=SIMANTONNAYANA-057; SIMANTONNAYANA-058=SIMANTONNAYANA-058; SIMANTONNAYANA-059=SIMANTONNAYANA-059; SIMANTONNAYANA-061=SIMANTONNAYANA-061; SIMANTONNAYANA-062=SIMANTONNAYANA-062; SIMANTONNAYANA-063=SIMANTONNAYANA-063; SIMANTONNAYANA-064=SIMANTONNAYANA-064; SIMANTONNAYANA-065=SIMANTONNAYANA-065; SIMANTONNAYANA-067=SIMANTONNAYANA-067; SIMANTONNAYANA-069=SIMANTONNAYANA-069; SIMANTONNAYANA-082=SIMANTONNAYANA-082

- P6 SIMANTONNAYANA-058 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {7} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Kausitaki Grhyasutra 1.14.1

### simantonnayana::Kauthuma Grhyasutra::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: simanta, simanta_day_bath
Inputs: pregnancy.month_ordinal (integer, count / ordinal (see field name)); ritual.nandimukha_on_previous_day (boolean, none); scope.stage (string, enumerated name); time.named_segments (string_set, set of caller-declared named segments)
Variant group P6-C08 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month (pass6 additions): Kauthuma 4; Yajnavalkya 6/8; Gobhila 4/6/8; Laugakshi 3; Baijavapa 4/5/6; Jyotir-Vasishtha 4/7/6/8; Viramitrodaya 3-10 with fallback — options: SIMANTONNAYANA-087=SIMANTONNAYANA-087; SIMANTONNAYANA-091=SIMANTONNAYANA-091; SIMANTONNAYANA-092=SIMANTONNAYANA-092; SIMANTONNAYANA-098=SIMANTONNAYANA-098; SIMANTONNAYANA-108=SIMANTONNAYANA-108; SIMANTONNAYANA-109=SIMANTONNAYANA-109; SIMANTONNAYANA-110=SIMANTONNAYANA-110; SIMANTONNAYANA-111=SIMANTONNAYANA-111
Variant group P6-C09 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta time of day: Gobhila morning, Kauthuma dawn bath, Apastamba silence until star-rise, Narada-as-quoted day only for Brahmin/Kshatriya — options: SIMANTONNAYANA-089=SIMANTONNAYANA-089; SIMANTONNAYANA-099=SIMANTONNAYANA-099; SIMANTONNAYANA-104=SIMANTONNAYANA-104; SIMANTONNAYANA-121=SIMANTONNAYANA-121

- P6 SIMANTONNAYANA-087 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {4} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Kauthuma Grhyasutra kauthgs_9
- P6 SIMANTONNAYANA-088 [EXECUTABLE]: IF ritual.nandimukha_on_previous_day ∈ {True} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Kauthuma Grhyasutra kauthgs_9
- P6 SIMANTONNAYANA-089 [EXECUTABLE]: IF "usas" ∈ time.named_segments THEN REQUIRE — applies when scope.stage ∈ {simanta_day_bath} — endpoints: CALLER_DECLARED named segment membership; segment boundaries NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Kauthuma Grhyasutra kauthgs_9
- Non-gating (kept, not evaluated): SIMANTONNAYANA-090

### simantonnayana::Khadira Grhyasutra::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: simanta
Inputs: pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name)
Variant group P5-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month across witnesses (Grhya 3/4/6/7/8, NP, Shighrabodha 8th only) — options: SIMANTONNAYANA-055=SIMANTONNAYANA-055; SIMANTONNAYANA-056=SIMANTONNAYANA-056; SIMANTONNAYANA-057=SIMANTONNAYANA-057; SIMANTONNAYANA-058=SIMANTONNAYANA-058; SIMANTONNAYANA-059=SIMANTONNAYANA-059; SIMANTONNAYANA-061=SIMANTONNAYANA-061; SIMANTONNAYANA-062=SIMANTONNAYANA-062; SIMANTONNAYANA-063=SIMANTONNAYANA-063; SIMANTONNAYANA-064=SIMANTONNAYANA-064; SIMANTONNAYANA-065=SIMANTONNAYANA-065; SIMANTONNAYANA-067=SIMANTONNAYANA-067; SIMANTONNAYANA-069=SIMANTONNAYANA-069; SIMANTONNAYANA-082=SIMANTONNAYANA-082

- P6 SIMANTONNAYANA-057 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {4, 6} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Khadira Grhyasutra 2.2.24

### simantonnayana::Paraskara Grhyasutra (with Parisista)::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: simanta
Inputs: pregnancy.is_first (boolean, none); pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name)
Variant group P5-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month across witnesses (Grhya 3/4/6/7/8, NP, Shighrabodha 8th only) — options: SIMANTONNAYANA-055=SIMANTONNAYANA-055; SIMANTONNAYANA-056=SIMANTONNAYANA-056; SIMANTONNAYANA-057=SIMANTONNAYANA-057; SIMANTONNAYANA-058=SIMANTONNAYANA-058; SIMANTONNAYANA-059=SIMANTONNAYANA-059; SIMANTONNAYANA-061=SIMANTONNAYANA-061; SIMANTONNAYANA-062=SIMANTONNAYANA-062; SIMANTONNAYANA-063=SIMANTONNAYANA-063; SIMANTONNAYANA-064=SIMANTONNAYANA-064; SIMANTONNAYANA-065=SIMANTONNAYANA-065; SIMANTONNAYANA-067=SIMANTONNAYANA-067; SIMANTONNAYANA-069=SIMANTONNAYANA-069; SIMANTONNAYANA-082=SIMANTONNAYANA-082

- P6 SIMANTONNAYANA-055 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {6, 8} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Paraskara Grhyasutra (with Parisista) 1.15.2–3
- Non-gating (kept, not evaluated): SIMANTONNAYANA-096, SIMANTONNAYANA-097

### simantonnayana::Saam TV: Dohale Jevan History::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: dohale_jevan_as_described
Inputs: pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name)
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- P8 SIMANTONNAYANA-034 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {7} THEN ALLOW — applies when scope.stage ∈ {dohale_jevan_as_described} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Saam TV: Dohale Jevan History Dohale Jevan custom timing paragraph

### simantonnayana::Sankhayana Grhyasutra::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: simanta
Inputs: pregnancy.is_first (boolean, none); pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name)
Variant group P2-C07 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P2-C07 — options: ASVALAYANA_FOURTH=SIMANTONNAYANA-013; APASTAMBA_FIRST_FOURTH=SIMANTONNAYANA-017,SIMANTONNAYANA-018; SANKHAYANA_FIRST_SEVENTH=SIMANTONNAYANA-019; VASISTHA_4_6_8=SIMANTONNAYANA-021; RAMAN_FIRST_5_7=SIMANTONNAYANA-007-C01,SIMANTONNAYANA-007-C02

- P6 SIMANTONNAYANA-019 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {7} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Sankhayana Grhyasutra1.22.1; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9)
- Non-resolving evidence (never resolves): SIMANTONNAYANA-020

### simantonnayana::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Inputs: pregnancy.is_first (boolean, none); pregnancy.month_ordinal (integer, count / ordinal (see field name)); ritual.pumsavana_previously_performed (boolean, none); scope.stage (string, enumerated name)
Variant group P2-C07 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P2-C07 — options: ASVALAYANA_FOURTH=SIMANTONNAYANA-013; APASTAMBA_FIRST_FOURTH=SIMANTONNAYANA-017,SIMANTONNAYANA-018; SANKHAYANA_FIRST_SEVENTH=SIMANTONNAYANA-019; VASISTHA_4_6_8=SIMANTONNAYANA-021; RAMAN_FIRST_5_7=SIMANTONNAYANA-007-C01,SIMANTONNAYANA-007-C02

- P6 SIMANTONNAYANA-021 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {4, 6, 8} THEN REQUIRE — applies when ((scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) AND ritual.pumsavana_previously_performed ∈ {True}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: VrddhaVasisthaSamhita25.4; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed20/PDF34
- Non-resolving evidence (never resolves): SIMANTONNAYANA-022

### simantonnayana::Vidyamadhaviya (Vidyamadhava)::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: simanta
Inputs: lagna.sign (string, enumerated name); nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)

- P5 SIMANTONNAYANA-130 [EXECUTABLE]: IF nakshatra.name ∈ {Chitra, Ashvini, Swati, Dhanishtha, Shatabhisha, Anuradha} THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 (p.16, n35)
- P5 SIMANTONNAYANA-131 [EXECUTABLE]: IF lagna.sign ∈ {Scorpio, Leo} THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 (p.16, n35)

### simantonnayana::Yajnavalkya Smrti::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: simanta
Inputs: pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name)
Variant group P6-C08 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month (pass6 additions): Kauthuma 4; Yajnavalkya 6/8; Gobhila 4/6/8; Laugakshi 3; Baijavapa 4/5/6; Jyotir-Vasishtha 4/7/6/8; Viramitrodaya 3-10 with fallback — options: SIMANTONNAYANA-087=SIMANTONNAYANA-087; SIMANTONNAYANA-091=SIMANTONNAYANA-091; SIMANTONNAYANA-092=SIMANTONNAYANA-092; SIMANTONNAYANA-098=SIMANTONNAYANA-098; SIMANTONNAYANA-108=SIMANTONNAYANA-108; SIMANTONNAYANA-109=SIMANTONNAYANA-109; SIMANTONNAYANA-110=SIMANTONNAYANA-110; SIMANTONNAYANA-111=SIMANTONNAYANA-111

- P6 SIMANTONNAYANA-091 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Yajnavalkya Smrti YajñS_1.11

### simantonnayana::Apastamba Grhyasutra::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: simanta
Inputs: pregnancy.is_first (boolean, none); pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name)
Variant group P2-C07 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P2-C07 — options: ASVALAYANA_FOURTH=SIMANTONNAYANA-013; APASTAMBA_FIRST_FOURTH=SIMANTONNAYANA-017,SIMANTONNAYANA-018; SANKHAYANA_FIRST_SEVENTH=SIMANTONNAYANA-019; VASISTHA_4_6_8=SIMANTONNAYANA-021; RAMAN_FIRST_5_7=SIMANTONNAYANA-007-C01,SIMANTONNAYANA-007-C02
Variant group P6-C09 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta time of day: Gobhila morning, Kauthuma dawn bath, Apastamba silence until star-rise, Narada-as-quoted day only for Brahmin/Kshatriya — options: SIMANTONNAYANA-089=SIMANTONNAYANA-089; SIMANTONNAYANA-099=SIMANTONNAYANA-099; SIMANTONNAYANA-104=SIMANTONNAYANA-104; SIMANTONNAYANA-121=SIMANTONNAYANA-121

- P6 SIMANTONNAYANA-017 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {4} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Apastamba Grhyasutra14.1; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries
- P6 SIMANTONNAYANA-018 [EXECUTABLE]: IF pregnancy.is_first ∈ {True} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Apastamba Grhyasutra14.1; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries
- BLOCKED SIMANTONNAYANA-104 NON_EXECUTABLE/TEXT_SEMANTICS_NOT_SELECTION factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Apastamba Grhyasutra 14.7–8
- Non-gating (kept, not evaluated): SIMANTONNAYANA-102, SIMANTONNAYANA-103, SIMANTONNAYANA-105

### simantonnayana::Asvalayana Grhyasutra::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: simanta
Inputs: paksha (string, enumerated name); pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name)
Variant group P2-C07 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P2-C07 — options: ASVALAYANA_FOURTH=SIMANTONNAYANA-013; APASTAMBA_FIRST_FOURTH=SIMANTONNAYANA-017,SIMANTONNAYANA-018; SANKHAYANA_FIRST_SEVENTH=SIMANTONNAYANA-019; VASISTHA_4_6_8=SIMANTONNAYANA-021; RAMAN_FIRST_5_7=SIMANTONNAYANA-007-C01,SIMANTONNAYANA-007-C02

- P6 SIMANTONNAYANA-013 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {4} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Asvalayana Grhyasutra1.14.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- P6 SIMANTONNAYANA-014 [EXECUTABLE]: IF paksha ∈ {Shukla} THEN REQUIRE — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Asvalayana Grhyasutra1.14.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- BLOCKED SIMANTONNAYANA-015 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Asvalayana Grhyasutra1.14.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- Non-gating (kept, not evaluated): SIMANTONNAYANA-016, SIMANTONNAYANA-093, SIMANTONNAYANA-094, SIMANTONNAYANA-095

### simantonnayana::Chaturvarga Chintamani (Hemadri), Kalanirnaya portion::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: simanta, simanta_postpartum_missed
Inputs: paksha (string, enumerated name); pregnancy.delivered (boolean, none); pregnancy.is_first (boolean, none); pregnancy.month_ordinal (integer, count / ordinal (see field name)); pregnancy.quickening_occurred (boolean, none); rite.omitted_before_birth (boolean, none); ritual.holding_son (boolean, none); scope.stage (string, enumerated name); simanta.performed_in_earlier_pregnancy (boolean, none); simanta.samskara_view (string, enumerated name)
Variant group P7-C07 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month (pass7 additions): MM 3.4 4/6/8; Vidyamadhaviya-Atri 4/6/8 solar; Hemadri-quoted Shaunaka 4/6/8, Gobhila 4/6/8, Vishnu 6/8, Brihaspati 6/8, Baijavapa 4/5/6, Soma 6, Jyotihshastra 6/8, Shankha quickening-to-delivery — options: SIMANTONNAYANA-123=SIMANTONNAYANA-123; SIMANTONNAYANA-133=SIMANTONNAYANA-133; SIMANTONNAYANA-139=SIMANTONNAYANA-139; SIMANTONNAYANA-142=SIMANTONNAYANA-142; SIMANTONNAYANA-143=SIMANTONNAYANA-143; SIMANTONNAYANA-144=SIMANTONNAYANA-144; SIMANTONNAYANA-151=SIMANTONNAYANA-151; SIMANTONNAYANA-152=SIMANTONNAYANA-152; SIMANTONNAYANA-153=SIMANTONNAYANA-153; SIMANTONNAYANA-154=SIMANTONNAYANA-154
Variant group P7-C08 (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta repetition: Harita (once; woman-samskara) vs Vishnu-as-quoted (every pregnancy; foetus-samskara) — Hemadri gives a by-view vyavastha, no winner — options: SIMANTONNAYANA-148=SIMANTONNAYANA-148; SIMANTONNAYANA-149=SIMANTONNAYANA-149
Exception/cancellation P7-EDGE-003: mode ENCODED_IN_APPLICABILITY, executable True (SAME_SOURCE), guard —, targets SIMANTONNAYANA-148; relation "commentary_vyavastha_source_local"; limits "Hemadri: once (Harita) under the woman-samskara view; every pregnancy (Vishnu) under the foetus-samskara view. Source-local, alternatives preserved; not a winner over the other view."

- P5 SIMANTONNAYANA-148 [EXECUTABLE]: IF simanta.performed_in_earlier_pregnancy ∈ {True} THEN FORBID — applies when (scope.stage ∈ {simanta} AND simanta.samskara_view ∈ {woman_samskara}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)
- P6 SIMANTONNAYANA-139 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {4, 6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n768 (simantonnayana-kala)
- P6 SIMANTONNAYANA-140 [EXECUTABLE]: IF paksha ∈ {Shukla} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n768 (simantonnayana-kala)
- P6 SIMANTONNAYANA-142 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {4, 6, 8} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)
- P6 SIMANTONNAYANA-143 [EXECUTABLE]: IF (pregnancy.quickening_occurred ∈ {True} AND pregnancy.delivered ∈ {False}) THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)
- P6 SIMANTONNAYANA-144 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)
- P6 SIMANTONNAYANA-151 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n768 (simantonnayana-kala)
- P6 SIMANTONNAYANA-152 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n768 (simantonnayana-kala)
- P6 SIMANTONNAYANA-153 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {4, 5, 6} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n768 (simantonnayana-kala)
- P6 SIMANTONNAYANA-154 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {6} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n768 (simantonnayana-kala)
- P8 SIMANTONNAYANA-149 [EXECUTABLE]: IF simanta.performed_in_earlier_pregnancy ∈ {True} THEN ALLOW — applies when (scope.stage ∈ {simanta} AND simanta.samskara_view ∈ {foetus_samskara}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)
- P8 SIMANTONNAYANA-150 [EXECUTABLE]: IF (rite.omitted_before_birth ∈ {True} AND ritual.holding_son ∈ {True}) THEN ALLOW — applies when scope.stage ∈ {simanta_postpartum_missed} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)
- BLOCKED SIMANTONNAYANA-141 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n768 (simantonnayana-kala)
- BLOCKED SIMANTONNAYANA-145 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)
- BLOCKED SIMANTONNAYANA-146 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)
- BLOCKED SIMANTONNAYANA-147 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)

### simantonnayana::Dharmasindhu::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: simanta, simanta_postpartum_missed
Inputs: pregnancy.month_ordinal (integer, count / ordinal (see field name)); rite.omitted_before_birth (boolean, none); ritual.holding_son (boolean, none); scope.stage (string, enumerated name)
Variant group P4-C01 (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Dharmasindhu simanta once-only versus Katyayana every pregnancy — options: SIMANTONNAYANA-050=SIMANTONNAYANA-050; SIMANTONNAYANA-051=SIMANTONNAYANA-051
Variant group P7-C06 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta tithi 15 (purnima): Vidyamadhaviya commentary/Guru (excluded) vs unnamed quote (allowed); also MM 3.4 "parva excluded" and other tithi lists — options: SIMANTONNAYANA-004=SIMANTONNAYANA-004; SIMANTONNAYANA-048=SIMANTONNAYANA-048; SIMANTONNAYANA-054=SIMANTONNAYANA-054; SIMANTONNAYANA-072=SIMANTONNAYANA-072; SIMANTONNAYANA-085=SIMANTONNAYANA-085; SIMANTONNAYANA-117=SIMANTONNAYANA-117; SIMANTONNAYANA-118=SIMANTONNAYANA-118; SIMANTONNAYANA-119=SIMANTONNAYANA-119; SIMANTONNAYANA-124=SIMANTONNAYANA-124; SIMANTONNAYANA-134=SIMANTONNAYANA-134; SIMANTONNAYANA-136=SIMANTONNAYANA-136; SIMANTONNAYANA-138=SIMANTONNAYANA-138
Variant group SIMANTA_MONTHS (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C02 — options: SIMANTONNAYANA-001=SIMANTONNAYANA-001-P3C01,SIMANTONNAYANA-001-P3C02,SIMANTONNAYANA-001-P3C03,SIMANTONNAYANA-001-P3C04; SIMANTONNAYANA-007=SIMANTONNAYANA-007-C01,SIMANTONNAYANA-007-C02,SIMANTONNAYANA-007-C03; SIMANTONNAYANA-010=SIMANTONNAYANA-010-P3C01,SIMANTONNAYANA-010-P3C02,SIMANTONNAYANA-010-P3C03
Exception/cancellation P4-EDGE-001: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "limited_exception"; limits "No cross-source precedence established."
Exception/cancellation P4-EDGE-002: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "fallback_star_class"; limits "No cross-source precedence established."
Exception/cancellation P4-EDGE-003: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "postpartum_exception"; limits "Does not cancel other muhurta conditions. Sex-inclusive application of literal putra is unstated."

- P6 SIMANTONNAYANA-010-P3C01 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {4, 8, 6, 5, 9} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Dharmasindhu, Simantakala
- P8 SIMANTONNAYANA-010-P3C03 [EXECUTABLE]: IF (rite.omitted_before_birth ∈ {True} AND ritual.holding_son ∈ {True}) THEN ALLOW — applies when scope.stage ∈ {simanta_postpartum_missed} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Dharmasindhu, Simantakala
- BLOCKED SIMANTONNAYANA-010-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Simantakala
- BLOCKED SIMANTONNAYANA-011-P4C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Simantakala
- BLOCKED SIMANTONNAYANA-011-P4C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Simantakala
- BLOCKED SIMANTONNAYANA-011-P4C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Simantakala
- BLOCKED SIMANTONNAYANA-011-P4C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Simantakala
- BLOCKED SIMANTONNAYANA-011-P4C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Simantakala
- BLOCKED SIMANTONNAYANA-011-P4C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Simantakala
- BLOCKED SIMANTONNAYANA-048 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu Simantakala opening cross-reference + Pumsavana tithi paragraph
- BLOCKED SIMANTONNAYANA-049 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu Simantakala cross-reference + Pumsavana star paragraph
- BLOCKED SIMANTONNAYANA-050 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu Simantakala frequency sentences
- BLOCKED SIMANTONNAYANA-051 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu Simantakala Katyayana sentence

### simantonnayana::Gujarati Vishwakosh, Samskara::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: simanta
Inputs: custom.prescribes_candidate (boolean, none); pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name)
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- P8 SIMANTONNAYANA-031 [EXECUTABLE]: IF (pregnancy.month_ordinal ∈ {6, 8} OR custom.prescribes_candidate ∈ {True}) THEN ALLOW — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Gujarati Vishwakosh, Samskara Simantonnayana subentry
- BLOCKED SIMANTONNAYANA-032 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Gujarati Vishwakosh, Samskara Simantonnayana subentry
- Non-gating (kept, not evaluated): SIMANTONNAYANA-033

### simantonnayana::Kathaka Grhyasutra (Laugaksi)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: simanta
Inputs: pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name)
Variant group P5-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month across witnesses (Grhya 3/4/6/7/8, NP, Shighrabodha 8th only) — options: SIMANTONNAYANA-055=SIMANTONNAYANA-055; SIMANTONNAYANA-056=SIMANTONNAYANA-056; SIMANTONNAYANA-057=SIMANTONNAYANA-057; SIMANTONNAYANA-058=SIMANTONNAYANA-058; SIMANTONNAYANA-059=SIMANTONNAYANA-059; SIMANTONNAYANA-061=SIMANTONNAYANA-061; SIMANTONNAYANA-062=SIMANTONNAYANA-062; SIMANTONNAYANA-063=SIMANTONNAYANA-063; SIMANTONNAYANA-064=SIMANTONNAYANA-064; SIMANTONNAYANA-065=SIMANTONNAYANA-065; SIMANTONNAYANA-067=SIMANTONNAYANA-067; SIMANTONNAYANA-069=SIMANTONNAYANA-069; SIMANTONNAYANA-082=SIMANTONNAYANA-082

- P6 SIMANTONNAYANA-059 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {3} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Kathaka Grhyasutra (Laugaksi) LGS_31,1a
- BLOCKED SIMANTONNAYANA-060 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kathaka Grhyasutra (Laugaksi) LGS_31,2

### simantonnayana::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: simanta
Inputs: lagna.sign (string, enumerated name); nakshatra.name (string, enumerated name); navamsha.sign (string, enumerated name); pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name); tithi.is_amavasya (boolean, none); tithi.ordinal (integer, count / ordinal (see field name)); vara (string, enumerated name)
Variant group P7-C06 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta tithi 15 (purnima): Vidyamadhaviya commentary/Guru (excluded) vs unnamed quote (allowed); also MM 3.4 "parva excluded" and other tithi lists — options: SIMANTONNAYANA-004=SIMANTONNAYANA-004; SIMANTONNAYANA-048=SIMANTONNAYANA-048; SIMANTONNAYANA-054=SIMANTONNAYANA-054; SIMANTONNAYANA-072=SIMANTONNAYANA-072; SIMANTONNAYANA-085=SIMANTONNAYANA-085; SIMANTONNAYANA-117=SIMANTONNAYANA-117; SIMANTONNAYANA-118=SIMANTONNAYANA-118; SIMANTONNAYANA-119=SIMANTONNAYANA-119; SIMANTONNAYANA-124=SIMANTONNAYANA-124; SIMANTONNAYANA-134=SIMANTONNAYANA-134; SIMANTONNAYANA-136=SIMANTONNAYANA-136; SIMANTONNAYANA-138=SIMANTONNAYANA-138
Variant group P7-C10 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta weekdays: MM 3.4 Sun/Thu/Tue (commentary extension) and MC/NP (same) vs Raman and Narada-in-JN exclusions (existing conflict; MM joins the MC side) — options: SIMANTONNAYANA-002=SIMANTONNAYANA-002; SIMANTONNAYANA-009=SIMANTONNAYANA-009; SIMANTONNAYANA-024=SIMANTONNAYANA-024; SIMANTONNAYANA-025=SIMANTONNAYANA-025; SIMANTONNAYANA-026=SIMANTONNAYANA-026; SIMANTONNAYANA-039=SIMANTONNAYANA-039; SIMANTONNAYANA-040=SIMANTONNAYANA-040; SIMANTONNAYANA-073=SIMANTONNAYANA-073; SIMANTONNAYANA-084=SIMANTONNAYANA-084; SIMANTONNAYANA-122=SIMANTONNAYANA-122; SIMANTONNAYANA-129=SIMANTONNAYANA-129
Variant group P7D-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta and Guru/Shukra combustion: Raman ignores combustion; Piyushadhara limits the no-fault rule — options: SIMANTONNAYANA-008=SIMANTONNAYANA-008; SIMANTONNAYANA-012=SIMANTONNAYANA-012
Variant group SIMANTA_MONTHS (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C02 — options: SIMANTONNAYANA-001=SIMANTONNAYANA-001-P3C01,SIMANTONNAYANA-001-P3C02,SIMANTONNAYANA-001-P3C03,SIMANTONNAYANA-001-P3C04; SIMANTONNAYANA-007=SIMANTONNAYANA-007-C01,SIMANTONNAYANA-007-C02,SIMANTONNAYANA-007-C03; SIMANTONNAYANA-010=SIMANTONNAYANA-010-P3C01,SIMANTONNAYANA-010-P3C02,SIMANTONNAYANA-010-P3C03
Variant group SIMANTA_WEEKDAYS (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C02 — options: SIMANTONNAYANA-002=SIMANTONNAYANA-002; SIMANTONNAYANA-009=SIMANTONNAYANA-009

- P5 SIMANTONNAYANA-004 [EXECUTABLE]: IF (tithi.ordinal ∈ {4, 9, 14, 12, 6, 8} OR tithi.is_amavasya ∈ {True}) THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.8
- P6 SIMANTONNAYANA-001-P3C01 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.8–10
- P8 SIMANTONNAYANA-001-P3C03 [EXECUTABLE] switches=include_cross_source_definitions: IF SWITCH[include_cross_source_definitions: ON→ lagna.sign ∈ {Aries, Gemini, Leo, Libra, Sagittarius, Aquarius} | OFF→ NOT_STATED[male_sign: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]] THEN ALLOW — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.8–10 — definitions: male→DEF-SIGN-MALE_SIGN-VM [cross_source] (Vidyamadhaviya 1.17 root (DLI 2015.325850))
- P8 SIMANTONNAYANA-001-P3C04 [EXECUTABLE] switches=include_cross_source_definitions: IF SWITCH[include_cross_source_definitions: ON→ navamsha.sign ∈ {Aries, Gemini, Leo, Libra, Sagittarius, Aquarius} | OFF→ NOT_STATED[male_sign: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]] THEN ALLOW — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.8–10 — definitions: male→DEF-SIGN-MALE_SIGN-VM [cross_source] (Vidyamadhaviya 1.17 root (DLI 2015.325850))
- P8 SIMANTONNAYANA-002 [EXECUTABLE]: IF vara ∈ {Thursday, Sunday, Tuesday} THEN RECOMMEND — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.8
- P8 SIMANTONNAYANA-003 [EXECUTABLE]: IF nakshatra.name ∈ {Mrigashira, Pushya, Mula, Shravana, Punarvasu, Hasta, Revati, Rohini, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada} THEN RECOMMEND — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.8
- BLOCKED SIMANTONNAYANA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.8–10
- BLOCKED SIMANTONNAYANA-006-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.8
- BLOCKED SIMANTONNAYANA-006-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.8
- BLOCKED SIMANTONNAYANA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC Samskaraprakarana5.8 commentary, Piyushadhara printed234/PDF288

### simantonnayana::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: simanta
Inputs: pregnancy.is_first (boolean, none); pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name)

- P6 SIMANTONNAYANA-028 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {6, 8} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 14.15
- BLOCKED SIMANTONNAYANA-029 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.17

### simantonnayana::Muhurta Martanda (Narayana)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: simanta
Inputs: day.is_surya_sankranti (boolean, none); paksha (string, enumerated name); pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name); tithi.is_amavasya (boolean, none); tithi.is_purnima (boolean, none); tithi.ordinal (integer, count / ordinal (see field name))
Variant group P4C-DEFVAR-SIMANTONNAYANA-124 (DEFINITION_VARIANT, UNRESOLVED, default ALL_UNRESOLVED): Simanta on a tithi other than parvan and rikta tithis. — options: parva=MP=SIMANTONNAYANA-124; parva=VP=SIMANTONNAYANA-124; parva=VVS=SIMANTONNAYANA-124
Variant group P7-C06 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta tithi 15 (purnima): Vidyamadhaviya commentary/Guru (excluded) vs unnamed quote (allowed); also MM 3.4 "parva excluded" and other tithi lists — options: SIMANTONNAYANA-004=SIMANTONNAYANA-004; SIMANTONNAYANA-048=SIMANTONNAYANA-048; SIMANTONNAYANA-054=SIMANTONNAYANA-054; SIMANTONNAYANA-072=SIMANTONNAYANA-072; SIMANTONNAYANA-085=SIMANTONNAYANA-085; SIMANTONNAYANA-117=SIMANTONNAYANA-117; SIMANTONNAYANA-118=SIMANTONNAYANA-118; SIMANTONNAYANA-119=SIMANTONNAYANA-119; SIMANTONNAYANA-124=SIMANTONNAYANA-124; SIMANTONNAYANA-134=SIMANTONNAYANA-134; SIMANTONNAYANA-136=SIMANTONNAYANA-136; SIMANTONNAYANA-138=SIMANTONNAYANA-138
Variant group P7-C07 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month (pass7 additions): MM 3.4 4/6/8; Vidyamadhaviya-Atri 4/6/8 solar; Hemadri-quoted Shaunaka 4/6/8, Gobhila 4/6/8, Vishnu 6/8, Brihaspati 6/8, Baijavapa 4/5/6, Soma 6, Jyotihshastra 6/8, Shankha quickening-to-delivery — options: SIMANTONNAYANA-123=SIMANTONNAYANA-123; SIMANTONNAYANA-133=SIMANTONNAYANA-133; SIMANTONNAYANA-139=SIMANTONNAYANA-139; SIMANTONNAYANA-142=SIMANTONNAYANA-142; SIMANTONNAYANA-143=SIMANTONNAYANA-143; SIMANTONNAYANA-144=SIMANTONNAYANA-144; SIMANTONNAYANA-151=SIMANTONNAYANA-151; SIMANTONNAYANA-152=SIMANTONNAYANA-152; SIMANTONNAYANA-153=SIMANTONNAYANA-153; SIMANTONNAYANA-154=SIMANTONNAYANA-154

- P5 SIMANTONNAYANA-124 [EXECUTABLE] switches=include_cross_source_definitions: IF NOT_STATED[parva: DEFINITION_VARIANTS_UNRESOLVED_WITHOUT_EXPANSION: conflicting classical definitions; evaluated per alternative] THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Martanda (Narayana) 3.4 (p.24, n41) — alternatives: parva=MP: (tithi.ordinal ∈ {4, 9, 14} OR SWITCH[include_cross_source_definitions: ON→ (tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True}) | OFF→ NOT_STATED[parva: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]); parva=VP: (tithi.ordinal ∈ {4, 9, 14} OR SWITCH[include_cross_source_definitions: ON→ (tithi.ordinal ∈ {8, 14} OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True}) | OFF→ NOT_STATED[parva: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]); parva=VVS: (tithi.ordinal ∈ {4, 9, 14} OR SWITCH[include_cross_source_definitions: ON→ ((paksha ∈ {Krishna} AND tithi.ordinal ∈ {8, 14}) OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True}) | OFF→ NOT_STATED[parva: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]) — definitions: parvan→DEF-PARVA-MP/DEF-PARVA-VP/DEF-PARVA-VVS [cross_source] (Muhurta Prakasha (archive.org scan) chudakarana v.44 — Sanskrit verse line with printed numerals; Vishnu Purana 3.11.118 (GRETIL); Vriddha-Vasishtha Samhita (Raina ed.) vol.1 v.19 (Sanskrit only)); rikta→DEF-TITHI-RIKTA-MM [same_tradition] (Muhurta Martanda, Martandavallabha commentary (archive.org martanda pdf p.11 OCR))
- P6 SIMANTONNAYANA-123 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {4, 6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Martanda (Narayana) 3.4 (p.24, n41)
- BLOCKED SIMANTONNAYANA-125 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Martanda (Narayana) 3.4 (p.24, n41)
- BLOCKED SIMANTONNAYANA-126 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Martanda (Narayana) 3.4 (p.24, n41)
- BLOCKED SIMANTONNAYANA-127 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Martanda (Narayana) 3.4 (p.24, n41)
- BLOCKED SIMANTONNAYANA-128 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Martanda (Narayana) 3.4 (p.24, n41)

### simantonnayana::Muhurtha (B.V.Raman)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: simanta
Inputs: pregnancy.is_first (boolean, none); pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name); vara (string, enumerated name)
Variant group P2-C07 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P2-C07 — options: ASVALAYANA_FOURTH=SIMANTONNAYANA-013; APASTAMBA_FIRST_FOURTH=SIMANTONNAYANA-017,SIMANTONNAYANA-018; SANKHAYANA_FIRST_SEVENTH=SIMANTONNAYANA-019; VASISTHA_4_6_8=SIMANTONNAYANA-021; RAMAN_FIRST_5_7=SIMANTONNAYANA-007-C01,SIMANTONNAYANA-007-C02
Variant group P7-C06 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta tithi 15 (purnima): Vidyamadhaviya commentary/Guru (excluded) vs unnamed quote (allowed); also MM 3.4 "parva excluded" and other tithi lists — options: SIMANTONNAYANA-004=SIMANTONNAYANA-004; SIMANTONNAYANA-048=SIMANTONNAYANA-048; SIMANTONNAYANA-054=SIMANTONNAYANA-054; SIMANTONNAYANA-072=SIMANTONNAYANA-072; SIMANTONNAYANA-085=SIMANTONNAYANA-085; SIMANTONNAYANA-117=SIMANTONNAYANA-117; SIMANTONNAYANA-118=SIMANTONNAYANA-118; SIMANTONNAYANA-119=SIMANTONNAYANA-119; SIMANTONNAYANA-124=SIMANTONNAYANA-124; SIMANTONNAYANA-134=SIMANTONNAYANA-134; SIMANTONNAYANA-136=SIMANTONNAYANA-136; SIMANTONNAYANA-138=SIMANTONNAYANA-138
Variant group P7-C10 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta weekdays: MM 3.4 Sun/Thu/Tue (commentary extension) and MC/NP (same) vs Raman and Narada-in-JN exclusions (existing conflict; MM joins the MC side) — options: SIMANTONNAYANA-002=SIMANTONNAYANA-002; SIMANTONNAYANA-009=SIMANTONNAYANA-009; SIMANTONNAYANA-024=SIMANTONNAYANA-024; SIMANTONNAYANA-025=SIMANTONNAYANA-025; SIMANTONNAYANA-026=SIMANTONNAYANA-026; SIMANTONNAYANA-039=SIMANTONNAYANA-039; SIMANTONNAYANA-040=SIMANTONNAYANA-040; SIMANTONNAYANA-073=SIMANTONNAYANA-073; SIMANTONNAYANA-084=SIMANTONNAYANA-084; SIMANTONNAYANA-122=SIMANTONNAYANA-122; SIMANTONNAYANA-129=SIMANTONNAYANA-129
Variant group P7D-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta and Guru/Shukra combustion: Raman ignores combustion; Piyushadhara limits the no-fault rule — options: SIMANTONNAYANA-008=SIMANTONNAYANA-008; SIMANTONNAYANA-012=SIMANTONNAYANA-012
Variant group SIMANTA_MONTHS (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C02 — options: SIMANTONNAYANA-001=SIMANTONNAYANA-001-P3C01,SIMANTONNAYANA-001-P3C02,SIMANTONNAYANA-001-P3C03,SIMANTONNAYANA-001-P3C04; SIMANTONNAYANA-007=SIMANTONNAYANA-007-C01,SIMANTONNAYANA-007-C02,SIMANTONNAYANA-007-C03; SIMANTONNAYANA-010=SIMANTONNAYANA-010-P3C01,SIMANTONNAYANA-010-P3C02,SIMANTONNAYANA-010-P3C03
Variant group SIMANTA_WEEKDAYS (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C02 — options: SIMANTONNAYANA-002=SIMANTONNAYANA-002; SIMANTONNAYANA-009=SIMANTONNAYANA-009
Exception/cancellation P4-EDGE-004: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "timing_fallback"; limits "No cross-source precedence established."
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- P5 SIMANTONNAYANA-009 [PARTIAL]: IF vara ∈ {Sunday, Tuesday, Saturday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman, Muhurtha, 1948 first-edition witness, VII p.57
- P6 SIMANTONNAYANA-007-C01 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {5, 7} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman, Muhurtha, 1948 first-edition witness, VII pp.57–58
- P6 SIMANTONNAYANA-007-C02 [EXECUTABLE]: IF pregnancy.is_first ∈ {True} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman, Muhurtha, 1948 first-edition witness, VII pp.57–58
- BLOCKED SIMANTONNAYANA-007-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, VII pp.57–58
- BLOCKED SIMANTONNAYANA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, VII p.58
- BLOCKED SIMANTONNAYANA-052 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurtha (B.V.Raman) VII printed58/PDF63
- BLOCKED SIMANTONNAYANA-053 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurtha (B.V.Raman) VII printed57/PDF62
- BLOCKED SIMANTONNAYANA-054 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurtha (B.V.Raman) VII printed57/PDF62

### simantonnayana::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: day.is_surya_sankranti (boolean, none); paksha (string, enumerated name); tithi.is_amavasya (boolean, none); tithi.is_purnima (boolean, none); tithi.ordinal (integer, count / ordinal (see field name)); vara (string, enumerated name)
Variant group P4C-DEFVAR-SIMANTONNAYANA-072 (DEFINITION_VARIANT, UNRESOLVED, default ALL_UNRESOLVED): On a non-rikta, non-parva day. — options: parva=MP=SIMANTONNAYANA-072; parva=VP=SIMANTONNAYANA-072; parva=VVS=SIMANTONNAYANA-072
Variant group P5-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month across witnesses (Grhya 3/4/6/7/8, NP, Shighrabodha 8th only) — options: SIMANTONNAYANA-055=SIMANTONNAYANA-055; SIMANTONNAYANA-056=SIMANTONNAYANA-056; SIMANTONNAYANA-057=SIMANTONNAYANA-057; SIMANTONNAYANA-058=SIMANTONNAYANA-058; SIMANTONNAYANA-059=SIMANTONNAYANA-059; SIMANTONNAYANA-061=SIMANTONNAYANA-061; SIMANTONNAYANA-062=SIMANTONNAYANA-062; SIMANTONNAYANA-063=SIMANTONNAYANA-063; SIMANTONNAYANA-064=SIMANTONNAYANA-064; SIMANTONNAYANA-065=SIMANTONNAYANA-065; SIMANTONNAYANA-067=SIMANTONNAYANA-067; SIMANTONNAYANA-069=SIMANTONNAYANA-069; SIMANTONNAYANA-082=SIMANTONNAYANA-082
Variant group P7-C06 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta tithi 15 (purnima): Vidyamadhaviya commentary/Guru (excluded) vs unnamed quote (allowed); also MM 3.4 "parva excluded" and other tithi lists — options: SIMANTONNAYANA-004=SIMANTONNAYANA-004; SIMANTONNAYANA-048=SIMANTONNAYANA-048; SIMANTONNAYANA-054=SIMANTONNAYANA-054; SIMANTONNAYANA-072=SIMANTONNAYANA-072; SIMANTONNAYANA-085=SIMANTONNAYANA-085; SIMANTONNAYANA-117=SIMANTONNAYANA-117; SIMANTONNAYANA-118=SIMANTONNAYANA-118; SIMANTONNAYANA-119=SIMANTONNAYANA-119; SIMANTONNAYANA-124=SIMANTONNAYANA-124; SIMANTONNAYANA-134=SIMANTONNAYANA-134; SIMANTONNAYANA-136=SIMANTONNAYANA-136; SIMANTONNAYANA-138=SIMANTONNAYANA-138
Variant group P7-C10 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta weekdays: MM 3.4 Sun/Thu/Tue (commentary extension) and MC/NP (same) vs Raman and Narada-in-JN exclusions (existing conflict; MM joins the MC side) — options: SIMANTONNAYANA-002=SIMANTONNAYANA-002; SIMANTONNAYANA-009=SIMANTONNAYANA-009; SIMANTONNAYANA-024=SIMANTONNAYANA-024; SIMANTONNAYANA-025=SIMANTONNAYANA-025; SIMANTONNAYANA-026=SIMANTONNAYANA-026; SIMANTONNAYANA-039=SIMANTONNAYANA-039; SIMANTONNAYANA-040=SIMANTONNAYANA-040; SIMANTONNAYANA-073=SIMANTONNAYANA-073; SIMANTONNAYANA-084=SIMANTONNAYANA-084; SIMANTONNAYANA-122=SIMANTONNAYANA-122; SIMANTONNAYANA-129=SIMANTONNAYANA-129

- P5 SIMANTONNAYANA-072 [EXECUTABLE] switches=include_cross_source_definitions: IF NOT_STATED[parva: DEFINITION_VARIANTS_UNRESOLVED_WITHOUT_EXPANSION: conflicting classical definitions; evaluated per alternative] THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.322 — alternatives: parva=MP: (tithi.ordinal ∈ {4, 9, 14} OR SWITCH[include_cross_source_definitions: ON→ (tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True}) | OFF→ NOT_STATED[parva: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]); parva=VP: (tithi.ordinal ∈ {4, 9, 14} OR SWITCH[include_cross_source_definitions: ON→ (tithi.ordinal ∈ {8, 14} OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True}) | OFF→ NOT_STATED[parva: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]); parva=VVS: (tithi.ordinal ∈ {4, 9, 14} OR SWITCH[include_cross_source_definitions: ON→ ((paksha ∈ {Krishna} AND tithi.ordinal ∈ {8, 14}) OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True}) | OFF→ NOT_STATED[parva: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]) — definitions: rikta→DEF-TITHI-RIKTA-NP [same_text] (Narada Purana 1.56.136 (GRETIL)); parva→DEF-PARVA-MP/DEF-PARVA-VP/DEF-PARVA-VVS [cross_source] (Muhurta Prakasha (archive.org scan) chudakarana v.44 — Sanskrit verse line with printed numerals; Vishnu Purana 3.11.118 (GRETIL); Vriddha-Vasishtha Samhita (Raina ed.) vol.1 v.19 (Sanskrit only))
- P8 SIMANTONNAYANA-073 [EXECUTABLE]: IF vara ∈ {Tuesday, Thursday, Sunday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.322
- BLOCKED SIMANTONNAYANA-069 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.320–321
- BLOCKED SIMANTONNAYANA-070 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.321
- BLOCKED SIMANTONNAYANA-071 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.321
- BLOCKED SIMANTONNAYANA-074 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.322
- BLOCKED SIMANTONNAYANA-075 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.322
- BLOCKED SIMANTONNAYANA-076 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.323–325
- Non-resolving evidence (never resolves): SIMANTONNAYANA-078, SIMANTONNAYANA-079, SIMANTONNAYANA-080

### simantonnayana::Narada Samhita (Jyotisha)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: simanta
Inputs: nakshatra.name (string, enumerated name); pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name)
Variant group P3-C02 (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P3-C02 — options: A=SIMANTONNAYANA-039; B=SIMANTONNAYANA-040
Variant group P7-C10 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta weekdays: MM 3.4 Sun/Thu/Tue (commentary extension) and MC/NP (same) vs Raman and Narada-in-JN exclusions (existing conflict; MM joins the MC side) — options: SIMANTONNAYANA-002=SIMANTONNAYANA-002; SIMANTONNAYANA-009=SIMANTONNAYANA-009; SIMANTONNAYANA-024=SIMANTONNAYANA-024; SIMANTONNAYANA-025=SIMANTONNAYANA-025; SIMANTONNAYANA-026=SIMANTONNAYANA-026; SIMANTONNAYANA-039=SIMANTONNAYANA-039; SIMANTONNAYANA-040=SIMANTONNAYANA-040; SIMANTONNAYANA-073=SIMANTONNAYANA-073; SIMANTONNAYANA-084=SIMANTONNAYANA-084; SIMANTONNAYANA-122=SIMANTONNAYANA-122; SIMANTONNAYANA-129=SIMANTONNAYANA-129

- P5 SIMANTONNAYANA-041 [PARTIAL]: IF ((nakshatra.name ∈ {Mula, Jyeshtha, Ardra} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Ashlesha} | OFF→ NOT_STATED[अहि: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-TIKSHNA-NS: token अहि decodes only via T-NS-74-gloss]]) OR SWITCH[include_cross_source_definitions: ON→ (nakshatra.name ∈ {Krittika} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Vishakha} | OFF→ NOT_STATED[द्विदैवत्यं: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-MISHRA-NS: token द्विदैवत्यं decodes only via T-NS-74-gloss]] OR (nakshatra.name ∈ {Bharani} AND NOT_STATED[Bharani: GLOSS_ONLY_MEMBER_NOT_STATED:DEF-STAR-MISHRA-NS: Bharani is named only in the Hindi gloss, not in the Sanskrit (J-12)])) | OFF→ NOT_STATED[mishra: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]] OR SWITCH[include_cross_source_readings: ON→ nakshatra.name ∈ {PurvaPhalguni, PurvaAshadha, PurvaBhadrapada, Magha, Bharani} | OFF→ NOT_STATED[ugra: CROSS_SOURCE_READING_SWITCHED_OFF:DEF-STAR-UGRA-NS: label alignment rests on another witness (J-14)]]) THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Samhita (Jyotisha) 18.2 — definitions: tikshna→DEF-STAR-TIKSHNA-NS [same_text] (Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only)); mishra→DEF-STAR-MISHRA-NS [cross_source] (Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only)); ugra→DEF-STAR-UGRA-NS [same_text] (Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only))
- P6 SIMANTONNAYANA-035 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {4, 6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Samhita (Jyotisha) 18.1
- P8 SIMANTONNAYANA-046 [EXECUTABLE]: IF nakshatra.name ∈ {Punarvasu} THEN RECOMMEND — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Samhita (Jyotisha) 6.9
- P8 SIMANTONNAYANA-047 [EXECUTABLE]: IF nakshatra.name ∈ {Dhanishtha, Shatabhisha, Revati} THEN ALLOW — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Samhita (Jyotisha) 6.23–25; printed72/PDF82
- BLOCKED SIMANTONNAYANA-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 18.1
- BLOCKED SIMANTONNAYANA-037 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 18.1
- BLOCKED SIMANTONNAYANA-038 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 18.1
- BLOCKED SIMANTONNAYANA-039 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 18.2 root
- BLOCKED SIMANTONNAYANA-040 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 18.2 Hindi tika
- BLOCKED SIMANTONNAYANA-042 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 18.3
- BLOCKED SIMANTONNAYANA-043 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 18.5
- BLOCKED SIMANTONNAYANA-044 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 18.5
- BLOCKED SIMANTONNAYANA-045 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 18.5

### simantonnayana::Shighrabodha (with Hindi commentary)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: simanta
Inputs: lagna.degree_in_sign (exact, degree of arc within the lagna sign (exact rational, 0 <= d < 30)); lagna.sign (string, enumerated name); pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name); vara (string, enumerated name)
Variant group P4C-DEFVAR-SIMANTONNAYANA-086 (DEFINITION_VARIANT, UNRESOLVED, default ALL_UNRESOLVED): Lagna other than movable (cara). — options: chara_sign=JN+PD+VM=SIMANTONNAYANA-086; chara_sign=SPLIT=SIMANTONNAYANA-086
Variant group P5-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month across witnesses (Grhya 3/4/6/7/8, NP, Shighrabodha 8th only) — options: SIMANTONNAYANA-055=SIMANTONNAYANA-055; SIMANTONNAYANA-056=SIMANTONNAYANA-056; SIMANTONNAYANA-057=SIMANTONNAYANA-057; SIMANTONNAYANA-058=SIMANTONNAYANA-058; SIMANTONNAYANA-059=SIMANTONNAYANA-059; SIMANTONNAYANA-061=SIMANTONNAYANA-061; SIMANTONNAYANA-062=SIMANTONNAYANA-062; SIMANTONNAYANA-063=SIMANTONNAYANA-063; SIMANTONNAYANA-064=SIMANTONNAYANA-064; SIMANTONNAYANA-065=SIMANTONNAYANA-065; SIMANTONNAYANA-067=SIMANTONNAYANA-067; SIMANTONNAYANA-069=SIMANTONNAYANA-069; SIMANTONNAYANA-082=SIMANTONNAYANA-082
Variant group P7-C06 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta tithi 15 (purnima): Vidyamadhaviya commentary/Guru (excluded) vs unnamed quote (allowed); also MM 3.4 "parva excluded" and other tithi lists — options: SIMANTONNAYANA-004=SIMANTONNAYANA-004; SIMANTONNAYANA-048=SIMANTONNAYANA-048; SIMANTONNAYANA-054=SIMANTONNAYANA-054; SIMANTONNAYANA-072=SIMANTONNAYANA-072; SIMANTONNAYANA-085=SIMANTONNAYANA-085; SIMANTONNAYANA-117=SIMANTONNAYANA-117; SIMANTONNAYANA-118=SIMANTONNAYANA-118; SIMANTONNAYANA-119=SIMANTONNAYANA-119; SIMANTONNAYANA-124=SIMANTONNAYANA-124; SIMANTONNAYANA-134=SIMANTONNAYANA-134; SIMANTONNAYANA-136=SIMANTONNAYANA-136; SIMANTONNAYANA-138=SIMANTONNAYANA-138
Variant group P7-C10 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta weekdays: MM 3.4 Sun/Thu/Tue (commentary extension) and MC/NP (same) vs Raman and Narada-in-JN exclusions (existing conflict; MM joins the MC side) — options: SIMANTONNAYANA-002=SIMANTONNAYANA-002; SIMANTONNAYANA-009=SIMANTONNAYANA-009; SIMANTONNAYANA-024=SIMANTONNAYANA-024; SIMANTONNAYANA-025=SIMANTONNAYANA-025; SIMANTONNAYANA-026=SIMANTONNAYANA-026; SIMANTONNAYANA-039=SIMANTONNAYANA-039; SIMANTONNAYANA-040=SIMANTONNAYANA-040; SIMANTONNAYANA-073=SIMANTONNAYANA-073; SIMANTONNAYANA-084=SIMANTONNAYANA-084; SIMANTONNAYANA-122=SIMANTONNAYANA-122; SIMANTONNAYANA-129=SIMANTONNAYANA-129

- P5 SIMANTONNAYANA-086 [PARTIAL]: IF NOT_STATED[chara_sign: DEFINITION_VARIANTS_UNRESOLVED_WITHOUT_EXPANSION: conflicting classical definitions; evaluated per alternative] THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Shighrabodha (with Hindi commentary) v.5, printed p.45 (inferred) — alternatives: chara_sign=JN+PD+VM: SWITCH[include_cross_source_definitions: ON→ lagna.sign ∈ {Aries, Cancer, Libra, Capricorn} | OFF→ NOT_STATED[chara_sign: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]; chara_sign=SPLIT: SWITCH[include_cross_source_definitions: ON→ (lagna.sign ∈ {Aries, Cancer, Libra, Capricorn} OR SWITCH[include_cross_source_definitions: ON→ ((lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} AND lagna.degree_in_sign > 15/1 (exact)) OR (lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} AND lagna.degree_in_sign = 15/1 (exact) AND NOT_STATED[dual-sign half boundary: BOUNDARY_POINT_NOT_STATED:DEF-SIGN-CHARA_SIGN-VM-SPLIT: whether degree 15 of a dual sign belongs to the first or the second half is not stated])) | OFF→ (lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} AND NOT_STATED[dual-sign half: SIGN_LENGTH_CROSS_SOURCE_SWITCHED_OFF:DEF-SIGN-CHARA_SIGN-VM-SPLIT: the 30-bhaga sign length is stated only in other works (W-MM-comm-rashi30, W-MM-comm-rashi30-kh1904, W-MM-comm-rashi30-ia2021, W-MM-comm-hora15-ia2021, W-VVS-6.95); include_cross_source_definitions=false])]) | OFF→ NOT_STATED[chara_sign: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]] — definitions: movable→DEF-SIGN-CHARA_SIGN-JN/DEF-SIGN-CHARA_SIGN-PD/DEF-SIGN-CHARA_SIGN-VM/DEF-SIGN-CHARA_SIGN-VM-SPLIT [cross_source] (Jyotirnibandha (Anandashram 85), lagna section v.26, quoting Jyotishprakasha: "चरस्थिरद्विस्वभावा मेषाद्या राशयः क्रमात्" (OCR "योतिष्यकाशे-चरस्थिरद्विस्वभावा मेषाद्या रायः क्रमात्‌"); Muhurta Chintamani with Piyushadhara (Govinda) and Pitambara, archive.org djvu OCR (frozen pass2/piyushadhara_djvu.txt) — commentary on MC 13 (griha pravesha): "चरलग्नानि मेषकर्कतुलामकराः उपलक्षणत्वात्तदंशा अपि" (OCR "मेषककतुरामकराः"); Vidyamadhaviya 1.17 root (DLI 2015.325850))
- P6 SIMANTONNAYANA-082 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Shighrabodha (with Hindi commentary) Pumsavana-simanta muhurta v.5, printed p.45 (inferred)
- P8 SIMANTONNAYANA-084 [EXECUTABLE]: IF vara ∈ {Tuesday, Sunday, Thursday} THEN RECOMMEND — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Shighrabodha (with Hindi commentary) v.4, printed p.45 (inferred)
- BLOCKED SIMANTONNAYANA-083 NON_EXECUTABLE/IN_SOURCE_CROSS_REFERENCE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Shighrabodha (with Hindi commentary) v.4, printed p.45 (inferred)
- BLOCKED SIMANTONNAYANA-085 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Shighrabodha (with Hindi commentary) v.4, printed p.45 (inferred)

### simantonnayana::Vidyamadhaviya (Vidyamadhava)::single::commentary — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: simanta
Inputs: pregnancy.is_first (boolean, none); pregnancy.month_ordinal (integer, count / ordinal (see field name)); pregnancy.month_system (string, enumerated name); scope.stage (string, enumerated name); tithi.is_amavasya (boolean, none); tithi.ordinal (integer, count / ordinal (see field name))
Variant group P7-C06 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta tithi 15 (purnima): Vidyamadhaviya commentary/Guru (excluded) vs unnamed quote (allowed); also MM 3.4 "parva excluded" and other tithi lists — options: SIMANTONNAYANA-004=SIMANTONNAYANA-004; SIMANTONNAYANA-048=SIMANTONNAYANA-048; SIMANTONNAYANA-054=SIMANTONNAYANA-054; SIMANTONNAYANA-072=SIMANTONNAYANA-072; SIMANTONNAYANA-085=SIMANTONNAYANA-085; SIMANTONNAYANA-117=SIMANTONNAYANA-117; SIMANTONNAYANA-118=SIMANTONNAYANA-118; SIMANTONNAYANA-119=SIMANTONNAYANA-119; SIMANTONNAYANA-124=SIMANTONNAYANA-124; SIMANTONNAYANA-134=SIMANTONNAYANA-134; SIMANTONNAYANA-136=SIMANTONNAYANA-136; SIMANTONNAYANA-138=SIMANTONNAYANA-138
Variant group P7-C07 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month (pass7 additions): MM 3.4 4/6/8; Vidyamadhaviya-Atri 4/6/8 solar; Hemadri-quoted Shaunaka 4/6/8, Gobhila 4/6/8, Vishnu 6/8, Brihaspati 6/8, Baijavapa 4/5/6, Soma 6, Jyotihshastra 6/8, Shankha quickening-to-delivery — options: SIMANTONNAYANA-123=SIMANTONNAYANA-123; SIMANTONNAYANA-133=SIMANTONNAYANA-133; SIMANTONNAYANA-139=SIMANTONNAYANA-139; SIMANTONNAYANA-142=SIMANTONNAYANA-142; SIMANTONNAYANA-143=SIMANTONNAYANA-143; SIMANTONNAYANA-144=SIMANTONNAYANA-144; SIMANTONNAYANA-151=SIMANTONNAYANA-151; SIMANTONNAYANA-152=SIMANTONNAYANA-152; SIMANTONNAYANA-153=SIMANTONNAYANA-153; SIMANTONNAYANA-154=SIMANTONNAYANA-154

- P5 SIMANTONNAYANA-134 [EXECUTABLE]: IF (tithi.is_amavasya ∈ {True} OR tithi.ordinal ∈ {4, 9, 14}) THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 comm. (p.17, n36) — definitions: rikta→DEF-TITHI-RIKTA-VM [same_text] (Vidyamadhaviya 1.38 (DLI 2015.325850, with Muhurtadipika))
- P6 SIMANTONNAYANA-133 [EXECUTABLE]: IF (pregnancy.month_ordinal ∈ {4, 6, 8} AND pregnancy.month_system ∈ {solar}) THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: INTEGER_EQUALITY on solar pregnancy month ordinal (source states solar) — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 comm. (p.17, n36)
- P6 SIMANTONNAYANA-135 [EXECUTABLE]: IF pregnancy.month_system ∈ {solar} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 comm. (p.17, n36)
- P8 SIMANTONNAYANA-138 [EXECUTABLE]: IF tithi.ordinal ∈ {15} THEN ALLOW — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 comm. (p.17, n36)
- BLOCKED SIMANTONNAYANA-132 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 comm. (p.17, n36)
- BLOCKED SIMANTONNAYANA-136 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 comm. (p.17, n36)
- BLOCKED SIMANTONNAYANA-137 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=bhadra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 comm. (p.17, n36)

### simantonnayana::Viramitrodaya, Samskara Prakasha (Mitra Mishra)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: simanta
Inputs: pregnancy.month_ordinal (integer, count / ordinal (see field name)); scope.stage (string, enumerated name); tithi.ordinal (integer, count / ordinal (see field name))
Variant group P6-C08 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month (pass6 additions): Kauthuma 4; Yajnavalkya 6/8; Gobhila 4/6/8; Laugakshi 3; Baijavapa 4/5/6; Jyotir-Vasishtha 4/7/6/8; Viramitrodaya 3-10 with fallback — options: SIMANTONNAYANA-087=SIMANTONNAYANA-087; SIMANTONNAYANA-091=SIMANTONNAYANA-091; SIMANTONNAYANA-092=SIMANTONNAYANA-092; SIMANTONNAYANA-098=SIMANTONNAYANA-098; SIMANTONNAYANA-108=SIMANTONNAYANA-108; SIMANTONNAYANA-109=SIMANTONNAYANA-109; SIMANTONNAYANA-110=SIMANTONNAYANA-110; SIMANTONNAYANA-111=SIMANTONNAYANA-111
Variant group P6-C09 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta time of day: Gobhila morning, Kauthuma dawn bath, Apastamba silence until star-rise, Narada-as-quoted day only for Brahmin/Kshatriya — options: SIMANTONNAYANA-089=SIMANTONNAYANA-089; SIMANTONNAYANA-099=SIMANTONNAYANA-099; SIMANTONNAYANA-104=SIMANTONNAYANA-104; SIMANTONNAYANA-121=SIMANTONNAYANA-121
Variant group P7-C06 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta tithi 15 (purnima): Vidyamadhaviya commentary/Guru (excluded) vs unnamed quote (allowed); also MM 3.4 "parva excluded" and other tithi lists — options: SIMANTONNAYANA-004=SIMANTONNAYANA-004; SIMANTONNAYANA-048=SIMANTONNAYANA-048; SIMANTONNAYANA-054=SIMANTONNAYANA-054; SIMANTONNAYANA-072=SIMANTONNAYANA-072; SIMANTONNAYANA-085=SIMANTONNAYANA-085; SIMANTONNAYANA-117=SIMANTONNAYANA-117; SIMANTONNAYANA-118=SIMANTONNAYANA-118; SIMANTONNAYANA-119=SIMANTONNAYANA-119; SIMANTONNAYANA-124=SIMANTONNAYANA-124; SIMANTONNAYANA-134=SIMANTONNAYANA-134; SIMANTONNAYANA-136=SIMANTONNAYANA-136; SIMANTONNAYANA-138=SIMANTONNAYANA-138
Variant group P7-C10 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta weekdays: MM 3.4 Sun/Thu/Tue (commentary extension) and MC/NP (same) vs Raman and Narada-in-JN exclusions (existing conflict; MM joins the MC side) — options: SIMANTONNAYANA-002=SIMANTONNAYANA-002; SIMANTONNAYANA-009=SIMANTONNAYANA-009; SIMANTONNAYANA-024=SIMANTONNAYANA-024; SIMANTONNAYANA-025=SIMANTONNAYANA-025; SIMANTONNAYANA-026=SIMANTONNAYANA-026; SIMANTONNAYANA-039=SIMANTONNAYANA-039; SIMANTONNAYANA-040=SIMANTONNAYANA-040; SIMANTONNAYANA-073=SIMANTONNAYANA-073; SIMANTONNAYANA-084=SIMANTONNAYANA-084; SIMANTONNAYANA-122=SIMANTONNAYANA-122; SIMANTONNAYANA-129=SIMANTONNAYANA-129
Exception/cancellation P6-EDGE-005: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "later_month_if_earlier_impossible_source_local"; limits "Author's fallback ordering over months 3-10; not a ranking of the quoted authorities."

- P5 SIMANTONNAYANA-119 [EXECUTABLE] switches=include_cross_source_definitions: IF (tithi.ordinal ∈ {8, 6} OR SWITCH[include_cross_source_definitions: ON→ tithi.ordinal ∈ {4, 9, 14} | OFF→ NOT_STATED[rikta: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]) THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.175 — definitions: rikta→DEF-TITHI-RIKTA-BS/DEF-TITHI-RIKTA-BY/DEF-TITHI-RIKTA-JN/DEF-TITHI-RIKTA-MC/DEF-TITHI-RIKTA-MM/DEF-TITHI-RIKTA-NP/DEF-TITHI-RIKTA-TY/DEF-TITHI-RIKTA-VM/DEF-TITHI-RIKTA-VVS [cross_source] (Brhadyatra ch.3 (titiguna), GRETIL Pingree e-text; Brhat Samhita 98.2cd (GRETIL); Jyotirnibandha (Anandashrama 85), Shripati quoted (tithi chapter v.7))
- P8 SIMANTONNAYANA-109 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {3} THEN ALLOW — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.173
- P8 SIMANTONNAYANA-110 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {4, 5, 6} THEN ALLOW — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.173
- P8 SIMANTONNAYANA-111 [EXECUTABLE]: IF pregnancy.month_ordinal ∈ {4, 6, 7, 8} THEN ALLOW — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.173
- BLOCKED SIMANTONNAYANA-108 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.173
- BLOCKED SIMANTONNAYANA-113 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=calendar_recording — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.174
- BLOCKED SIMANTONNAYANA-114 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=calendar_recording — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.174
- BLOCKED SIMANTONNAYANA-115 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=calendar_recording — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.174
- BLOCKED SIMANTONNAYANA-116 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.174
- BLOCKED SIMANTONNAYANA-117 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.175
- BLOCKED SIMANTONNAYANA-118 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.175
- BLOCKED SIMANTONNAYANA-120 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.175
- BLOCKED SIMANTONNAYANA-121 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.175
- BLOCKED SIMANTONNAYANA-122 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.175
- Non-gating (kept, not evaluated): SIMANTONNAYANA-112

### simantonnayana::Agnivesya Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P5-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month across witnesses (Grhya 3/4/6/7/8, NP, Shighrabodha 8th only) — options: SIMANTONNAYANA-055=SIMANTONNAYANA-055; SIMANTONNAYANA-056=SIMANTONNAYANA-056; SIMANTONNAYANA-057=SIMANTONNAYANA-057; SIMANTONNAYANA-058=SIMANTONNAYANA-058; SIMANTONNAYANA-059=SIMANTONNAYANA-059; SIMANTONNAYANA-061=SIMANTONNAYANA-061; SIMANTONNAYANA-062=SIMANTONNAYANA-062; SIMANTONNAYANA-063=SIMANTONNAYANA-063; SIMANTONNAYANA-064=SIMANTONNAYANA-064; SIMANTONNAYANA-065=SIMANTONNAYANA-065; SIMANTONNAYANA-067=SIMANTONNAYANA-067; SIMANTONNAYANA-069=SIMANTONNAYANA-069; SIMANTONNAYANA-082=SIMANTONNAYANA-082

- BLOCKED SIMANTONNAYANA-064 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agnivesya Grhyasutra 2.1.2.2

### simantonnayana::Bharadvaja Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P5-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month across witnesses (Grhya 3/4/6/7/8, NP, Shighrabodha 8th only) — options: SIMANTONNAYANA-055=SIMANTONNAYANA-055; SIMANTONNAYANA-056=SIMANTONNAYANA-056; SIMANTONNAYANA-057=SIMANTONNAYANA-057; SIMANTONNAYANA-058=SIMANTONNAYANA-058; SIMANTONNAYANA-059=SIMANTONNAYANA-059; SIMANTONNAYANA-061=SIMANTONNAYANA-061; SIMANTONNAYANA-062=SIMANTONNAYANA-062; SIMANTONNAYANA-063=SIMANTONNAYANA-063; SIMANTONNAYANA-064=SIMANTONNAYANA-064; SIMANTONNAYANA-065=SIMANTONNAYANA-065; SIMANTONNAYANA-067=SIMANTONNAYANA-067; SIMANTONNAYANA-069=SIMANTONNAYANA-069; SIMANTONNAYANA-082=SIMANTONNAYANA-082

- BLOCKED SIMANTONNAYANA-062 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Bharadvaja Grhyasutra 1.21.1

### simantonnayana::Hiranyakesi Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P5-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month across witnesses (Grhya 3/4/6/7/8, NP, Shighrabodha 8th only) — options: SIMANTONNAYANA-055=SIMANTONNAYANA-055; SIMANTONNAYANA-056=SIMANTONNAYANA-056; SIMANTONNAYANA-057=SIMANTONNAYANA-057; SIMANTONNAYANA-058=SIMANTONNAYANA-058; SIMANTONNAYANA-059=SIMANTONNAYANA-059; SIMANTONNAYANA-061=SIMANTONNAYANA-061; SIMANTONNAYANA-062=SIMANTONNAYANA-062; SIMANTONNAYANA-063=SIMANTONNAYANA-063; SIMANTONNAYANA-064=SIMANTONNAYANA-064; SIMANTONNAYANA-065=SIMANTONNAYANA-065; SIMANTONNAYANA-067=SIMANTONNAYANA-067; SIMANTONNAYANA-069=SIMANTONNAYANA-069; SIMANTONNAYANA-082=SIMANTONNAYANA-082

- BLOCKED SIMANTONNAYANA-063 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Hiranyakesi Grhyasutra 2.1.1.2
- Non-gating (kept, not evaluated): SIMANTONNAYANA-106, SIMANTONNAYANA-107

### simantonnayana::Jaiminiya Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P5-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month across witnesses (Grhya 3/4/6/7/8, NP, Shighrabodha 8th only) — options: SIMANTONNAYANA-055=SIMANTONNAYANA-055; SIMANTONNAYANA-056=SIMANTONNAYANA-056; SIMANTONNAYANA-057=SIMANTONNAYANA-057; SIMANTONNAYANA-058=SIMANTONNAYANA-058; SIMANTONNAYANA-059=SIMANTONNAYANA-059; SIMANTONNAYANA-061=SIMANTONNAYANA-061; SIMANTONNAYANA-062=SIMANTONNAYANA-062; SIMANTONNAYANA-063=SIMANTONNAYANA-063; SIMANTONNAYANA-064=SIMANTONNAYANA-064; SIMANTONNAYANA-065=SIMANTONNAYANA-065; SIMANTONNAYANA-067=SIMANTONNAYANA-067; SIMANTONNAYANA-069=SIMANTONNAYANA-069; SIMANTONNAYANA-082=SIMANTONNAYANA-082

- BLOCKED SIMANTONNAYANA-065 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Jaiminiya Grhyasutra JaimGS_1.7
- BLOCKED SIMANTONNAYANA-066 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Jaiminiya Grhyasutra JaimGS_1.7

### simantonnayana::Vaikhanasa Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P5-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month across witnesses (Grhya 3/4/6/7/8, NP, Shighrabodha 8th only) — options: SIMANTONNAYANA-055=SIMANTONNAYANA-055; SIMANTONNAYANA-056=SIMANTONNAYANA-056; SIMANTONNAYANA-057=SIMANTONNAYANA-057; SIMANTONNAYANA-058=SIMANTONNAYANA-058; SIMANTONNAYANA-059=SIMANTONNAYANA-059; SIMANTONNAYANA-061=SIMANTONNAYANA-061; SIMANTONNAYANA-062=SIMANTONNAYANA-062; SIMANTONNAYANA-063=SIMANTONNAYANA-063; SIMANTONNAYANA-064=SIMANTONNAYANA-064; SIMANTONNAYANA-065=SIMANTONNAYANA-065; SIMANTONNAYANA-067=SIMANTONNAYANA-067; SIMANTONNAYANA-069=SIMANTONNAYANA-069; SIMANTONNAYANA-082=SIMANTONNAYANA-082

- BLOCKED SIMANTONNAYANA-067 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vaikhanasa Grhyasutra 1.3.12
- BLOCKED SIMANTONNAYANA-068 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vaikhanasa Grhyasutra 1.3.11–12

### simantonnayana::Visnu Smrti::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P6-C08 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Simanta month (pass6 additions): Kauthuma 4; Yajnavalkya 6/8; Gobhila 4/6/8; Laugakshi 3; Baijavapa 4/5/6; Jyotir-Vasishtha 4/7/6/8; Viramitrodaya 3-10 with fallback — options: SIMANTONNAYANA-087=SIMANTONNAYANA-087; SIMANTONNAYANA-091=SIMANTONNAYANA-091; SIMANTONNAYANA-092=SIMANTONNAYANA-092; SIMANTONNAYANA-098=SIMANTONNAYANA-098; SIMANTONNAYANA-108=SIMANTONNAYANA-108; SIMANTONNAYANA-109=SIMANTONNAYANA-109; SIMANTONNAYANA-110=SIMANTONNAYANA-110; SIMANTONNAYANA-111=SIMANTONNAYANA-111

- BLOCKED SIMANTONNAYANA-092 NON_EXECUTABLE/DO_NOT_IMPLEMENT factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Visnu Smrti ViS_27.3

### simantonnayana::Muhurta Martanda (Narayana)::single::commentary — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): SIMANTONNAYANA-129

## chhathi_shashthi_puja (PRIORITY)

- Inputs used by executable checks: birth.civil_date, candidate.civil_date, child.sex, custom.selected_relative_day, gift.is_food, scope.performer, scope.stage, time.day_or_night, time.named_segments
- Complete profiles (default switches): chhathi_shashthi_puja::Baudhayaniya Brahmakarmasamuccaya quoting Samskararatnamala::single::root, chhathi_shashthi_puja::Baudhayaniya Brahmakarmasamuccaya::single::root, chhathi_shashthi_puja::Drik::single::root, chhathi_shashthi_puja::Gujarati Vishwakosh, Samskara::single::root, chhathi_shashthi_puja::Muhurta Ganapati::1910_claimed_typed::root, chhathi_shashthi_puja::Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga)::single::root, chhathi_shashthi_puja::Samskara Kaustubha (Anantadeva)::single::root
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, sequence, tara_bala, tithi, vara, yoga | STATED: apavada, event_relative_day, scope, time_of_day | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### chhathi_shashthi_puja::Baudhayaniya Brahmakarmasamuccaya quoting Samskararatnamala::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Mediated quotation: a separate profile, never combined with the host text (J-15).
Stages: neonatal_shashthi
Inputs: scope.stage (string, enumerated name); time.named_segments (string_set, set of caller-declared named segments)
Variant group P6-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Chhathi puja time: Samskara Ganapati purvaratre (pass5) vs Samskara Kaustubha first watch of night vs Nibandhasara (via SG) midnight vs Narada (via SG) evening Vighnesha puja on the 7th day — options: CHHATHI_SHASHTHI_PUJA-006=CHHATHI_SHASHTHI_PUJA-006; CHHATHI_SHASHTHI_PUJA-010=CHHATHI_SHASHTHI_PUJA-010; CHHATHI_SHASHTHI_PUJA-014=CHHATHI_SHASHTHI_PUJA-014; CHHATHI_SHASHTHI_PUJA-022=CHHATHI_SHASHTHI_PUJA-022; CHHATHI_SHASHTHI_PUJA-041=CHHATHI_SHASHTHI_PUJA-041; CHHATHI_SHASHTHI_PUJA-044=CHHATHI_SHASHTHI_PUJA-044; CHHATHI_SHASHTHI_PUJA-047=CHHATHI_SHASHTHI_PUJA-047; CHHATHI_SHASHTHI_PUJA-049=CHHATHI_SHASHTHI_PUJA-049

- P6 CHHATHI_SHASHTHI_PUJA-010 [EXECUTABLE]: IF "pradosha" ∈ time.named_segments THEN REQUIRE — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: CALLER_DECLARED named segment membership; segment boundaries NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Brahmakarmasamuccaya Samskarakanda21 quoting Samskararatnamala; typed witness, print edition U

### chhathi_shashthi_puja::Baudhayaniya Brahmakarmasamuccaya::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: neonatal_shashthi
Inputs: birth.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); candidate.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); custom.selected_relative_day (integer, count / ordinal (see field name)); scope.performer (string, enumerated name); scope.stage (string, enumerated name); time.named_segments (string_set, set of caller-declared named segments)
Variant group P2-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P2-C01 — options: PURANA_DAY6=CHHATHI_SHASHTHI_PUJA-001,CHHATHI_SHASHTHI_PUJA-004; PADDHATI_CUSTOM_6_OR_7=CHHATHI_SHASHTHI_PUJA-005
Variant group P5-C09 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Chhathi day: Samskara Ganapati 5th+6th or 6th only, vs earlier sixth/seventh-night and fifth-day Jivanti branches — options: CHHATHI_SHASHTHI_PUJA-001=CHHATHI_SHASHTHI_PUJA-001; CHHATHI_SHASHTHI_PUJA-002=CHHATHI_SHASHTHI_PUJA-002; CHHATHI_SHASHTHI_PUJA-004=CHHATHI_SHASHTHI_PUJA-004; CHHATHI_SHASHTHI_PUJA-005=CHHATHI_SHASHTHI_PUJA-005; CHHATHI_SHASHTHI_PUJA-013=CHHATHI_SHASHTHI_PUJA-013; CHHATHI_SHASHTHI_PUJA-015=CHHATHI_SHASHTHI_PUJA-015; CHHATHI_SHASHTHI_PUJA-017=CHHATHI_SHASHTHI_PUJA-017; CHHATHI_SHASHTHI_PUJA-021=CHHATHI_SHASHTHI_PUJA-021
Variant group P6-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Chhathi puja time: Samskara Ganapati purvaratre (pass5) vs Samskara Kaustubha first watch of night vs Nibandhasara (via SG) midnight vs Narada (via SG) evening Vighnesha puja on the 7th day — options: CHHATHI_SHASHTHI_PUJA-006=CHHATHI_SHASHTHI_PUJA-006; CHHATHI_SHASHTHI_PUJA-010=CHHATHI_SHASHTHI_PUJA-010; CHHATHI_SHASHTHI_PUJA-014=CHHATHI_SHASHTHI_PUJA-014; CHHATHI_SHASHTHI_PUJA-022=CHHATHI_SHASHTHI_PUJA-022; CHHATHI_SHASHTHI_PUJA-041=CHHATHI_SHASHTHI_PUJA-041; CHHATHI_SHASHTHI_PUJA-044=CHHATHI_SHASHTHI_PUJA-044; CHHATHI_SHASHTHI_PUJA-047=CHHATHI_SHASHTHI_PUJA-047; CHHATHI_SHASHTHI_PUJA-049=CHHATHI_SHASHTHI_PUJA-049

- P6 CHHATHI_SHASHTHI_PUJA-006 [EXECUTABLE]: IF "first_yama_of_night" ∈ time.named_segments THEN REQUIRE — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: CALLER_DECLARED named segment membership; segment boundaries NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Brahmakarmasamuccaya Samskarakanda21 procedure
- P6 CHHATHI_SHASHTHI_PUJA-018 [EXECUTABLE]: IF (birth.day_ordinal ∈ {6, 7} AND birth.day_ordinal = custom.selected_relative_day AND scope.performer ∈ {father, other_pure_performer}) THEN REQUIRE — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Baudhayaniya Brahmakarmasamuccaya Samskarakanda21 opening/procedure — day count: event birth (birth.civil_date → candidate.civil_date), origin NOT_STATED → DUAL_READING A/B, "counting origin not stated in text", no default; diverging elapsed [5, 7]; EQ_FIELDS
- P8 CHHATHI_SHASHTHI_PUJA-005 [EXECUTABLE]: IF (birth.day_ordinal ∈ {6, 7} AND birth.day_ordinal = custom.selected_relative_day) THEN ALLOW — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Baudhayaniya Brahmakarmasamuccaya, Samskarakanda21, opening/procedure; typed witness, print edition U — day count: event birth (birth.civil_date → candidate.civil_date), origin NOT_STATED → DUAL_READING A/B, "counting origin not stated in text", no default; diverging elapsed [5, 7]; EQ_FIELDS
- Non-gating (kept, not evaluated): CHHATHI_SHASHTHI_PUJA-019

### chhathi_shashthi_puja::Drik::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: neonatal_shashthi
Inputs: birth.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); candidate.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); scope.stage (string, enumerated name)
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- P8 CHHATHI_SHASHTHI_PUJA-007 [EXECUTABLE]: IF birth.day_ordinal ∈ {6} THEN ALLOW — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Drik Shashthi-puja note; modern Hindi webpage — day count: event birth (birth.civil_date → candidate.civil_date), origin NOT_STATED → DUAL_READING A/B, "counting origin not stated in text", no default; diverging elapsed [5, 6]
- Non-gating (kept, not evaluated): CHHATHI_SHASHTHI_PUJA-012

### chhathi_shashthi_puja::Gujarati Vishwakosh, Samskara::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: neonatal_shashthi
Inputs: birth.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); candidate.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); scope.stage (string, enumerated name)
Variant group P5-C09 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Chhathi day: Samskara Ganapati 5th+6th or 6th only, vs earlier sixth/seventh-night and fifth-day Jivanti branches — options: CHHATHI_SHASHTHI_PUJA-001=CHHATHI_SHASHTHI_PUJA-001; CHHATHI_SHASHTHI_PUJA-002=CHHATHI_SHASHTHI_PUJA-002; CHHATHI_SHASHTHI_PUJA-004=CHHATHI_SHASHTHI_PUJA-004; CHHATHI_SHASHTHI_PUJA-005=CHHATHI_SHASHTHI_PUJA-005; CHHATHI_SHASHTHI_PUJA-013=CHHATHI_SHASHTHI_PUJA-013; CHHATHI_SHASHTHI_PUJA-015=CHHATHI_SHASHTHI_PUJA-015; CHHATHI_SHASHTHI_PUJA-017=CHHATHI_SHASHTHI_PUJA-017; CHHATHI_SHASHTHI_PUJA-021=CHHATHI_SHASHTHI_PUJA-021
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- P6 CHHATHI_SHASHTHI_PUJA-017 [EXECUTABLE]: IF birth.day_ordinal ∈ {6} THEN REQUIRE — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Gujarati Vishwakosh, Samskara Chhathi subentry — day count: event birth (birth.civil_date → candidate.civil_date), origin NOT_STATED → DUAL_READING A/B, "counting origin not stated in text", no default; diverging elapsed [5, 6]

### chhathi_shashthi_puja::Muhurta Ganapati::1910_claimed_typed::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: jivanti_fifth_day, neonatal_shashthi
Inputs: birth.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); candidate.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); scope.stage (string, enumerated name); time.day_or_night (string, enumerated name)
Variant group P5-C09 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Chhathi day: Samskara Ganapati 5th+6th or 6th only, vs earlier sixth/seventh-night and fifth-day Jivanti branches — options: CHHATHI_SHASHTHI_PUJA-001=CHHATHI_SHASHTHI_PUJA-001; CHHATHI_SHASHTHI_PUJA-002=CHHATHI_SHASHTHI_PUJA-002; CHHATHI_SHASHTHI_PUJA-004=CHHATHI_SHASHTHI_PUJA-004; CHHATHI_SHASHTHI_PUJA-005=CHHATHI_SHASHTHI_PUJA-005; CHHATHI_SHASHTHI_PUJA-013=CHHATHI_SHASHTHI_PUJA-013; CHHATHI_SHASHTHI_PUJA-015=CHHATHI_SHASHTHI_PUJA-015; CHHATHI_SHASHTHI_PUJA-017=CHHATHI_SHASHTHI_PUJA-017; CHHATHI_SHASHTHI_PUJA-021=CHHATHI_SHASHTHI_PUJA-021
Variant group P6-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Chhathi puja time: Samskara Ganapati purvaratre (pass5) vs Samskara Kaustubha first watch of night vs Nibandhasara (via SG) midnight vs Narada (via SG) evening Vighnesha puja on the 7th day — options: CHHATHI_SHASHTHI_PUJA-006=CHHATHI_SHASHTHI_PUJA-006; CHHATHI_SHASHTHI_PUJA-010=CHHATHI_SHASHTHI_PUJA-010; CHHATHI_SHASHTHI_PUJA-014=CHHATHI_SHASHTHI_PUJA-014; CHHATHI_SHASHTHI_PUJA-022=CHHATHI_SHASHTHI_PUJA-022; CHHATHI_SHASHTHI_PUJA-041=CHHATHI_SHASHTHI_PUJA-041; CHHATHI_SHASHTHI_PUJA-044=CHHATHI_SHASHTHI_PUJA-044; CHHATHI_SHASHTHI_PUJA-047=CHHATHI_SHASHTHI_PUJA-047; CHHATHI_SHASHTHI_PUJA-049=CHHATHI_SHASHTHI_PUJA-049

- P6 CHHATHI_SHASHTHI_PUJA-013 [EXECUTABLE]: IF birth.day_ordinal ∈ {5} THEN REQUIRE — applies when scope.stage ∈ {jivanti_fifth_day} — endpoints: DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 14.42 — day count: event birth (birth.civil_date → candidate.civil_date), origin NOT_STATED → DUAL_READING A/B, "counting origin not stated in text", no default; diverging elapsed [4, 5]
- P6 CHHATHI_SHASHTHI_PUJA-014 [EXECUTABLE]: IF time.day_or_night ∈ {night} THEN REQUIRE — applies when scope.stage ∈ {jivanti_fifth_day} — endpoints: CALLER_DECLARED day/night; night boundaries NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 14.42
- P6 CHHATHI_SHASHTHI_PUJA-015 [EXECUTABLE]: IF birth.day_ordinal ∈ {6} THEN REQUIRE — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 14.42 — day count: event birth (birth.civil_date → candidate.civil_date), origin NOT_STATED → DUAL_READING A/B, "counting origin not stated in text", no default; diverging elapsed [5, 6]
- Non-gating (kept, not evaluated): CHHATHI_SHASHTHI_PUJA-016

### chhathi_shashthi_puja::Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga)::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: birth_impurity_gift_exchange, neonatal_shashthi
Inputs: birth.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); candidate.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); gift.is_food (boolean, none); scope.stage (string, enumerated name); time.named_segments (string_set, set of caller-declared named segments)
Variant group P4C-ALT-CHHATHI-022-SCOPE (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): The puja is done in the first part of the night (pūrvarātra); the sankalpa says "this night". The extent of pūrvarātra is not defined here. — options: GOVERNS_SIX_ONLY_OPTION=CHHATHI_SHASHTHI_PUJA-022; GOVERNS_BOTH_OPTIONS=CHHATHI_SHASHTHI_PUJA-022
Variant group P5-C09 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Chhathi day: Samskara Ganapati 5th+6th or 6th only, vs earlier sixth/seventh-night and fifth-day Jivanti branches — options: CHHATHI_SHASHTHI_PUJA-001=CHHATHI_SHASHTHI_PUJA-001; CHHATHI_SHASHTHI_PUJA-002=CHHATHI_SHASHTHI_PUJA-002; CHHATHI_SHASHTHI_PUJA-004=CHHATHI_SHASHTHI_PUJA-004; CHHATHI_SHASHTHI_PUJA-005=CHHATHI_SHASHTHI_PUJA-005; CHHATHI_SHASHTHI_PUJA-013=CHHATHI_SHASHTHI_PUJA-013; CHHATHI_SHASHTHI_PUJA-015=CHHATHI_SHASHTHI_PUJA-015; CHHATHI_SHASHTHI_PUJA-017=CHHATHI_SHASHTHI_PUJA-017; CHHATHI_SHASHTHI_PUJA-021=CHHATHI_SHASHTHI_PUJA-021
Variant group P6-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Chhathi puja time: Samskara Ganapati purvaratre (pass5) vs Samskara Kaustubha first watch of night vs Nibandhasara (via SG) midnight vs Narada (via SG) evening Vighnesha puja on the 7th day — options: CHHATHI_SHASHTHI_PUJA-006=CHHATHI_SHASHTHI_PUJA-006; CHHATHI_SHASHTHI_PUJA-010=CHHATHI_SHASHTHI_PUJA-010; CHHATHI_SHASHTHI_PUJA-014=CHHATHI_SHASHTHI_PUJA-014; CHHATHI_SHASHTHI_PUJA-022=CHHATHI_SHASHTHI_PUJA-022; CHHATHI_SHASHTHI_PUJA-041=CHHATHI_SHASHTHI_PUJA-041; CHHATHI_SHASHTHI_PUJA-044=CHHATHI_SHASHTHI_PUJA-044; CHHATHI_SHASHTHI_PUJA-047=CHHATHI_SHASHTHI_PUJA-047; CHHATHI_SHASHTHI_PUJA-049=CHHATHI_SHASHTHI_PUJA-049
Variant group P7A-ALT-CHHATHI-021 (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Shashthi-puja after birth is done on the 5th and 6th days, or on the 6th day only (two stated alternatives). — options: FIVE_AND_SIX=CHHATHI_SHASHTHI_PUJA-021; SIX_ONLY=CHHATHI_SHASHTHI_PUJA-021

- P6 CHHATHI_SHASHTHI_PUJA-021 [EXECUTABLE]: IF birth.day_ordinal ∈ {5, 6} THEN REQUIRE — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) Prathama kanda 16 (Shashthi-puja), printed p.454 — alternatives: FIVE_AND_SIX: birth.day_ordinal ∈ {5, 6}; SIX_ONLY: birth.day_ordinal ∈ {6} — day count: event birth (birth.civil_date → candidate.civil_date), origin NOT_STATED → DUAL_READING A/B, "counting origin not stated in text", no default; diverging elapsed [4, 6]; [4, 6]; [5, 6]
- P6 CHHATHI_SHASHTHI_PUJA-022 [EXECUTABLE]: IF "purvaratra" ∈ time.named_segments THEN REQUIRE — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: CALLER_DECLARED named segment membership; segment boundaries NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) Prathama kanda 16, printed p.454
- P8 CHHATHI_SHASHTHI_PUJA-032 [EXECUTABLE]: IF (birth.day_ordinal ∈ {1, 5, 6, 10} AND gift.is_food ∈ {False}) THEN ALLOW — applies when scope.stage ∈ {birth_impurity_gift_exchange} — endpoints: DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) Prathama kanda 16, printed p.460 — day count: event birth (birth.civil_date → candidate.civil_date), origin NOT_STATED → DUAL_READING A/B, "counting origin not stated in text", no default; diverging elapsed [0, 1, 4, 6, 9, 10]
- Non-gating (kept, not evaluated): CHHATHI_SHASHTHI_PUJA-023, CHHATHI_SHASHTHI_PUJA-024, CHHATHI_SHASHTHI_PUJA-025, CHHATHI_SHASHTHI_PUJA-026, CHHATHI_SHASHTHI_PUJA-027, CHHATHI_SHASHTHI_PUJA-028, CHHATHI_SHASHTHI_PUJA-029, CHHATHI_SHASHTHI_PUJA-030, CHHATHI_SHASHTHI_PUJA-031, CHHATHI_SHASHTHI_PUJA-033

### chhathi_shashthi_puja::Samskara Kaustubha (Anantadeva)::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: birth_impurity_exemption, neonatal_shashthi
Inputs: birth.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); candidate.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); scope.stage (string, enumerated name); time.named_segments (string_set, set of caller-declared named segments)
Variant group P6-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Chhathi puja time: Samskara Ganapati purvaratre (pass5) vs Samskara Kaustubha first watch of night vs Nibandhasara (via SG) midnight vs Narada (via SG) evening Vighnesha puja on the 7th day — options: CHHATHI_SHASHTHI_PUJA-006=CHHATHI_SHASHTHI_PUJA-006; CHHATHI_SHASHTHI_PUJA-010=CHHATHI_SHASHTHI_PUJA-010; CHHATHI_SHASHTHI_PUJA-014=CHHATHI_SHASHTHI_PUJA-014; CHHATHI_SHASHTHI_PUJA-022=CHHATHI_SHASHTHI_PUJA-022; CHHATHI_SHASHTHI_PUJA-041=CHHATHI_SHASHTHI_PUJA-041; CHHATHI_SHASHTHI_PUJA-044=CHHATHI_SHASHTHI_PUJA-044; CHHATHI_SHASHTHI_PUJA-047=CHHATHI_SHASHTHI_PUJA-047; CHHATHI_SHASHTHI_PUJA-049=CHHATHI_SHASHTHI_PUJA-049
Variant group P6-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Chhathi/protection day: 6th (Nibandhasara, Markandeya-as-quoted) vs 7th (Narada-as-quoted) vs 5th onward (Samskara Kaustubha) vs 1st/6th/10th no-impurity days with 5th/8th added — options: CHHATHI_SHASHTHI_PUJA-034=CHHATHI_SHASHTHI_PUJA-034; CHHATHI_SHASHTHI_PUJA-035=CHHATHI_SHASHTHI_PUJA-035; CHHATHI_SHASHTHI_PUJA-039=CHHATHI_SHASHTHI_PUJA-039; CHHATHI_SHASHTHI_PUJA-040=CHHATHI_SHASHTHI_PUJA-040; CHHATHI_SHASHTHI_PUJA-046=CHHATHI_SHASHTHI_PUJA-046; CHHATHI_SHASHTHI_PUJA-050=CHHATHI_SHASHTHI_PUJA-050

- P6 CHHATHI_SHASHTHI_PUJA-049 [EXECUTABLE]: IF (birth.day_ordinal ≥ 5 [closed] AND "first_watch_of_night" ∈ time.named_segments) THEN REQUIRE — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Samskara Kaustubha (Anantadeva) pdf 144 (f.61) — day count: event birth (birth.civil_date → candidate.civil_date), origin NOT_STATED → DUAL_READING A/B, "counting origin not stated in text", no default; diverging elapsed [4]
- P8 CHHATHI_SHASHTHI_PUJA-050 [EXECUTABLE]: IF birth.day_ordinal ∈ {1, 5, 6, 8, 10} THEN ALLOW — applies when scope.stage ∈ {birth_impurity_exemption} — endpoints: DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Samskara Kaustubha (Anantadeva) pdf 144 (f.61) — day count: event birth (birth.civil_date → candidate.civil_date), origin NOT_STATED → DUAL_READING A/B, "counting origin not stated in text", no default; diverging elapsed [0, 1, 4, 6, 7, 8, 9, 10]
- Non-gating (kept, not evaluated): CHHATHI_SHASHTHI_PUJA-051, CHHATHI_SHASHTHI_PUJA-052, CHHATHI_SHASHTHI_PUJA-053

### chhathi_shashthi_puja::Samskara Ganapati (Ramakrishna Pandit)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: bali_and_food_gift, birth_impurity_exemption, gold_gift, seventh_day_vighnesha_protection, sixth_night_protection
Inputs: birth.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); candidate.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); child.sex (string, enumerated name); scope.stage (string, enumerated name); time.day_or_night (string, enumerated name); time.named_segments (string_set, set of caller-declared named segments)
Variant group P6-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Chhathi puja time: Samskara Ganapati purvaratre (pass5) vs Samskara Kaustubha first watch of night vs Nibandhasara (via SG) midnight vs Narada (via SG) evening Vighnesha puja on the 7th day — options: CHHATHI_SHASHTHI_PUJA-006=CHHATHI_SHASHTHI_PUJA-006; CHHATHI_SHASHTHI_PUJA-010=CHHATHI_SHASHTHI_PUJA-010; CHHATHI_SHASHTHI_PUJA-014=CHHATHI_SHASHTHI_PUJA-014; CHHATHI_SHASHTHI_PUJA-022=CHHATHI_SHASHTHI_PUJA-022; CHHATHI_SHASHTHI_PUJA-041=CHHATHI_SHASHTHI_PUJA-041; CHHATHI_SHASHTHI_PUJA-044=CHHATHI_SHASHTHI_PUJA-044; CHHATHI_SHASHTHI_PUJA-047=CHHATHI_SHASHTHI_PUJA-047; CHHATHI_SHASHTHI_PUJA-049=CHHATHI_SHASHTHI_PUJA-049
Variant group P6-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Chhathi/protection day: 6th (Nibandhasara, Markandeya-as-quoted) vs 7th (Narada-as-quoted) vs 5th onward (Samskara Kaustubha) vs 1st/6th/10th no-impurity days with 5th/8th added — options: CHHATHI_SHASHTHI_PUJA-034=CHHATHI_SHASHTHI_PUJA-034; CHHATHI_SHASHTHI_PUJA-035=CHHATHI_SHASHTHI_PUJA-035; CHHATHI_SHASHTHI_PUJA-039=CHHATHI_SHASHTHI_PUJA-039; CHHATHI_SHASHTHI_PUJA-040=CHHATHI_SHASHTHI_PUJA-040; CHHATHI_SHASHTHI_PUJA-046=CHHATHI_SHASHTHI_PUJA-046; CHHATHI_SHASHTHI_PUJA-050=CHHATHI_SHASHTHI_PUJA-050

- P6 CHHATHI_SHASHTHI_PUJA-044 [EXECUTABLE]: IF (birth.day_ordinal ∈ {6} AND time.day_or_night ∈ {night}) THEN REQUIRE — applies when scope.stage ∈ {sixth_night_protection} — endpoints: DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449) — day count: event birth (birth.civil_date → candidate.civil_date), origin NOT_STATED → DUAL_READING A/B, "counting origin not stated in text", no default; diverging elapsed [5, 6]
- P6 CHHATHI_SHASHTHI_PUJA-046 [EXECUTABLE]: IF birth.day_ordinal ∈ {7} THEN REQUIRE — applies when scope.stage ∈ {seventh_day_vighnesha_protection} — endpoints: DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449) — day count: event birth (birth.civil_date → candidate.civil_date), origin NOT_STATED → DUAL_READING A/B, "counting origin not stated in text", no default; diverging elapsed [6, 7]
- P6 CHHATHI_SHASHTHI_PUJA-047 [EXECUTABLE]: IF "sayahna" ∈ time.named_segments THEN REQUIRE — applies when scope.stage ∈ {seventh_day_vighnesha_protection} — endpoints: CALLER_DECLARED named segment membership; segment boundaries NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449)
- P8 CHHATHI_SHASHTHI_PUJA-039 [EXECUTABLE]: IF (birth.day_ordinal ∈ {1, 6, 10} AND child.sex ∈ {son}) THEN ALLOW — applies when scope.stage ∈ {birth_impurity_exemption} — endpoints: DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449) — day count: event birth (birth.civil_date → candidate.civil_date), origin NOT_STATED → DUAL_READING A/B, "counting origin not stated in text", no default; diverging elapsed [0, 1, 5, 6, 9, 10]
- P8 CHHATHI_SHASHTHI_PUJA-040 [EXECUTABLE]: IF ((scope.stage ∈ {gold_gift} AND birth.day_ordinal ∈ {1, 6, 7}) OR (scope.stage ∈ {bali_and_food_gift} AND birth.day_ordinal ∈ {10})) THEN ALLOW — applies when scope.stage ∈ {gold_gift, bali_and_food_gift} — endpoints: DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449) — day count: event birth (birth.civil_date → candidate.civil_date), origin NOT_STATED → DUAL_READING A/B, "counting origin not stated in text", no default; diverging elapsed [0, 1, 5, 7]; [9, 10]
- BLOCKED CHHATHI_SHASHTHI_PUJA-041 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449)
- Non-gating (kept, not evaluated): CHHATHI_SHASHTHI_PUJA-038, CHHATHI_SHASHTHI_PUJA-042, CHHATHI_SHASHTHI_PUJA-043, CHHATHI_SHASHTHI_PUJA-045, CHHATHI_SHASHTHI_PUJA-048

### chhathi_shashthi_puja::Brahma Purana::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): CHHATHI_SHASHTHI_PUJA-034

### chhathi_shashthi_puja::Brahmavaivartapurana::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): CHHATHI_SHASHTHI_PUJA-009, CHHATHI_SHASHTHI_PUJA-011
- Non-resolving evidence (never resolves): CHHATHI_SHASHTHI_PUJA-001, CHHATHI_SHASHTHI_PUJA-002, CHHATHI_SHASHTHI_PUJA-003, CHHATHI_SHASHTHI_PUJA-008

### chhathi_shashthi_puja::Devibhagavatapurana::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): CHHATHI_SHASHTHI_PUJA-004

### chhathi_shashthi_puja::Markandeya Purana::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): CHHATHI_SHASHTHI_PUJA-036, CHHATHI_SHASHTHI_PUJA-037

### chhathi_shashthi_puja::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): CHHATHI_SHASHTHI_PUJA-020

### chhathi_shashthi_puja::Vishnu Purana::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): CHHATHI_SHASHTHI_PUJA-035

## griha_pravesh_new (PRIORITY)

- Griha pravesh subtype: apurva
- Inputs used by executable checks: ayana, lagna.category, masa.name, nakshatra.name, navamsha.sign, scope.actor, scope.stage, sun.sign, time.named_segments, tithi.is_amavasya, tithi.ordinal, vara
- Complete profiles (default switches): griha_pravesh_new::Sankhayana Grhyasutra::single::root
- Factor status: NOT_STATED_IN_TEXTS: abhijit, age, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, ganda_moola, karana, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, sequence, yoga | STATED: adhika_masa, apavada, ayana, chandra_bala, eclipses, event_relative_day, guru_shukra_asta, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, scope, tara_bala, time_of_day, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### griha_pravesh_new::Sankhayana Grhyasutra::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: brhat_oblations, rathantara_oblations, vamadevya_oblations
Inputs: scope.stage (string, enumerated name); time.named_segments (string_set, set of caller-declared named segments)
Variant group P7-C03 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Time of entry: MM 6.20 day only, night "kvacit" vs Vidyamadhaviya day auspicious / night middling (Guru: night good with strong benefic lagna lord; Jyotisharnava: day or night) vs NP 716 day or night vs NP 717 forenoon vs Vasishtha 38.4 — options: GRIHA_PRAVESH_AFTER_TRAVEL-065=GRIHA_PRAVESH_AFTER_TRAVEL-065; GRIHA_PRAVESH_AFTER_TRAVEL-078=GRIHA_PRAVESH_AFTER_TRAVEL-078; GRIHA_PRAVESH_AFTER_TRAVEL-091=GRIHA_PRAVESH_AFTER_TRAVEL-091; GRIHA_PRAVESH_NEW-042=GRIHA_PRAVESH_NEW-042; GRIHA_PRAVESH_NEW-055=GRIHA_PRAVESH_NEW-055; GRIHA_PRAVESH_NEW-056=GRIHA_PRAVESH_NEW-056; GRIHA_PRAVESH_NEW-091=GRIHA_PRAVESH_NEW-091; GRIHA_PRAVESH_NEW-099=GRIHA_PRAVESH_NEW-099; GRIHA_PRAVESH_NEW-100=GRIHA_PRAVESH_NEW-100; GRIHA_PRAVESH_OLD-050=GRIHA_PRAVESH_OLD-050; GRIHA_PRAVESH_OLD-051=GRIHA_PRAVESH_OLD-051; GRIHA_PRAVESH_OLD-058=GRIHA_PRAVESH_OLD-058; GRIHA_PRAVESH_OLD-065=GRIHA_PRAVESH_OLD-065

- P6 GRIHA_PRAVESH_NEW-042 [EXECUTABLE]: IF ((scope.stage ∈ {rathantara_oblations} AND "forenoon" ∈ time.named_segments) OR (scope.stage ∈ {vamadevya_oblations} AND "midday" ∈ time.named_segments) OR (scope.stage ∈ {brhat_oblations} AND "afternoon" ∈ time.named_segments)) THEN REQUIRE — applies when scope.stage ∈ {rathantara_oblations, vamadevya_oblations, brhat_oblations} — endpoints: CALLER_DECLARED named segment membership; segment boundaries NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Sankhayana Grhyasutra ŚGS_3.4.5–7
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-043

### griha_pravesh_new::Agni Purana::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: new_house_entry
Inputs: nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066

- P8 GRIHA_PRAVESH_NEW-067 [EXECUTABLE]: IF nakshatra.name ∈ {Dhanishtha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Shatabhisha} THEN ALLOW — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Agni Purana 121.41cd
- BLOCKED GRIHA_PRAVESH_NEW-069 NON_EXECUTABLE/TEXT_SEMANTICS_AMBIGUOUS factor=adhika_masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 121.39–40
- BLOCKED GRIHA_PRAVESH_NEW-070 NON_EXECUTABLE/TEXT_SEMANTICS_AMBIGUOUS factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 121.40ab
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-068

### griha_pravesh_new::Muhurta Chintamani with Pramitakshara commentary::single::commentary — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: new_house_entry
Inputs: masa.name (string, enumerated name); scope.stage (string, enumerated name)
Variant group P7-C04 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): New-house months: Vidyamadhaviya (not with Sun in Aquarius, Virgo, Cancer) and Pramitakshara (uttarayana months; Narada Margashirsha/Kartika middling) vs Vasishtha 38.8 and other month lists — options: GRIHA_PRAVESH_NEW-001=; GRIHA_PRAVESH_NEW-001-P3C01=GRIHA_PRAVESH_NEW-001-P3C01; GRIHA_PRAVESH_NEW-003-P3C06=GRIHA_PRAVESH_NEW-003-P3C06; GRIHA_PRAVESH_NEW-014=GRIHA_PRAVESH_NEW-014; GRIHA_PRAVESH_NEW-015=GRIHA_PRAVESH_NEW-015; GRIHA_PRAVESH_NEW-019=GRIHA_PRAVESH_NEW-019; GRIHA_PRAVESH_NEW-050=GRIHA_PRAVESH_NEW-050; GRIHA_PRAVESH_NEW-076=GRIHA_PRAVESH_NEW-076; GRIHA_PRAVESH_NEW-082=GRIHA_PRAVESH_NEW-082; GRIHA_PRAVESH_NEW-088=GRIHA_PRAVESH_NEW-088; GRIHA_PRAVESH_NEW-093=GRIHA_PRAVESH_NEW-093; GRIHA_PRAVESH_NEW-094=GRIHA_PRAVESH_NEW-094; GRIHA_PRAVESH_NEW-102=GRIHA_PRAVESH_NEW-102
Exception/cancellation P7-EDGE-002: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "commentary_vyavastha_source_local"; limits "Pramitakshara assigns the dakshinayana months to old-house entry and the uttarayana months to all three; source-local only."

- P7 GRIHA_PRAVESH_NEW-094 [EXECUTABLE] grade=middling_as_stated: IF masa.name ∈ {Margashirsha, Kartika} THEN QUALIFIED — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→QUALIFIED (QUALIFIED_MATCHED); FALSE→no verdict from this check; UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 rows 8-9 (on 13.2)
- BLOCKED GRIHA_PRAVESH_NEW-085 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 (on 13.2)
- BLOCKED GRIHA_PRAVESH_NEW-093 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 rows 8-9 (on 13.2)

### griha_pravesh_new::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: new_house_entry
Inputs: ayana (string, enumerated name); masa.name (string, enumerated name); nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)
Variant group NEW_ENTRY_LAGNA (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C18 — options: GRIHA_PRAVESH_NEW-002=GRIHA_PRAVESH_NEW-002-P3C01,GRIHA_PRAVESH_NEW-002-P3C02; GRIHA_PRAVESH_NEW-007=GRIHA_PRAVESH_NEW-007-C01,GRIHA_PRAVESH_NEW-007-C02,GRIHA_PRAVESH_NEW-007-C04,GRIHA_PRAVESH_NEW-007-C05,GRIHA_PRAVESH_NEW-007-C06,GRIHA_PRAVESH_NEW-007-C07
Variant group NEW_ENTRY_STARS (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C17 — options: MC_CLASS=GRIHA_PRAVESH_NEW-002-P3C01,GRIHA_PRAVESH_NEW-002-P3C02; NS_RATNAKOSHA=GRIHA_PRAVESH_NEW-005-P3C01,GRIHA_PRAVESH_NEW-005-P3C02; NS_VRDDHA_GARGA=GRIHA_PRAVESH_NEW-005-P3C01,GRIHA_PRAVESH_NEW-005-P3C02
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066
Variant group P7-C04 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): New-house months: Vidyamadhaviya (not with Sun in Aquarius, Virgo, Cancer) and Pramitakshara (uttarayana months; Narada Margashirsha/Kartika middling) vs Vasishtha 38.8 and other month lists — options: GRIHA_PRAVESH_NEW-001=; GRIHA_PRAVESH_NEW-001-P3C01=GRIHA_PRAVESH_NEW-001-P3C01; GRIHA_PRAVESH_NEW-003-P3C06=GRIHA_PRAVESH_NEW-003-P3C06; GRIHA_PRAVESH_NEW-014=GRIHA_PRAVESH_NEW-014; GRIHA_PRAVESH_NEW-015=GRIHA_PRAVESH_NEW-015; GRIHA_PRAVESH_NEW-019=GRIHA_PRAVESH_NEW-019; GRIHA_PRAVESH_NEW-050=GRIHA_PRAVESH_NEW-050; GRIHA_PRAVESH_NEW-076=GRIHA_PRAVESH_NEW-076; GRIHA_PRAVESH_NEW-082=GRIHA_PRAVESH_NEW-082; GRIHA_PRAVESH_NEW-088=GRIHA_PRAVESH_NEW-088; GRIHA_PRAVESH_NEW-093=GRIHA_PRAVESH_NEW-093; GRIHA_PRAVESH_NEW-094=GRIHA_PRAVESH_NEW-094; GRIHA_PRAVESH_NEW-102=GRIHA_PRAVESH_NEW-102
Exception/cancellation P4-EDGE-005: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "asta_check_waiver"; limits "Not a waiver of all procedure/tithi/roof/door/Vastu rules; not Drik policy override."

- P8 GRIHA_PRAVESH_NEW-001-P3C01 [EXECUTABLE]: IF masa.name ∈ {Jyeshtha, Magha, Phalguna, Vaishakha} THEN RECOMMEND — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 13.1
- P8 GRIHA_PRAVESH_NEW-001-P3C02 [EXECUTABLE]: IF ayana ∈ {Uttarayana} THEN RECOMMEND — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 13.1
- P8 GRIHA_PRAVESH_NEW-002-P3C01 [EXECUTABLE] switches=include_synonym_gloss_decodings: IF ((nakshatra.name ∈ {Mrigashira, Chitra, Anuradha} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Revati} | OFF→ NOT_STATED[अन्त्य: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-MRIDU-MC: token अन्त्य decodes only via T-VMO-246,T-NS-74-gloss]]) OR nakshatra.name ∈ {UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini}) THEN ALLOW — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 13.1 — definitions: mridu→DEF-STAR-MRIDU-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); dhruva→DEF-STAR-DHRUVA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness))
- BLOCKED GRIHA_PRAVESH_NEW-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 13.1
- BLOCKED GRIHA_PRAVESH_NEW-033 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani 5.26–28 +13.2
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-003-P3C01, GRIHA_PRAVESH_NEW-003-P3C02, GRIHA_PRAVESH_NEW-003-P3C03, GRIHA_PRAVESH_NEW-003-P3C04, GRIHA_PRAVESH_NEW-003-P3C05, GRIHA_PRAVESH_NEW-003-P3C06, GRIHA_PRAVESH_NEW-004-P3C01, GRIHA_PRAVESH_NEW-004-P3C02, GRIHA_PRAVESH_NEW-004-P3C03, GRIHA_PRAVESH_NEW-004-P3C04

### griha_pravesh_new::Muhurta Ganapati::1885_naval_kishore_scan::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: new_house_entry
Inputs: nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)
Variant group P4-C04 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Ganapati house-facing Purna group versus explicit amavasya ban — options: GRIHA_PRAVESH_NEW-037=GRIHA_PRAVESH_NEW-037; GRIHA_PRAVESH_NEW-021=GRIHA_PRAVESH_NEW-021
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066
Exception/cancellation P4-EDGE-006: mode None, executable False (CROSS_EDITION_OR_LAYER_NOT_APPLIED), guard —, targets —; relation "asta_check_waiver"; limits "No cross-source precedence established."

- P8 GRIHA_PRAVESH_NEW-011 [EXECUTABLE]: IF nakshatra.name ∈ {UttaraPhalguni} THEN RECOMMEND — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 4.27
- BLOCKED GRIHA_PRAVESH_NEW-034 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.73–74
- BLOCKED GRIHA_PRAVESH_NEW-035 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 22.22
- BLOCKED GRIHA_PRAVESH_NEW-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 22.10
- BLOCKED GRIHA_PRAVESH_NEW-037 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 22.10,15
- BLOCKED GRIHA_PRAVESH_NEW-038 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 22.12

### griha_pravesh_new::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: new_house_entry
Inputs: ayana (string, enumerated name); lagna.degree_in_sign (exact, degree of arc within the lagna sign (exact rational, 0 <= d < 30)); lagna.sign (string, enumerated name); masa.name (string, enumerated name); nakshatra.name (string, enumerated name); navamsha.sign (string, enumerated name); scope.actor (string, enumerated name); scope.stage (string, enumerated name); tithi.is_amavasya (boolean, none); vara (string, enumerated name)
Variant group P4-C04 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Ganapati house-facing Purna group versus explicit amavasya ban — options: GRIHA_PRAVESH_NEW-037=GRIHA_PRAVESH_NEW-037; GRIHA_PRAVESH_NEW-021=GRIHA_PRAVESH_NEW-021
Variant group P4C-DEFVAR-GRIHA_PRAVESH_NEW-022 (DEFINITION_VARIANT, UNRESOLVED, default ALL_UNRESOLVED): Movable lagna AND movable navamsha adverse; not an unconditional movable-sign ban. — options: chara_sign=JN+PD+VM=GRIHA_PRAVESH_NEW-022; chara_sign=SPLIT=GRIHA_PRAVESH_NEW-022
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066
Variant group P7-C04 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): New-house months: Vidyamadhaviya (not with Sun in Aquarius, Virgo, Cancer) and Pramitakshara (uttarayana months; Narada Margashirsha/Kartika middling) vs Vasishtha 38.8 and other month lists — options: GRIHA_PRAVESH_NEW-001=; GRIHA_PRAVESH_NEW-001-P3C01=GRIHA_PRAVESH_NEW-001-P3C01; GRIHA_PRAVESH_NEW-003-P3C06=GRIHA_PRAVESH_NEW-003-P3C06; GRIHA_PRAVESH_NEW-014=GRIHA_PRAVESH_NEW-014; GRIHA_PRAVESH_NEW-015=GRIHA_PRAVESH_NEW-015; GRIHA_PRAVESH_NEW-019=GRIHA_PRAVESH_NEW-019; GRIHA_PRAVESH_NEW-050=GRIHA_PRAVESH_NEW-050; GRIHA_PRAVESH_NEW-076=GRIHA_PRAVESH_NEW-076; GRIHA_PRAVESH_NEW-082=GRIHA_PRAVESH_NEW-082; GRIHA_PRAVESH_NEW-088=GRIHA_PRAVESH_NEW-088; GRIHA_PRAVESH_NEW-093=GRIHA_PRAVESH_NEW-093; GRIHA_PRAVESH_NEW-094=GRIHA_PRAVESH_NEW-094; GRIHA_PRAVESH_NEW-102=GRIHA_PRAVESH_NEW-102
Exception/cancellation P4-EDGE-008: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "limited_exception"; limits "Birth/reference frame and source-local good-navamsa definition remain unstated in this verse; not a Taurus-only rule."

- P5 GRIHA_PRAVESH_NEW-019 [EXECUTABLE]: IF masa.name ∈ {Chaitra} THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 22.10
- P5 GRIHA_PRAVESH_NEW-020 [EXECUTABLE]: IF vara ∈ {Tuesday, Sunday} THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 22.10
- P5 GRIHA_PRAVESH_NEW-021 [PARTIAL]: IF tithi.is_amavasya ∈ {True} THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 22.10
- P6 GRIHA_PRAVESH_NEW-012 [EXECUTABLE]: IF ayana ∈ {Uttarayana} THEN REQUIRE — applies when (scope.stage ∈ {new_house_entry} AND scope.actor ∈ {king}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 22.1
- P7 GRIHA_PRAVESH_NEW-022 [PARTIAL] grade=disfavoured_as_stated: IF NOT_STATED[chara_sign: DEFINITION_VARIANTS_UNRESOLVED_WITHOUT_EXPANSION: conflicting classical definitions; evaluated per alternative] THEN QUALIFIED — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→QUALIFIED (QUALIFIED_MATCHED); FALSE→no verdict from this check; UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 22.11 — alternatives: chara_sign=JN+PD+VM: (SWITCH[include_cross_source_definitions: ON→ lagna.sign ∈ {Aries, Cancer, Libra, Capricorn} | OFF→ NOT_STATED[chara_sign: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]] AND SWITCH[include_cross_source_definitions: ON→ navamsha.sign ∈ {Aries, Cancer, Libra, Capricorn} | OFF→ NOT_STATED[chara_sign navamsha: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: the navamsha application is stated only in the Muhurta Chintamani commentary; include_cross_source_definitions=false]]); chara_sign=SPLIT: (SWITCH[include_cross_source_definitions: ON→ (lagna.sign ∈ {Aries, Cancer, Libra, Capricorn} OR SWITCH[include_cross_source_definitions: ON→ ((lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} AND lagna.degree_in_sign > 15/1 (exact)) OR (lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} AND lagna.degree_in_sign = 15/1 (exact) AND NOT_STATED[dual-sign half boundary: BOUNDARY_POINT_NOT_STATED:DEF-SIGN-CHARA_SIGN-VM-SPLIT: whether degree 15 of a dual sign belongs to the first or the second half is not stated])) | OFF→ (lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} AND NOT_STATED[dual-sign half: SIGN_LENGTH_CROSS_SOURCE_SWITCHED_OFF:DEF-SIGN-CHARA_SIGN-VM-SPLIT: the 30-bhaga sign length is stated only in other works (W-MM-comm-rashi30, W-MM-comm-rashi30-kh1904, W-MM-comm-rashi30-ia2021, W-MM-comm-hora15-ia2021, W-VVS-6.95); include_cross_source_definitions=false])]) | OFF→ NOT_STATED[chara_sign: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]] AND SWITCH[include_cross_source_definitions: ON→ navamsha.sign ∈ {Aries, Cancer, Libra, Capricorn} | OFF→ NOT_STATED[chara_sign navamsha: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: the navamsha application is stated only in the Muhurta Chintamani commentary; include_cross_source_definitions=false]]) — definitions: movable→DEF-SIGN-CHARA_SIGN-JN/DEF-SIGN-CHARA_SIGN-PD/DEF-SIGN-CHARA_SIGN-VM/DEF-SIGN-CHARA_SIGN-VM-SPLIT [cross_source] (Jyotirnibandha (Anandashram 85), lagna section v.26, quoting Jyotishprakasha: "चरस्थिरद्विस्वभावा मेषाद्या राशयः क्रमात्" (OCR "योतिष्यकाशे-चरस्थिरद्विस्वभावा मेषाद्या रायः क्रमात्‌"); Muhurta Chintamani with Piyushadhara (Govinda) and Pitambara, archive.org djvu OCR (frozen pass2/piyushadhara_djvu.txt) — commentary on MC 13 (griha pravesha): "चरलग्नानि मेषकर्कतुलामकराः उपलक्षणत्वात्तदंशा अपि" (OCR "मेषककतुरामकराः"); Vidyamadhaviya 1.17 root (DLI 2015.325850)); movable→DEF-SIGN-CHARA_SIGN-PD [cross_source] (Muhurta Chintamani with Piyushadhara (Govinda) and Pitambara, archive.org djvu OCR (frozen pass2/piyushadhara_djvu.txt) — Shripati quoted on house entry: "मेषः कुलीरो मकरस्तुला च त्याज्याः प्रवेशे हि तथा तदंशाः"; Muhurta Chintamani with Piyushadhara (Govinda) and Pitambara, archive.org djvu OCR (frozen pass2/piyushadhara_djvu.txt) — commentary on MC 13 (griha pravesha): "चरलग्नानि मेषकर्कतुलामकराः उपलक्षणत्वात्तदंशा अपि" (OCR "मेषककतुरामकराः"))
- P8 GRIHA_PRAVESH_NEW-014 [EXECUTABLE]: IF masa.name ∈ {Magha, Phalguna, Vaishakha, Jyeshtha} THEN RECOMMEND — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 22.2
- P8 GRIHA_PRAVESH_NEW-015 [EXECUTABLE]: IF masa.name ∈ {Shravana, Margashirsha, Kartika} THEN RECOMMEND — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 22.2–3
- P8 GRIHA_PRAVESH_NEW-016 [EXECUTABLE]: IF nakshatra.name ∈ {UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Anuradha, Revati, Rohini, Mrigashira, Chitra} THEN RECOMMEND — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 22.4
- P8 GRIHA_PRAVESH_NEW-017 [EXECUTABLE]: IF vara ∈ {Wednesday, Thursday, Friday} THEN RECOMMEND — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 22.9
- BLOCKED GRIHA_PRAVESH_NEW-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 22.9
- BLOCKED GRIHA_PRAVESH_NEW-023 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 22.11
- BLOCKED GRIHA_PRAVESH_NEW-024 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 22.12
- BLOCKED GRIHA_PRAVESH_NEW-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 22.12
- BLOCKED GRIHA_PRAVESH_NEW-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 22.12
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-013, GRIHA_PRAVESH_NEW-027, GRIHA_PRAVESH_NEW-028, GRIHA_PRAVESH_NEW-029

### griha_pravesh_new::Muhurtha (B.V.Raman)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: new_house_entry
Inputs: lagna.category (string, enumerated name); navamsha.sign (string, enumerated name); scope.stage (string, enumerated name); wife.pregnancy_months_elapsed (exact, exact rational {numerator,denominator} strings)
Variant group NEW_ENTRY_LAGNA (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C18 — options: GRIHA_PRAVESH_NEW-002=GRIHA_PRAVESH_NEW-002-P3C01,GRIHA_PRAVESH_NEW-002-P3C02; GRIHA_PRAVESH_NEW-007=GRIHA_PRAVESH_NEW-007-C01,GRIHA_PRAVESH_NEW-007-C02,GRIHA_PRAVESH_NEW-007-C04,GRIHA_PRAVESH_NEW-007-C05,GRIHA_PRAVESH_NEW-007-C06,GRIHA_PRAVESH_NEW-007-C07
Exception/cancellation P4-EDGE-007: mode CANCEL, executable True (SAME_SOURCE), guard GRIHA_PRAVESH_NEW-007-C03-P4C02, targets GRIHA_PRAVESH_NEW-007-C03-P4C01; relation "limited_exception"; limits "No cancellation of eighth-house vacancy, pregnancy restriction or other factors."
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- P4 GRIHA_PRAVESH_NEW-007-C03-P4C02 [EXECUTABLE]: IF navamsha.sign ∈ {Taurus} THEN CANCEL_GUARD — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→targets CANCELLED (PROHIBITION_CANCELLED_IN_SOURCE); FALSE→targets stand; UNKNOWN→targets UNKNOWN (GUARD_UNKNOWN) — cite: Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136
- P5 GRIHA_PRAVESH_NEW-007-C03-P4C01 [EXECUTABLE]: IF lagna.category ∈ {movable} THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136
- P5 GRIHA_PRAVESH_NEW-009 [PARTIAL]: IF wife.pregnancy_months_elapsed > 6 (open) THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman Muhurtha first-edition1948, printed136/PDF129
- P7 GRIHA_PRAVESH_NEW-007-C02 [EXECUTABLE] grade=ordinary_as_stated: IF lagna.category ∈ {dual} THEN QUALIFIED — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→QUALIFIED (QUALIFIED_MATCHED); FALSE→no verdict from this check; UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136
- P8 GRIHA_PRAVESH_NEW-007-C01 [EXECUTABLE]: IF lagna.category ∈ {fixed} THEN RECOMMEND — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136
- BLOCKED GRIHA_PRAVESH_NEW-007-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136
- BLOCKED GRIHA_PRAVESH_NEW-007-C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136
- BLOCKED GRIHA_PRAVESH_NEW-007-C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136
- BLOCKED GRIHA_PRAVESH_NEW-007-C07 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136

### griha_pravesh_new::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: new_house_entry
Inputs: scope.stage (string, enumerated name); tithi.is_amavasya (boolean, none); tithi.ordinal (integer, count / ordinal (see field name)); vara (string, enumerated name)
Variant group P5-C04 (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): House entry time: NP 1.56.716 (day or night) vs 1.56.717 (forenoon) — options: GRIHA_PRAVESH_NEW-055=GRIHA_PRAVESH_NEW-055; GRIHA_PRAVESH_NEW-056=GRIHA_PRAVESH_NEW-056
Variant group P5-C06 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Griha pravesh months: Shighrabodha (Vaishakha, Shravana, Phalguna, Ashvina) vs NP 1.56.714 and Agni 121 — options: GRIHA_PRAVESH_NEW-050=GRIHA_PRAVESH_NEW-050; GRIHA_PRAVESH_NEW-076=GRIHA_PRAVESH_NEW-076
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066
Variant group P7-C03 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Time of entry: MM 6.20 day only, night "kvacit" vs Vidyamadhaviya day auspicious / night middling (Guru: night good with strong benefic lagna lord; Jyotisharnava: day or night) vs NP 716 day or night vs NP 717 forenoon vs Vasishtha 38.4 — options: GRIHA_PRAVESH_AFTER_TRAVEL-065=GRIHA_PRAVESH_AFTER_TRAVEL-065; GRIHA_PRAVESH_AFTER_TRAVEL-078=GRIHA_PRAVESH_AFTER_TRAVEL-078; GRIHA_PRAVESH_AFTER_TRAVEL-091=GRIHA_PRAVESH_AFTER_TRAVEL-091; GRIHA_PRAVESH_NEW-042=GRIHA_PRAVESH_NEW-042; GRIHA_PRAVESH_NEW-055=GRIHA_PRAVESH_NEW-055; GRIHA_PRAVESH_NEW-056=GRIHA_PRAVESH_NEW-056; GRIHA_PRAVESH_NEW-091=GRIHA_PRAVESH_NEW-091; GRIHA_PRAVESH_NEW-099=GRIHA_PRAVESH_NEW-099; GRIHA_PRAVESH_NEW-100=GRIHA_PRAVESH_NEW-100; GRIHA_PRAVESH_OLD-050=GRIHA_PRAVESH_OLD-050; GRIHA_PRAVESH_OLD-051=GRIHA_PRAVESH_OLD-051; GRIHA_PRAVESH_OLD-058=GRIHA_PRAVESH_OLD-058; GRIHA_PRAVESH_OLD-065=GRIHA_PRAVESH_OLD-065
Variant group P7-C04 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): New-house months: Vidyamadhaviya (not with Sun in Aquarius, Virgo, Cancer) and Pramitakshara (uttarayana months; Narada Margashirsha/Kartika middling) vs Vasishtha 38.8 and other month lists — options: GRIHA_PRAVESH_NEW-001=; GRIHA_PRAVESH_NEW-001-P3C01=GRIHA_PRAVESH_NEW-001-P3C01; GRIHA_PRAVESH_NEW-003-P3C06=GRIHA_PRAVESH_NEW-003-P3C06; GRIHA_PRAVESH_NEW-014=GRIHA_PRAVESH_NEW-014; GRIHA_PRAVESH_NEW-015=GRIHA_PRAVESH_NEW-015; GRIHA_PRAVESH_NEW-019=GRIHA_PRAVESH_NEW-019; GRIHA_PRAVESH_NEW-050=GRIHA_PRAVESH_NEW-050; GRIHA_PRAVESH_NEW-076=GRIHA_PRAVESH_NEW-076; GRIHA_PRAVESH_NEW-082=GRIHA_PRAVESH_NEW-082; GRIHA_PRAVESH_NEW-088=GRIHA_PRAVESH_NEW-088; GRIHA_PRAVESH_NEW-093=GRIHA_PRAVESH_NEW-093; GRIHA_PRAVESH_NEW-094=GRIHA_PRAVESH_NEW-094; GRIHA_PRAVESH_NEW-102=GRIHA_PRAVESH_NEW-102

- P5 GRIHA_PRAVESH_NEW-053 [EXECUTABLE]: IF vara ∈ {Sunday, Tuesday} THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.716
- P5 GRIHA_PRAVESH_NEW-054 [EXECUTABLE]: IF (tithi.is_amavasya ∈ {True} OR tithi.ordinal ∈ {4, 9, 14}) THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.716 — definitions: rikta→DEF-TITHI-RIKTA-NP [same_text] (Narada Purana 1.56.136 (GRETIL))
- BLOCKED GRIHA_PRAVESH_NEW-048 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.713
- BLOCKED GRIHA_PRAVESH_NEW-049 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.713
- BLOCKED GRIHA_PRAVESH_NEW-050 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.714
- BLOCKED GRIHA_PRAVESH_NEW-051 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.715
- BLOCKED GRIHA_PRAVESH_NEW-052 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.715
- BLOCKED GRIHA_PRAVESH_NEW-055 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.716
- BLOCKED GRIHA_PRAVESH_NEW-056 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.717
- BLOCKED GRIHA_PRAVESH_NEW-057 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.717
- BLOCKED GRIHA_PRAVESH_NEW-058 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.718
- BLOCKED GRIHA_PRAVESH_NEW-059 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.719
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-060, GRIHA_PRAVESH_NEW-061, GRIHA_PRAVESH_NEW-062
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-064, GRIHA_PRAVESH_NEW-065, GRIHA_PRAVESH_NEW-066

### griha_pravesh_new::Shighrabodha (with Hindi commentary)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: lagna.degree_in_sign (exact, degree of arc within the lagna sign (exact rational, 0 <= d < 30)); lagna.sign (string, enumerated name); nakshatra.name (string, enumerated name); tithi.is_amavasya (boolean, none); tithi.ordinal (integer, count / ordinal (see field name)); vara (string, enumerated name)
Variant group P4C-DEFVAR-GRIHA_PRAVESH_NEW-077 (DEFINITION_VARIANT, UNRESOLVED, default ALL_UNRESOLVED): Fixed lagna. — options: sthira_sign=JN+VM=GRIHA_PRAVESH_NEW-077; sthira_sign=SPLIT=GRIHA_PRAVESH_NEW-077
Variant group P5-C06 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Griha pravesh months: Shighrabodha (Vaishakha, Shravana, Phalguna, Ashvina) vs NP 1.56.714 and Agni 121 — options: GRIHA_PRAVESH_NEW-050=GRIHA_PRAVESH_NEW-050; GRIHA_PRAVESH_NEW-076=GRIHA_PRAVESH_NEW-076
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066
Variant group P7-C04 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): New-house months: Vidyamadhaviya (not with Sun in Aquarius, Virgo, Cancer) and Pramitakshara (uttarayana months; Narada Margashirsha/Kartika middling) vs Vasishtha 38.8 and other month lists — options: GRIHA_PRAVESH_NEW-001=; GRIHA_PRAVESH_NEW-001-P3C01=GRIHA_PRAVESH_NEW-001-P3C01; GRIHA_PRAVESH_NEW-003-P3C06=GRIHA_PRAVESH_NEW-003-P3C06; GRIHA_PRAVESH_NEW-014=GRIHA_PRAVESH_NEW-014; GRIHA_PRAVESH_NEW-015=GRIHA_PRAVESH_NEW-015; GRIHA_PRAVESH_NEW-019=GRIHA_PRAVESH_NEW-019; GRIHA_PRAVESH_NEW-050=GRIHA_PRAVESH_NEW-050; GRIHA_PRAVESH_NEW-076=GRIHA_PRAVESH_NEW-076; GRIHA_PRAVESH_NEW-082=GRIHA_PRAVESH_NEW-082; GRIHA_PRAVESH_NEW-088=GRIHA_PRAVESH_NEW-088; GRIHA_PRAVESH_NEW-093=GRIHA_PRAVESH_NEW-093; GRIHA_PRAVESH_NEW-094=GRIHA_PRAVESH_NEW-094; GRIHA_PRAVESH_NEW-102=GRIHA_PRAVESH_NEW-102

- P5 GRIHA_PRAVESH_NEW-073 [EXECUTABLE]: IF nakshatra.name ∈ {Vishakha, Bharani, Ashlesha, Mrigashira} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Shighrabodha (with Hindi commentary) Grihapravesha v.41, printed p.53 (inferred)
- P5 GRIHA_PRAVESH_NEW-074 [EXECUTABLE] switches=include_cross_source_definitions: IF (tithi.is_amavasya ∈ {True} OR SWITCH[include_cross_source_definitions: ON→ tithi.ordinal ∈ {4, 9, 14} | OFF→ NOT_STATED[rikta: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]) THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Shighrabodha (with Hindi commentary) v.41, printed p.53 (inferred) — definitions: rikta→DEF-TITHI-RIKTA-BS/DEF-TITHI-RIKTA-BY/DEF-TITHI-RIKTA-JN/DEF-TITHI-RIKTA-MC/DEF-TITHI-RIKTA-MM/DEF-TITHI-RIKTA-NP/DEF-TITHI-RIKTA-TY/DEF-TITHI-RIKTA-VM/DEF-TITHI-RIKTA-VVS [cross_source] (Brhadyatra ch.3 (titiguna), GRETIL Pingree e-text; Brhat Samhita 98.2cd (GRETIL); Jyotirnibandha (Anandashrama 85), Shripati quoted (tithi chapter v.7))
- P5 GRIHA_PRAVESH_NEW-075 [EXECUTABLE]: IF vara ∈ {Tuesday, Sunday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Shighrabodha (with Hindi commentary) v.41, printed p.53 (inferred)
- P8 GRIHA_PRAVESH_NEW-077 [PARTIAL]: IF NOT_STATED[sthira_sign: DEFINITION_VARIANTS_UNRESOLVED_WITHOUT_EXPANSION: conflicting classical definitions; evaluated per alternative] THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Shighrabodha (with Hindi commentary) v.42, printed p.53 (inferred) — alternatives: sthira_sign=JN+VM: SWITCH[include_cross_source_definitions: ON→ lagna.sign ∈ {Taurus, Leo, Scorpio, Aquarius} | OFF→ NOT_STATED[sthira_sign: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]; sthira_sign=SPLIT: SWITCH[include_cross_source_definitions: ON→ (lagna.sign ∈ {Taurus, Leo, Scorpio, Aquarius} OR SWITCH[include_cross_source_definitions: ON→ ((lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} AND lagna.degree_in_sign < 15/1 (exact)) OR (lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} AND lagna.degree_in_sign = 15/1 (exact) AND NOT_STATED[dual-sign half boundary: BOUNDARY_POINT_NOT_STATED:DEF-SIGN-STHIRA_SIGN-VM-SPLIT: whether degree 15 of a dual sign belongs to the first or the second half is not stated])) | OFF→ (lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} AND NOT_STATED[dual-sign half: SIGN_LENGTH_CROSS_SOURCE_SWITCHED_OFF:DEF-SIGN-STHIRA_SIGN-VM-SPLIT: the 30-bhaga sign length is stated only in other works (W-MM-comm-rashi30, W-MM-comm-rashi30-kh1904, W-MM-comm-rashi30-ia2021, W-MM-comm-hora15-ia2021, W-VVS-6.95); include_cross_source_definitions=false])]) | OFF→ NOT_STATED[sthira_sign: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]] — definitions: fixed→DEF-SIGN-STHIRA_SIGN-JN/DEF-SIGN-STHIRA_SIGN-VM/DEF-SIGN-STHIRA_SIGN-VM-SPLIT [cross_source] (Jyotirnibandha (Anandashram 85), lagna section v.26, quoting Jyotishprakasha: "चरस्थिरद्विस्वभावा मेषाद्या राशयः क्रमात्" (OCR "योतिष्यकाशे-चरस्थिरद्विस्वभावा मेषाद्या रायः क्रमात्‌"); Vidyamadhaviya 1.17 root (DLI 2015.325850); Vidyamadhaviya 1.17, Vishnusharma Muhurtadipika commentary, leaf 59 = printed 29 — PASS7D page transcription)
- BLOCKED GRIHA_PRAVESH_NEW-076 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Shighrabodha (with Hindi commentary) v.42, printed p.53 (inferred)
- BLOCKED GRIHA_PRAVESH_NEW-078 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Shighrabodha (with Hindi commentary) v.42, printed p.53 (inferred)
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-079

### griha_pravesh_new::Vidyamadhaviya (Vidyamadhava)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: new_house_entry
Inputs: scope.stage (string, enumerated name); sun.sign (string, enumerated name)
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066
Variant group P7-C04 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): New-house months: Vidyamadhaviya (not with Sun in Aquarius, Virgo, Cancer) and Pramitakshara (uttarayana months; Narada Margashirsha/Kartika middling) vs Vasishtha 38.8 and other month lists — options: GRIHA_PRAVESH_NEW-001=; GRIHA_PRAVESH_NEW-001-P3C01=GRIHA_PRAVESH_NEW-001-P3C01; GRIHA_PRAVESH_NEW-003-P3C06=GRIHA_PRAVESH_NEW-003-P3C06; GRIHA_PRAVESH_NEW-014=GRIHA_PRAVESH_NEW-014; GRIHA_PRAVESH_NEW-015=GRIHA_PRAVESH_NEW-015; GRIHA_PRAVESH_NEW-019=GRIHA_PRAVESH_NEW-019; GRIHA_PRAVESH_NEW-050=GRIHA_PRAVESH_NEW-050; GRIHA_PRAVESH_NEW-076=GRIHA_PRAVESH_NEW-076; GRIHA_PRAVESH_NEW-082=GRIHA_PRAVESH_NEW-082; GRIHA_PRAVESH_NEW-088=GRIHA_PRAVESH_NEW-088; GRIHA_PRAVESH_NEW-093=GRIHA_PRAVESH_NEW-093; GRIHA_PRAVESH_NEW-094=GRIHA_PRAVESH_NEW-094; GRIHA_PRAVESH_NEW-102=GRIHA_PRAVESH_NEW-102

- P5 GRIHA_PRAVESH_NEW-102 [EXECUTABLE]: IF sun.sign ∈ {Aquarius, Virgo, Cancer} THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Vidyamadhaviya (Vidyamadhava) vol.II (p.288, n302)
- BLOCKED GRIHA_PRAVESH_NEW-095 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vidyamadhaviya (Vidyamadhava) vol.II v.18 (p.283, n297)
- BLOCKED GRIHA_PRAVESH_NEW-096 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vidyamadhaviya (Vidyamadhava) vol.II v.18 (p.283, n297)
- BLOCKED GRIHA_PRAVESH_NEW-103 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vidyamadhaviya (Vidyamadhava) vol.II (p.288, n302)
- BLOCKED GRIHA_PRAVESH_NEW-104 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vidyamadhaviya (Vidyamadhava) vol.II (p.288, n302)
- BLOCKED GRIHA_PRAVESH_NEW-105 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vidyamadhaviya (Vidyamadhava) vol.II (p.288, n302)

### griha_pravesh_new::Bharadvaja Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066

- BLOCKED GRIHA_PRAVESH_NEW-040 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Bharadvaja Grhyasutra 2.4.1
- BLOCKED GRIHA_PRAVESH_NEW-041 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Bharadvaja Grhyasutra 2.4.1

### griha_pravesh_new::Brhadyatra (Varahamihira)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED GRIHA_PRAVESH_NEW-039 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_33.1

### griha_pravesh_new::Jyotirnibandha::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066

- BLOCKED GRIHA_PRAVESH_NEW-086 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Jyotirnibandha (Shivaraja) p.177 v.15

### griha_pravesh_new::Muhurta Martanda (Narayana)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066

- BLOCKED GRIHA_PRAVESH_NEW-089 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Martanda (Narayana) 6.20 (p.197, n214)
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-091, GRIHA_PRAVESH_NEW-092

### griha_pravesh_new::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Stages: new_house_entry
Inputs: masa.name (string, enumerated name); scope.stage (string, enumerated name)
Variant group P7-C04 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): New-house months: Vidyamadhaviya (not with Sun in Aquarius, Virgo, Cancer) and Pramitakshara (uttarayana months; Narada Margashirsha/Kartika middling) vs Vasishtha 38.8 and other month lists — options: GRIHA_PRAVESH_NEW-001=; GRIHA_PRAVESH_NEW-001-P3C01=GRIHA_PRAVESH_NEW-001-P3C01; GRIHA_PRAVESH_NEW-003-P3C06=GRIHA_PRAVESH_NEW-003-P3C06; GRIHA_PRAVESH_NEW-014=GRIHA_PRAVESH_NEW-014; GRIHA_PRAVESH_NEW-015=GRIHA_PRAVESH_NEW-015; GRIHA_PRAVESH_NEW-019=GRIHA_PRAVESH_NEW-019; GRIHA_PRAVESH_NEW-050=GRIHA_PRAVESH_NEW-050; GRIHA_PRAVESH_NEW-076=GRIHA_PRAVESH_NEW-076; GRIHA_PRAVESH_NEW-082=GRIHA_PRAVESH_NEW-082; GRIHA_PRAVESH_NEW-088=GRIHA_PRAVESH_NEW-088; GRIHA_PRAVESH_NEW-093=GRIHA_PRAVESH_NEW-093; GRIHA_PRAVESH_NEW-094=GRIHA_PRAVESH_NEW-094; GRIHA_PRAVESH_NEW-102=GRIHA_PRAVESH_NEW-102
Exception/cancellation P6-EDGE-006: mode CROSS_ACTIVITY_SCOPE_CONFIRMATION, executable True (SAME_SOURCE), guard —, targets GRIHA_PRAVESH_NEW-087; relation "kalashuddhi_not_required_source_local"; limits "Vasishtha-Samhita-local; which factors make up kalashuddhi is not enumerated here (Interp.); other works (e.g. MC 13.1, Vishvakarma 10.11) state month rules for royal return-entry — conflict kept."

- P8 GRIHA_PRAVESH_NEW-088 [PARTIAL]: IF masa.name ∈ {Magha, Phalguna, Vaishakha} THEN ALLOW — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.8
- BLOCKED GRIHA_PRAVESH_NEW-087 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.1

### griha_pravesh_new::Vidyamadhaviya (Vidyamadhava)::single::commentary — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Stages: new_house_entry
Inputs: scope.stage (string, enumerated name); vara (string, enumerated name)

- P5 GRIHA_PRAVESH_NEW-098 [PARTIAL]: IF vara ∈ {Tuesday, Sunday} THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.288, n302)
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-097
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-099, GRIHA_PRAVESH_NEW-100, GRIHA_PRAVESH_NEW-101, GRIHA_PRAVESH_NEW-106

### griha_pravesh_new::Vishvakarma Prakasha (ch.10 Grihapravesha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P7-C04 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): New-house months: Vidyamadhaviya (not with Sun in Aquarius, Virgo, Cancer) and Pramitakshara (uttarayana months; Narada Margashirsha/Kartika middling) vs Vasishtha 38.8 and other month lists — options: GRIHA_PRAVESH_NEW-001=; GRIHA_PRAVESH_NEW-001-P3C01=GRIHA_PRAVESH_NEW-001-P3C01; GRIHA_PRAVESH_NEW-003-P3C06=GRIHA_PRAVESH_NEW-003-P3C06; GRIHA_PRAVESH_NEW-014=GRIHA_PRAVESH_NEW-014; GRIHA_PRAVESH_NEW-015=GRIHA_PRAVESH_NEW-015; GRIHA_PRAVESH_NEW-019=GRIHA_PRAVESH_NEW-019; GRIHA_PRAVESH_NEW-050=GRIHA_PRAVESH_NEW-050; GRIHA_PRAVESH_NEW-076=GRIHA_PRAVESH_NEW-076; GRIHA_PRAVESH_NEW-082=GRIHA_PRAVESH_NEW-082; GRIHA_PRAVESH_NEW-088=GRIHA_PRAVESH_NEW-088; GRIHA_PRAVESH_NEW-093=GRIHA_PRAVESH_NEW-093; GRIHA_PRAVESH_NEW-094=GRIHA_PRAVESH_NEW-094; GRIHA_PRAVESH_NEW-102=GRIHA_PRAVESH_NEW-102

- BLOCKED GRIHA_PRAVESH_NEW-080 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=eclipses — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.32
- BLOCKED GRIHA_PRAVESH_NEW-082 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.9–10
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-081

### griha_pravesh_new::Apastamba Grhyasutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-010

### griha_pravesh_new::Asvalayana Grhyasutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-045

### griha_pravesh_new::Drik::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-008-P3C01, GRIHA_PRAVESH_NEW-008-P3C02, GRIHA_PRAVESH_NEW-008-P3C03

### griha_pravesh_new::Garuda Purana::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-071

### griha_pravesh_new::Kausika-paddhati (Kesava) on Kausika Sutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-083, GRIHA_PRAVESH_NEW-084

### griha_pravesh_new::Kausitaki Grhyasutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-044

### griha_pravesh_new::Manava Grhyasutra::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-047

### griha_pravesh_new::Muhurta Martanda (Narayana)::single::commentary — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-090

### griha_pravesh_new::Muhurta Prakasha (Chaturthi Lal, with Bhashatika)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-072

### griha_pravesh_new::Narada Samhita (Jyotisha)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-030, GRIHA_PRAVESH_NEW-031, GRIHA_PRAVESH_NEW-032

### griha_pravesh_new::Nirnayasindhu::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-005-P3C01, GRIHA_PRAVESH_NEW-005-P3C02, GRIHA_PRAVESH_NEW-006-P3C01, GRIHA_PRAVESH_NEW-006-P3C02

### griha_pravesh_new::Paraskara Grhyasutra (with Parisista)::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-046

## griha_pravesh_after_travel (PRIORITY)

- Griha pravesh subtype: sapurva
- Inputs used by executable checks: nakshatra.name, scope.stage, vara
- Complete profiles (default switches): griha_pravesh_after_travel::Muhurta Ganapati::1910_claimed_typed::root
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, ganda_moola, guru_shukra_asta, karana, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, sequence, time_of_day, yoga | STATED: apavada, ayana, chandra_bala, eclipses, event_relative_day, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, scope, tara_bala, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### griha_pravesh_after_travel::Muhurta Ganapati::1910_claimed_typed::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: sapurva_return_entry
Inputs: nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066

- P8 GRIHA_PRAVESH_AFTER_TRAVEL-003 [EXECUTABLE]: IF nakshatra.name ∈ {UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Chitra, Anuradha, Revati, Mrigashira, Rohini} THEN ALLOW — applies when scope.stage ∈ {sapurva_return_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 22.24

### griha_pravesh_after_travel::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: vara (string, enumerated name)
Variant group P6-C04 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Return-entry months/period purity: MC 13.1 and Shripati (uttarayana; Jyeshtha, Magha, Phalguna, Vaishakha; royal) and Vishvakarma 10.11 (solar-month purity) vs Vasishtha Samhita 38.2 (no kalashuddhi for sapurva) — options: GRIHA_PRAVESH_AFTER_TRAVEL-025=GRIHA_PRAVESH_AFTER_TRAVEL-025; GRIHA_PRAVESH_AFTER_TRAVEL-027=GRIHA_PRAVESH_AFTER_TRAVEL-027; GRIHA_PRAVESH_AFTER_TRAVEL-031=GRIHA_PRAVESH_AFTER_TRAVEL-031; GRIHA_PRAVESH_AFTER_TRAVEL-032=GRIHA_PRAVESH_AFTER_TRAVEL-032; GRIHA_PRAVESH_AFTER_TRAVEL-068=GRIHA_PRAVESH_AFTER_TRAVEL-068; GRIHA_PRAVESH_AFTER_TRAVEL-070=GRIHA_PRAVESH_AFTER_TRAVEL-070; GRIHA_PRAVESH_AFTER_TRAVEL-076=GRIHA_PRAVESH_AFTER_TRAVEL-076
Variant group P6-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Meaning of the entry-type terms: sapurva = end of a journey (Rajamartanda, Jyotishprakasha, Vasishtha) vs Samskara Ganapati 22.22 reading (pass5) vs Vishvakarma "dvandva-sapurvika house" usage; dvandva = fire-fear entry vs MC 13.2 jirna (old house / built by another) — options: GRIHA_PRAVESH_AFTER_TRAVEL-034=GRIHA_PRAVESH_AFTER_TRAVEL-034; GRIHA_PRAVESH_AFTER_TRAVEL-059=GRIHA_PRAVESH_AFTER_TRAVEL-059; GRIHA_PRAVESH_AFTER_TRAVEL-060=GRIHA_PRAVESH_AFTER_TRAVEL-060; GRIHA_PRAVESH_AFTER_TRAVEL-075=GRIHA_PRAVESH_AFTER_TRAVEL-075; GRIHA_PRAVESH_OLD-043=GRIHA_PRAVESH_OLD-043; GRIHA_PRAVESH_OLD-047=GRIHA_PRAVESH_OLD-047
Variant group P6-C06 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Saturday for house entry: Vishvakarma 10.19 (avoid; some praise; thieves) vs Jyotirnibandha / Vasishtha (stable but fear of thieves) — options: GRIHA_PRAVESH_AFTER_TRAVEL-017=GRIHA_PRAVESH_AFTER_TRAVEL-017; GRIHA_PRAVESH_AFTER_TRAVEL-038=GRIHA_PRAVESH_AFTER_TRAVEL-038; GRIHA_PRAVESH_AFTER_TRAVEL-049=GRIHA_PRAVESH_AFTER_TRAVEL-049; GRIHA_PRAVESH_AFTER_TRAVEL-066=GRIHA_PRAVESH_AFTER_TRAVEL-066; GRIHA_PRAVESH_AFTER_TRAVEL-080=GRIHA_PRAVESH_AFTER_TRAVEL-080; GRIHA_PRAVESH_OLD-021=GRIHA_PRAVESH_OLD-021; GRIHA_PRAVESH_OLD-034=GRIHA_PRAVESH_OLD-034; GRIHA_PRAVESH_OLD-052=GRIHA_PRAVESH_OLD-052; GRIHA_PRAVESH_OLD-060=GRIHA_PRAVESH_OLD-060
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066

- P5 GRIHA_PRAVESH_AFTER_TRAVEL-080 [EXECUTABLE]: IF vara ∈ {Sunday, Tuesday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.7
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-075 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.3
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-076 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.2
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-079 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.7
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-081 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.7
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-082 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.10
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-083 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.14–15
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-088 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 12.23–24
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-077
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-078, GRIHA_PRAVESH_AFTER_TRAVEL-084, GRIHA_PRAVESH_AFTER_TRAVEL-085, GRIHA_PRAVESH_AFTER_TRAVEL-086, GRIHA_PRAVESH_AFTER_TRAVEL-087

### griha_pravesh_after_travel::Brhadyatra (Varahamihira)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-005 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_34.4–34.5

### griha_pravesh_after_travel::Brhat Samhita (Varahamihira)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-052 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhat Samhita (Varahamihira) 85.50, 85.55
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-051

### griha_pravesh_after_travel::Jyotirnibandha::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P6-C04 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Return-entry months/period purity: MC 13.1 and Shripati (uttarayana; Jyeshtha, Magha, Phalguna, Vaishakha; royal) and Vishvakarma 10.11 (solar-month purity) vs Vasishtha Samhita 38.2 (no kalashuddhi for sapurva) — options: GRIHA_PRAVESH_AFTER_TRAVEL-025=GRIHA_PRAVESH_AFTER_TRAVEL-025; GRIHA_PRAVESH_AFTER_TRAVEL-027=GRIHA_PRAVESH_AFTER_TRAVEL-027; GRIHA_PRAVESH_AFTER_TRAVEL-031=GRIHA_PRAVESH_AFTER_TRAVEL-031; GRIHA_PRAVESH_AFTER_TRAVEL-032=GRIHA_PRAVESH_AFTER_TRAVEL-032; GRIHA_PRAVESH_AFTER_TRAVEL-068=GRIHA_PRAVESH_AFTER_TRAVEL-068; GRIHA_PRAVESH_AFTER_TRAVEL-070=GRIHA_PRAVESH_AFTER_TRAVEL-070; GRIHA_PRAVESH_AFTER_TRAVEL-076=GRIHA_PRAVESH_AFTER_TRAVEL-076
Variant group P6-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Meaning of the entry-type terms: sapurva = end of a journey (Rajamartanda, Jyotishprakasha, Vasishtha) vs Samskara Ganapati 22.22 reading (pass5) vs Vishvakarma "dvandva-sapurvika house" usage; dvandva = fire-fear entry vs MC 13.2 jirna (old house / built by another) — options: GRIHA_PRAVESH_AFTER_TRAVEL-034=GRIHA_PRAVESH_AFTER_TRAVEL-034; GRIHA_PRAVESH_AFTER_TRAVEL-059=GRIHA_PRAVESH_AFTER_TRAVEL-059; GRIHA_PRAVESH_AFTER_TRAVEL-060=GRIHA_PRAVESH_AFTER_TRAVEL-060; GRIHA_PRAVESH_AFTER_TRAVEL-075=GRIHA_PRAVESH_AFTER_TRAVEL-075; GRIHA_PRAVESH_OLD-043=GRIHA_PRAVESH_OLD-043; GRIHA_PRAVESH_OLD-047=GRIHA_PRAVESH_OLD-047
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-059 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Jyotirnibandha (Shivaraja) p.177 v.13
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-060 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Jyotirnibandha (Shivaraja) p.177 v.14
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-061 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Jyotirnibandha (Shivaraja) p.177 v.15
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-062 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Jyotirnibandha (Shivaraja) p.177 v.16
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-068 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Jyotirnibandha (Shivaraja) p.176 v.1
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-069 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Jyotirnibandha (Shivaraja) p.176 v.1
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-063, GRIHA_PRAVESH_AFTER_TRAVEL-064, GRIHA_PRAVESH_AFTER_TRAVEL-065, GRIHA_PRAVESH_AFTER_TRAVEL-066, GRIHA_PRAVESH_AFTER_TRAVEL-067, GRIHA_PRAVESH_AFTER_TRAVEL-070, GRIHA_PRAVESH_AFTER_TRAVEL-071

### griha_pravesh_after_travel::Muhurta Chintamani with Pramitakshara commentary::single::commentary — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-094 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 rows 8-9 (on 13.2)

### griha_pravesh_after_travel::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P6-C04 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Return-entry months/period purity: MC 13.1 and Shripati (uttarayana; Jyeshtha, Magha, Phalguna, Vaishakha; royal) and Vishvakarma 10.11 (solar-month purity) vs Vasishtha Samhita 38.2 (no kalashuddhi for sapurva) — options: GRIHA_PRAVESH_AFTER_TRAVEL-025=GRIHA_PRAVESH_AFTER_TRAVEL-025; GRIHA_PRAVESH_AFTER_TRAVEL-027=GRIHA_PRAVESH_AFTER_TRAVEL-027; GRIHA_PRAVESH_AFTER_TRAVEL-031=GRIHA_PRAVESH_AFTER_TRAVEL-031; GRIHA_PRAVESH_AFTER_TRAVEL-032=GRIHA_PRAVESH_AFTER_TRAVEL-032; GRIHA_PRAVESH_AFTER_TRAVEL-068=GRIHA_PRAVESH_AFTER_TRAVEL-068; GRIHA_PRAVESH_AFTER_TRAVEL-070=GRIHA_PRAVESH_AFTER_TRAVEL-070; GRIHA_PRAVESH_AFTER_TRAVEL-076=GRIHA_PRAVESH_AFTER_TRAVEL-076
Variant group P6-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Meaning of the entry-type terms: sapurva = end of a journey (Rajamartanda, Jyotishprakasha, Vasishtha) vs Samskara Ganapati 22.22 reading (pass5) vs Vishvakarma "dvandva-sapurvika house" usage; dvandva = fire-fear entry vs MC 13.2 jirna (old house / built by another) — options: GRIHA_PRAVESH_AFTER_TRAVEL-034=GRIHA_PRAVESH_AFTER_TRAVEL-034; GRIHA_PRAVESH_AFTER_TRAVEL-059=GRIHA_PRAVESH_AFTER_TRAVEL-059; GRIHA_PRAVESH_AFTER_TRAVEL-060=GRIHA_PRAVESH_AFTER_TRAVEL-060; GRIHA_PRAVESH_AFTER_TRAVEL-075=GRIHA_PRAVESH_AFTER_TRAVEL-075; GRIHA_PRAVESH_OLD-043=GRIHA_PRAVESH_OLD-043; GRIHA_PRAVESH_OLD-047=GRIHA_PRAVESH_OLD-047
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 11.109
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-031 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani 13.1
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-032 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani 13.1
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-033 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani 13.1
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-034 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani 13.1
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-035, GRIHA_PRAVESH_AFTER_TRAVEL-036, GRIHA_PRAVESH_AFTER_TRAVEL-037, GRIHA_PRAVESH_AFTER_TRAVEL-038, GRIHA_PRAVESH_AFTER_TRAVEL-039, GRIHA_PRAVESH_AFTER_TRAVEL-040, GRIHA_PRAVESH_AFTER_TRAVEL-041, GRIHA_PRAVESH_AFTER_TRAVEL-042, GRIHA_PRAVESH_AFTER_TRAVEL-043

### griha_pravesh_after_travel::Muhurta Martanda (Narayana)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-089 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Martanda (Narayana) 6.20 (p.197, n214)
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-091, GRIHA_PRAVESH_AFTER_TRAVEL-092

### griha_pravesh_after_travel::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-011 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.702–703
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-012

### griha_pravesh_after_travel::Tikanikayatra (Varahamihira)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-053 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Tikanikayatra (Varahamihira) TY_9.23

### griha_pravesh_after_travel::Vishvakarma Prakasha (ch.10 Grihapravesha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P6-C04 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Return-entry months/period purity: MC 13.1 and Shripati (uttarayana; Jyeshtha, Magha, Phalguna, Vaishakha; royal) and Vishvakarma 10.11 (solar-month purity) vs Vasishtha Samhita 38.2 (no kalashuddhi for sapurva) — options: GRIHA_PRAVESH_AFTER_TRAVEL-025=GRIHA_PRAVESH_AFTER_TRAVEL-025; GRIHA_PRAVESH_AFTER_TRAVEL-027=GRIHA_PRAVESH_AFTER_TRAVEL-027; GRIHA_PRAVESH_AFTER_TRAVEL-031=GRIHA_PRAVESH_AFTER_TRAVEL-031; GRIHA_PRAVESH_AFTER_TRAVEL-032=GRIHA_PRAVESH_AFTER_TRAVEL-032; GRIHA_PRAVESH_AFTER_TRAVEL-068=GRIHA_PRAVESH_AFTER_TRAVEL-068; GRIHA_PRAVESH_AFTER_TRAVEL-070=GRIHA_PRAVESH_AFTER_TRAVEL-070; GRIHA_PRAVESH_AFTER_TRAVEL-076=GRIHA_PRAVESH_AFTER_TRAVEL-076
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066
Exception/cancellation P6-EDGE-001: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "entry_rules_over_travel_rules_source_local"; limits "Vishvakarma-local; does not state which entry rules; travel factors not cancelled outside this case."

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.31–32
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.32
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-015 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.32
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.11
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.12
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.13
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-029 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.2–3
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-028, GRIHA_PRAVESH_AFTER_TRAVEL-030
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-016, GRIHA_PRAVESH_AFTER_TRAVEL-017, GRIHA_PRAVESH_AFTER_TRAVEL-018, GRIHA_PRAVESH_AFTER_TRAVEL-019, GRIHA_PRAVESH_AFTER_TRAVEL-020, GRIHA_PRAVESH_AFTER_TRAVEL-021, GRIHA_PRAVESH_AFTER_TRAVEL-022, GRIHA_PRAVESH_AFTER_TRAVEL-023, GRIHA_PRAVESH_AFTER_TRAVEL-024

### griha_pravesh_after_travel::Yogayatra (Varahamihira)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P6-C06 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Saturday for house entry: Vishvakarma 10.19 (avoid; some praise; thieves) vs Jyotirnibandha / Vasishtha (stable but fear of thieves) — options: GRIHA_PRAVESH_AFTER_TRAVEL-017=GRIHA_PRAVESH_AFTER_TRAVEL-017; GRIHA_PRAVESH_AFTER_TRAVEL-038=GRIHA_PRAVESH_AFTER_TRAVEL-038; GRIHA_PRAVESH_AFTER_TRAVEL-049=GRIHA_PRAVESH_AFTER_TRAVEL-049; GRIHA_PRAVESH_AFTER_TRAVEL-066=GRIHA_PRAVESH_AFTER_TRAVEL-066; GRIHA_PRAVESH_AFTER_TRAVEL-080=GRIHA_PRAVESH_AFTER_TRAVEL-080; GRIHA_PRAVESH_OLD-021=GRIHA_PRAVESH_OLD-021; GRIHA_PRAVESH_OLD-034=GRIHA_PRAVESH_OLD-034; GRIHA_PRAVESH_OLD-052=GRIHA_PRAVESH_OLD-052; GRIHA_PRAVESH_OLD-060=GRIHA_PRAVESH_OLD-060
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-044 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Yogayatra (Varahamihira) YY_16.12
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-045 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Yogayatra (Varahamihira) YY_16.12
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-046 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Yogayatra (Varahamihira) YY_16.12
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-047 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Yogayatra (Varahamihira) YY_16.13
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-048 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Yogayatra (Varahamihira) YY_16.13
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-049 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Yogayatra (Varahamihira) YY_16.13
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-050 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Yogayatra (Varahamihira) YY_16.13

### griha_pravesh_after_travel::Apastamba Grhyasutra::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-057

### griha_pravesh_after_travel::Asvalayana Grhyasutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-010

### griha_pravesh_after_travel::Bharadvaja Grhyasutra::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-054

### griha_pravesh_after_travel::Gautama Dharmasutra::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-074

### griha_pravesh_after_travel::Gobhila Grhyasutra::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-055

### griha_pravesh_after_travel::Hiranyakesi Grhyasutra::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-058

### griha_pravesh_after_travel::Kausitaki Grhyasutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-007

### griha_pravesh_after_travel::Khadira Grhyasutra::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-056

### griha_pravesh_after_travel::Manusmrti::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-072, GRIHA_PRAVESH_AFTER_TRAVEL-073

### griha_pravesh_after_travel::Muhurta Ganapati::1885_naval_kishore_scan::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-004

### griha_pravesh_after_travel::Muhurta Martanda (Narayana)::single::commentary — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-090
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-093

### griha_pravesh_after_travel::Paraskara Grhyasutra (with Parisista)::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-008

### griha_pravesh_after_travel::Sankhayana Grhyasutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-006

### griha_pravesh_after_travel::Varaha Grhyasutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-009

### griha_pravesh_after_travel::Vidyamadhaviya (Vidyamadhava)::single::commentary — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-095

## griha_pravesh_old (PRIORITY)

- Griha pravesh subtype: dvandva / jirna (and source terms dvyatmaka, purva-apurva) — naming conflict P7-C01
- Inputs used by executable checks: entry.is_urgent, masa.name, nakshatra.name, scope.stage, vara
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, event_relative_day, ganda_moola, karana, lagna, lagna_shuddhi, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, sequence, tara_bala, time_of_day, yoga | STATED: apavada, ayana, eclipses, guru_shukra_asta, masa, nakshatra, other_doshas, scope, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### griha_pravesh_old::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: old_or_emergency_entry
Inputs: masa.name (string, enumerated name); nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)
Variant group ENTRY_ASTA_SCOPE (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C17 — options: GRIHA_PRAVESH_NEW-008=GRIHA_PRAVESH_NEW-008-P3C01,GRIHA_PRAVESH_NEW-008-P3C02,GRIHA_PRAVESH_NEW-008-P3C03; GRIHA_PRAVESH_OLD-003=GRIHA_PRAVESH_OLD-003
Variant group P6-C03 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Old-house months: MC 13.2 (+Margashirsha, Kartika, Shravana) and Pramitakshara vyavastha vs Vishvakarma 10.10 (no month fault for dvandva/sapurvika) vs Vishvakarma 10.14 / Jyotishprakasha (construction months) vs Vyavaharatattva (Shravana, Margashirsha, Pausha) — options: GRIHA_PRAVESH_OLD-001=GRIHA_PRAVESH_OLD-001; GRIHA_PRAVESH_OLD-004=GRIHA_PRAVESH_OLD-004; GRIHA_PRAVESH_OLD-013=GRIHA_PRAVESH_OLD-013; GRIHA_PRAVESH_OLD-014=GRIHA_PRAVESH_OLD-014; GRIHA_PRAVESH_OLD-028=GRIHA_PRAVESH_OLD-028; GRIHA_PRAVESH_OLD-030=GRIHA_PRAVESH_OLD-030; GRIHA_PRAVESH_OLD-044=GRIHA_PRAVESH_OLD-044; GRIHA_PRAVESH_OLD-045=GRIHA_PRAVESH_OLD-045; GRIHA_PRAVESH_OLD-046=GRIHA_PRAVESH_OLD-046; GRIHA_PRAVESH_OLD-055=GRIHA_PRAVESH_OLD-055; GRIHA_PRAVESH_OLD-057=GRIHA_PRAVESH_OLD-057

- P4 GRIHA_PRAVESH_OLD-003 [EXECUTABLE]: IF scope.stage ∈ {old_or_emergency_entry} THEN CANCEL_GUARD — applies when scope.stage ∈ {old_or_emergency_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→targets CANCELLED (PROHIBITION_CANCELLED_IN_SOURCE); FALSE→targets stand; UNKNOWN→targets UNKNOWN (GUARD_UNKNOWN) — cite: MC 13.2
- P8 GRIHA_PRAVESH_OLD-001 [EXECUTABLE]: IF masa.name ∈ {Margashirsha, Kartika, Shravana} THEN RECOMMEND — applies when scope.stage ∈ {old_or_emergency_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 13.2
- P8 GRIHA_PRAVESH_OLD-002 [EXECUTABLE]: IF nakshatra.name ∈ {Shatabhisha, Pushya, Swati, Dhanishtha} THEN RECOMMEND — applies when scope.stage ∈ {old_or_emergency_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 13.2
- BLOCKED GRIHA_PRAVESH_OLD-030 NON_EXECUTABLE/IN_SOURCE_CROSS_REFERENCE factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani 13.2
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-031, GRIHA_PRAVESH_OLD-032, GRIHA_PRAVESH_OLD-033, GRIHA_PRAVESH_OLD-034, GRIHA_PRAVESH_OLD-035, GRIHA_PRAVESH_OLD-036, GRIHA_PRAVESH_OLD-037, GRIHA_PRAVESH_OLD-038

### griha_pravesh_old::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: rebuilt_old_house
Inputs: entry.is_urgent (boolean, none); nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)
Variant group P4-C03 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Ganapati old-house22.5 versus rebuilt purva-apurva22.23 lists — options: GRIHA_PRAVESH_OLD-006=GRIHA_PRAVESH_OLD-006; GRIHA_PRAVESH_OLD-008=GRIHA_PRAVESH_OLD-008
Variant group P6-C03 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Old-house months: MC 13.2 (+Margashirsha, Kartika, Shravana) and Pramitakshara vyavastha vs Vishvakarma 10.10 (no month fault for dvandva/sapurvika) vs Vishvakarma 10.14 / Jyotishprakasha (construction months) vs Vyavaharatattva (Shravana, Margashirsha, Pausha) — options: GRIHA_PRAVESH_OLD-001=GRIHA_PRAVESH_OLD-001; GRIHA_PRAVESH_OLD-004=GRIHA_PRAVESH_OLD-004; GRIHA_PRAVESH_OLD-013=GRIHA_PRAVESH_OLD-013; GRIHA_PRAVESH_OLD-014=GRIHA_PRAVESH_OLD-014; GRIHA_PRAVESH_OLD-028=GRIHA_PRAVESH_OLD-028; GRIHA_PRAVESH_OLD-030=GRIHA_PRAVESH_OLD-030; GRIHA_PRAVESH_OLD-044=GRIHA_PRAVESH_OLD-044; GRIHA_PRAVESH_OLD-045=GRIHA_PRAVESH_OLD-045; GRIHA_PRAVESH_OLD-046=GRIHA_PRAVESH_OLD-046; GRIHA_PRAVESH_OLD-055=GRIHA_PRAVESH_OLD-055; GRIHA_PRAVESH_OLD-057=GRIHA_PRAVESH_OLD-057

- P4 GRIHA_PRAVESH_OLD-005 [EXECUTABLE]: IF entry.is_urgent ∈ {True} THEN CANCEL_GUARD — applies when scope.stage ∈ {rebuilt_old_house} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→targets CANCELLED (PROHIBITION_CANCELLED_IN_SOURCE); FALSE→targets stand; UNKNOWN→targets UNKNOWN (GUARD_UNKNOWN) — cite: Muhurta Ganapati 22.3
- P8 GRIHA_PRAVESH_OLD-006 [EXECUTABLE]: IF nakshatra.name ∈ {Dhanishtha, Shatabhisha, Pushya, Swati, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini, Mrigashira, Chitra, Anuradha, Revati} THEN RECOMMEND — applies when scope.stage ∈ {rebuilt_old_house} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 22.5
- BLOCKED GRIHA_PRAVESH_OLD-004 NON_EXECUTABLE/IN_SOURCE_CROSS_REFERENCE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 22.3

### griha_pravesh_old::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: dvandva_entry
Inputs: scope.stage (string, enumerated name); vara (string, enumerated name)
Variant group P6-C06 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Saturday for house entry: Vishvakarma 10.19 (avoid; some praise; thieves) vs Jyotirnibandha / Vasishtha (stable but fear of thieves) — options: GRIHA_PRAVESH_AFTER_TRAVEL-017=GRIHA_PRAVESH_AFTER_TRAVEL-017; GRIHA_PRAVESH_AFTER_TRAVEL-038=GRIHA_PRAVESH_AFTER_TRAVEL-038; GRIHA_PRAVESH_AFTER_TRAVEL-049=GRIHA_PRAVESH_AFTER_TRAVEL-049; GRIHA_PRAVESH_AFTER_TRAVEL-066=GRIHA_PRAVESH_AFTER_TRAVEL-066; GRIHA_PRAVESH_AFTER_TRAVEL-080=GRIHA_PRAVESH_AFTER_TRAVEL-080; GRIHA_PRAVESH_OLD-021=GRIHA_PRAVESH_OLD-021; GRIHA_PRAVESH_OLD-034=GRIHA_PRAVESH_OLD-034; GRIHA_PRAVESH_OLD-052=GRIHA_PRAVESH_OLD-052; GRIHA_PRAVESH_OLD-060=GRIHA_PRAVESH_OLD-060

- P5 GRIHA_PRAVESH_OLD-060 [EXECUTABLE]: IF vara ∈ {Sunday, Tuesday} THEN FORBID — applies when scope.stage ∈ {dvandva_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.7
- BLOCKED GRIHA_PRAVESH_OLD-059 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.7
- BLOCKED GRIHA_PRAVESH_OLD-061 NON_EXECUTABLE/IN_SOURCE_CROSS_REFERENCE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.10
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_OLD-057
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-058, GRIHA_PRAVESH_OLD-062

### griha_pravesh_old::Jyotirnibandha::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED GRIHA_PRAVESH_OLD-048 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Jyotirnibandha (Shivaraja) p.177 v.15
- BLOCKED GRIHA_PRAVESH_OLD-049 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Jyotirnibandha (Shivaraja) p.176 v.11
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_OLD-047
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-050, GRIHA_PRAVESH_OLD-051, GRIHA_PRAVESH_OLD-052, GRIHA_PRAVESH_OLD-053, GRIHA_PRAVESH_OLD-054, GRIHA_PRAVESH_OLD-055, GRIHA_PRAVESH_OLD-056

### griha_pravesh_old::Muhurta Chintamani with Pramitakshara commentary::single::commentary — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P6-C03 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Old-house months: MC 13.2 (+Margashirsha, Kartika, Shravana) and Pramitakshara vyavastha vs Vishvakarma 10.10 (no month fault for dvandva/sapurvika) vs Vishvakarma 10.14 / Jyotishprakasha (construction months) vs Vyavaharatattva (Shravana, Margashirsha, Pausha) — options: GRIHA_PRAVESH_OLD-001=GRIHA_PRAVESH_OLD-001; GRIHA_PRAVESH_OLD-004=GRIHA_PRAVESH_OLD-004; GRIHA_PRAVESH_OLD-013=GRIHA_PRAVESH_OLD-013; GRIHA_PRAVESH_OLD-014=GRIHA_PRAVESH_OLD-014; GRIHA_PRAVESH_OLD-028=GRIHA_PRAVESH_OLD-028; GRIHA_PRAVESH_OLD-030=GRIHA_PRAVESH_OLD-030; GRIHA_PRAVESH_OLD-044=GRIHA_PRAVESH_OLD-044; GRIHA_PRAVESH_OLD-045=GRIHA_PRAVESH_OLD-045; GRIHA_PRAVESH_OLD-046=GRIHA_PRAVESH_OLD-046; GRIHA_PRAVESH_OLD-055=GRIHA_PRAVESH_OLD-055; GRIHA_PRAVESH_OLD-057=GRIHA_PRAVESH_OLD-057
Variant group P6-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Meaning of the entry-type terms: sapurva = end of a journey (Rajamartanda, Jyotishprakasha, Vasishtha) vs Samskara Ganapati 22.22 reading (pass5) vs Vishvakarma "dvandva-sapurvika house" usage; dvandva = fire-fear entry vs MC 13.2 jirna (old house / built by another) — options: GRIHA_PRAVESH_AFTER_TRAVEL-034=GRIHA_PRAVESH_AFTER_TRAVEL-034; GRIHA_PRAVESH_AFTER_TRAVEL-059=GRIHA_PRAVESH_AFTER_TRAVEL-059; GRIHA_PRAVESH_AFTER_TRAVEL-060=GRIHA_PRAVESH_AFTER_TRAVEL-060; GRIHA_PRAVESH_AFTER_TRAVEL-075=GRIHA_PRAVESH_AFTER_TRAVEL-075; GRIHA_PRAVESH_OLD-043=GRIHA_PRAVESH_OLD-043; GRIHA_PRAVESH_OLD-047=GRIHA_PRAVESH_OLD-047
Variant group P7-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Entry-type naming: Muhurta Martanda 6.20 "dvyatmaka" (house destroyed by fire etc.) vs Jyotirnibandha / Vasishtha "dvandva" (fire-fear) vs MC 13.2 "jirna" (old / other-built). Same or different subtype is not stated across works. — options: GRIHA_PRAVESH_OLD-007=GRIHA_PRAVESH_OLD-007; GRIHA_PRAVESH_OLD-043=GRIHA_PRAVESH_OLD-043; GRIHA_PRAVESH_OLD-047=GRIHA_PRAVESH_OLD-047; GRIHA_PRAVESH_OLD-064=GRIHA_PRAVESH_OLD-064
Exception/cancellation P6-EDGE-004: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "commentary_vyavastha_source_local"; limits "Pramitakshara-local reconciliation of uttarayana vs Narada months; not a cross-work rule."

- BLOCKED GRIHA_PRAVESH_OLD-043 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 (on 13.2)
- BLOCKED GRIHA_PRAVESH_OLD-044 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 (on 13.2)
- BLOCKED GRIHA_PRAVESH_OLD-045 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 (on 13.2)
- BLOCKED GRIHA_PRAVESH_OLD-046 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 (on 13.2)
- BLOCKED GRIHA_PRAVESH_OLD-067 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 rows 8-9 (on 13.2)
- BLOCKED GRIHA_PRAVESH_OLD-068 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 rows 8-9 (on 13.2)
- BLOCKED GRIHA_PRAVESH_OLD-069 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 rows 8-9 (on 13.2)
- BLOCKED GRIHA_PRAVESH_OLD-070 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 row 7 (root 13.2)

### griha_pravesh_old::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P4-C03 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Ganapati old-house22.5 versus rebuilt purva-apurva22.23 lists — options: GRIHA_PRAVESH_OLD-006=GRIHA_PRAVESH_OLD-006; GRIHA_PRAVESH_OLD-008=GRIHA_PRAVESH_OLD-008

- BLOCKED GRIHA_PRAVESH_OLD-008 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 22.23
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_OLD-007

### griha_pravesh_old::Muhurta Martanda (Narayana)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P7-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nakshatras by entry type: MM 6.20 (apurva construction stars; sapurva dhruva+Anuradha; dvyatmaka construction stars + Shravana, Mula, Ashvini) vs Vidyamadhaviya 18 (new house: dhruva+mridu; kshipra/cara cause renewed travel) vs Vasishtha 38.10 / JN / Muhurta Ganapati lists — options: GRIHA_PRAVESH_AFTER_TRAVEL-001=GRIHA_PRAVESH_AFTER_TRAVEL-001; GRIHA_PRAVESH_AFTER_TRAVEL-003=GRIHA_PRAVESH_AFTER_TRAVEL-003; GRIHA_PRAVESH_AFTER_TRAVEL-013=GRIHA_PRAVESH_AFTER_TRAVEL-013; GRIHA_PRAVESH_AFTER_TRAVEL-047=GRIHA_PRAVESH_AFTER_TRAVEL-047; GRIHA_PRAVESH_AFTER_TRAVEL-061=GRIHA_PRAVESH_AFTER_TRAVEL-061; GRIHA_PRAVESH_AFTER_TRAVEL-062=GRIHA_PRAVESH_AFTER_TRAVEL-062; GRIHA_PRAVESH_AFTER_TRAVEL-063=GRIHA_PRAVESH_AFTER_TRAVEL-063; GRIHA_PRAVESH_AFTER_TRAVEL-071=GRIHA_PRAVESH_AFTER_TRAVEL-071; GRIHA_PRAVESH_AFTER_TRAVEL-081=GRIHA_PRAVESH_AFTER_TRAVEL-081; GRIHA_PRAVESH_AFTER_TRAVEL-082=GRIHA_PRAVESH_AFTER_TRAVEL-082; GRIHA_PRAVESH_AFTER_TRAVEL-089=GRIHA_PRAVESH_AFTER_TRAVEL-089; GRIHA_PRAVESH_AFTER_TRAVEL-092=GRIHA_PRAVESH_AFTER_TRAVEL-092; GRIHA_PRAVESH_NEW-002=; GRIHA_PRAVESH_NEW-002-P3C01=GRIHA_PRAVESH_NEW-002-P3C01; GRIHA_PRAVESH_NEW-005=; GRIHA_PRAVESH_NEW-005-P3C01=GRIHA_PRAVESH_NEW-005-P3C01; GRIHA_PRAVESH_NEW-005-P3C02=GRIHA_PRAVESH_NEW-005-P3C02; GRIHA_PRAVESH_NEW-011=GRIHA_PRAVESH_NEW-011; GRIHA_PRAVESH_NEW-016=GRIHA_PRAVESH_NEW-016; GRIHA_PRAVESH_NEW-030=GRIHA_PRAVESH_NEW-030; GRIHA_PRAVESH_NEW-031=GRIHA_PRAVESH_NEW-031; GRIHA_PRAVESH_NEW-032=GRIHA_PRAVESH_NEW-032; GRIHA_PRAVESH_NEW-041=GRIHA_PRAVESH_NEW-041; GRIHA_PRAVESH_NEW-047=GRIHA_PRAVESH_NEW-047; GRIHA_PRAVESH_NEW-051=GRIHA_PRAVESH_NEW-051; GRIHA_PRAVESH_NEW-067=GRIHA_PRAVESH_NEW-067; GRIHA_PRAVESH_NEW-073=GRIHA_PRAVESH_NEW-073; GRIHA_PRAVESH_NEW-086=GRIHA_PRAVESH_NEW-086; GRIHA_PRAVESH_NEW-089=GRIHA_PRAVESH_NEW-089; GRIHA_PRAVESH_NEW-092=GRIHA_PRAVESH_NEW-092; GRIHA_PRAVESH_NEW-095=GRIHA_PRAVESH_NEW-095; GRIHA_PRAVESH_OLD-063=GRIHA_PRAVESH_OLD-063; GRIHA_PRAVESH_OLD-066=GRIHA_PRAVESH_OLD-066

- BLOCKED GRIHA_PRAVESH_OLD-063 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Martanda (Narayana) 6.20 (p.197, n214)
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-065, GRIHA_PRAVESH_OLD-066

### griha_pravesh_old::Vishvakarma Prakasha (ch.10 Grihapravesha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P6-C03 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Old-house months: MC 13.2 (+Margashirsha, Kartika, Shravana) and Pramitakshara vyavastha vs Vishvakarma 10.10 (no month fault for dvandva/sapurvika) vs Vishvakarma 10.14 / Jyotishprakasha (construction months) vs Vyavaharatattva (Shravana, Margashirsha, Pausha) — options: GRIHA_PRAVESH_OLD-001=GRIHA_PRAVESH_OLD-001; GRIHA_PRAVESH_OLD-004=GRIHA_PRAVESH_OLD-004; GRIHA_PRAVESH_OLD-013=GRIHA_PRAVESH_OLD-013; GRIHA_PRAVESH_OLD-014=GRIHA_PRAVESH_OLD-014; GRIHA_PRAVESH_OLD-028=GRIHA_PRAVESH_OLD-028; GRIHA_PRAVESH_OLD-030=GRIHA_PRAVESH_OLD-030; GRIHA_PRAVESH_OLD-044=GRIHA_PRAVESH_OLD-044; GRIHA_PRAVESH_OLD-045=GRIHA_PRAVESH_OLD-045; GRIHA_PRAVESH_OLD-046=GRIHA_PRAVESH_OLD-046; GRIHA_PRAVESH_OLD-055=GRIHA_PRAVESH_OLD-055; GRIHA_PRAVESH_OLD-057=GRIHA_PRAVESH_OLD-057
Variant group P6-C07 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Jupiter/Venus combustion for old house: Vishvakarma 10.28 (not considered) vs Narada-as-quoted in Jyotirnibandha (entry good when both visible; type not named) — options: GRIHA_PRAVESH_OLD-016=GRIHA_PRAVESH_OLD-016; GRIHA_PRAVESH_OLD-054=GRIHA_PRAVESH_OLD-054
Exception/cancellation P6-EDGE-002: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "month_fault_waiver_source_local"; limits "Vishvakarma-local; does not waive stars, lagna or tithi."

- BLOCKED GRIHA_PRAVESH_OLD-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.10
- BLOCKED GRIHA_PRAVESH_OLD-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.10
- BLOCKED GRIHA_PRAVESH_OLD-015 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.16
- BLOCKED GRIHA_PRAVESH_OLD-016 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.28
- BLOCKED GRIHA_PRAVESH_OLD-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.31–32
- BLOCKED GRIHA_PRAVESH_OLD-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.32
- BLOCKED GRIHA_PRAVESH_OLD-019 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.32
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-020, GRIHA_PRAVESH_OLD-021, GRIHA_PRAVESH_OLD-022, GRIHA_PRAVESH_OLD-023, GRIHA_PRAVESH_OLD-024, GRIHA_PRAVESH_OLD-025, GRIHA_PRAVESH_OLD-026, GRIHA_PRAVESH_OLD-027, GRIHA_PRAVESH_OLD-028, GRIHA_PRAVESH_OLD-029

### griha_pravesh_old::Atharvaveda Parisistas (Naksatrakalpa, Paris. 1)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-041

### griha_pravesh_old::Brhat Samhita (Varahamihira)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-039, GRIHA_PRAVESH_OLD-040

### griha_pravesh_old::Kausika-paddhati (Kesava) on Kausika Sutra::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-042

### griha_pravesh_old::Muhurta Martanda (Narayana)::single::commentary — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_OLD-064

### griha_pravesh_old::Muhurta Prakasha (Chaturthi Lal, with Bhashatika)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-012

### griha_pravesh_old::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-009, GRIHA_PRAVESH_OLD-011

## vivah (PRIORITY)

- Inputs used by executable checks: abhijit.active, ayana, circumstance.death_in_either_family_after_vagdana, circumstance.famine_realm_collapse_or_parental_danger, girl.is_praudha, godhuli.active, masa.name, nakshatra.name, named_window.source_profile, paksha, ritu, scope.stage, source.authority_branch, sun.sign, tithi.is_amavasya, tithi.ordinal, vara, yoga.name, yoga.namespace
- Complete profiles (default switches): vivah::Bharadvaja Grhyasutra::single::root, vivah::Drik::single::root, vivah::Garuda Purana::single::root, vivah::Kathaka Grhyasutra (Laugaksi)::single::root, vivah::Muhurta Ganapati::1885_naval_kishore_scan::root
- Factor status: NOT_STATED_IN_TEXTS: adhika_masa, calendar_recording, chandra_vasa, deity, disha_shool, panchaka, pitru_paksha, procedure, ritual_direction, ritual_location, sequence | STATED: abhijit, age, apavada, ayana, bhadra, chandra_bala, chaturmas, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, regional, ritu, scope, tara_bala, time_of_day, tithi, vara, yoga | TEXT_TIED_RETAINED: dur_muhurta, varjyam | modern_factor_out_of_scope: choghadiya, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, yamaganda

### vivah::Bharadvaja Grhyasutra::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: marriage
Inputs: ayana (string, enumerated name); scope.stage (string, enumerated name)
Variant group P7A-ALT-P5-EDGE-010 (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Bharadvaja alternative view (aparam vijnayate) — options: VIVAH-107=VIVAH-107; VIVAH-108=VIVAH-108
Exception/cancellation P5-EDGE-010: mode ATTRIBUTED_ALTERNATIVE_VARIANT, executable True (SAME_SOURCE), guard —, targets VIVAH-107; relation "attributed_alternative_no_winner"; limits "Both retained; the sutra states no ranking."

- P6 VIVAH-107 [EXECUTABLE]: IF ayana ∈ {Uttarayana} THEN REQUIRE — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Bharadvaja Grhyasutra 1.11.2
- P8 VIVAH-108 [EXECUTABLE]: IF ayana ∈ {Dakshinayana} THEN ALLOW — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Bharadvaja Grhyasutra 1.12.1

### vivah::Drik::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Inputs: abhijit.active (boolean, none)
Variant group P3-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P3-C01 — options: A=VIVAH-032,UPANAYANA-041; B=VIVAH-014
Variant group VIVAH_ABHIJIT (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C07 — options: VIVAH-007=VIVAH-007; VIVAH-014=VIVAH-014; VIVAH-015=VIVAH-015
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- P5 VIVAH-014 [EXECUTABLE]: IF abhijit.active ∈ {True} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Drik, About Abhijit Muhurat

### vivah::Garuda Purana::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: kanyapradana
Inputs: nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)

- P8 VIVAH-176 [EXECUTABLE]: IF nakshatra.name ∈ {Mrigashira, Ashvini, Chitra, Pushya, Mula, Hasta} THEN ALLOW — applies when scope.stage ∈ {kanyapradana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Garuda Purana 1,61.12
- Non-resolving evidence (never resolves): VIVAH-177

### vivah::Kathaka Grhyasutra (Laugaksi)::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: marriage
Inputs: ayana (string, enumerated name); nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)

- P6 VIVAH-088 [EXECUTABLE]: IF nakshatra.name ∈ {Rohini, Mrigashira, Dhanishtha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada} THEN REQUIRE — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Kathaka Grhyasutra (Laugaksi) LGS_14,8
- P6 VIVAH-089 [EXECUTABLE]: IF ayana ∈ {Uttarayana} THEN REQUIRE — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Kathaka Grhyasutra (Laugaksi) LGS_14,1

### vivah::Muhurta Ganapati::1885_naval_kishore_scan::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: marriage
Inputs: nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)

- P5 VIVAH-026 [EXECUTABLE]: IF nakshatra.name ∈ {Pushya} THEN FORBID — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 4.23

### vivah::Agni Purana::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: masa.name (string, enumerated name); nakshatra.name (string, enumerated name); tithi.ordinal (integer, count / ordinal (see field name)); vara (string, enumerated name)
Variant group P5-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Yoga-ghatika avoidance values: Agni 127.1–2 vs Garuda 1.59.42–43 vs Narada Purana — options: VIVAH-125=VIVAH-125; VIVAH-151=VIVAH-151; VIVAH-168=VIVAH-168; VIVAH-175=VIVAH-175; VIVAH-177=VIVAH-177

- P5 VIVAH-156 [EXECUTABLE]: IF masa.name ∈ {Chaitra, Pausha} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Agni Purana 121.7ab
- P5 VIVAH-158 [EXECUTABLE]: IF vara ∈ {Tuesday, Sunday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Agni Purana 121.7ab
- P5 VIVAH-159 [EXECUTABLE] switches=include_cross_source_definitions: IF SWITCH[include_cross_source_definitions: ON→ tithi.ordinal ∈ {4, 9, 14} | OFF→ NOT_STATED[rikta: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]] THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Agni Purana 121.7ab — definitions: rikta→DEF-TITHI-RIKTA-BS/DEF-TITHI-RIKTA-BY/DEF-TITHI-RIKTA-JN/DEF-TITHI-RIKTA-MC/DEF-TITHI-RIKTA-MM/DEF-TITHI-RIKTA-NP/DEF-TITHI-RIKTA-TY/DEF-TITHI-RIKTA-VM/DEF-TITHI-RIKTA-VVS [cross_source] (Brhadyatra ch.3 (titiguna), GRETIL Pingree e-text; Brhat Samhita 98.2cd (GRETIL); Jyotirnibandha (Anandashrama 85), Shripati quoted (tithi chapter v.7))
- P8 VIVAH-162 [EXECUTABLE]: IF nakshatra.name ∈ {Rohini, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Mula, Swati, Hasta, Revati} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Agni Purana 121.8ab
- BLOCKED VIVAH-153 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 121.4cd
- BLOCKED VIVAH-154 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 121.5
- BLOCKED VIVAH-155 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 121.6
- BLOCKED VIVAH-157 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chaturmas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 121.7ab
- BLOCKED VIVAH-160 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 121.7cd
- BLOCKED VIVAH-161 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 121.7cd
- BLOCKED VIVAH-163 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 121.8cd
- BLOCKED VIVAH-164 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 121.9
- BLOCKED VIVAH-165 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chaturmas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 154.13ab
- BLOCKED VIVAH-166 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=bhadra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 154.13cd
- BLOCKED VIVAH-167 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 154.14ab
- BLOCKED VIVAH-168 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 154.14cd
- BLOCKED VIVAH-169 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 154.15
- BLOCKED VIVAH-170 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 154.16ab
- BLOCKED VIVAH-171 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 154.16cd–18ab
- BLOCKED VIVAH-174 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 127.17–18
- BLOCKED VIVAH-175 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 127.1–2
- Non-gating (kept, not evaluated): VIVAH-172, VIVAH-173

### vivah::Apastamba Grhyasutra::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: bride_carried_away, bride_gift_cows_taken, kanyapradana, marriage
Inputs: nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)
Variant group P5-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Marriage season/month exclusions: ApGS 1.2.12 vs VGS 3.13 vs BGS 1.1.18–19 (eke) vs NP 1.56.416/422 — options: VIVAH-098=VIVAH-098; VIVAH-102=VIVAH-102; VIVAH-103=VIVAH-103; VIVAH-104=VIVAH-104; VIVAH-114=VIVAH-114; VIVAH-121=VIVAH-121

- P6 VIVAH-100 [EXECUTABLE]: IF ((scope.stage ∈ {bride_gift_cows_taken} AND nakshatra.name ∈ {Magha}) OR (scope.stage ∈ {bride_carried_away} AND nakshatra.name ∈ {PurvaPhalguni, UttaraPhalguni})) THEN REQUIRE — applies when scope.stage ∈ {bride_gift_cows_taken, bride_carried_away} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Apastamba Grhyasutra 1.3.1–2
- P7 VIVAH-101 [EXECUTABLE] grade=she_becomes_dear_but_does_not_come_back_as_stated: IF nakshatra.name ∈ {Swati} THEN QUALIFIED — applies when scope.stage ∈ {kanyapradana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→QUALIFIED (QUALIFIED_MATCHED); FALSE→no verdict from this check; UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Apastamba Grhyasutra 1.3.3,1.3.5
- P8 VIVAH-099 [EXECUTABLE]: IF nakshatra.name ∈ {Ashvini, Bharani, Krittika, Rohini, Mrigashira, Ardra, Punarvasu, Pushya, Ashlesha, Magha, PurvaPhalguni, UttaraPhalguni, Hasta, Chitra, Swati, Vishakha, Anuradha, Jyeshtha, Mula, PurvaAshadha, UttaraAshadha, Shravana, Dhanishtha, Shatabhisha, PurvaBhadrapada, UttaraBhadrapada, Revati} THEN ALLOW — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Apastamba Grhyasutra 1.2.13
- BLOCKED VIVAH-098 NON_EXECUTABLE/RITU_MONTH_MAPPING_NOT_STATED factor=ritu — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Apastamba Grhyasutra 1.2.12

### vivah::Baudhayana Grhyasutra::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: marriage
Inputs: masa.name (string, enumerated name); nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)
Variant group P5-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Marriage season/month exclusions: ApGS 1.2.12 vs VGS 3.13 vs BGS 1.1.18–19 (eke) vs NP 1.56.416/422 — options: VIVAH-098=VIVAH-098; VIVAH-102=VIVAH-102; VIVAH-103=VIVAH-103; VIVAH-104=VIVAH-104; VIVAH-114=VIVAH-114; VIVAH-121=VIVAH-121
Exception/cancellation P5-EDGE-011: mode ATTRIBUTED_ALTERNATIVE_VARIANT, executable True (SAME_SOURCE), guard —, targets VIVAH-103; relation "attributed_alternative_no_winner"; limits "Both retained."

- P6 VIVAH-105 [EXECUTABLE]: IF nakshatra.name ∈ {Rohini, Mrigashira, UttaraPhalguni, Swati} THEN REQUIRE — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Baudhayana Grhyasutra 1.1.20
- P8 VIVAH-103 [EXECUTABLE]: IF masa.name ∈ {Chaitra, Vaishakha, Jyeshtha, Ashadha, Shravana, Bhadrapada, Ashvina, Kartika, Margashirsha, Pausha, Magha, Phalguna} THEN ALLOW — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Baudhayana Grhyasutra 1.1.18
- BLOCKED VIVAH-104 NON_EXECUTABLE/RITU_MONTH_MAPPING_NOT_STATED factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Baudhayana Grhyasutra 1.1.19
- Non-gating (kept, not evaluated): VIVAH-106

### vivah::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: abhijit.active (boolean, none); nakshatra.name (string, enumerated name); tithi.is_amavasya (boolean, none); tithi.ordinal (integer, count / ordinal (see field name)); vara (string, enumerated name)
Variant group VIVAH_ABHIJIT (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C07 — options: VIVAH-007=VIVAH-007; VIVAH-014=VIVAH-014; VIVAH-015=VIVAH-015
Variant group VIVAH_TITHI (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C18 — options: VIVAH-002=VIVAH-002; VIVAH-011=VIVAH-011-C01,VIVAH-011-C02,VIVAH-011-C03,VIVAH-011-C04
Exception/cancellation P4-EDGE-009: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "limited_exception"; limits "No cross-source precedence established."
Exception/cancellation P4-EDGE-010: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "limited_exception"; limits "No cross-source precedence established."
Exception/cancellation P4-EDGE-011: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "limited_exception"; limits "No cross-source precedence established."
Exception/cancellation P4-EDGE-012: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "named_defect_group_cancellation"; limits "No cross-source precedence established."
Exception/cancellation P4-EDGE-013: mode None, executable False (CROSS_SOURCE_NOT_APPLIED), guard —, targets —; relation "specific_over_general"; limits "Original root/commentary and cross-source conflicts retained unresolved; this is the commentator’s stated local hierarchy."

- P5 VIVAH-002 [EXECUTABLE]: IF (tithi.ordinal ∈ {4, 9, 14} OR tithi.is_amavasya ∈ {True}) THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 6.55
- P5 VIVAH-007 [EXECUTABLE]: IF (vara ∈ {Wednesday} AND abhijit.active ∈ {True}) THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 6.52–55
- P8 VIVAH-001-P3C01 [PARTIAL]: IF nakshatra.name ∈ {Mrigashira, Hasta, Mula, Anuradha, Magha, Rohini, Revati, Swati} THEN RECOMMEND — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 6.55–58
- BLOCKED VIVAH-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 6.55–58
- BLOCKED VIVAH-003-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 6.67,86–88
- BLOCKED VIVAH-003-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 6.67,86–88
- BLOCKED VIVAH-003-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 6.67,86–88
- BLOCKED VIVAH-003-C04-P4C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 6.67,86–88
- BLOCKED VIVAH-003-C04-P4C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 6.67,86–88
- BLOCKED VIVAH-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 6.43–51,56–71,81–88,108–110
- BLOCKED VIVAH-005 NON_EXECUTABLE/TABLE_NOT_EXTRACTED factor=varjyam — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 6.49–51
- BLOCKED VIVAH-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 6.68,88–91
- BLOCKED VIVAH-008-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 6.63,69
- BLOCKED VIVAH-008-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 6.63,69
- BLOCKED VIVAH-008-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 6.63,69
- BLOCKED VIVAH-008-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 6.63,69
- BLOCKED VIVAH-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani 6.88
- BLOCKED VIVAH-037 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani 6.88
- BLOCKED VIVAH-038 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani 6.88
- BLOCKED VIVAH-039 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani 6.68
- BLOCKED VIVAH-040 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani 6.89
- BLOCKED VIVAH-041 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani 6.90–91
- Non-resolving evidence (never resolves): VIVAH-009

### vivah::Muhurta Martanda (Narayana)::single::commentary — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: marriage
Inputs: circumstance.cow_gift_performed (boolean, none); circumstance.death_in_either_family_after_vagdana (boolean, none); circumstance.famine_realm_collapse_or_parental_danger (boolean, none); circumstance.shanti_performed (boolean, none); circumstance.vagdana_redone (boolean, none); girl.is_praudha (boolean, none); scope.stage (string, enumerated name)
Variant group P7-C09 (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Marriage after a death following vagdana: Bhrigu (not to be performed) vs Jyotishprakasha (within a month after shanti; vagdana redone) vs Jyotihsagara (no waiting in famine etc. for a grown girl) — MM commentary: JP applies to a grown girl (praudha), even on the death of the parents (पित्रोर्मरणेपि) — options: SAGAI_VAGDANA-047=SAGAI_VAGDANA-047; SAGAI_VAGDANA-048=SAGAI_VAGDANA-048; VIVAH-186=VIVAH-186; VIVAH-187=VIVAH-187; VIVAH-189=VIVAH-189; EDGE:P7-EDGE-001=SAGAI_VAGDANA-047,SAGAI_VAGDANA-048,VIVAH-186,VIVAH-187,VIVAH-189
Exception/cancellation P7-EDGE-001: mode RESTRICT, executable False (SAME_SOURCE), guard ((circumstance.death_in_either_family_after_vagdana ∈ {True} AND NOT_STATED[मासमंतरात्: "within a month" (masam antarat): anchor and endpoint of the month interval are not defined in the text; never guessed] AND circumstance.shanti_performed ∈ {True} AND circumstance.cow_gift_performed ∈ {True} AND circumstance.vagdana_redone ∈ {True}) AND girl.is_praudha ∈ {True}), targets VIVAH-186; relation "commentary_restriction_source_local"; limits "Martandavallabha on 4.51: "इत्येतत्" (this) refers back to the Jyotishprakasha allowance (VIVAH-187), which is said to apply to a grown girl, even on the death of the parents. Where the guard holds, the VIVAH-187 allowance (with all its conditions) displaces the Bhrigu prohibition (VIVAH-186); otherwise VIVAH-186 stands. The text has no "only" and names both parents (gloss "मातापित्रोः"). Source-local only."

- P5 VIVAH-186 [EXECUTABLE]: IF circumstance.death_in_either_family_after_vagdana ∈ {True} THEN FORBID — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Martanda (Narayana) 4.51 comm. (p.142, n159)
- P8 VIVAH-187 [PARTIAL]: IF (circumstance.death_in_either_family_after_vagdana ∈ {True} AND NOT_STATED[मासमंतरात्: "within a month" (masam antarat): anchor and endpoint of the month interval are not defined in the text; never guessed] AND circumstance.shanti_performed ∈ {True} AND circumstance.cow_gift_performed ∈ {True} AND circumstance.vagdana_redone ∈ {True}) THEN ALLOW — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Martanda (Narayana) 4.51 comm. (p.144, n161)
- P8 VIVAH-189 [EXECUTABLE]: IF (girl.is_praudha ∈ {True} AND circumstance.famine_realm_collapse_or_parental_danger ∈ {True}) THEN ALLOW — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Martanda (Narayana) 4.51 comm. (p.144, n161)
- Non-gating (kept, not evaluated): VIVAH-188

### vivah::Muhurtha (B.V.Raman)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: masa.name (string, enumerated name); paksha (string, enumerated name); source.authority_branch (string, enumerated name); sun.sign (string, enumerated name); tithi.is_amavasya (boolean, none); tithi.ordinal (integer, count / ordinal (see field name)); vara (string, enumerated name); yoga.name (string, enumerated name); yoga.namespace (string, enumerated name)
Variant group P2-C03 (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P2-C03 — options: RAMAN_PRINTED_DHRUVA=VIVAH-013; MC_GENERAL_YOGA_NOT_IDENTICAL_SCOPE=
Variant group P4-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nirnayasindhu solar-month framing versus Raman lunar-month framing — options: VIVAH-048=VIVAH-048; VIVAH-045=VIVAH-045
Variant group VIVAH_TITHI (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C18 — options: VIVAH-002=VIVAH-002; VIVAH-011=VIVAH-011-C01,VIVAH-011-C02,VIVAH-011-C03,VIVAH-011-C04
Exception/cancellation P4-EDGE-014: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "authority_qualified_exception"; limits "No compulsory adoption over the main authority. Does not cancel every dosha in that month."
Exception/cancellation P4-EDGE-015: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "authority_qualified_exception"; limits "No compulsory adoption over the main authority. Does not cancel every dosha in that month."
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- P5 VIVAH-011-C01 [EXECUTABLE]: IF (paksha ∈ {Krishna} AND (tithi.ordinal ∈ {11, 12, 13, 14} OR tithi.is_amavasya ∈ {True})) THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- P5 VIVAH-011-C02 [EXECUTABLE]: IF tithi.ordinal ∈ {4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- P5 VIVAH-011-C03 [EXECUTABLE]: IF tithi.ordinal ∈ {8, 12, 6} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- P5 VIVAH-012-C03 [EXECUTABLE]: IF vara ∈ {Tuesday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- P5 VIVAH-013 [EXECUTABLE]: IF yoga.name ∈ {Vyatipata, Dhruva, Mrityu, Ganda, Vajra, Shula, Vishkambha, Atiganda, Vyaghata, Parigha} THEN FORBID — applies when yoga.namespace ∈ {Raman_printed_marriage_yoga_list} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman, Muhurtha, 1948 first-edition witness, IX p.102
- P7 VIVAH-012-C02 [EXECUTABLE] grade=ordinary_as_stated: IF vara ∈ {Sunday, Saturday} THEN QUALIFIED — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→QUALIFIED (QUALIFIED_MATCHED); FALSE→no verdict from this check; UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- P8 VIVAH-010-P3C02 [EXECUTABLE]: IF (masa.name ∈ {Pausha} AND sun.sign ∈ {Capricorn}) THEN ALLOW — applies when source.authority_branch ∈ {Raman_some_Pausha_authorities} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102
- P8 VIVAH-010-P3C03 [EXECUTABLE]: IF (masa.name ∈ {Chaitra} AND sun.sign ∈ {Aries}) THEN ALLOW — applies when source.authority_branch ∈ {Raman_some_Chaitra_authorities} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102
- P8 VIVAH-011-C04 [EXECUTABLE]: IF (paksha ∈ {Shukla} AND tithi.ordinal ∈ {2, 3, 5, 7, 10, 11, 13}) THEN RECOMMEND — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- P8 VIVAH-012-C01 [EXECUTABLE]: IF vara ∈ {Monday, Wednesday, Thursday, Friday} THEN RECOMMEND — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- BLOCKED VIVAH-010-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102
- BLOCKED VIVAH-010-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102
- BLOCKED VIVAH-010-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102
- BLOCKED VIVAH-045 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurtha (B.V.Raman) IX printed101/PDF94
- Non-resolving evidence (never resolves): VIVAH-023, VIVAH-024, VIVAH-025

### vivah::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: ayana (string, enumerated name); tithi.ordinal (integer, count / ordinal (see field name))
Variant group P5-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Yoga-ghatika avoidance values: Agni 127.1–2 vs Garuda 1.59.42–43 vs Narada Purana — options: VIVAH-125=VIVAH-125; VIVAH-151=VIVAH-151; VIVAH-168=VIVAH-168; VIVAH-175=VIVAH-175; VIVAH-177=VIVAH-177
Variant group P5-C03 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Pushya for marriage: NP 1.56.200–201 excludes; MBh 1.190.5 narrates Draupadi's marriage with Moon in Pushya (narrative, not rule) — options: VIVAH-127=VIVAH-127; VIVAH-182=VIVAH-182
Variant group P5-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Marriage season/month exclusions: ApGS 1.2.12 vs VGS 3.13 vs BGS 1.1.18–19 (eke) vs NP 1.56.416/422 — options: VIVAH-098=VIVAH-098; VIVAH-102=VIVAH-102; VIVAH-103=VIVAH-103; VIVAH-104=VIVAH-104; VIVAH-114=VIVAH-114; VIVAH-121=VIVAH-121
Exception/cancellation P5-EDGE-012: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "activity_specific_exclusion"; limits "NP-local; does not alter other sources' marriage star lists."
Exception/cancellation P5-EDGE-017: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "dosha_cancellation_scope_unresolved"; limits "Scope of "doṣa-nicaya" (all vs minor doshas 478–481) UNRESOLVED; do not auto-apply."

- P5 VIVAH-124 [EXECUTABLE]: IF tithi.ordinal ∈ {8, 4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.425 — definitions: rikta→DEF-TITHI-RIKTA-NP [same_text] (Narada Purana 1.56.136 (GRETIL))
- P6 VIVAH-112 [EXECUTABLE]: IF ayana ∈ {Uttarayana} THEN REQUIRE — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.125–126
- BLOCKED VIVAH-113 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.415
- BLOCKED VIVAH-114 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.416
- BLOCKED VIVAH-115 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chaturmas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.420
- BLOCKED VIVAH-116 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.417
- BLOCKED VIVAH-117 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.418
- BLOCKED VIVAH-118 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.418
- BLOCKED VIVAH-119 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.419
- BLOCKED VIVAH-120 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.421
- BLOCKED VIVAH-121 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.422
- BLOCKED VIVAH-122 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.423–424
- BLOCKED VIVAH-123 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.425
- BLOCKED VIVAH-125 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.425
- BLOCKED VIVAH-126 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.426
- BLOCKED VIVAH-127 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.200–201
- BLOCKED VIVAH-128 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.427
- BLOCKED VIVAH-129 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.429–432
- BLOCKED VIVAH-130 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.440
- BLOCKED VIVAH-131 NON_EXECUTABLE/TABLE_NOT_EXTRACTED factor=dur_muhurta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.438
- BLOCKED VIVAH-132 NON_EXECUTABLE/TABLE_NOT_EXTRACTED factor=dur_muhurta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.469
- BLOCKED VIVAH-133 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.443–444
- BLOCKED VIVAH-134 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.445–446
- BLOCKED VIVAH-135 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ganda_moola — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.447–449
- BLOCKED VIVAH-136 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.450–451
- BLOCKED VIVAH-137 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.452–453
- BLOCKED VIVAH-138 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.454–455
- BLOCKED VIVAH-139 NON_EXECUTABLE/TABLE_NOT_EXTRACTED factor=varjyam — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.468
- BLOCKED VIVAH-140 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.472
- BLOCKED VIVAH-141 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.482
- BLOCKED VIVAH-142 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.486–489
- BLOCKED VIVAH-143 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.490
- BLOCKED VIVAH-144 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.510–511
- BLOCKED VIVAH-145 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.512–513
- Non-gating (kept, not evaluated): VIVAH-146, VIVAH-147, VIVAH-148
- Non-resolving evidence (never resolves): VIVAH-149, VIVAH-150, VIVAH-151

### vivah::Narada Samhita (Jyotisha)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: abhijit.active (boolean, none); godhuli.active (boolean, none); nakshatra.name (string, enumerated name); named_window.source_profile (string, enumerated name)
Variant group P3-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P3-C01 — options: A=VIVAH-032,UPANAYANA-041; B=VIVAH-014
Variant group VIVAH_ABHIJIT (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C07 — options: VIVAH-007=VIVAH-007; VIVAH-014=VIVAH-014; VIVAH-015=VIVAH-015
Variant group VIVAH_GODHULI (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C16 — options: VIVAH-009=VIVAH-009; VIVAH-015=VIVAH-015

- P8 VIVAH-032 [EXECUTABLE]: IF (abhijit.active ∈ {True} OR godhuli.active ∈ {True}) THEN RECOMMEND — applies when named_window.source_profile ∈ {Narada1906_29_144} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Samhita (Jyotisha) 29.144; printed181/PDF191
- P8 VIVAH-035 [EXECUTABLE]: IF nakshatra.name ∈ {Revati} THEN RECOMMEND — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Samhita (Jyotisha) 6.25; printed72/PDF82
- BLOCKED VIVAH-015 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=abhijit — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Naradasamhita blog witness 27.144–148
- BLOCKED VIVAH-033 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 29.145; printed181/PDF191
- BLOCKED VIVAH-034 NON_EXECUTABLE/QUANTITY_NOT_STATED factor=abhijit — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 29.146–147; printed181/PDF191

### vivah::Nirnayasindhu::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: ayana (string, enumerated name); ritu (string, enumerated name); source.authority_branch (string, enumerated name)
Variant group P4-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Nirnayasindhu solar-month framing versus Raman lunar-month framing — options: VIVAH-048=VIVAH-048; VIVAH-045=VIVAH-045
Exception/cancellation P4-EDGE-016: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "authority_hierarchy_in_nibandha"; limits "No cross-source precedence established."

- P5 VIVAH-030 [EXECUTABLE]: IF ritu ∈ {Vasanta} THEN FORBID — applies when source.authority_branch ∈ {Nirnayasindhu_quoted_Mandavya_disciples} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Nirnayasindhu III, same section, Mandavya quotation
- P6 VIVAH-029 [EXECUTABLE]: IF ayana ∈ {Uttarayana} THEN REQUIRE — applies when source.authority_branch ∈ {Nirnayasindhu_quoted_Raibhya} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Nirnayasindhu III, same section, Raibhya quotation
- BLOCKED VIVAH-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III, Vivaha-masa-nirnaya, Kaladarsha quotation
- BLOCKED VIVAH-028 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III, same section, Vatsya quotation
- BLOCKED VIVAH-031 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III, same section, Narada quotation
- BLOCKED VIVAH-046 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III Vivaha-masa-nirnaya, Grhyasutra/Jyotisha reconciliation
- BLOCKED VIVAH-047 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III Vivaha-masa-nirnaya, sarvakalameke interpretation
- BLOCKED VIVAH-048 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III Vivaha-masa-nirnaya concluding Sanskrit parenthesis

### vivah::Paraskara Grhyasutra (with Parisista)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: marriage
Inputs: nakshatra.name (string, enumerated name); paksha (string, enumerated name); scope.stage (string, enumerated name)

- P6 VIVAH-090 [EXECUTABLE]: IF nakshatra.name ∈ {Swati, Mrigashira, Rohini} THEN REQUIRE — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Paraskara Grhyasutra (with Parisista) 1.4.7
- P6 VIVAH-092 [EXECUTABLE]: IF paksha ∈ {Shukla} THEN REQUIRE — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Paraskara Grhyasutra (with Parisista) 1.4.5
- BLOCKED VIVAH-091 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Paraskara Grhyasutra (with Parisista) 1.4.5

### vivah::Sankhayana Grhyasutra::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: marriage
Inputs: paksha (string, enumerated name); scope.stage (string, enumerated name)

- P6 VIVAH-094 [EXECUTABLE]: IF paksha ∈ {Shukla} THEN REQUIRE — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Sankhayana Grhyasutra ŚGS_1.5.5
- BLOCKED VIVAH-093 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Sankhayana Grhyasutra ŚGS_1.5.5
- BLOCKED VIVAH-111 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Sankhayana Grhyasutra ŚGS_1.1.7
- Non-resolving evidence (never resolves): VIVAH-021

### vivah::Varaha Grhyasutra::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: marriage
Inputs: nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)
Variant group P5-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Marriage season/month exclusions: ApGS 1.2.12 vs VGS 3.13 vs BGS 1.1.18–19 (eke) vs NP 1.56.416/422 — options: VIVAH-098=VIVAH-098; VIVAH-102=VIVAH-102; VIVAH-103=VIVAH-103; VIVAH-104=VIVAH-104; VIVAH-114=VIVAH-114; VIVAH-121=VIVAH-121

- P6 VIVAH-087 [EXECUTABLE]: IF nakshatra.name ∈ {Mrigashira, Dhanishtha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada} THEN REQUIRE — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED-candidate (REQUIREMENT_MET); FALSE→FORBIDDEN (REQUIREMENT_UNMET); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Varaha Grhyasutra VGrs_10.4
- BLOCKED VIVAH-102 NON_EXECUTABLE/RITU_MONTH_MAPPING_NOT_STATED factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Varaha Grhyasutra VGrs_3.13

### vivah::Vivahapatala (Varahamihira)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: ayana (string, enumerated name)
Exception/cancellation P5-EDGE-001: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "named_factor_check_waiver"; limits "Only VP-scoped nakshatra/tithi/karana/lagna/yoga considerations named in VP_83; other VP prohibitions (chaturmas, ayana, month) not named."
Exception/cancellation P5-EDGE-002: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "benefic_placement_cancellation"; limits "VP-internal; targets inauspicious placements; blanket extension to other factor classes UNSTATED."
Exception/cancellation P5-EDGE-003: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "moon_placement_exception"; limits "Moon placement only."
Exception/cancellation P5-EDGE-004: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "custom_precedence_source_local"; limits "VP states custom first, but does not itself supply the custom; no automatic regional default."

- P5 VIVAH-071 [EXECUTABLE]: IF ayana ∈ {Dakshinayana} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Vivahapatala (Varahamihira) VP_74
- BLOCKED VIVAH-049 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_16
- BLOCKED VIVAH-050 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_16
- BLOCKED VIVAH-051 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_17
- BLOCKED VIVAH-052 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_17
- BLOCKED VIVAH-053 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_17
- BLOCKED VIVAH-054 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_18
- BLOCKED VIVAH-055 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_19
- BLOCKED VIVAH-056 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_20
- BLOCKED VIVAH-057 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_21
- BLOCKED VIVAH-058 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_21
- BLOCKED VIVAH-059 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=karana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_22
- BLOCKED VIVAH-060 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_22
- BLOCKED VIVAH-061 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_23
- BLOCKED VIVAH-062 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_24
- BLOCKED VIVAH-063 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_39
- BLOCKED VIVAH-064 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_40
- BLOCKED VIVAH-065 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_41
- BLOCKED VIVAH-066 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_44
- BLOCKED VIVAH-067 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_47
- BLOCKED VIVAH-068 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_72
- BLOCKED VIVAH-069 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_73
- BLOCKED VIVAH-070 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chaturmas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_74
- BLOCKED VIVAH-072 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_75
- BLOCKED VIVAH-073 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_76
- BLOCKED VIVAH-074 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_78
- BLOCKED VIVAH-075 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_79
- BLOCKED VIVAH-076 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_80
- BLOCKED VIVAH-077 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=karana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_81
- BLOCKED VIVAH-078 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_82
- BLOCKED VIVAH-079 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_83
- BLOCKED VIVAH-080 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_84
- BLOCKED VIVAH-081 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_87
- BLOCKED VIVAH-082 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_88
- BLOCKED VIVAH-083 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_89
- BLOCKED VIVAH-084 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vivahapatala (Varahamihira) VP_8
- Non-gating (kept, not evaluated): VIVAH-085

### vivah::Asvalayana Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P2-C06 (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P2-C06 — options: ASVALAYANA_TIMED=VIVAH-016,VIVAH-017,VIVAH-018; SOME_ALL_TIMES=VIVAH-019

- BLOCKED VIVAH-019 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Asvalayana Grhyasutra1.4.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- BLOCKED VIVAH-020 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Asvalayana Grhyasutra1.7.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- Non-resolving evidence (never resolves): VIVAH-016, VIVAH-017, VIVAH-018

### vivah::Gobhila Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED VIVAH-096 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Gobhila Grhyasutra 2.1.1
- Non-resolving evidence (never resolves): VIVAH-097

### vivah::Kausitaki Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED VIVAH-095 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kausitaki Grhyasutra 1.1.8

### vivah::Manava Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED VIVAH-086 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Manava Grhyasutra ManGS_1,7.5

### vivah::Muhurta Chintamani with Piyushadhara and Pitambara::single::commentary — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P4-C06 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Godhuli general exemption versus specific restrictions remains a source-profile issue — options: VIVAH-009=VIVAH-009; VIVAH-042=VIVAH-042; VIVAH-043=VIVAH-043; VIVAH-044=VIVAH-044

- BLOCKED VIVAH-042 NON_EXECUTABLE/SCOPE_NOTE_META factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani with Piyushadhara and Pitambara 6.102 commentary printed418–419/PDF472–473
- BLOCKED VIVAH-043 NON_EXECUTABLE/SUBJECT_NOT_STATED factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani with Piyushadhara and Pitambara Pitambara on6.102 printed419/PDF473
- BLOCKED VIVAH-044 NON_EXECUTABLE/QUANTITY_NOT_STATED factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani with Piyushadhara and Pitambara Pitambara on6.102 printed419/PDF473

### vivah::Atharvaveda Samhita (Saunaka)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): VIVAH-179

### vivah::Baudhayana Grhyasesasutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): VIVAH-109, VIVAH-110

### vivah::Kumarasambhava (Kalidasa)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): VIVAH-183, VIVAH-184

### vivah::Mahabharata::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): VIVAH-182

### vivah::Muhurta Prakasha (Chaturthi Lal, with Bhashatika)::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): VIVAH-185

### vivah::Rgveda Samhita::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): VIVAH-178

### vivah::Valmiki Ramayana::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): VIVAH-180, VIVAH-181

### vivah::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): VIVAH-022

## travel (PRIORITY)

- Inputs used by executable checks: candidate.civil_date, lagna.sign, nakshatra.name, navamsha.sign, paksha, panchaka.namespace, panchaka.remainder, remedy.weekday_food_taken, scope.actor, scope.stage, tithi.is_amavasya, tithi.is_purnima, tithi.ordinal, travel.direction, travel.is_necessary, travel.is_same_day_town_to_town, travel.is_same_day_village_to_village, travel.months_since_previous_departure, travel.previous_departure_civil_date, travel.return_entry_civil_date, travel.years_since_previous_departure, vara
- Complete profiles (default switches): travel::Muhurtha (B.V.Raman)::single::root, travel::Narada Samhita (Jyotisha)::single::root, travel::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root
- Factor status: NOT_STATED_IN_TEXTS: age, calendar_recording, chaturmas, deity, eclipses, pitru_paksha, procedure, ritual_direction, ritual_location, sequence | STATED: abhijit, adhika_masa, apavada, ayana, bhadra, chandra_bala, chandra_vasa, disha_shool, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, panchaka, regional, ritu, scope, tara_bala, time_of_day, tithi, vara, yoga | TEXT_TIED_RETAINED: gulika | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### travel::Muhurtha (B.V.Raman)::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Inputs: panchaka.namespace (string, enumerated name); panchaka.remainder (integer, count / ordinal (see field name))
Exception/cancellation EX-RAMAN-SHORT-TRAVEL-PANCHAKA: mode CANCEL, executable True (SAME_SOURCE), guard TRAVEL-014, targets TRAVEL-012; relation "None"; limits "None"
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- P5 TRAVEL-012 [EXECUTABLE]: IF panchaka.remainder ∈ {6} THEN FORBID — applies when panchaka.namespace ∈ {Raman_arithmetic_mod9} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman MuhurthaIII printed21/PDF26
- Non-resolving evidence (never resolves): TRAVEL-013, TRAVEL-014

### travel::Narada Samhita (Jyotisha)::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: departure
Inputs: nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)

- P8 TRAVEL-016 [EXECUTABLE]: IF nakshatra.name ∈ {Punarvasu} THEN ALLOW — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Samhita (Jyotisha) 6.9
- P8 TRAVEL-017 [EXECUTABLE]: IF nakshatra.name ∈ {Revati} THEN ALLOW — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Samhita (Jyotisha) 6.25; printed72/PDF82

### travel::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Stages: departure
Inputs: candidate.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); scope.stage (string, enumerated name); travel.return_entry_civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian))

- P5 TRAVEL-094 [EXECUTABLE]: IF travel.day_ordinal_from_return_entry ∈ {9} THEN FORBID — applies when scope.stage ∈ {departure} — endpoints: DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 12.24 — day count: event return_entry (travel.return_entry_civil_date → candidate.civil_date), origin NOT_STATED → DUAL_READING A/B, "counting origin not stated in text", no default; diverging elapsed [8, 9]
- Non-resolving evidence (never resolves): TRAVEL-011

### travel::Agni Purana::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: departure
Inputs: nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)

- P8 TRAVEL-083 [EXECUTABLE]: IF nakshatra.name ∈ {Ashvini, Revati, Swati, Dhanishtha, Shatabhisha} THEN RECOMMEND — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Agni Purana 126.14ab
- BLOCKED TRAVEL-081 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=yoga — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 127.2cd
- BLOCKED TRAVEL-082 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 127.17–18
- BLOCKED TRAVEL-084 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 121.43

### travel::Brhadyatra (Varahamihira)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: lagna.sign (string, enumerated name); navamsha.sign (string, enumerated name)
Exception/cancellation P5-EDGE-005: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "limited_exception_with_explicit_non_cancellation"; limits "Danda only; shula remains excluded."
Exception/cancellation P5-EDGE-006: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "day_night_substitution"; limits "BY-local; does not cancel other factors."
Exception/cancellation P5-EDGE-007: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "weekday_result_inversion"; limits "Weekday results only."
Exception/cancellation P5-EDGE-008: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "moon_strength_exception"; limits "Moon-strength only."

- P5 TRAVEL-047 [EXECUTABLE]: IF (lagna.sign ∈ {Pisces, Taurus, Scorpio, Cancer} OR navamsha.sign ∈ {Pisces}) THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Brhadyatra (Varahamihira) BY_8.5; 8.19
- BLOCKED TRAVEL-029 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_3.1
- BLOCKED TRAVEL-030 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_3.2
- BLOCKED TRAVEL-031 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_3.3
- BLOCKED TRAVEL-032 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=disha_shool — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_4.1
- BLOCKED TRAVEL-033 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_4.2
- BLOCKED TRAVEL-034 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=disha_shool — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_4.3
- BLOCKED TRAVEL-035 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_4.5
- BLOCKED TRAVEL-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_4.6
- BLOCKED TRAVEL-037 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_4.9
- BLOCKED TRAVEL-038 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_4.30
- BLOCKED TRAVEL-039 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_5.1–5.4
- BLOCKED TRAVEL-040 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_5.4
- BLOCKED TRAVEL-041 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=karana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_6.1
- BLOCKED TRAVEL-042 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=abhijit — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_6.7
- BLOCKED TRAVEL-043 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_7.1–7.3
- BLOCKED TRAVEL-044 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_7.4
- BLOCKED TRAVEL-045 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_7.9
- BLOCKED TRAVEL-046 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_8.3
- BLOCKED TRAVEL-048 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_12.1
- BLOCKED TRAVEL-049 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=adhika_masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_12.2
- BLOCKED TRAVEL-050 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_12.2
- BLOCKED TRAVEL-051 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ritu — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_12.2
- BLOCKED TRAVEL-052 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_29.3–29.4
- BLOCKED TRAVEL-054 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_33.2
- BLOCKED TRAVEL-055 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Brhadyatra (Varahamihira) BY_2.1–2.3
- Non-gating (kept, not evaluated): TRAVEL-053

### travel::Garuda Purana::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: departure
Inputs: nakshatra.name (string, enumerated name); scope.stage (string, enumerated name)

- P8 TRAVEL-085 [EXECUTABLE]: IF nakshatra.name ∈ {Mrigashira, Ashvini, Chitra, Pushya, Mula, Hasta} THEN ALLOW — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Garuda Purana 1,61.12
- BLOCKED TRAVEL-086 NON_EXECUTABLE/CYCLE_NOT_STATED factor=disha_shool — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Garuda Purana 1,61.10–11
- BLOCKED TRAVEL-087 NON_EXECUTABLE/SUBJECT_SCOPE_INTERP factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Garuda Purana 1,61.6–9
- Non-resolving evidence (never resolves): TRAVEL-088

### travel::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: departure
Inputs: nakshatra.name (string, enumerated name); paksha (string, enumerated name); scope.actor (string, enumerated name); scope.stage (string, enumerated name); tithi.is_amavasya (boolean, none); tithi.is_purnima (boolean, none); tithi.ordinal (integer, count / ordinal (see field name)); travel.direction (string, enumerated name); travel.is_same_day_town_to_town (boolean, none); travel.named_departure_period (string, enumerated name); vara (string, enumerated name)
Variant group TRAVEL_DEPARTURE (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): G18 — options: GARGA=TRAVEL-007-P3C01,TRAVEL-007-P3C02,TRAVEL-007-P3C03,TRAVEL-007-P3C04; BHRGU=TRAVEL-007-P3C01,TRAVEL-007-P3C02,TRAVEL-007-P3C03,TRAVEL-007-P3C04; BHARADVAJA=TRAVEL-007-P3C01,TRAVEL-007-P3C02,TRAVEL-007-P3C03,TRAVEL-007-P3C04; VASISHTHA=TRAVEL-007-P3C01,TRAVEL-007-P3C02,TRAVEL-007-P3C03,TRAVEL-007-P3C04
Exception/cancellation P4-EDGE-017: mode NON_CANCELLATION_ASSERTION, executable True (SAME_SOURCE), guard —, targets TRAVEL-004-P3C02; relation "explicit_non_cancellation_guard"; limits "No cross-source precedence established."
Exception/cancellation P4-EDGE-018: mode NON_CANCELLATION_ASSERTION, executable True (SAME_SOURCE), guard —, targets TRAVEL-004-P3C02; relation "explicit_non_cancellation_guard"; limits "No cross-source precedence established."
Exception/cancellation P4-EDGE-019: mode NON_CANCELLATION_ASSERTION, executable True (SAME_SOURCE), guard —, targets TRAVEL-004-P3C02; relation "explicit_non_cancellation_guard"; limits "No cross-source precedence established."
Exception/cancellation P4-EDGE-020: mode NON_CANCELLATION_ASSERTION, executable True (SAME_SOURCE), guard —, targets TRAVEL-004-P3C02; relation "explicit_non_cancellation_guard"; limits "No cross-source precedence established."
Exception/cancellation P4-EDGE-021: mode CANCEL, executable True (SAME_SOURCE), guard TRAVEL-019, targets TRAVEL-003-C01, TRAVEL-003-C02, TRAVEL-003-C03, TRAVEL-003-C04; relation "named_factor_check_waiver"; limits "No cross-source precedence established."
Exception/cancellation P4-EDGE-022: mode CANCEL, executable True (SAME_SOURCE), guard TRAVEL-019, targets TRAVEL-001, TRAVEL-002; relation "entry_time_over_departure_time"; limits "No cross-source precedence established."

- P4 TRAVEL-019 [EXECUTABLE]: IF (scope.actor ∈ {king} AND travel.is_same_day_town_to_town ∈ {True}) THEN CANCEL_GUARD — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→targets CANCELLED (PROHIBITION_CANCELLED_IN_SOURCE); FALSE→targets stand; UNKNOWN→targets UNKNOWN (GUARD_UNKNOWN) — cite: Muhurta Chintamani 11.80–81
- P5 TRAVEL-002 [EXECUTABLE]: IF (tithi.ordinal ∈ {6, 12, 8, 4, 9, 14} OR (paksha ∈ {Shukla} AND tithi.ordinal ∈ {1}) OR tithi.is_purnima ∈ {True} OR tithi.is_amavasya ∈ {True}) THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 11.9
- P5 TRAVEL-003-C01 [EXECUTABLE]: IF (vara ∈ {Monday, Saturday} OR nakshatra.name ∈ {Jyeshtha}) THEN FORBID — applies when travel.direction ∈ {east} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 11.10
- P5 TRAVEL-003-C02 [EXECUTABLE]: IF (vara ∈ {Thursday} OR nakshatra.name ∈ {PurvaBhadrapada}) THEN FORBID — applies when travel.direction ∈ {south} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 11.10
- P5 TRAVEL-003-C03 [EXECUTABLE]: IF (vara ∈ {Sunday, Friday} OR nakshatra.name ∈ {Rohini}) THEN FORBID — applies when travel.direction ∈ {west} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 11.10
- P5 TRAVEL-003-C04 [EXECUTABLE]: IF (vara ∈ {Tuesday, Wednesday} OR nakshatra.name ∈ {UttaraPhalguni}) THEN FORBID — applies when travel.direction ∈ {north} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 11.10
- P5 TRAVEL-005-P3C01 [PARTIAL]: IF travel.direction ∈ {east} THEN FORBID — applies when travel.named_departure_period ∈ {dawn} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 11.54
- P5 TRAVEL-005-P3C02 [PARTIAL]: IF travel.direction ∈ {west} THEN FORBID — applies when travel.named_departure_period ∈ {godhuli} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 11.54
- P5 TRAVEL-005-P3C03 [PARTIAL]: IF travel.direction ∈ {north} THEN FORBID — applies when travel.named_departure_period ∈ {midnight} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 11.54
- P5 TRAVEL-005-P3C04 [PARTIAL]: IF travel.direction ∈ {south} THEN FORBID — applies when travel.named_departure_period ∈ {abhijit} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 11.54
- P8 TRAVEL-001 [EXECUTABLE]: IF nakshatra.name ∈ {Ashvini, Punarvasu, Anuradha, Mrigashira, Pushya, Revati, Hasta, Shravana, Dhanishtha} THEN RECOMMEND — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 11.9
- P8 TRAVEL-004-P3C01 [EXECUTABLE]: IF nakshatra.name ∈ {Anuradha, Hasta, Pushya, Ashvini} THEN RECOMMEND — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 11.37–38
- BLOCKED TRAVEL-004-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 11.37–38
- BLOCKED TRAVEL-006-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 11.56
- BLOCKED TRAVEL-006-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 11.56
- BLOCKED TRAVEL-006-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 11.56
- BLOCKED TRAVEL-006-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 11.56
- BLOCKED TRAVEL-006-C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 11.56
- BLOCKED TRAVEL-006-C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 11.56
- BLOCKED TRAVEL-007-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 11.93–95
- BLOCKED TRAVEL-007-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 11.93–95
- BLOCKED TRAVEL-007-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 11.93–95
- BLOCKED TRAVEL-007-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 11.93–95
- BLOCKED TRAVEL-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Chintamani 11.37
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-002

### travel::Muhurta Ganapati::1885_naval_kishore_scan::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: departure
Inputs: nakshatra.name (string, enumerated name); remedy.weekday_food_taken (boolean, none); scope.actor (string, enumerated name); scope.stage (string, enumerated name); travel.direction (string, enumerated name); travel.is_necessary (boolean, none); travel.is_same_day_village_to_village (boolean, none); vara (string, enumerated name)
Variant group P4-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Ganapati short-journey factor stack versus Raman ordinary-short-journey exemption — options: TRAVEL-026=TRAVEL-026; TRAVEL-014=TRAVEL-014
Exception/cancellation P4-EDGE-023: mode CANCEL, executable True (SAME_SOURCE), guard TRAVEL-024, targets TRAVEL-020, TRAVEL-021, TRAVEL-022, TRAVEL-023; relation "dikshula_exception"; limits "No cross-source precedence established."
Exception/cancellation P4-EDGE-024: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "dikshula_exception"; limits "Historical alternatives are not instructions to ingest harmful materials. Not a general cancellation of other travel factors."
Exception/cancellation P4-EDGE-025: mode CANCEL, executable True (SAME_SOURCE), guard TRAVEL-028, targets TRAVEL-020, TRAVEL-021, TRAVEL-022, TRAVEL-023; relation "named_factor_check_waiver"; limits "No cross-source precedence established."

- P4 TRAVEL-024 [EXECUTABLE]: IF (travel.is_necessary ∈ {True} AND remedy.weekday_food_taken ∈ {True}) THEN CANCEL_GUARD — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→targets CANCELLED (PROHIBITION_CANCELLED_IN_SOURCE); FALSE→targets stand; UNKNOWN→targets UNKNOWN (GUARD_UNKNOWN) — cite: Muhurta Ganapati 20.38–39
- P4 TRAVEL-028 [EXECUTABLE]: IF (scope.actor ∈ {king} AND travel.is_same_day_village_to_village ∈ {True}) THEN CANCEL_GUARD — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→targets CANCELLED (PROHIBITION_CANCELLED_IN_SOURCE); FALSE→targets stand; UNKNOWN→targets UNKNOWN (GUARD_UNKNOWN) — cite: Muhurta Ganapati 20.208–209
- P5 TRAVEL-020 [EXECUTABLE]: IF (vara ∈ {Monday, Saturday} OR nakshatra.name ∈ {Jyeshtha}) THEN FORBID — applies when (scope.stage ∈ {departure} AND travel.direction ∈ {east}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 20.35–36
- P5 TRAVEL-021 [EXECUTABLE]: IF (vara ∈ {Thursday} OR nakshatra.name ∈ {PurvaBhadrapada}) THEN FORBID — applies when (scope.stage ∈ {departure} AND travel.direction ∈ {south}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 20.35–36
- P5 TRAVEL-022 [EXECUTABLE]: IF (vara ∈ {Sunday, Friday} OR nakshatra.name ∈ {Rohini}) THEN FORBID — applies when (scope.stage ∈ {departure} AND travel.direction ∈ {west}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 20.35–36
- P5 TRAVEL-023 [EXECUTABLE]: IF (vara ∈ {Tuesday, Wednesday} OR nakshatra.name ∈ {UttaraPhalguni}) THEN FORBID — applies when (scope.stage ∈ {departure} AND travel.direction ∈ {north}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 20.35–36
- P8 TRAVEL-015 [EXECUTABLE]: IF nakshatra.name ∈ {Hasta} THEN RECOMMEND — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 4.28
- BLOCKED TRAVEL-025 NON_EXECUTABLE/SCOPE_RELATION_NOT_STATED factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 20.39–40
- BLOCKED TRAVEL-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 20.196–198
- BLOCKED TRAVEL-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 20.201

### travel::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: departure
Inputs: scope.stage (string, enumerated name); travel.direction (string, enumerated name); vara (string, enumerated name)
Exception/cancellation P5-EDGE-013: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "limited_exception"; limits "Pratishukra only; set-Venus (mudha) clause not stated as waived."
Exception/cancellation P5-EDGE-014: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "panchanga_purity_waiver_source_local"; limits "NP-local statement that Abhijit gives results even on a day lacking panchanga purity; South direction excluded; other doshas (lalata, shula, shukra) not stated as waived."
Exception/cancellation P5-EDGE-015: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "named_day_exception"; limits "NP-local; scope over other factors UNSTATED."
Exception/cancellation P5-EDGE-016: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "precedence_source_local"; limits "Omens/nimitta only."

- P5 TRAVEL-061 [EXECUTABLE]: IF ((travel.direction ∈ {east} AND vara ∈ {Saturday, Monday}) OR (travel.direction ∈ {south} AND vara ∈ {Thursday}) OR (travel.direction ∈ {west} AND vara ∈ {Friday, Sunday}) OR (travel.direction ∈ {north} AND vara ∈ {Wednesday, Tuesday})) THEN FORBID — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.624
- BLOCKED TRAVEL-058 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.622
- BLOCKED TRAVEL-059 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.623
- BLOCKED TRAVEL-060 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.623
- BLOCKED TRAVEL-062 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=disha_shool — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.625–626
- BLOCKED TRAVEL-063 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.628–632
- BLOCKED TRAVEL-064 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.634
- BLOCKED TRAVEL-065 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.635
- BLOCKED TRAVEL-066 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.636–637
- BLOCKED TRAVEL-067 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.641,646
- BLOCKED TRAVEL-068 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=panchaka — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.642
- BLOCKED TRAVEL-069 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=abhijit — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.650–651
- BLOCKED TRAVEL-070 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.675–676
- BLOCKED TRAVEL-071 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.675
- BLOCKED TRAVEL-072 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.676–677
- BLOCKED TRAVEL-076 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.697–698
- BLOCKED TRAVEL-077 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.710
- BLOCKED TRAVEL-078 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ganda_moola — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.447
- BLOCKED TRAVEL-079 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.229
- Non-gating (kept, not evaluated): TRAVEL-073, TRAVEL-074, TRAVEL-075
- Non-resolving evidence (never resolves): TRAVEL-080

### travel::Vishvakarma Prakasha (ch.10 Grihapravesha)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: departure, entry
Inputs: candidate.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); scope.stage (string, enumerated name); travel.months_since_previous_departure (integer, count / ordinal (see field name)); travel.previous_departure_civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); travel.years_since_previous_departure (integer, count / ordinal (see field name))
Exception/cancellation P6-EDGE-001: mode None, executable False (SAME_SOURCE), guard —, targets —; relation "entry_rules_over_travel_rules_source_local"; limits "Vishvakarma-local; does not state which entry rules; travel factors not cancelled outside this case."

- P5 TRAVEL-093 [EXECUTABLE]: IF (travel.years_since_previous_departure ∈ {9} OR travel.months_since_previous_departure ∈ {9} OR travel.day_ordinal_from_previous_departure ∈ {9}) THEN FORBID — applies when scope.stage ∈ {departure, entry} — endpoints: DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.12 — day count: event previous_departure (travel.previous_departure_civil_date → candidate.civil_date), origin NOT_STATED → DUAL_READING A/B, "counting origin not stated in text", no default; diverging elapsed [8, 9]
- BLOCKED TRAVEL-092 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.28

### travel::Unidentified travel compilation vv::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED TRAVEL-008-P3C01 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Unidentified travel compilation vv27–34
- BLOCKED TRAVEL-008-P3C02 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Unidentified travel compilation vv27–34
- BLOCKED TRAVEL-008-P3C03 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Unidentified travel compilation vv27–34

### travel::Vidyamadhaviya (Vidyamadhava)::single::commentary — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Stages: departure
Inputs: karana.name (string, enumerated name); scope.stage (string, enumerated name)

- P5 TRAVEL-098 [PARTIAL]: IF karana.name ∈ {Vishti} THEN FORBID — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Vidyamadhaviya (Vidyamadhava) vol.III comm. (p.66, n83)
- BLOCKED TRAVEL-099 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=bhadra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vidyamadhaviya (Vidyamadhava) vol.III comm. (p.66, n83)
- BLOCKED TRAVEL-100 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=chandra_vasa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vidyamadhaviya (Vidyamadhava) vol.III comm. (p.75, n92)
- BLOCKED TRAVEL-102 NON_EXECUTABLE/DEFINITION_INCOMPLETE factor=gulika — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vidyamadhaviya (Vidyamadhava) vol.III comm. (p.76, n93)
- BLOCKED TRAVEL-103 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=bhadra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vidyamadhaviya (Vidyamadhava) vol.III comm. (p.77, n94)

### travel::Vidyamadhaviya (Vidyamadhava)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED TRAVEL-101 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=gulika — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vidyamadhaviya (Vidyamadhava) vol.III (p.75, n92)

### travel::Apastamba Grhyasutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): TRAVEL-009

### travel::Asvalayana Grhyasutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): TRAVEL-057

### travel::Muhurta Martanda (Narayana)::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): TRAVEL-095, TRAVEL-096, TRAVEL-097

### travel::Muhurta Prakasha (Chaturthi Lal, with Bhashatika)::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): TRAVEL-091

### travel::Sankhayana Grhyasutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): TRAVEL-056

### travel::Shri BhumaNiketan ShubhMuhurt::single::root — NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED
Verdict when evaluated: NOT_STATED.PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).


### travel::Valmiki Ramayana::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): TRAVEL-089, TRAVEL-090

## pumsavana

- Inputs used by executable checks: lagna.sign, tithi.ordinal
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, other_doshas, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: apavada, lagna, lagna_shuddhi, masa, nakshatra, paksha, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### pumsavana::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: lagna.sign (string, enumerated name); tithi.ordinal (integer, count / ordinal (see field name))

- P5 PUMSAVANA-019 [EXECUTABLE]: IF lagna.sign ∈ {Cancer, Gemini, Virgo} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33
- P5 PUMSAVANA-020 [EXECUTABLE]: IF tithi.ordinal ∈ {4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33 — definitions: rikta→DEF-TITHI-RIKTA-VVS [same_text] (Vriddha-Vasishtha Samhita (Raina ed.) vol.1, tithi chapter v.4 (Sanskrit line only; Hindi gloss not used))
- BLOCKED PUMSAVANA-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33
- BLOCKED PUMSAVANA-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33
- BLOCKED PUMSAVANA-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33
- BLOCKED PUMSAVANA-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33

### pumsavana::Apastamba Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED PUMSAVANA-016 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Apastamba Grhyasutra14.9; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries

### pumsavana::Asvalayana Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED PUMSAVANA-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Asvalayana Grhyasutra1.13.1–2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- BLOCKED PUMSAVANA-015 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Asvalayana Grhyasutra1.13.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020

### pumsavana::Bharadvaja Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED PUMSAVANA-031 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Bharadvaja Grhyasutra 1.22.1

### pumsavana::Dharmasindhu::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED PUMSAVANA-003-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Pumsavana
- BLOCKED PUMSAVANA-003-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Pumsavana
- BLOCKED PUMSAVANA-004-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Pumsavana
- BLOCKED PUMSAVANA-004-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Pumsavana
- BLOCKED PUMSAVANA-005-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Pumsavana
- BLOCKED PUMSAVANA-005-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Pumsavana
- BLOCKED PUMSAVANA-006-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Pumsavana
- BLOCKED PUMSAVANA-006-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Pumsavana
- BLOCKED PUMSAVANA-029 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu Pumsavana ranked-star paragraph

### pumsavana::Garuda Purana::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED PUMSAVANA-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Garuda Purana 93.11

### pumsavana::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED PUMSAVANA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.10
- BLOCKED PUMSAVANA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.10
- BLOCKED PUMSAVANA-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.8–10

### pumsavana::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED PUMSAVANA-023 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.15
- BLOCKED PUMSAVANA-024 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.16
- BLOCKED PUMSAVANA-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.16
- BLOCKED PUMSAVANA-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.17

### pumsavana::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- BLOCKED PUMSAVANA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, VII p.56
- BLOCKED PUMSAVANA-008-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, VII pp.56–57
- BLOCKED PUMSAVANA-008-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, VII pp.56–57
- BLOCKED PUMSAVANA-008-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, VII pp.56–57
- BLOCKED PUMSAVANA-008-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, VII pp.56–57
- BLOCKED PUMSAVANA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman Muhurtha first-edition1948, printed56/PDF61
- BLOCKED PUMSAVANA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman Muhurtha first-edition1948, printed56/PDF61
- BLOCKED PUMSAVANA-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman Muhurtha first-edition1948, printed56/PDF61

### pumsavana::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED PUMSAVANA-028 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 17.1

### pumsavana::Nirnayasindhu::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED PUMSAVANA-009-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Pumsavana, named quotations
- BLOCKED PUMSAVANA-009-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Pumsavana, named quotations
- BLOCKED PUMSAVANA-009-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Pumsavana, named quotations
- BLOCKED PUMSAVANA-009-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Pumsavana, named quotations
- BLOCKED PUMSAVANA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Vasishtha via Jyotirnibandha

### pumsavana::Sankhayana Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED PUMSAVANA-030 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Sankhayana Grhyasutra ŚGS_1.20.1–2

### pumsavana::Vaikhanasa Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED PUMSAVANA-032 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vaikhanasa Grhyasutra 1.3.11

## garbhadhana

- Inputs used by executable checks: day.is_surya_sankranti, nakshatra.name, paksha, tithi.is_amavasya, tithi.is_purnima, tithi.ordinal, vara, yoga.name
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, age, apavada, ayana, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, ganda_moola, karana, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala | STATED: adhika_masa, bhadra, chandra_bala, eclipses, event_relative_day, guru_shukra_asta, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, time_of_day, tithi, vara, yoga | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### garbhadhana::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: day.is_surya_sankranti (boolean, none); nakshatra.name (string, enumerated name); paksha (string, enumerated name); tithi.is_amavasya (boolean, none); tithi.is_purnima (boolean, none); tithi.ordinal (integer, count / ordinal (see field name)); vara (string, enumerated name); yoga.name (string, enumerated name)
Variant group P4C-DEFVAR-GARBHADHANA-002-P3C02 (DEFINITION_VARIANT, UNRESOLVED, default ALL_UNRESOLVED): Avoid sixth, parva and rikta tithis. — options: parva=MP=GARBHADHANA-002-P3C02; parva=VP=GARBHADHANA-002-P3C02; parva=VVS=GARBHADHANA-002-P3C02

- P5 GARBHADHANA-002-P3C02 [EXECUTABLE] switches=include_cross_source_definitions: IF NOT_STATED[parva: DEFINITION_VARIANTS_UNRESOLVED_WITHOUT_EXPANSION: conflicting classical definitions; evaluated per alternative] THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.5–7 — alternatives: parva=MP: (tithi.ordinal ∈ {6, 4, 9, 14} OR SWITCH[include_cross_source_definitions: ON→ (tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True}) | OFF→ NOT_STATED[parva: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]); parva=VP: (tithi.ordinal ∈ {6, 4, 9, 14} OR SWITCH[include_cross_source_definitions: ON→ (tithi.ordinal ∈ {8, 14} OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True}) | OFF→ NOT_STATED[parva: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]); parva=VVS: (tithi.ordinal ∈ {6, 4, 9, 14} OR SWITCH[include_cross_source_definitions: ON→ ((paksha ∈ {Krishna} AND tithi.ordinal ∈ {8, 14}) OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True}) | OFF→ NOT_STATED[parva: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]) — definitions: parva→DEF-PARVA-MP/DEF-PARVA-VP/DEF-PARVA-VVS [cross_source] (Muhurta Prakasha (archive.org scan) chudakarana v.44 — Sanskrit verse line with printed numerals; Vishnu Purana 3.11.118 (GRETIL); Vriddha-Vasishtha Samhita (Raina ed.) vol.1 v.19 (Sanskrit only)); rikta→DEF-TITHI-RIKTA-MC [same_text] (MC 1.4 (Sanskrit Wikisource typed witness, frozen pass6/typed/mc_raw.txt))
- P5 GARBHADHANA-003 [EXECUTABLE]: IF vara ∈ {Tuesday, Sunday, Saturday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.6
- P5 GARBHADHANA-004-P3C02 [EXECUTABLE]: IF yoga.name ∈ {Vyatipata, Vaidhriti} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.5–6
- P8 GARBHADHANA-001-P3C01 [EXECUTABLE]: IF nakshatra.name ∈ {UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Mrigashira, Hasta, Anuradha, Rohini, Swati, Shravana, Dhanishtha, Shatabhisha} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.5–7
- BLOCKED GARBHADHANA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.5–7
- BLOCKED GARBHADHANA-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=bhadra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.5–7
- BLOCKED GARBHADHANA-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.5–7
- BLOCKED GARBHADHANA-002-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.5–7
- BLOCKED GARBHADHANA-004-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.5–6
- BLOCKED GARBHADHANA-004-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.5–6
- BLOCKED GARBHADHANA-004-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.5–6
- BLOCKED GARBHADHANA-004-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.5–6
- BLOCKED GARBHADHANA-004-P3C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.5–6
- BLOCKED GARBHADHANA-004-P3C07 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.5–6
- BLOCKED GARBHADHANA-005-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi switches=include_adjacent_verse_tags — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.7
- BLOCKED GARBHADHANA-005-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi switches=include_adjacent_verse_tags — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.7
- BLOCKED GARBHADHANA-005-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna switches=include_adjacent_verse_tags — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.7
- BLOCKED GARBHADHANA-005-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala switches=include_adjacent_verse_tags — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.7
- BLOCKED GARBHADHANA-005-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa switches=include_adjacent_verse_tags — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.7

### garbhadhana::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: nakshatra.name (string, enumerated name); yoga.name (string, enumerated name)

- P5 GARBHADHANA-009 [EXECUTABLE]: IF yoga.name ∈ {Vyatipata, Vaidhriti} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 14.9
- P8 GARBHADHANA-016 [EXECUTABLE]: IF nakshatra.name ∈ {Swati, Hasta, Anuradha, Rohini, Shravana, Dhanishtha, Shatabhisha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Mrigashira} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 14.11–12
- BLOCKED GARBHADHANA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.9
- BLOCKED GARBHADHANA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.9
- BLOCKED GARBHADHANA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.10
- BLOCKED GARBHADHANA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.10
- BLOCKED GARBHADHANA-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.10
- BLOCKED GARBHADHANA-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=bhadra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.10
- BLOCKED GARBHADHANA-015 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.10
- BLOCKED GARBHADHANA-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.12
- BLOCKED GARBHADHANA-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.12
- BLOCKED GARBHADHANA-019 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.14
- BLOCKED GARBHADHANA-020 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.20
- BLOCKED GARBHADHANA-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=adhika_masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.20

### garbhadhana::BrhadaranyakaUpanisad::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED GARBHADHANA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: BrhadaranyakaUpanisad6.4.19; Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958 and TITUS; scan not collated here
- Non-gating (kept, not evaluated): GARBHADHANA-006

### garbhadhana::Garuda Purana::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED GARBHADHANA-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Garuda Purana 93.11

### garbhadhana::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED GARBHADHANA-023 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 16.3

## jatakarma

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, vara, yoga | STATED: apavada, event_relative_day, masa, nakshatra, tithi | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### jatakarma::Dharmasindhu::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P7D-C03 (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Jatakarma during another impurity: Dharmasindhu Marathi translation says birth impurity ("सपिंडाचें सोयर"); the 1907 Sanskrit says "अन्यसपिंडाशौचमध्ये" (impurity unspecified) — options: READING_MARATHI_TRANSLATION=JATAKARMA-004-P3C03; READING_SANSKRIT_1907=JATAKARMA-004-P3C03

- BLOCKED JATAKARMA-004-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Jatakarma-samskara-vidhi
- BLOCKED JATAKARMA-004-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Jatakarma-samskara-vidhi
- BLOCKED JATAKARMA-004-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Jatakarma-samskara-vidhi

### jatakarma::Garuda Purana::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED JATAKARMA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Garuda Purana 93.11

### jatakarma::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED JATAKARMA-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.11
- BLOCKED JATAKARMA-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.11
- BLOCKED JATAKARMA-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.11

### jatakarma::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED JATAKARMA-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.24
- BLOCKED JATAKARMA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.24
- BLOCKED JATAKARMA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.25

### jatakarma::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED JATAKARMA-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 19.1
- Non-gating (kept, not evaluated): JATAKARMA-015

### jatakarma::Nirnayasindhu::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED JATAKARMA-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Jatakarma

### jatakarma::Asvalayana Grhyasutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): JATAKARMA-005

### jatakarma::BrhadaranyakaUpanisad::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): JATAKARMA-007, JATAKARMA-008

### jatakarma::Manusmrti::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): JATAKARMA-006

### jatakarma::Vishnu Purana::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): JATAKARMA-013

## namkarana

- Inputs used by executable checks: lagna.sign, nakshatra.name
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, age, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, ganda_moola, karana, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence | STATED: adhika_masa, apavada, ayana, bhadra, chandra_bala, eclipses, event_relative_day, guru_shukra_asta, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, tara_bala, time_of_day, tithi, vara, yoga | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### namkarana::Dharmasindhu::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: lagna.sign (string, enumerated name); nakshatra.name (string, enumerated name)
Variant group P3-C09 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P3-C09 — options: A=NAMKARANA-020,NAMKARANA-021; B=NAMKARANA-002-P3C01,NAMKARANA-002-P3C02,NAMKARANA-002-P3C03,NAMKARANA-002-P3C04,NAMKARANA-002-P3C05,NAMKARANA-002-P3C06,NAMKARANA-002-P3C07,NAMKARANA-002-P3C08,NAMKARANA-002-P3C09,NAMKARANA-002-P3C10

- P8 NAMKARANA-004 [EXECUTABLE]: IF nakshatra.name ∈ {Ashvini, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini, Mrigashira, Punarvasu, Pushya, Hasta, Swati, Anuradha, Shravana, Dhanishtha, Shatabhisha, Revati} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Dharmasindhu, Namakarana
- P8 NAMKARANA-005 [EXECUTABLE]: IF lagna.sign ∈ {Taurus, Leo, Scorpio} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C07 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=bhadra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C08 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=adhika_masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C09 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C10 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Namakarana

### namkarana::Narada Samhita (Jyotisha)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Certificate by switch key: 1110=UNRESOLVED, 1101=UNRESOLVED, 1100=UNRESOLVED, 1010=UNRESOLVED, 1001=UNRESOLVED, 1000=UNRESOLVED, 0110=UNRESOLVED, 0101=UNRESOLVED, 0100=UNRESOLVED, 0010=UNRESOLVED, 0001=UNRESOLVED, 0000=UNRESOLVED (others PARTIAL).
Inputs: nakshatra.name (string, enumerated name)
Variant group P3-C09 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P3-C09 — options: A=NAMKARANA-020,NAMKARANA-021; B=NAMKARANA-002-P3C01,NAMKARANA-002-P3C02,NAMKARANA-002-P3C03,NAMKARANA-002-P3C04,NAMKARANA-002-P3C05,NAMKARANA-002-P3C06,NAMKARANA-002-P3C07,NAMKARANA-002-P3C08,NAMKARANA-002-P3C09,NAMKARANA-002-P3C10

- P8 NAMKARANA-022 [EXECUTABLE] switches=include_cross_source_readings,include_synonym_gloss_decodings: IF (SWITCH[include_cross_source_readings: ON→ (nakshatra.name ∈ {Dhanishtha, Punarvasu, Swati, Shravana} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Shatabhisha} | OFF→ NOT_STATED[अम्बुप: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-CHARA-NS: token अम्बुप decodes only via T-NS-74-gloss]]) | OFF→ NOT_STATED[chara: CROSS_SOURCE_READING_SWITCHED_OFF:DEF-STAR-CHARA-NS: label alignment rests on another witness (J-14)]] OR nakshatra.name ∈ {Rohini, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada} OR SWITCH[include_cross_source_readings: ON→ (nakshatra.name ∈ {Chitra, Anuradha, Mrigashira} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Revati} | OFF→ NOT_STATED[अन्त्य: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-MRIDU-NS: token अन्त्य decodes only via T-NS-74-gloss,T-VMO-246]]) | OFF→ NOT_STATED[mridu: CROSS_SOURCE_READING_SWITCHED_OFF:DEF-STAR-MRIDU-NS: label alignment rests on another witness (J-14)]] OR (nakshatra.name ∈ {Ashvini, Pushya} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Hasta} | OFF→ NOT_STATED[सूर्य: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-KSHIPRA-NS: token सूर्य decodes only via T-VVS-14.1-gloss,T-NS-74-gloss]])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Samhita (Jyotisha) 20.3 — definitions: chara→DEF-STAR-CHARA-NS [same_text] (Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only)); sthira→DEF-STAR-DHRUVA-NS [same_text] (Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only)); mridu→DEF-STAR-MRIDU-NS [same_text] (Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only)); kshipra→DEF-STAR-KSHIPRA-NS [same_text] (Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only))
- BLOCKED NAMKARANA-019 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 20.1
- BLOCKED NAMKARANA-020 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 20.2
- BLOCKED NAMKARANA-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 20.2
- BLOCKED NAMKARANA-023 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 20.3
- BLOCKED NAMKARANA-024 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 20.3
- BLOCKED NAMKARANA-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 20.4

### namkarana::Apastamba Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED NAMKARANA-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Apastamba Grhyasutra15.8; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries
- Non-gating (kept, not evaluated): NAMKARANA-011, NAMKARANA-012

### namkarana::Garuda Purana::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P3-C04 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P3-C04 — options: A=NAMKARANA-017; B=NAMKARANA-016

- BLOCKED NAMKARANA-016 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Garuda Purana 93.12

### namkarana::Gujarati Vishwakosh, Samskara::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- BLOCKED NAMKARANA-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Gujarati Vishwakosh, Samskara Namakarana subentry

### namkarana::Jaiminiya Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED NAMKARANA-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Jaiminiya Grhyasutra JaimGS_1.9

### namkarana::Manusmrti::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED NAMKARANA-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Manusmrti2.30; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992)

### namkarana::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- BLOCKED NAMKARANA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, VIII pp.58–59
- BLOCKED NAMKARANA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman Muhurtha first-edition1948, printed58/PDF63
- BLOCKED NAMKARANA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman Muhurtha first-edition1948, printed58/PDF63

### namkarana::Vishnu Purana::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P3-C04 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P3-C04 — options: A=NAMKARANA-017; B=NAMKARANA-016

- BLOCKED NAMKARANA-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vishnu Purana 3.10.8

### namkarana::Asvalayana Grhyasutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): NAMKARANA-009, NAMKARANA-010

### namkarana::BrhadaranyakaUpanisad::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): NAMKARANA-015

## nishkramana

- Inputs used by executable checks: nakshatra.name
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, time_of_day, tithi, yoga | STATED: apavada, chandra_bala, event_relative_day, masa, nakshatra, tara_bala, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### nishkramana::Nirnayasindhu::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: nakshatra.name (string, enumerated name)

- P8 NISHKRAMANA-003-P3C01 [EXECUTABLE]: IF nakshatra.name ∈ {Anuradha, Pushya, Punarvasu, Ashvini, Revati, Hasta, Jyeshtha, Mrigashira} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Nirnayasindhu III purvardha, Vyasa
- BLOCKED NISHKRAMANA-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Nishkramana, Yama / Vyasa / Madanaratna
- BLOCKED NISHKRAMANA-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Nishkramana, Yama / Vyasa / Madanaratna
- BLOCKED NISHKRAMANA-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Nishkramana, Yama / Vyasa / Madanaratna
- BLOCKED NISHKRAMANA-002-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Nishkramana, Yama / Vyasa / Madanaratna
- BLOCKED NISHKRAMANA-003-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Vyasa
- BLOCKED NISHKRAMANA-003-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Vyasa
- BLOCKED NISHKRAMANA-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Vyasa

### nishkramana::Garuda Purana::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED NISHKRAMANA-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Garuda Purana 93.12

### nishkramana::Manusmrti::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED NISHKRAMANA-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Manusmrti2.34; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992)

### nishkramana::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED NISHKRAMANA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.15
- BLOCKED NISHKRAMANA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.15

### nishkramana::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED NISHKRAMANA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.56
- BLOCKED NISHKRAMANA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.56
- BLOCKED NISHKRAMANA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.56

## annaprashana

- Inputs used by executable checks: lagna.sign, nakshatra.name, vara
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, karana, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, time_of_day, yoga | STATED: apavada, chandra_bala, guru_shukra_asta, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, tara_bala, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### annaprashana::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: lagna.sign (string, enumerated name); vara (string, enumerated name)
Variant group C04_ANNAPRASHANA_JANMA (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C04 — options: MC_SOME_AUTHORS=ANNAPRASHANA-004-P3C01,ANNAPRASHANA-004-P3C02; NS_VASISHTHA=ANNAPRASHANA-008-P3C01,ANNAPRASHANA-008-P3C02

- P5 ANNAPRASHANA-003 [EXECUTABLE]: IF vara ∈ {Saturday, Tuesday, Sunday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.17
- P5 ANNAPRASHANA-005-P3C02 [EXECUTABLE]: IF lagna.sign ∈ {Pisces, Aries, Scorpio} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.17
- BLOCKED ANNAPRASHANA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.17–18
- BLOCKED ANNAPRASHANA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.17–18
- BLOCKED ANNAPRASHANA-002-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.17
- BLOCKED ANNAPRASHANA-002-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.17
- BLOCKED ANNAPRASHANA-002-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.17
- BLOCKED ANNAPRASHANA-004-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.17–18
- BLOCKED ANNAPRASHANA-004-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.17–18
- BLOCKED ANNAPRASHANA-005-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.17
- BLOCKED ANNAPRASHANA-006-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi switches=include_adjacent_verse_tags — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.18
- BLOCKED ANNAPRASHANA-006-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi switches=include_adjacent_verse_tags — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.18
- BLOCKED ANNAPRASHANA-006-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi switches=include_adjacent_verse_tags — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.18
- BLOCKED ANNAPRASHANA-006-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala switches=include_adjacent_verse_tags — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.18

### annaprashana::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: lagna.sign (string, enumerated name)

- P5 ANNAPRASHANA-023 [EXECUTABLE]: IF lagna.sign ∈ {Pisces, Aries, Scorpio} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 14.62
- BLOCKED ANNAPRASHANA-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.20
- BLOCKED ANNAPRASHANA-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.61–62
- BLOCKED ANNAPRASHANA-024 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.62
- BLOCKED ANNAPRASHANA-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.62
- BLOCKED ANNAPRASHANA-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.63

### annaprashana::Narada Samhita (Jyotisha)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Certificate by switch key: 1110=UNRESOLVED, 1101=UNRESOLVED, 1100=UNRESOLVED, 1010=UNRESOLVED, 1001=UNRESOLVED, 1000=UNRESOLVED, 0110=UNRESOLVED, 0101=UNRESOLVED, 0100=UNRESOLVED, 0010=UNRESOLVED, 0001=UNRESOLVED, 0000=UNRESOLVED (others PARTIAL).
Inputs: nakshatra.name (string, enumerated name)

- P8 ANNAPRASHANA-031 [EXECUTABLE] switches=include_cross_source_readings,include_synonym_gloss_decodings: IF (SWITCH[include_cross_source_readings: ON→ (nakshatra.name ∈ {Dhanishtha, Punarvasu, Swati, Shravana} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Shatabhisha} | OFF→ NOT_STATED[अम्बुप: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-CHARA-NS: token अम्बुप decodes only via T-NS-74-gloss]]) | OFF→ NOT_STATED[chara: CROSS_SOURCE_READING_SWITCHED_OFF:DEF-STAR-CHARA-NS: label alignment rests on another witness (J-14)]] OR nakshatra.name ∈ {Rohini, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada} OR SWITCH[include_cross_source_readings: ON→ (nakshatra.name ∈ {Chitra, Anuradha, Mrigashira} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Revati} | OFF→ NOT_STATED[अन्त्य: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-MRIDU-NS: token अन्त्य decodes only via T-NS-74-gloss,T-VMO-246]]) | OFF→ NOT_STATED[mridu: CROSS_SOURCE_READING_SWITCHED_OFF:DEF-STAR-MRIDU-NS: label alignment rests on another witness (J-14)]] OR (nakshatra.name ∈ {Ashvini, Pushya} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Hasta} | OFF→ NOT_STATED[सूर्य: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-KSHIPRA-NS: token सूर्य decodes only via T-VVS-14.1-gloss,T-NS-74-gloss]])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Samhita (Jyotisha) 21.3 — definitions: chara→DEF-STAR-CHARA-NS [same_text] (Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only)); sthira→DEF-STAR-DHRUVA-NS [same_text] (Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only)); mridu→DEF-STAR-MRIDU-NS [same_text] (Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only)); kshipra→DEF-STAR-KSHIPRA-NS [same_text] (Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only))
- BLOCKED ANNAPRASHANA-028 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 21.1
- BLOCKED ANNAPRASHANA-029 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 21.1
- BLOCKED ANNAPRASHANA-030 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 21.2
- BLOCKED ANNAPRASHANA-032 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 21.3
- BLOCKED ANNAPRASHANA-033 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 21.5–6
- BLOCKED ANNAPRASHANA-034 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 22.4; printed126/PDF136

### annaprashana::Apastamba Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED ANNAPRASHANA-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Apastamba Grhyasutra16.1; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries

### annaprashana::Asvalayana Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED ANNAPRASHANA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Asvalayana Grhyasutra1.16.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- BLOCKED ANNAPRASHANA-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Asvalayana Grhyasutra1.16.6; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020

### annaprashana::Garuda Purana::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED ANNAPRASHANA-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Garuda Purana 93.12

### annaprashana::Kathaka Grhyasutra (Laugaksi)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED ANNAPRASHANA-035 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kathaka Grhyasutra (Laugaksi) LGS_39,1

### annaprashana::Manusmrti::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED ANNAPRASHANA-016 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Manusmrti2.34; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992)

### annaprashana::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- BLOCKED ANNAPRASHANA-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, VIII p.60
- BLOCKED ANNAPRASHANA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman Muhurtha first-edition1948, printed59/PDF64
- BLOCKED ANNAPRASHANA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman Muhurtha first-edition1948, printed59/PDF64
- Non-resolving evidence (never resolves): ANNAPRASHANA-020

### annaprashana::Nirnayasindhu::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P7D-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Annaprashana and the year: VVS "संवत्सरे वा" (gloss "वर्ष पर्यन्त") vs Narada-in-Nirnayasindhu "संवत्सरे वा संपूर्णे" and Shankha "संवत्सरेऽन्नप्राशनम्" — options: ANNAPRASHANA-017=ANNAPRASHANA-017; ANNAPRASHANA-007-P3C01=ANNAPRASHANA-007-P3C01; ANNAPRASHANA-007-P3C03=ANNAPRASHANA-007-P3C03

- BLOCKED ANNAPRASHANA-007-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Annaprashana
- BLOCKED ANNAPRASHANA-007-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Annaprashana
- BLOCKED ANNAPRASHANA-007-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Annaprashana
- BLOCKED ANNAPRASHANA-007-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Annaprashana
- Non-resolving evidence (never resolves): ANNAPRASHANA-008-P3C01, ANNAPRASHANA-008-P3C02

### annaprashana::Sankhayana Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED ANNAPRASHANA-015 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Sankhayana Grhyasutra1.27.1; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9)

### annaprashana::Vaikhanasa Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED ANNAPRASHANA-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vaikhanasa Grhyasutra 1.3.22

### annaprashana::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P7D-C02 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): Annaprashana and the year: VVS "संवत्सरे वा" (gloss "वर्ष पर्यन्त") vs Narada-in-Nirnayasindhu "संवत्सरे वा संपूर्णे" and Shankha "संवत्सरेऽन्नप्राशनम्" — options: ANNAPRASHANA-017=ANNAPRASHANA-017; ANNAPRASHANA-007-P3C01=ANNAPRASHANA-007-P3C01; ANNAPRASHANA-007-P3C03=ANNAPRASHANA-007-P3C03

- BLOCKED ANNAPRASHANA-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: VrddhaVasisthaSamhita27.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed27/PDF41
- BLOCKED ANNAPRASHANA-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: VrddhaVasisthaSamhita27.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed27/PDF41
- Non-resolving evidence (never resolves): ANNAPRASHANA-019

## mundan_chudakarana

- Inputs used by executable checks: ayana, day.is_surya_sankranti, masa.name, paksha, tithi.is_amavasya, tithi.is_purnima, tithi.ordinal, vara
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, karana, other_doshas, panchaka, pitru_paksha, procedure, ritu, ritual_direction, ritual_location, scope, sequence, time_of_day, yoga | STATED: adhika_masa, age, apavada, ayana, chandra_bala, guru_shukra_asta, lagna, lagna_shuddhi, masa, nakshatra, paksha, regional, tara_bala, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### mundan_chudakarana::Dharmasindhu::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: masa.name (string, enumerated name); tithi.ordinal (integer, count / ordinal (see field name))

- P8 MUNDAN_CHUDAKARANA-007-P3C02 [EXECUTABLE]: IF masa.name ∈ {Magha, Phalguna, Vaishakha, Jyeshtha} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Dharmasindhu, Atha chaulam
- P8 MUNDAN_CHUDAKARANA-009 [EXECUTABLE]: IF tithi.ordinal ∈ {2, 3, 5, 7, 10, 11, 13} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Dharmasindhu, Atha chaulam
- BLOCKED MUNDAN_CHUDAKARANA-007-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Atha chaulam
- BLOCKED MUNDAN_CHUDAKARANA-007-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Atha chaulam
- BLOCKED MUNDAN_CHUDAKARANA-007-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=adhika_masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Atha chaulam
- BLOCKED MUNDAN_CHUDAKARANA-007-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Atha chaulam
- BLOCKED MUNDAN_CHUDAKARANA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Dharmasindhu, Atha chaulam

### mundan_chudakarana::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: ayana (string, enumerated name); day.is_surya_sankranti (boolean, none); masa.name (string, enumerated name); paksha (string, enumerated name); tithi.is_amavasya (boolean, none); tithi.is_purnima (boolean, none); tithi.ordinal (integer, count / ordinal (see field name)); vara (string, enumerated name)
Variant group P3-C03 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P3-C03 — options: A=MUNDAN_CHUDAKARANA-036; B=MUNDAN_CHUDAKARANA-004-P3C01,MUNDAN_CHUDAKARANA-004-P3C02
Variant group P4C-DEFVAR-MUNDAN_CHUDAKARANA-003 (DEFINITION_VARIANT, UNRESOLVED, default ALL_UNRESOLVED): Avoid 8,12,rikta,pratipada,6,parva. — options: parva=MP=MUNDAN_CHUDAKARANA-003; parva=VP=MUNDAN_CHUDAKARANA-003; parva=VVS=MUNDAN_CHUDAKARANA-003

- P5 MUNDAN_CHUDAKARANA-001-P3C02 [EXECUTABLE]: IF masa.name ∈ {Chaitra} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.29
- P5 MUNDAN_CHUDAKARANA-003 [EXECUTABLE] switches=include_cross_source_definitions: IF NOT_STATED[parva: DEFINITION_VARIANTS_UNRESOLVED_WITHOUT_EXPANSION: conflicting classical definitions; evaluated per alternative] THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.29 — alternatives: parva=MP: (tithi.ordinal ∈ {8, 12, 1, 6, 4, 9, 14} OR SWITCH[include_cross_source_definitions: ON→ (tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True}) | OFF→ NOT_STATED[parva: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]); parva=VP: (tithi.ordinal ∈ {8, 12, 1, 6, 4, 9, 14} OR SWITCH[include_cross_source_definitions: ON→ (tithi.ordinal ∈ {8, 14} OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True}) | OFF→ NOT_STATED[parva: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]); parva=VVS: (tithi.ordinal ∈ {8, 12, 1, 6, 4, 9, 14} OR SWITCH[include_cross_source_definitions: ON→ ((paksha ∈ {Krishna} AND tithi.ordinal ∈ {8, 14}) OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True}) | OFF→ NOT_STATED[parva: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]) — definitions: rikta→DEF-TITHI-RIKTA-MC [same_text] (MC 1.4 (Sanskrit Wikisource typed witness, frozen pass6/typed/mc_raw.txt)); parva→DEF-PARVA-MP/DEF-PARVA-VP/DEF-PARVA-VVS [cross_source] (Muhurta Prakasha (archive.org scan) chudakarana v.44 — Sanskrit verse line with printed numerals; Vishnu Purana 3.11.118 (GRETIL); Vriddha-Vasishtha Samhita (Raina ed.) vol.1 v.19 (Sanskrit only))
- P8 MUNDAN_CHUDAKARANA-001-P3C03 [EXECUTABLE]: IF ayana ∈ {Uttarayana} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.29
- P8 MUNDAN_CHUDAKARANA-002-P3C01 [EXECUTABLE]: IF vara ∈ {Wednesday, Monday, Friday, Thursday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.29
- BLOCKED MUNDAN_CHUDAKARANA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.29
- BLOCKED MUNDAN_CHUDAKARANA-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.29
- BLOCKED MUNDAN_CHUDAKARANA-004-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.29
- BLOCKED MUNDAN_CHUDAKARANA-004-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.29
- BLOCKED MUNDAN_CHUDAKARANA-005-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.29–30
- BLOCKED MUNDAN_CHUDAKARANA-005-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.29–30
- BLOCKED MUNDAN_CHUDAKARANA-005-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.29–30
- BLOCKED MUNDAN_CHUDAKARANA-006-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.31–33
- BLOCKED MUNDAN_CHUDAKARANA-006-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.31–33
- BLOCKED MUNDAN_CHUDAKARANA-006-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.31–33
- BLOCKED MUNDAN_CHUDAKARANA-006-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.31–33

### mundan_chudakarana::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: ayana (string, enumerated name); masa.name (string, enumerated name)

- P5 MUNDAN_CHUDAKARANA-024 [EXECUTABLE]: IF masa.name ∈ {Chaitra} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 14.82
- P8 MUNDAN_CHUDAKARANA-023 [EXECUTABLE]: IF ayana ∈ {Uttarayana} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 14.82
- BLOCKED MUNDAN_CHUDAKARANA-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.82
- BLOCKED MUNDAN_CHUDAKARANA-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.82
- BLOCKED MUNDAN_CHUDAKARANA-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.85
- BLOCKED MUNDAN_CHUDAKARANA-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.85

### mundan_chudakarana::Narada Samhita (Jyotisha)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: ayana (string, enumerated name); day.is_surya_sankranti (boolean, none); paksha (string, enumerated name); tithi.is_amavasya (boolean, none); tithi.is_purnima (boolean, none); tithi.ordinal (integer, count / ordinal (see field name)); vara (string, enumerated name)
Variant group P3-C03 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P3-C03 — options: A=MUNDAN_CHUDAKARANA-036; B=MUNDAN_CHUDAKARANA-004-P3C01,MUNDAN_CHUDAKARANA-004-P3C02
Variant group P4C-DEFVAR-MUNDAN_CHUDAKARANA-032 (DEFINITION_VARIANT, UNRESOLVED, default ALL_UNRESOLVED): No parva/rikta. — options: parva=MP=MUNDAN_CHUDAKARANA-032; parva=VP=MUNDAN_CHUDAKARANA-032; parva=VVS=MUNDAN_CHUDAKARANA-032

- P5 MUNDAN_CHUDAKARANA-032 [PARTIAL]: IF NOT_STATED[parva: DEFINITION_VARIANTS_UNRESOLVED_WITHOUT_EXPANSION: conflicting classical definitions; evaluated per alternative] THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Samhita (Jyotisha) 22.2 — alternatives: parva=MP: (NOT_STATED[rikta: DEFINITION_NOT_STATED:SAME_TEXT_DEFINITION_NOT_LEGIBLE:DEF-TITHI-RIKTA-NS(OCR_LACUNA_NAMES_ONLY_IN_MODERN_GLOSS)] OR SWITCH[include_cross_source_definitions: ON→ (tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True}) | OFF→ NOT_STATED[parva: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]); parva=VP: (NOT_STATED[rikta: DEFINITION_NOT_STATED:SAME_TEXT_DEFINITION_NOT_LEGIBLE:DEF-TITHI-RIKTA-NS(OCR_LACUNA_NAMES_ONLY_IN_MODERN_GLOSS)] OR SWITCH[include_cross_source_definitions: ON→ (tithi.ordinal ∈ {8, 14} OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True}) | OFF→ NOT_STATED[parva: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]); parva=VVS: (NOT_STATED[rikta: DEFINITION_NOT_STATED:SAME_TEXT_DEFINITION_NOT_LEGIBLE:DEF-TITHI-RIKTA-NS(OCR_LACUNA_NAMES_ONLY_IN_MODERN_GLOSS)] OR SWITCH[include_cross_source_definitions: ON→ ((paksha ∈ {Krishna} AND tithi.ordinal ∈ {8, 14}) OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True}) | OFF→ NOT_STATED[parva: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]) — definitions: parva→DEF-PARVA-MP/DEF-PARVA-VP/DEF-PARVA-VVS [cross_source] (Muhurta Prakasha (archive.org scan) chudakarana v.44 — Sanskrit verse line with printed numerals; Vishnu Purana 3.11.118 (GRETIL); Vriddha-Vasishtha Samhita (Raina ed.) vol.1 v.19 (Sanskrit only)); rikta→DEF-TITHI-RIKTA-NS [NOT_STATED] ()
- P8 MUNDAN_CHUDAKARANA-030 [EXECUTABLE]: IF ayana ∈ {Uttarayana} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Samhita (Jyotisha) 22.2
- P8 MUNDAN_CHUDAKARANA-033 [EXECUTABLE]: IF vara ∈ {Friday, Wednesday, Thursday, Monday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Samhita (Jyotisha) 22.2
- BLOCKED MUNDAN_CHUDAKARANA-029 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 22.1
- BLOCKED MUNDAN_CHUDAKARANA-031 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 22.2
- BLOCKED MUNDAN_CHUDAKARANA-034 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 22.5
- BLOCKED MUNDAN_CHUDAKARANA-035 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 22.5
- BLOCKED MUNDAN_CHUDAKARANA-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 22.4; printed126/PDF136

### mundan_chudakarana::Apastamba Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED MUNDAN_CHUDAKARANA-015 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Apastamba Grhyasutra16.3; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries
- BLOCKED MUNDAN_CHUDAKARANA-016 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Apastamba Grhyasutra16.3; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries
- BLOCKED MUNDAN_CHUDAKARANA-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Apastamba Grhyasutra16.6–7; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries

### mundan_chudakarana::Asvalayana Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED MUNDAN_CHUDAKARANA-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Asvalayana Grhyasutra1.17.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- BLOCKED MUNDAN_CHUDAKARANA-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Asvalayana Grhyasutra1.17.18; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- Non-resolving evidence (never resolves): MUNDAN_CHUDAKARANA-010, MUNDAN_CHUDAKARANA-011, MUNDAN_CHUDAKARANA-012

### mundan_chudakarana::Garuda Purana::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED MUNDAN_CHUDAKARANA-028 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Garuda Purana 93.12

### mundan_chudakarana::Manava Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED MUNDAN_CHUDAKARANA-038 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Manava Grhyasutra ManGS_1,21.1

### mundan_chudakarana::Manusmrti::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED MUNDAN_CHUDAKARANA-019 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Manusmrti2.35; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992)

### mundan_chudakarana::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED MUNDAN_CHUDAKARANA-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 4.38

### mundan_chudakarana::Vaikhanasa Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED MUNDAN_CHUDAKARANA-037 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Vaikhanasa Grhyasutra 1.3.23

### mundan_chudakarana::Varaha Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED MUNDAN_CHUDAKARANA-039 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Varaha Grhyasutra VGrs_3.13

### mundan_chudakarana::Sankhayana Grhyasutra::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): MUNDAN_CHUDAKARANA-018

### mundan_chudakarana::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): MUNDAN_CHUDAKARANA-020

## karnavedha

- Inputs used by executable checks: masa.name, nakshatra.name, vara
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, deity, disha_shool, eclipses, ganda_moola, guru_shukra_asta, karana, lagna, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tithi, yoga | STATED: chaturmas, event_relative_day, lagna_shuddhi, masa, nakshatra, other_doshas, tara_bala, time_of_day, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### karnavedha::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: masa.name (string, enumerated name); nakshatra.name (string, enumerated name); vara (string, enumerated name)

- P5 KARNAVEDHA-001-P3C02 [EXECUTABLE]: IF masa.name ∈ {Chaitra, Pausha} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.24
- P8 KARNAVEDHA-002 [EXECUTABLE]: IF vara ∈ {Wednesday, Thursday, Friday, Monday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.24
- P8 KARNAVEDHA-003-P3C01 [PARTIAL]: IF (nakshatra.name ∈ {Shravana, Dhanishtha, Punarvasu} OR (nakshatra.name ∈ {Mrigashira, Chitra, Anuradha} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Revati} | OFF→ NOT_STATED[अन्त्य: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-MRIDU-MC: token अन्त्य decodes only via T-VMO-246,T-NS-74-gloss]]) OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.24 — definitions: mridu→DEF-STAR-MRIDU-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); laghu→DEF-STAR-KSHIPRA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness))
- BLOCKED KARNAVEDHA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.24
- BLOCKED KARNAVEDHA-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.24
- BLOCKED KARNAVEDHA-001-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chaturmas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.24
- BLOCKED KARNAVEDHA-001-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.24
- BLOCKED KARNAVEDHA-001-P3C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.24
- BLOCKED KARNAVEDHA-003-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.24
- BLOCKED KARNAVEDHA-004-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi switches=include_adjacent_verse_tags — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.25
- BLOCKED KARNAVEDHA-004-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi switches=include_adjacent_verse_tags — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.25
- BLOCKED KARNAVEDHA-004-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi switches=include_adjacent_verse_tags — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.25
- BLOCKED KARNAVEDHA-004-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi switches=include_adjacent_verse_tags — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.25

### karnavedha::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: nakshatra.name (string, enumerated name)

- P8 KARNAVEDHA-007 [EXECUTABLE]: IF nakshatra.name ∈ {Revati, Ashvini, Pushya, Punarvasu, Anuradha, Shravana, Dhanishtha, Chitra, Mrigashira, Hasta} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 14.66
- BLOCKED KARNAVEDHA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.67
- BLOCKED KARNAVEDHA-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.67
- BLOCKED KARNAVEDHA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.68
- BLOCKED KARNAVEDHA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chaturmas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.68
- BLOCKED KARNAVEDHA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.68

### karnavedha::Brhat Samhita (Varahamihira)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED KARNAVEDHA-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: BS 99.6 and apparatus at 97

### karnavedha::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- BLOCKED KARNAVEDHA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman Muhurtha first-edition1948, printed60/PDF65

## vidyarambha

- Inputs used by executable checks: ayana, nakshatra.name
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, apavada, bhadra, calendar_recording, chandra_bala, chandra_vasa, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna_shuddhi, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, vara, yoga | STATED: age, ayana, chaturmas, lagna, masa, nakshatra, tithi | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### vidyarambha::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: nakshatra.name (string, enumerated name)

- P8 VIDYARAMBHA-008 [EXECUTABLE]: IF nakshatra.name ∈ {Revati, Ashvini, Pushya, Punarvasu, Anuradha, Ardra, Shravana, Hasta, Swati, Chitra} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 14.87
- BLOCKED VIDYARAMBHA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.86
- BLOCKED VIDYARAMBHA-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.88

### vidyarambha::Nirnayasindhu::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: ayana (string, enumerated name)

- P8 VIDYARAMBHA-004-P3C02 [EXECUTABLE]: IF ayana ∈ {Uttarayana} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Nirnayasindhu III purvardha, Vidyarambha
- BLOCKED VIDYARAMBHA-004-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Vidyarambha
- BLOCKED VIDYARAMBHA-004-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Vidyarambha
- BLOCKED VIDYARAMBHA-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Shridhara / Dipika

### vidyarambha::Gujarati Vishwakosh, Samskara::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- BLOCKED VIDYARAMBHA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chaturmas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Gujarati Vishwakosh, Samskara Vidyarambha subentry

### vidyarambha::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Inputs: nakshatra.name (string, enumerated name)

- P8 VIDYARAMBHA-002 [PARTIAL]: IF (nakshatra.name ∈ {Shravana, Swati, Revati, Punarvasu, Ardra, Chitra, Anuradha} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.37 — definitions: laghu→DEF-STAR-KSHIPRA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness))
- BLOCKED VIDYARAMBHA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.37
- BLOCKED VIDYARAMBHA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.37
- BLOCKED VIDYARAMBHA-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.37
- Non-gating (kept, not evaluated): VIDYARAMBHA-001-P3C03

### vidyarambha::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED VIDYARAMBHA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 6.24; printed72/PDF82

### vidyarambha::Muhurtha (B.V.Raman)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- Non-resolving evidence (never resolves): VIDYARAMBHA-006

## upanayana

- Inputs used by executable checks: ayana
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: adhika_masa, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, karana, lagna, panchaka, pitru_paksha, procedure, ritual_direction, ritual_location, scope, sequence, yoga | STATED: abhijit, age, apavada, ayana, chandra_bala, guru_shukra_asta, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, regional, ritu, tara_bala, time_of_day, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### upanayana::Narada Samhita (Jyotisha)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: ayana (string, enumerated name)
Variant group P3-C01 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P3-C01 — options: A=VIVAH-032,UPANAYANA-041; B=VIVAH-014

- P8 UPANAYANA-038 [EXECUTABLE]: IF ayana ∈ {Uttarayana} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Samhita (Jyotisha) 24.4
- BLOCKED UPANAYANA-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 24.3
- BLOCKED UPANAYANA-037 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 24.4
- BLOCKED UPANAYANA-039 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 22.4; printed126/PDF136
- BLOCKED UPANAYANA-040 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 6.9
- BLOCKED UPANAYANA-041 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=abhijit — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 29.144; printed181/PDF191
- BLOCKED UPANAYANA-042 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 29.145; printed181/PDF191
- BLOCKED UPANAYANA-043 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 24.6; printed130/PDF140
- BLOCKED UPANAYANA-044 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 24.7; printed130/PDF140
- BLOCKED UPANAYANA-045 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 24.8–10; printed130/PDF140
- BLOCKED UPANAYANA-046 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 24.13; printed131/PDF141
- BLOCKED UPANAYANA-047 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 24.10–11; printed131/PDF141
- BLOCKED UPANAYANA-048 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 24.11; printed131/PDF141
- BLOCKED UPANAYANA-049 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 24.12; printed131/PDF141
- BLOCKED UPANAYANA-050 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 6.23–25; printed72/PDF82

### upanayana::Asvalayana Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED UPANAYANA-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Asvalayana Grhyasutra1.19.1–2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- Non-gating (kept, not evaluated): UPANAYANA-014, UPANAYANA-015
- Non-resolving evidence (never resolves): UPANAYANA-010, UPANAYANA-011, UPANAYANA-012

### upanayana::BaudhayanaDharmasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED UPANAYANA-020 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: BaudhayanaDharmasutra1.2.3.7–9; GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions
- BLOCKED UPANAYANA-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ritu — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: BaudhayanaDharmasutra1.2.3.10; GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions
- BLOCKED UPANAYANA-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ritu — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: BaudhayanaDharmasutra1.2.3.10; GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions
- BLOCKED UPANAYANA-023 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ritu — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: BaudhayanaDharmasutra1.2.3.10; GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions

### upanayana::Manusmrti::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED UPANAYANA-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Manusmrti2.36; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992)
- BLOCKED UPANAYANA-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Manusmrti2.36; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992)
- BLOCKED UPANAYANA-019 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Manusmrti2.36; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992)

### upanayana::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P2-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P2-C05 — options: RAMAN_CHECKED_LIST=UPANAYANA-008-P3C01,UPANAYANA-008-P3C02,UPANAYANA-008-P3C03,UPANAYANA-008-P3C04; MC_TYPED_LIST=UPANAYANA-002-P3C01,UPANAYANA-002-P3C02,UPANAYANA-002-P3C03

- BLOCKED UPANAYANA-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.39
- BLOCKED UPANAYANA-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.40
- BLOCKED UPANAYANA-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.40
- BLOCKED UPANAYANA-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.40
- BLOCKED UPANAYANA-003-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.40,48
- BLOCKED UPANAYANA-003-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.40,48
- BLOCKED UPANAYANA-003-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.40,48
- BLOCKED UPANAYANA-003-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.40,48
- BLOCKED UPANAYANA-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.40
- BLOCKED UPANAYANA-005-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.41–47
- BLOCKED UPANAYANA-005-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.41–47
- BLOCKED UPANAYANA-005-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.41–47
- BLOCKED UPANAYANA-005-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.41–47
- BLOCKED UPANAYANA-005-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.41–47
- BLOCKED UPANAYANA-005-P3C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada switches=include_adjacent_verse_tags — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.41–47
- BLOCKED UPANAYANA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.45
- BLOCKED UPANAYANA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.56

### upanayana::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED UPANAYANA-028 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 4.27

### upanayana::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P3-C05 (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P3-C05 — options: A=UPANAYANA-029,UPANAYANA-030,UPANAYANA-031; B=UPANAYANA-032,UPANAYANA-033,UPANAYANA-034

- BLOCKED UPANAYANA-029 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.96
- BLOCKED UPANAYANA-030 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.98
- BLOCKED UPANAYANA-031 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.98
- BLOCKED UPANAYANA-032 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.106
- BLOCKED UPANAYANA-033 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.106
- BLOCKED UPANAYANA-034 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.106
- BLOCKED UPANAYANA-035 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.115

### upanayana::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P2-C05 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P2-C05 — options: RAMAN_CHECKED_LIST=UPANAYANA-008-P3C01,UPANAYANA-008-P3C02,UPANAYANA-008-P3C03,UPANAYANA-008-P3C04; MC_TYPED_LIST=UPANAYANA-002-P3C01,UPANAYANA-002-P3C02,UPANAYANA-002-P3C03
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- BLOCKED UPANAYANA-008-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, VIII pp.64–65
- BLOCKED UPANAYANA-008-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, VIII pp.64–65
- BLOCKED UPANAYANA-008-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, VIII pp.64–65
- BLOCKED UPANAYANA-008-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, VIII pp.64–65
- BLOCKED UPANAYANA-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman Muhurtha first-edition1948, printed65/PDF68
- Non-resolving evidence (never resolves): UPANAYANA-025, UPANAYANA-026, UPANAYANA-027

### upanayana::Sankhayana Grhyasutra::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): UPANAYANA-016

### upanayana::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): UPANAYANA-024

## keshanta

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: age, apavada | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### keshanta::Apastamba Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED KESHANTA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Apastamba Grhyasutra16.12; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries
- BLOCKED KESHANTA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Apastamba Grhyasutra16.12; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries

### keshanta::Asvalayana Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED KESHANTA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Asvalayana Grhyasutra1.18.1–3; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- Non-resolving evidence (never resolves): KESHANTA-003, KESHANTA-004, KESHANTA-005

### keshanta::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED KESHANTA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.60
- BLOCKED KESHANTA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.60
- BLOCKED KESHANTA-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.60

### keshanta::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED KESHANTA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.116
- BLOCKED KESHANTA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.116

### keshanta::Sankhayana Grhyasutra::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): KESHANTA-009

## samavartana

- Inputs used by executable checks: ayana, vara
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, karana, lagna, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, time_of_day, yoga | STATED: apavada, ayana, chandra_bala, guru_shukra_asta, nakshatra, tara_bala, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### samavartana::Narada Samhita (Jyotisha)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: ayana (string, enumerated name); vara (string, enumerated name)

- P8 SAMAVARTANA-007 [EXECUTABLE]: IF ayana ∈ {Uttarayana} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Samhita (Jyotisha) 26.1; printed140/PDF150
- P8 SAMAVARTANA-009 [EXECUTABLE]: IF vara ∈ {Sunday, Monday, Thursday, Friday, Wednesday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Narada Samhita (Jyotisha) 26.2; printed140/PDF150
- BLOCKED SAMAVARTANA-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 26.1; printed140/PDF150
- BLOCKED SAMAVARTANA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 26.2; printed140/PDF150
- BLOCKED SAMAVARTANA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 26.3; printed140/PDF150
- BLOCKED SAMAVARTANA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 26.3–4; printed140/PDF150
- Non-gating (kept, not evaluated): SAMAVARTANA-006

### samavartana::Hiranyakesi Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED SAMAVARTANA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Hiranyakesi Grhyasutra 1.3.9.3

### samavartana::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group C03_SAMAVARTANA (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C03 — options: MC_IMPORTED_DAY=SAMAVARTANA-001; NS_SURESHVARA=SAMAVARTANA-002-P3C01,SAMAVARTANA-002-P3C02,SAMAVARTANA-002-P3C03,SAMAVARTANA-002-P3C04

- BLOCKED SAMAVARTANA-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.60

### samavartana::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED SAMAVARTANA-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.116

### samavartana::Nirnayasindhu::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group C03_SAMAVARTANA (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C03 — options: MC_IMPORTED_DAY=SAMAVARTANA-001; NS_SURESHVARA=SAMAVARTANA-002-P3C01,SAMAVARTANA-002-P3C02,SAMAVARTANA-002-P3C03,SAMAVARTANA-002-P3C04

- BLOCKED SAMAVARTANA-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Samavartana, Sureshvara
- BLOCKED SAMAVARTANA-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Samavartana, Sureshvara
- BLOCKED SAMAVARTANA-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Samavartana, Sureshvara
- BLOCKED SAMAVARTANA-002-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Samavartana, Sureshvara
- BLOCKED SAMAVARTANA-003-P3C01 NON_EXECUTABLE/AMBIGUOUS_TERM factor=hora — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Vasishtha / Sudarshana
- BLOCKED SAMAVARTANA-003-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Vasishtha / Sudarshana

## bhoomi_pujan_shilanyas

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, vara, yoga | STATED: adhika_masa, apavada, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, panchaka, tithi | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### bhoomi_pujan_shilanyas::Agni Purana::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED BHOOMI_PUJAN_SHILANYAS-023 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 121.37
- BLOCKED BHOOMI_PUJAN_SHILANYAS-024 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 121.38
- BLOCKED BHOOMI_PUJAN_SHILANYAS-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=adhika_masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 121.39–40

### bhoomi_pujan_shilanyas::Bharadvaja Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED BHOOMI_PUJAN_SHILANYAS-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Bharadvaja Grhyasutra 2.3.1

### bhoomi_pujan_shilanyas::Hiranyakesi Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED BHOOMI_PUJAN_SHILANYAS-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Hiranyakesi Grhyasutra 1.8.27.1

### bhoomi_pujan_shilanyas::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED BHOOMI_PUJAN_SHILANYAS-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 12.15
- BLOCKED BHOOMI_PUJAN_SHILANYAS-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 12.18
- BLOCKED BHOOMI_PUJAN_SHILANYAS-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 12.15–17
- BLOCKED BHOOMI_PUJAN_SHILANYAS-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 12.13–14,19

### bhoomi_pujan_shilanyas::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED BHOOMI_PUJAN_SHILANYAS-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 4.27

### bhoomi_pujan_shilanyas::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- BLOCKED BHOOMI_PUJAN_SHILANYAS-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=panchaka — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman MuhurthaIII printed21/PDF26
- BLOCKED BHOOMI_PUJAN_SHILANYAS-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=panchaka — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman MuhurthaIII printed21/PDF26

### bhoomi_pujan_shilanyas::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED BHOOMI_PUJAN_SHILANYAS-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.558–559
- BLOCKED BHOOMI_PUJAN_SHILANYAS-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.577–578

### bhoomi_pujan_shilanyas::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED BHOOMI_PUJAN_SHILANYAS-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 6.14
- BLOCKED BHOOMI_PUJAN_SHILANYAS-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 31.24; printed195/PDF205
- BLOCKED BHOOMI_PUJAN_SHILANYAS-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 31.42; printed199/PDF209
- BLOCKED BHOOMI_PUJAN_SHILANYAS-015 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 31.44; printed199/PDF209
- Non-gating (kept, not evaluated): BHOOMI_PUJAN_SHILANYAS-014, BHOOMI_PUJAN_SHILANYAS-016

### bhoomi_pujan_shilanyas::Nirnayasindhu::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED BHOOMI_PUJAN_SHILANYAS-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Grharambha, named quotations
- BLOCKED BHOOMI_PUJAN_SHILANYAS-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Kaladarsha / Karanatantra

### bhoomi_pujan_shilanyas::Paraskara Grhyasutra (with Parisista)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED BHOOMI_PUJAN_SHILANYAS-019 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Paraskara Grhyasutra (with Parisista) 3.4.2

### bhoomi_pujan_shilanyas::Apastamba Grhyasutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): BHOOMI_PUJAN_SHILANYAS-007

### bhoomi_pujan_shilanyas::Gobhila Grhyasutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): BHOOMI_PUJAN_SHILANYAS-020

## vastu_shanti

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, masa, other_doshas, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: apavada, lagna_shuddhi, nakshatra, paksha | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### vastu_shanti::Jaiminiya Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED VASTU_SHANTI-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Jaiminiya Grhyasutra JaimGS_2.6

### vastu_shanti::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED VASTU_SHANTI-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 13.3
- BLOCKED VASTU_SHANTI-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 13.3
- BLOCKED VASTU_SHANTI-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 13.3

### vastu_shanti::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED VASTU_SHANTI-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 22.26–27
- Non-gating (kept, not evaluated): VASTU_SHANTI-006

### vastu_shanti::Nirnayasindhu::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED VASTU_SHANTI-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Matsya quote

### vastu_shanti::Apastamba Grhyasutra::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): VASTU_SHANTI-004

### vastu_shanti::Kamika Agama, Purva::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): VASTU_SHANTI-007

## property_purchase

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: lagna, lagna_shuddhi, nakshatra, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### property_purchase::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P3-C10 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P3-C10 — options: A=PROPERTY_PURCHASE-007,PROPERTY_PURCHASE-008; B=PROPERTY_PURCHASE-001-P3C01,PROPERTY_PURCHASE-001-P3C02

- BLOCKED PROPERTY_PURCHASE-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.120
- BLOCKED PROPERTY_PURCHASE-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.120
- BLOCKED PROPERTY_PURCHASE-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.121

### property_purchase::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group C11_TUESDAY_LAND (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C11 — options: KP_TRANSLATION_ALLOW=PROPERTY_PURCHASE-001-P3C01,PROPERTY_PURCHASE-001-P3C02,PROPERTY_PURCHASE-005; RAMAN_OCR_REJECT=PROPERTY_PURCHASE-002-P3C01,PROPERTY_PURCHASE-002-P3C02
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- BLOCKED PROPERTY_PURCHASE-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-003-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-003-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-004-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-004-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-004-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-004-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-004-C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-004-C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- Non-resolving evidence (never resolves): PROPERTY_PURCHASE-006

### property_purchase::Kalaprakasika::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): PROPERTY_PURCHASE-005, PROPERTY_PURCHASE-001-P3C01, PROPERTY_PURCHASE-001-P3C02

## vehicle_purchase

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, other_doshas, paksha, panchaka, procedure, regional, ritu, ritual_direction, ritual_location, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: nakshatra, pitru_paksha, scope | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### vehicle_purchase::Bharadvaja Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED VEHICLE_PURCHASE-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Bharadvaja Grhyasutra 2.29.1

### vehicle_purchase::Drik::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- BLOCKED VEHICLE_PURCHASE-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Drik vehicle purchase notes
- BLOCKED VEHICLE_PURCHASE-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Drik vehicle purchase notes
- BLOCKED VEHICLE_PURCHASE-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=pitru_paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Drik 2026 vehicle calendar

## gold_jewellery_purchase

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, nakshatra, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: other_doshas | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### gold_jewellery_purchase::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- BLOCKED GOLD_JEWELLERY_PURCHASE-001-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, X p.110–111
- BLOCKED GOLD_JEWELLERY_PURCHASE-001-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, X p.110–111

### gold_jewellery_purchase::Muhurta Chintamani::single::root — NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED
Verdict when evaluated: NOT_STATED.PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED.


## business_shop_opening

- Inputs used by executable checks: lagna.sign, tithi.ordinal, vara
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: lagna, lagna_shuddhi, nakshatra, other_doshas, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### business_shop_opening::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: lagna.sign (string, enumerated name); nakshatra.name (string, enumerated name); tithi.ordinal (integer, count / ordinal (see field name)); vara (string, enumerated name)

- P5 BUSINESS_SHOP_OPENING-001-P3C02 [EXECUTABLE]: IF tithi.ordinal ∈ {4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.17 — definitions: rikta→DEF-TITHI-RIKTA-MC [same_text] (MC 1.4 (Sanskrit Wikisource typed witness, frozen pass6/typed/mc_raw.txt))
- P5 BUSINESS_SHOP_OPENING-001-P3C03 [EXECUTABLE]: IF vara ∈ {Tuesday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.17
- P5 BUSINESS_SHOP_OPENING-001-P3C04 [EXECUTABLE]: IF lagna.sign ∈ {Aquarius} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.17
- P8 BUSINESS_SHOP_OPENING-001-P3C01 [PARTIAL]: IF (nakshatra.name ∈ {Anuradha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.17 — definitions: dhruva→DEF-STAR-DHRUVA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); kshipra→DEF-STAR-KSHIPRA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness))
- BLOCKED BUSINESS_SHOP_OPENING-001-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.17
- BLOCKED BUSINESS_SHOP_OPENING-001-P3C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.17
- BLOCKED BUSINESS_SHOP_OPENING-001-P3C07 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.17

### business_shop_opening::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- BLOCKED BUSINESS_SHOP_OPENING-002-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, X p.112
- BLOCKED BUSINESS_SHOP_OPENING-002-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, X p.112
- BLOCKED BUSINESS_SHOP_OPENING-002-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, X p.112
- BLOCKED BUSINESS_SHOP_OPENING-002-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, X p.112
- BLOCKED BUSINESS_SHOP_OPENING-002-C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, X p.112
- BLOCKED BUSINESS_SHOP_OPENING-002-C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, X p.112
- BLOCKED BUSINESS_SHOP_OPENING-002-C07 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, X p.112
- BLOCKED BUSINESS_SHOP_OPENING-002-C08 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, X p.112

### business_shop_opening::Muhurta Ganapati::1910_claimed_typed::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): BUSINESS_SHOP_OPENING-003

## new_job

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, paksha, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, yoga | STATED: lagna, lagna_shuddhi, nakshatra, other_doshas, panchaka, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### new_job::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Inputs: nakshatra.name (string, enumerated name)

- P8 NEW_JOB-001 [PARTIAL]: IF (nakshatra.name ∈ {Anuradha} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.26 — definitions: kshipra→DEF-STAR-KSHIPRA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness))
- BLOCKED NEW_JOB-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.26
- BLOCKED NEW_JOB-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.26
- BLOCKED NEW_JOB-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.26
- BLOCKED NEW_JOB-002-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.26

### new_job::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED NEW_JOB-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.70
- BLOCKED NEW_JOB-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.70

### new_job::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- BLOCKED NEW_JOB-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=panchaka — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman MuhurthaIII printed21/PDF26

## contracts

- Inputs used by executable checks: karana.name, nakshatra.name, scope.stage, tithi.ordinal
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, lagna, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: karana, lagna_shuddhi, nakshatra, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### contracts::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Stages: sandhana_friendship_alliance
Inputs: karana.name (string, enumerated name); nakshatra.name (string, enumerated name); scope.stage (string, enumerated name); tithi.ordinal (integer, count / ordinal (see field name))

- P8 CONTRACTS-003 [EXECUTABLE]: IF nakshatra.name ∈ {Pushya, Anuradha, PurvaPhalguni} THEN RECOMMEND — applies when scope.stage ∈ {sandhana_friendship_alliance} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162
- P8 CONTRACTS-004 [EXECUTABLE]: IF tithi.ordinal ∈ {8, 12} THEN RECOMMEND — applies when scope.stage ∈ {sandhana_friendship_alliance} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162
- P8 CONTRACTS-005 [EXECUTABLE]: IF karana.name ∈ {Taitila} THEN RECOMMEND — applies when scope.stage ∈ {sandhana_friendship_alliance} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162
- BLOCKED CONTRACTS-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162
- BLOCKED CONTRACTS-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162
- Non-gating (kept, not evaluated): CONTRACTS-021

### contracts::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED CONTRACTS-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 4.34

### contracts::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED CONTRACTS-023 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.95
- BLOCKED CONTRACTS-024 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=karana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.95
- BLOCKED CONTRACTS-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.95
- BLOCKED CONTRACTS-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.95

### contracts::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED CONTRACTS-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 6.8

### contracts::Brhat Samhita (Varahamihira)::single::root — NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED
Verdict when evaluated: NOT_STATED.PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED.


### contracts::Editorial disambiguation based on MC::single::root — NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED
Verdict when evaluated: NOT_STATED.PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED.


### contracts::Muhurtha (B.V.Raman)::single::root — NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED
Verdict when evaluated: NOT_STATED.PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).


### contracts::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) quoting Kasyapasamhita::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.
Mediated quotation: a separate profile, never combined with the host text (J-15).

- Non-resolving evidence (never resolves): CONTRACTS-020

### contracts::Yajnavalkya Smrti::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): CONTRACTS-012, CONTRACTS-013, CONTRACTS-014, CONTRACTS-015, CONTRACTS-016

## surgery_medical

- Inputs used by executable checks: lagna.sign, nakshatra.name, tithi.ordinal
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: chandra_bala, lagna, lagna_shuddhi, nakshatra, other_doshas, paksha, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### surgery_medical::Kalaprakasika::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: lagna.sign (string, enumerated name); nakshatra.name (string, enumerated name); tithi.ordinal (integer, count / ordinal (see field name))

- P8 SURGERY_MEDICAL-001-P3C04 [EXECUTABLE]: IF nakshatra.name ∈ {Ardra, Jyeshtha, Ashlesha, Mula} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.162
- P8 SURGERY_MEDICAL-001-P3C05 [EXECUTABLE]: IF tithi.ordinal ∈ {4, 9, 14} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.162
- P8 SURGERY_MEDICAL-001-P3C06 [EXECUTABLE]: IF lagna.sign ∈ {Aries, Cancer, Virgo, Taurus} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.162
- BLOCKED SURGERY_MEDICAL-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.162
- BLOCKED SURGERY_MEDICAL-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.162
- BLOCKED SURGERY_MEDICAL-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.162

### surgery_medical::Muhurtha (B.V.Raman)::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: tithi.ordinal (integer, count / ordinal (see field name))
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- P8 SURGERY_MEDICAL-005 [EXECUTABLE]: IF tithi.ordinal ∈ {4, 9, 14} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Raman Muhurtha first-edition1948, printed167/PDF155
- BLOCKED SURGERY_MEDICAL-002-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XV p.167
- BLOCKED SURGERY_MEDICAL-002-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XV p.167
- BLOCKED SURGERY_MEDICAL-002-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XV p.167
- BLOCKED SURGERY_MEDICAL-002-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XV p.167
- BLOCKED SURGERY_MEDICAL-003-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XV pp.167–168
- BLOCKED SURGERY_MEDICAL-003-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XV pp.167–168
- BLOCKED SURGERY_MEDICAL-003-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XV pp.167–168
- BLOCKED SURGERY_MEDICAL-003-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XV pp.167–168
- BLOCKED SURGERY_MEDICAL-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman Muhurtha first-edition1948, printed167/PDF155
- BLOCKED SURGERY_MEDICAL-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman Muhurtha first-edition1948, printed167/PDF155

### surgery_medical::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED SURGERY_MEDICAL-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.164
- BLOCKED SURGERY_MEDICAL-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.165 bloodletting
- BLOCKED SURGERY_MEDICAL-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.165 purging/vomiting

## starting_medicine

- Inputs used by executable checks: lagna.sign, nakshatra.name, vara
- Complete profiles (default switches): starting_medicine::Nirnayasindhu::single::root
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, time_of_day, tithi, yoga | STATED: lagna, lagna_shuddhi, nakshatra, tara_bala, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### starting_medicine::Nirnayasindhu::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Inputs: nakshatra.name (string, enumerated name); vara (string, enumerated name)

- P8 STARTING_MEDICINE-002-P3C01 [EXECUTABLE]: IF nakshatra.name ∈ {Mula, Anuradha, Mrigashira, Pushya, Punarvasu, Revati, Ashvini, Shravana, Jyeshtha, Hasta, Chitra, Swati} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Nirnayasindhu III purvardha, Bheshaja, Candeshvara
- P8 STARTING_MEDICINE-002-P3C02 [EXECUTABLE]: IF vara ∈ {Thursday, Friday, Monday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Nirnayasindhu III purvardha, Bheshaja, Candeshvara

### starting_medicine::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: lagna.sign (string, enumerated name); nakshatra.name (string, enumerated name)

- P8 STARTING_MEDICINE-001-P3C01 [PARTIAL]: IF (nakshatra.name ∈ {Mula, Swati, Punarvasu, Shravana, Dhanishtha, Shatabhisha} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value]) OR (nakshatra.name ∈ {Mrigashira, Chitra, Anuradha} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Revati} | OFF→ NOT_STATED[अन्त्य: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-MRIDU-MC: token अन्त्य decodes only via T-VMO-246,T-NS-74-gloss]])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.15 — definitions: laghu→DEF-STAR-KSHIPRA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); mridu→DEF-STAR-MRIDU-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); chara→DEF-STAR-CHARA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness))
- P8 STARTING_MEDICINE-001-P3C02 [EXECUTABLE]: IF lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.15 — definitions: dual→DEF-SIGN-UBHAYA_SIGN-PD [same_tradition] (Muhurta Chintamani with Piyushadhara (Govinda) and Pitambara, archive.org djvu OCR (frozen pass2/piyushadhara_djvu.txt) — commentary: "'मीनचाप' इत्यादिना द्विस्वभावराशयो निषिद्धाः" (by "मीनचाप…" the dual signs are prohibited))
- BLOCKED STARTING_MEDICINE-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.15
- BLOCKED STARTING_MEDICINE-001-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.15
- BLOCKED STARTING_MEDICINE-001-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.15

### starting_medicine::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: lagna.sign (string, enumerated name); vara (string, enumerated name)

- P8 STARTING_MEDICINE-006 [EXECUTABLE] switches=include_cross_source_definitions: IF SWITCH[include_cross_source_definitions: ON→ lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} | OFF→ NOT_STATED[ubhaya_sign: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]] THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 11.160 — definitions: dual→DEF-SIGN-UBHAYA_SIGN-JN/DEF-SIGN-UBHAYA_SIGN-PD/DEF-SIGN-UBHAYA_SIGN-VM [cross_source] (Jyotirnibandha (Anandashram 85), lagna section v.26, quoting Jyotishprakasha: "चरस्थिरद्विस्वभावा मेषाद्या राशयः क्रमात्" (OCR "योतिष्यकाशे-चरस्थिरद्विस्वभावा मेषाद्या रायः क्रमात्‌"); Muhurta Chintamani with Piyushadhara (Govinda) and Pitambara, archive.org djvu OCR (frozen pass2/piyushadhara_djvu.txt) — commentary: "'मीनचाप' इत्यादिना द्विस्वभावराशयो निषिद्धाः" (by "मीनचाप…" the dual signs are prohibited); Vidyamadhaviya 1.17 root (DLI 2015.325850))
- P8 STARTING_MEDICINE-007 [EXECUTABLE]: IF vara ∈ {Wednesday, Monday, Friday, Thursday, Sunday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 11.160
- BLOCKED STARTING_MEDICINE-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.159
- BLOCKED STARTING_MEDICINE-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.160

### starting_medicine::Kalaprakasika::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED STARTING_MEDICINE-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI pp.160–162

### starting_medicine::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED STARTING_MEDICINE-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 4.31

### starting_medicine::Narada Samhita (Jyotisha)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): STARTING_MEDICINE-009

## sowing

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, yoga | STATED: nakshatra, other_doshas, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### sowing::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED SOWING-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.28–29
- BLOCKED SOWING-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.28–29
- BLOCKED SOWING-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.29

### sowing::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED SOWING-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 4.36

### sowing::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED SOWING-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.132–133
- BLOCKED SOWING-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.133–134

### sowing::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED SOWING-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 6.42

### sowing::Brhat Samhita (Varahamihira)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): SOWING-003

### sowing::Nirnayasindhu::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): SOWING-004-P3C01, SOWING-004-P3C02, SOWING-004-P3C03

## harvest

- Inputs used by executable checks: tithi.ordinal, vara
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: lagna, nakshatra, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### harvest::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: lagna.degree_in_sign (exact, degree of arc within the lagna sign (exact rational, 0 <= d < 30)); lagna.sign (string, enumerated name); tithi.ordinal (integer, count / ordinal (see field name)); vara (string, enumerated name)
Variant group P4C-DEFVAR-HARVEST-001-P3C02 (DEFINITION_VARIANT, UNRESOLVED, default ALL_UNRESOLVED): Fixed lagna for harvesting. — options: sthira_sign=JN+VM=HARVEST-001-P3C02; sthira_sign=SPLIT=HARVEST-001-P3C02

- P5 HARVEST-001-P3C03 [EXECUTABLE]: IF vara ∈ {Saturday, Tuesday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.31
- P5 HARVEST-001-P3C04 [EXECUTABLE]: IF tithi.ordinal ∈ {4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.31 — definitions: rikta→DEF-TITHI-RIKTA-MC [same_text] (MC 1.4 (Sanskrit Wikisource typed witness, frozen pass6/typed/mc_raw.txt))
- P8 HARVEST-001-P3C02 [PARTIAL]: IF NOT_STATED[sthira_sign: DEFINITION_VARIANTS_UNRESOLVED_WITHOUT_EXPANSION: conflicting classical definitions; evaluated per alternative] THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.31 — alternatives: sthira_sign=JN+VM: SWITCH[include_cross_source_definitions: ON→ lagna.sign ∈ {Taurus, Leo, Scorpio, Aquarius} | OFF→ NOT_STATED[sthira_sign: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]; sthira_sign=SPLIT: SWITCH[include_cross_source_definitions: ON→ (lagna.sign ∈ {Taurus, Leo, Scorpio, Aquarius} OR SWITCH[include_cross_source_definitions: ON→ ((lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} AND lagna.degree_in_sign < 15/1 (exact)) OR (lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} AND lagna.degree_in_sign = 15/1 (exact) AND NOT_STATED[dual-sign half boundary: BOUNDARY_POINT_NOT_STATED:DEF-SIGN-STHIRA_SIGN-VM-SPLIT: whether degree 15 of a dual sign belongs to the first or the second half is not stated])) | OFF→ (lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} AND NOT_STATED[dual-sign half: SIGN_LENGTH_CROSS_SOURCE_SWITCHED_OFF:DEF-SIGN-STHIRA_SIGN-VM-SPLIT: the 30-bhaga sign length is stated only in other works (W-MM-comm-rashi30, W-MM-comm-rashi30-kh1904, W-MM-comm-rashi30-ia2021, W-MM-comm-hora15-ia2021, W-VVS-6.95); include_cross_source_definitions=false])]) | OFF→ NOT_STATED[sthira_sign: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]] — definitions: fixed→DEF-SIGN-STHIRA_SIGN-JN/DEF-SIGN-STHIRA_SIGN-VM/DEF-SIGN-STHIRA_SIGN-VM-SPLIT [cross_source] (Jyotirnibandha (Anandashram 85), lagna section v.26, quoting Jyotishprakasha: "चरस्थिरद्विस्वभावा मेषाद्या राशयः क्रमात्" (OCR "योतिष्यकाशे-चरस्थिरद्विस्वभावा मेषाद्या रायः क्रमात्‌"); Vidyamadhaviya 1.17 root (DLI 2015.325850); Vidyamadhaviya 1.17, Vishnusharma Muhurtadipika commentary, leaf 59 = printed 29 — PASS7D page transcription)
- BLOCKED HARVEST-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.31
- BLOCKED HARVEST-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.31–33

### harvest::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED HARVEST-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.139
- BLOCKED HARVEST-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.139

### harvest::Nirnayasindhu::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): HARVEST-003-P3C01, HARVEST-003-P3C02, HARVEST-003-P3C03

## well_digging

- Inputs used by executable checks: lagna.sign, nakshatra.name, vara
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: chandra_bala, lagna, lagna_shuddhi, nakshatra, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### well_digging::Nirnayasindhu::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: lagna.sign (string, enumerated name); nakshatra.name (string, enumerated name); vara (string, enumerated name)

- P8 WELL_DIGGING-003-P3C01 [EXECUTABLE]: IF nakshatra.name ∈ {Hasta, Shatabhisha, Revati, Shravana, Magha, Anuradha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini, Pushya} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Nirnayasindhu III purvardha, Kshudrakala, Varaha
- P8 WELL_DIGGING-003-P3C03 [EXECUTABLE]: IF vara ∈ {Monday, Wednesday, Thursday, Friday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Nirnayasindhu III purvardha, Kshudrakala, Varaha
- P8 WELL_DIGGING-003-P3C05 [EXECUTABLE]: IF lagna.sign ∈ {Taurus, Capricorn, Cancer, Aquarius, Pisces} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Nirnayasindhu III purvardha, Kshudrakala, Varaha
- BLOCKED WELL_DIGGING-003-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Kshudrakala, Varaha
- BLOCKED WELL_DIGGING-003-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Kshudrakala, Varaha
- BLOCKED WELL_DIGGING-003-P3C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Kshudrakala, Varaha
- Non-resolving evidence (never resolves): WELL_DIGGING-004

### well_digging::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED WELL_DIGGING-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.25
- BLOCKED WELL_DIGGING-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.25
- BLOCKED WELL_DIGGING-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.25
- BLOCKED WELL_DIGGING-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.25
- BLOCKED WELL_DIGGING-002-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.25

### well_digging::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED WELL_DIGGING-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 4.34

### well_digging::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED WELL_DIGGING-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.106–107

### well_digging::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED WELL_DIGGING-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 6.4; printed68/PDF78

## idol_pratishtha

- Inputs used by executable checks: ayana, masa.name, paksha
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, karana, other_doshas, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, time_of_day, yoga | STATED: apavada, ayana, chandra_bala, guru_shukra_asta, lagna, lagna_shuddhi, masa, nakshatra, paksha, tara_bala, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### idol_pratishtha::Matsya Purana::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: paksha (string, enumerated name)
Variant group P3-C08 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P3-C08 — options: A=IDOL_PRATISHTHA-014,IDOL_PRATISHTHA-015,IDOL_PRATISHTHA-016,IDOL_PRATISHTHA-017,IDOL_PRATISHTHA-018,IDOL_PRATISHTHA-019,IDOL_PRATISHTHA-020; B=IDOL_PRATISHTHA-008,IDOL_PRATISHTHA-009,IDOL_PRATISHTHA-012,IDOL_PRATISHTHA-013,IDOL_PRATISHTHA-010,IDOL_PRATISHTHA-011,IDOL_PRATISHTHA-043,IDOL_PRATISHTHA-044

- P8 IDOL_PRATISHTHA-015 [EXECUTABLE]: IF paksha ∈ {Shukla} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Matsya Purana 264.4
- BLOCKED IDOL_PRATISHTHA-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Matsya Purana 264.3
- BLOCKED IDOL_PRATISHTHA-016 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Matsya Purana 264.4
- BLOCKED IDOL_PRATISHTHA-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Matsya Purana 264.4–5
- BLOCKED IDOL_PRATISHTHA-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Matsya Purana 264.8
- Non-gating (kept, not evaluated): IDOL_PRATISHTHA-019, IDOL_PRATISHTHA-020

### idol_pratishtha::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: ayana (string, enumerated name); paksha (string, enumerated name)
Variant group C13_INSTALLATION_AYANA (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C13 — options: MC_UTTARAYANA=IDOL_PRATISHTHA-001-P3C01,IDOL_PRATISHTHA-001-P3C02,IDOL_PRATISHTHA-001-P3C03,IDOL_PRATISHTHA-001-P3C04; NS_VAIKHANASA_SCOPE=IDOL_PRATISHTHA-005

- P8 IDOL_PRATISHTHA-001-P3C01 [EXECUTABLE]: IF ayana ∈ {Uttarayana} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.61
- P8 IDOL_PRATISHTHA-001-P3C03 [EXECUTABLE]: IF paksha ∈ {Shukla} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.61
- BLOCKED IDOL_PRATISHTHA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.61
- BLOCKED IDOL_PRATISHTHA-001-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.61
- BLOCKED IDOL_PRATISHTHA-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.62–63
- Non-resolving evidence (never resolves): IDOL_PRATISHTHA-002-P3C01, IDOL_PRATISHTHA-002-P3C02, IDOL_PRATISHTHA-002-P3C03, IDOL_PRATISHTHA-002-P3C04

### idol_pratishtha::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: paksha (string, enumerated name)
Variant group P3-C08 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P3-C08 — options: A=IDOL_PRATISHTHA-014,IDOL_PRATISHTHA-015,IDOL_PRATISHTHA-016,IDOL_PRATISHTHA-017,IDOL_PRATISHTHA-018,IDOL_PRATISHTHA-019,IDOL_PRATISHTHA-020; B=IDOL_PRATISHTHA-008,IDOL_PRATISHTHA-009,IDOL_PRATISHTHA-012,IDOL_PRATISHTHA-013,IDOL_PRATISHTHA-010,IDOL_PRATISHTHA-011,IDOL_PRATISHTHA-043,IDOL_PRATISHTHA-044

- P8 IDOL_PRATISHTHA-011 [EXECUTABLE]: IF paksha ∈ {Shukla} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 23.2
- BLOCKED IDOL_PRATISHTHA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 23.1
- BLOCKED IDOL_PRATISHTHA-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 23.1
- BLOCKED IDOL_PRATISHTHA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 23.2
- BLOCKED IDOL_PRATISHTHA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 23.12
- BLOCKED IDOL_PRATISHTHA-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 23.10

### idol_pratishtha::Nirnayasindhu::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: masa.name (string, enumerated name)
Variant group C12_CHAITRA_INSTALLATION (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C12 — options: NS_MATSYA=IDOL_PRATISHTHA-004-P3C01,IDOL_PRATISHTHA-004-P3C02,IDOL_PRATISHTHA-004-P3C03; NS_NARADA=IDOL_PRATISHTHA-004-P3C01,IDOL_PRATISHTHA-004-P3C02,IDOL_PRATISHTHA-004-P3C03
Variant group C13_INSTALLATION_AYANA (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C13 — options: MC_UTTARAYANA=IDOL_PRATISHTHA-001-P3C01,IDOL_PRATISHTHA-001-P3C02,IDOL_PRATISHTHA-001-P3C03,IDOL_PRATISHTHA-001-P3C04; NS_VAIKHANASA_SCOPE=IDOL_PRATISHTHA-005

- P5 IDOL_PRATISHTHA-004-P3C02 [EXECUTABLE]: IF masa.name ∈ {Chaitra} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Nirnayasindhu III purvardha, Murtipratishtha, Matsya/Narada/Hemadri
- P8 IDOL_PRATISHTHA-004-P3C01 [EXECUTABLE]: IF masa.name ∈ {Chaitra, Phalguna, Jyeshtha, Vaishakha, Magha} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Nirnayasindhu III purvardha, Murtipratishtha, Matsya/Narada/Hemadri
- BLOCKED IDOL_PRATISHTHA-004-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Murtipratishtha, Matsya/Narada/Hemadri
- BLOCKED IDOL_PRATISHTHA-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Vaikhanasa via Madhaviya
- BLOCKED IDOL_PRATISHTHA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Matsya quoted

### idol_pratishtha::Agni Purana::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED IDOL_PRATISHTHA-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 95.1
- BLOCKED IDOL_PRATISHTHA-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 95.2
- BLOCKED IDOL_PRATISHTHA-023 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 95.2
- BLOCKED IDOL_PRATISHTHA-024 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 95.3
- BLOCKED IDOL_PRATISHTHA-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 95.3
- BLOCKED IDOL_PRATISHTHA-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 95.5
- BLOCKED IDOL_PRATISHTHA-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 95.15
- BLOCKED IDOL_PRATISHTHA-028 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Agni Purana 95.15
- Non-gating (kept, not evaluated): IDOL_PRATISHTHA-029, IDOL_PRATISHTHA-030

### idol_pratishtha::Kamika Agama, Purva::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED IDOL_PRATISHTHA-033 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kamika Agama, Purva 68/70.8
- BLOCKED IDOL_PRATISHTHA-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kamika Agama, Purva 68/70.32
- BLOCKED IDOL_PRATISHTHA-039 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kamika Agama, Purva 68/70.102–103
- Non-gating (kept, not evaluated): IDOL_PRATISHTHA-031, IDOL_PRATISHTHA-032, IDOL_PRATISHTHA-034, IDOL_PRATISHTHA-035, IDOL_PRATISHTHA-037, IDOL_PRATISHTHA-038

### idol_pratishtha::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED IDOL_PRATISHTHA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 4.37

### idol_pratishtha::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED IDOL_PRATISHTHA-055 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.524–525

### idol_pratishtha::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P3-C08 (CROSS_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P3-C08 — options: A=IDOL_PRATISHTHA-014,IDOL_PRATISHTHA-015,IDOL_PRATISHTHA-016,IDOL_PRATISHTHA-017,IDOL_PRATISHTHA-018,IDOL_PRATISHTHA-019,IDOL_PRATISHTHA-020; B=IDOL_PRATISHTHA-008,IDOL_PRATISHTHA-009,IDOL_PRATISHTHA-012,IDOL_PRATISHTHA-013,IDOL_PRATISHTHA-010,IDOL_PRATISHTHA-011,IDOL_PRATISHTHA-043,IDOL_PRATISHTHA-044

- BLOCKED IDOL_PRATISHTHA-040 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 6.9
- BLOCKED IDOL_PRATISHTHA-041 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 30.1; printed185/PDF195
- BLOCKED IDOL_PRATISHTHA-042 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 30.1; printed185/PDF195
- BLOCKED IDOL_PRATISHTHA-043 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 30.2; printed185/PDF195
- BLOCKED IDOL_PRATISHTHA-044 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 30.2; printed185/PDF195
- BLOCKED IDOL_PRATISHTHA-045 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 30.3–4; printed185/PDF195
- BLOCKED IDOL_PRATISHTHA-046 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 30.4–5; printed186/PDF196
- BLOCKED IDOL_PRATISHTHA-047 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 30.5; printed186/PDF196
- BLOCKED IDOL_PRATISHTHA-048 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 30.5; printed186/PDF196
- BLOCKED IDOL_PRATISHTHA-049 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 30.6; printed186/PDF196
- BLOCKED IDOL_PRATISHTHA-050 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 30.6; printed186/PDF196
- BLOCKED IDOL_PRATISHTHA-051 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 30.7; printed186/PDF196
- BLOCKED IDOL_PRATISHTHA-052 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 30.9; printed187/PDF197
- BLOCKED IDOL_PRATISHTHA-053 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 30.8–9; printed186/PDF196
- BLOCKED IDOL_PRATISHTHA-054 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 30.10; printed187/PDF197

## yajna_havan

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, masa, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, vara, yoga | STATED: apavada, ayana, lagna_shuddhi, nakshatra, other_doshas, time_of_day, tithi | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### yajna_havan::Asvalayana Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED YAJNA_HAVAN-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Asvalayana Grhyasutra1.2.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020

### yajna_havan::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED YAJNA_HAVAN-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.35–36
- BLOCKED YAJNA_HAVAN-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.35–36
- BLOCKED YAJNA_HAVAN-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.34–36
- BLOCKED YAJNA_HAVAN-003-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 9.1–3
- BLOCKED YAJNA_HAVAN-003-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 9.1–3
- BLOCKED YAJNA_HAVAN-003-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 9.1–3
- BLOCKED YAJNA_HAVAN-003-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 9.1–3

### yajna_havan::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED YAJNA_HAVAN-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.152
- BLOCKED YAJNA_HAVAN-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.153

### yajna_havan::Nirnayasindhu::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED YAJNA_HAVAN-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Kriyasara

### yajna_havan::Agni Purana::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): YAJNA_HAVAN-009, YAJNA_HAVAN-010

### yajna_havan::Kamika Agama, Purva::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): YAJNA_HAVAN-011

### yajna_havan::Muhurtha (B.V.Raman)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- Non-resolving evidence (never resolves): YAJNA_HAVAN-006

## diksha

- Inputs used by executable checks: vara
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, event_relative_day, ganda_moola, guru_shukra_asta, karana, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, sequence, time_of_day, yoga | STATED: apavada, eclipses, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, scope, tara_bala, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### diksha::Kalaprakasika::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: vara (string, enumerated name)
Variant group C10_MAGHA_DIKSHA (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C10 — options: KP_MAGHA_PRAISE=DIKSHA-001,DIKSHA-004; KP_MAGHA_REJECT=DIKSHA-001,DIKSHA-004

- P5 DIKSHA-003-P3C02 [EXECUTABLE]: IF vara ∈ {Tuesday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64
- BLOCKED DIKSHA-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–62
- BLOCKED DIKSHA-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–62
- BLOCKED DIKSHA-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–62
- BLOCKED DIKSHA-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–62
- BLOCKED DIKSHA-003-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64
- BLOCKED DIKSHA-003-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64
- BLOCKED DIKSHA-003-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64
- BLOCKED DIKSHA-003-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64
- BLOCKED DIKSHA-003-P3C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64
- BLOCKED DIKSHA-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika X printed61 / PDF91
- BLOCKED DIKSHA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika X printed62/PDF92

### diksha::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED DIKSHA-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.154
- BLOCKED DIKSHA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.154

## loans

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day | STATED: lagna, lagna_shuddhi, nakshatra, other_doshas, tithi, vara, yoga | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### loans::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED LOANS-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.27
- BLOCKED LOANS-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.27
- BLOCKED LOANS-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.27
- BLOCKED LOANS-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.27
- BLOCKED LOANS-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.27
- BLOCKED LOANS-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.27
- BLOCKED LOANS-002-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.27
- BLOCKED LOANS-002-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.27

### loans::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED LOANS-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.125
- BLOCKED LOANS-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.126
- BLOCKED LOANS-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.126
- BLOCKED LOANS-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.126
- BLOCKED LOANS-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.126
- BLOCKED LOANS-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.127

### loans::Muhurta Martanda (Narayana)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED LOANS-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Martanda, commentary to miscellaneous v14, printed128/PDF132

### loans::Muhurta Martanda miscellaneous v14 commentary::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED LOANS-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Martanda miscellaneous v14 commentary, printed128/PDF132

### loans::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- BLOCKED LOANS-003-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, X p.111
- BLOCKED LOANS-003-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, X p.111
- BLOCKED LOANS-004-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, X p.111
- BLOCKED LOANS-004-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, X p.111
- BLOCKED LOANS-004-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, X p.111

## legal_matters

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, yoga | STATED: apavada, lagna, lagna_shuddhi, nakshatra, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### legal_matters::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- BLOCKED LEGAL_MATTERS-001-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XVII p.176
- BLOCKED LEGAL_MATTERS-001-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XVII p.176
- BLOCKED LEGAL_MATTERS-002-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XVII p.176
- BLOCKED LEGAL_MATTERS-002-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XVII p.176
- BLOCKED LEGAL_MATTERS-002-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XVII p.176
- BLOCKED LEGAL_MATTERS-002-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XVII p.176
- BLOCKED LEGAL_MATTERS-002-C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XVII p.176

### legal_matters::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED LEGAL_MATTERS-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 6.11

## cradling

- Inputs used by executable checks: birth.civil_date, candidate.civil_date
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: event_relative_day, nakshatra, other_doshas, scope | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### cradling::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: birth.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian)); candidate.civil_date (civil_date, civil date YYYY-MM-DD (proleptic Gregorian))

- P8 CRADLING-001-P3C01 [EXECUTABLE]: IF birth.day_ordinal ∈ {32, 12, 16, 18, 10} THEN ALLOW — applies when — — endpoints: DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.14–15 — day count: event birth (birth.civil_date → candidate.civil_date), origin NOT_STATED → DUAL_READING A/B, "counting origin not stated in text", no default; diverging elapsed [9, 10, 11, 12, 15, 16, 17, 18, 31, 32]
- BLOCKED CRADLING-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.14–15
- BLOCKED CRADLING-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.14–15

### cradling::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED CRADLING-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.52
- BLOCKED CRADLING-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.53

## upaveshana

- Inputs used by executable checks: tithi.ordinal
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, vara, yoga | STATED: lagna_shuddhi, masa, nakshatra, tithi | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### upaveshana::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: nakshatra.name (string, enumerated name); tithi.ordinal (integer, count / ordinal (see field name))

- P5 UPAVESHANA-001-P3C04 [EXECUTABLE]: IF tithi.ordinal ∈ {4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.21 — definitions: rikta→DEF-TITHI-RIKTA-MC [same_text] (MC 1.4 (Sanskrit Wikisource typed witness, frozen pass6/typed/mc_raw.txt))
- P8 UPAVESHANA-001-P3C05 [PARTIAL]: IF (nakshatra.name ∈ {Mrigashira, Jyeshtha, Anuradha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 5.21 — definitions: dhruva→DEF-STAR-DHRUVA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); laghu→DEF-STAR-KSHIPRA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness))
- BLOCKED UPAVESHANA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.21
- BLOCKED UPAVESHANA-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.21
- Non-gating (kept, not evaluated): UPAVESHANA-001-P3C02

### upaveshana::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED UPAVESHANA-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.58
- BLOCKED UPAVESHANA-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 14.59
- Non-gating (kept, not evaluated): UPAVESHANA-004

## tree_planting

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: nakshatra | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### tree_planting::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Inputs: nakshatra.name (string, enumerated name)

- P8 TREE_PLANTING-001 [PARTIAL]: IF (nakshatra.name ∈ {Vishakha, Mula, Shatabhisha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini} OR (nakshatra.name ∈ {Mrigashira, Chitra, Anuradha} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Revati} | OFF→ NOT_STATED[अन्त्य: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-MRIDU-MC: token अन्त्य decodes only via T-VMO-246,T-NS-74-gloss]]) OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.13 — definitions: mridu→DEF-STAR-MRIDU-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); dhruva→DEF-STAR-DHRUVA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); kshipra→DEF-STAR-KSHIPRA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness))

### tree_planting::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED TREE_PLANTING-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 4.34

### tree_planting::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED TREE_PLANTING-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.108

### tree_planting::Nirnayasindhu::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED TREE_PLANTING-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Vrksaropana

## ploughing

- Inputs used by executable checks: tithi.ordinal, vara
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: chandra_bala, lagna, lagna_shuddhi, nakshatra, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### ploughing::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: nakshatra.name (string, enumerated name); tithi.ordinal (integer, count / ordinal (see field name)); vara (string, enumerated name)

- P5 PLOUGHING-001-P3C02 [EXECUTABLE]: IF vara ∈ {Sunday, Saturday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.28
- P5 PLOUGHING-002-P3C02 [EXECUTABLE]: IF tithi.ordinal ∈ {6, 4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.28 — definitions: rikta→DEF-TITHI-RIKTA-MC [same_text] (MC 1.4 (Sanskrit Wikisource typed witness, frozen pass6/typed/mc_raw.txt))
- P8 PLOUGHING-001-P3C01 [PARTIAL]: IF (nakshatra.name ∈ {Mula, Vishakha, Magha, Swati, Punarvasu, Shravana, Dhanishtha, Shatabhisha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini} OR (nakshatra.name ∈ {Mrigashira, Chitra, Anuradha} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Revati} | OFF→ NOT_STATED[अन्त्य: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-MRIDU-MC: token अन्त्य decodes only via T-VMO-246,T-NS-74-gloss]]) OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.28 — definitions: chara→DEF-STAR-CHARA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); dhruva→DEF-STAR-DHRUVA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); mridu→DEF-STAR-MRIDU-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); kshipra→DEF-STAR-KSHIPRA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness))
- BLOCKED PLOUGHING-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.28
- BLOCKED PLOUGHING-001-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.28
- BLOCKED PLOUGHING-001-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.28
- BLOCKED PLOUGHING-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.28

### ploughing::Asvalayana Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED PLOUGHING-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Asvalayana Grhyasutra AsvGS_2.10.3

### ploughing::Kausitaki Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED PLOUGHING-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kausitaki Grhyasutra 3.13.1

### ploughing::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED PLOUGHING-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.130

### ploughing::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED PLOUGHING-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 6.39
- BLOCKED PLOUGHING-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 6.39

### ploughing::Paraskara Grhyasutra (with Parisista)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED PLOUGHING-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Paraskara Grhyasutra (with Parisista) 2.13.1

## grain_storage

- Inputs used by executable checks: lagna.sign, nakshatra.name, vara
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, sequence, tara_bala, time_of_day, tithi, yoga | STATED: lagna, nakshatra, scope, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### grain_storage::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: lagna.sign (string, enumerated name)

- P5 GRAIN_STORAGE-001-P3C02 [EXECUTABLE]: IF lagna.sign ∈ {Cancer, Aries, Libra} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.33
- BLOCKED GRAIN_STORAGE-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.33
- BLOCKED GRAIN_STORAGE-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.33

### grain_storage::Nirnayasindhu::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: lagna.degree_in_sign (exact, degree of arc within the lagna sign (exact rational, 0 <= d < 30)); lagna.sign (string, enumerated name); nakshatra.name (string, enumerated name); vara (string, enumerated name)
Variant group P4C-DEFVAR-GRAIN_STORAGE-002-P3C03 (DEFINITION_VARIANT, UNRESOLVED, default ALL_UNRESOLVED): Fixed lagna. — options: sthira_sign=JN+VM=GRAIN_STORAGE-002-P3C03; sthira_sign=SPLIT=GRAIN_STORAGE-002-P3C03

- P8 GRAIN_STORAGE-002-P3C01 [EXECUTABLE]: IF nakshatra.name ∈ {Hasta, Chitra, Punarvasu, Swati, Revati, Shravana, Dhanishtha, Shatabhisha} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Nirnayasindhu III purvardha, Candeshvara
- P8 GRAIN_STORAGE-002-P3C02 [EXECUTABLE]: IF vara ∈ {Thursday, Wednesday, Friday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Nirnayasindhu III purvardha, Candeshvara
- P8 GRAIN_STORAGE-002-P3C03 [PARTIAL]: IF NOT_STATED[sthira_sign: DEFINITION_VARIANTS_UNRESOLVED_WITHOUT_EXPANSION: conflicting classical definitions; evaluated per alternative] THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Nirnayasindhu III purvardha, Candeshvara — alternatives: sthira_sign=JN+VM: SWITCH[include_cross_source_definitions: ON→ lagna.sign ∈ {Taurus, Leo, Scorpio, Aquarius} | OFF→ NOT_STATED[sthira_sign: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]]; sthira_sign=SPLIT: SWITCH[include_cross_source_definitions: ON→ (lagna.sign ∈ {Taurus, Leo, Scorpio, Aquarius} OR SWITCH[include_cross_source_definitions: ON→ ((lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} AND lagna.degree_in_sign < 15/1 (exact)) OR (lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} AND lagna.degree_in_sign = 15/1 (exact) AND NOT_STATED[dual-sign half boundary: BOUNDARY_POINT_NOT_STATED:DEF-SIGN-STHIRA_SIGN-VM-SPLIT: whether degree 15 of a dual sign belongs to the first or the second half is not stated])) | OFF→ (lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} AND NOT_STATED[dual-sign half: SIGN_LENGTH_CROSS_SOURCE_SWITCHED_OFF:DEF-SIGN-STHIRA_SIGN-VM-SPLIT: the 30-bhaga sign length is stated only in other works (W-MM-comm-rashi30, W-MM-comm-rashi30-kh1904, W-MM-comm-rashi30-ia2021, W-MM-comm-hora15-ia2021, W-VVS-6.95); include_cross_source_definitions=false])]) | OFF→ NOT_STATED[sthira_sign: CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false]] — definitions: fixed→DEF-SIGN-STHIRA_SIGN-JN/DEF-SIGN-STHIRA_SIGN-VM/DEF-SIGN-STHIRA_SIGN-VM-SPLIT [cross_source] (Jyotirnibandha (Anandashram 85), lagna section v.26, quoting Jyotishprakasha: "चरस्थिरद्विस्वभावा मेषाद्या राशयः क्रमात्" (OCR "योतिष्यकाशे-चरस्थिरद्विस्वभावा मेषाद्या रायः क्रमात्‌"); Vidyamadhaviya 1.17 root (DLI 2015.325850); Vidyamadhaviya 1.17, Vishnusharma Muhurtadipika commentary, leaf 59 = printed 29 — PASS7D page transcription)

### grain_storage::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED GRAIN_STORAGE-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.145
- BLOCKED GRAIN_STORAGE-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.146

## new_grain_eating

- Inputs used by executable checks: masa.name, nakshatra.name, tithi.ordinal, vara
- Complete profiles (default switches): new_grain_eating::Muhurta Ganapati::1910_claimed_typed::root
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna_shuddhi, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: lagna, masa, nakshatra, tithi, vara | TEXT_TIED_RETAINED: varjyam | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, yamaganda

### new_grain_eating::Muhurta Ganapati::1910_claimed_typed::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Inputs: nakshatra.name (string, enumerated name)

- P8 NEW_GRAIN_EATING-003 [EXECUTABLE]: IF nakshatra.name ∈ {Hasta, Chitra, Anuradha, Revati, Rohini, Shravana, Dhanishtha, Mrigashira, Ashvini, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 11.144

### new_grain_eating::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: masa.name (string, enumerated name); nakshatra.name (string, enumerated name); tithi.ordinal (integer, count / ordinal (see field name)); vara (string, enumerated name)

- P5 NEW_GRAIN_EATING-001-P3C03 [EXECUTABLE]: IF tithi.ordinal ∈ {1, 6, 11} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.37 — definitions: nanda→DEF-TITHI-NANDA-MC [same_text] (MC 1.4 (Sanskrit Wikisource typed witness, frozen pass6/typed/mc_raw.txt))
- P5 NEW_GRAIN_EATING-001-P3C05 [EXECUTABLE]: IF masa.name ∈ {Chaitra, Pausha} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.37
- P5 NEW_GRAIN_EATING-001-P3C06 [EXECUTABLE]: IF vara ∈ {Saturday, Tuesday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.37
- P8 NEW_GRAIN_EATING-001-P3C01 [PARTIAL]: IF (nakshatra.name ∈ {Swati, Punarvasu, Shravana, Dhanishtha, Shatabhisha} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value]) OR (nakshatra.name ∈ {Mrigashira, Chitra, Anuradha} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Revati} | OFF→ NOT_STATED[अन्त्य: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-MRIDU-MC: token अन्त्य decodes only via T-VMO-246,T-NS-74-gloss]])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.37 — definitions: chara→DEF-STAR-CHARA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); kshipra→DEF-STAR-KSHIPRA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); mridu→DEF-STAR-MRIDU-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness))
- BLOCKED NEW_GRAIN_EATING-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.37
- BLOCKED NEW_GRAIN_EATING-001-P3C04 NON_EXECUTABLE/TABLE_NOT_EXTRACTED factor=varjyam — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.37

### new_grain_eating::Apastamba Grhyasutra::single::root — NO_GATING_CONDITION
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-gating (kept, not evaluated): NEW_GRAIN_EATING-002

## new_clothes

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: apavada, nakshatra | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### new_clothes::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED NEW_CLOTHES-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.10
- BLOCKED NEW_CLOTHES-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.12

### new_clothes::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED NEW_CLOTHES-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 6.23; printed72/PDF82

## jewellery_wearing

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: apavada, nakshatra | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### jewellery_wearing::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED JEWELLERY_WEARING-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.10

### jewellery_wearing::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED JEWELLERY_WEARING-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 4.42

### jewellery_wearing::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED JEWELLERY_WEARING-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 6.15

## jewellery_manufacture

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: nakshatra | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### jewellery_manufacture::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED JEWELLERY_MANUFACTURE-001 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.19

## cattle_trade

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, vara, yoga | STATED: nakshatra, other_doshas, tithi | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### cattle_trade::Jyotirnibandha::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED CATTLE_TRADE-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Jyotirnibandha Go-kraya-vikraya-adi section v2, printed228/PDF253; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U
- BLOCKED CATTLE_TRADE-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Jyotirnibandha Go-kraya-vikraya-adi section v2, printed228/PDF253; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U

### cattle_trade::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED CATTLE_TRADE-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.13–17

### cattle_trade::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED CATTLE_TRADE-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 4.40

### cattle_trade::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED CATTLE_TRADE-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.116

### cattle_trade::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED CATTLE_TRADE-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 6.38
- BLOCKED CATTLE_TRADE-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 6.38

## debt_repayment

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, yoga | STATED: apavada, bhadra, lagna, nakshatra, vara | TEXT_TIED_RETAINED: gulika | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### debt_repayment::Kalaprakasika::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED DEBT_REPAYMENT-002-P3C01 NON_EXECUTABLE/DEFINITION_NOT_IN_RECORD factor=gulika — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXII p.165
- BLOCKED DEBT_REPAYMENT-002-P3C02 NON_EXECUTABLE/DEFINITION_NOT_IN_RECORD factor=bhadra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXII p.165
- BLOCKED DEBT_REPAYMENT-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika XXXII printed165/PDF195
- BLOCKED DEBT_REPAYMENT-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika XXXII printed165/PDF195

### debt_repayment::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED DEBT_REPAYMENT-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.127

### debt_repayment::Muhurta Martanda miscellaneous v14 commentary::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED DEBT_REPAYMENT-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Martanda miscellaneous v14 commentary, printed128/PDF132

### debt_repayment::Nirnayasindhu::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED DEBT_REPAYMENT-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Rnamoksha

## shaving

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, vara, yoga | STATED: apavada, nakshatra, tithi | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### shaving::Brhat Samhita (Varahamihira)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED SHAVING-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: BS97.14

### shaving::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED SHAVING-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.34–36

### shaving::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED SHAVING-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 6.23–25; printed72/PDF82

## medicine_preparation

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, time_of_day | STATED: bhadra, karana, lagna, lagna_shuddhi, nakshatra, tara_bala, tithi, vara, yoga | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### medicine_preparation::Kalaprakasika::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED MEDICINE_PREPARATION-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163
- BLOCKED MEDICINE_PREPARATION-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163
- BLOCKED MEDICINE_PREPARATION-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163
- BLOCKED MEDICINE_PREPARATION-001-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163
- BLOCKED MEDICINE_PREPARATION-001-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163
- BLOCKED MEDICINE_PREPARATION-001-P3C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=karana — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163
- BLOCKED MEDICINE_PREPARATION-001-P3C07 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163
- BLOCKED MEDICINE_PREPARATION-001-P3C08 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=bhadra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163

### medicine_preparation::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED MEDICINE_PREPARATION-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.159

### medicine_preparation::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P2-C04 (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P2-C04 — options: RAMAN_CHARA_OR_DUAL=MEDICINE_PREPARATION-002-C01,MEDICINE_PREPARATION-002-C02; RAMAN_REJECT_COMMON=MEDICINE_PREPARATION-002-C01,MEDICINE_PREPARATION-002-C02
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- BLOCKED MEDICINE_PREPARATION-002-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XV p.168
- BLOCKED MEDICINE_PREPARATION-002-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman, Muhurtha, 1948 first-edition witness, XV p.168
- BLOCKED MEDICINE_PREPARATION-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman Muhurtha first-edition1948, printed168/PDF156
- BLOCKED MEDICINE_PREPARATION-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman Muhurtha first-edition1948, printed168/PDF156
- BLOCKED MEDICINE_PREPARATION-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Raman Muhurtha first-edition1948, printed168/PDF156

### medicine_preparation::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED MEDICINE_PREPARATION-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 6.6; printed68/PDF78

## bath_after_illness

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, other_doshas, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, yoga | STATED: nakshatra, paksha, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### bath_after_illness::Nirnayasindhu::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group C06_RECOVERY_PAKSHA (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): C06 — options: NS_SANSKRIT_BAHULA=BATH_AFTER_ILLNESS-001-P3C01,BATH_AFTER_ILLNESS-001-P3C02,BATH_AFTER_ILLNESS-001-P3C03; NS_MARATHI_SHUKLA=BATH_AFTER_ILLNESS-001-P3C01,BATH_AFTER_ILLNESS-001-P3C02,BATH_AFTER_ILLNESS-001-P3C03

- BLOCKED BATH_AFTER_ILLNESS-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Arogya-snana
- BLOCKED BATH_AFTER_ILLNESS-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Arogya-snana
- BLOCKED BATH_AFTER_ILLNESS-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Arogya-snana

## bride_entry

- Inputs used by executable checks: tithi.ordinal, vara
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, yoga | STATED: apavada, event_relative_day, masa, nakshatra, time_of_day, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### bride_entry::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: nakshatra.name (string, enumerated name); tithi.ordinal (integer, count / ordinal (see field name))

- P5 BRIDE_ENTRY-002-P3C02 [EXECUTABLE]: IF tithi.ordinal ∈ {4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 7.2 — definitions: rikta→DEF-TITHI-RIKTA-MC [same_text] (MC 1.4 (Sanskrit Wikisource typed witness, frozen pass6/typed/mc_raw.txt))
- P8 BRIDE_ENTRY-002-P3C01 [PARTIAL]: IF (nakshatra.name ∈ {Shravana, Dhanishtha, Mula, Magha, Swati, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value]) OR (nakshatra.name ∈ {Mrigashira, Chitra, Anuradha} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Revati} | OFF→ NOT_STATED[अन्त्य: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-MRIDU-MC: token अन्त्य decodes only via T-VMO-246,T-NS-74-gloss]])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 7.2 — definitions: dhruva→DEF-STAR-DHRUVA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); kshipra→DEF-STAR-KSHIPRA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); mridu→DEF-STAR-MRIDU-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness))
- BLOCKED BRIDE_ENTRY-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 7.1
- BLOCKED BRIDE_ENTRY-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 7.1
- BLOCKED BRIDE_ENTRY-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 7.1
- BLOCKED BRIDE_ENTRY-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 7.2

### bride_entry::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: vara (string, enumerated name)

- P8 BRIDE_ENTRY-004 [EXECUTABLE]: IF vara ∈ {Monday, Friday, Thursday, Saturday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 16.3
- BLOCKED BRIDE_ENTRY-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 16.1
- BLOCKED BRIDE_ENTRY-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 16.4

### bride_entry::Kathaka Grhyasutra (Laugaksi)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED BRIDE_ENTRY-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kathaka Grhyasutra (Laugaksi) LGS_28,4

### bride_entry::Manava Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED BRIDE_ENTRY-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Manava Grhyasutra ManGS_1,14.1
- BLOCKED BRIDE_ENTRY-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Manava Grhyasutra ManGS_1,14.6
- BLOCKED BRIDE_ENTRY-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Manava Grhyasutra ManGS_1,13.19

### bride_entry::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED BRIDE_ENTRY-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.522

### bride_entry::Varaha Grhyasutra::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED BRIDE_ENTRY-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Varaha Grhyasutra VGrs_15.17
- BLOCKED BRIDE_ENTRY-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Varaha Grhyasutra VGrs_15.14

### bride_entry::Mahabharata::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): BRIDE_ENTRY-013

## dviragamana

- Inputs used by executable checks: lagna.sign
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, yoga | STATED: apavada, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### dviragamana::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: lagna.sign (string, enumerated name); nakshatra.name (string, enumerated name)

- P8 DVIRAGAMANA-001-P3C05 [EXECUTABLE]: IF lagna.sign ∈ {Gemini, Pisces, Virgo, Libra, Taurus} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 8.1
- P8 DVIRAGAMANA-001-P3C06 [PARTIAL]: IF (nakshatra.name ∈ {Mrigashira, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini, Swati, Punarvasu, Shravana, Dhanishtha, Shatabhisha} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value]) OR (nakshatra.name ∈ {Mrigashira, Chitra, Anuradha} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Revati} | OFF→ NOT_STATED[अन्त्य: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-MRIDU-MC: token अन्त्य decodes only via T-VMO-246,T-NS-74-gloss]])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 8.1 — definitions: kshipra→DEF-STAR-KSHIPRA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); dhruva→DEF-STAR-DHRUVA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); chara→DEF-STAR-CHARA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); mridu→DEF-STAR-MRIDU-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness))
- BLOCKED DVIRAGAMANA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 8.1
- BLOCKED DVIRAGAMANA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 8.1
- BLOCKED DVIRAGAMANA-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 8.1
- BLOCKED DVIRAGAMANA-001-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 8.1
- BLOCKED DVIRAGAMANA-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 8.2–4

### dviragamana::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: lagna.sign (string, enumerated name)

- P8 DVIRAGAMANA-005 [EXECUTABLE]: IF lagna.sign ∈ {Virgo, Pisces, Libra, Gemini, Taurus} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Muhurta Ganapati 17.3
- BLOCKED DVIRAGAMANA-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 17.1
- BLOCKED DVIRAGAMANA-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 17.1
- BLOCKED DVIRAGAMANA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 17.6

### dviragamana::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED DVIRAGAMANA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.523

## royal_coronation

- Inputs used by executable checks: ayana, masa.name, tithi.ordinal, vara
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, age, apavada, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, karana, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, yoga | STATED: adhika_masa, ayana, guru_shukra_asta, lagna, lagna_shuddhi, masa, nakshatra, tara_bala, time_of_day, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### royal_coronation::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: ayana (string, enumerated name); masa.name (string, enumerated name); nakshatra.name (string, enumerated name); tithi.ordinal (integer, count / ordinal (see field name)); vara (string, enumerated name)

- P5 ROYAL_CORONATION-001-P3C04 [EXECUTABLE]: IF masa.name ∈ {Chaitra} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 10.1–4
- P5 ROYAL_CORONATION-001-P3C05 [EXECUTABLE]: IF tithi.ordinal ∈ {4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 10.1–4 — definitions: rikta→DEF-TITHI-RIKTA-MC [same_text] (MC 1.4 (Sanskrit Wikisource typed witness, frozen pass6/typed/mc_raw.txt))
- P5 ROYAL_CORONATION-001-P3C06 [EXECUTABLE]: IF vara ∈ {Tuesday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→FORBIDDEN (FORBID_MATCHED); FALSE→no verdict from this check (FORBID_NOT_TRIGGERED); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 10.1–4
- P8 ROYAL_CORONATION-001-P3C01 [EXECUTABLE]: IF ayana ∈ {Uttarayana} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 10.1–4
- P8 ROYAL_CORONATION-002-P3C01 [PARTIAL]: IF (nakshatra.name ∈ {Jyeshtha, Shravana, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value]) OR (nakshatra.name ∈ {Mrigashira, Chitra, Anuradha} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Revati} | OFF→ NOT_STATED[अन्त्य: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-MRIDU-MC: token अन्त्य decodes only via T-VMO-246,T-NS-74-gloss]])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 10.2 — definitions: kshipra→DEF-STAR-KSHIPRA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); mridu→DEF-STAR-MRIDU-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); dhruva→DEF-STAR-DHRUVA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness))
- BLOCKED ROYAL_CORONATION-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 10.1–4
- BLOCKED ROYAL_CORONATION-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 10.1–4
- BLOCKED ROYAL_CORONATION-001-P3C07 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 10.1–4
- BLOCKED ROYAL_CORONATION-001-P3C08 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=adhika_masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 10.1–4
- BLOCKED ROYAL_CORONATION-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 10.2
- BLOCKED ROYAL_CORONATION-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 10.2
- BLOCKED ROYAL_CORONATION-002-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 10.2

### royal_coronation::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED ROYAL_CORONATION-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Narada Samhita (Jyotisha) 22.4; printed126/PDF136

### royal_coronation::Muhurta Ganapati::1885_naval_kishore_scan::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): ROYAL_CORONATION-005

### royal_coronation::Muhurtha (B.V.Raman)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.
Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).

- Non-resolving evidence (never resolves): ROYAL_CORONATION-004

### royal_coronation::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): ROYAL_CORONATION-003

## vedarambha

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: nakshatra | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### vedarambha::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED VEDARAMBHA-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 5.38,54–57

## upakarma

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, ganda_moola, karana, lagna, lagna_shuddhi, paksha, panchaka, pitru_paksha, procedure, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, vara, yoga | STATED: adhika_masa, apavada, eclipses, event_relative_day, guru_shukra_asta, masa, nakshatra, other_doshas, regional, tithi | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### upakarma::Kalaprakasika::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Variant group P3-C06 (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P3-C06 — options: A=UPAKARMA-029; B=UPAKARMA-018,UPAKARMA-033
Variant group P3-C07 (IN_SOURCE, UNRESOLVED, default ALL_UNRESOLVED): P3-C07 — options: A=UPAKARMA-020; B=UPAKARMA-027

- BLOCKED UPAKARMA-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika, N. P. Subramonia Iyer translation, IX pp.57–60
- BLOCKED UPAKARMA-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p57; PDF p87
- BLOCKED UPAKARMA-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p57; PDF p87
- BLOCKED UPAKARMA-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p57; PDF p87
- BLOCKED UPAKARMA-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p57; PDF p87
- BLOCKED UPAKARMA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p57; PDF p87
- BLOCKED UPAKARMA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p57; PDF p87
- BLOCKED UPAKARMA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p57; PDF p87
- BLOCKED UPAKARMA-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=adhika_masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-015 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-016 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-019 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-020 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p59; PDF p89
- BLOCKED UPAKARMA-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p59; PDF p89
- BLOCKED UPAKARMA-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p59; PDF p89
- BLOCKED UPAKARMA-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p59; PDF p89
- BLOCKED UPAKARMA-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p59; PDF p89
- BLOCKED UPAKARMA-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p60; PDF p90
- BLOCKED UPAKARMA-028 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p60; PDF p90
- BLOCKED UPAKARMA-029 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p60; PDF p90
- BLOCKED UPAKARMA-030 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p60; PDF p90
- BLOCKED UPAKARMA-031 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p60; PDF p90
- BLOCKED UPAKARMA-033 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p60; PDF p90
- BLOCKED UPAKARMA-034 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p60; PDF p90
- BLOCKED UPAKARMA-035 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Kalaprakasika IX printed p60; PDF p90
- Non-gating (kept, not evaluated): UPAKARMA-023, UPAKARMA-024, UPAKARMA-032

### upakarma::Paraskara Grhyasutra (with Parisista)::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED UPAKARMA-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Paraskara Grhyasutra (with Parisista) 2.10.2

## boat_building

- Inputs used by executable checks: nakshatra.name, vara
- Complete profiles (default switches): boat_building::Nirnayasindhu::single::root
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, yoga | STATED: lagna, nakshatra, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### boat_building::Nirnayasindhu::single::root — COMPLETE
Verdict when evaluated: evaluated; votes in the activity result.
Inputs: nakshatra.name (string, enumerated name); vara (string, enumerated name)

- P8 BOAT_BUILDING-002-P3C01 [EXECUTABLE]: IF nakshatra.name ∈ {Revati, Ashvini, Shatabhisha, Anuradha, Chitra, Mrigashira, Hasta, Dhanishtha, Krittika} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Nirnayasindhu III purvardha, Candeshvara, nauka
- P8 BOAT_BUILDING-002-P3C02 [EXECUTABLE]: IF vara ∈ {Thursday, Friday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: Nirnayasindhu III purvardha, Candeshvara, nauka

### boat_building::Muhurta Chintamani::single::root — PARTIAL
Verdict when evaluated: evaluated; only FORBIDDEN from an executable prohibition is returned, everything else UNKNOWN.PROFILE_NOT_CERTIFIED.
Inputs: vara (string, enumerated name)

- P8 BOAT_BUILDING-001-P3C02 [EXECUTABLE]: IF vara ∈ {Thursday, Friday, Sunday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.38
- BLOCKED BOAT_BUILDING-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.38
- BLOCKED BOAT_BUILDING-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.38

### boat_building::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED BOAT_BUILDING-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Muhurta Ganapati 11.110

### boat_building::Muhurta Ganapati::1885_naval_kishore_scan::root — NO_RESOLVING_EVIDENCE
Verdict when evaluated: NOT_STATED.PROFILE_HAS_NO_GATING_CONDITION.

- Non-resolving evidence (never resolves): BOAT_BUILDING-003

## coin_minting

- Inputs used by executable checks: none
- Complete profiles (default switches): none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, karana, lagna, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: guru_shukra_asta, lagna_shuddhi, nakshatra, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### coin_minting::Muhurta Chintamani::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.
Inputs: nakshatra.name (string, enumerated name)

- P8 COIN_MINTING-001-P3C01 [PARTIAL]: IF (nakshatra.name ∈ {UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini, Swati, Punarvasu, Shravana, Dhanishtha, Shatabhisha} OR (nakshatra.name ∈ {Mrigashira, Chitra, Anuradha} OR SWITCH[include_synonym_gloss_decodings: ON→ nakshatra.name ∈ {Revati} | OFF→ NOT_STATED[अन्त्य: SYNONYM_GLOSS_DECODING_SWITCHED_OFF:DEF-STAR-MRIDU-MC: token अन्त्य decodes only via T-VMO-246,T-NS-74-gloss]]) OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — verdict: TRUE→ALLOWED (ALLOW_MATCHED); FALSE→no verdict from this check (ALLOW_NOT_MATCHED; never FORBIDDEN); UNKNOWN→UNKNOWN (MISSING_FACT) — cite: MC 2.20 — definitions: dhruva→DEF-STAR-DHRUVA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); mridu→DEF-STAR-MRIDU-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); chara→DEF-STAR-CHARA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness)); kshipra→DEF-STAR-KSHIPRA-MC [same_text] (MC 2.2-2.8 (Sanskrit Wikisource typed witness))
- BLOCKED COIN_MINTING-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.20
- BLOCKED COIN_MINTING-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.20
- BLOCKED COIN_MINTING-001-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.20
- BLOCKED COIN_MINTING-001-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: MC 2.20

### coin_minting::Nirnayasindhu::single::root — UNRESOLVED
Verdict when evaluated: as PARTIAL; no executable gating check.

- BLOCKED COIN_MINTING-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — BLOCKED: condition stated but not computable -> profile not certified (UNKNOWN.PROFILE_NOT_CERTIFIED unless an executable FORBID fires) — cite: Nirnayasindhu III purvardha, Rajamudra

