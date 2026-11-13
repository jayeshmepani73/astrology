# EVALUATION_SPEC — all 59 activities (priorities first)

Machine-readable twin: evaluation_spec.json. Verdicts: ALLOWED, FORBIDDEN, QUALIFIED, VARIANT, NOT_STATED, CANCELLED, UNKNOWN, INVALID_INPUT. Check priorities: 1 INPUT VALIDATION (INVALID_INPUT); 2 PROFILE/STAGE APPLICABILITY; 3 VARIANT EXPANSION; 4 CANCEL_GUARD evaluation (in-source edges); 5 FORBID; 6 REQUIRE; 7 QUALIFIED; 8 ALLOW/RECOMMEND; 9 FALLBACK NOT_STATED.

Uncertified profiles: FORBIDDEN from an executable prohibition is sound and is returned; every other outcome of an uncertified profile is UNKNOWN.PROFILE_NOT_CERTIFIED.

Portability: Predicates are a closed whitelist (MEMBER, CONTAINS, EQ_FIELDS, GE, GT, ALL, ANY, NOT); integers only, rationals as numerator/denominator strings; no eval. Python reference: validate.py; Dart port: same AST walk with int/BigInt and a rational class.

Dart notes: use `int` for safe integers (or BigInt) and a small Rational class for numerator/denominator; represent three-state as `bool?`; iterate maps in the file order given (lists), never hash order.

## sagai_vagdana (PRIORITY)

- Inputs used by executable checks: ayana, circumstance.cow_gift_performed, circumstance.death_in_either_family_after_vagdana, circumstance.shanti_performed, masa.name, nakshatra.name, paksha, scope.stage, vara
- Complete profiles: sagai_vagdana::Kathaka Grhyasutra (Laugaksi)::single::root, sagai_vagdana::Manava Grhyasutra::single::root, sagai_vagdana::Muhurta Martanda (Narayana)::single::commentary, sagai_vagdana::Muhurta Prakasha (Chaturthi Lal, with Bhashatika)::single::commentary, sagai_vagdana::Nirnayasindhu::single::root, sagai_vagdana::Varaha Grhyasutra::single::root
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, ganda_moola, guru_shukra_asta, lagna_shuddhi, other_doshas, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, time_of_day | STATED: age, apavada, ayana, chandra_bala, event_relative_day, karana, lagna, masa, nakshatra, paksha, tara_bala, tithi, vara, yoga | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### sagai_vagdana::Kathaka Grhyasutra (Laugaksi)::single::root — COMPLETE
Stages: varana_wooing
Variant groups: P5-C08 (CROSS_SOURCE), P7-C05 (CROSS_SOURCE)

- P6 SAGAI_VAGDANA-008 EXECUTABLE: IF nakshatra.name ∈ {Krittika, Swati, PurvaPhalguni, PurvaAshadha, PurvaBhadrapada} THEN REQUIRE — applies when scope.stage ∈ {varana_wooing} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Kathaka Grhyasutra (Laugaksi) LGS_14,2

### sagai_vagdana::Manava Grhyasutra::single::root — COMPLETE
Stages: varana_wooing
Variant groups: P5-C08 (CROSS_SOURCE), P7-C05 (CROSS_SOURCE)

- P6 SAGAI_VAGDANA-006 EXECUTABLE: IF nakshatra.name ∈ {Krittika, Swati, PurvaPhalguni, PurvaAshadha, PurvaBhadrapada} THEN REQUIRE — applies when scope.stage ∈ {varana_wooing} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Manava Grhyasutra ManGS_1,7.4

### sagai_vagdana::Muhurta Martanda (Narayana)::single::commentary — COMPLETE
Stages: marriage_after_vagdana, re_vagdana_after_death
Variant groups: P7-C09 (IN_SOURCE)

- P5 SAGAI_VAGDANA-047 EXECUTABLE: IF circumstance.death_in_either_family_after_vagdana ∈ {True} THEN FORBID — applies when scope.stage ∈ {marriage_after_vagdana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Martanda (Narayana) 4.51 comm. (p.142, n159)
- P8 SAGAI_VAGDANA-048 EXECUTABLE: IF (circumstance.shanti_performed ∈ {True} AND circumstance.cow_gift_performed ∈ {True}) THEN ALLOW — applies when scope.stage ∈ {re_vagdana_after_death} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Martanda (Narayana) 4.51 comm. (p.144, n161)

### sagai_vagdana::Muhurta Prakasha (Chaturthi Lal, with Bhashatika)::single::commentary — COMPLETE
Stages: vara_varana
Variant groups: P5-C08 (CROSS_SOURCE), P7-C05 (CROSS_SOURCE)

- P8 SAGAI_VAGDANA-046 EXECUTABLE grade=best_as_stated: IF nakshatra.name ∈ {PurvaPhalguni, PurvaAshadha, PurvaBhadrapada, Krittika, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini} THEN RECOMMEND — applies when scope.stage ∈ {vara_varana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.144 Bhashatika, printed p.78 (inferred)

### sagai_vagdana::Nirnayasindhu::single::root — COMPLETE
Stages: kanya_samvarana

- P5 SAGAI_VAGDANA-003 EXECUTABLE: IF masa.name ∈ {Chaitra, Pausha} THEN FORBID — applies when scope.stage ∈ {kanya_samvarana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Nirnayasindhu III, same section, Acaracudamani quotation

### sagai_vagdana::Varaha Grhyasutra::single::root — COMPLETE
Stages: varana_wooing
Variant groups: P5-C08 (CROSS_SOURCE), P7-C05 (CROSS_SOURCE)

- P6 SAGAI_VAGDANA-007 EXECUTABLE: IF nakshatra.name ∈ {Krittika, Swati, PurvaPhalguni, PurvaAshadha, PurvaBhadrapada} THEN REQUIRE — applies when scope.stage ∈ {varana_wooing} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Varaha Grhyasutra VGrs_10.3

### sagai_vagdana::Baudhayana Grhyasutra::single::root — PARTIAL
Stages: varana_wooing
Variant groups: P5-C08 (CROSS_SOURCE), P7-C05 (CROSS_SOURCE)

- P6 SAGAI_VAGDANA-009 EXECUTABLE: IF ayana ∈ {Uttarayana} THEN REQUIRE — applies when scope.stage ∈ {varana_wooing} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Baudhayana Grhyasutra 1.1.14
- P6 SAGAI_VAGDANA-010 EXECUTABLE: IF paksha ∈ {Shukla} THEN REQUIRE — applies when scope.stage ∈ {varana_wooing} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Baudhayana Grhyasutra 1.1.14
- BLOCKED SAGAI_VAGDANA-011 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — cite: Baudhayana Grhyasutra 1.1.14
- Non-gating (kept, not evaluated): SAGAI_VAGDANA-012

### sagai_vagdana::Muhurta Chintamani::single::root — PARTIAL
Stages: vara_varana
Variant groups: P7-C05 (CROSS_SOURCE)

- P8 SAGAI_VAGDANA-001-P3C02 EXECUTABLE: IF nakshatra.name ∈ {Rohini, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Krittika, PurvaPhalguni, PurvaAshadha, PurvaBhadrapada} THEN ALLOW — applies when scope.stage ∈ {vara_varana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 6.10–11
- BLOCKED SAGAI_VAGDANA-001-P3C01 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=nakshatra — cite: MC 6.10–11
- BLOCKED SAGAI_VAGDANA-002 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=vara — cite: MC 6.11
- Non-gating (kept, not evaluated): SAGAI_VAGDANA-004, SAGAI_VAGDANA-005

### sagai_vagdana::Muhurta Prakasha (Chaturthi Lal, with Bhashatika)::single::root — PARTIAL
Stages: kanya_varana, vagdana

- P5 SAGAI_VAGDANA-043 EXECUTABLE: IF vara ∈ {Tuesday} THEN FORBID — applies when scope.stage ∈ {kanya_varana, vagdana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.147, printed p.79
- BLOCKED SAGAI_VAGDANA-041 NON_EXECUTABLE/DO_NOT_IMPLEMENT factor=age — cite: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.146, printed p.78 (inferred)
- BLOCKED SAGAI_VAGDANA-042 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=tithi — cite: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.148 with Bhashatika, printed p.79
- BLOCKED SAGAI_VAGDANA-044 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=tara_bala — cite: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.147, printed p.79
- BLOCKED SAGAI_VAGDANA-045 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=chandra_bala — cite: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.147, printed p.79

### sagai_vagdana::Samskara Ratnamala (Bhatta Gopinatha Dikshita)::single::root — PARTIAL
Stages: kanya_varana, vagdana
Variant groups: P5-C08 (CROSS_SOURCE), P7-C05 (CROSS_SOURCE)

- P5 SAGAI_VAGDANA-031 EXECUTABLE: IF vara ∈ {Tuesday} THEN FORBID — applies when scope.stage ∈ {kanya_varana, vagdana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529
- P8 SAGAI_VAGDANA-035 PARTIAL: IF nakshatra.name ∈ {UttaraAshadha, PurvaPhalguni, PurvaAshadha, PurvaBhadrapada, Shravana, Dhanishtha, Ashvini, Krittika, Anuradha} THEN ALLOW — applies when scope.stage ∈ {kanya_varana, vagdana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Jyotirnibandha quoted), printed p.530
- BLOCKED SAGAI_VAGDANA-025 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=tithi — cite: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vivaha: Vagdanavidhi (Kasyapa Samhita quoted), printed p.529
- BLOCKED SAGAI_VAGDANA-026 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=tara_bala — cite: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529
- BLOCKED SAGAI_VAGDANA-027 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=chandra_bala — cite: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529
- Non-gating (kept, not evaluated): SAGAI_VAGDANA-032, SAGAI_VAGDANA-033, SAGAI_VAGDANA-034, SAGAI_VAGDANA-036, SAGAI_VAGDANA-039
- Non-resolving evidence (never resolves): SAGAI_VAGDANA-028, SAGAI_VAGDANA-029, SAGAI_VAGDANA-030, SAGAI_VAGDANA-037, SAGAI_VAGDANA-038, SAGAI_VAGDANA-040

### sagai_vagdana::Vidyamadhaviya (Vidyamadhava)::single::commentary — PARTIAL
Stages: kanya_varana
Variant groups: P7-C05 (CROSS_SOURCE)

- P5 SAGAI_VAGDANA-053 EXECUTABLE: IF nakshatra.name ∈ {Dhanishtha, Shravana, Ashvini} THEN FORBID — applies when scope.stage ∈ {kanya_varana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.174, n190)
- P8 SAGAI_VAGDANA-054 PARTIAL: IF nakshatra.name ∈ {Dhanishtha, UttaraAshadha, Ardra, PurvaPhalguni, PurvaAshadha, PurvaBhadrapada, UttaraBhadrapada, Anuradha, Ashvini, Swati} THEN ALLOW — applies when scope.stage ∈ {kanya_varana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.174, n190)
- BLOCKED SAGAI_VAGDANA-049 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=lagna — cite: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.173, n189)
- BLOCKED SAGAI_VAGDANA-050 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=tithi — cite: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.173, n189)
- BLOCKED SAGAI_VAGDANA-051 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=tara_bala — cite: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.173, n189)
- BLOCKED SAGAI_VAGDANA-052 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=nakshatra — cite: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.173, n189)

### sagai_vagdana::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — UNRESOLVED

- BLOCKED SAGAI_VAGDANA-013 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=tithi — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407
- BLOCKED SAGAI_VAGDANA-014 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=yoga — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407
- BLOCKED SAGAI_VAGDANA-015 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=karana — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407
- BLOCKED SAGAI_VAGDANA-016 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=chandra_bala — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407
- BLOCKED SAGAI_VAGDANA-017 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=tara_bala — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407
- BLOCKED SAGAI_VAGDANA-018 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=lagna — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407
- Non-gating (kept, not evaluated): SAGAI_VAGDANA-019, SAGAI_VAGDANA-020
- Non-resolving evidence (never resolves): SAGAI_VAGDANA-022, SAGAI_VAGDANA-023

### sagai_vagdana::Garuda Purana::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): SAGAI_VAGDANA-024

### sagai_vagdana::Sankhayana Grhyasutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): SAGAI_VAGDANA-055, SAGAI_VAGDANA-056, SAGAI_VAGDANA-057

## simantonnayana (PRIORITY)

- Inputs used by executable checks: custom.prescribes_candidate, lagna.sign, nakshatra.name, navamsha.sign, paksha, pregnancy.delivered, pregnancy.is_first, pregnancy.month_ordinal, pregnancy.month_system, pregnancy.quickening_occurred, rite.omitted_before_birth, ritual.holding_son, ritual.nandimukha_on_previous_day, ritual.pumsavana_previously_performed, scope.stage, simanta.performed_in_earlier_pregnancy, simanta.samskara_view, time.named_segments, tithi.is_amavasya, tithi.ordinal, vara
- Complete profiles: simantonnayana::Baudhayana Grhyasutra::single::root, simantonnayana::Garuda Purana::single::root, simantonnayana::Gobhila Grhyasutra::single::root, simantonnayana::Jyotirnibandha::single::root, simantonnayana::Kausitaki Grhyasutra::single::root, simantonnayana::Kauthuma Grhyasutra::single::root, simantonnayana::Khadira Grhyasutra::single::root, simantonnayana::Paraskara Grhyasutra (with Parisista)::single::root, simantonnayana::Saam TV: Dohale Jevan History::single::root, simantonnayana::Sankhayana Grhyasutra::single::root, simantonnayana::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root, simantonnayana::Vidyamadhaviya (Vidyamadhava)::single::root, simantonnayana::Yajnavalkya Smrti::single::root
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, chandra_vasa, chaturmas, deity, disha_shool, eclipses, ganda_moola, karana, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, sequence, yoga | STATED: apavada, bhadra, calendar_recording, chandra_bala, event_relative_day, guru_shukra_asta, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, scope, tara_bala, time_of_day, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### simantonnayana::Baudhayana Grhyasutra::single::root — COMPLETE
Stages: simanta
Variant groups: P5-C01 (CROSS_SOURCE)

- P6 SIMANTONNAYANA-061 EXECUTABLE: IF pregnancy.month_ordinal ∈ {4} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Baudhayana Grhyasutra 1.10.1

### simantonnayana::Garuda Purana::single::root — COMPLETE
Stages: simanta

- P6 SIMANTONNAYANA-030 EXECUTABLE: IF pregnancy.month_ordinal ∈ {6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Garuda Purana 93.11
- Non-resolving evidence (never resolves): SIMANTONNAYANA-081

### simantonnayana::Gobhila Grhyasutra::single::root — COMPLETE
Stages: simanta
Variant groups: P5-C01 (CROSS_SOURCE), P6-C08 (CROSS_SOURCE), P6-C09 (CROSS_SOURCE)

- P6 SIMANTONNAYANA-056 EXECUTABLE: IF pregnancy.month_ordinal ∈ {4, 6, 8} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Gobhila Grhyasutra 2.7.1–2
- P6 SIMANTONNAYANA-098 EXECUTABLE: IF pregnancy.month_ordinal ∈ {4, 6, 8} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Gobhila Grhyasutra 2.7.2
- P6 SIMANTONNAYANA-099 EXECUTABLE: IF "pratah" ∈ time.named_segments THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CALLER_DECLARED named segment membership; segment boundaries NOT_STATED_IN_TEXTS — cite: Gobhila Grhyasutra 2.7.3
- Non-gating (kept, not evaluated): SIMANTONNAYANA-100, SIMANTONNAYANA-101

### simantonnayana::Jyotirnibandha::single::root — COMPLETE
Stages: simanta
Variant groups: P7-C10 (CROSS_SOURCE)

- P5 SIMANTONNAYANA-024 EXECUTABLE: IF vara ∈ {Tuesday} THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Jyotirnibandha, unnumbered Simantonnayana section v1 quoting Narada, printed110/PDF129; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U
- P5 SIMANTONNAYANA-025 EXECUTABLE: IF vara ∈ {Sunday} THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Jyotirnibandha, unnumbered Simantonnayana section v1 quoting Narada, printed110/PDF129; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U
- P5 SIMANTONNAYANA-026 EXECUTABLE: IF vara ∈ {Saturday} THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Jyotirnibandha, unnumbered Simantonnayana section v1 quoting Narada, printed110/PDF129; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U
- P6 SIMANTONNAYANA-023 EXECUTABLE: IF pregnancy.month_ordinal ∈ {4, 6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Jyotirnibandha, unnumbered Simantonnayana section v1 quoting Narada, printed110/PDF129; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U
- P6 SIMANTONNAYANA-027 EXECUTABLE: IF paksha ∈ {Shukla} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Jyotirnibandha Simantonnayana v8 quoting Kaladipika, printed110/PDF129; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U

### simantonnayana::Kausitaki Grhyasutra::single::root — COMPLETE
Stages: simanta
Variant groups: P5-C01 (CROSS_SOURCE)

- P6 SIMANTONNAYANA-058 EXECUTABLE: IF pregnancy.month_ordinal ∈ {7} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Kausitaki Grhyasutra 1.14.1

### simantonnayana::Kauthuma Grhyasutra::single::root — COMPLETE
Stages: simanta, simanta_day_bath
Variant groups: P6-C08 (CROSS_SOURCE), P6-C09 (CROSS_SOURCE)

- P6 SIMANTONNAYANA-087 EXECUTABLE: IF pregnancy.month_ordinal ∈ {4} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Kauthuma Grhyasutra kauthgs_9
- P6 SIMANTONNAYANA-088 EXECUTABLE: IF ritual.nandimukha_on_previous_day ∈ {True} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Kauthuma Grhyasutra kauthgs_9
- P6 SIMANTONNAYANA-089 EXECUTABLE: IF "usas" ∈ time.named_segments THEN REQUIRE — applies when scope.stage ∈ {simanta_day_bath} — endpoints: CALLER_DECLARED named segment membership; segment boundaries NOT_STATED_IN_TEXTS — cite: Kauthuma Grhyasutra kauthgs_9
- Non-gating (kept, not evaluated): SIMANTONNAYANA-090

### simantonnayana::Khadira Grhyasutra::single::root — COMPLETE
Stages: simanta
Variant groups: P5-C01 (CROSS_SOURCE)

- P6 SIMANTONNAYANA-057 EXECUTABLE: IF pregnancy.month_ordinal ∈ {4, 6} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Khadira Grhyasutra 2.2.24

### simantonnayana::Paraskara Grhyasutra (with Parisista)::single::root — COMPLETE
Stages: simanta
Variant groups: P5-C01 (CROSS_SOURCE)

- P6 SIMANTONNAYANA-055 EXECUTABLE: IF pregnancy.month_ordinal ∈ {6, 8} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Paraskara Grhyasutra (with Parisista) 1.15.2–3
- Non-gating (kept, not evaluated): SIMANTONNAYANA-096, SIMANTONNAYANA-097

### simantonnayana::Saam TV: Dohale Jevan History::single::root — COMPLETE
Stages: dohale_jevan_as_described
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- P8 SIMANTONNAYANA-034 EXECUTABLE: IF pregnancy.month_ordinal ∈ {7} THEN ALLOW — applies when scope.stage ∈ {dohale_jevan_as_described} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Saam TV: Dohale Jevan History Dohale Jevan custom timing paragraph

### simantonnayana::Sankhayana Grhyasutra::single::root — COMPLETE
Stages: simanta
Variant groups: P2-C07 (CROSS_SOURCE)

- P6 SIMANTONNAYANA-019 EXECUTABLE: IF pregnancy.month_ordinal ∈ {7} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Sankhayana Grhyasutra1.22.1; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9)
- Non-resolving evidence (never resolves): SIMANTONNAYANA-020

### simantonnayana::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — COMPLETE
Variant groups: P2-C07 (CROSS_SOURCE)

- P6 SIMANTONNAYANA-021 EXECUTABLE: IF pregnancy.month_ordinal ∈ {4, 6, 8} THEN REQUIRE — applies when ((scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) AND ritual.pumsavana_previously_performed ∈ {True}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: VrddhaVasisthaSamhita25.4; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed20/PDF34
- Non-resolving evidence (never resolves): SIMANTONNAYANA-022

### simantonnayana::Vidyamadhaviya (Vidyamadhava)::single::root — COMPLETE
Stages: simanta

- P5 SIMANTONNAYANA-130 EXECUTABLE: IF nakshatra.name ∈ {Chitra, Ashvini, Swati, Dhanishtha, Shatabhisha, Anuradha} THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 (p.16, n35)
- P5 SIMANTONNAYANA-131 EXECUTABLE: IF lagna.sign ∈ {Scorpio, Leo} THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 (p.16, n35)

### simantonnayana::Yajnavalkya Smrti::single::root — COMPLETE
Stages: simanta
Variant groups: P6-C08 (CROSS_SOURCE)

- P6 SIMANTONNAYANA-091 EXECUTABLE: IF pregnancy.month_ordinal ∈ {6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Yajnavalkya Smrti YajñS_1.11

### simantonnayana::Apastamba Grhyasutra::single::root — PARTIAL
Stages: simanta
Variant groups: P2-C07 (CROSS_SOURCE), P6-C09 (CROSS_SOURCE)

- P6 SIMANTONNAYANA-017 EXECUTABLE: IF pregnancy.month_ordinal ∈ {4} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Apastamba Grhyasutra14.1; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries
- P6 SIMANTONNAYANA-018 EXECUTABLE: IF pregnancy.is_first ∈ {True} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Apastamba Grhyasutra14.1; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries
- BLOCKED SIMANTONNAYANA-104 NON_EXECUTABLE/TEXT_SEMANTICS_NOT_SELECTION factor=time_of_day — cite: Apastamba Grhyasutra 14.7–8
- Non-gating (kept, not evaluated): SIMANTONNAYANA-102, SIMANTONNAYANA-103, SIMANTONNAYANA-105

### simantonnayana::Asvalayana Grhyasutra::single::root — PARTIAL
Stages: simanta
Variant groups: P2-C07 (CROSS_SOURCE)

- P6 SIMANTONNAYANA-013 EXECUTABLE: IF pregnancy.month_ordinal ∈ {4} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Asvalayana Grhyasutra1.14.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- P6 SIMANTONNAYANA-014 EXECUTABLE: IF paksha ∈ {Shukla} THEN REQUIRE — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Asvalayana Grhyasutra1.14.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- BLOCKED SIMANTONNAYANA-015 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — cite: Asvalayana Grhyasutra1.14.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- Non-gating (kept, not evaluated): SIMANTONNAYANA-016, SIMANTONNAYANA-093, SIMANTONNAYANA-094, SIMANTONNAYANA-095

### simantonnayana::Chaturvarga Chintamani (Hemadri), Kalanirnaya portion::single::root — PARTIAL
Stages: simanta, simanta_postpartum_missed
Variant groups: P7-C07 (CROSS_SOURCE), P7-C08 (IN_SOURCE)
Edges: P7-EDGE-003

- P5 SIMANTONNAYANA-148 EXECUTABLE: IF simanta.performed_in_earlier_pregnancy ∈ {True} THEN FORBID — applies when (scope.stage ∈ {simanta} AND simanta.samskara_view ∈ {woman_samskara}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)
- P6 SIMANTONNAYANA-139 EXECUTABLE: IF pregnancy.month_ordinal ∈ {4, 6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n768 (simantonnayana-kala)
- P6 SIMANTONNAYANA-140 EXECUTABLE: IF paksha ∈ {Shukla} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n768 (simantonnayana-kala)
- P6 SIMANTONNAYANA-142 EXECUTABLE: IF pregnancy.month_ordinal ∈ {4, 6, 8} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)
- P6 SIMANTONNAYANA-143 EXECUTABLE: IF (pregnancy.quickening_occurred ∈ {True} AND pregnancy.delivered ∈ {False}) THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)
- P6 SIMANTONNAYANA-144 EXECUTABLE: IF pregnancy.month_ordinal ∈ {6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)
- P6 SIMANTONNAYANA-151 EXECUTABLE: IF pregnancy.month_ordinal ∈ {6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n768 (simantonnayana-kala)
- P6 SIMANTONNAYANA-152 EXECUTABLE: IF pregnancy.month_ordinal ∈ {6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n768 (simantonnayana-kala)
- P6 SIMANTONNAYANA-153 EXECUTABLE: IF pregnancy.month_ordinal ∈ {4, 5, 6} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n768 (simantonnayana-kala)
- P6 SIMANTONNAYANA-154 EXECUTABLE: IF pregnancy.month_ordinal ∈ {6} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n768 (simantonnayana-kala)
- P8 SIMANTONNAYANA-149 EXECUTABLE: IF simanta.performed_in_earlier_pregnancy ∈ {True} THEN ALLOW — applies when (scope.stage ∈ {simanta} AND simanta.samskara_view ∈ {foetus_samskara}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)
- P8 SIMANTONNAYANA-150 EXECUTABLE: IF (rite.omitted_before_birth ∈ {True} AND ritual.holding_son ∈ {True}) THEN ALLOW — applies when scope.stage ∈ {simanta_postpartum_missed} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)
- BLOCKED SIMANTONNAYANA-141 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=nakshatra — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n768 (simantonnayana-kala)
- BLOCKED SIMANTONNAYANA-145 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)
- BLOCKED SIMANTONNAYANA-146 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=lagna — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)
- BLOCKED SIMANTONNAYANA-147 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=lagna_shuddhi — cite: Chaturvarga Chintamani (Hemadri), Kalanirnaya portion n769 p.715 (simantonnayana-kala)

### simantonnayana::Dharmasindhu::single::root — PARTIAL
Stages: simanta, simanta_postpartum_missed
Variant groups: P4-C01 (IN_SOURCE), P7-C06 (CROSS_SOURCE), SIMANTA_MONTHS (CROSS_SOURCE)
Edges: P4-EDGE-001, P4-EDGE-002, P4-EDGE-003

- P6 SIMANTONNAYANA-010-P3C01 EXECUTABLE: IF pregnancy.month_ordinal ∈ {4, 8, 6, 5, 9} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Dharmasindhu, Simantakala
- P8 SIMANTONNAYANA-010-P3C03 EXECUTABLE: IF (rite.omitted_before_birth ∈ {True} AND ritual.holding_son ∈ {True}) THEN ALLOW — applies when scope.stage ∈ {simanta_postpartum_missed} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Dharmasindhu, Simantakala
- BLOCKED SIMANTONNAYANA-010-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Dharmasindhu, Simantakala
- BLOCKED SIMANTONNAYANA-011-P4C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — cite: Dharmasindhu, Simantakala
- BLOCKED SIMANTONNAYANA-011-P4C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Dharmasindhu, Simantakala
- BLOCKED SIMANTONNAYANA-011-P4C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Dharmasindhu, Simantakala
- BLOCKED SIMANTONNAYANA-011-P4C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Dharmasindhu, Simantakala
- BLOCKED SIMANTONNAYANA-011-P4C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Dharmasindhu, Simantakala
- BLOCKED SIMANTONNAYANA-011-P4C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Dharmasindhu, Simantakala
- BLOCKED SIMANTONNAYANA-048 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Dharmasindhu Simantakala opening cross-reference + Pumsavana tithi paragraph
- BLOCKED SIMANTONNAYANA-049 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Dharmasindhu Simantakala cross-reference + Pumsavana star paragraph
- BLOCKED SIMANTONNAYANA-050 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Dharmasindhu Simantakala frequency sentences
- BLOCKED SIMANTONNAYANA-051 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Dharmasindhu Simantakala Katyayana sentence

### simantonnayana::Gujarati Vishwakosh, Samskara::single::root — PARTIAL
Stages: simanta
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- P8 SIMANTONNAYANA-031 EXECUTABLE: IF (pregnancy.month_ordinal ∈ {6, 8} OR custom.prescribes_candidate ∈ {True}) THEN ALLOW — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Gujarati Vishwakosh, Samskara Simantonnayana subentry
- BLOCKED SIMANTONNAYANA-032 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — cite: Gujarati Vishwakosh, Samskara Simantonnayana subentry
- Non-gating (kept, not evaluated): SIMANTONNAYANA-033

### simantonnayana::Kathaka Grhyasutra (Laugaksi)::single::root — PARTIAL
Stages: simanta
Variant groups: P5-C01 (CROSS_SOURCE)

- P6 SIMANTONNAYANA-059 EXECUTABLE: IF pregnancy.month_ordinal ∈ {3} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Kathaka Grhyasutra (Laugaksi) LGS_31,1a
- BLOCKED SIMANTONNAYANA-060 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=paksha — cite: Kathaka Grhyasutra (Laugaksi) LGS_31,2

### simantonnayana::Muhurta Chintamani::single::root — PARTIAL
Stages: simanta
Variant groups: P7-C06 (CROSS_SOURCE), P7-C10 (CROSS_SOURCE), SIMANTA_MONTHS (CROSS_SOURCE), SIMANTA_WEEKDAYS (CROSS_SOURCE)

- P5 SIMANTONNAYANA-004 EXECUTABLE: IF (tithi.ordinal ∈ {4, 9, 14, 12, 6, 8} OR tithi.is_amavasya ∈ {True}) THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.8
- P6 SIMANTONNAYANA-001-P3C01 EXECUTABLE: IF pregnancy.month_ordinal ∈ {6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.8–10
- P8 SIMANTONNAYANA-001-P3C03 EXECUTABLE: IF lagna.sign ∈ {Aries, Gemini, Leo, Libra, Sagittarius, Aquarius} THEN ALLOW — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.8–10
- P8 SIMANTONNAYANA-001-P3C04 EXECUTABLE: IF navamsha.sign ∈ {Aries, Gemini, Leo, Libra, Sagittarius, Aquarius} THEN ALLOW — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.8–10
- P8 SIMANTONNAYANA-002 EXECUTABLE: IF vara ∈ {Thursday, Sunday, Tuesday} THEN RECOMMEND — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.8
- P8 SIMANTONNAYANA-003 EXECUTABLE: IF nakshatra.name ∈ {Mrigashira, Pushya, Mula, Shravana, Punarvasu, Hasta, Revati, Rohini, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada} THEN RECOMMEND — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.8
- BLOCKED SIMANTONNAYANA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.8–10
- BLOCKED SIMANTONNAYANA-006-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.8
- BLOCKED SIMANTONNAYANA-006-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.8
- BLOCKED SIMANTONNAYANA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: MC Samskaraprakarana5.8 commentary, Piyushadhara printed234/PDF288

### simantonnayana::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL
Stages: simanta

- P6 SIMANTONNAYANA-028 EXECUTABLE: IF pregnancy.month_ordinal ∈ {6, 8} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 14.15
- BLOCKED SIMANTONNAYANA-029 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Muhurta Ganapati 14.17

### simantonnayana::Muhurta Martanda (Narayana)::single::root — PARTIAL
Stages: simanta
Variant groups: P4C-DEFVAR-SIMANTONNAYANA-124 (DEFINITION_VARIANT), P7-C06 (CROSS_SOURCE), P7-C07 (CROSS_SOURCE)

- P5 SIMANTONNAYANA-124 EXECUTABLE: IF NOT_STATED[parva: DEFINITION_VARIANTS_UNRESOLVED_WITHOUT_EXPANSION: conflicting classical definitions; evaluated per alternative] THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Martanda (Narayana) 3.4 (p.24, n41) — alternatives: parva=MP: (tithi.ordinal ∈ {4, 9, 14} OR (tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True})); parva=VP: (tithi.ordinal ∈ {4, 9, 14} OR (tithi.ordinal ∈ {8, 14} OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True})); parva=VVS: (tithi.ordinal ∈ {4, 9, 14} OR ((paksha ∈ {Krishna} AND tithi.ordinal ∈ {8, 14}) OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True}))
- P6 SIMANTONNAYANA-123 EXECUTABLE: IF pregnancy.month_ordinal ∈ {4, 6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Muhurta Martanda (Narayana) 3.4 (p.24, n41)
- BLOCKED SIMANTONNAYANA-125 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=lagna_shuddhi — cite: Muhurta Martanda (Narayana) 3.4 (p.24, n41)
- BLOCKED SIMANTONNAYANA-126 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — cite: Muhurta Martanda (Narayana) 3.4 (p.24, n41)
- BLOCKED SIMANTONNAYANA-127 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=lagna — cite: Muhurta Martanda (Narayana) 3.4 (p.24, n41)
- BLOCKED SIMANTONNAYANA-128 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=paksha — cite: Muhurta Martanda (Narayana) 3.4 (p.24, n41)

### simantonnayana::Muhurtha (B.V.Raman)::single::root — PARTIAL
Stages: simanta
Variant groups: P2-C07 (CROSS_SOURCE), P7-C06 (CROSS_SOURCE), P7-C10 (CROSS_SOURCE), SIMANTA_MONTHS (CROSS_SOURCE), SIMANTA_WEEKDAYS (CROSS_SOURCE)
Edges: P4-EDGE-004
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- P5 SIMANTONNAYANA-009 PARTIAL: IF vara ∈ {Sunday, Tuesday, Saturday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman, Muhurtha, 1948 first-edition witness, VII p.57
- P6 SIMANTONNAYANA-007-C01 EXECUTABLE: IF pregnancy.month_ordinal ∈ {5, 7} THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman, Muhurtha, 1948 first-edition witness, VII pp.57–58
- P6 SIMANTONNAYANA-007-C02 EXECUTABLE: IF pregnancy.is_first ∈ {True} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman, Muhurtha, 1948 first-edition witness, VII pp.57–58
- BLOCKED SIMANTONNAYANA-007-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Raman, Muhurtha, 1948 first-edition witness, VII pp.57–58
- BLOCKED SIMANTONNAYANA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Raman, Muhurtha, 1948 first-edition witness, VII p.58
- BLOCKED SIMANTONNAYANA-052 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurtha (B.V.Raman) VII printed58/PDF63
- BLOCKED SIMANTONNAYANA-053 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurtha (B.V.Raman) VII printed57/PDF62
- BLOCKED SIMANTONNAYANA-054 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Muhurtha (B.V.Raman) VII printed57/PDF62

### simantonnayana::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — PARTIAL
Variant groups: P4C-DEFVAR-SIMANTONNAYANA-072 (DEFINITION_VARIANT), P5-C01 (CROSS_SOURCE), P7-C06 (CROSS_SOURCE), P7-C10 (CROSS_SOURCE)

- P5 SIMANTONNAYANA-072 EXECUTABLE: IF NOT_STATED[parva: DEFINITION_VARIANTS_UNRESOLVED_WITHOUT_EXPANSION: conflicting classical definitions; evaluated per alternative] THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.322 — alternatives: parva=MP: (tithi.ordinal ∈ {4, 9, 14} OR (tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True})); parva=VP: (tithi.ordinal ∈ {4, 9, 14} OR (tithi.ordinal ∈ {8, 14} OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True})); parva=VVS: (tithi.ordinal ∈ {4, 9, 14} OR ((paksha ∈ {Krishna} AND tithi.ordinal ∈ {8, 14}) OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True}))
- P8 SIMANTONNAYANA-073 EXECUTABLE: IF vara ∈ {Tuesday, Thursday, Sunday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.322
- BLOCKED SIMANTONNAYANA-069 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.320–321
- BLOCKED SIMANTONNAYANA-070 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.321
- BLOCKED SIMANTONNAYANA-071 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.321
- BLOCKED SIMANTONNAYANA-074 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.322
- BLOCKED SIMANTONNAYANA-075 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.322
- BLOCKED SIMANTONNAYANA-076 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.323–325
- Non-resolving evidence (never resolves): SIMANTONNAYANA-078, SIMANTONNAYANA-079, SIMANTONNAYANA-080

### simantonnayana::Narada Samhita (Jyotisha)::single::root — PARTIAL
Stages: simanta
Variant groups: P3-C02 (IN_SOURCE), P7-C10 (CROSS_SOURCE)

- P5 SIMANTONNAYANA-041 EXECUTABLE: IF nakshatra.name ∈ {Mula, Jyeshtha, Ardra, Ashlesha, Vishakha, Krittika, PurvaPhalguni, PurvaAshadha, PurvaBhadrapada, Bharani, Magha} THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Samhita (Jyotisha) 18.2
- P6 SIMANTONNAYANA-035 EXECUTABLE: IF pregnancy.month_ordinal ∈ {4, 6, 8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Samhita (Jyotisha) 18.1
- P8 SIMANTONNAYANA-046 EXECUTABLE: IF nakshatra.name ∈ {Punarvasu} THEN RECOMMEND — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Samhita (Jyotisha) 6.9
- P8 SIMANTONNAYANA-047 EXECUTABLE: IF nakshatra.name ∈ {Dhanishtha, Shatabhisha, Revati} THEN ALLOW — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Samhita (Jyotisha) 6.23–25; printed72/PDF82
- BLOCKED SIMANTONNAYANA-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Narada Samhita (Jyotisha) 18.1
- BLOCKED SIMANTONNAYANA-037 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Narada Samhita (Jyotisha) 18.1
- BLOCKED SIMANTONNAYANA-038 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Narada Samhita (Jyotisha) 18.1
- BLOCKED SIMANTONNAYANA-039 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Narada Samhita (Jyotisha) 18.2 root
- BLOCKED SIMANTONNAYANA-040 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Narada Samhita (Jyotisha) 18.2 Hindi tika
- BLOCKED SIMANTONNAYANA-042 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Narada Samhita (Jyotisha) 18.3
- BLOCKED SIMANTONNAYANA-043 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Narada Samhita (Jyotisha) 18.5
- BLOCKED SIMANTONNAYANA-044 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Narada Samhita (Jyotisha) 18.5
- BLOCKED SIMANTONNAYANA-045 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Narada Samhita (Jyotisha) 18.5

### simantonnayana::Shighrabodha (with Hindi commentary)::single::root — PARTIAL
Stages: simanta
Variant groups: P5-C01 (CROSS_SOURCE), P7-C06 (CROSS_SOURCE), P7-C10 (CROSS_SOURCE)

- P5 SIMANTONNAYANA-086 EXECUTABLE: IF lagna.sign ∈ {Aries, Cancer, Libra, Capricorn} THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Shighrabodha (with Hindi commentary) v.5, printed p.45 (inferred)
- P6 SIMANTONNAYANA-082 EXECUTABLE: IF pregnancy.month_ordinal ∈ {8} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: INTEGER_EQUALITY on caller-supplied pregnancy month ordinal; month system/counting NOT_STATED_IN_TEXTS unless the profile states it — cite: Shighrabodha (with Hindi commentary) Pumsavana-simanta muhurta v.5, printed p.45 (inferred)
- P8 SIMANTONNAYANA-084 EXECUTABLE: IF vara ∈ {Tuesday, Sunday, Thursday} THEN RECOMMEND — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Shighrabodha (with Hindi commentary) v.4, printed p.45 (inferred)
- BLOCKED SIMANTONNAYANA-083 NON_EXECUTABLE/IN_SOURCE_CROSS_REFERENCE factor=nakshatra — cite: Shighrabodha (with Hindi commentary) v.4, printed p.45 (inferred)
- BLOCKED SIMANTONNAYANA-085 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=tithi — cite: Shighrabodha (with Hindi commentary) v.4, printed p.45 (inferred)

### simantonnayana::Vidyamadhaviya (Vidyamadhava)::single::commentary — PARTIAL
Stages: simanta
Variant groups: P7-C06 (CROSS_SOURCE), P7-C07 (CROSS_SOURCE)

- P5 SIMANTONNAYANA-134 EXECUTABLE: IF (tithi.is_amavasya ∈ {True} OR tithi.ordinal ∈ {4, 9, 14}) THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 comm. (p.17, n36)
- P6 SIMANTONNAYANA-133 EXECUTABLE: IF (pregnancy.month_ordinal ∈ {4, 6, 8} AND pregnancy.month_system ∈ {solar}) THEN REQUIRE — applies when (scope.stage ∈ {simanta} AND pregnancy.is_first ∈ {True}) — endpoints: INTEGER_EQUALITY on solar pregnancy month ordinal (source states solar) — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 comm. (p.17, n36)
- P6 SIMANTONNAYANA-135 EXECUTABLE: IF pregnancy.month_system ∈ {solar} THEN REQUIRE — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 comm. (p.17, n36)
- P8 SIMANTONNAYANA-138 EXECUTABLE: IF tithi.ordinal ∈ {15} THEN ALLOW — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 comm. (p.17, n36)
- BLOCKED SIMANTONNAYANA-132 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=nakshatra — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 comm. (p.17, n36)
- BLOCKED SIMANTONNAYANA-136 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=tithi — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 comm. (p.17, n36)
- BLOCKED SIMANTONNAYANA-137 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=bhadra — cite: Vidyamadhaviya (Vidyamadhava) vol.II 6.8 comm. (p.17, n36)

### simantonnayana::Viramitrodaya, Samskara Prakasha (Mitra Mishra)::single::root — PARTIAL
Stages: simanta
Variant groups: P6-C08 (CROSS_SOURCE), P6-C09 (CROSS_SOURCE), P7-C06 (CROSS_SOURCE), P7-C10 (CROSS_SOURCE)
Edges: P6-EDGE-005

- P5 SIMANTONNAYANA-119 EXECUTABLE: IF tithi.ordinal ∈ {8, 6, 4, 9, 14} THEN FORBID — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.175
- P8 SIMANTONNAYANA-109 EXECUTABLE: IF pregnancy.month_ordinal ∈ {3} THEN ALLOW — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.173
- P8 SIMANTONNAYANA-110 EXECUTABLE: IF pregnancy.month_ordinal ∈ {4, 5, 6} THEN ALLOW — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.173
- P8 SIMANTONNAYANA-111 EXECUTABLE: IF pregnancy.month_ordinal ∈ {4, 6, 7, 8} THEN ALLOW — applies when scope.stage ∈ {simanta} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.173
- BLOCKED SIMANTONNAYANA-108 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.173
- BLOCKED SIMANTONNAYANA-113 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=calendar_recording — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.174
- BLOCKED SIMANTONNAYANA-114 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=calendar_recording — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.174
- BLOCKED SIMANTONNAYANA-115 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=calendar_recording — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.174
- BLOCKED SIMANTONNAYANA-116 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.174
- BLOCKED SIMANTONNAYANA-117 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.175
- BLOCKED SIMANTONNAYANA-118 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.175
- BLOCKED SIMANTONNAYANA-120 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.175
- BLOCKED SIMANTONNAYANA-121 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.175
- BLOCKED SIMANTONNAYANA-122 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Viramitrodaya, Samskara Prakasha (Mitra Mishra) p.175
- Non-gating (kept, not evaluated): SIMANTONNAYANA-112

### simantonnayana::Agnivesya Grhyasutra::single::root — UNRESOLVED
Variant groups: P5-C01 (CROSS_SOURCE)

- BLOCKED SIMANTONNAYANA-064 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=masa — cite: Agnivesya Grhyasutra 2.1.2.2

### simantonnayana::Bharadvaja Grhyasutra::single::root — UNRESOLVED
Variant groups: P5-C01 (CROSS_SOURCE)

- BLOCKED SIMANTONNAYANA-062 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=masa — cite: Bharadvaja Grhyasutra 1.21.1

### simantonnayana::Hiranyakesi Grhyasutra::single::root — UNRESOLVED
Variant groups: P5-C01 (CROSS_SOURCE)

- BLOCKED SIMANTONNAYANA-063 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=masa — cite: Hiranyakesi Grhyasutra 2.1.1.2
- Non-gating (kept, not evaluated): SIMANTONNAYANA-106, SIMANTONNAYANA-107

### simantonnayana::Jaiminiya Grhyasutra::single::root — UNRESOLVED
Variant groups: P5-C01 (CROSS_SOURCE)

- BLOCKED SIMANTONNAYANA-065 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=masa — cite: Jaiminiya Grhyasutra JaimGS_1.7
- BLOCKED SIMANTONNAYANA-066 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — cite: Jaiminiya Grhyasutra JaimGS_1.7

### simantonnayana::Vaikhanasa Grhyasutra::single::root — UNRESOLVED
Variant groups: P5-C01 (CROSS_SOURCE)

- BLOCKED SIMANTONNAYANA-067 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=masa — cite: Vaikhanasa Grhyasutra 1.3.12
- BLOCKED SIMANTONNAYANA-068 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=time_of_day — cite: Vaikhanasa Grhyasutra 1.3.11–12

### simantonnayana::Visnu Smrti::single::root — UNRESOLVED
Variant groups: P6-C08 (CROSS_SOURCE)

- BLOCKED SIMANTONNAYANA-092 NON_EXECUTABLE/DO_NOT_IMPLEMENT factor=masa — cite: Visnu Smrti ViS_27.3

### simantonnayana::Muhurta Martanda (Narayana)::single::commentary — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): SIMANTONNAYANA-129

## chhathi_shashthi_puja (PRIORITY)

- Inputs used by executable checks: birth.relative_day, child.sex, custom.selected_relative_day, gift.is_food, scope.performer, scope.stage, time.day_or_night, time.named_segments
- Complete profiles: chhathi_shashthi_puja::Baudhayaniya Brahmakarmasamuccaya::single::root, chhathi_shashthi_puja::Drik::single::root, chhathi_shashthi_puja::Gujarati Vishwakosh, Samskara::single::root, chhathi_shashthi_puja::Muhurta Ganapati::1910_claimed_typed::root, chhathi_shashthi_puja::Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga)::single::root, chhathi_shashthi_puja::Samskara Kaustubha (Anantadeva)::single::root
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, sequence, tara_bala, tithi, vara, yoga | STATED: apavada, event_relative_day, scope, time_of_day | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### chhathi_shashthi_puja::Baudhayaniya Brahmakarmasamuccaya::single::root — COMPLETE
Stages: neonatal_shashthi
Variant groups: P2-C01 (CROSS_SOURCE), P5-C09 (CROSS_SOURCE), P6-C01 (CROSS_SOURCE)

- P6 CHHATHI_SHASHTHI_PUJA-006 EXECUTABLE: IF "first_yama_of_night" ∈ time.named_segments THEN REQUIRE — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: CALLER_DECLARED named segment membership; segment boundaries NOT_STATED_IN_TEXTS — cite: Brahmakarmasamuccaya Samskarakanda21 procedure
- P6 CHHATHI_SHASHTHI_PUJA-010 EXECUTABLE: IF "pradosha" ∈ time.named_segments THEN REQUIRE — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: CALLER_DECLARED named segment membership; segment boundaries NOT_STATED_IN_TEXTS — cite: Brahmakarmasamuccaya Samskarakanda21 quoting Samskararatnamala; typed witness, print edition U
- P6 CHHATHI_SHASHTHI_PUJA-018 EXECUTABLE: IF (birth.relative_day ∈ {6, 7} AND birth.relative_day = custom.selected_relative_day AND scope.performer ∈ {father, other_pure_performer}) THEN REQUIRE — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: INTEGER_EQUALITY on caller-supplied birth-relative day ordinal; day-counting convention (sunrise/elapsed) NOT_STATED_IN_TEXTS — cite: Baudhayaniya Brahmakarmasamuccaya Samskarakanda21 opening/procedure
- P8 CHHATHI_SHASHTHI_PUJA-005 EXECUTABLE: IF (birth.relative_day ∈ {6, 7} AND birth.relative_day = custom.selected_relative_day) THEN ALLOW — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: INTEGER_EQUALITY on caller-supplied birth-relative day ordinal; day-counting convention (sunrise/elapsed) NOT_STATED_IN_TEXTS — cite: Baudhayaniya Brahmakarmasamuccaya, Samskarakanda21, opening/procedure; typed witness, print edition U
- Non-gating (kept, not evaluated): CHHATHI_SHASHTHI_PUJA-019

### chhathi_shashthi_puja::Drik::single::root — COMPLETE
Stages: neonatal_shashthi
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- P8 CHHATHI_SHASHTHI_PUJA-007 EXECUTABLE: IF birth.relative_day ∈ {6} THEN ALLOW — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: INTEGER_EQUALITY on caller-supplied birth-relative day ordinal; day-counting convention (sunrise/elapsed) NOT_STATED_IN_TEXTS — cite: Drik Shashthi-puja note; modern Hindi webpage
- Non-gating (kept, not evaluated): CHHATHI_SHASHTHI_PUJA-012

### chhathi_shashthi_puja::Gujarati Vishwakosh, Samskara::single::root — COMPLETE
Stages: neonatal_shashthi
Variant groups: P5-C09 (CROSS_SOURCE)
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- P6 CHHATHI_SHASHTHI_PUJA-017 EXECUTABLE: IF birth.relative_day ∈ {6} THEN REQUIRE — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: INTEGER_EQUALITY on caller-supplied birth-relative day ordinal; day-counting convention (sunrise/elapsed) NOT_STATED_IN_TEXTS — cite: Gujarati Vishwakosh, Samskara Chhathi subentry

### chhathi_shashthi_puja::Muhurta Ganapati::1910_claimed_typed::root — COMPLETE
Stages: jivanti_fifth_day, neonatal_shashthi
Variant groups: P5-C09 (CROSS_SOURCE), P6-C01 (CROSS_SOURCE)

- P6 CHHATHI_SHASHTHI_PUJA-013 EXECUTABLE: IF birth.relative_day ∈ {5} THEN REQUIRE — applies when scope.stage ∈ {jivanti_fifth_day} — endpoints: INTEGER_EQUALITY on caller-supplied birth-relative day ordinal; day-counting convention (sunrise/elapsed) NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 14.42
- P6 CHHATHI_SHASHTHI_PUJA-014 EXECUTABLE: IF time.day_or_night ∈ {night} THEN REQUIRE — applies when scope.stage ∈ {jivanti_fifth_day} — endpoints: CALLER_DECLARED day/night; night boundaries NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 14.42
- P6 CHHATHI_SHASHTHI_PUJA-015 EXECUTABLE: IF birth.relative_day ∈ {6} THEN REQUIRE — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: INTEGER_EQUALITY on caller-supplied birth-relative day ordinal; day-counting convention (sunrise/elapsed) NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 14.42
- Non-gating (kept, not evaluated): CHHATHI_SHASHTHI_PUJA-016

### chhathi_shashthi_puja::Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga)::single::root — COMPLETE
Stages: birth_impurity_gift_exchange, neonatal_shashthi
Variant groups: P4C-ALT-CHHATHI-022-SCOPE (IN_SOURCE), P5-C09 (CROSS_SOURCE), P6-C01 (CROSS_SOURCE), P7A-ALT-CHHATHI-021 (IN_SOURCE)

- P6 CHHATHI_SHASHTHI_PUJA-021 EXECUTABLE: IF birth.relative_day ∈ {5, 6} THEN REQUIRE — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: INTEGER_EQUALITY on caller-supplied birth-relative day ordinal; day-counting convention (sunrise/elapsed) NOT_STATED_IN_TEXTS — cite: Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) Prathama kanda 16 (Shashthi-puja), printed p.454 — alternatives: FIVE_AND_SIX: birth.relative_day ∈ {5, 6}; SIX_ONLY: birth.relative_day ∈ {6}
- P6 CHHATHI_SHASHTHI_PUJA-022 EXECUTABLE: IF "purvaratra" ∈ time.named_segments THEN REQUIRE — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: CALLER_DECLARED named segment membership; segment boundaries NOT_STATED_IN_TEXTS — cite: Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) Prathama kanda 16, printed p.454
- P8 CHHATHI_SHASHTHI_PUJA-032 EXECUTABLE: IF (birth.relative_day ∈ {1, 5, 6, 10} AND gift.is_food ∈ {False}) THEN ALLOW — applies when scope.stage ∈ {birth_impurity_gift_exchange} — endpoints: INTEGER_EQUALITY on caller-supplied birth-relative day ordinal; day-counting convention (sunrise/elapsed) NOT_STATED_IN_TEXTS — cite: Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga) Prathama kanda 16, printed p.460
- Non-gating (kept, not evaluated): CHHATHI_SHASHTHI_PUJA-023, CHHATHI_SHASHTHI_PUJA-024, CHHATHI_SHASHTHI_PUJA-025, CHHATHI_SHASHTHI_PUJA-026, CHHATHI_SHASHTHI_PUJA-027, CHHATHI_SHASHTHI_PUJA-028, CHHATHI_SHASHTHI_PUJA-029, CHHATHI_SHASHTHI_PUJA-030, CHHATHI_SHASHTHI_PUJA-031, CHHATHI_SHASHTHI_PUJA-033

