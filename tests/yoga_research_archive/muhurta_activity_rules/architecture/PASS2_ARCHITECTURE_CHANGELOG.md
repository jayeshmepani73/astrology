# Pass-two architecture changelog — 2.0.0

## Scope and frozen identity

Local-only rebuild of architecture/; no repository edits/push/publication or external messages. Old outputs preserved nonrecursively at `/workspace/research/muhurta_activity_rules/architecture_pass1_backup_20261107/`.

Frozen at **2026-11-07 08:39:45 IST**, 369 input files. Reported revision **7ee68bd**, NOT independently git-verified. Manifest SHA256 `56f9cf2ef7444c88776bd9f3e86b7318c818cf67a59610aeacfc5df32186bdd3`. Frozen rules.json SHA256 `98289aabff1334021321ddcf2f8f5670b0e7da8c972c7c5be7b09ad1502e1283`. Source was frozen before rebuilding; concurrent pass-three additions are diagnostics only. No pass-one or pass-two research generators were executed. Frozen pass2_windows.py/finalize_pass2.py inspected; actual frozen JSON output used, avoiding hardcoded shared writes and side-effect imports.

## Before / after, not conflating source bundles and atomic rules

| Measure | Previous saved architecture | Frozen pass-two architecture |
|---|---:|---:|
| Activities | 59 | 59 |
| Original source records | 214 | 462 |
| Excluded source bundles | No separately split active/provenance ledger | 21 |
| Active evidence ledger | 214 original records | 441 (not all atomic conditions) |
| Source-tagged atomic_condition | Not separately asserted | 246 |
| Other active evidence / guardrail records | Not separately asserted | 195 |
| Split children replacing parents | Not separately asserted | 82 |
| Complete bounded clause models | 3 | 53 |
| Partial models | 3 | 4 |
| Fully unresolved records | **208, excludes the3 partial** | **384, excludes the4 partial** |
| Factor vocabulary / coverage cells | 36 / 2,124 | 46 / 2,714 |
| Source window profiles | Shared candidate sections, not comparable algorithms | 17 |
| Windows with some executable definition | No comparable whole-window claim | 14: 8 exact-bound plus6 partial/mapping/arithmetic |
| Exact executable exception edges | 0 | 2 |
| Selectable variant groups | 21 | 32 |
| Chhathi records | 0 | 12 |
| Contracts records | See preserved source | 21 |
| Fixtures passing | 56 | 142 |
| Consistency checks | 87 (different suite) | 65 |
| Independent primary verifications this run | 0 | 0 |

Partition: 53 complete +4 partial +384 fully unresolved =441 active; +21 bundles =462 original records. The old partition was3 complete +3 partial +208 fully unresolved =214. Neither complete label implies full activity completeness. All462 raw records roundtrip exactly; copied parent context is provenance, not an extra active vote. All21 parents/82 children have exact bidirectional lists; none is evaluated twice. All59×46 cells are represented, with active/provenance IDs separate.

## Actual bounded classifier effects

53 complete clauses: 19 FORBID, 15 REQUIRE, 9 RECOMMEND, 5 DISFAVOUR, 2 ORDINARY, 2 ALLOW, 1 EXEMPTION_DECLARATION. The4 partial prohibition records can expose known/active forbid signals while their source record outcome stays UNKNOWN; 384 active records are wholly unformalized.

- **Explicit source-bounded ALLOW:** only Chhathi -005 customary day6/7 choice with chosen custom/day equality, and -009 representation alternatives. These are single-dimension permissions, not full ritual/date approval.
- **Explicit source-bounded FORBID:** complete clauses within vivah, simantonnayana, griha_pravesh_new, travel (including the four explicit OR-linked Disha Shool children). Requirements/recommendations/ordinary/disfavour do not become ALLOW/FORBID.
- **No complete single-clause ALLOW/FORBID model:** every other activity, including sagai, old/emergency entry and return entry. Their evidence remains present; some have distinct executable requirements/recommendations.
- **Full activity ALLOW/FORBID:** none of the59. All full aggregates retain UNKNOWN, factor gaps, local reasons and known/active prohibition signals. No positive-list complement, automatic source-priority hierarchy or complete-activity witness is invented.

## Actual cancellation differences

1. EX-RAMAN-NEWENTRY-NAVAMSHA: target GRIHA_PRAVESH_NEW-007-C03 only; movable sign +Taurus navamsha gives WITHOUT FORBID versus WITH CANCELLED.
2. EX-RAMAN-SHORT-TRAVEL-PANCHAKA: TRAVEL-014→TRAVEL-012 only; ordinary_short_journey +favourable tara +supplied Raman Chora remainder6 gives WITHOUT FORBID versus WITH CANCELLED. Unrelated Disha Shool remains active in the full travel fixture.

Both edges keep the original cited restriction. CANCELLED is NULL-valid, never ALLOW. Missing trigger makes a known target pending/UNKNOWN. Explicit Boolean opt-out preserves base outcome. No other inferred cancellation or endpoint inclusion was supplied.

