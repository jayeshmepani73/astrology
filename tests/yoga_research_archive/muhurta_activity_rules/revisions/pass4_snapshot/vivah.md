# Vivaha / marriage

Election for the ceremony; matching/kuta is a separate dependency, not a substitute for election.

Revision pass4. P=typed witness, T=visually checked scan, W=secondary/unverified. VQ/TRANSCRIBED are literal short quotations; Interp. is our reading. No full classifier certificate.

## Applicability / exceptions / precedence

See application_scope_pass4.json, precedence_pass4.json and blocker_resolution_pass4.json. All unprovided endpoints/guards remain unknown. Source-local exceptions do not establish cross-book priority.


### VIVAH-001

- Factor/status/class: `nakshatra` / `P` / `jyotisha`

- Record/atomicity: source_bundle / split_parent_not_executable

- Revision/change: pass3 / changed_pass3

- [Interp.] Without vedha: Mrigashira, Hasta, Mula, Anuradha, Magha, Rohini, Revati, three Uttaras and Swati. Do not globally reject Mula/Magha as gandamula.

- Citation: MC 6.55–58

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- [VQ] “निर्वेधैः शशिकरमूलमैत्रपित्र्यब्राह्मान्त्योत्तरपवनैः शुभो विवाहः”

- supersedes: VIVAH-001@pass2

- split_children: ['VIVAH-001-P3C01', 'VIVAH-001-P3C02']


### VIVAH-002

- Factor/status/class: `tithi` / `P` / `jyotisha`

- Record/atomicity: evidence_assertion / reviewed_single_predicate_or_scoped_table

- Revision/change: pass4 / changed_pass4

- [Interp.] Reject rikta (4,9,14) and amavasya in this verse; it does not give Raman’s additional exclusions.

- Citation: MC 6.55

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- supersedes: VIVAH-002@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Reject rikta (4,9,14) and amavasya in this verse; it does not give Raman’s additional exclusions.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "MC 6.55; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-003

- Factor/status/class: `lagna_shuddhi` / `P` / `jyotisha`

- Record/atomicity: source_bundle / split_parent_retained

- Revision/change: pass2 / changed_and_split

- [Interp.] No planet in seventh from lagna or Moon (jamitra); Mars eighth and Venus sixth disfavoured; Moon/lagna lord not sixth/eighth. Exact planet-placement prescriptions and exceptions must remain separate, not compressed to one empty-house rule.

- Citation: MC 6.67,86–88

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- supersedes: VIVAH-003@pass1

- split_children: ['VIVAH-003-C01', 'VIVAH-003-C02', 'VIVAH-003-C03', 'VIVAH-003-C04']


### VIVAH-004

- Factor/status/class: `other_doshas` / `P` / `jyotisha`

- Record/atomicity: evidence_assertion / reviewed_unresolved

- Revision/change: pass4 / changed_pass4

- [Interp.] Three gandantas, kartari, Moon conjunction, birth-lagna/rashi eighth and twelfth amsha issues; vedha/lata/pata/upagraha; rising/setting/navamsha defects.

- Citation: MC 6.43–51,56–71,81–88,108–110

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- supersedes: VIVAH-004@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Three gandantas, kartari, Moon conjunction, birth-lagna/rashi eighth and twelfth amsha issues; vedha/lata/pata/upagraha; rising/setting/navamsha defects.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-012"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "MC 6.43–51,56–71,81–88,108–110; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-005

- Factor/status/class: `varjyam` / `P` / `jyotisha`

- Record/atomicity: evidence_assertion / reviewed_unresolved

- Revision/change: pass4 / changed_pass4

- [Interp.] Visha-nadi starts are encoded by star in 6.49–51; length four nadis scaled by actual star duration /60. Numeric table not decoded here because typed witness is visibly broken; U for executable offsets.

- Citation: MC 6.49–51

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- supersedes: VIVAH-005@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Visha-nadi starts are encoded by star in 6.49–51; length four nadis scaled by actual star duration /60. Numeric table not decoded here because typed witness is visibly broken; U for executable offsets.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "MC 6.49–51; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-006

- Factor/status/class: `apavada` / `P` / `jyotisha`

- Record/atomicity: evidence_assertion / reviewed_unresolved

- Revision/change: pass4 / changed_pass4

- [Interp.] Budha/Shukra/Guru in kendra/trikona cancel specified defect groups in 6.89, not every imaginable ban. Additional cancellation claims in 6.68,90–91; keep all scopes distinct.

- Citation: MC 6.68,88–91

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- supersedes: VIVAH-006@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Budha/Shukra/Guru in kendra/trikona cancel specified defect groups in 6.89, not every imaginable ban. Additional cancellation claims in 6.68,90–91; keep all scopes distinct.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "MC 6.68,88–91; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-007

- Factor/status/class: `abhijit` / `P` / `jyotisha`

- Record/atomicity: evidence_assertion / scope_or_crossreference_not_executable

- Revision/change: pass4 / changed_pass4

- [Interp.] Wednesday Abhijit is prohibited among weekday durmuhurtas; Abhijit nakshatra definition in 6.55 is a DIFFERENT entity.

- Citation: MC 6.52–55

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- supersedes: VIVAH-007@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Wednesday Abhijit is prohibited among weekday durmuhurtas; Abhijit nakshatra definition in 6.55 is a DIFFERENT entity.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "MC 6.52–55; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-008

- Factor/status/class: `regional` / `P` / `jyotisha`

- Record/atomicity: source_bundle / split_parent_not_executable

- Revision/change: pass3 / changed_pass3

- [Interp.] Upagraha in Kuru/Bahlika; pata-star in Kalinga/Vanga; lata in Saurashtra/Shalva; vedha all countries.

- Citation: MC 6.63,69

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- supersedes: VIVAH-008@pass2

- split_children: ['VIVAH-008-P3C01', 'VIVAH-008-P3C02', 'VIVAH-008-P3C03', 'VIVAH-008-P3C04']


