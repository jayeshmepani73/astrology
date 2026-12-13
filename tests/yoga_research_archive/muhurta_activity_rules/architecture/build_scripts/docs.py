import json,collections,hashlib,sys
sys.path.insert(0,'/workspace/research/muhurta_activity_rules/architecture/build_scripts')
from pathlib import Path
A=Path('/workspace/research/muhurta_activity_rules/architecture');F=A/'frozen_rev7'
def jl(n):return json.loads((A/n).read_text())
N=jl('normalized_corpus.json');REC={r['id']:r for r in N['records']};PROF=jl('profiles.json')['profiles'];PD={p['id']:p for p in PROF}
ED=jl('precedence.json')['edges'];VG=jl('variants.json')['groups'];GD={g['id']:g for g in VG};COV=jl('coverage.json');SPEC=jl('evaluation_spec.json');VR=jl('validation_report.json');CFG=jl('config.json')
C=N['counts'];MAN=json.loads((F/'FROZEN_MANIFEST.json').read_text());MSHA=hashlib.sha256((F/'FROZEN_MANIFEST.json').read_bytes()).hexdigest()
PR=['sagai_vagdana','simantonnayana','chhathi_shashthi_puja','griha_pravesh_new','griha_pravesh_after_travel','griha_pravesh_old','vivah','travel']
TAB={r['id']:r for r in COV['activity_table']}
def rp(n):
    if n is None:return '—'
    o=n['op']
    if o=='MEMBER':return '%s ∈ {%s}'%(n['field'],', '.join(map(str,n['values'])))
    if o=='CONTAINS':return '"%s" ∈ %s'%(n['value'],n['field'])
    if o=='GE':return '%s ≥ %d [closed]'%(n['field'],n['threshold'])
    if o=='GT':return '%s > %d (open)'%(n['field'],n['threshold'])
    if o=='EQ_FIELDS':return '%s = %s'%(n['left'],n['right'])
    if o=='NOT':return 'NOT(%s)'%rp(n['arg'])
    if o=='NOT_STATED':return 'NOT_STATED[%s: %s]'%(n['term'],n['reason'])
    if o=='CMP':return '%s %s %s/%s (exact)'%(n['field'],{'LT':'<','EQ':'=','GT':'>'}[n['rel']],n['value']['numerator'],n['value']['denominator'])
    if o=='SWITCH':return 'SWITCH[%s: ON→ %s | OFF→ %s]'%(n['flag'],rp(n['if_on']),rp(n['if_off']))
    return '(%s)'%((' AND ' if o=='ALL' else ' OR ').join(rp(a) for a in n['args']))
cert=collections.Counter(p['certificate'] for p in PROF)
complete=[p['id'] for p in PROF if p['certificate']=='COMPLETE']
cancel=VR['edges']['cancellation_edges_executable']
exec_edges=[e['id'] for e in ED if e['executable']]
J=[('1','Exclude records with rule_specification_exclusion=true; keep them as provenance and count them.','8 records excluded (SAGAI_VAGDANA-021, VIVAH-152, SIMANTONNAYANA-077, GRIHA_PRAVESH_NEW-063, GRIHA_PRAVESH_OLD-010, VEHICLE_PURCHASE-003, VEHICLE_PURCHASE-003-P3C01, CONTRACTS-002); VEHICLE_PURCHASE-003 is also a source bundle (overlap 1). Ledger PROVENANCE_SPEC_EXCLUDED; never evaluated; config may not disable/enable them.'),
 ('2','Modern factors are computed only with text_tied_to_activity_retain; otherwise modern_factor_out_of_scope, distinct from NOT_STATED and unknown.','12 retain-tagged records in files (11 active; DEBT_REPAYMENT-002 is a bundle). Retained records stay GATING; only VIVAH-007 (abhijit) is executable — the others lack an in-text definition and are NON_EXECUTABLE. Non-retained modern-factor records get role MODERN_FACTOR_OUT_OF_SCOPE; coverage status modern_factor_out_of_scope.'),
 ('3','The 9 hora-filed records become time_of_day; in VIVAH-076/129 hora = D2 varga; SAMAVARTANA-003 and -003-P3C01 stay ambiguous.','12 records are filed factor=hora: the 9 reinterpreted (GARBHADHANA-002-P3C03, GARBHADHANA-004-P3C05, NAMKARANA-002-P3C10, UPANAYANA-002-P3C03, UPANAYANA-003-P3C03, TRAVEL-005-P3C01/02/03, ROYAL_CORONATION-001-P3C07) + SAMAVARTANA-003 (bundle) + SAMAVARTANA-003-P3C01 (AMBIGUOUS_TERM, non-executable) + CONTRACTS-002 (excluded). VIVAH-076 is filed lagna and VIVAH-129 apavada (not hora); both tagged D2_VARGA_DIVISION_NOT_PLANETARY_HORA, NOT_FORMALIZED.'),
 ('4','Use source_activity_pair_support; general, cross-reference and narrative records never resolve an activity condition.','After REV4B/REV7B: %d active NON_RESOLVING_EVIDENCE; 699 formerly untagged active records: 116 tagged by REV7B (applied via pair_support_tags.json), 583 REV7B-unresolved → NOT_DECIDING (latent gating %d) — see 0.2b and discrepancies.'%(sum(1 for r in REC.values() if r['active'] and r['role']=='NON_RESOLVING_EVIDENCE'),sum(1 for r in REC.values() if r['role'].startswith('NOT_DECIDING')))),
 ('5','Keep DNI flags on SAGAI_VAGDANA-041 and SIMANTONNAYANA-092; use SIMANTONNAYANA-151.','Exactly these two records carry do_not_implement; both NON_EXECUTABLE/DO_NOT_IMPLEMENT and never evaluated. SIMANTONNAYANA-151 (Hemadri quoting Vishnu: 6th or 8th month) is EXECUTABLE.'),
 ('6','Griha pravesh apurva, sapurva, dvandva and jirna stay separate; P7-C01 becomes selectable variants.','Files hold 3 activities (griha_pravesh_new = apurva, griha_pravesh_after_travel = sapurva, griha_pravesh_old = old house incl. dvandva/jirna/dvyatmaka terms). They are never merged; dvandva vs jirna separation inside griha_pravesh_old is available only via the P7-C01 options (record/source-term level).'),
 ('7','All P6-C01..09 and P7-C01..10 kept verbatim as selectable variants; precedence only within the stating source; no cross-source precedence.','19 groups carried with verbatim title/note/record list (validator check variant_verbatim:*). Edges apply only SAME_SOURCE (work+edition+layer); P4-EDGE-013 (cross-source) and P4-EDGE-006 (cross-edition) are recorded but never applied.'),
 ('8','Where texts are silent, emit explicit NOT_STATED_IN_TEXTS.','coverage.json gives every activity×factor a status; evaluator returns NOT_STATED (NO_APPLICABLE_RULE / ALL_APPLICABLE_RULES_SILENT) and factor_status NOT_STATED_IN_TEXTS.'),
 ('9','Chhathi: verify there are no panchang conditions; keep its ritual records.','Neonatal chhathi has no panchang condition in any source. The only panchang-based chhathi record is CHHATHI_SHASHTHI_PUJA-003 (Brahmavaivarta monthly Shukla-shashthi festival), kept on its own stage monthly_shashthi_not_neonatal. Ritual records kept as NON_GATING:RITUAL_INSTRUCTION.'),
 ('10','Completeness rule: a profile classifier is complete when every text-stated condition for that activity in that source is executable.','Implemented as the profile certificate (COMPLETE iff ≥1 gating condition, all executable, and all same-source edges targeting it executable).')]
DISC=[
 'Retain-tagged records: files have 12 text_tied_to_activity_retain records (11 active + bundle DEBT_REPAYMENT-002), not 10.',
 'Hora: files have 12 records filed factor=hora; 9 match the time_of_day reinterpretation; the other 3 are SAMAVARTANA-003 (bundle), SAMAVARTANA-003-P3C01 (ambiguous) and CONTRACTS-002 (excluded). VIVAH-076 and VIVAH-129 are filed as lagna and apavada, not hora.',
 'SAMAVARTANA-003 is a source bundle (provenance only); the gating ambiguity sits on its atomic child SAMAVARTANA-003-P3C01.',
 'Griha pravesh: files define 3 activities, not 4 subtypes; dvandva and jirna (and dvyatmaka) share griha_pravesh_old and are distinguishable only by the P7-C01 source-term options.',
 'Exclusions: 8 records carry rule_specification_exclusion=true; VEHICLE_PURCHASE-003 is both bundle and excluded, so provenance-only total is 133 (125 bundles-only + 7 excluded-only + 1 both).',
 'Modern web/documentary records without an exclusion flag remain active (e.g. Drik VIVAH-014, CHHATHI_SHASHTHI_PUJA-007, GRIHA_PRAVESH_NEW-008-P3C01..03, TRAVEL-010, VEHICLE_PURCHASE-001/002/004 children; Saam TV SIMANTONNAYANA-034; Gujarati Vishwakosh CHHATHI-017). Added optional flag include_modern_and_documentary_profiles (default true) instead of excluding them.',
 'REV4B: 699 active records had no source_activity_pair_support tag in frozen rev7. J decision 4 (relayed by J) makes them non-deciding until tagged. REV7B (consumed per parent steering message after it landed mid-run) decided 116 (direct_activity 103, narrative_attestation_not_rule 5, general_entry_rule_entry_type_not_specified 5, contextual_activity 3) and left 583 unresolved (no_quote_on_record 494, quote_does_not_decide 89); 116+583=699 verified. The decided values are itemized only in the post-REV7B research rules.json (fields source_activity_pair_support/_basis/_revision); rev7b_answers.json itemizes only the 583 unresolved and gives the 116 as counts — values taken from rules.json and cross-checked against those counts (exact match).',
 'REV7B answers.2c vs steering text: the steering message says drop the praudha reading; VIVAH-188 itself contains प्रौढायां कन्यकायां and REV7B says the allowance applies to the grown girl. The P7-EDGE-001 guard now follows the steering (all VIVAH-187 conjuncts, no praudha/parent conjunct); whether प्रौढायां stays as scope is listed as judgment call note 8.',
 'REV7B answers.2c: P7-EDGE-001 as encoded in frozen precedence_rev7.json has winner VIVAH-188 only; VIVAH-187 is not a winner/guard term. The runtime guard is now the VIVAH-187 conjunction (guard_source_record VIVAH-187); the raw edge object is kept verbatim.',
 'Modern switch (J decision 5): the corpus types Muhurtha (B.V.Raman) as text_type modern_compilation (140 records), so the default-FALSE switch excludes Raman as well as Drik, Saam TV, Gujarati Vishwakosh and Shri BhumaNiketan. J named only Drik/Saam TV/Vishwakosh; files followed (note 10). After REV7B most Raman records are pair-support unresolved anyway.',
 'CHHATHI_SHASHTHI_PUJA-021: REV7B answers.2a quotes the full line ending पूर्वरात्रे, which the record quote omits; पूर्वरात्रे is already its own same-source record CHHATHI_SHASHTHI_PUJA-022 (REQUIRE purvaratra segment, extent NOT_STATED).',
 'REV7_REPORT states full_activity_certificates 0; that is the old whole-activity rule. Under the per-source rule there are %d COMPLETE profiles (after REV4B/REV7B), while'%cert['COMPLETE']+'  still 0 activities have every gating profile complete.',
 'Legacy edge EX-RAMAN-NEWENTRY-NAVAMSHA retired: rev4 split GRIHA_PRAVESH_NEW-007-C03 and P4-EDGE-007 now carries that exception (flag apply_newentry_navamsha_exception).',
 'GRIHA_PRAVESH_NEW-030/031/032 carried rev3 models, but their text says the entry type is unspecified; overridden to SUBTYPE_UNBOUND_EVIDENCE (not applied to apurva).',
 'TRAVEL-008 has source status W; its rev3 model is kept as PARTIAL (not certifying).',
 'P7-EDGE-001 names winner VIVAH-188 (a commentator scope note) and target VIVAH-186; REV4B runtime guard = VIVAH-187 conjunction (runtime.guard_source_record), exception_record removed.',
 'Frozen manifest timestamps are 2026-11-12 IST and revision is UNREPORTED; revision not independently verified.']
