# Muhurta activity architecture — rev4 architecture on frozen REV7 EXTRACT corpus (schema 4.0.0)

## 0. Subject / mode / shape / format / assumptions

- Subject: the rule specificationure for 59 muhurta activities from the frozen rev7 corpus `frozen_rev7/rules.json`.
- Mode: EXTRACT. Lossless: every raw record is copied verbatim into `normalized_corpus.json` (`raw`), with tiers T0–T4 and a ledger.
- Frozen input: `frozen_rev7/FROZEN_MANIFEST.json` sha256 `0a56eb3e827d7680ae9b61a2c2594bfbe4bdb87f8c76007459131fbb9643360e`, frozen_at 2026-11-12T09:59:53.473007 IST, reported revision UNREPORTED (not independently verified). 1997 frozen files; drift check passes in validate.py.
- Verification: all source claims are the corpus's own (source_status_claim). Independent primary-source verification done in this run: **0**.
- Arithmetic: integers within ±9007199254740991; exact quantities as {"numerator","denominator"} decimal strings; floats rejected; no eval — closed predicate AST (MEMBER, CONTAINS, EQ_FIELDS, GE, GT, ALL, ANY, NOT), three-state logic.
- Shape: record → profile (activity × work × edition family × layer) → activity. Precedence only within the stating source.

### 0.1 Owner decisions (relayed by J, 2026-11-12) and file verification

