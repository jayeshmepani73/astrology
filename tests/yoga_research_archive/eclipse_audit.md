# Eclipse audit (Python / Dart / panchang-core PHP @08bb05c)
Reference: panchang-core scripts/output/amanta/en/eclipses_2026_2035.json (Bhuj).
## Done
- astrology c6d34d9 (main, pushed): eclipse_service.py aligned to PHP; full Bhuj 2026-2035 identical (0 diffs); new tests/test_eclipse_service_php_parity.py (8 pass); output/panchanga/eclipses_2026_2032.json regenerated.
- nirnay 3058743 (feat/astrology-port-base, pushed): lib/astrology/astronomy/eclipse_service.dart port + jme_compat eclipseLunarPenumbral; goldens regenerated; layer10 eclipse parity pass.
- nirnay 66b1017 (pushed): lib/src/engine/eclipse.dart aligned to PHP; Bhuj 2026-2035 0 diffs; test/eclipse_engine_parity_test.dart passes; panchang_service getEclipses reads ISO date, keeps dd/MM/yyyy keys; tracker row 23 + line 26 updated.
## Status: complete. panchang-core: no clear bugs found.
## Notes
- jme_extensions.jdToUtcDateTime rounds ms (PHP floors); not edited (shared, festival risk); eclipse engine uses local floor conversion.
- Pre-existing failure: test_today_payload_matches_php_post_94_shape_for_nishita_yatra_and_vrata_parana (fails on clean HEAD).
2026-10-31 audit done: all 140 astrology source files tracked; only non-yoga code change since 733e3fd is eclipse (synced). Rectification scripts left unported (one-off). Tracker commit pushed.
