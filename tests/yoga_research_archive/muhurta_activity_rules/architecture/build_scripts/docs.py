import json,collections,hashlib,sys
sys.path.insert(0,'/workspace/research/muhurta_activity_rules/architecture/build_scripts')
from pathlib import Path
A=Path('/workspace/research/muhurta_activity_rules/architecture');F=A/'frozen_pass7'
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
    return '(%s)'%((' AND ' if o=='ALL' else ' OR ').join(rp(a) for a in n['args']))
cert=collections.Counter(p['certificate'] for p in PROF)
complete=[p['id'] for p in PROF if p['certificate']=='COMPLETE']
cancel=VR['edges']['cancellation_edges_executable']
exec_edges=[e['id'] for e in ED if e['executable']]
J=[('1','Exclude records with rule_architect_exclusion=true; keep them as provenance and count them.','8 records excluded (SAGAI_VAGDANA-021, VIVAH-152, SIMANTONNAYANA-077, GRIHA_PRAVESH_NEW-063, GRIHA_PRAVESH_OLD-010, VEHICLE_PURCHASE-003, VEHICLE_PURCHASE-003-P3C01, CONTRACTS-002); VEHICLE_PURCHASE-003 is also a source bundle (overlap 1). Ledger PROVENANCE_ARCHITECT_EXCLUDED; never evaluated; config may not disable/enable them.'),
 ('2','Modern factors are computed only with text_tied_to_activity_retain; otherwise modern_factor_out_of_scope, distinct from NOT_STATED and unknown.','12 retain-tagged records in files (11 active; DEBT_REPAYMENT-002 is a bundle). Retained records stay GATING; only VIVAH-007 (abhijit) is executable — the others lack an in-text definition and are NON_EXECUTABLE. Non-retained modern-factor records get role MODERN_FACTOR_OUT_OF_SCOPE; coverage status modern_factor_out_of_scope.'),
 ('3','The 9 hora-filed records become time_of_day; in VIVAH-076/129 hora = D2 varga; SAMAVARTANA-003 and -003-P3C01 stay ambiguous.','12 records are filed factor=hora: the 9 reinterpreted (GARBHADHANA-002-P3C03, GARBHADHANA-004-P3C05, NAMKARANA-002-P3C10, UPANAYANA-002-P3C03, UPANAYANA-003-P3C03, TRAVEL-005-P3C01/02/03, ROYAL_CORONATION-001-P3C07) + SAMAVARTANA-003 (bundle) + SAMAVARTANA-003-P3C01 (AMBIGUOUS_TERM, non-executable) + CONTRACTS-002 (excluded). VIVAH-076 is filed lagna and VIVAH-129 apavada (not hora); both tagged D2_VARGA_DIVISION_NOT_PLANETARY_HORA, NOT_FORMALIZED.'),
 ('4','Use source_activity_pair_support; general, cross-reference and narrative records never resolve an activity condition.','After PASS4B/PASS7B: %d active NON_RESOLVING_EVIDENCE; 699 formerly untagged active records: 116 tagged by PASS7B (applied via pair_support_tags.json), 583 PASS7B-unresolved → NOT_DECIDING (latent gating %d) — see 0.2b and discrepancies.'%(sum(1 for r in REC.values() if r['active'] and r['role']=='NON_RESOLVING_EVIDENCE'),sum(1 for r in REC.values() if r['role'].startswith('NOT_DECIDING')))),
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
 'Exclusions: 8 records carry rule_architect_exclusion=true; VEHICLE_PURCHASE-003 is both bundle and excluded, so provenance-only total is 133 (125 bundles-only + 7 excluded-only + 1 both).',
 'Modern web/documentary records without an exclusion flag remain active (e.g. Drik VIVAH-014, CHHATHI_SHASHTHI_PUJA-007, GRIHA_PRAVESH_NEW-008-P3C01..03, TRAVEL-010, VEHICLE_PURCHASE-001/002/004 children; Saam TV SIMANTONNAYANA-034; Gujarati Vishwakosh CHHATHI-017). Added optional flag include_modern_and_documentary_profiles (default true) instead of excluding them.',
 'PASS4B: 699 active records had no source_activity_pair_support tag in frozen pass-7. J decision 4 (relayed by J) makes them non-deciding until tagged. PASS7B (consumed per parent steering message after it landed mid-run) decided 116 (direct_activity 103, narrative_attestation_not_rule 5, general_entry_rule_entry_type_not_specified 5, contextual_activity 3) and left 583 unresolved (no_quote_on_record 494, quote_does_not_decide 89); 116+583=699 verified. The decided values are itemized only in the post-PASS7B research rules.json (fields source_activity_pair_support/_basis/_revision); pass7b_answers.json itemizes only the 583 unresolved and gives the 116 as counts — values taken from rules.json and cross-checked against those counts (exact match).',
 'PASS7B answers.2c vs steering text: the steering message says drop the praudha reading; VIVAH-188 itself contains प्रौढायां कन्यकायां and PASS7B says the allowance applies to the grown girl. The P7-EDGE-001 guard now follows the steering (all VIVAH-187 conjuncts, no praudha/parent conjunct); whether प्रौढायां stays as scope is listed as judgment call J-8.',
 'PASS7B answers.2c: P7-EDGE-001 as encoded in frozen precedence_pass7.json has winner VIVAH-188 only; VIVAH-187 is not a winner/guard term. The runtime guard is now the VIVAH-187 conjunction (guard_source_record VIVAH-187); the raw edge object is kept verbatim.',
 'Modern switch (J decision 5): the corpus types Muhurtha (B.V.Raman) as text_type modern_compilation (140 records), so the default-FALSE switch excludes Raman as well as Drik, Saam TV, Gujarati Vishwakosh and Shri BhumaNiketan. J named only Drik/Saam TV/Vishwakosh; files followed (J-10). After PASS7B most Raman records are pair-support unresolved anyway.',
 'CHHATHI_SHASHTHI_PUJA-021: PASS7B answers.2a quotes the full line ending पूर्वरात्रे, which the record quote omits; पूर्वरात्रे is already its own same-source record CHHATHI_SHASHTHI_PUJA-022 (REQUIRE purvaratra segment, extent NOT_STATED).',
 'PASS7_REPORT states full_activity_certificates 0; that is the old whole-activity rule. Under the per-source rule there are %d COMPLETE profiles (after PASS4B/PASS7B), while'%cert['COMPLETE']+'  still 0 activities have every gating profile complete.',
 'Legacy edge EX-RAMAN-NEWENTRY-NAVAMSHA retired: pass4 split GRIHA_PRAVESH_NEW-007-C03 and P4-EDGE-007 now carries that exception (flag apply_newentry_navamsha_exception).',
 'GRIHA_PRAVESH_NEW-030/031/032 carried pass3 models, but their text says the entry type is unspecified; overridden to SUBTYPE_UNBOUND_EVIDENCE (not applied to apurva).',
 'TRAVEL-008 has source status W; its pass3 model is kept as PARTIAL (not certifying).',
 'P7-EDGE-001 names winner VIVAH-188 (a commentator scope note) and target VIVAH-186; PASS4B runtime guard = VIVAH-187 conjunction (runtime.guard_source_record), exception_record removed.',
 'Frozen manifest timestamps are 2026-11-12 IST and revision is UNREPORTED; revision not independently verified.']
