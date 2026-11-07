# Vivaha / marriage

Election for the ceremony; matching/kuta is a separate dependency, not a substitute for election.

Revision pass3. Stable earlier IDs retained. P=typed witness; T=visually checked scan; W=secondary/unverified witness. These are evidence records, NOT production election decisions. Missing factors are not permission.

## Evidence records

### VIVAH-001
- Factor: `nakshatra`; evidence: `P`; class: `jyotisha`
- Record type: `source_bundle`; atomicity: `split_parent_not_executable`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Without vedha: Mrigashira, Hasta, Mula, Anuradha, Magha, Rohini, Revati, three Uttaras and Swati. Do not globally reject Mula/Magha as gandamula.
- Citation: MC 6.55–58
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- [VQ] “निर्वेधैः शशिकरमूलमैत्रपित्र्यब्राह्मान्त्योत्तरपवनैः शुभो विवाहः”
- supersedes: VIVAH-001@pass2
- split_children: ['VIVAH-001-P3C01', 'VIVAH-001-P3C02']

### VIVAH-002
- Factor: `tithi`; evidence: `P`; class: `jyotisha`
- Record type: `evidence_assertion`; atomicity: `reviewed_single_predicate_or_scoped_table`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Reject rikta (4,9,14) and amavasya in this verse; it does not give Raman’s additional exclusions.
- Citation: MC 6.55
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- supersedes: VIVAH-002@pass2
- atomicity_review_note: One factor predicate or alternative-value table after manual review. Lists remain one predicate; qualifications remain in source scope.

### VIVAH-003
- Factor: `lagna_shuddhi`; evidence: `P`; class: `jyotisha`
- Record type: `source_bundle`; atomicity: `split_parent_retained`
- Revision/status: `pass2` / `changed_and_split`
- [Interp.] No planet in seventh from lagna or Moon (jamitra); Mars eighth and Venus sixth disfavoured; Moon/lagna lord not sixth/eighth. Exact planet-placement prescriptions and exceptions must remain separate, not compressed to one empty-house rule.
- Citation: MC 6.67,86–88
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- supersedes: VIVAH-003@pass1
- split_children: ['VIVAH-003-C01', 'VIVAH-003-C02', 'VIVAH-003-C03', 'VIVAH-003-C04']

### VIVAH-004
- Factor: `other_doshas`; evidence: `P`; class: `jyotisha`
- Record type: `evidence_assertion`; atomicity: `reviewed_unresolved`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Three gandantas, kartari, Moon conjunction, birth-lagna/rashi eighth and twelfth amsha issues; vedha/lata/pata/upagraha; rising/setting/navamsha defects.
- Citation: MC 6.43–51,56–71,81–88,108–110
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- supersedes: VIVAH-004@pass2
- atomicity_review_note: Several named doshas remain an unexpanded source index; commentary and precise predicate scope missing.

### VIVAH-005
- Factor: `varjyam`; evidence: `P`; class: `jyotisha`
- Record type: `evidence_assertion`; atomicity: `reviewed_unresolved`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Visha-nadi starts are encoded by star in 6.49–51; length four nadis scaled by actual star duration /60. Numeric table not decoded here because typed witness is visibly broken; U for executable offsets.
- Citation: MC 6.49–51
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- supersedes: VIVAH-005@pass2
- atomicity_review_note: Varjyam scaling and cryptogram not losslessly decoded in this witness; not an executable condition.

### VIVAH-006
- Factor: `apavada`; evidence: `P`; class: `jyotisha`
- Record type: `evidence_assertion`; atomicity: `reviewed_unresolved`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Budha/Shukra/Guru in kendra/trikona cancel specified defect groups in 6.89, not every imaginable ban. Additional cancellation claims in 6.68,90–91; keep all scopes distinct.
- Citation: MC 6.68,88–91
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- supersedes: VIVAH-006@pass2
- atomicity_review_note: Several apavada target groups and verses not yet individually collated; do not flatten to universal cancellation.

### VIVAH-007
- Factor: `abhijit`; evidence: `P`; class: `jyotisha`
- Record type: `evidence_assertion`; atomicity: `scope_or_crossreference_not_executable`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Wednesday Abhijit is prohibited among weekday durmuhurtas; Abhijit nakshatra definition in 6.55 is a DIFFERENT entity.
- Citation: MC 6.52–55
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- supersedes: VIVAH-007@pass2
- atomicity_review_note: A scope/reference/attribution assertion rather than an independent executable condition; retain original wording.