### VIVAH-009

- Factor/status/class: `apavada` / `P` / `jyotisha`

- Record/atomicity: evidence_assertion / reviewed_unresolved

- Revision/change: pass4 / changed_pass4

- [Interp.] Godhuli declared free of many election checks in 6.100, yet 6.102 gives restrictions. Preserve both.

- Citation: MC 6.100–102

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- [VQ] “नास्यामृक्षं न तिथिकरणं नैव लग्नस्य चिन्ता”

- supersedes: VIVAH-009@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Godhuli declared free of many election checks in 6.100, yet 6.102 gives restrictions. Preserve both.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-013"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "MC 6.100–102; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-010

- Factor/status/class: `masa` / `T` / `jyotisha`

- Record/atomicity: source_bundle / split_parent_not_executable

- Revision/change: pass3 / changed_pass3

- [Interp.] Good Magha, Phalguna, Vaishakha, Jyeshtha; ordinary Kartika/Margashirsha. Some allow Pausha with Sun Capricorn and Chaitra with Sun Aries. Tamil Ashadha before Sun Cancer differs from Andhra/Karnataka objection.

- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102

- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- supersedes: VIVAH-010@pass2

- split_children: ['VIVAH-010-P3C01', 'VIVAH-010-P3C02', 'VIVAH-010-P3C03', 'VIVAH-010-P3C04', 'VIVAH-010-P3C05']


### VIVAH-011

- Factor/status/class: `tithi` / `T` / `jyotisha`

- Record/atomicity: source_bundle / split_parent_retained

- Revision/change: pass2 / changed_and_split

- [Interp.] Reject Krishna 11 through amavasya, rikta, 8,12,6; best Shukla 2,3,5,7,10,11,13.

- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102

- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- supersedes: VIVAH-011@pass1

- split_children: ['VIVAH-011-C01', 'VIVAH-011-C02', 'VIVAH-011-C03', 'VIVAH-011-C04']


### VIVAH-012

- Factor/status/class: `vara` / `T` / `jyotisha`

- Record/atomicity: source_bundle / split_parent_retained

- Revision/change: pass2 / changed_and_split

- [Interp.] Mon/Wed/Thu/Fri best; Sun/Sat middling; Tue rejected.

- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102

- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- supersedes: VIVAH-012@pass1

- split_children: ['VIVAH-012-C01', 'VIVAH-012-C02', 'VIVAH-012-C03']


### VIVAH-013

- Factor/status/class: `yoga` / `T` / `jyotisha`

- Record/atomicity: evidence_assertion / reviewed_single_predicate_or_scoped_table

- Revision/change: pass4 / changed_pass4

- [Interp.] Scan confirms printed Dhruva in rejected list with Vyatipata,Mrityu,Ganda,Vajra,Shula,Vishkambha,Atiganda,Vyaghata,Parigha. This is not merely an OCR error; keep printed reading unresolved.

- Citation: Raman, Muhurtha, 1948 first-edition witness, IX p.102

- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- supersedes: VIVAH-013@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-d3220a9f9768",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Scan confirms printed Dhruva in rejected list with Vyatipata,Mrityu,Ganda,Vajra,Shula,Vishkambha,Atiganda,Vyaghata,Parigha. This is not merely an OCR error; keep printed reading unresolved.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Raman, Muhurtha, 1948 first-edition witness, IX p.102; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-014

- Factor/status/class: `abhijit` / `P` / `jyotisha`

- Record/atomicity: evidence_assertion / scope_or_crossreference_not_executable

- Revision/change: pass4 / changed_pass4

- [Interp.] Drik expressly says Abhijit unsuitable for marriage and upanayana; contrast Narada witness below.

- Citation: Drik, About Abhijit Muhurat

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://www.drikpanchang.com/muhurat/daily/abhijit-muhurat.html

- [VQ] “Abhijit Muhurat is also not suitable for Manglik activities like marriage and Upanayana ceremonies.”

- supersedes: VIVAH-014@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-5bd8fc58d53e",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Drik expressly says Abhijit unsuitable for marriage and upanayana; contrast Narada witness below.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "retained_evidence_NOT_re_read_in_pass4",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Drik, About Abhijit Muhurat; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-015

- Factor/status/class: `abhijit` / `W` / `jyotisha`

- Record/atomicity: evidence_assertion / reviewed_unresolved

- Revision/change: pass4 / changed_pass4

- [Interp.] Narada marriage chapter in blog witness allows Abhijit and godhuli, including regional godhuli preference. Blog chapter numbering 27 differs from 1906 contents chapter 29; edition unresolved.

- Citation: Naradasamhita blog witness 27.144–148

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://ptvaishnavi.blogspot.com/2022/02/Narad-samhita-adhyay-27.html

- [VQ] “चतुर्थमभिजिल्लग्नमुदयर्क्षात्तु सप्तमम् ।। गोधूलिकं तदुभयं विवाहे पुत्रपौत्रदम् ॥ १४४ ॥”

- supersedes: VIVAH-015@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-10ff4498c378",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Narada marriage chapter in blog witness allows Abhijit and godhuli, including regional godhuli preference. Blog chapter numbering 27 differs from 1906 contents chapter 29; edition unresolved.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "retained_evidence_NOT_re_read_in_pass4",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Naradasamhita blog witness 27.144–148; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-011-C01

- Factor/status/class: `paksha` / `T` / `jyotisha`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] Raman marriage rejectsKrishna11 throughamavasya.

- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102

- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- split_from: VIVAH-011

- supersedes: VIVAH-011-C01@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-011; source bundle remains authoritative.

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-d3220a9f9768",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Raman marriage rejectsKrishna11 throughamavasya.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-011-C02

- Factor/status/class: `tithi` / `T` / `jyotisha`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] Raman marriage rejectsrikta4/9/14.

- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102

- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- split_from: VIVAH-011

