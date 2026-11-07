# Activity-specific Hindu muhurta — lossless EXTRACT architecture 1.0.0

## 0. Subject / mode / shape / format / assumptions

- **Subject:** activity-specific muhurta as represented in the actual local research corpus. **Mode: EXTRACT, not BUILD.** An architecture that faithfully abstains is preferable to an invented calendar classifier.
- **Shape:** immutable source snapshot → source-profile/variant selection → bounded categorical clause checks and explicit unresolved records → factor coverage → two cancellation modes → comparison. The result is `RESULT(status, valid, computed_value, reason)`.
- **Format:** this universal pseudocode specification, Draft **2020-12** JSON Schema (`schema.json`, schema ID `urn:jayesh:muhurta-activity-extract:1.0.0`), normalized JSON, coverage, provenance, decision tables, hand traces and validation fixtures. JSON is implementable in Python and Dart; no production engine is delivered. `validate.py` is only a bounded validation/fixture helper.
- **Corpus verified structurally:** **59 activities, 214 activity-indexed evidence records, 36 factors, 2,124 cells.** Records are not atomic religious rules or independent verses. Eight priority activity IDs (house-entry has three separate subtypes) account for **49 records**. The other **51 activities / 165 records** are preserved without claiming elaboration.
- Source status counts: **176 P, 34 O, 2 W, 2 T**. These are the corpus author's statuses, not this extract's verification claims. **Zero primary-text/edition verifications were performed here.** Only **3 complete local categorical prohibition checks and 3 partial records / 7 clauses** are formalized; **208 records** remain fully unresolved: **208 fully unresolved + 3 partial + 3 complete = 214**. No complete activity can receive ALLOW from this release.
- **Chhathi:** zero rule records; **all 36 original matrix cells are U**. A neonatal sixth-day observance is not lunar Shashthi, monthly Skanda-Shashthi or Navaratri worship. No lunar-tithi rule is inferred.
- Authority for this output is the byte-hashed local snapshot. `jayeshmepani/astrology`, `main f9c39dd`, and the archive path were **reported**, not independently git-verified. No repository was cloned, edited or committed. Top-level input documents and downloaded-source hashes are in `manifest.json`.
- `snapshot/corpus.md` is substantive input: its **19 shared candidates G01–G19 and 19 conflict/variant entries C01–C19** are preserved separately in normalized JSON, not miscounted as part of the 214 activity records. Shared candidates are **not inherited automatically**. Missing witnesses remain missing. No primary passages, astronomical primitives, permissions or source licences were borrowed from the yoga/matchmaking architectures.
- A local filename search found Ekadashi implementation files, but no Ekadashi specification in the searched local workspace/research filenames. Implementation/domain rules were not opened or borrowed. Tier terminology alone was read from existing local `yogas/rules/primitives.md` and `matchmaking/RULESET.md`.
- Source passages/modern translations are not presumed MIT. Preserve citations, but review rights before distributing snapshots/quotes in an MIT repository (especially GRETIL CC BY-NC-SA material). Nothing was published or sent externally.

### Result and exact-value contract (T3 engineering, not scripture)

`status`: PASS, FORBID, ALLOW, UNKNOWN, CONFLICT, INVALID_INPUT, NOT_APPLICABLE, NOT_SELECTED, NOT_APPLIED_MODE, CANCELLED. PASS means **this local prohibition check only**, never approval of an activity. ALLOW/FORBID at full-activity level require complete applicability, requirements, conflict and exception semantics; those paths are reserved and unreachable with this corpus. A known local forbid is retained as `known_forbid`, even when full activity status is UNKNOWN.

`valid`: TRUE only for local PASS or a fully justified ALLOW; FALSE for FORBID/INVALID_INPUT; NULL for unresolved/conflicting/non-applicable/selection/mode/cancelled states. NULL is not FALSE, permission or an empty collection. `computed_value` keeps local statuses, known-forbid signals, unknowns, pending exceptions/conflicts and full-activity completeness. `reason` is an **ordered collection of reason nodes**, not one lossy string: rule ID, clause ID, factor, effect, citation, tier, reversible source pointer, verification claim, status, message and dependency IDs. The raw interpretation and supplied quote/transcription remain reachable even when no predicate exists.

No floating-point JSON values, rounding, tolerance, modulo repair or coercion. Small categorical integers are limited to the cross-runtime exact safe range ±9,007,199,254,740,991. Any exact quantity needing greater precision uses integer-string numerator and positive integer-string denominator, parsed as arbitrary-precision integers in Python/Dart BigInt. Do not convert rationals to double. Rational equality uses cross multiplication; normalization is optional and must preserve exact value. Semantic tithi range is **1..15** for the explicitly named `day_in_paksha` field: a T3 input encoding, not a sourced astronomical endpoint definition. No 30-day numbering is silently mapped. Zero is present when permitted by the field; it is invalid as a tithi ordinal, not missing. Booleans are not integers, including in Python. NaN/infinity/decimal JSON numbers are rejected.

A fact has `state` KNOWN / UNKNOWN / NOT_PROVIDED, `value`, `basis`, and nullable `unit`. UNKNOWN/NOT_PROVIDED requires NULL; KNOWN forbids NULL. Missing map entries are NOT_PROVIDED, never zero or FALSE. Known input assertions are caller-supplied facts, not primary-source verification. No unrecognized fact key is executable. Activity IDs are exact canonical corpus IDs; modern label→rite mapping requires documented stage metadata and must not be guessed.

Calendar context exposes timezone/location basis/day boundary/month convention/star mode and `temporal_endpoints=UNKNOWN`. It does **not** compute sunrise, tithi, month, nakshatra, asta, birth strength or windows. If a caller cannot independently justify a categorical active-window fact, it must be UNKNOWN. An instant at an unresolved endpoint cannot be classified from a date or clock alone.

## 1. Numbered, justified priorities — order is not religious precedence

1. **Freeze inputs and validate transport (T3).** A malformed payload cannot be evaluated. Validate all errors before returning INVALID_INPUT; this is an engineering terminal rule, not an astrological override.
2. **Retain every record, scope and citation (EXTRACT).** Preserve original activity order in `corpus_order`; one source record maps to exactly one normalized record and JSON pointer. Several clauses may point into that same record, not inflate the record count.
3. **Use the requested engineering work order:** sagai, simanta, Chhathi, new/old/return house-entry, vivah, travel. Corpus ordering is separately preserved: sagai first, vivah second, simanta third, etc. This work order establishes no hierarchy of auspiciousness.
4. **Resolve selection explicitly (T3).** Source-profile IDs label witnesses; they are not complete North/South/Gujarati traditions. Each variant group defaults to ALL_UNRESOLVED, meaning preserve competing evidence without combining outcomes. No corpus warrants an authoritative all-India default.
5. **Evaluate clear categorical clauses before reporting gaps (T3).** Run every applicable check, including all disjunct/conjunct children; retain unknown child diagnostics even when truth is determined. Do not return early on a local forbid.
6. **Separate formation restrictions from evidenced exceptions.** BOTH modes retain all ordinary restrictions. WITHOUT does not apply cancellation edges; WITH applies only exact, evidenced target+scope+trigger edges. An `apavada` primary tag alone does not make every word a cancellation.
7. **Religious precedence is UNKNOWN.** No hierarchy between lagna purity, tithi, Abhijit, benefic placement, direction, choghadiya/Rahu overlap or emergency traditions is inferred. Do not resolve C08 by engine order or C16 by dropping subsequent restrictions.
8. **Compare modes without ranking them (owner requirement).** Report equality/difference and exact reasons. Equality here does not prove no cancellation exists: **zero executable cancellation edges** can safely be atomized yet.

