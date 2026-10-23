# Benefic vs malefic Moon: the classical definitions (research for the JME engine)
Compiled on 23 Oct 2026 (IST). Tags: **VQ** = verbatim from the English translation's OCR; **TRANSCRIBED** = copied by eye from a scan (nothing in this report needed it); **Interp.** = my reading.
The verbatim excerpts, with file and line refs, are in `excerpts_VQ.txt`. I used no Swiss Ephemeris or AGPL code as a source.

## Key conclusion
1. **The root texts give a binary rule.** BPHS, Brihat Jataka, Jataka Parijata, Phaladeepika, Hora Sara and Uttara Kalamrita all classify the Moon as **waning (kṣīṇa / Krishna paksha) = malefic** and **waxing = benefic**. None of them states a degree threshold for this classification.
2. **The "8th tithi to 8th tithi" boundary comes from translators, not root verses.** It appears in the translators' glosses of Uttara Kalamrita and in B.V. Raman. It is not a separate rule. It is the binary rule with the cut moved to the half-Moon points, i.e. elongation 90° to 270° = benefic.
3. **The three-band scheme is a strength rule, not a nature rule.** The bands are 0–120°, 120–240° and 240–360°. Jataka Parijata 2.10, Hora Sara ch.3 and the Yavana view cited from Saravali give it. Santhanam says explicitly that this scheme is about strength, not about benefic or malefic nature.
4. **Paksha Bala is continuous.** It is BPHS 27.10-11: elongation folded to 0–180°, divided by 3, in shashtiamsas. The Moon's value is doubled. Paksha Bala also serves as the Moon's Cheshta Bala (BPHS 27.18). It does not decide whether the Moon is benefic.
5. **Recommendation (Interp.):** make the nature boundary configurable:
   - Default `PAKSHA`: elongation (Moon − Sun) mod 360 < 180° = benefic. This is the reading of the root texts, PVR and Parashara's Light.
   - `ASHTAMI`: 90° ≤ elongation < 270° = benefic.
   - Model strength separately, with Paksha Bala and the optional 120°/240° bands.
   - Allow the benefic-association override (JP 2.10, Santhanam's note on BPHS 3.11) as an option.

## Text-by-text table
| Text / ref | Says | Boundary | Tag |
|---|---|---|---|
| BPHS 3.11 (Santhanam) | "Sun, Saturn, Mars, decreasing Moon, Rahu and Ketu … are malefics while the rest are benefics." | Increasing vs decreasing | VQ |
| BPHS 3.11, Santhanam's note | "When the Moon is ahead of the Sun but within 120°, she has medium strength. Between 120° to 240° she is very auspicious … From 240° to 0° she is bereft of strength. This is Yavanas' view, vide P. 70 of my English Translation of Saravali. This view is, however, related to the Moon's strength …" He adds that a waning Moon conjunct or aspected by a benefic "turns a benefic". | 120/240° (strength) | VQ (note, not verse) |
| BPHS 27.10-11 (Paksha Bala) | (Moon − Sun); "if … exceeds 6 signs, deduct … from 12", ÷3 = benefics' Paksha Bala; malefics get 60 − that. The Moon's value is "always doubled". The note adds: "The Moon in dark half is a malefic." | Continuous; nature rule = paksha | VQ |
| BPHS 27.18 | "The Moon's Paksha Bala will itself be her Cheshta Bala." | – | VQ |
| Brihat Jataka ch.2, sloka 5 or 6 (Sastri; the OCR page header reads "Sl. 6", so check the number on the scan) | "The waning Moon, the Sun, Mars and Saturn are known as malefic planets." | Waning | VQ |
| BJ 2.5, Sastri's notes | "The Moon in conjunction with or in the two signs on either side of the Sun is weak … a very weak Moon, must be treated as malignant." | Sign-based, about ±2 signs | VQ (commentary) |
| Jataka Parijata 2.8-9 (Sastri Vol I) | "The Moon, Mercury, Jupiter and Venus are auspicious … But the waning Moon … are malign." | Waning | VQ |
| JP 2.9, Sastri's note | Quoting other authorities: "The Moon is therefore weak only on the 14th and 15th days of her waning. The Moon is generally a benefic." | Krishna 14–Amavasya only | VQ (OCR cleaned) |
| JP 2.10 | "In the first period of ten days … moderate strength … second … very auspicious … third … no strength, but … auspicious if … aspected by benefic planets." Sanskrit: śuklādi-rātri-daśake … (vedicpupil.in) | Tithis 1–10 / 11–20 / 21–30, i.e. 0–120 / 120–240 / 240–360° | VQ |
| Phaladeepika 2.27 (Sastri) | "The waning Moon, the Sun, Mars, Rahu, Ketu and Saturn are known as malefic planets." | Waning | VQ |
| Phaladeepika 4.5, 4.21 | The Moon is "strong and auspicious when she has her full Paksha bala"; Pakshabala "is of special importance to the Moon". | Continuous | VQ |
| Phaladeepika 26 (Sastri) | "So also is the waning Moon" malefic. | Waning | VQ |
| Hora Sara ch.2 (Santhanam) | "… the dark fortnight Moon are malefics. Mercury, Jupiter, Venus and waxing Moon are said to be benefics." | Paksha | VQ |
| Hora Sara ch.3 | "medium strength in the first ten days of the bright half, exceedingly strong during the next ten days and weak during the remaining ten days … The Full Moon is strong in all signs." | 10/10/10 tithis (strength) | VQ |
| Uttara Kalamrita (P.S. Sastri ed., Shadbala section and p.65) | "Guru, Shukra and the waxing Moon (from the eighth lunar day of the bright fortnight to the eighth of the dark fortnight) are benefics." | Shukla 8 to Krishna 8 | VQ; the parenthesis looks like the translator's gloss (Interp.), not checked against the Sanskrit |
| Raman, *Graha and Bhava Balas* §§52-55 | "he is a benefic from the 8th day of the bright half … to the 8th day of the dark half and a malefic in the rest of the days." Paksha = Moon − Sun < 180° is Sukla. | Shukla 8 to Krishna 8; paksha by 180° | VQ |
| Saravali (Yavana 120/240° view) | Not verified directly. Both saved Saravali OCRs are garbled. The only evidence is Santhanam's citation above ("P. 70" of his translation). | – | NOT FOUND first-hand |
| PVR, *Vedic Astrology: An Integrated Approach* | "Waxing Moon of Sukla paksha is a natural benefic … Waning Moon of Krishna paksha is a natural malefic." Sukla = "Moon is ahead of Sun by … between 0° and 180°". | 180° | VQ |
| Parashara's Light 6.1 manual | Glossary: "Benefics: … Jupiter, Venus, waxing Moon …"; "Malefics: … waning Moon …". The Options include "Mercury's nature for Paksha bala". No Moon-threshold option is documented. | Waxing/waning | VQ |

## Boundaries and edge cases
- **Paksha (all sources that define it, Interp. for the exact edges):** Sukla when 0 ≤ elongation < 180°, Krishna when 180° ≤ elongation < 360°.
  - Purnima (Sukla 15) is tithi 15: elongation 168–180°, still waxing and benefic.
  - Amavasya is tithi 30: elongation 348–360°, waning and malefic.
  - No text states which side the exact 180° or 0° instant falls on.
  - Paksha Bala is continuous: it is 60 at exact opposition and 0 at conjunction, so it has no discontinuity.
- **Ashtami rule:** Shukla Ashtami is tithi 8 (84–96°) and Krishna Ashtami is tithi 23 (264–276°).
  - "From the 8th day" is ambiguous. It could mean the start of tithi 8 (84°) or the 90° half-Moon point.
  - No source settles the exact-Ashtami case. Make it configurable, with 90°/270° or tithi-start as the options (Interp.).
- **The "within 72° of Sun is weak" claim:** the only place I found it was jagannathhora.com, which is an unofficial site and not P.V.R. Narasimha Rao's. Its "72-hour rule" wording is also inconsistent with its own 72° figure. I found no classical verse for it, so treat it as unsupported.
- **The "within 120°" claim:** this is the Yavana/JP 2.10/Hora Sara band. It concerns strength. It is not a nature boundary.

## Disagreements
1. Pure paksha (180°) vs Ashtami-to-Ashtami (90°/270°) for nature. The root verses say only "waning"; the 8th-day definition comes from translators (Raman, the UK translator).
2. Sastri's note to JP 2.9: the Moon is weak or malefic only on Krishna 14–15. This is the most lenient view.
3. Sastri's note to BJ 2.5: weak within ±2 signs of the Sun. This is sign-based, not degree-based.
4. Strength bands (0–120 medium, 120–240 strong, 240–360 weak) vs continuous Paksha Bala, which peaks at 180°.
5. Override by benefic association: JP 2.10 and Santhanam's note allow it; most lists are silent.

## JHora and Parashara's Light (documentation only)
- **JHora:** no official JHora help text on this point was found online. PVR's book uses the 180° paksha rule (VQ). The forum posts on the Yahoo/Groups.io lists were not searched in full: NOT FOUND.
- **Parashara's Light:** the manual uses the waxing/waning wording only (VQ). How it implements the boundary is undocumented: NOT FOUND.

## Not found / what I tried
- Saravali first-hand text: the Santhanam and 1907 OCRs are garbled.
- The Sanskrit of the UK gloss: not checked.
- A primary source for "72°": none found after searching the web and the local corpus.
- The PVR forum archives: not searched.

## Files
- `report.md` (this report)
- `excerpts_VQ.txt`: verbatim excerpts with file and line refs.
- `jataka_parijata_vol1_sastri_djvu.txt` (archive.org JatakaParijataVolIOfIIByVSubrahmanyaSastri)
- `pvr_integrated_approach_djvu.txt` (archive.org vedic-astrology-integrated-approach-1)
- `parashara_light_6.1_manual.txt` (archive.org ParasharasLight6.1)
- The other sources are reused from `../shadbala_avastha/` (santhanam_v1, raman_gbb) and `../yoga_sources/` (Phaladeepika, BJ, UK, Hora Sara).