| # | Decision (relayed by J) | Implementation / file verification |
|---|---|---|
| 1 | Exclude records with rule_specification_exclusion=true; keep them as provenance and count them. | 8 records excluded (SAGAI_VAGDANA-021, VIVAH-152, SIMANTONNAYANA-077, GRIHA_PRAVESH_NEW-063, GRIHA_PRAVESH_OLD-010, VEHICLE_PURCHASE-003, VEHICLE_PURCHASE-003-P3C01, CONTRACTS-002); VEHICLE_PURCHASE-003 is also a source bundle (overlap 1). Ledger PROVENANCE_SPEC_EXCLUDED; never evaluated; config may not disable/enable them. |
| 2 | Modern factors are computed only with text_tied_to_activity_retain; otherwise modern_factor_out_of_scope, distinct from NOT_STATED and unknown. | 12 retain-tagged records in files (11 active; DEBT_REPAYMENT-002 is a bundle). Retained records stay GATING; only VIVAH-007 (abhijit) is executable — the others lack an in-text definition and are NON_EXECUTABLE. Non-retained modern-factor records get role MODERN_FACTOR_OUT_OF_SCOPE; coverage status modern_factor_out_of_scope. |
| 3 | The 9 hora-filed records become time_of_day; in VIVAH-076/129 hora = D2 varga; SAMAVARTANA-003 and -003-P3C01 stay ambiguous. | 12 records are filed factor=hora: the 9 reinterpreted (GARBHADHANA-002-P3C03, GARBHADHANA-004-P3C05, NAMKARANA-002-P3C10, UPANAYANA-002-P3C03, UPANAYANA-003-P3C03, TRAVEL-005-P3C01/02/03, ROYAL_CORONATION-001-P3C07) + SAMAVARTANA-003 (bundle) + SAMAVARTANA-003-P3C01 (AMBIGUOUS_TERM, non-executable) + CONTRACTS-002 (excluded). VIVAH-076 is filed lagna and VIVAH-129 apavada (not hora); both tagged D2_VARGA_DIVISION_NOT_PLANETARY_HORA, NOT_FORMALIZED. |
| 4 | Use source_activity_pair_support; general, cross-reference and narrative records never resolve an activity condition. | After REV4B/REV7B: 215 active NON_RESOLVING_EVIDENCE; 699 formerly untagged active records: 116 tagged by REV7B (applied via pair_support_tags.json), 583 REV7B-unresolved → NOT_DECIDING (latent gating 19) — see 0.2b and discrepancies. |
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
5. Exclusions: 8 records carry rule_specification_exclusion=true; VEHICLE_PURCHASE-003 is both bundle and excluded, so provenance-only total is 133 (125 bundles-only + 7 excluded-only + 1 both).
6. Modern web/documentary records without an exclusion flag remain active (e.g. Drik VIVAH-014, CHHATHI_SHASHTHI_PUJA-007, GRIHA_PRAVESH_NEW-008-P3C01..03, TRAVEL-010, VEHICLE_PURCHASE-001/002/004 children; Saam TV SIMANTONNAYANA-034; Gujarati Vishwakosh CHHATHI-017). Added optional flag include_modern_and_documentary_profiles (default true) instead of excluding them.
7. REV4B: 699 active records had no source_activity_pair_support tag in frozen rev7. J decision 4 (relayed by J) makes them non-deciding until tagged. REV7B (consumed per parent steering message after it landed mid-run) decided 116 (direct_activity 103, narrative_attestation_not_rule 5, general_entry_rule_entry_type_not_specified 5, contextual_activity 3) and left 583 unresolved (no_quote_on_record 494, quote_does_not_decide 89); 116+583=699 verified. The decided values are itemized only in the post-REV7B research rules.json (fields source_activity_pair_support/_basis/_revision); rev7b_answers.json itemizes only the 583 unresolved and gives the 116 as counts — values taken from rules.json and cross-checked against those counts (exact match).
8. REV7B answers.2c vs steering text: the steering message says drop the praudha reading; VIVAH-188 itself contains प्रौढायां कन्यकायां and REV7B says the allowance applies to the grown girl. The P7-EDGE-001 guard now follows the steering (all VIVAH-187 conjuncts, no praudha/parent conjunct); whether प्रौढायां stays as scope is listed as judgment call note 8.
9. REV7B answers.2c: P7-EDGE-001 as encoded in frozen precedence_rev7.json has winner VIVAH-188 only; VIVAH-187 is not a winner/guard term. The runtime guard is now the VIVAH-187 conjunction (guard_source_record VIVAH-187); the raw edge object is kept verbatim.
10. Modern switch (J decision 5): the corpus types Muhurtha (B.V.Raman) as text_type modern_compilation (140 records), so the default-FALSE switch excludes Raman as well as Drik, Saam TV, Gujarati Vishwakosh and Shri BhumaNiketan. J named only Drik/Saam TV/Vishwakosh; files followed (note 10). After REV7B most Raman records are pair-support unresolved anyway.
11. CHHATHI_SHASHTHI_PUJA-021: REV7B answers.2a quotes the full line ending पूर्वरात्रे, which the record quote omits; पूर्वरात्रे is already its own same-source record CHHATHI_SHASHTHI_PUJA-022 (REQUIRE purvaratra segment, extent NOT_STATED).
12. REV7_REPORT states full_activity_certificates 0; that is the old whole-activity rule. Under the per-source rule there are 39 COMPLETE profiles (after REV4B/REV7B), while  still 0 activities have every gating profile complete.
13. Legacy edge EX-RAMAN-NEWENTRY-NAVAMSHA retired: rev4 split GRIHA_PRAVESH_NEW-007-C03 and P4-EDGE-007 now carries that exception (flag apply_newentry_navamsha_exception).
14. GRIHA_PRAVESH_NEW-030/031/032 carried rev3 models, but their text says the entry type is unspecified; overridden to SUBTYPE_UNBOUND_EVIDENCE (not applied to apurva).
15. TRAVEL-008 has source status W; its rev3 model is kept as PARTIAL (not certifying).
16. P7-EDGE-001 names winner VIVAH-188 (a commentator scope note) and target VIVAH-186; REV4B runtime guard = VIVAH-187 conjunction (runtime.guard_source_record), exception_record removed.
17. Frozen manifest timestamps are 2026-11-12 IST and revision is UNREPORTED; revision not independently verified.

### 0.2b REV4B decisions (relayed by J) and REV7B application

