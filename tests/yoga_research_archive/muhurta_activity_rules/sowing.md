# Sowing / bijopti



Revision pass3. Stable earlier IDs retained. P=typed witness; T=visually checked scan; W=secondary/unverified witness. These are evidence records, NOT production election decisions. Missing factors are not permission.

## Evidence records

### SOWING-001
- Factor: `nakshatra`; evidence: `P`; class: `jyotisha`
- Record type: `source_bundle`; atomicity: `split_parent_not_executable`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] MC2.29 refers back to ploughing stars and names Shravana,Shatabhisha,Punarvasu,Vishakha; Tue excluded. The exact additive scope of eteshu requires commentary collation; do not implement a subtractive list. Underlying ploughing includes Mula,Vishakha,Magha,chara,dhruva,mridu,kshipra.
- Citation: MC 2.28–29
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- supersedes: SOWING-001@pass2
- split_children: ['SOWING-001-P3C01', 'SOWING-001-P3C02']

### SOWING-002
- Factor: `other_doshas`; evidence: `P`; class: `jyotisha`
- Record type: `evidence_assertion`; atomicity: `scope_or_crossreference_not_executable`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Solar-star relative sowing/ploughing chakra in2.29 encoded numbers; not decoded here, executable table U.
- Citation: MC 2.29
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- supersedes: SOWING-002@pass2
- atomicity_review_note: A scope/reference/attribution assertion rather than an independent executable condition; retain original wording.

### SOWING-003
- Factor: `karana`; evidence: `P`; class: `jyotisha`
- Record type: `evidence_assertion`; atomicity: `reviewed_single_predicate_or_scoped_table`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Gara explicitly supports agriculture and seed sowing.
- Citation: BS99.4
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm
- [VQ] “kṛṣi^bīja^gṛha^āśraya^jāni gare”
- supersedes: SOWING-003@pass2
- atomicity_review_note: One factor predicate or alternative-value table after manual review. Lists remain one predicate; qualifications remain in source scope.

### SOWING-004
- Factor: `nakshatra`; evidence: `P`; class: `nibandha`
- Record type: `source_bundle`; atomicity: `split_parent_not_executable`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Rajamartanda quoted: Rohini,Shravana,three Uttaras,Punarvasu,Magha,Hasta,Pushya,Ashvini,Revati,Mrigashira,Shatabhisha,Swati,Vishakha;Thu/Sun/Mon/Fri/Wed;good lagna for sowing,planting AND harvesting. Do not confuse Rajamartanda with Muhurta Martanda.
- Citation: Nirnayasindhu III purvardha, Krshi, Rajamartanda
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://www.transliteral.org/pages/z130730234637/view
- supersedes: SOWING-004@pass2
- split_children: ['SOWING-004-P3C01', 'SOWING-004-P3C02', 'SOWING-004-P3C03']

### SOWING-001-P3C01
- Factor: `nakshatra`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] MC 2.29 refers to ploughing stars and additionally names Shravana/Shatabhisha/Punarvasu/Vishakha; exact additive scope remains unresolved.
- Citation: MC 2.28–29
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- split_from: SOWING-001
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of SOWING-001. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### SOWING-001-P3C02
- Factor: `vara`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Tuesday excluded for sowing in the cited clause.
- Citation: MC 2.28–29
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- split_from: SOWING-001
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of SOWING-001. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### SOWING-004-P3C01
- Factor: `nakshatra`; evidence: `P`; class: `nibandha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Rajamartanda quoted: Rohini/Shravana/three Uttaras/Punarvasu/Magha/Hasta/Pushya/Ashvini/Revati/Mrigashira/Shatabhisha/Swati/Vishakha.
- Citation: Nirnayasindhu III purvardha, Krshi, Rajamartanda
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://www.transliteral.org/pages/z130730234637/view
- split_from: SOWING-004
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of SOWING-004. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### SOWING-004-P3C02
- Factor: `vara`; evidence: `P`; class: `nibandha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Rajamartanda: Thu/Sun/Mon/Fri/Wed.
- Citation: Nirnayasindhu III purvardha, Krshi, Rajamartanda
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://www.transliteral.org/pages/z130730234637/view
- split_from: SOWING-004
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of SOWING-004. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### SOWING-004-P3C03
- Factor: `lagna`; evidence: `P`; class: `nibandha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Good lagna for sowing/planting/harvesting; source’s multi-activity scope retained.
- Citation: Nirnayasindhu III purvardha, Krshi, Rajamartanda
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://www.transliteral.org/pages/z130730234637/view
- split_from: SOWING-004
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of SOWING-004. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### SOWING-005
- Factor: `nakshatra`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] Uttara Ashadha supports seed planting.
- Citation: Muhurta Ganapati 4.36
- Edition: 1885 Naval Kishore Press witness, Archive catalog identification; selected lithograph pages visually read
  https://archive.org/details/MuhurtaGanapati1885NavalKishorePress
- [TRANSCRIBED] “बीजारोपविभूषाद्य”
- execution_status: research_only_scope_compilation_required

### SOWING-006
- Factor: `nakshatra`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] Hasta trio/Magha/Pushya/three Uttaras/Rohini/Mrigashira/Dhanishtha/Revati/Ashvini/Mula/Anuradha.
- Citation: Muhurta Ganapati 11.132–133
- Edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated
  https://vedicpupil.in/library/books/muhurta-ganapati/chapter-11?page=3
- [VQ] “बीजोप्ति”
- verification_scope: Typed Sanskrit primary-work witness directly read; claimed1910 print ancestry unverified. Do not relabel as1885 scan verification.
- execution_status: research_only_scope_compilation_required

### SOWING-007
- Factor: `other_doshas`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] Rahu-star seed wheel numeric groups printed in133 total27 when initial number read8; word-number typography conflicts. Keep arithmetic candidate non-executable pending scan.
- Citation: Muhurta Ganapati 11.133–134
- Edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated
  https://vedicpupil.in/library/books/muhurta-ganapati/chapter-11?page=3
- [VQ] “असच्छुभं क्रमाज्ज्ञेयं”
- verification_scope: Typed Sanskrit primary-work witness directly read; claimed1910 print ancestry unverified. Do not relabel as1885 scan verification.
- execution_status: research_only_scope_compilation_required

### SOWING-008
- Factor: `nakshatra`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] Mridu/dhruva/kshipra plus Magha/Swati/Dhanishtha/Mula in seed-sowing prescription; Hindi gloss helps decode compact root.
- Citation: Narada Samhita (Jyotisha) 6.42
- Edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog
  https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress
- verification_scope: Direct1906 scan visually read; OCR/XML used only as finding aid.
- execution_status: research_only_scope_compilation_required

## Remaining factor gaps
No indexed activity-specific assertion: tithi, paksha, tara_bala, chandra_bala, yoga, lagna_shuddhi, masa, ayana, ritu, guru_shukra_asta, adhika_masa, kharmas, holashtak, pitru_paksha, chaturmas, panchaka, bhadra, hora, choghadiya, abhijit, rahu_kala, yamaganda, gulika, dur_muhurta, varjyam, dwi_tri_pushkara, ganda_moola, eclipses, apavada, regional, chandra_vasa, age, calendar_recording, deity, disha_shool, event_relative_day, procedure, ritual_direction, ritual_location, sequence, time_of_day, scope.
A factor marked present still may lack all values, exceptions, regional school, edition verification or source agreement. Shared windows are separately indexed; no default precedence inferred.
