# Red-team — Batch F (Tajika; audit_F)
## Executive judgment
I verified the key claims against Gansten's critical edition of Hāyanaratna (Brill, open access; cached in audit_F/src/hr_full.txt).

The Ikkavala definition (ST 2.17) is confirmed. However, the same passage quotes Yādava, who defines Ikkavala as an aspect between just two planets in angles or succedent houses. That is close to the old code, so the old Ikkavala is a Downgrade to Alternate, not simply Wrong.

The Hāyanaratna gives no explicit rule for the ithasala orb choice (moiety vs own orb), so both conventions are operational. I did not individually re-fetch the TBh and TYS verses; those items are Unverified.

## Table
| ID | Yoga | Audit verdict | Cited source | What source actually says (quote + URL) | Red-team classification | Invented assumptions | Recommended action |
|---|---|---|---|---|---|---|---|
| F-1 | Ikkavala | Wrong | ST 2.17 (via HR 3.2) | "If all the planets are in an angle or a succedent house, that is ikkavala…" (Gansten, Hāyanaratna 3.2, p.253). Yādava: "an aspect between just two planets occupying angles or succedent houses" (p.257) | **Confirmed** as Balabhadra's default. The old pair-based code is a **Downgrade to Alternate** (Yādava). | — | Add a Yādava option |
| F-2 | Induvara | Wrong | ST 2.17 | "If the planets are in a cadent house, that is induvāra" | **Confirmed** (the old Moon–benefic test matches neither view) | — | Apply |
| F-3 | Ithasala orb (moiety vs own orb) | Wrong (moiety) | ST 2.14 via HR | "A planet gives the particular results of its aspects within its own orb of light" | **Downgrade to Alternate**: the verse is about results, not the pairing threshold | Max-of-orbs default taken from worked examples | Keep both. Document the choice. |
| F-4 | Minute boundary / "weak" / enemy scheme | Various | TBh 4.13-30, TYS 6.x | Not re-fetched | **Unverified** | 1″ boundary; "weak" operationalisation; enemy-scheme choice | Mark as operational |
| F-5 | Other configurations (Kambula, Manau, Khallasara, etc.) | Various | HR 3.7-3.10 | Chapter headings confirmed (pp.285-331); content not re-checked | **Unverified** | — | Spot-check |

## Re-check 2026-10-23 22:50 IST
Unchanged. I compared mtimes and content against what I reviewed:
- patches/F01–F04: mtime 2026-10-23 22:26:15 IST.
- audit_F.md: 22:28:14 IST.
- Both predate my red-team write (22:38) and nothing newer exists. orb_mode is still "either_own" (moiety, swifter_own and tilaka12 are options).
- The ikkavala_induvara docstring names the Yādava alternate (TYS 6.5) but the code does not implement it, so F-1's recommendation still stands.
- tests/test_tajika_configurations_F.py and test_jaimini_yogada_F.py have mtime 22:46:27 IST, but their content is identical to F04_tests.patch (they were re-applied or touched, not revised).

## Unverified resolved (2026-10-23 23:10 IST, using the typed e-texts in yoga_sources/)
- No Tajika e-text (TBh, TYS, HR) is in the round-2 library, so F-4 and F-5 remain Unverified.
