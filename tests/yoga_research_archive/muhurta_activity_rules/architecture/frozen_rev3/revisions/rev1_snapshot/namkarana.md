# Namakarana

Status: research tranche, not a complete or production-ready rule set.



## Attested activity-specific records

T = short visually checked scan passage only; P = checked typed primary-work witness (print edition not collated); W = attributed/web witness requiring edition collation; O = OCR-derived preliminary interpretation, NOT scan-verified. All paraphrases below are **Interp.**; quoted snippets are VQ only from typed pages, never OCR.

### NAMKARANA-001 — masa [P]

Interp. Main time: Brahmana 12th or 11th day (some 10th); Kshatriya/Vaishya 13th/16th; Shudra 22nd day or month. Secondary times month/100 days/year stated. These are historical source categories, not recommended discrimination.

Source: [Dharmasindhu, Namakarana](https://www.transliteral.org/pages/z80517015359/view). Edition/witness limitations: see corpus.md source register.

### NAMKARANA-002 — apavada [P]

Interp. At main prescribed time auspicious tithi/nakshatra/chandrabala need not be checked; after it, check. Yet vaidhriti/vyatipata/sankranti/eclipse/amavasya/bhadra prohibited even at main time. Adhika and Guru/Shukra asta no defect. Afternoon/night prohibited.

Source: [Dharmasindhu, Namakarana](https://www.transliteral.org/pages/z80517015359/view). Edition/witness limitations: see corpus.md source register.

VQ: “मुख्य काळ जर टळेल, तर शुभनक्षत्रादिक अवश्य पाहावींत.”

### NAMKARANA-003 — vara [P]

Interp. Mon/Wed/Thu/Fri for postponed performance.

Source: [Dharmasindhu, Namakarana](https://www.transliteral.org/pages/z80517015359/view). Edition/witness limitations: see corpus.md source register.

### NAMKARANA-004 — nakshatra [P]

Interp. Ashvini, three Uttaras, Rohini, Mrigashira, Punarvasu, Pushya, Hasta, Swati, Anuradha, Shravana, Dhanishtha, Shatabhisha, Revati.

Source: [Dharmasindhu, Namakarana](https://www.transliteral.org/pages/z80517015359/view). Edition/witness limitations: see corpus.md source register.

### NAMKARANA-005 — lagna [P]

Interp. Taurus/Leo/Scorpio recommended.

Source: [Dharmasindhu, Namakarana](https://www.transliteral.org/pages/z80517015359/view). Edition/witness limitations: see corpus.md source register.

### NAMKARANA-006 — masa [O]

Interp. 10th,12th,16th day; otherwise auspicious day.

Source: [Raman, Muhurtha, 1948 first-edition witness, VIII pp.58–59](https://archive.org/details/in.ernet.dli.2015.128092). Edition/witness limitations: see corpus.md source register.

## Complete requested-factor audit

A = direct activity record above (may be partial); O = OCR/web-attributed preliminary only; shared rules are **not inherited automatically**; U = no verified activity-specific rule in this tranche. U never means permission.

| Factor | Coverage |
|---|---|
| tithi | U; see shared-rule register for scoped candidates only |
| paksha | U; see shared-rule register for scoped candidates only |
| vara | A: NAMKARANA-003 |
| nakshatra | A: NAMKARANA-004 |
| tara_bala | U; see shared-rule register for scoped candidates only |
| chandra_bala | U; see shared-rule register for scoped candidates only |
| yoga | U; see shared-rule register for scoped candidates only |
| karana | U; see shared-rule register for scoped candidates only |
| lagna | A: NAMKARANA-005 |
| lagna_shuddhi | U; see shared-rule register for scoped candidates only |
| masa | A: NAMKARANA-001, NAMKARANA-006 |
| ayana | U; see shared-rule register for scoped candidates only |
| ritu | U; see shared-rule register for scoped candidates only |
| guru_shukra_asta | U; see shared-rule register for scoped candidates only |
| adhika_masa | U; see shared-rule register for scoped candidates only |
| kharmas | U; see shared-rule register for scoped candidates only |
| holashtak | U; see shared-rule register for scoped candidates only |
| pitru_paksha | U; see shared-rule register for scoped candidates only |
| chaturmas | U; see shared-rule register for scoped candidates only |
| panchaka | U; see shared-rule register for scoped candidates only |
| bhadra | U; see shared-rule register for scoped candidates only |
| hora | U; see shared-rule register for scoped candidates only |
| choghadiya | U; see shared-rule register for scoped candidates only |
| abhijit | U; see shared-rule register for scoped candidates only |
| rahu_kala | U; see shared-rule register for scoped candidates only |
| yamaganda | U; see shared-rule register for scoped candidates only |
| gulika | U; see shared-rule register for scoped candidates only |
| dur_muhurta | U; see shared-rule register for scoped candidates only |
| varjyam | U; see shared-rule register for scoped candidates only |
| dwi_tri_pushkara | U; see shared-rule register for scoped candidates only |
| ganda_moola | U; see shared-rule register for scoped candidates only |
| eclipses | U; see shared-rule register for scoped candidates only |
| other_doshas | U; see shared-rule register for scoped candidates only |
| apavada | A: NAMKARANA-002 |
| regional | U; see shared-rule register for scoped candidates only |
| chandra_vasa | U; see shared-rule register for scoped candidates only |

## Explicit gaps / implementation guardrails

- All requested factors are audited, but most are not independently attested for every activity. General bans must carry source, scope and exception edges.
- Modern activity-to-Sanskrit mappings, regional school, calendrical month convention, age basis, birth inputs and start/end instants require explicit metadata.
- Do not execute O/W records or undecoded cryptograms as verified rules. Silence is unknown, not allowed.
- No North/South/Gujarati default is inferred from language or geography alone.
