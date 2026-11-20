# CHANGELOG — architecture_pass8

## 8-CORE-1.0.0 (2026-11-20)
* Froze pass-8 inputs (999 records = 951 core_29 + 48 extended_list; 82 corrections; snapshot 16:56 IST) with sha256 manifest.
* Hand formalization of every record in P8DSL (`formalization/`, 42 activity files + correction overlay; 1176 clauses:
  A 511, F 325, N 145, X 116, E 38, D 31, R 6, W 4).
* Corrections: 82/82 applied (69 non-gating rechecks confirmed, 8 annotations, 5 overlays: SAGAI_VAGDANA-011 deva-star gloss
  (also propagated to VIDYARAMBHA-P8-001/003), VIVAH-019 alternative view, VIVAH-111 permit-any, VIVAH-020 custom deferral,
  BRIDE_ENTRY-011 after sunset). 0 rejected.
* New artifacts: corpus_pass8 (quote pins), profiles_pass8 (certificates by switch × extended mode), variants_pass8 (39 groups),
  constructs, unified_pass8 (UC-1.0.0 + pass 8), ui_text_lists (core/extended), not_formalizable_pass8, clause_deltas, counts_pass8,
  evaluation_spec_pass8 (+ .md), conformance_fixtures_pass8.
* Evaluator (spec + unified layers), window scanner, validator (reuses 1.0.2 validate.py in memory).
* New constructs: kshaya paksha, event-relative suspending window, Savitri interval stage, performer state, entry type,
  source-scoped exemptions, primary vs fallback, pratikula embargo, varna/birth-order/sex/shakha inputs, Venus direction,
  lagna sets, general rules as default support.
* Judgment calls J-32…J-51 (SPEC_PASS8.md); code/doc gaps of UC-1.0.0 (CODE_DOC_GAPS.md).
* Unchanged: architecture/ (1.0.2), rules.json, frozen_*, backups, astro_muhurta worktree.
