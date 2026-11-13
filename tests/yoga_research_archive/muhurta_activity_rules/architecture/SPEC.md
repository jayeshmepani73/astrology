# Muhurta activity architecture — pass-4 architecture on frozen PASS7 EXTRACT corpus (schema 4.0.0)

## 0. Subject / mode / shape / format / assumptions

- Subject: rule architecture for 59 muhurta activities from the frozen PASS7D corpus `frozen_pass7d/rules.json` (sources from `frozen_pass7/` and `frozen_pass7d/sources/`).
- Mode: EXTRACT. Lossless: every raw record is copied verbatim into `normalized_corpus.json` (`raw`), with tiers T0–T4 and a ledger.
- Frozen input: `frozen_pass7/FROZEN_MANIFEST.json` sha256 `0a56eb3e827d7680ae9b61a2c2594bfbe4bdb87f8c76007459131fbb9643360e`, frozen_at 2026-11-12T09:59:53.473007 IST, reported revision UNREPORTED (not independently verified). 1997 frozen files; drift check passes in validate.py.
- Verification: all source claims are the corpus's own (source_status_claim). Independent primary-source verification done in this run: **0**.
- Arithmetic: integers within ±9007199254740991; exact quantities as {"numerator","denominator"} decimal strings; floats rejected; no eval — closed predicate AST (MEMBER, CONTAINS, EQ_FIELDS, GE, GT, CMP, ALL, ANY, NOT, NOT_STATED, SWITCH), three-state logic. SWITCH nodes are specialised from config.optional_flags before evaluation.
- Shape: record → profile (activity × work × edition family × layer) → activity. Precedence only within the stating source.

### 0.1 Owner decisions (relayed by J, 2026-11-12) and file verification

| # | Decision (relayed by J) | Implementation / file verification |
|---|---|---|
| 1 | Exclude records with rule_architect_exclusion=true; keep them as provenance and count them. | 8 records excluded (SAGAI_VAGDANA-021, VIVAH-152, SIMANTONNAYANA-077, GRIHA_PRAVESH_NEW-063, GRIHA_PRAVESH_OLD-010, VEHICLE_PURCHASE-003, VEHICLE_PURCHASE-003-P3C01, CONTRACTS-002); VEHICLE_PURCHASE-003 is also a source bundle (overlap 1). Ledger PROVENANCE_ARCHITECT_EXCLUDED; never evaluated; config may not disable/enable them. |
| 2 | Modern factors are computed only with text_tied_to_activity_retain; otherwise modern_factor_out_of_scope, distinct from NOT_STATED and unknown. | 12 retain-tagged records in files (11 active; DEBT_REPAYMENT-002 is a bundle). Retained records stay GATING; only VIVAH-007 (abhijit) is executable — the others lack an in-text definition and are NON_EXECUTABLE. Non-retained modern-factor records get role MODERN_FACTOR_OUT_OF_SCOPE; coverage status modern_factor_out_of_scope. |
| 3 | The 9 hora-filed records become time_of_day; in VIVAH-076/129 hora = D2 varga; SAMAVARTANA-003 and -003-P3C01 stay ambiguous. | 12 records are filed factor=hora: the 9 reinterpreted (GARBHADHANA-002-P3C03, GARBHADHANA-004-P3C05, NAMKARANA-002-P3C10, UPANAYANA-002-P3C03, UPANAYANA-003-P3C03, TRAVEL-005-P3C01/02/03, ROYAL_CORONATION-001-P3C07) + SAMAVARTANA-003 (bundle) + SAMAVARTANA-003-P3C01 (AMBIGUOUS_TERM, non-executable) + CONTRACTS-002 (excluded). VIVAH-076 is filed lagna and VIVAH-129 apavada (not hora); both tagged D2_VARGA_DIVISION_NOT_PLANETARY_HORA, NOT_FORMALIZED. |
| 4 | Use source_activity_pair_support; general, cross-reference and narrative records never resolve an activity condition. | After PASS4B/PASS7B: 212 active NON_RESOLVING_EVIDENCE; 699 formerly untagged active records: 116 tagged by PASS7B (applied via pair_support_tags.json), 583 PASS7B-unresolved → NOT_DECIDING (latent gating 16) — see 0.2b and discrepancies. |
| 5 | Keep DNI flags on SAGAI_VAGDANA-041 and SIMANTONNAYANA-092; use SIMANTONNAYANA-151. | Exactly these two records carry do_not_implement; both NON_EXECUTABLE/DO_NOT_IMPLEMENT and never evaluated. SIMANTONNAYANA-151 (Hemadri quoting Vishnu: 6th or 8th month) is EXECUTABLE. |
| 6 | Griha pravesh apurva, sapurva, dvandva and jirna stay separate; P7-C01 becomes selectable variants. | Files hold 3 activities (griha_pravesh_new = apurva, griha_pravesh_after_travel = sapurva, griha_pravesh_old = old house incl. dvandva/jirna/dvyatmaka terms). They are never merged; dvandva vs jirna separation inside griha_pravesh_old is available only via the P7-C01 options (record/source-term level). |
| 7 | All P6-C01..09 and P7-C01..10 kept verbatim as selectable variants; precedence only within the stating source; no cross-source precedence. | 19 groups carried with verbatim title/note/record list (validator check variant_verbatim:*). Edges apply only SAME_SOURCE (work+edition+layer); P4-EDGE-013 (cross-source) and P4-EDGE-006 (cross-edition) are recorded but never applied. |
| 8 | Where texts are silent, emit explicit NOT_STATED_IN_TEXTS. | coverage.json gives every activity×factor a status; evaluator returns NOT_STATED (NO_APPLICABLE_RULE / ALL_APPLICABLE_RULES_SILENT) and factor_status NOT_STATED_IN_TEXTS. |
| 9 | Chhathi: verify there are no panchang conditions; keep its ritual records. | Neonatal chhathi has no panchang condition in any source. The only panchang-based chhathi record is CHHATHI_SHASHTHI_PUJA-003 (Brahmavaivarta monthly Shukla-shashthi festival), kept on its own stage monthly_shashthi_not_neonatal. Ritual records kept as NON_GATING:RITUAL_INSTRUCTION. |
| 10 | Completeness rule: a profile classifier is complete when every text-stated condition for that activity in that source is executable. | Implemented as the profile certificate (COMPLETE iff ≥1 gating condition, all executable, and all same-source edges targeting it executable). |

### 0.2 Discrepancies between J's description and the files (files followed)

1. Retain-tagged records: files have 12 text_tied_to_activity_retain records (11 active + bundle DEBT_REPAYMENT-002), not 10.
2. Hora: files have 12 records filed factor=hora; 9 match the time_of_day reinterpretation; the other 3 are SAMAVARTANA-003 (bundle), SAMAVARTANA-003-P3C01 (ambiguous) and CONTRACTS-002 (excluded). VIVAH-076 and VIVAH-129 are filed as lagna and apavada, not hora.
3. SAMAVARTANA-003 is a source bundle (provenance only); the gating ambiguity sits on its atomic child SAMAVARTANA-003-P3C01.
4. Griha pravesh: files define 3 activities, not 4 subtypes; dvandva and jirna (and dvyatmaka) share griha_pravesh_old and are distinguishable only by the P7-C01 source-term options.
5. Exclusions: 8 records carry rule_architect_exclusion=true; VEHICLE_PURCHASE-003 is both bundle and excluded, so provenance-only total is 133 (125 bundles-only + 7 excluded-only + 1 both).
6. Modern web/documentary records without an exclusion flag remain active (e.g. Drik VIVAH-014, CHHATHI_SHASHTHI_PUJA-007, GRIHA_PRAVESH_NEW-008-P3C01..03, TRAVEL-010, VEHICLE_PURCHASE-001/002/004 children; Saam TV SIMANTONNAYANA-034; Gujarati Vishwakosh CHHATHI-017). Added optional flag include_modern_and_documentary_profiles (default true) instead of excluding them.
7. PASS4B: 699 active records had no source_activity_pair_support tag in frozen pass-7. J decision 4 (relayed by J) makes them non-deciding until tagged. PASS7B (consumed per parent steering message after it landed mid-run) decided 116 (direct_activity 103, narrative_attestation_not_rule 5, general_entry_rule_entry_type_not_specified 5, contextual_activity 3) and left 583 unresolved (no_quote_on_record 494, quote_does_not_decide 89); 116+583=699 verified. The decided values are itemized only in the post-PASS7B research rules.json (fields source_activity_pair_support/_basis/_revision); pass7b_answers.json itemizes only the 583 unresolved and gives the 116 as counts — values taken from rules.json and cross-checked against those counts (exact match).
8. PASS7B answers.2c vs steering text: the steering message says drop the praudha reading; VIVAH-188 itself contains प्रौढायां कन्यकायां and PASS7B says the allowance applies to the grown girl. The P7-EDGE-001 guard now follows the steering (all VIVAH-187 conjuncts, no praudha/parent conjunct); whether प्रौढायां stays as scope is listed as judgment call J-8.
9. PASS7B answers.2c: P7-EDGE-001 as encoded in frozen precedence_pass7.json has winner VIVAH-188 only; VIVAH-187 is not a winner/guard term. The runtime guard is now the VIVAH-187 conjunction (guard_source_record VIVAH-187); the raw edge object is kept verbatim.
10. Modern switch (J decision 5): the corpus types Muhurtha (B.V.Raman) as text_type modern_compilation (140 records), so the default-FALSE switch excludes Raman as well as Drik, Saam TV, Gujarati Vishwakosh and Shri BhumaNiketan. J named only Drik/Saam TV/Vishwakosh; files followed (J-10). After PASS7B most Raman records are pair-support unresolved anyway.
11. CHHATHI_SHASHTHI_PUJA-021: PASS7B answers.2a quotes the full line ending पूर्वरात्रे, which the record quote omits; पूर्वरात्रे is already its own same-source record CHHATHI_SHASHTHI_PUJA-022 (REQUIRE purvaratra segment, extent NOT_STATED).
12. PASS7_REPORT states full_activity_certificates 0; that is the old whole-activity rule. Under the per-source rule there are 40 COMPLETE profiles (after PASS4B/PASS7B), while  still 0 activities have every gating profile complete.
13. Legacy edge EX-RAMAN-NEWENTRY-NAVAMSHA retired: pass4 split GRIHA_PRAVESH_NEW-007-C03 and P4-EDGE-007 now carries that exception (flag apply_newentry_navamsha_exception).
14. GRIHA_PRAVESH_NEW-030/031/032 carried pass3 models, but their text says the entry type is unspecified; overridden to SUBTYPE_UNBOUND_EVIDENCE (not applied to apurva).
15. TRAVEL-008 has source status W; its pass3 model is kept as PARTIAL (not certifying).
16. P7-EDGE-001 names winner VIVAH-188 (a commentator scope note) and target VIVAH-186; PASS4B runtime guard = VIVAH-187 conjunction (runtime.guard_source_record), exception_record removed.
17. Frozen manifest timestamps are 2026-11-12 IST and revision is UNREPORTED; revision not independently verified.

### 0.2b PASS4B decisions (relayed by J) and PASS7B application

| # | Decision | Implementation |
|---|---|---|
| J-(4) | Untagged records are not activity-deciding until tagged (relayed by J). | role NOT_DECIDING:* keeps the latent model; tags land through `pair_support_tags.json` + `build_scripts/pair_tags.py` (validated: record exists, untagged in frozen corpus, value in frozen vocabulary, evidence present). PASS7B: 116 tags applied, 583 listed as unresolved → NOT_STATED evidence, never deciding. Profiles left with only such records get certificate NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED → NOT_STATED / PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED. |
| J-(5) | include_modern_and_documentary_profiles default FALSE (relayed by J). | config.json default false; switch retained; activity voting excludes those profiles by default; counts reported both ways. |
| J-(3) | dvandva/jirna stay under griha_pravesh_old, separable via P7-C01 options (relayed by J). | unchanged; P7-C01 options kept. |
| PASS7B 2a | CHHATHI-021 is not a required day; two options. | P7A-ALT-CHHATHI-021 (FIVE_AND_SIX / SIX_ONLY); पूर्वरात्रे in CHHATHI-022, extent NOT_STATED. |
| PASS7B 2b | No quote joins CHHATHI-006/-010. | P7A-ALT-CHHATHI-BKS-WINDOW dropped; both retained; precedence NOT_STATED; both PASS7B-unresolved (not deciding). |
| PASS7B 2c | P7-EDGE-001 guard as text. | guard = VIVAH-187 conjunction (death after vagdana, मासमंतरात् NOT_STATED, shanti, cow, vagdana redone); never TRUE; edge applied three-state, not certifiable. |
| PASS7B 3 | CHHATHI-003 monthly Shukla shashthi festival, narrative. | tag narrative_attestation_not_rule → NON_RESOLVING_EVIDENCE. |

### 0.2c PASS4B formalization judgment calls for J to confirm