## Criteria / validation improvements

Exact15 parent criteria appear verbatim in SPEC section5 and CRITERIA_AUDIT.md/json, linked to actual locations. Criteria9 and13 now have six explicit Boolean optional flags and unique (status, entity+terminal_path) root identity. Schema/fixtures additionally validate real status/path and valid/status coherence, exact active-profile links and all46 factors. The142 actual fixtures exercise **all32 terminal paths** and real predicate, source-grade, exception, aggregation, malformed/missing/empty/zero/negative/endpoint/barely-inside/outside behavior. This is path coverage, not proof of every possible source interpretation.

Partial audit ideals remain2/4/5/6/8/10/14/15; no universal religious precedence, fallback, missing threshold or original-authority scope was fabricated to make an ideal pass. All-artifact consistency passing is not all-criteria certification.

Actual pinned invocation: `/workspace/.venv-muhurta-schema/bin/python /workspace/research/muhurta_activity_rules/architecture/validate.py`. Python3.13.5 / jsonschema4.26.0; pinned dependency recreation instructions in ENVIRONMENT.md / requirements.txt. System python3 need not have jsonschema. No Dart runtime implementation/test is claimed; integer/rational/null transport is language-neutral and Dart-safe.

## Source verification limits and outstanding conflicts

Supplied P288/T161/W4/O9 and source classes jyotisha326/smriti73/nibandha50/shruti5/purana7/custom1 were counted from raw payloads. They remain source-author claims. Domain models T2, engineering T3, conflict relations T4; zero independent primary verification in this run. Scan-link existence/hashes are not visual collation. Chhathi day-stage distinctions replace the old all-unknown/zero-record assumption; missing birth/yama/pradosha counting is still missing.

32 explicit variant groups retain month-school, weekday, tithi, Abhijit, godhuli, new-entry stars/lagna, asta, travel departure and new pass-two conflicts. P2-C02's unverified opposing witness remains unverified; Thursday Toya remains unknown; printed Raman Dhruva and varjyam digits remain unrepaired. Profile-local witness choice is not a universal religious priority. Temporal overlap/cancellation scopes and many endpoints remain unresolved.

Actionable next work: primary edition verification; source-supported factoring of195 non-atomic active records; scopes and target links for remaining apavadas; astronomical/event-counting conventions; exact endpoint and variant definitions; complete school-specific factor obligations. Later pass-three reconciliation requires a new frozen revision.

## Concurrent source drift

The latest actual validation reports 0 changed, 0 missing and 414 newly added live files relative to this freeze. Exact paths are in observed_source_changes.json / validation_report.json; these are not consumed. Drift may continue after this report. The validator rechecks it on every invocation without altering shared research. Frozen provenance/hashes, not a claimed live repository revision, determine this architecture.

## Per-activity model/effect inventory

Counts below exclude provenance bundles. ALLOW/FORBID columns mean only fully modeled explicit single-clause effects. All full-activity results remain UNKNOWN.

