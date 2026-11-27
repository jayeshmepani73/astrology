# CHANGELOG — architecture_pass8_final

## 8-FINAL-1.0.0 (2026-11-27)
* Froze 8 inputs with sha256 (`FROZEN_INPUTS_MANIFEST.json`).
  * The corpus has 2375 records (1137 core_29 + 1238 extended_list); 999 are the 8-CORE records and +186 core / +1190 extended are new.
  * The other inputs are 415 corrections, conflicts P8-C01..C05, report_ra.md and work_name_map.json.
* Formalization: 3032 clauses (A 1405, F 840, X 425, N 200, D 76, E 72, R 9, W 5).
* Corrections: 415/415 applied, 0 rejected.
  * Overlays cover 52 records and 66 gating clauses; the 5 overlays from 8-CORE are kept.
  * 257 confirmations.
  * 106 annotations, classed as gap confirmed, architecture input, partial, unavailable input, reading, page reread or definition evidence.
* New nodes `dfrac`, `dpart`, `nfrac`, `moonhouse`, `joff`. The wrappers can now hold `&`/`|`.
* Fixes:
  * `seg` comma: J-55.
  * Veda values normalized to rig/yajur/sama/atharva.
  * Missing X markers on 31 extended-record lines.
* **`include_extended_list_texts` is ON by default (J-62, relayed by J).** The toggle is kept, and both modes are validated.
* Conflicts register (competing votes, no tie-break). The visha tables are kept per work. report_ra items 15–22 are implemented.
* `MAX_COMBINATIONS` raised to 16384 (J-63).
* UC parity now runs against the UC-1.0.0 source pinned in git, because the astro_muhurta working tree changed after 8-CORE.
* **Build-script note:** a box replacement wiped `architecture_pass8/build/` and `architecture_pass8_final/build/`.
  * `build_pass8.py` was recovered byte-identical; its sha matches the 8-CORE manifest. It is in `recovered_8core_build/` for reference.
  * `p8dsl.py` was reconstructed (not byte-identical). It is validated by reproducing the 8-CORE corpus.
  * `make_input_manifest.py` was rewritten.
  * The scripts now live in `buildscripts/`, because folders named `build` are wiped.
  * Nothing was written back into `architecture_pass8/`.
* Unchanged: architecture/, architecture_pass8/, rules.json, frozen_* folders, backups, the astro_muhurta worktree. No commits.
