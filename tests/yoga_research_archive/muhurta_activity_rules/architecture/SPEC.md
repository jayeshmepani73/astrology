# Activity-specific Hindu muhurta — frozen pass-two EXTRACT architecture 2.0.0

## 0. Subject / mode / shape / format / assumptions

**Subject:** source-faithful activity-specific muhurta and associated ritual/documentary prescriptions, as actually present in the frozen local pass-two corpus. **Mode: EXTRACT, not BUILD.** The engineering envelope is T3; source interpretations remain T2 here. Source gaps are never repaired by a demand for ALLOW.

**Shape:** frozen bytes/provenance → disjoint source-bundle and active-evidence ledgers → explicit witness/optional selection → applicability → bounded predicates → evidenced exceptions in WITH/WITHOUT modes → scoped result and comparison. Every classifier returns `RESULT(status, valid, computed_value, reason)`. No production Python/Dart engine, ephemeris or date generator is supplied; `validate.py` is a local bounded interpreter/fixture validator only.

**Verified counts:** 59 activities; **462 original source records = 21 excluded source bundles + 441 active evidence records**. The active ledger comprises **246 source-tagged atomic_condition records + 195 other active evidence/guardrail records**. It is false to call all 441 atomic religious rules. Exactly **82 split children** replace the 21 parents in evaluation; full parent payload/context is retained as provenance. Formalization partition: **53 complete bounded clause models + 4 partial models + 384 fully unresolved active records = 441**, plus the 21 excluded bundles = 462. “Complete clause” does not mean complete activity or independently verified scripture.

Coverage: **46 factors × 59 activities = 2,714 cells**. All 17 source window profiles are retained. Eight priority canonical IDs distinguish new/old/return house entry; contracts receives supplemental elaboration. Chhathi now has **12 records**, not zero/all-unknown; contracts has **21**. Chhathi's day6, day21, monthly Shashthi, customary day6/7, first-yama/pradosha, ritual representation/location and deity identity remain separate.

**Input authority:** `frozen_pass2/FROZEN_MANIFEST.json` hashes 369 captured input files; `manifest.json` identifies its fingerprint and capture time (IST). Reported repo revision **7ee68bd is not independently verified**. Build reads only frozen pass-two inputs, never a changing pass-three file. Any newly added/modified/missing live input is listed in `observed_source_changes.json` and the validation report; drift is diagnostic, never silently imported. Pass-one architecture is preserved at `../architecture_pass1_backup_20261107/`, including its own original snapshot, without recursive architecture snapshots.

Frozen `pass2_windows.py` and `finalize_pass2.py` were inspected. The former hardcodes shared output paths; the latter imports `pass2_update` and rewrites research exports. **Neither was executed.** Their actual frozen JSON outputs were used; no regeneration/sandbox was needed. First-pass generators were not run. No repository, research source input, external message, publication or push was changed.

Style-only check: a local filename search found Ekadashi implementation/test files, but no Ekadashi specification among searched workspace/research filenames. No Ekadashi domain implementation was opened or borrowed.

### Evidence and verification boundary

Supplied status counts across all 462 records: **P 288, T 161, W 4, O 9**. Source classes: **jyotisha 326, smriti 73, nibandha 50, shruti 5, purana 7, custom 1**. These counts were recomputed from actual payloads. P/T/etc., source_class, text_type, witness relationships, scans, quotes, locators, changes and supersedes fields are preserved, not trusted as independent verification. **Independent primary-text/edition verifications in this run: ZERO.** Hashing an image or checking a supplied image path exists is not visually reading its religious meaning. Raman's new T assertions are no longer incorrectly blocked as OCR, but are not promoted to independently verified T0.

T0 = directly read primary evidence; T1 = necessary inference; T2 = mediated/secondary/commentarial evidence; T3 = engineering convention; T4 = contested relation. All domain predicates here derive from the supplied corpus interpretations at T2, even when its author reports scan verification. Computation and transport policies are T3. Conflicts carry T4 relation labels without upgrading either witness.

### Result contract and precision

Statuses: INVALID_INPUT, NOT_SELECTED, UNKNOWN, NOT_APPLICABLE, FORBID, ALLOW, SATISFIED, RECOMMENDED, ORDINARY, DISFAVOURED, EXEMPTION_DECLARED, PASS, CANCELLED, COMPUTED, UNCHANGED, DIFFERENT.

- `valid=TRUE`: bounded PASS/ALLOW/SATISFIED/RECOMMENDED/COMPUTED; **not** universal religious permission. FALSE: FORBID/INVALID_INPUT. NULL: all other states, including UNKNOWN and CANCELLED.
- `computed_value` includes entity ID, named terminal path, assessment scope, original and active forbid signals, unknowns, exact values, child results, applied/pending exception IDs, and `universal_activity_verdict=UNKNOWN`.
- Scope is SOURCE_CLAUSE_ONLY, SOURCE_PROFILE_LOCAL, FULL_ACTIVITY, WINDOW_DEFINITION, MODE_COMPARISON or CANDIDATE_COMPARISON. A profile-local ALLOW must not be relabelled full-activity ALLOW. All 59 full-activity completeness/ALLOW/FORBID flags remain FALSE.
- `reason` is an ordered cited chain. Root ID is `entity_id + terminal_path`; the **(status, root reason ID)** pair uniquely identifies a terminal path per entity. Status names alone are intentionally shared. Children retain the base prohibition, parent pointers, suppressed candidate, source status/class, exact citation and trigger diagnostics. Root and child IDs may recur across repeated evaluations of the same path; that is stable identity, not a collision between distinct paths.
- NONE/null fallbacks are named where engineering-defined. Absent observations are NOT_PROVIDED, explicit NULL is UNKNOWN; both abstain and are distinguished in diagnostics. A source's missing religious fallback is not silently replaced with permission.

**Exact values:** no float, rounding, epsilon, modulo repair or numeric-string coercion. JSON integers are bounded to ±9,007,199,254,740,991 for Python/Dart/web-safe transport. Greater precision uses `numerator` and positive `denominator` integer strings, parsed as Python integers/Dart BigInt; compare by cross multiplication. Never convert to double. Semantic helper validation rejects integral floats too (JSON Schema alone may regard 360.0 as an integer).

Named T3 transport constants: `SAFE_INTEGER_ABS_MAX=9007199254740991`, `TITHI_ORDINAL_MIN=1`, `TITHI_ORDINAL_MAX=15`, `FIRST_INDEX=ZERO`, `INDEX_STEP=ONE`. Tithi numbering is explicitly day-in-paksha input, not a Gregorian calculation. Birth-relative/pregnancy month ordinals are externally supplied; birth-inclusive/sunrise/month endpoints remain unknown. Zero can be a valid exact time origin, but is invalid as a tithi ordinal. Negative epoch-relative times are valid if durations are positive; negative ordinals and zero/negative durations are malformed, not religious rejections.

## 1. Numbered justified priorities, matching execution

1. **Freeze before interpretation.** Hashing and a coherent count/cross-link audit precede normalization so pass-three additions cannot silently alter results. Capture is a set of exact file byte snapshots, not a claim of a transactional filesystem or git snapshot.
2. **Validate all diagnostics before terminal INVALID_INPUT.** This engineering terminal outranks predicate evaluation; malformed category/selection/quantity is not astrology. Return immediately after collecting validation errors, never after the first local religious prohibition.
3. **Exclude provenance bundles before active evaluation.** Child replacements inherit all raw context but do not count the parent again or imply sibling requirements are satisfied.
4. **Apply explicit optional/source selection before applicability/predicates.** Boolean flags control the two evidenced exceptions, secondary windows, inferred durmuhurta, engineering endpoints and local permission reporting. `disabled_rule_ids` is an additional T3 evaluation mask, not a declaration that scripture makes a rule optional.
5. **Evaluate applicability before condition/effect.** Unknown rite/stage/custom/namespace yields UNKNOWN; proven differing stage yields NOT_APPLICABLE. Modern sagai is not automatically kanya-varana; monthly Shashthi is not neonatal Chhathi.
6. **Collect all children before reducing predicate truth.** This order preserves missing/unknown diagnostics even when a disjunction is already true or conjunction already false. All predicates in an active scope are evaluated without source-search backtracking.
7. **Evaluate base source effect, then named exact exceptions.** WITH applies only evidenced target+scope+trigger edges; WITHOUT retains the base restriction while reporting skipped exceptions. Do not skip a mixed apavada record wholesale.
8. **Aggregate without invented completeness or precedence.** Retain local positive/negative signals and every factor gap; all full activities remain UNKNOWN. Witness options are not merged into a universal whitelist. Window definitions never fill absent activity rules.
9. **Compare modes/candidates last.** A real mode difference names its applied source edge. A candidate comparison retains both reason chains and NULL preferred candidate; it does not rank traditions or infer religious priority.