### chhathi_shashthi_puja::Samskara Kaustubha (Anantadeva)::single::root — COMPLETE
Stages: birth_impurity_exemption, neonatal_shashthi
Variant groups: P6-C01 (CROSS_SOURCE), P6-C02 (CROSS_SOURCE)

- P6 CHHATHI_SHASHTHI_PUJA-049 EXECUTABLE: IF (birth.relative_day ≥ 5 [closed] AND "first_watch_of_night" ∈ time.named_segments) THEN REQUIRE — applies when scope.stage ∈ {neonatal_shashthi} — endpoints: CLOSED lower bound day>=5; upper bound NOT_STATED; CALLER_DECLARED named segment membership; segment boundaries NOT_STATED_IN_TEXTS — cite: Samskara Kaustubha (Anantadeva) pdf 144 (f.61)
- P8 CHHATHI_SHASHTHI_PUJA-050 EXECUTABLE: IF birth.relative_day ∈ {1, 5, 6, 8, 10} THEN ALLOW — applies when scope.stage ∈ {birth_impurity_exemption} — endpoints: INTEGER_EQUALITY on caller-supplied birth-relative day ordinal; day-counting convention (sunrise/elapsed) NOT_STATED_IN_TEXTS — cite: Samskara Kaustubha (Anantadeva) pdf 144 (f.61)
- Non-gating (kept, not evaluated): CHHATHI_SHASHTHI_PUJA-051, CHHATHI_SHASHTHI_PUJA-052, CHHATHI_SHASHTHI_PUJA-053

### chhathi_shashthi_puja::Samskara Ganapati (Ramakrishna Pandit)::single::root — PARTIAL
Stages: bali_and_food_gift, birth_impurity_exemption, gold_gift, seventh_day_vighnesha_protection, sixth_night_protection
Variant groups: P6-C01 (CROSS_SOURCE), P6-C02 (CROSS_SOURCE)

- P6 CHHATHI_SHASHTHI_PUJA-044 EXECUTABLE: IF (birth.relative_day ∈ {6} AND time.day_or_night ∈ {night}) THEN REQUIRE — applies when scope.stage ∈ {sixth_night_protection} — endpoints: INTEGER_EQUALITY on caller-supplied birth-relative day ordinal; day-counting convention (sunrise/elapsed) NOT_STATED_IN_TEXTS — cite: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449)
- P6 CHHATHI_SHASHTHI_PUJA-046 EXECUTABLE: IF birth.relative_day ∈ {7} THEN REQUIRE — applies when scope.stage ∈ {seventh_day_vighnesha_protection} — endpoints: INTEGER_EQUALITY on caller-supplied birth-relative day ordinal; day-counting convention (sunrise/elapsed) NOT_STATED_IN_TEXTS — cite: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449)
- P6 CHHATHI_SHASHTHI_PUJA-047 EXECUTABLE: IF "sayahna" ∈ time.named_segments THEN REQUIRE — applies when scope.stage ∈ {seventh_day_vighnesha_protection} — endpoints: CALLER_DECLARED named segment membership; segment boundaries NOT_STATED_IN_TEXTS — cite: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449)
- P8 CHHATHI_SHASHTHI_PUJA-039 EXECUTABLE: IF (birth.relative_day ∈ {1, 6, 10} AND child.sex ∈ {son}) THEN ALLOW — applies when scope.stage ∈ {birth_impurity_exemption} — endpoints: INTEGER_EQUALITY on caller-supplied birth-relative day ordinal; day-counting convention (sunrise/elapsed) NOT_STATED_IN_TEXTS — cite: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449)
- P8 CHHATHI_SHASHTHI_PUJA-040 EXECUTABLE: IF ((scope.stage ∈ {gold_gift} AND birth.relative_day ∈ {1, 6, 7}) OR (scope.stage ∈ {bali_and_food_gift} AND birth.relative_day ∈ {10})) THEN ALLOW — applies when scope.stage ∈ {gold_gift, bali_and_food_gift} — endpoints: INTEGER_EQUALITY on caller-supplied birth-relative day ordinal; day-counting convention (sunrise/elapsed) NOT_STATED_IN_TEXTS — cite: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449)
- BLOCKED CHHATHI_SHASHTHI_PUJA-041 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=time_of_day — cite: Samskara Ganapati (Ramakrishna Pandit) pdf 507 (p.449)
- Non-gating (kept, not evaluated): CHHATHI_SHASHTHI_PUJA-038, CHHATHI_SHASHTHI_PUJA-042, CHHATHI_SHASHTHI_PUJA-043, CHHATHI_SHASHTHI_PUJA-045, CHHATHI_SHASHTHI_PUJA-048

### chhathi_shashthi_puja::Brahma Purana::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): CHHATHI_SHASHTHI_PUJA-034

### chhathi_shashthi_puja::Brahmavaivartapurana::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): CHHATHI_SHASHTHI_PUJA-009, CHHATHI_SHASHTHI_PUJA-011
- Non-resolving evidence (never resolves): CHHATHI_SHASHTHI_PUJA-001, CHHATHI_SHASHTHI_PUJA-002, CHHATHI_SHASHTHI_PUJA-003, CHHATHI_SHASHTHI_PUJA-008

### chhathi_shashthi_puja::Devibhagavatapurana::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): CHHATHI_SHASHTHI_PUJA-004

### chhathi_shashthi_puja::Markandeya Purana::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): CHHATHI_SHASHTHI_PUJA-036, CHHATHI_SHASHTHI_PUJA-037

### chhathi_shashthi_puja::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): CHHATHI_SHASHTHI_PUJA-020

### chhathi_shashthi_puja::Vishnu Purana::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): CHHATHI_SHASHTHI_PUJA-035

## griha_pravesh_new (PRIORITY)

- Griha pravesh subtype: apurva
- Inputs used by executable checks: ayana, lagna.category, lagna.sign, masa.name, nakshatra.name, navamsha.category, navamsha.sign, scope.actor, scope.stage, sun.sign, time.named_segments, tithi.is_amavasya, tithi.ordinal, vara
- Complete profiles: griha_pravesh_new::Sankhayana Grhyasutra::single::root
- Factor status: NOT_STATED_IN_TEXTS: abhijit, age, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, ganda_moola, karana, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, sequence, yoga | STATED: adhika_masa, apavada, ayana, chandra_bala, eclipses, event_relative_day, guru_shukra_asta, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, scope, tara_bala, time_of_day, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### griha_pravesh_new::Sankhayana Grhyasutra::single::root — COMPLETE
Stages: brhat_oblations, rathantara_oblations, vamadevya_oblations
Variant groups: P7-C03 (CROSS_SOURCE)

- P6 GRIHA_PRAVESH_NEW-042 EXECUTABLE: IF ((scope.stage ∈ {rathantara_oblations} AND "forenoon" ∈ time.named_segments) OR (scope.stage ∈ {vamadevya_oblations} AND "midday" ∈ time.named_segments) OR (scope.stage ∈ {brhat_oblations} AND "afternoon" ∈ time.named_segments)) THEN REQUIRE — applies when scope.stage ∈ {rathantara_oblations, vamadevya_oblations, brhat_oblations} — endpoints: CALLER_DECLARED named segment membership; segment boundaries NOT_STATED_IN_TEXTS — cite: Sankhayana Grhyasutra ŚGS_3.4.5–7
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-043

### griha_pravesh_new::Agni Purana::single::root — PARTIAL
Stages: new_house_entry
Variant groups: P7-C02 (CROSS_SOURCE)

- P8 GRIHA_PRAVESH_NEW-067 EXECUTABLE: IF nakshatra.name ∈ {Dhanishtha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Shatabhisha} THEN ALLOW — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Agni Purana 121.41cd
- BLOCKED GRIHA_PRAVESH_NEW-069 NON_EXECUTABLE/TEXT_SEMANTICS_AMBIGUOUS factor=adhika_masa — cite: Agni Purana 121.39–40
- BLOCKED GRIHA_PRAVESH_NEW-070 NON_EXECUTABLE/TEXT_SEMANTICS_AMBIGUOUS factor=guru_shukra_asta — cite: Agni Purana 121.40ab
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-068

### griha_pravesh_new::Muhurta Chintamani with Pramitakshara commentary::single::commentary — PARTIAL
Stages: new_house_entry
Variant groups: P7-C04 (CROSS_SOURCE)
Edges: P7-EDGE-002

- P7 GRIHA_PRAVESH_NEW-094 EXECUTABLE grade=middling_as_stated: IF masa.name ∈ {Margashirsha, Kartika} THEN QUALIFIED — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 rows 8-9 (on 13.2)
- BLOCKED GRIHA_PRAVESH_NEW-085 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=ayana — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 (on 13.2)
- BLOCKED GRIHA_PRAVESH_NEW-093 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=masa — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 rows 8-9 (on 13.2)