## 2. Evidence table — source claim is separate from verification

Tier vocabulary follows the available local architectures: T0 directly read primary evidence; T1 necessary inference/operationalization; T2 secondary/commentary/mediated evidence; T3 engineering convention; T4 contested/unresolved relation. T4 is relational: it does not magically verify the witnesses in conflict.

| Rule/set | Tier in this extract | Basis and limit |
|---|---|---|
| All 214 activity records | T2 | Corpus editorial interpretation with actual supplied citation, raw source status and reversible pointer; no independent primary-text verification here. |
| VIVAH-002 / -007 / -014 categorical checks | T2 | Faithful extraction of explicit prohibitions in corpus; not promoted to T0. |
| TRAVEL-003 directional markers | T2 | Explicit named direction, star and weekday entries; connective/effect atomization remains unresolved. |
| G01–G19 shared candidates | T2 | Complete supplied register text, not automatically applicable to an activity. |
| C01–C19 and selectable disagreement relations | T4 relation, T2 underlying corpus evidence | Full raw register preserved, including scope exceptions, arithmetic discrepancy and **rejected** would-be conflict C19; not all entries assert contradictions. |
| P source status | Not a tier | Prior author's typed-witness check; Drik P is modern, not classical-primary verification. |
| T source status | Not independently adopted as T0 | Two supplied short scan checks/transcriptions; scan files are hashed, not re-verified here. |
| O / W source status | T2, execution blocked | OCR or attributed web evidence; no executable numeric lists or repaired readings. |
| Envelope, precision, validation and truth tables | T3 | Engineering, explicitly not scripture. |
| T0 / T1 domain assertions | None newly asserted | No fabricated source access, numeric religious thresholds or endpoint inference. |

**Per-rule evidence table:** `RULE_APPENDIX.md` lists every one of the 214 IDs, citation+URL, raw interpretation, supplied source status, evidence tier/basis, formalization, gap and decision paths. Full quotes, the two optional `transcribed` fields and all raw payload fields remain in `normalized_corpus.json` and `snapshot/rules.json`. Bibliographic details not supplied remain unknown, not reconstructed from filenames or metadata.

## 3. Universal PSEUDOCODE

The pseudocode uses named list/map operations, not language-specific code. APPEND, LOOKUP, COUNT, CONTAINS, NEXT, FIRST and CONSTRUCT are exact collection operations; they do not interpret religious prose. ALL children are evaluated before reducing truth. `RESULT` returns exactly the four named fields specified above. Only MEMBER, ALL and ANY nodes are executable. There is no arbitrary expression evaluation, source-code interpolation, implicit class expansion or executable natural language.

### 3.1 Input / selection (T3)

```
FUNCTION PREPARE_INPUT(request, config, corpus, variants)
    # P1 validate all fields; P2 record identifier/selection failures; P3 construct prepared input. P1 precedes P2 so diagnostics are not lost.
    SET diagnostics TO VALIDATE_SCHEMA_AND_SEMANTICS(request, config)
    SET activity_known TO CONTAINS(corpus.activity_ids, request.activity_id)
    SET selection_known TO VALIDATE_ALL_SELECTION_IDS(config, variants)
    SET diagnostics_empty TO diagnostics IS EMPTY
    SET input_valid TO diagnostics_empty AND activity_known AND selection_known
    IF NOT activity_known THEN
        APPEND UNKNOWN_ACTIVITY TO diagnostics
    END IF
    IF NOT selection_known THEN
        APPEND UNKNOWN_VARIANT_OPTION TO diagnostics
    END IF
    SET prepared TO CONSTRUCT(request, config, diagnostics, input_valid)
    RETURN prepared
END FUNCTION

FUNCTION READ_FACT(facts, field)
    # P1 distinguish presence; P2 read only present data. P1 precedes P2 to prevent missing-as-zero coercion.
    SET present TO CONTAINS(facts.keys, field)
    IF NOT present THEN
        SET answer TO FACT(NOT_PROVIDED, NULL, MISSING_FIELD)
    ELSE
        SET answer TO LOOKUP(facts, field)
    END IF
    RETURN answer
END FUNCTION

FUNCTION SELECT_RECORD(record, config)
    # P1 test explicit profile selection; P2 name selected/not-selected. P1 precedes P2 because applicability cannot be inferred from omission.
    SET profile_selected TO CONTAINS(config.source_profiles, record.source_profile)
    IF profile_selected THEN
        SET selection TO SELECTED
    ELSE
        SET selection TO NOT_SELECTED
    END IF
    RETURN selection
END FUNCTION

FUNCTION SELECT_CLAUSE(record, clause, config, variants)
    # P1 record selection; P2 group selection; P3 return mask. P1 precedes P2 so a variant cannot re-enable an excluded source.
    SET selection TO SELECT_RECORD(record, config)
    SET group_known TO clause.variant_group_id IS NOT NULL
    SET record_selected TO selection = SELECTED
    SET group_selection_needed TO record_selected AND group_known
    IF group_selection_needed THEN
        SET chosen TO LOOKUP(config.tradition_selection, clause.variant_group_id)
        SET preserve_all TO chosen = ALL_UNRESOLVED
        SET chosen_contains_rule TO OPTION_CONTAINS_RULE(variants, chosen, record.id)
        SET reject_selected_option TO NOT preserve_all AND NOT chosen_contains_rule
        IF reject_selected_option THEN
            SET selection TO NOT_SELECTED
        END IF
    END IF
    RETURN selection
END FUNCTION
```

`VALIDATE_SCHEMA_AND_SEMANTICS` validates all schema fields, exact types, rational denominators, allowed fact keys used by predicates, tithi 1..15, explicit English weekday labels, Shukla/Krishna, boolean phase/window facts, supported activity/selection IDs, unique IDs, cross-links, raw pointers and exact snapshot hashes. Unknown additional observational fact keys may be retained but are never executable. Unknown modern activity mappings cannot be converted to canonical activity applicability by validation. The helper uses the default all-unresolved configuration for rule/activity fixtures; selection fixtures test option validation and local source-mask behavior separately.