This is engineering work/execution order, not a religious hierarchy of factors. Original source record order remains reversible. Full text ordering and conflict precedence unresolved in the corpus remain unresolved here.

## 2. Evidence table, exact preservation and supported classifications

| Set | Tier / source claim | Basis and limit |
|---|---|---|
| 462 source records | T2 here; original P/T/W/O retained | Entire raw records and exact pointers; no new primary verification. |
| 21 source bundles | Provenance only | Parent children lists and full context retained; excluded from 441 active ledger and predicate counts. |
| 53 bounded complete clause models | T2 | Explicit supplied categorical predicates/effects; no claim of complete muhurta or original-source collation. |
| 4 partial models | T2 plus EXTRACT gap | Numeric/weekday negative clauses preserved; residual source conditions UNKNOWN. Known forbid signal remains visible. |
| 384 fully unresolved active records | T2, abstention | Natural-language category, scope, relative frame, endpoints or effect cannot safely be formalized. Documentary fields/deity identity are not election filters. |
| 2 executable exception edges | T2 supplied target/trigger | Raman movable lagna unless Taurus navamsha; Raman ordinary short journey/favourable tara exempts its arithmetic panchaka only. |
| 17 windows | T2 supplied profiles, T3 arithmetic | 8 exact-bound formulas; 6 further partial/mapping/arithmetic models; 3 unresolved algorithms. Endpoints all UNKNOWN unless explicit T3 option. |
| 32 selectable variant groups | T4 relation | 21 retained pass-one groups plus 11 pass-two additions; raw new register and original corpus retained. No automatic conflict resolution. |
| Schema, optional flags, path IDs, rational transport | T3 | Engineering only, not scripture. |
| Newly primary-verified T0/T1 domain rules | None | No fabricated verification or missing religious threshold. |

`RULE_APPENDIX.md` covers **every source record**, including excluded bundles, actual supplied citation, source class/status, interpretation, parent, formalization, gaps and exception edges. `normalized_corpus.json` retains full raw payloads, source pointer and context; exact roundtrip reconstructs `frozen_pass2/rules.json`. `coverage.json` shows all 2,714 cells with disjoint active IDs and provenance bundle IDs. A means indexed evidence, never completeness/executability. Primary-tag coverage does not claim full indexing of composite conditions.

### What can actually return a sourced local verdict?

- **Chhathi:** CHHATHI_SHASHTHI_PUJA-005 ALLOW applies only to its explicit customary day6/7 choice, with canonical neonatal stage and chosen custom day supplied. -009 ALLOW applies only to its stated representation alternatives. Other dates/objects do not acquire an invented FORBID complement. -001/-004 day6 and -003 monthly Shukla6 are requirements, not full election approvals. First-yama/pradosha definitions and birth-day counting still lack numerical endpoints.
- **Vivah:** local explicit tithi/weekday/Abhijit/source-list prohibitions can return FORBID; favourable/middling/disfavoured distinctions remain different effects. Printed Raman Dhruva is preserved, not repaired to Vaidhriti. No full 46-factor marriage approval/rejection is asserted.
- **Travel/Disha Shool:** the four pass-two children now explicitly say weekday **OR** named star. Each is executable within its selected direction. The old compound parent is excluded, not counted or evaluated again. All-direction stars are not silently treated as universal shula cancellation. Remainder-based Raman travel panchaka is conditional on a supplied explicitly named profile/remainder, not a derived astronomical truth.
- **Simanta:** named school month/fortnight/eligibility requirements and explicit weekday prohibitions are executable as bounded clauses. Schools (fourth/seventh, 4/6/8, 5/7, first-pregnancy/prior-pumsavana) are not blended. Month endpoints/strength/class conditions remain unresolved.
- **New house entry:** a local movable-lagna base prohibition and its Taurus-navamsha exception are executable; full sibling/MC/natal/combustion requirements remain distinct. Old/emergency and return-entry are not automatic extensions of the new-house profile.
- **Sagai:** no complete bounded classifier safely supplied; stage mapping/class cross-reference and “auspicious day” remain UNKNOWN.
- **Contracts:** Mercury hora for written-agreement finalization and sandhana/purchase/sale recommendations are scoped RECOMMENDED, never a universal signing-time ALLOW. Yajnavalkya documentary recording/procedure is not an election filter.
- **All other activities:** every record retained; only explicitly modeled IDs are executable. A source tag or newly downloaded text does not imply elaboration.

## 3. Full universal PSEUDOCODE and algorithm contract

The pseudocode has no braces/types/arbitrary expressions. Named collection primitives implement exact iteration and data retrieval only. Membership arrays and window sequences are source data, **not verdict-dispatch lookup tables or religious priority tables**. The executable AST is limited to MEMBER, EQ_FIELDS, ALL and ANY. Source formula strings are never evaluated. Python/Dart implementations can translate this envelope without importing a real-code implementation from this document.

### 3.1 Input and selection

```
FUNCTION PREPARE_INPUT(request, config)
    # P1 gather all malformed/identifier/selection errors; P2 produce prepared input. P1 outranks P2 because invalid transport has no religious meaning.
    SET diagnostics TO VALIDATE_SCHEMA_AND_REGISTERED_FACTS(request, config)
    SET input_valid TO diagnostics IS EMPTY
    RETURN PREPARED(input_valid, request, config, diagnostics)
END FUNCTION

FUNCTION SELECT_RECORD(record, config)
    # P1 exclude bundles; P2 explicit evaluation mask; P3 witness/variant mask. P1 precedes P2 to prevent double-counting irrespective of user switches.
    SET is_bundle TO record.excluded_from_active_ledger
    SET disabled_explicitly TO CONTAINS(config.disabled_rule_ids, record.id)
    SET chosen_option_rejects TO VARIANT_MASK_REJECTS(record.id, config.tradition_selection)
    SET rejected_by_selection TO disabled_explicitly OR chosen_option_rejects
    IF is_bundle THEN
        SET selected TO FALSE
        SET reason_code TO T02_BUNDLE_EXCLUDED
    ELSE IF rejected_by_selection THEN
        SET selected TO FALSE
        SET reason_code TO T03_RULE_DISABLED
    ELSE
        SET selected TO TRUE
        SET reason_code TO SELECTED
    END IF
    RETURN SELECTION(selected, reason_code)
END FUNCTION

FUNCTION READ_FACT(facts, field)
    # P1 distinguish missing; P2 explicit null; P3 known exact data. Earlier states prevent coercing zero/false/empty into missing.
    SET present TO CONTAINS(facts.keys, field)
    IF NOT present THEN
        RETURN FACT(NOT_PROVIDED, NULL)
    ELSE IF LOOKUP(facts, field) IS NULL THEN
        RETURN FACT(UNKNOWN, NULL)
    ELSE
        RETURN FACT(KNOWN, LOOKUP(facts, field))
    END IF
END FUNCTION
```

VALIDATE_SCHEMA_AND_REGISTERED_FACTS gathers all errors: unknown activity/target/variant, non-Boolean optional flag, unsupported category/type, unsafe integer/float, rational denominator zero, invalid ordinal/index, nonpositive duration and empty required sets. An unregistered observational field is retained but cannot become an executable predicate field. Stage facts are canonical source-stage labels, not automatic modern-name mappings. Missing data is UNKNOWN rather than malformed unless the transport itself is invalid.

VARIANT_MASK_REJECTS checks explicit group options. ALL_UNRESOLVED preserves competing evidence without union/intersection/ranking. Bundles selected by provenance options are converted only to their declared active children; internal quoted-authority options may remain non-runnable labels. No inferred jurisdiction/state mapping or hidden regional defaults.