- supersedes: VIVAH-011-C02@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-011; source bundle remains authoritative.

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-d3220a9f9768",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Raman marriage rejectsrikta4/9/14.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-011-C03

- Factor/status/class: `tithi` / `T` / `jyotisha`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] Raman marriage rejects8/12/6.

- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102

- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- split_from: VIVAH-011

- supersedes: VIVAH-011-C03@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-011; source bundle remains authoritative.

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-d3220a9f9768",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Raman marriage rejects8/12/6.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-011-C04

- Factor/status/class: `tithi` / `T` / `jyotisha`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] Raman marriage prefersShukla2/3/5/7/10/11/13.

- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102

- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- split_from: VIVAH-011

- supersedes: VIVAH-011-C04@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-011; source bundle remains authoritative.

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-d3220a9f9768",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Raman marriage prefersShukla2/3/5/7/10/11/13.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-012-C01

- Factor/status/class: `vara` / `T` / `jyotisha`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] Raman marriage prefersMon/Wed/Thu/Fri.

- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102

- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- split_from: VIVAH-012

- supersedes: VIVAH-012-C01@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-012; source bundle remains authoritative.

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-d3220a9f9768",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Raman marriage prefersMon/Wed/Thu/Fri.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-012-C02

- Factor/status/class: `vara` / `T` / `jyotisha`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] Raman marriage treatsSun/Sat asmiddling.

- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102

- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- split_from: VIVAH-012

- supersedes: VIVAH-012-C02@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-012; source bundle remains authoritative.

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-d3220a9f9768",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Raman marriage treatsSun/Sat asmiddling.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-012-C03

- Factor/status/class: `vara` / `T` / `jyotisha`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] Raman marriage rejectsTuesday.

- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102

- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- split_from: VIVAH-012

- supersedes: VIVAH-012-C03@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-012; source bundle remains authoritative.

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-d3220a9f9768",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Raman marriage rejectsTuesday.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-003-C01

- Factor/status/class: `lagna_shuddhi` / `P` / `jyotisha`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] MC marriage: no planet7from lagna orMoon (jamitra).

- Citation: MC 6.67,86–88

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- split_from: VIVAH-003

- supersedes: VIVAH-003-C01@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-003; source bundle remains authoritative.

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "MC marriage: no planet7from lagna orMoon (jamitra).",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-012"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "MC 6.67,86–88; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-003-C02

- Factor/status/class: `lagna_shuddhi` / `P` / `jyotisha`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] MC marriage: Mars8 disfavoured, exceptions in6.88 remain.

- Citation: MC 6.67,86–88

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- split_from: VIVAH-003

- supersedes: VIVAH-003-C02@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-003; source bundle remains authoritative.

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "MC marriage: Mars8 disfavoured, exceptions in6.88 remain.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-009"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "MC 6.67,86–88; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-003-C03

- Factor/status/class: `lagna_shuddhi` / `P` / `jyotisha`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] MC marriage: Venus6 disfavoured, exceptions in6.88 remain.

- Citation: MC 6.67,86–88

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- split_from: VIVAH-003

- supersedes: VIVAH-003-C03@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-003; source bundle remains authoritative.

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "MC marriage: Venus6 disfavoured, exceptions in6.88 remain.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-010"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "MC 6.67,86–88; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-003-C04

- Factor/status/class: `lagna_shuddhi` / `P` / `jyotisha`

- Record/atomicity: source_bundle / split_parent_not_executable

- Revision/change: pass4 / changed_pass4

- [Interp.] MC marriage: Moon/lagna lord not6/8, preserve6.86–88 context.

- Citation: MC 6.67,86–88

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- split_from: VIVAH-003

- supersedes: VIVAH-003-C04@pass3

- split_children: ['VIVAH-003-C04-P4C01', 'VIVAH-003-C04-P4C02']

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-003; source bundle remains authoritative.


### VIVAH-016

- Factor/status/class: `ayana` / `P` / `smriti`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] Uttarayana prescribed for the four explicitly named rites; no unlisted activity inherits it.

- Citation: Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020

- Edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

- [VQ] “udag.ayana.āpūryamāṇa.pakṣe.kalyāṇe.nakṣatre”

- supersedes: VIVAH-016@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-5b3f951a0f43",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Uttarayana prescribed for the four explicitly named rites; no unlisted activity inherits it.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "retained_evidence_NOT_re_read_in_pass4",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-017

- Factor/status/class: `paksha` / `P` / `smriti`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] Waxing fortnight prescribed for the four explicitly named rites.

- Citation: Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020

- Edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

- [VQ] “āpūryamāṇa.pakṣe”

- supersedes: VIVAH-017@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-5b3f951a0f43",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Waxing fortnight prescribed for the four explicitly named rites.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "retained_evidence_NOT_re_read_in_pass4",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-018

- Factor/status/class: `nakshatra` / `P` / `smriti`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] An auspicious star required, but this sutra gives no exhaustive named-star list.

- Citation: Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020

- Edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

- [VQ] “kalyāṇe.nakṣatre”

- supersedes: VIVAH-018@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-5b3f951a0f43",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "An auspicious star required, but this sutra gives no exhaustive named-star list.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "retained_evidence_NOT_re_read_in_pass4",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-019

- Factor/status/class: `apavada` / `P` / `smriti`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] Some authorities allow marriage at all times; retained as a separate authorial alternative, not a cancellation of every later dosha.

- Citation: Asvalayana Grhyasutra1.4.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020

- Edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

- [VQ] “sārvakālam.eke.vivāham.”

- supersedes: VIVAH-019@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-5b3f951a0f43",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Some authorities allow marriage at all times; retained as a separate authorial alternative, not a cancellation of every later dosha.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "retained_evidence_NOT_re_read_in_pass4",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Asvalayana Grhyasutra1.4.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-020

- Factor/status/class: `regional` / `P` / `smriti`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] Marriage must take account of high/low local and village customs; no modern state mapping is supplied.

- Citation: Asvalayana Grhyasutra1.7.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020

- Edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

- [VQ] “jana.pada.dharmā.grāma.dharmāś.ca”

- supersedes: VIVAH-020@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-5b3f951a0f43",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Marriage must take account of high/low local and village customs; no modern state mapping is supplied.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "retained_evidence_NOT_re_read_in_pass4",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Asvalayana Grhyasutra1.7.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-021

- Factor/status/class: `ritual_location` / `P` / `smriti`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] These five rites performed outside the hall/house (bahih-salayam); no automatic application to unnamed rites.

- Citation: Sankhayana Grhyasutra1.5.2; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9)

- Edition: H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9)

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm

- [VQ] “pañcasu.bahiḥ.śālāyām.”

- supersedes: VIVAH-021@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-635e6f947db5",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "These five rites performed outside the hall/house (bahih-salayam); no automatic application to unnamed rites.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "retained_evidence_NOT_re_read_in_pass4",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Sankhayana Grhyasutra1.5.2; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9); applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-022

- Factor/status/class: `tara_bala` / `T` / `jyotisha`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] Same verse disapproves birth star for marriage/simanta/travel and similar auspicious acts; preserve named scope.

- Citation: VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42

- Edition: VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U

- URL: https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

- [TRANSCRIBED] “निन्द्यं”

- supersedes: VIVAH-022@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-361b7bd1703c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Same verse disapproves birth star for marriage/simanta/travel and similar auspicious acts; preserve named scope.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "retained_evidence_NOT_re_read_in_pass4",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-023

- Factor/status/class: `panchaka` / `T` / `jyotisha`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] Raman activity-scoped arithmetic-panchaka: avoid Roga remainder8; other panchaka families not imported. For new_job this records the source term occupation, not every hiring stage.

- Citation: Raman MuhurthaIII printed21/PDF26

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- supersedes: VIVAH-023@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-d3220a9f9768",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Raman activity-scoped arithmetic-panchaka: avoid Roga remainder8; other panchaka families not imported. For new_job this records the source term occupation, not every hiring stage.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "retained_evidence_NOT_re_read_in_pass4",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Raman MuhurthaIII printed21/PDF26; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-024

- Factor/status/class: `panchaka` / `T` / `jyotisha`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] Raman activity-scoped arithmetic-panchaka: avoid Mrityu remainder1; other panchaka families not imported. For new_job this records the source term occupation, not every hiring stage.

- Citation: Raman MuhurthaIII printed21/PDF26

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- supersedes: VIVAH-024@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-d3220a9f9768",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Raman activity-scoped arithmetic-panchaka: avoid Mrityu remainder1; other panchaka families not imported. For new_job this records the source term occupation, not every hiring stage.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "retained_evidence_NOT_re_read_in_pass4",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Raman MuhurthaIII printed21/PDF26; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-025

- Factor/status/class: `tara_bala` / `T` / `jyotisha`

- Record/atomicity: atomic_condition / single_editorial_condition

- Revision/change: pass4 / changed_pass4

- [Interp.] Raman explicitly calls natal star inauspicious for marriage; same paragraph says nuptials favourable. The word-scope ambiguity is retained, not silently reconciled.

- Citation: Raman MuhurthaIII printed22/PDF27

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- supersedes: VIVAH-025@pass3

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-d3220a9f9768",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Raman explicitly calls natal star inauspicious for marriage; same paragraph says nuptials favourable. The word-scope ambiguity is retained, not silently reconciled.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "retained_evidence_NOT_re_read_in_pass4",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Raman MuhurthaIII printed22/PDF27; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-001-P3C01

- Factor/status/class: `nakshatra` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_inherited_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Marriage star whitelist: Mrigashira, Hasta, Mula, Anuradha, Magha, Rohini, Revati, three Uttaras, Swati. Mula/Magha are not globally prohibited.

- Citation: MC 6.55–58

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- [VQ] “निर्वेधैः शशिकरमूलमैत्रपित्र्यब्राह्मान्त्योत्तरपवनैः शुभो विवाहः”

- split_from: VIVAH-001

- supersedes: VIVAH-001-P3C01@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-001. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Marriage star whitelist: Mrigashira, Hasta, Mula, Anuradha, Magha, Rohini, Revati, three Uttaras, Swati. Mula/Magha are not globally prohibited.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "MC 6.55–58; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-001-P3C02

- Factor/status/class: `other_doshas` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_inherited_context

- Revision/change: pass4 / changed_pass4

- [Interp.] The marriage-star prescription is qualified by absence of vedha.

- Citation: MC 6.55–58

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- [VQ] “निर्वेधैः शशिकरमूलमैत्रपित्र्यब्राह्मान्त्योत्तरपवनैः शुभो विवाहः”

- split_from: VIVAH-001

- supersedes: VIVAH-001-P3C02@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-001. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "The marriage-star prescription is qualified by absence of vedha.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "MC 6.55–58; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-008-P3C01

- Factor/status/class: `regional` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_inherited_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Upagraha consideration is specified for Kuru/Bahlika.

- Citation: MC 6.63,69

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- split_from: VIVAH-008

- supersedes: VIVAH-008-P3C01@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-008. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Upagraha consideration is specified for Kuru/Bahlika.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "MC 6.63,69; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-008-P3C02

- Factor/status/class: `regional` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_inherited_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Pata-star consideration is specified for Kalinga/Vanga.

- Citation: MC 6.63,69

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- split_from: VIVAH-008

- supersedes: VIVAH-008-P3C02@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-008. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Pata-star consideration is specified for Kalinga/Vanga.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "MC 6.63,69; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-008-P3C03

- Factor/status/class: `regional` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_inherited_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Lata consideration is specified for Saurashtra/Shalva.

- Citation: MC 6.63,69

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- split_from: VIVAH-008

- supersedes: VIVAH-008-P3C03@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-008. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Lata consideration is specified for Saurashtra/Shalva.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "MC 6.63,69; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-008-P3C04

