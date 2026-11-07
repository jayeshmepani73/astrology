# Sagai / vagdana / kanya-varana

Modern engagement is not automatically identical to kanya-varana or vara-varana. Separate stages; no rule transfer without explicit mapping.

Revision pass3. Stable earlier IDs retained. P=typed witness; T=visually checked scan; W=secondary/unverified witness. These are evidence records, NOT production election decisions. Missing factors are not permission.

## Evidence records

### SAGAI_VAGDANA-001
- Factor: `nakshatra`; evidence: `P`; class: `jyotisha`
- Record type: `source_bundle`; atomicity: `split_parent_not_executable`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Kanya-varana: Uttara Ashadha, Swati, Shravana, three Purvas, Anuradha, Dhanishtha, Krittika, or marriage-appropriate stars. Vara-varana separately: dhruva stars, Krittika and three Purvas.
- Citation: MC 6.10–11
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- [VQ] “विश्वस्वातीवैष्णवपूर्वात्रयमैत्रैर्वभ्वाग्नेयैर्वा करपीडोचितऋक्षैः”
- supersedes: SAGAI_VAGDANA-001@pass2
- split_children: ['SAGAI_VAGDANA-001-P3C01', 'SAGAI_VAGDANA-001-P3C02']

### SAGAI_VAGDANA-002
- Factor: `vara`; evidence: `P`; class: `jyotisha`
- Record type: `evidence_assertion`; atomicity: `scope_or_crossreference_not_executable`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Verse 6.11 says an auspicious day; no numeric weekday whitelist supplied here.
- Citation: MC 6.11
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- supersedes: SAGAI_VAGDANA-002@pass2
- atomicity_review_note: A scope/reference/attribution assertion rather than an independent executable condition; retain original wording.

### SAGAI_VAGDANA-001-P3C01
- Factor: `nakshatra`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Kanya-varana: Uttara Ashadha, Swati, Shravana, three Purvas, Anuradha, Dhanishtha, Krittika, or marriage-appropriate stars.
- Citation: MC 6.10–11
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- [VQ] “विश्वस्वातीवैष्णवपूर्वात्रयमैत्रैर्वभ्वाग्नेयैर्वा करपीडोचितऋक्षैः”
- split_from: SAGAI_VAGDANA-001
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of SAGAI_VAGDANA-001. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### SAGAI_VAGDANA-001-P3C02
- Factor: `nakshatra`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Vara-varana, separately: dhruva stars, Krittika and three Purvas.
- Citation: MC 6.10–11
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- [VQ] “विश्वस्वातीवैष्णवपूर्वात्रयमैत्रैर्वभ्वाग्नेयैर्वा करपीडोचितऋक्षैः”
- split_from: SAGAI_VAGDANA-001
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of SAGAI_VAGDANA-001. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### SAGAI_VAGDANA-003
- Factor: `masa`; evidence: `P`; class: `nibandha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] Jyotirgarga/Rajamartanda via Acaracudamani quoted here: kanya-samvarana allows ten months excluding Chaitra/Pausha; do not equate with every modern engagement.
- Citation: Nirnayasindhu III, same section, Acaracudamani quotation
- Edition: TransLiteral Sanskrit+Marathi typed witness, third pariccheda Vivaha-masa-nirnaya; print edition/page U; quotation is direct from nibandha, NOT direct Narada/Vasishtha original verification
  https://www.transliteral.org/pages/z130726005726/view
- [VQ] “कन्यासंवरणेषुच दशमासाः”
- execution_status: research_only_scope_compilation_required

## Remaining factor gaps
No indexed activity-specific assertion: tithi, paksha, tara_bala, chandra_bala, yoga, karana, lagna, lagna_shuddhi, ayana, ritu, guru_shukra_asta, adhika_masa, kharmas, holashtak, pitru_paksha, chaturmas, panchaka, bhadra, hora, choghadiya, abhijit, rahu_kala, yamaganda, gulika, dur_muhurta, varjyam, dwi_tri_pushkara, ganda_moola, eclipses, other_doshas, apavada, regional, chandra_vasa, age, calendar_recording, deity, disha_shool, event_relative_day, procedure, ritual_direction, ritual_location, sequence, time_of_day, scope.
A factor marked present still may lack all values, exceptions, regional school, edition verification or source agreement. Shared windows are separately indexed; no default precedence inferred.