### 3.2 Deterministic predicates and effects

```
FUNCTION EVALUATE_PREDICATE(node, facts)
    # P1 collect all relevant facts/children; P2 reduce truth; P3 return diagnostics. P1 precedes P2 so a known branch never erases unknown children.
    SET diagnostics TO EMPTY_LIST
    SET truth TO UNKNOWN
    SET is_member TO node.op = MEMBER
    SET is_field_equality TO node.op = EQ_FIELDS
    SET is_any TO node.op = ANY
    SET is_all TO node.op = ALL
    SET is_composite TO is_any OR is_all
    IF is_member THEN
        SET fact TO READ_FACT(facts, node.field)
        SET known TO fact.state = KNOWN
        IF known THEN
            SET truth TO EXACT_TYPED_MEMBER(fact.value, node.values)
        ELSE
            APPEND MISSING_OR_UNKNOWN_FACT(fact, node.field) TO diagnostics
        END IF
    ELSE IF is_field_equality THEN
        SET left TO READ_FACT(facts, node.left)
        SET right TO READ_FACT(facts, node.right)
        SET both_known TO left.state = KNOWN AND right.state = KNOWN
        IF both_known THEN
            SET truth TO EXACT_TYPED_EQUAL(left.value, right.value)
        ELSE
            APPEND UNKNOWN_EQUALITY_INPUTS TO diagnostics
        END IF
    ELSE IF is_composite THEN
        SET children TO EVALUATE_EVERY_CHILD_IN_ORDER(node.args, facts)
        APPEND_ALL ALL_CHILD_DIAGNOSTICS(children) TO diagnostics
        SET any_true TO ANY_CHILD_TRUE(children)
        SET any_false TO ANY_CHILD_FALSE(children)
        SET any_unknown TO ANY_CHILD_UNKNOWN(children)
        IF is_any THEN
            IF any_true THEN
                SET truth TO TRUE
            ELSE IF any_unknown THEN
                SET truth TO UNKNOWN
            ELSE
                SET truth TO FALSE
            END IF
        ELSE
            IF any_false THEN
                SET truth TO FALSE
            ELSE IF any_unknown THEN
                SET truth TO UNKNOWN
            ELSE
                SET truth TO TRUE
            END IF
        END IF
    ELSE
        APPEND UNSUPPORTED_PREDICATE_NODE TO diagnostics
    END IF
    RETURN PREDICATE_RESULT(truth, diagnostics)
END FUNCTION

FUNCTION EVALUATE_RECORD(record, facts, mode, config)
    # P1 validation/selection; P2 applicability; P3 predicate/effect; P4 exact exception edges. Each earlier gate prevents inventing scope or executing rejected evidence.
    SET diagnostics TO VALIDATE_RECORD_REQUEST(record.id, facts, mode, config)
    SET invalid TO diagnostics IS NOT EMPTY
    IF invalid THEN
        RETURN TERMINAL(record.id, T01_INVALID_INPUT, INVALID_INPUT, FALSE, diagnostics)
    END IF
    SET selection TO SELECT_RECORD(record, config)
    IF NOT selection.selected THEN
        RETURN TERMINAL(record.id, selection.reason_code, NOT_SELECTED, NULL, SOURCE_REASONS(record))
    END IF
    SET scope TO EVALUATE_OPTIONAL_APPLICABILITY(record.applicability, facts)
    SET scope_unknown TO scope.truth = UNKNOWN
    SET outside_scope TO scope.truth = FALSE
    IF scope_unknown THEN
        RETURN TERMINAL(record.id, T04_SCOPE_UNKNOWN, UNKNOWN, NULL, scope.reasons)
    ELSE IF outside_scope THEN
        RETURN TERMINAL(record.id, T05_OUTSIDE_SCOPE, NOT_APPLICABLE, NULL, scope.reasons)
    END IF
    SET unformalized TO record.predicate IS NULL
    IF unformalized THEN
        RETURN TERMINAL(record.id, T06_UNFORMALIZED, UNKNOWN, NULL, record.limitations)
    END IF
    SET condition TO EVALUATE_PREDICATE(record.predicate, facts)
    SET condition_unknown TO condition.truth = UNKNOWN
    IF condition_unknown THEN
        RETURN TERMINAL(record.id, T07_PREDICATE_UNKNOWN, UNKNOWN, NULL, condition.diagnostics)
    END IF
    SET matches TO condition.truth = TRUE
    SET is_forbid TO record.effect = FORBID
    SET is_allow TO record.effect = ALLOW
    SET is_requirement TO record.effect = REQUIRE
    SET is_recommendation TO record.effect = RECOMMEND
    SET is_ordinary TO record.effect = ORDINARY
    SET is_disfavour TO record.effect = DISFAVOUR
    SET is_exemption_declaration TO record.effect = EXEMPTION_DECLARATION
    SET forbid_matches TO matches AND is_forbid
    SET allow_matches TO matches AND is_allow
    SET requirement_matches TO matches AND is_requirement
    SET recommendation_matches TO matches AND is_recommendation
    SET ordinary_matches TO matches AND is_ordinary
    SET disfavour_matches TO matches AND is_disfavour
    SET exemption_matches TO matches AND is_exemption_declaration
    SET forbid_misses TO NOT matches AND is_forbid
    IF forbid_matches THEN
        SET base TO TERMINAL(record.id, T08_FORBID_MATCH, FORBID, FALSE, SOURCE_REASONS(record))
    ELSE IF allow_matches THEN
        SET base TO EXPLICIT_LOCAL_PERMISSION_OR_DISABLED(record, config.optional_flags.enable_profile_local_permissions)
    ELSE IF requirement_matches THEN
        SET base TO TERMINAL(record.id, T10_REQUIRE_MATCH, SATISFIED, TRUE, SOURCE_REASONS(record))
    ELSE IF recommendation_matches THEN
        SET base TO TERMINAL(record.id, T11_RECOMMEND_MATCH, RECOMMENDED, TRUE, SOURCE_REASONS(record))
    ELSE IF ordinary_matches THEN
        SET base TO TERMINAL(record.id, T12_ORDINARY_MATCH, ORDINARY, NULL, SOURCE_REASONS(record))
    ELSE IF disfavour_matches THEN
        SET base TO TERMINAL(record.id, T13_DISFAVOUR_MATCH, DISFAVOURED, NULL, SOURCE_REASONS(record))
    ELSE IF exemption_matches THEN
        SET base TO TERMINAL(record.id, T14_EXEMPTION_DECLARED, EXEMPTION_DECLARED, NULL, SOURCE_REASONS(record))
    ELSE IF forbid_misses THEN
        SET base TO TERMINAL(record.id, T15_FORBID_MISS, PASS, TRUE, SOURCE_REASONS(record))
    ELSE
        SET base TO TERMINAL(record.id, T16_POSITIVE_MISS, UNKNOWN, NULL, NO_INVENTED_COMPLEMENT)
    END IF
    SET base.computed_value.values.predicate_truth TO condition.truth
    SET exceptions TO APPLY_CANCELLATIONS(record, base, facts, mode, config)
    SET partial TO record.formalization = PARTIAL
    SET exception_changed_outcome TO exceptions.has_applied_edge OR exceptions.has_pending_edge
    IF exception_changed_outcome THEN
        RETURN exceptions.result
    ELSE IF partial THEN
        RETURN PARTIAL_RESULT_WITH_KNOWN_SIGNALS(record, base, condition.diagnostics)
    ELSE
        RETURN base
    END IF
END FUNCTION
```

All TERMINAL/PARTIAL/permission constructors return the four-field RESULT, populate required payload fields and actual citations/pointers, and retain ordered diagnostics. An unknown positive complement is not a missing known predicate truth: `predicate_truth=FALSE` and the source effect remain in the payload. A requirement nonmatch is not silently translated into a religious FORBID; the known failure to satisfy that stated condition is retained. FALSE OR UNKNOWN → UNKNOWN; TRUE OR UNKNOWN → TRUE with unknown diagnostics retained. FALSE AND UNKNOWN → FALSE with diagnostics retained. Empty AST sets/conjunctions are malformed, never vacuous ALLOW.