### 3.2 Predicate evaluation — boundaries and thresholds

Named constants: `VIVAH_RIKTA_ORDINALS = source VIVAH-002 values 4,9,14`; `VIVAH_ABHIJIT_WEEKDAY = source VIVAH-007 Wednesday`; partial `SIMANTA_NUMERIC_REJECTIONS = 12,6,8`; partial `TRAVEL_NUMERIC_REJECTIONS = 6,12,8`; partial `NEW_ENTRY_REJECTED_WEEKDAYS = Sunday,Tuesday`. The normalized MEMBER values are the authoritative machine form. Do not generalize the first set into all rikta mentions automatically.

Engineering constants: `TITHI_ORDINAL_MIN = 1`, `TITHI_ORDINAL_MAX = 15`, `EXACT_SAFE_INTEGER_ABS_MAX = 9007199254740991`, `FIRST_INDEX = ZERO`, `INDEX_STEP = ONE`. They define transport/list processing only, not scripture. NEXT advances by INDEX_STEP without changing source values.

#### Per-check boundary audit (criterion 6)

| Check / clause | Actual comparison | Endpoint interpretation |
|---|---|---|
| VIVAH-002 rikta_or_amavasya | Exact membership 4/9/14 OR explicit amavasya TRUE | Discrete equality points, not continuous intervals; no astronomical phase endpoint inferred. |
| VIVAH-007 wednesday_abhijit | Wednesday equality AND explicit window-active TRUE | Weekday categorical; external window endpoints UNKNOWN. |
| VIVAH-014 marriage_abhijit | Explicit window-active TRUE | Temporal endpoint inclusivity UNKNOWN; cannot infer it from the Boolean predicate. |
| SIMANTONNAYANA-004 numeric_rejections | Exact membership 12/6/8 | Discrete equality points; residual source clauses UNKNOWN. |
| TRAVEL-002 numeric_rejections | Exact membership 6/12/8 | Discrete equality points; no day-boundary mapping. |
| TRAVEL-002 shukla_first | Shukla equality AND ordinal 1 equality | Discrete conjunction; paksha transition endpoints UNKNOWN. |
| GRIHA_PRAVESH_NEW-003 weekday_rejections | Exact membership Sunday/Tuesday | Categorical equality; sunrise/civil weekday boundary UNKNOWN. |
| Input ordinal validity | TITHI_ORDINAL_MIN through TITHI_ORDINAL_MAX | Closed engineering range [1,15], not a muhurta interval. |
| Rational validity | Positive denominator, exact integer numerator | Denominator zero excluded; numerator zero allowed, no tolerance. |

No executable religious continuous interval currently has a verified open/closed/half-open policy. Potential mixed boundaries across external windows, ghatis, months and weekday models are flagged **UNKNOWN_MIXED_BOUNDARIES** and block interval/candidate ranking, rather than normalized to a guessed common convention. Source offsets and the numerical quotients in raw text remain unformalized.

All clock thresholds, pregnancy-month boundaries, ghati model, varjyam start table, cancellation strength, shula duration/remedy, modern geographic mappings and overlap endpoints are **UNKNOWN** unless separately present in raw source. Preserve raw quantities (e.g. DS first 8/14/10 ghatis for 6/8/12 and MC four-nadi scaling) symbolically; do not create executable endpoints. No rounding or epsilon.

```
FUNCTION EVALUATE_PREDICATE(node, facts)
    # P1 distinguish MEMBER/composite; P2 collect all child diagnostics; P3 reduce truth. P2 precedes P3 to preserve unknown children.
    SET reasons TO EMPTY_LIST
    SET answer TO UNKNOWN
    SET is_member_node TO node.op = MEMBER
    SET is_any_node TO node.op = ANY
    SET is_all_node TO node.op = ALL
    SET is_composite_node TO is_any_node OR is_all_node
    IF is_member_node THEN
        SET fact TO READ_FACT(facts, node.field)
        SET fact_known TO fact.state = KNOWN
        IF fact_known THEN
            SET match_found TO EXACT_TYPED_MEMBER(fact.value, node.values)
            IF match_found THEN
                SET answer TO MATCH
            ELSE
                SET answer TO NO_MATCH
            END IF
        ELSE
            APPEND FACT_UNKNOWN(node.field) TO reasons
        END IF
    ELSE IF is_composite_node THEN
        SET child_results TO EMPTY_LIST
        SET index TO FIRST_INDEX
        WHILE index < COUNT(node.args)
            SET child TO EVALUATE_PREDICATE(LOOKUP(node.args, index), facts)
            APPEND child TO child_results
            APPEND_ALL child.reasons TO reasons
            SET index TO NEXT(index)
        END WHILE
        SET has_match TO CONTAINS_STATUS(child_results, MATCH)
        SET has_no_match TO CONTAINS_STATUS(child_results, NO_MATCH)
        SET has_unknown TO CONTAINS_STATUS(child_results, UNKNOWN)
        IF is_any_node THEN
            IF has_match THEN
                SET answer TO MATCH
            ELSE IF has_unknown THEN
                SET answer TO UNKNOWN
            ELSE
                SET answer TO NO_MATCH
            END IF
        ELSE
            IF has_no_match THEN
                SET answer TO NO_MATCH
            ELSE IF has_unknown THEN
                SET answer TO UNKNOWN
            ELSE
                SET answer TO MATCH
            END IF
        END IF
    ELSE
        APPEND UNSUPPORTED_NODE TO reasons
    END IF
    RETURN PREDICATE_RESULT(answer, reasons)
END FUNCTION

FUNCTION EVALUATE_CLAUSE(record, clause, facts, config, variants)
    # P1 selection; P2 evidence eligibility; P3 predicate; P4 local effect. Each stage precedes the next to avoid executing rejected/unverified candidates.
    SET selected TO SELECT_CLAUSE(record, clause, config, variants)
    SET is_ocr_source TO record.raw.status = O
    SET is_attributed_web_source TO record.raw.status = W
    SET evidence_executable TO NOT is_ocr_source AND NOT is_attributed_web_source
    SET reasons TO SOURCE_REASON(record, clause)
    SET status TO UNKNOWN
    SET valid TO NULL
    SET known_forbid TO FALSE
    IF selected = NOT_SELECTED THEN
        SET status TO NOT_SELECTED
    ELSE IF NOT evidence_executable THEN
        APPEND EVIDENCE_NOT_EXECUTABLE TO reasons
    ELSE
        SET predicate_result TO EVALUATE_PREDICATE(clause.predicate, facts)
        APPEND_ALL predicate_result.reasons TO reasons
        SET has_match TO predicate_result.status = MATCH
        SET has_no_match TO predicate_result.status = NO_MATCH
        SET is_forbid_effect TO clause.effect = FORBID
        SET prohibition_matches TO has_match AND is_forbid_effect
        SET prohibition_not_triggered TO has_no_match AND is_forbid_effect
        IF prohibition_matches THEN
            SET status TO FORBID
            SET valid TO FALSE
            SET known_forbid TO TRUE
        ELSE IF prohibition_not_triggered THEN
            SET status TO PASS
            SET valid TO TRUE
        END IF
    END IF
    RETURN RESULT(status, valid, LOCAL_PAYLOAD(known_forbid), reasons)
END FUNCTION

FUNCTION EVALUATE_RECORD(record, facts, config, variants)
    # P1 collect every clause result; P2 completeness/selection gates; P3 local outcome. P2 precedes P3 so a partial record cannot become a complete pass.
    SET clause_results TO EVALUATE_ALL_CLAUSES(record, facts, config, variants)
    SET reasons TO COLLECT_ALL_REASONS(clause_results)
    SET selection TO SELECT_RECORD(record, config)
    SET has_known_forbid TO ANY_KNOWN_FORBID(clause_results)
    SET has_unknown TO ANY_STATUS(clause_results, UNKNOWN)
    SET has_selected_clause TO ANY_SELECTED_CLAUSE(clause_results)
    SET complete_record TO record.formalization = COMPLETE
    SET has_clauses TO COUNT(record.clauses) > ZERO
    SET all_clauses_not_selected TO NOT has_selected_clause AND has_clauses
    SET status TO UNKNOWN
    SET valid TO NULL
    IF selection = NOT_SELECTED THEN
        SET status TO NOT_SELECTED
    ELSE IF all_clauses_not_selected THEN
        SET status TO NOT_SELECTED
    ELSE IF NOT complete_record THEN
        APPEND_ALL record.unresolved TO reasons
    ELSE IF has_known_forbid THEN
        SET status TO FORBID
        SET valid TO FALSE
    ELSE IF has_unknown THEN
        SET status TO UNKNOWN
    ELSE
        SET status TO PASS
        SET valid TO TRUE
    END IF
    RETURN RESULT(status, valid, LOCAL_PAYLOAD(has_known_forbid), reasons)
END FUNCTION
```

