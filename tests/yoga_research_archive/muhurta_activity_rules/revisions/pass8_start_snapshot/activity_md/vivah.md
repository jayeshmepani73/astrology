# Vivaha / marriage

Election for the ceremony; matching/kuta is a separate dependency, not a substitute for election.

Revision pass7d (2026-11-13 17:45 IST). Each record shows its own last revision. P=typed witness, T=visually checked scan, W=unverified. VQ/TRANSCRIBED are literal short quotations; Interp. is our reading. No full classifier certificate. Pair-support tags here are research tags; the architecture build reads architecture/pair_support_tags.json.

## Applicability / exceptions / precedence

See application_scope_pass6.json + application_scope_pass7.json, precedence_pass6.json + precedence_pass7.json, blocker_resolution_pass7.json, conflicts_pass7.json + conflicts_pass7d.json. Records flagged general_rule_* are general-scope only. Source-local exceptions do not establish cross-book priority.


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

- [VQ] “रिक्ताऽमारहिततिथौ शुभेऽह्नि वैश्व”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: verse names the activity: "शुभो विवाहः"

- source_activity_pair_support_revision: pass7c

- supersedes: VIVAH-002@pass3

- pass7c_quote_locator: MC 6.55 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- Scope contract (pass4):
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

- [VQ] “ज्येष्ठापौष्णभसार्पभान्त्यघटिकायुग्मं च मूलाश्विनी”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: MC section heading names the activity: "विवाहप्रकरणम् ६"; quote is a pada of the cited verse

- source_activity_pair_support_revision: pass7c

- supersedes: VIVAH-004@pass3

- pass7c_quote_locator: MC 6.43 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- pass7c_note: record summarises defects across 6.43–110; quote covers the first (gandanta) clause only

- Scope contract (pass4):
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

- [VQ] “वर्ज्याः शुभेऽथो विषनाडिका ध्रुवाः”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: MC section heading names the activity: "विवाहप्रकरणम् ६"; quote is a pada of the cited verse

- source_activity_pair_support_revision: pass7c

- supersedes: VIVAH-005@pass3

- pass7c_quote_locator: MC 6.51 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- Scope contract (pass4):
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

- [VQ] “नश्यन्ति विद्गुरुसितेष्विह केन्द्रकोणे”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: MC section heading names the activity: "विवाहप्रकरणम् ६"; quote is a pada of the cited verse

- source_activity_pair_support_revision: pass7c

- supersedes: VIVAH-006@pass3

- pass7c_quote_locator: MC 6.89 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- Scope contract (pass4):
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

- [VQ] “बुधे चाभिजित्स्यात्”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: MC section heading names the activity: "विवाहप्रकरणम् ६"; quote is a pada of the cited verse

- source_activity_pair_support_revision: pass7c

- supersedes: VIVAH-007@pass3

- pass7c_quote_locator: MC 6.54 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- pass7c_note: 6.54 ends "मुहूर्ता निषिद्धाः"

- Scope contract (pass4):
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

- Context quote (pass7c) [VQ] “गोधूलिः सा मुनिभिरुदिता सर्वकार्येषु शस्ता”

- source_activity_pair_support: general_rule_all_acts_scope_stated_by_source

- source_activity_pair_support_basis: verse states its own scope "सर्वकार्येषु" (all acts); 6.101 also "सकलशुभे कार्यादौ"; it stands in the vivaha chapter but is not limited to marriage by the text

- source_activity_pair_support_revision: pass7c

- supersedes: VIVAH-009@pass3

- pass7c_quote_locator: MC 6.100 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- Scope contract (pass4):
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

- [TRANSCRIBED] “The following yogas should be rejected: Vyatipata, Dhruva, Mrityu, Ganda, Vajra, Sula, Vishkambha, Atiganda, Vyaghata, and Parigha.”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: Raman section/running head names the activity: "TIME FOR MARRIAGE" (printed p.101; text continues on p.102)

- source_activity_pair_support_revision: pass7c

- supersedes: VIVAH-013@pass3

- pass7c_quote_locator: Raman, Muhurtha 1948, printed p.102 (sources/raman.pdf pdf 95, page image)

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: quote names the activity: "marriage and Upanayana ceremonies" (modern website)

- source_activity_pair_support_revision: pass7b

- supersedes: VIVAH-014@pass3

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: quote names the activity: "विवाहे"

- source_activity_pair_support_revision: pass7b

- supersedes: VIVAH-015@pass3

- Scope contract (pass4):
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

- [TRANSCRIBED] “from the 11th day (dark half) to New Moon”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: Raman section/running head names the activity: "TIME FOR MARRIAGE" (printed p.101; text continues on p.102)

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-011

- supersedes: VIVAH-011-C01@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-011; source bundle remains authoritative.

- pass7c_quote_locator: Raman, Muhurtha 1948, printed p.101 (sources/raman.pdf pdf 94, page image)

- Scope contract (pass4):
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

- [TRANSCRIBED] “Riktha Thithis”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: Raman section/running head names the activity: "TIME FOR MARRIAGE" (printed p.101; text continues on p.102)

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-011

- supersedes: VIVAH-011-C02@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-011; source bundle remains authoritative.

- pass7c_quote_locator: Raman, Muhurtha 1948, printed p.101 (sources/raman.pdf pdf 94, page image)

- Scope contract (pass4):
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

- [TRANSCRIBED] “8th, 12th, and 6th, should be rejected.”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: Raman section/running head names the activity: "TIME FOR MARRIAGE" (printed p.101; text continues on p.102)

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-011

- supersedes: VIVAH-011-C03@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-011; source bundle remains authoritative.

- pass7c_quote_locator: Raman, Muhurtha 1948, printed p.101 (sources/raman.pdf pdf 94, page image)

- Scope contract (pass4):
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

- [TRANSCRIBED] “The best lunar days are the 2nd, 3rd, 5th, 7th, 10th, 11th and 13th (of the bright half).”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: Raman section/running head names the activity: "TIME FOR MARRIAGE" (printed p.101; text continues on p.102)

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-011

- supersedes: VIVAH-011-C04@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-011; source bundle remains authoritative.

- pass7c_quote_locator: Raman, Muhurtha 1948, printed p.101 (sources/raman.pdf pdf 94, page image)

- Scope contract (pass4):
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

- [TRANSCRIBED] “Monday, Wednesday, Thursday and Friday are the best.”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: Raman section/running head names the activity: "TIME FOR MARRIAGE" (printed p.101; text continues on p.102)

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-012

- supersedes: VIVAH-012-C01@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-012; source bundle remains authoritative.

- pass7c_quote_locator: Raman, Muhurtha 1948, printed p.101 (sources/raman.pdf pdf 94, page image)

- Scope contract (pass4):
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

- [TRANSCRIBED] “Sunday and Saturday are”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: Raman section/running head names the activity: "TIME FOR MARRIAGE" (printed p.101; text continues on p.102); sentence ends "middling." on p.102

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-012

- supersedes: VIVAH-012-C02@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-012; source bundle remains authoritative.

- pass7c_quote_locator: Raman, Muhurtha 1948, printed p.101–102 (sources/raman.pdf pdf 94, page image)

- Scope contract (pass4):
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

- [TRANSCRIBED] “And Tuesday should be invariably rejected.”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: Raman section/running head names the activity: "TIME FOR MARRIAGE" (printed p.101; text continues on p.102)

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-012

- supersedes: VIVAH-012-C03@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-012; source bundle remains authoritative.

- pass7c_quote_locator: Raman, Muhurtha 1948, printed p.102 (sources/raman.pdf pdf 95, page image)

- Scope contract (pass4):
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

- [VQ] “लग्नाच्चन्द्रान्मदनभवनगे खेटे न स्यादिह परिणयनम्”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: verse names the activity: "न स्यादिह परिणयनम्"

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-003

- supersedes: VIVAH-003-C01@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-003; source bundle remains authoritative.

- pass7c_quote_locator: MC 6.67 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- Scope contract (pass4):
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

- [VQ] “मृतौ ग्लौर्लग्नेट्शुभाराश्च”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: MC section heading names the activity: "विवाहप्रकरणम् ६"; quote is a pada of the cited verse

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-003

- supersedes: VIVAH-003-C02@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-003; source bundle remains authoritative.

- pass7c_quote_locator: MC 6.86 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- pass7c_note: exception 6.88 "भौमेऽस्ते रिपुनीचगे नहि भवेद्भौमोऽष्टमो दोषकृ"

- Scope contract (pass4):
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

- [VQ] “लग्नेट् कविर्ग्लौश्च रिपौ”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: MC section heading names the activity: "विवाहप्रकरणम् ६"; quote is a pada of the cited verse

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-003

- supersedes: VIVAH-003-C03@pass3

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-003; source bundle remains authoritative.

- pass7c_quote_locator: MC 6.86 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- Scope contract (pass4):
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

- Context quote (pass7c) [VQ] “udag.ayana.āpūryamāṇa.pakṣe.kalyāṇe.nakṣatre.caula.karma.upanayana.godāna.vivāhāḥ”

- source_activity_pair_support: contextual_activity

- source_activity_pair_support_basis: sutra names the activity in a list of four rites: "caula.karma.upanayana.godāna.vivāhāḥ"

- source_activity_pair_support_revision: pass7c

- supersedes: VIVAH-016@pass3

- pass7c_quote_locator: AGS 1.4.1 (GRETIL typed e-text)

- Scope contract (pass4):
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

- Context quote (pass7c) [VQ] “udag.ayana.āpūryamāṇa.pakṣe.kalyāṇe.nakṣatre.caula.karma.upanayana.godāna.vivāhāḥ”

- source_activity_pair_support: contextual_activity

- source_activity_pair_support_basis: sutra names the activity in a list of four rites: "caula.karma.upanayana.godāna.vivāhāḥ"

- source_activity_pair_support_revision: pass7c

- supersedes: VIVAH-017@pass3

- pass7c_quote_locator: AGS 1.4.1 (GRETIL typed e-text)

- Scope contract (pass4):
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

- Context quote (pass7c) [VQ] “udag.ayana.āpūryamāṇa.pakṣe.kalyāṇe.nakṣatre.caula.karma.upanayana.godāna.vivāhāḥ”

- source_activity_pair_support: contextual_activity

- source_activity_pair_support_basis: sutra names the activity in a list of four rites: "caula.karma.upanayana.godāna.vivāhāḥ"

- source_activity_pair_support_revision: pass7c

- supersedes: VIVAH-018@pass3

- pass7c_quote_locator: AGS 1.4.1 (GRETIL typed e-text)

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: quote names the activity: "vivāham"

- source_activity_pair_support_revision: pass7b

- supersedes: VIVAH-019@pass3

- Scope contract (pass4):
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

- Context quote (pass7c) [VQ] “atha.khalu.ucca.avacā.jana.pada.dharmā.grāma.dharmāś.ca.tān.vivāhe.pratīyāt”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: sutra names the activity: "tān.vivāhe.pratīyāt"

- source_activity_pair_support_revision: pass7c

- supersedes: VIVAH-020@pass3

- pass7c_quote_locator: AGS 1.7.1 (GRETIL)

- Scope contract (pass4):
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

- Context quote (pass7c) [VQ] “pañcasu.bahiḥ.śālāyām.vivāhe.cūḍā.karaṇa.upanayane.keśa.ante.sīmanta.unnayana.iti”

- source_activity_pair_support: contextual_activity

- source_activity_pair_support_basis: sutra names the activity in a list of five rites

- source_activity_pair_support_revision: pass7c

- supersedes: VIVAH-021@pass3

- pass7c_quote_locator: ŚGS 1.5.2 (GRETIL)

- Scope contract (pass4):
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

- Revision/change: pass7d / changed_pass7d

- [Interp.] VVS 27.5: the birth star ("जन्मधिष्ण्यम्") is auspicious for chaula, annaprashana, vratabandha and coronation, "शुभं त्वनिष्टं सततं विवाहसीमन्तयात्रादिषु मंगलेषु" — but always inauspicious (अनिष्टं) in marriage, simanta, travel and similar auspicious acts; preserve named scope.

- Citation: VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42

- Edition: VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U

- URL: https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

- [TRANSCRIBED] “शुभं त्वनिष्टं सततं विवाहसीमन्तयात्रादिषु मंगलेषु।।५।।”

- Context quote (pass7c) [TRANSCRIBED] “शुभं त्वनिष्टं सततं विवाहसीमन्तयात्रादिषु मंगलेषु।।५।।”

- source_activity_pair_support: contextual_activity

- source_activity_pair_support_basis: verse names the activity in a list: "विवाहसीमन्तयात्रादिषु मंगलेषु"

- source_activity_pair_support_revision: pass7c

- supersedes: VIVAH-022@pass3

- pass7c_quote_locator: Vriddha Vasishtha Samhita (Raina vol.2) 27.5, printed p.28 (sources/pass2/vasishtha2.pdf pdf 42, page image)

