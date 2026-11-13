# Sagai / vagdana / kanya-varana

Modern engagement is not automatically identical to kanya-varana or vara-varana. Separate stages; no rule transfer without explicit mapping.

Revision pass7d (2026-11-13 17:45 IST). Each record shows its own last revision. P=typed witness, T=visually checked scan, W=unverified. VQ/TRANSCRIBED are literal short quotations; Interp. is our reading. No full classifier certificate. Pair-support tags here are research tags; the architecture build reads architecture/pair_support_tags.json.

## Applicability / exceptions / precedence

See application_scope_pass6.json + application_scope_pass7.json, precedence_pass6.json + precedence_pass7.json, blocker_resolution_pass7.json, conflicts_pass7.json + conflicts_pass7d.json. Records flagged general_rule_* are general-scope only. Source-local exceptions do not establish cross-book priority.


### SAGAI_VAGDANA-001

- Factor/status/class: `nakshatra` / `P` / `jyotisha`

- Record/atomicity: source_bundle / split_parent_not_executable

- Revision/change: pass3 / changed_pass3

- [Interp.] Kanya-varana: Uttara Ashadha, Swati, Shravana, three Purvas, Anuradha, Dhanishtha, Krittika, or marriage-appropriate stars. Vara-varana separately: dhruva stars, Krittika and three Purvas.

- Citation: MC 6.10–11

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- [VQ] “विश्वस्वातीवैष्णवपूर्वात्रयमैत्रैर्वभ्वाग्नेयैर्वा करपीडोचितऋक्षैः”

- supersedes: SAGAI_VAGDANA-001@pass2

- split_children: ['SAGAI_VAGDANA-001-P3C01', 'SAGAI_VAGDANA-001-P3C02']


### SAGAI_VAGDANA-002

- Factor/status/class: `vara` / `P` / `jyotisha`

- Record/atomicity: evidence_assertion / scope_or_crossreference_not_executable

- Revision/change: pass4 / changed_pass4

- [Interp.] MC6.11 requires an auspicious day specifically for vara-vriti (groom selection). It supplies no numeric weekday whitelist; do not silently extend its performer/stage clause to every modern sagai.

- Citation: MC 6.11

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- [VQ] “धरणिदेवोऽथवा कन्यकासोदरः शुभदिने गीतवाद्यादिभिः संवृतः”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: verse names the activity: "वरवृतिं वस्त्रयज्ञोपवीतादिना"

- source_activity_pair_support_revision: pass7c

- supersedes: SAGAI_VAGDANA-002@pass3

- pass7c_quote_locator: MC 6.11 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- Scope contract (pass4):
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "selection rite, not automatically modern ring engagement",
  "predicate_as_indexed": "MC6.11 requires an auspicious day specifically for vara-vriti (groom selection). It supplies no numeric weekday whitelist; do not silently extend its performer/stage clause to every modern sagai.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "rite_subtype": "vara_vriti",
  "review_boundary": "MC 6.11; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### SAGAI_VAGDANA-001-P3C01

- Factor/status/class: `nakshatra` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_inherited_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Kanya-varana: Uttara Ashadha, Swati, Shravana, three Purvas, Anuradha, Dhanishtha, Krittika, or marriage-appropriate stars.

- Citation: MC 6.10–11

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- [VQ] “विश्वस्वातीवैष्णवपूर्वात्रयमैत्रैर्वभ्वाग्नेयैर्वा करपीडोचितऋक्षैः”

- Context quote (pass7c) [VQ] “विश्वस्वातीवैष्णवपूर्वात्रयमैत्रैर्वभ्वाग्नेयैर्वा करपीडोचितऋक्षैः”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: verse names the activity: "स्यादनु कन्यावरणं हि"

- source_activity_pair_support_revision: pass7c

- split_from: SAGAI_VAGDANA-001

- supersedes: SAGAI_VAGDANA-001-P3C01@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of SAGAI_VAGDANA-001. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- pass7c_quote_locator: MC 6.10 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- pass7c_note: e-text reads "वभ्वाग्नेयैः" (Dhanishtha reading of the record not re-derived here)

- Scope contract (pass4):
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "selection rite, not automatically modern ring engagement",
  "predicate_as_indexed": "Kanya-varana: Uttara Ashadha, Swati, Shravana, three Purvas, Anuradha, Dhanishtha, Krittika, or marriage-appropriate stars.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "rite_subtype": "kanya_varana_or_samvarana",
  "review_boundary": "MC 6.10–11; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### SAGAI_VAGDANA-001-P3C02

- Factor/status/class: `nakshatra` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_inherited_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Vara-varana, separately: dhruva stars, Krittika and three Purvas.

- Citation: MC 6.10–11

- Edition: U — printed edition/imprint not independently identified; see literal citation and source register

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- [VQ] “विश्वस्वातीवैष्णवपूर्वात्रयमैत्रैर्वभ्वाग्नेयैर्वा करपीडोचितऋक्षैः”

- Context quote (pass7c) [VQ] “ध्रुवयुतैर्वह्निपूर्वात्रयैराचरेत्”

- source_activity_pair_support: direct_activity

- source_activity_pair_support_basis: verse names the activity: "वरवृतिं वस्त्रयज्ञोपवीतादिना"

- source_activity_pair_support_revision: pass7c

- split_from: SAGAI_VAGDANA-001

- supersedes: SAGAI_VAGDANA-001-P3C02@pass3

- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of SAGAI_VAGDANA-001. Sibling alternatives/authority differences are NOT automatically conjuncts.

- execution_status: research_only_scope_compilation_required

- pass7c_quote_locator: MC 6.11 (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)

- Scope contract (pass4):
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "selection rite, not automatically modern ring engagement",
  "predicate_as_indexed": "Vara-varana, separately: dhruva stars, Krittika and three Purvas.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "rite_subtype": "vara_vriti",
  "review_boundary": "MC 6.10–11; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### SAGAI_VAGDANA-003

- Factor/status/class: `masa` / `P` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_context

- Revision/change: pass4 / changed_pass4

- [Interp.] Jyotirgarga/Rajamartanda via Acaracudamani quoted here: kanya-samvarana allows ten months excluding Chaitra/Pausha; do not equate with every modern engagement.

- Citation: Nirnayasindhu III, same section, Acaracudamani quotation