### VIVAH-008
- Factor: `regional`; evidence: `P`; class: `jyotisha`
- Record type: `source_bundle`; atomicity: `split_parent_not_executable`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Upagraha in Kuru/Bahlika; pata-star in Kalinga/Vanga; lata in Saurashtra/Shalva; vedha all countries.
- Citation: MC 6.63,69
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- supersedes: VIVAH-008@pass2
- split_children: ['VIVAH-008-P3C01', 'VIVAH-008-P3C02', 'VIVAH-008-P3C03', 'VIVAH-008-P3C04']

### VIVAH-009
- Factor: `apavada`; evidence: `P`; class: `jyotisha`
- Record type: `evidence_assertion`; atomicity: `reviewed_unresolved`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Godhuli declared free of many election checks in 6.100, yet 6.102 gives restrictions. Preserve both.
- Citation: MC 6.100–102
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- [VQ] “नास्यामृक्षं न तिथिकरणं नैव लग्नस्य चिन्ता”
- supersedes: VIVAH-009@pass2
- atomicity_review_note: Godhuli allowance and restrictions need full clause-to-clause extraction.

### VIVAH-010
- Factor: `masa`; evidence: `T`; class: `jyotisha`
- Record type: `source_bundle`; atomicity: `split_parent_not_executable`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Good Magha, Phalguna, Vaishakha, Jyeshtha; ordinary Kartika/Margashirsha. Some allow Pausha with Sun Capricorn and Chaitra with Sun Aries. Tamil Ashadha before Sun Cancer differs from Andhra/Karnataka objection.
- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- supersedes: VIVAH-010@pass2
- split_children: ['VIVAH-010-P3C01', 'VIVAH-010-P3C02', 'VIVAH-010-P3C03', 'VIVAH-010-P3C04', 'VIVAH-010-P3C05']

### VIVAH-011
- Factor: `tithi`; evidence: `T`; class: `jyotisha`
- Record type: `source_bundle`; atomicity: `split_parent_retained`
- Revision/status: `pass2` / `changed_and_split`
- [Interp.] Reject Krishna 11 through amavasya, rikta, 8,12,6; best Shukla 2,3,5,7,10,11,13.
- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- supersedes: VIVAH-011@pass1
- split_children: ['VIVAH-011-C01', 'VIVAH-011-C02', 'VIVAH-011-C03', 'VIVAH-011-C04']

### VIVAH-012
- Factor: `vara`; evidence: `T`; class: `jyotisha`
- Record type: `source_bundle`; atomicity: `split_parent_retained`
- Revision/status: `pass2` / `changed_and_split`
- [Interp.] Mon/Wed/Thu/Fri best; Sun/Sat middling; Tue rejected.
- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- supersedes: VIVAH-012@pass1
- split_children: ['VIVAH-012-C01', 'VIVAH-012-C02', 'VIVAH-012-C03']

### VIVAH-013
- Factor: `yoga`; evidence: `T`; class: `jyotisha`
- Record type: `evidence_assertion`; atomicity: `reviewed_single_predicate_or_scoped_table`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Scan confirms printed Dhruva in rejected list with Vyatipata,Mrityu,Ganda,Vajra,Shula,Vishkambha,Atiganda,Vyaghata,Parigha. This is not merely an OCR error; keep printed reading unresolved.
- Citation: Raman, Muhurtha, 1948 first-edition witness, IX p.102
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- supersedes: VIVAH-013@pass2
- atomicity_review_note: One factor predicate or alternative-value table after manual review. Lists remain one predicate; qualifications remain in source scope.

### VIVAH-014
- Factor: `abhijit`; evidence: `P`; class: `jyotisha`
- Record type: `evidence_assertion`; atomicity: `scope_or_crossreference_not_executable`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Drik expressly says Abhijit unsuitable for marriage and upanayana; contrast Narada witness below.
- Citation: Drik, About Abhijit Muhurat
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://www.drikpanchang.com/muhurat/daily/abhijit-muhurat.html
- [VQ] “Abhijit Muhurat is also not suitable for Manglik activities like marriage and Upanayana ceremonies.”
- supersedes: VIVAH-014@pass2
- atomicity_review_note: A scope/reference/attribution assertion rather than an independent executable condition; retain original wording.