- pass7c_quote_conflict: QUOTE: existing record quote "निन्द्यं" is NOT on the cited page; the verse reads "शुभं त्वनिष्टं सततं" (अनिष्टं, "inauspicious"); the sense (birth star inauspicious) agrees with the record, the quoted word does not

- pass7c_quote_conflict_status: corrected_in_pass7d

- pass7d_source_local_copy: sources/pass7c/transcriptions_pass7c.txt

- pass7d changes (before values kept in rules.json pass7d_history): change_status, interpretation, quote, revision

- Scope contract (pass4):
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

- [TRANSCRIBED] “In marriage and Upanayanam, Roga and Mrityu panchka should be avoided.”

- source_activity_pair_support: contextual_activity

- source_activity_pair_support_basis: sentence names the activity with one other ("In marriage and Upanayanam")

- source_activity_pair_support_revision: pass7c

- supersedes: VIVAH-023@pass3

- pass7c_quote_locator: Raman, Muhurtha 1948, printed p.21 (sources/raman.pdf pdf 26, page image)

- pass7c_note: the remainder numbers (Roga 8, Mrityu 1) are not on p.21; only the activity mapping is

- Scope contract (pass4):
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

- [TRANSCRIBED] “In marriage and Upanayanam, Roga and Mrityu panchka should be avoided.”

- source_activity_pair_support: contextual_activity

- source_activity_pair_support_basis: sentence names the activity with one other ("In marriage and Upanayanam")

- source_activity_pair_support_revision: pass7c

- supersedes: VIVAH-024@pass3

- pass7c_quote_locator: Raman, Muhurtha 1948, printed p.21 (sources/raman.pdf pdf 26, page image)

- pass7c_note: the remainder numbers (Roga 8, Mrityu 1) are not on p.21; only the activity mapping is

- Scope contract (pass4):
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

- [TRANSCRIBED] “But it is inauspicious for war, sexual union, shaving, taking medical treatment, travel and marriage.”

- source_activity_pair_support: contextual_activity

- source_activity_pair_support_basis: sentence names the activity in a list; the preceding sentence lists "nuptials" as favourable (ambiguity kept as in the record)

- source_activity_pair_support_revision: pass7c

- supersedes: VIVAH-025@pass3

- pass7c_quote_locator: Raman, Muhurtha 1948, printed p.22 (sources/raman.pdf pdf 27, page image)

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: quote names the activity: "शुभो विवाहः"

- source_activity_pair_support_revision: pass7b

- split_from: VIVAH-001

- supersedes: VIVAH-001-P3C01@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-001. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: quote names the activity: "शुभो विवाहः"

- source_activity_pair_support_revision: pass7b

- split_from: VIVAH-001

- supersedes: VIVAH-001-P3C02@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-001. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- [VQ] “उपग्रहर्क्षं कुरुबाह्लिकेषु”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: MC section heading names the activity: "विवाहप्रकरणम् ६"; quote is a pada of the cited verse

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-008

- supersedes: VIVAH-008-P3C01@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-008. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- pass7c_quote_locator: MC 6.69 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- Scope contract (pass4):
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

- [VQ] “कलिङ्गवङ्गेषु च पातितं भम्”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: MC section heading names the activity: "विवाहप्रकरणम् ६"; quote is a pada of the cited verse

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-008

- supersedes: VIVAH-008-P3C02@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-008. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- pass7c_quote_locator: MC 6.69 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- Scope contract (pass4):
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

- [VQ] “सौराष्ट्रशाल्वेषु च लत्तितं मं”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: MC section heading names the activity: "विवाहप्रकरणम् ६"; quote is a pada of the cited verse

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-008

- supersedes: VIVAH-008-P3C03@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-008. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- pass7c_quote_locator: MC 6.69 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- Scope contract (pass4):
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

- [VQ] “त्यजेत्तु विद्धं किल सर्व देशे”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: MC section heading names the activity: "विवाहप्रकरणम् ६"; quote is a pada of the cited verse

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-008

- supersedes: VIVAH-008-P3C04@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-008. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- pass7c_quote_locator: MC 6.69 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- Scope contract (pass4):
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

- [TRANSCRIBED] “The Lunar months of Magha, Phalguna, Vaisakha and Jyeshta are good. Kartika and Margasira are ordinary.”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: Raman section/running head names the activity: "TIME FOR MARRIAGE" (printed p.101; text continues on p.102)

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-010

- supersedes: VIVAH-010-P3C01@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-010. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- pass7c_quote_locator: Raman, Muhurtha 1948, printed p.101 (sources/raman.pdf pdf 94, page image)

- Scope contract (pass4):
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

- [TRANSCRIBED] “Some sages opine that marriages can be celebrated in Pushya and Chaitra provided the Sun is in Capricorn and Aries respectively.”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: sentence names marriage ("marriages can be celebrated"); Pushya = Pausha month

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-010

- supersedes: VIVAH-010-P3C02@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-010. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- pass7c_quote_locator: Raman, Muhurtha 1948, printed p.101 (sources/raman.pdf pdf 94, page image)

- Scope contract (pass4):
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

- [TRANSCRIBED] “Some sages opine that marriages can be celebrated in Pushya and Chaitra provided the Sun is in Capricorn and Aries respectively.”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: sentence names marriage ("marriages can be celebrated")

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-010

- supersedes: VIVAH-010-P3C03@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-010. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- pass7c_quote_locator: Raman, Muhurtha 1948, printed p.101 (sources/raman.pdf pdf 94, page image)

- Scope contract (pass4):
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

- [TRANSCRIBED] “a Tamilian would not mind marriage being performed in the lunar month of Ashadha (provided the Sun has not entered Cancer).”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: sentence names marriage

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-010

- supersedes: VIVAH-010-P3C04@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-010. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- pass7c_quote_locator: Raman, Muhurtha 1948, printed p.101 (sources/raman.pdf pdf 94, page image)

- Scope contract (pass4):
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

- [TRANSCRIBED] “But strong objection is taken to this by people living in Andhra and Karnataka.”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: Raman section/running head names the activity: "TIME FOR MARRIAGE" (printed p.101; text continues on p.102); "this" = Ashadha marriage in the preceding sentence

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-010

- supersedes: VIVAH-010-P3C05@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-010. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- pass7c_quote_locator: Raman, Muhurtha 1948, printed p.101 (sources/raman.pdf pdf 94, page image)

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- scan_image: sources/pass3/scan_checks/Ganapati_pdf14.png

- supersedes: VIVAH-026@pass3

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- supersedes: VIVAH-027@pass3

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- supersedes: VIVAH-028@pass3

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- supersedes: VIVAH-029@pass3

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- supersedes: VIVAH-030@pass3

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- supersedes: VIVAH-031@pass3

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- scan_image: sources/pass3/scan_checks/Narada_pdf191.png

- supersedes: VIVAH-032@pass3

- verification_scope: Direct1906 scan visually read; OCR/XML used only as finding aid.

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- scan_image: sources/pass3/scan_checks/Narada_pdf191.png

- supersedes: VIVAH-033@pass3

- verification_scope: Direct1906 scan visually read; OCR/XML used only as finding aid.

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- scan_image: sources/pass3/scan_checks/Narada_pdf191.png

- supersedes: VIVAH-034@pass3

- verification_scope: Direct1906 scan visually read; OCR/XML used only as finding aid.

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- scan_image: sources/pass3/scan_checks/Narada_pdf82.png

- supersedes: VIVAH-035@pass3

- verification_scope: Direct1906 scan visually read; OCR/XML used only as finding aid.

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- [VQ] “कविर्ग्लौश्च रिपौ मृतौ ग्लौर्”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: MC section heading names the activity: "विवाहप्रकरणम् ६"; quote is a pada of the cited verse

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-003-C04

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-003; source bundle remains authoritative.

- execution_status: research_only_scope_compilation_required

- pass7c_quote_locator: MC 6.86 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- Scope contract (pass4):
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

- [VQ] “लग्नेट् कविर्ग्लौश्च रिपौ मृतौ ग्लौर्लग्नेट्”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: MC section heading names the activity: "विवाहप्रकरणम् ६"; quote is a pada of the cited verse

- source_activity_pair_support_revision: pass7c

- split_from: VIVAH-003-C04

- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-003; source bundle remains authoritative.

- execution_status: research_only_scope_compilation_required

- pass7c_quote_locator: MC 6.86 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- commentary_layer: Govinda Piyushadhara Sanskrit

- scan_image: sources/pass4/scan_checks/Piyushadhara_pdf473_precedence.png

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- commentary_layer: Pitambara Hindi

- scan_image: sources/pass4/scan_checks/Piyushadhara_pdf473_detail.png

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- commentary_layer: Pitambara Hindi

- scan_image: sources/pass4/scan_checks/Piyushadhara_pdf473_detail.png

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- scan_image: sources/pass2/scan_checks/Raman_pdf94.png

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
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


### VIVAH-049

- Factor/status/class: `masa` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Month opinions are attributed and divergent: Vatsya (reading U), Mandavya's pupils exclude the woman's ritu(?) month, Parashara rejects Chaitra as causing misfortune to women, and some dvijas call the four months from Ashadha auspicious. Recorded as attributed opinions; no winner stated in this verse.

- Citation: Vivahapatala (Varahamihira) VP_16

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “caitraṃ projjhya parāśāro kathayate durbhāgyadaṃ yoṣitāṃ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Month opinions are attributed and divergent: Vatsya (reading U), Mandavya's pupils exclude the woman's ritu(?) month, Parashara rejects Chaitra as causing misfortune to women, and some dvijas call the four months from Ashadha auspicious. Recorded as attributed opinions; no winner stated in this verse.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-004"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-050

- Factor/status/class: `masa` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Some dvijas (kaiś cit) declare the four months beginning with Ashadha auspicious for marriage. CONFLICTS with VP_74 (no marriage while Hari sleeps / in dakshinayana) — kept unresolved.

- Citation: Vivahapatala (Varahamihira) VP_16

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “āṣāḍhādicatuṣṭayena śubhadaṃ kaiś cit pradiṣṭaṃ dvijaiḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Some dvijas (kaiś cit) declare the four months beginning with Ashadha auspicious for marriage. CONFLICTS with VP_74 (no marriage while Hari sleeps / in dakshinayana) — kept unresolved.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-051

- Factor/status/class: `paksha` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Shukla paksha is called best, and also the first third of the dark fortnight (asita). Third-part endpoint convention (tithi count vs time) not defined.

- Citation: Vivahapatala (Varahamihira) VP_17

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “śreṣṭhaṃ pakṣam uṣanti śuklam asitasyādyaṃ tribhāgaṃ tathā”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Shukla paksha is called best, and also the first third of the dark fortnight (asita). Third-part endpoint convention (tithi count vs time) not defined.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-052

- Factor/status/class: `tithi` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Avoid rikta tithis; remaining tithis auspicious (in the context of this verse).

- Citation: Vivahapatala (Varahamihira) VP_17

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “riktāṃ projjhya tithiṃ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Avoid rikta tithis; remaining tithis auspicious (in the context of this verse).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-001"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-053

- Factor/status/class: `ayana` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Avoid the junction (sandhi) of the two ayanas. Width of the sandhi not stated here.

- Citation: Vivahapatala (Varahamihira) VP_17

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “tv ayanayoḥ sandhiṃ ca”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Avoid the junction (sandhi) of the two ayanas. Width of the sandhi not stated here.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-054

- Factor/status/class: `vara` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Days of the fiery (malefic) planets bring quarrel; benefic days bring affection. Some want Saturday (stability); Monday is said to bring a co-wife. Attributed variants, no winner. CONFLICTS with VP_74 listing Sun/Mon/Mars/Sat days as inauspicious.

- Citation: Vivahapatala (Varahamihira) VP_18

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “kaiścit stharyam uṣanti sauradivase cāndre samāpatnikam”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Days of the fiery (malefic) planets bring quarrel; benefic days bring affection. Some want Saturday (stability); Monday is said to bring a co-wife. Attributed variants, no winner. CONFLICTS with VP_74 listing Sun/Mon/Mars/Sat days as inauspicious.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-004"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-055

- Factor/status/class: `nakshatra` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Marriage stars: Mrigashira, Magha, Hasta, Anuradha (mitra), the Uttaras, Svati (svasana), Mula (nirrti), Revati (pusha), Rohini (dhatr). Mula and Magha inclusion differs from several later lists — compare, do not merge.

- Citation: Vivahapatala (Varahamihira) VP_19

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “mṛgaśirasi maghāyāṃ hastamitrottarāsu svasananirṛtipūṣādhātṛdeveṣu coḍhā”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Marriage stars: Mrigashira, Magha, Hasta, Anuradha (mitra), the Uttaras, Svati (svasana), Mula (nirrti), Revati (pusha), Rohini (dhatr). Mula and Magha inclusion differs from several later lists — compare, do not merge.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-001"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-056

- Factor/status/class: `nakshatra` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Forbidden: the four from Ardra (Ardra, Punarvasu, Pushya, Ashlesha) with Krittika (agneya) and Bharani (yamya) give widowhood; the rest (not listed in VP_19) give lasting faults, grief, death, disease.