- Edition: TransLiteral Sanskrit+Marathi typed witness, third pariccheda Vivaha-masa-nirnaya; print edition/page U; quotation is direct from nibandha, NOT direct Narada/Vasishtha original verification

- URL: https://www.transliteral.org/pages/z130726005726/view

- [VQ] “कन्यासंवरणेषुच दशमासाः”

- source_activity_pair_support: direct_activity

- supersedes: SAGAI_VAGDANA-003@pass3

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
```json
{
  "source_profile_id": "WITNESS-7282e6a53f82",
  "activity_scope": "selection rite, not automatically modern ring engagement",
  "predicate_as_indexed": "Jyotirgarga/Rajamartanda via Acaracudamani quoted here: kanya-samvarana allows ten months excluding Chaitra/Pausha; do not equate with every modern engagement.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "rite_subtype": "kanya_varana_or_samvarana",
  "review_boundary": "Nirnayasindhu III, same section, Acaracudamani quotation; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### SAGAI_VAGDANA-004

- Factor/status/class: `sequence` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass4 / new_evidence_pass4

- [Interp.] Kanya-varana6.10 follows first satisfying/presenting clothes, ornaments, fruit and flowers; not the wedding hand-taking itself. No universal equation to modern sagai is supplied.

- Citation: Muhurta Chintamani 6.10

- Edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- [VQ] “वस्त्रालङ्कारादिसमेतैः फलपुष्पैः”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "selection rite, not automatically modern ring engagement",
  "predicate_as_indexed": "Kanya-varana6.10 follows first satisfying/presenting clothes, ornaments, fruit and flowers; not the wedding hand-taking itself. No universal equation to modern sagai is supplied.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "rite_subtype": "kanya_varana_or_samvarana",
  "review_boundary": "Muhurta Chintamani 6.10; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### SAGAI_VAGDANA-005

- Factor/status/class: `procedure` / `P` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass4 / new_evidence_pass4

- [Interp.] Vara-vriti6.11 is performed by a Brahmin or the girl’s brother, with clothing/sacred-thread gifts, songs and instruments on an auspicious day. Performer alternatives are not concurrent requirements.

- Citation: Muhurta Chintamani 6.11

- Edition: Sanskrit Wikisource typed witness; print edition/imprint U; source-local chapters/verses retained

- URL: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

- [VQ] “धरणिदेवोऽथवा कन्यकासोदरः”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass4):
```json
{
  "source_profile_id": "WITNESS-3d62601a929b",
  "activity_scope": "selection rite, not automatically modern ring engagement",
  "predicate_as_indexed": "Vara-vriti6.11 is performed by a Brahmin or the girl’s brother, with clothing/sacred-thread gifts, songs and instruments on an auspicious day. Performer alternatives are not concurrent requirements.",
  "binding": "Only this work/edition and named or quoted authority; no geographic auto-selection",
  "pass4_review": "selected_source_passages_re_read",
  "scope_complete": false,
  "unknown_is_permission": false,
  "calendar_endpoints": "UNSTATED unless independently cited; no forced sunrise/elapsed-day/half-open convention",
  "cross_source_precedence": "UNSTATED in reviewed passages; no inferred hierarchy",
  "exception_relations": [],
  "non_exception_conflicts": "Earlier conflicts retained unresolved; source-local ranking is not cross-source resolution",
  "rite_subtype": "vara_vriti",
  "review_boundary": "Muhurta Chintamani 6.11; applicable chapter passage, not proof of silence throughout all Hindu literature",
  "actor_eligibility": "As explicitly stated in predicate/citation; conventional address to king is not automatically an exclusive eligibility test",
  "family_or_lineage_selection": "Source-dependent; no automatic winner across schools or quoted authorities",
  "condition_completeness": "NOT_CERTIFIED; original predicates, inherited contexts and all listed unknowns retained",
  "exception_targeting": "Only explicit edge targets/clause selectors may be weakened; no blanket target expansion"
}
```


### SAGAI_VAGDANA-006

- Factor/status/class: `nakshatra` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Varana (wooing) is to be done under Krittika, Svati or the Purva stars. Scope: wooing/varana (sending wooers / choosing), not automatically a modern ring engagement; transfer to sagai is Interp.

- Citation: Manava Grhyasutra ManGS_1,7.4

- Edition: GRETIL typed e-text, Sansknet input from R.H. Sastri ed.; GRETIL labels (labels follow the sutra in the e-text)

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_mAnavagRhyasUtra-maitrAyaNIyamAnavagRhyasUtra.htm

- [VQ] “kṛttikā svāti pūrvairiti varayet”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-5d7bf646cc6a",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Varana (wooing) is to be done under Krittika, Svati or the Purva stars. Scope: wooing/varana (sending wooers / choosing), not automatically a modern ring engagement; transfer to sagai is Interp.",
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


### SAGAI_VAGDANA-007

- Factor/status/class: `nakshatra` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Same varana star rule (Krittika, Svati, Purvas); independent Maitrayaniya-school witness. Scope: wooing/varana (sending wooers / choosing), not automatically a modern ring engagement; transfer to sagai is Interp.

- Citation: Varaha Grhyasutra VGrs_10.3

- Edition: GRETIL typed e-text, input O. Hellwig from Raghu Vira ed.; GRETIL labels (labels follow the sutra in the e-text)

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_vArAhagRhyasUtra.htm

- [VQ] “kṛttikāsvātipūrvair iti varayet”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-0ce9e94b7980",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Same varana star rule (Krittika, Svati, Purvas); independent Maitrayaniya-school witness. Scope: wooing/varana (sending wooers / choosing), not automatically a modern ring engagement; transfer to sagai is Interp.",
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


### SAGAI_VAGDANA-008

- Factor/status/class: `nakshatra` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Kathaka school: varana under Krittika, Svati, Purvas. Scope: wooing/varana (sending wooers / choosing), not automatically a modern ring engagement; transfer to sagai is Interp.

- Citation: Kathaka Grhyasutra (Laugaksi) LGS_14,2

- Edition: TITUS typed e-text, TITUS edition with variant notes (LGS numbering); TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/kathgs/kathg.htm

- [VQ] “kṛttikāsvātipūrvair iti varayet”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-8af43d16f78a",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Kathaka school: varana under Krittika, Svati, Purvas. Scope: wooing/varana (sending wooers / choosing), not automatically a modern ring engagement; transfer to sagai is Interp.",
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


### SAGAI_VAGDANA-009

- Factor/status/class: `ayana` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Baudhayana: wooers (varan) are sent in udagayana. Scope: wooing/varana (sending wooers / choosing), not automatically a modern ring engagement; transfer to sagai is Interp.

- Citation: Baudhayana Grhyasutra 1.1.14

- Edition: TITUS typed e-text, L. Srinivasachar and R.S. Sastri ed. (Grhyasutra proper, Prasnas 1-4); TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/baudhgs/baudh.htm

- [VQ] “udagayana āpūryamāṇapakṣe puṇye nakṣatre yugmān brāhmaṇān varān prahiṇoti”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-543dea48e843",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Baudhayana: wooers (varan) are sent in udagayana. Scope: wooing/varana (sending wooers / choosing), not automatically a modern ring engagement; transfer to sagai is Interp.",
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


### SAGAI_VAGDANA-010

- Factor/status/class: `paksha` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Baudhayana: wooers are sent in the waxing fortnight (apuryamana paksha). Scope: wooing/varana (sending wooers / choosing), not automatically a modern ring engagement; transfer to sagai is Interp.

- Citation: Baudhayana Grhyasutra 1.1.14

- Edition: TITUS typed e-text, L. Srinivasachar and R.S. Sastri ed. (Grhyasutra proper, Prasnas 1-4); TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/baudhgs/baudh.htm

- [VQ] “āpūryamāṇapakṣe”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-543dea48e843",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Baudhayana: wooers are sent in the waxing fortnight (apuryamana paksha). Scope: wooing/varana (sending wooers / choosing), not automatically a modern ring engagement; transfer to sagai is Interp.",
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


### SAGAI_VAGDANA-011

- Factor/status/class: `nakshatra` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Baudhayana: wooers are sent under a puṇya (auspicious) nakshatra; the list is not given in this sutra. Scope: wooing/varana (sending wooers / choosing), not automatically a modern ring engagement; transfer to sagai is Interp.

- Citation: Baudhayana Grhyasutra 1.1.14

- Edition: TITUS typed e-text, L. Srinivasachar and R.S. Sastri ed. (Grhyasutra proper, Prasnas 1-4); TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/baudhgs/baudh.htm

- [VQ] “puṇye nakṣatre yugmān brāhmaṇān varān prahiṇoti”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-543dea48e843",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Baudhayana: wooers are sent under a puṇya (auspicious) nakshatra; the list is not given in this sutra. Scope: wooing/varana (sending wooers / choosing), not automatically a modern ring engagement; transfer to sagai is Interp.",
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


### SAGAI_VAGDANA-012

- Factor/status/class: `procedure` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Baudhayana: an even number (yugman) of Brahmins are sent as wooers; if the girl is given together with gifts (dakshina), no wooers are sent (1.1.16). Scope: wooing/varana (sending wooers / choosing), not automatically a modern ring engagement; transfer to sagai is Interp.

- Citation: Baudhayana Grhyasutra 1.1.14–16

- Edition: TITUS typed e-text, L. Srinivasachar and R.S. Sastri ed. (Grhyasutra proper, Prasnas 1-4); TITUS numbering; no print-page collation

- URL: https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/baudhgs/baudh.htm

- [VQ] “atha yadi dakṣiṇābhissaha dattā syānnātra varān prahiṇuyāt”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-543dea48e843",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Baudhayana: an even number (yugman) of Brahmins are sent as wooers; if the girl is given together with gifts (dakshina), no wooers are sent (1.1.16). Scope: wooing/varana (sending wooers / choosing), not automatically a modern ring engagement; transfer to sagai is Interp.",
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


### SAGAI_VAGDANA-013

- Factor/status/class: `tithi` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Kanya-varana (formal choosing of the girl) on a day of panchanga purity (tithi, vara, nakshatra, yoga, karana pure); specific tithi list not given. Scope: varana, not automatically modern ring sagai.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “pañcāṅgaśuddhidivase candratārābalānvite”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Kanya-varana (formal choosing of the girl) on a day of panchanga purity (tithi, vara, nakshatra, yoga, karana pure); specific tithi list not given. Scope: varana, not automatically modern ring sagai.",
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


### SAGAI_VAGDANA-014

- Factor/status/class: `yoga` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Same: panchanga purity includes yoga (no list).

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “pañcāṅgaśuddhidivase”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Same: panchanga purity includes yoga (no list).",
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


### SAGAI_VAGDANA-015

- Factor/status/class: `karana` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Same: panchanga purity includes karana (no list).

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “pañcāṅgaśuddhidivase”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Same: panchanga purity includes karana (no list).",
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


### SAGAI_VAGDANA-016

- Factor/status/class: `chandra_bala` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Kanya-varana with Moon strength.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “candratārābalānvite”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Kanya-varana with Moon strength.",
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


### SAGAI_VAGDANA-017

- Factor/status/class: `tara_bala` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Kanya-varana with tara strength.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “candratārābalānvite”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Kanya-varana with tara strength.",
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


### SAGAI_VAGDANA-018

- Factor/status/class: `lagna` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Or at the rising of a marriage star/lagna ("vivāhabhasyodaye"); reading Interp.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.407

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “vivāhabhasyodaye vā kanyāvaraṇamanvayaiḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Or at the rising of a marriage star/lagna (\"vivāhabhasyodaye\"); reading Interp.",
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


### SAGAI_VAGDANA-019

- Factor/status/class: `ritual_location` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] The groom has the varana done at the girl's house with ornaments, flowers, betel, fruits, scents, white cloth, music and blessings; then her father gives her.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.408–409

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “kārayetkanyakāgehe varaḥ praṇavapūrvakam”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "The groom has the varana done at the girl's house with ornaments, flowers, betel, fruits, scents, white cloth, music and blessings; then her father gives her.",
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


### SAGAI_VAGDANA-020

- Factor/status/class: `procedure` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Varana materials: ornaments, flowers, betel, fruit, scent, akshata, white cloths, songs and instruments, blessings.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.408

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “bhūṣaṇaiḥ puṣpatāṃbūlaphalairgandhākṣatādibhiḥ”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Varana materials: ornaments, flowers, betel, fruit, scent, akshata, white cloths, songs and instruments, blessings.",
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


### SAGAI_VAGDANA-021

- Factor/status/class: `dur_muhurta` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] General (auspicious acts): the weekday-forbidden muhurtas are to be avoided in auspicious acts.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.227–228

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “vāreṣu varjanīyāste muhūrtāḥ śubhakarmasu”

- source_activity_pair_support: general_rule_auspicious_acts_scope_stated_by_source

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "General (auspicious acts): the weekday-forbidden muhurtas are to be avoided in auspicious acts.",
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


### SAGAI_VAGDANA-022

- Factor/status/class: `bhadra` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] General: Vishti not desired in mangala.

- Citation: Narada Purana (Purvabhaga 1.56, jyotisha) 1.56.221

- Edition: GRETIL e-text sa_nAradapurANa (Sansknet input; GRETIL header source field is blank — imprint U); labels narp_1,56.n as in GRETIL; typos of the e-text retained; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_nAradapurANa.htm

- [VQ] “viṣyirneṣṭā tu maṅgale”

- source_activity_pair_support: general_rule_auspicious_acts_scope_stated_by_source

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-94c0054e8e8c",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "General: Vishti not desired in mangala.",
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


### SAGAI_VAGDANA-023

- Factor/status/class: `yoga` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] General (all acts): Parigha first half and initial ghatikas of Vishkambha, Vajra, Ganda, Atiganda, Vyaghata, Shula condemned.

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
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "General (all acts): Parigha first half and initial ghatikas of Vishkambha, Vajra, Ganda, Atiganda, Vyaghata, Shula condemned.",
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


### SAGAI_VAGDANA-024

- Factor/status/class: `yoga` / `P` / `purana`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Same Garuda general yoga-ghatika rule (all acts).

- Citation: Garuda Purana 1,59.42–43

- Edition: GRETIL e-text sa_garuDapurANa (Sansknet input; GRETIL source: Bombay Venkatesvara Steam Press or reprint); labels garp_1,ch.verse; not print-collated

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_garuDapurANa.htm

- [VQ] “etai mṛtyuyutā hyeṣu sarvakarmāṇi varjayet”

- source_activity_pair_support: general_rule_all_acts_scope_stated_by_source

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-c7bd790ca360",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Same Garuda general yoga-ghatika rule (all acts).",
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


### SAGAI_VAGDANA-025

- Factor/status/class: `tithi` / `T` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Vagdana avoids the first day of the month (māsādya), rikta tithis, ashtami and navami. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.

- Citation: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vivaha: Vagdanavidhi (Kasyapa Samhita quoted), printed p.529

- Edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-538 (printed 529-530 inferred)

- URL: https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u

- [TRANSCRIBED] “मासाद्यदिवसं रिक्तामष्टमीं नवमीं तथा”

- source_activity_pair_support: direct_activity

- quoted_authority: Kasyapa Samhita as quoted by Samskara Ratnamala; original not seen

- scan_image: sources/pass5/scan_checks/rm_pdf537.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc486a56fd0d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Vagdana avoids the first day of the month (māsādya), rikta tithis, ashtami and navami. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.",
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


### SAGAI_VAGDANA-026

- Factor/status/class: `tara_bala` / `T` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Requires a day with Moon and tara strength. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.

- Citation: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529

- Edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-538 (printed 529-530 inferred)

- URL: https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u

- [TRANSCRIBED] “चन्द्रताराबलान्विते”

- source_activity_pair_support: direct_activity

- quoted_authority: Kasyapa Samhita as quoted by Samskara Ratnamala; original not seen

- scan_image: sources/pass5/scan_checks/rm_pdf537.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc486a56fd0d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Requires a day with Moon and tara strength. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.",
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


### SAGAI_VAGDANA-027

- Factor/status/class: `chandra_bala` / `T` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Requires Moon strength (same clause as S15). Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.

- Citation: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529

- Edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-538 (printed 529-530 inferred)

- URL: https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u

- [TRANSCRIBED] “चन्द्रताराबलान्विते”

- source_activity_pair_support: direct_activity

- quoted_authority: Kasyapa Samhita as quoted by Samskara Ratnamala; original not seen

- scan_image: sources/pass5/scan_checks/rm_pdf537.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc486a56fd0d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Requires Moon strength (same clause as S15). Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.",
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


### SAGAI_VAGDANA-028

- Factor/status/class: `yoga` / `T` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Requires a day pure in the five limbs (pañcāṅgaśuddhi); which yogas are impure is NOT listed here (cross-reference). Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.

- Citation: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529

- Edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-538 (printed 529-530 inferred)

- URL: https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u

- [TRANSCRIBED] “पञ्चाङ्गशुद्धिदिवसे”

- source_activity_pair_support: cross_reference_interp

- quoted_authority: Kasyapa Samhita as quoted by Samskara Ratnamala; original not seen

- scan_image: sources/pass5/scan_checks/rm_pdf537.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc486a56fd0d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Requires a day pure in the five limbs (pañcāṅgaśuddhi); which yogas are impure is NOT listed here (cross-reference). Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.",
  "source_activity_pair_support": "cross_reference_interp",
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


### SAGAI_VAGDANA-029

- Factor/status/class: `karana` / `T` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Same pañcāṅgaśuddhi clause; karana purity criteria are NOT listed here (cross-reference). Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.

- Citation: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529

- Edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-538 (printed 529-530 inferred)

- URL: https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u

- [TRANSCRIBED] “पञ्चाङ्गशुद्धिदिवसे”

- source_activity_pair_support: cross_reference_interp

- quoted_authority: Kasyapa Samhita as quoted by Samskara Ratnamala; original not seen

- scan_image: sources/pass5/scan_checks/rm_pdf537.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc486a56fd0d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Same pañcāṅgaśuddhi clause; karana purity criteria are NOT listed here (cross-reference). Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.",
  "source_activity_pair_support": "cross_reference_interp",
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


### SAGAI_VAGDANA-030

- Factor/status/class: `nakshatra` / `T` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Under the stars prescribed for marriage (cross-reference to marriage stars). Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.

- Citation: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529

- Edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-538 (printed 529-530 inferred)

- URL: https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u

- [TRANSCRIBED] “विवाहोक्तेषु ऋक्षेषु”

- source_activity_pair_support: cross_reference_interp

- quoted_authority: Kasyapa Samhita as quoted by Samskara Ratnamala; original not seen

- scan_image: sources/pass5/scan_checks/rm_pdf537.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc486a56fd0d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Under the stars prescribed for marriage (cross-reference to marriage stars). Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.",
  "source_activity_pair_support": "cross_reference_interp",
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


### SAGAI_VAGDANA-031

- Factor/status/class: `vara` / `T` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] On a weekday other than Tuesday. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.

- Citation: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529

- Edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-538 (printed 529-530 inferred)

- URL: https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u

- [TRANSCRIBED] “कुजवर्जितवासरे”

- source_activity_pair_support: direct_activity

- quoted_authority: Kasyapa Samhita as quoted by Samskara Ratnamala; original not seen

- scan_image: sources/pass5/scan_checks/rm_pdf537.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc486a56fd0d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "On a weekday other than Tuesday. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.",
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


### SAGAI_VAGDANA-032

- Factor/status/class: `procedure` / `T` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] The girl is chosen (varayet) together with a group of elderly Brahmins, with fragrances, garlands, rice and fruit. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.

- Citation: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529

- Edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-538 (printed 529-530 inferred)

- URL: https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u

- [TRANSCRIBED] “सहवृद्धद्विजगणो वरयेत्कन्यकां सतीम्”

- source_activity_pair_support: direct_activity

- quoted_authority: Kasyapa Samhita as quoted by Samskara Ratnamala; original not seen

- scan_image: sources/pass5/scan_checks/rm_pdf537.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc486a56fd0d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "The girl is chosen (varayet) together with a group of elderly Brahmins, with fragrances, garlands, rice and fruit. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.",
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


### SAGAI_VAGDANA-033

- Factor/status/class: `deity` / `T` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Shachi (Indrani) is worshipped first. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.

- Citation: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529

- Edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-538 (printed 529-530 inferred)

- URL: https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u

- [TRANSCRIBED] “आदौ कृत्वा शचीपूजां पश्चात्सर्वं समाचरेत्”

- source_activity_pair_support: direct_activity

- quoted_authority: Kasyapa Samhita as quoted by Samskara Ratnamala; original not seen

- scan_image: sources/pass5/scan_checks/rm_pdf537.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc486a56fd0d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Shachi (Indrani) is worshipped first. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.",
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


### SAGAI_VAGDANA-034

- Factor/status/class: `sequence` / `T` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Shachi puja comes first, then everything else. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.

- Citation: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Kasyapa quoted), printed p.529

- Edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-538 (printed 529-530 inferred)

- URL: https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u

- [TRANSCRIBED] “आदौ कृत्वा शचीपूजां पश्चात्सर्वं समाचरेत्”

- source_activity_pair_support: direct_activity

- quoted_authority: Kasyapa Samhita as quoted by Samskara Ratnamala; original not seen

- scan_image: sources/pass5/scan_checks/rm_pdf537.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc486a56fd0d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Shachi puja comes first, then everything else. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.",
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


### SAGAI_VAGDANA-035

- Factor/status/class: `nakshatra` / `T` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Jyotirnibandha (as quoted): Uttarashadha, the three Purvas, Shravana, Dhanishtha, Ashvini, Krittika, Anuradha, or the marriage stars (decoding given by the nibandha itself). Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.

- Citation: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Jyotirnibandha quoted), printed p.530

- Edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-538 (printed 529-530 inferred)

- URL: https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u

- [TRANSCRIBED] “विश्वर्क्षपूर्वात्रयकर्णयुग्माश्विन्यग्निमैत्रैश्च विवाहभैर्वा”

- source_activity_pair_support: direct_activity

- quoted_authority: Jyotirnibandha as quoted by Samskara Ratnamala; original not seen

- scan_image: sources/pass5/scan_checks/rm_pdf538.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc486a56fd0d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Jyotirnibandha (as quoted): Uttarashadha, the three Purvas, Shravana, Dhanishtha, Ashvini, Krittika, Anuradha, or the marriage stars (decoding given by the nibandha itself). Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.",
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


### SAGAI_VAGDANA-036

- Factor/status/class: `ritual_direction` / `T` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] The chooser faces west and chooses the girl, who faces east, with fruit etc. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.

- Citation: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (Jyotirnibandha quoted), printed p.530

- Edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-538 (printed 529-530 inferred)

- URL: https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u

- [TRANSCRIBED] “प्रत्यङ्मुखस्तां वरयेत्कुमारीं फलादिभिः प्राग्वदनां सुवेषाम्”

- source_activity_pair_support: direct_activity

- quoted_authority: Jyotirnibandha as quoted by Samskara Ratnamala; original not seen

- scan_image: sources/pass5/scan_checks/rm_pdf538.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc486a56fd0d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "The chooser faces west and chooses the girl, who faces east, with fruit etc. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.",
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


### SAGAI_VAGDANA-037

- Factor/status/class: `masa` / `T` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Another smriti (as quoted): vagdana in a month fit for marriage. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.

- Citation: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanavidhi (smrtyantara quoted), printed p.530

- Edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-538 (printed 529-530 inferred)

- URL: https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u

- [TRANSCRIBED] “कुर्याद्वैवाहिके मासि वाग्दानं द्विजसत्तमः”

- source_activity_pair_support: cross_reference_interp

- quoted_authority: unnamed smrtyantara as quoted by Samskara Ratnamala

- scan_image: sources/pass5/scan_checks/rm_pdf538.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc486a56fd0d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Another smriti (as quoted): vagdana in a month fit for marriage. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.",
  "source_activity_pair_support": "cross_reference_interp",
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


### SAGAI_VAGDANA-038

- Factor/status/class: `time_of_day` / `T` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Prayoga: at an auspicious muhurta indicated by an astrologer; no clock-time stated. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.

- Citation: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanaprayoga, printed p.530

- Edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-538 (printed 529-530 inferred)

- URL: https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u

- [TRANSCRIBED] “ज्योतिर्विदादिष्टे शुभे मुहूर्ते”

- source_activity_pair_support: cross_reference_interp

- scan_image: sources/pass5/scan_checks/rm_pdf538.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc486a56fd0d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Prayoga: at an auspicious muhurta indicated by an astrologer; no clock-time stated. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.",
  "source_activity_pair_support": "cross_reference_interp",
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


### SAGAI_VAGDANA-039

- Factor/status/class: `ritual_location` / `T` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Prayoga: the groom's father and party go to the girl's house after seeing omens and sit in the courtyard. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.

- Citation: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanaprayoga, printed p.530

- Edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-538 (printed 529-530 inferred)

- URL: https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u

- [TRANSCRIBED] “कन्यागृहमेत्य प्राङ्गण उपविशेत्”

- source_activity_pair_support: direct_activity

- scan_image: sources/pass5/scan_checks/rm_pdf538.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc486a56fd0d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Prayoga: the groom's father and party go to the girl's house after seeing omens and sit in the courtyard. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.",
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


### SAGAI_VAGDANA-040

- Factor/status/class: `other_doshas` / `T` / `nibandha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Prayoga: omens are observed before setting out (śakuna-darśana); which omens count is not stated here. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.