### VIVAH-015
- Factor: `abhijit`; evidence: `W`; class: `jyotisha`
- Record type: `evidence_assertion`; atomicity: `reviewed_unresolved`
- Revision/status: `pass3` / `changed_pass3`
- [Interp.] Narada marriage chapter in blog witness allows Abhijit and godhuli, including regional godhuli preference. Blog chapter numbering 27 differs from 1906 contents chapter 29; edition unresolved.
- Citation: Naradasamhita blog witness 27.144–148
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://ptvaishnavi.blogspot.com/2022/02/Narad-samhita-adhyay-27.html
- [VQ] “चतुर्थमभिजिल्लग्नमुदयर्क्षात्तु सप्तमम् ।। गोधूलिकं तदुभयं विवाहे पुत्रपौत्रदम् ॥ १४४ ॥”
- supersedes: VIVAH-015@pass2
- atomicity_review_note: Blog witness is secondary; pass3 adds direct Narada evidence under new IDs, without erasing blog provenance.

### VIVAH-011-C01
- Factor: `paksha`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `split`
- [Interp.] Raman marriage rejectsKrishna11 throughamavasya.
- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- split_from: VIVAH-011
- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-011; source bundle remains authoritative.

### VIVAH-011-C02
- Factor: `tithi`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `split`
- [Interp.] Raman marriage rejectsrikta4/9/14.
- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- split_from: VIVAH-011
- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-011; source bundle remains authoritative.

### VIVAH-011-C03
- Factor: `tithi`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `split`
- [Interp.] Raman marriage rejects8/12/6.
- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- split_from: VIVAH-011
- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-011; source bundle remains authoritative.

### VIVAH-011-C04
- Factor: `tithi`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `split`
- [Interp.] Raman marriage prefersShukla2/3/5/7/10/11/13.
- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- split_from: VIVAH-011
- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-011; source bundle remains authoritative.

### VIVAH-012-C01
- Factor: `vara`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `split`
- [Interp.] Raman marriage prefersMon/Wed/Thu/Fri.
- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- split_from: VIVAH-012
- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-012; source bundle remains authoritative.

### VIVAH-012-C02
- Factor: `vara`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `split`
- [Interp.] Raman marriage treatsSun/Sat asmiddling.
- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- split_from: VIVAH-012
- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-012; source bundle remains authoritative.

### VIVAH-012-C03
- Factor: `vara`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `split`
- [Interp.] Raman marriage rejectsTuesday.
- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- split_from: VIVAH-012
- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-012; source bundle remains authoritative.

### VIVAH-003-C01
- Factor: `lagna_shuddhi`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `split`
- [Interp.] MC marriage: no planet7from lagna orMoon (jamitra).
- Citation: MC 6.67,86–88
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- split_from: VIVAH-003
- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-003; source bundle remains authoritative.

### VIVAH-003-C02
- Factor: `lagna_shuddhi`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `split`
- [Interp.] MC marriage: Mars8 disfavoured, exceptions in6.88 remain.
- Citation: MC 6.67,86–88
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- split_from: VIVAH-003
- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-003; source bundle remains authoritative.

### VIVAH-003-C03
- Factor: `lagna_shuddhi`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `split`
- [Interp.] MC marriage: Venus6 disfavoured, exceptions in6.88 remain.
- Citation: MC 6.67,86–88
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- split_from: VIVAH-003
- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-003; source bundle remains authoritative.

### VIVAH-003-C04
- Factor: `lagna_shuddhi`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `split`
- [Interp.] MC marriage: Moon/lagna lord not6/8, preserve6.86–88 context.
- Citation: MC 6.67,86–88
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- split_from: VIVAH-003
- condition_context: Inherits activity, stage, prerequisites and all limiting context of retained parent VIVAH-003; source bundle remains authoritative.

### VIVAH-016
- Factor: `ayana`; evidence: `P`; class: `smriti`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `new`
- [Interp.] Uttarayana prescribed for the four explicitly named rites; no unlisted activity inherits it.
- Citation: Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- Edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
  https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm
- [VQ] “udag.ayana.āpūryamāṇa.pakṣe.kalyāṇe.nakṣatre”