- Citation: Vivahapatala (Varahamihira) VP_20

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “ārdrādye bhacatuṣṭaye vidhavatā sāgneyayāmye smṛtā”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Forbidden: the four from Ardra (Ardra, Punarvasu, Pushya, Ashlesha) with Krittika (agneya) and Bharani (yamya) give widowhood; the rest (not listed in VP_19) give lasting faults, grief, death, disease.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-001"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-057

- Factor/status/class: `tara_bala` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Tara: results follow the names of the taras counted from the birth star; Moon in upachaya, 1st or 7th gives fortune. Counting origin (bride/groom) not stated in this verse.

- Citation: Vivahapatala (Varahamihira) VP_21

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “prītir janmasu tārakāsu parataḥ sañjñānurūpaṃ phalam”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Tara: results follow the names of the taras counted from the birth star; Moon in upachaya, 1st or 7th gives fortune. Counting origin (bride/groom) not stated in this verse.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-058

- Factor/status/class: `chandra_bala` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Moon in upachaya houses, or 1st or 7th, gives saubhagya and happiness. Reference point (janma rashi of which party) not stated here; VP_86 separately requires Moon gochara purity for the bride and Sun for the groom.

- Citation: Vivahapatala (Varahamihira) VP_21

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “candre copacayā ''dyasaptamagate saubhāgyasaukhyāptayaḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Moon in upachaya houses, or 1st or 7th, gives saubhagya and happiness. Reference point (janma rashi of which party) not stated here; VP_86 separately requires Moon gochara purity for the bride and Sun for the groom.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-003"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-059

- Factor/status/class: `karana` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Harita, Babhru and Devala: all karanas except Vishti are praised for marriage.

- Citation: Vivahapatala (Varahamihira) VP_22

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “viṣṭi vinā 'nyat karaṇaṃ praśastam”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Harita, Babhru and Devala: all karanas except Vishti are praised for marriage.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-001"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-060

- Factor/status/class: `other_doshas` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Garga: the muhurtas (kshanas) named after nakshatra lords give results equal to those nakshatras. Muhurta table not given in this verse.

- Citation: Vivahapatala (Varahamihira) VP_22

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “nakṣatratulyaṃ phalam āha gargaḥ kṣeṇeṣu nakṣatrapasañjñiteṣu”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Garga: the muhurtas (kshanas) named after nakshatra lords give results equal to those nakshatras. Muhurta table not given in this verse.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-061

- Factor/status/class: `apavada` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] PRECEDENCE (attributed, conflicting): Parashara ranks strength tithi<day<karana<star<lagna in increasing order; Gargas say tithi is strong; Bhaguri says day is stronger than karana; Bhrigu says star stronger than day and karana; Jivasharma says lagna (udaya) strength. Five authority opinions recorded verbatim, NOT resolved.

- Citation: Vivahapatala (Varahamihira) VP_23

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “tithidinakaraṇarkṣalagnavīryaṃ paricayam āha parāśaraḥ krameṇa”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "PRECEDENCE (attributed, conflicting): Parashara ranks strength tithi<day<karana<star<lagna in increasing order; Gargas say tithi is strong; Bhaguri says day is stronger than karana; Bhrigu says star stronger than day and karana; Jivasharma says lagna (udaya) strength. Five authority opinions recorded verbatim, NOT resolved.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-062

- Factor/status/class: `other_doshas` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] When karana, star or tithi is half-elapsed they do not give their own result; in equal case results follow quarter-division of karana, tithi, day and lagna in sequence (reading obscure; Interp. U).

- Citation: Vivahapatala (Varahamihira) VP_24

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “karaṇabhatithayo 'rdhabhuktabhogāḥ svaphalakarā na bhavanti”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "When karana, star or tithi is half-elapsed they do not give their own result; in equal case results follow quarter-division of karana, tithi, day and lagna in sequence (reading obscure; Interp. U).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-063

- Factor/status/class: `lagna_shuddhi` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Planet placements for the marriage lagna: benefics avoid 12th, 7th, 8th; Venus also avoids 3rd and 6th; Moon placed in 3rd, 2nd or 11th; malefics in 3rd, 6th, 8th, 11th, but Mars not in 8th.

- Citation: Vivahapatala (Varahamihira) VP_39

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “pāpā triṣaḍnidhanalābhagatā vivāhe hitvā 'ṣṭamaṃ kṣitijam”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Planet placements for the marriage lagna: benefics avoid 12th, 7th, 8th; Venus also avoids 3rd and 6th; Moon placed in 3rd, 2nd or 11th; malefics in 3rd, 6th, 8th, 11th, but Mars not in 8th.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-002"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-064

- Factor/status/class: `apavada` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Cancellation: if Jupiter or Venus is in the 5th, 4th, 10th, lagna or 9th, whatever inauspiciousness arises becomes auspicious and good increases. Scope of targets (which faults) not enumerated — do not treat as blanket cancellation of nakshatra/tithi bans without a further source.

- Citation: Vivahapatala (Varahamihira) VP_40

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “sutahibukaviyadvilagnadharmeṣv amaragurur yadi dānavārcito vā”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Cancellation: if Jupiter or Venus is in the 5th, 4th, 10th, lagna or 9th, whatever inauspiciousness arises becomes auspicious and good increases. Scope of targets (which faults) not enumerated — do not treat as blanket cancellation of nakshatra/tithi bans without a further source.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-002"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-065

- Factor/status/class: `apavada` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Moon in an unfavourable house still gives good results if in a benefic navamsha and aspected by a strong adhimitra. Target: the Moon-placement condition only.

- Citation: Vivahapatala (Varahamihira) VP_41

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “aniṣṭasthānasaṃstho 'pi praśastaphaladaḥ śaśiḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Moon in an unfavourable house still gives good results if in a benefic navamsha and aspected by a strong adhimitra. Target: the Moon-placement condition only.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-003"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-066

- Factor/status/class: `lagna` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Lagna navamsha not aspected by its own lord at marriage: danger to the man; similarly the 7th navamsha for the woman.

- Citation: Vivahapatala (Varahamihira) VP_44

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “vilagnāṃśaḥ svanāthena yady udvāhe na dṛśyate”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Lagna navamsha not aspected by its own lord at marriage: danger to the man; similarly the 7th navamsha for the woman.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-001"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-067

- Factor/status/class: `chandra_bala` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Satya: avoid Moon in a movable sign for marriage; VP says this contradicts the munis and the sutra does not state it, except for Svati (pavana) and Uttarashadha (vaishvadeva). Attributed conflict retained.

- Citation: Vivahapatala (Varahamihira) VP_47

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “carabhavanagataṃ vihāya satyaḥ śaśinam uvāca”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Satya: avoid Moon in a movable sign for marriage; VP says this contradicts the munis and the sutra does not state it, except for Svati (pavana) and Uttarashadha (vaishvadeva). Attributed conflict retained.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-068

- Factor/status/class: `regional` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] PRECEDENCE: first consider the custom of the country (deshachara); whatever practice prevails in each country is to be done; the learned avoid what people detest, and the astrologer too follows the people's way. Source-local statement; it does not define any particular regional rule.

- Citation: Vivahapatala (Varahamihira) VP_72

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “deśācāras tāvad ādau vicintyo deśe deśe yā sthiti saiva kāryā”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "PRECEDENCE: first consider the custom of the country (deshachara); whatever practice prevails in each country is to be done; the learned avoid what people detest, and the astrologer too follows the people's way. Source-local statement; it does not define any particular regional rule.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-004"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-069

- Factor/status/class: `regional` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Regional variant: Southerners (dakshinatyah) want Jupiter favourable in gochara for marriage; the Gaudas require the Sun favourable; in Malava gochara is not an authority.

- Citation: Vivahapatala (Varahamihira) VP_73

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “bṛhaspatau gocaraśobhanasthe vivāham icchanti ca dakṣiṇātyāḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Regional variant: Southerners (dakshinatyah) want Jupiter favourable in gochara for marriage; the Gaudas require the Sun favourable; in Malava gochara is not an authority.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-070

- Factor/status/class: `chaturmas` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Not while Hari sleeps (chaturmas), not in dakshinayana, not in Chaitra, not in the "pushya"-named month (Pausha? Interp. U), not on rikta tithi, not with waning Moon, and Sun/Mon/Mars/Sat days inauspicious.

- Citation: Vivahapatala (Varahamihira) VP_74

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “harau prasupte na ca dakṣiṇāyane na caitramāse na ca puṣyasaṃjñite”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Not while Hari sleeps (chaturmas), not in dakshinayana, not in Chaitra, not in the \"pushya\"-named month (Pausha? Interp. U), not on rikta tithi, not with waning Moon, and Sun/Mon/Mars/Sat days inauspicious.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-004"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-071

- Factor/status/class: `ayana` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] No marriage in dakshinayana (same verse as chaturmas ban).

- Citation: Vivahapatala (Varahamihira) VP_74

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “na ca dakṣiṇāyane”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "No marriage in dakshinayana (same verse as chaturmas ban).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-072

- Factor/status/class: `yoga` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Vyatipata spoils three days; Vaidhriti is equal to Vyatipata; doubled if the pata is actually observed or uncertain (reading). Which three days (before/after) not stated.

- Citation: Vivahapatala (Varahamihira) VP_75

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “vyatipātahataṃ dinatrayaṃ vyatipātena samaṃ ca vaidhṛtim”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Vyatipata spoils three days; Vaidhriti is equal to Vyatipata; doubled if the pata is actually observed or uncertain (reading). Which three days (before/after) not stated.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-001"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-073

- Factor/status/class: `yoga` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Further yoga cautions: Vyatipata, Vyaghata, and with the 6th and 10th asterism Vaidhriti; Vikshobhana(?), Gandanta, Atidhriti counted with Vyaghata (reading uncertain). People of the northern region call this vyatipata. Interp. U.

- Citation: Vivahapatala (Varahamihira) VP_76

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “vyatipātavyāghātaḥ ṣaṣṭhe daśame ca vaidhṛtaṃ dhiṣṇye”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Further yoga cautions: Vyatipata, Vyaghata, and with the 6th and 10th asterism Vaidhriti; Vikshobhana(?), Gandanta, Atidhriti counted with Vyaghata (reading uncertain). People of the northern region call this vyatipata. Interp. U.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-001"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-074

- Factor/status/class: `regional` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Regional limitation: Northerners near Sakala, and in Mandavya etc.; not among Khasha, Huna, Bahlika, Kana country, nor Gopa-Bhojas (application of preceding rule restricted by region; reading uncertain).

- Citation: Vivahapatala (Varahamihira) VP_78

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “khaśeṣu hūṇeṣu na bāhlikeṣu vā”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Regional limitation: Northerners near Sakala, and in Mandavya etc.; not among Khasha, Huna, Bahlika, Kana country, nor Gopa-Bhojas (application of preceding rule restricted by region; reading uncertain).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-075

- Factor/status/class: `nakshatra` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Eleven stars are declared auspicious at marriage time, the rest inauspicious; there tara, Moon strength and the 30 muhurtas are to be considered.

- Citation: Vivahapatala (Varahamihira) VP_79

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “ekādaśoktāni śubhāni bhāni śeṣāṇy aniṣṭāni vivāhakāle”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Eleven stars are declared auspicious at marriage time, the rest inauspicious; there tara, Moon strength and the 30 muhurtas are to be considered.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-001"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-076

- Factor/status/class: `lagna` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Lagna: Libra, Virgo, Gemini (malefics placed in other lagnas give bad results — reading uncertain, U. "vihāya"); trimshamsha, dvadashamsha, drekkana, hora divisions to be considered.

- Citation: Vivahapatala (Varahamihira) VP_80

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “tulādharastrīmithunād vivāha [U. vihāya] lagne”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Lagna: Libra, Virgo, Gemini (malefics placed in other lagnas give bad results — reading uncertain, U. \"vihāya\"); trimshamsha, dvadashamsha, drekkana, hora divisions to be considered.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-001"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-077

- Factor/status/class: `karana` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Vishti (bhadra) stars in the month; some say night and day; Vishti in the latter half of a tithi; lunar reckoning is the cause of Vishti. Reading obscure; Interp. U.

- Citation: Vivahapatala (Varahamihira) VP_81

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “cāndraṃ mānaṃ viṣṭihetu na śeṣam”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Vishti (bhadra) stars in the month; some say night and day; Vishti in the latter half of a tithi; lunar reckoning is the cause of Vishti. Reading obscure; Interp. U.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-001"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-078

- Factor/status/class: `time_of_day` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Easterners, mostly of lower varnas with cowherds, call twilight (sandhya) auspicious, not the rest; while the cow-dust has not settled their mind-purity in marriage holds. Regional/class-attributed custom; historical category statement, not an operational caste rule.

- Citation: Vivahapatala (Varahamihira) VP_82

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “prācyāḥ prāyoḥ nyūnavarṇāḥ sagopāḥ saṃdhyākālaṃ prāhur iṣṭaṃ na śeṣam”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Easterners, mostly of lower varnas with cowherds, call twilight (sandhya) auspicious, not the rest; while the cow-dust has not settled their mind-purity in marriage holds. Regional/class-attributed custom; historical category statement, not an operational caste rule.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-079

- Factor/status/class: `apavada` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Godhuli: the dust raised by cows driven home at day's end gives brides wealth, sons, long life, health; at that time neither star, tithi, karana, lagna nor yoga is considered — the rising cow-dust removes faults. Explicit target list: nakshatra, tithi, karana, lagna, yoga.

- Citation: Vivahapatala (Varahamihira) VP_83

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “tasmin kāle na ca rkṣaṃ na ca tithikaraṇaṃ naiva lagnaṃ na yogaḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Godhuli: the dust raised by cows driven home at day's end gives brides wealth, sons, long life, health; at that time neither star, tithi, karana, lagna nor yoga is considered — the rising cow-dust removes faults. Explicit target list: nakshatra, tithi, karana, lagna, yoga.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-001"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-080

- Factor/status/class: `regional` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] PRECEDENCE: the mental disposition (custom) of family and country should never be broken by the learned.