- Citation: Samskara Ratnamala (Bhatta Gopinatha Dikshita) Vagdanaprayoga, printed p.530

- Edition: Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-538 (printed 529-530 inferred)

- URL: https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u

- [TRANSCRIBED] “शकुनदर्शनपूर्वकं”

- source_activity_pair_support: cross_reference_interp

- scan_image: sources/pass5/scan_checks/rm_pdf538.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-dc486a56fd0d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Prayoga: omens are observed before setting out (śakuna-darśana); which omens count is not stated here. Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.",
  "source_activity_pair_support": "cross_reference_interp",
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


### SAGAI_VAGDANA-041

- Factor/status/class: `age` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Kumari-varana (and gift, mekhala-bandha) is auspicious after the 5th year from birth or conception. HISTORICAL source statement only; must not be operationalised (modern legal marriage-age law governs).

- Citation: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.146, printed p.78 (inferred)

- Edition: archive.org scan "Muhurta Prakasha or Chaturthi Lal Prakash"; imprint/date U (not title-page collated); Prakarana 5, vv.144-152, pdf 92-93 (printed 78 inferred / 79)

- URL: https://archive.org/details/muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal

- [TRANSCRIBED] “जन्मतो गर्भाधानाद्वा पंचमाब्दात्परं शुभम्”