`LOCAL_PAYLOAD` and `MARKER_PAIR` construct the schema-defined common computed-value fields with empty lists/maps as appropriate; MARKER_PAIR additionally sets `direction_markers`, encoding each unknown marker as NULL and `join_semantics=UNKNOWN`. They never omit required result fields.

`EVALUATE_ALL_CLAUSES` runs `EVALUATE_CLAUSE` for every child in corpus order, including when earlier clauses forbid. Empty clauses in an unresolved record remain UNKNOWN, never vacuous PASS. `EXACT_TYPED_MEMBER` distinguishes integer, boolean and string and compares exact rational values without floating point. FORBID is the only executable clause effect in this release; favorable/prefer/ordinary/feared-result lists are retained as raw evidence, not converted to requirements or allowlist complements.

### 3.3 Disha Shool diagnostics, not an invented joint rule

`direction_diagnostics.json` retains east/Jyeshtha/Mon-Sat, south/Purvabhadrapada/Thu, west/Rohini/Sun-Fri, north/Uttaraphalguni/Tue-Wed. The source's compact “and” has not been independently parsed into cumulative versus separate prohibitions. Neither OR nor AND is silently selected. The diagnostic identifies both facets, then returns UNKNOWN. Yogini, chandra-vasa, parigha, facing Venus and natal chandra-bala remain separate namespaces.

```
FUNCTION EVALUATE_DIRECTION_MARKERS(facts, directional_record)
    # P1 establish known direction; P2 compute separate markers; P3 abstain on joint verdict. P1 precedes P2 to avoid inventing a direction.
    SET direction TO READ_FACT(facts, direction)
    SET weekday TO READ_FACT(facts, vara)
    SET star TO READ_FACT(facts, nakshatra)
    SET weekday_marker TO UNKNOWN
    SET star_marker TO UNKNOWN
    IF direction.state = KNOWN THEN
        SET row TO FIND_DIRECTION_ROW(directional_record, direction.value)
        IF weekday.state = KNOWN THEN
            SET weekday_marker TO EXACT_TYPED_MEMBER(weekday.value, row.weekdays)
        END IF
        IF star.state = KNOWN THEN
            SET star_marker TO EXACT_EQUAL(star.value, row.nakshatra)
        END IF
    END IF
    SET reasons TO SOURCE_REASON(TRAVEL_003, NULL)
    APPEND JOIN_SEMANTICS_UNKNOWN TO reasons
    APPEND TRAVEL_004_TARGET_AND_SCOPE_UNKNOWN TO reasons
    RETURN RESULT(UNKNOWN, NULL, MARKER_PAIR(weekday_marker, star_marker), reasons)
END FUNCTION
```

### 3.4 Cancellations and WITH / WITHOUT modes

No normalized executable edge currently exists. These procedures specify a bounded future envelope, not new religious rules. Every future edge must name source record, target **rule and clause**, scope, predicate and provenance; no “cancel all doshas” switch. An unresolved candidate is always reported in both modes. Formation exclusions run in both modes. A mixed raw record is never entirely skipped simply because its primary factor is `apavada`.

```
FUNCTION APPLY_CANCELLATIONS(base_results, candidate_records, exact_edges, facts, mode)
    # P1 preserve base results; P2 collect candidates; P3 apply exact evidenced edges only. P2 precedes P3 so missing targets remain visible.
    SET retained_results TO COPY(base_results)
    SET reasons TO EMPTY_LIST
    SET pending TO EMPTY_LIST
    SET applied_edges TO EMPTY_LIST
    SET apply_cancellations TO mode = WITH_CANCELLATIONS
    SET skip_cancellations TO NOT apply_cancellations
    SET index TO FIRST_INDEX
    WHILE index < COUNT(candidate_records)
        SET candidate TO LOOKUP(candidate_records, index)
        SET candidate_edges TO EDGES_FOR_RECORD(exact_edges, candidate.id)
        SET edges_available TO COUNT(candidate_edges) > ZERO
        IF skip_cancellations THEN
            APPEND MODE_NOT_APPLIED(candidate.id) TO reasons
        ELSE IF NOT edges_available THEN
            APPEND candidate.id TO pending
            APPEND EXCEPTION_TARGET_UNKNOWN(candidate.id) TO reasons
        END IF
        SET index TO NEXT(index)
    END WHILE
    SET index TO FIRST_INDEX
    WHILE index < COUNT(exact_edges)
        SET edge TO LOOKUP(exact_edges, index)
        SET exact_target_known TO EDGE_TARGET_EXISTS(edge, base_results)
        SET scope_verified TO edge.target_scope_verified
        SET trigger TO EVALUATE_PREDICATE(edge.trigger, facts)
        APPEND_ALL trigger.reasons TO reasons
        SET trigger_matches TO trigger.status = MATCH
        SET trigger_unknown TO trigger.status = UNKNOWN
        SET applies TO apply_cancellations AND exact_target_known AND scope_verified AND trigger_matches
        SET unresolved_edge TO NOT exact_target_known OR NOT scope_verified OR trigger_unknown
        SET pending_in_enabled_mode TO apply_cancellations AND unresolved_edge
        IF applies THEN
            SET retained_results TO MARK_EXACT_TARGET_CANCELLED(retained_results, edge)
            APPEND edge.id TO applied_edges
            APPEND EVIDENCED_CANCELLATION_REASON(edge) TO reasons
        ELSE IF pending_in_enabled_mode THEN
            APPEND edge.id TO pending
        END IF
        SET index TO NEXT(index)
    END WHILE
    RETURN CANCELLATION_REPORT(retained_results, applied_edges, pending, reasons)
END FUNCTION
```