- Citation: Vivahapatala (Varahamihira) VP_84

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “kulasya deśasya ca cittavṛttir na khaṇḍaniyā”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "PRECEDENCE: the mental disposition (custom) of family and country should never be broken by the learned.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-004"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-081

- Factor/status/class: `chandra_bala` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Gochara: Moon must be carefully seen auspicious for the bride, the Sun for the groom; marriage even with the others unfavourable (Interp.).

- Citation: Vivahapatala (Varahamihira) VP_87

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “gocaraśuddhāv induṃ kanyāyā yatnataḥ śubhaṃ vīkṣya”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Gochara: Moon must be carefully seen auspicious for the bride, the Sun for the groom; marriage even with the others unfavourable (Interp.).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-082

- Factor/status/class: `apavada` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] PRECEDENCE: full set of qualities is not found in a few days; join a greater number of qualities; a fault does not prevail where qualities are abundant (like a water drop on blazing fire).

- Citation: Vivahapatala (Varahamihira) VP_88

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “prabhavati na hi doṣo bhūribhāve guṇānāṃ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "PRECEDENCE: full set of qualities is not found in a few days; join a greater number of qualities; a fault does not prevail where qualities are abundant (like a water drop on blazing fire).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-083

- Factor/status/class: `apavada` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] COUNTER-PRECEDENCE: one strong fault destroys even a hundred qualities if there is no quality opposing it (like a drop of liquor spoiling a full pot of panchagavya). Kept with VP_88 as source-internal weighing, not a numerical rule.

- Citation: Vivahapatala (Varahamihira) VP_89

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “guṇaśatam api doṣaḥ kaścid eko 'pi vṛddhaḥ kṣapayati yadi nānyat tadvirodhiguṇo 'sti”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "COUNTER-PRECEDENCE: one strong fault destroys even a hundred qualities if there is no quality opposing it (like a drop of liquor spoiling a full pot of panchagavya). Kept with VP_88 as source-internal weighing, not a numerical rule.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-084

- Factor/status/class: `tithi` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Opening rule: give the girl on an auspicious tithi, day and star designated by the astrologer, after honouring Brahmins.

- Citation: Vivahapatala (Varahamihira) VP_8

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “śubhatithidivasarkṣe daivavitsaṃpradiṣṭe”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Opening rule: give the girl on an auspicious tithi, day and star designated by the astrologer, after honouring Brahmins.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-001"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-085

- Factor/status/class: `procedure` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Indrani image: on Pushya day or muhurta or in marriage stars make a clay Indrani (pre-marriage rite of the bride); worshipped until the hand-taking.

- Citation: Vivahapatala (Varahamihira) VP_9

- Edition: GRETIL e-text (input M. Sugita 1997; TEI 2020) of Deviprasada Lamsala ed., Vivahapatalam, Rastriya Abhilekhalaya, VS 2035, with readings of Utpala marked U.; verse labels VP_n as in GRETIL. NOTE: from ca. VP_55 the e-text places labels between half-verses irregularly; verse numbers there are e-text labels, not independently collated.

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-vivAhapaTala.htm

- [VQ] “puṣye divase 'thavā kṣaṇe vaivāhyeṣu ca bheṣu kārayet”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e4cb80bd6b76",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Indrani image: on Pushya day or muhurta or in marriage stars make a clay Indrani (pre-marriage rite of the bride); worshipped until the hand-taking.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-086

- Factor/status/class: `nakshatra` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Manava: marriage proper (upayama/udvaha) under Rohini, Mrigashira, Shravana, Shravishtha (Dhanishtha) and the Uttaras, or whatever is declared puṇya.

- Citation: Manava Grhyasutra ManGS_1,7.5

- Edition: GRETIL typed e-text, Sansknet input from R.H. Sastri ed.; GRETIL labels (labels follow the sutra in the e-text)

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_mAnavagRhyasUtra-maitrAyaNIyamAnavagRhyasUtra.htm

- [VQ] “rohiṇīmṛgaśiraḥ śravaṇāśraviṣṭhottarāṇītyupayame”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-5d7bf646cc6a",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Manava: marriage proper (upayama/udvaha) under Rohini, Mrigashira, Shravana, Shravishtha (Dhanishtha) and the Uttaras, or whatever is declared puṇya.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-087

- Factor/status/class: `nakshatra` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Varaha: marry under Mrigashira, Shravishtha, the Uttaras (no Rohini/Shravana in this witness; differs from ManGS 1.7.5 — kept unmerged).

- Citation: Varaha Grhyasutra VGrs_10.4

- Edition: GRETIL typed e-text, input O. Hellwig from Raghu Vira ed.; GRETIL labels (labels follow the sutra in the e-text)

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_vArAhagRhyasUtra.htm

- [VQ] “mṛgaśiraḥśraviṣṭhottarāṇīty upayamet”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-0ce9e94b7980",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Varaha: marry under Mrigashira, Shravishtha, the Uttaras (no Rohini/Shravana in this witness; differs from ManGS 1.7.5 — kept unmerged).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-088

- Factor/status/class: `nakshatra` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Kathaka: upayama under Rohini, Mrigashira, Shravishtha, Uttaras (TITUS variant note records a reading without the plural ending).

- Citation: Kathaka Grhyasutra (Laugaksi) LGS_14,8

- Edition: TITUS typed e-text, TITUS edition with variant notes (LGS numbering); TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/kathgs/kathg.htm

- [VQ] “rohiṇīmṛgaśiraḥ śraviṣṭhā uttarāṇīty upayame”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-8af43d16f78a",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Kathaka: upayama under Rohini, Mrigashira, Shravishtha, Uttaras (TITUS variant note records a reading without the plural ending).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-089

- Factor/status/class: `ayana` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Kathaka: one should take a wife in udagayana.

- Citation: Kathaka Grhyasutra (Laugaksi) LGS_14,1

- Edition: TITUS typed e-text, TITUS edition with variant notes (LGS numbering); TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/kathgs/kathg.htm

- [VQ] “udagayane bhāryāṃ vindeta”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-8af43d16f78a",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Kathaka: one should take a wife in udagayana.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-090

- Factor/status/class: `nakshatra` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Paraskara: (marriage) under Svati, Mrigashira or Rohini.

- Citation: Paraskara Grhyasutra (with Parisista) 1.4.7

- Edition: TITUS typed e-text, M.G. Bakre ed.; TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvw/pargs/pargs.htm

- [VQ] “svātau mṛgaśirasi rohiṇyāṃ vā”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-0382985bea19",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Paraskara: (marriage) under Svati, Mrigashira or Rohini.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-091

- Factor/status/class: `ayana` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Paraskara: take the girl's hand in udagayana, waxing fortnight, on a puṇya day.

- Citation: Paraskara Grhyasutra (with Parisista) 1.4.5

- Edition: TITUS typed e-text, M.G. Bakre ed.; TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvw/pargs/pargs.htm

- [VQ] “udagayana āpūryamāṇapakṣe puṇyāhe kumāryāḥ pāṇiṃ gṛhṇīyāt”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-0382985bea19",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Paraskara: take the girl's hand in udagayana, waxing fortnight, on a puṇya day.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-092

- Factor/status/class: `paksha` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Paraskara: waxing fortnight for panigrahana.

- Citation: Paraskara Grhyasutra (with Parisista) 1.4.5

- Edition: TITUS typed e-text, M.G. Bakre ed.; TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvw/pargs/pargs.htm

- [VQ] “āpūryamāṇapakṣe puṇyāhe kumāryāḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-0382985bea19",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Paraskara: waxing fortnight for panigrahana.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-093

- Factor/status/class: `ayana` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Sankhayana: hand-taking in udagayana, waxing fortnight, on a puṇya day.

- Citation: Sankhayana Grhyasutra ŚGS_1.5.5

- Edition: GRETIL typed e-text, from H. Oldenberg, Indische Studien XV; GRETIL labels (labels follow the sutra in the e-text)

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm

- [VQ] “udag.ayana.āpūrya.māṇa.pakṣe.puṇya.ahe.kumāryai.pāṇim.gṛhṇīyāt”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-03fed3a248c3",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Sankhayana: hand-taking in udagayana, waxing fortnight, on a puṇya day.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-094

- Factor/status/class: `paksha` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Sankhayana: waxing fortnight for hand-taking.

- Citation: Sankhayana Grhyasutra ŚGS_1.5.5

- Edition: GRETIL typed e-text, from H. Oldenberg, Indische Studien XV; GRETIL labels (labels follow the sutra in the e-text)

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm

- [VQ] “āpūrya.māṇa.pakṣe”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-03fed3a248c3",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Sankhayana: waxing fortnight for hand-taking.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-095

- Factor/status/class: `ayana` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Kausitaki: hand-taking in udagayana, waxing fortnight, puṇya day; the bride should have auspicious marks.

- Citation: Kausitaki Grhyasutra 1.1.8

- Edition: TITUS typed e-text, T.R. Chintamani ed.; TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/rv/kausgs/kausg.htm

- [VQ] “udagayana āpūryamāṇapakṣe puṇyāhe kumāryai pāṇiṃ gṛhṇīyāt”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-4496c16718ed",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Kausitaki: hand-taking in udagayana, waxing fortnight, puṇya day; the bride should have auspicious marks.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-096

- Factor/status/class: `nakshatra` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Gobhila: take a wife (dārān kurvīta) under a puṇya nakshatra; list not given here.

- Citation: Gobhila Grhyasutra 2.1.1

- Edition: TITUS typed e-text, F. Knauer ed.; TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/sv/gobhgs/gobhg.htm

- [VQ] “puṇye nakṣatre dārān kurvīta”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e07ecf7ef30f",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Gobhila: take a wife (dārān kurvīta) under a puṇya nakshatra; list not given here.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-097

- Factor/status/class: `time_of_day` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Gobhila general rule (paribhasha for grhya rites, not marriage-named): udagayana, waxing fortnight, auspicious day, before the turning of the day (forenoon); 1.1.4 adds "or as directed". Whether the marriage rite overrides this default is not stated in 1.1.3.

- Citation: Gobhila Grhyasutra 1.1.3–4

- Edition: TITUS typed e-text, F. Knauer ed.; TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/sv/gobhgs/gobhg.htm

- [VQ] “udagayane pūrvapakṣe puṇye 'hani prāg āvartanād ahnaḥ kālaṃ vidyāt”