- source_activity_pair_support: direct_activity

- scan_image: sources/pass5/scan_checks/mp_pdf92.jpg

- execution_status: research_only_scope_compilation_required

- safety_scope: historical_child_age_rule_do_not_implement

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-cf45a3ba1c89",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Kumari-varana (and gift, mekhala-bandha) is auspicious after the 5th year from birth or conception. HISTORICAL source statement only; must not be operationalised (modern legal marriage-age law governs).",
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


### SAGAI_VAGDANA-042

- Factor/status/class: `tithi` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Parallel of S14 (same verse, attributed to no authority here): avoid māsādya day, rikta, ashtami, navami. The Hindi tika reads māsādya as Shukla pratipada (commentator layer, Interp.).

- Citation: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.148 with Bhashatika, printed p.79

- Edition: archive.org scan "Muhurta Prakasha or Chaturthi Lal Prakash"; imprint/date U (not title-page collated); Prakarana 5, vv.144-152, pdf 92-93 (printed 78 inferred / 79)

- URL: https://archive.org/details/muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal

- [TRANSCRIBED] “मासाद्यदिवसं १ रिक्ता ४ । १४ अष्टमीं ८ नवमीं ९ तिथिम्”

- source_activity_pair_support: direct_activity

- scan_image: sources/pass5/scan_checks/mp_pdf93.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-cf45a3ba1c89",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Parallel of S14 (same verse, attributed to no authority here): avoid māsādya day, rikta, ashtami, navami. The Hindi tika reads māsādya as Shukla pratipada (commentator layer, Interp.).",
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