`MARK_EXACT_TARGET_CANCELLED` retains the pre-cancellation result and source-linked reason, marks only that clause's effect inactive, and leaves all unrelated known/unknown conditions unchanged. No transitive cancellation, cancellation-of-cancellation or exception priority is inferred. Such an unresolved dependency yields pending status, not recursive arbitrary evaluation. WITHOUT trigger results may be collected as diagnostics but never change any base effect.

Evidenced candidates include VIVAH-006 (specified groups, not all bans), VIVAH-009 (qualified godhuli), SIMANTONNAYANA-011 (difficulty and bounded exclusions), SIMANTONNAYANA-008 (OCR-only month precedence), GRIHA_PRAVESH_OLD-003 (old/emergency scope), GRIHA_PRAVESH_AFTER_TRAVEL-002 (royal same-day scope), TRAVEL-004 (all-direction/urgent-parigha clauses). These remain distinct. Other activities' exception-tagged records are preserved too, not assumed executable or necessarily cancellations.

### 3.5 Activity evaluation and mode comparison

```
FUNCTION CLASSIFY_ACTIVITY(prepared, corpus, config, variants, mode)
    # P1 terminal invalid input; P2 collect all record/factor results; P3 scoped cancellations; P4 aggregate. P1 outranks P2 because malformed transport has no religious meaning.
    SET reasons TO COPY(prepared.diagnostics)
    SET status TO UNKNOWN
    SET valid TO NULL
    SET record_results TO EMPTY_LIST
    SET factor_results TO EMPTY_LIST
    IF NOT prepared.input_valid THEN
        SET status TO INVALID_INPUT
        SET valid TO FALSE
        APPEND TERMINAL_INPUT_INVALID TO reasons
        RETURN RESULT(status, valid, INVALID_PAYLOAD(prepared.diagnostics), reasons)
    ELSE
        SET records TO ALL_RECORDS_FOR_ACTIVITY(corpus, prepared.request.activity_id)
        SET record_results TO EVALUATE_EVERY_RECORD(records, prepared.request.facts, config, variants)
        SET factor_results TO EMIT_EVERY_FACTOR_COVERAGE(corpus, prepared.request.activity_id)
        SET cancellation_report TO APPLY_CANCELLATIONS(record_results, EXCEPTION_CANDIDATES(records), EXACT_EDGES(records), prepared.request.facts, mode)
        APPEND_ALL ALL_RECORD_REASONS(record_results) TO reasons
        APPEND_ALL ALL_FACTOR_REASONS(factor_results) TO reasons
        APPEND_ALL cancellation_report.reasons TO reasons
        SET scope_known TO ACTIVITY_SCOPE_PROVEN(prepared.request, records)
        SET applicable TO ACTIVITY_APPLICABLE(prepared.request, records)
        SET has_unknown TO HAS_UNRESOLVED_RECORD_OR_FACTOR_OR_SCOPE(record_results, factor_results, scope_known)
        SET has_pending_exception TO COUNT(cancellation_report.pending) > ZERO
        SET has_realized_conflict TO OPPOSING_EFFECTS_PROVEN_SAME_SCOPE(cancellation_report.results, config, variants)
        SET has_pending_conflict TO UNRESOLVED_SELECTED_CONFLICTS(records, config, variants)
        SET full_domain_complete TO LOOKUP_ACTIVITY(corpus, prepared.request.activity_id).full_activity_formalization_complete
        SET has_surviving_forbid TO ANY_ACTIVE_FORBID(cancellation_report.results)
        SET scope_excludes_activity TO scope_known AND NOT applicable
        SET domain_incomplete TO NOT full_domain_complete OR has_unknown OR has_pending_exception OR has_pending_conflict
        IF scope_excludes_activity THEN
            SET status TO NOT_APPLICABLE
        ELSE IF has_realized_conflict THEN
            SET status TO CONFLICT
        ELSE IF domain_incomplete THEN
            SET status TO UNKNOWN
        ELSE IF has_surviving_forbid THEN
            SET status TO FORBID
            SET valid TO FALSE
        ELSE
            SET status TO ALLOW
            SET valid TO TRUE
        END IF
    END IF
    SET payload TO RETAIN_ALL_LOCAL_SIGNALS_GAPS_AND_SELECTIONS(record_results, factor_results, mode)
    RETURN RESULT(status, valid, payload, reasons)
END FUNCTION

FUNCTION EVALUATE_BOTH(request, config, corpus, variants)
    # P1 prepare once; P2 WITHOUT; P3 WITH; P4 compare. This is reporting order only, not religious superiority of one mode.
    SET prepared TO PREPARE_INPUT(request, config, corpus, variants)
    SET without_result TO CLASSIFY_ACTIVITY(prepared, corpus, config, variants, WITHOUT_CANCELLATIONS)
    SET with_result TO CLASSIFY_ACTIVITY(prepared, corpus, config, variants, WITH_CANCELLATIONS)
    SET comparison TO COMPARE_RESULTS(without_result, with_result)
    RETURN BOTH_MODE_REPORT(without_result, with_result, comparison)
END FUNCTION

FUNCTION COMPARE_CANDIDATES(candidate_a, candidate_b, config)
    # P1 retain both reason chains; P2 compare known effects; P3 abstain on ranking. P1 precedes P2 so neither candidate is silently discarded.
    SET reasons TO CONCAT(candidate_a.reason, candidate_b.reason)
    SET effects_identical TO EXACT_EQUAL(DOMAIN_EFFECTS(candidate_a), DOMAIN_EFFECTS(candidate_b))
    SET preferred_candidate TO NULL
    IF effects_identical THEN
        APPEND CANDIDATE_EQUAL_EFFECTS_NO_SOURCE_RANK TO reasons
    ELSE
        APPEND CANDIDATE_DIFFERENT_EFFECTS_NO_SOURCE_RANK TO reasons
    END IF
    SET payload TO COMMON_UNRANKED_CANDIDATE_PAYLOAD(candidate_a, candidate_b, preferred_candidate)
    RETURN RESULT(UNKNOWN, NULL, payload, reasons)
END FUNCTION

FUNCTION COMPARE_RESULTS(without_result, with_result)
    # P1 compare domain effects; P2 annotate reason differences; P3 return comparison. P1 precedes P2 so diagnostic differences do not imply a changed religious outcome.
    SET domain_outcomes_equal TO EXACT_EQUAL(DOMAIN_EFFECTS(without_result), DOMAIN_EFFECTS(with_result))
    SET reasons_differ TO NOT EXACT_EQUAL(without_result.reason, with_result.reason)
    IF domain_outcomes_equal THEN
        SET status TO UNCHANGED
    ELSE
        SET status TO DIFFERENT
    END IF
    SET note TO EXPLAIN_MODE_EDGES_AND_DIAGNOSTICS(reasons_differ)
    RETURN COMPARISON(status, CHANGED_RULE_IDS(without_result, with_result), note)
END FUNCTION
```