# ---------------- SPEC.md ----------------
L=[]
L+=['# Muhurta activity architecture — rev4 architecture on frozen REV7 EXTRACT corpus (schema 4.0.0)','',
'## 0. Subject / mode / shape / format / assumptions','',
'- Subject: the rule specificationure for 59 muhurta activities from the frozen REV7D corpus `frozen_rev7d/rules.json` (sources from `frozen_rev7/` and `frozen_rev7d/sources/`).',
'- Mode: EXTRACT. Lossless: every raw record is copied verbatim into `normalized_corpus.json` (`raw`), with tiers T0–T4 and a ledger.',
'- Frozen input: `frozen_rev7/FROZEN_MANIFEST.json` sha256 `%s`, frozen_at %s IST, reported revision %s (not independently verified). %d frozen files; drift check passes in validate.py.'%(MSHA,MAN['frozen_at_ist'],MAN['reported_revision'],len(MAN['files'])),
'- Verification: all source claims are the corpus\'s own (source_status_claim). Independent primary-source verification done in this run: **0**.',
'- Arithmetic: integers within ±9007199254740991; exact quantities as {"numerator","denominator"} decimal strings; floats rejected; no eval — closed predicate AST (MEMBER, CONTAINS, EQ_FIELDS, GE, GT, CMP, ALL, ANY, NOT, NOT_STATED, SWITCH), three-state logic. SWITCH nodes are specialised from config.optional_flags before evaluation.',
'- Shape: record → profile (activity × work × edition family × layer) → activity. Precedence only within the stating source.','',
'### 0.1 Owner decisions (relayed by J, 2026-11-12) and file verification','','| # | Decision (relayed by J) | Implementation / file verification |','|---|---|---|']
L+=['| %s | %s | %s |'%x for x in J]
L+=['','### 0.2 Discrepancies between J\'s description and the files (files followed)','']+['%d. %s'%(i+1,d) for i,d in enumerate(DISC)]
import models_4b as M4B
L+=['','### 0.2b REV4B decisions (relayed by J) and REV7B application','',
'| # | Decision | Implementation |','|---|---|---|',
'| J-(4) | Untagged records are not activity-deciding until tagged (relayed by J). | role NOT_DECIDING:* keeps the latent model; tags land through `pair_support_tags.json` + `build_scripts/pair_tags.py` (validated: record exists, untagged in frozen corpus, value in frozen vocabulary, evidence present). REV7B: 116 tags applied, 583 listed as unresolved → NOT_STATED evidence, never deciding. Profiles left with only such records get certificate NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED → NOT_STATED / PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED. |',
'| J-(5) | include_modern_and_documentary_profiles default FALSE (relayed by J). | config.json default false; switch retained; activity voting excludes those profiles by default; counts reported both ways. |',
'| J-(3) | dvandva/jirna stay under griha_pravesh_old, separable via P7-C01 options (relayed by J). | unchanged; P7-C01 options kept. |',
'| REV7B 2a | CHHATHI-021 is not a required day; two options. | P7A-ALT-CHHATHI-021 (FIVE_AND_SIX / SIX_ONLY); पूर्वरात्रे in CHHATHI-022, extent NOT_STATED. |',
'| REV7B 2b | No quote joins CHHATHI-006/-010. | P7A-ALT-CHHATHI-BKS-WINDOW dropped; both retained; precedence NOT_STATED; both REV7B-unresolved (not deciding). |',
'| REV7B 2c | P7-EDGE-001 guard as text. | guard = VIVAH-187 conjunction (death after vagdana, मासमंतरात् NOT_STATED, shanti, cow, vagdana redone); never TRUE; edge applied three-state, not certifiable. |',
'| REV7B 3 | CHHATHI-003 monthly Shukla shashthi festival, narrative. | tag narrative_attestation_not_rule → NON_RESOLVING_EVIDENCE. |','',
'### 0.2c REV4B formalization judgment calls for J to confirm','']+['- **%s**: %s'%kv for kv in sorted(M4B.JUDGMENT_CALLS.items())]+['- **note 10**: see M4B.JUDGMENT_CALLS (confirmed in REV4C).']
_DEF=json.loads((A/'definitions.json').read_text(encoding='utf-8')) if (A/'definitions.json').exists() else None
L+=['','### 0.2d REV4C: J\'s answers (relayed by J, 2026-11-12 10:59 IST) and the definition registry','',
'| # | Status (relayed by J) | Implementation |','|---|---|---|']+['| %s | %s | %s |'%(k,M4B.J_STATUS[k],M4B.JUDGMENT_CALLS[k].replace('|','/')[:400]) for k in sorted(M4B.J_STATUS,key=lambda k:int(k[2:]))]
if _DEF:
    import collections as _c
    _st=_c.Counter(d['status'] for d in _DEF['definitions'])
    L+=['','**Class-term resolution policy (J\'s REV4C instruction (a))**: a class term in a record resolves only from a definition stated in a classical text of the frozen corpus — the record\'s own text (and its commentary layer) first; else, only when the record\'s own text states none, a cited cross_source classical definition tagged with citation and tradition. Conflicting cross_source definitions become selectable DEFINITION_VARIANT groups (no default). Modern sources never define; a record of a modern text type never gets terms resolved. A same-text definition that is illegible in the frozen scan blocks the fallback (NOT_STATED). No definition → NOT_STATED (unknown is never allow).',
    '','Registry: `definitions.json` (%d definitions: %s; %d witnesses, every quote re-read from the frozen files and sha256-pinned in validate.py).'%(len(_DEF['definitions']),', '.join('%s %d'%kv for kv in sorted(_st.items())),len(_DEF['witnesses'])),
    '','Terms left undefined:','']+['- %s: %s'%kv for kv in _DEF['excluded_tokens'].items()]
    _T=json.loads((A/'pair_support_tags.json').read_text())
    if 'rev7c' in _T.get('provenance',{}):
        _p=_T['provenance']['rev7c']
        L+=['','**REV7C (separate step)**: REV7C_REPORT.md appeared at 11:18 IST; frozen with its rules.json, precedence_rev7.json, validation.json, changes.json, CHANGELOG.md, sources/rev7c/* and rev7c_work/* in `frozen_rev7c/` (manifest sha256 `%s`). `build_scripts/apply_rev7c.py` transcribed %d tags into pair_support_tags.json; %d records stay unresolved (not deciding). Only direct_activity decides. Pre-step outputs kept in `rev4c_before_rev7c/`. REV7C\'s P7-EDGE-001 fix (winners VIVAH-188 + VIVAH-187; guard = grown girl + VIVAH-187 conditions; मरणेपि "even", no "only") matches the note 8 runtime guard already in place; no runtime change. REV7C\'s record-level notes (GRIHA_PRAVESH_NEW-002-P3C01/02 GE→direct, निन्द्यं quote, CRADLING-001-P3C01, ANNAPRASHANA-017, SIMANTONNAYANA-012, surgery polarity) are research-side and not applied; SURGERY_MEDICAL-001-P3C05 is already modelled ALLOW (note 1), consistent with REV7C note 7.'%(_p['frozen_manifest_sha256'],_p['moved_to_tags'],_p['still_unresolved'])]
    L+=['','**Reference points (b)**: same text\'s general chapter only. Result: 0 conditions unlocked — tara/chandra bala name no person/count origin; Guru/Shukra asta spans are not stated (NP day counts in VIVAH-119 are READING_UNCERTAIN); "exclude birth star" does not say whose; VIVAH-137 states a lagna reference but needs a house-counting convention and a new input field → listed as a candidate for J, not unlocked.',
    '','**Hedged rules (c)**: unchanged (QUALIFIER_OR_HEDGE stays NOT_FORMALIZED).']