| # | Decision | Implementation |
|---|---|---|
| J-(4) | Untagged records are not activity-deciding until tagged (relayed by J). | role NOT_DECIDING:* keeps the latent model; tags land through `pair_support_tags.json` + `build_scripts/pair_tags.py` (validated: record exists, untagged in frozen corpus, value in frozen vocabulary, evidence present). REV7B: 116 tags applied, 583 listed as unresolved → NOT_STATED evidence, never deciding. Profiles left with only such records get certificate NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED → NOT_STATED / PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED. |
| J-(5) | include_modern_and_documentary_profiles default FALSE (relayed by J). | config.json default false; switch retained; activity voting excludes those profiles by default; counts reported both ways. |
| J-(3) | dvandva/jirna stay under griha_pravesh_old, separable via P7-C01 options (relayed by J). | unchanged; P7-C01 options kept. |
| REV7B 2a | CHHATHI-021 is not a required day; two options. | P7A-ALT-CHHATHI-021 (FIVE_AND_SIX / SIX_ONLY); पूर्वरात्रे in CHHATHI-022, extent NOT_STATED. |
| REV7B 2b | No quote joins CHHATHI-006/-010. | P7A-ALT-CHHATHI-BKS-WINDOW dropped; both retained; precedence NOT_STATED; both REV7B-unresolved (not deciding). |
| REV7B 2c | P7-EDGE-001 guard as text. | guard = VIVAH-187 conjunction (death after vagdana, मासमंतरात् NOT_STATED, shanti, cow, vagdana redone); never TRUE; edge applied three-state, not certifiable. |
| REV7B 3 | CHHATHI-003 monthly Shukla shashthi festival, narrative. | tag narrative_attestation_not_rule → NON_RESOLVING_EVIDENCE. |

### 0.2c REV4B formalization judgment calls for J to confirm