No early RETURN after a genuine local forbid occurs before its exact later exceptions. Early validation/selection/scope returns are engineering terminal paths, not invented religious precedence. Entire activity evaluation still visits all active records and factors.

### 3.3 Named constants and boundaries

Sourced MEMBER sets live in normalized predicates, with source IDs: VIVAH-002 values 4/9/14 and explicit amavasya; Raman marriage child sets; TRAVEL-003 direction-specific weekday/star sets; Chhathi birth-relative day6/7 and custom equality. They are source data, not global constants applicable to every activity. VIVAH-011-C01 uses Krishna ordinals 11–14 OR explicitly supplied amavasya; it does not guess a phase endpoint from ordinal15.

| Check | Boundary semantics |
|---|---|
| All categorical MEMBER/EQ_FIELDS checks | Exact discrete equality; not open/closed real intervals. No unlisted value implies a religious ban. |
| Input tithi ordinal | Closed T3 transport range [1,15]. |
| Birth/pregnancy ordinal matches | Exact ordinal equality only; underlying birth-inclusive/sunrise/month interval conventions UNKNOWN. |
| Window arithmetic | Exact lower/upper bounds derived from source formula and supplied anchors. **All 17 source endpoint-convention fields remain UNKNOWN.** |
| Window strict interior/outside | Membership known away from endpoints; computed window membership still not auspiciousness. |
| Exact window endpoint | UNKNOWN by default; no epsilon or guessed overlap rule. |
| Optional `use_engineering_half_open_endpoints=TRUE` | Explicit **T3** [start,end), never attributed to source. |
| Raman varjyam WINDOW-016 | Printed values retained, including generic Uttara and NULL Uttarabhadra; no repaired subtype or invented proportional model. |
| Panchaka indexing | Arithmetic supplied indices may compute exactly; tithi/month convention remains UNKNOWN. A computed remainder is not automatically a verified activity predicate input. |

Potential mixed source/engineering boundary policies are explicitly tagged; comparison cannot infer a universal overlap hierarchy. Night yama, pradosha, lunar/solar months, pregnancy month endpoints, combustion orbs, Bhadra face/tail and unknown exception intervals remain unknown.

### 3.4 Explicit optional Boolean flags and evidenced override edges

Config flags: `apply_newentry_navamsha_exception`, `apply_short_travel_panchaka_exception`, `enable_modern_secondary_windows`, `enable_inferred_durmuhurta_indices`, `use_engineering_half_open_endpoints`, `enable_profile_local_permissions`. Every flag has an explicit Boolean value. Default half-open and inferred durmuhurta switches are FALSE; no hidden source fallback. BOTH cancellation modes are always reportable.

Exactly two edges are executable:

1. **EX-RAMAN-NEWENTRY-NAVAMSHA:** GRIHA_PRAVESH_NEW-007-C03 movable-lagna prohibition → same clause only; trigger `navamsha.sign=Taurus`. Source child itself says “unless”. Other parent siblings and MC restrictions remain unaffected.
2. **EX-RAMAN-SHORT-TRAVEL-PANCHAKA:** TRAVEL-014 → TRAVEL-012 Chora arithmetic-panchaka prohibition; trigger ordinary_short_journey AND favourable tara. Same Raman WINDOW-017 family. No cancellation of shula, natal-star disapproval, varjyam, death-context panchaka or full travel rules.

```
FUNCTION APPLY_CANCELLATIONS(record, base, facts, mode, config)
    # P1 preserve base; P2 collect each exact trigger; P3 suppress only exact target. P1 precedes P3 so a later override never erases earlier evidence.
    SET children TO LIST(base)
    SET applied TO EMPTY_LIST
    SET pending TO EMPTY_LIST
    SET with_mode TO mode = WITH_CANCELLATIONS
    SET base_forbids TO base.computed_value.known_forbid
    SET edges TO EXACT_EDGES_TARGETING(record.id)
    SET index TO FIRST_INDEX
    WHILE index < COUNT(edges)
        SET edge TO LOOKUP(edges, index)
        SET enabled TO LOOKUP(config.optional_flags, edge.optional_flag)
        SET trigger TO EVALUATE_PREDICATE(edge.trigger, facts)
        SET trigger_true TO trigger.truth = TRUE
        SET trigger_unknown TO trigger.truth = UNKNOWN
        SET can_apply TO with_mode AND enabled AND base_forbids AND trigger_true
        SET can_negate_but_unknown TO with_mode AND enabled AND base_forbids AND trigger_unknown
        SET skipped TO NOT with_mode OR NOT enabled
        IF skipped THEN
            APPEND SKIPPED_EXCEPTION_REASON(edge, trigger.diagnostics) TO children
        ELSE IF can_apply THEN
            APPEND edge.id TO applied
            APPEND EXACT_TARGET_CANCELLED_REASON(edge) TO children
        ELSE IF can_negate_but_unknown THEN
            APPEND edge.id TO pending
            APPEND PENDING_EXCEPTION_REASON(edge, trigger.diagnostics) TO children
        ELSE
            APPEND KNOWN_NONAPPLYING_EXCEPTION_DIAGNOSTIC(edge) TO children
        END IF
        SET index TO NEXT(index)
    END WHILE
    SET has_applied TO COUNT(applied) > ZERO
    SET has_pending TO COUNT(pending) > ZERO
    IF has_applied THEN
        SET answer TO TERMINAL_WITH_CHILDREN(record.id, T19_EXACT_TARGET_CANCELLED, CANCELLED, NULL, children)
        SET answer.computed_value.active_forbid TO FALSE
    ELSE IF has_pending THEN
        SET answer TO TERMINAL_WITH_CHILDREN(record.id, T18_EXCEPTION_PENDING, UNKNOWN, NULL, children)
        SET answer.computed_value.active_forbid TO base_forbids
    ELSE
        SET answer TO base
        APPEND_ALL EXTRA_EXCEPTION_REASONS(children) TO answer.reason
    END IF
    RETURN EXCEPTION_REPORT(answer, has_applied, has_pending, applied, pending)
END FUNCTION
```

Unknown trigger can negate a known restriction, so WITH returns UNKNOWN while retaining `known_forbid=TRUE` and pending/active signal. WITHOUT retains base FORBID and a skipped-exception reason. A cancellation means that named prohibition is suppressed, not an ALLOW. No cancellation-of-cancellation, transitive override or global priority is inferred. Other named candidates remain unresolved in the appendix: simanta/annaprashana month-prescribed asta, old-entry exemptions, royal same-day return, godhuli and benefic placement, DS difficulty clauses, yajna chakras. No exact missing target is invented.

### 3.5 Source windows — exact algorithms, not approval codes

Named sourced arithmetic constants: `DAY_EIGHTHS=8`, `HORA_PARTS_PER_HALF=12`, `DAY_MUHURTAS=15`, `NIGHT_MUHURTAS=15`, `ABHIJIT_START_PART=7`, `ABHIJIT_END_PART=8`, `VARJYAM_NORMALIZER=60`, `VARJYAM_DURATION_COEFFICIENT=4`, `PANChAKA_MODULUS=9`. Hora cycle length and source arrays are explicit frozen data; weekday names are translated by a declared T3 naming adapter, not geographical inference. All calculations use exact rationals.

