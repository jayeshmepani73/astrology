# Gold / jewellery purchase

Acquisition, manufacture, storage and wearing are separate. Most classical jewellery verses concern wearing/manufacture, not buying.

Revision pass3. Stable earlier IDs retained. P=typed witness; T=visually checked scan; W=secondary/unverified witness. These are evidence records, NOT production election decisions. Missing factors are not permission.

## Evidence records

### GOLD_JEWELLERY_PURCHASE-001
- Factor: `lagna_shuddhi`; evidence: `T`; class: `jyotisha`
- Record type: `source_bundle`; atomicity: `split_parent_retained`
- Revision/status: `pass2` / `changed_and_split`
- [Interp.] Buying jewellery: Sun and Moon well placed/aspected; usual unfavourable tithis/stars omitted here rather than guessed.
- Citation: Raman, Muhurtha, 1948 first-edition witness, X p.110–111
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- supersedes: GOLD_JEWELLERY_PURCHASE-001@pass1
- split_children: ['GOLD_JEWELLERY_PURCHASE-001-C01', 'GOLD_JEWELLERY_PURCHASE-001-C02']

### GOLD_JEWELLERY_PURCHASE-002
- Factor: `nakshatra`; evidence: `P`; class: `jyotisha`
- Record type: `evidence_assertion`; atomicity: `reviewed_single_predicate_or_scoped_table`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Generic BUYING stars MC2.16: Revati,Shatabhisha,Ashvini,Swati,Shravana,Chitra. This is generic purchase, not a gold-specific auspicious-festival rule.
- Citation: MC 2.16
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- [VQ] “पौष्णाम्बुपाश्विनीवातश्रवश्चित्राः क्रये शुभाः”
- supersedes: GOLD_JEWELLERY_PURCHASE-002@pass2
- atomicity_review_note: One factor predicate or alternative-value table after manual review. Lists remain one predicate; qualifications remain in source scope.

### GOLD_JEWELLERY_PURCHASE-001-C01
- Factor: `other_doshas`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `split`
- [Interp.] Raman jewellerypurchase Sunwellplaced/aspected.
- Citation: Raman, Muhurtha, 1948 first-edition witness, X p.110–111
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- split_from: GOLD_JEWELLERY_PURCHASE-001
- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent GOLD_JEWELLERY_PURCHASE-001; source bundle remains authoritative.

### GOLD_JEWELLERY_PURCHASE-001-C02
- Factor: `other_doshas`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `split`
- [Interp.] Raman jewellerypurchase Moonwellplaced/aspected; notanatalMoonrelativepredicate.
- Citation: Raman, Muhurtha, 1948 first-edition witness, X p.110–111
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- split_from: GOLD_JEWELLERY_PURCHASE-001
- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent GOLD_JEWELLERY_PURCHASE-001; source bundle remains authoritative.

## Remaining factor gaps
No indexed activity-specific assertion: tithi, paksha, vara, tara_bala, chandra_bala, yoga, karana, lagna, lagna_shuddhi, masa, ayana, ritu, guru_shukra_asta, adhika_masa, kharmas, holashtak, pitru_paksha, chaturmas, panchaka, bhadra, hora, choghadiya, abhijit, rahu_kala, yamaganda, gulika, dur_muhurta, varjyam, dwi_tri_pushkara, ganda_moola, eclipses, apavada, regional, chandra_vasa, age, calendar_recording, deity, disha_shool, event_relative_day, procedure, ritual_direction, ritual_location, sequence, time_of_day, scope.
A factor marked present still may lack all values, exceptions, regional school, edition verification or source agreement. Shared windows are separately indexed; no default precedence inferred.
