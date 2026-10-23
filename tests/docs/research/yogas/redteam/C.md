# Red-team — Batch C (Raja / Neechabhanga / Raman; audit_C)
## Executive judgment
Batch C is mostly confirmed. One serious problem: the Neechabhanga patch's rule R3, "lords in mutual kendras", is attributed to PD 7.27, but PD 7.27 says the lords are "केन्द्रे", in a kendra from lagna. "Mutual" is invented. R4 applies a general raja-yoga verse (PD 7.28) to neechabhanga, which is an extension. The BPHS 34 placement branch is not supported by the text.

## Table
| ID | Yoga | Audit verdict | Cited source | What source actually says (quote + URL) | Red-team classification | Invented assumptions | Recommended action |
|---|---|---|---|---|---|---|---|
| C-1 | Neechabhanga R3 | Wrong (old code) → new R3 "mutual kendra" | PD 7.27 | "केन्द्रे": both lords in a kendra. https://vedicpupil.in/library/books/phaladipika/chapter-7 | **Overturned** (the patch's R3 wording) | The "mutual" reinterpretation | Change R3 to kendra from lagna (or Moon) |
| C-2 | Neechabhanga R4 | Added | PD 7.28 | A general raja-yoga verse about aspect by the sign lord | **Downgrade to Alternate** (extension) | Applying the verse to neechabhanga | Move it behind an option |
| C-3 | Neechabhanga old rule 2 (planet exalted in the debilitation sign) | Wrong | PD 7.26-30 | Not in PD. It is the traditional "some say" view. | **Downgrade to Alternate** | — | Keep it as an option |
| C-4 | BPHS 34 raja yogas (exchange, conjunction, aspect, yogakaraka, exclusion) | Wrong / gaps | BPHS 34.11-15 | Verified: 34.11 sambandha, 34.13 yogakaraka, 34.15 exclusion | **Confirmed** | — | Apply |
| C-5 | BPHS 34 placement branch (trikona lord in a kendra / kendra lord in a trikona) | Added | BPHS 34.11 | Not clearly in the verse | **Unverified** | Placement branch | Mark it as an Alternate until sourced |
| C-6 | Indra #66, Brahma #65, Gauri #28 | Wrong | Raman 1947 (archive.org 314068300ThreeHundredImportantCombinationsOfBVRaman1947Ed) | Text matches the audit, including Gauri's "another school" | **Confirmed** | — | Apply |
| C-7 | Siva #63 | Wrong | Raman (secondary) | The OCR has only the table-of-contents entry | **Unverified** | — | Get a scan of p.#63 |
| C-8 | Harsha / Sarala / Vimala | Wrong | Raman #109-111; PD 6.57 | Raman says "respectively", which is ambiguous. PD 6.57 adds the malefic clause. | **Confirmed**, with an Alternate note | — | Apply, with an option |
| C-9 | Parijata | Correct | JP 7.156 | Matches | Agree | — | — |

## Unverified resolved (2026-10-23 23:10 IST, using the typed e-texts in yoga_sources/)
- **C-5 → RESOLVED.** BPHS 34.11 (par3140.itx) reads "parasparagR^ihopagau | ekabhe dvau sthitau vApi hyekabhe.anyataraH sthitaH | pUrNadR^iShTyexitau". That lists exchange, conjunction, one planet in the other's sign, and mutual aspect, with no generic placement branch. 34.13 adds a yogakaraka in a kendra or kona. The v2 default  is Confirmed.
- **C-7 Siva #63:** still Unverified. Raman is not in the e-texts.