- **note 1**: A bare list of values with no polarity word (e.g. "Vara-varana: dhruva stars, ...", "Rohini, the Uttaras, Mula ...") is read as ALLOW (permission when matched, silent otherwise), never REQUIRE. Positive evaluative words (auspicious/praised/recommended/prescribed) also -> ALLOW. Only explicit "only" -> REQUIRE.
- **note 10**: CONFIRMED by J (relayed by J, REV4C): Muhurtha (B.V. Raman) is a modern compilation, excluded by default behind include_modern_and_documentary_profiles.
- **note 11**: NEW (REV4C, for J): tithi classes nanda/bhadra/jaya/rikta/purna are cyclic over paksha ordinals 1..15 (nanda {1,6,11}, rikta {4,9,14} ...). Stated explicitly in NP 1.56.136 (त्रिरावृत्त्या क्रमात्); other witnesses list first-cycle names or the full ordinals.
- **note 12**: NEW (REV4C, for J): decoding of deity/abbreviated nakshatra names in definition quotes (e.g. मित्र=Anuradha, अज/अजपाद=Purva Bhadrapada, अहिर्बुध्न्य=Uttara Bhadrapada, हरि=Shravana) and of OCR-garbled tokens in the frozen scans; each decoding is listed per definition in definitions.json (members + quote).
- **note 13**: NEW (REV4C, for J): Abhijit in the MC kshipra list (MC 2.2-8) is carried as a NOT_STATED member (no span defined), so MC kshipra predicates are PARTIAL (DEFINITION_MEMBER_NOT_STATED); other kshipra definitions omit Abhijit → recorded conflict.
- **note 14**: NEW (REV4C, for J): Narada Samhita 6.33-34 class labels (chara/mridu/ugra) aligned to their star lists using the NP 1.56 structure and the clean parallel witness in the Vasishtha volume; NP chara/ugra stay READING_UNCERTAIN (not used).
- **note 15**: NEW (REV4C/REV7C step, for J): after REV7C tagged CHHATHI_SHASHTHI_PUJA-006 (first yama of night) and -010 (pradosha, Samskararatnamala quoted in BKS) direct_activity, both REQUIREs of the BKS profile apply conjunctively (the declared time must lie in both named segments). REV7B answers.2b says no quote joins them; reading them as alternatives would need a stated "or". Before REV7C first-yama-only was ALLOWED; now FORBIDDEN (REQUIREMENT_UNMET).
- **note 2**: "three Uttaras"/"the Uttaras" and "three Purvas"/"Purvas" are read literally as the three Uttara/Purva nakshatras (as in the rev7 hand models SAGAI-006..008, VIVAH-100); this upgrades rev3 PARTIAL models GRIHA_PRAVESH_NEW-016 and GRIHA_PRAVESH_OLD-006 that left them unexpanded.
- **note 3**: Applicability stage for new models whose text does not name a stage: inherit the single stage already used by every existing model of the same profile (or the activity stage named by the text, e.g. "new house"); otherwise no stage restriction.
- **note 4**: Muhurta Chintamani star classes (dhruva, mridu, chara, ugra, mishra, tikshna) are expanded only for Muhurta Chintamani ROOT records, from the frozen same-source binding star_class_bindings_rev4.json (MC 2.2-8). "kshipra" is not used by the formalizer (binding includes Abhijit, which is not a 27-nakshatra name in nakshatra.name). REV4C: kept for MC root as same_text; class terms in other works now resolve only through build_scripts/definitions.py under J's REV4C instruction (a) (same text first, then cited cross_source classical definition; modern never defines).
- **note 5**: Leading authority attributions "X:", "X (quoted):", "Quoted X:" are stripped and the clause is attributed to the record source profile (as rev3 did); any other prefix (stage/purpose such as "Enemy peace treaty:", "For that royal-service stage:") blocks auto-formalization.
- **note 6**: Auto-formalized negative lists use FORBID; the record must contain no hedge/qualifier tokens (reading, Interp., ?, unless, except, middling, translation, time-of-day words, etc.) anywhere in its interpretation.
- **note 7**: REJECTED by J (relayed by J, REV4C): the extent of पूर्वरात्रे is grammatically open. Reverted to NOT_STATED; modelled only as within-source variant P4C-ALT-CHHATHI-022-SCOPE with two readings (i) GOVERNS_SIX_ONLY_OPTION, (ii) GOVERNS_BOTH_OPTIONS; no default reading (ALL_UNRESOLVED).
- **note 8**: CONFIRMED by J (relayed by J, REV4C): praudha is a scope condition on the P7-EDGE-001 / VIVAH-188 allowance because VIVAH-188 states प्रौढायां कन्यकायां; no "only". Guard = VIVAH-187 conjunction AND girl.is_praudha=TRUE; FALSE → allowance does not apply; missing → MISSING_FACT.
- **note 9**: Attributed month opinions quoted side by side in one nibandha without an alternative marker or winner (SIMANTONNAYANA-109/110/111) are encoded as ALLOW, not REQUIRE.
- **note 10**: see M4B.JUDGMENT_CALLS (confirmed in REV4C).

### 0.2d REV4C: J's answers (relayed by J, 2026-11-12 10:59 IST) and the definition registry

