# Red-team — Batch G (Garga Hora + Phaladeepika; audit_G)
## Executive judgment
The Garga Hora content matches both Santhanam's edition (audit_G/gh.txt) and the astrojyoti online text. Astrojyoti numbers the sutras differently: it merges some items early, which gives about a +2 offset after sutra 23. That explains the numbering mismatch; it is not an error.

**Pushkala is mistranslated in the audit.** PD 6.19 "जन्मेशे सहिते विलग्नपतिना केन्द्रेऽधिमित्रर्क्षगे" makes the janmeśa (lord of the Moon's sign) the planet joined with the lagna lord. It is not the Moon itself.

GH 21 uses a dignity proxy for sthāna-bala, which is invented.

## Table
| ID | Yoga | Audit verdict | Cited source | What source actually says (quote + URL) | Red-team classification | Invented assumptions | Recommended action |
|---|---|---|---|---|---|---|---|
| G-1 | GH 8-9 Rahu/Moon arishta | Wrong | GH (Santhanam) | astrojyoti: Rahu in the ascendant, Moon in 6/9; Rahu in the 4th, Moon in an angle | **Confirmed** | — | Apply |
| G-2 | GH 20-25 bhanga set | Wrong | GH | astrojyoti 18-23 (offset): Jupiter in an angle/trine or own/exaltation, etc. | **Confirmed** | — | Apply |
| G-3 | GH 21 (Ju/Ve/Me in angles with positional strength) | Wrong | GH | "with positional strength" | **Confirmed**, with an operational note | Dignity proxy for sthāna-bala | Use shadbala sthāna-bala when available |
| G-4 | GH 32 Chatra | Wrong | GH | astrojyoti 30: "all planets in the Ascendant, 2nd, 7th and 12th" | **Confirmed** | Whether the nodes count | Option for nodes |
| G-5 | GH 52 | Wrong | GH | gh.txt: "Saturn occupies Aquarius, Mars Capricorn, and the Moon Aries while the 2nd house is occupied by the Sun… paternal wealth" | **Confirmed** | — | Apply |
| G-6 | GH 55 | Wrong | GH | gh.txt notes: "Moon, Mars, Mercury and Saturn should be within the orbs of Venus and Jupiter… ahead of Venus in the 12th and before the planet Jupiter" | **Confirmed** (the OCR is two-column and jumbled) | — | Apply |
| G-7 | GH 33/35/56-59/63-65 | Various | GH | Not individually located in the OCR | **Unverified** | — | Check the PDF pages |
| G-8 | Pushkala | Wrong (spec "L1 conj Moon") | PD 6.19 | "जन्मेशे सहिते विलग्नपतिना केन्द्रेऽधिमित्रर्क्षगे" (lord of the Moon-sign with the lagna lord, in a kendra or adhimitra sign; a strong planet aspects the lagna). https://vedicpupil.in/library/books/phaladipika/chapter-6/verse-19 | **Overturned** (audit mistranslation) | Moon in place of janmeśa | Fix the spec |
| G-9 | Vahan / Prasada / other | Various | — | Not checked | **Unverified** | — | — |

## Unverified resolved (2026-10-23 23:10 IST, using the typed e-texts in yoga_sources/)
- **G-7 and G-9:** no Garga Hora Sanskrit e-text exists, so both remain Unverified.
- **G-3:** BPHS 27.34–36 sthana minimums (165/133/96) are Confirmed in par2130.itx (see G_v2.md).