### VIVAH-017
- Factor: `paksha`; evidence: `P`; class: `smriti`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `new`
- [Interp.] Waxing fortnight prescribed for the four explicitly named rites.
- Citation: Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- Edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
  https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm
- [VQ] “āpūryamāṇa.pakṣe”

### VIVAH-018
- Factor: `nakshatra`; evidence: `P`; class: `smriti`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `new`
- [Interp.] An auspicious star required, but this sutra gives no exhaustive named-star list.
- Citation: Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- Edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
  https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm
- [VQ] “kalyāṇe.nakṣatre”

### VIVAH-019
- Factor: `apavada`; evidence: `P`; class: `smriti`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `new`
- [Interp.] Some authorities allow marriage at all times; retained as a separate authorial alternative, not a cancellation of every later dosha.
- Citation: Asvalayana Grhyasutra1.4.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- Edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
  https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm
- [VQ] “sārvakālam.eke.vivāham.”

### VIVAH-020
- Factor: `regional`; evidence: `P`; class: `smriti`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `new`
- [Interp.] Marriage must take account of high/low local and village customs; no modern state mapping is supplied.
- Citation: Asvalayana Grhyasutra1.7.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
- Edition: A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020
  https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm
- [VQ] “jana.pada.dharmā.grāma.dharmāś.ca”

### VIVAH-021
- Factor: `ritual_location`; evidence: `P`; class: `smriti`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `new`
- [Interp.] These five rites performed outside the hall/house (bahih-salayam); no automatic application to unnamed rites.
- Citation: Sankhayana Grhyasutra1.5.2; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9)
- Edition: H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9)
  https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm
- [VQ] “pañcasu.bahiḥ.śālāyām.”

### VIVAH-022
- Factor: `tara_bala`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `new`
- [Interp.] Same verse disapproves birth star for marriage/simanta/travel and similar auspicious acts; preserve named scope.
- Citation: VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42
- Edition: VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U
  https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina
- [TRANSCRIBED] “निन्द्यं”

### VIVAH-023
- Factor: `panchaka`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `new`
- [Interp.] Raman activity-scoped arithmetic-panchaka: avoid Roga remainder8; other panchaka families not imported. For new_job this records the source term occupation, not every hiring stage.
- Citation: Raman MuhurthaIII printed21/PDF26
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://archive.org/details/in.ernet.dli.2015.128092

### VIVAH-024
- Factor: `panchaka`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `new`
- [Interp.] Raman activity-scoped arithmetic-panchaka: avoid Mrityu remainder1; other panchaka families not imported. For new_job this records the source term occupation, not every hiring stage.
- Citation: Raman MuhurthaIII printed21/PDF26
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://archive.org/details/in.ernet.dli.2015.128092