- **J-1**: A bare list of values with no polarity word (e.g. "Vara-varana: dhruva stars, ...", "Rohini, the Uttaras, Mula ...") is read as ALLOW (permission when matched, silent otherwise), never REQUIRE. Positive evaluative words (auspicious/praised/recommended/prescribed) also -> ALLOW. Only explicit "only" -> REQUIRE.
- **J-10**: CONFIRMED by J (relayed by J, PASS4C): Muhurtha (B.V. Raman) is a modern compilation, excluded by default behind include_modern_and_documentary_profiles.
- **J-11**: NEW (PASS4C, for J): tithi classes nanda/bhadra/jaya/rikta/purna are cyclic over paksha ordinals 1..15 (nanda {1,6,11}, rikta {4,9,14} ...). Stated explicitly in NP 1.56.136 (त्रिरावृत्त्या क्रमात्); other witnesses list first-cycle names or the full ordinals. PASS7D: CONFIRMED by J (relayed by J): rikta etc. use the cyclic repeat NP 1.56.136 states.
- **J-12**: ANSWERED by J (relayed by J, PASS7D): deity names are decoded ONLY via a cited corpus deity-to-nakshatra table (T-MC-2.1, T-BS-97.4-5, T-VVS-14.1 and its gloss, T-NS-74-gloss, T-VMO-246; quotes re-read from the frozen files and sha256-pinned, build_scripts/decodings.py). The PASS7D-confirmed MC decodings cite their table rows. Synonym/gloss/ordinal decodings carry decoding_kind=synonym_gloss (J named आग्नेय, अहि, अन्त्य) and decide only while include_synonym_gloss_decodings=true (default true). PASS7D OCR readings (31 confirmed + Vidyamadhaviya 1.17 corrected) are clean and cite the PASS7D page transcription. NS साधारण भरणी is Hindi-gloss only → not_stated member (does not decide). NP chara/ugra stay READING_UNCERTAIN (non-deciding). OCR tokens PASS7D did not confirm stay non-deciding.
- **J-13**: CONFIRMED by J (relayed by J, PASS7D): Abhijit stays a member of MC kshipra with span NOT_STATED (NOT_STATED member; MC kshipra predicates PARTIAL).
- **J-14**: CONFIRMED by J (relayed by J, PASS7D): the Narada Samhita 6.33-34 label alignment (chara/mridu/ugra) stays, tagged decoding_basis=cross_source_reading with citations to the NP 1.56.177-179 structure and the clean parallel copy (W-NS-6.33-34-parallel), behind include_cross_source_readings (default true).
- **J-15**: ANSWERED by J (relayed by J, PASS7D): AND CHHATHI_SHASHTHI_PUJA-006 and -010 only if they come from the same text (one profile); different sources stay in separate profiles and are never combined. Verified: -006 is the Brahmakarmasamuccaya procedure itself; -010 is a mediated quotation of the Samskararatnamala (witness_relationship=mediated_quotation, attributed_authority=Samskararatnamala) → different source → separate profiles (no conjunction). Applied to every mediated_quotation record (profile "<host> quoting <authority>").
- **J-16**: NEW (PASS7D, for J): decoding_kind=synonym_gloss is applied to every token decoded only through a gloss/synonym/ordinal, not only the three J named (also NS सूर्य/द्विदैवत्य/अम्बुप/अहि/अन्त्य, VVS सर्प/सुरसचिव/अन्त्य, NP dvidaivatya/antya/ahi). Tokens no cited table decodes (VVS पुरन्दर, कोणप, शिव, अम्बुजयोनि, सौम्य, श्वसनसख; NP sūrayā, indu) are NOT_STATED members; OCR-damaged VVS forms PASS7D did not confirm (पूवत्रितयं, मित्रक्षम्, श्रुतिभात्तितयं, पञ्चमस्द्भं) are NOT_STATED members. Per J-12, every other VVS 6.x star-list token comes from the djvu OCR and PASS7D confirmed only सुरसचिव (v.32), so they are non-deciding (NOT_STATED, reason OCR_READING_NOT_CONFIRMED_BY_PASS7D) whatever their decoding; the VVS star definitions unlock no record. 7D-FINAL-1.0.1: AGREED by J (relayed by J, 2026-11-13 18:28 IST, spec 7D-FINAL-1.0.1): keep as implemented.
- **J-17**: NEW (PASS7D, for J): cross-source class resolution uses the classical definitions whose every token is decoded without a switch (no undecoded/unconfirmed/gloss-only token, no J-14 alignment) when at least one exists; definitions with undecoded tokens are silent on those members and are not counted as conflicting. If none is fully decoded, all usable definitions are used (conflicts → variants). 7D-FINAL-1.0.1: AGREED by J (relayed by J, 2026-11-13 18:28 IST, spec 7D-FINAL-1.0.1): keep as implemented.
- **J-18**: NEW (PASS7D, for J): the Vidyamadhaviya commentary split of dual signs ("तस्य पूर्वमर्धं स्थिरमन्यच्चरम्") is encoded with the half-sign boundary at 15° of the sign (exact 15/1), assuming the standard 30° sign, which the quote does not state; the point 15° itself is NOT_STATED (no endpoint convention in the text). Applied to lagna.sign via lagna.degree_in_sign; for other sign fields the dual-sign part is NOT_STATED. 7D-FINAL-1.0.1: ANSWERED by J (relayed by J, 2026-11-13 18:28 IST, spec 7D-FINAL-1.0.1): use a 30° sign only if a corpus text states it; otherwise the boundary and everything that depends on it stays NOT_STATED. Search result: FOUND. The Martandavallabha (Narayana's commentary on Muhurta Martanda) states "राशिभागास्त्रिंशत् ३०" (the bhagas of a rashi are thirty) in three frozen OCR copies (W-MM-comm-rashi30, -kh1904, -ia2021) and gives the hora as the first and the other 15 bhagas (W-MM-comm-hora15-ia2021); Vriddha-Vasishtha Samhita shadvarga v.95 "त्रंशदभागं [= त्रिंशद्भागं] लग्नमितं तदर्द्धतुलिता तु होराख्या" corroborates (W-VVS-6.95). All pinned by quote and sha256. The sign length 30 is a cross-source constant for the Vidyamadhaviya split, so the dual-half part decides only while include_cross_source_definitions=true (default true); off → NOT_STATED. Boundary 15 = 30/2 exact; the point 15 stays NOT_STATED.
- **J-19**: NEW (PASS7D, for J): GRIHA_PRAVESH_AFTER_TRAVEL-002 (moved to travel by PASS7D) and TRAVEL-019 state the same MC 11.80-81 exception in the same profile (P7D-N02). It is kept (ID and evidence) as NON_GATING:SAME_SOURCE_OVERLAP_P7D_N02 and counted once, through TRAVEL-019 (the record already modelled as the P4-EDGE-021/022 guard). No precedence between them is asserted. 7D-FINAL-1.0.1: AGREED by J (relayed by J, 2026-11-13 18:28 IST, spec 7D-FINAL-1.0.1): keep as implemented.
- **J-2**: "three Uttaras"/"the Uttaras" and "three Purvas"/"Purvas" are read literally as the three Uttara/Purva nakshatras (as in the pass-7 hand models SAGAI-006..008, VIVAH-100); this upgrades pass-3 PARTIAL models GRIHA_PRAVESH_NEW-016 and GRIHA_PRAVESH_OLD-006 that left them unexpanded.
- **J-20**: NEW (PASS7D, for J): SURGERY_MEDICAL-001-P3C05 (KP p.162) and SURGERY_MEDICAL-005 (Raman p.167) now state that 4th/9th/14th are PRESCRIBED; encoded ALLOW tithi.ordinal ∈ {4,9,14} (J-1: prescribed → ALLOW, not REQUIRE). Previously SURGERY_MEDICAL-001-P3C05 resolved "Rikta" through cross-source definitions; the numbers are now in the record. 7D-FINAL-1.0.1: AGREED by J (relayed by J, 2026-11-13 18:28 IST, spec 7D-FINAL-1.0.1): surgery tithis encoded ALLOW; REQUIRE only if the text says "only". Check: KP p.162 ("operations with surgical instruments should commence on … coinciding with Chathurthi, Navami, or Chathurdhasi") and Raman p.167 ("All surgical operations should be commenced on … coinciding with the 4th, 9th or 14th lunar day") are English; neither has "only"/"solely"/"exclusively" (and no एव/केवल/ही — no Sanskrit or Hindi text in either record). ALLOW kept.
- **J-21**: NEW (7D-FINAL-1.0.2, for J): one counting reading per profile per evaluation — all day-count records of a profile are read under A together or under B together (a single source is taken to count one way); readings are never mixed across records of one profile.
- **J-22**: NEW (7D-FINAL-1.0.2, for J): ablatives and "after" phrases that name the event (जन्मतः, जननात्, शिशुजननात्, जननाशौच-, सूतके पुत्रजन्मनि, निर्गमात्, प्रवेशात्, જન્મ પછી, Samskara Kaustubha "तत्र प्रथमे नैमित्तिकश्राद्धादौ") are read as naming the event only; none says whether the event day is day 0 or day 1, so every listed record is dual-reading.
- **J-23**: NEW (7D-FINAL-1.0.2, for J): Samskara Ganapati p.449 quotes Nibandhasara "जातादिपञ्चके षष्ठे निशीथे बलिमाहरेत्" (five days beginning with the birth, then the sixth midnight) — inclusive counting for that authority's own rule. It is not applied to the other authorities quoted on the same page (Viramitrodaya -039/-040, Markandeya -044, Narada -046). If J wants it applied to the whole host profile, -039/-040/-044/-046 become stated-origin (reading A).
- **J-24**: NEW (7D-FINAL-1.0.2, for J): records that count days but are NOT_FORMALIZED (CRADLING-002, KARNAVEDHA-008, GRIHA_PRAVESH_AFTER_TRAVEL-026, NAMKARANA-016/-017 and others listed in SPEC §0.2g) are not formalized in this patch; the dual-reading model would apply to them unchanged if J asks for them to be formalized.
- **J-25**: NEW (7D-FINAL-1.0.2, for J): TRAVEL-093 month and year parts (नवमे वर्षे मासे वा) keep caller-declared integer counts; their origin is equally unstated but they are not day counts and were not in scope.
- **J-26**: NEW (7D-FINAL-1.0.2, for J): certificate classification — a dual-reading record is EXECUTABLE (both readings fully specified), so a profile whose only open item is the dual reading stays COMPLETE and returns VARIANT.COUNTING_ORIGIN_NOT_STATED with both outcomes; same semantics as an IN_SOURCE variant group in a COMPLETE profile (VARIANT_OUTCOMES_DIFFER). No new certificate status.
- **J-27**: NEW (7D-FINAL-1.0.2, for J): sign-category table — the Piyushadhara states the movable signs (मेषकर्कतुलामकराः) and, by referring to the "मीनचाप…" verse, the dual signs (Pisces, Sagittarius, Gemini, Virgo), and says only "अन्यानि स्थिराणि द्विस्वभावानि च" for the rest; its fixed signs are NOT_STATED (not derived by subtraction).
- **J-28**: NEW (7D-FINAL-1.0.2, for J): navamsha — the only text found that maps navamsha signs to a class is the Piyushadhara (other lines use the class words for navamshas without naming signs: MC "द्व्यङ्गे चरे तनुलवे", Piyushadhara "स्थिरद्विस्वभावनवांशा ग्राह्या न चरांशाः"): "चरलग्नानि मेषकर्कतुलामकराः उपलक्षणत्वात्तदंशा अपि" (the movable lagnas are Aries, Cancer, Libra, Capricorn; by implication their amshas too), plus Shripati quoted there ("मेषः कुलीरो मकरस्तुला च त्याज्याः प्रवेशे हि तथा तदंशाः"). Read as: a navamsha whose sign is Aries/Cancer/Libra/Capricorn is a movable navamsha. It is stated for the movable class only; fixed/dual navamshas stay NOT_STATED. Same-text for the MC family; for other works cross_source behind include_cross_source_definitions.
- **J-29**: NEW (7D-FINAL-1.0.2, for J): Raman (Muhurtha, modern) records keep the caller-declared lagna.category / navamsha.category: modern records do not resolve classical class terms (existing policy), so they are not wired to the table.
- **J-3**: Applicability stage for new models whose text does not name a stage: inherit the single stage already used by every existing model of the same profile (or the activity stage named by the text, e.g. "new house"); otherwise no stage restriction.
- **J-30**: NEW (7D-FINAL-1.0.2, for J): amavasya/purnima — the evaluator never derives tithi.is_amavasya / tithi.is_purnima; the port may set them from a 1..30 tithi number by the mapping in EVALUATION_SPEC (Muhurta Prakasha v.11 "पूर्णिमा शुक्लपक्षेऽन्त्या कृष्णपक्षे त्वमा स्मृता", pinned). The numerals 15 / 30 themselves appear only in the Hindi tika and in the printed MP line "पर्वाणि १५।३०" (authorial or editorial not determinable) — flagged.
- **J-31**: NEW (7D-FINAL-1.0.2, for J): Jyotirnibandha (quoting Jyotishprakasha) "चरस्थिरद्विस्वभावा मेषाद्या राशयः क्रमात्" names the three classes in order from Aries; its 12-sign mapping is read cyclically (Aries chara, Taurus sthira, Gemini dual, Cancer chara, …). The text does not spell out the repetition (the Vidyamadhaviya commentary does: "चतुरावृत्त्या"). Same mapping as the Vidyamadhaviya 3-cycle.
- **J-4**: Muhurta Chintamani star classes (dhruva, mridu, chara, ugra, mishra, tikshna) are expanded only for Muhurta Chintamani ROOT records, from the frozen same-source binding star_class_bindings_pass4.json (MC 2.2-8). "kshipra" is not used by the formalizer (binding includes Abhijit, which is not a 27-nakshatra name in nakshatra.name). PASS4C: kept for MC root as same_text; class terms in other works now resolve only through build_scripts/definitions.py under J's PASS4C instruction (a) (same text first, then cited cross_source classical definition; modern never defines).
- **J-5**: Leading authority attributions "X:", "X (quoted):", "Quoted X:" are stripped and the clause is attributed to the record source profile (as pass-3 did); any other prefix (stage/purpose such as "Enemy peace treaty:", "For that royal-service stage:") blocks auto-formalization.
- **J-6**: Auto-formalized negative lists use FORBID; the record must contain no hedge/qualifier tokens (reading, Interp., ?, unless, except, middling, translation, time-of-day words, etc.) anywhere in its interpretation.
- **J-7**: REJECTED by J (relayed by J, PASS4C): the extent of पूर्वरात्रे is grammatically open. Reverted to NOT_STATED; modelled only as within-source variant P4C-ALT-CHHATHI-022-SCOPE with two readings (i) GOVERNS_SIX_ONLY_OPTION, (ii) GOVERNS_BOTH_OPTIONS; no default reading (ALL_UNRESOLVED).
- **J-8**: CONFIRMED by J (relayed by J, PASS4C): praudha is a scope condition on the P7-EDGE-001 / VIVAH-188 allowance because VIVAH-188 states प्रौढायां कन्यकायां; no "only". Guard = VIVAH-187 conjunction AND girl.is_praudha=TRUE; FALSE → allowance does not apply; missing → MISSING_FACT.
- **J-9**: Attributed month opinions quoted side by side in one nibandha without an alternative marker or winner (SIMANTONNAYANA-109/110/111) are encoded as ALLOW, not REQUIRE.
- **J-10**: see M4B.JUDGMENT_CALLS (confirmed in PASS4C).

### 0.2d PASS4C: J's answers (relayed by J, 2026-11-12 10:59 IST) and the definition registry

| # | Status (relayed by J) | Implementation |
|---|---|---|
| J-1 | KEPT (relayed by J) | A bare list of values with no polarity word (e.g. "Vara-varana: dhruva stars, ...", "Rohini, the Uttaras, Mula ...") is read as ALLOW (permission when matched, silent otherwise), never REQUIRE. Positive evaluative words (auspicious/praised/recommended/prescribed) also -> ALLOW. Only explicit "only" -> REQUIRE. |
| J-2 | KEPT (relayed by J) | "three Uttaras"/"the Uttaras" and "three Purvas"/"Purvas" are read literally as the three Uttara/Purva nakshatras (as in the pass-7 hand models SAGAI-006..008, VIVAH-100); this upgrades pass-3 PARTIAL models GRIHA_PRAVESH_NEW-016 and GRIHA_PRAVESH_OLD-006 that left them unexpanded. |
| J-3 | KEPT (relayed by J) | Applicability stage for new models whose text does not name a stage: inherit the single stage already used by every existing model of the same profile (or the activity stage named by the text, e.g. "new house"); otherwise no stage restriction. |
| J-4 | KEPT (relayed by J) | Muhurta Chintamani star classes (dhruva, mridu, chara, ugra, mishra, tikshna) are expanded only for Muhurta Chintamani ROOT records, from the frozen same-source binding star_class_bindings_pass4.json (MC 2.2-8). "kshipra" is not used by the formalizer (binding includes Abhijit, which is not a 27-nakshatra name in nakshatra.name). PASS4C: kept for MC root as same_text; class terms in other works no |
| J-5 | KEPT (relayed by J); PASS4C bug fix: strip regex now accepts "X (quoted):" | Leading authority attributions "X:", "X (quoted):", "Quoted X:" are stripped and the clause is attributed to the record source profile (as pass-3 did); any other prefix (stage/purpose such as "Enemy peace treaty:", "For that royal-service stage:") blocks auto-formalization. |
| J-6 | KEPT (relayed by J) | Auto-formalized negative lists use FORBID; the record must contain no hedge/qualifier tokens (reading, Interp., ?, unless, except, middling, translation, time-of-day words, etc.) anywhere in its interpretation. |
| J-7 | REJECTED (relayed by J) → reverted | REJECTED by J (relayed by J, PASS4C): the extent of पूर्वरात्रे is grammatically open. Reverted to NOT_STATED; modelled only as within-source variant P4C-ALT-CHHATHI-022-SCOPE with two readings (i) GOVERNS_SIX_ONLY_OPTION, (ii) GOVERNS_BOTH_OPTIONS; no default reading (ALL_UNRESOLVED). |
| J-8 | CONFIRMED (relayed by J) | CONFIRMED by J (relayed by J, PASS4C): praudha is a scope condition on the P7-EDGE-001 / VIVAH-188 allowance because VIVAH-188 states प्रौढायां कन्यकायां; no "only". Guard = VIVAH-187 conjunction AND girl.is_praudha=TRUE; FALSE → allowance does not apply; missing → MISSING_FACT. |
| J-9 | KEPT (relayed by J) | Attributed month opinions quoted side by side in one nibandha without an alternative marker or winner (SIMANTONNAYANA-109/110/111) are encoded as ALLOW, not REQUIRE. |
| J-10 | CONFIRMED (relayed by J) | CONFIRMED by J (relayed by J, PASS4C): Muhurtha (B.V. Raman) is a modern compilation, excluded by default behind include_modern_and_documentary_profiles. |
| J-11 | CONFIRMED (relayed by J, PASS7D) | NEW (PASS4C, for J): tithi classes nanda/bhadra/jaya/rikta/purna are cyclic over paksha ordinals 1..15 (nanda {1,6,11}, rikta {4,9,14} ...). Stated explicitly in NP 1.56.136 (त्रिरावृत्त्या क्रमात्); other witnesses list first-cycle names or the full ordinals. PASS7D: CONFIRMED by J (relayed by J): rikta etc. use the cyclic repeat NP 1.56.136 states. |
| J-12 | ANSWERED (relayed by J, PASS7D) | ANSWERED by J (relayed by J, PASS7D): deity names are decoded ONLY via a cited corpus deity-to-nakshatra table (T-MC-2.1, T-BS-97.4-5, T-VVS-14.1 and its gloss, T-NS-74-gloss, T-VMO-246; quotes re-read from the frozen files and sha256-pinned, build_scripts/decodings.py). The PASS7D-confirmed MC decodings cite their table rows. Synonym/gloss/ordinal decodings carry decoding_kind=synonym_gloss (J na |
| J-13 | CONFIRMED (relayed by J, PASS7D) | CONFIRMED by J (relayed by J, PASS7D): Abhijit stays a member of MC kshipra with span NOT_STATED (NOT_STATED member; MC kshipra predicates PARTIAL). |
| J-14 | CONFIRMED (relayed by J, PASS7D) | CONFIRMED by J (relayed by J, PASS7D): the Narada Samhita 6.33-34 label alignment (chara/mridu/ugra) stays, tagged decoding_basis=cross_source_reading with citations to the NP 1.56.177-179 structure and the clean parallel copy (W-NS-6.33-34-parallel), behind include_cross_source_readings (default true). |
| J-15 | ANSWERED (relayed by J, PASS7D): separate profiles | ANSWERED by J (relayed by J, PASS7D): AND CHHATHI_SHASHTHI_PUJA-006 and -010 only if they come from the same text (one profile); different sources stay in separate profiles and are never combined. Verified: -006 is the Brahmakarmasamuccaya procedure itself; -010 is a mediated quotation of the Samskararatnamala (witness_relationship=mediated_quotation, attributed_authority=Samskararatnamala) → diff |
| J-16 | AGREED (relayed by J, 2026-11-13 18:28 IST, spec 7D-FINAL-1.0.1): kept as implemented | NEW (PASS7D, for J): decoding_kind=synonym_gloss is applied to every token decoded only through a gloss/synonym/ordinal, not only the three J named (also NS सूर्य/द्विदैवत्य/अम्बुप/अहि/अन्त्य, VVS सर्प/सुरसचिव/अन्त्य, NP dvidaivatya/antya/ahi). Tokens no cited table decodes (VVS पुरन्दर, कोणप, शिव, अम्बुजयोनि, सौम्य, श्वसनसख; NP sūrayā, indu) are NOT_STATED members; OCR-damaged VVS forms PASS7D di |
| J-17 | AGREED (relayed by J, 2026-11-13 18:28 IST, spec 7D-FINAL-1.0.1): kept as implemented | NEW (PASS7D, for J): cross-source class resolution uses the classical definitions whose every token is decoded without a switch (no undecoded/unconfirmed/gloss-only token, no J-14 alignment) when at least one exists; definitions with undecoded tokens are silent on those members and are not counted as conflicting. If none is fully decoded, all usable definitions are used (conflicts → variants). 7D- |
| J-18 | CONFIRMED as built (relayed by J, 2026-11-13 18:41 IST, spec 7D-FINAL-1.0.2): the 30-bhaga sign length and the dual-sign half-split sit behind include_cross_source_definitions, default ON. (Earlier: ANSWERED, relayed by J, 7D-FINAL-1.0.1 — 30° sign stated in the corpus, Martandavallabha, pinned.) | NEW (PASS7D, for J): the Vidyamadhaviya commentary split of dual signs ("तस्य पूर्वमर्धं स्थिरमन्यच्चरम्") is encoded with the half-sign boundary at 15° of the sign (exact 15/1), assuming the standard 30° sign, which the quote does not state; the point 15° itself is NOT_STATED (no endpoint convention in the text). Applied to lagna.sign via lagna.degree_in_sign; for other sign fields the dual-sign  |
| J-19 | AGREED (relayed by J, 2026-11-13 18:28 IST, spec 7D-FINAL-1.0.1): kept as implemented | NEW (PASS7D, for J): GRIHA_PRAVESH_AFTER_TRAVEL-002 (moved to travel by PASS7D) and TRAVEL-019 state the same MC 11.80-81 exception in the same profile (P7D-N02). It is kept (ID and evidence) as NON_GATING:SAME_SOURCE_OVERLAP_P7D_N02 and counted once, through TRAVEL-019 (the record already modelled as the P4-EDGE-021/022 guard). No precedence between them is asserted. 7D-FINAL-1.0.1: AGREED by J ( |
| J-20 | AGREED (relayed by J, 2026-11-13 18:28 IST, spec 7D-FINAL-1.0.1): ALLOW kept (no "only" word in either quote) | NEW (PASS7D, for J): SURGERY_MEDICAL-001-P3C05 (KP p.162) and SURGERY_MEDICAL-005 (Raman p.167) now state that 4th/9th/14th are PRESCRIBED; encoded ALLOW tithi.ordinal ∈ {4,9,14} (J-1: prescribed → ALLOW, not REQUIRE). Previously SURGERY_MEDICAL-001-P3C05 resolved "Rikta" through cross-source definitions; the numbers are now in the record. 7D-FINAL-1.0.1: AGREED by J (relayed by J, 2026-11-13 18:2 |
| J-21 | OPEN for J (7D-FINAL-1.0.2) | NEW (7D-FINAL-1.0.2, for J): one counting reading per profile per evaluation — all day-count records of a profile are read under A together or under B together (a single source is taken to count one way); readings are never mixed across records of one profile. |
| J-22 | OPEN for J (7D-FINAL-1.0.2) | NEW (7D-FINAL-1.0.2, for J): ablatives and "after" phrases that name the event (जन्मतः, जननात्, शिशुजननात्, जननाशौच-, सूतके पुत्रजन्मनि, निर्गमात्, प्रवेशात्, જન્મ પછી, Samskara Kaustubha "तत्र प्रथमे नैमित्तिकश्राद्धादौ") are read as naming the event only; none says whether the event day is day 0 or day 1, so every listed record is dual-reading. |
| J-23 | OPEN for J (7D-FINAL-1.0.2) | NEW (7D-FINAL-1.0.2, for J): Samskara Ganapati p.449 quotes Nibandhasara "जातादिपञ्चके षष्ठे निशीथे बलिमाहरेत्" (five days beginning with the birth, then the sixth midnight) — inclusive counting for that authority's own rule. It is not applied to the other authorities quoted on the same page (Viramitrodaya -039/-040, Markandeya -044, Narada -046). If J wants it applied to the whole host profile, - |
| J-24 | OPEN for J (7D-FINAL-1.0.2) | NEW (7D-FINAL-1.0.2, for J): records that count days but are NOT_FORMALIZED (CRADLING-002, KARNAVEDHA-008, GRIHA_PRAVESH_AFTER_TRAVEL-026, NAMKARANA-016/-017 and others listed in SPEC §0.2g) are not formalized in this patch; the dual-reading model would apply to them unchanged if J asks for them to be formalized. |
| J-25 | OPEN for J (7D-FINAL-1.0.2) | NEW (7D-FINAL-1.0.2, for J): TRAVEL-093 month and year parts (नवमे वर्षे मासे वा) keep caller-declared integer counts; their origin is equally unstated but they are not day counts and were not in scope. |
| J-26 | OPEN for J (7D-FINAL-1.0.2) | NEW (7D-FINAL-1.0.2, for J): certificate classification — a dual-reading record is EXECUTABLE (both readings fully specified), so a profile whose only open item is the dual reading stays COMPLETE and returns VARIANT.COUNTING_ORIGIN_NOT_STATED with both outcomes; same semantics as an IN_SOURCE variant group in a COMPLETE profile (VARIANT_OUTCOMES_DIFFER). No new certificate status. |
| J-27 | OPEN for J (7D-FINAL-1.0.2) | NEW (7D-FINAL-1.0.2, for J): sign-category table — the Piyushadhara states the movable signs (मेषकर्कतुलामकराः) and, by referring to the "मीनचाप…" verse, the dual signs (Pisces, Sagittarius, Gemini, Virgo), and says only "अन्यानि स्थिराणि द्विस्वभावानि च" for the rest; its fixed signs are NOT_STATED (not derived by subtraction). |
| J-28 | OPEN for J (7D-FINAL-1.0.2) | NEW (7D-FINAL-1.0.2, for J): navamsha — the only text found that maps navamsha signs to a class is the Piyushadhara (other lines use the class words for navamshas without naming signs: MC "द्व्यङ्गे चरे तनुलवे", Piyushadhara "स्थिरद्विस्वभावनवांशा ग्राह्या न चरांशाः"): "चरलग्नानि मेषकर्कतुलामकराः उपलक्षणत्वात्तदंशा अपि" (the movable lagnas are Aries, Cancer, Libra, Capricorn; by implication their  |
| J-29 | OPEN for J (7D-FINAL-1.0.2) | NEW (7D-FINAL-1.0.2, for J): Raman (Muhurtha, modern) records keep the caller-declared lagna.category / navamsha.category: modern records do not resolve classical class terms (existing policy), so they are not wired to the table. |
| J-30 | OPEN for J (7D-FINAL-1.0.2) | NEW (7D-FINAL-1.0.2, for J): amavasya/purnima — the evaluator never derives tithi.is_amavasya / tithi.is_purnima; the port may set them from a 1..30 tithi number by the mapping in EVALUATION_SPEC (Muhurta Prakasha v.11 "पूर्णिमा शुक्लपक्षेऽन्त्या कृष्णपक्षे त्वमा स्मृता", pinned). The numerals 15 / 30 themselves appear only in the Hindi tika and in the printed MP line "पर्वाणि १५।३०" (authorial or |
| J-31 | OPEN for J (7D-FINAL-1.0.2) | NEW (7D-FINAL-1.0.2, for J): Jyotirnibandha (quoting Jyotishprakasha) "चरस्थिरद्विस्वभावा मेषाद्या राशयः क्रमात्" names the three classes in order from Aries; its 12-sign mapping is read cyclically (Aries chara, Taurus sthira, Gemini dual, Cancer chara, …). The text does not spell out the repetition (the Vidyamadhaviya commentary does: "चतुरावृत्त्या"). Same mapping as the Vidyamadhaviya 3-cycle. |

**Class-term resolution policy (J's PASS4C instruction (a))**: a class term in a record resolves only from a definition stated in a classical text of the frozen corpus — the record's own text (and its commentary layer) first; else, only when the record's own text states none, a cited cross_source classical definition tagged with citation and tradition. Conflicting cross_source definitions become selectable DEFINITION_VARIANT groups (no default). Modern sources never define; a record of a modern text type never gets terms resolved. A same-text definition that is illegible in the frozen scan blocks the fallback (NOT_STATED). No definition → NOT_STATED (unknown is never allow).

Registry: `definitions.json` (96 definitions: OCR_LACUNA_NAMES_ONLY_IN_MODERN_GLOSS 5, READING_UNCERTAIN 2, USABLE 89; 41 witnesses, every quote re-read from the frozen files and sha256-pinned in validate.py).

Terms left undefined:

- bhadra: ambiguous in the corpus between the tithi class and Vishti karana / Bhadrapada; not resolved
- maitra: alias of mridu in MC 2.7 but also the name of Anuradha; not used as a class token
- puṇya / punya nakshatra or day: no classical definition located in the frozen sources
- male/female nakshatra (pum-nakshatra): no classical definition located in the frozen sources
- Abhijit (as a 28th nakshatra): span not defined in any frozen classical witness; NOT_STATED member of MC kshipra
- fulla: not a class name in any frozen definition
- odd/even (tithi, year, day): not class terms; arithmetic predicates not introduced in PASS4C

**PASS7C (separate step)**: PASS7C_REPORT.md appeared at 11:18 IST; frozen with its rules.json, precedence_pass7.json, validation.json, changes.json, CHANGELOG.md, sources/pass7c/* and pass7c_work/* in `frozen_pass7c/` (manifest sha256 `30fb954a7edbd7fef595c12db78f83f11eea152ea6193dbf65f48e7cd5cc67ca`). `build_scripts/apply_pass7c.py` transcribed 562 tags into pair_support_tags.json; 21 records stay unresolved (not deciding). Only direct_activity decides. Pre-step outputs kept in `pass4c_before_pass7c/`. PASS7C's P7-EDGE-001 fix (winners VIVAH-188 + VIVAH-187; guard = grown girl + VIVAH-187 conditions; मरणेपि "even", no "only") matches the J-8 runtime guard already in place; no runtime change. PASS7C's record-level notes (GRIHA_PRAVESH_NEW-002-P3C01/02 GE→direct, निन्द्यं quote, CRADLING-001-P3C01, ANNAPRASHANA-017, SIMANTONNAYANA-012, surgery polarity) are research-side and not applied; SURGERY_MEDICAL-001-P3C05 is already modelled ALLOW (J-1), consistent with PASS7C note 7.

**Reference points (b)**: same text's general chapter only. Result: 0 conditions unlocked — tara/chandra bala name no person/count origin; Guru/Shukra asta spans are not stated (NP day counts in VIVAH-119 are READING_UNCERTAIN); "exclude birth star" does not say whose; VIVAH-137 states a lagna reference but needs a house-counting convention and a new input field → listed as a candidate for J, not unlocked.

**Hedged rules (c)**: unchanged (QUALIFIER_OR_HEDGE stays NOT_FORMALIZED).

### 0.2e PASS7D (J's answers relayed by J, 2026-11-13 17:49 IST; single clean rebuild)

- Frozen input: `frozen_pass7d/FROZEN_PASS7D_MANIFEST.json` sha256 `15e4d86a89594d7477bdc00af15e9e53e41fe0c39e9399e04881157409a20117` (109 files, frozen 2026-11-13T17:52:56.855212 IST). rules.json, precedence_pass7.json, conflicts_pass7.json, conflicts_pass7d.json, the factor matrix and the PASS7D page transcriptions are read from frozen_pass7d; all other sources from frozen_pass7. Backup of the 4C+7C outputs: `../architecture_pass4c_backup_20261113/`.
- Independent primary verification = 0. PASS7D's confirmations are source-claimed by the research pass (page images it read); this run re-read its transcriptions and quotes from the frozen copies only.

| # | J's answer (relayed by J) | Implementation |
|---|---|---|
| J-11 | yes: cyclic repeat per NP 1.56.136 | tithi classes repeat every 5 ordinals (1..15) for every witness |
| J-12 | deity names decoded only via a cited corpus deity-to-nakshatra table; synonym/gloss decodings behind a switch; PASS7D OCR readings are clean; unconfirmed OCR never decides; NS भरणी (Hindi gloss only) never decides; NP chara/ugra READING_UNCERTAIN | `build_scripts/decodings.py`: 6 tables (T-MC-2.1, T-BS-97.4-5, T-VVS-14.1, T-VVS-14.1-gloss, T-NS-74-gloss, T-VMO-246) re-read and sha-pinned, each PASS7D quote checked as a contiguous span; every token carries decoding_kind, rows, tables, reading and `deciding`; switch include_synonym_gloss_decodings (default ON); VM and अम्बुप notes corrected (definitions.json, J12_DECODINGS_FOR_REVIEW.md) |
| J-13 | yes: Abhijit stays an MC kshipra member, span NOT_STATED | NOT_STATED member; MC kshipra predicates PARTIAL |
| J-14 | NS alignment stays: cross_source_reading with citations to the NP structure and the parallel copy, behind a switch | decoding_basis on DEF-STAR-CHARA/MRIDU/UGRA-NS; switch include_cross_source_readings (default ON) |
| J-15 | AND CHHATHI-006/-010 only if the same text; otherwise separate profiles, never combined | verified different (mediated quotation) → separate profiles; rule applied to every mediated quotation |
| adjacent-verse tags | keep deciding with tier ADJACENT_VERSE_BLOCK_TOPIC; switch include_adjacent_verse_tags default ON | 18 tagged; 14 deciding; OFF → NOT_DECIDING:ADJACENT_VERSE_TAG_SWITCHED_OFF |
| modern switch | stays default OFF | include_modern_and_documentary_profiles=false |

PASS7D items: 6 pair-tag changes applied (GRIHA_PRAVESH_AFTER_TRAVEL-002, GRIHA_PRAVESH_NEW-002-P3C01/02 → direct_activity; JATAKARMA-004-P3C01..03 unresolved → direct_activity); 18 records with PASS7D value `unresolved` stay non-deciding (verified: 18, all active); P7D-N02 overlap counted once (J-19); Vidyamadhaviya dual-sign split from the same-source commentary (W-VM-1.17-comm-p7d) with the boundary 15/1 exact and the boundary point NOT_STATED (J-18); P7D-C01..C03 kept verbatim as selectable variants (P7D-C03 is a reading variant of one NOT_FORMALIZED record, inert); CRADLING-001-P3C01 counts days from birth with origin NOT_STATED.

COMPLETE profiles by scenario (total; voting under that scenario's modern setting): all switches on, modern off (default): 40; 35; adjacent-verse off: 40; 35; synonym-gloss off: 40; 35; cross-source definitions off: 40; 35; cross-source readings (J-14) off: 40; 35; all four evidence switches off: 40; 35; modern on (evidence switches default): 40; 40.

#### PASS7D discrepancies (files followed)

1. OCR count: the brief says 21 OCR-damaged readings; PASS7D checked 32 items (NS 23, VMO 7, VM 1.17 1, VVS 1): 31 confirmed, 1 corrected (VM 1.17: the reading is confirmed, the J12 note calling the second चर an OCR error was wrong). PASS7D notes 20 arrowed NS tokens + सुरसचिव = 21 may be the brief's count.
2. The 22 PASS7D-confirmed clean-text decodings are all Muhurta Chintamani tokens; only some of them are deity/ordinal/synonym tokens (the rest are plain names).
3. Of the 18 adjacent-verse tags (tier ADJACENT_VERSE_BLOCK_TOPIC), 4 (IDOL_PRATISHTHA-002-P3C01..04) carry contextual_activity and never decide; only 14 are deciding gating records, all NOT_FORMALIZED, so the switch changes no certificate.
4. J-15: CHHATHI_SHASHTHI_PUJA-010 is a mediated quotation (Brahmakarmasamuccaya quoting the Samskararatnamala), -006 is the Brahmakarmasamuccaya procedure itself: different sources, so they are separate profiles and never combined. The same rule split the old simantonnayana::Jyotirnibandha profile (JN quoting Narada / quoting Kaladipika) and moved CONTRACTS-020 (VVS quoting Kasyapasamhita).
5. The VVS 14.1 root names 27 lords (no Brahma for Abhijit); its Hindi gloss and MC 2.1 / BS 97.4-5 name 28 (PASS7D text_differences).
6. The MC 2.1 typed e-text has the corrupt form "अहिर्बुÞय" (row 26); PASS7D quotes it as is; the row is decoded through BS/VVS.
7. The Vidyamadhaviya commentary says the dual sign's first "half" is sthira and the rest chara; 15° assumes a 30° sign (J-18). Its boundary point is NOT_STATED. (7D-FINAL-1.0.1: the 30-bhaga sign is stated in the Martandavallabha and pinned; §0.2f.)
8. P7D-N02: GRIHA_PRAVESH_AFTER_TRAVEL-002 cites MC 11.80–82 while TRAVEL-019 cites 11.80–81; both state the same exception (J-19).
9. PASS7D_REPORT says the tag file still carried the old values for the 6 changed records; pair_support_tags.json is now rebuilt from frozen_pass7d/rules.json (build_scripts/update_tags_pass7d.py) and must equal it.
10. VIVAH-187/188 PASS7D wording is consistent with the existing P7-EDGE-001 model; no change.
11. SURGERY_MEDICAL-001-P3C05 and -005 now carry the prescribed tithi numbers (J-20); the models changed from class resolution to explicit ordinals.
12. SIMANTONNAYANA-012 has attributed_authority without witness_relationship=mediated_quotation, so it was not split into its own profile; ANNAPRASHANA-017 and SIMANTONNAYANA-012 stay NOT_FORMALIZED (P7D-C01/C02 options only).
13. J-12 applied to VVS: the VVS star lists come from the djvu OCR and PASS7D confirmed only सुरसचिव (v.32); every other VVS token is non-deciding (the VVS star definitions unlock no record, so no record changed).

#### Judgment calls J-16..J-20 (opened in PASS7D; answered by J in 7D-FINAL-1.0.1, see §0.2f)

- **J-16**: NEW (PASS7D, for J): decoding_kind=synonym_gloss is applied to every token decoded only through a gloss/synonym/ordinal, not only the three J named (also NS सूर्य/द्विदैवत्य/अम्बुप/अहि/अन्त्य, VVS सर्प/सुरसचिव/अन्त्य, NP dvidaivatya/antya/ahi). Tokens no cited table decodes (VVS पुरन्दर, कोणप, शिव, अम्बुजयोनि, सौम्य, श्वसनसख; NP sūrayā, indu) are NOT_STATED members; OCR-damaged VVS forms PASS7D did not confirm (पूवत्रितयं, मित्रक्षम्, श्रुतिभात्तितयं, पञ्चमस्द्भं) are NOT_STATED members. Per J-12, every other VVS 6.x star-list token comes from the djvu OCR and PASS7D confirmed only सुरसचिव (v.32), so they are non-deciding (NOT_STATED, reason OCR_READING_NOT_CONFIRMED_BY_PASS7D) whatever their decoding; the VVS star definitions unlock no record. 7D-FINAL-1.0.1: AGREED by J (relayed by J, 2026-11-13 18:28 IST, spec 7D-FINAL-1.0.1): keep as implemented.
- **J-17**: NEW (PASS7D, for J): cross-source class resolution uses the classical definitions whose every token is decoded without a switch (no undecoded/unconfirmed/gloss-only token, no J-14 alignment) when at least one exists; definitions with undecoded tokens are silent on those members and are not counted as conflicting. If none is fully decoded, all usable definitions are used (conflicts → variants). 7D-FINAL-1.0.1: AGREED by J (relayed by J, 2026-11-13 18:28 IST, spec 7D-FINAL-1.0.1): keep as implemented.
- **J-18**: NEW (PASS7D, for J): the Vidyamadhaviya commentary split of dual signs ("तस्य पूर्वमर्धं स्थिरमन्यच्चरम्") is encoded with the half-sign boundary at 15° of the sign (exact 15/1), assuming the standard 30° sign, which the quote does not state; the point 15° itself is NOT_STATED (no endpoint convention in the text). Applied to lagna.sign via lagna.degree_in_sign; for other sign fields the dual-sign part is NOT_STATED. 7D-FINAL-1.0.1: ANSWERED by J (relayed by J, 2026-11-13 18:28 IST, spec 7D-FINAL-1.0.1): use a 30° sign only if a corpus text states it; otherwise the boundary and everything that depends on it stays NOT_STATED. Search result: FOUND. The Martandavallabha (Narayana's commentary on Muhurta Martanda) states "राशिभागास्त्रिंशत् ३०" (the bhagas of a rashi are thirty) in three frozen OCR copies (W-MM-comm-rashi30, -kh1904, -ia2021) and gives the hora as the first and the other 15 bhagas (W-MM-comm-hora15-ia2021); Vriddha-Vasishtha Samhita shadvarga v.95 "त्रंशदभागं [= त्रिंशद्भागं] लग्नमितं तदर्द्धतुलिता तु होराख्या" corroborates (W-VVS-6.95). All pinned by quote and sha256. The sign length 30 is a cross-source constant for the Vidyamadhaviya split, so the dual-half part decides only while include_cross_source_definitions=true (default true); off → NOT_STATED. Boundary 15 = 30/2 exact; the point 15 stays NOT_STATED.
- **J-19**: NEW (PASS7D, for J): GRIHA_PRAVESH_AFTER_TRAVEL-002 (moved to travel by PASS7D) and TRAVEL-019 state the same MC 11.80-81 exception in the same profile (P7D-N02). It is kept (ID and evidence) as NON_GATING:SAME_SOURCE_OVERLAP_P7D_N02 and counted once, through TRAVEL-019 (the record already modelled as the P4-EDGE-021/022 guard). No precedence between them is asserted. 7D-FINAL-1.0.1: AGREED by J (relayed by J, 2026-11-13 18:28 IST, spec 7D-FINAL-1.0.1): keep as implemented.
- **J-20**: NEW (PASS7D, for J): SURGERY_MEDICAL-001-P3C05 (KP p.162) and SURGERY_MEDICAL-005 (Raman p.167) now state that 4th/9th/14th are PRESCRIBED; encoded ALLOW tithi.ordinal ∈ {4,9,14} (J-1: prescribed → ALLOW, not REQUIRE). Previously SURGERY_MEDICAL-001-P3C05 resolved "Rikta" through cross-source definitions; the numbers are now in the record. 7D-FINAL-1.0.1: AGREED by J (relayed by J, 2026-11-13 18:28 IST, spec 7D-FINAL-1.0.1): surgery tithis encoded ALLOW; REQUIRE only if the text says "only". Check: KP p.162 ("operations with surgical instruments should commence on … coinciding with Chathurthi, Navami, or Chathurdhasi") and Raman p.167 ("All surgical operations should be commenced on … coinciding with the 4th, 9th or 14th lunar day") are English; neither has "only"/"solely"/"exclusively" (and no एव/केवल/ही — no Sanskrit or Hindi text in either record). ALLOW kept.

### 0.2f 7D-FINAL-1.0.1 (J's answers relayed by J, 2026-11-13 18:28 IST)

Patch to spec 7D-FINAL-1.0.0. The 1.0.0 architecture is backed up in `../architecture_7dfinal_1.0.0_backup_20261113/` (BACKUP_MANIFEST.json; frozen trees referenced by manifest hash, not copied). Independent primary verification = 0.

| # | J's answer (relayed by J) | Implementation in 1.0.1 |
|---|---|---|
| J-16 | agreed; keep as implemented | unchanged |
| J-17 | agreed; keep as implemented | unchanged |
| J-19 | agreed; keep as implemented | unchanged |
| J-18 | use a 30° sign only if a corpus text states it (e.g. rashi = 30 bhaga/amsha); search the frozen corpus; if found cite and pin by quote and hash, otherwise the boundary and everything depending on it stays NOT_STATED | FOUND (below). Sign length 30 pinned (definitions.json `sign_length_basis`); boundary 15 = 30/2 exact; the point 15 stays NOT_STATED. The sign length comes from other works than the Vidyamadhaviya, so the dual-half part sits behind include_cross_source_definitions (default ON; OFF → NOT_STATED for every dual-sign degree). |
| J-20 | agreed: surgery tithis ALLOW; REQUIRE only if the text says "only"; check SURGERY_MEDICAL-001-P3C05 and -005 | no "only" word in either quote → ALLOW kept (below) |
| CRADLING-001-P3C01 | hold at UNKNOWN, not executable with the caller's convention; executable only if a corpus text states the counting origin; list (do not change) the other day-count records | held: NON_EXECUTABLE / DAY_COUNT_ORIGIN_NOT_STATED; profile certificate UNRESOLVED; no corpus text states the origin (below) |

#### J-18 search result: FOUND

Searched frozen_pass7/sources, frozen_pass7c/sources and frozen_pass7d/sources (Devanagari त्रिंशद्भाग/त्रिंशांश/त्रिंशत्/३० अंश/तीस अंश/राशिभाग/पंचदशभाग, IAST triṃśadbhāga/triṃśāṃśa/rāśi…triṃś, English "30 degrees"/"thirty degrees"). Statements found and pinned (quote sha256 = sha256 of the exact frozen span):

- **W-MM-comm-rashi30** — Muhurta Martanda, Martandavallabha commentary (archive.org martanda pdf p.64 OCR; same scan as W-MM-comm-rikta) — "राशिभागास्त्रिंशत् ३०" (OCR राशिभागास्त्रि्ात्‌ ३०). File `frozen_pass7/sources/pass2/martanda_pages_ocr.json` pdf page 64; quote `तद्यथा राशिभागास्त्रि्ात्‌ ३०`; quote sha256 `fa063ef056d04f7edc85d9ee17efbc1e934606643ba7cdc42b263294a9245ff2`; file sha256 `1749c389ed8598d17e3c8ab52472d11dc3c4052a3436ffb1a12f7dc81b71eb48`.
- **W-MM-comm-rashi30-kh1904** — Muhurta Martanda with Martandavallabha, Khemraj Shrikrishnadas, Mumbai 1904 (archive.org gxdx…, djvu OCR) — Martandavallabha on the dvadashamsha: "राशिभागास्त्रिंशत् ३०" (OCR राशिभागाखिशत्‌ ३०). File `frozen_pass7/sources/pass6/ia_texts/gxdx-muhurta-martanda-with-martandavallabha-and-martand__Hindi Jyotisha Mumbai 1904 - Khemraj Shrikrishnadas_djvu.txt` lines 3828-3828; quote `' उञ्नतइत्यथः । अकाशकीद्वादशाोज्गयः। तयथा राशिभागाखिशत्‌ ३० पतेद्वादशमि `; quote sha256 `a851123d9b306ac520b877b234ee8afcb3f5059fc4d2d16420d066964ad7b3ab`; file sha256 `80d5a3efef3bf7952b8a3f40ce8842a6b4fd181a997d0c037d38b52ebd27c3d9`.
- **W-MM-comm-rashi30-ia2021** — Muhurta Martanda with Martandavallabha (archive.org muhurta-martanda_202112, edition not identified; tesseract OCR) — "राशिभागास्त्रिंशत् ३०" (OCR राशिभागास्त्रिशत ३०). File `frozen_pass7/sources/pass6/ia_texts/muhurta-martanda_202112__Muhurta Martanda_djvu.txt` lines 7868-7868; quote `राशिभागास्त्रिशत ३० एतेद्गवादशभिर्भाजिता: लब्धंसाद्धभागद्यस्‌ २३ इदं- `; quote sha256 `d98412a9b0e2baca699c05daa9890bbbb53374b05aee46c9a115dd6b5bec48e9`; file sha256 `976dba76ec6221ac09c93388eb7a28dee5248ab0c913094dc00943cf4053afc5`.
- **W-MM-comm-hora15-ia2021** — Muhurta Martanda with Martandavallabha (archive.org muhurta-martanda_202112) — hora: first 15 bhagas / other 15 bhagas of a sign. File `frozen_pass7/sources/pass6/ia_texts/muhurta-martanda_202112__Muhurta Martanda_djvu.txt` lines 7856-7858; quote `नोहेरिक्रमेणभवत: । प्रथमपंचदशभागेषु अकेस्यहोरा अपरपंचदशक्षागेषु-  / शशिनश्रन्द्रस्यहोरा स्यात। अथ समराशो अब्जाकंयोहेरिक्रमेण भवत;। प्रथम  / पंचदश भागेषु चन्द्रस्य होरा अपर पंचदशा भागेषु अकंस्यहोरास्थात्‌ । `; quote sha256 `d6be76ee956298ca6b5cfa678595877c877a4458f33c8a51b6479fb2f568bc9a`; file sha256 `976dba76ec6221ac09c93388eb7a28dee5248ab0c913094dc00943cf4053afc5`.
- **W-VVS-6.95** — Vriddha-Vasishtha Samhita (Raina ed.) vol.1, shadvarga v.95 (pdf p.351; djvu OCR; Sanskrit lines only, Hindi gloss not used). File `frozen_pass7/sources/pass2/vasishtha1_djvu.txt` lines 16072-16073; quote `त्रंशदभागं लग्नमितं तदर्द्धतुलिता तु होराख्या।  / लग्नत॒तीयो भागो द्रेष्काणः स्यान्नवांशको नवमः॥९५॥ `; quote sha256 `3c163e8a28968971efd4747f592a122cba87d80de4fb104143055a60874499f0`; file sha256 `80dcc48bb9ef5a3be099d140fc4584adef44e683b0ecd317066eb582b68d1935`.

Reading: राशिभागास्त्रिंशत् ३० — "the bhagas (degrees) of a rashi are thirty" (Martandavallabha, Narayana's commentary on Muhurta Martanda, dvadashamsha explanation: 30 / 12 = 2 1/2). OCR witnesses (no PASS7D page check); the numeral ३० is legible in all three Martandavallabha copies; independent primary verification = 0. Not used: Kalaprakashika translator's Introduction ("each sign is 30 degrees") — modern editorial prose; Hindi bhashatika glosses (Muhurta Prakasha, Narada Samhita, Piyushadhara "एक राशि में तीस अंश होते हैं") — modern glosses; MC 6.41 trimshamsha portions 5+5+8+7+5 — sum implied, not stated.

#### J-20 check: no "only" word

- SURGERY_MEDICAL-001-P3C05 (Kalaprakasika tr. Iyer p.162, English): "operations with surgical instruments should commence on Tuesday or Saturday when Mars is powerful, when the 8th house is unoccupied, and when the ruling asterism is Ardhra, Jyeshta, Aslesha or Mula, coinciding with Chathurthi, Navami, or Chathurdhasi. Aries, Cancer, Virgo, Taurus—any of these signs should be chosen." — no "only"/"solely"/"exclusively"; no Sanskrit/Hindi text in the record, so no एव/केवल/ही/मात्र.
- SURGERY_MEDICAL-005 (Raman, Muhurtha 1948 p.167, English): "All surgical operations should be commenced on Tuesday or Saturday when Mars is powerful, when the 8th house is unoccupied and when the ruling constellation is Aridra, Jyeshta, Aslesha or Moola coinciding with the 4th, 9th or 14th lunar day." — no "only"/"solely"/"exclusively"; no एव/केवल/ही/मात्र.
- Both stay ALLOW tithi.ordinal ∈ {4, 9, 14} (validate.py fixtures category `j20`).

#### CRADLING-001-P3C01 search result: origin not stated

- MC 5.15 (typed e-text): "दन्तार्कभूपधृतिदिङ्मितवासरे … दोलाधिरूढिः" — day numbers only.
- Piyushadhara on MC 5.15: "दन्ता द्वात्रिंशत्, अर्काः द्वादश, भूपाः षोडश, धृतयोऽष्टादश, दिशो दश, एतन्मितदिवसेषु" — no origin; it quotes the Prayogaparijata (Guru) "दोलारोहस्तु कर्तव्यो दशमे द्वादशेऽपि वा । षोडशे दिवसे वापि …" — no origin.
- Dharmasindhu (transliteral.org page z130710000356, frozen): same Sanskrit line, no origin; only its Marathi translation adds "जन्मदिवसापासून" (modern, never defines). Dharmasindhu 1907 (frozen_pass7d) "आंदोलाशयने पुंसो द्वादशो दिवसः शुभः" — no origin.
- Kalaprakashika (Iyer tr.): "the 10th, 12th, 16th or the 32nd day after its birth" — another work, an English translation; it names the event but not whether the birth day is day 0 or day 1.
- Result: no corpus text states the counting origin for MC 5.15 → the record stays held (NON_EXECUTABLE, DAY_COUNT_ORIGIN_NOT_STATED; the hand model is kept in formalization_trace.held_model, never executed).

#### Other day-count records using the caller's convention (listed for J; not changed)

Records whose model reads birth.relative_day, custom.selected_relative_day, travel.days_since_previous_departure or travel.days_since_return_entry. None declares a counting origin; all count with the caller's convention, as CRADLING did in 1.0.0.

| record | profile | state | fields | predicate |
|---|---|---|---|---|
| CHHATHI_SHASHTHI_PUJA-005 | chhathi_shashthi_puja::Baudhayaniya Brahmakarmasamuccaya::single::root | EXECUTABLE | birth.relative_day, custom.selected_relative_day | (birth.relative_day ∈ {6, 7} AND birth.relative_day = custom.selected_relative_day) |
| CHHATHI_SHASHTHI_PUJA-007 | chhathi_shashthi_puja::Drik::single::root | EXECUTABLE | birth.relative_day | birth.relative_day ∈ {6} |
| CHHATHI_SHASHTHI_PUJA-013 | chhathi_shashthi_puja::Muhurta Ganapati::1910_claimed_typed::root | EXECUTABLE | birth.relative_day | birth.relative_day ∈ {5} |
| CHHATHI_SHASHTHI_PUJA-015 | chhathi_shashthi_puja::Muhurta Ganapati::1910_claimed_typed::root | EXECUTABLE | birth.relative_day | birth.relative_day ∈ {6} |
| CHHATHI_SHASHTHI_PUJA-017 | chhathi_shashthi_puja::Gujarati Vishwakosh, Samskara::single::root | EXECUTABLE | birth.relative_day | birth.relative_day ∈ {6} |
| CHHATHI_SHASHTHI_PUJA-018 | chhathi_shashthi_puja::Baudhayaniya Brahmakarmasamuccaya::single::root | EXECUTABLE | birth.relative_day, custom.selected_relative_day | (birth.relative_day ∈ {6, 7} AND birth.relative_day = custom.selected_relative_day AND scope.performer ∈ {father, other_pure_performer}) |
| CHHATHI_SHASHTHI_PUJA-021 | chhathi_shashthi_puja::Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga)::single::root | EXECUTABLE | birth.relative_day | birth.relative_day ∈ {5, 6} |
| CHHATHI_SHASHTHI_PUJA-032 | chhathi_shashthi_puja::Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga)::single::root | EXECUTABLE | birth.relative_day | (birth.relative_day ∈ {1, 5, 6, 10} AND gift.is_food ∈ {False}) |
| CHHATHI_SHASHTHI_PUJA-039 | chhathi_shashthi_puja::Samskara Ganapati (Ramakrishna Pandit)::single::root | EXECUTABLE | birth.relative_day | (birth.relative_day ∈ {1, 6, 10} AND child.sex ∈ {son}) |
| CHHATHI_SHASHTHI_PUJA-040 | chhathi_shashthi_puja::Samskara Ganapati (Ramakrishna Pandit)::single::root | EXECUTABLE | birth.relative_day | ((scope.stage ∈ {gold_gift} AND birth.relative_day ∈ {1, 6, 7}) OR (scope.stage ∈ {bali_and_food_gift} AND birth.relative_day ∈ {10})) |
| CHHATHI_SHASHTHI_PUJA-044 | chhathi_shashthi_puja::Samskara Ganapati (Ramakrishna Pandit)::single::root | EXECUTABLE | birth.relative_day | (birth.relative_day ∈ {6} AND time.day_or_night ∈ {night}) |
| CHHATHI_SHASHTHI_PUJA-046 | chhathi_shashthi_puja::Samskara Ganapati (Ramakrishna Pandit)::single::root | EXECUTABLE | birth.relative_day | birth.relative_day ∈ {7} |
| CHHATHI_SHASHTHI_PUJA-049 | chhathi_shashthi_puja::Samskara Kaustubha (Anantadeva)::single::root | EXECUTABLE | birth.relative_day | (birth.relative_day ≥ 5 [closed] AND "first_watch_of_night" ∈ time.named_segments) |
| CHHATHI_SHASHTHI_PUJA-050 | chhathi_shashthi_puja::Samskara Kaustubha (Anantadeva)::single::root | EXECUTABLE | birth.relative_day | birth.relative_day ∈ {1, 5, 6, 8, 10} |
| TRAVEL-093 | travel::Vishvakarma Prakasha (ch.10 Grihapravesha)::single::root | EXECUTABLE | travel.days_since_previous_departure | (travel.years_since_previous_departure ∈ {9} OR travel.months_since_previous_departure ∈ {9} OR travel.days_since_previous_departure ∈ {9}) |
| TRAVEL-094 | travel::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root | EXECUTABLE | travel.days_since_return_entry | travel.days_since_return_entry ∈ {9} |

Month/year counts (pregnancy.month_ordinal, wife.pregnancy_months_elapsed, travel.months_since_previous_departure, travel.years_since_previous_departure) are also caller-declared (§0.3) and unchanged.

### 0.2g 7D-FINAL-1.0.2 (J's decisions relayed by J, 2026-11-13 18:41 IST and 18:50 IST)

Patch to spec 7D-FINAL-1.0.1. The 1.0.1 architecture is backed up in `../architecture_7dfinal_1.0.1_backup_20261113/` (BACKUP_MANIFEST.json; frozen trees referenced by manifest hash, not copied). §0.2f above is reproduced verbatim as released in 1.0.1; where 1.0.2 changes it (CRADLING hold, the caller-convention list), this section governs. Independent primary verification = 0.

| item | J's decision (relayed by J) | implementation in 1.0.2 |
|---|---|---|
| J-18 | confirmed as built: sign length / dual-sign half-split behind include_cross_source_definitions, default ON (18:41 IST) | J_STATUS J-18 = CONFIRMED; no data change |
| day-count origin | treat every day-count record the same way: search each record's own text for a stated origin; if stated, execute with it (cited, sha256-pinned); if stated but not clear on day 0 vs day 1, treat as not stated; otherwise evaluate under reading A (event day = day 1) and reading B (next day = day 1): same verdict → return it, different → VARIANT "counting origin not stated in text" with both outcomes and no default; never the caller's convention, never NON_EXECUTABLE (18:41 IST) | 17 records dual-reading (below); none states its origin; CRADLING hold lifted |
| sign-to-category table | build a cited chara/sthira/dvisvabhava table for the 12 rashis from the corpus only; NOT_STATED where a source is silent; conflicts as definition variants; same_text / cross_source scopes; navamsha only if a text says so; wire caller-category records where allowed; keep the dual-sign split consistent (18:50 IST) | 4 source rows, 12 witnesses pinned; GRIHA_PRAVESH_NEW-022 wired (below) |
| amavasya / purnima | say what the "do not silently infer Krishna ordinal15 → amavasya" note governs; cite texts equating amavasya / purnima with tithi 30 / 15; state the port input and the 1..30 mapping with citation or flag; fix the note wording (18:50 IST) | note governs formalization only; mapping with citation and flags (below); note reworded on VIVAH-011-C01 and TRAVEL-002 |

#### Day-count inputs and readings

- Caller inputs (type `civil_date`, "YYYY-MM-DD", proleptic Gregorian): `birth.civil_date`, `candidate.civil_date`, `travel.previous_departure_civil_date`, `travel.return_entry_civil_date`. A candidate date before its event date → INVALID_INPUT.INVALID_FACTS.
- elapsed = date(candidate.civil_date) − date(event date), whole days, exact integers (`date.toordinal`). Derived ordinals (never caller inputs; a caller-supplied value is ignored): `birth.day_ordinal` (event birth, from `birth.civil_date`); `travel.day_ordinal_from_previous_departure` (event previous_departure, from `travel.previous_departure_civil_date`); `travel.day_ordinal_from_return_entry` (event return_entry, from `travel.return_entry_civil_date`).
- Reading A: ordinal = elapsed + 1 (the event day is day 1). Reading B: ordinal = elapsed (the next day is day 1).
- NOT_STATED_IN_TEXTS: no searched text states where a civil day begins (sunrise, midnight or other) for these counts. The caller declares both civil dates under one boundary of its choice; elapsed = date(candidate) - date(event) in whole days (proleptic Gregorian day numbers, exact integers). Night-time conditions (sixth night, first watch of the night) take the civil date the caller assigns to the candidate instant (flagged).
- custom.selected_relative_day (CHHATHI-005/-018) stays a caller integer: the day number the family custom names, in the text's own count; it is compared with birth.day_ordinal under each reading.
- Record level: equal outcomes under A and B → that outcome; different → outcome VARIANT (reason COUNTING_ORIGIN_NOT_STATED) with reading_outcomes {A, B}, default_reading null.
- Profile level: one reading for all records of a profile (J-21). If the certified per-reading status sets differ → VARIANT.COUNTING_ORIGIN_NOT_STATED, label "counting origin not stated in text", origin_outcomes {A, B}, no default; otherwise the usual result. Uncertified profiles keep the existing rule (FORBIDDEN only if every combination under both readings is FORBIDDEN, else UNKNOWN.PROFILE_NOT_CERTIFIED).
- Certificates: A dual-reading record is EXECUTABLE (both readings fully specified). A profile whose only open item is the dual reading keeps certificate COMPLETE and returns VARIANT.COUNTING_ORIGIN_NOT_STATED with both outcomes - the same semantics as a COMPLETE profile with an unresolved IN_SOURCE variant group (VARIANT.VARIANT_OUTCOMES_DIFFER, no default). No new certificate status (J-26).

#### Per record: origin search and divergence

"Event named" = the record's own text names the event it counts from but not whether that day is day 0 or day 1 (treated as not stated, per J). Diverging elapsed = the elapsed day counts at which reading A and reading B give different truth values for the day condition (exact; computed from the predicate and re-checked by validate.py).

| record | event | origin in own text | event-naming phrase | pins (phrase sha256 / file) | readings can diverge | diverging elapsed |
|---|---|---|---|---|---|---|
| CHHATHI_SHASHTHI_PUJA-005 | birth | NOT_STATED → dual reading | शिशुजननात् | "शिशुजननात्षष्ठे सप्तमे वाह्नि" (`682789b505c5…`, pass2/brahmakarma_21.txt ×1) | yes | predicate.args[0]: [5, 7]; predicate.args[1]: wherever exactly one of elapsed+1, elapsed equals custom.selected_relative_day |
| CHHATHI_SHASHTHI_PUJA-007 | birth | NOT_STATED → dual reading | — (no event in the clause) | record quote only (source not in frozen corpus) | yes | predicate: [5, 6] |
| CHHATHI_SHASHTHI_PUJA-013 | birth | NOT_STATED → dual reading | जन्मतः | record quote only (source not in frozen corpus) | yes | predicate: [4, 5] |
| CHHATHI_SHASHTHI_PUJA-015 | birth | NOT_STATED → dual reading | जन्मतः (same verse, MG 14.42) | record quote only (source not in frozen corpus) | yes | predicate: [5, 6] |
| CHHATHI_SHASHTHI_PUJA-017 | birth | NOT_STATED → dual reading | જન્મ પછી | "sixth day after a child is born" (`cd71db3fc9d5…`, pass5/gujarat_chhathi_lead.html ×3) | yes | predicate: [5, 6] |
| CHHATHI_SHASHTHI_PUJA-018 | birth | NOT_STATED → dual reading | शिशुजननात् | "शिशुजननात्षष्ठे सप्तमे वाह्नि" (`682789b505c5…`, pass2/brahmakarma_21.txt ×1) | yes | predicate.args[0]: [5, 7]; predicate.args[1]: wherever exactly one of elapsed+1, elapsed equals custom.selected_relative_day |
| CHHATHI_SHASHTHI_PUJA-021 | birth | NOT_STATED → dual reading | — (no event in the clause) | "पञ्चमे षष्ठे च दिने षष्ठे एव वा" (`2491a4676067…`, pass5/scan_checks/transcriptions_pass5.txt ×1) | yes | predicate: [4, 6]; alternatives.FIVE_AND_SIX: [4, 6]; alternatives.SIX_ONLY: [5, 6] |
| CHHATHI_SHASHTHI_PUJA-032 | birth | NOT_STATED → dual reading | जननाशौच | "जननाशौचमध्ये प्रथमपञ्चमषष्ठदशमदिनेषु" (`04e3ad891bf3…`, pass5/scan_checks/transcriptions_pass5.txt ×1) | yes | predicate.args[0]: [0, 1, 4, 6, 9, 10] |
| CHHATHI_SHASHTHI_PUJA-039 | birth | NOT_STATED → dual reading | सूतके पुत्रजन्मनि | "प्रथमे दिवसे षष्ठे दशमे चैव सर्वदा । त्रिष्वाशौचं न कुर्वीत सूतके पुत्रजन्मनि" (`1f54b4b1ae45…`, pass6/scan_checks/transcriptions_pass6.txt ×1) | yes | predicate.args[0]: [0, 1, 5, 6, 9, 10] |
| CHHATHI_SHASHTHI_PUJA-040 | birth | NOT_STATED → dual reading | — (no event in the clause) | "दद्यात्तु प्रथमे हेम षष्ठे वा सप्तमेऽपि वा" (`885e787a51bf…`, pass6/scan_checks/transcriptions_pass6.txt ×1) | yes | predicate.args[0].args[1]: [0, 1, 5, 7]; predicate.args[1].args[1]: [9, 10] |
| CHHATHI_SHASHTHI_PUJA-044 | birth | NOT_STATED → dual reading | — (no event in the clause) | "रक्षणीया तथा षष्ठी निशा तत्र विशेषतः" (`99c2f390c5cd…`, pass6/scan_checks/transcriptions_pass6.txt ×1) | yes | predicate.args[0]: [5, 6] |
| CHHATHI_SHASHTHI_PUJA-046 | birth | NOT_STATED → dual reading | जननात् | "जननात्सप्तमे वाऽह्नि मृत्युरायाति घातकः" (`ca3449bb07c5…`, pass6/scan_checks/transcriptions_pass6.txt ×1) | yes | predicate: [6, 7] |
| CHHATHI_SHASHTHI_PUJA-049 | birth | NOT_STATED → dual reading | — (no event in the clause) | "पंचमादिदिने रात्रेः प्रथमयामे" (`a85fbc0aadbe…`, pass6/scan_checks/transcriptions_pass6.txt ×1); "तचप्रथमेनैमित्तिकश्राद्धादौ" (`525e6a4cd2dc…`, pass5/samskara_kaustubha_djvu.txt ×1) | yes | predicate.args[0]: [4] |
| CHHATHI_SHASHTHI_PUJA-050 | birth | NOT_STATED → dual reading | — (no event in the clause) | "चकारात्पंचमाष्टमयोरपि" (`0c805401f088…`, pass6/scan_checks/transcriptions_pass6.txt ×1); "प्रथमेहनिषष्ठेवादशमेचैवसर्वदा" (`4277f9f9b95e…`, pass6/scan_checks/transcriptions_pass6.txt ×1) | yes | predicate: [0, 1, 4, 6, 7, 8, 9, 10] |
| CRADLING-001-P3C01 | birth | NOT_STATED → dual reading | — (no event in the clause) | "दन्तार्कभूपधृतिदिङ्मितवासरे" (`e04b6269ca9b…`, pass6/typed/mc_raw.txt ×1) | yes | predicate: [9, 10, 11, 12, 15, 16, 17, 18, 31, 32] |
| TRAVEL-093 | previous_departure | NOT_STATED → dual reading | निर्गमात् | "निर्गमान्नवमे वर्षे मासे वा दिवसेऽपि वा" (`a261e7f86078…`, pass5/vishvakarma_sanskrit_1_20.txt ×1); "नवम दिनमें" (`f766efe8b068…`, pass5/vishvakarma10_1_20.txt ×1) | yes | predicate.args[2]: [8, 9] |
| TRAVEL-094 | return_entry | NOT_STATED → dual reading | प्रवेशात् | "नवमदिनं प्रवेशाद्यत्प्रयाण नवमी च नवमदिनम्" (`1136008a6da5…`, pass2/vasishtha1_djvu.txt ×1); "प्रवेश से नवमदिन प्रयाण नवमी" (`66bea3d4df34…`, pass2/vasishtha1_djvu.txt ×1) | yes | predicate: [8, 9] |

Notes per record:

- **CHHATHI_SHASHTHI_PUJA-007**: Modern webpage; quote "किसी विशेष मुहूर्त की आवश्यकता नहीं होती है।" states no day and no origin; the sixth day is the record interpretation.
- **CHHATHI_SHASHTHI_PUJA-013**: Quote "जन्मतः पंचमे घस्रे" names the event ("from birth", one of J's example phrases) but not whether the birth day is day 0 or day 1 -> treated as NOT stated for that part.
- **CHHATHI_SHASHTHI_PUJA-015**: "षष्ठेह्नि षष्ठिका पूज्या": day number only; the event is named in the same verse ("जन्मतः"), origin not stated.
- **CHHATHI_SHASHTHI_PUJA-017**: Quote "જન્મ પછી છઠ્ઠીના દિવસે" ("after birth, on the day of the Chhathi") names the event; whether the birth day counts is not stated.
- **CHHATHI_SHASHTHI_PUJA-021**: The full DjVu text of the same book was searched for जन्मदिनात्/जन्मदिवसात्/जननादारभ्य/प्रसवात्/जातादि: the hits are other rites or other quoted authorities (Rajamartanda birth-month rule "आरभ्य जन्मदिवसात्", Paraskara naming "प्रसवाद्दशम्यां रात्र्यामतीतायाम्", Nibandhasara "जातादिपञ्चके"), none in this record's clause.
- **CHHATHI_SHASHTHI_PUJA-039**: Same printed page (Samskara Ganapati pdf 507 = printed 449) also quotes Nibandhasara "जातादिपञ्चके षष्ठे निशीथे बलिमाहरेत्" ("after the five [days] beginning with the birth, at the sixth midnight"), which reads as inclusive counting for Nibandhasara's own sixth-night rule; it is another quoted authority, and no record models that line, so it is not applied to this record (J-23).
- **CHHATHI_SHASHTHI_PUJA-040**: Same printed page (Samskara Ganapati pdf 507 = printed 449) also quotes Nibandhasara "जातादिपञ्चके षष्ठे निशीथे बलिमाहरेत्" ("after the five [days] beginning with the birth, at the sixth midnight"), which reads as inclusive counting for Nibandhasara's own sixth-night rule; it is another quoted authority, and no record models that line, so it is not applied to this record (J-23).
- **CHHATHI_SHASHTHI_PUJA-044**: Same printed page (Samskara Ganapati pdf 507 = printed 449) also quotes Nibandhasara "जातादिपञ्चके षष्ठे निशीथे बलिमाहरेत्" ("after the five [days] beginning with the birth, at the sixth midnight"), which reads as inclusive counting for Nibandhasara's own sixth-night rule; it is another quoted authority, and no record models that line, so it is not applied to this record (J-23).
- **CHHATHI_SHASHTHI_PUJA-046**: Same printed page (Samskara Ganapati pdf 507 = printed 449) also quotes Nibandhasara "जातादिपञ्चके षष्ठे निशीथे बलिमाहरेत्" ("after the five [days] beginning with the birth, at the sixth midnight"), which reads as inclusive counting for Nibandhasara's own sixth-night rule; it is another quoted authority, and no record models that line, so it is not applied to this record (J-23).
- **CHHATHI_SHASHTHI_PUJA-049**: Samskara Kaustubha glosses the first-day exemption "तत्र प्रथमे नैमित्तिकश्राद्धादौ" (the first day: for the occasional shraddha etc.); it does not state whether the birth day is day 1, so the origin stays NOT_STATED (J-22).
- **CHHATHI_SHASHTHI_PUJA-050**: Samskara Kaustubha glosses the first-day exemption "तत्र प्रथमे नैमित्तिकश्राद्धादौ" (the first day: for the occasional shraddha etc.); it does not state whether the birth day is day 1, so the origin stays NOT_STATED (J-22).
- **CRADLING-001-P3C01**: MC 5.15 and the Piyushadhara ("एतन्मितदिवसेषु") give day numbers only; the Prayogaparijata/Dharmasindhu line gives no origin in Sanskrit; the Marathi "जन्मदिवसापासून" is a modern translation; Kalaprakashika "after its birth" is another work in English and names the event only (1.0.1 search, repeated).
- **TRAVEL-093**: Only the day part is a day count. The year and month parts stay caller-declared integers (travel.years_since_previous_departure, travel.months_since_previous_departure) — not changed in 1.0.2 (J-25).

Stated-origin records: none. The code path (model.day_count.evaluation = SINGLE_READING with origin_convention STATED_EVENT_DAY_IS_DAY_1 / STATED_NEXT_DAY_IS_DAY_1) is implemented and covered by synthetic fixtures (category daycount_stated_origin).

#### Other records that count days (checked; not included)

| record | reason |
|---|---|
| BRIDE_ENTRY-003 | NOT_FORMALIZED (inclusive/exclusive sixteenth-day endpoint not repaired) |
| BRIDE_ENTRY-012 | counts days from the wedding but the quote ("…daśame saptame dine") does not carry the 6th/8th days of the interpretation; NOT_FORMALIZED |
| CHHATHI_SHASHTHI_PUJA-001 | counts days from birth (षष्ठाहे) but NON_RESOLVING_EVIDENCE (narrative/PASS7B tag); no model is attached |
| CHHATHI_SHASHTHI_PUJA-002 | counts days (एकविंशतिवासरे) but NON_RESOLVING_EVIDENCE; no model |
| CHHATHI_SHASHTHI_PUJA-004 | counts days (षष्ठाहे) but NON_RESOLVING_EVIDENCE; no model |
| CHHATHI_SHASHTHI_PUJA-034 | narrative (Brahma Purana), NON_RESOLVING_EVIDENCE |
| CHHATHI_SHASHTHI_PUJA-035 | narrative (Vishnu Purana), NON_RESOLVING_EVIDENCE |
| CRADLING-002 | counts days from birth (Muhurta Ganapati 18/12/16/10/32) but NOT_FORMALIZED (FACTOR_KIND_NOT_ENUMERABLE); formalizing it is a new modelling step (J-24) |
| GARBHADHANA-013 | counts menstrual days/nights from onset; NOT_FORMALIZED (night counting, menstrual epoch) |
| GARBHADHANA-017 | as GARBHADHANA-013 |
| GRIHA_PRAVESH_AFTER_TRAVEL-026 | same verse as TRAVEL-093 (निर्गमान्नवमे … दिवसे) but NOT_FORMALIZED in its profile (J-24) |
| GRIHA_PRAVESH_AFTER_TRAVEL-088 | defines pravesha-navami (नवमदिनं निर्गमतः); the prohibited act (यात्रायाम्) is a journey, not an entry; NOT_FORMALIZED |
| GRIHA_PRAVESH_NEW-105 | "निर्गमनादिकः" (departure etc.) leaves the event open; NOT_FORMALIZED |
| JATAKARMA-010 | NOT_FORMALIZED; alternative to "at birth" (JATAKARMA-009), which is not a day count |
| KARNAVEDHA-001-P3C01 | जन्माहात् … दिवसे names the event, but the record is NOT_FORMALIZED (unparsed month/year/weekday/star parts) |
| KARNAVEDHA-008 | counts days from birth (12th/16th) but NOT_FORMALIZED; an alternative to the month option KARNAVEDHA-009 (not formalized) (J-24) |
| NAMKARANA-001 | NOT_FORMALIZED (varna-category day lists; historical categories) |
| NAMKARANA-006 | NOT_FORMALIZED (modern; "otherwise auspicious day") |
| NAMKARANA-013 | NOT_FORMALIZED (procedure condition) |
| NAMKARANA-014 | NOT_FORMALIZED (hedged second half) |
| NAMKARANA-016 | eleventh day, event not stated in the record; NOT_FORMALIZED (variant group P3-C04) |
| NAMKARANA-017 | tenth day, event not stated in the record; NOT_FORMALIZED (variant group P3-C04) |
| NAMKARANA-018 | NOT_FORMALIZED (custom alternative) |
| NAMKARANA-019 | end of sutaka, no day number |
| NAMKARANA-026 | NOT_FORMALIZED; "dvādaśyām" may be a tithi |
| NISHKRAMANA-001-P3C01 | NOT_FORMALIZED (fourth month or twelfth day) |
| NISHKRAMANA-007 | जन्मतो द्वादशाहे वा names the event, but NOT_FORMALIZED (alternative to the fourth month) |
| SAGAI_VAGDANA-047 | event-relative (death after vagdana) but no day count |
| SIMANTONNAYANA-088 | previous day / next day (adjacent-day order, boolean ritual.nandimukha_on_previous_day); not a count from an event |
| TRAVEL-052 | NOT_FORMALIZED (verbatim conflict, unresolved) |
| VIVAH-186 | event-relative (death after vagdana) but no day count; period not stated |

#### Sign-to-category table (definitions.json `sign_category_table`)

| source | Ari | Tau | Gem | Can | Leo | Vir | Lib | Sco | Sag | Cap | Aqu | Pis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Vidyamadhaviya 1.17 (root, Vidyamadhava; PASS7D page reading) | chara | sthira | dvisv. | chara | sthira | dvisv. | chara | sthira | dvisv. | chara | sthira | dvisv. |
| Vidyamadhaviya 1.17, Muhurtadipika (commentary: dual signs split by half) | chara | sthira | split | chara | sthira | split | chara | sthira | split | chara | sthira | split |
| Jyotirnibandha (quoting Jyotishprakasha) | chara | sthira | dvisv. | chara | sthira | dvisv. | chara | sthira | dvisv. | chara | sthira | dvisv. |
| Muhurta Chintamani, Piyushadhara commentary | chara | NOT_STATED | dvisv. | chara | NOT_STATED | dvisv. | chara | NOT_STATED | dvisv. | chara | NOT_STATED | dvisv. |

"split" = Muhurtadipika: first half of a dual sign sthira, second half chara (boundary degree 15/1; point 15 NOT_STATED; sign length cross_source behind include_cross_source_definitions, J-18).

- Every source that states a sign agrees with the 3-cycle from Aries (chara, sthira, dvisvabhava); the only conflict is the Muhurtadipika half-split of the dual signs, kept as the existing definition variant (DEF-SIGN-*-VM-SPLIT; J-18).
- W-PD-others "अन्यानि स्थिराणि द्विस्वभावानि च" (the rest are fixed and dual) — members of the fixed class not named in the Piyushadhara; NOT_STATED (J-27)
- Dual-sign half-split: consistent: the split operates on the same dual signs (Gemini, Virgo, Sagittarius, Pisces) that every source lists as dual; its base members equal the 3-cycle chara/sthira members.
- Navamsha: "चरलग्नानि मेषकर्कतुलामकराः उपलक्षणत्वात्तदंशा अपि" (Piyushadhara on MC 13): the movable lagnas are Aries, Cancer, Libra, Capricorn — by implication (उपलक्षण) their amshas too; Shripati quoted there: "मेषः कुलीरो मकरस्तुला च त्याज्याः प्रवेशे हि तथा तदंशाः" → a navamsha whose sign is Aries/Cancer/Libra/Capricorn is a movable navamsha (J-28). Fixed and dual navamshas: NOT_STATED (no text maps navamsha signs to those classes). Scope: same_text for the Muhurta Chintamani family; cross_source (behind include_cross_source_definitions) for other works.
- Scopes: each source's own records resolve same_text (Vidyamadhaviya, Jyotirnibandha) or same_tradition (Muhurta Chintamani root → Piyushadhara commentary); other works resolve cross_source behind include_cross_source_definitions, with the split as a definition variant (P4C-DEFVAR-*).

Pinned quotes:

- **W-JN-signclass** — Jyotirnibandha (Anandashram 85), lagna section v.26, quoting Jyotishprakasha: "चरस्थिरद्विस्वभावा मेषाद्या राशयः क्रमात्" (OCR "योतिष्यकाशे-चरस्थिरद्विस्वभावा मेषाद्या रायः क्रमात्‌"); line 4569; quote `॥ २५] योतिष्यकाशे-चरस्थिरद्विस्वभावा मेषाद्या रायः क्रमात्‌ । क्रूरकमेणि `; quote sha256 `831968c21b7c5a95a44f4bb36b503944809b8278430ff52b90614671f3168843`; file sha256 `0be9aedad4f3de2ae89dd9608dd347443a09d9e617d7f0f7f5f7bc91b5491aac`.
- **W-PD-chara-lagna** — Muhurta Chintamani with Piyushadhara (Govinda) and Pitambara, archive.org djvu OCR (frozen pass2/piyushadhara_djvu.txt) — commentary on MC 13 (griha pravesha): "चरलग्नानि मेषकर्कतुलामकराः उपलक्षणत्वात्तदंशा अपि" (OCR "मेषककतुरामकराः"); line 46184; quote `उपलक्षणल्वाद्ग्धतिथयोऽपि । चरलग्नानि मेषककतुरामकराः उपलक्षणत्वात्तदंशा अपि । `; quote sha256 `872fb4bc215e3e012d355e2fd39dfda7d16c67b48779b93dfa0711a9505614ce`; file sha256 `6b3de924fc2d118f0cee2a2372fe4bd0724cccbba5211ff231e5ef0f9e0f8b97`.
- **W-PD-chara-rashi-a** — Muhurta Chintamani with Piyushadhara (Govinda) and Pitambara, archive.org djvu OCR (frozen pass2/piyushadhara_djvu.txt) — another passage: "चरराशयः मेषकर्कतुलामकराः" (OCR "मेषकर्फतुलामकरा"); line 24327; quote `दिने दिवसे तथा चरराशयः मेषकर्फतुलामकरास्तद्रहिते शभस्वामिके वृपमिथुनकल्याधतुर्मानाना- `; quote sha256 `0c596a43f8c27627c117d284bd527de63937f42922f6f308f629c89bf672fe21`; file sha256 `6b3de924fc2d118f0cee2a2372fe4bd0724cccbba5211ff231e5ef0f9e0f8b97`.
- **W-PD-chara-rashi-b** — Muhurta Chintamani with Piyushadhara (Govinda) and Pitambara, archive.org djvu OCR (frozen pass2/piyushadhara_djvu.txt) — another passage: "चरराशिभिः मेषकर्कतुलामकर…"; line 44641; quote `कप्रत्ययः" 1 विगतं पञ्चक गरस्मिन्तेवंविषे च काले सत्ति 1 चरोनें चरराशिमिः मेषकर्कतुलामकर- `; quote sha256 `4a67dc5683e89a4b00f5f9b9cbef1345dff387c16f826058a0160f087f47619b`; file sha256 `6b3de924fc2d118f0cee2a2372fe4bd0724cccbba5211ff231e5ef0f9e0f8b97`.
- **W-PD-dual-ref** — Muhurta Chintamani with Piyushadhara (Govinda) and Pitambara, archive.org djvu OCR (frozen pass2/piyushadhara_djvu.txt) — commentary: "'मीनचाप' इत्यादिना द्विस्वभावराशयो निषिद्धाः" (by "मीनचाप…" the dual signs are prohibited); line 44436; quote `अस्यायमाशयः 1 'मीनचाप' इत्यादिना द्विस्वभावराशयो निषिद्धाः रोको धान्यम्‌ `; quote sha256 `dc36ece01ce987c38bb226986c9c2fba9babaf3888baf22d6669fba14118542f`; file sha256 `6b3de924fc2d118f0cee2a2372fe4bd0724cccbba5211ff231e5ef0f9e0f8b97`.
- **W-PD-dual-verse** — Muhurta Chintamani with Piyushadhara (Govinda) and Pitambara, archive.org djvu OCR (frozen pass2/piyushadhara_djvu.txt) — the verse referred to: "मीनचापमिथुनाङ्गनागते" (Pisces, Sagittarius, Gemini, Virgo); line 44211; quote `शोकजननाशमशनुते। मीनचापमिथुना ङ्गनागते कारयेत्तु गृहमेव भास्करे इति 1 ककसहिते `; quote sha256 `211ed4c5fb26ddf1fa1302731777de9dbf1809d10de770698a34b9d3917d264e`; file sha256 `6b3de924fc2d118f0cee2a2372fe4bd0724cccbba5211ff231e5ef0f9e0f8b97`.
- **W-PD-others** — Muhurta Chintamani with Piyushadhara (Govinda) and Pitambara, archive.org djvu OCR (frozen pass2/piyushadhara_djvu.txt) — same passage, a few lines on: "अन्यानि स्थिराणि द्विस्वभावानि च" (the others are fixed and dual) — members of each not named; line 46203; quote `इति । अन्यानि स्थिराणि द्विस्वभावानि च । उक्तं च वसिष्ठेन-- पञ्चः ङ्गसंशृद्धदिने निशेश- `; quote sha256 `49816a60d4ee4ee87392e4c8928234427f31e2a9d3e2b1ed90ae096e1a7628f1`; file sha256 `6b3de924fc2d118f0cee2a2372fe4bd0724cccbba5211ff231e5ef0f9e0f8b97`.
- **W-PD-shripati-amsha** — Muhurta Chintamani with Piyushadhara (Govinda) and Pitambara, archive.org djvu OCR (frozen pass2/piyushadhara_djvu.txt) — Shripati quoted on house entry: "मेषः कुलीरो मकरस्तुला च त्याज्याः प्रवेशे हि तथा तदंशाः"; line 46195; quote ` नजनीयाः । मेषः कुलीरो मकरस्तुला च त्याज्याः प्रवेशे हि तथा तदंशाः' इति । `; quote sha256 `c6fc11ebce04f2133a5f95c9fcc06539e9342158e6af9ebbefef2d61f8633ab0`; file sha256 `6b3de924fc2d118f0cee2a2372fe4bd0724cccbba5211ff231e5ef0f9e0f8b97`.
- **W-VM-1.17** — Vidyamadhaviya 1.17 root (DLI 2015.325850); line 4035; quote `परे दिनवदखा दिधा अष उदेत्यथाजाद्रयो  /  /  / नृयोषिदभिधाश्चरस्थिरचरोभयाख्या : कमात्‌ ।॥१७ `; quote sha256 `87d5e6ce3086d63dfb5f4433bb8303faab05ddee35048caa4810a22d921cb770`; file sha256 `5d676302c7e7f1643fa4af24f7570536615efd63d46ae7b9a0f9af21bd29cd9c`.
- **W-VM-1.17-comm** — Vidyamadhaviya 1.17, Vishnusharma Muhurtadipika commentary (same printed edition); line 4075; quote `त्सज्ञाः क्रमात्‌ षडावृस्या मवन्ति । विषमाः पुज्ञाः | समाः  / ° स््ीसेज्ञा" इवर्थः । तेषु पुराशयः क्रूराः । सीराशयः सोम्या-  / स्युः । अपरि च मेषराद्याल्लयस्रयः क्रमात्‌ चतुरावृत्या चरस्थिरो- `; quote sha256 `4784d61ff46e570ffe579222dca537410f4b585b315cbb8f57333cddfefd947a`; file sha256 `5d676302c7e7f1643fa4af24f7570536615efd63d46ae7b9a0f9af21bd29cd9c`.
- **W-VM-1.17-comm-p7d** — Vidyamadhaviya 1.17, Vishnusharma Muhurtadipika commentary, leaf 59 = printed 29 — PASS7D page transcription; line 54; quote `मेषादयस्सर्वे नरयोषित्संज्ञाः क्रमात् षडावृत्त्या भवन्ति । विषमाः पुंसंज्ञाः । समाः / अपि च मेषाद्यास्त्रयस्त्रयः क्रमात् चतुरावृत्त्या चरस्थिरो- / भयाख्या भवन्ति । तथाच वराहमिहिरः-- / अत्र चरग्रहणं चरस्थिरौ द्वावेव प्रकृती इति प्रदर्शनाय। / तथाहि—उभयस्तूभयात्मकः । तस्य पूर्वमर्धं स्थिरमन्यच्चरम् । / तथा च–स्थिरवत्प्रथमेऽर्धे स्यात् न परे चरराशिवत् सर्वम् ॥ इति ।`; quote sha256 `a41577714506e2fd3b689cb540235f369597f0fb513b284a8078466c871c622a`; file sha256 `5587fad114d404ed0fd999742c33fb4622882cb3fd8f39941faab8c0cd841530`.
- **W-VM-1.17-p7d** — Vidyamadhaviya 1.17 root, DLI 2015.325850 leaf 58 = printed 28 — PASS7D page transcription (reading "चरस्थिरचरोभयाख्याः" confirmed on the page); line 48; quote `धनुःप्रथमकर्कटौ वृषमृगौ च पृष्ठोदया- / स्त एव सयमा निशाबलभृतोऽथ मूर्धोदयाः। / परे दिनबला द्विधा झष उदेत्यथाजाद्द्वयो / नृयोषिदभिधाश्चरस्थिरचरोभयाख्याः क्रमात्।।१७`; quote sha256 `6e9a58b6068d5e6f4d314a888ee79ca75a301937eac029c58196030bc4281b9a`; file sha256 `5587fad114d404ed0fd999742c33fb4622882cb3fd8f39941faab8c0cd841530`.

Wiring (records that needed a caller-supplied category):

- **GRIHA_PRAVESH_NEW-022** — wired: 7D-FINAL-1.0.2: "चरे लग्ने चरांशस्थे" (Muhurta Ganapati 22.11) — movable lagna AND movable navamsha; the movable class of the lagna sign and of the navamsha sign is now read from the cited sign table (no MG definition: cross_source; navamsha application stated only in the Piyushadhara, cross_source). State now PARTIAL/DEFINITION_MEMBER_NOT_STATED (1.0.1: EXECUTABLE with caller categories).
- **GRIHA_PRAVESH_NEW-003-P3C05** — not wired: MC 13.3-4 "Avoid movable lagna": NON_RESOLVING_EVIDENCE (no model executes); it would resolve same_tradition to DEF-SIGN-CHARA_SIGN-PD
- **GRIHA_PRAVESH_NEW-007-C01** — not wired: Raman (modern_compilation): modern records do not resolve class terms; caller lagna.category kept (J-29)
- **GRIHA_PRAVESH_NEW-007-C02** — not wired: as -007-C01 (J-29)
- **GRIHA_PRAVESH_NEW-007-C03-P4C01** — not wired: as -007-C01 (J-29)

Effect on records already using sign classes through the registry: MC-family records resolve "movable"/"dual" same_tradition from the Piyushadhara (no switch dependency); other works' cross-source variant keys now read `chara_sign=JN+PD+VM` / `sthira_sign=JN+VM` / `ubhaya` (same members as before, more cited sources). Count changes are in the table below.

#### Amavasya / purnima: conclusion for J

- The pass-3 note "do not silently infer … a Krishna ordinal15→amavasya mapping" (VIVAH-011-C01; similar TRAVEL-002) governs formalization only: a text that says "amavasya" is encoded as tithi.is_amavasya, not rewritten as Krishna ∧ tithi.ordinal 15, and a text that says "Krishna 15th" would be encoded as such, not as amavasya. It does not forbid the port from setting the booleans from n = 15 / n = 30; the note wording was corrected in 7D-FINAL-1.0.2.
- The evaluator reads only these four caller fields. It never derives tithi.is_purnima / tithi.is_amavasya from tithi.ordinal (or the reverse) and never checks them against each other.
- Port input: A panchang tithi number n (JSON integer 1..30, counted from Shukla pratipad) for the tithi in force at the candidate instant. The port converts it BEFORE evaluation; n itself is not an evaluator field.
- Mapping: n 1..14 → paksha Shukla, tithi.ordinal n, is_purnima false, is_amavasya false; n 15 → paksha Shukla, tithi.ordinal 15, is_purnima true, is_amavasya false; n 16..29 → paksha Krishna, tithi.ordinal n - 15, is_purnima false, is_amavasya false; n 30 → paksha Krishna, tithi.ordinal 15, is_purnima false, is_amavasya true.
- Basis: W-MP-tithi-10-11 (classical verse (OCR)): the fourteen tithis प्रतिपद् … चतुर्दशी, then "पूर्णिमा शुक्लपक्षेऽन्त्या कृष्णपक्षे त्वमा स्मृता": purnima is the last (15th) tithi of the Shukla paksha, amā(vasya) the last (15th) of the Krishna paksha; W-MP-tithi-gloss (modern Hindi gloss (never supplies members; cited for the numerals only)): "शुक्लपक्षके अन्तमें पूर्णिमा १५ और कृष्णपक्षके अन्तमें अमावास्या ३० होती है"; W-MP-parva (numerals printed in the Muhurta Prakasha line; authorial or editorial not determinable): "पर्वाणि १५।३०".
- FLAG: the continuous 1..30 numbering (Krishna tithis 16..30, amavasya = 30) is stated only in the modern gloss and in numerals of uncertain status; the classical verse gives only "last of Shukla = purnima, last of Krishna = amavasya". The mapping is the panchang convention, consistent with that verse; flagged, not text-derived.
- FLAG: when a tithi begins or ends (and whether the tithi at sunrise or at the instant governs) is NOT_STATED_IN_TEXTS; the caller declares the tithi in force at the candidate instant.
- FLAG: purnimanta vs amanta month naming does not affect this mapping (n counts tithis within the paksha pair from Shukla pratipad).
- Pins: W-MP-parva lines 3633-3634, quote sha256 `e49282d141d1669ac9fd44e777f5845e15c46d56b54107d64fa747fccff6812e`; W-MP-tithi-10-11 lines 1380-1387, quote sha256 `800461ee099b2fcec737c2a1235fc784f72e9360bca3fc54144727fd8934db64`; W-MP-tithi-gloss lines 1396-1397, quote sha256 `0f5989e7226de5323918c3f1c5cf1f4ec013b3e1c044a0fb72d103d7e349b616`.
- Corrected note (VIVAH-011-C01): "Krishna 11–14, or amavasya. The text names amavasya, so the formalization reads tithi.is_amavasya and does not rewrite it as Krishna ∧ tithi.ordinal 15; the evaluator never derives tithi.is_amavasya from tithi.ordinal. This is a formalization rule only: the port may set tithi.is_amavasya from a 1..30 panchang tithi number (n = 30) by EVALUATION_SPEC tithi_input (Muhurta Prakasha vv.10-11, pinned; the numeral 30 is from the modern gloss — flagged). When a tithi begins or ends (phase boundary) is NOT_STATED_IN_TEXTS. [wording corrected in 7D-FINAL-1.0.2]"

#### Counts (7D-FINAL-1.0.1 → 1.0.2)

| quantity | value |
|---|---|
| records | 1886 |
| deciding | 1368 |
| profiles | 441 |
| edges | 52 |
| edges_exec | 16 |
| groups | 92 → 93 (+1) |
| deciding EXECUTABLE | 280 |
| deciding PARTIAL | 33 → 34 (+1) |
| deciding NON_EXECUTABLE | 117 → 116 (-1) |
| deciding NOT_FORMALIZED | 938 |
| certificate COMPLETE | 40 |
| certificate PARTIAL | 97 → 98 (+1) |
| certificate UNRESOLVED | 210 → 209 (-1) |
| COMPLETE, default (modern off) | 35 |

Checks and fixtures: see PASS4_ARCHITECTURE_CHANGELOG.md (7D-FINAL-1.0.2) and TEST_REPORT.md.

#### Judgment calls opened in 1.0.2 (awaiting J)

- **J-21** [OPEN for J (7D-FINAL-1.0.2)]: NEW (7D-FINAL-1.0.2, for J): one counting reading per profile per evaluation — all day-count records of a profile are read under A together or under B together (a single source is taken to count one way); readings are never mixed across records of one profile.
- **J-22** [OPEN for J (7D-FINAL-1.0.2)]: NEW (7D-FINAL-1.0.2, for J): ablatives and "after" phrases that name the event (जन्मतः, जननात्, शिशुजननात्, जननाशौच-, सूतके पुत्रजन्मनि, निर्गमात्, प्रवेशात्, જન્મ પછી, Samskara Kaustubha "तत्र प्रथमे नैमित्तिकश्राद्धादौ") are read as naming the event only; none says whether the event day is day 0 or day 1, so every listed record is dual-reading.
- **J-23** [OPEN for J (7D-FINAL-1.0.2)]: NEW (7D-FINAL-1.0.2, for J): Samskara Ganapati p.449 quotes Nibandhasara "जातादिपञ्चके षष्ठे निशीथे बलिमाहरेत्" (five days beginning with the birth, then the sixth midnight) — inclusive counting for that authority's own rule. It is not applied to the other authorities quoted on the same page (Viramitrodaya -039/-040, Markandeya -044, Narada -046). If J wants it applied to the whole host profile, -039/-040/-044/-046 become stated-origin (reading A).
- **J-24** [OPEN for J (7D-FINAL-1.0.2)]: NEW (7D-FINAL-1.0.2, for J): records that count days but are NOT_FORMALIZED (CRADLING-002, KARNAVEDHA-008, GRIHA_PRAVESH_AFTER_TRAVEL-026, NAMKARANA-016/-017 and others listed in SPEC §0.2g) are not formalized in this patch; the dual-reading model would apply to them unchanged if J asks for them to be formalized.
- **J-25** [OPEN for J (7D-FINAL-1.0.2)]: NEW (7D-FINAL-1.0.2, for J): TRAVEL-093 month and year parts (नवमे वर्षे मासे वा) keep caller-declared integer counts; their origin is equally unstated but they are not day counts and were not in scope.
- **J-26** [OPEN for J (7D-FINAL-1.0.2)]: NEW (7D-FINAL-1.0.2, for J): certificate classification — a dual-reading record is EXECUTABLE (both readings fully specified), so a profile whose only open item is the dual reading stays COMPLETE and returns VARIANT.COUNTING_ORIGIN_NOT_STATED with both outcomes; same semantics as an IN_SOURCE variant group in a COMPLETE profile (VARIANT_OUTCOMES_DIFFER). No new certificate status.
- **J-27** [OPEN for J (7D-FINAL-1.0.2)]: NEW (7D-FINAL-1.0.2, for J): sign-category table — the Piyushadhara states the movable signs (मेषकर्कतुलामकराः) and, by referring to the "मीनचाप…" verse, the dual signs (Pisces, Sagittarius, Gemini, Virgo), and says only "अन्यानि स्थिराणि द्विस्वभावानि च" for the rest; its fixed signs are NOT_STATED (not derived by subtraction).
- **J-28** [OPEN for J (7D-FINAL-1.0.2)]: NEW (7D-FINAL-1.0.2, for J): navamsha — the only text found that maps navamsha signs to a class is the Piyushadhara (other lines use the class words for navamshas without naming signs: MC "द्व्यङ्गे चरे तनुलवे", Piyushadhara "स्थिरद्विस्वभावनवांशा ग्राह्या न चरांशाः"): "चरलग्नानि मेषकर्कतुलामकराः उपलक्षणत्वात्तदंशा अपि" (the movable lagnas are Aries, Cancer, Libra, Capricorn; by implication their amshas too), plus Shripati quoted there ("मेषः कुलीरो मकरस्तुला च त्याज्याः प्रवेशे हि तथा तदंशाः"). Read as: a navamsha whose sign is Aries/Cancer/Libra/Capricorn is a movable navamsha. It is stated for the movable class only; fixed/dual navamshas stay NOT_STATED. Same-text for the MC family; for other works cross_source behind include_cross_source_definitions.
- **J-29** [OPEN for J (7D-FINAL-1.0.2)]: NEW (7D-FINAL-1.0.2, for J): Raman (Muhurtha, modern) records keep the caller-declared lagna.category / navamsha.category: modern records do not resolve classical class terms (existing policy), so they are not wired to the table.
- **J-30** [OPEN for J (7D-FINAL-1.0.2)]: NEW (7D-FINAL-1.0.2, for J): amavasya/purnima — the evaluator never derives tithi.is_amavasya / tithi.is_purnima; the port may set them from a 1..30 tithi number by the mapping in EVALUATION_SPEC (Muhurta Prakasha v.11 "पूर्णिमा शुक्लपक्षेऽन्त्या कृष्णपक्षे त्वमा स्मृता", pinned). The numerals 15 / 30 themselves appear only in the Hindi tika and in the printed MP line "पर्वाणि १५।३०" (authorial or editorial not determinable) — flagged.
- **J-31** [OPEN for J (7D-FINAL-1.0.2)]: NEW (7D-FINAL-1.0.2, for J): Jyotirnibandha (quoting Jyotishprakasha) "चरस्थिरद्विस्वभावा मेषाद्या राशयः क्रमात्" names the three classes in order from Aries; its 12-sign mapping is read cyclically (Aries chara, Taurus sthira, Gemini dual, Cancer chara, …). The text does not spell out the repetition (the Vidyamadhaviya commentary does: "चतुरावृत्त्या"). Same mapping as the Vidyamadhaviya 3-cycle.

- **J-18** [CONFIRMED as built (relayed by J, 2026-11-13 18:41 IST, spec 7D-FINAL-1.0.2): the 30-bhaga sign length and the dual-sign half-split sit behind include_cross_source_definitions, default ON. (Earlier: ANSWERED, relayed by J, 7D-FINAL-1.0.1 — 30° sign stated in the corpus, Martandavallabha, pinned.)]

#### Box restore during this release

The box was restored during the release (~18:50 IST). Every architecture file and both backups were re-verified by sha256 after the restore. The 34 Python bytecode caches listed in frozen_pass7/FROZEN_MANIFEST.json (`__pycache__/*.pyc` of frozen research scripts; derived files, not research inputs) were not restored and are not recreated (they would not be byte-identical). validate.py checks every other manifest entry strictly (`frozen_inputs_unchanged_vs_FROZEN_MANIFEST`) and reports the absent cache entries by path in `frozen_pass7_bytecode_caches_lost_in_box_restore_20261113`.

### 0.3 Assumptions (all marked NOT_STATED_IN_TEXTS where a convention is needed)

- Named time segments (pradosha, first yama, purvaratra, forenoon, …) are caller-declared memberships; boundaries are not computed.
- Day counts from an event (7D-FINAL-1.0.2): the caller gives civil dates (event and candidate); no text states the counting origin, so every day-count record is evaluated under reading A (event day = day 1) and reading B (next day = day 1), VARIANT with both outcomes when they differ (§0.2g). The day boundary is not stated by the texts: the caller assigns civil dates under one boundary of its choice. Month ordinals (pregnancy.month_ordinal) and month/year counts since departure stay caller-declared integers; their counting convention (month system) is not stated by the texts.
- Natal-star, circumstance and performer facts are caller-declared booleans/enums.
- Class terms (rikta, dhruva, kshipra, parva, movable/fixed/male lagna…) are executable only through `definitions.json` (§0.2d): same text first, else tagged cross_source classical definition, conflicts as variants; benefics, puṇya and other undefined terms stay NOT_STATED; "Purvas"/"Uttaras" read literally as the three nakshatras each.

## 1. Numbered justified priorities

Evaluation is a single deterministic top-down pass; each priority is checked once, with early RETURN.

| # | Priority | Why N before N+1 |
|---|---|---|
| P1 | INPUT VALIDATION → INVALID_INPUT | Malformed facts/config cannot be evaluated; must stop before any rule reads them. |
| P2 | PROFILE SELECTION / modern-profile flag / vacuous profile | Determines which source is being asked; a profile without gating text can only be NOT_STATED. |
| P3 | VARIANT EXPANSION (in-source groups only) | Each in-source reading must be evaluated separately before outcomes can be compared. |
| P4 | CANCEL_GUARD evaluation + same-source edges | A cancellation changes a prohibition's outcome, so it must run before prohibitions are aggregated. |
| P5 | FORBID matched / REQUIRE unmet → FORBIDDEN | A stated prohibition outranks any permission of the same source (unknown is never allow). |
| P6 | MISSING FACT → UNKNOWN | If a needed fact is absent the verdict cannot be ALLOWED or QUALIFIED; FORBIDDEN already known wins. |
| P7 | QUALIFIED matched → QUALIFIED | Disfavour/middling grades are weaker than a ban but must not be silently upgraded to ALLOWED. |
| P8 | ALLOW/RECOMMEND matched or REQUIRE met → ALLOWED | Positive statement of the source. |
| P9 | Only cancelled prohibitions → CANCELLED; all silent → NOT_STATED | Fallbacks; CANCELLED reports that a ban was lifted in-source without a positive statement. |

Certification overlay: an uncertified profile (PARTIAL/UNRESOLVED) returns FORBIDDEN only when every variant outcome is FORBIDDEN from executable rules; otherwise UNKNOWN (PROFILE_NOT_CERTIFIED).

## 2. Evidence table and actual classifications

| Quantity | Count |
|---|---|
| Total records | 1886 |
| Activities | 59 |
| Source bundles | 126 |
| rule_architect_exclusion=true | 8 (overlap with bundles 1) |
| Provenance-only total | 133 |
| Active records | 1753 |
| text_tied_to_activity_retain | 12 (11 active) |
| hora → time_of_day | 9 |
| active role GATING_CONDITION | 1368 |
| active role NON_GATING:CALENDAR_RECORDING_NOT_SELECTION | 1 |
| active role NON_GATING:CANCELLATION_WITHOUT_IN_PROFILE_TARGET | 3 |
| active role NON_GATING:DEFINITION | 9 |
| active role NON_GATING:NOTE_NEGATIVE_FINDING | 1 |
| active role NON_GATING:REMEDY_NOT_PERMISSION | 2 |
| active role NON_GATING:RITUAL_INSTRUCTION | 131 |
| active role NON_GATING:SAME_SOURCE_OVERLAP_P7D_N02 | 1 |
| active role NON_GATING:SCOPE_NOTE | 6 |
| active role NON_RESOLVING_EVIDENCE | 212 |
| active role NOT_DECIDING:PAIR_SUPPORT_UNRESOLVED_PASS7D | 16 |
| active role SUBTYPE_UNBOUND_EVIDENCE | 3 |
| gating execution EXECUTABLE | 280 |
| gating execution NON_EXECUTABLE | 116 |
| gating execution NOT_FORMALIZED | 938 |
| gating execution PARTIAL | 34 |
| profiles COMPLETE | 40 |
| profiles NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED | 5 |
| profiles NO_GATING_CONDITION | 36 |
| profiles NO_RESOLVING_EVIDENCE | 53 |
| profiles PARTIAL | 98 |
| profiles UNRESOLVED | 209 |
| profiles total | 441 |
| precedence edges (incl. legacy EX-RAMAN) | 52; executable 16; executable cancellation/restriction 6 |
| variant groups | 93 (IN_SOURCE 22, CROSS_SOURCE 61) |

## 3. Full universal PSEUDOCODE and algorithm contract

### 3.1 Input and selection

```text
FUNCTION evaluate_activity(activity, facts, config) -> RESULT
  IF activity NOT IN ACTIVITIES: RETURN RESULT(INVALID_INPUT, UNKNOWN_ACTIVITY, valid=false)
  ELSE IF validate_config(config) has errors: RETURN RESULT(INVALID_INPUT, INVALID_CONFIG, valid=false)
  ELSE IF validate_facts(facts) has errors: RETURN RESULT(INVALID_INPUT, INVALID_FACTS, valid=false)
  profiles := select_profiles(activity, config)          # ALL_PROFILES or one named profile id
  results  := [evaluate_profile(p, facts, config) FOR p IN profiles]
  is_voter(r) := (r.certificate == COMPLETE AND r.reason != PROFILE_EXCLUDED_BY_FLAG) OR r.reason == FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE
  voters := [r FOR r IN results IF is_voter(r)]
  has_gating_text := ANY(profile.gating_record_ids non-empty)
  S := set(r.status FOR r IN voters) minus {NOT_STATED}
  IF NOT has_gating_text: RETURN RESULT(NOT_STATED, ACTIVITY_NO_GATING_TEXT)
  ELSE IF voters empty: RETURN RESULT(UNKNOWN, ACTIVITY_NO_CERTIFIED_PROFILE)
  ELSE IF S empty: RETURN RESULT(NOT_STATED, ACTIVITY_VOTING_PROFILES_SILENT)
  ELSE IF UNKNOWN IN S: RETURN RESULT(UNKNOWN, ACTIVITY_MISSING_FACT_IN_VOTING_PROFILE)
  ELSE IF |S| > 1: RETURN RESULT(VARIANT, ACTIVITY_PROFILES_DISAGREE)
  ELSE: RETURN RESULT(the single status, ACTIVITY_VOTING_PROFILES_AGREE)
```

validate_facts: registered field types (input_fields.json) — boolean must be bool; integer must be int (bool rejected), |v| ≤ SAFE_INT, inside minimum/maximum (birth.relative_day ≥1, pregnancy.month_ordinal 1..10, tithi.ordinal 1..15, panchaka.remainder 0..8, day counters ≥0); exact = int or numerator/denominator strings with denominator ≥1; string enums exact; string_set = list of unique non-empty strings. Null/absent = missing (three-state UNKNOWN), never false.

### 3.2 Deterministic predicates and effects

```text
FUNCTION evaluate_rule(record, facts, alternative=NONE)
  app_value  := TRUE IF applicability is null ELSE ev(applicability)
  pred_value := ev(predicate or alternatives[alternative])
  is_not_applicable := app_value == FALSE ; is_app_unknown := app_value == UNKNOWN
  IF is_not_applicable: RETURN NOT_APPLICABLE
  ELSE IF is_app_unknown: RETURN MISSING_FACT
  ELSE IF effect == CANCEL_GUARD: RETURN GUARD_TRUE | GUARD_FALSE | GUARD_UNKNOWN
  ELSE IF pred_value == UNKNOWN: RETURN MISSING_FACT
  ELSE IF effect == FORBID:    RETURN FORBID_MATCHED IF pred TRUE ELSE FORBID_NOT_TRIGGERED
  ELSE IF effect == REQUIRE:   RETURN REQUIREMENT_MET IF pred TRUE ELSE REQUIREMENT_UNMET
  ELSE IF effect IN {ALLOW, RECOMMEND}: RETURN ALLOW_MATCHED IF pred TRUE ELSE ALLOW_NOT_MATCHED
  ELSE IF effect == QUALIFIED: RETURN QUALIFIED_MATCHED IF pred TRUE ELSE QUALIFIED_NOT_MATCHED
  ELSE: RAISE (unreachable; schema restricts effects)

FUNCTION evaluate_combination(profile, facts, config, disabled, alternatives)
  FOR record IN profile.gating_record_ids (EXECUTABLE only, in file order):
    IF record IN disabled ∪ config.disabled_rule_ids: outcome := DISABLED
    ELSE IF effect IN {ALLOW,RECOMMEND} AND NOT enable_profile_local_permissions: outcome := SKIPPED_BY_FLAG
    ELSE outcome := evaluate_rule(record, facts, alternatives[record])
  edges_on := apply_in_source_edges AND evaluation_mode == WITH_CANCELLATIONS
  FOR edge IN executable SAME_SOURCE edges with mode CANCEL/RESTRICT targeting profile, IF edges_on AND (edge.flag is null OR flag TRUE):
    CANCEL:   cancel_true := guard_record outcome == GUARD_TRUE ; cancel_unknown := GUARD_UNKNOWN
    RESTRICT: cancel_true := guard(facts)==TRUE AND exception_record == ALLOW_MATCHED ; cancel_unknown := guard or exception UNKNOWN
    FOR target outcome IN {FORBID_MATCHED, REQUIREMENT_UNMET}: IF cancel_true → CANCELLED ELSE IF cancel_unknown → MISSING_FACT
  applicable := outcomes minus {NOT_APPLICABLE, DISABLED, SKIPPED_BY_FLAG, GUARD_*}
  has_forbid, has_missing, has_qualified, has_positive, has_cancelled := named booleans over applicable
  IF applicable empty: RETURN NOT_STATED / NO_APPLICABLE_RULE            # P1
  ELSE IF has_forbid: RETURN FORBIDDEN / FORBID_MATCHED | REQUIREMENT_UNMET   # P5
  ELSE IF has_missing: RETURN UNKNOWN / MISSING_FACT                       # P6
  ELSE IF has_qualified: RETURN QUALIFIED / QUALIFIED_MATCHED              # P7
  ELSE IF has_positive: RETURN ALLOWED / ALLOW_OR_REQUIREMENT_SATISFIED    # P8
  ELSE IF has_cancelled: RETURN CANCELLED / PROHIBITION_CANCELLED_IN_SOURCE # P9a
  ELSE: RETURN NOT_STATED / ALL_APPLICABLE_RULES_SILENT                    # P9b fallback
```

### 3.3 Named constants and boundaries

- SAFE_INT = 9007199254740991; MAX_VARIANT_COMBINATIONS = 4096 (largest profile in corpus: 4).
- Every executable model carries an `endpoints` string. Categorical checks: CATEGORICAL_AT_EVALUATION_INSTANT (element-transition endpoints NOT_STATED_IN_TEXTS). Ordinal checks: INTEGER_EQUALITY (counting convention NOT_STATED_IN_TEXTS). GE is closed at the threshold (CHHATHI_SHASHTHI_PUJA-049 "5th or a following day": lower bound 5 closed, upper bound NOT_STATED → **mixed boundary flagged**). GT is open (GRIHA_PRAVESH_NEW-009 ">6 months": 6 excluded, 6+1/1000 included; record PARTIAL). Named segments: caller-declared membership, boundaries NOT_STATED_IN_TEXTS.

### 3.4 Optional Boolean flags and evidenced override edges

| flag | default | effect |
|---|---|---|
| apply_in_source_edges | true | master switch for CANCEL/RESTRICT edges (also evaluation_mode WITHOUT_CANCELLATIONS) |
| apply_newentry_navamsha_exception | true | P4-EDGE-007: Raman Taurus navamsha (GRIHA_PRAVESH_NEW-007-C03-P4C02) cancels movable-lagna ban P4C01 |
| apply_short_travel_panchaka_exception | true | EX-RAMAN-SHORT-TRAVEL-PANCHAKA: TRAVEL-014 cancels TRAVEL-012 |
| apply_dikshula_remedy_cancellations | true | P4-EDGE-023: TRAVEL-024 weekday-food remedy (necessary travel) cancels disha shool TRAVEL-020..023 |
| enable_profile_local_permissions | true | when false ALLOW/RECOMMEND records are skipped |
| include_modern_and_documentary_profiles | true | when false profiles containing modern compilation / custom documentation records return NOT_STATED / PROFILE_EXCLUDED_BY_FLAG |

Retired flags: enable_modern_secondary_windows — retired: modern windows are modern_factor_out_of_scope (owner decision relayed by J, 2026-11-12); enable_inferred_durmuhurta_indices — retired: durmuhurta computed only from text-tied records; none executable in pass7; use_engineering_half_open_endpoints — retired: no default endpoints; endpoints NOT_STATED_IN_TEXTS are surfaced, never filled

Edges (later overrides negating earlier qualification, criterion 14):

| edge | relation | runtime | executable | target profiles |
|---|---|---|---|---|
| P4-EDGE-001 | SAME_SOURCE | — | False | simantonnayana::Dharmasindhu::single::root |
| P4-EDGE-002 | SAME_SOURCE | — | False | simantonnayana::Dharmasindhu::single::root |
| P4-EDGE-003 | SAME_SOURCE | — | False | simantonnayana::Dharmasindhu::single::root |
| P4-EDGE-004 | SAME_SOURCE | — | False | simantonnayana::Muhurtha (B.V.Raman)::single::root |
| P4-EDGE-005 | SAME_SOURCE | — | False | griha_pravesh_new::Muhurta Chintamani::single::root |
| P4-EDGE-006 | CROSS_EDITION_OR_LAYER_NOT_APPLIED | — | False | griha_pravesh_new::Muhurta Ganapati::1885_naval_kishore_scan::root |
| P4-EDGE-007 | SAME_SOURCE | CANCEL | True | griha_pravesh_new::Muhurtha (B.V.Raman)::single::root |
| P4-EDGE-008 | SAME_SOURCE | — | False | griha_pravesh_new::Muhurta Ganapati::1910_claimed_typed::root |
| P4-EDGE-009 | SAME_SOURCE | — | False | vivah::Muhurta Chintamani::single::root |
| P4-EDGE-010 | SAME_SOURCE | — | False | vivah::Muhurta Chintamani::single::root |
| P4-EDGE-011 | SAME_SOURCE | — | False | vivah::Muhurta Chintamani::single::root |
| P4-EDGE-012 | SAME_SOURCE | — | False | vivah::Muhurta Chintamani::single::root |
| P4-EDGE-013 | CROSS_SOURCE_NOT_APPLIED | — | False | vivah::Muhurta Chintamani::single::root |
| P4-EDGE-014 | SAME_SOURCE | — | False | vivah::Muhurtha (B.V.Raman)::single::root |
| P4-EDGE-015 | SAME_SOURCE | — | False | vivah::Muhurtha (B.V.Raman)::single::root |
| P4-EDGE-016 | SAME_SOURCE | — | False | vivah::Nirnayasindhu::single::root |
| P4-EDGE-017 | SAME_SOURCE | NON_CANCELLATION_ASSERTION | True | travel::Muhurta Chintamani::single::root |
| P4-EDGE-018 | SAME_SOURCE | NON_CANCELLATION_ASSERTION | True | travel::Muhurta Chintamani::single::root |
| P4-EDGE-019 | SAME_SOURCE | NON_CANCELLATION_ASSERTION | True | travel::Muhurta Chintamani::single::root |
| P4-EDGE-020 | SAME_SOURCE | NON_CANCELLATION_ASSERTION | True | travel::Muhurta Chintamani::single::root |
| P4-EDGE-021 | SAME_SOURCE | CANCEL | True | travel::Muhurta Chintamani::single::root |
| P4-EDGE-022 | SAME_SOURCE | CANCEL | True | travel::Muhurta Chintamani::single::root |
| P4-EDGE-023 | SAME_SOURCE | CANCEL | True | travel::Muhurta Ganapati::1885_naval_kishore_scan::root |
| P4-EDGE-024 | SAME_SOURCE | — | False | travel::Muhurta Ganapati::1885_naval_kishore_scan::root |
| P4-EDGE-025 | SAME_SOURCE | CANCEL | True | travel::Muhurta Ganapati::1885_naval_kishore_scan::root |
| P5-EDGE-001 | SAME_SOURCE | — | False | vivah::Vivahapatala (Varahamihira)::single::root |
| P5-EDGE-002 | SAME_SOURCE | — | False | vivah::Vivahapatala (Varahamihira)::single::root |
| P5-EDGE-003 | SAME_SOURCE | — | False | vivah::Vivahapatala (Varahamihira)::single::root |
| P5-EDGE-004 | SAME_SOURCE | — | False | vivah::Vivahapatala (Varahamihira)::single::root |
| P5-EDGE-005 | SAME_SOURCE | — | False | travel::Brhadyatra (Varahamihira)::single::root |
| P5-EDGE-006 | SAME_SOURCE | — | False | travel::Brhadyatra (Varahamihira)::single::root |
| P5-EDGE-007 | SAME_SOURCE | — | False | travel::Brhadyatra (Varahamihira)::single::root |
| P5-EDGE-008 | SAME_SOURCE | — | False | travel::Brhadyatra (Varahamihira)::single::root |
| P5-EDGE-009 | SAME_SOURCE | NO_TARGET_REMEDY | True | — |
| P5-EDGE-010 | SAME_SOURCE | ATTRIBUTED_ALTERNATIVE_VARIANT | True | vivah::Bharadvaja Grhyasutra::single::root |
| P5-EDGE-011 | SAME_SOURCE | ATTRIBUTED_ALTERNATIVE_VARIANT | True | vivah::Baudhayana Grhyasutra::single::root |
| P5-EDGE-012 | SAME_SOURCE | — | False | vivah::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root |
| P5-EDGE-013 | SAME_SOURCE | — | False | travel::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root |
| P5-EDGE-014 | SAME_SOURCE | — | False | travel::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root |
| P5-EDGE-015 | SAME_SOURCE | — | False | travel::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root |
| P5-EDGE-016 | SAME_SOURCE | — | False | travel::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root |
| P5-EDGE-017 | SAME_SOURCE | — | False | vivah::Narada Purana (Purvabhaga 1.56, jyotisha)::single::root |
| P6-EDGE-001 | SAME_SOURCE | — | False | griha_pravesh_after_travel::Vishvakarma Prakasha (ch.10 Grihapravesha)::single::root; travel::Vishvakarma Prakasha (ch.10 Grihapravesha)::single::root |
| P6-EDGE-002 | SAME_SOURCE | — | False | griha_pravesh_old::Vishvakarma Prakasha (ch.10 Grihapravesha)::single::root |
| P6-EDGE-003 | SAME_SOURCE | NO_TARGET_CUSTOM_DEFERENCE | True | — |
| P6-EDGE-004 | SAME_SOURCE | — | False | griha_pravesh_old::Muhurta Chintamani with Pramitakshara commentary::single::commentary |
| P6-EDGE-005 | SAME_SOURCE | — | False | simantonnayana::Viramitrodaya, Samskara Prakasha (Mitra Mishra)::single::root |
| P6-EDGE-006 | SAME_SOURCE | CROSS_ACTIVITY_SCOPE_CONFIRMATION | True | griha_pravesh_new::Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)::single::root |
| P7-EDGE-001 | SAME_SOURCE | RESTRICT | False | vivah::Muhurta Martanda (Narayana)::single::commentary |
| P7-EDGE-002 | SAME_SOURCE | — | False | griha_pravesh_new::Muhurta Chintamani with Pramitakshara commentary::single::commentary |
| P7-EDGE-003 | SAME_SOURCE | ENCODED_IN_APPLICABILITY | True | simantonnayana::Chaturvarga Chintamani (Hemadri), Kalanirnaya portion::single::root |
| EX-RAMAN-SHORT-TRAVEL-PANCHAKA | SAME_SOURCE | CANCEL | True | travel::Muhurtha (B.V.Raman)::single::root |

### 3.5 Variants

```text
FUNCTION variant_dimensions(profile, config)
  FOR group IN profile.variant_group_ids:
    IF group.record_alternatives: dimension over the record's stated alternatives (ALL or selected)
    ELSE IF group.scope == CROSS_SOURCE: IF a selection exists: disable members of other options; never expand inside the profile
    ELSE (IN_SOURCE): options with in-profile members; ALL_UNRESOLVED and ≥2 → expand; selection → that option only
  combinations := cartesian product; each evaluated by evaluate_combination
  IF statuses differ: profile VARIANT / VARIANT_OUTCOMES_DIFFER
```

Default for all 93 groups: ALL_UNRESOLVED. Joint option EDGE:P7-EDGE-001 in P7-C09 enables all members with the in-source edge applied.

### 3.6 Profile certification, activity aggregation and candidate comparison

- Certificate: COMPLETE iff ≥1 gating condition, every gating condition EXECUTABLE, and every same-source edge targeting the profile executable; otherwise PARTIAL (some executable), UNRESOLVED (none executable), NO_GATING_CONDITION or NO_RESOLVING_EVIDENCE.
- compare_candidates(activity, candidates): evaluates each candidate; eligible = {ALLOWED, QUALIFIED, CANCELLED}; rank ALLOWED < QUALIFIED < CANCELLED; ties keep the lowest index and are reported; empty list → NONE / NO_CANDIDATES; no eligible → NONE / NO_ELIGIBLE_CANDIDATE with every rejected candidate and reason.
- factor_status(activity, factor): STATED | NOT_STATED_IN_TEXTS | modern_factor_out_of_scope | TEXT_TIED_RETAINED | UNKNOWN (UNREGISTERED_FACTOR).
- record_status(id): NOT_ACTIVE (EXCLUDED_BY_RULE_ARCHITECT | SOURCE_BUNDLE_PROVENANCE) or role/execution/blocker; resolve_griha_subtype(term).

## 4. Exhaustive architecture decision paths

Every terminal path has a unique (status, reason) pair; each is reached by at least one fixture.

| # | status | reason |
|---|---|---|
| T01 | INVALID_INPUT | INVALID_FACTS |
| T02 | INVALID_INPUT | INVALID_CONFIG |
| T03 | INVALID_INPUT | UNKNOWN_ACTIVITY |
| T04 | INVALID_INPUT | UNKNOWN_RECORD |
| T05 | INVALID_INPUT | UNKNOWN_SUBTYPE |
| T06 | NOT_STATED | NO_APPLICABLE_RULE |
| T07 | FORBIDDEN | FORBID_MATCHED |
| T08 | FORBIDDEN | REQUIREMENT_UNMET |
| T09 | UNKNOWN | MISSING_FACT |
| T10 | QUALIFIED | QUALIFIED_MATCHED |
| T11 | ALLOWED | ALLOW_OR_REQUIREMENT_SATISFIED |
| T12 | CANCELLED | PROHIBITION_CANCELLED_IN_SOURCE |
| T13 | NOT_STATED | ALL_APPLICABLE_RULES_SILENT |
| T14 | VARIANT | VARIANT_OUTCOMES_DIFFER |
| T15 | VARIANT | COUNTING_ORIGIN_NOT_STATED |
| T16 | UNKNOWN | PROFILE_NOT_CERTIFIED |
| T17 | FORBIDDEN | FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE |
| T18 | NOT_STATED | PROFILE_HAS_NO_GATING_CONDITION |
| T19 | NOT_STATED | PROFILE_EXCLUDED_BY_FLAG |
| T20 | NOT_STATED | PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED |
| T21 | NOT_STATED | PROFILE_EVIDENCE_ADJACENT_VERSE_SWITCHED_OFF |
| T22 | UNKNOWN | ACTIVITY_NO_CERTIFIED_PROFILE |
| T23 | NOT_STATED | ACTIVITY_VOTING_PROFILES_SILENT |
| T24 | UNKNOWN | ACTIVITY_MISSING_FACT_IN_VOTING_PROFILE |
| T25 | VARIANT | ACTIVITY_PROFILES_DISAGREE |
| T26 | FORBIDDEN | ACTIVITY_VOTING_PROFILES_AGREE |
| T27 | NONE | NO_CANDIDATES |
| T28 | NONE | NO_ELIGIBLE_CANDIDATE |
| T29 | SELECTED | BEST_ELIGIBLE_CANDIDATE |
| T30 | STATED | FACTOR_STATED_IN_SOURCE |
| T31 | NOT_STATED_IN_TEXTS | FACTOR_SILENT_IN_TEXTS |
| T32 | modern_factor_out_of_scope | MODERN_FACTOR_NOT_TEXT_TIED |
| T33 | TEXT_TIED_RETAINED | MODERN_FACTOR_TEXT_TIED_RETAIN |
| T34 | UNKNOWN | UNREGISTERED_FACTOR |
| T35 | NOT_ACTIVE | EXCLUDED_BY_RULE_ARCHITECT |
| T36 | NOT_ACTIVE | SOURCE_BUNDLE_PROVENANCE |
| T37 | RESOLVED | SUBTYPE_ACTIVITY_FILE |
| T38 | RESOLVED | SUBTYPE_SHARES_ACTIVITY_FILE_NAMING_VARIANT |
| — | NOT_STATED | ACTIVITY_NO_GATING_TEXT (reachable after PASS7B:  have no deciding gating record) |
| — | INVALID_INPUT | VARIANT_COMBINATION_LIMIT (unreachable: max 4 ≤ 4096; checked) |

## 5. Exact 15 criteria audit

See CRITERIA_AUDIT.md / criteria_audit.json (all 15 listed verbatim with evidence).

## 6. Hand traces (all are fixtures in validate.py)

- A. Chhathi, Brahmavaivarta, neonatal stage, day 6 → CHHATHI-001 REQUIREMENT_MET, 002/003 NOT_APPLICABLE → ALLOWED. Day 7 → FORBIDDEN/REQUIREMENT_UNMET. Day 0 → INVALID_INPUT.
- B. Chhathi, Baudhayaniya paddhati, day 6 = custom day 6, father, first yama only → ALLOWED (P7A-ALT-CHHATHI-BKS-WINDOW dropped in PASS4B; CHHATHI-006/-010 are PASS7B pair-support unresolved, not deciding; their precedence NOT_STATED).
- C. Travel, Muhurta Ganapati 1885, east on Monday → TRAVEL-020 FORBID_MATCHED → FORBIDDEN (uncertified profile, sound prohibition). With travel.is_necessary + remedy.weekday_food_taken → P4-EDGE-023 CANCELLED; profile uncertified → UNKNOWN/PROFILE_NOT_CERTIFIED. Raman's short-journey exemption never reaches this profile.
- D. Travel, Raman: panchaka remainder 6 → FORBIDDEN; ordinary short journey + favourable tara → CANCELLED (EX-RAMAN edge); flag off → FORBIDDEN.
- E. Vivah, Muhurta Martanda commentary: death after vagdana with shanti/cow/redone → P7-C09 ALL_UNRESOLVED; joint option EDGE:P7-EDGE-001 → guard = VIVAH-187 conjunction with मासमंतरात् NOT_STATED → VIVAH-186 MISSING_FACT (cancellation unknown) → profile UNKNOWN (uncertified); any conjunct FALSE → VIVAH-186 stands; select VIVAH-186 → FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE.
- F. Griha pravesh new, Raman: movable lagna + Taurus navamsha → P4C01 CANCELLED by P4-EDGE-007; profile PARTIAL (GRIHA_PRAVESH_NEW-007-C04..C07 not formalized) → UNKNOWN.
- G. Vivah, Bharadvaja: dakshinayana → VIVAH-107 REQUIRE unmet vs VIVAH-108 ALLOW (attributed alternative, no winner) → VARIANT.
- H. Simanta, Vasishtha: first pregnancy, pumsavana done, month 6, natal star → QUALIFIED.

## 7. EXTRACT GAPS / source-work next steps

- 938 gating records NOT_FORMALIZED, 116 NON_EXECUTABLE, 34 PARTIAL (see PRIORITY_BLOCKERS.*).
- 34 same-source edges not executable (guard/winner/target not formalized).
- Class-term definitions (rikta, dhruva, male stars, benefics, movable lagna) missing from the stating sources; tables not extracted; cross-references unresolved; ritu–month mapping not stated.
- Independent primary verification: 0 in this run.