`EMIT_EVERY_FACTOR_COVERAGE` uses all 36 coverage cells, including the original U/A/O distinction, manually audited priority composite mentions and unresolved G candidates; every incomplete factor emits a gap. A is not ready-to-run and U is not permission. `EVALUATE_EVERY_RECORD` and factor enumeration visit all items, not just matches. `OPPOSING_EFFECTS_PROVEN_SAME_SCOPE` requires known, comparable, opposite effects on the same target; merely registering C07 does not assert a realized conflict when the W reading is unresolved. Scope proof and full-domain completeness cannot be set TRUE from absence of a rule. In this release all full-domain completeness flags are FALSE; the helper consequently emits UNKNOWN for all well-formed activity evaluations, while retaining local results.

## 4. Exhaustive architecture path decision table and inventories

`DECISION_TABLE.md` / `decision_table.json` enumerate **28 paths**, including invalid inputs, absent source, source selection, unresolved/OCR records, all categorical ANY/ALL cases, local prohibition pass/reject, partial-record signals, evidenced/unknown cancellations, both conflict states, future complete-domain statuses, and comparison. The table is an engineering partition, not a list of religious priorities. The per-rule appendix maps every source record to these paths. `coverage.json` enumerates **every activity × factor**; `PRIORITY_COVERAGE.md` gives the eight detailed activity audits with linked IDs. No priority factor is silently dropped: tithi, paksha, vara, nakshatra, tara/chandra bala, yoga, karana, lagna/shuddhi, masa/ayana, asta, adhika, kharmas, panchaka, bhadra, hora, choghadiya, Abhijit, Rahu, durmuhurta, varjyam and eclipses are all exposed, plus all remaining corpus factors.

Duplicates are not votes. No duplicate source IDs were found. `coverage.json` records overlapping evidence pairs (PROPERTY_PURCHASE-001/-005; DIKSHA-001/-004) and reused activity passages (SOWING-004/HARVEST-003). The exact duplicate-payload audit is in TEST_REPORT; records are not merged. Karnavedha BS/Kern apparatus parallels remain a single supplied record. `unrepresentable_as_complete_predicate_ids` enumerates **211 records** that cannot be represented as complete checks here (3 partial, 208 fully unresolved).

Rejected candidates are retained as rejected interpretations, not deleted evidence: blanket good weekdays for sagai; Skanda-Shashthi→Chhathi transfer; blanket Mula/Magha ban; global empty-eighth condition; generic all-India combustion/kharmas blackout; corrected Dhruva→Vaidhriti OCR; all-direction stars automatically erasing shula; OR/AND join guessed from directional prose; godhuli overriding all chart checks; Abhijit star=time; vara=hora; Bhadra class=Vishti; panchaka phenomena collapsed; chandra-vasa=natal strength; source whitelists combined by union; debt/fever or surgery/drug rules cross-applied; coin-minting supposed Tuesday conflict (C19); uncertain sowing subtractive list (C19). Specific priority-record rejections and reasons are in RULE_APPENDIX.

### Preserved selectable conflicts and limits

Nine priority selection groups and twelve additional nonpriority provenance/language/scope groups are in `variants.json` (21 total). Nonpriority options are selectable labels only, not a claim of complete elaboration; empty rule links refer to the raw conflict register, not invented activity records. C09 is an arithmetic discrepancy and C19 a rejected would-be conflict, so neither is promoted to a religious tradition. They include simanta month and weekday families (MC 6/8 versus Raman 5/7 and DS alternatives); MC/Raman vivah tithi; Abhijit (MC Wednesday condition, Drik unsuitability, W Narada permission); godhuli qualifications; new-entry quoted star authorities; new-entry lagna (including Raman OCR navamsha exception); entry asta scopes (a **scope difference**, not a contradiction); four departure definitions. The complete 19-entry conflict register is retained even when not atomized. Some group cross-references are contextual, not proof of contradiction. Selecting a family never repairs OCR, resolves an internal compound, removes another factor or supplies missing religious precedence. No MC/NS/DS original-source quotation chain is collapsed.

## 5. Exact fifteen parent criteria — audit ideals, not fabricated source fixes

The criteria below are reproduced verbatim from the supplied parent list. EXTRACT fidelity overrides audit ideals whenever compliance would require inventing religious semantics. PASS_ENGINEERING certifies only the described T3 envelope; PARTIAL_EXTRACT_GAP is not a pass; FAIL_AUDIT_IDEAL is an explicit unmet ideal. No claim of complete religious or 15/15 compliance is made. Full machine-readable findings are in `criteria_audit.json`; `CRITERIA_AUDIT.md` is the standalone table.