- source_activity_pair_support: general_grhya_paribhasha_not_activity_named

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-e07ecf7ef30f",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Gobhila general rule (paribhasha for grhya rites, not marriage-named): udagayana, waxing fortnight, auspicious day, before the turning of the day (forenoon); 1.1.4 adds \"or as directed\". Whether the marriage rite overrides this default is not stated in 1.1.3.",
  "source_activity_pair_support": "general_grhya_paribhasha_not_activity_named",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": true,
  "narrative_only": false
}
```


### VIVAH-098

- Factor/status/class: `ritu` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Apastamba: all seasons are for marriage except the two Shishira months and the last summer (naidagha) month.

- Citation: Apastamba Grhyasutra 1.2.12

- Edition: TITUS typed e-text, U.C. Pandey ed.; TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/apgs/apgs.htm

- [VQ] “sarvaṛtavo vivāhasya śaiśirau māsau parihāpyottamaṃ ca naidāgham”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-977dcad9dcd1",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Apastamba: all seasons are for marriage except the two Shishira months and the last summer (naidagha) month.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-099

- Factor/status/class: `nakshatra` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Apastamba: all nakshatras declared puṇya (are allowed for marriage).

- Citation: Apastamba Grhyasutra 1.2.13

- Edition: TITUS typed e-text, U.C. Pandey ed.; TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/apgs/apgs.htm

- [VQ] “sarvāṇi puṇyoktāni nakṣatrāṇi”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-977dcad9dcd1",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Apastamba: all nakshatras declared puṇya (are allowed for marriage).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-100

- Factor/status/class: `nakshatra` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Apastamba: cows (the bride-gift) are taken under Magha; the bride is carried away (vyuhyate) under the Phalgunis (cf. RV 10.85.13).

- Citation: Apastamba Grhyasutra 1.3.1–2

- Edition: TITUS typed e-text, U.C. Pandey ed.; TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/apgs/apgs.htm

- [VQ] “phalgunībhyāṃ vyūhyate”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-977dcad9dcd1",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Apastamba: cows (the bride-gift) are taken under Magha; the bride is carried away (vyuhyate) under the Phalgunis (cf. RV 10.85.13).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-101

- Factor/status/class: `nakshatra` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Apastamba: a daughter one wants to be dear is given under Nishtya (= Svati, 1.3.5); "she becomes dear but does not come back" — stated as a Brahmana-based rule.

- Citation: Apastamba Grhyasutra 1.3.3,1.3.5

- Edition: TITUS typed e-text, U.C. Pandey ed.; TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/apgs/apgs.htm

- [VQ] “tāṃ niṣṭyāyāṃ dadyāt priyaiva bhavati”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-977dcad9dcd1",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Apastamba: a daughter one wants to be dear is given under Nishtya (= Svati, 1.3.5); \"she becomes dear but does not come back\" — stated as a Brahmana-based rule.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-102

- Factor/status/class: `masa` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Varaha: all seasons for marriage, excluding the months Magha and Chaitra and the latter summer month. CONFLICTS with ApGS 1.2.12 (excludes both Shishira months) and BGS 1.1.19 — kept unresolved.

- Citation: Varaha Grhyasutra VGrs_3.13

- Edition: GRETIL typed e-text, input O. Hellwig from Raghu Vira ed.; GRETIL labels (labels follow the sutra in the e-text)

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_vArAhagRhyasUtra.htm

- [VQ] “sarva ṛtavo vivāhe 'māghacaitrau māsau parihāpyottaraṃ ca naidāgham”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-0ce9e94b7980",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Varaha: all seasons for marriage, excluding the months Magha and Chaitra and the latter summer month. CONFLICTS with ApGS 1.2.12 (excludes both Shishira months) and BGS 1.1.19 — kept unresolved.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-103

- Factor/status/class: `masa` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Baudhayana: all months are for marriage.

- Citation: Baudhayana Grhyasutra 1.1.18

- Edition: TITUS typed e-text, L. Srinivasachar and R.S. Sastri ed. (Grhyasutra proper, Prasnas 1-4); TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/baudhgs/baudh.htm

- [VQ] “sarve māsā vivāhasya”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-543dea48e843",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Baudhayana: all months are for marriage.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-011"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-104

- Factor/status/class: `masa` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Baudhayana: some (eke) exclude Shuci, Tapas and Tapasya (month names; month equivalents not stated in the sutra). Attributed alternative to 1.1.18; no winner.

- Citation: Baudhayana Grhyasutra 1.1.19

- Edition: TITUS typed e-text, L. Srinivasachar and R.S. Sastri ed. (Grhyasutra proper, Prasnas 1-4); TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/baudhgs/baudh.htm

- [VQ] “śucitapastapasyavarjamityeke”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-543dea48e843",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Baudhayana: some (eke) exclude Shuci, Tapas and Tapasya (month names; month equivalents not stated in the sutra). Attributed alternative to 1.1.18; no winner.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-011"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-105

- Factor/status/class: `nakshatra` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Baudhayana: the marriage stars are Rohini, Mrigashira, Uttara Phalguni, Svati; Punarvasu, Tishya, Hasta, Shrona, Revati are for other prosperity rites (1.1.21).

- Citation: Baudhayana Grhyasutra 1.1.20

- Edition: TITUS typed e-text, L. Srinivasachar and R.S. Sastri ed. (Grhyasutra proper, Prasnas 1-4); TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/baudhgs/baudh.htm

- [VQ] “rohiṇī mṛgaśīrṣamuttare phalgaunī svātīti vivāhasya nakṣatrāṇi”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-543dea48e843",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Baudhayana: the marriage stars are Rohini, Mrigashira, Uttara Phalguni, Svati; Punarvasu, Tishya, Hasta, Shrona, Revati are for other prosperity rites (1.1.21).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-106

- Factor/status/class: `sequence` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Baudhayana: on the other puṇya stars, Brahmins (even number) are fed on the previous day for the prosperity rites (nandimukha/abhyudaya preliminary).

- Citation: Baudhayana Grhyasutra 1.1.22

- Edition: TITUS typed e-text, L. Srinivasachar and R.S. Sastri ed. (Grhyasutra proper, Prasnas 1-4); TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/baudhgs/baudh.htm

- [VQ] “teṣu pūrvedyurevarddhipūrteṣu yugmān brāhmaṇān bhojayet”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-543dea48e843",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Baudhayana: on the other puṇya stars, Brahmins (even number) are fed on the previous day for the prosperity rites (nandimukha/abhyudaya preliminary).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-107

- Factor/status/class: `ayana` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Bharadvaja: marriage in udagayana ("udagayana is the gods'"); 1.12.1 reports the alternative view dakshinayana ("of the fathers").

- Citation: Bharadvaja Grhyasutra 1.11.2

- Edition: TITUS typed e-text, H.J.W. Salomons ed.; TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/bhargs/bharg.htm

- [VQ] “udagayana upagṛhṇīta”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-c2197d39f9c0",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Bharadvaja: marriage in udagayana (\"udagayana is the gods'\"); 1.12.1 reports the alternative view dakshinayana (\"of the fathers\").",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-010"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-108

- Factor/status/class: `ayana` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Bharadvaja alternative: dakshinayana is also known (aparam vijñāyate) because the rite is connected with the fathers. CONFLICTS with 1.11.2 within the same text; both retained.

- Citation: Bharadvaja Grhyasutra 1.12.1

- Edition: TITUS typed e-text, H.J.W. Salomons ed.; TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/bhargs/bharg.htm

- [VQ] “dakṣiṇāyana ityaparaṃ vijñāyate”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-c2197d39f9c0",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Bharadvaja alternative: dakshinayana is also known (aparam vijñāyate) because the rite is connected with the fathers. CONFLICTS with 1.11.2 within the same text; both retained.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-010"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-109

- Factor/status/class: `eclipses` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Baudhayana Sesasutra: for marriage, chaula, upanayana, samavartana, simanta, agnyadhana and other auspicious rites, a shanti water (shantyudaka) is made; and on eclipse (grahoparaga) or planetary portent, one begins a shanti. Remedy, not a prohibition window; duration unstated.

- Citation: Baudhayana Grhyasesasutra 1.14.2

- Edition: TITUS typed e-text, L. Srinivasachar and R.S. Sastri ed. (Sesasutra section of the same TITUS file); TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/baudhgs/baudh.htm

- [VQ] “grahoparāge grahotpāte vā”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc645cc7d859",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Baudhayana Sesasutra: for marriage, chaula, upanayana, samavartana, simanta, agnyadhana and other auspicious rites, a shanti water (shantyudaka) is made; and on eclipse (grahoparaga) or planetary portent, one begins a shanti. Remedy, not a prohibition window; duration unstated.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-110

- Factor/status/class: `apavada` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Baudhayana Sesasutra: people marry in the dark fortnight, on an inauspicious day, or impure; if one thinks he does not prosper by that marriage, he should perform the marriage again (punarvivaha). Remedial branch, not a permission.

- Citation: Baudhayana Grhyasesasutra 2.12.1

- Edition: TITUS typed e-text, L. Srinivasachar and R.S. Sastri ed. (Sesasutra section of the same TITUS file); TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/baudhgs/baudh.htm

- [VQ] “vivāhaṃ kurvantyaparapakṣe 'śubhe dine vā”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc645cc7d859",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Baudhayana Sesasutra: people marry in the dark fortnight, on an inauspicious day, or impure; if one thinks he does not prosper by that marriage, he should perform the marriage again (punarvivaha). Remedial branch, not a permission.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-009"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-111

- Factor/status/class: `nakshatra` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Sankhayana: those who wish choose a nakshatra (kāmato nakṣatra eke) — attributed optionality.

- Citation: Sankhayana Grhyasutra ŚGS_1.1.7

- Edition: GRETIL typed e-text, from H. Oldenberg, Indische Studien XV; GRETIL labels (labels follow the sutra in the e-text)

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm

- [VQ] “kāmato.nakṣatra”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-03fed3a248c3",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Sankhayana: those who wish choose a nakshatra (kāmato nakṣatra eke) — attributed optionality.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-112

- Factor/status/class: `ayana` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] House entry, marriage, installation and upanayana are to be done in uttarayana (the six solar months from Capricorn).

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.125–126

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “gṛhapraveśavaivāhapratiṣṭāmaiñjibandhanam”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "House entry, marriage, installation and upanayana are to be done in uttarayana (the six solar months from Capricorn).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-113

- Factor/status/class: `age` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Marriage gives joy for women in an even year from birth, for men in an odd year; the reverse destroys both.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.415

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “yugme 'bde janmataḥ strīṇāṃ pītidaṃ pāṇipīḍanam”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Marriage gives joy for women in an even year from birth, for men in an odd year; the reverse destroys both.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-114

- Factor/status/class: `masa` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Magha, Phalguna, Vaishakha, Jyeshtha auspicious; Kartika and Margashirsha middling; the rest condemned.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.416

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “madhyamā kārtiko mārgaśīrṣo vai ninditāḥ pare”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Magha, Phalguna, Vaishakha, Jyeshtha auspicious; Kartika and Margashirsha middling; the rest condemned.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-115

- Factor/status/class: `chaturmas` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] No auspicious rite (marriage context) while Hrishikesha (Vishnu) is not awakened; and on a festival day of Vasudeva no other mangala.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.420

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “aprabuddho hṛṣīkeśo yāvattāvanna maṅgalam”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "No auspicious rite (marriage context) while Hrishikesha (Vishnu) is not awakened; and on a festival day of Vasudeva no other mangala.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-116

- Factor/status/class: `other_doshas` / `W` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Marriage, deity installation and upanayana are never done in a star-window counted from the Sun's entry into Ardra. E-text reads "vaśarkṣeṣu" — the number of stars is UNVERIFIED (possibly a corrupt reading); do not compute.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.417

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “na kadācidvaśarkṣeṣu bhānorārdrāpraveśanāt”

- source_activity_pair_support: direct_activity

- verification_scope: UNVERIFIED reading (unclear or corrupt e-text); do not compute from this record

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Marriage, deity installation and upanayana are never done in a star-window counted from the Sun's entry into Ardra. E-text reads \"vaśarkṣeṣu\" — the number of stars is UNVERIFIED (possibly a corrupt reading); do not compute.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-017"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-117

- Factor/status/class: `guru_shukra_asta` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Not when Venus or Jupiter is set, nor in their infancy or old age.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.418

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “nāstaṅgate site jīve na tayorbālavṛddhayoḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Not when Venus or Jupiter is set, nor in their infancy or old age.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-118

- Factor/status/class: `other_doshas` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Not when Jupiter is in Leo, or in a Leo navamsha.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.418

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “na gurau siṃharāśisthe siṃhāṃśakagatepi vā”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Not when Jupiter is in Leo, or in a Leo navamsha.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-017"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-119

- Factor/status/class: `guru_shukra_asta` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Infancy/old-age day counts: Venus risen in the west / east is "child" for 10 / 3 days; (old) 5 days / a fortnight; Jupiter a fortnight in all cases. Reading of "buddhaḥ" as vṛddhaḥ is Interp.; e-text unclear.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.419

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “paścātprāguditaḥ śukro daśatridivasaṃ śiśuḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Infancy/old-age day counts: Venus risen in the west / east is \"child\" for 10 / 3 days; (old) 5 days / a fortnight; Jupiter a fortnight in all cases. Reading of \"buddhaḥ\" as vṛddhaḥ is Interp.; e-text unclear.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-120

- Factor/status/class: `other_doshas` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Not in the birth month, birth star or birth day of the first-born son or daughter (whose hand-taking).

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.421

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “na janmamāse janmarkṣe na janmadivase”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Not in the birth month, birth star or birth day of the first-born son or daughter (whose hand-taking).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-017"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-121

- Factor/status/class: `masa` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] No mutual marriage of an eldest son and eldest daughter in Jyeshtha; with one eldest, Jyeshtha is best (reading of 422b is Interp.). CONFLICTS in part with 416 (Jyeshtha listed auspicious) — kept.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.422

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “naivodvāho jyeṣṭhaputrīputrayośca parasparam”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "No mutual marriage of an eldest son and eldest daughter in Jyeshtha; with one eldest, Jyeshtha is best (reading of 422b is Interp.). CONFLICTS in part with 416 (Jyeshtha listed auspicious) — kept.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-122

- Factor/status/class: `eclipses` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] After portents and a total eclipse avoid 7 days; for a partial eclipse 3 days; also the tithi touching three days and the kshaya tithi; 3 days before; eclipse at sunset/rise, twilight and midnight variants (424). Day-count anchors not otherwise defined.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.423–424

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “utpātagrahaṇādūrddhaṃ saptāhamakhilagrahe”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "After portents and a total eclipse avoid 7 days; for a partial eclipse 3 days; also the tithi touching three days and the kshaya tithi; 3 days before; eclipse at sunset/rise, twilight and midnight variants (424). Day-count anchors not otherwise defined.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-123

- Factor/status/class: `other_doshas` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Avoid the last five days of the month (masante).

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.425

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “māsānte pañca divasāṃstyajed”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Avoid the last five days of the month (masante).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-017"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-124

- Factor/status/class: `tithi` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Avoid rikta tithis and ashtami.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.425

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “riktāṃ tathāṣṭamīm”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Avoid rikta tithis and ashtami.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-125

- Factor/status/class: `yoga` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Avoid Vyatipata and Vaidhriti entirely and the (first) half of Parigha.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.425

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “vyatīpātaṃ vaidhṛtiṃ ca saṃpūrṇaṃ parighārddhakam”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Avoid Vyatipata and Vaidhriti entirely and the (first) half of Parigha.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-126

- Factor/status/class: `nakshatra` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Marriage stars: Revati, three Uttaras, Anuradha, Svati, Mrigashira, Hasta, Magha, Mula, Rohini (compact deity names; decoding Interp.), when not afflicted (aviddha).

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.426

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “pauṣṇabhatryuttarāmaitramaruñcandrārkapitryabhaiḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Marriage stars: Revati, three Uttaras, Anuradha, Svati, Mrigashira, Hasta, Magha, Mula, Rohini (compact deity names; decoding Interp.), when not afflicted (aviddha).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-012"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-127

- Factor/status/class: `nakshatra` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Pushya, even when afflicted by a malefic, is always good in all auspicious acts EXCEPT marriage (pāṇigraha).

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.200–201

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “vinā pāṇigrahaṃ sarvamaṅgaleṣviṣṭadaḥ sadā”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Pushya, even when afflicted by a malefic, is always good in all auspicious acts EXCEPT marriage (pāṇigraha).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-012"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-128

- Factor/status/class: `other_doshas` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Strength of Jupiter (bride) and Sun (groom) is necessary; if weak, worship them carefully (remedy).

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.427

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “vivāhe balamāvaśyaṃ daṃpatyorgurusūryayoḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Strength of Jupiter (bride) and Sun (groom) is necessary; if weak, worship them carefully (remedy).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-017"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-129

- Factor/status/class: `apavada` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] PRECEDENCE stated by source (NP-local): after Moon/tara strength, the panchanga strengths: tithi 1x, vara 2x, nakshatra 3x, yoga 4x, half-tithi (karana) 5x; then muhurta, lagna, hora, drekkana, navamsha, dvadashamsha, trimshamsha each stronger in turn.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.429–432

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “tithirekaguṇā vāro dviguṇastriguṇaṃ ca bham”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "PRECEDENCE stated by source (NP-local): after Moon/tara strength, the panchanga strengths: tithi 1x, vara 2x, nakshatra 3x, yoga 4x, half-tithi (karana) 5x; then muhurta, lagna, hora, drekkana, navamsha, dvadashamsha, trimshamsha each stronger in turn.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-130

- Factor/status/class: `apavada` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] A lagna with a panchanga defect is useless (nirarthaka) — panchanga purity is a precondition (NP-local).

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.440

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “yasminpañcāṅgadoṣo 'sti tasmiṃllagne nirarthakam”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "A lagna with a panchanga defect is useless (nirarthaka) — panchanga purity is a precondition (NP-local).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-131

- Factor/status/class: `dur_muhurta` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] The 21 great doshas include durmuhurta and vara-dosha (and eclipse/utpata stars, krura-viddha stars, kunavamsha, mahapata, vaidhriti).

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.438

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “durmuhīrto vāradoṣaḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "The 21 great doshas include durmuhurta and vara-dosha (and eclipse/utpata stars, krura-viddha stars, kunavamsha, mahapata, vaidhriti).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-132

- Factor/status/class: `dur_muhurta` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] The muhurtas condemned on the weekdays from Sunday are to be avoided in marriage etc., even with a lakh of merits.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.469

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “vivāhādiṣu te varjyā apilakṣaguṇairyutāḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "The muhurtas condemned on the weekdays from Sunday are to be avoided in marriage etc., even with a lakh of merits.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-133

- Factor/status/class: `other_doshas` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Sun's sankranti: avoid 16 nadis before and after in marriage etc.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.443–444

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “vivāhādiṣu kāryeṣu nāḍyaḥ ṣoḍaśaṣoḍaśā”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Sun's sankranti: avoid 16 nadis before and after in marriage etc.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-017"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-134

- Factor/status/class: `lagna_shuddhi` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Venus in the 6th from lagna (Bhrigu-shashtha dosha) — reject the lagna always, even if exalted and with benefics; Mars in the 8th is a great dosha, but a lagna with three benefics is not rejected if Mars is exalted (446).

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.445–446

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “bhṛguṣaṣṭhāhvayo doṣo lagnātṣaṣṭhagate site”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Venus in the 6th from lagna (Bhrigu-shashtha dosha) — reject the lagna always, even if exalted and with benefics; Mars in the 8th is a great dosha, but a lagna with three benefics is not rejected if Mars is exalted (446).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-135

- Factor/status/class: `ganda_moola` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Gandanta: two nadis at the junction of purna and nanda tithis; half-ghatika at Cancer/Leo, Scorpio/Sagittarius, Pisces/Aries lagna junctions; last quarters of Ashlesha, Jyeshtha, Revati and first quarters of the following stars — deadly in birth, travel, marriage, vrata.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.447–449

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “gaṇḍāntaṃ mṛtyudaṃ janmayātrodvāhavratādiṣu”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Gandanta: two nadis at the junction of purna and nanda tithis; half-ghatika at Cancer/Leo, Scorpio/Sagittarius, Pisces/Aries lagna junctions; last quarters of Ashlesha, Jyeshtha, Revati and first quarters of the following stars — deadly in birth, travel, marriage, vrata.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-136

- Factor/status/class: `lagna_shuddhi` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Kartari: malefics flanking the lagna (one direct, one retrograde) — reject even with benefics.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.450–451

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “kartarīyogaduṣṭaṃ yallagnaṃ tatparivarjayet”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Kartari: malefics flanking the lagna (one direct, one retrograde) — reject even with benefics.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-137

- Factor/status/class: `chandra_bala` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Moon in the 6th, 8th or 12th from the marriage lagna is a lagna dosha; reject even with Jupiter/Venus.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.452–453

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “ṣaḍaṣṭariṣphage candre lagnadoṣaḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Moon in the 6th, 8th or 12th from the marriage lagna is a lagna dosha; reject even with Jupiter/Venus.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-138

- Factor/status/class: `chandra_bala` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Moon conjunct a planet (sangraha dosha): do not perform marriage; results per planet (454–458); benefic-conjunct Moon in exaltation/friend sign is a stated exception (458–459) — internal exception retained with its text.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.454–455

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “tasminsaṃgrahadoṣe tu vivāhaṃ naiva kārayet”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Moon conjunct a planet (sangraha dosha): do not perform marriage; results per planet (454–458); benefic-conjunct Moon in exaltation/friend sign is a stated exception (458–459) — internal exception retained with its text.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-139

- Factor/status/class: `varjyam` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Vishaghati: from the listed ghatika per nakshatra (464–467), the following 4 ghatikas are poison; avoid in marriage etc.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.468

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “vivāhādiṣu kāryeṣu viṣanāḍīṃ vivarjayet”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Vishaghati: from the listed ghatika per nakshatra (464–467), the following 4 ghatikas are poison; avoid in marriage etc.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-140

- Factor/status/class: `eclipses` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] In auspicious rites avoid the star of an eclipse or portent for three seasons (ritu-traya).

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.472

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “grahaṇotpātabhaṃ tyājyaṃ maṅgaleṣu ṛtutrayam”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "In auspicious rites avoid the star of an eclipse or portent for three seasons (ritu-traya).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-141

- Factor/status/class: `apavada` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] A single Jupiter, Venus or Mercury in a kendra removes the mass of doshas. Scope (all doshas vs. the minor doshas of 478–481) is not explicit — record as an unresolved scope question; do NOT treat as a blanket cancellation without Rule Architect review.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.482

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “eko 'pi doṣanicayaṃ haratyeva na saṃśayaḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "A single Jupiter, Venus or Mercury in a kendra removes the mass of doshas. Scope (all doshas vs. the minor doshas of 478–481) is not explicit — record as an unresolved scope question; do NOT treat as a blanket cancellation without Rule Architect review.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P5-EDGE-017"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-142

- Factor/status/class: `regional` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Regional doshas: latta star avoided in Saurashtra and Salva; pata-star not good in Kalinga and Vanga; no fault in Bahlika, Kuru and other lands; masa-dagdha tithis and dagdha lagnas avoided in Madhyadesha, not elsewhere; certain lagnas/sunya rashis avoided in Gauda and Malava only.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.486–489

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “saurāṣṭre sālvadeśe tu lattitaṃ bhaṃ vivarjayet”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Regional doshas: latta star avoided in Saurashtra and Salva; pata-star not good in Kalinga and Vanga; no fault in Bahlika, Kuru and other lands; masa-dagdha tithis and dagdha lagnas avoided in Madhyadesha, not elsewhere; certain lagnas/sunya rashis avoided in Gauda and Malava only.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-143

- Factor/status/class: `apavada` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] A time wholly free of doshas cannot be had; accept small fault with greater merit (NP-local weighting rule).

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.490

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “doṣālpatvaṃ guṇādhikam”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "A time wholly free of doshas cannot be had; accept small fault with greater merit (NP-local weighting rule).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-144

- Factor/status/class: `apavada` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] The four approved forms (Prajapatya, Brahma, Daiva, Arsha) are done at the stated time; Gandharva, Asura, Paishaca, Rakshasa "always" (sarvadā).

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.510–511

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “gandharvāsurapaiśācarākṣasākhyāstu sarvadā”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "The four approved forms (Prajapatya, Brahma, Daiva, Arsha) are done at the stated time; Gandharva, Asura, Paishaca, Rakshasa \"always\" (sarvadā).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-145

- Factor/status/class: `time_of_day` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Abhijit (4th lagna?) and godhulika (when the 7th from the rising star rises) — both give sons and grandsons in marriage; godhuli chief for Prachya and Kalinga; Abhijit chief in all lands (513). Reading of 512a is Interp.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.512–513

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “godhūlikaṃ tadubhayaṃ vivāhe putrapautradam”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Abhijit (4th lagna?) and godhulika (when the 7th from the rising star rises) — both give sons and grandsons in marriage; godhuli chief for Prachya and Kalinga; Abhijit chief in all lands (513). Reading of 512a is Interp.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-146

- Factor/status/class: `sequence` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] After a son's marriage, no daughter's marriage within three seasons; after marriage no vrata (upanayana) of the two; no second mangala within a mangala.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.515

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “putrodvāhātparaṃ putrīvivāho na ṛtutraye”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "After a son's marriage, no daughter's marriage within three seasons; after marriage no vrata (upanayana) of the two; no second mangala within a mangala.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-147

- Factor/status/class: `sequence` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Marriage of two of the same family/birth within six months — one becomes a widow within three years (source claim).

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.516

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “vivāhaścaikajanyānāṃ ṣaṇmāsābhyantare yadi”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Marriage of two of the same family/birth within six months — one becomes a widow within three years (source claim).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-148

- Factor/status/class: `deity` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Before marriage the maiden worships Shachi (Indrani) praying for fortune, health and sons in marriage.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.411–414

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “devīndrāṇi namastubhyāṃ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Before marriage the maiden worships Shachi (Indrani) praying for fortune, health and sons in marriage.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-149

- Factor/status/class: `karana` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] General (auspicious acts): six karanas Bava…Vanija are good; Vishti is not desired in mangala.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.220–221

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “viṣyirneṣṭā tu maṅgale”

- source_activity_pair_support: general_rule_auspicious_acts_scope_stated_by_source

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "General (auspicious acts): six karanas Bava…Vanija are good; Vishti is not desired in mangala.",
  "source_activity_pair_support": "general_rule_auspicious_acts_scope_stated_by_source",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": true,
  "narrative_only": false
}
```