### SAGAI_VAGDANA-043

- Factor/status/class: `vara` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Parallel of S20: weekday other than Tuesday.

- Citation: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.147, printed p.79

- Edition: archive.org scan "Muhurta Prakasha or Chaturthi Lal Prakash"; imprint/date U (not title-page collated); Prakarana 5, vv.144-152, pdf 92-93 (printed 78 inferred / 79)

- URL: https://archive.org/details/muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal

- [TRANSCRIBED] “कुजवर्जितवासरे”

- source_activity_pair_support: direct_activity

- scan_image: sources/pass5/scan_checks/mp_pdf93.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-cf45a3ba1c89",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Parallel of S20: weekday other than Tuesday.",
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


### SAGAI_VAGDANA-044

- Factor/status/class: `tara_bala` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Parallel of S15: Moon and tara strength.

- Citation: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.147, printed p.79

- Edition: archive.org scan "Muhurta Prakasha or Chaturthi Lal Prakash"; imprint/date U (not title-page collated); Prakarana 5, vv.144-152, pdf 92-93 (printed 78 inferred / 79)

- URL: https://archive.org/details/muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal

- [TRANSCRIBED] “चन्द्रताराबलान्विते”

- source_activity_pair_support: direct_activity

- scan_image: sources/pass5/scan_checks/mp_pdf93.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-cf45a3ba1c89",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Parallel of S15: Moon and tara strength.",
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