- Factor/status/class: `regional` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_inherited_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Vedha consideration is specified for all countries.

- Citation: MC 6.63,69

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- split_from: VIVAH-008

- supersedes: VIVAH-008-P3C04@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-008. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Vedha consideration is specified for all countries.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "MC 6.63,69; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-010-P3C01

- Factor/status/class: `masa` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_inherited_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Raman: Magha, Phalguna, Vaishakha, Jyeshtha good; Kartika and Margashirsha ordinary.

- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102

- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- split_from: VIVAH-010

- supersedes: VIVAH-010-P3C01@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-010. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-d3220a9f9768",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Raman: Magha, Phalguna, Vaishakha, Jyeshtha good; Kartika and Margashirsha ordinary.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-010-P3C02

- Factor/status/class: `apavada` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_inherited_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Some authorities permit Pausha when Sun is in Capricorn.

- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102

- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- split_from: VIVAH-010

- supersedes: VIVAH-010-P3C02@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-010. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-d3220a9f9768",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Some authorities permit Pausha when Sun is in Capricorn.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-014"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-010-P3C03

- Factor/status/class: `apavada` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_inherited_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Some authorities permit Chaitra when Sun is in Aries.

- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102

- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- split_from: VIVAH-010

- supersedes: VIVAH-010-P3C03@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-010. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-d3220a9f9768",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Some authorities permit Chaitra when Sun is in Aries.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-015"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-010-P3C04

- Factor/status/class: `regional` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_inherited_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Tamil practice permits Ashadha marriage before Sun enters Cancer.

- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102

- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- split_from: VIVAH-010

- supersedes: VIVAH-010-P3C04@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-010. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-d3220a9f9768",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Tamil practice permits Ashadha marriage before Sun enters Cancer.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-010-P3C05

- Factor/status/class: `regional` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_inherited_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Raman reports Andhra/Karnataka objection to the Ashadha practice; retain separately from Tamil permission.

- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102

- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- split_from: VIVAH-010

- supersedes: VIVAH-010-P3C05@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-010. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-d3220a9f9768",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Raman reports Andhra/Karnataka objection to the Ashadha practice; retain separately from Tamil permission.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-026

- Factor/status/class: `nakshatra` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Pushya excludes marriage, even though it is praised for other works.

- Citation: Muhurta Ganapati 4.23

- Edition: 1885 Naval Kishore Press witness, Archive catalog identification; selected lithograph pages visually read

- URL: https://archive.org/details/MuhurtaGanapati1885NavalKishorePress

- [TRANSCRIBED] “विवाहं वर्जयित्वा”

- supersedes: VIVAH-026@pass3

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-ed9b0db52332",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Pushya excludes marriage, even though it is praised for other works.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "retained_evidence_NOT_re_read_in_pass4",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Muhurta Ganapati 4.23; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-027

- Factor/status/class: `masa` / `P` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Nirnayasindhu quotes Kaladarsha allowing all twelve months IF marriage at night; source’s historical category discussion retained, not a modern universal permit.

- Citation: Nirnayasindhu III, Vivaha-masa-nirnaya, Kaladarsha quotation

- Edition: TransLiteral Sanskrit+Marathi typed witness, third pariccheda Vivaha-masa-nirnaya; print edition/page U; quotation is direct from nibandha, NOT direct Narada/Vasishtha original verification

- URL: https://www.transliteral.org/pages/z130726005726/view

- [VQ] “निशिचेत्सर्वेषुद्वादशस्वपि”

- supersedes: VIVAH-027@pass3

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-7282e6a53f82",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Nirnayasindhu quotes Kaladarsha allowing all twelve months IF marriage at night; source’s historical category discussion retained, not a modern universal permit.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Nirnayasindhu III, Vivaha-masa-nirnaya, Kaladarsha quotation; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-028

- Factor/status/class: `masa` / `P` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Nibandha quotes Vatsya: entire year; different from Raibhya’s ayana condition.

- Citation: Nirnayasindhu III, same section, Vatsya quotation

- Edition: TransLiteral Sanskrit+Marathi typed witness, third pariccheda Vivaha-masa-nirnaya; print edition/page U; quotation is direct from nibandha, NOT direct Narada/Vasishtha original verification

- URL: https://www.transliteral.org/pages/z130726005726/view

- [VQ] “वात्स्योवर्षमनूनमिच्छति”

- supersedes: VIVAH-028@pass3

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-7282e6a53f82",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Nibandha quotes Vatsya: entire year; different from Raibhya’s ayana condition.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Nirnayasindhu III, same section, Vatsya quotation; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-029

- Factor/status/class: `ayana` / `P` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Nibandha quotes Raibhya: uttarayana.

- Citation: Nirnayasindhu III, same section, Raibhya quotation

- Edition: TransLiteral Sanskrit+Marathi typed witness, third pariccheda Vivaha-masa-nirnaya; print edition/page U; quotation is direct from nibandha, NOT direct Narada/Vasishtha original verification

- URL: https://www.transliteral.org/pages/z130726005726/view

- [VQ] “रैभ्योयनंचोत्तरं”

- supersedes: VIVAH-029@pass3

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-7282e6a53f82",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Nibandha quotes Raibhya: uttarayana.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-016"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Nirnayasindhu III, same section, Raibhya quotation; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-030

- Factor/status/class: `ritu` / `P` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Nibandha reports Mandavya disciples excluding spring.

- Citation: Nirnayasindhu III, same section, Mandavya quotation

- Edition: TransLiteral Sanskrit+Marathi typed witness, third pariccheda Vivaha-masa-nirnaya; print edition/page U; quotation is direct from nibandha, NOT direct Narada/Vasishtha original verification

- URL: https://www.transliteral.org/pages/z130726005726/view

- [VQ] “वसंतमृतुंविहाय”

- supersedes: VIVAH-030@pass3

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-7282e6a53f82",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Nibandha reports Mandavya disciples excluding spring.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Nirnayasindhu III, same section, Mandavya quotation; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-031