### VIVAH-150

- Factor/status/class: `bhadra` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] General: Vishti (bhadra) parts — mouth 5, throat 1, chest 11, navel 4, waist 6, tail 3 ghatikas; work fails in mouth, death in throat…, victory in the tail (puccha). Ghatika unit of division is source-local.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.221–223

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “pucche dhruvaṃ jayaḥ”

- source_activity_pair_support: general_rule_no_activity_scope_stated

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "General: Vishti (bhadra) parts — mouth 5, throat 1, chest 11, navel 4, waist 6, tail 3 ghatikas; work fails in mouth, death in throat…, victory in the tail (puccha). Ghatika unit of division is source-local.",
  "source_activity_pair_support": "general_rule_no_activity_scope_stated",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": true,
  "narrative_only": false
}
```


### VIVAH-151

- Factor/status/class: `yoga` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] General (all acts): first half of Parigha condemned in all acts; avoid first 3 ghatikas of Vishkambha and Vajra, 6 of Ganda/Atiganda, 9 of Vyaghata, 5 of Shula.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.214–215

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “parighasya ca pūrvārddhaṃ sarvakāryeṣu garhitam”

- source_activity_pair_support: general_rule_all_acts_scope_stated_by_source

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "General (all acts): first half of Parigha condemned in all acts; avoid first 3 ghatikas of Vishkambha and Vajra, 6 of Ganda/Atiganda, 9 of Vyaghata, 5 of Shula.",
  "source_activity_pair_support": "general_rule_all_acts_scope_stated_by_source",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": true,
  "narrative_only": false
}
```