import stats7d as ST
_S7=ST.stats(A);_B7=ST.stats(ST.BASE);_M7=json.loads((A/'frozen_rev7d'/'FROZEN_REV7D_MANIFEST.json').read_text());_M7SHA=hashlib.sha256((A/'frozen_rev7d'/'FROZEN_REV7D_MANIFEST.json').read_bytes()).hexdigest()
DISC7D=[
 'OCR count: the brief says 21 OCR-damaged readings; REV7D checked 32 items (NS 23, VMO 7, VM 1.17 1, VVS 1): 31 confirmed, 1 corrected (VM 1.17: the reading is confirmed, the J12 note calling the second चर an OCR error was wrong). REV7D notes 20 arrowed NS tokens + सुरसचिव = 21 may be the brief\'s count.',
 'The 22 REV7D-confirmed clean-text decodings are all Muhurta Chintamani tokens; only some of them are deity/ordinal/synonym tokens (the rest are plain names).',
 'Of the 18 adjacent-verse tags (tier ADJACENT_VERSE_BLOCK_TOPIC), 4 (IDOL_PRATISHTHA-002-P3C01..04) carry contextual_activity and never decide; only 14 are deciding gating records, all NOT_FORMALIZED, so the switch changes no certificate.',
 'note 15: CHHATHI_SHASHTHI_PUJA-010 is a mediated quotation (Brahmakarmasamuccaya quoting the Samskararatnamala), -006 is the Brahmakarmasamuccaya procedure itself: different sources, so they are separate profiles and never combined. The same rule split the old simantonnayana::Jyotirnibandha profile (JN quoting Narada / quoting Kaladipika) and moved CONTRACTS-020 (VVS quoting Kasyapasamhita).',
 'The VVS 14.1 root names 27 lords (no Brahma for Abhijit); its Hindi gloss and MC 2.1 / BS 97.4-5 name 28 (REV7D text_differences).',
 'The MC 2.1 typed e-text has the corrupt form "अहिर्बुÞय" (row 26); REV7D quotes it as is; the row is decoded through BS/VVS.',
 'The Vidyamadhaviya commentary says the dual sign\'s first "half" is sthira and the rest chara; 15° assumes a 30° sign (note 18). Its boundary point is NOT_STATED. (RULESPEC-1.0.1: the 30-bhaga sign is stated in the Martandavallabha and pinned; §0.2f.)',
 'P7D-N02: GRIHA_PRAVESH_AFTER_TRAVEL-002 cites MC 11.80–82 while TRAVEL-019 cites 11.80–81; both state the same exception (note 19).',
 'REV7D_REPORT says the tag file still carried the old values for the 6 changed records; pair_support_tags.json is now rebuilt from frozen_rev7d/rules.json (build_scripts/update_tags_rev7d.py) and must equal it.',
 'VIVAH-187/188 REV7D wording is consistent with the existing P7-EDGE-001 model; no change.',
 'SURGERY_MEDICAL-001-P3C05 and -005 now carry the prescribed tithi numbers (note 20); the models changed from class resolution to explicit ordinals.',
 'SIMANTONNAYANA-012 has attributed_authority without witness_relationship=mediated_quotation, so it was not split into its own profile; ANNAPRASHANA-017 and SIMANTONNAYANA-012 stay NOT_FORMALIZED (P7D-C01/C02 options only).',
 'note 12 applied to VVS: the VVS star lists come from the djvu OCR and REV7D confirmed only सुरसचिव (v.32); every other VVS token is non-deciding (the VVS star definitions unlock no record, so no record changed).']
L+=['','### 0.2e REV7D (J\'s answers relayed by J, 2026-11-13 17:49 IST; single clean rebuild)','',
'- Frozen input: `frozen_rev7d/FROZEN_REV7D_MANIFEST.json` sha256 `%s` (%d files, frozen %s IST). rules.json, precedence_rev7.json, conflicts_rev7.json, conflicts_rev7d.json, the factor matrix and the REV7D page transcriptions are read from frozen_rev7d; all other sources from frozen_rev7. Backup of the 4C+7C outputs: `../architecture_rev4c_backup_20261113/`.'%(_M7SHA,len(_M7['files']),_M7['frozen_at_ist']),
'- Independent primary verification = 0. REV7D\'s confirmations are source-claimed by the research pass (page images it read); this run re-read its transcriptions and quotes from the frozen copies only.','',
'| # | J\'s answer (relayed by J) | Implementation |','|---|---|---|',
'| note 11 | yes: cyclic repeat per NP 1.56.136 | tithi classes repeat every 5 ordinals (1..15) for every witness |',
'| note 12 | deity names decoded only via a cited corpus deity-to-nakshatra table; synonym/gloss decodings behind a switch; REV7D OCR readings are clean; unconfirmed OCR never decides; NS भरणी (Hindi gloss only) never decides; NP chara/ugra READING_UNCERTAIN | `build_scripts/decodings.py`: 6 tables (T-MC-2.1, T-BS-97.4-5, T-VVS-14.1, T-VVS-14.1-gloss, T-NS-74-gloss, T-VMO-246) re-read and sha-pinned, each REV7D quote checked as a contiguous span; every token carries decoding_kind, rows, tables, reading and `deciding`; switch include_synonym_gloss_decodings (default ON); VM and अम्बुप notes corrected (definitions.json, J12_DECODINGS_FOR_REVIEW.md) |',
'| note 13 | yes: Abhijit stays an MC kshipra member, span NOT_STATED | NOT_STATED member; MC kshipra predicates PARTIAL |',
'| note 14 | NS alignment stays: cross_source_reading with citations to the NP structure and the parallel copy, behind a switch | decoding_basis on DEF-STAR-CHARA/MRIDU/UGRA-NS; switch include_cross_source_readings (default ON) |',
'| note 15 | AND CHHATHI-006/-010 only if the same text; otherwise separate profiles, never combined | verified different (mediated quotation) → separate profiles; rule applied to every mediated quotation |',
'| adjacent-verse tags | keep deciding with tier ADJACENT_VERSE_BLOCK_TOPIC; switch include_adjacent_verse_tags default ON | 18 tagged; 14 deciding; OFF → NOT_DECIDING:ADJACENT_VERSE_TAG_SWITCHED_OFF |',
'| modern switch | stays default OFF | include_modern_and_documentary_profiles=false |','',
'REV7D items: 6 pair-tag changes applied (GRIHA_PRAVESH_AFTER_TRAVEL-002, GRIHA_PRAVESH_NEW-002-P3C01/02 → direct_activity; JATAKARMA-004-P3C01..03 unresolved → direct_activity); 18 records with REV7D value `unresolved` stay non-deciding (verified: 18, all active); P7D-N02 overlap counted once (note 19); Vidyamadhaviya dual-sign split from the same-source commentary (W-VM-1.17-comm-p7d) with the boundary 15/1 exact and the boundary point NOT_STATED (note 18); P7D-C01..C03 kept verbatim as selectable variants (P7D-C03 is a reading variant of one NOT_FORMALIZED record, inert); CRADLING-001-P3C01 counts days from birth with origin NOT_STATED.','',
'COMPLETE profiles by scenario (total; voting under that scenario\'s modern setting): '+'; '.join('%s: %d; %d'%(k,a,b) for k,(a,b) in ST.scen(_S7).items())+'.','',
'#### REV7D discrepancies (files followed)','']+['%d. %s'%(i+1,d) for i,d in enumerate(DISC7D)]+['',
'#### Judgment calls note 16..note 20 (opened in REV7D; answered by J in RULESPEC-1.0.1, see §0.2f)','']+['- **%s**: %s'%(k,M4B.JUDGMENT_CALLS[k]) for k in ('note 16','note 17','note 18','note 19','note 20')]
# ---- §0.2f: reproduced verbatim from the RULESPEC-1.0.1 release (stats7d.section_101 reads the 1.0.1 backup read-only) ----
import stats7d as ST7, models_4b as M4B2, daycount as DCN
L+=['']+ST7.section_101()
# ---- §0.2g RULESPEC-1.0.2 ----
_DCO=SPEC['day_count_origin'];_SCT=_DEF['sign_category_table'];_TI=_DEF['tithi_input'];_WJ2=_DEF['witnesses']
_S0=ST7.stats(ST7.BASE101);_S1=ST7.stats(A)
def _two(a,b):return str(a) if a==b else '%s → %s (%+d)'%(a,b,b-a) if isinstance(a,int) and isinstance(b,int) else '%s → %s'%(a,b)
L+=['','### 0.2g RULESPEC-1.0.2 (J\'s decisions relayed by J, 2026-11-13 18:41 IST and 18:50 IST)','',
'Patch to spec RULESPEC-1.0.1. The 1.0.1 architecture is backed up in `../architecture_7dfinal_1.0.1_backup_20261113/` (BACKUP_MANIFEST.json; frozen trees referenced by manifest hash, not copied). §0.2f above is reproduced verbatim as released in 1.0.1; where 1.0.2 changes it (CRADLING hold, the caller-convention list), this section governs. Independent primary verification = 0.','',
'| item | J\'s decision (relayed by J) | implementation in 1.0.2 |','|---|---|---|',
'| note 18 | confirmed as built: sign length / dual-sign half-split behind include_cross_source_definitions, default ON (18:41 IST) | J_STATUS note 18 = CONFIRMED; no data change |',
'| day-count origin | treat every day-count record the same way: search each record\'s own text for a stated origin; if stated, execute with it (cited, sha256-pinned); if stated but not clear on day 0 vs day 1, treat as not stated; otherwise evaluate under reading A (event day = day 1) and reading B (next day = day 1): same verdict → return it, different → VARIANT "counting origin not stated in text" with both outcomes and no default; never the caller\'s convention, never NON_EXECUTABLE (18:41 IST) | 17 records dual-reading (below); none states its origin; CRADLING hold lifted |',
'| sign-to-category table | build a cited chara/sthira/dvisvabhava table for the 12 rashis from the corpus only; NOT_STATED where a source is silent; conflicts as definition variants; same_text / cross_source scopes; navamsha only if a text says so; wire caller-category records where allowed; keep the dual-sign split consistent (18:50 IST) | 4 source rows, 12 witnesses pinned; GRIHA_PRAVESH_NEW-022 wired (below) |',
'| amavasya / purnima | say what the "do not silently infer Krishna ordinal15 → amavasya" note governs; cite texts equating amavasya / purnima with tithi 30 / 15; state the port input and the 1..30 mapping with citation or flag; fix the note wording (18:50 IST) | note governs formalization only; mapping with citation and flags (below); note reworded on VIVAH-011-C01 and TRAVEL-002 |','',
'#### Day-count inputs and readings','',
'- Caller inputs (type `civil_date`, "YYYY-MM-DD", proleptic Gregorian): '+', '.join('`%s`'%f for f in sorted(DCN.date_fields()))+'. A candidate date before its event date → INVALID_INPUT.INVALID_FACTS.',
'- elapsed = date(candidate.civil_date) − date(event date), whole days, exact integers (`date.toordinal`). Derived ordinals (never caller inputs; a caller-supplied value is ignored): '+'; '.join('`%s` (event %s, from `%s`)'%(k,v['event'],v['event_date_field']) for k,v in sorted(DCN.derived_fields().items()))+'.',
'- Reading A: ordinal = elapsed + 1 (the event day is day 1). Reading B: ordinal = elapsed (the next day is day 1).',
'- '+DCN.DAY_BOUNDARY,
'- custom.selected_relative_day (CHHATHI-005/-018) stays a caller integer: the day number the family custom names, in the text\'s own count; it is compared with birth.day_ordinal under each reading.',
'- Record level: equal outcomes under A and B → that outcome; different → outcome VARIANT (reason COUNTING_ORIGIN_NOT_STATED) with reading_outcomes {A, B}, default_reading null.',
'- Profile level: one reading for all records of a profile (note 21). If the certified per-reading status sets differ → VARIANT.COUNTING_ORIGIN_NOT_STATED, label "%s", origin_outcomes {A, B}, no default; otherwise the usual result. Uncertified profiles keep the existing rule (FORBIDDEN only if every combination under both readings is FORBIDDEN, else UNKNOWN.PROFILE_NOT_CERTIFIED).'%DCN.LABEL,
'- Certificates: '+_DCO['certificate_classification'],'',
'#### Per record: origin search and divergence','',
'"Event named" = the record\'s own text names the event it counts from but not whether that day is day 0 or day 1 (treated as not stated, per J). Diverging elapsed = the elapsed day counts at which reading A and reading B give different truth values for the day condition (exact; computed from the predicate and re-checked by validate.py).','',
'| record | event | origin in own text | event-naming phrase | pins (phrase sha256 / file) | readings can diverge | diverging elapsed |','|---|---|---|---|---|---|---|']
for _i in DCN.DAY_RECORDS:
    _dc=REC[_i]['model']['day_count'];_o=DCN.ORIGIN[_i]
    L.append('| %s | %s | NOT_STATED → dual reading | %s | %s | %s | %s |'%(_i,_dc['event'],_dc['event_named_in_text'] or '— (no event in the clause)',
      '; '.join('"%s" (`%s…`, %s ×%d)'%(p['phrase'],p['phrase_sha256'][:12],p['file'],p['occurrences']) for p in _dc['search']['pins']) or 'record quote only (source not in frozen corpus)',
      'yes' if _dc['readings_can_diverge'] else 'no','; '.join(('%s: %s'%(d['where'],d.get('diverging_elapsed'))) if d['op']!='EQ_FIELDS' else '%s: wherever exactly one of elapsed+1, elapsed equals %s'%(d['where'],d['other_field']) for d in _dc['divergence'])))