# ---------------- SPEC.md ----------------
L=[]
L+=['# Muhurta activity architecture — pass-4 architecture on frozen PASS7 EXTRACT corpus (schema 4.0.0)','',
'## 0. Subject / mode / shape / format / assumptions','',
'- Subject: rule architecture for 59 muhurta activities from the frozen pass-7 corpus `frozen_pass7/rules.json`.',
'- Mode: EXTRACT. Lossless: every raw record is copied verbatim into `normalized_corpus.json` (`raw`), with tiers T0–T4 and a ledger.',
'- Frozen input: `frozen_pass7/FROZEN_MANIFEST.json` sha256 `%s`, frozen_at %s IST, reported revision %s (not independently verified). %d frozen files; drift check passes in validate.py.'%(MSHA,MAN['frozen_at_ist'],MAN['reported_revision'],len(MAN['files'])),
'- Verification: all source claims are the corpus\'s own (source_status_claim). Independent primary-source verification done in this run: **0**.',
'- Arithmetic: integers within ±9007199254740991; exact quantities as {"numerator","denominator"} decimal strings; floats rejected; no eval — closed predicate AST (MEMBER, CONTAINS, EQ_FIELDS, GE, GT, ALL, ANY, NOT), three-state logic.',
'- Shape: record → profile (activity × work × edition family × layer) → activity. Precedence only within the stating source.','',
'### 0.1 Owner decisions (relayed by J, 2026-11-12) and file verification','','| # | Decision (relayed by J) | Implementation / file verification |','|---|---|---|']
L+=['| %s | %s | %s |'%x for x in J]
L+=['','### 0.2 Discrepancies between J\'s description and the files (files followed)','']+['%d. %s'%(i+1,d) for i,d in enumerate(DISC)]
import models_4b as M4B
L+=['','### 0.2b PASS4B decisions (relayed by J) and PASS7B application','',
'| # | Decision | Implementation |','|---|---|---|',
'| J-(4) | Untagged records are not activity-deciding until tagged (relayed by J). | role NOT_DECIDING:* keeps the latent model; tags land through `pair_support_tags.json` + `build_scripts/pair_tags.py` (validated: record exists, untagged in frozen corpus, value in frozen vocabulary, evidence present). PASS7B: 116 tags applied, 583 listed as unresolved → NOT_STATED evidence, never deciding. Profiles left with only such records get certificate NO_DECIDING_EVIDENCE_PAIR_SUPPORT_UNRESOLVED → NOT_STATED / PROFILE_EVIDENCE_PAIR_SUPPORT_UNRESOLVED. |',
'| J-(5) | include_modern_and_documentary_profiles default FALSE (relayed by J). | config.json default false; switch retained; activity voting excludes those profiles by default; counts reported both ways. |',
'| J-(3) | dvandva/jirna stay under griha_pravesh_old, separable via P7-C01 options (relayed by J). | unchanged; P7-C01 options kept. |',
'| PASS7B 2a | CHHATHI-021 is not a required day; two options. | P7A-ALT-CHHATHI-021 (FIVE_AND_SIX / SIX_ONLY); पूर्वरात्रे in CHHATHI-022, extent NOT_STATED. |',
'| PASS7B 2b | No quote joins CHHATHI-006/-010. | P7A-ALT-CHHATHI-BKS-WINDOW dropped; both retained; precedence NOT_STATED; both PASS7B-unresolved (not deciding). |',
'| PASS7B 2c | P7-EDGE-001 guard as text. | guard = VIVAH-187 conjunction (death after vagdana, मासमंतरात् NOT_STATED, shanti, cow, vagdana redone); never TRUE; edge applied three-state, not certifiable. |',
'| PASS7B 3 | CHHATHI-003 monthly Shukla shashthi festival, narrative. | tag narrative_attestation_not_rule → NON_RESOLVING_EVIDENCE. |','',
'### 0.2c PASS4B formalization judgment calls for J to confirm','']+['- **%s**: %s'%kv for kv in sorted(M4B.JUDGMENT_CALLS.items())]+['- **J-10**: see M4B.JUDGMENT_CALLS (confirmed in PASS4C).']
_DEF=json.loads((A/'definitions.json').read_text(encoding='utf-8')) if (A/'definitions.json').exists() else None
L+=['','### 0.2d PASS4C: J\'s answers (relayed by J, 2026-11-12 10:59 IST) and the definition registry','',
'| # | Status (relayed by J) | Implementation |','|---|---|---|']+['| %s | %s | %s |'%(k,M4B.J_STATUS[k],M4B.JUDGMENT_CALLS[k].replace('|','/')[:400]) for k in sorted(M4B.J_STATUS,key=lambda k:int(k[2:]))]
if _DEF:
    import collections as _c
    _st=_c.Counter(d['status'] for d in _DEF['definitions'])
    L+=['','**Class-term resolution policy (J\'s PASS4C instruction (a))**: a class term in a record resolves only from a definition stated in a classical text of the frozen corpus — the record\'s own text (and its commentary layer) first; else, only when the record\'s own text states none, a cited cross_source classical definition tagged with citation and tradition. Conflicting cross_source definitions become selectable DEFINITION_VARIANT groups (no default). Modern sources never define; a record of a modern text type never gets terms resolved. A same-text definition that is illegible in the frozen scan blocks the fallback (NOT_STATED). No definition → NOT_STATED (unknown is never allow).',
    '','Registry: `definitions.json` (%d definitions: %s; %d witnesses, every quote re-read from the frozen files and sha256-pinned in validate.py).'%(len(_DEF['definitions']),', '.join('%s %d'%kv for kv in sorted(_st.items())),len(_DEF['witnesses'])),
    '','Terms left undefined:','']+['- %s: %s'%kv for kv in _DEF['excluded_tokens'].items()]
    _T=json.loads((A/'pair_support_tags.json').read_text())
    if 'pass7c' in _T.get('provenance',{}):
        _p=_T['provenance']['pass7c']
        L+=['','**PASS7C (separate step)**: PASS7C_REPORT.md appeared at 11:18 IST; frozen with its rules.json, precedence_pass7.json, validation.json, changes.json, CHANGELOG.md, sources/pass7c/* and pass7c_work/* in `frozen_pass7c/` (manifest sha256 `%s`). `build_scripts/apply_pass7c.py` transcribed %d tags into pair_support_tags.json; %d records stay unresolved (not deciding). Only direct_activity decides. Pre-step outputs kept in `pass4c_before_pass7c/`. PASS7C\'s P7-EDGE-001 fix (winners VIVAH-188 + VIVAH-187; guard = grown girl + VIVAH-187 conditions; मरणेपि "even", no "only") matches the J-8 runtime guard already in place; no runtime change. PASS7C\'s record-level notes (GRIHA_PRAVESH_NEW-002-P3C01/02 GE→direct, निन्द्यं quote, CRADLING-001-P3C01, ANNAPRASHANA-017, SIMANTONNAYANA-012, surgery polarity) are research-side and not applied; SURGERY_MEDICAL-001-P3C05 is already modelled ALLOW (J-1), consistent with PASS7C note 7.'%(_p['frozen_manifest_sha256'],_p['moved_to_tags'],_p['still_unresolved'])]
    L+=['','**Reference points (b)**: same text\'s general chapter only. Result: 0 conditions unlocked — tara/chandra bala name no person/count origin; Guru/Shukra asta spans are not stated (NP day counts in VIVAH-119 are READING_UNCERTAIN); "exclude birth star" does not say whose; VIVAH-137 states a lagna reference but needs a house-counting convention and a new input field → listed as a candidate for J, not unlocked.',
    '','**Hedged rules (c)**: unchanged (QUALIFIER_OR_HEDGE stays NOT_FORMALIZED).']