### SAGAI_VAGDANA-045

- Factor/status/class: `chandra_bala` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Parallel of S16: Moon strength.

- Citation: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.147, printed p.79

- Edition: archive.org scan "Muhurta Prakasha or Chaturthi Lal Prakash"; imprint/date U (not title-page collated); Prakarana 5, vv.144-152, pdf 92-93 (printed 78 inferred / 79)

- URL: https://archive.org/details/muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal

- [TRANSCRIBED] “चन्द्रताराबलान्विते”

- source_activity_pair_support: direct_activity

- scan_image: sources/pass5/scan_checks/mp_pdf93.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-cf45a3ba1c89",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Parallel of S16: Moon strength.",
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


### SAGAI_VAGDANA-046

- Factor/status/class: `nakshatra` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass5 / new_evidence_pass5

- [Interp.] Hindi tika to v.144 ("sagai ka muhurta"): three Purvas, Krittika, three Uttaras and Rohini are best for choosing the groom (vara-varana subtype).

- Citation: Muhurta Prakasha (Chaturthi Lal, with Bhashatika) 5.144 Bhashatika, printed p.78 (inferred)

- Edition: archive.org scan "Muhurta Prakasha or Chaturthi Lal Prakash"; imprint/date U (not title-page collated); Prakarana 5, vv.144-152, pdf 92-93 (printed 78 inferred / 79)

- URL: https://archive.org/details/muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal

