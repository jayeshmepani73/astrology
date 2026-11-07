# Vastu-shanti / vastu-archana



Revision pass3. Stable earlier IDs retained. P=typed witness; T=visually checked scan; W=secondary/unverified witness. These are evidence records, NOT production election decisions. Missing factors are not permission.

## Evidence records

### VASTU_SHANTI-001
- Factor: `nakshatra`; evidence: `P`; class: `jyotisha`
- Record type: `evidence_assertion`; atomicity: `reviewed_single_predicate_or_scoped_table`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Mridu,dhruva,kshipra,chara,Mula for vastu worship and bhutabali.
- Citation: MC 13.3
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- [VQ] “मृदु ध्रुवक्षिप्रचरेषु मूलभे वास्त्वर्चनं भूतबलिं च कारयेत्”
- supersedes: VASTU_SHANTI-001@pass2
- atomicity_review_note: One factor predicate or alternative-value table after manual review. Lists remain one predicate; qualifications remain in source scope.

### VASTU_SHANTI-002
- Factor: `lagna_shuddhi`; evidence: `P`; class: `jyotisha`
- Record type: `source_bundle`; atomicity: `split_parent_not_executable`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Benefics1/2/3/4/5/7/9/10/11; malefics3/6/11 from verse’s kendra/trikona/aya/dhana/tri expression.
- Citation: MC 13.3
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- supersedes: VASTU_SHANTI-002@pass2
- split_children: ['VASTU_SHANTI-002-P3C01', 'VASTU_SHANTI-002-P3C02']

### VASTU_SHANTI-003
- Factor: `apavada`; evidence: `P`; class: `nibandha`
- Record type: `evidence_assertion`; atomicity: `reviewed_single_predicate_or_scoped_table`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Matsya quoted: vastu-shamana before renovation,garden,house-entry,new-prasada,building transformation,door transformation. Separate ritual prerequisite, not new-day filter.
- Citation: Nirnayasindhu III purvardha, Matsya quote
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://www.transliteral.org/pages/z130731000521/view
- supersedes: VASTU_SHANTI-003@pass2
- atomicity_review_note: One factor predicate or alternative-value table after manual review. Lists remain one predicate; qualifications remain in source scope.

### VASTU_SHANTI-004
- Factor: `procedure`; evidence: `P`; class: `smriti`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `new`
- [Interp.] House/site sprinkled three times clockwise in this house-establishment rite; not a lunar election.
- Citation: Apastamba Grhyasutra17.13; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries
- Edition: GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries
  https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm
- [VQ] “triḥ pradakṣiṇamantarato 'gāraṃ niveśanaṃ vā pariṣicya”

### VASTU_SHANTI-002-P3C01
- Factor: `lagna_shuddhi`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Benefics in1/2/3/4/5/7/9/10/11.
- Citation: MC 13.3
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- split_from: VASTU_SHANTI-002
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VASTU_SHANTI-002. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VASTU_SHANTI-002-P3C02
- Factor: `lagna_shuddhi`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Malefics in3/6/11.
- Citation: MC 13.3
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- split_from: VASTU_SHANTI-002
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VASTU_SHANTI-002. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VASTU_SHANTI-005
- Factor: `nakshatra`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] Vastu worship: Shravana trio, Mrigashira/Mula/Anuradha/Revati, Hasta trio, Punarvasu/three Uttaras/Pushya/Rohini/Ashvini.
- Citation: Muhurta Ganapati 22.26–27
- Edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated
  https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22
- [VQ] “वास्तोरभ्यर्चनं शस्तं”
- verification_scope: Typed Sanskrit primary-work witness directly read; claimed1910 print ancestry unverified. Do not relabel as1885 scan verification.
- execution_status: research_only_scope_compilation_required

### VASTU_SHANTI-006
- Factor: `sequence`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] Bali offering precedes Vastu worship in this prescription.
- Citation: Muhurta Ganapati 22.27
- Edition: VedicPupil typed Sanskrit; publisher claims Sri Venkateshvara Steam Press, Mumbai 1910, mula only; claim NOT independently scan-collated
  https://vedicpupil.in/library/books/muhurta-ganapati/chapter-22
- [VQ] “बलिदानपुरःसरम्”
- verification_scope: Typed Sanskrit primary-work witness directly read; claimed1910 print ancestry unverified. Do not relabel as1885 scan verification.
- execution_status: research_only_scope_compilation_required

### VASTU_SHANTI-007
- Factor: `sequence`; evidence: `P`; class: `smriti`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] After punyaha proclamation perform Vastu homa in installation sequence; not a universal house-entry rule.
- Citation: Kamika Agama, Purva 68/70.62
- Edition: Vishvasa typed witness, printed pages 190–193 markers; imprint U. Header/colophon calls patala68; internal verses numbered70.x; BOTH retained
  https://vishvasa.github.io/AgamaH_shaivaH/sampradAyaH/28-Agama-sampradAyaH/AgamaH/28/kAmikAgamaH/1/68_pratimApratiShThAvidhiH/
- [VQ] “वास्तुहोमं तु कारयेत्”
- source_class_mapping_note: The required six-class vocabulary has no agama. smriti is a broad post-Vedic normative administrative bucket, NOT a claim this Agama is a Dharmasmrti. text_type is authoritative; future schema may add agama.
- execution_status: research_only_scope_compilation_required

## Remaining factor gaps
No indexed activity-specific assertion: tithi, paksha, vara, tara_bala, chandra_bala, yoga, karana, lagna, masa, ayana, ritu, guru_shukra_asta, adhika_masa, kharmas, holashtak, pitru_paksha, chaturmas, panchaka, bhadra, hora, choghadiya, abhijit, rahu_kala, yamaganda, gulika, dur_muhurta, varjyam, dwi_tri_pushkara, ganda_moola, eclipses, other_doshas, regional, chandra_vasa, age, calendar_recording, deity, disha_shool, event_relative_day, ritual_direction, ritual_location, time_of_day, scope.
A factor marked present still may lack all values, exceptions, regional school, edition verification or source agreement. Shared windows are separately indexed; no default precedence inferred.
