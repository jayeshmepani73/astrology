# Vehicle purchase / first driving

Modern cars/bikes: use explicit modern compilation; classical animal mounting is an analogy only.

Revision pass3. Stable earlier IDs retained. P=typed witness; T=visually checked scan; W=secondary/unverified witness. These are evidence records, NOT production election decisions. Missing factors are not permission.

## Evidence records

### VEHICLE_PURCHASE-001
- Factor: `nakshatra`; evidence: `P`; class: `jyotisha`
- Record type: `source_bundle`; atomicity: `split_parent_not_executable`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Movable Punarvasu,Swati,Shravana,Dhanishtha,Shatabhisha best; sweet/small stars also first drive.
- Citation: Drik vehicle purchase notes
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026
- [VQ] “Chara and Dwiswabhava Lagna are good for driving and buying a new vehicle.”
- supersedes: VEHICLE_PURCHASE-001@pass2
- split_children: ['VEHICLE_PURCHASE-001-P3C01', 'VEHICLE_PURCHASE-001-P3C02']

### VEHICLE_PURCHASE-002
- Factor: `lagna`; evidence: `P`; class: `jyotisha`
- Record type: `source_bundle`; atomicity: `split_parent_not_executable`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Movable Aries/Cancer/Libra/Capricorn; dual Gemini/Virgo/Sagittarius/Pisces. Fortify auspicious lagna.
- Citation: Drik vehicle purchase notes
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026
- supersedes: VEHICLE_PURCHASE-002@pass2
- split_children: ['VEHICLE_PURCHASE-002-P3C01', 'VEHICLE_PURCHASE-002-P3C02']

### VEHICLE_PURCHASE-003
- Factor: `rahu_kala`; evidence: `P`; class: `jyotisha`
- Record type: `source_bundle`; atomicity: `split_parent_not_executable`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Avoid Rahu-kala overlap; reject windows shorter5min; windows starting after21:00 omitted by display policy, not a classical prohibition.
- Citation: Drik vehicle purchase notes
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026
- supersedes: VEHICLE_PURCHASE-003@pass2
- split_children: ['VEHICLE_PURCHASE-003-P3C01', 'VEHICLE_PURCHASE-003-P3C02', 'VEHICLE_PURCHASE-003-P3C03']

### VEHICLE_PURCHASE-004
- Factor: `pitru_paksha`; evidence: `P`; class: `jyotisha`
- Record type: `evidence_assertion`; atomicity: `reviewed_single_predicate_or_scoped_table`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Page explicitly rejects Pitru Paksha; no complete timeless date-rule inferred from generated calendar.
- Citation: Drik 2026 vehicle calendar
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026
- [VQ] “No Auspicious Muhurat due to Pitru Paksha”
- supersedes: VEHICLE_PURCHASE-004@pass2
- atomicity_review_note: One factor predicate or alternative-value table after manual review. Lists remain one predicate; qualifications remain in source scope.

### VEHICLE_PURCHASE-001-P3C01
- Factor: `nakshatra`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Movable Punarvasu/Swati/Shravana/Dhanishtha/Shatabhisha best in Drik vehicle note.
- Citation: Drik vehicle purchase notes
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026
- [VQ] “Chara and Dwiswabhava Lagna are good for driving and buying a new vehicle.”
- split_from: VEHICLE_PURCHASE-001
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VEHICLE_PURCHASE-001. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VEHICLE_PURCHASE-001-P3C02
- Factor: `scope`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Sweet/small stars are also specified for first drive; do not silently equate first use and purchase.
- Citation: Drik vehicle purchase notes
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026
- [VQ] “Chara and Dwiswabhava Lagna are good for driving and buying a new vehicle.”
- split_from: VEHICLE_PURCHASE-001
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VEHICLE_PURCHASE-001. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VEHICLE_PURCHASE-002-P3C01
- Factor: `lagna`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Drik recommends movable or dual signs; one union whitelist.
- Citation: Drik vehicle purchase notes
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026
- split_from: VEHICLE_PURCHASE-002
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VEHICLE_PURCHASE-002. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VEHICLE_PURCHASE-002-P3C02
- Factor: `lagna_shuddhi`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Fortify auspicious lagna; precise fortification not invented.
- Citation: Drik vehicle purchase notes
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026
- split_from: VEHICLE_PURCHASE-002
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VEHICLE_PURCHASE-002. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VEHICLE_PURCHASE-003-P3C01
- Factor: `rahu_kala`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Drik rejects Rahu-kala overlap for vehicle windows.
- Citation: Drik vehicle purchase notes
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026
- split_from: VEHICLE_PURCHASE-003
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VEHICLE_PURCHASE-003. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VEHICLE_PURCHASE-003-P3C02
- Factor: `scope`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Under-five-minute windows excluded by display policy, not classical ban.
- Citation: Drik vehicle purchase notes
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026
- split_from: VEHICLE_PURCHASE-003
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VEHICLE_PURCHASE-003. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VEHICLE_PURCHASE-003-P3C03
- Factor: `scope`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Windows starting after 21:00 omitted by display policy, not classical ban.
- Citation: Drik vehicle purchase notes
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026
- split_from: VEHICLE_PURCHASE-003
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VEHICLE_PURCHASE-003. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

## Remaining factor gaps
No indexed activity-specific assertion: tithi, paksha, vara, tara_bala, chandra_bala, yoga, karana, masa, ayana, ritu, guru_shukra_asta, adhika_masa, kharmas, holashtak, chaturmas, panchaka, bhadra, hora, choghadiya, abhijit, yamaganda, gulika, dur_muhurta, varjyam, dwi_tri_pushkara, ganda_moola, eclipses, other_doshas, apavada, regional, chandra_vasa, age, calendar_recording, deity, disha_shool, event_relative_day, procedure, ritual_direction, ritual_location, sequence, time_of_day.
A factor marked present still may lack all values, exceptions, regional school, edition verification or source agreement. Shared windows are separately indexed; no default precedence inferred.