| Activity | Raw records | Excluded bundles | Active | Complete clauses | Partial | Fully unresolved | Local ALLOW IDs | Local FORBID IDs |
|---|---:|---:|---:|---:|---:|---:|---|---|
| sagai_vagdana | 2 | 0 | 2 | 0 | 0 | 2 | NONE | NONE |
| vivah | 36 | 3 | 33 | 16 | 0 | 17 | NONE | VIVAH-002, VIVAH-007, VIVAH-013, VIVAH-014, VIVAH-011-C01, VIVAH-011-C02, VIVAH-011-C03, VIVAH-012-C03, VIVAH-023, VIVAH-024 |
| simantonnayana | 30 | 1 | 29 | 13 | 2 | 14 | NONE | SIMANTONNAYANA-024, SIMANTONNAYANA-025, SIMANTONNAYANA-026 |
| pumsavana | 26 | 1 | 25 | 0 | 0 | 25 | NONE | NONE |
| garbhadhana | 7 | 0 | 7 | 0 | 0 | 7 | NONE | NONE |
| jatakarma | 8 | 0 | 8 | 0 | 0 | 8 | NONE | NONE |
| chhathi_shashthi_puja | 12 | 0 | 12 | 8 | 0 | 4 | CHHATHI_SHASHTHI_PUJA-005, CHHATHI_SHASHTHI_PUJA-009 | NONE |
| namkarana | 15 | 0 | 15 | 0 | 0 | 15 | NONE | NONE |
| nishkramana | 5 | 0 | 5 | 0 | 0 | 5 | NONE | NONE |
| annaprashana | 23 | 1 | 22 | 0 | 0 | 22 | NONE | NONE |
| mundan_chudakarana | 20 | 0 | 20 | 0 | 0 | 20 | NONE | NONE |
| karnavedha | 10 | 1 | 9 | 0 | 0 | 9 | NONE | NONE |
| vidyarambha | 6 | 0 | 6 | 0 | 0 | 6 | NONE | NONE |
| upanayana | 27 | 0 | 27 | 0 | 0 | 27 | NONE | NONE |
| keshanta | 9 | 0 | 9 | 0 | 0 | 9 | NONE | NONE |
| samavartana | 3 | 0 | 3 | 0 | 0 | 3 | NONE | NONE |
| griha_pravesh_new | 17 | 1 | 16 | 3 | 1 | 12 | NONE | GRIHA_PRAVESH_NEW-007-C03 |
| griha_pravesh_old | 3 | 0 | 3 | 0 | 0 | 3 | NONE | NONE |
| griha_pravesh_after_travel | 2 | 0 | 2 | 0 | 0 | 2 | NONE | NONE |
| bhoomi_pujan_shilanyas | 9 | 0 | 9 | 0 | 0 | 9 | NONE | NONE |
| vastu_shanti | 4 | 0 | 4 | 0 | 0 | 4 | NONE | NONE |
| property_purchase | 14 | 2 | 12 | 0 | 0 | 12 | NONE | NONE |
| vehicle_purchase | 4 | 0 | 4 | 0 | 0 | 4 | NONE | NONE |
| gold_jewellery_purchase | 4 | 1 | 3 | 0 | 0 | 3 | NONE | NONE |
| business_shop_opening | 10 | 1 | 9 | 0 | 0 | 9 | NONE | NONE |
| new_job | 3 | 0 | 3 | 0 | 0 | 3 | NONE | NONE |
| contracts | 21 | 0 | 21 | 6 | 0 | 15 | NONE | NONE |
| travel | 24 | 2 | 22 | 7 | 1 | 14 | NONE | TRAVEL-003-C01, TRAVEL-003-C02, TRAVEL-003-C03, TRAVEL-003-C04, TRAVEL-012 |
| surgery_medical | 14 | 2 | 12 | 0 | 0 | 12 | NONE | NONE |
| starting_medicine | 3 | 0 | 3 | 0 | 0 | 3 | NONE | NONE |
| sowing | 4 | 0 | 4 | 0 | 0 | 4 | NONE | NONE |
| harvest | 3 | 0 | 3 | 0 | 0 | 3 | NONE | NONE |
| well_digging | 4 | 0 | 4 | 0 | 0 | 4 | NONE | NONE |
| idol_pratishtha | 6 | 0 | 6 | 0 | 0 | 6 | NONE | NONE |
| yajna_havan | 6 | 0 | 6 | 0 | 0 | 6 | NONE | NONE |
| diksha | 4 | 0 | 4 | 0 | 0 | 4 | NONE | NONE |
| loans | 11 | 2 | 9 | 0 | 0 | 9 | NONE | NONE |
| legal_matters | 9 | 2 | 7 | 0 | 0 | 7 | NONE | NONE |
| cradling | 1 | 0 | 1 | 0 | 0 | 1 | NONE | NONE |
| upaveshana | 1 | 0 | 1 | 0 | 0 | 1 | NONE | NONE |
| tree_planting | 2 | 0 | 2 | 0 | 0 | 2 | NONE | NONE |
| ploughing | 2 | 0 | 2 | 0 | 0 | 2 | NONE | NONE |
| grain_storage | 2 | 0 | 2 | 0 | 0 | 2 | NONE | NONE |
| new_grain_eating | 2 | 0 | 2 | 0 | 0 | 2 | NONE | NONE |
| new_clothes | 2 | 0 | 2 | 0 | 0 | 2 | NONE | NONE |
| jewellery_wearing | 1 | 0 | 1 | 0 | 0 | 1 | NONE | NONE |
| jewellery_manufacture | 1 | 0 | 1 | 0 | 0 | 1 | NONE | NONE |
| cattle_trade | 3 | 0 | 3 | 0 | 0 | 3 | NONE | NONE |
| debt_repayment | 3 | 0 | 3 | 0 | 0 | 3 | NONE | NONE |
| shaving | 2 | 0 | 2 | 0 | 0 | 2 | NONE | NONE |
| medicine_preparation | 7 | 1 | 6 | 0 | 0 | 6 | NONE | NONE |
| bath_after_illness | 1 | 0 | 1 | 0 | 0 | 1 | NONE | NONE |
| bride_entry | 2 | 0 | 2 | 0 | 0 | 2 | NONE | NONE |
| dviragamana | 2 | 0 | 2 | 0 | 0 | 2 | NONE | NONE |
| royal_coronation | 4 | 0 | 4 | 0 | 0 | 4 | NONE | NONE |
| vedarambha | 1 | 0 | 1 | 0 | 0 | 1 | NONE | NONE |
| upakarma | 1 | 0 | 1 | 0 | 0 | 1 | NONE | NONE |
| boat_building | 2 | 0 | 2 | 0 | 0 | 2 | NONE | NONE |
| coin_minting | 2 | 0 | 2 | 0 | 0 | 2 | NONE | NONE |