```
FUNCTION COMPUTE_WINDOW(profile, facts, config)
    # P1 validate anchors/categories; P2 compute exact source definition; P3 assess endpoint/membership separately. P2 precedes P3 so boundary uncertainty does not lose known bounds.
    SET invalid TO WINDOW_INPUT_INVALID(profile, facts, config)
    IF invalid THEN
        RETURN WINDOW_INVALID_RESULT(profile)
    END IF
    SET modern_secondary TO SOURCE_IS_MODERN_SECONDARY(profile)
    SET secondary_disabled TO modern_secondary AND NOT config.optional_flags.enable_modern_secondary_windows
    IF secondary_disabled THEN
        RETURN WINDOW_NOT_SELECTED_RESULT(profile, T03_RULE_DISABLED)
    END IF
    SET inputs_missing TO WINDOW_REQUIRED_FACTS_UNKNOWN(profile, facts)
    IF inputs_missing THEN
        RETURN WINDOW_MISSING_RESULT(profile)
    END IF
    SET is_eighth_profile TO IS_PROFILE(profile, WINDOW_001) OR IS_PROFILE(profile, WINDOW_002) OR IS_PROFILE(profile, WINDOW_003)
    SET is_choghadiya TO IS_PROFILE(profile, WINDOW_004)
    SET is_subwindows TO IS_PROFILE(profile, WINDOW_005)
    SET is_hora TO IS_PROFILE(profile, WINDOW_006)
    SET is_abhijit TO IS_PROFILE(profile, WINDOW_007)
    SET is_mc_varjyam TO IS_PROFILE(profile, WINDOW_008)
    SET is_durmuhurta TO IS_PROFILE(profile, WINDOW_009)
    SET is_shula_map TO IS_PROFILE(profile, WINDOW_010)
    SET is_unresolved TO IS_PROFILE(profile, WINDOW_011) OR IS_PROFILE(profile, WINDOW_015) OR IS_PROFILE(profile, WINDOW_016)
    SET is_moon_abode TO IS_PROFILE(profile, WINDOW_012)
    SET is_bhadra_loka TO IS_PROFILE(profile, WINDOW_013)
    SET is_pushkara TO IS_PROFILE(profile, WINDOW_014)
    SET is_panchaka_arithmetic TO IS_PROFILE(profile, WINDOW_017)
    IF is_eighth_profile THEN
        SET bounds TO SOURCE_DAY_EIGHTH_BOUNDS(profile, facts)
    ELSE IF is_choghadiya THEN
        SET bounds TO EVERY_SOURCE_DAY_AND_NIGHT_EIGHTH(profile, facts)
    ELSE IF is_subwindows THEN
        SET bounds TO ALL_MARKED_VAAR_KAAL_RATRI_POSITIONS(profile, facts)
    ELSE IF is_hora THEN
        SET bounds TO CONTINUOUS_SOURCE_HORA_CYCLE(profile, facts)
    ELSE IF is_abhijit THEN
        SET bounds TO EIGHTH_OF_FIFTEEN_DAY_PARTS(profile, facts)
    ELSE IF is_mc_varjyam THEN
        SET bounds TO MC_STAR_OFFSET_AND_DURATION(profile, facts)
    ELSE IF is_durmuhurta THEN
        SET bounds TO KNOWN_NAMED_INDICES_OR_UNKNOWN(profile, facts, config.optional_flags.enable_inferred_durmuhurta_indices)
    ELSE IF is_shula_map THEN
        RETURN WINDOW_ABSOLUTE_DIRECTION_MARKERS(profile, facts)
    ELSE IF is_moon_abode THEN
        RETURN WINDOW_ABSOLUTE_MOON_DIRECTION(profile, facts)
    ELSE IF is_bhadra_loka THEN
        RETURN WINDOW_LOKA_MAPPING_ONLY(profile, facts)
    ELSE IF is_pushkara THEN
        RETURN SOURCE_COMBINATION_CLASSIFIER(profile, facts)
    ELSE IF is_panchaka_arithmetic THEN
        RETURN ARITHMETIC_ONLY_REMAINDER_WITH_INDEX_WARNING(profile, facts)
    ELSE IF is_unresolved THEN
        RETURN UNRESOLVED_WINDOW_RESULT(profile)
    ELSE
        RETURN UNKNOWN_WINDOW_ID_RESULT(profile)
    END IF
    RETURN ASSESS_WINDOW_MEMBERSHIP_WITHOUT_ACTIVITY_VERDICT(profile, bounds, facts, config)
END FUNCTION
```

The named formula primitives above are fully defined by these equations/data paths, never by evaluating a formula string:

- WINDOW-001/002/003: D = sunset − sunrise; i = selected 1-based source weekday segment; start = sunrise + (i−ONE)×D/DAY_EIGHTHS; end = sunrise + i×D/DAY_EIGHTHS. Arrays remain separate source profiles, daytime only.
- WINDOW-004: each source day row has eight names on [rise,set] and each night row eight on [set,nextRise], with exact segment bounds. No fixed 90-minute assumption.
- WINDOW-005: apply the same eighth bounds to every VaarVela/KaalVela/KaalRatri position. Preserve Saturday's two KaalVela and two KaalRatri positions; do not collapse them.
- WINDOW-006: twelve unequal daytime and twelve unequal nighttime intervals; first source planet is weekday lord; source cycle continues across ordinal12 at sunset, not reset. Source cycle is Sun, Venus, Mercury, Moon, Saturn, Jupiter, Mars. The naming adapter maps the seven explicitly named weekdays to their conventional named lord; no muhurta hierarchy is inferred from it.
- WINDOW-007: start = rise + ABHIJIT_START_PART×D/DAY_MUHURTAS; end = rise + ABHIJIT_END_PART×D/DAY_MUHURTAS. Wednesday and activity suitability remain separate cited rule checks, not properties of arithmetic. Abhijit star is a different namespace.
- WINDOW-008: L = starEnd − starStart; start = starStart + coefficient×L/VARJYAM_NORMALIZER; end = start + VARJYAM_DURATION_COEFFICIENT×L/VARJYAM_NORMALIZER. Read the exact 27-key source offset table; no spelling/subtype alias guessed. Offsets from Raman WINDOW-016 are never mixed in.
- WINDOW-009: day/night fifteenths and supplied named sequences. Inferred unambiguous indices require explicit Boolean opt-in; **Thursday remains UNKNOWN even when enabled** because Toya and quoted Narada differ. Source code with an index is not primary verification.
- WINDOW-010: separate weekday and star directional maps; source children explicitly provide OR conditions. No exception target inferred from map existence.
- WINDOW-011: unidentified/mediated yogini mapping, phase/index and orientation semantics incomplete; no executable travel verdict.
- WINDOW-012: absolute transit-Moon sign→direction map only, not natal strength or relative front/back judgement.
- WINDOW-013: absolute source Moon-sign→earth/heaven/underworld map only. Face/tail and alleged blanket footer conflict remain unresolved; not an activity approval.
- WINDOW-014: exact conjunction of stated tithi/weekday with TRI/DWI star membership. Return TRIPUSHKARA, DWIPUSHKARA or NONE marker; NONE is no combination, not auspicious permission.
- WINDOW-015: three panchaka namespaces remain separate and algorithmically unresolved.
- WINDOW-016: preserve printed Bharani4, generic Uttara1, Mula20, NULL Uttarabhadra and other values. No safe complete bound calculation because subtype/missing coefficient/ghati model/scaling remain unresolved.
- WINDOW-017: exact sum of four explicitly supplied indices modulo PANChAKA_MODULUS; return numeric sum/remainder and literal name. Source-example 13+1+9+6=29 → 2 is tested. Exact Krishna/month tithi indexing is unknown; never automatically turn this arithmetic into a religiously validated activity input.

```
FUNCTION ASSESS_WINDOW_MEMBERSHIP_WITHOUT_ACTIVITY_VERDICT(profile, bounds, facts, config)
    # P1 retain exact bounds; P2 detect exact endpoints; P3 test interior or explicit T3 half-open choice. P2 outranks P3 because no source endpoint default exists.
    SET instant TO READ_FACT(facts, time.instant)
    SET instant_known TO instant.state = KNOWN
    SET engineering_half_open TO config.optional_flags.use_engineering_half_open_endpoints
    SET on_endpoint TO EXACT_ENDPOINT_EQUALITY(bounds, instant)
    SET undecidable_endpoint TO instant_known AND on_endpoint AND NOT engineering_half_open
    IF NOT instant_known THEN
        RETURN BOUNDS_ONLY_RESULT(profile, bounds, T24_WINDOW_BOUNDS)
    ELSE IF undecidable_endpoint THEN
        RETURN UNKNOWN_ENDPOINT_RESULT(profile, bounds, T27_WINDOW_ENDPOINT_UNKNOWN)
    ELSE IF engineering_half_open THEN
        RETURN EXACT_HALF_OPEN_MEMBERSHIP_RESULT(profile, bounds, instant, T3)
    ELSE
        RETURN EXACT_STRICT_INTERIOR_OR_OUTSIDE_RESULT(profile, bounds, instant)
    END IF
END FUNCTION
```