- Factor/status/class: `masa` / `P` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Nibandha quotes Narada good Magha/Phalguna/Vaishakha/Jyeshtha; Kartika/Margashirsha middling, others criticized. This is NOT direct Narada-samhita collation.

- Citation: Nirnayasindhu III, same section, Narada quotation

- Edition: TransLiteral Sanskrit+Marathi typed witness, third pariccheda Vivaha-masa-nirnaya; print edition/page U; quotation is direct from nibandha, NOT direct Narada/Vasishtha original verification

- URL: https://www.transliteral.org/pages/z130726005726/view

- [VQ] “कार्तिकोमार्गशीर्षश्चमध्यमौ”

- supersedes: VIVAH-031@pass3

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-7282e6a53f82",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Nibandha quotes Narada good Magha/Phalguna/Vaishakha/Jyeshtha; Kartika/Margashirsha middling, others criticized. This is NOT direct Narada-samhita collation.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-016"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Nirnayasindhu III, same section, Narada quotation; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-032

- Factor/status/class: `abhijit` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Abhijit and godhulika are expressly said auspicious for marriage AND maunjibandhana in29.144. They are named windows, not a duration algorithm. Direct scan evidence; retain conflict with modern blanket bans.

- Citation: Narada Samhita (Jyotisha) 29.144; printed181/PDF191

- Edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog

- URL: https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress

- supersedes: VIVAH-032@pass3

- verification_scope: Direct1906 scan visually read; OCR/XML used only as finding aid.

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-afa6f2b46038",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Abhijit and godhulika are expressly said auspicious for marriage AND maunjibandhana in29.144. They are named windows, not a duration algorithm. Direct scan evidence; retain conflict with modern blanket bans.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "retained_evidence_NOT_re_read_in_pass4",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Narada Samhita (Jyotisha) 29.144; printed181/PDF191; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-033

- Factor/status/class: `regional` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Godhulika especially praised for Prachya and Kalinga; Abhijit praised in all countries. Ancient territory names are not silently mapped to present-day North/South presets.

- Citation: Narada Samhita (Jyotisha) 29.145; printed181/PDF191

- Edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog

- URL: https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress

- supersedes: VIVAH-033@pass3

- verification_scope: Direct1906 scan visually read; OCR/XML used only as finding aid.

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-afa6f2b46038",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Godhulika especially praised for Prachya and Kalinga; Abhijit praised in all countries. Ancient territory names are not silently mapped to present-day North/South presets.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "retained_evidence_NOT_re_read_in_pass4",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Narada Samhita (Jyotisha) 29.145; printed181/PDF191; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-034

- Factor/status/class: `abhijit` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Abhijit described at midday, with praise for removing faults. Neither a quantified interval nor automatic cancellation of every other rule is supplied here.

- Citation: Narada Samhita (Jyotisha) 29.146–147; printed181/PDF191

- Edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog

- URL: https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress

- supersedes: VIVAH-034@pass3

- verification_scope: Direct1906 scan visually read; OCR/XML used only as finding aid.

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-afa6f2b46038",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Abhijit described at midday, with praise for removing faults. Neither a quantified interval nor automatic cancellation of every other rule is supplied here.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "retained_evidence_NOT_re_read_in_pass4",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Narada Samhita (Jyotisha) 29.146–147; printed181/PDF191; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-035

- Factor/status/class: `nakshatra` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Revati supports marriage.

- Citation: Narada Samhita (Jyotisha) 6.25; printed72/PDF82

- Edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog

- URL: https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress

- supersedes: VIVAH-035@pass3

- verification_scope: Direct1906 scan visually read; OCR/XML used only as finding aid.

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-afa6f2b46038",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Revati supports marriage.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "retained_evidence_NOT_re_read_in_pass4",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Narada Samhita (Jyotisha) 6.25; printed72/PDF82; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-003-C04-P4C01

- Factor/status/class: `lagna_shuddhi` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_inherited_context

- Revision/change: pass4 / new_split_child_pass4

- [Interp.] MC6.86: Moon not6/8; additional Moon12 occurs in cancellation6.88. Moon-only predicate; not lagna lord.

- Citation: MC 6.67,86–88

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- split_from: VIVAH-003-C04

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-003; source bundle remains authoritative.

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "MC6.86: Moon not6/8; additional Moon12 occurs in cancellation6.88. Moon-only predicate; not lagna lord.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-011"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "MC 6.67,86–88; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-003-C04-P4C02

- Factor/status/class: `lagna_shuddhi` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_inherited_context

- Revision/change: pass4 / new_split_child_pass4

- [Interp.] MC6.86: lagna lord not6/8; Moon’s weakening exception6.88 does NOT cancel this separate lagna-lord clause.

- Citation: MC 6.67,86–88

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- split_from: VIVAH-003-C04

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-003; source bundle remains authoritative.

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "MC6.86: lagna lord not6/8; Moon’s weakening exception6.88 does NOT cancel this separate lagna-lord clause.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "MC 6.67,86–88; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-036

- Factor/status/class: `apavada` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass4 / new_evidence_pass4

- [Interp.] MC6.88 cancels eighth-house Mars defect when Mars is set, in enemy sign or debilitated (our Sanskrit reading of weakening alternatives). Targets Mars8 only.

- Citation: Muhurta Chintamani 6.88

- Edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- [VQ] “नहि भवेद्भौमोऽष्टमो दोषकृ”

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "MC6.88 cancels eighth-house Mars defect when Mars is set, in enemy sign or debilitated (our Sanskrit reading of weakening alternatives). Targets Mars8 only.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-009"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Muhurta Chintamani 6.88; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-037

- Factor/status/class: `apavada` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass4 / new_evidence_pass4

- [Interp.] MC6.88 cancels sixth-house Venus defect for Venus in enemy/debilitated sign. Combust Venus is NOT explicitly included in this Venus clause.

- Citation: Muhurta Chintamani 6.88

- Edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- [VQ] “तत्षष्ठदोषोऽपि न”

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "MC6.88 cancels sixth-house Venus defect for Venus in enemy/debilitated sign. Combust Venus is NOT explicitly included in this Venus clause.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-010"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Muhurta Chintamani 6.88; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-038

- Factor/status/class: `apavada` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass4 / new_evidence_pass4

- [Interp.] MC6.88 cancels Moon12/8/6 defect when Moon is debilitated or in debilitated navamsha (Interp. alternatives). It does not name lagna lord, jamitra7, or every natal-strength test.

- Citation: Muhurta Chintamani 6.88

- Edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- [VQ] “रिःफाष्टारिदोषोऽपि न”

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "MC6.88 cancels Moon12/8/6 defect when Moon is debilitated or in debilitated navamsha (Interp. alternatives). It does not name lagna lord, jamitra7, or every natal-strength test.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-011"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Muhurta Chintamani 6.88; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-039

- Factor/status/class: `apavada` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass4 / new_evidence_pass4

- [Interp.] MC6.68 names ekargala/upagraha/vata(as typed; identity uncertain)/latta/jamitra/kartari/udaya/asta defects as cancelled by lagna endowed with Moon/Sun strength. Strength threshold and vata reading remain unverified; not a universal all-dosha cancellation.

- Citation: Muhurta Chintamani 6.68

- Edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- [VQ] “चन्द्रार्कबलोपपन्ने”

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "MC6.68 names ekargala/upagraha/vata(as typed; identity uncertain)/latta/jamitra/kartari/udaya/asta defects as cancelled by lagna endowed with Moon/Sun strength. Strength threshold and vata reading remain unverified; not a universal all-dosha cancellation.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-012"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Muhurta Chintamani 6.68; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-040

- Factor/status/class: `apavada` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass4 / new_evidence_pass4

- [Interp.] MC6.89 Mercury/Jupiter/Venus in kendra/trikona cancel named year/ayana/season/tithi/month/star/paksha/dagdha/blind/deaf/etc rising-sign groups and malefic-Moon navamsha defect. Lists are source-local families, not cancellation of every rule in other books.

- Citation: Muhurta Chintamani 6.89

- Edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- [VQ] “विद्गुरुसितेष्विह केन्द्रकोणे”

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "MC6.89 Mercury/Jupiter/Venus in kendra/trikona cancel named year/ayana/season/tithi/month/star/paksha/dagdha/blind/deaf/etc rising-sign groups and malefic-Moon navamsha defect. Lists are source-local families, not cancellation of every rule in other books.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Muhurta Chintamani 6.89; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-041

- Factor/status/class: `apavada` / `P` / `jyotisha`

- Record/atomicity: source_excerpt_evidence / non_atomic_or_unresolved_source_excerpt

- Revision/change: pass4 / new_evidence_pass4

- [Interp.] MC6.90–91 contain additional cancellation/yield claims with different guarded planetary placements. Their relation to every explicit prohibition is not fully bounded; retain separate claims, not universal priority.

- Citation: Muhurta Chintamani 6.90–91

- Edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- [VQ] “दुर्मुहूर्तांशदोषाः”

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "MC6.90–91 contain additional cancellation/yield claims with different guarded planetary placements. Their relation to every explicit prohibition is not fully bounded; retain separate claims, not universal priority.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Muhurta Chintamani 6.90–91; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-042

- Factor/status/class: `apavada` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass4 / new_evidence_pass4

- [Interp.] Piyushadhara on6.102 expressly invokes specific injunction overriding general shastra when qualifying godhuli exemptions6.100. In THIS commentary profile the specific Moon/Mars/weekday restrictions still require attention; no cross-work universal hierarchy inferred.

- Citation: Muhurta Chintamani with Piyushadhara and Pitambara 6.102 commentary printed418–419/PDF472–473

- Edition: Govinda Piyushadhara Sanskrit / Kedardatt Joshi Pitambara Hindi; existing scan witness; printed417–419/PDF471–473 directly read

- URL: https://archive.org/details/muhurta-chintamani-kedar-datt-joshi

- [TRANSCRIBED] “विशेषविधेः”

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-0419bfa16636",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Piyushadhara on6.102 expressly invokes specific injunction overriding general shastra when qualifying godhuli exemptions6.100. In THIS commentary profile the specific Moon/Mars/weekday restrictions still require attention; no cross-work universal hierarchy inferred.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-013"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Muhurta Chintamani with Piyushadhara and Pitambara 6.102 commentary printed418–419/PDF472–473; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-043

- Factor/status/class: `lagna_shuddhi` / `T` / `jyotisha`

- Record/atomicity: source_excerpt_evidence / non_atomic_or_unresolved_source_excerpt

- Revision/change: pass4 / new_evidence_pass4

- [Interp.] Pitambara Hindi6.102: at godhuli Moon1/6/8 harmful to bride; Mars1/7/8 harmful to groom; Moon11/2/3 favourable. This lookup is the Hindi commentary, not a merged rule from every godhuli source.

- Citation: Muhurta Chintamani with Piyushadhara and Pitambara Pitambara on6.102 printed419/PDF473

- Edition: Govinda Piyushadhara Sanskrit / Kedardatt Joshi Pitambara Hindi; existing scan witness; printed417–419/PDF471–473 directly read

- URL: https://archive.org/details/muhurta-chintamani-kedar-datt-joshi

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-0419bfa16636",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Pitambara Hindi6.102: at godhuli Moon1/6/8 harmful to bride; Mars1/7/8 harmful to groom; Moon11/2/3 favourable. This lookup is the Hindi commentary, not a merged rule from every godhuli source.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-013"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Muhurta Chintamani with Piyushadhara and Pitambara Pitambara on6.102 printed419/PDF473; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-044

- Factor/status/class: `vara` / `T` / `jyotisha`

- Record/atomicity: source_excerpt_evidence / non_atomic_or_unresolved_source_excerpt