### griha_pravesh_new::Muhurta Chintamani::single::root — PARTIAL
Stages: new_house_entry
Variant groups: P7-C04 (CROSS_SOURCE)
Edges: P4-EDGE-005

- P8 GRIHA_PRAVESH_NEW-001-P3C01 EXECUTABLE: IF masa.name ∈ {Jyeshtha, Magha, Phalguna, Vaishakha} THEN RECOMMEND — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 13.1
- P8 GRIHA_PRAVESH_NEW-001-P3C02 EXECUTABLE: IF ayana ∈ {Uttarayana} THEN RECOMMEND — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 13.1
- BLOCKED GRIHA_PRAVESH_NEW-033 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Muhurta Chintamani 5.26–28 +13.2
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-002-P3C01, GRIHA_PRAVESH_NEW-002-P3C02, GRIHA_PRAVESH_NEW-003-P3C01, GRIHA_PRAVESH_NEW-003-P3C02, GRIHA_PRAVESH_NEW-003-P3C03, GRIHA_PRAVESH_NEW-003-P3C04, GRIHA_PRAVESH_NEW-003-P3C05, GRIHA_PRAVESH_NEW-003-P3C06, GRIHA_PRAVESH_NEW-004-P3C01, GRIHA_PRAVESH_NEW-004-P3C02, GRIHA_PRAVESH_NEW-004-P3C03, GRIHA_PRAVESH_NEW-004-P3C04

### griha_pravesh_new::Muhurta Ganapati::1885_naval_kishore_scan::root — PARTIAL
Stages: new_house_entry
Variant groups: P4-C04 (CROSS_SOURCE), P7-C02 (CROSS_SOURCE)
Edges: P4-EDGE-006

- P8 GRIHA_PRAVESH_NEW-011 EXECUTABLE: IF nakshatra.name ∈ {UttaraPhalguni} THEN RECOMMEND — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 4.27
- BLOCKED GRIHA_PRAVESH_NEW-034 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Muhurta Ganapati 14.73–74
- BLOCKED GRIHA_PRAVESH_NEW-035 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — cite: Muhurta Ganapati 22.22
- BLOCKED GRIHA_PRAVESH_NEW-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Muhurta Ganapati 22.10
- BLOCKED GRIHA_PRAVESH_NEW-037 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Ganapati 22.10,15
- BLOCKED GRIHA_PRAVESH_NEW-038 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Muhurta Ganapati 22.12

### griha_pravesh_new::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL
Stages: new_house_entry
Variant groups: P4-C04 (CROSS_SOURCE), P7-C02 (CROSS_SOURCE), P7-C04 (CROSS_SOURCE)
Edges: P4-EDGE-008