All returned window results cite the frozen source definition, retain unresolved limitations, and never set universal permission. Numeric equality/endpoints use exact fractions, not tolerance.

### 3.6 Activity aggregation, source profiles and comparison

```
FUNCTION CLASSIFY_ACTIVITY(activity, facts, mode, config)
    # P1 terminal validation; P2 all active clauses; P3 all 46 factor gaps; P4 source-bounded aggregation. P3 precedes final status so no local signal masks missing coverage.
    SET diagnostics TO VALIDATE_ACTIVITY_REQUEST(activity, facts, mode, config)
    SET invalid TO diagnostics IS NOT EMPTY
    IF invalid THEN
        RETURN TERMINAL(activity.id, T01_INVALID_INPUT, INVALID_INPUT, FALSE, diagnostics)
    END IF
    SET local_results TO EVALUATE_ALL_ACTIVE_IDS_IN_ORIGINAL_ORDER(activity.active_ids, facts, mode, config)
    SET factor_gaps TO AUDIT_EVERY_FACTOR(activity.id)
    SET known_forbid TO ANY_KNOWN_FORBID(local_results)
    SET active_forbid TO ANY_ACTIVE_FORBID(local_results)
    SET unknowns TO CONCAT(factor_gaps, UNRESOLVED_PROFILE_AND_SCOPE_REASONS(local_results))
    RETURN RESULT(UNKNOWN, NULL, COMPLETE_INCOMPLETE_ACTIVITY_PAYLOAD(activity, known_forbid, active_forbid, local_results, unknowns), ALL_CITED_REASONS(local_results))
END FUNCTION

FUNCTION CLASSIFY_SOURCE_PROFILE(profile, facts, mode, config)
    # P1 selected exact source clause; P2 preserve its effect; P3 label bounded scope. P3 never widens the selected clause into a complete activity.
    SET local TO EVALUATE_RECORD(ONLY_DECLARED_COMPLETE_CLAUSE(profile), facts, mode, config)
    RETURN PROFILE_SCOPED_RESULT_WITH_SAME_EFFECT(profile, local)
END FUNCTION

FUNCTION EVALUATE_BOTH(entity, facts, level, config)
    # P1 WITHOUT; P2 WITH; P3 compare domain effects. Reporting order does not rank religious traditions.
    SET without TO EVALUATE_LEVEL(entity, facts, level, WITHOUT_CANCELLATIONS, config)
    SET with TO EVALUATE_LEVEL(entity, facts, level, WITH_CANCELLATIONS, config)
    RETURN COMPARE_RESULTS(entity, without, with)
END FUNCTION

FUNCTION COMPARE_RESULTS(entity, without, with)
    # P1 compare domain effects; P2 preserve both reason chains; P3 report named edges. P1 avoids mistaking mode-text differences for real verdict changes.
    SET same_effects TO EXACT_EQUAL(DOMAIN_EFFECTS(without), DOMAIN_EFFECTS(with))
    IF same_effects THEN
        RETURN MODE_RESULT(entity, T30_MODES_IDENTICAL, UNCHANGED, without, with)
    ELSE
        RETURN MODE_RESULT(entity, T31_MODES_DIFFERENT, DIFFERENT, without, with)
    END IF
END FUNCTION

FUNCTION COMPARE_CANDIDATES(left, right)
    # P1 preserve both chains; P2 compare observations; P3 abstain on ranking. P1 prevents discarding an inconvenient source variant.
    SET preferred_candidate TO NULL
    SET same_status TO left.status = right.status
    RETURN RESULT(UNKNOWN, NULL, UNRANKED_CANDIDATE_PAYLOAD(preferred_candidate, same_status, left, right), BOTH_CITED_CANDIDATE_REASONS(left, right))
END FUNCTION
```

DOMAIN_EFFECTS includes status, active prohibition and applied edge IDs (and local effects for activity comparisons), not cosmetic mode text. A full activity can remain UNKNOWN in both modes while a real local prohibition changes; the difference is still reported. A profile result never infers complement prohibition from a positive source list. All 53 profiles are explicitly single-clause assessments; no arbitrary selected subset is falsely called a complete religious activity profile.

## 4. Exhaustive decision paths, evidence appendix, variants and rejected candidates

`decision_table.json` / `DECISION_TABLE.md` enumerate **T01–T32**. They partition validation, bundle exclusion, optional selection, scope, unresolved predicate, positive and negative effects, partial record, pending/applied exceptions, full-activity incompleteness, bounded profile results, exact windows, unresolved windows/endpoints, arithmetic, candidate comparison and mode differences. Each runtime root carries an entity-specific path/reason identity and nested reasons. The full three-state ALL/ANY truth tables (18 combinations) are exercised rather than testing only status smoke paths.

`RULE_APPENDIX.md` provides all 462 evidence rows and their dispositions. Counts and the ledger exclude the 21 bundles even though those bundles remain authoritative provenance. `profiles.json` enumerates 53 bounded profiles; the four partial models are not advertised as complete profiles. `window_profiles.json` retains every raw source window and readiness label; 14 have some executable bounds/mapping/arithmetic behavior, not 14 complete religious windows or activity classifiers.

Variants: 32 groups preserve source families, quoted-author alternatives, language discrepancies, same-page contradictions, scope exceptions and provisional unverified claims. P2-C02's reported blanket footer side remains unverified; P2-C03 confirms printed Dhruva but not universal same-scope contradiction; P2-C08 Thursday is unchosen; P2-C09 printed Raman digits are unrepaired; P2-C10 nuptials/marriage wording is not silently synonymized; P2-C11 Devaseṇa/Katyayani identities are not harmonized. Existing arithmetic-example C09 and rejected would-be conflict C19 are retained in the frozen corpus, not promoted to religious tradition options. An empty active-rule list on an option points to the raw register/window context, not an invented active rule.

Rejected candidates/reasons remain visible: source bundle as a second vote; day6 neonatal rule transferred to lunar tithi6; lunar monthly rule transferred to newborn rite; all-yama/pradosha clock definitions invented; “no special muhurta” treated as every planetary cancellation; modern Mercury recommendation turned into classical universal signature permission; Yajnavalkya date recording turned into favourable timing; source list positive nonmembership turned into FORBID; old/emergency entry merged with new entry; all-direction stars assumed to cancel all shula; Raman/MC varjyam tables repaired/merged; Thursday Toya guessed; tithi index convention inferred; panchaka namespaces combined; Chandra-vasa equated to natal bala; source code equated to source verification; T3 half-open interval presented as scripture. Every rejection keeps a source pointer or named engineering reason.

## 5. Exact fifteen parent criteria audit

Audit ideals do not authorize changing source semantics. `CRITERIA_AUDIT.md` and `criteria_audit.json` reproduce each criterion verbatim, actual locations and candid gaps. Criteria **9 and 13 are addressed at the engineering level**, not by inventing optionality or religious terminal priorities. Status vocabulary is shared; unique terminal identity is the requested **status/reason combination**.

The exact supplied parent criteria below are audit ideals. PASS_ENGINEERING means the bounded T3 envelope only; PARTIAL_EXTRACT_GAP is not full compliance. No missing source rule, boundary, category or precedence was invented. Engineering passes: [1, 3, 7, 9, 11, 12, 13]. Partial ideals: [2, 4, 5, 6, 8, 10, 14, 15]. No remaining outright engineering failures are asserted, but not all ideals are satisfied.