L+=['','Notes per record:','']+['- **%s**: %s'%(_i,DCN.ORIGIN[_i]['note']) for _i in DCN.DAY_RECORDS if DCN.ORIGIN[_i]['note']]
L+=['','Stated-origin records: none. The code path (model.day_count.evaluation = SINGLE_READING with origin_convention STATED_EVENT_DAY_IS_DAY_1 / STATED_NEXT_DAY_IS_DAY_1) is implemented and covered by synthetic fixtures (category daycount_stated_origin).','',
'#### Other records that count days (checked; not included)','','| record | reason |','|---|---|']+['| %s | %s |'%(k,v) for k,v in sorted(DCN.NOT_INCLUDED.items())]
L+=['','#### Sign-to-category table (definitions.json `sign_category_table`)','',
'| source | '+' | '.join(s[:3] for s in ['Aries','Taurus','Gemini','Cancer','Leo','Virgo','Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces'])+' |','|---|'+'---|'*12]
_ab={'chara_sign':'chara','sthira_sign':'sthira','ubhaya_sign':'dvisv.','NOT_STATED':'NOT_STATED'}
for _r in _SCT['rows']:L.append('| %s | %s |'%(_r['source'],' | '.join(_ab.get(v,'split') for v in _r['mapping'].values())))
L+=['','"split" = Muhurtadipika: first half of a dual sign sthira, second half chara (boundary degree 15/1; point 15 NOT_STATED; sign length cross_source behind include_cross_source_definitions, note 18).','',
'- '+_SCT['agreement'],'- '+_SCT['others_statement'],'- Dual-sign half-split: '+_SCT['dual_sign_half_split']+'.',
'- Navamsha: '+_SCT['navamsha']['chara_sign']['statement']+' → '+_SCT['navamsha']['chara_sign']['reading']+'. Fixed and dual navamshas: NOT_STATED (no text maps navamsha signs to those classes). Scope: same_text for the Muhurta Chintamani family; cross_source (behind include_cross_source_definitions) for other works.',
'- Scopes: each source\'s own records resolve same_text (Vidyamadhaviya, Jyotirnibandha) or same_tradition (Muhurta Chintamani root → Piyushadhara commentary); other works resolve cross_source behind include_cross_source_definitions, with the split as a definition variant (P4C-DEFVAR-*).','','Pinned quotes:','']
for _w,_x in sorted(_SCT['pins'].items()):L.append('- **%s** — %s; line %s; quote `%s`; quote sha256 `%s`; file sha256 `%s`.'%(_w,_WJ2[_w]['citation'],_x['line_start'],_x['quote_span'].replace('\n',' / ').replace('`',"'"),_x['quote_sha256'],_x['file_sha256']))
L+=['','Wiring (records that needed a caller-supplied category):','']+['- **%s** — wired: %s State now %s/%s (1.0.1: EXECUTABLE with caller categories).'%(k,v,REC[k]['execution_state'],REC[k]['blocker_code']) for k,v in sorted(_SCT['wired_records'].items())]+['- **%s** — not wired: %s'%(k,v) for k,v in sorted(_SCT['not_wired'].items())]
L+=['','Effect on records already using sign classes through the registry: MC-family records resolve "movable"/"dual" same_tradition from the Piyushadhara (no switch dependency); other works\' cross-source variant keys now read `chara_sign=JN+PD+VM` / `sthira_sign=JN+VM` / `ubhaya` (same members as before, more cited sources). Count changes are in the table below.','',
'#### Amavasya / purnima: conclusion for J','',
'- '+_TI['note_scope'],'- '+_TI['evaluator_rule'],'- Port input: '+_TI['port_may_use'],
'- Mapping: '+'; '.join('n %s → paksha %s, tithi.ordinal %s, is_purnima %s, is_amavasya %s'%(r['n'],r['paksha'],r['tithi.ordinal'],str(r['tithi.is_purnima']).lower(),str(r['tithi.is_amavasya']).lower()) for r in _TI['mapping'])+'.',
'- Basis: '+'; '.join('%s (%s): %s'%(b['witness'],b['status'],b['states']) for b in _TI['basis'])+'.']+['- '+f for f in _TI['flags']]
L+=['- Pins: '+'; '.join('%s lines %s-%s, quote sha256 `%s`'%(w,x['line_start'],x['line_end'],x['quote_sha256']) for w,x in sorted(_TI['witness_pins'].items()))+'.',
'- Corrected note (VIVAH-011-C01): "%s"'%REC['VIVAH-011-C01']['model']['limitations'][0],'']
L+=['#### Counts (RULESPEC-1.0.1 → 1.0.2)','','| quantity | value |','|---|---|']
for _k in ('records','deciding','profiles','edges','edges_exec','groups'):L.append('| %s | %s |'%(_k,_two(_S0[_k],_S1[_k])))
for _st in ('EXECUTABLE','PARTIAL','NON_EXECUTABLE','NOT_FORMALIZED'):L.append('| deciding %s | %s |'%(_st,_two(_S0['dec_states'].get(_st,0),_S1['dec_states'].get(_st,0))))
for _ce in ('COMPLETE','PARTIAL','UNRESOLVED'):L.append('| certificate %s | %s |'%(_ce,_two(_S0['certs'].get(_ce,0),_S1['certs'].get(_ce,0))))
L.append('| COMPLETE, default (modern off) | %s |'%_two(len(_S0['complete_default']),len(_S1['complete_default'])))
L+=['','Checks and fixtures: see REV4_ARCHITECTURE_CHANGELOG.md (RULESPEC-1.0.2) and TEST_REPORT.md.','',
'#### Judgment calls opened in 1.0.2 (awaiting J)','']+['- **%s** [%s]: %s'%(k,M4B2.J_STATUS[k],M4B2.JUDGMENT_CALLS[k]) for k in sorted(M4B2.NEW_102,key=lambda x:int(x[2:]))]
L+=['','- **note 18** [%s]'%M4B2.J_STATUS['note 18'],'',
'#### Box restore during this release','',
'The box was restored during the release (~18:50 IST). Every architecture file and both backups were re-verified by sha256 after the restore. The 34 Python bytecode caches listed in frozen_rev7/FROZEN_MANIFEST.json (`__pycache__/*.pyc` of frozen research scripts; derived files, not research inputs) were not restored and are not recreated (they would not be byte-identical). validate.py checks every other manifest entry strictly (`frozen_inputs_unchanged_vs_FROZEN_MANIFEST`) and reports the absent cache entries by path in `frozen_rev7_bytecode_caches_lost_in_box_restore_20261113`.']
L+=['','### 0.3 Assumptions (all marked NOT_STATED_IN_TEXTS where a convention is needed)','',
'- Named time segments (pradosha, first yama, purvaratra, forenoon, …) are caller-declared memberships; boundaries are not computed.',
'- Day counts from an event (RULESPEC-1.0.2): the caller gives civil dates (event and candidate); no text states the counting origin, so every day-count record is evaluated under reading A (event day = day 1) and reading B (next day = day 1), VARIANT with both outcomes when they differ (§0.2g). The day boundary is not stated by the texts: the caller assigns civil dates under one boundary of its choice. Month ordinals (pregnancy.month_ordinal) and month/year counts since departure stay caller-declared integers; their counting convention (month system) is not stated by the texts.',
'- Natal-star, circumstance and performer facts are caller-declared booleans/enums.',
'- Class terms (rikta, dhruva, kshipra, parva, movable/fixed/male lagna…) are executable only through `definitions.json` (§0.2d): same text first, else tagged cross_source classical definition, conflicts as variants; benefics, puṇya and other undefined terms stay NOT_STATED; "Purvas"/"Uttaras" read literally as the three nakshatras each.','',
'## 1. Numbered justified priorities','',
'Evaluation is a single deterministic top-down pass; each priority is checked once, with early RETURN.','',
'| # | Priority | Why N before N+1 |','|---|---|---|',
'| P1 | INPUT VALIDATION → INVALID_INPUT | Malformed facts/config cannot be evaluated; must stop before any rule reads them. |',
'| P2 | PROFILE SELECTION / modern-profile flag / vacuous profile | Determines which source is being asked; a profile without gating text can only be NOT_STATED. |',
'| P3 | VARIANT EXPANSION (in-source groups only) | Each in-source reading must be evaluated separately before outcomes can be compared. |',
'| P4 | CANCEL_GUARD evaluation + same-source edges | A cancellation changes a prohibition\'s outcome, so it must run before prohibitions are aggregated. |',
'| P5 | FORBID matched / REQUIRE unmet → FORBIDDEN | A stated prohibition outranks any permission of the same source (unknown is never allow). |',
'| P6 | MISSING FACT → UNKNOWN | If a needed fact is absent the verdict cannot be ALLOWED or QUALIFIED; FORBIDDEN already known wins. |',
'| P7 | QUALIFIED matched → QUALIFIED | Disfavour/middling grades are weaker than a ban but must not be silently upgraded to ALLOWED. |',
'| P8 | ALLOW/RECOMMEND matched or REQUIRE met → ALLOWED | Positive statement of the source. |',
'| P9 | Only cancelled prohibitions → CANCELLED; all silent → NOT_STATED | Fallbacks; CANCELLED reports that a ban was lifted in-source without a positive statement. |','',
'Certification overlay: an uncertified profile (PARTIAL/UNRESOLVED) returns FORBIDDEN only when every variant outcome is FORBIDDEN from executable rules; otherwise UNKNOWN (PROFILE_NOT_CERTIFIED).','',
'## 2. Evidence table and actual classifications','',
'| Quantity | Count |','|---|---|',
'| Total records | %d |'%C['total_records'],'| Activities | %d |'%C['activities'],'| Source bundles | %d |'%C['source_bundles'],'| rule_specification_exclusion=true | %d (overlap with bundles %d) |'%(C['rule_specification_exclusion_true'],C['excluded_overlap_bundle_and_exclusion']),
'| Provenance-only total | %d |'%C['provenance_only_total'],'| Active records | %d |'%C['active_records'],'| text_tied_to_activity_retain | %d (%d active) |'%(C['text_tied_to_activity_retain'],C['text_tied_retain_active']),
'| hora → time_of_day | %d |'%C['hora_time_of_day_reinterpreted']]
for k,v in sorted(C['role_counts_active'].items()):L.append('| active role %s | %d |'%(k,v))
for k,v in sorted(C['execution_state_counts_gating'].items()):L.append('| gating execution %s | %d |'%(k,v))
for k,v in sorted(cert.items()):L.append('| profiles %s | %d |'%(k,v))
L+=['| profiles total | %d |'%len(PROF),'| precedence edges (incl. legacy EX-RAMAN) | %d; executable %d; executable cancellation/restriction %d |'%(len(ED),len(exec_edges),len(cancel)),'| variant groups | %d (IN_SOURCE %d, CROSS_SOURCE %d) |'%(len(VG),sum(g['scope']=='IN_SOURCE' for g in VG),sum(g['scope']=='CROSS_SOURCE' for g in VG)),'']
L+=['## 3. Full universal PSEUDOCODE and algorithm contract','','### 3.1 Input and selection','','```text',
'FUNCTION evaluate_activity(activity, facts, config) -> RESULT',
'  IF activity NOT IN ACTIVITIES: RETURN RESULT(INVALID_INPUT, UNKNOWN_ACTIVITY, valid=false)',
'  ELSE IF validate_config(config) has errors: RETURN RESULT(INVALID_INPUT, INVALID_CONFIG, valid=false)',
'  ELSE IF validate_facts(facts) has errors: RETURN RESULT(INVALID_INPUT, INVALID_FACTS, valid=false)',
'  profiles := select_profiles(activity, config)          # ALL_PROFILES or one named profile id',
'  results  := [evaluate_profile(p, facts, config) FOR p IN profiles]',
'  is_voter(r) := (r.certificate == COMPLETE AND r.reason != PROFILE_EXCLUDED_BY_FLAG) OR r.reason == FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE',
'  voters := [r FOR r IN results IF is_voter(r)]',
'  has_gating_text := ANY(profile.gating_record_ids non-empty)',
'  S := set(r.status FOR r IN voters) minus {NOT_STATED}',
'  IF NOT has_gating_text: RETURN RESULT(NOT_STATED, ACTIVITY_NO_GATING_TEXT)',
'  ELSE IF voters empty: RETURN RESULT(UNKNOWN, ACTIVITY_NO_CERTIFIED_PROFILE)',
'  ELSE IF S empty: RETURN RESULT(NOT_STATED, ACTIVITY_VOTING_PROFILES_SILENT)',
'  ELSE IF UNKNOWN IN S: RETURN RESULT(UNKNOWN, ACTIVITY_MISSING_FACT_IN_VOTING_PROFILE)',
'  ELSE IF |S| > 1: RETURN RESULT(VARIANT, ACTIVITY_PROFILES_DISAGREE)',
'  ELSE: RETURN RESULT(the single status, ACTIVITY_VOTING_PROFILES_AGREE)','```','',
'validate_facts: registered field types (input_fields.json) — boolean must be bool; integer must be int (bool rejected), |v| ≤ SAFE_INT, inside minimum/maximum (birth.relative_day ≥1, pregnancy.month_ordinal 1..10, tithi.ordinal 1..15, panchaka.remainder 0..8, day counters ≥0); exact = int or numerator/denominator strings with denominator ≥1; string enums exact; string_set = list of unique non-empty strings. Null/absent = missing (three-state UNKNOWN), never false.','',
'### 3.2 Deterministic predicates and effects','','```text',
'FUNCTION evaluate_rule(record, facts, alternative=NONE)',
'  app_value  := TRUE IF applicability is null ELSE ev(applicability)',
'  pred_value := ev(predicate or alternatives[alternative])',
'  is_not_applicable := app_value == FALSE ; is_app_unknown := app_value == UNKNOWN',
'  IF is_not_applicable: RETURN NOT_APPLICABLE',
'  ELSE IF is_app_unknown: RETURN MISSING_FACT',
'  ELSE IF effect == CANCEL_GUARD: RETURN GUARD_TRUE | GUARD_FALSE | GUARD_UNKNOWN',
'  ELSE IF pred_value == UNKNOWN: RETURN MISSING_FACT',
'  ELSE IF effect == FORBID:    RETURN FORBID_MATCHED IF pred TRUE ELSE FORBID_NOT_TRIGGERED',
'  ELSE IF effect == REQUIRE:   RETURN REQUIREMENT_MET IF pred TRUE ELSE REQUIREMENT_UNMET',
'  ELSE IF effect IN {ALLOW, RECOMMEND}: RETURN ALLOW_MATCHED IF pred TRUE ELSE ALLOW_NOT_MATCHED',
'  ELSE IF effect == QUALIFIED: RETURN QUALIFIED_MATCHED IF pred TRUE ELSE QUALIFIED_NOT_MATCHED',
'  ELSE: RAISE (unreachable; schema restricts effects)','',
'FUNCTION evaluate_combination(profile, facts, config, disabled, alternatives)',
'  FOR record IN profile.gating_record_ids (EXECUTABLE only, in file order):',
'    IF record IN disabled ∪ config.disabled_rule_ids: outcome := DISABLED',
'    ELSE IF effect IN {ALLOW,RECOMMEND} AND NOT enable_profile_local_permissions: outcome := SKIPPED_BY_FLAG',
'    ELSE outcome := evaluate_rule(record, facts, alternatives[record])',
'  edges_on := apply_in_source_edges AND evaluation_mode == WITH_CANCELLATIONS',
'  FOR edge IN executable SAME_SOURCE edges with mode CANCEL/RESTRICT targeting profile, IF edges_on AND (edge.flag is null OR flag TRUE):',
'    CANCEL:   cancel_true := guard_record outcome == GUARD_TRUE ; cancel_unknown := GUARD_UNKNOWN',
'    RESTRICT: cancel_true := guard(facts)==TRUE AND exception_record == ALLOW_MATCHED ; cancel_unknown := guard or exception UNKNOWN',
'    FOR target outcome IN {FORBID_MATCHED, REQUIREMENT_UNMET}: IF cancel_true → CANCELLED ELSE IF cancel_unknown → MISSING_FACT',
'  applicable := outcomes minus {NOT_APPLICABLE, DISABLED, SKIPPED_BY_FLAG, GUARD_*}',
'  has_forbid, has_missing, has_qualified, has_positive, has_cancelled := named booleans over applicable',
'  IF applicable empty: RETURN NOT_STATED / NO_APPLICABLE_RULE            # P1',
'  ELSE IF has_forbid: RETURN FORBIDDEN / FORBID_MATCHED | REQUIREMENT_UNMET   # P5',
'  ELSE IF has_missing: RETURN UNKNOWN / MISSING_FACT                       # P6',
'  ELSE IF has_qualified: RETURN QUALIFIED / QUALIFIED_MATCHED              # P7',
'  ELSE IF has_positive: RETURN ALLOWED / ALLOW_OR_REQUIREMENT_SATISFIED    # P8',
'  ELSE IF has_cancelled: RETURN CANCELLED / PROHIBITION_CANCELLED_IN_SOURCE # P9a',
'  ELSE: RETURN NOT_STATED / ALL_APPLICABLE_RULES_SILENT                    # P9b fallback','```','',
'### 3.3 Named constants and boundaries','',
'- SAFE_INT = 9007199254740991; MAX_VARIANT_COMBINATIONS = 4096 (largest profile in corpus: %d).'%VR['max_variant_combinations'],
'- Every executable model carries an `endpoints` string. Categorical checks: CATEGORICAL_AT_EVALUATION_INSTANT (element-transition endpoints NOT_STATED_IN_TEXTS). Ordinal checks: INTEGER_EQUALITY (counting convention NOT_STATED_IN_TEXTS). GE is closed at the threshold (CHHATHI_SHASHTHI_PUJA-049 "5th or a following day": lower bound 5 closed, upper bound NOT_STATED → **mixed boundary flagged**). GT is open (GRIHA_PRAVESH_NEW-009 ">6 months": 6 excluded, 6+1/1000 included; record PARTIAL). Named segments: caller-declared membership, boundaries NOT_STATED_IN_TEXTS.','',
'### 3.4 Optional Boolean flags and evidenced override edges','','| flag | default | effect |','|---|---|---|',
'| apply_in_source_edges | true | master switch for CANCEL/RESTRICT edges (also evaluation_mode WITHOUT_CANCELLATIONS) |',
'| apply_newentry_navamsha_exception | true | P4-EDGE-007: Raman Taurus navamsha (GRIHA_PRAVESH_NEW-007-C03-P4C02) cancels movable-lagna ban P4C01 |',
'| apply_short_travel_panchaka_exception | true | EX-RAMAN-SHORT-TRAVEL-PANCHAKA: TRAVEL-014 cancels TRAVEL-012 |',
'| apply_dikshula_remedy_cancellations | true | P4-EDGE-023: TRAVEL-024 weekday-food remedy (necessary travel) cancels disha shool TRAVEL-020..023 |',
'| enable_profile_local_permissions | true | when false ALLOW/RECOMMEND records are skipped |',
'| include_modern_and_documentary_profiles | true | when false profiles containing modern compilation / custom documentation records return NOT_STATED / PROFILE_EXCLUDED_BY_FLAG |','',
'Retired flags: '+'; '.join('%s — %s'%kv for kv in CFG['retired_flags'].items()),'',
'Edges (later overrides negating earlier qualification, criterion 14):','','| edge | relation | runtime | executable | target profiles |','|---|---|---|---|---|']
for e in ED:L.append('| %s | %s | %s | %s | %s |'%(e['id'],e['source_relation'],(e['runtime'] or {}).get('mode','—'),e['executable'],'; '.join(e['target_profiles']) or '—'))
L+=['','### 3.5 Variants','',
'```text','FUNCTION variant_dimensions(profile, config)',
'  FOR group IN profile.variant_group_ids:',
'    IF group.record_alternatives: dimension over the record\'s stated alternatives (ALL or selected)',
'    ELSE IF group.scope == CROSS_SOURCE: IF a selection exists: disable members of other options; never expand inside the profile',
'    ELSE (IN_SOURCE): options with in-profile members; ALL_UNRESOLVED and ≥2 → expand; selection → that option only',
'  combinations := cartesian product; each evaluated by evaluate_combination',
'  IF statuses differ: profile VARIANT / VARIANT_OUTCOMES_DIFFER','```','',
'Default for all %d groups: ALL_UNRESOLVED. Joint option EDGE:P7-EDGE-001 in P7-C09 enables all members with the in-source edge applied.'%len(VG),'',
'### 3.6 Profile certification, activity aggregation and candidate comparison','',
'- Certificate: COMPLETE iff ≥1 gating condition, every gating condition EXECUTABLE, and every same-source edge targeting the profile executable; otherwise PARTIAL (some executable), UNRESOLVED (none executable), NO_GATING_CONDITION or NO_RESOLVING_EVIDENCE.',
'- compare_candidates(activity, candidates): evaluates each candidate; eligible = {ALLOWED, QUALIFIED, CANCELLED}; rank ALLOWED < QUALIFIED < CANCELLED; ties keep the lowest index and are reported; empty list → NONE / NO_CANDIDATES; no eligible → NONE / NO_ELIGIBLE_CANDIDATE with every rejected candidate and reason.',
'- factor_status(activity, factor): STATED | NOT_STATED_IN_TEXTS | modern_factor_out_of_scope | TEXT_TIED_RETAINED | UNKNOWN (UNREGISTERED_FACTOR).',
'- record_status(id): NOT_ACTIVE (EXCLUDED_BY_RULE_SPECIFICATION | SOURCE_BUNDLE_PROVENANCE) or role/execution/blocker; resolve_griha_subtype(term).','',
'## 4. Exhaustive architecture decision paths','','Every terminal path has a unique (status, reason) pair; each is reached by at least one fixture.','','| # | status | reason |','|---|---|---|']
for i,t in enumerate(VR['terminal_paths']):L.append('| T%02d | %s | %s |'%(i+1,t[0],t[1]))
L+=['| — | NOT_STATED | ACTIVITY_NO_GATING_TEXT (reachable after REV7B: %s have no deciding gating record) |'%', '.join(sorted(a['id'] for a in COV['activity_table'] if a['gating']==0)),'| — | INVALID_INPUT | VARIANT_COMBINATION_LIMIT (unreachable: max %d ≤ 4096; checked) |'%VR['max_variant_combinations'],'',
'## 5. Exact 15 criteria audit','','See CRITERIA_AUDIT.md / criteria_audit.json (all 15 listed verbatim with evidence).','',
'## 6. Hand traces (all are fixtures in validate.py)','',
'- A. Chhathi, Brahmavaivarta, neonatal stage, day 6 → CHHATHI-001 REQUIREMENT_MET, 002/003 NOT_APPLICABLE → ALLOWED. Day 7 → FORBIDDEN/REQUIREMENT_UNMET. Day 0 → INVALID_INPUT.',
'- B. Chhathi, Baudhayaniya paddhati, day 6 = custom day 6, father, first yama only → ALLOWED (P7A-ALT-CHHATHI-BKS-WINDOW dropped in REV4B; CHHATHI-006/-010 are REV7B pair-support unresolved, not deciding; their precedence NOT_STATED).',
'- C. Travel, Muhurta Ganapati 1885, east on Monday → TRAVEL-020 FORBID_MATCHED → FORBIDDEN (uncertified profile, sound prohibition). With travel.is_necessary + remedy.weekday_food_taken → P4-EDGE-023 CANCELLED; profile uncertified → UNKNOWN/PROFILE_NOT_CERTIFIED. Raman\'s short-journey exemption never reaches this profile.',
'- D. Travel, Raman: panchaka remainder 6 → FORBIDDEN; ordinary short journey + favourable tara → CANCELLED (EX-RAMAN edge); flag off → FORBIDDEN.',
'- E. Vivah, Muhurta Martanda commentary: death after vagdana with shanti/cow/redone → P7-C09 ALL_UNRESOLVED; joint option EDGE:P7-EDGE-001 → guard = VIVAH-187 conjunction with मासमंतरात् NOT_STATED → VIVAH-186 MISSING_FACT (cancellation unknown) → profile UNKNOWN (uncertified); any conjunct FALSE → VIVAH-186 stands; select VIVAH-186 → FORBIDDEN_BY_EXECUTABLE_RULE_IN_UNCERTIFIED_PROFILE.',
'- F. Griha pravesh new, Raman: movable lagna + Taurus navamsha → P4C01 CANCELLED by P4-EDGE-007; profile PARTIAL (GRIHA_PRAVESH_NEW-007-C04..C07 not formalized) → UNKNOWN.',
'- G. Vivah, Bharadvaja: dakshinayana → VIVAH-107 REQUIRE unmet vs VIVAH-108 ALLOW (attributed alternative, no winner) → VARIANT.',
'- H. Simanta, Vasishtha: first pregnancy, pumsavana done, month 6, natal star → QUALIFIED.','',
'## 7. EXTRACT GAPS / source-work next steps','',
'- %d gating records NOT_FORMALIZED, %d NON_EXECUTABLE, %d PARTIAL (see PRIORITY_BLOCKERS.*).'%(C['execution_state_counts_gating']['NOT_FORMALIZED'],C['execution_state_counts_gating']['NON_EXECUTABLE'],C['execution_state_counts_gating']['PARTIAL']),
'- %d same-source edges not executable (guard/winner/target not formalized).'%sum(1 for e in ED if e['source_relation']=='SAME_SOURCE' and not e['executable']),
'- Class-term definitions (rikta, dhruva, male stars, benefics, movable lagna) missing from the stating sources; tables not extracted; cross-references unresolved; ritu–month mapping not stated.',
'- Independent primary verification: 0 in this run.']
(A/'SPEC.md').write_text('\n'.join(L)+'\n')
# ---------------- PRIORITY COVERAGE ----------------
L=['# PRIORITY_COVERAGE (rev4 architecture on frozen rev7)','','Counts are gating records (text-stated conditions) and source profiles. Certificate rule relayed by J: a profile is COMPLETE when every text-stated condition of that activity in that source is executable.','',
'| activity | gating | executable | partial | unresolved (non-exec + not formalized) | profiles | complete | partial | unresolved | no-gating/no-resolving |','|---|---|---|---|---|---|---|---|---|---|']
def rowp(a):
    t=TAB[a];ps=[p for p in PROF if p['activity_id']==a];cc=collections.Counter(p['certificate'] for p in ps)
    return '| %s | %d | %d | %d | %d | %d | %d | %d | %d | %d |'%(a,t['gating'],t['models_complete'],t['models_partial'],t['models_unresolved'],len(ps),cc['COMPLETE'],cc['PARTIAL'],cc['UNRESOLVED'],cc['NO_GATING_CONDITION']+cc['NO_RESOLVING_EVIDENCE'])