- Revision/change: pass4 / new_evidence_pass4

- [Interp.] Pitambara Hindi6.102 says Thursday godhuli AFTER sunset good (before sunset ardhayama adverse), Saturday godhuli BEFORE sunset good (after sunset kulika adverse). Quantified local endpoints/ardhayama conversion not supplied here.

- Citation: Muhurta Chintamani with Piyushadhara and Pitambara Pitambara on6.102 printed419/PDF473

- Edition: Govinda Piyushadhara Sanskrit / Kedardatt Joshi Pitambara Hindi; existing scan witness; printed417–419/PDF471–473 directly read

- URL: https://archive.org/details/muhurta-chintamani-kedar-datt-joshi

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-0419bfa16636",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Pitambara Hindi6.102 says Thursday godhuli AFTER sunset good (before sunset ardhayama adverse), Saturday godhuli BEFORE sunset good (after sunset kulika adverse). Quantified local endpoints/ardhayama conversion not supplied here.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-013"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Muhurta Chintamani with Piyushadhara and Pitambara Pitambara on6.102 printed419/PDF473; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-045

- Factor/status/class: `masa` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass4 / new_evidence_pass4

- [Interp.] Raman p101 rejects months other than four good and two ordinary months, then reports conditional Pausha/Chaitra alternatives. Lunar-month frame stated explicitly by Raman; not Nirnayasindhu solar-month normalization.

- Citation: Muhurtha (B.V.Raman) IX printed101/PDF94

- Edition: 1948 first-edition catalog witness; physical scan pagination as given, imprint not newly title-page collated

- URL: https://archive.org/details/in.ernet.dli.2015.128092

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-d3220a9f9768",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Raman p101 rejects months other than four good and two ordinary months, then reports conditional Pausha/Chaitra alternatives. Lunar-month frame stated explicitly by Raman; not Nirnayasindhu solar-month normalization.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-014",
    "P4-EDGE-015"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Muhurtha (B.V.Raman) IX printed101/PDF94; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-046

- Factor/status/class: `apavada` / `P` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass4 / new_evidence_pass4

- [Interp.] Nirnayasindhu explicitly gives Grhyasutra prescriptions priority for the historical dvija category in its month discussion, assigning differing Jyotisha month prescriptions to other named categories. Source’s historical classification, not a modern caste-selection recommendation; no universal hierarchy outside this discussion.

- Citation: Nirnayasindhu III Vivaha-masa-nirnaya, Grhyasutra/Jyotisha reconciliation

- Edition: TransLiteral III Vivaha-masa-nirnaya; print edition/page U; quoted authorities not independently verified originals

- URL: https://www.transliteral.org/pages/z130726005726/view

- [VQ] “गृह्यसूत्राणांद्विजपरत्वेन”

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-7282e6a53f82",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Nirnayasindhu explicitly gives Grhyasutra prescriptions priority for the historical dvija category in its month discussion, assigning differing Jyotisha month prescriptions to other named categories. Source’s historical classification, not a modern caste-selection recommendation; no universal hierarchy outside this discussion.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [
    "P4-EDGE-016"
  ],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Nirnayasindhu III Vivaha-masa-nirnaya, Grhyasutra/Jyotisha reconciliation; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-047

- Factor/status/class: `scope` / `P` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass4 / new_evidence_pass4

- [Interp.] Nirnayasindhu construes the all-time-marriage saying as asura and related historical marriage types, citing Grhyaparishishta; this is a nibandha interpretation, not replacement of Asvalayana1.4.2 wording or authorization of coercive/illegal marriage.

- Citation: Nirnayasindhu III Vivaha-masa-nirnaya, sarvakalameke interpretation

- Edition: TransLiteral III Vivaha-masa-nirnaya; print edition/page U; quoted authorities not independently verified originals

- URL: https://www.transliteral.org/pages/z130726005726/view

- [VQ] “तदासुरादिविवाहविषयम्”

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-7282e6a53f82",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Nirnayasindhu construes the all-time-marriage saying as asura and related historical marriage types, citing Grhyaparishishta; this is a nibandha interpretation, not replacement of Asvalayana1.4.2 wording or authorization of coercive/illegal marriage.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Nirnayasindhu III Vivaha-masa-nirnaya, sarvakalameke interpretation; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### VIVAH-048

- Factor/status/class: `masa` / `P` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass4 / new_evidence_pass4

- [Interp.] Nirnayasindhu concluding parenthesis says masah saurah and cites solar month for vivaha and related rites. Keep this month-system discriminator separate from Raman’s explicitly lunar months; exact conversion/name correspondence not reconstructed here.

- Citation: Nirnayasindhu III Vivaha-masa-nirnaya concluding Sanskrit parenthesis

- Edition: TransLiteral III Vivaha-masa-nirnaya; print edition/page U; quoted authorities not independently verified originals

- URL: https://www.transliteral.org/pages/z130726005726/view

- [VQ] “मासाः सौराः”

- execution_status: research_only_scope_compilation_required

- Scope contract:
```json
{
  "source_profile_id": "WITNESS-7282e6a53f82",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Nirnayasindhu concluding parenthesis says masah saurah and cites solar month for vivaha and related rites. Keep this month-system discriminator separate from Raman’s explicitly lunar months; exact conversion/name correspondence not reconstructed here.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "review_boundary": "Nirnayasindhu III Vivaha-masa-nirnaya concluding Sanskrit parenthesis; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


## Unindexed factors

chandra_bala, karana, lagna, guru_shukra_asta, adhika_masa, kharmas, holashtak, pitru_paksha, chaturmas, bhadra, hora, choghadiya, rahu_kala, yamaganda, gulika, dur_muhurta, dwi_tri_pushkara, ganda_moola, eclipses, chandra_vasa, age, calendar_recording, deity, disha_shool, event_relative_day, procedure, ritual_direction, sequence, time_of_day; absence is not permission.