| # | Exact parent criterion (verbatim) | Audit | Actual location | Candid gap / scope |
|---|---|---|---|---|
| 1 | Forward chain deterministic top-down pass no backtracking. | PASS_ENGINEERING | SPEC 3.1–3.6 PREPARE_INPUT/EVALUATE_RECORD/CLASSIFY_ACTIVITY; validate.py forward bounded traversal. | Bounded forward traversal collects results once per mode. AST recursion is structural traversal, not rule-search backtracking; cancellations operate on retained results. No claim that all natural-language religious conditions are formalized. |
| 2 | Explicit IF/ELSE IF/ELSE not lookup tables. | PARTIAL_EXTRACT_GAP | SPEC 3.2 explicit operator/effect branches and 3.5 explicit profile branches; normalized source membership arrays. | Membership sets encode actual source values, not a status-dispatch table. Source/variant registries and direction marker rows are lookup data; unresolved category/jurisdiction logic is not rewritten as fake explicit religious branches. Some helper functions remain abstract. |
| 3 | Precompute named AND/OR/NOT booleans; no complex inline tests. | PASS_ENGINEERING | SPEC 3.2 named effect/scope truth flags, 3.4 exception flags, 3.5 window/category flags. | Compound branch tests are replaced by named booleans in normative pseudocode. The validation helper is real validation code, not a claim that unformalized source prose satisfies this ideal. |
| 4 | Name thresholds/arithmetic no magic numbers. | PARTIAL_EXTRACT_GAP | SPEC 0 transport constants; 3.3 sourced categorical boundaries; 3.5 named arithmetic constants/formulas. | Categorical sourced constants and engineering numeric limits are named. Religious clock/month/strength thresholds and formulas remain UNKNOWN; quoted quantities are preserved, not executable magic-number defaults. |
| 5 | Number priorities in comments; justify N over N+1; match execution. | PARTIAL_EXTRACT_GAP | SPEC 1 numbered execution order; local P1–P4 numbered function comments and justification. | Comments justify engineering stage order and match the pseudocode sequence. They do not certify religious precedence. Source priority among factors, overrides and traditions is unresolved; not every unformalized per-rule branch has numbered executable priorities. |
| 6 | Per check open/closed/half-open endpoints; flag mixed boundaries. | PARTIAL_EXTRACT_GAP | SPEC 3.3 boundary table and 3.5 endpoint classifier; window_profiles.json source_endpoint_policy. | All 17 source endpoint policies remain UNKNOWN; exact bounds computed separately. Optional half-open flag is explicitly T3 only. No religious boundary repaired. |
| 7 | Separate selection/evaluation/candidate-comparison functions. | PASS_ENGINEERING | SPEC 3.1 SELECT_RECORD; 3.2 EVALUATE_RECORD; 3.6 CLASSIFY_SOURCE_PROFILE/COMPARE_CANDIDATES/COMPARE_RESULTS. | Candidate comparison is distinct from cancellation-mode comparison. It retains both chains and returns NULL preference because no sourced ranking exists. No runnable date-candidate generator or ranking algorithm is claimed. |
| 8 | Every branch fallback named NONE/null unless EXTRACT lacks it. | PARTIAL_EXTRACT_GAP | SPEC 0 missing/null contract and 3.2 positive nonmatch fallback; 3.6 preferred_candidate NULL. | Named envelope fallbacks exist, but not every IF has an explicit ELSE statement. Missing source outcomes remain UNKNOWN rather than an invented religious NONE outcome. Structural data functions retain named empty lists/maps where required. |
| 9 | Boolean flags for optional rules. | PASS_ENGINEERING | SPEC 3.4; config.json six Boolean optional_flags; validate.py tests flag-off behavior. | Explicit Boolean flags for both real exceptions, modern windows, inferred durmuhurta, half-open convention and profile-local permissions. No invented optionality of unresolved religious rules. |
| 10 | Branch by differing category/tier/jurisdiction/tradition. | PARTIAL_EXTRACT_GAP | SPEC 2 source classes/statuses; 3.1 variant masks and 3.2 applicability; variants.json 32 groups; unresolved geography retained. | Selection distinguishes profiles/options and O/W eligibility. Ancient-region mapping, many categories and tradition-specific applicability are unresolved; full jurisdiction branches are not supplied. Tiers remain provenance, not invented precedence. |
| 11 | Early RETURN when higher-priority terminal rule fires. | PASS_ENGINEERING | SPEC 3.2 and 3.6 terminal validation/selection/scope returns before meaningful domain work; edges checked before local forbid return. | Genuine engineering terminal guards return early with diagnostics. No claimed religious terminal priority; local prohibitions still wait for exact scoped overrides. |
| 12 | RESULT status/valid/computed_value/reason, rejected candidates/reasons. | PASS_ENGINEERING | SPEC 0 RESULT and source chains; 3.2 predicate_truth/effect preservation; 3.6 rejected/unranked candidate comparison. | Four-field scoped results retain predicate truth, rejected selections, exact source pointers and ordered base/edge/candidate chains. Positive requirement nonmatch is explicit, not silently made religious FORBID. |
| 13 | Unique status and reason per terminal path including rejection/null. | PASS_ENGINEERING | SPEC 0 terminal status/reason pair; DECISION_TABLE.md T01–T32; helper root-identity/crosspath checks. | Unique terminal (status, reason[0].id) pair per entity/path. Status vocabulary remains shared; not a claim that statuses alone are globally unique. Parent context and all nested reason chains retained. |
| 14 | Name later overrides negating earlier qualification. | PARTIAL_EXTRACT_GAP | SPEC 3.4 two named exact override edges; normalized_corpus.json exception_edges; fixture mode differences. | Two exact targeted exception edges now executable and tested; other cancellation targets/scope remain unresolved, not inferred. |
| 15 | Test missing/malformed, zero/negative,endpoints,barely-pass/fail,empty sets. | PARTIAL_EXTRACT_GAP | SPEC 6 hand traces; fixtures.json numeric/predicate/exception/aggregation/boundary tests; TEST_REPORT.md actual results. | Actual categorical/predicate/edge/aggregation/window rational endpoint and barely-inside/outside tests; unresolved religious boundary meanings and Dart runtime remain gaps. |


## 6. Detailed hand traces and actual test coverage

### Trace A — expected ALLOW for explicit Chhathi customary-day clause; full activity UNKNOWN

Input: `scope.stage=neonatal_shashthi`, `birth.relative_day=7`, `custom.selected_relative_day=7`. Target CHHATHI_SHASHTHI_PUJA-005; source Baudhayaniya Brahmakarmasamuccaya Samskarakanda21, supplied P/nibandha.

1. Validate integer ordinals; canonical neonatal stage proves this clause's applicability. No lunar tithi is read.
2. Day7 in source 6/7 options = TRUE; custom selection7 in 6/7 = TRUE; exact field equality7=7 = TRUE.
3. ALL = TRUE; actual source effect is explicit allowance, not a guessed complement. T09_ALLOW_MATCH → ALLOW/TRUE, scope SOURCE_CLAUSE_ONLY. The profile wrapper yields SOURCE_PROFILE_LOCAL ALLOW, not full rite approval.
4. Both modes have no exact edge on this clause; allowance unchanged. Birth-day ordinal is an assertion, not a date derived from an unknown sunrise convention.
5. Full Chhathi remains UNKNOWN/NULL: first-yama/pradosha, location/procedure/deity alternatives and other factor completeness have not been collapsed. Day8 or a nonmatching custom gives UNKNOWN with `predicate_truth=FALSE`, not FORBID. Missing custom gives UNKNOWN with diagnostics.

### Trace B — expected FORBID for the source-bounded Disha Shool clause; full travel UNKNOWN

Input: direction east, vara Monday, nakshatra Rohini. Target **TRAVEL-003-C01**, not retained bundle TRAVEL-003.

1. East direction applicability TRUE. Weekday in Mon/Sat TRUE; star=Jyeshtha FALSE.
2. Pass-two child explicitly supplies **OR**: TRUE OR FALSE = TRUE. This is an improvement over the first pass's undecoded compact parent, not an invented connective.
3. T08_FORBID_MATCH → local FORBID/FALSE, cited MC11.10 as supplied, independent primary verification FALSE.
4. No exact TRAVEL-004/-005 edge is invented; local prohibition stays. The parent remains provenance only; no duplicate active evaluation/vote.
5. Full travel visits every active record and all46 factor gaps, returning UNKNOWN with known/active forbid signals. Direction east + Tuesday + Rohini makes this clause PASS only, not ALLOW for a journey.

### Trace C — expected real DIFFERENT modes through an explicit Raman exception

Input: `lagna.category=movable`, `navamsha.sign=Taurus`. Target GRIHA_PRAVESH_NEW-007-C03; exact child says movable sign prohibited **unless** navamsha Taurus.