L+=[rowp(a) for a in PR]
L+=['','## All 59 activities','','| activity | gating | executable | partial | unresolved | profiles | complete | partial | unresolved | no-gating/no-resolving |','|---|---|---|---|---|---|---|---|---|---|']+[rowp(a) for a in sorted(TAB) if a not in PR]
tot=collections.Counter()
for a in TAB:
    for k in ('gating','models_complete','models_partial','models_unresolved'):tot[k]+=TAB[a][k]
L+=['| **total** | %d | %d | %d | %d | %d | %d | %d | %d | %d |'%(tot['gating'],tot['models_complete'],tot['models_partial'],tot['models_unresolved'],len(PROF),cert['COMPLETE'],cert['PARTIAL'],cert['UNRESOLVED'],cert['NO_GATING_CONDITION']+cert['NO_RESOLVING_EVIDENCE']),'']
for a in PR:
    L+=['## %s'%a,'']
    fs=COV['activities'][a];by=collections.defaultdict(list)
    for f,v in sorted(fs.items()):by[v['status']].append(f)
    for st in ('STATED','NOT_STATED_IN_TEXTS','TEXT_TIED_RETAINED','modern_factor_out_of_scope'):L.append('- %s: %s'%(st,', '.join(by.get(st,[])) or 'none'))
    L+=['','| profile | certificate | gating | executable | variant groups | edges |','|---|---|---|---|---|---|']
    for p in sorted([p for p in PROF if p['activity_id']==a],key=lambda p:(p['certificate']!='COMPLETE',p['id'])):
        L.append('| %s | %s | %d | %d | %s | %s |'%(p['id'],p['certificate'],len(p['gating_record_ids']),len(p['executable_record_ids']),', '.join(p['variant_group_ids']) or '—',', '.join(e['id'] for e in ED if p['id'] in e['target_profiles']) or '—'))
    L.append('')