| # | Status (relayed by J) | Implementation |
|---|---|---|
| note 1 | KEPT (relayed by J) | A bare list of values with no polarity word (e.g. "Vara-varana: dhruva stars, ...", "Rohini, the Uttaras, Mula ...") is read as ALLOW (permission when matched, silent otherwise), never REQUIRE. Positive evaluative words (auspicious/praised/recommended/prescribed) also -> ALLOW. Only explicit "only" -> REQUIRE. |
| note 2 | KEPT (relayed by J) | "three Uttaras"/"the Uttaras" and "three Purvas"/"Purvas" are read literally as the three Uttara/Purva nakshatras (as in the rev7 hand models SAGAI-006..008, VIVAH-100); this upgrades rev3 PARTIAL models GRIHA_PRAVESH_NEW-016 and GRIHA_PRAVESH_OLD-006 that left them unexpanded. |
| note 3 | KEPT (relayed by J) | Applicability stage for new models whose text does not name a stage: inherit the single stage already used by every existing model of the same profile (or the activity stage named by the text, e.g. "new house"); otherwise no stage restriction. |
| note 4 | KEPT (relayed by J) | Muhurta Chintamani star classes (dhruva, mridu, chara, ugra, mishra, tikshna) are expanded only for Muhurta Chintamani ROOT records, from the frozen same-source binding star_class_bindings_rev4.json (MC 2.2-8). "kshipra" is not used by the formalizer (binding includes Abhijit, which is not a 27-nakshatra name in nakshatra.name). REV4C: kept for MC root as same_text; class terms in other works no |
| note 5 | KEPT (relayed by J); REV4C bug fix: strip regex now accepts "X (quoted):" | Leading authority attributions "X:", "X (quoted):", "Quoted X:" are stripped and the clause is attributed to the record source profile (as rev3 did); any other prefix (stage/purpose such as "Enemy peace treaty:", "For that royal-service stage:") blocks auto-formalization. |
| note 6 | KEPT (relayed by J) | Auto-formalized negative lists use FORBID; the record must contain no hedge/qualifier tokens (reading, Interp., ?, unless, except, middling, translation, time-of-day words, etc.) anywhere in its interpretation. |
| note 7 | REJECTED (relayed by J) → reverted | REJECTED by J (relayed by J, REV4C): the extent of पूर्वरात्रे is grammatically open. Reverted to NOT_STATED; modelled only as within-source variant P4C-ALT-CHHATHI-022-SCOPE with two readings (i) GOVERNS_SIX_ONLY_OPTION, (ii) GOVERNS_BOTH_OPTIONS; no default reading (ALL_UNRESOLVED). |
| note 8 | CONFIRMED (relayed by J) | CONFIRMED by J (relayed by J, REV4C): praudha is a scope condition on the P7-EDGE-001 / VIVAH-188 allowance because VIVAH-188 states प्रौढायां कन्यकायां; no "only". Guard = VIVAH-187 conjunction AND girl.is_praudha=TRUE; FALSE → allowance does not apply; missing → MISSING_FACT. |
| note 9 | KEPT (relayed by J) | Attributed month opinions quoted side by side in one nibandha without an alternative marker or winner (SIMANTONNAYANA-109/110/111) are encoded as ALLOW, not REQUIRE. |
| note 10 | CONFIRMED (relayed by J) | CONFIRMED by J (relayed by J, REV4C): Muhurtha (B.V. Raman) is a modern compilation, excluded by default behind include_modern_and_documentary_profiles. |
| note 11 | OPEN for J | NEW (REV4C, for J): tithi classes nanda/bhadra/jaya/rikta/purna are cyclic over paksha ordinals 1..15 (nanda {1,6,11}, rikta {4,9,14} ...). Stated explicitly in NP 1.56.136 (त्रिरावृत्त्या क्रमात्); other witnesses list first-cycle names or the full ordinals. |
| note 12 | OPEN for J | NEW (REV4C, for J): decoding of deity/abbreviated nakshatra names in definition quotes (e.g. मित्र=Anuradha, अज/अजपाद=Purva Bhadrapada, अहिर्बुध्न्य=Uttara Bhadrapada, हरि=Shravana) and of OCR-garbled tokens in the frozen scans; each decoding is listed per definition in definitions.json (members + quote). |
| note 13 | OPEN for J | NEW (REV4C, for J): Abhijit in the MC kshipra list (MC 2.2-8) is carried as a NOT_STATED member (no span defined), so MC kshipra predicates are PARTIAL (DEFINITION_MEMBER_NOT_STATED); other kshipra definitions omit Abhijit → recorded conflict. |
| note 14 | OPEN for J | NEW (REV4C, for J): Narada Samhita 6.33-34 class labels (chara/mridu/ugra) aligned to their star lists using the NP 1.56 structure and the clean parallel witness in the Vasishtha volume; NP chara/ugra stay READING_UNCERTAIN (not used). |
| note 15 | OPEN for J | NEW (REV4C/REV7C step, for J): after REV7C tagged CHHATHI_SHASHTHI_PUJA-006 (first yama of night) and -010 (pradosha, Samskararatnamala quoted in BKS) direct_activity, both REQUIREs of the BKS profile apply conjunctively (the declared time must lie in both named segments). REV7B answers.2b says no quote joins them; reading them as alternatives would need a stated "or". Before REV7C first-yama |