- P5 GRIHA_PRAVESH_NEW-019 EXECUTABLE: IF masa.name ∈ {Chaitra} THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 22.10
- P5 GRIHA_PRAVESH_NEW-020 EXECUTABLE: IF vara ∈ {Tuesday, Sunday} THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 22.10
- P5 GRIHA_PRAVESH_NEW-021 PARTIAL: IF tithi.is_amavasya ∈ {True} THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 22.10
- P6 GRIHA_PRAVESH_NEW-012 EXECUTABLE: IF ayana ∈ {Uttarayana} THEN REQUIRE — applies when (scope.stage ∈ {new_house_entry} AND scope.actor ∈ {king}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 22.1
- P7 GRIHA_PRAVESH_NEW-022 EXECUTABLE grade=disfavoured_as_stated: IF (lagna.category ∈ {movable} AND navamsha.category ∈ {movable}) THEN QUALIFIED — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 22.11
- P8 GRIHA_PRAVESH_NEW-014 EXECUTABLE: IF masa.name ∈ {Magha, Phalguna, Vaishakha, Jyeshtha} THEN RECOMMEND — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 22.2
- P8 GRIHA_PRAVESH_NEW-015 EXECUTABLE: IF masa.name ∈ {Shravana, Margashirsha, Kartika} THEN RECOMMEND — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 22.2–3
- P8 GRIHA_PRAVESH_NEW-016 EXECUTABLE: IF nakshatra.name ∈ {UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Anuradha, Revati, Rohini, Mrigashira, Chitra} THEN RECOMMEND — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 22.4
- P8 GRIHA_PRAVESH_NEW-017 EXECUTABLE: IF vara ∈ {Wednesday, Thursday, Friday} THEN RECOMMEND — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 22.9
- BLOCKED GRIHA_PRAVESH_NEW-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Muhurta Ganapati 22.9
- BLOCKED GRIHA_PRAVESH_NEW-023 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Ganapati 22.11
- BLOCKED GRIHA_PRAVESH_NEW-024 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Muhurta Ganapati 22.12
- BLOCKED GRIHA_PRAVESH_NEW-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Muhurta Ganapati 22.12
- BLOCKED GRIHA_PRAVESH_NEW-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Muhurta Ganapati 22.12
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-013, GRIHA_PRAVESH_NEW-027, GRIHA_PRAVESH_NEW-028, GRIHA_PRAVESH_NEW-029

### griha_pravesh_new::Muhurtha (B.V.Raman)::single::root — PARTIAL
Stages: new_house_entry
Variant groups: NEW_ENTRY_LAGNA (CROSS_SOURCE)
Edges: P4-EDGE-007
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- P4 GRIHA_PRAVESH_NEW-007-C03-P4C02 EXECUTABLE: IF navamsha.sign ∈ {Taurus} THEN CANCEL_GUARD — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136
- P5 GRIHA_PRAVESH_NEW-007-C03-P4C01 EXECUTABLE: IF lagna.category ∈ {movable} THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136
- P5 GRIHA_PRAVESH_NEW-009 PARTIAL: IF wife.pregnancy_months_elapsed > 6 (open) THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman Muhurtha first-edition1948, printed136/PDF129
- P7 GRIHA_PRAVESH_NEW-007-C02 EXECUTABLE grade=ordinary_as_stated: IF lagna.category ∈ {dual} THEN QUALIFIED — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136
- P8 GRIHA_PRAVESH_NEW-007-C01 EXECUTABLE: IF lagna.category ∈ {fixed} THEN RECOMMEND — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136
- BLOCKED GRIHA_PRAVESH_NEW-007-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136
- BLOCKED GRIHA_PRAVESH_NEW-007-C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136
- BLOCKED GRIHA_PRAVESH_NEW-007-C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136
- BLOCKED GRIHA_PRAVESH_NEW-007-C07 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136

### griha_pravesh_new::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — PARTIAL
Stages: new_house_entry
Variant groups: P5-C04 (IN_SOURCE), P5-C06 (CROSS_SOURCE), P7-C02 (CROSS_SOURCE), P7-C03 (CROSS_SOURCE), P7-C04 (CROSS_SOURCE)

- P5 GRIHA_PRAVESH_NEW-053 EXECUTABLE: IF vara ∈ {Sunday, Tuesday} THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.716
- P5 GRIHA_PRAVESH_NEW-054 EXECUTABLE: IF (tithi.is_amavasya ∈ {True} OR tithi.ordinal ∈ {4, 9, 14}) THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.716
- BLOCKED GRIHA_PRAVESH_NEW-048 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.713
- BLOCKED GRIHA_PRAVESH_NEW-049 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.713
- BLOCKED GRIHA_PRAVESH_NEW-050 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.714
- BLOCKED GRIHA_PRAVESH_NEW-051 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.715
- BLOCKED GRIHA_PRAVESH_NEW-052 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.715
- BLOCKED GRIHA_PRAVESH_NEW-055 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.716
- BLOCKED GRIHA_PRAVESH_NEW-056 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.717
- BLOCKED GRIHA_PRAVESH_NEW-057 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.717
- BLOCKED GRIHA_PRAVESH_NEW-058 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.718
- BLOCKED GRIHA_PRAVESH_NEW-059 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.719
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-060, GRIHA_PRAVESH_NEW-061, GRIHA_PRAVESH_NEW-062
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-064, GRIHA_PRAVESH_NEW-065, GRIHA_PRAVESH_NEW-066

### griha_pravesh_new::Shighrabodha (with Hindi commentary)::single::root — PARTIAL
Variant groups: P5-C06 (CROSS_SOURCE), P7-C02 (CROSS_SOURCE), P7-C04 (CROSS_SOURCE)

- P5 GRIHA_PRAVESH_NEW-073 EXECUTABLE: IF nakshatra.name ∈ {Vishakha, Bharani, Ashlesha, Mrigashira} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Shighrabodha (with Hindi commentary) Grihapravesha v.41, printed p.53 (inferred)
- P5 GRIHA_PRAVESH_NEW-074 EXECUTABLE: IF (tithi.is_amavasya ∈ {True} OR tithi.ordinal ∈ {4, 9, 14}) THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Shighrabodha (with Hindi commentary) v.41, printed p.53 (inferred)
- P5 GRIHA_PRAVESH_NEW-075 EXECUTABLE: IF vara ∈ {Tuesday, Sunday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Shighrabodha (with Hindi commentary) v.41, printed p.53 (inferred)
- P8 GRIHA_PRAVESH_NEW-077 EXECUTABLE: IF lagna.sign ∈ {Taurus, Leo, Scorpio, Aquarius} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Shighrabodha (with Hindi commentary) v.42, printed p.53 (inferred)
- BLOCKED GRIHA_PRAVESH_NEW-076 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Shighrabodha (with Hindi commentary) v.42, printed p.53 (inferred)
- BLOCKED GRIHA_PRAVESH_NEW-078 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Shighrabodha (with Hindi commentary) v.42, printed p.53 (inferred)
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-079

### griha_pravesh_new::Vidyamadhaviya (Vidyamadhava)::single::root — PARTIAL
Stages: new_house_entry
Variant groups: P7-C02 (CROSS_SOURCE), P7-C04 (CROSS_SOURCE)

- P5 GRIHA_PRAVESH_NEW-102 EXECUTABLE: IF sun.sign ∈ {Aquarius, Virgo, Cancer} THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Vidyamadhaviya (Vidyamadhava) vol.II (p.288, n302)
- BLOCKED GRIHA_PRAVESH_NEW-095 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Vidyamadhaviya (Vidyamadhava) vol.II v.18 (p.283, n297)
- BLOCKED GRIHA_PRAVESH_NEW-096 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Vidyamadhaviya (Vidyamadhava) vol.II v.18 (p.283, n297)
- BLOCKED GRIHA_PRAVESH_NEW-103 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Vidyamadhaviya (Vidyamadhava) vol.II (p.288, n302)
- BLOCKED GRIHA_PRAVESH_NEW-104 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Vidyamadhaviya (Vidyamadhava) vol.II (p.288, n302)
- BLOCKED GRIHA_PRAVESH_NEW-105 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Vidyamadhaviya (Vidyamadhava) vol.II (p.288, n302)

### griha_pravesh_new::Bharadvaja Grhyasutra::single::root — UNRESOLVED
Variant groups: P7-C02 (CROSS_SOURCE)

- BLOCKED GRIHA_PRAVESH_NEW-040 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=paksha — cite: Bharadvaja Grhyasutra 2.4.1
- BLOCKED GRIHA_PRAVESH_NEW-041 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — cite: Bharadvaja Grhyasutra 2.4.1

### griha_pravesh_new::Brhadyatra (Varahamihira)::single::root — UNRESOLVED

- BLOCKED GRIHA_PRAVESH_NEW-039 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=lagna — cite: Brhadyatra (Varahamihira) BY_33.1

### griha_pravesh_new::Jyotirnibandha::single::root — UNRESOLVED
Variant groups: P7-C02 (CROSS_SOURCE)

- BLOCKED GRIHA_PRAVESH_NEW-086 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=nakshatra — cite: Jyotirnibandha (Shivaraja) p.177 v.15

### griha_pravesh_new::Muhurta Martanda (Narayana)::single::root — UNRESOLVED
Variant groups: P7-C02 (CROSS_SOURCE)

- BLOCKED GRIHA_PRAVESH_NEW-089 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=nakshatra — cite: Muhurta Martanda (Narayana) 6.20 (p.197, n214)
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-091, GRIHA_PRAVESH_NEW-092

### griha_pravesh_new::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — UNRESOLVED
Stages: new_house_entry
Variant groups: P7-C04 (CROSS_SOURCE)
Edges: P6-EDGE-006

- P8 GRIHA_PRAVESH_NEW-088 PARTIAL: IF masa.name ∈ {Magha, Phalguna, Vaishakha} THEN ALLOW — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.8
- BLOCKED GRIHA_PRAVESH_NEW-087 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=ayana — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.1

### griha_pravesh_new::Vidyamadhaviya (Vidyamadhava)::single::commentary — UNRESOLVED
Stages: new_house_entry

- P5 GRIHA_PRAVESH_NEW-098 PARTIAL: IF vara ∈ {Tuesday, Sunday} THEN FORBID — applies when scope.stage ∈ {new_house_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.288, n302)
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-097
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-099, GRIHA_PRAVESH_NEW-100, GRIHA_PRAVESH_NEW-101, GRIHA_PRAVESH_NEW-106

### griha_pravesh_new::Vishvakarma Prakasha (ch.10 Grihapravesha)::single::root — UNRESOLVED
Variant groups: P7-C04 (CROSS_SOURCE)

- BLOCKED GRIHA_PRAVESH_NEW-080 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=eclipses — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.32
- BLOCKED GRIHA_PRAVESH_NEW-082 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=masa — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.9–10
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-081

### griha_pravesh_new::Apastamba Grhyasutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-010

### griha_pravesh_new::Asvalayana Grhyasutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-045

### griha_pravesh_new::Drik::single::root — NO_RESOLVING_EVIDENCE
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-008-P3C01, GRIHA_PRAVESH_NEW-008-P3C02, GRIHA_PRAVESH_NEW-008-P3C03

### griha_pravesh_new::Garuda Purana::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-071

### griha_pravesh_new::Kausika-paddhati (Kesava) on Kausika Sutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-083, GRIHA_PRAVESH_NEW-084

### griha_pravesh_new::Kausitaki Grhyasutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-044

### griha_pravesh_new::Manava Grhyasutra::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-047

### griha_pravesh_new::Muhurta Martanda (Narayana)::single::commentary — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-090

### griha_pravesh_new::Muhurta Prakasha (Chaturthi Lal, with Bhashatika)::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-072

### griha_pravesh_new::Narada Samhita (Jyotisha)::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-030, GRIHA_PRAVESH_NEW-031, GRIHA_PRAVESH_NEW-032

### griha_pravesh_new::Nirnayasindhu::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_NEW-005-P3C01, GRIHA_PRAVESH_NEW-005-P3C02, GRIHA_PRAVESH_NEW-006-P3C01, GRIHA_PRAVESH_NEW-006-P3C02

### griha_pravesh_new::Paraskara Grhyasutra (with Parisista)::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_NEW-046

## griha_pravesh_after_travel (PRIORITY)

- Griha pravesh subtype: sapurva
- Inputs used by executable checks: nakshatra.name, scope.stage, vara
- Complete profiles: griha_pravesh_after_travel::Muhurta Ganapati::1910_claimed_typed::root
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, ganda_moola, guru_shukra_asta, karana, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, sequence, time_of_day, yoga | STATED: apavada, ayana, chandra_bala, eclipses, event_relative_day, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, scope, tara_bala, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### griha_pravesh_after_travel::Muhurta Ganapati::1910_claimed_typed::root — COMPLETE
Stages: sapurva_return_entry
Variant groups: P7-C02 (CROSS_SOURCE)

- P8 GRIHA_PRAVESH_AFTER_TRAVEL-003 EXECUTABLE: IF nakshatra.name ∈ {UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Chitra, Anuradha, Revati, Mrigashira, Rohini} THEN ALLOW — applies when scope.stage ∈ {sapurva_return_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 22.24

### griha_pravesh_after_travel::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — PARTIAL
Variant groups: P6-C04 (CROSS_SOURCE), P6-C05 (CROSS_SOURCE), P6-C06 (CROSS_SOURCE), P7-C02 (CROSS_SOURCE)

- P5 GRIHA_PRAVESH_AFTER_TRAVEL-080 EXECUTABLE: IF vara ∈ {Sunday, Tuesday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.7
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-075 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.3
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-076 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.2
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-079 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.7
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-081 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.7
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-082 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.10
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-083 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.14–15
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-088 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 12.23–24
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-077
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-078, GRIHA_PRAVESH_AFTER_TRAVEL-084, GRIHA_PRAVESH_AFTER_TRAVEL-085, GRIHA_PRAVESH_AFTER_TRAVEL-086, GRIHA_PRAVESH_AFTER_TRAVEL-087

### griha_pravesh_after_travel::Brhadyatra (Varahamihira)::single::root — UNRESOLVED

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-005 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=other_doshas — cite: Brhadyatra (Varahamihira) BY_34.4–34.5

### griha_pravesh_after_travel::Brhat Samhita (Varahamihira)::single::root — UNRESOLVED

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-052 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=other_doshas — cite: Brhat Samhita (Varahamihira) 85.50, 85.55
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-051

### griha_pravesh_after_travel::Jyotirnibandha::single::root — UNRESOLVED
Variant groups: P6-C04 (CROSS_SOURCE), P6-C05 (CROSS_SOURCE), P7-C02 (CROSS_SOURCE)

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-059 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — cite: Jyotirnibandha (Shivaraja) p.177 v.13
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-060 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — cite: Jyotirnibandha (Shivaraja) p.177 v.14
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-061 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Jyotirnibandha (Shivaraja) p.177 v.15
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-062 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Jyotirnibandha (Shivaraja) p.177 v.16
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-068 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — cite: Jyotirnibandha (Shivaraja) p.176 v.1
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-069 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Jyotirnibandha (Shivaraja) p.176 v.1
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-063, GRIHA_PRAVESH_AFTER_TRAVEL-064, GRIHA_PRAVESH_AFTER_TRAVEL-065, GRIHA_PRAVESH_AFTER_TRAVEL-066, GRIHA_PRAVESH_AFTER_TRAVEL-067, GRIHA_PRAVESH_AFTER_TRAVEL-070, GRIHA_PRAVESH_AFTER_TRAVEL-071

### griha_pravesh_after_travel::Muhurta Chintamani with Pramitakshara commentary::single::commentary — UNRESOLVED

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-094 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=masa — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 rows 8-9 (on 13.2)

### griha_pravesh_after_travel::Muhurta Chintamani::single::root — UNRESOLVED
Variant groups: P6-C04 (CROSS_SOURCE), P6-C05 (CROSS_SOURCE), P7-C02 (CROSS_SOURCE)

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 11.109
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-031 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — cite: Muhurta Chintamani 13.1
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-032 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurta Chintamani 13.1
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-033 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Muhurta Chintamani 13.1
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-034 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — cite: Muhurta Chintamani 13.1
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-002, GRIHA_PRAVESH_AFTER_TRAVEL-035, GRIHA_PRAVESH_AFTER_TRAVEL-036, GRIHA_PRAVESH_AFTER_TRAVEL-037, GRIHA_PRAVESH_AFTER_TRAVEL-038, GRIHA_PRAVESH_AFTER_TRAVEL-039, GRIHA_PRAVESH_AFTER_TRAVEL-040, GRIHA_PRAVESH_AFTER_TRAVEL-041, GRIHA_PRAVESH_AFTER_TRAVEL-042, GRIHA_PRAVESH_AFTER_TRAVEL-043

### griha_pravesh_after_travel::Muhurta Martanda (Narayana)::single::root — UNRESOLVED
Variant groups: P7-C02 (CROSS_SOURCE)

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-089 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — cite: Muhurta Martanda (Narayana) 6.20 (p.197, n214)
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-091, GRIHA_PRAVESH_AFTER_TRAVEL-092

### griha_pravesh_after_travel::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — UNRESOLVED

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-011 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=other_doshas — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.702–703
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-012

### griha_pravesh_after_travel::Tikanikayatra (Varahamihira)::single::root — UNRESOLVED

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-053 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=other_doshas — cite: Tikanikayatra (Varahamihira) TY_9.23

### griha_pravesh_after_travel::Vishvakarma Prakasha (ch.10 Grihapravesha)::single::root — UNRESOLVED
Variant groups: P6-C04 (CROSS_SOURCE), P7-C02 (CROSS_SOURCE)
Edges: P6-EDGE-001

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.31–32
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.32
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-015 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.32
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.11
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.12
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.13
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-029 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.2–3
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-028, GRIHA_PRAVESH_AFTER_TRAVEL-030
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-016, GRIHA_PRAVESH_AFTER_TRAVEL-017, GRIHA_PRAVESH_AFTER_TRAVEL-018, GRIHA_PRAVESH_AFTER_TRAVEL-019, GRIHA_PRAVESH_AFTER_TRAVEL-020, GRIHA_PRAVESH_AFTER_TRAVEL-021, GRIHA_PRAVESH_AFTER_TRAVEL-022, GRIHA_PRAVESH_AFTER_TRAVEL-023, GRIHA_PRAVESH_AFTER_TRAVEL-024

### griha_pravesh_after_travel::Yogayatra (Varahamihira)::single::root — UNRESOLVED
Variant groups: P6-C06 (CROSS_SOURCE), P7-C02 (CROSS_SOURCE)

- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-044 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Yogayatra (Varahamihira) YY_16.12
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-045 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Yogayatra (Varahamihira) YY_16.12
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-046 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Yogayatra (Varahamihira) YY_16.12
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-047 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Yogayatra (Varahamihira) YY_16.13
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-048 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Yogayatra (Varahamihira) YY_16.13
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-049 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Yogayatra (Varahamihira) YY_16.13
- BLOCKED GRIHA_PRAVESH_AFTER_TRAVEL-050 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Yogayatra (Varahamihira) YY_16.13

### griha_pravesh_after_travel::Apastamba Grhyasutra::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-057

### griha_pravesh_after_travel::Asvalayana Grhyasutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-010

### griha_pravesh_after_travel::Bharadvaja Grhyasutra::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-054

### griha_pravesh_after_travel::Gautama Dharmasutra::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-074

### griha_pravesh_after_travel::Gobhila Grhyasutra::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-055

### griha_pravesh_after_travel::Hiranyakesi Grhyasutra::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-058

### griha_pravesh_after_travel::Kausitaki Grhyasutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-007

### griha_pravesh_after_travel::Khadira Grhyasutra::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-056

### griha_pravesh_after_travel::Manusmrti::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-072, GRIHA_PRAVESH_AFTER_TRAVEL-073

### griha_pravesh_after_travel::Muhurta Ganapati::1885_naval_kishore_scan::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-004

### griha_pravesh_after_travel::Muhurta Martanda (Narayana)::single::commentary — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-090
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-093

### griha_pravesh_after_travel::Paraskara Grhyasutra (with Parisista)::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-008

### griha_pravesh_after_travel::Sankhayana Grhyasutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-006

### griha_pravesh_after_travel::Varaha Grhyasutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_AFTER_TRAVEL-009

### griha_pravesh_after_travel::Vidyamadhaviya (Vidyamadhava)::single::commentary — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_AFTER_TRAVEL-095

## griha_pravesh_old (PRIORITY)

- Griha pravesh subtype: dvandva / jirna (and source terms dvyatmaka, purva-apurva) — naming conflict P7-C01
- Inputs used by executable checks: entry.is_urgent, masa.name, nakshatra.name, scope.stage, vara
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, event_relative_day, ganda_moola, karana, lagna, lagna_shuddhi, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, sequence, tara_bala, time_of_day, yoga | STATED: apavada, ayana, eclipses, guru_shukra_asta, masa, nakshatra, other_doshas, scope, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### griha_pravesh_old::Muhurta Chintamani::single::root — PARTIAL
Stages: old_or_emergency_entry
Variant groups: ENTRY_ASTA_SCOPE (CROSS_SOURCE), P6-C03 (CROSS_SOURCE)

- P4 GRIHA_PRAVESH_OLD-003 EXECUTABLE: IF scope.stage ∈ {old_or_emergency_entry} THEN CANCEL_GUARD — applies when scope.stage ∈ {old_or_emergency_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 13.2
- P8 GRIHA_PRAVESH_OLD-001 EXECUTABLE: IF masa.name ∈ {Margashirsha, Kartika, Shravana} THEN RECOMMEND — applies when scope.stage ∈ {old_or_emergency_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 13.2
- P8 GRIHA_PRAVESH_OLD-002 EXECUTABLE: IF nakshatra.name ∈ {Shatabhisha, Pushya, Swati, Dhanishtha} THEN RECOMMEND — applies when scope.stage ∈ {old_or_emergency_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 13.2
- BLOCKED GRIHA_PRAVESH_OLD-030 NON_EXECUTABLE/IN_SOURCE_CROSS_REFERENCE factor=ayana — cite: Muhurta Chintamani 13.2
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-031, GRIHA_PRAVESH_OLD-032, GRIHA_PRAVESH_OLD-033, GRIHA_PRAVESH_OLD-034, GRIHA_PRAVESH_OLD-035, GRIHA_PRAVESH_OLD-036, GRIHA_PRAVESH_OLD-037, GRIHA_PRAVESH_OLD-038

### griha_pravesh_old::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL
Stages: rebuilt_old_house
Variant groups: P4-C03 (CROSS_SOURCE), P6-C03 (CROSS_SOURCE)

- P4 GRIHA_PRAVESH_OLD-005 EXECUTABLE: IF entry.is_urgent ∈ {True} THEN CANCEL_GUARD — applies when scope.stage ∈ {rebuilt_old_house} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 22.3
- P8 GRIHA_PRAVESH_OLD-006 EXECUTABLE: IF nakshatra.name ∈ {Dhanishtha, Shatabhisha, Pushya, Swati, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini, Mrigashira, Chitra, Anuradha, Revati} THEN RECOMMEND — applies when scope.stage ∈ {rebuilt_old_house} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 22.5
- BLOCKED GRIHA_PRAVESH_OLD-004 NON_EXECUTABLE/IN_SOURCE_CROSS_REFERENCE factor=masa — cite: Muhurta Ganapati 22.3

### griha_pravesh_old::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — PARTIAL
Stages: dvandva_entry
Variant groups: P6-C06 (CROSS_SOURCE)

- P5 GRIHA_PRAVESH_OLD-060 EXECUTABLE: IF vara ∈ {Sunday, Tuesday} THEN FORBID — applies when scope.stage ∈ {dvandva_entry} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.7
- BLOCKED GRIHA_PRAVESH_OLD-059 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=tithi — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.7
- BLOCKED GRIHA_PRAVESH_OLD-061 NON_EXECUTABLE/IN_SOURCE_CROSS_REFERENCE factor=nakshatra — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 38.10
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_OLD-057
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-058, GRIHA_PRAVESH_OLD-062

### griha_pravesh_old::Jyotirnibandha::single::root — UNRESOLVED

- BLOCKED GRIHA_PRAVESH_OLD-048 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=nakshatra — cite: Jyotirnibandha (Shivaraja) p.177 v.15
- BLOCKED GRIHA_PRAVESH_OLD-049 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — cite: Jyotirnibandha (Shivaraja) p.176 v.11
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_OLD-047
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-050, GRIHA_PRAVESH_OLD-051, GRIHA_PRAVESH_OLD-052, GRIHA_PRAVESH_OLD-053, GRIHA_PRAVESH_OLD-054, GRIHA_PRAVESH_OLD-055, GRIHA_PRAVESH_OLD-056

### griha_pravesh_old::Muhurta Chintamani with Pramitakshara commentary::single::commentary — UNRESOLVED
Variant groups: P6-C03 (CROSS_SOURCE), P6-C05 (CROSS_SOURCE), P7-C01 (CROSS_SOURCE)
Edges: P6-EDGE-004

- BLOCKED GRIHA_PRAVESH_OLD-043 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 (on 13.2)
- BLOCKED GRIHA_PRAVESH_OLD-044 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 (on 13.2)
- BLOCKED GRIHA_PRAVESH_OLD-045 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 (on 13.2)
- BLOCKED GRIHA_PRAVESH_OLD-046 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 (on 13.2)
- BLOCKED GRIHA_PRAVESH_OLD-067 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 rows 8-9 (on 13.2)
- BLOCKED GRIHA_PRAVESH_OLD-068 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 rows 8-9 (on 13.2)
- BLOCKED GRIHA_PRAVESH_OLD-069 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 rows 8-9 (on 13.2)
- BLOCKED GRIHA_PRAVESH_OLD-070 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Muhurta Chintamani with Pramitakshara commentary pdf 236 row 7 (root 13.2)

### griha_pravesh_old::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED
Variant groups: P4-C03 (CROSS_SOURCE)

- BLOCKED GRIHA_PRAVESH_OLD-008 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=nakshatra — cite: Muhurta Ganapati 22.23
- Non-gating (kept, not evaluated): GRIHA_PRAVESH_OLD-007

### griha_pravesh_old::Muhurta Martanda (Narayana)::single::root — UNRESOLVED
Variant groups: P7-C02 (CROSS_SOURCE)

- BLOCKED GRIHA_PRAVESH_OLD-063 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=nakshatra — cite: Muhurta Martanda (Narayana) 6.20 (p.197, n214)
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-065, GRIHA_PRAVESH_OLD-066

### griha_pravesh_old::Vishvakarma Prakasha (ch.10 Grihapravesha)::single::root — UNRESOLVED
Variant groups: P6-C03 (CROSS_SOURCE), P6-C07 (CROSS_SOURCE)
Edges: P6-EDGE-002

- BLOCKED GRIHA_PRAVESH_OLD-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.10
- BLOCKED GRIHA_PRAVESH_OLD-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.10
- BLOCKED GRIHA_PRAVESH_OLD-015 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.16
- BLOCKED GRIHA_PRAVESH_OLD-016 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.28
- BLOCKED GRIHA_PRAVESH_OLD-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.31–32
- BLOCKED GRIHA_PRAVESH_OLD-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.32
- BLOCKED GRIHA_PRAVESH_OLD-019 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.32
- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-020, GRIHA_PRAVESH_OLD-021, GRIHA_PRAVESH_OLD-022, GRIHA_PRAVESH_OLD-023, GRIHA_PRAVESH_OLD-024, GRIHA_PRAVESH_OLD-025, GRIHA_PRAVESH_OLD-026, GRIHA_PRAVESH_OLD-027, GRIHA_PRAVESH_OLD-028, GRIHA_PRAVESH_OLD-029

### griha_pravesh_old::Atharvaveda Parisistas (Naksatrakalpa, Paris. 1)::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-041

### griha_pravesh_old::Brhat Samhita (Varahamihira)::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-039, GRIHA_PRAVESH_OLD-040

### griha_pravesh_old::Kausika-paddhati (Kesava) on Kausika Sutra::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-042

### griha_pravesh_old::Muhurta Martanda (Narayana)::single::commentary — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): GRIHA_PRAVESH_OLD-064

### griha_pravesh_old::Muhurta Prakasha (Chaturthi Lal, with Bhashatika)::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-012

### griha_pravesh_old::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): GRIHA_PRAVESH_OLD-009, GRIHA_PRAVESH_OLD-011

## vivah (PRIORITY)

- Inputs used by executable checks: abhijit.active, ayana, circumstance.death_in_either_family_after_vagdana, circumstance.famine_realm_collapse_or_parental_danger, girl.is_praudha, godhuli.active, masa.name, nakshatra.name, named_window.source_profile, paksha, ritu, scope.stage, source.authority_branch, sun.sign, tithi.is_amavasya, tithi.ordinal, vara, yoga.name, yoga.namespace
- Complete profiles: vivah::Bharadvaja Grhyasutra::single::root, vivah::Drik::single::root, vivah::Garuda Purana::single::root, vivah::Kathaka Grhyasutra (Laugaksi)::single::root, vivah::Muhurta Ganapati::1885_naval_kishore_scan::root
- Factor status: NOT_STATED_IN_TEXTS: adhika_masa, calendar_recording, chandra_vasa, deity, disha_shool, panchaka, pitru_paksha, procedure, ritual_direction, ritual_location, sequence | STATED: abhijit, age, apavada, ayana, bhadra, chandra_bala, chaturmas, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, regional, ritu, scope, tara_bala, time_of_day, tithi, vara, yoga | TEXT_TIED_RETAINED: dur_muhurta, varjyam | modern_factor_out_of_scope: choghadiya, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, yamaganda

### vivah::Bharadvaja Grhyasutra::single::root — COMPLETE
Stages: marriage
Variant groups: P7A-ALT-P5-EDGE-010 (IN_SOURCE)
Edges: P5-EDGE-010

- P6 VIVAH-107 EXECUTABLE: IF ayana ∈ {Uttarayana} THEN REQUIRE — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Bharadvaja Grhyasutra 1.11.2
- P8 VIVAH-108 EXECUTABLE: IF ayana ∈ {Dakshinayana} THEN ALLOW — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Bharadvaja Grhyasutra 1.12.1

### vivah::Drik::single::root — COMPLETE
Variant groups: P3-C01 (CROSS_SOURCE), VIVAH_ABHIJIT (CROSS_SOURCE)
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- P5 VIVAH-014 EXECUTABLE: IF abhijit.active ∈ {True} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Drik, About Abhijit Muhurat

### vivah::Garuda Purana::single::root — COMPLETE
Stages: kanyapradana

- P8 VIVAH-176 EXECUTABLE: IF nakshatra.name ∈ {Mrigashira, Ashvini, Chitra, Pushya, Mula, Hasta} THEN ALLOW — applies when scope.stage ∈ {kanyapradana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Garuda Purana 1,61.12
- Non-resolving evidence (never resolves): VIVAH-177

### vivah::Kathaka Grhyasutra (Laugaksi)::single::root — COMPLETE
Stages: marriage

- P6 VIVAH-088 EXECUTABLE: IF nakshatra.name ∈ {Rohini, Mrigashira, Dhanishtha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada} THEN REQUIRE — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Kathaka Grhyasutra (Laugaksi) LGS_14,8
- P6 VIVAH-089 EXECUTABLE: IF ayana ∈ {Uttarayana} THEN REQUIRE — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Kathaka Grhyasutra (Laugaksi) LGS_14,1

### vivah::Muhurta Ganapati::1885_naval_kishore_scan::root — COMPLETE
Stages: marriage

- P5 VIVAH-026 EXECUTABLE: IF nakshatra.name ∈ {Pushya} THEN FORBID — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 4.23

### vivah::Agni Purana::single::root — PARTIAL
Variant groups: P5-C02 (CROSS_SOURCE)

- P5 VIVAH-156 EXECUTABLE: IF masa.name ∈ {Chaitra, Pausha} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Agni Purana 121.7ab
- P5 VIVAH-158 EXECUTABLE: IF vara ∈ {Tuesday, Sunday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Agni Purana 121.7ab
- P5 VIVAH-159 EXECUTABLE: IF tithi.ordinal ∈ {4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Agni Purana 121.7ab
- P8 VIVAH-162 EXECUTABLE: IF nakshatra.name ∈ {Rohini, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Mula, Swati, Hasta, Revati} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Agni Purana 121.8ab
- BLOCKED VIVAH-153 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Agni Purana 121.4cd
- BLOCKED VIVAH-154 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Agni Purana 121.5
- BLOCKED VIVAH-155 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Agni Purana 121.6
- BLOCKED VIVAH-157 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chaturmas — cite: Agni Purana 121.7ab
- BLOCKED VIVAH-160 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Agni Purana 121.7cd
- BLOCKED VIVAH-161 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Agni Purana 121.7cd
- BLOCKED VIVAH-163 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Agni Purana 121.8cd
- BLOCKED VIVAH-164 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Agni Purana 121.9
- BLOCKED VIVAH-165 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chaturmas — cite: Agni Purana 154.13ab
- BLOCKED VIVAH-166 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=bhadra — cite: Agni Purana 154.13cd
- BLOCKED VIVAH-167 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Agni Purana 154.14ab
- BLOCKED VIVAH-168 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — cite: Agni Purana 154.14cd
- BLOCKED VIVAH-169 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Agni Purana 154.15
- BLOCKED VIVAH-170 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Agni Purana 154.16ab
- BLOCKED VIVAH-171 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Agni Purana 154.16cd–18ab
- BLOCKED VIVAH-174 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Agni Purana 127.17–18
- BLOCKED VIVAH-175 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — cite: Agni Purana 127.1–2
- Non-gating (kept, not evaluated): VIVAH-172, VIVAH-173

### vivah::Apastamba Grhyasutra::single::root — PARTIAL
Stages: bride_carried_away, bride_gift_cows_taken, kanyapradana, marriage
Variant groups: P5-C05 (CROSS_SOURCE)

- P6 VIVAH-100 EXECUTABLE: IF ((scope.stage ∈ {bride_gift_cows_taken} AND nakshatra.name ∈ {Magha}) OR (scope.stage ∈ {bride_carried_away} AND nakshatra.name ∈ {PurvaPhalguni, UttaraPhalguni})) THEN REQUIRE — applies when scope.stage ∈ {bride_gift_cows_taken, bride_carried_away} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Apastamba Grhyasutra 1.3.1–2
- P7 VIVAH-101 EXECUTABLE grade=she_becomes_dear_but_does_not_come_back_as_stated: IF nakshatra.name ∈ {Swati} THEN QUALIFIED — applies when scope.stage ∈ {kanyapradana} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Apastamba Grhyasutra 1.3.3,1.3.5
- P8 VIVAH-099 EXECUTABLE: IF nakshatra.name ∈ {Ashvini, Bharani, Krittika, Rohini, Mrigashira, Ardra, Punarvasu, Pushya, Ashlesha, Magha, PurvaPhalguni, UttaraPhalguni, Hasta, Chitra, Swati, Vishakha, Anuradha, Jyeshtha, Mula, PurvaAshadha, UttaraAshadha, Shravana, Dhanishtha, Shatabhisha, PurvaBhadrapada, UttaraBhadrapada, Revati} THEN ALLOW — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Apastamba Grhyasutra 1.2.13
- BLOCKED VIVAH-098 NON_EXECUTABLE/RITU_MONTH_MAPPING_NOT_STATED factor=ritu — cite: Apastamba Grhyasutra 1.2.12

### vivah::Baudhayana Grhyasutra::single::root — PARTIAL
Stages: marriage
Variant groups: P5-C05 (CROSS_SOURCE)
Edges: P5-EDGE-011

- P6 VIVAH-105 EXECUTABLE: IF nakshatra.name ∈ {Rohini, Mrigashira, UttaraPhalguni, Swati} THEN REQUIRE — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Baudhayana Grhyasutra 1.1.20
- P8 VIVAH-103 EXECUTABLE: IF masa.name ∈ {Chaitra, Vaishakha, Jyeshtha, Ashadha, Shravana, Bhadrapada, Ashvina, Kartika, Margashirsha, Pausha, Magha, Phalguna} THEN ALLOW — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Baudhayana Grhyasutra 1.1.18
- BLOCKED VIVAH-104 NON_EXECUTABLE/RITU_MONTH_MAPPING_NOT_STATED factor=masa — cite: Baudhayana Grhyasutra 1.1.19
- Non-gating (kept, not evaluated): VIVAH-106

### vivah::Muhurta Chintamani::single::root — PARTIAL
Variant groups: VIVAH_ABHIJIT (CROSS_SOURCE), VIVAH_TITHI (CROSS_SOURCE)
Edges: P4-EDGE-009, P4-EDGE-010, P4-EDGE-011, P4-EDGE-012, P4-EDGE-013

- P5 VIVAH-002 EXECUTABLE: IF (tithi.ordinal ∈ {4, 9, 14} OR tithi.is_amavasya ∈ {True}) THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 6.55
- P5 VIVAH-007 EXECUTABLE: IF (vara ∈ {Wednesday} AND abhijit.active ∈ {True}) THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 6.52–55
- P8 VIVAH-001-P3C01 PARTIAL: IF nakshatra.name ∈ {Mrigashira, Hasta, Mula, Anuradha, Magha, Rohini, Revati, Swati} THEN RECOMMEND — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 6.55–58
- BLOCKED VIVAH-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: MC 6.55–58
- BLOCKED VIVAH-003-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 6.67,86–88
- BLOCKED VIVAH-003-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 6.67,86–88
- BLOCKED VIVAH-003-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 6.67,86–88
- BLOCKED VIVAH-003-C04-P4C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 6.67,86–88
- BLOCKED VIVAH-003-C04-P4C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 6.67,86–88
- BLOCKED VIVAH-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: MC 6.43–51,56–71,81–88,108–110
- BLOCKED VIVAH-005 NON_EXECUTABLE/TABLE_NOT_EXTRACTED factor=varjyam — cite: MC 6.49–51
- BLOCKED VIVAH-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 6.68,88–91
- BLOCKED VIVAH-008-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: MC 6.63,69
- BLOCKED VIVAH-008-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: MC 6.63,69
- BLOCKED VIVAH-008-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: MC 6.63,69
- BLOCKED VIVAH-008-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: MC 6.63,69
- BLOCKED VIVAH-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Chintamani 6.88
- BLOCKED VIVAH-037 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Chintamani 6.88
- BLOCKED VIVAH-038 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Chintamani 6.88
- BLOCKED VIVAH-039 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Chintamani 6.68
- BLOCKED VIVAH-040 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Chintamani 6.89
- BLOCKED VIVAH-041 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Chintamani 6.90–91
- Non-resolving evidence (never resolves): VIVAH-009

### vivah::Muhurta Martanda (Narayana)::single::commentary — PARTIAL
Stages: marriage
Variant groups: P7-C09 (IN_SOURCE)
Edges: P7-EDGE-001

- P5 VIVAH-186 EXECUTABLE: IF circumstance.death_in_either_family_after_vagdana ∈ {True} THEN FORBID — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Martanda (Narayana) 4.51 comm. (p.142, n159)
- P8 VIVAH-187 PARTIAL: IF (circumstance.death_in_either_family_after_vagdana ∈ {True} AND NOT_STATED[मासमंतरात्: "within a month" (masam antarat): anchor and endpoint of the month interval are not defined in the text; never guessed] AND circumstance.shanti_performed ∈ {True} AND circumstance.cow_gift_performed ∈ {True} AND circumstance.vagdana_redone ∈ {True}) THEN ALLOW — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Martanda (Narayana) 4.51 comm. (p.144, n161)
- P8 VIVAH-189 EXECUTABLE: IF (girl.is_praudha ∈ {True} AND circumstance.famine_realm_collapse_or_parental_danger ∈ {True}) THEN ALLOW — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Martanda (Narayana) 4.51 comm. (p.144, n161)
- Non-gating (kept, not evaluated): VIVAH-188

### vivah::Muhurtha (B.V.Raman)::single::root — PARTIAL
Variant groups: P2-C03 (IN_SOURCE), P4-C05 (CROSS_SOURCE), VIVAH_TITHI (CROSS_SOURCE)
Edges: P4-EDGE-014, P4-EDGE-015
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- P5 VIVAH-011-C01 EXECUTABLE: IF (paksha ∈ {Krishna} AND (tithi.ordinal ∈ {11, 12, 13, 14} OR tithi.is_amavasya ∈ {True})) THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- P5 VIVAH-011-C02 EXECUTABLE: IF tithi.ordinal ∈ {4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- P5 VIVAH-011-C03 EXECUTABLE: IF tithi.ordinal ∈ {8, 12, 6} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- P5 VIVAH-012-C03 EXECUTABLE: IF vara ∈ {Tuesday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- P5 VIVAH-013 EXECUTABLE: IF yoga.name ∈ {Vyatipata, Dhruva, Mrityu, Ganda, Vajra, Shula, Vishkambha, Atiganda, Vyaghata, Parigha} THEN FORBID — applies when yoga.namespace ∈ {Raman_printed_marriage_yoga_list} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman, Muhurtha, 1948 first-edition witness, IX p.102
- P7 VIVAH-012-C02 EXECUTABLE grade=ordinary_as_stated: IF vara ∈ {Sunday, Saturday} THEN QUALIFIED — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- P8 VIVAH-010-P3C02 EXECUTABLE: IF (masa.name ∈ {Pausha} AND sun.sign ∈ {Capricorn}) THEN ALLOW — applies when source.authority_branch ∈ {Raman_some_Pausha_authorities} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102
- P8 VIVAH-010-P3C03 EXECUTABLE: IF (masa.name ∈ {Chaitra} AND sun.sign ∈ {Aries}) THEN ALLOW — applies when source.authority_branch ∈ {Raman_some_Chaitra_authorities} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102
- P8 VIVAH-011-C04 EXECUTABLE: IF (paksha ∈ {Shukla} AND tithi.ordinal ∈ {2, 3, 5, 7, 10, 11, 13}) THEN RECOMMEND — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- P8 VIVAH-012-C01 EXECUTABLE: IF vara ∈ {Monday, Wednesday, Thursday, Friday} THEN RECOMMEND — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- BLOCKED VIVAH-010-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102
- BLOCKED VIVAH-010-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102
- BLOCKED VIVAH-010-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102
- BLOCKED VIVAH-045 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurtha (B.V.Raman) IX printed101/PDF94
- Non-resolving evidence (never resolves): VIVAH-023, VIVAH-024, VIVAH-025

### vivah::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — PARTIAL
Variant groups: P5-C02 (CROSS_SOURCE), P5-C03 (CROSS_SOURCE), P5-C05 (CROSS_SOURCE)
Edges: P5-EDGE-012, P5-EDGE-017

- P5 VIVAH-124 EXECUTABLE: IF tithi.ordinal ∈ {8, 4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.425
- P6 VIVAH-112 EXECUTABLE: IF ayana ∈ {Uttarayana} THEN REQUIRE — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.125–126
- BLOCKED VIVAH-113 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.415
- BLOCKED VIVAH-114 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.416
- BLOCKED VIVAH-115 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chaturmas — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.420
- BLOCKED VIVAH-116 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.417
- BLOCKED VIVAH-117 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.418
- BLOCKED VIVAH-118 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.418
- BLOCKED VIVAH-119 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.419
- BLOCKED VIVAH-120 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.421
- BLOCKED VIVAH-121 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.422
- BLOCKED VIVAH-122 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.423–424
- BLOCKED VIVAH-123 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.425
- BLOCKED VIVAH-125 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.425
- BLOCKED VIVAH-126 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.426
- BLOCKED VIVAH-127 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.200–201
- BLOCKED VIVAH-128 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.427
- BLOCKED VIVAH-129 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.429–432
- BLOCKED VIVAH-130 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.440
- BLOCKED VIVAH-131 NON_EXECUTABLE/TABLE_NOT_EXTRACTED factor=dur_muhurta — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.438
- BLOCKED VIVAH-132 NON_EXECUTABLE/TABLE_NOT_EXTRACTED factor=dur_muhurta — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.469
- BLOCKED VIVAH-133 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.443–444
- BLOCKED VIVAH-134 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.445–446
- BLOCKED VIVAH-135 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ganda_moola — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.447–449
- BLOCKED VIVAH-136 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.450–451
- BLOCKED VIVAH-137 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.452–453
- BLOCKED VIVAH-138 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.454–455
- BLOCKED VIVAH-139 NON_EXECUTABLE/TABLE_NOT_EXTRACTED factor=varjyam — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.468
- BLOCKED VIVAH-140 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.472
- BLOCKED VIVAH-141 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.482
- BLOCKED VIVAH-142 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.486–489
- BLOCKED VIVAH-143 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.490
- BLOCKED VIVAH-144 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.510–511
- BLOCKED VIVAH-145 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.512–513
- Non-gating (kept, not evaluated): VIVAH-146, VIVAH-147, VIVAH-148
- Non-resolving evidence (never resolves): VIVAH-149, VIVAH-150, VIVAH-151

### vivah::Narada Samhita (Jyotisha)::single::root — PARTIAL
Variant groups: P3-C01 (CROSS_SOURCE), VIVAH_ABHIJIT (CROSS_SOURCE), VIVAH_GODHULI (CROSS_SOURCE)

- P8 VIVAH-032 EXECUTABLE: IF (abhijit.active ∈ {True} OR godhuli.active ∈ {True}) THEN RECOMMEND — applies when named_window.source_profile ∈ {Narada1906_29_144} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Samhita (Jyotisha) 29.144; printed181/PDF191
- P8 VIVAH-035 EXECUTABLE: IF nakshatra.name ∈ {Revati} THEN RECOMMEND — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Samhita (Jyotisha) 6.25; printed72/PDF82
- BLOCKED VIVAH-015 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=abhijit — cite: Naradasamhita blog witness 27.144–148
- BLOCKED VIVAH-033 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=regional — cite: Narada Samhita (Jyotisha) 29.145; printed181/PDF191
- BLOCKED VIVAH-034 NON_EXECUTABLE/QUANTITY_NOT_STATED factor=abhijit — cite: Narada Samhita (Jyotisha) 29.146–147; printed181/PDF191

### vivah::Nirnayasindhu::single::root — PARTIAL
Variant groups: P4-C05 (CROSS_SOURCE)
Edges: P4-EDGE-016

- P5 VIVAH-030 EXECUTABLE: IF ritu ∈ {Vasanta} THEN FORBID — applies when source.authority_branch ∈ {Nirnayasindhu_quoted_Mandavya_disciples} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Nirnayasindhu III, same section, Mandavya quotation
- P6 VIVAH-029 EXECUTABLE: IF ayana ∈ {Uttarayana} THEN REQUIRE — applies when source.authority_branch ∈ {Nirnayasindhu_quoted_Raibhya} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Nirnayasindhu III, same section, Raibhya quotation
- BLOCKED VIVAH-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Nirnayasindhu III, Vivaha-masa-nirnaya, Kaladarsha quotation
- BLOCKED VIVAH-028 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Nirnayasindhu III, same section, Vatsya quotation
- BLOCKED VIVAH-031 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Nirnayasindhu III, same section, Narada quotation
- BLOCKED VIVAH-046 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Nirnayasindhu III Vivaha-masa-nirnaya, Grhyasutra/Jyotisha reconciliation
- BLOCKED VIVAH-047 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — cite: Nirnayasindhu III Vivaha-masa-nirnaya, sarvakalameke interpretation
- BLOCKED VIVAH-048 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Nirnayasindhu III Vivaha-masa-nirnaya concluding Sanskrit parenthesis

### vivah::Paraskara Grhyasutra (with Parisista)::single::root — PARTIAL
Stages: marriage

- P6 VIVAH-090 EXECUTABLE: IF nakshatra.name ∈ {Swati, Mrigashira, Rohini} THEN REQUIRE — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Paraskara Grhyasutra (with Parisista) 1.4.7
- P6 VIVAH-092 EXECUTABLE: IF paksha ∈ {Shukla} THEN REQUIRE — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Paraskara Grhyasutra (with Parisista) 1.4.5
- BLOCKED VIVAH-091 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=ayana — cite: Paraskara Grhyasutra (with Parisista) 1.4.5

### vivah::Sankhayana Grhyasutra::single::root — PARTIAL
Stages: marriage

- P6 VIVAH-094 EXECUTABLE: IF paksha ∈ {Shukla} THEN REQUIRE — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Sankhayana Grhyasutra ŚGS_1.5.5
- BLOCKED VIVAH-093 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=ayana — cite: Sankhayana Grhyasutra ŚGS_1.5.5
- BLOCKED VIVAH-111 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=nakshatra — cite: Sankhayana Grhyasutra ŚGS_1.1.7
- Non-resolving evidence (never resolves): VIVAH-021

### vivah::Varaha Grhyasutra::single::root — PARTIAL
Stages: marriage
Variant groups: P5-C05 (CROSS_SOURCE)

- P6 VIVAH-087 EXECUTABLE: IF nakshatra.name ∈ {Mrigashira, Dhanishtha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada} THEN REQUIRE — applies when scope.stage ∈ {marriage} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Varaha Grhyasutra VGrs_10.4
- BLOCKED VIVAH-102 NON_EXECUTABLE/RITU_MONTH_MAPPING_NOT_STATED factor=masa — cite: Varaha Grhyasutra VGrs_3.13

### vivah::Vivahapatala (Varahamihira)::single::root — PARTIAL
Edges: P5-EDGE-001, P5-EDGE-002, P5-EDGE-003, P5-EDGE-004

- P5 VIVAH-071 EXECUTABLE: IF ayana ∈ {Dakshinayana} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Vivahapatala (Varahamihira) VP_74
- BLOCKED VIVAH-049 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Vivahapatala (Varahamihira) VP_16
- BLOCKED VIVAH-050 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Vivahapatala (Varahamihira) VP_16
- BLOCKED VIVAH-051 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Vivahapatala (Varahamihira) VP_17
- BLOCKED VIVAH-052 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Vivahapatala (Varahamihira) VP_17
- BLOCKED VIVAH-053 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — cite: Vivahapatala (Varahamihira) VP_17
- BLOCKED VIVAH-054 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Vivahapatala (Varahamihira) VP_18
- BLOCKED VIVAH-055 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Vivahapatala (Varahamihira) VP_19
- BLOCKED VIVAH-056 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Vivahapatala (Varahamihira) VP_20
- BLOCKED VIVAH-057 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Vivahapatala (Varahamihira) VP_21
- BLOCKED VIVAH-058 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Vivahapatala (Varahamihira) VP_21
- BLOCKED VIVAH-059 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=karana — cite: Vivahapatala (Varahamihira) VP_22
- BLOCKED VIVAH-060 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Vivahapatala (Varahamihira) VP_22
- BLOCKED VIVAH-061 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Vivahapatala (Varahamihira) VP_23
- BLOCKED VIVAH-062 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Vivahapatala (Varahamihira) VP_24
- BLOCKED VIVAH-063 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Vivahapatala (Varahamihira) VP_39
- BLOCKED VIVAH-064 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Vivahapatala (Varahamihira) VP_40
- BLOCKED VIVAH-065 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Vivahapatala (Varahamihira) VP_41
- BLOCKED VIVAH-066 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Vivahapatala (Varahamihira) VP_44
- BLOCKED VIVAH-067 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Vivahapatala (Varahamihira) VP_47
- BLOCKED VIVAH-068 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: Vivahapatala (Varahamihira) VP_72
- BLOCKED VIVAH-069 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: Vivahapatala (Varahamihira) VP_73
- BLOCKED VIVAH-070 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chaturmas — cite: Vivahapatala (Varahamihira) VP_74
- BLOCKED VIVAH-072 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — cite: Vivahapatala (Varahamihira) VP_75
- BLOCKED VIVAH-073 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — cite: Vivahapatala (Varahamihira) VP_76
- BLOCKED VIVAH-074 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: Vivahapatala (Varahamihira) VP_78
- BLOCKED VIVAH-075 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Vivahapatala (Varahamihira) VP_79
- BLOCKED VIVAH-076 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Vivahapatala (Varahamihira) VP_80
- BLOCKED VIVAH-077 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=karana — cite: Vivahapatala (Varahamihira) VP_81
- BLOCKED VIVAH-078 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Vivahapatala (Varahamihira) VP_82
- BLOCKED VIVAH-079 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Vivahapatala (Varahamihira) VP_83
- BLOCKED VIVAH-080 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: Vivahapatala (Varahamihira) VP_84
- BLOCKED VIVAH-081 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Vivahapatala (Varahamihira) VP_87
- BLOCKED VIVAH-082 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Vivahapatala (Varahamihira) VP_88
- BLOCKED VIVAH-083 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Vivahapatala (Varahamihira) VP_89
- BLOCKED VIVAH-084 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Vivahapatala (Varahamihira) VP_8
- Non-gating (kept, not evaluated): VIVAH-085

### vivah::Asvalayana Grhyasutra::single::root — UNRESOLVED
Variant groups: P2-C06 (IN_SOURCE)

- BLOCKED VIVAH-019 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=apavada — cite: Asvalayana Grhyasutra1.4.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- BLOCKED VIVAH-020 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=regional — cite: Asvalayana Grhyasutra1.7.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- Non-resolving evidence (never resolves): VIVAH-016, VIVAH-017, VIVAH-018

### vivah::Gobhila Grhyasutra::single::root — UNRESOLVED

- BLOCKED VIVAH-096 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — cite: Gobhila Grhyasutra 2.1.1
- Non-resolving evidence (never resolves): VIVAH-097

### vivah::Kausitaki Grhyasutra::single::root — UNRESOLVED

- BLOCKED VIVAH-095 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=ayana — cite: Kausitaki Grhyasutra 1.1.8

### vivah::Manava Grhyasutra::single::root — UNRESOLVED

- BLOCKED VIVAH-086 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — cite: Manava Grhyasutra ManGS_1,7.5

### vivah::Muhurta Chintamani with Piyushadhara and Pitambara::single::commentary — UNRESOLVED
Variant groups: P4-C06 (CROSS_SOURCE)

- BLOCKED VIVAH-042 NON_EXECUTABLE/SCOPE_NOTE_META factor=apavada — cite: Muhurta Chintamani with Piyushadhara and Pitambara 6.102 commentary printed418–419/PDF472–473
- BLOCKED VIVAH-043 NON_EXECUTABLE/SUBJECT_NOT_STATED factor=lagna_shuddhi — cite: Muhurta Chintamani with Piyushadhara and Pitambara Pitambara on6.102 printed419/PDF473
- BLOCKED VIVAH-044 NON_EXECUTABLE/QUANTITY_NOT_STATED factor=vara — cite: Muhurta Chintamani with Piyushadhara and Pitambara Pitambara on6.102 printed419/PDF473

### vivah::Atharvaveda Samhita (Saunaka)::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): VIVAH-179

### vivah::Baudhayana Grhyasesasutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): VIVAH-109, VIVAH-110

### vivah::Kumarasambhava (Kalidasa)::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): VIVAH-183, VIVAH-184

### vivah::Mahabharata::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): VIVAH-182

### vivah::Muhurta Prakasha (Chaturthi Lal, with Bhashatika)::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): VIVAH-185

### vivah::Rgveda Samhita::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): VIVAH-178

### vivah::Valmiki Ramayana::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): VIVAH-180, VIVAH-181

### vivah::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): VIVAH-022

## travel (PRIORITY)

- Inputs used by executable checks: lagna.sign, nakshatra.name, navamsha.sign, paksha, panchaka.namespace, panchaka.remainder, remedy.weekday_food_taken, scope.actor, scope.stage, tithi.is_amavasya, tithi.is_purnima, tithi.ordinal, travel.days_since_previous_departure, travel.days_since_return_entry, travel.direction, travel.is_necessary, travel.is_same_day_town_to_town, travel.is_same_day_village_to_village, travel.months_since_previous_departure, travel.years_since_previous_departure, vara
- Complete profiles: travel::Muhurtha (B.V.Raman)::single::root, travel::Narada Samhita (Jyotisha)::single::root, travel::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root
- Factor status: NOT_STATED_IN_TEXTS: age, calendar_recording, chaturmas, deity, eclipses, pitru_paksha, procedure, ritual_direction, ritual_location, sequence | STATED: abhijit, adhika_masa, apavada, ayana, bhadra, chandra_bala, chandra_vasa, disha_shool, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, panchaka, regional, ritu, scope, tara_bala, time_of_day, tithi, vara, yoga | TEXT_TIED_RETAINED: gulika | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### travel::Muhurtha (B.V.Raman)::single::root — COMPLETE
Edges: EX-RAMAN-SHORT-TRAVEL-PANCHAKA
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- P5 TRAVEL-012 EXECUTABLE: IF panchaka.remainder ∈ {6} THEN FORBID — applies when panchaka.namespace ∈ {Raman_arithmetic_mod9} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Raman MuhurthaIII printed21/PDF26
- Non-resolving evidence (never resolves): TRAVEL-013, TRAVEL-014

### travel::Narada Samhita (Jyotisha)::single::root — COMPLETE
Stages: departure

- P8 TRAVEL-016 EXECUTABLE: IF nakshatra.name ∈ {Punarvasu} THEN ALLOW — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Samhita (Jyotisha) 6.9
- P8 TRAVEL-017 EXECUTABLE: IF nakshatra.name ∈ {Revati} THEN ALLOW — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Samhita (Jyotisha) 6.25; printed72/PDF82

### travel::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — COMPLETE
Stages: departure

- P5 TRAVEL-094 EXECUTABLE: IF travel.days_since_return_entry ∈ {9} THEN FORBID — applies when scope.stage ∈ {departure} — endpoints: INTEGER_EQUALITY on caller-supplied day count; counting convention NOT_STATED_IN_TEXTS — cite: Vasishtha Samhita (Vriddha-Vasishtha, jyotisha) 12.24
- Non-resolving evidence (never resolves): TRAVEL-011

### travel::Agni Purana::single::root — PARTIAL
Stages: departure

- P8 TRAVEL-083 EXECUTABLE: IF nakshatra.name ∈ {Ashvini, Revati, Swati, Dhanishtha, Shatabhisha} THEN RECOMMEND — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Agni Purana 126.14ab
- BLOCKED TRAVEL-081 NON_EXECUTABLE/CROSS_REFERENCE_UNRESOLVED factor=yoga — cite: Agni Purana 127.2cd
- BLOCKED TRAVEL-082 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=lagna — cite: Agni Purana 127.17–18
- BLOCKED TRAVEL-084 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=nakshatra — cite: Agni Purana 121.43

### travel::Brhadyatra (Varahamihira)::single::root — PARTIAL
Edges: P5-EDGE-005, P5-EDGE-006, P5-EDGE-007, P5-EDGE-008

- P5 TRAVEL-047 EXECUTABLE: IF (lagna.sign ∈ {Pisces, Taurus, Scorpio, Cancer} OR navamsha.sign ∈ {Pisces}) THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Brhadyatra (Varahamihira) BY_8.5; 8.19
- BLOCKED TRAVEL-029 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Brhadyatra (Varahamihira) BY_3.1
- BLOCKED TRAVEL-030 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Brhadyatra (Varahamihira) BY_3.2
- BLOCKED TRAVEL-031 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Brhadyatra (Varahamihira) BY_3.3
- BLOCKED TRAVEL-032 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=disha_shool — cite: Brhadyatra (Varahamihira) BY_4.1
- BLOCKED TRAVEL-033 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Brhadyatra (Varahamihira) BY_4.2
- BLOCKED TRAVEL-034 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=disha_shool — cite: Brhadyatra (Varahamihira) BY_4.3
- BLOCKED TRAVEL-035 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Brhadyatra (Varahamihira) BY_4.5
- BLOCKED TRAVEL-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Brhadyatra (Varahamihira) BY_4.6
- BLOCKED TRAVEL-037 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Brhadyatra (Varahamihira) BY_4.9
- BLOCKED TRAVEL-038 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Brhadyatra (Varahamihira) BY_4.30
- BLOCKED TRAVEL-039 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Brhadyatra (Varahamihira) BY_5.1–5.4
- BLOCKED TRAVEL-040 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Brhadyatra (Varahamihira) BY_5.4
- BLOCKED TRAVEL-041 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=karana — cite: Brhadyatra (Varahamihira) BY_6.1
- BLOCKED TRAVEL-042 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=abhijit — cite: Brhadyatra (Varahamihira) BY_6.7
- BLOCKED TRAVEL-043 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Brhadyatra (Varahamihira) BY_7.1–7.3
- BLOCKED TRAVEL-044 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Brhadyatra (Varahamihira) BY_7.4
- BLOCKED TRAVEL-045 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Brhadyatra (Varahamihira) BY_7.9
- BLOCKED TRAVEL-046 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Brhadyatra (Varahamihira) BY_8.3
- BLOCKED TRAVEL-048 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — cite: Brhadyatra (Varahamihira) BY_12.1
- BLOCKED TRAVEL-049 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=adhika_masa — cite: Brhadyatra (Varahamihira) BY_12.2
- BLOCKED TRAVEL-050 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — cite: Brhadyatra (Varahamihira) BY_12.2
- BLOCKED TRAVEL-051 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ritu — cite: Brhadyatra (Varahamihira) BY_12.2
- BLOCKED TRAVEL-052 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Brhadyatra (Varahamihira) BY_29.3–29.4
- BLOCKED TRAVEL-054 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Brhadyatra (Varahamihira) BY_33.2
- BLOCKED TRAVEL-055 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — cite: Brhadyatra (Varahamihira) BY_2.1–2.3
- Non-gating (kept, not evaluated): TRAVEL-053

### travel::Garuda Purana::single::root — PARTIAL
Stages: departure

- P8 TRAVEL-085 EXECUTABLE: IF nakshatra.name ∈ {Mrigashira, Ashvini, Chitra, Pushya, Mula, Hasta} THEN ALLOW — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Garuda Purana 1,61.12
- BLOCKED TRAVEL-086 NON_EXECUTABLE/CYCLE_NOT_STATED factor=disha_shool — cite: Garuda Purana 1,61.10–11
- BLOCKED TRAVEL-087 NON_EXECUTABLE/SUBJECT_SCOPE_INTERP factor=chandra_bala — cite: Garuda Purana 1,61.6–9
- Non-resolving evidence (never resolves): TRAVEL-088

### travel::Muhurta Chintamani::single::root — PARTIAL
Stages: departure
Variant groups: TRAVEL_DEPARTURE (IN_SOURCE)
Edges: P4-EDGE-017, P4-EDGE-018, P4-EDGE-019, P4-EDGE-020, P4-EDGE-021, P4-EDGE-022

- P4 TRAVEL-019 EXECUTABLE: IF (scope.actor ∈ {king} AND travel.is_same_day_town_to_town ∈ {True}) THEN CANCEL_GUARD — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Chintamani 11.80–81
- P5 TRAVEL-002 EXECUTABLE: IF (tithi.ordinal ∈ {6, 12, 8, 4, 9, 14} OR (paksha ∈ {Shukla} AND tithi.ordinal ∈ {1}) OR tithi.is_purnima ∈ {True} OR tithi.is_amavasya ∈ {True}) THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 11.9
- P5 TRAVEL-003-C01 EXECUTABLE: IF (vara ∈ {Monday, Saturday} OR nakshatra.name ∈ {Jyeshtha}) THEN FORBID — applies when travel.direction ∈ {east} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 11.10
- P5 TRAVEL-003-C02 EXECUTABLE: IF (vara ∈ {Thursday} OR nakshatra.name ∈ {PurvaBhadrapada}) THEN FORBID — applies when travel.direction ∈ {south} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 11.10
- P5 TRAVEL-003-C03 EXECUTABLE: IF (vara ∈ {Sunday, Friday} OR nakshatra.name ∈ {Rohini}) THEN FORBID — applies when travel.direction ∈ {west} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 11.10
- P5 TRAVEL-003-C04 EXECUTABLE: IF (vara ∈ {Tuesday, Wednesday} OR nakshatra.name ∈ {UttaraPhalguni}) THEN FORBID — applies when travel.direction ∈ {north} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 11.10
- P5 TRAVEL-005-P3C01 PARTIAL: IF travel.direction ∈ {east} THEN FORBID — applies when travel.named_departure_period ∈ {dawn} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 11.54
- P5 TRAVEL-005-P3C02 PARTIAL: IF travel.direction ∈ {west} THEN FORBID — applies when travel.named_departure_period ∈ {godhuli} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 11.54
- P5 TRAVEL-005-P3C03 PARTIAL: IF travel.direction ∈ {north} THEN FORBID — applies when travel.named_departure_period ∈ {midnight} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 11.54
- P5 TRAVEL-005-P3C04 PARTIAL: IF travel.direction ∈ {south} THEN FORBID — applies when travel.named_departure_period ∈ {abhijit} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 11.54
- P8 TRAVEL-001 EXECUTABLE: IF nakshatra.name ∈ {Ashvini, Punarvasu, Anuradha, Mrigashira, Pushya, Revati, Hasta, Shravana, Dhanishtha} THEN RECOMMEND — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 11.9
- P8 TRAVEL-004-P3C01 EXECUTABLE: IF nakshatra.name ∈ {Anuradha, Hasta, Pushya, Ashvini} THEN RECOMMEND — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 11.37–38
- BLOCKED TRAVEL-004-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 11.37–38
- BLOCKED TRAVEL-006-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 11.56
- BLOCKED TRAVEL-006-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 11.56
- BLOCKED TRAVEL-006-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 11.56
- BLOCKED TRAVEL-006-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 11.56
- BLOCKED TRAVEL-006-C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 11.56
- BLOCKED TRAVEL-006-C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 11.56
- BLOCKED TRAVEL-007-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: MC 11.93–95
- BLOCKED TRAVEL-007-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: MC 11.93–95
- BLOCKED TRAVEL-007-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: MC 11.93–95
- BLOCKED TRAVEL-007-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: MC 11.93–95
- BLOCKED TRAVEL-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Chintamani 11.37

### travel::Muhurta Ganapati::1885_naval_kishore_scan::root — PARTIAL
Stages: departure
Variant groups: P4-C02 (CROSS_SOURCE)
Edges: P4-EDGE-023, P4-EDGE-024, P4-EDGE-025

- P4 TRAVEL-024 EXECUTABLE: IF (travel.is_necessary ∈ {True} AND remedy.weekday_food_taken ∈ {True}) THEN CANCEL_GUARD — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 20.38–39
- P4 TRAVEL-028 EXECUTABLE: IF (scope.actor ∈ {king} AND travel.is_same_day_village_to_village ∈ {True}) THEN CANCEL_GUARD — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 20.208–209
- P5 TRAVEL-020 EXECUTABLE: IF (vara ∈ {Monday, Saturday} OR nakshatra.name ∈ {Jyeshtha}) THEN FORBID — applies when (scope.stage ∈ {departure} AND travel.direction ∈ {east}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 20.35–36
- P5 TRAVEL-021 EXECUTABLE: IF (vara ∈ {Thursday} OR nakshatra.name ∈ {PurvaBhadrapada}) THEN FORBID — applies when (scope.stage ∈ {departure} AND travel.direction ∈ {south}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 20.35–36
- P5 TRAVEL-022 EXECUTABLE: IF (vara ∈ {Sunday, Friday} OR nakshatra.name ∈ {Rohini}) THEN FORBID — applies when (scope.stage ∈ {departure} AND travel.direction ∈ {west}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 20.35–36
- P5 TRAVEL-023 EXECUTABLE: IF (vara ∈ {Tuesday, Wednesday} OR nakshatra.name ∈ {UttaraPhalguni}) THEN FORBID — applies when (scope.stage ∈ {departure} AND travel.direction ∈ {north}) — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 20.35–36
- P8 TRAVEL-015 EXECUTABLE: IF nakshatra.name ∈ {Hasta} THEN RECOMMEND — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 4.28
- BLOCKED TRAVEL-025 NON_EXECUTABLE/SCOPE_RELATION_NOT_STATED factor=apavada — cite: Muhurta Ganapati 20.39–40
- BLOCKED TRAVEL-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — cite: Muhurta Ganapati 20.196–198
- BLOCKED TRAVEL-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Ganapati 20.201

### travel::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — PARTIAL
Stages: departure
Edges: P5-EDGE-013, P5-EDGE-014, P5-EDGE-015, P5-EDGE-016

- P5 TRAVEL-061 EXECUTABLE: IF ((travel.direction ∈ {east} AND vara ∈ {Saturday, Monday}) OR (travel.direction ∈ {south} AND vara ∈ {Thursday}) OR (travel.direction ∈ {west} AND vara ∈ {Friday, Sunday}) OR (travel.direction ∈ {north} AND vara ∈ {Wednesday, Tuesday})) THEN FORBID — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.624
- BLOCKED TRAVEL-058 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.622
- BLOCKED TRAVEL-059 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.623
- BLOCKED TRAVEL-060 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.623
- BLOCKED TRAVEL-062 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=disha_shool — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.625–626
- BLOCKED TRAVEL-063 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.628–632
- BLOCKED TRAVEL-064 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.634
- BLOCKED TRAVEL-065 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.635
- BLOCKED TRAVEL-066 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.636–637
- BLOCKED TRAVEL-067 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.641,646
- BLOCKED TRAVEL-068 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=panchaka — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.642
- BLOCKED TRAVEL-069 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=abhijit — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.650–651
- BLOCKED TRAVEL-070 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.675–676
- BLOCKED TRAVEL-071 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.675
- BLOCKED TRAVEL-072 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.676–677
- BLOCKED TRAVEL-076 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.697–698
- BLOCKED TRAVEL-077 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.710
- BLOCKED TRAVEL-078 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ganda_moola — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.447
- BLOCKED TRAVEL-079 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.229
- Non-gating (kept, not evaluated): TRAVEL-073, TRAVEL-074, TRAVEL-075
- Non-resolving evidence (never resolves): TRAVEL-080

### travel::Vishvakarma Prakasha (ch.10 Grihapravesha)::single::root — PARTIAL
Stages: departure, entry
Edges: P6-EDGE-001

- P5 TRAVEL-093 EXECUTABLE: IF (travel.years_since_previous_departure ∈ {9} OR travel.months_since_previous_departure ∈ {9} OR travel.days_since_previous_departure ∈ {9}) THEN FORBID — applies when scope.stage ∈ {departure, entry} — endpoints: INTEGER_EQUALITY on caller-supplied counts; counting convention NOT_STATED_IN_TEXTS — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.12
- BLOCKED TRAVEL-092 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=guru_shukra_asta — cite: Vishvakarma Prakasha (ch.10 Grihapravesha) 10.28

### travel::Unidentified travel compilation vv::single::root — UNRESOLVED

- BLOCKED TRAVEL-008-P3C01 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=other_doshas — cite: Unidentified travel compilation vv27–34
- BLOCKED TRAVEL-008-P3C02 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=apavada — cite: Unidentified travel compilation vv27–34
- BLOCKED TRAVEL-008-P3C03 NON_EXECUTABLE/TEXT_READING_UNCERTAIN factor=apavada — cite: Unidentified travel compilation vv27–34

### travel::Vidyamadhaviya (Vidyamadhava)::single::commentary — UNRESOLVED
Stages: departure

- P5 TRAVEL-098 PARTIAL: IF karana.name ∈ {Vishti} THEN FORBID — applies when scope.stage ∈ {departure} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Vidyamadhaviya (Vidyamadhava) vol.III comm. (p.66, n83)
- BLOCKED TRAVEL-099 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=bhadra — cite: Vidyamadhaviya (Vidyamadhava) vol.III comm. (p.66, n83)
- BLOCKED TRAVEL-100 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=chandra_vasa — cite: Vidyamadhaviya (Vidyamadhava) vol.III comm. (p.75, n92)
- BLOCKED TRAVEL-102 NON_EXECUTABLE/DEFINITION_INCOMPLETE factor=gulika — cite: Vidyamadhaviya (Vidyamadhava) vol.III comm. (p.76, n93)
- BLOCKED TRAVEL-103 NON_EXECUTABLE/UNDEFINED_EVALUATIVE_TERM factor=bhadra — cite: Vidyamadhaviya (Vidyamadhava) vol.III comm. (p.77, n94)

### travel::Vidyamadhaviya (Vidyamadhava)::single::root — UNRESOLVED

- BLOCKED TRAVEL-101 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=gulika — cite: Vidyamadhaviya (Vidyamadhava) vol.III (p.75, n92)

### travel::Apastamba Grhyasutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): TRAVEL-009

### travel::Asvalayana Grhyasutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): TRAVEL-057

### travel::Muhurta Martanda (Narayana)::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): TRAVEL-095, TRAVEL-096, TRAVEL-097

### travel::Muhurta Prakasha (Chaturthi Lal, with Bhashatika)::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): TRAVEL-091

### travel::Sankhayana Grhyasutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): TRAVEL-056

### travel::Shri BhumaNiketan ShubhMuhurt::single::root — NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED
Modern/documentary profile (flag include_modern_and_documentary_profiles).


### travel::Valmiki Ramayana::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): TRAVEL-089, TRAVEL-090

## pumsavana

- Inputs used by executable checks: lagna.sign, tithi.ordinal
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, other_doshas, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: apavada, lagna, lagna_shuddhi, masa, nakshatra, paksha, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### pumsavana::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — PARTIAL

- P5 PUMSAVANA-019 EXECUTABLE: IF lagna.sign ∈ {Cancer, Gemini, Virgo} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33
- P5 PUMSAVANA-020 EXECUTABLE: IF tithi.ordinal ∈ {4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33
- BLOCKED PUMSAVANA-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33
- BLOCKED PUMSAVANA-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33
- BLOCKED PUMSAVANA-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33
- BLOCKED PUMSAVANA-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33

### pumsavana::Apastamba Grhyasutra::single::root — UNRESOLVED

- BLOCKED PUMSAVANA-016 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Apastamba Grhyasutra14.9; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries

### pumsavana::Asvalayana Grhyasutra::single::root — UNRESOLVED

- BLOCKED PUMSAVANA-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Asvalayana Grhyasutra1.13.1–2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- BLOCKED PUMSAVANA-015 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Asvalayana Grhyasutra1.13.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020

### pumsavana::Bharadvaja Grhyasutra::single::root — UNRESOLVED

- BLOCKED PUMSAVANA-031 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Bharadvaja Grhyasutra 1.22.1

### pumsavana::Dharmasindhu::single::root — UNRESOLVED

- BLOCKED PUMSAVANA-003-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Dharmasindhu, Pumsavana
- BLOCKED PUMSAVANA-003-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Dharmasindhu, Pumsavana
- BLOCKED PUMSAVANA-004-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Dharmasindhu, Pumsavana
- BLOCKED PUMSAVANA-004-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Dharmasindhu, Pumsavana
- BLOCKED PUMSAVANA-005-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Dharmasindhu, Pumsavana
- BLOCKED PUMSAVANA-005-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Dharmasindhu, Pumsavana
- BLOCKED PUMSAVANA-006-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Dharmasindhu, Pumsavana
- BLOCKED PUMSAVANA-006-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Dharmasindhu, Pumsavana
- BLOCKED PUMSAVANA-029 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Dharmasindhu Pumsavana ranked-star paragraph

### pumsavana::Garuda Purana::single::root — UNRESOLVED

- BLOCKED PUMSAVANA-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Garuda Purana 93.11

### pumsavana::Muhurta Chintamani::single::root — UNRESOLVED

- BLOCKED PUMSAVANA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 5.10
- BLOCKED PUMSAVANA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 5.10
- BLOCKED PUMSAVANA-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 5.8–10

### pumsavana::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED PUMSAVANA-023 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurta Ganapati 14.15
- BLOCKED PUMSAVANA-024 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 14.16
- BLOCKED PUMSAVANA-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Muhurta Ganapati 14.16
- BLOCKED PUMSAVANA-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Muhurta Ganapati 14.17

### pumsavana::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- BLOCKED PUMSAVANA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Raman, Muhurtha, 1948 first-edition witness, VII p.56
- BLOCKED PUMSAVANA-008-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, VII pp.56–57
- BLOCKED PUMSAVANA-008-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, VII pp.56–57
- BLOCKED PUMSAVANA-008-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, VII pp.56–57
- BLOCKED PUMSAVANA-008-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, VII pp.56–57
- BLOCKED PUMSAVANA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Raman Muhurtha first-edition1948, printed56/PDF61
- BLOCKED PUMSAVANA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Raman Muhurtha first-edition1948, printed56/PDF61
- BLOCKED PUMSAVANA-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Raman Muhurtha first-edition1948, printed56/PDF61

### pumsavana::Narada Samhita (Jyotisha)::single::root — UNRESOLVED

- BLOCKED PUMSAVANA-028 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Narada Samhita (Jyotisha) 17.1

### pumsavana::Nirnayasindhu::single::root — UNRESOLVED

- BLOCKED PUMSAVANA-009-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Nirnayasindhu III purvardha, Pumsavana, named quotations
- BLOCKED PUMSAVANA-009-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Nirnayasindhu III purvardha, Pumsavana, named quotations
- BLOCKED PUMSAVANA-009-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Nirnayasindhu III purvardha, Pumsavana, named quotations
- BLOCKED PUMSAVANA-009-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Nirnayasindhu III purvardha, Pumsavana, named quotations
- BLOCKED PUMSAVANA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Nirnayasindhu III purvardha, Vasishtha via Jyotirnibandha

### pumsavana::Sankhayana Grhyasutra::single::root — UNRESOLVED

- BLOCKED PUMSAVANA-030 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Sankhayana Grhyasutra ŚGS_1.20.1–2

### pumsavana::Vaikhanasa Grhyasutra::single::root — UNRESOLVED

- BLOCKED PUMSAVANA-032 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Vaikhanasa Grhyasutra 1.3.11

## garbhadhana

- Inputs used by executable checks: nakshatra.name, vara, yoga.name
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, age, apavada, ayana, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, ganda_moola, karana, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala | STATED: adhika_masa, bhadra, chandra_bala, eclipses, event_relative_day, guru_shukra_asta, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, time_of_day, tithi, vara, yoga | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### garbhadhana::Muhurta Chintamani::single::root — PARTIAL
Variant groups: P4C-DEFVAR-GARBHADHANA-002-P3C02 (DEFINITION_VARIANT)

- P5 GARBHADHANA-002-P3C02 EXECUTABLE: IF NOT_STATED[parva: DEFINITION_VARIANTS_UNRESOLVED_WITHOUT_EXPANSION: conflicting classical definitions; evaluated per alternative] THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.5–7 — alternatives: parva=MP: (tithi.ordinal ∈ {6, 4, 9, 14} OR (tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True})); parva=VP: (tithi.ordinal ∈ {6, 4, 9, 14} OR (tithi.ordinal ∈ {8, 14} OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True})); parva=VVS: (tithi.ordinal ∈ {6, 4, 9, 14} OR ((paksha ∈ {Krishna} AND tithi.ordinal ∈ {8, 14}) OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True}))
- P5 GARBHADHANA-003 EXECUTABLE: IF vara ∈ {Tuesday, Sunday, Saturday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.6
- P5 GARBHADHANA-004-P3C02 EXECUTABLE: IF yoga.name ∈ {Vyatipata, Vaidhriti} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.5–6
- P8 GARBHADHANA-001-P3C01 EXECUTABLE: IF nakshatra.name ∈ {UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Mrigashira, Hasta, Anuradha, Rohini, Swati, Shravana, Dhanishtha, Shatabhisha} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.5–7
- BLOCKED GARBHADHANA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 5.5–7
- BLOCKED GARBHADHANA-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=bhadra — cite: MC 5.5–7
- BLOCKED GARBHADHANA-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: MC 5.5–7
- BLOCKED GARBHADHANA-002-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 5.5–7
- BLOCKED GARBHADHANA-004-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — cite: MC 5.5–6
- BLOCKED GARBHADHANA-004-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — cite: MC 5.5–6
- BLOCKED GARBHADHANA-004-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: MC 5.5–6
- BLOCKED GARBHADHANA-004-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: MC 5.5–6
- BLOCKED GARBHADHANA-004-P3C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: MC 5.5–6
- BLOCKED GARBHADHANA-004-P3C07 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 5.5–6
- BLOCKED GARBHADHANA-005-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.7
- BLOCKED GARBHADHANA-005-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.7
- BLOCKED GARBHADHANA-005-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: MC 5.7
- BLOCKED GARBHADHANA-005-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: MC 5.7
- BLOCKED GARBHADHANA-005-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 5.7

### garbhadhana::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL

- P5 GARBHADHANA-009 EXECUTABLE: IF yoga.name ∈ {Vyatipata, Vaidhriti} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 14.9
- P8 GARBHADHANA-016 EXECUTABLE: IF nakshatra.name ∈ {Swati, Hasta, Anuradha, Rohini, Shravana, Dhanishtha, Shatabhisha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Mrigashira} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 14.11–12
- BLOCKED GARBHADHANA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 14.9
- BLOCKED GARBHADHANA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — cite: Muhurta Ganapati 14.9
- BLOCKED GARBHADHANA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Muhurta Ganapati 14.10
- BLOCKED GARBHADHANA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Muhurta Ganapati 14.10
- BLOCKED GARBHADHANA-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Muhurta Ganapati 14.10
- BLOCKED GARBHADHANA-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=bhadra — cite: Muhurta Ganapati 14.10
- BLOCKED GARBHADHANA-015 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Muhurta Ganapati 14.10
- BLOCKED GARBHADHANA-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Muhurta Ganapati 14.12
- BLOCKED GARBHADHANA-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Muhurta Ganapati 14.12
- BLOCKED GARBHADHANA-019 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 14.14
- BLOCKED GARBHADHANA-020 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Muhurta Ganapati 14.20
- BLOCKED GARBHADHANA-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=adhika_masa — cite: Muhurta Ganapati 14.20

### garbhadhana::BrhadaranyakaUpanisad::single::root — UNRESOLVED

- BLOCKED GARBHADHANA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: BrhadaranyakaUpanisad6.4.19; Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958 and TITUS; scan not collated here
- Non-gating (kept, not evaluated): GARBHADHANA-006

### garbhadhana::Garuda Purana::single::root — UNRESOLVED

- BLOCKED GARBHADHANA-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Garuda Purana 93.11

### garbhadhana::Narada Samhita (Jyotisha)::single::root — UNRESOLVED

- BLOCKED GARBHADHANA-023 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 16.3

## jatakarma

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, vara, yoga | STATED: apavada, event_relative_day, masa, nakshatra, tithi | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### jatakarma::Garuda Purana::single::root — UNRESOLVED

- BLOCKED JATAKARMA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Garuda Purana 93.11

### jatakarma::Muhurta Chintamani::single::root — UNRESOLVED

- BLOCKED JATAKARMA-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 5.11
- BLOCKED JATAKARMA-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: MC 5.11
- BLOCKED JATAKARMA-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 5.11

### jatakarma::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED JATAKARMA-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Muhurta Ganapati 14.24
- BLOCKED JATAKARMA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Muhurta Ganapati 14.24
- BLOCKED JATAKARMA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 14.25

### jatakarma::Narada Samhita (Jyotisha)::single::root — UNRESOLVED

- BLOCKED JATAKARMA-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Narada Samhita (Jyotisha) 19.1
- Non-gating (kept, not evaluated): JATAKARMA-015

### jatakarma::Nirnayasindhu::single::root — UNRESOLVED

- BLOCKED JATAKARMA-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Nirnayasindhu III purvardha, Jatakarma

### jatakarma::Asvalayana Grhyasutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): JATAKARMA-005

### jatakarma::BrhadaranyakaUpanisad::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): JATAKARMA-007, JATAKARMA-008

### jatakarma::Dharmasindhu::single::root — NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED


### jatakarma::Manusmrti::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): JATAKARMA-006

### jatakarma::Vishnu Purana::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): JATAKARMA-013

## namkarana

- Inputs used by executable checks: lagna.sign, nakshatra.name
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, age, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, ganda_moola, karana, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence | STATED: adhika_masa, apavada, ayana, bhadra, chandra_bala, eclipses, event_relative_day, guru_shukra_asta, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, tara_bala, time_of_day, tithi, vara, yoga | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### namkarana::Dharmasindhu::single::root — PARTIAL
Variant groups: P3-C09 (CROSS_SOURCE)

- P8 NAMKARANA-004 EXECUTABLE: IF nakshatra.name ∈ {Ashvini, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini, Mrigashira, Punarvasu, Pushya, Hasta, Swati, Anuradha, Shravana, Dhanishtha, Shatabhisha, Revati} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Dharmasindhu, Namakarana
- P8 NAMKARANA-005 EXECUTABLE: IF lagna.sign ∈ {Taurus, Leo, Scorpio} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C07 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=bhadra — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C08 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=adhika_masa — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C09 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-002-P3C10 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Dharmasindhu, Namakarana
- BLOCKED NAMKARANA-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Dharmasindhu, Namakarana

### namkarana::Narada Samhita (Jyotisha)::single::root — PARTIAL
Variant groups: P3-C09 (CROSS_SOURCE)

- P8 NAMKARANA-022 EXECUTABLE: IF nakshatra.name ∈ {Swati, Punarvasu, Shravana, Dhanishtha, Shatabhisha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini, Mrigashira, Revati, Chitra, Anuradha, Hasta, Ashvini, Pushya} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Samhita (Jyotisha) 20.3
- BLOCKED NAMKARANA-019 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Narada Samhita (Jyotisha) 20.1
- BLOCKED NAMKARANA-020 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Narada Samhita (Jyotisha) 20.2
- BLOCKED NAMKARANA-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — cite: Narada Samhita (Jyotisha) 20.2
- BLOCKED NAMKARANA-023 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Narada Samhita (Jyotisha) 20.3
- BLOCKED NAMKARANA-024 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Narada Samhita (Jyotisha) 20.3
- BLOCKED NAMKARANA-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Narada Samhita (Jyotisha) 20.4

### namkarana::Apastamba Grhyasutra::single::root — UNRESOLVED

- BLOCKED NAMKARANA-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Apastamba Grhyasutra15.8; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries
- Non-gating (kept, not evaluated): NAMKARANA-011, NAMKARANA-012

### namkarana::Garuda Purana::single::root — UNRESOLVED
Variant groups: P3-C04 (CROSS_SOURCE)

- BLOCKED NAMKARANA-016 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Garuda Purana 93.12

### namkarana::Gujarati Vishwakosh, Samskara::single::root — UNRESOLVED
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- BLOCKED NAMKARANA-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Gujarati Vishwakosh, Samskara Namakarana subentry

### namkarana::Jaiminiya Grhyasutra::single::root — UNRESOLVED

- BLOCKED NAMKARANA-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Jaiminiya Grhyasutra JaimGS_1.9

### namkarana::Manusmrti::single::root — UNRESOLVED

- BLOCKED NAMKARANA-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Manusmrti2.30; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992)

### namkarana::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- BLOCKED NAMKARANA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Raman, Muhurtha, 1948 first-edition witness, VIII pp.58–59
- BLOCKED NAMKARANA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Raman Muhurtha first-edition1948, printed58/PDF63
- BLOCKED NAMKARANA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman Muhurtha first-edition1948, printed58/PDF63

### namkarana::Vishnu Purana::single::root — UNRESOLVED
Variant groups: P3-C04 (CROSS_SOURCE)

- BLOCKED NAMKARANA-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Vishnu Purana 3.10.8

### namkarana::Asvalayana Grhyasutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): NAMKARANA-009, NAMKARANA-010

### namkarana::BrhadaranyakaUpanisad::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): NAMKARANA-015

## nishkramana

- Inputs used by executable checks: nakshatra.name
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, time_of_day, tithi, yoga | STATED: apavada, chandra_bala, event_relative_day, masa, nakshatra, tara_bala, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### nishkramana::Nirnayasindhu::single::root — PARTIAL

- P8 NISHKRAMANA-003-P3C01 EXECUTABLE: IF nakshatra.name ∈ {Anuradha, Pushya, Punarvasu, Ashvini, Revati, Hasta, Jyeshtha, Mrigashira} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Nirnayasindhu III purvardha, Vyasa
- BLOCKED NISHKRAMANA-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Nirnayasindhu III purvardha, Nishkramana, Yama / Vyasa / Madanaratna
- BLOCKED NISHKRAMANA-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Nirnayasindhu III purvardha, Nishkramana, Yama / Vyasa / Madanaratna
- BLOCKED NISHKRAMANA-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Nirnayasindhu III purvardha, Nishkramana, Yama / Vyasa / Madanaratna
- BLOCKED NISHKRAMANA-002-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Nirnayasindhu III purvardha, Nishkramana, Yama / Vyasa / Madanaratna
- BLOCKED NISHKRAMANA-003-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Nirnayasindhu III purvardha, Vyasa
- BLOCKED NISHKRAMANA-003-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Nirnayasindhu III purvardha, Vyasa
- BLOCKED NISHKRAMANA-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Nirnayasindhu III purvardha, Vyasa

### nishkramana::Garuda Purana::single::root — UNRESOLVED

- BLOCKED NISHKRAMANA-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Garuda Purana 93.12

### nishkramana::Manusmrti::single::root — UNRESOLVED

- BLOCKED NISHKRAMANA-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Manusmrti2.34; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992)

### nishkramana::Muhurta Chintamani::single::root — UNRESOLVED

- BLOCKED NISHKRAMANA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 5.15
- BLOCKED NISHKRAMANA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 5.15

### nishkramana::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED NISHKRAMANA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurta Ganapati 14.56
- BLOCKED NISHKRAMANA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Muhurta Ganapati 14.56
- BLOCKED NISHKRAMANA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Ganapati 14.56

## annaprashana

- Inputs used by executable checks: lagna.sign, nakshatra.name, vara
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, karana, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, time_of_day, yoga | STATED: apavada, chandra_bala, guru_shukra_asta, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, tara_bala, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### annaprashana::Muhurta Chintamani::single::root — PARTIAL
Variant groups: C04_ANNAPRASHANA_JANMA (CROSS_SOURCE)

- P5 ANNAPRASHANA-003 EXECUTABLE: IF vara ∈ {Saturday, Tuesday, Sunday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.17
- P5 ANNAPRASHANA-005-P3C02 EXECUTABLE: IF lagna.sign ∈ {Pisces, Aries, Scorpio} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.17
- BLOCKED ANNAPRASHANA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 5.17–18
- BLOCKED ANNAPRASHANA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 5.17–18
- BLOCKED ANNAPRASHANA-002-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: MC 5.17
- BLOCKED ANNAPRASHANA-002-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: MC 5.17
- BLOCKED ANNAPRASHANA-002-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: MC 5.17
- BLOCKED ANNAPRASHANA-004-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 5.17–18
- BLOCKED ANNAPRASHANA-004-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 5.17–18
- BLOCKED ANNAPRASHANA-005-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: MC 5.17
- BLOCKED ANNAPRASHANA-006-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.18
- BLOCKED ANNAPRASHANA-006-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.18
- BLOCKED ANNAPRASHANA-006-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.18
- BLOCKED ANNAPRASHANA-006-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: MC 5.18

### annaprashana::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL

- P5 ANNAPRASHANA-023 EXECUTABLE: IF lagna.sign ∈ {Pisces, Aries, Scorpio} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 14.62
- BLOCKED ANNAPRASHANA-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Muhurta Ganapati 14.20
- BLOCKED ANNAPRASHANA-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 14.61–62
- BLOCKED ANNAPRASHANA-024 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurta Ganapati 14.62
- BLOCKED ANNAPRASHANA-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurta Ganapati 14.62
- BLOCKED ANNAPRASHANA-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 14.63

### annaprashana::Narada Samhita (Jyotisha)::single::root — PARTIAL

- P8 ANNAPRASHANA-031 EXECUTABLE: IF nakshatra.name ∈ {Swati, Punarvasu, Shravana, Dhanishtha, Shatabhisha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini, Mrigashira, Revati, Chitra, Anuradha, Hasta, Ashvini, Pushya} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Samhita (Jyotisha) 21.3
- BLOCKED ANNAPRASHANA-028 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Narada Samhita (Jyotisha) 21.1
- BLOCKED ANNAPRASHANA-029 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Narada Samhita (Jyotisha) 21.1
- BLOCKED ANNAPRASHANA-030 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Narada Samhita (Jyotisha) 21.2
- BLOCKED ANNAPRASHANA-032 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Narada Samhita (Jyotisha) 21.3
- BLOCKED ANNAPRASHANA-033 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Narada Samhita (Jyotisha) 21.5–6
- BLOCKED ANNAPRASHANA-034 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Narada Samhita (Jyotisha) 22.4; printed126/PDF136

### annaprashana::Apastamba Grhyasutra::single::root — UNRESOLVED

- BLOCKED ANNAPRASHANA-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Apastamba Grhyasutra16.1; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries

### annaprashana::Asvalayana Grhyasutra::single::root — UNRESOLVED

- BLOCKED ANNAPRASHANA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Asvalayana Grhyasutra1.16.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- BLOCKED ANNAPRASHANA-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Asvalayana Grhyasutra1.16.6; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020

### annaprashana::Garuda Purana::single::root — UNRESOLVED

- BLOCKED ANNAPRASHANA-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Garuda Purana 93.12

### annaprashana::Kathaka Grhyasutra (Laugaksi)::single::root — UNRESOLVED

- BLOCKED ANNAPRASHANA-035 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Kathaka Grhyasutra (Laugaksi) LGS_39,1

### annaprashana::Manusmrti::single::root — UNRESOLVED

- BLOCKED ANNAPRASHANA-016 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Manusmrti2.34; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992)

### annaprashana::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- BLOCKED ANNAPRASHANA-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Raman, Muhurtha, 1948 first-edition witness, VIII p.60
- BLOCKED ANNAPRASHANA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Raman Muhurtha first-edition1948, printed59/PDF64
- BLOCKED ANNAPRASHANA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman Muhurtha first-edition1948, printed59/PDF64
- Non-resolving evidence (never resolves): ANNAPRASHANA-020

### annaprashana::Nirnayasindhu::single::root — UNRESOLVED

- BLOCKED ANNAPRASHANA-007-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Nirnayasindhu III purvardha, Annaprashana
- BLOCKED ANNAPRASHANA-007-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Nirnayasindhu III purvardha, Annaprashana
- BLOCKED ANNAPRASHANA-007-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Nirnayasindhu III purvardha, Annaprashana
- BLOCKED ANNAPRASHANA-007-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Nirnayasindhu III purvardha, Annaprashana
- Non-resolving evidence (never resolves): ANNAPRASHANA-008-P3C01, ANNAPRASHANA-008-P3C02

### annaprashana::Sankhayana Grhyasutra::single::root — UNRESOLVED

- BLOCKED ANNAPRASHANA-015 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Sankhayana Grhyasutra1.27.1; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9)

### annaprashana::Vaikhanasa Grhyasutra::single::root — UNRESOLVED

- BLOCKED ANNAPRASHANA-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Vaikhanasa Grhyasutra 1.3.22

### annaprashana::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — UNRESOLVED

- BLOCKED ANNAPRASHANA-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: VrddhaVasisthaSamhita27.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed27/PDF41
- BLOCKED ANNAPRASHANA-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: VrddhaVasisthaSamhita27.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed27/PDF41
- Non-resolving evidence (never resolves): ANNAPRASHANA-019

## mundan_chudakarana

- Inputs used by executable checks: ayana, masa.name, tithi.ordinal, vara
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, karana, other_doshas, panchaka, pitru_paksha, procedure, ritu, ritual_direction, ritual_location, scope, sequence, time_of_day, yoga | STATED: adhika_masa, age, apavada, ayana, chandra_bala, guru_shukra_asta, lagna, lagna_shuddhi, masa, nakshatra, paksha, regional, tara_bala, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### mundan_chudakarana::Dharmasindhu::single::root — PARTIAL

- P8 MUNDAN_CHUDAKARANA-007-P3C02 EXECUTABLE: IF masa.name ∈ {Magha, Phalguna, Vaishakha, Jyeshtha} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Dharmasindhu, Atha chaulam
- P8 MUNDAN_CHUDAKARANA-009 EXECUTABLE: IF tithi.ordinal ∈ {2, 3, 5, 7, 10, 11, 13} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Dharmasindhu, Atha chaulam
- BLOCKED MUNDAN_CHUDAKARANA-007-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Dharmasindhu, Atha chaulam
- BLOCKED MUNDAN_CHUDAKARANA-007-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Dharmasindhu, Atha chaulam
- BLOCKED MUNDAN_CHUDAKARANA-007-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=adhika_masa — cite: Dharmasindhu, Atha chaulam
- BLOCKED MUNDAN_CHUDAKARANA-007-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Dharmasindhu, Atha chaulam
- BLOCKED MUNDAN_CHUDAKARANA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Dharmasindhu, Atha chaulam

### mundan_chudakarana::Muhurta Chintamani::single::root — PARTIAL
Variant groups: P3-C03 (CROSS_SOURCE), P4C-DEFVAR-MUNDAN_CHUDAKARANA-003 (DEFINITION_VARIANT)

- P5 MUNDAN_CHUDAKARANA-001-P3C02 EXECUTABLE: IF masa.name ∈ {Chaitra} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.29
- P5 MUNDAN_CHUDAKARANA-003 EXECUTABLE: IF NOT_STATED[parva: DEFINITION_VARIANTS_UNRESOLVED_WITHOUT_EXPANSION: conflicting classical definitions; evaluated per alternative] THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.29 — alternatives: parva=MP: (tithi.ordinal ∈ {8, 12, 1, 6, 4, 9, 14} OR (tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True})); parva=VP: (tithi.ordinal ∈ {8, 12, 1, 6, 4, 9, 14} OR (tithi.ordinal ∈ {8, 14} OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True})); parva=VVS: (tithi.ordinal ∈ {8, 12, 1, 6, 4, 9, 14} OR ((paksha ∈ {Krishna} AND tithi.ordinal ∈ {8, 14}) OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True}))
- P8 MUNDAN_CHUDAKARANA-001-P3C03 EXECUTABLE: IF ayana ∈ {Uttarayana} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.29
- P8 MUNDAN_CHUDAKARANA-002-P3C01 EXECUTABLE: IF vara ∈ {Wednesday, Monday, Friday, Thursday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.29
- BLOCKED MUNDAN_CHUDAKARANA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 5.29
- BLOCKED MUNDAN_CHUDAKARANA-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: MC 5.29
- BLOCKED MUNDAN_CHUDAKARANA-004-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 5.29
- BLOCKED MUNDAN_CHUDAKARANA-004-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: MC 5.29
- BLOCKED MUNDAN_CHUDAKARANA-005-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: MC 5.29–30
- BLOCKED MUNDAN_CHUDAKARANA-005-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.29–30
- BLOCKED MUNDAN_CHUDAKARANA-005-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.29–30
- BLOCKED MUNDAN_CHUDAKARANA-006-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 5.31–33
- BLOCKED MUNDAN_CHUDAKARANA-006-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 5.31–33
- BLOCKED MUNDAN_CHUDAKARANA-006-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 5.31–33
- BLOCKED MUNDAN_CHUDAKARANA-006-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 5.31–33

### mundan_chudakarana::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL

- P5 MUNDAN_CHUDAKARANA-024 EXECUTABLE: IF masa.name ∈ {Chaitra} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 14.82
- P8 MUNDAN_CHUDAKARANA-023 EXECUTABLE: IF ayana ∈ {Uttarayana} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 14.82
- BLOCKED MUNDAN_CHUDAKARANA-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurta Ganapati 14.82
- BLOCKED MUNDAN_CHUDAKARANA-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Muhurta Ganapati 14.82
- BLOCKED MUNDAN_CHUDAKARANA-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Ganapati 14.85
- BLOCKED MUNDAN_CHUDAKARANA-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Ganapati 14.85

### mundan_chudakarana::Narada Samhita (Jyotisha)::single::root — PARTIAL
Variant groups: P3-C03 (CROSS_SOURCE), P4C-DEFVAR-MUNDAN_CHUDAKARANA-032 (DEFINITION_VARIANT)

- P5 MUNDAN_CHUDAKARANA-032 PARTIAL: IF NOT_STATED[parva: DEFINITION_VARIANTS_UNRESOLVED_WITHOUT_EXPANSION: conflicting classical definitions; evaluated per alternative] THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Samhita (Jyotisha) 22.2 — alternatives: parva=MP: (NOT_STATED[rikta: DEFINITION_NOT_STATED:SAME_TEXT_DEFINITION_NOT_LEGIBLE:DEF-TITHI-RIKTA-NS(OCR_LACUNA_NAMES_ONLY_IN_MODERN_GLOSS)] OR (tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True})); parva=VP: (NOT_STATED[rikta: DEFINITION_NOT_STATED:SAME_TEXT_DEFINITION_NOT_LEGIBLE:DEF-TITHI-RIKTA-NS(OCR_LACUNA_NAMES_ONLY_IN_MODERN_GLOSS)] OR (tithi.ordinal ∈ {8, 14} OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True})); parva=VVS: (NOT_STATED[rikta: DEFINITION_NOT_STATED:SAME_TEXT_DEFINITION_NOT_LEGIBLE:DEF-TITHI-RIKTA-NS(OCR_LACUNA_NAMES_ONLY_IN_MODERN_GLOSS)] OR ((paksha ∈ {Krishna} AND tithi.ordinal ∈ {8, 14}) OR tithi.is_amavasya ∈ {True} OR tithi.is_purnima ∈ {True} OR day.is_surya_sankranti ∈ {True}))
- P8 MUNDAN_CHUDAKARANA-030 EXECUTABLE: IF ayana ∈ {Uttarayana} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Samhita (Jyotisha) 22.2
- P8 MUNDAN_CHUDAKARANA-033 EXECUTABLE: IF vara ∈ {Friday, Wednesday, Thursday, Monday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Samhita (Jyotisha) 22.2
- BLOCKED MUNDAN_CHUDAKARANA-029 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — cite: Narada Samhita (Jyotisha) 22.1
- BLOCKED MUNDAN_CHUDAKARANA-031 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Narada Samhita (Jyotisha) 22.2
- BLOCKED MUNDAN_CHUDAKARANA-034 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Narada Samhita (Jyotisha) 22.5
- BLOCKED MUNDAN_CHUDAKARANA-035 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Narada Samhita (Jyotisha) 22.5
- BLOCKED MUNDAN_CHUDAKARANA-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Narada Samhita (Jyotisha) 22.4; printed126/PDF136

### mundan_chudakarana::Apastamba Grhyasutra::single::root — UNRESOLVED

- BLOCKED MUNDAN_CHUDAKARANA-015 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — cite: Apastamba Grhyasutra16.3; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries
- BLOCKED MUNDAN_CHUDAKARANA-016 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Apastamba Grhyasutra16.3; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries
- BLOCKED MUNDAN_CHUDAKARANA-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: Apastamba Grhyasutra16.6–7; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries

### mundan_chudakarana::Asvalayana Grhyasutra::single::root — UNRESOLVED

- BLOCKED MUNDAN_CHUDAKARANA-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — cite: Asvalayana Grhyasutra1.17.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- BLOCKED MUNDAN_CHUDAKARANA-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: Asvalayana Grhyasutra1.17.18; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- Non-resolving evidence (never resolves): MUNDAN_CHUDAKARANA-010, MUNDAN_CHUDAKARANA-011, MUNDAN_CHUDAKARANA-012

### mundan_chudakarana::Garuda Purana::single::root — UNRESOLVED

- BLOCKED MUNDAN_CHUDAKARANA-028 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Garuda Purana 93.12

### mundan_chudakarana::Manava Grhyasutra::single::root — UNRESOLVED

- BLOCKED MUNDAN_CHUDAKARANA-038 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Manava Grhyasutra ManGS_1,21.1

### mundan_chudakarana::Manusmrti::single::root — UNRESOLVED

- BLOCKED MUNDAN_CHUDAKARANA-019 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — cite: Manusmrti2.35; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992)

### mundan_chudakarana::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED

- BLOCKED MUNDAN_CHUDAKARANA-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 4.38

### mundan_chudakarana::Vaikhanasa Grhyasutra::single::root — UNRESOLVED

- BLOCKED MUNDAN_CHUDAKARANA-037 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — cite: Vaikhanasa Grhyasutra 1.3.23

### mundan_chudakarana::Varaha Grhyasutra::single::root — UNRESOLVED

- BLOCKED MUNDAN_CHUDAKARANA-039 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Varaha Grhyasutra VGrs_3.13

### mundan_chudakarana::Sankhayana Grhyasutra::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): MUNDAN_CHUDAKARANA-018

### mundan_chudakarana::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): MUNDAN_CHUDAKARANA-020

## karnavedha

- Inputs used by executable checks: masa.name, nakshatra.name, vara
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, deity, disha_shool, eclipses, ganda_moola, guru_shukra_asta, karana, lagna, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tithi, yoga | STATED: chaturmas, event_relative_day, lagna_shuddhi, masa, nakshatra, other_doshas, tara_bala, time_of_day, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### karnavedha::Muhurta Chintamani::single::root — PARTIAL

- P5 KARNAVEDHA-001-P3C02 EXECUTABLE: IF masa.name ∈ {Chaitra, Pausha} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.24
- P8 KARNAVEDHA-002 EXECUTABLE: IF vara ∈ {Wednesday, Thursday, Friday, Monday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.24
- P8 KARNAVEDHA-003-P3C01 PARTIAL: IF (nakshatra.name ∈ {Shravana, Dhanishtha, Punarvasu, Mrigashira, Revati, Chitra, Anuradha} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.24
- BLOCKED KARNAVEDHA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 5.24
- BLOCKED KARNAVEDHA-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: MC 5.24
- BLOCKED KARNAVEDHA-001-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chaturmas — cite: MC 5.24
- BLOCKED KARNAVEDHA-001-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 5.24
- BLOCKED KARNAVEDHA-001-P3C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 5.24
- BLOCKED KARNAVEDHA-003-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: MC 5.24
- BLOCKED KARNAVEDHA-004-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.25
- BLOCKED KARNAVEDHA-004-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.25
- BLOCKED KARNAVEDHA-004-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.25
- BLOCKED KARNAVEDHA-004-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.25

### karnavedha::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL

- P8 KARNAVEDHA-007 EXECUTABLE: IF nakshatra.name ∈ {Revati, Ashvini, Pushya, Punarvasu, Anuradha, Shravana, Dhanishtha, Chitra, Mrigashira, Hasta} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 14.66
- BLOCKED KARNAVEDHA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Muhurta Ganapati 14.67
- BLOCKED KARNAVEDHA-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurta Ganapati 14.67
- BLOCKED KARNAVEDHA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurta Ganapati 14.68
- BLOCKED KARNAVEDHA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chaturmas — cite: Muhurta Ganapati 14.68
- BLOCKED KARNAVEDHA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Muhurta Ganapati 14.68

### karnavedha::Brhat Samhita (Varahamihira)::single::root — UNRESOLVED

- BLOCKED KARNAVEDHA-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: BS 99.6 and apparatus at 97

### karnavedha::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- BLOCKED KARNAVEDHA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Raman Muhurtha first-edition1948, printed60/PDF65

## vidyarambha

- Inputs used by executable checks: ayana, nakshatra.name
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, apavada, bhadra, calendar_recording, chandra_bala, chandra_vasa, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna_shuddhi, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, vara, yoga | STATED: age, ayana, chaturmas, lagna, masa, nakshatra, tithi | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### vidyarambha::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL

- P8 VIDYARAMBHA-008 EXECUTABLE: IF nakshatra.name ∈ {Revati, Ashvini, Pushya, Punarvasu, Anuradha, Ardra, Shravana, Hasta, Swati, Chitra} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 14.87
- BLOCKED VIDYARAMBHA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — cite: Muhurta Ganapati 14.86
- BLOCKED VIDYARAMBHA-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — cite: Muhurta Ganapati 14.88

### vidyarambha::Nirnayasindhu::single::root — PARTIAL

- P8 VIDYARAMBHA-004-P3C02 EXECUTABLE: IF ayana ∈ {Uttarayana} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Nirnayasindhu III purvardha, Vidyarambha
- BLOCKED VIDYARAMBHA-004-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Nirnayasindhu III purvardha, Vidyarambha
- BLOCKED VIDYARAMBHA-004-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Nirnayasindhu III purvardha, Vidyarambha
- BLOCKED VIDYARAMBHA-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Nirnayasindhu III purvardha, Shridhara / Dipika

### vidyarambha::Gujarati Vishwakosh, Samskara::single::root — UNRESOLVED
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- BLOCKED VIDYARAMBHA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chaturmas — cite: Gujarati Vishwakosh, Samskara Vidyarambha subentry

### vidyarambha::Muhurta Chintamani::single::root — UNRESOLVED

- P8 VIDYARAMBHA-002 PARTIAL: IF (nakshatra.name ∈ {Shravana, Swati, Revati, Punarvasu, Ardra, Chitra, Anuradha} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.37
- BLOCKED VIDYARAMBHA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 5.37
- BLOCKED VIDYARAMBHA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — cite: MC 5.37
- BLOCKED VIDYARAMBHA-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: MC 5.37
- Non-gating (kept, not evaluated): VIDYARAMBHA-001-P3C03

### vidyarambha::Narada Samhita (Jyotisha)::single::root — UNRESOLVED

- BLOCKED VIDYARAMBHA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 6.24; printed72/PDF82

### vidyarambha::Muhurtha (B.V.Raman)::single::root — NO_RESOLVING_EVIDENCE
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- Non-resolving evidence (never resolves): VIDYARAMBHA-006

## upanayana

- Inputs used by executable checks: ayana
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: adhika_masa, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, karana, lagna, panchaka, pitru_paksha, procedure, ritual_direction, ritual_location, scope, sequence, yoga | STATED: abhijit, age, apavada, ayana, chandra_bala, guru_shukra_asta, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, regional, ritu, tara_bala, time_of_day, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### upanayana::Narada Samhita (Jyotisha)::single::root — PARTIAL
Variant groups: P3-C01 (CROSS_SOURCE)

- P8 UPANAYANA-038 EXECUTABLE: IF ayana ∈ {Uttarayana} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Samhita (Jyotisha) 24.4
- BLOCKED UPANAYANA-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Narada Samhita (Jyotisha) 24.3
- BLOCKED UPANAYANA-037 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Narada Samhita (Jyotisha) 24.4
- BLOCKED UPANAYANA-039 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Narada Samhita (Jyotisha) 22.4; printed126/PDF136
- BLOCKED UPANAYANA-040 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 6.9
- BLOCKED UPANAYANA-041 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=abhijit — cite: Narada Samhita (Jyotisha) 29.144; printed181/PDF191
- BLOCKED UPANAYANA-042 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: Narada Samhita (Jyotisha) 29.145; printed181/PDF191
- BLOCKED UPANAYANA-043 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Narada Samhita (Jyotisha) 24.6; printed130/PDF140
- BLOCKED UPANAYANA-044 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Narada Samhita (Jyotisha) 24.7; printed130/PDF140
- BLOCKED UPANAYANA-045 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Narada Samhita (Jyotisha) 24.8–10; printed130/PDF140
- BLOCKED UPANAYANA-046 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Narada Samhita (Jyotisha) 24.13; printed131/PDF141
- BLOCKED UPANAYANA-047 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 24.10–11; printed131/PDF141
- BLOCKED UPANAYANA-048 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Narada Samhita (Jyotisha) 24.11; printed131/PDF141
- BLOCKED UPANAYANA-049 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Narada Samhita (Jyotisha) 24.12; printed131/PDF141
- BLOCKED UPANAYANA-050 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 6.23–25; printed72/PDF82

### upanayana::Asvalayana Grhyasutra::single::root — UNRESOLVED

- BLOCKED UPANAYANA-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — cite: Asvalayana Grhyasutra1.19.1–2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- Non-gating (kept, not evaluated): UPANAYANA-014, UPANAYANA-015
- Non-resolving evidence (never resolves): UPANAYANA-010, UPANAYANA-011, UPANAYANA-012

### upanayana::BaudhayanaDharmasutra::single::root — UNRESOLVED

- BLOCKED UPANAYANA-020 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — cite: BaudhayanaDharmasutra1.2.3.7–9; GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions
- BLOCKED UPANAYANA-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ritu — cite: BaudhayanaDharmasutra1.2.3.10; GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions
- BLOCKED UPANAYANA-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ritu — cite: BaudhayanaDharmasutra1.2.3.10; GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions
- BLOCKED UPANAYANA-023 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ritu — cite: BaudhayanaDharmasutra1.2.3.10; GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions

### upanayana::Manusmrti::single::root — UNRESOLVED

- BLOCKED UPANAYANA-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — cite: Manusmrti2.36; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992)
- BLOCKED UPANAYANA-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — cite: Manusmrti2.36; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992)
- BLOCKED UPANAYANA-019 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — cite: Manusmrti2.36; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992)

### upanayana::Muhurta Chintamani::single::root — UNRESOLVED
Variant groups: P2-C05 (CROSS_SOURCE)

- BLOCKED UPANAYANA-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 5.39
- BLOCKED UPANAYANA-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: MC 5.40
- BLOCKED UPANAYANA-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: MC 5.40
- BLOCKED UPANAYANA-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: MC 5.40
- BLOCKED UPANAYANA-003-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: MC 5.40,48
- BLOCKED UPANAYANA-003-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: MC 5.40,48
- BLOCKED UPANAYANA-003-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: MC 5.40,48
- BLOCKED UPANAYANA-003-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: MC 5.40,48
- BLOCKED UPANAYANA-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 5.40
- BLOCKED UPANAYANA-005-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.41–47
- BLOCKED UPANAYANA-005-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.41–47
- BLOCKED UPANAYANA-005-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: MC 5.41–47
- BLOCKED UPANAYANA-005-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.41–47
- BLOCKED UPANAYANA-005-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 5.41–47
- BLOCKED UPANAYANA-005-P3C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 5.41–47
- BLOCKED UPANAYANA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: MC 5.45
- BLOCKED UPANAYANA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 5.56

### upanayana::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED

- BLOCKED UPANAYANA-028 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 4.27

### upanayana::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Variant groups: P3-C05 (IN_SOURCE)

- BLOCKED UPANAYANA-029 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Muhurta Ganapati 14.96
- BLOCKED UPANAYANA-030 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Muhurta Ganapati 14.98
- BLOCKED UPANAYANA-031 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Muhurta Ganapati 14.98
- BLOCKED UPANAYANA-032 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Muhurta Ganapati 14.106
- BLOCKED UPANAYANA-033 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Muhurta Ganapati 14.106
- BLOCKED UPANAYANA-034 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Muhurta Ganapati 14.106
- BLOCKED UPANAYANA-035 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Ganapati 14.115

### upanayana::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Variant groups: P2-C05 (CROSS_SOURCE)
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- BLOCKED UPANAYANA-008-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Raman, Muhurtha, 1948 first-edition witness, VIII pp.64–65
- BLOCKED UPANAYANA-008-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Raman, Muhurtha, 1948 first-edition witness, VIII pp.64–65
- BLOCKED UPANAYANA-008-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Raman, Muhurtha, 1948 first-edition witness, VIII pp.64–65
- BLOCKED UPANAYANA-008-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Raman, Muhurtha, 1948 first-edition witness, VIII pp.64–65
- BLOCKED UPANAYANA-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Raman Muhurtha first-edition1948, printed65/PDF68
- Non-resolving evidence (never resolves): UPANAYANA-025, UPANAYANA-026, UPANAYANA-027

### upanayana::Sankhayana Grhyasutra::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): UPANAYANA-016

### upanayana::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): UPANAYANA-024

## keshanta

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: age, apavada | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### keshanta::Apastamba Grhyasutra::single::root — UNRESOLVED

- BLOCKED KESHANTA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — cite: Apastamba Grhyasutra16.12; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries
- BLOCKED KESHANTA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Apastamba Grhyasutra16.12; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries

### keshanta::Asvalayana Grhyasutra::single::root — UNRESOLVED

- BLOCKED KESHANTA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — cite: Asvalayana Grhyasutra1.18.1–3; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- Non-resolving evidence (never resolves): KESHANTA-003, KESHANTA-004, KESHANTA-005

### keshanta::Muhurta Chintamani::single::root — UNRESOLVED

- BLOCKED KESHANTA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — cite: MC 5.60
- BLOCKED KESHANTA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 5.60
- BLOCKED KESHANTA-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 5.60

### keshanta::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED KESHANTA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=age — cite: Muhurta Ganapati 14.116
- BLOCKED KESHANTA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Ganapati 14.116

### keshanta::Sankhayana Grhyasutra::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): KESHANTA-009

## samavartana

- Inputs used by executable checks: ayana, vara
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, karana, lagna, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, time_of_day, yoga | STATED: apavada, ayana, chandra_bala, guru_shukra_asta, nakshatra, tara_bala, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### samavartana::Narada Samhita (Jyotisha)::single::root — PARTIAL

- P8 SAMAVARTANA-007 EXECUTABLE: IF ayana ∈ {Uttarayana} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Samhita (Jyotisha) 26.1; printed140/PDF150
- P8 SAMAVARTANA-009 EXECUTABLE: IF vara ∈ {Sunday, Monday, Thursday, Friday, Wednesday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Narada Samhita (Jyotisha) 26.2; printed140/PDF150
- BLOCKED SAMAVARTANA-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Narada Samhita (Jyotisha) 26.1; printed140/PDF150
- BLOCKED SAMAVARTANA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 26.2; printed140/PDF150
- BLOCKED SAMAVARTANA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Narada Samhita (Jyotisha) 26.3; printed140/PDF150
- BLOCKED SAMAVARTANA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Narada Samhita (Jyotisha) 26.3–4; printed140/PDF150
- Non-gating (kept, not evaluated): SAMAVARTANA-006

### samavartana::Hiranyakesi Grhyasutra::single::root — UNRESOLVED

- BLOCKED SAMAVARTANA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Hiranyakesi Grhyasutra 1.3.9.3

### samavartana::Muhurta Chintamani::single::root — UNRESOLVED
Variant groups: C03_SAMAVARTANA (CROSS_SOURCE)

- BLOCKED SAMAVARTANA-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 5.60

### samavartana::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED SAMAVARTANA-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Ganapati 14.116

### samavartana::Nirnayasindhu::single::root — UNRESOLVED
Variant groups: C03_SAMAVARTANA (CROSS_SOURCE)

- BLOCKED SAMAVARTANA-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Nirnayasindhu III purvardha, Samavartana, Sureshvara
- BLOCKED SAMAVARTANA-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Nirnayasindhu III purvardha, Samavartana, Sureshvara
- BLOCKED SAMAVARTANA-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Nirnayasindhu III purvardha, Samavartana, Sureshvara
- BLOCKED SAMAVARTANA-002-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Nirnayasindhu III purvardha, Samavartana, Sureshvara
- BLOCKED SAMAVARTANA-003-P3C01 NON_EXECUTABLE/AMBIGUOUS_TERM factor=hora — cite: Nirnayasindhu III purvardha, Vasishtha / Sudarshana
- BLOCKED SAMAVARTANA-003-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Nirnayasindhu III purvardha, Vasishtha / Sudarshana

## bhoomi_pujan_shilanyas

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, vara, yoga | STATED: adhika_masa, apavada, lagna_shuddhi, masa, nakshatra, other_doshas, paksha, panchaka, tithi | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### bhoomi_pujan_shilanyas::Agni Purana::single::root — UNRESOLVED

- BLOCKED BHOOMI_PUJAN_SHILANYAS-023 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Agni Purana 121.37
- BLOCKED BHOOMI_PUJAN_SHILANYAS-024 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Agni Purana 121.38
- BLOCKED BHOOMI_PUJAN_SHILANYAS-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=adhika_masa — cite: Agni Purana 121.39–40

### bhoomi_pujan_shilanyas::Bharadvaja Grhyasutra::single::root — UNRESOLVED

- BLOCKED BHOOMI_PUJAN_SHILANYAS-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Bharadvaja Grhyasutra 2.3.1

### bhoomi_pujan_shilanyas::Hiranyakesi Grhyasutra::single::root — UNRESOLVED

- BLOCKED BHOOMI_PUJAN_SHILANYAS-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Hiranyakesi Grhyasutra 1.8.27.1

### bhoomi_pujan_shilanyas::Muhurta Chintamani::single::root — UNRESOLVED

- BLOCKED BHOOMI_PUJAN_SHILANYAS-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 12.15
- BLOCKED BHOOMI_PUJAN_SHILANYAS-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 12.18
- BLOCKED BHOOMI_PUJAN_SHILANYAS-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 12.15–17
- BLOCKED BHOOMI_PUJAN_SHILANYAS-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: MC 12.13–14,19

### bhoomi_pujan_shilanyas::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED

- BLOCKED BHOOMI_PUJAN_SHILANYAS-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 4.27

### bhoomi_pujan_shilanyas::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- BLOCKED BHOOMI_PUJAN_SHILANYAS-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=panchaka — cite: Raman MuhurthaIII printed21/PDF26
- BLOCKED BHOOMI_PUJAN_SHILANYAS-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=panchaka — cite: Raman MuhurthaIII printed21/PDF26

### bhoomi_pujan_shilanyas::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — UNRESOLVED

- BLOCKED BHOOMI_PUJAN_SHILANYAS-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.558–559
- BLOCKED BHOOMI_PUJAN_SHILANYAS-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.577–578

### bhoomi_pujan_shilanyas::Narada Samhita (Jyotisha)::single::root — UNRESOLVED

- BLOCKED BHOOMI_PUJAN_SHILANYAS-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 6.14
- BLOCKED BHOOMI_PUJAN_SHILANYAS-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Narada Samhita (Jyotisha) 31.24; printed195/PDF205
- BLOCKED BHOOMI_PUJAN_SHILANYAS-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Narada Samhita (Jyotisha) 31.42; printed199/PDF209
- BLOCKED BHOOMI_PUJAN_SHILANYAS-015 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Narada Samhita (Jyotisha) 31.44; printed199/PDF209
- Non-gating (kept, not evaluated): BHOOMI_PUJAN_SHILANYAS-014, BHOOMI_PUJAN_SHILANYAS-016

### bhoomi_pujan_shilanyas::Nirnayasindhu::single::root — UNRESOLVED

- BLOCKED BHOOMI_PUJAN_SHILANYAS-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Nirnayasindhu III purvardha, Grharambha, named quotations
- BLOCKED BHOOMI_PUJAN_SHILANYAS-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Nirnayasindhu III purvardha, Kaladarsha / Karanatantra

### bhoomi_pujan_shilanyas::Paraskara Grhyasutra (with Parisista)::single::root — UNRESOLVED

- BLOCKED BHOOMI_PUJAN_SHILANYAS-019 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Paraskara Grhyasutra (with Parisista) 3.4.2

### bhoomi_pujan_shilanyas::Apastamba Grhyasutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): BHOOMI_PUJAN_SHILANYAS-007

### bhoomi_pujan_shilanyas::Gobhila Grhyasutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): BHOOMI_PUJAN_SHILANYAS-020

## vastu_shanti

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, masa, other_doshas, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: apavada, lagna_shuddhi, nakshatra, paksha | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### vastu_shanti::Jaiminiya Grhyasutra::single::root — UNRESOLVED

- BLOCKED VASTU_SHANTI-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Jaiminiya Grhyasutra JaimGS_2.6

### vastu_shanti::Muhurta Chintamani::single::root — UNRESOLVED

- BLOCKED VASTU_SHANTI-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 13.3
- BLOCKED VASTU_SHANTI-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 13.3
- BLOCKED VASTU_SHANTI-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 13.3

### vastu_shanti::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED VASTU_SHANTI-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 22.26–27
- Non-gating (kept, not evaluated): VASTU_SHANTI-006

### vastu_shanti::Nirnayasindhu::single::root — UNRESOLVED

- BLOCKED VASTU_SHANTI-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Nirnayasindhu III purvardha, Matsya quote

### vastu_shanti::Apastamba Grhyasutra::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): VASTU_SHANTI-004

### vastu_shanti::Kamika Agama, Purva::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): VASTU_SHANTI-007

## property_purchase

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: lagna, lagna_shuddhi, nakshatra, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### property_purchase::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED
Variant groups: P3-C10 (CROSS_SOURCE)

- BLOCKED PROPERTY_PURCHASE-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Muhurta Ganapati 11.120
- BLOCKED PROPERTY_PURCHASE-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Muhurta Ganapati 11.120
- BLOCKED PROPERTY_PURCHASE-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 11.121

### property_purchase::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Variant groups: C11_TUESDAY_LAND (CROSS_SOURCE)
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- BLOCKED PROPERTY_PURCHASE-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-003-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-003-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-004-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-004-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-004-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-004-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-004-C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- BLOCKED PROPERTY_PURCHASE-004-C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, XII p.137
- Non-resolving evidence (never resolves): PROPERTY_PURCHASE-006

### property_purchase::Kalaprakasika::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): PROPERTY_PURCHASE-005, PROPERTY_PURCHASE-001-P3C01, PROPERTY_PURCHASE-001-P3C02

## vehicle_purchase

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, other_doshas, paksha, panchaka, procedure, regional, ritu, ritual_direction, ritual_location, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: nakshatra, pitru_paksha, scope | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### vehicle_purchase::Bharadvaja Grhyasutra::single::root — UNRESOLVED

- BLOCKED VEHICLE_PURCHASE-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Bharadvaja Grhyasutra 2.29.1

### vehicle_purchase::Drik::single::root — UNRESOLVED
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- BLOCKED VEHICLE_PURCHASE-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Drik vehicle purchase notes
- BLOCKED VEHICLE_PURCHASE-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — cite: Drik vehicle purchase notes
- BLOCKED VEHICLE_PURCHASE-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=pitru_paksha — cite: Drik 2026 vehicle calendar

## gold_jewellery_purchase

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, nakshatra, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: other_doshas | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### gold_jewellery_purchase::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- BLOCKED GOLD_JEWELLERY_PURCHASE-001-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Raman, Muhurtha, 1948 first-edition witness, X p.110–111
- BLOCKED GOLD_JEWELLERY_PURCHASE-001-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Raman, Muhurtha, 1948 first-edition witness, X p.110–111

### gold_jewellery_purchase::Muhurta Chintamani::single::root — NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED


## business_shop_opening

- Inputs used by executable checks: lagna.sign, tithi.ordinal, vara
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: lagna, lagna_shuddhi, nakshatra, other_doshas, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### business_shop_opening::Muhurta Chintamani::single::root — PARTIAL

- P5 BUSINESS_SHOP_OPENING-001-P3C02 EXECUTABLE: IF tithi.ordinal ∈ {4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.17
- P5 BUSINESS_SHOP_OPENING-001-P3C03 EXECUTABLE: IF vara ∈ {Tuesday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.17
- P5 BUSINESS_SHOP_OPENING-001-P3C04 EXECUTABLE: IF lagna.sign ∈ {Aquarius} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.17
- P8 BUSINESS_SHOP_OPENING-001-P3C01 PARTIAL: IF (nakshatra.name ∈ {Anuradha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.17
- BLOCKED BUSINESS_SHOP_OPENING-001-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 2.17
- BLOCKED BUSINESS_SHOP_OPENING-001-P3C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 2.17
- BLOCKED BUSINESS_SHOP_OPENING-001-P3C07 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 2.17

### business_shop_opening::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- BLOCKED BUSINESS_SHOP_OPENING-002-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Raman, Muhurtha, 1948 first-edition witness, X p.112
- BLOCKED BUSINESS_SHOP_OPENING-002-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Raman, Muhurtha, 1948 first-edition witness, X p.112
- BLOCKED BUSINESS_SHOP_OPENING-002-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Raman, Muhurtha, 1948 first-edition witness, X p.112
- BLOCKED BUSINESS_SHOP_OPENING-002-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Raman, Muhurtha, 1948 first-edition witness, X p.112
- BLOCKED BUSINESS_SHOP_OPENING-002-C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, X p.112
- BLOCKED BUSINESS_SHOP_OPENING-002-C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, X p.112
- BLOCKED BUSINESS_SHOP_OPENING-002-C07 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, X p.112
- BLOCKED BUSINESS_SHOP_OPENING-002-C08 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Raman, Muhurtha, 1948 first-edition witness, X p.112

### business_shop_opening::Muhurta Ganapati::1910_claimed_typed::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): BUSINESS_SHOP_OPENING-003

## new_job

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, paksha, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, yoga | STATED: lagna, lagna_shuddhi, nakshatra, other_doshas, panchaka, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### new_job::Muhurta Chintamani::single::root — UNRESOLVED

- P8 NEW_JOB-001 PARTIAL: IF (nakshatra.name ∈ {Anuradha} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.26
- BLOCKED NEW_JOB-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: MC 2.26
- BLOCKED NEW_JOB-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: MC 2.26
- BLOCKED NEW_JOB-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 2.26
- BLOCKED NEW_JOB-002-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: MC 2.26

### new_job::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED NEW_JOB-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 11.70
- BLOCKED NEW_JOB-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Muhurta Ganapati 11.70

### new_job::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- BLOCKED NEW_JOB-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=panchaka — cite: Raman MuhurthaIII printed21/PDF26

## contracts

- Inputs used by executable checks: karana.name, nakshatra.name, scope.stage, tithi.ordinal
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, lagna, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: karana, lagna_shuddhi, nakshatra, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### contracts::Muhurta Chintamani::single::root — PARTIAL
Stages: sandhana_friendship_alliance

- P8 CONTRACTS-003 EXECUTABLE: IF nakshatra.name ∈ {Pushya, Anuradha, PurvaPhalguni} THEN RECOMMEND — applies when scope.stage ∈ {sandhana_friendship_alliance} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162
- P8 CONTRACTS-004 EXECUTABLE: IF tithi.ordinal ∈ {8, 12} THEN RECOMMEND — applies when scope.stage ∈ {sandhana_friendship_alliance} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162
- P8 CONTRACTS-005 EXECUTABLE: IF karana.name ∈ {Taitila} THEN RECOMMEND — applies when scope.stage ∈ {sandhana_friendship_alliance} — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162
- BLOCKED CONTRACTS-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162
- BLOCKED CONTRACTS-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162
- Non-gating (kept, not evaluated): CONTRACTS-021

### contracts::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED

- BLOCKED CONTRACTS-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 4.34

### contracts::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED CONTRACTS-023 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 11.95
- BLOCKED CONTRACTS-024 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=karana — cite: Muhurta Ganapati 11.95
- BLOCKED CONTRACTS-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Muhurta Ganapati 11.95
- BLOCKED CONTRACTS-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Muhurta Ganapati 11.95

### contracts::Narada Samhita (Jyotisha)::single::root — UNRESOLVED

- BLOCKED CONTRACTS-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 6.8

### contracts::Brhat Samhita (Varahamihira)::single::root — NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED


### contracts::Editorial disambiguation based on MC::single::root — NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED


### contracts::Muhurtha (B.V.Raman)::single::root — NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED
Modern/documentary profile (flag include_modern_and_documentary_profiles).


### contracts::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): CONTRACTS-020

### contracts::Yajnavalkya Smrti::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): CONTRACTS-012, CONTRACTS-013, CONTRACTS-014, CONTRACTS-015, CONTRACTS-016

## surgery_medical

- Inputs used by executable checks: lagna.sign, nakshatra.name, tithi.ordinal
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: chandra_bala, lagna, lagna_shuddhi, nakshatra, other_doshas, paksha, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### surgery_medical::Kalaprakasika::single::root — PARTIAL

- P8 SURGERY_MEDICAL-001-P3C04 EXECUTABLE: IF nakshatra.name ∈ {Ardra, Jyeshtha, Ashlesha, Mula} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.162
- P8 SURGERY_MEDICAL-001-P3C05 EXECUTABLE: IF tithi.ordinal ∈ {4, 9, 14} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.162
- P8 SURGERY_MEDICAL-001-P3C06 EXECUTABLE: IF lagna.sign ∈ {Aries, Cancer, Virgo, Taurus} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.162
- BLOCKED SURGERY_MEDICAL-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.162
- BLOCKED SURGERY_MEDICAL-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.162
- BLOCKED SURGERY_MEDICAL-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.162

### surgery_medical::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED SURGERY_MEDICAL-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 11.164
- BLOCKED SURGERY_MEDICAL-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Muhurta Ganapati 11.165 bloodletting
- BLOCKED SURGERY_MEDICAL-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Muhurta Ganapati 11.165 purging/vomiting

### surgery_medical::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- BLOCKED SURGERY_MEDICAL-002-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Raman, Muhurtha, 1948 first-edition witness, XV p.167
- BLOCKED SURGERY_MEDICAL-002-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Raman, Muhurtha, 1948 first-edition witness, XV p.167
- BLOCKED SURGERY_MEDICAL-002-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Raman, Muhurtha, 1948 first-edition witness, XV p.167
- BLOCKED SURGERY_MEDICAL-002-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Raman, Muhurtha, 1948 first-edition witness, XV p.167
- BLOCKED SURGERY_MEDICAL-003-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, XV pp.167–168
- BLOCKED SURGERY_MEDICAL-003-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Raman, Muhurtha, 1948 first-edition witness, XV pp.167–168
- BLOCKED SURGERY_MEDICAL-003-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, XV pp.167–168
- BLOCKED SURGERY_MEDICAL-003-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Raman, Muhurtha, 1948 first-edition witness, XV pp.167–168
- BLOCKED SURGERY_MEDICAL-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Raman Muhurtha first-edition1948, printed167/PDF155
- BLOCKED SURGERY_MEDICAL-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Raman Muhurtha first-edition1948, printed167/PDF155
- BLOCKED SURGERY_MEDICAL-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Raman Muhurtha first-edition1948, printed167/PDF155

## starting_medicine

- Inputs used by executable checks: lagna.sign, nakshatra.name, vara
- Complete profiles: starting_medicine::Nirnayasindhu::single::root
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, time_of_day, tithi, yoga | STATED: lagna, lagna_shuddhi, nakshatra, tara_bala, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### starting_medicine::Nirnayasindhu::single::root — COMPLETE

- P8 STARTING_MEDICINE-002-P3C01 EXECUTABLE: IF nakshatra.name ∈ {Mula, Anuradha, Mrigashira, Pushya, Punarvasu, Revati, Ashvini, Shravana, Jyeshtha, Hasta, Chitra, Swati} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Nirnayasindhu III purvardha, Bheshaja, Candeshvara
- P8 STARTING_MEDICINE-002-P3C02 EXECUTABLE: IF vara ∈ {Thursday, Friday, Monday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Nirnayasindhu III purvardha, Bheshaja, Candeshvara

### starting_medicine::Muhurta Chintamani::single::root — PARTIAL

- P8 STARTING_MEDICINE-001-P3C01 PARTIAL: IF (nakshatra.name ∈ {Mula, Mrigashira, Revati, Chitra, Anuradha, Swati, Punarvasu, Shravana, Dhanishtha, Shatabhisha} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.15
- P8 STARTING_MEDICINE-001-P3C02 EXECUTABLE: IF lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.15
- BLOCKED STARTING_MEDICINE-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: MC 2.15
- BLOCKED STARTING_MEDICINE-001-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 2.15
- BLOCKED STARTING_MEDICINE-001-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: MC 2.15

### starting_medicine::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL

- P8 STARTING_MEDICINE-006 EXECUTABLE: IF lagna.sign ∈ {Gemini, Virgo, Sagittarius, Pisces} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 11.160
- P8 STARTING_MEDICINE-007 EXECUTABLE: IF vara ∈ {Wednesday, Monday, Friday, Thursday, Sunday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 11.160
- BLOCKED STARTING_MEDICINE-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Muhurta Ganapati 11.159
- BLOCKED STARTING_MEDICINE-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Muhurta Ganapati 11.160

### starting_medicine::Kalaprakasika::single::root — UNRESOLVED

- BLOCKED STARTING_MEDICINE-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI pp.160–162

### starting_medicine::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED

- BLOCKED STARTING_MEDICINE-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 4.31

### starting_medicine::Narada Samhita (Jyotisha)::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): STARTING_MEDICINE-009

## sowing

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, yoga | STATED: nakshatra, other_doshas, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### sowing::Muhurta Chintamani::single::root — UNRESOLVED

- BLOCKED SOWING-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 2.28–29
- BLOCKED SOWING-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: MC 2.28–29
- BLOCKED SOWING-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: MC 2.29

### sowing::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED

- BLOCKED SOWING-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 4.36

### sowing::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED SOWING-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 11.132–133
- BLOCKED SOWING-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Muhurta Ganapati 11.133–134

### sowing::Narada Samhita (Jyotisha)::single::root — UNRESOLVED

- BLOCKED SOWING-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 6.42

### sowing::Brhat Samhita (Varahamihira)::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): SOWING-003

### sowing::Nirnayasindhu::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): SOWING-004-P3C01, SOWING-004-P3C02, SOWING-004-P3C03

## harvest

- Inputs used by executable checks: lagna.sign, tithi.ordinal, vara
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: lagna, nakshatra, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### harvest::Muhurta Chintamani::single::root — PARTIAL

- P5 HARVEST-001-P3C03 EXECUTABLE: IF vara ∈ {Saturday, Tuesday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.31
- P5 HARVEST-001-P3C04 EXECUTABLE: IF tithi.ordinal ∈ {4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.31
- P8 HARVEST-001-P3C02 EXECUTABLE: IF lagna.sign ∈ {Taurus, Leo, Scorpio, Aquarius} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.31
- BLOCKED HARVEST-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 2.31
- BLOCKED HARVEST-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: MC 2.31–33

### harvest::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED HARVEST-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Muhurta Ganapati 11.139
- BLOCKED HARVEST-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Muhurta Ganapati 11.139

### harvest::Nirnayasindhu::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): HARVEST-003-P3C01, HARVEST-003-P3C02, HARVEST-003-P3C03

## well_digging

- Inputs used by executable checks: lagna.sign, nakshatra.name, vara
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: chandra_bala, lagna, lagna_shuddhi, nakshatra, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### well_digging::Nirnayasindhu::single::root — PARTIAL

- P8 WELL_DIGGING-003-P3C01 EXECUTABLE: IF nakshatra.name ∈ {Hasta, Shatabhisha, Revati, Shravana, Magha, Anuradha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini, Pushya} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Nirnayasindhu III purvardha, Kshudrakala, Varaha
- P8 WELL_DIGGING-003-P3C03 EXECUTABLE: IF vara ∈ {Monday, Wednesday, Thursday, Friday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Nirnayasindhu III purvardha, Kshudrakala, Varaha
- P8 WELL_DIGGING-003-P3C05 EXECUTABLE: IF lagna.sign ∈ {Taurus, Capricorn, Cancer, Aquarius, Pisces} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Nirnayasindhu III purvardha, Kshudrakala, Varaha
- BLOCKED WELL_DIGGING-003-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Nirnayasindhu III purvardha, Kshudrakala, Varaha
- BLOCKED WELL_DIGGING-003-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Nirnayasindhu III purvardha, Kshudrakala, Varaha
- BLOCKED WELL_DIGGING-003-P3C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Nirnayasindhu III purvardha, Kshudrakala, Varaha
- Non-resolving evidence (never resolves): WELL_DIGGING-004

### well_digging::Muhurta Chintamani::single::root — UNRESOLVED

- BLOCKED WELL_DIGGING-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 2.25
- BLOCKED WELL_DIGGING-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 2.25
- BLOCKED WELL_DIGGING-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 2.25
- BLOCKED WELL_DIGGING-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 2.25
- BLOCKED WELL_DIGGING-002-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: MC 2.25

### well_digging::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED

- BLOCKED WELL_DIGGING-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 4.34

### well_digging::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED WELL_DIGGING-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 11.106–107

### well_digging::Narada Samhita (Jyotisha)::single::root — UNRESOLVED

- BLOCKED WELL_DIGGING-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 6.4; printed68/PDF78

## idol_pratishtha

- Inputs used by executable checks: ayana, masa.name, paksha
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, karana, other_doshas, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, time_of_day, yoga | STATED: apavada, ayana, chandra_bala, guru_shukra_asta, lagna, lagna_shuddhi, masa, nakshatra, paksha, tara_bala, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### idol_pratishtha::Matsya Purana::single::root — PARTIAL
Variant groups: P3-C08 (CROSS_SOURCE)

- P8 IDOL_PRATISHTHA-015 EXECUTABLE: IF paksha ∈ {Shukla} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Matsya Purana 264.4
- BLOCKED IDOL_PRATISHTHA-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Matsya Purana 264.3
- BLOCKED IDOL_PRATISHTHA-016 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — cite: Matsya Purana 264.4
- BLOCKED IDOL_PRATISHTHA-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Matsya Purana 264.4–5
- BLOCKED IDOL_PRATISHTHA-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Matsya Purana 264.8
- Non-gating (kept, not evaluated): IDOL_PRATISHTHA-019, IDOL_PRATISHTHA-020

### idol_pratishtha::Muhurta Chintamani::single::root — PARTIAL
Variant groups: C13_INSTALLATION_AYANA (CROSS_SOURCE)

- P8 IDOL_PRATISHTHA-001-P3C01 EXECUTABLE: IF ayana ∈ {Uttarayana} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.61
- P8 IDOL_PRATISHTHA-001-P3C03 EXECUTABLE: IF paksha ∈ {Shukla} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.61
- BLOCKED IDOL_PRATISHTHA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: MC 2.61
- BLOCKED IDOL_PRATISHTHA-001-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 2.61
- BLOCKED IDOL_PRATISHTHA-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: MC 2.62–63
- Non-resolving evidence (never resolves): IDOL_PRATISHTHA-002-P3C01, IDOL_PRATISHTHA-002-P3C02, IDOL_PRATISHTHA-002-P3C03, IDOL_PRATISHTHA-002-P3C04

### idol_pratishtha::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL
Variant groups: P3-C08 (CROSS_SOURCE)

- P8 IDOL_PRATISHTHA-011 EXECUTABLE: IF paksha ∈ {Shukla} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 23.2
- BLOCKED IDOL_PRATISHTHA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — cite: Muhurta Ganapati 23.1
- BLOCKED IDOL_PRATISHTHA-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurta Ganapati 23.1
- BLOCKED IDOL_PRATISHTHA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurta Ganapati 23.2
- BLOCKED IDOL_PRATISHTHA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Ganapati 23.12
- BLOCKED IDOL_PRATISHTHA-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Muhurta Ganapati 23.10

### idol_pratishtha::Nirnayasindhu::single::root — PARTIAL
Variant groups: C12_CHAITRA_INSTALLATION (IN_SOURCE), C13_INSTALLATION_AYANA (CROSS_SOURCE)

- P5 IDOL_PRATISHTHA-004-P3C02 EXECUTABLE: IF masa.name ∈ {Chaitra} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Nirnayasindhu III purvardha, Murtipratishtha, Matsya/Narada/Hemadri
- P8 IDOL_PRATISHTHA-004-P3C01 EXECUTABLE: IF masa.name ∈ {Chaitra, Phalguna, Jyeshtha, Vaishakha, Magha} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Nirnayasindhu III purvardha, Murtipratishtha, Matsya/Narada/Hemadri
- BLOCKED IDOL_PRATISHTHA-004-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Nirnayasindhu III purvardha, Murtipratishtha, Matsya/Narada/Hemadri
- BLOCKED IDOL_PRATISHTHA-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Nirnayasindhu III purvardha, Vaikhanasa via Madhaviya
- BLOCKED IDOL_PRATISHTHA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Nirnayasindhu III purvardha, Matsya quoted

### idol_pratishtha::Agni Purana::single::root — UNRESOLVED

- BLOCKED IDOL_PRATISHTHA-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Agni Purana 95.1
- BLOCKED IDOL_PRATISHTHA-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Agni Purana 95.2
- BLOCKED IDOL_PRATISHTHA-023 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Agni Purana 95.2
- BLOCKED IDOL_PRATISHTHA-024 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Agni Purana 95.3
- BLOCKED IDOL_PRATISHTHA-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Agni Purana 95.3
- BLOCKED IDOL_PRATISHTHA-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Agni Purana 95.5
- BLOCKED IDOL_PRATISHTHA-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Agni Purana 95.15
- BLOCKED IDOL_PRATISHTHA-028 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Agni Purana 95.15
- Non-gating (kept, not evaluated): IDOL_PRATISHTHA-029, IDOL_PRATISHTHA-030

### idol_pratishtha::Kamika Agama, Purva::single::root — UNRESOLVED

- BLOCKED IDOL_PRATISHTHA-033 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Kamika Agama, Purva 68/70.8
- BLOCKED IDOL_PRATISHTHA-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Kamika Agama, Purva 68/70.32
- BLOCKED IDOL_PRATISHTHA-039 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Kamika Agama, Purva 68/70.102–103
- Non-gating (kept, not evaluated): IDOL_PRATISHTHA-031, IDOL_PRATISHTHA-032, IDOL_PRATISHTHA-034, IDOL_PRATISHTHA-035, IDOL_PRATISHTHA-037, IDOL_PRATISHTHA-038

### idol_pratishtha::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED

- BLOCKED IDOL_PRATISHTHA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 4.37

### idol_pratishtha::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — UNRESOLVED

- BLOCKED IDOL_PRATISHTHA-055 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.524–525

### idol_pratishtha::Narada Samhita (Jyotisha)::single::root — UNRESOLVED
Variant groups: P3-C08 (CROSS_SOURCE)

- BLOCKED IDOL_PRATISHTHA-040 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 6.9
- BLOCKED IDOL_PRATISHTHA-041 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — cite: Narada Samhita (Jyotisha) 30.1; printed185/PDF195
- BLOCKED IDOL_PRATISHTHA-042 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Narada Samhita (Jyotisha) 30.1; printed185/PDF195
- BLOCKED IDOL_PRATISHTHA-043 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Narada Samhita (Jyotisha) 30.2; printed185/PDF195
- BLOCKED IDOL_PRATISHTHA-044 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Narada Samhita (Jyotisha) 30.2; printed185/PDF195
- BLOCKED IDOL_PRATISHTHA-045 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Narada Samhita (Jyotisha) 30.3–4; printed185/PDF195
- BLOCKED IDOL_PRATISHTHA-046 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 30.4–5; printed186/PDF196
- BLOCKED IDOL_PRATISHTHA-047 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Narada Samhita (Jyotisha) 30.5; printed186/PDF196
- BLOCKED IDOL_PRATISHTHA-048 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Narada Samhita (Jyotisha) 30.5; printed186/PDF196
- BLOCKED IDOL_PRATISHTHA-049 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: Narada Samhita (Jyotisha) 30.6; printed186/PDF196
- BLOCKED IDOL_PRATISHTHA-050 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Narada Samhita (Jyotisha) 30.6; printed186/PDF196
- BLOCKED IDOL_PRATISHTHA-051 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Narada Samhita (Jyotisha) 30.7; printed186/PDF196
- BLOCKED IDOL_PRATISHTHA-052 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Narada Samhita (Jyotisha) 30.9; printed187/PDF197
- BLOCKED IDOL_PRATISHTHA-053 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Narada Samhita (Jyotisha) 30.8–9; printed186/PDF196
- BLOCKED IDOL_PRATISHTHA-054 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Narada Samhita (Jyotisha) 30.10; printed187/PDF197

## yajna_havan

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, masa, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, vara, yoga | STATED: apavada, ayana, lagna_shuddhi, nakshatra, other_doshas, time_of_day, tithi | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### yajna_havan::Asvalayana Grhyasutra::single::root — UNRESOLVED

- BLOCKED YAJNA_HAVAN-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Asvalayana Grhyasutra1.2.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020

### yajna_havan::Muhurta Chintamani::single::root — UNRESOLVED

- BLOCKED YAJNA_HAVAN-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: MC 2.35–36
- BLOCKED YAJNA_HAVAN-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: MC 2.35–36
- BLOCKED YAJNA_HAVAN-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 2.34–36
- BLOCKED YAJNA_HAVAN-003-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=ayana — cite: MC 9.1–3
- BLOCKED YAJNA_HAVAN-003-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 9.1–3
- BLOCKED YAJNA_HAVAN-003-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: MC 9.1–3
- BLOCKED YAJNA_HAVAN-003-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 9.1–3

### yajna_havan::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED YAJNA_HAVAN-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Muhurta Ganapati 11.152
- BLOCKED YAJNA_HAVAN-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Muhurta Ganapati 11.153

### yajna_havan::Nirnayasindhu::single::root — UNRESOLVED

- BLOCKED YAJNA_HAVAN-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Nirnayasindhu III purvardha, Kriyasara

### yajna_havan::Agni Purana::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): YAJNA_HAVAN-009, YAJNA_HAVAN-010

### yajna_havan::Kamika Agama, Purva::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): YAJNA_HAVAN-011

### yajna_havan::Muhurtha (B.V.Raman)::single::root — NO_RESOLVING_EVIDENCE
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- Non-resolving evidence (never resolves): YAJNA_HAVAN-006

## diksha

- Inputs used by executable checks: vara
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, event_relative_day, ganda_moola, guru_shukra_asta, karana, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, sequence, time_of_day, yoga | STATED: apavada, eclipses, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, scope, tara_bala, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### diksha::Kalaprakasika::single::root — PARTIAL
Variant groups: C10_MAGHA_DIKSHA (IN_SOURCE)

- P5 DIKSHA-003-P3C02 EXECUTABLE: IF vara ∈ {Tuesday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64
- BLOCKED DIKSHA-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–62
- BLOCKED DIKSHA-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–62
- BLOCKED DIKSHA-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–62
- BLOCKED DIKSHA-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–62
- BLOCKED DIKSHA-003-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64
- BLOCKED DIKSHA-003-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64
- BLOCKED DIKSHA-003-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64
- BLOCKED DIKSHA-003-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64
- BLOCKED DIKSHA-003-P3C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64
- BLOCKED DIKSHA-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Kalaprakasika X printed61 / PDF91
- BLOCKED DIKSHA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Kalaprakasika X printed62/PDF92

### diksha::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED DIKSHA-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 11.154
- BLOCKED DIKSHA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — cite: Muhurta Ganapati 11.154

## loans

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day | STATED: lagna, lagna_shuddhi, nakshatra, other_doshas, tithi, vara, yoga | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### loans::Muhurta Chintamani::single::root — UNRESOLVED

- BLOCKED LOANS-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 2.27
- BLOCKED LOANS-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: MC 2.27
- BLOCKED LOANS-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 2.27
- BLOCKED LOANS-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: MC 2.27
- BLOCKED LOANS-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: MC 2.27
- BLOCKED LOANS-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — cite: MC 2.27
- BLOCKED LOANS-002-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 2.27
- BLOCKED LOANS-002-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: MC 2.27

### loans::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED LOANS-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 11.125
- BLOCKED LOANS-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Muhurta Ganapati 11.126
- BLOCKED LOANS-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — cite: Muhurta Ganapati 11.126
- BLOCKED LOANS-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 11.126
- BLOCKED LOANS-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Muhurta Ganapati 11.126
- BLOCKED LOANS-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Muhurta Ganapati 11.127

### loans::Muhurta Martanda (Narayana)::single::root — UNRESOLVED

- BLOCKED LOANS-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Muhurta Martanda, commentary to miscellaneous v14, printed128/PDF132

### loans::Muhurta Martanda miscellaneous v14 commentary::single::root — UNRESOLVED

- BLOCKED LOANS-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Muhurta Martanda miscellaneous v14 commentary, printed128/PDF132

### loans::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- BLOCKED LOANS-003-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Raman, Muhurtha, 1948 first-edition witness, X p.111
- BLOCKED LOANS-003-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Raman, Muhurtha, 1948 first-edition witness, X p.111
- BLOCKED LOANS-004-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Raman, Muhurtha, 1948 first-edition witness, X p.111
- BLOCKED LOANS-004-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Raman, Muhurtha, 1948 first-edition witness, X p.111
- BLOCKED LOANS-004-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Raman, Muhurtha, 1948 first-edition witness, X p.111

## legal_matters

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, yoga | STATED: apavada, lagna, lagna_shuddhi, nakshatra, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### legal_matters::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- BLOCKED LEGAL_MATTERS-001-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Raman, Muhurtha, 1948 first-edition witness, XVII p.176
- BLOCKED LEGAL_MATTERS-001-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Raman, Muhurtha, 1948 first-edition witness, XVII p.176
- BLOCKED LEGAL_MATTERS-002-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, XVII p.176
- BLOCKED LEGAL_MATTERS-002-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, XVII p.176
- BLOCKED LEGAL_MATTERS-002-C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman, Muhurtha, 1948 first-edition witness, XVII p.176
- BLOCKED LEGAL_MATTERS-002-C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Raman, Muhurtha, 1948 first-edition witness, XVII p.176
- BLOCKED LEGAL_MATTERS-002-C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Raman, Muhurtha, 1948 first-edition witness, XVII p.176

### legal_matters::Narada Samhita (Jyotisha)::single::root — UNRESOLVED

- BLOCKED LEGAL_MATTERS-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 6.11

## cradling

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: event_relative_day, masa, nakshatra, other_doshas, scope | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### cradling::Muhurta Chintamani::single::root — UNRESOLVED

- BLOCKED CRADLING-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 5.14–15
- BLOCKED CRADLING-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 5.14–15
- BLOCKED CRADLING-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — cite: MC 5.14–15

### cradling::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED CRADLING-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Muhurta Ganapati 14.52
- BLOCKED CRADLING-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Muhurta Ganapati 14.53

## upaveshana

- Inputs used by executable checks: tithi.ordinal
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, vara, yoga | STATED: lagna_shuddhi, masa, nakshatra, tithi | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### upaveshana::Muhurta Chintamani::single::root — PARTIAL

- P5 UPAVESHANA-001-P3C04 EXECUTABLE: IF tithi.ordinal ∈ {4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.21
- P8 UPAVESHANA-001-P3C05 PARTIAL: IF (nakshatra.name ∈ {Mrigashira, Jyeshtha, Anuradha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 5.21
- BLOCKED UPAVESHANA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 5.21
- BLOCKED UPAVESHANA-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 5.21
- Non-gating (kept, not evaluated): UPAVESHANA-001-P3C02

### upaveshana::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED UPAVESHANA-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurta Ganapati 14.58
- BLOCKED UPAVESHANA-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Muhurta Ganapati 14.59
- Non-gating (kept, not evaluated): UPAVESHANA-004

## tree_planting

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: nakshatra | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### tree_planting::Muhurta Chintamani::single::root — UNRESOLVED

- P8 TREE_PLANTING-001 PARTIAL: IF (nakshatra.name ∈ {Vishakha, Mula, Shatabhisha, Mrigashira, Revati, Chitra, Anuradha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.13

### tree_planting::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED

- BLOCKED TREE_PLANTING-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 4.34

### tree_planting::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED TREE_PLANTING-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 11.108

### tree_planting::Nirnayasindhu::single::root — UNRESOLVED

- BLOCKED TREE_PLANTING-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Nirnayasindhu III purvardha, Vrksaropana

## ploughing

- Inputs used by executable checks: tithi.ordinal, vara
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: chandra_bala, lagna, lagna_shuddhi, nakshatra, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### ploughing::Muhurta Chintamani::single::root — PARTIAL

- P5 PLOUGHING-001-P3C02 EXECUTABLE: IF vara ∈ {Sunday, Saturday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.28
- P5 PLOUGHING-002-P3C02 EXECUTABLE: IF tithi.ordinal ∈ {6, 4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.28
- P8 PLOUGHING-001-P3C01 PARTIAL: IF (nakshatra.name ∈ {Mula, Vishakha, Magha, Swati, Punarvasu, Shravana, Dhanishtha, Shatabhisha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini, Mrigashira, Revati, Chitra, Anuradha} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.28
- BLOCKED PLOUGHING-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 2.28
- BLOCKED PLOUGHING-001-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=chandra_bala — cite: MC 2.28
- BLOCKED PLOUGHING-001-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 2.28
- BLOCKED PLOUGHING-002-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: MC 2.28

### ploughing::Asvalayana Grhyasutra::single::root — UNRESOLVED

- BLOCKED PLOUGHING-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Asvalayana Grhyasutra AsvGS_2.10.3

### ploughing::Kausitaki Grhyasutra::single::root — UNRESOLVED

- BLOCKED PLOUGHING-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Kausitaki Grhyasutra 3.13.1

### ploughing::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED PLOUGHING-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 11.130

### ploughing::Narada Samhita (Jyotisha)::single::root — UNRESOLVED

- BLOCKED PLOUGHING-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 6.39
- BLOCKED PLOUGHING-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Narada Samhita (Jyotisha) 6.39

### ploughing::Paraskara Grhyasutra (with Parisista)::single::root — UNRESOLVED

- BLOCKED PLOUGHING-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Paraskara Grhyasutra (with Parisista) 2.13.1

## grain_storage

- Inputs used by executable checks: lagna.sign, nakshatra.name, vara
- Complete profiles: grain_storage::Nirnayasindhu::single::root
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, sequence, tara_bala, time_of_day, tithi, yoga | STATED: lagna, nakshatra, scope, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### grain_storage::Nirnayasindhu::single::root — COMPLETE

- P8 GRAIN_STORAGE-002-P3C01 EXECUTABLE: IF nakshatra.name ∈ {Hasta, Chitra, Punarvasu, Swati, Revati, Shravana, Dhanishtha, Shatabhisha} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Nirnayasindhu III purvardha, Candeshvara
- P8 GRAIN_STORAGE-002-P3C02 EXECUTABLE: IF vara ∈ {Thursday, Wednesday, Friday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Nirnayasindhu III purvardha, Candeshvara
- P8 GRAIN_STORAGE-002-P3C03 EXECUTABLE: IF lagna.sign ∈ {Taurus, Leo, Scorpio, Aquarius} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Nirnayasindhu III purvardha, Candeshvara

### grain_storage::Muhurta Chintamani::single::root — PARTIAL

- P5 GRAIN_STORAGE-001-P3C02 EXECUTABLE: IF lagna.sign ∈ {Cancer, Aries, Libra} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.33
- BLOCKED GRAIN_STORAGE-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 2.33
- BLOCKED GRAIN_STORAGE-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=scope — cite: MC 2.33

### grain_storage::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED GRAIN_STORAGE-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 11.145
- BLOCKED GRAIN_STORAGE-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Muhurta Ganapati 11.146

## new_grain_eating

- Inputs used by executable checks: masa.name, nakshatra.name, tithi.ordinal, vara
- Complete profiles: new_grain_eating::Muhurta Ganapati::1910_claimed_typed::root
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna_shuddhi, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: lagna, masa, nakshatra, tithi, vara | TEXT_TIED_RETAINED: varjyam | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, yamaganda

### new_grain_eating::Muhurta Ganapati::1910_claimed_typed::root — COMPLETE

- P8 NEW_GRAIN_EATING-003 EXECUTABLE: IF nakshatra.name ∈ {Hasta, Chitra, Anuradha, Revati, Rohini, Shravana, Dhanishtha, Mrigashira, Ashvini, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 11.144

### new_grain_eating::Muhurta Chintamani::single::root — PARTIAL

- P5 NEW_GRAIN_EATING-001-P3C03 EXECUTABLE: IF tithi.ordinal ∈ {1, 6, 11} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.37
- P5 NEW_GRAIN_EATING-001-P3C05 EXECUTABLE: IF masa.name ∈ {Chaitra, Pausha} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.37
- P5 NEW_GRAIN_EATING-001-P3C06 EXECUTABLE: IF vara ∈ {Saturday, Tuesday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.37
- P8 NEW_GRAIN_EATING-001-P3C01 PARTIAL: IF (nakshatra.name ∈ {Swati, Punarvasu, Shravana, Dhanishtha, Shatabhisha, Mrigashira, Revati, Chitra, Anuradha} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.37
- BLOCKED NEW_GRAIN_EATING-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: MC 2.37
- BLOCKED NEW_GRAIN_EATING-001-P3C04 NON_EXECUTABLE/TABLE_NOT_EXTRACTED factor=varjyam — cite: MC 2.37

### new_grain_eating::Apastamba Grhyasutra::single::root — NO_GATING_CONDITION

- Non-gating (kept, not evaluated): NEW_GRAIN_EATING-002

## new_clothes

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: apavada, nakshatra | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### new_clothes::Muhurta Chintamani::single::root — UNRESOLVED

- BLOCKED NEW_CLOTHES-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 2.10
- BLOCKED NEW_CLOTHES-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 2.12

### new_clothes::Narada Samhita (Jyotisha)::single::root — UNRESOLVED

- BLOCKED NEW_CLOTHES-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 6.23; printed72/PDF82

## jewellery_wearing

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: apavada, nakshatra | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### jewellery_wearing::Muhurta Chintamani::single::root — UNRESOLVED

- BLOCKED JEWELLERY_WEARING-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 2.10

### jewellery_wearing::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED

- BLOCKED JEWELLERY_WEARING-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 4.42

### jewellery_wearing::Narada Samhita (Jyotisha)::single::root — UNRESOLVED

- BLOCKED JEWELLERY_WEARING-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 6.15

## jewellery_manufacture

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: nakshatra | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### jewellery_manufacture::Muhurta Chintamani::single::root — UNRESOLVED

- BLOCKED JEWELLERY_MANUFACTURE-001 NON_EXECUTABLE/UNDEFINED_CLASS_IN_SOURCE factor=nakshatra — cite: MC 2.19

## cattle_trade

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, vara, yoga | STATED: nakshatra, other_doshas, tithi | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### cattle_trade::Jyotirnibandha::single::root — UNRESOLVED

- BLOCKED CATTLE_TRADE-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Jyotirnibandha Go-kraya-vikraya-adi section v2, printed228/PDF253; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U
- BLOCKED CATTLE_TRADE-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Jyotirnibandha Go-kraya-vikraya-adi section v2, printed228/PDF253; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U

### cattle_trade::Muhurta Chintamani::single::root — UNRESOLVED

- BLOCKED CATTLE_TRADE-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 2.13–17

### cattle_trade::Muhurta Ganapati::1885_naval_kishore_scan::root — UNRESOLVED

- BLOCKED CATTLE_TRADE-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 4.40

### cattle_trade::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED CATTLE_TRADE-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Muhurta Ganapati 11.116

### cattle_trade::Narada Samhita (Jyotisha)::single::root — UNRESOLVED

- BLOCKED CATTLE_TRADE-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 6.38
- BLOCKED CATTLE_TRADE-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Narada Samhita (Jyotisha) 6.38

## debt_repayment

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, yoga | STATED: apavada, bhadra, lagna, nakshatra, vara | TEXT_TIED_RETAINED: gulika | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### debt_repayment::Kalaprakasika::single::root — UNRESOLVED

- BLOCKED DEBT_REPAYMENT-002-P3C01 NON_EXECUTABLE/DEFINITION_NOT_IN_RECORD factor=gulika — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXII p.165
- BLOCKED DEBT_REPAYMENT-002-P3C02 NON_EXECUTABLE/DEFINITION_NOT_IN_RECORD factor=bhadra — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXII p.165
- BLOCKED DEBT_REPAYMENT-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Kalaprakasika XXXII printed165/PDF195
- BLOCKED DEBT_REPAYMENT-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Kalaprakasika XXXII printed165/PDF195

### debt_repayment::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED DEBT_REPAYMENT-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Ganapati 11.127

### debt_repayment::Muhurta Martanda miscellaneous v14 commentary::single::root — UNRESOLVED

- BLOCKED DEBT_REPAYMENT-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Muhurta Martanda miscellaneous v14 commentary, printed128/PDF132

### debt_repayment::Nirnayasindhu::single::root — UNRESOLVED

- BLOCKED DEBT_REPAYMENT-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Nirnayasindhu III purvardha, Rnamoksha

## shaving

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, vara, yoga | STATED: apavada, nakshatra, tithi | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### shaving::Brhat Samhita (Varahamihira)::single::root — UNRESOLVED

- BLOCKED SHAVING-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: BS97.14

### shaving::Muhurta Chintamani::single::root — UNRESOLVED

- BLOCKED SHAVING-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: MC 5.34–36

### shaving::Narada Samhita (Jyotisha)::single::root — UNRESOLVED

- BLOCKED SHAVING-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 6.23–25; printed72/PDF82

## medicine_preparation

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, time_of_day | STATED: bhadra, karana, lagna, lagna_shuddhi, nakshatra, tara_bala, tithi, vara, yoga | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### medicine_preparation::Kalaprakasika::single::root — UNRESOLVED

- BLOCKED MEDICINE_PREPARATION-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163
- BLOCKED MEDICINE_PREPARATION-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163
- BLOCKED MEDICINE_PREPARATION-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163
- BLOCKED MEDICINE_PREPARATION-001-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163
- BLOCKED MEDICINE_PREPARATION-001-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163
- BLOCKED MEDICINE_PREPARATION-001-P3C06 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=karana — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163
- BLOCKED MEDICINE_PREPARATION-001-P3C07 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=yoga — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163
- BLOCKED MEDICINE_PREPARATION-001-P3C08 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=bhadra — cite: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163

### medicine_preparation::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED MEDICINE_PREPARATION-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Muhurta Ganapati 11.159

### medicine_preparation::Muhurtha (B.V.Raman)::single::root — UNRESOLVED
Variant groups: P2-C04 (IN_SOURCE)
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- BLOCKED MEDICINE_PREPARATION-002-C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Raman, Muhurtha, 1948 first-edition witness, XV p.168
- BLOCKED MEDICINE_PREPARATION-002-C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Raman, Muhurtha, 1948 first-edition witness, XV p.168
- BLOCKED MEDICINE_PREPARATION-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: Raman Muhurtha first-edition1948, printed168/PDF156
- BLOCKED MEDICINE_PREPARATION-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Raman Muhurtha first-edition1948, printed168/PDF156
- BLOCKED MEDICINE_PREPARATION-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Raman Muhurtha first-edition1948, printed168/PDF156

### medicine_preparation::Narada Samhita (Jyotisha)::single::root — UNRESOLVED

- BLOCKED MEDICINE_PREPARATION-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Narada Samhita (Jyotisha) 6.6; printed68/PDF78

## bath_after_illness

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, other_doshas, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, yoga | STATED: nakshatra, paksha, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### bath_after_illness::Nirnayasindhu::single::root — UNRESOLVED
Variant groups: C06_RECOVERY_PAKSHA (IN_SOURCE)

- BLOCKED BATH_AFTER_ILLNESS-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Nirnayasindhu III purvardha, Arogya-snana
- BLOCKED BATH_AFTER_ILLNESS-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Nirnayasindhu III purvardha, Arogya-snana
- BLOCKED BATH_AFTER_ILLNESS-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=paksha — cite: Nirnayasindhu III purvardha, Arogya-snana

## bride_entry

- Inputs used by executable checks: tithi.ordinal, vara
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, yoga | STATED: apavada, event_relative_day, masa, nakshatra, time_of_day, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### bride_entry::Muhurta Chintamani::single::root — PARTIAL

- P5 BRIDE_ENTRY-002-P3C02 EXECUTABLE: IF tithi.ordinal ∈ {4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 7.2
- P8 BRIDE_ENTRY-002-P3C01 PARTIAL: IF (nakshatra.name ∈ {Shravana, Dhanishtha, Mula, Magha, Swati, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini, Mrigashira, Revati, Chitra, Anuradha} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 7.2
- BLOCKED BRIDE_ENTRY-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 7.1
- BLOCKED BRIDE_ENTRY-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 7.1
- BLOCKED BRIDE_ENTRY-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: MC 7.1
- BLOCKED BRIDE_ENTRY-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: MC 7.2

### bride_entry::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL

- P8 BRIDE_ENTRY-004 EXECUTABLE: IF vara ∈ {Monday, Friday, Thursday, Saturday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 16.3
- BLOCKED BRIDE_ENTRY-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Muhurta Ganapati 16.1
- BLOCKED BRIDE_ENTRY-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Muhurta Ganapati 16.4

### bride_entry::Kathaka Grhyasutra (Laugaksi)::single::root — UNRESOLVED

- BLOCKED BRIDE_ENTRY-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Kathaka Grhyasutra (Laugaksi) LGS_28,4

### bride_entry::Manava Grhyasutra::single::root — UNRESOLVED

- BLOCKED BRIDE_ENTRY-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Manava Grhyasutra ManGS_1,14.1
- BLOCKED BRIDE_ENTRY-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Manava Grhyasutra ManGS_1,14.6
- BLOCKED BRIDE_ENTRY-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Manava Grhyasutra ManGS_1,13.19

### bride_entry::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — UNRESOLVED

- BLOCKED BRIDE_ENTRY-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.522

### bride_entry::Varaha Grhyasutra::single::root — UNRESOLVED

- BLOCKED BRIDE_ENTRY-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Varaha Grhyasutra VGrs_15.17
- BLOCKED BRIDE_ENTRY-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: Varaha Grhyasutra VGrs_15.14

### bride_entry::Mahabharata::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): BRIDE_ENTRY-013

## dviragamana

- Inputs used by executable checks: lagna.sign
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, yoga | STATED: apavada, lagna, lagna_shuddhi, masa, nakshatra, other_doshas, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### dviragamana::Muhurta Chintamani::single::root — PARTIAL

- P8 DVIRAGAMANA-001-P3C05 EXECUTABLE: IF lagna.sign ∈ {Gemini, Pisces, Virgo, Libra, Taurus} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 8.1
- P8 DVIRAGAMANA-001-P3C06 PARTIAL: IF (nakshatra.name ∈ {Mrigashira, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini, Swati, Punarvasu, Shravana, Dhanishtha, Shatabhisha, Revati, Chitra, Anuradha} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 8.1
- BLOCKED DVIRAGAMANA-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 8.1
- BLOCKED DVIRAGAMANA-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: MC 8.1
- BLOCKED DVIRAGAMANA-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 8.1
- BLOCKED DVIRAGAMANA-001-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: MC 8.1
- BLOCKED DVIRAGAMANA-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: MC 8.2–4

### dviragamana::Muhurta Ganapati::1910_claimed_typed::root — PARTIAL

- P8 DVIRAGAMANA-005 EXECUTABLE: IF lagna.sign ∈ {Virgo, Pisces, Libra, Gemini, Taurus} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Muhurta Ganapati 17.3
- BLOCKED DVIRAGAMANA-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurta Ganapati 17.1
- BLOCKED DVIRAGAMANA-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Muhurta Ganapati 17.1
- BLOCKED DVIRAGAMANA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Muhurta Ganapati 17.6

### dviragamana::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root — UNRESOLVED

- BLOCKED DVIRAGAMANA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.523

## royal_coronation

- Inputs used by executable checks: ayana, masa.name, tithi.ordinal, vara
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, age, apavada, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, karana, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, yoga | STATED: adhika_masa, ayana, guru_shukra_asta, lagna, lagna_shuddhi, masa, nakshatra, tara_bala, time_of_day, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### royal_coronation::Muhurta Chintamani::single::root — PARTIAL

- P5 ROYAL_CORONATION-001-P3C04 EXECUTABLE: IF masa.name ∈ {Chaitra} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 10.1–4
- P5 ROYAL_CORONATION-001-P3C05 EXECUTABLE: IF tithi.ordinal ∈ {4, 9, 14} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 10.1–4
- P5 ROYAL_CORONATION-001-P3C06 EXECUTABLE: IF vara ∈ {Tuesday} THEN FORBID — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 10.1–4
- P8 ROYAL_CORONATION-001-P3C01 EXECUTABLE: IF ayana ∈ {Uttarayana} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 10.1–4
- P8 ROYAL_CORONATION-002-P3C01 PARTIAL: IF (nakshatra.name ∈ {Jyeshtha, Shravana, Mrigashira, Revati, Chitra, Anuradha, UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 10.2
- BLOCKED ROYAL_CORONATION-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: MC 10.1–4
- BLOCKED ROYAL_CORONATION-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 10.1–4
- BLOCKED ROYAL_CORONATION-001-P3C07 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=time_of_day — cite: MC 10.1–4
- BLOCKED ROYAL_CORONATION-001-P3C08 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=adhika_masa — cite: MC 10.1–4
- BLOCKED ROYAL_CORONATION-002-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: MC 10.2
- BLOCKED ROYAL_CORONATION-002-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 10.2
- BLOCKED ROYAL_CORONATION-002-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 10.2

### royal_coronation::Narada Samhita (Jyotisha)::single::root — UNRESOLVED

- BLOCKED ROYAL_CORONATION-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tara_bala — cite: Narada Samhita (Jyotisha) 22.4; printed126/PDF136

### royal_coronation::Muhurta Ganapati::1885_naval_kishore_scan::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): ROYAL_CORONATION-005

### royal_coronation::Muhurtha (B.V.Raman)::single::root — NO_RESOLVING_EVIDENCE
Modern/documentary profile (flag include_modern_and_documentary_profiles).

- Non-resolving evidence (never resolves): ROYAL_CORONATION-004

### royal_coronation::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): ROYAL_CORONATION-003

## vedarambha

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, vara, yoga | STATED: nakshatra | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### vedarambha::Muhurta Chintamani::single::root — UNRESOLVED

- BLOCKED VEDARAMBHA-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 5.38,54–57

## upakarma

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, age, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, ganda_moola, karana, lagna, lagna_shuddhi, paksha, panchaka, pitru_paksha, procedure, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, vara, yoga | STATED: adhika_masa, apavada, eclipses, event_relative_day, guru_shukra_asta, masa, nakshatra, other_doshas, regional, tithi | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### upakarma::Kalaprakasika::single::root — UNRESOLVED
Variant groups: P3-C06 (IN_SOURCE), P3-C07 (IN_SOURCE)

- BLOCKED UPAKARMA-001 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Kalaprakasika, N. P. Subramonia Iyer translation, IX pp.57–60
- BLOCKED UPAKARMA-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=event_relative_day — cite: Kalaprakasika IX printed p57; PDF p87
- BLOCKED UPAKARMA-003 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Kalaprakasika IX printed p57; PDF p87
- BLOCKED UPAKARMA-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Kalaprakasika IX printed p57; PDF p87
- BLOCKED UPAKARMA-005 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: Kalaprakasika IX printed p57; PDF p87
- BLOCKED UPAKARMA-006 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Kalaprakasika IX printed p57; PDF p87
- BLOCKED UPAKARMA-007 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — cite: Kalaprakasika IX printed p57; PDF p87
- BLOCKED UPAKARMA-008 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Kalaprakasika IX printed p57; PDF p87
- BLOCKED UPAKARMA-009 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-010 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=adhika_masa — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-011 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-012 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-013 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-014 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-015 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-016 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-017 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=regional — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-018 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-019 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=masa — cite: Kalaprakasika IX printed p58; PDF p88
- BLOCKED UPAKARMA-020 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Kalaprakasika IX printed p59; PDF p89
- BLOCKED UPAKARMA-021 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Kalaprakasika IX printed p59; PDF p89
- BLOCKED UPAKARMA-022 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Kalaprakasika IX printed p59; PDF p89
- BLOCKED UPAKARMA-025 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Kalaprakasika IX printed p59; PDF p89
- BLOCKED UPAKARMA-026 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=apavada — cite: Kalaprakasika IX printed p59; PDF p89
- BLOCKED UPAKARMA-027 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Kalaprakasika IX printed p60; PDF p90
- BLOCKED UPAKARMA-028 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Kalaprakasika IX printed p60; PDF p90
- BLOCKED UPAKARMA-029 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — cite: Kalaprakasika IX printed p60; PDF p90
- BLOCKED UPAKARMA-030 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Kalaprakasika IX printed p60; PDF p90
- BLOCKED UPAKARMA-031 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: Kalaprakasika IX printed p60; PDF p90
- BLOCKED UPAKARMA-033 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — cite: Kalaprakasika IX printed p60; PDF p90
- BLOCKED UPAKARMA-034 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=other_doshas — cite: Kalaprakasika IX printed p60; PDF p90
- BLOCKED UPAKARMA-035 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=eclipses — cite: Kalaprakasika IX printed p60; PDF p90
- Non-gating (kept, not evaluated): UPAKARMA-023, UPAKARMA-024, UPAKARMA-032

### upakarma::Paraskara Grhyasutra (with Parisista)::single::root — UNRESOLVED

- BLOCKED UPAKARMA-036 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: Paraskara Grhyasutra (with Parisista) 2.10.2

## boat_building

- Inputs used by executable checks: nakshatra.name, vara
- Complete profiles: boat_building::Nirnayasindhu::single::root
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, guru_shukra_asta, karana, lagna_shuddhi, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, tithi, yoga | STATED: lagna, nakshatra, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### boat_building::Nirnayasindhu::single::root — COMPLETE

- P8 BOAT_BUILDING-002-P3C01 EXECUTABLE: IF nakshatra.name ∈ {Revati, Ashvini, Shatabhisha, Anuradha, Chitra, Mrigashira, Hasta, Dhanishtha, Krittika} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Nirnayasindhu III purvardha, Candeshvara, nauka
- P8 BOAT_BUILDING-002-P3C02 EXECUTABLE: IF vara ∈ {Thursday, Friday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: Nirnayasindhu III purvardha, Candeshvara, nauka

### boat_building::Muhurta Chintamani::single::root — PARTIAL

- P8 BOAT_BUILDING-001-P3C02 EXECUTABLE: IF vara ∈ {Thursday, Friday, Sunday} THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.38
- BLOCKED BOAT_BUILDING-001-P3C01 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=nakshatra — cite: MC 2.38
- BLOCKED BOAT_BUILDING-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: MC 2.38

### boat_building::Muhurta Ganapati::1910_claimed_typed::root — UNRESOLVED

- BLOCKED BOAT_BUILDING-004 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna — cite: Muhurta Ganapati 11.110

### boat_building::Muhurta Ganapati::1885_naval_kishore_scan::root — NO_RESOLVING_EVIDENCE

- Non-resolving evidence (never resolves): BOAT_BUILDING-003

## coin_minting

- Inputs used by executable checks: none
- Complete profiles: none
- Factor status: NOT_STATED_IN_TEXTS: abhijit, adhika_masa, age, apavada, ayana, bhadra, calendar_recording, chandra_bala, chandra_vasa, chaturmas, deity, disha_shool, eclipses, event_relative_day, ganda_moola, karana, lagna, masa, other_doshas, paksha, panchaka, pitru_paksha, procedure, regional, ritu, ritual_direction, ritual_location, scope, sequence, tara_bala, time_of_day, yoga | STATED: guru_shukra_asta, lagna_shuddhi, nakshatra, tithi, vara | modern_factor_out_of_scope: choghadiya, dur_muhurta, dwi_tri_pushkara, gulika, holashtak, hora, kharmas, rahu_kala, varjyam, yamaganda

### coin_minting::Muhurta Chintamani::single::root — UNRESOLVED

- P8 COIN_MINTING-001-P3C01 PARTIAL: IF (nakshatra.name ∈ {UttaraPhalguni, UttaraAshadha, UttaraBhadrapada, Rohini, Mrigashira, Revati, Chitra, Anuradha, Swati, Punarvasu, Shravana, Dhanishtha, Shatabhisha} OR (nakshatra.name ∈ {Hasta, Ashvini, Pushya} OR NOT_STATED[Abhijit: DEFINITION_MEMBER_SPAN_NOT_STATED:DEF-STAR-KSHIPRA-MC lists Abhijit; its span is not defined and it is not a nakshatra.name value])) THEN ALLOW — applies when — — endpoints: CATEGORICAL_AT_EVALUATION_INSTANT; element-transition endpoints NOT_STATED_IN_TEXTS — cite: MC 2.20
- BLOCKED COIN_MINTING-001-P3C02 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: MC 2.20
- BLOCKED COIN_MINTING-001-P3C03 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=tithi — cite: MC 2.20
- BLOCKED COIN_MINTING-001-P3C04 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=guru_shukra_asta — cite: MC 2.20
- BLOCKED COIN_MINTING-001-P3C05 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=lagna_shuddhi — cite: MC 2.20

### coin_minting::Nirnayasindhu::single::root — UNRESOLVED

- BLOCKED COIN_MINTING-002 NOT_FORMALIZED/NOT_FORMALIZED_IN_PASS4_ARCHITECTURE factor=vara — cite: Nirnayasindhu III purvardha, Rajamudra