(A/'PRIORITY_COVERAGE.md').write_text('\n'.join(L)+'\n')
# ---------------- PRIORITY BLOCKERS ----------------
BJ={'kind':'priority_blockers','version':'4.0.0','activities':[]}
L=['# PRIORITY_BLOCKERS','','Every non-complete priority profile and the exact records/edges that block it. Codes: NOT_FORMALIZED_IN_REV4_ARCHITECTURE, UNDEFINED_CLASS_IN_SOURCE, UNDEFINED_EVALUATIVE_TERM, TEXT_READING_UNCERTAIN, CROSS_REFERENCE_UNRESOLVED, DO_NOT_IMPLEMENT, … (normalized_corpus.json blocker_code/detail).','']
for a in PR:
    ps=[p for p in PROF if p['activity_id']==a and p['certificate'] in ('PARTIAL','UNRESOLVED')]
    codes=collections.Counter(b['code'] for p in ps for b in p['blockers'])
    ent={'activity_id':a,'blocked_profiles':len(ps),'blocker_code_counts':dict(codes),'profiles':[]}
    L+=['## %s — %d blocked profiles'%(a,len(ps)),'','Code counts: '+', '.join('%s %d'%kv for kv in codes.most_common()),'']
    for p in sorted(ps,key=lambda p:p['id']):
        eb=[e['id'] for e in ED if p['id'] in e['target_profiles'] and e['source_relation']=='SAME_SOURCE' and not e['executable'] and not (e['runtime'] and e['runtime']['mode']=='CROSS_ACTIVITY_SCOPE_CONFIRMATION')]
        ent['profiles'].append({'profile_id':p['id'],'certificate':p['certificate'],'blockers':p['blockers'],'non_executable_edges':eb})
        L+=['### %s (%s)'%(p['id'],p['certificate']),'']
        for b in p['blockers']:
            if 'edge_id' in b:L.append('- edge %s [%s] — %s'%(b['edge_id'],b['code'],b.get('detail')))
            else:L.append('- %s [%s/%s] factor=%s — %s — %s'%(b['record_id'],b['execution_state'],b['code'],b.get('factor'),(b.get('detail') or '')[:220].replace('\n',' '),b.get('citation','')[:160]))
        L.append('')
    BJ['activities'].append(ent)