- [TRANSCRIBED] “पू. ३, कृ. उ. ३ रो यह नक्षत्र वरके वरनेमें श्रेष्ठ हैं”

- source_activity_pair_support: direct_activity

- commentary_layer: Hindi Bhashatika

- scan_image: sources/pass5/scan_checks/mp_pdf92.jpg

- execution_status: research_only_scope_compilation_required

- Scope contract (pass5):
```json
{
  "source_profile_id": "WITNESS-cf45a3ba1c89",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Hindi tika to v.144 (\"sagai ka muhurta\"): three Purvas, Krittika, three Uttaras and Rohini are best for choosing the groom (vara-varana subtype).",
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


### SAGAI_VAGDANA-047

- Factor/status/class: `event_relative_day` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass7 / new_evidence_pass7

- [Interp.] Same Bhrigu quote: a death in either family after vagdana blocks the marriage (betrothal-relative condition).

- Citation: Muhurta Martanda (Narayana) 4.51 comm. (p.142, n159)

- Edition: archive.org muhurta-martanda_202112, Martandavallabha Sanskrit commentary layer; leaf n = printed page + 17

- URL: https://archive.org/details/muhurta-martanda_202112

- [TRANSCRIBED] “वाग्दानानंतरंयत्रकुलयोःकस्यचिन्मृतिः”

- source_activity_pair_support: direct_activity

- quoted_authority: Bhrigu

- commentary_layer: Martandavallabha

- execution_status: research_only_scope_compilation_required

- Scope contract (pass7):
```json
{
  "source_profile_id": "WITNESS-25f02ff20ad8",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Same Bhrigu quote: a death in either family after vagdana blocks the marriage (betrothal-relative condition).",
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


### SAGAI_VAGDANA-048

- Factor/status/class: `apavada` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass7d / changed_pass7d

- [Interp.] Same Jyotishprakasha quote: after shanti and gift of a cow, the vagdana etc. are performed again (re-betrothal).

- Citation: Muhurta Martanda (Narayana) 4.51 comm. (p.144, n161)

- Edition: archive.org muhurta-martanda_202112, Martandavallabha Sanskrit commentary layer; leaf n = printed page + 17

- URL: https://archive.org/details/muhurta-martanda_202112

- [TRANSCRIBED] “शान्तिंविधायगांदत्त्वावाग्दानादिचरेत्पुनः”

- source_activity_pair_support: direct_activity

- scope_note: praudha kanya, even on the death of the parents (mother and father) (commentator, "पित्रोर्मरणेपि")

- quoted_authority: Jyotishprakasha

- commentary_layer: Martandavallabha

- execution_status: research_only_scope_compilation_required

- pass7d_source_local_copy: sources/pass7/scan_checks/transcriptions_pass7.txt

- pass7d changes (before values kept in rules.json pass7d_history): change_status, revision, scope_note

- Scope contract (pass7):
```json
{
  "source_profile_id": "WITNESS-25f02ff20ad8",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Same Jyotishprakasha quote: after shanti and gift of a cow, the vagdana etc. are performed again (re-betrothal).",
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


### SAGAI_VAGDANA-049

- Factor/status/class: `lagna` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass7 / new_evidence_pass7

- [Interp.] Saptarshis (quoted): for the acts preceding marriage — enquiry, omen, varana (choosing), giving, Shachi worship etc. — the lagna at performance must be auspicious.

- Citation: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.173, n189)

- Edition: DLI scan 2015.485552, vol. II, Muhurtadipika commentary layer

- URL: https://archive.org/details/in.ernet.dli.2015.485552

- [TRANSCRIBED] “प्रयोगलग्नं शुभं कार्यम्”

- source_activity_pair_support: direct_activity

- quoted_authority: Saptarshi

- commentary_layer: Muhurtadipika (Vishnusharman)

- execution_status: research_only_scope_compilation_required

- Scope contract (pass7):
```json
{
  "source_profile_id": "WITNESS-2a38a3f5223d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Saptarshis (quoted): for the acts preceding marriage — enquiry, omen, varana (choosing), giving, Shachi worship etc. — the lagna at performance must be auspicious.",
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


### SAGAI_VAGDANA-050

- Factor/status/class: `tithi` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass7 / new_evidence_pass7

- [Interp.] Narada (quoted): kanya-varana on a day pure in the five limbs (panchanga-shuddha).

- Citation: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.173, n189)

- Edition: DLI scan 2015.485552, vol. II, Muhurtadipika commentary layer

- URL: https://archive.org/details/in.ernet.dli.2015.485552

- [TRANSCRIBED] “पञ्चाङ्गशुद्धदिवसे चन्द्रताराबलान्विते”

- source_activity_pair_support: direct_activity

- quoted_authority: Narada

- commentary_layer: Muhurtadipika (Vishnusharman)

- execution_status: research_only_scope_compilation_required

- Scope contract (pass7):
```json
{
  "source_profile_id": "WITNESS-2a38a3f5223d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Narada (quoted): kanya-varana on a day pure in the five limbs (panchanga-shuddha).",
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


### SAGAI_VAGDANA-051

- Factor/status/class: `tara_bala` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass7 / new_evidence_pass7

- [Interp.] Narada (quoted): with Moon and tara strength.

- Citation: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.173, n189)

- Edition: DLI scan 2015.485552, vol. II, Muhurtadipika commentary layer

- URL: https://archive.org/details/in.ernet.dli.2015.485552

- [TRANSCRIBED] “पञ्चाङ्गशुद्धदिवसे चन्द्रताराबलान्विते”

- source_activity_pair_support: direct_activity

- quoted_authority: Narada

- commentary_layer: Muhurtadipika (Vishnusharman)

- execution_status: research_only_scope_compilation_required

- Scope contract (pass7):
```json
{
  "source_profile_id": "WITNESS-2a38a3f5223d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Narada (quoted): with Moon and tara strength.",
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


### SAGAI_VAGDANA-052

- Factor/status/class: `nakshatra` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass7 / new_evidence_pass7

- [Interp.] Narada (quoted): "vivāhabhasyodaye vā" — in a marriage star or at its rising (exact sense of udaya here not settled; Interp.).

- Citation: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.173, n189)

- Edition: DLI scan 2015.485552, vol. II, Muhurtadipika commentary layer

- URL: https://archive.org/details/in.ernet.dli.2015.485552

- [TRANSCRIBED] “विवाहभस्योदये वा कन्यावरणमुच्यते”

- source_activity_pair_support: direct_activity

- quoted_authority: Narada

- commentary_layer: Muhurtadipika (Vishnusharman)

- execution_status: research_only_scope_compilation_required

- Scope contract (pass7):
```json
{
  "source_profile_id": "WITNESS-2a38a3f5223d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Narada (quoted): \"vivāhabhasyodaye vā\" — in a marriage star or at its rising (exact sense of udaya here not settled; Interp.).",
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


### SAGAI_VAGDANA-053

- Factor/status/class: `nakshatra` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass7 / new_evidence_pass7

- [Interp.] Saptarshi view (as reported): for kanya-varana avoid Dhanishtha, Shravana, Ashvini; Purvashadha (apya), Ardra and the three Purvas are approved. CONFLICTS with Yavaneshvara (V6).

- Citation: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.174, n190)

- Edition: DLI scan 2015.485552, vol. II, Muhurtadipika commentary layer

- URL: https://archive.org/details/in.ernet.dli.2015.485552

- [TRANSCRIBED] “सप्तर्षिमतेन कन्यावरणे वसुविष्ण्वश्विभानि त्याज्यर्क्षाणि”

- source_activity_pair_support: direct_activity

- quoted_authority: Saptarshi

- commentary_layer: Muhurtadipika (Vishnusharman)

- execution_status: research_only_scope_compilation_required

- Scope contract (pass7):
```json
{
  "source_profile_id": "WITNESS-2a38a3f5223d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Saptarshi view (as reported): for kanya-varana avoid Dhanishtha, Shravana, Ashvini; Purvashadha (apya), Ardra and the three Purvas are approved. CONFLICTS with Yavaneshvara (V6).",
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


### SAGAI_VAGDANA-054

- Factor/status/class: `nakshatra` / `T` / `jyotisha`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass7 / new_evidence_pass7

- [Interp.] Yavaneshvara (quoted): kanya-varana in Dhanishtha (vasu), Uttarashadha (vishva), Ardra (ishvara), the Purvas, U.Bhadrapada (ahir[budhnya]; decoding Interp.), Anuradha, Ashvini, Svati. Names Dhanishtha and Ashvini which the Saptarshi view avoids.

- Citation: Vidyamadhaviya (Vidyamadhava) vol.II comm. (p.174, n190)

- Edition: DLI scan 2015.485552, vol. II, Muhurtadipika commentary layer

- URL: https://archive.org/details/in.ernet.dli.2015.485552

- [TRANSCRIBED] “वसुविश्वेश्वरपूर्वाहिर्मैत्रचश्वानिलेषु ऋक्षेषु”

- source_activity_pair_support: direct_activity

- quoted_authority: Yavaneshvara

- commentary_layer: Muhurtadipika (Vishnusharman)

- execution_status: research_only_scope_compilation_required

- Scope contract (pass7):
```json
{
  "source_profile_id": "WITNESS-2a38a3f5223d",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "Yavaneshvara (quoted): kanya-varana in Dhanishtha (vasu), Uttarashadha (vishva), Ardra (ishvara), the Purvas, U.Bhadrapada (ahir[budhnya]; decoding Interp.), Anuradha, Ashvini, Svati. Names Dhanishtha and Ashvini which the Saptarshi view avoids.",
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


### SAGAI_VAGDANA-055

- Factor/status/class: `ritual_direction` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass7 / new_evidence_pass7

- [Interp.] SGS 1.6.4: when the words are uttered they ask for the girl, the householders facing east and the visitors facing west.

- Citation: Sankhayana Grhyasutra 1.6.4

- Edition: GRETIL TEI transformation (local copy sources/pass5/sa_zAGkhAyanagRhyasUtra.txt)

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm

- [VQ] “prān.mukhā.gṛhyāḥ.pratyan.mukhā.āvahamānā”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass7):
```json
{
  "source_profile_id": "WITNESS-8cd02c23b664",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "SGS 1.6.4: when the words are uttered they ask for the girl, the householders facing east and the visitors facing west.",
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


### SAGAI_VAGDANA-056

- Factor/status/class: `procedure` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass7 / new_evidence_pass7

- [Interp.] SGS 1.6.2: on arrival they carry flowers, fruit, barley and a water-pot.

- Citation: Sankhayana Grhyasutra 1.6.2

- Edition: GRETIL TEI transformation (local copy sources/pass5/sa_zAGkhAyanagRhyasUtra.txt)

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm

- [VQ] “abhigamane.puṣpa.phala.yavān.ādāya.uda.kumbhaś.ca”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass7):
```json
{
  "source_profile_id": "WITNESS-8cd02c23b664",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "SGS 1.6.2: on arrival they carry flowers, fruit, barley and a water-pot.",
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


### SAGAI_VAGDANA-057

- Factor/status/class: `procedure` / `P` / `smriti`

- Record/atomicity: atomic_condition_evidence / single_condition_with_explicit_context

- Revision/change: pass7 / new_evidence_pass7

- [Interp.] SGS 1.6.5: when both sides agree they touch a full vessel mixed with flowers, unhusked grain, barley and gold.

- Citation: Sankhayana Grhyasutra 1.6.5

- Edition: GRETIL TEI transformation (local copy sources/pass5/sa_zAGkhAyanagRhyasUtra.txt)

- URL: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm

- [VQ] “ubhayato.rucite.pūrṇa.pātrīm.abhimṛśanti”

- source_activity_pair_support: direct_activity

- execution_status: research_only_scope_compilation_required

- Scope contract (pass7):
```json
{
  "source_profile_id": "WITNESS-8cd02c23b664",
  "activity_scope": "selection/betrothal rite (varana, vagdana, kanya-varana); not automatically a modern ring engagement",
  "predicate_as_indexed": "SGS 1.6.5: when both sides agree they touch a full vessel mixed with flowers, unhusked grain, barley and gold.",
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

lagna_shuddhi, ritu, guru_shukra_asta, adhika_masa, kharmas, holashtak, pitru_paksha, chaturmas, panchaka, hora, choghadiya, abhijit, rahu_kala, yamaganda, gulika, varjyam, dwi_tri_pushkara, ganda_moola, eclipses, regional, chandra_vasa, calendar_recording, disha_shool, scope; absence is not permission.