### VIVAH-152

- Factor/status/class: `dwi_tri_pushkara` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] General: a bhadra tithi on Sun/Sat/Mars with a vishama-pada star is tripushkara (gives threefold); twin stars give twofold (dvipushkara); gifts of cows/price as remedy. Whether "threefold" is good or bad depends on the act — no activity scope stated.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.198–200

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “tripuṣkaraṃ triguṇadaṃ dviguṇaṃ yamalāhibham”

- source_activity_pair_support: general_rule_no_activity_scope_stated

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "General: a bhadra tithi on Sun/Sat/Mars with a vishama-pada star is tripushkara (gives threefold); twin stars give twofold (dvipushkara); gifts of cows/price as remedy. Whether \"threefold\" is good or bad depends on the act — no activity scope stated.",
  "source_activity_pair_support": "general_rule_no_activity_scope_stated",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": true,
  "narrative_only": false
}
```


### VIVAH-153

- Factor/status/class: `guru_shukra_asta` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] When Jupiter or Venus is set (at marriage) the man or woman dies.

- Citation: Agni Purana 121.4cd

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “jīve bhṛgau cāstamite mriyate ca pumān striyā”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "When Jupiter or Venus is set (at marriage) the man or woman dies.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-154

- Factor/status/class: `other_doshas` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Marriage not praised when the Sun is in Jupiter's sign or Jupiter in the Sun's sign (Leo) — causes the girl's widowhood.

- Citation: Agni Purana 121.5

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “gurukṣetragate sūrye sūryakṣetragate gurau”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Marriage not praised when the Sun is in Jupiter's sign or Jupiter in the Sun's sign (Leo) — causes the girl's widowhood.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-155

- Factor/status/class: `other_doshas` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Jupiter's aticara: three fortnights; retrograde: four months — no vrata or marriage (anchor of the windows not defined).

- Citation: Agni Purana 121.6

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “vratodvāhau na kurvīta gurorvakrāticārayoḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Jupiter's aticara: three fortnights; retrograde: four months — no vrata or marriage (anchor of the windows not defined).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-156

- Factor/status/class: `masa` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Not in Chaitra or Pausha.

- Citation: Agni Purana 121.7ab

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “caitre pauṣe na riktāsu harau supte kuje ravau”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Not in Chaitra or Pausha.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-157

- Factor/status/class: `chaturmas` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Not while Hari sleeps.

- Citation: Agni Purana 121.7ab

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “harau supte”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Not while Hari sleeps.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-158

- Factor/status/class: `vara` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Not on Tuesday or Sunday.

- Citation: Agni Purana 121.7ab

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “kuje ravau”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Not on Tuesday or Sunday.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-159

- Factor/status/class: `tithi` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Not on rikta tithis.

- Citation: Agni Purana 121.7ab

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “na riktāsu”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Not on rikta tithis.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-160

- Factor/status/class: `paksha` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Inauspicious at the waning/new Moon (candrakṣaya); exact phase limit not defined.

- Citation: Agni Purana 121.7cd

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “candrakṣaye cāśubhaṃ syāt”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Inauspicious at the waning/new Moon (candrakṣaya); exact phase limit not defined.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-161

- Factor/status/class: `time_of_day` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Twilight time (sandhyakala) is auspicious (for marriage, in this verse context).

- Citation: Agni Purana 121.7cd

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “sandhyākālaḥ śubhāvahaḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Twilight time (sandhyakala) is auspicious (for marriage, in this verse context).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-162

- Factor/status/class: `nakshatra` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Rohini, the Uttaras, Mula, Svati, Hasta, Revati.

- Citation: Agni Purana 121.8ab

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “rohiṇī cottarā mūlaṃ svātī hasto 'tha revatī”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Rohini, the Uttaras, Mula, Svati, Hasta, Revati.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-163

- Factor/status/class: `lagna` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] 121.8cd "tule na mithune śasto vivāhaḥ" — either "in Libra and Gemini marriage is praised" or a negation; reading UNRESOLVED (possible e-text corruption of "tulena"?). Do not compute.

- Citation: Agni Purana 121.8cd

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “tule na mithune śasto vivāhaḥ parikīrtitaḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "121.8cd \"tule na mithune śasto vivāhaḥ\" — either \"in Libra and Gemini marriage is praised\" or a negation; reading UNRESOLVED (possible e-text corruption of \"tulena\"?). Do not compute.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-164

- Factor/status/class: `nakshatra` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Avoid a pierced (viddha) star in marriage, karnavedha, vrata, pumsavana, annaprashana and first chuda.

- Citation: Agni Purana 121.9

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “biddharkṣañca vivarjayet”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Avoid a pierced (viddha) star in marriage, karnavedha, vrata, pumsavana, annaprashana and first chuda.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-165

- Factor/status/class: `chaturmas` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] No marriage while Keshava sleeps.

- Citation: Agni Purana 154.13ab

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “praśupte keśave naiva vivāhaḥ kārya eva hi”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "No marriage while Keshava sleeps.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-166

- Factor/status/class: `bhadra` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Not in Pausha, Chaitra, on Tuesday, rikta, or Vishti.

- Citation: Agni Purana 154.13cd

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “poṣe caitre kujadine riktāviṣṭitatho na ca”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Not in Pausha, Chaitra, on Tuesday, rikta, or Vishti.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-167

- Factor/status/class: `guru_shukra_asta` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Not when Venus or Jupiter is set; not when the Moon is afflicted by a planet.

- Citation: Agni Purana 154.14ab

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “na śukrajīve 'stamite na śaśāṅke grahārdite”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Not when Venus or Jupiter is set; not when the Moon is afflicted by a planet.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-168

- Factor/status/class: `yoga` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Not in a star joined by Sun, Saturn or Mars, nor one struck by Vyatipata.

- Citation: Agni Purana 154.14cd

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “vyatīpātahate na hi”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Not in a star joined by Sun, Saturn or Mars, nor one struck by Vyatipata.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-169

- Factor/status/class: `nakshatra` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Marriage stars: Mrigashira, Magha, Svati, Hasta, Rohini, three Uttaras, Mula, Anuradha, Revati (deity names; decoding Interp.). Differs from 121.8 (adds Mrigashira, Magha, Anuradha) — kept.

- Citation: Agni Purana 154.15

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “uttarātritayaṃ mūlaṃ maitraṃ pauṣṇaṃ vivāhabhaṃ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Marriage stars: Mrigashira, Magha, Svati, Hasta, Rohini, three Uttaras, Mula, Anuradha, Revati (deity names; decoding Interp.). Differs from 121.8 (adds Mrigashira, Magha, Anuradha) — kept.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-170

- Factor/status/class: `lagna` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] A "human" (manusha) lagna and navamsha is auspicious (sign classes not enumerated here).

- Citation: Agni Purana 154.16ab

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “mānuṣākhyas tathā lagno mānuṣākhyāṃśakaḥ śubhaḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "A \"human\" (manusha) lagna and navamsha is auspicious (sign classes not enumerated here).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-171

- Factor/status/class: `lagna_shuddhi` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Sun, Saturn, Mercury praised in 3/6/10/11/8(?); Mars not in 8th; Venus in the 6th not praised.

- Citation: Agni Purana 154.16cd–18ab

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “ṣaṣṭhaḥ śukro na śasyate”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Sun, Saturn, Mercury praised in 3/6/10/11/8(?); Mars not in 8th; Venus in the 6th not praised.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-172

- Factor/status/class: `sequence` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] The fourth-day rite (caturthika) is likewise done under the marriage star.

- Citation: Agni Purana 154.18cd

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “vaivāhike bhe kartavyā tathaiva ca caturthikā”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "The fourth-day rite (caturthika) is likewise done under the marriage star.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-173

- Factor/status/class: `procedure` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] On the wedding day a (figure of a) woman made of potter's clay is worshipped at a water body with music etc. (reading of 154.12 Interp.).

- Citation: Agni Purana 154.12

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “vaivāhike 'hni(1) kurvīta kumbhakāramṛdā śucīṃ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "On the wedding day a (figure of a) woman made of potter's clay is worshipped at a water body with music etc. (reading of 154.12 Interp.).",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-174

- Factor/status/class: `lagna` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Dual signs (Gemini, Virgo, Pisces, Sagittarius) are always good in all acts — travel, trade, battle, marriage, seeing the king.

- Citation: Agni Purana 127.17–18

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “yātrāvāṇijyasaṅgrāme vivāhe rājadarśane”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Dual signs (Gemini, Virgo, Pisces, Sagittarius) are always good in all acts — travel, trade, battle, marriage, seeing the king.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-175

- Factor/status/class: `yoga` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Yoga ghatikas: avoid 3 of Vishkambha, 5 of Shula, 6 of Ganda/Atiganda, 9 of Vyaghata/Vajra; Parigha and Vyatipata the whole day; Vaidhriti the whole day — avoid travel, battle etc. CONFLICTS with Garuda 1.59.42 (5/7/6/9) and NP 1.56.214–215 — kept.

- Citation: Agni Purana 127.1–2

- Edition: GRETIL e-text sa_agnipurANa (data entry Jun Takashima; GRETIL source: Rajendralal Mitra ed., Bibliotheca Indica 65, Calcutta 1870–79; variant notes kha/ga/gha retained in e-text); labels ap_ch.verse+pada; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_agnipurANa.htm

- [VQ] “viṣkumbhe ghaṭikāstisraḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-a9a840f554f8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Yoga ghatikas: avoid 3 of Vishkambha, 5 of Shula, 6 of Ganda/Atiganda, 9 of Vyaghata/Vajra; Parigha and Vyatipata the whole day; Vaidhriti the whole day — avoid travel, battle etc. CONFLICTS with Garuda 1.59.42 (5/7/6/9) and NP 1.56.214–215 — kept.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-176

- Factor/status/class: `nakshatra` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Auspicious always for giving the girl (kanyapradana), travel and installations: Mrigashira, Ashvini, Chitra, Pushya, Mula, Hasta.

- Citation: Garuda Purana 1,61.12

- Edition: GRETIL e-text sa_garuDapurANa (Sansknet input; GRETIL source: Bombay Venkatesvara Steam Press or reprint); labels garp_1,ch.verse; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_garuDapurANa.htm

- [VQ] “kanyāpradāne yātrāyāṃ pratiṣṭhādiṣu karmasu”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-c7bd790ca360",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Auspicious always for giving the girl (kanyapradana), travel and installations: Mrigashira, Ashvini, Chitra, Pushya, Mula, Hasta.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-177

- Factor/status/class: `yoga` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] General: avoid 5 ghatikas of Vishkambha, 7 of Shula, 6 of Ganda/Atiganda, 9 of Vyaghata/Vajra; Vyatipata, Parigha, Vaidhriti day by day — avoid all acts. CONFLICTS with Agni 127.1 (3/5) and NP 1.56.214 — kept.

- Citation: Garuda Purana 1,59.42–43

- Edition: GRETIL e-text sa_garuDapurANa (Sansknet input; GRETIL source: Bombay Venkatesvara Steam Press or reprint); labels garp_1,ch.verse; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_garuDapurANa.htm

- [VQ] “viṣkambhe ghaṭikāḥ pañca śūle sapta prakīrtitāḥ”

- source_activity_pair_support: general_rule_all_acts_scope_stated_by_source

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-c7bd790ca360",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "General: avoid 5 ghatikas of Vishkambha, 7 of Shula, 6 of Ganda/Atiganda, 9 of Vyaghata/Vajra; Vyatipata, Parigha, Vaidhriti day by day — avoid all acts. CONFLICTS with Agni 127.1 (3/5) and NP 1.56.214 — kept.",
  "source_activity_pair_support": "general_rule_all_acts_scope_stated_by_source",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": true,
  "narrative_only": false
}
```


### VIVAH-178