**Class-term resolution policy (J's REV4C instruction (a))**: a class term in a record resolves only from a definition stated in a classical text of the frozen corpus — the record's own text (and its commentary layer) first; else, only when the record's own text states none, a cited cross_source classical definition tagged with citation and tradition. Conflicting cross_source definitions become selectable DEFINITION_VARIANT groups (no default). Modern sources never define; a record of a modern text type never gets terms resolved. A same-text definition that is illegible in the frozen scan blocks the fallback (NOT_STATED). No definition → NOT_STATED (unknown is never allow).

Registry: `definitions.json` (89 definitions: OCR_LACUNA_NAMES_ONLY_IN_MODERN_GLOSS 5, READING_UNCERTAIN 2, USABLE 82; 21 witnesses, every quote re-read from the frozen files and sha256-pinned in validate.py).

Terms left undefined:

- bhadra: ambiguous in the corpus between the tithi class and Vishti karana / Bhadrapada; not resolved
- maitra: alias of mridu in MC 2.7 but also the name of Anuradha; not used as a class token
- puṇya / punya nakshatra or day: no classical definition located in the frozen sources
- male/female nakshatra (pum-nakshatra): no classical definition located in the frozen sources
- Abhijit (as a 28th nakshatra): span not defined in any frozen classical witness; NOT_STATED member of MC kshipra
- fulla: not a class name in any frozen definition
- odd/even (tithi, year, day): not class terms; arithmetic predicates not introduced in REV4C

**REV7C (separate step)**: REV7C_REPORT.md appeared at 11:18 IST; frozen with its rules.json, precedence_rev7.json, validation.json, changes.json, CHANGELOG.md, sources/rev7c/* and rev7c_work/* in `frozen_rev7c/` (manifest sha256 `30fb954a7edbd7fef595c12db78f83f11eea152ea6193dbf65f48e7cd5cc67ca`). `build_scripts/apply_rev7c.py` transcribed 562 tags into pair_support_tags.json; 21 records stay unresolved (not deciding). Only direct_activity decides. Pre-step outputs kept in `rev4c_before_rev7c/`. REV7C's P7-EDGE-001 fix (winners VIVAH-188 + VIVAH-187; guard = grown girl + VIVAH-187 conditions; मरणेपि "even", no "only") matches the note 8 runtime guard already in place; no runtime change. REV7C's record-level notes (GRIHA_PRAVESH_NEW-002-P3C01/02 GE→direct, निन्द्यं quote, CRADLING-001-P3C01, ANNAPRASHANA-017, SIMANTONNAYANA-012, surgery polarity) are research-side and not applied; SURGERY_MEDICAL-001-P3C05 is already modelled ALLOW (note 1), consistent with REV7C note 7.

**Reference points (b)**: same text's general chapter only. Result: 0 conditions unlocked — tara/chandra bala name no person/count origin; Guru/Shukra asta spans are not stated (NP day counts in VIVAH-119 are READING_UNCERTAIN); "exclude birth star" does not say whose; VIVAH-137 states a lagna reference but needs a house-counting convention and a new input field → listed as a candidate for J, not unlocked.

**Hedged rules (c)**: unchanged (QUALIFIER_OR_HEDGE stays NOT_FORMALIZED).

### 0.3 Assumptions (all marked NOT_STATED_IN_TEXTS where a convention is needed)

- Named time segments (pradosha, first yama, purvaratra, forenoon, …) are caller-declared memberships; boundaries are not computed.
- Day/month ordinals (birth.relative_day, pregnancy.month_ordinal) are caller-declared integers; counting convention (sunrise/elapsed, month system) is not stated by the texts.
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
| rule_specification_exclusion=true | 8 (overlap with bundles 1) |
| Provenance-only total | 133 |
| Active records | 1753 |
| text_tied_to_activity_retain | 12 (11 active) |
| hora → time_of_day | 9 |
| active role GATING_CONDITION | 1363 |
| active role NON_GATING:CALENDAR_RECORDING_NOT_SELECTION | 1 |
| active role NON_GATING:CANCELLATION_WITHOUT_IN_PROFILE_TARGET | 3 |
| active role NON_GATING:DEFINITION | 9 |
| active role NON_GATING:NOTE_NEGATIVE_FINDING | 1 |
| active role NON_GATING:REMEDY_NOT_PERMISSION | 2 |
| active role NON_GATING:RITUAL_INSTRUCTION | 131 |
| active role NON_GATING:SCOPE_NOTE | 6 |
| active role NON_RESOLVING_EVIDENCE | 215 |
| active role NOT_DECIDING:PAIR_SUPPORT_UNRESOLVED_REV7B | 19 |
| active role SUBTYPE_UNBOUND_EVIDENCE | 3 |
| gating execution EXECUTABLE | 283 |
| gating execution NON_EXECUTABLE | 116 |
| gating execution NOT_FORMALIZED | 936 |
| gating execution PARTIAL | 28 |
| profiles COMPLETE | 39 |
| profiles NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED | 6 |
| profiles NO_GATING_CONDITION | 36 |
| profiles NO_RESOLVING_EVIDENCE | 53 |
| profiles PARTIAL | 95 |
| profiles UNRESOLVED | 210 |
| profiles total | 439 |
| precedence edges (incl. legacy EX-RAMAN) | 52; executable 16; executable cancellation/restriction 6 |
| variant groups | 85 (IN_SOURCE 21, CROSS_SOURCE 59) |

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

Retired flags: enable_modern_secondary_windows — retired: modern windows are modern_factor_out_of_scope (owner decision relayed by J, 2026-11-12); enable_inferred_durmuhurta_indices — retired: durmuhurta computed only from text-tied records; none executable in rev7; use_engineering_half_open_endpoints — retired: no default endpoints; endpoints NOT_STATED_IN_TEXTS are surfaced, never filled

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

Default for all 85 groups: ALL_UNRESOLVED. Joint option EDGE:P7-EDGE-001 in P7-C09 enables all members with the in-source edge applied.

### 3.6 Profile certification, activity aggregation and candidate comparison

- Certificate: COMPLETE iff ≥1 gating condition, every gating condition EXECUTABLE, and every same-source edge targeting the profile executable; otherwise PARTIAL (some executable), UNRESOLVED (none executable), NO_GATING_CONDITION or NO_RESOLVING_EVIDENCE.
- compare_candidates(activity, candidates): evaluates each candidate; eligible = {ALLOWED, QUALIFIED, CANCELLED}; rank ALLOWED < QUALIFIED < CANCELLED; ties keep the lowest index and are reported; empty list → NONE / NO_CANDIDATES; no eligible → NONE / NO_ELIGIBLE_CANDIDATE with every rejected candidate and reason.
- factor_status(activity, factor): STATED | NOT_STATED_IN_TEXTS | modern_factor_out_of_scope | TEXT_TIED_RETAINED | UNKNOWN (UNREGISTERED_FACTOR).
- record_status(id): NOT_ACTIVE (EXCLUDED_BY_RULE_SPECIFICATION | SOURCE_BUNDLE_PROVENANCE) or role/execution/blocker; resolve_griha_subtype(term).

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
| T15 | UNKNOWN | PROFILE_NOT_CERTIFIED |
| T16 | FORBIDDEN | FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE |
| T17 | NOT_STATED | PROFILE_HAS_NO_GATING_CONDITION |
| T18 | NOT_STATED | PROFILE_EXCLUDED_BY_FLAG |
| T19 | NOT_STATED | PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED |
| T20 | UNKNOWN | ACTIVITY_NO_CERTIFIED_PROFILE |
| T21 | NOT_STATED | ACTIVITY_VOTING_PROFILES_SILENT |
| T22 | UNKNOWN | ACTIVITY_MISSING_FACT_IN_VOTING_PROFILE |
| T23 | VARIANT | ACTIVITY_PROFILES_DISAGREE |
| T24 | FORBIDDEN | ACTIVITY_VOTING_PROFILES_AGREE |
| T25 | NONE | NO_CANDIDATES |
| T26 | NONE | NO_ELIGIBLE_CANDIDATE |
| T27 | SELECTED | BEST_ELIGIBLE_CANDIDATE |
| T28 | STATED | FACTOR_STATED_IN_SOURCE |
| T29 | NOT_STATED_IN_TEXTS | FACTOR_SILENT_IN_TEXTS |
| T30 | modern_factor_out_of_scope | MODERN_FACTOR_NOT_TEXT_TIED |
| T31 | TEXT_TIED_RETAINED | MODERN_FACTOR_TEXT_TIED_RETAIN |
| T32 | UNKNOWN | UNREGISTERED_FACTOR |
| T33 | NOT_ACTIVE | EXCLUDED_BY_RULE_SPECIFICATION |
| T34 | NOT_ACTIVE | SOURCE_BUNDLE_PROVENANCE |
| T35 | RESOLVED | SUBTYPE_ACTIVITY_FILE |
| T36 | RESOLVED | SUBTYPE_SHARES_ACTIVITY_FILE_NAMING_VARIANT |
| — | NOT_STATED | ACTIVITY_NO_GATING_TEXT (reachable after REV7B:  have no deciding gating record) |
| — | INVALID_INPUT | VARIANT_COMBINATION_LIMIT (unreachable: max 4 ≤ 4096; checked) |

## 5. Exact 15 criteria audit

See CRITERIA_AUDIT.md / criteria_audit.json (all 15 listed verbatim with evidence).

## 6. Hand traces (all are fixtures in validate.py)

- A. Chhathi, Brahmavaivarta, neonatal stage, day 6 → CHHATHI-001 REQUIREMENT_MET, 002/003 NOT_APPLICABLE → ALLOWED. Day 7 → FORBIDDEN/REQUIREMENT_UNMET. Day 0 → INVALID_INPUT.
- B. Chhathi, Baudhayaniya paddhati, day 6 = custom day 6, father, first yama only → ALLOWED (P7A-ALT-CHHATHI-BKS-WINDOW dropped in REV4B; CHHATHI-006/-010 are REV7B pair-support unresolved, not deciding; their precedence NOT_STATED).
- C. Travel, Muhurta Ganapati 1885, east on Monday → TRAVEL-020 FORBID_MATCHED → FORBIDDEN (uncertified profile, sound prohibition). With travel.is_necessary + remedy.weekday_food_taken → P4-EDGE-023 CANCELLED; profile uncertified → UNKNOWN/PROFILE_NOT_CERTIFIED. Raman's short-journey exemption never reaches this profile.
- D. Travel, Raman: panchaka remainder 6 → FORBIDDEN; ordinary short journey + favourable tara → CANCELLED (EX-RAMAN edge); flag off → FORBIDDEN.
- E. Vivah, Muhurta Martanda commentary: death after vagdana with shanti/cow/redone → P7-C09 ALL_UNRESOLVED; joint option EDGE:P7-EDGE-001 → guard = VIVAH-187 conjunction with मासमंतरात् NOT_STATED → VIVAH-186 MISSING_FACT (cancellation unknown) → profile UNKNOWN (uncertified); any conjunct FALSE → VIVAH-186 stands; select VIVAH-186 → FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE.
- F. Griha pravesh new, Raman: movable lagna + Taurus navamsha → P4C01 CANCELLED by P4-EDGE-007; profile PARTIAL (GRIHA_PRAVESH_NEW-007-C04..C07 not formalized) → UNKNOWN.
- G. Vivah, Bharadvaja: dakshinayana → VIVAH-107 REQUIRE unmet vs VIVAH-108 ALLOW (attributed alternative, no winner) → VARIANT.
- H. Simanta, Vasishtha: first pregnancy, pumsavana done, month 6, natal star → QUALIFIED.

## 7. EXTRACT GAPS / source-work next steps

- 936 gating records NOT_FORMALIZED, 116 NON_EXECUTABLE, 28 PARTIAL (see PRIORITY_BLOCKERS.*).
- 34 same-source edges not executable (guard/winner/target not formalized).
- Class-term definitions (rikta, dhruva, male stars, benefics, movable lagna) missing from the stating sources; tables not extracted; cross-references unresolved; ritu–month mapping not stated.
- Independent primary verification: 0 in this run.
