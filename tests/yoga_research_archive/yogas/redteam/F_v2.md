# Red-team F v2 — q12b / q11b adoption (2026-10-23 IST)
Scope: audit_F.md "q12b / q11b adoption", matchmaking/RULESET.md R-KJ-01, R-KJ-07..10. Nothing in the audits, code or patches was modified. The tests ran on copies in /tmp.

## Tests (/workspace/venv-astro)
- /workspace/audit_F/repo (copy /tmp/fr): **26 passed**.
- /tmp/amain + research patches F01–F04 (copy /tmp/fv2): 25 passed. **F04 is stale**: it lacks test_swifter_own_gap_equal_orb_inside, so the patch set ≠ repo.

## Fixed
1. **q11b / R-KJ-01** (bāla-vidhavā parihāra) cites MC 6.7. This is **Confirmed**: the Hindi edition (muhurta-chintamani djvu L4215–4227) reads "बालविधवायोगपरिहारः … सावित्रीव्रत … विष्णुप्रतिमा/अश्वत्थ/घट".
2. **q12b: the orb boundary is inclusive (gap ≤ orb).** This is **Confirmed** as the operational reading of ST 2.42 / HR 3.6, the "within the orb" rule. The repo test covers it (F-4 from v1 is resolved for the boundary; no verse gives a numeric width).
3. **either_own, tilaka12 and moiety are present as options.** This is Confirmed. Tājikatilaka (HR comm.) says "either within [the planets'] own orbs of light or within twelve degrees", which supports both either_own and tilaka12.

## Open
4. **The default orb is swifter_own → Downgrade to Alternate (Interp, not wrong).** HR 3.3/3.4 only say "within their own orbs" (plural). TBh 4.13 (yamayā) reads "a slower planet within its orb". The TN commentary on 2.5-6 is one reading. No verse makes swifter_own the exclusive rule, so it should be labelled Interp. test_orb_modes_tys_6_21 documents that TYS 6.21 is not an ithasala under the default.
5. **R-KJ-07..10 (Muhurta Ganapati): Unverified.** The 1885 OCR is illegible, and RULESET itself flags them "scan-unverified". Keeping the default off is correct.
6. F-5 from v1 is still Unverified (no change).

## New
7. **Merge conflict with A.** audit_F/repo astrology/tajika/yogas.py:370 has `if sun_lon:`, which is falsy at 0.0° Aries and so is a real bug. A commit 18 changes that same line to `is not None`. Take A's version when merging.
8. **Stale patch F04.** The patches must be regenerated from the repo before handoff.

## Counts
Confirmed 3 (MC 6.7, inclusive boundary, either_own/tilaka12 options) · Downgrade to Alternate 1 (swifter_own default) · Unverified 2 (R-KJ-07..10, F-5) · Overturned 0 · New engineering 2.

## Go/no-go
**Conditional GO.** Conditions: (a) regenerate F04 so the patches reproduce the 26 tests; (b) resolve yogas.py:370 using `is not None`; (c) label the swifter_own default as Interp in the docstring and in audit_F.