| # | Exact parent criterion (verbatim) | Audit result | Real spec/artifact locations | Candid gap / scope |
|---|---|---|---|---|
| 1 | Forward chain deterministic top-down pass no backtracking. | PASS_ENGINEERING | Sections 3.1–3.5; PREPARE_INPUT, EVALUATE_RECORD, CLASSIFY_ACTIVITY, EVALUATE_BOTH. | Bounded forward traversal collects results once per mode. AST recursion is structural traversal, not rule-search backtracking; cancellations operate on retained results. No claim that all natural-language religious conditions are formalized. |
| 2 | Explicit IF/ELSE IF/ELSE not lookup tables. | PARTIAL_EXTRACT_GAP | Sections 3.1–3.5; EVALUATE_PREDICATE and CLASSIFY_ACTIVITY explicit branches. | Membership sets encode actual source values, not a status-dispatch table. Source/variant registries and direction marker rows are lookup data; unresolved category/jurisdiction logic is not rewritten as fake explicit religious branches. Some helper functions remain abstract. |
| 3 | Precompute named AND/OR/NOT booleans; no complex inline tests. | PASS_ENGINEERING | Sections 3.1–3.5; group_selection_needed, reject_selected_option, is_composite_node, prohibition_matches, all_clauses_not_selected, applies, domain_incomplete. | Compound branch tests are replaced by named booleans in normative pseudocode. The validation helper is real validation code, not a claim that unformalized source prose satisfies this ideal. |
| 4 | Name thresholds/arithmetic no magic numbers. | PARTIAL_EXTRACT_GAP | Section 0 exact-value contract; Section 3.2 Named constants and boundary audit. | Categorical sourced constants and engineering numeric limits are named. Religious clock/month/strength thresholds and formulas remain UNKNOWN; quoted quantities are preserved, not executable magic-number defaults. |
| 5 | Number priorities in comments; justify N over N+1; match execution. | PARTIAL_EXTRACT_GAP | Section 1; numbered local P1–P4 comments in Section 3 functions; Section 3.5 aggregation. | Comments justify engineering stage order and match the pseudocode sequence. They do not certify religious precedence. Source priority among factors, overrides and traditions is unresolved; not every unformalized per-rule branch has numbered executable priorities. |
| 6 | Per check open/closed/half-open endpoints; flag mixed boundaries. | PARTIAL_EXTRACT_GAP | Section 3.2 boundary audit; seven normalized clause boundary_policy values; Section 6 Trace C. | Categorical membership uses exact equality, not interval endpoints; transport ordinal range is closed [1,15]. Time-window/month boundaries are UNKNOWN, with possible mixed-boundary comparisons explicitly blocked. No invented clock or ghati endpoints. |
| 7 | Separate selection/evaluation/candidate-comparison functions. | PASS_ENGINEERING | Sections 3.1 SELECT_RECORD/SELECT_CLAUSE; Sections 3.2–3.5 evaluation; Section 3.5 COMPARE_CANDIDATES and COMPARE_RESULTS. | Candidate comparison is distinct from cancellation-mode comparison. It retains both chains and returns NULL preference because no sourced ranking exists. No runnable date-candidate generator or ranking algorithm is claimed. |
| 8 | Every branch fallback named NONE/null unless EXTRACT lacks it. | PARTIAL_EXTRACT_GAP | Sections 0 and 3; initial UNKNOWN/NULL results, NOT_PROVIDED facts, NULL preferred_candidate. | Named envelope fallbacks exist, but not every IF has an explicit ELSE statement. Missing source outcomes remain UNKNOWN rather than an invented religious NONE outcome. Structural data functions retain named empty lists/maps where required. |
| 9 | Boolean flags for optional rules. | FAIL_AUDIT_IDEAL | Section 3.4 apply_cancellations/skip_cancellations; config.json evaluation_modes/source_profiles/tradition_selection. | Cancellation mode has named booleans, but per-optional-rule Boolean configuration flags are not provided. Profile/variant selections remain arrays/string choices. Do not infer optionality of religious rules to fill this gap. |
| 10 | Branch by differing category/tier/jurisdiction/tradition. | PARTIAL_EXTRACT_GAP | Sections 2, 3.1, 3.2 EVALUATE_CLAUSE; variants.json; RULE_APPENDIX.md. | Selection distinguishes profiles/options and O/W eligibility. Ancient-region mapping, many categories and tradition-specific applicability are unresolved; full jurisdiction branches are not supplied. Tiers remain provenance, not invented precedence. |
| 11 | Early RETURN when higher-priority terminal rule fires. | PASS_ENGINEERING | Section 3.5 CLASSIFY_ACTIVITY P1; validation helper invalid-input guard. | Malformed/unknown identifiers are the genuine higher-priority engineering terminal gate and now return immediately with all validation diagnostics. No early religious rejection masks later exceptions, unknowns or conflicts; no sourced higher-priority religious terminal rule is asserted. |
| 12 | RESULT status/valid/computed_value/reason, rejected candidates/reasons. | PASS_ENGINEERING | Section 0; Sections 3.2–3.5 RESULT returns and candidate comparison; Section 4 rejected candidates; RULE_APPENDIX.md; example_output.json. | Classifier results retain four fields, selection rejection, actual citations and gaps. Unranked candidates keep both chains. Auxiliary fact/predicate/report functions have explicitly separate helper shapes, not falsely advertised as classifier RESULT. |
| 13 | Unique status and reason per terminal path including rejection/null. | FAIL_AUDIT_IDEAL | Section 0 status vocabulary; DECISION_TABLE.md paths P01–P28; reason schema and example_output.json. | Statuses are deliberately shared (especially UNKNOWN); not every terminal branch has a distinct status and a branch-specific unique reason ID. Rule/mode/factor IDs aid provenance but do not satisfy the stronger terminal-path uniqueness ideal. Do not claim otherwise. |
| 14 | Name later overrides negating earlier qualification. | PARTIAL_EXTRACT_GAP | Section 3.4 APPLY_CANCELLATIONS and MARK_EXACT_TARGET_CANCELLED; RULE_APPENDIX.md candidates; normalized cancellation_edges. | Candidate exceptions/overrides are named and pre-cancellation evidence retained. Exact targets, trigger scopes and priority remain unresolved; zero executable override edges. Later qualification cannot be negated without textual evidence. |
| 15 | Test missing/malformed, zero/negative,endpoints,barely-pass/fail,empty sets. | PARTIAL_EXTRACT_GAP | Section 6; fixtures.json; validate.py; validation_report.json and TEST_REPORT.md. | Fixtures cover missing/malformed, zero/negative, ordinal limits/neighbours, exact-value transport, empty sets and unresolved-window endpoint abstention. Religious continuous barely-pass/fail boundaries, real cancellation transformations and Dart runtime behavior are not testable from this extraction; no invented thresholds. |

T0–T4 definitions remain traceable to available local files. T3 changes above improve the envelope only; no source predicates, normalized corpus records, citations or religious outcomes were changed. Shared UNKNOWN statuses, absent per-rule optional Boolean flags, source precedence, unresolved endpoints and unknown exception targets remain real audit limitations. Structural artifact validation passing does not mean all audit ideals pass.

## 6. Detailed hand traces — expected status first

### Trace A — expected PASS (local check only), full activity UNKNOWN

Input: canonical vivah; `tithi.day_in_paksha=3`, `tithi.is_amavasya=FALSE`. Target VIVAH-002, MC 6.55 as supplied.

1. Engineering validation: ordinal 3 is an integer in 1..15; explicit FALSE is a present boolean, not missing.
2. Named `is_rikta_member` = MEMBER(3, 4/9/14) = NO_MATCH.
3. Named `is_amavasya` = MEMBER(FALSE, TRUE) = NO_MATCH.
4. ANY has no MATCH and no UNKNOWN → NO_MATCH; no forbid is triggered.
5. Local result: `RESULT(PASS, TRUE, known_forbid FALSE, MC_6_55_PROHIBITION_CHECK_PASSED)`. This does not say tithi 3 is globally good or marriage permitted.
6. Both full activity modes: UNKNOWN/NULL. Other vivah factors, exceptions and conflicts are unresolved; all reasons survive. No early return promotes this check to ALLOW.