1. Base predicate movable = TRUE, original source prohibition retained.
2. WITHOUT: exception flag recorded/skipped; T08_FORBID_MATCH → FORBID/FALSE.
3. WITH: Boolean `apply_newentry_navamsha_exception=TRUE`; Taurus trigger TRUE; exact same target known. Apply EX-RAMAN-NEWENTRY-NAVAMSHA only.
4. T19_EXACT_TARGET_CANCELLED → CANCELLED/NULL, known_forbid TRUE, active_forbid FALSE; original FORBID remains as cited child. No ALLOW is created, and empty-eighth/natal/MC restrictions remain untouched.
5. Mode comparison T31_MODES_DIFFERENT → DIFFERENT. Missing navamsha instead yields WITH UNKNOWN/pending while preserving the base known signal. Boolean flag FALSE retains FORBID even in WITH mode.

### Trace D — expected real DIFFERENT travel modes, with unrelated shula surviving

Input: supplied `panchaka.namespace=Raman_arithmetic_mod9`, remainder6, travel.kind ordinary_short_journey, favourable tara TRUE; also east/Monday/Jyeshtha.

1. TRAVEL-012's explicitly named source-profile remainder restriction matches6. This assumes the externally supplied remainder; it does not derive or certify the source's unresolved tithi indexing.
2. WITHOUT returns local FORBID. WITH applies exact TRAVEL-014→TRAVEL-012 edge because both ordinary-short and favourable-tara predicates are TRUE, returning CANCELLED.
3. No other panchaka family or natal-star/shula rule is targeted. TRAVEL-003-C01 still FORBID.
4. Both full travel statuses remain UNKNOWN, but mode comparison is DIFFERENT because the exact local edge changed domain effects. Full WITH still has active_forbid TRUE from unrelated shula. This behavior is asserted in an actual aggregation fixture.

### Trace E — expected COMPUTED bounds, UNKNOWN exact endpoint, no religious permission

Input WINDOW-007: sunrise360, sunset1080 in supplied minutes. D=720; source daytime eighth-of15 formula yields start360+7×720/15=696 and end360+8×720/15=744, exactly.

1. No floating point, no source example repair: computed bounds 696/1 and744/1 are retained with citation and original limitations.
2. Without `time.instant`, T24_WINDOW_BOUNDS → COMPUTED, scope WINDOW_DEFINITION; activity suitability not evaluated by the window.
3. At instant696 or744, T27_WINDOW_ENDPOINT_UNKNOWN → UNKNOWN because no source inclusivity is prescribed. Bounds remain present.
4. At 696000001/1000000, strictly inside: COMPUTED with active label Abhijit_muhurta_not_star. At695999999/1000000, outside: COMPUTED with empty active labels. Neither is an activity ALLOW.
5. The optional half-open flag changes boundary handling only as explicitly labelled T3. The source endpoint remains UNKNOWN. Separate tests exercise half-open start/end with Rahu-kala and exact MC varjyam endpoints.

### Trace F — expected UNKNOWN for unresolved night time, NOT_APPLICABLE for wrong stage

CHHATHI_SHASHTHI_PUJA-006's “first yama of night” has no numerical yama/endpoints in the corpus; no quarter-night/fixed-ghati conversion is invented. It remains unformalized UNKNOWN. CHHATHI_SHASHTHI_PUJA-003 with neonatal stage is NOT_APPLICABLE even if lunar tithi6/Shukla is supplied; its monthly stage is not a newborn-day rule. The same monthly clause with its own correct stage and tithi/fortnight can return SATISFIED only for that prescription.

### Fixture/validation scope

`fixtures.json` contains actual expected statuses and exact numerical/Boolean/path assertions. Tests exercise all18 ALL/ANY three-state combinations; missing versus explicit NULL; malformed strings/Booleans; zero/negative/out-of-range ordinals; exact zero/negative epoch times; zero/negative day/night/star duration; empty sets/AND/OR; arbitrary-expression rejection; rational denominator zero; integer/float safety; barely inside/outside and exact endpoints; Boolean optional flags; witness masking; bundle exclusion; parent links; actual edge target/trigger and aggregation; recommendation versus permission; false positive-list complement; unknown candidate ranking; 17 source-window outcomes and exact values including Saturday duplicate positions and continuous hora.

Actual pass/fail totals are generated in TEST_REPORT.md / validation_report.json. The fixtures currently exercise all32 named terminal paths; this is engineering path coverage, not complete religious semantics. Checks separately validate the pinned schema, frozen hashes, exact source roundtrip, active/bundle disjointness, **exact 21-parent/82-child bidirectional coverage**, raw parent context, source classes/status counts, scan-link existence without claiming visual verification, complete 59×46 coverage, schema/cross-links, optional Boolean types and unique root status/reason-pair identity. All59 full activity evaluations remain UNKNOWN. No Dart runtime, date-window ephemeris or independent textual correctness test is claimed.

## 7. EXTRACT GAPS, actionable next work and deliverables

1. **No full activity has a defensible complete46-factor ALLOW/FORBID classifier.** Keep `full_activity_complete=FALSE`. Report local source permission/prohibition, recommendations, requirements, pending exceptions and all missing factors instead of manufacturing a global answer.
2. Chhathi is no longer zero evidence: preserve its12 records and distinct stages. Research actual birth-relative/sunrise/night-yama/pradosha counting conventions and procedure scope before a date-level implementation. Do not substitute monthly Shashthi or solar Chhath.
3. Resolve untouched atomicity: 441 active evidence records include195 not labelled atomic conditions; 384 are fully unresolved and4 partially modeled. Declared single-condition metadata is not proof of complete religious semantics. Per-record gaps and source bundles remain in the appendix.
4. Verify principal editions/quoted authority relationships independently. This run did not visually re-verify any primary passage. Supplied T status/scan link/class cannot become this run's T0. The reported revision is not git-verified.
5. Complete exact scopes, frame/planet/class definitions, source thresholds and edge targets for remaining cancellations. Do not extrapolate two working edges into universal apavada precedence. Different traditions, jurisdictions and source-class labels are not higher/lower religious priority.
6. Complete window semantics where genuinely sourced: Thursday Toya/name alternatives, source index/phase convention for arithmetic panchaka, Raman unrepaired varjyam subtype/missing coefficient and ghati model, yogini orientation/indexing, Bhadra face/tail, classical hora variants, endpoints and overlap hierarchy. No window code or table becomes activity approval merely by existing.
7. Keep regional profiles as incomplete modern calendar options, not complete North/South/Gujarati/Marathi ceremonial law. No original-authority quotation is independently verified merely by appearing in NS/DS/MC commentary.
8. Preserve the exact15 criteria audit. Criteria9/13 are improved engineering guarantees; partial ideals2/4/5/6/8/10/14/15 remain gaps. No source fix or owner astrology question is inferred from an audit ideal.
9. Review quotation/e-text/translation licences before any MIT distribution. Local snapshots and cited assertions are not automatically MIT. Nothing was pushed or published here.
10. Pass three is concurrent. Use this exact frozen manifest fingerprint and `observed_source_changes.json`; reconciliation of later files is a new revision, not an implicit reread. Shared inputs were never overwritten.

### Exact output paths and reproducibility

Directory: `/workspace/research/muhurta_activity_rules/architecture/`.

Core outputs: SPEC.md, schema.json, normalized_corpus.json, coverage.json, profiles.json, window_profiles.json, input_fields.json, variants.json, config.json, decision_table.json, DECISION_TABLE.md, RULE_APPENDIX.md, PRIORITY_COVERAGE.md, direction_diagnostics.json, criteria_audit.json, CRITERIA_AUDIT.md, fixtures.json, example_input.json, example_output.json, manifest.json, observed_source_changes.json, validation_report.json, TEST_REPORT.md, PASS2_ARCHITECTURE_CHANGELOG.md, ENVIRONMENT.md, requirements.txt, validate.py and frozen_pass2/.

Reproducible actual invocation:

`/workspace/.venv-muhurta-schema/bin/python /workspace/research/muhurta_activity_rules/architecture/validate.py`

Actual environment: Python3.13.5, jsonschema4.26.0; pinned transitive dependencies and independent-venv recreation commands are in requirements.txt / ENVIRONMENT.md. System python3 is not assumed to have jsonschema. The helper never imports/runs research generators or evaluates arbitrary source expression strings. Re-running updates only local validation/example/drift reports against the same frozen corpus.