### VIVAH-025
- Factor: `tara_bala`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition`; atomicity: `single_editorial_condition`
- Revision/status: `pass2` / `new`
- [Interp.] Raman explicitly calls natal star inauspicious for marriage; same paragraph says nuptials favourable. The word-scope ambiguity is retained, not silently reconciled.
- Citation: Raman MuhurthaIII printed22/PDF27
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://archive.org/details/in.ernet.dli.2015.128092

### VIVAH-001-P3C01
- Factor: `nakshatra`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Marriage star whitelist: Mrigashira, Hasta, Mula, Anuradha, Magha, Rohini, Revati, three Uttaras, Swati. Mula/Magha are not globally prohibited.
- Citation: MC 6.55–58
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- [VQ] “निर्वेधैः शशिकरमूलमैत्रपित्र्यब्राह्मान्त्योत्तरपवनैः शुभो विवाहः”
- split_from: VIVAH-001
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-001. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VIVAH-001-P3C02
- Factor: `other_doshas`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] The marriage-star prescription is qualified by absence of vedha.
- Citation: MC 6.55–58
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- [VQ] “निर्वेधैः शशिकरमूलमैत्रपित्र्यब्राह्मान्त्योत्तरपवनैः शुभो विवाहः”
- split_from: VIVAH-001
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-001. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VIVAH-008-P3C01
- Factor: `regional`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Upagraha consideration is specified for Kuru/Bahlika.
- Citation: MC 6.63,69
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- split_from: VIVAH-008
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-008. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VIVAH-008-P3C02
- Factor: `regional`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Pata-star consideration is specified for Kalinga/Vanga.
- Citation: MC 6.63,69
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- split_from: VIVAH-008
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-008. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VIVAH-008-P3C03
- Factor: `regional`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Lata consideration is specified for Saurashtra/Shalva.
- Citation: MC 6.63,69
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- split_from: VIVAH-008
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-008. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VIVAH-008-P3C04
- Factor: `regional`; evidence: `P`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Vedha consideration is specified for all countries.
- Citation: MC 6.63,69
- Edition: U — printed edition/imprint not independently identified; see literal citation and source register
  https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः
- split_from: VIVAH-008
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-008. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VIVAH-010-P3C01
- Factor: `masa`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Raman: Magha, Phalguna, Vaishakha, Jyeshtha good; Kartika and Margashirsha ordinary.
- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- split_from: VIVAH-010
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-010. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VIVAH-010-P3C02
- Factor: `apavada`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Some authorities permit Pausha when Sun is in Capricorn.
- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- split_from: VIVAH-010
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-010. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VIVAH-010-P3C03
- Factor: `apavada`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Some authorities permit Chaitra when Sun is in Aries.
- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- split_from: VIVAH-010
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-010. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VIVAH-010-P3C04
- Factor: `regional`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Tamil practice permits Ashadha marriage before Sun enters Cancer.
- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- split_from: VIVAH-010
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-010. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VIVAH-010-P3C05
- Factor: `regional`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_inherited_context`
- Revision/status: `pass3` / `new_split_child_pass3`
- [Interp.] Raman reports Andhra/Karnataka objection to the Ashadha practice; retain separately from Tamil permission.
- Citation: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102
- Edition: B.V.Raman, Muhurtha, first-edition1948 witness; publisher not title-page verified
  https://archive.org/details/in.ernet.dli.2015.128092
- split_from: VIVAH-010
- condition_context: Retains source, authority, ritual stage, antecedents and limiting context of VIVAH-010. Sibling alternatives/authority differences are NOT automatically conjuncts.
- execution_status: research_only_scope_compilation_required

### VIVAH-026
- Factor: `nakshatra`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] Pushya excludes marriage, even though it is praised for other works.
- Citation: Muhurta Ganapati 4.23
- Edition: 1885 Naval Kishore Press witness, Archive catalog identification; selected lithograph pages visually read
  https://archive.org/details/MuhurtaGanapati1885NavalKishorePress
- [TRANSCRIBED] “विवाहं वर्जयित्वा”
- execution_status: research_only_scope_compilation_required

### VIVAH-027
- Factor: `masa`; evidence: `P`; class: `nibandha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] Nirnayasindhu quotes Kaladarsha allowing all twelve months IF marriage at night; source’s historical category discussion retained, not a modern universal permit.
- Citation: Nirnayasindhu III, Vivaha-masa-nirnaya, Kaladarsha quotation
- Edition: TransLiteral Sanskrit+Marathi typed witness, third pariccheda Vivaha-masa-nirnaya; print edition/page U; quotation is direct from nibandha, NOT direct Narada/Vasishtha original verification
  https://www.transliteral.org/pages/z130726005726/view
- [VQ] “निशिचेत्सर्वेषुद्वादशस्वपि”
- execution_status: research_only_scope_compilation_required

### VIVAH-028
- Factor: `masa`; evidence: `P`; class: `nibandha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] Nibandha quotes Vatsya: entire year; different from Raibhya’s ayana condition.
- Citation: Nirnayasindhu III, same section, Vatsya quotation
- Edition: TransLiteral Sanskrit+Marathi typed witness, third pariccheda Vivaha-masa-nirnaya; print edition/page U; quotation is direct from nibandha, NOT direct Narada/Vasishtha original verification
  https://www.transliteral.org/pages/z130726005726/view
- [VQ] “वात्स्योवर्षमनूनमिच्छति”
- execution_status: research_only_scope_compilation_required