L+=['','### 0.3 Assumptions (all marked NOT_STATED_IN_TEXTS where a convention is needed)','',
'- Named time segments (pradosha, first yama, purvaratra, forenoon, …) are caller-declared memberships; boundaries are not computed.',
'- Day/month ordinals (birth.relative_day, pregnancy.month_ordinal) are caller-declared integers; counting convention (sunrise/elapsed, month system) is not stated by the texts.',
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
'| Total records | %d |'%C['total_records'],'| Activities | %d |'%C['activities'],'| Source bundles | %d |'%C['source_bundles'],'| rule_architect_exclusion=true | %d (overlap with bundles %d) |'%(C['rule_architect_exclusion_true'],C['excluded_overlap_bundle_and_exclusion']),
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
'- record_status(id): NOT_ACTIVE (EXCLUDED_BY_RULE_ARCHITECT | SOURCE_BUNDLE_PROVENANCE) or role/execution/blocker; resolve_griha_subtype(term).','',
'## 4. Exhaustive architecture decision paths','','Every terminal path has a unique (status, reason) pair; each is reached by at least one fixture.','','| # | status | reason |','|---|---|---|']
for i,t in enumerate(VR['terminal_paths']):L.append('| T%02d | %s | %s |'%(i+1,t[0],t[1]))
L+=['| — | NOT_STATED | ACTIVITY_NO_GATING_TEXT (reachable after PASS7B: %s have no deciding gating record) |'%', '.join(sorted(a['id'] for a in COV['activity_table'] if a['gating']==0)),'| — | INVALID_INPUT | VARIANT_COMBINATION_LIMIT (unreachable: max %d ≤ 4096; checked) |'%VR['max_variant_combinations'],'',
'## 5. Exact 15 criteria audit','','See CRITERIA_AUDIT.md / criteria_audit.json (all 15 listed verbatim with evidence).','',
'## 6. Hand traces (all are fixtures in validate.py)','',
'- A. Chhathi, Brahmavaivarta, neonatal stage, day 6 → CHHATHI-001 REQUIREMENT_MET, 002/003 NOT_APPLICABLE → ALLOWED. Day 7 → FORBIDDEN/REQUIREMENT_UNMET. Day 0 → INVALID_INPUT.',
'- B. Chhathi, Baudhayaniya paddhati, day 6 = custom day 6, father, first yama only → ALLOWED (P7A-ALT-CHHATHI-BKS-WINDOW dropped in PASS4B; CHHATHI-006/-010 are PASS7B pair-support unresolved, not deciding; their precedence NOT_STATED).',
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
L=['# PRIORITY_COVERAGE (pass-4 architecture on frozen pass-7)','','Counts are gating records (text-stated conditions) and source profiles. Certificate rule relayed by J: a profile is COMPLETE when every text-stated condition of that activity in that source is executable.','',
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
L=['# PRIORITY_BLOCKERS','','Every non-complete priority profile and the exact records/edges that block it. Codes: NOT_FORMALIZED_IN_PASS4_ARCHITECTURE, UNDEFINED_CLASS_IN_SOURCE, UNDEFINED_EVALUATIVE_TERM, TEXT_READING_UNCERTAIN, CROSS_REFERENCE_UNRESOLVED, DO_NOT_IMPLEMENT, … (normalized_corpus.json blocker_code/detail).','']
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
('PASS (with flags)','Every executable model has endpoints; GE closed, GT open; mixed boundary flagged for CHHATHI_SHASHTHI_PUJA-049; unstated endpoints marked NOT_STATED_IN_TEXTS rather than defaulted.'),
('PASS','select_profiles / variant_dimensions (selection), evaluate_rule / evaluate_combination / evaluate_profile / evaluate_activity (evaluation), compare_candidates (comparison).'),
('PASS','Fallbacks: NOT_STATED/ALL_APPLICABLE_RULES_SILENT, NONE/NO_CANDIDATES, NONE/NO_ELIGIBLE_CANDIDATE, computed_value null by default.'),
('PASS','6 optional flags in config.json; 3 retired flags documented.'),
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
# ---------------- EVALUATION_SPEC.md ----------------
L=['# EVALUATION_SPEC — all 59 activities (priorities first)','','Machine-readable twin: evaluation_spec.json. Verdicts: %s. Check priorities: %s.'%(', '.join(SPEC['verdicts']),'; '.join('%s %s'%kv for kv in SPEC['check_priorities'].items())),'',
'Uncertified profiles: '+SPEC['uncertified_profile_rule'],'','Portability: '+SPEC['portability'],'',
'Dart notes: use `int` for safe integers (or BigInt) and a small Rational class for numerator/denominator; represent three-state as `bool?`; iterate maps in the file order given (lists), never hash order.','']
for a in SPEC['activities']:
    L+=['## %s%s'%(a['activity_id'],' (PRIORITY)' if a['priority'] else ''),'']
    if a.get('griha_pravesh_subtype'):L.append('- Griha pravesh subtype: %s'%a['griha_pravesh_subtype'])
    L+=['- Inputs used by executable checks: %s'%(', '.join(a['required_inputs_executable']) or 'none'),'- Complete profiles: %s'%(', '.join(a['complete_profile_ids']) or 'none')]
    by=collections.defaultdict(list)
    for f,s in sorted(a['factor_status'].items()):by[s].append(f)
    L+=['- Factor status: '+' | '.join('%s: %s'%(k,', '.join(v)) for k,v in sorted(by.items())),'']
    for p in a['profiles']:
        L.append('### %s — %s'%(p['profile_id'],p['certificate']))
        if p['stages']:L.append('Stages: %s'%', '.join(p['stages']))
        if p['variant_group_ids']:L.append('Variant groups: %s'%', '.join('%s (%s)'%(g,GD[g]['scope']) for g in p['variant_group_ids']))
        if p['in_source_edges']:L.append('Edges: %s'%', '.join(p['in_source_edges']))
        if p['modern_or_documentary']:L.append('Modern/documentary profile (flag include_modern_and_documentary_profiles).')
        L.append('')
        for c in p['ordered_checks']:
            if c['executable'] or c['state']=='PARTIAL':
                L.append('- P%s %s %s%s: IF %s THEN %s — applies when %s — endpoints: %s — cite: %s%s'%(c['priority'],c['record_id'],c['state'],(' grade='+c['grade']) if c.get('grade') else '',rp(c['predicate']),c['effect'],rp(c['applicability']),c['endpoints'],c['citation'],(' — alternatives: '+'; '.join('%s: %s'%(k,rp(v)) for k,v in c['alternatives'].items())) if c.get('alternatives') else ''))
            else:
                L.append('- BLOCKED %s %s/%s factor=%s — cite: %s'%(c['record_id'],c['state'],c['blocker_code'],c['factor'],c['citation']))
        if p['non_gating_record_ids']:L.append('- Non-gating (kept, not evaluated): %s'%', '.join(p['non_gating_record_ids']))
        if p['non_resolving_record_ids']:L.append('- Non-resolving evidence (never resolves): %s'%', '.join(p['non_resolving_record_ids']))
        L.append('')
(A/'EVALUATION_SPEC.md').write_text('\n'.join(L)+'\n')
print('docs ok')
