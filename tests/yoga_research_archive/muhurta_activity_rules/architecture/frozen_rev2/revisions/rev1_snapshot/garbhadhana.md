# Garbhadhana / nisheka

Status: research tranche, not a complete or production-ready rule set.

Separate first ritual/first union from later union; historical sex-prediction claims are not medical guidance.

## Attested activity-specific records

T = short visually checked scan passage only; P = checked typed primary-work witness (print edition not collated); W = attributed/web witness requiring edition collation; O = OCR-derived preliminary interpretation, NOT scan-verified. All paraphrases below are **Interp.**; quoted snippets are VQ only from typed pages, never OCR.

### GARBHADHANA-001 — nakshatra [P]

Interp. Three Uttaras, Mrigashira, Hasta, Anuradha, Rohini, Swati, Shravana, Dhanishtha, Shatabhisha good; Chitra/Punarvasu/Pushya/Ashvini middling.

Source: [MC 5.5–7](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

VQ: “गर्भाधानं त्र्युत्तरेन्द्वर्कमैत्रब्राह्मस्वातीविष्णुवस्वम्बुपे सत्”

### GARBHADHANA-002 — tithi [P]

Interp. Avoid bhadra,6,parva,rikta, sandhya, first four menstrual nights.

Source: [MC 5.5–7](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### GARBHADHANA-003 — vara [P]

Interp. Reject Tue/Sun/Sat.

Source: [MC 5.6](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### GARBHADHANA-004 — eclipses [P]

Interp. Eclipse days, vyatipata, vaidhriti, first half parigha, parents’ shraddha day, day-time, gandanta and birth/eighth star exclusions.

Source: [MC 5.5–6](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### GARBHADHANA-005 — lagna_shuddhi [P]

Interp. Benefics kendra/trikona, malefics 3/6/11; male-planet-aspected lagna, Moon odd navamsha, even night.

Source: [MC 5.7](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

## Complete requested-factor audit

A = direct activity record above (may be partial); O = OCR/web-attributed preliminary only; shared rules are **not inherited automatically**; U = no verified activity-specific rule in this tranche. U never means permission.

| Factor | Coverage |
|---|---|
| tithi | A: GARBHADHANA-002 |
| paksha | U; see shared-rule register for scoped candidates only |
| vara | A: GARBHADHANA-003 |
| nakshatra | A: GARBHADHANA-001 |
| tara_bala | U; see shared-rule register for scoped candidates only |
| chandra_bala | U; see shared-rule register for scoped candidates only |
| yoga | U; see shared-rule register for scoped candidates only |
| karana | U; see shared-rule register for scoped candidates only |
| lagna | U; see shared-rule register for scoped candidates only |
| lagna_shuddhi | A: GARBHADHANA-005 |
| masa | U; see shared-rule register for scoped candidates only |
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
| eclipses | A: GARBHADHANA-004 |
| other_doshas | U; see shared-rule register for scoped candidates only |
| apavada | U; see shared-rule register for scoped candidates only |
| regional | U; see shared-rule register for scoped candidates only |
| chandra_vasa | U; see shared-rule register for scoped candidates only |

## Explicit gaps / implementation guardrails

- All requested factors are audited, but most are not independently attested for every activity. General bans must carry source, scope and exception edges.
- Modern activity-to-Sanskrit mappings, regional school, calendrical month convention, age basis, birth inputs and start/end instants require explicit metadata.
- Do not execute O/W records or undecoded cryptograms as verified rules. Silence is unknown, not allowed.
- No North/South/Gujarati default is inferred from language or geography alone.