(A/'PRIORITY_BLOCKERS.json').write_text(json.dumps(BJ,ensure_ascii=False,indent=1)+'\n');(A/'PRIORITY_BLOCKERS.md').write_text('\n'.join(L)+'\n')
# ---------------- CRITERIA AUDIT ----------------
CRIT=['Forward chain deterministic top-down pass no backtracking.','Explicit IF/ELSE IF/ELSE not lookup tables.','Precompute named AND/OR/NOT booleans; no complex inline tests.','Name thresholds/arithmetic no magic numbers.','Number priorities in comments; justify N over N+1; match execution.','Per check open/closed/half-open endpoints; flag mixed boundaries.','Separate selection/evaluation/candidate-comparison functions.','Every branch fallback named NONE/null unless EXTRACT lacks it.','Boolean flags for optional rules.','Branch by differing category/tier/jurisdiction/tradition.','Early RETURN when higher-priority terminal rule fires.','RESULT status/valid/computed_value/reason, rejected candidates/reasons.','Unique status and reason per terminal path including rejection/null.','Name later overrides negating earlier qualification.','Test missing/malformed, zero/negative,endpoints,barely-pass/fail,empty sets.']
EV=[('PASS','validate.py evaluate_* single pass; check deterministic_forward_pass; variant combinations enumerated, never backtracked.'),
('PASS','SPEC §3 pseudocode and validate.py use IF/ELIF chains for verdicts. Data tables (records/edges/groups) are corpus data, not decision logic. Note: outcome→verdict mapping in EXPECT is test-only.'),
('PASS','evaluate_rule/evaluate_combination name is_not_applicable, is_app_unknown, has_forbid, has_missing, has_qualified, has_positive, has_cancelled, cancel_true, cancel_unknown.'),
('PASS','SAFE_INT, MAX_VARIANT_COMBINATIONS, ALL_UNRESOLVED, ALL_PROFILES; thresholds live in model AST with field names; input ranges in input_fields.json.'),
('PASS','SPEC §1 P1–P9 with N-over-N+1 justification; comments in evaluate_combination follow the same order.'),
('PASS (with flags)','Every executable model has endpoints; GE closed, GT open; mixed boundary flagged for CHHATHI_SHASHTHI_PUJA-049; REV7D CMP on exact rationals: dual-sign split decides below 15/1 (first half) and above it (second half), the point 15/1 itself is NOT_STATED (flagged, never defaulted); unstated endpoints marked NOT_STATED_IN_TEXTS rather than defaulted.'),
('PASS','select_profiles / variant_dimensions (selection), evaluate_rule / evaluate_combination / evaluate_profile / evaluate_activity (evaluation), compare_candidates (comparison).'),
('PASS','Fallbacks: NOT_STATED/ALL_APPLICABLE_RULES_SILENT, NONE/NO_CANDIDATES, NONE/NO_ELIGIBLE_CANDIDATE, computed_value null by default.'),
('PASS','10 optional flags in config.json (6 rule flags + 4 REV7D evidence switches, each with per-switch certificates); 3 retired flags documented.'),
('PASS','Profiles split by work, edition family (Muhurta Ganapati 1885 vs 1910), layer (root/commentary); stages by scope.stage; variant groups IN_SOURCE vs CROSS_SOURCE; tiers T0–T4 recorded per record.'),
('PASS','Each terminal RETURNs immediately (INVALID_* first, then profile/activity order).'),
('PASS','result() always yields status, valid, computed_value, reason, rejected_candidates; FORBIDDEN carries rejected record ids + citations; candidate comparison lists rejected candidates.'),
('PASS','%d (status, reason) pairs, uniqueness checked; all reached by fixtures.'%len(VR['terminal_paths'])),
('PASS','Edges in precedence.json named by id with runtime mode (CANCEL, RESTRICT, NON_CANCELLATION_ASSERTION, …); cancelled outcomes record cancelled_by.'),
('PASS','Fixture categories: '+', '.join('%s %d'%(k,v) for k,v in sorted(VR['fixture_categories'].items()) if k in ('missing','malformed','zero','negative','endpoint','endpoint_barely_pass','endpoint_barely_fail','empty_set')))]
CA={'kind':'criteria_audit','version':'4.0.0','criteria':[{'n':i+1,'criterion':c,'status':EV[i][0],'evidence':EV[i][1]} for i,c in enumerate(CRIT)]}
(A/'criteria_audit.json').write_text(json.dumps(CA,ensure_ascii=False,indent=1)+'\n')
(A/'CRITERIA_AUDIT.json').write_text(json.dumps(CA,ensure_ascii=False,indent=1)+'\n')
L=['# CRITERIA_AUDIT (exact 15 criteria)','','| # | criterion (verbatim) | status | evidence |','|---|---|---|---|']+['| %d | %s | %s | %s |'%(x['n'],x['criterion'],x['status'],x['evidence']) for x in CA['criteria']]
(A/'CRITERIA_AUDIT.md').write_text('\n'.join(L)+'\n')
# ---------------- EVALUATION_SPEC.md (FINAL, rev7D) ----------------
SW=SPEC['switches']
L=['# EVALUATION_SPEC — FINAL for rev7D (spec %s)'%SPEC['spec_version'],'',
'**Status: FINAL (rev7D). Independent primary verification = 0.** '+SPEC['verification_note'],'',
'Porting targets: Python (`astrology`) and Dart (`nirnay`). Machine-readable twin: `evaluation_spec.json` (authoritative; this file is generated from it).','',
'## Changelog','']
for c in SPEC['changelog']:
    L+=['### %s — %s (%s, %s)'%(c['version'],c['pass'],c['status'],c['date_ist'])]+['- '+x for x in c['changes']]+['']