### Trace B — expected FORBID (local), full activity UNKNOWN with known-forbid signal

Input: vivah; `tithi.day_in_paksha=4`; amavasya fact absent.

1. 4 is present and valid. MEMBER(4, 4/9/14)=MATCH; absent amavasya child=UNKNOWN.
2. ANY(MATCH, UNKNOWN)=MATCH. The missing-child diagnostic is retained even though the known disjunct establishes this prohibition.
3. Local VIVAH-002 result: FORBID/FALSE, cited MC 6.55, known_forbid TRUE.
4. Evaluate **all** other records and factors; do not stop on the forbid. VIVAH-006/-009 cancellation targeting remains pending; no fabricated global override.
5. Both full modes remain UNKNOWN/NULL. The known source prohibition is not hidden: the reason chain and `known_forbid=TRUE` carry it. WITHOUT applies no cancellation; WITH cannot invent target edges.

### Trace C — expected UNKNOWN at an unsourced boundary

Input: vivah; `vara=Wednesday`; instant alleged to equal an Abhijit window endpoint, but `abhijit.muhurta_active` UNKNOWN/NULL.

1. Wednesday is known. No clock-window construction, ±epsilon or endpoint inclusivity is supplied.
2. VIVAH-007 Wednesday member=MATCH; active-window member=UNKNOWN.
3. ALL(MATCH, UNKNOWN)=UNKNOWN → local UNKNOWN/NULL; MC 6.52–55 reason and boundary gap retained.
4. Do not substitute Abhijit nakshatra or hardcoded midday. Do not return FORBID merely from Wednesday alone.
5. VIVAH-014 and W VIVAH-015 remain individually cited; C07 is pending, not a manufactured realized conflict. Full status UNKNOWN in both modes.

### Trace D — expected UNKNOWN, with Disha Shool marker pair TRUE/TRUE

Input: canonical travel; direction east; vara Monday; nakshatra Jyeshtha.

1. The MC 11.10 marker row yields weekday_marker TRUE, star_marker TRUE.
2. The corpus's compact joint semantics and exact prohibition/exception scope are not independently decoded. No OR/AND religious condition is invented, even when these particular markers coincide.
3. TRAVEL-004 all-direction/urgent-parigha candidate cannot globally cancel a named shula without a verified edge. TRAVEL-005 time/direction exceptions lack duration/endpoints. Return UNKNOWN/NULL with both marker booleans and actual source citations.
4. Direction east + Tuesday + Rohini yields FALSE/FALSE markers but still UNKNOWN, not approval of travel.

### Trace E — expected UNKNOWN for Chhathi

Known newborn birth-day-relative metadata, no sourced election rule. No lunar tithi inferred; zero records and all 36 U factors produce UNKNOWN/NULL in both modes. Empty records do not produce vacuous PASS. Monthly Shashthi or another samskara is rejected as a rule substitute.

Fixtures also cover missing, NULL, malformed string/bool, ordinal zero/negative/15/16, empty value/set/conjunction/activity, exact rational zero, denominator zero, floating point, non-Wednesday false conjunction with retained unknown diagnostics, partial rejection, OCR abstention, invalid direction/variant, source-selection validation, old-entry scope and mode equality. `fixtures.json` holds expected statuses first; `validation_report.json` records actual results. Schema and semantic helper checks are distinct: JSON Schema alone cannot prove source truth, ID uniqueness by subfield, full cross-links or snapshot identity. No Dart runtime execution or astronomical boundary validation is claimed.

## 7. EXTRACT GAPS and actions for J

1. **No full activity classifier yet.** Source corpus is a research tranche, not complete scripture extraction. Do not enable ALLOW/FORBID as final activity answers from local clause outputs. Preserve `full_activity_formalization_complete=FALSE`.
2. **Chhathi source research is genuinely absent.** Find neonatal observance sources; until then leave every factor unknown. Do not ask Jayesh to decide invented religious conventions.
3. Independently verify editions and quoted-source chains; do not treat P/T/O/W or Archive filenames as this extract's verification. Raman/OCR, Narada numbering, broken MC offsets, NS/DS translation layers and original quoted authorities remain unresolved.
4. Atomize all remaining records against actual passages: reference frames, classes, quantifiers, require/prefer/forbid distinctions, quoted-author alternatives, stage/person/calendar scope, precision and temporal overlap. The source's principal-factor matrix does not fully index composite conditions; priority manual mentions are supplements only. Nonpriority composite clauses remain unelaborated but raw/reversible.
5. Resolve exact apavada targets and triggers textually before adding edges. Scope-specific exemptions are not universal priority. Both modes are implemented at architecture level; no real cancellation transformation can currently be tested safely.
6. Disha Shool names are preserved; confirm weekday/star connective, departure event definition, activity subtype, duration/remedy and exception target links before executable journey verdicts. Do not conflate yogini, parigha, chandra-vasa or natal chandra-bala.
7. Missing full tara/chandra-bala tables, yoga namespaces and partial intervals, karana/Bhadra face-tail/locus, lagna purity, masa/ayana convention, angular combustion criteria, adhika/kharmas/regional periods, distinct panchaka models, hora/choghadiya arrays, Abhijit/Rahu/durmuhurta ordering, varjyam offsets and eclipse scope/endpoints remain UNKNOWN. A shared candidate is not activity-specific permission.
8. The exact 15 parent criteria are now mapped verbatim in Section 5 and CRITERIA_AUDIT.md. Address the recorded engineering audit failures without inventing religious semantics; no request for the criteria or owner choice is outstanding.
9. Review source licences before moving quotes/snapshots into any MIT distribution. Reported commit provenance needs independent verification if a repo-level audit is required; this task intentionally did not touch repositories.

### Files and reproducibility

Core: `CRITERIA_AUDIT.md`, `criteria_audit.json`, `SPEC.md`, `schema.json`, `normalized_corpus.json`, `coverage.json`, `variants.json`, `config.json`, `direction_diagnostics.json`, `manifest.json`, `DECISION_TABLE.md`, `decision_table.json`, `RULE_APPENDIX.md`, `PRIORITY_COVERAGE.md`, `fixtures.json`, `example_input.json`, `example_output.json`, `validate.py`, `validation_report.json`, `TEST_REPORT.md`, `snapshot/`.

Validation command:

`/workspace/.venv-muhurta-schema/bin/python /workspace/research/muhurta_activity_rules/architecture/validate.py`

The isolated environment was used because system Python is externally managed. Actual counts/pass status are in TEST_REPORT; fixtures test only the declared extraction/engineering envelope, not religious completeness. All outputs stay local, under the requested architecture directory.