- Factor/status/class: `nakshatra` / `P` / `shruti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Surya's wedding: the cows (bridal gift) are driven in the Aghas (= Magha), she is carried (to the husband's home) in the Arjunis (= Phalgunis; equation Interp. via AV 14.1.13). Mantra narrative.

- Citation: Rgveda Samhita RV_10,085.13

- Edition: GRETIL e-text of Th. Aufrecht ed. (2nd ed. 1877), labels RV_m,sss.vv

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_Rgveda-edAufrecht.htm

- [VQ] “aghāsu hanyante gāvo 'rjunyoḥ pary uhyate”

- source_activity_pair_support: narrative_attestation_not_rule

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-1d47ed916757",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Surya's wedding: the cows (bridal gift) are driven in the Aghas (= Magha), she is carried (to the husband's home) in the Arjunis (= Phalgunis; equation Interp. via AV 14.1.13). Mantra narrative.",
  "source_activity_pair_support": "narrative_attestation_not_rule",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": true
}
```


### VIVAH-179

- Factor/status/class: `nakshatra` / `P` / `shruti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Atharvaveda parallel: cows driven in Magha, (the bride) carried away in the Phalgunis.

- Citation: Atharvaveda Samhita (Saunaka) AVŚ_14,1.13

- Edition: GRETIL 1_sanskr archive file avs___u.htm (Saunaka recension, unaccented; based on C. Orlandi transliteration, Pisa 1991, collated with Roth–Whitney 1856; input Petr/Vavrousek, rev. A. Griffiths 2009, per file header); labels AVŚ_k,s.v

- URL: https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/1_sam/avs___u.htm

- [VQ] “maghāsu hanyante gāvaḥ phalgunīṣu vy uhyate”

- source_activity_pair_support: narrative_attestation_not_rule

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-6f6805fa863d",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Atharvaveda parallel: cows driven in Magha, (the bride) carried away in the Phalgunis.",
  "source_activity_pair_support": "narrative_attestation_not_rule",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": true
}
```


### VIVAH-180

- Factor/status/class: `nakshatra` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Vasishtha/Vishvamitra advise: today is Magha; on the third day, under Uttara Phalguni, perform the marriage rite.

- Citation: Valmiki Ramayana R_1,070.024

- Edition: GRETIL e-text (data entry Muneo Tokunaga; GRETIL source field blank — edition U), labels R_k,sss.vvv

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_rAmAyaNa.htm

- [VQ] “phalgunyām uttare rājaṃs tasmin vaivāhikaṃ kuru”

- source_activity_pair_support: narrative_attestation_not_rule

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-f6bfa14f5e23",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Vasishtha/Vishvamitra advise: today is Magha; on the third day, under Uttara Phalguni, perform the marriage rite.",
  "source_activity_pair_support": "narrative_attestation_not_rule",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": true
}
```


### VIVAH-181

- Factor/status/class: `nakshatra` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Janaka: the wise praise marriage under the Uttara Phalgunis, whose deity is Bhaga (Prajapati).

- Citation: Valmiki Ramayana R_1,071.012

- Edition: GRETIL e-text (data entry Muneo Tokunaga; GRETIL source field blank — edition U), labels R_k,sss.vvv

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_rAmAyaNa.htm

- [VQ] “vaivāhikaṃ praśaṃsanti bhago yatra prajāpatiḥ”

- source_activity_pair_support: narrative_attestation_not_rule

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-f6bfa14f5e23",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Janaka: the wise praise marriage under the Uttara Phalgunis, whose deity is Bhaga (Prajapati).",
  "source_activity_pair_support": "narrative_attestation_not_rule",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": true
}
```


### VIVAH-182

- Factor/status/class: `nakshatra` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Vyasa to Yudhishthira: today is an auspicious day; the Moon joins Pushya; take Krishna's (Draupadi's) hand today first. CONFLICTS with NP 1.56.200–201 (Pushya excluded from marriage) — narrative vs rule, kept.

- Citation: Mahabharata 1.190.5

- Edition: GRETIL/BORI electronic text 1999 (Tokunaga et al., rev. J. Smith) of the Critical Edition; star-passages (*/@ numbers) are NOT constituted text

- URL: https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/2_epic/mbh/mbh_01_u.htm

- [VQ] “adya pauṣyaṃ yogam upaiti candramāḥ”

- source_activity_pair_support: narrative_attestation_not_rule

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-d0ff95802a6f",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Vyasa to Yudhishthira: today is an auspicious day; the Moon joins Pushya; take Krishna's (Draupadi's) hand today first. CONFLICTS with NP 1.56.200–201 (Pushya excluded from marriage) — narrative vs rule, kept.",
  "source_activity_pair_support": "narrative_attestation_not_rule",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": true
}
```


### VIVAH-183

- Factor/status/class: `paksha` / `P` / `custom`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Himavat began Parvati's marriage rites in the waxing of the Moon (lord of plants), on a tithi endowed with jamitra-guna.

- Citation: Kumarasambhava (Kalidasa) Ks_7.1

- Edition: GRETIL e-text sa_kAlidAsa-kumArasaMbhava, labels Ks_c.v

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_kAlidAsa-kumArasaMbhava.htm

- [VQ] “athauṣadhīnām adhipasya vṛddhau tithau ca jāmitraguṇānvitāyām”

- source_activity_pair_support: narrative_attestation_not_rule

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-545f5bf53856",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Himavat began Parvati's marriage rites in the waxing of the Moon (lord of plants), on a tithi endowed with jamitra-guna.",
  "source_activity_pair_support": "narrative_attestation_not_rule",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": true
}
```


### VIVAH-184

- Factor/status/class: `nakshatra` / `P` / `custom`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] In the Maitra muhurta, when the Moon had joined the Uttara Phalgunis, the kinswomen dressed her.

- Citation: Kumarasambhava (Kalidasa) Ks_7.6

- Edition: GRETIL e-text sa_kAlidAsa-kumArasaMbhava, labels Ks_c.v

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_kAlidAsa-kumArasaMbhava.htm

- [VQ] “maitre muhūrte śaśalāñchanena yogaṃ gatāsūttaraphalgunīṣu”

- source_activity_pair_support: narrative_attestation_not_rule

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-545f5bf53856",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "In the Maitra muhurta, when the Moon had joined the Uttara Phalgunis, the kinswomen dressed her.",
  "source_activity_pair_support": "narrative_attestation_not_rule",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": true
}
```


### VIVAH-185

- Factor/status/class: `chandra_bala` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] For marriage, all auspicious rites, travel and planetary transits the birth rashi is primary, not the name rashi.

- Citation: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.152, printed p.79

- Edition: archive.org scan "Muhurta Prakasha or Chaturthi Lal Prakash"; imprint/date U (not title-page collated); Prakarana 5, vv.144-152, pdf 92-93 (printed 78 inferred / 79)

- URL: https://archive.org/details/muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal

- [TRANSCRIBED] “विवाहे सर्वमांगल्ये यात्रादौ ग्रहगोचरे । जन्मराशेः प्रधानत्वं”

- source_activity_pair_support: direct_activity

- scan_image: sources/pass5/scan_checks/mp_pdf93.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-cf45a3ba1c89",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "For marriage, all auspicious rites, travel and planetary transits the birth rashi is primary, not the name rashi.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass5_review": "selected_source_passage_read_pass5",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-186

- Factor/status/class: `event_relative_day` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass7 / new_evidence_pass7

- [Interp.] Bhrigu (quoted in Martandavallabha on 4.51): if a death occurs in either family after the vagdana, the marriage should not be performed (fault of loss to one's side). Period not stated in this quote.

- Citation: Muhurta Martanda (Narayana) 4.51 comm. (p.142, n159)

- Edition: archive.org muhurta-martanda_202112, Martandavallabha Sanskrit commentary layer; leaf n = printed page + 17

- URL: https://archive.org/details/muhurta-martanda_202112

- [TRANSCRIBED] “वाग्दानानंतरंयत्रकुलयोःकस्यचिन्मृतिः तदोद्वाहोनैवकार्यःस्वपक्षक्षयदोषतः”

- source_activity_pair_support: direct_activity

- quoted_authority: Bhrigu

- commentary_layer: Martandavallabha

- execution_status: research_only_scope_compilation_required

- Scope contract (pass7):
```json
{
  "source_profile_id": "WITNESS-25f02ff20ad8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Bhrigu (quoted in Martandavallabha on 4.51): if a death occurs in either family after the vagdana, the marriage should not be performed (fault of loss to one's side). Period not stated in this quote.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass7_review": "selected_source_passage_read_pass7",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5/P6/P7 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P7-EDGE-001"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-187

- Factor/status/class: `apavada` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass7d / changed_pass7d

- [Interp.] Jyotishprakasha (quoted): even in an adverse event (pratikula) the marriage may be done within a month after performing a shanti and giving a cow, the vagdana etc. being done again; the commentator says this applies to a grown girl (praudha), even on the death of the parents (mother and father) ("पित्रोर्मरणेपि").

- Citation: Muhurta Martanda (Narayana) 4.51 comm. (p.144, n161)

- Edition: archive.org muhurta-martanda_202112, Martandavallabha Sanskrit commentary layer; leaf n = printed page + 17

- URL: https://archive.org/details/muhurta-martanda_202112

- [TRANSCRIBED] “प्रतिकूलेपिकर्तव्योविवाहोमासमंतरात्”

- source_activity_pair_support: direct_activity

- scope_note: praudha kanya, even on the death of the parents (mother and father) (commentator, "पित्रोर्मरणेपि")

- quoted_authority: Jyotishprakasha

- commentary_layer: Martandavallabha

- execution_status: research_only_scope_compilation_required

- pass7d_source_local_copy: sources/pass7/scan_checks/transcriptions_pass7.txt

- pass7d changes (before values kept in rules.json pass7d_history): change_status, interpretation, revision, scope_note

- Scope contract (pass7):
```json
{
  "source_profile_id": "WITNESS-25f02ff20ad8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Jyotishprakasha (quoted): even in an adverse event (pratikula) the marriage may be done within a month after performing a shanti and giving a cow, the vagdana etc. being done again; the commentator restricts this to a grown girl (praudha) when a parent dies.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass7_review": "selected_source_passage_read_pass7",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5/P6/P7 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-188

- Factor/status/class: `scope` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass7d / changed_pass7d

- [Interp.] Commentator on the Jyotishprakasha exception: "इत्येतत्" (this) is to be understood for a grown girl (praudha), even on the death of the parents (mother and father; पित्रोः, glossed मातापित्रोः) — "मरणेपि" is "even on the death", not "only".

- Citation: Muhurta Martanda (Narayana) 4.51 comm. (p.144, n161)

- Edition: archive.org muhurta-martanda_202112, Martandavallabha Sanskrit commentary layer; leaf n = printed page + 17

- URL: https://archive.org/details/muhurta-martanda_202112

- [TRANSCRIBED] “इत्येतत्प्रौढायांकन्यकायांपित्रोर्मरणेपिज्ञेयम्”

- source_activity_pair_support: direct_activity

- commentary_layer: Martandavallabha

- execution_status: research_only_scope_compilation_required

- pass7d_source_local_copy: sources/pass7/scan_checks/transcriptions_pass7.txt

- pass7d changes (before values kept in rules.json pass7d_history): change_status, interpretation, revision

- Scope contract (pass7):
```json
{
  "source_profile_id": "WITNESS-25f02ff20ad8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Commentator's restriction of the Jyotishprakasha exception: to a grown girl when a parent has died.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass7_review": "selected_source_passage_read_pass7",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5/P6/P7 edge cites it; no inferred hierarchy",
  "exception_relations": [
    "P7-EDGE-001"
  ],
  "general_scope_only": false,
  "narrative_only": false
}
```


### VIVAH-189

- Factor/status/class: `apavada` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass7 / new_evidence_pass7

- [Interp.] Jyotihsagara (quoted): in famine, collapse of the realm or danger to the parents' life, for a grown girl one does not wait out the adverse event.

- Citation: Muhurta Martanda (Narayana) 4.51 comm. (p.144, n161)

- Edition: archive.org muhurta-martanda_202112, Martandavallabha Sanskrit commentary layer; leaf n = printed page + 17

- URL: https://archive.org/details/muhurta-martanda_202112

- [TRANSCRIBED] “दुर्भिक्षेराष्ट्रभंगेचपित्रोर्वाप्राणसंशये”

- source_activity_pair_support: direct_activity

- quoted_authority: Jyotihsagara

- commentary_layer: Martandavallabha

- execution_status: research_only_scope_compilation_required

- Scope contract (pass7):
```json
{
  "source_profile_id": "WITNESS-25f02ff20ad8",
  "activity_scope": "marriage; matching vs election vs godhuli stages separate",
  "predicate_as_indexed": "Jyotihsagara (quoted): in famine, collapse of the realm or danger to the parents' life, for a grown girl one does not wait out the adverse event.",
  "source_activity_pair_support": "direct_activity",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass7_review": "selected_source_passage_read_pass7",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited",
  "cross_source_precedence": "UNSTATED unless an explicit source-local P5/P6/P7 edge cites it; no inferred hierarchy",
  "exception_relations": [],
  "general_scope_only": false,
  "narrative_only": false
}
```


## Unindexed factors

adhika_masa, kharmas, holashtak, pitru_paksha, hora, choghadiya, rahu_kala, yamaganda, gulika, chandra_vasa, calendar_recording, disha_shool, ritual_direction; absence is not permission.