### VIVAH-029
- Factor: `ayana`; evidence: `P`; class: `nibandha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] Nibandha quotes Raibhya: uttarayana.
- Citation: Nirnayasindhu III, same section, Raibhya quotation
- Edition: TransLiteral Sanskrit+Marathi typed witness, third pariccheda Vivaha-masa-nirnaya; print edition/page U; quotation is direct from nibandha, NOT direct Narada/Vasishtha original verification
  https://www.transliteral.org/pages/z130726005726/view
- [VQ] “रैभ्योयनंचोत्तरं”
- execution_status: research_only_scope_compilation_required

### VIVAH-030
- Factor: `ritu`; evidence: `P`; class: `nibandha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] Nibandha reports Mandavya disciples excluding spring.
- Citation: Nirnayasindhu III, same section, Mandavya quotation
- Edition: TransLiteral Sanskrit+Marathi typed witness, third pariccheda Vivaha-masa-nirnaya; print edition/page U; quotation is direct from nibandha, NOT direct Narada/Vasishtha original verification
  https://www.transliteral.org/pages/z130726005726/view
- [VQ] “वसंतमृतुंविहाय”
- execution_status: research_only_scope_compilation_required

### VIVAH-031
- Factor: `masa`; evidence: `P`; class: `nibandha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] Nibandha quotes Narada good Magha/Phalguna/Vaishakha/Jyeshtha; Kartika/Margashirsha middling, others criticized. This is NOT direct Narada-samhita collation.
- Citation: Nirnayasindhu III, same section, Narada quotation
- Edition: TransLiteral Sanskrit+Marathi typed witness, third pariccheda Vivaha-masa-nirnaya; print edition/page U; quotation is direct from nibandha, NOT direct Narada/Vasishtha original verification
  https://www.transliteral.org/pages/z130726005726/view
- [VQ] “कार्तिकोमार्गशीर्षश्चमध्यमौ”
- execution_status: research_only_scope_compilation_required

### VIVAH-032
- Factor: `abhijit`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] Abhijit and godhulika are expressly said auspicious for marriage AND maunjibandhana in29.144. They are named windows, not a duration algorithm. Direct scan evidence; retain conflict with modern blanket bans.
- Citation: Narada Samhita (Jyotisha) 29.144; printed181/PDF191
- Edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog
  https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress
- verification_scope: Direct1906 scan visually read; OCR/XML used only as finding aid.
- execution_status: research_only_scope_compilation_required

### VIVAH-033
- Factor: `regional`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] Godhulika especially praised for Prachya and Kalinga; Abhijit praised in all countries. Ancient territory names are not silently mapped to present-day North/South presets.
- Citation: Narada Samhita (Jyotisha) 29.145; printed181/PDF191
- Edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog
  https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress
- verification_scope: Direct1906 scan visually read; OCR/XML used only as finding aid.
- execution_status: research_only_scope_compilation_required

### VIVAH-034
- Factor: `abhijit`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] Abhijit described at midday, with praise for removing faults. Neither a quantified interval nor automatic cancellation of every other rule is supplied here.
- Citation: Narada Samhita (Jyotisha) 29.146–147; printed181/PDF191
- Edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog
  https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress
- verification_scope: Direct1906 scan visually read; OCR/XML used only as finding aid.
- execution_status: research_only_scope_compilation_required

### VIVAH-035
- Factor: `nakshatra`; evidence: `T`; class: `jyotisha`
- Record type: `atomic_condition_evidence`; atomicity: `single_condition_with_context`
- Revision/status: `pass3` / `new_evidence_pass3`
- [Interp.] Revati supports marriage.
- Citation: Narada Samhita (Jyotisha) 6.25; printed72/PDF82
- Edition: Khemraj Press 1906 catalog witness; 316-page scan; chapter numbering follows this witness, not earlier blog
  https://archive.org/details/NaradSamhitaJyotish1906KhemrajPress
- verification_scope: Direct1906 scan visually read; OCR/XML used only as finding aid.
- execution_status: research_only_scope_compilation_required

## Remaining factor gaps
No indexed activity-specific assertion: chandra_bala, karana, lagna, guru_shukra_asta, adhika_masa, kharmas, holashtak, pitru_paksha, chaturmas, bhadra, hora, choghadiya, rahu_kala, yamaganda, gulika, dur_muhurta, dwi_tri_pushkara, ganda_moola, eclipses, chandra_vasa, age, calendar_recording, deity, disha_shool, event_relative_day, procedure, ritual_direction, sequence, time_of_day, scope.
A factor marked present still may lack all values, exceptions, regional school, edition verification or source agreement. Shared windows are separately indexed; no default precedence inferred.