L+=['## Conformance fixtures','','- Runner: `%s` (`%s`)'%(SPEC['conformance_fixtures']['runner'],SPEC['conformance_fixtures']['command']),'- Fixtures: %s — %d fixtures, %d checks in this build, all passing: %s'%(SPEC['conformance_fixtures']['report'],VR['fixtures_total'],VR['checks_total'],VR['ok']),'- Worked examples: %s'%SPEC['conformance_fixtures']['examples'],'',
'## Porting checklist','']+['%d. %s'%(k+1,x) for k,x in enumerate(SPEC['porting_checklist'])]+['',
'## Verdicts, priorities, aggregation','','Verdicts: %s.'%', '.join(SPEC['verdicts']),'','Check priorities (lower number runs first; a terminal RETURNs): '+'; '.join('P%s %s'%kv for kv in SPEC['check_priorities'].items())+'.','',
'Aggregation order: '+' > '.join(SPEC['aggregation_order'])+'.','','Uncertified profiles: '+SPEC['uncertified_profile_rule'],'','Portability: '+SPEC['portability'],'',
'## Evidence switches','','Switch key = the flags in this order, 1 = on: '+', '.join('`%s`'%f for f in SW['switch_key_order'])+'. Defaults: '+', '.join('%s=%s'%(k,str(v).lower()) for k,v in SW['defaults'].items())+'. Other flags: '+', '.join('%s=%s'%(k,str(v).lower()) for k,v in SW['other_flags'].items())+'.','']
L+=['- `%s`: %s'%(k,v) for k,v in SW['meaning'].items()]+['']
L+=['## Input fields (types and units)','','| field | type | unit | domain |','|---|---|---|---|']
for f,sp in sorted(SPEC['input_fields'].items()):
    dom=('enum: '+', '.join(map(str,sp['enum']))) if 'enum' in sp else ' '.join(x for x in [('min %s'%sp['minimum']) if 'minimum' in sp else '',('max %s'%sp['maximum']) if 'maximum' in sp else '',('< %s'%sp['exclusive_maximum']) if 'exclusive_maximum' in sp else '','open domain' if sp.get('open_domain') else ''] if x) or '—'
    L.append('| %s | %s | %s | %s |'%(f,sp['type'],sp.get('unit') or {'integer':'count / ordinal','exact':'exact rational','boolean':'—','string':'name','string_set':'set of named segments','civil_date':'civil date YYYY-MM-DD (proleptic Gregorian)'}.get(sp['type'],'—'),dom))
_IFJ=jl('input_fields.json');_DCO=SPEC['day_count_origin']
L+=['','Derived fields (computed by the evaluator, never caller inputs): '+'; '.join('`%s` = elapsed days from `%s` to `%s` + 1 under reading A, + 0 under reading B'%(k,v['event_date_field'],v['candidate_date_field']) for k,v in sorted(_IFJ['derived_fields'].items()))+'.','',
'## Day-count origin (RULESPEC-1.0.2)','',_DCO['policy'],'','- Readings: '+'; '.join('%s = %s (ordinal = %s)'%(k,v['label'],v['ordinal']) for k,v in _DCO['readings'].items())+'.','- Label when they differ: "%s"; default: none.'%_DCO['variant_label'],'- Day boundary: '+_DCO['day_boundary'],'- Certificates: '+_DCO['certificate_classification'],
'- Records ('+str(len(_DCO['records']))+'): '+'; '.join('%s (event %s; can diverge %s)'%(k,v['event'],'yes' if v['readings_can_diverge'] else 'no') for k,v in sorted(_DCO['records'].items()))+'.','- Stated-origin records: '+(', '.join(_DCO['stated_origin_records']) or 'none')+'.','- Day-counting records not included: '+'; '.join('%s (%s)'%kv for kv in sorted(_DCO['not_included'].items()))+'.','',
'## Sign-category table (RULESPEC-1.0.2)','','| source | '+' | '.join(list(SPEC['sign_category_table']['rows'][0]['mapping']))+' |','|---|'+'---|'*12]+['| %s | %s |'%(r['source'],' | '.join(r['mapping'].values())) for r in SPEC['sign_category_table']['rows']]+['',
'- '+SPEC['sign_category_table']['agreement'],'- '+SPEC['sign_category_table']['others_statement'],'- Navamsha: '+SPEC['sign_category_table']['navamsha']['chara_sign']['reading']+'; fixed/dual navamsha NOT_STATED.','- Wired: '+', '.join(SPEC['sign_category_table']['wired_records'])+'; not wired: '+'; '.join('%s (%s)'%kv for kv in sorted(SPEC['sign_category_table']['not_wired'].items()))+'.','',
'## Tithi input (RULESPEC-1.0.2)','',SPEC['tithi_input']['evaluator_rule'],'',SPEC['tithi_input']['port_may_use'],'','| n | paksha | tithi.ordinal | is_purnima | is_amavasya |','|---|---|---|---|---|']+['| %s | %s | %s | %s | %s |'%(r['n'],r['paksha'],r['tithi.ordinal'],str(r['tithi.is_purnima']).lower(),str(r['tithi.is_amavasya']).lower()) for r in SPEC['tithi_input']['mapping']]+['']+['- Basis: %s (%s): %s'%(b['witness'],b['status'],b['states']) for b in SPEC['tithi_input']['basis']]+['- '+f for f in SPEC['tithi_input']['flags']]+['- Note scope: '+SPEC['tithi_input']['note_scope']]
L+=['','## Definitions used by checks','','| id | term | field | status | layer | switches | citation | quote sha256 |','|---|---|---|---|---|---|---|---|']
for d in SPEC['definitions']:
    L.append('| %s | %s | %s | %s | %s | %s | %s | `%s` |'%(d['id'],d['term'],d['field'],d['status'],d['layer'],', '.join(d['switches']) or '—',d['citation'],d['quote_sha256'][:16]))
L+=['','## Activities (priorities first)','']
for a in SPEC['activities']:
    L+=['## %s%s'%(a['activity_id'],' (PRIORITY)' if a['priority'] else ''),'']
    if a.get('griha_pravesh_subtype'):L.append('- Griha pravesh subtype: %s'%a['griha_pravesh_subtype'])
    L+=['- Inputs used by executable checks: %s'%(', '.join(a['required_inputs_executable']) or 'none'),'- Complete profiles (default switches): %s'%(', '.join(a['complete_profile_ids']) or 'none')]
    diff={k:v for k,v in a['complete_profile_ids_by_switch'].items() if v!=a['complete_profile_ids']}
    if diff:L.append('- Complete profiles differ under switch keys: '+'; '.join('%s: %s'%(k,', '.join(v) or 'none') for k,v in sorted(diff.items(),reverse=True)))
    by=collections.defaultdict(list)
    for f,s_ in sorted(a['factor_status'].items()):by[s_].append(f)
    L+=['- Factor status: '+' | '.join('%s: %s'%(k,', '.join(v)) for k,v in sorted(by.items())),'']
    for p in a['profiles']:
        L.append('### %s — %s'%(p['profile_id'],p['certificate']))
        L.append('Verdict when evaluated: %s.'%p['profile_verdict'])
        cs=sorted(set(p['certificate_by_switch'].values()))
        if cs!=[p['certificate']]:L.append('Certificate by switch key: '+', '.join('%s=%s'%(k,v) for k,v in sorted(p['certificate_by_switch'].items(),reverse=True) if v!=p['certificate'])+' (others %s).'%p['certificate'])
        if p['mediated_quotation']:L.append('Mediated quotation: a separate profile, never combined with the host text (note 15).')
        if p['stages']:L.append('Stages: %s'%', '.join(p['stages']))
        if p['inputs']:L.append('Inputs: '+'; '.join('%s (%s%s)'%(i['field'],i['type'],', '+i['unit'] if i.get('unit') else '') for i in p['inputs']))
        for g in p['variant_groups']:L.append('Variant group %s (%s, %s, default %s): %s — options: %s'%(g['id'],g['scope'],g['status'],g['default'],g['title_verbatim'],'; '.join('%s=%s'%(o['id'],','.join(o['member_record_ids'])) for o in g['options'])))
        for e in p['exceptions_and_cancellations']:L.append('Exception/cancellation %s: mode %s, executable %s (%s), guard %s, targets %s; relation "%s"; limits "%s"'%(e['id'],e['mode'],e['executable'],e['source_relation'],e['guard_record'] or (rp(e['guard_predicate']) if e['guard_predicate'] else '—'),', '.join(e['targets'] or []) or '—',e['relation_verbatim'],e['limitations_verbatim']))
        if p['modern_or_documentary']:L.append('Modern/documentary profile (flag include_modern_and_documentary_profiles, default false).')
        L.append('')
        for c in p['ordered_checks']:
            if c.get('effect'):
                L.append('- P%s %s [%s]%s%s: IF %s THEN %s — applies when %s — endpoints: %s — verdict: TRUE→%s; FALSE→%s; UNKNOWN→%s — cite: %s%s%s%s%s'%(c['priority'],c['record_id'],c['state'],(' grade='+c['grade']) if c.get('grade') else '',(' switches='+','.join(c['switch_sensitive_flags'])) if c['switch_sensitive_flags'] else '',rp(c['predicate']),c['effect'],rp(c['applicability']),c['endpoints'],c['verdict']['TRUE'],c['verdict']['FALSE'],c['verdict']['UNKNOWN'],c['citation'],
                  (' — alternatives: '+'; '.join('%s: %s'%(k,rp(v)) for k,v in c['alternatives'].items())) if c.get('alternatives') else '',
                  (' — definitions: '+'; '.join('%s→%s [%s] (%s)'%(d['token'],'/'.join(d['definition_ids']) or 'none',d['scope'] or d['status'],'; '.join(d['citations'][:3])) for d in c['definitions_used'])) if c.get('definitions_used') else '',
                  (' — day count: event %s (%s → %s), origin %s → %s A/B, "%s", no default; diverging elapsed %s'%(c['day_count']['event'],c['day_count']['event_date_field'],c['day_count']['candidate_date_field'],c['day_count']['origin_convention'],c['day_count']['evaluation'],c['day_count']['variant_label'],'; '.join(str(d.get('diverging_elapsed','EQ_FIELDS')) for d in c['day_count']['divergence']))) if c.get('day_count') else '',
                  '' if c['gating_by_default'] else ' — not gating under default switches'))
            else:
                L.append('- BLOCKED %s %s/%s factor=%s%s — %s — cite: %s'%(c['record_id'],c['state'],c['blocker_code'],c['factor'],(' switches='+','.join(c['switch_sensitive_flags'])) if c['switch_sensitive_flags'] else '',c['verdict'],c['citation']))
        if p['non_gating_record_ids']:L.append('- Non-gating (kept, not evaluated): %s'%', '.join(p['non_gating_record_ids']))
        if p['non_resolving_record_ids']:L.append('- Non-resolving evidence (never resolves): %s'%', '.join(p['non_resolving_record_ids']))
        L.append('')
(A/'EVALUATION_SPEC.md').write_text('\n'.join(L)+'\n')
print('docs ok')
