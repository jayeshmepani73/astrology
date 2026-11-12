# Diksha / mantra initiation

Status: research tranche, not a complete or production-ready rule set.



## Attested activity-specific records

T = short visually checked scan passage only; P = checked typed primary-work witness (print edition not collated); W = attributed/web witness requiring edition collation; O = OCR-derived preliminary interpretation, NOT scan-verified. All paraphrases below are **Interp.**; quoted snippets are VQ only from typed pages, never OCR.

### DIKSHA-001 — masa [O]

Interp. Month effects: Chaitra suffering,Vaishakha gems,Jyeshtha fatal,Ashadha kin harm,Shravana status,Bhadrapada child loss,Ashvina wellbeing,Kartika mind-growth,Margashirsha evil,Pausha intellect ruin,Magha intellect growth,Phalguna loved; later SAME chapter rejects Ashadha/Bhadrapada/Margashirsha/Magha as pitru-masa. Magha internal tension retained.

Source: [Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–62](https://archive.org/details/Kalaprakashika). Edition/witness limitations: see corpus.md source register.

### DIKSHA-002 — nakshatra [O]

Interp. Rohini,Ardra,Punarvasu,Pushya,Magha,three Uttaras,Hasta,Chitra,Swati,Anuradha,Jyeshtha,Mula,Shravana,Dhanishtha,Revati; birth/10th/19th stars and sankranti beneficial.

Source: [Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–62](https://archive.org/details/Kalaprakashika). Edition/witness limitations: see corpus.md source register.

### DIKSHA-003 — tithi [O]

Interp. Reject4/8/amavasya,Tuesday; movable best,dual neutral,fixed useless;eighth empty; mantra-siddha chakra and deity-specific exceptions.

Source: [Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64](https://archive.org/details/Kalaprakashika). Edition/witness limitations: see corpus.md source register.

### DIKSHA-004 — masa [T]

Interp. The printed translation itself both praises and prohibits Magha in one page; this is not merely OCR noise.

Source: [Kalaprakasika X printed61 / PDF91](https://archive.org/details/Kalaprakashika). Edition/witness limitations: see corpus.md source register.

TRANSCRIBED (scan visually checked): “Magha tends to intellectual growth”

TRANSCRIBED (same page): “No Manthra should be commenced during the months of Ashada, Badhrapadha, Margasira and Magha which are known as Pithur-Masa.”

## Complete requested-factor audit

A = direct activity record above (may be partial); O = OCR/web-attributed preliminary only; shared rules are **not inherited automatically**; U = no verified activity-specific rule in this tranche. U never means permission.

| Factor | Coverage |
|---|---|
| tithi | O: DIKSHA-003 |
| paksha | U; see shared-rule register for scoped candidates only |
| vara | U; see shared-rule register for scoped candidates only |
| nakshatra | O: DIKSHA-002 |
| tara_bala | U; see shared-rule register for scoped candidates only |
| chandra_bala | U; see shared-rule register for scoped candidates only |
| yoga | U; see shared-rule register for scoped candidates only |
| karana | U; see shared-rule register for scoped candidates only |
| lagna | U; see shared-rule register for scoped candidates only |
| lagna_shuddhi | U; see shared-rule register for scoped candidates only |
| masa | A: DIKSHA-001, DIKSHA-004 |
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
| apavada | U; see shared-rule register for scoped candidates only |
| regional | U; see shared-rule register for scoped candidates only |
| chandra_vasa | U; see shared-rule register for scoped candidates only |

## Explicit gaps / implementation guardrails

- All requested factors are audited, but most are not independently attested for every activity. General bans must carry source, scope and exception edges.
- Modern activity-to-Sanskrit mappings, regional school, calendrical month convention, age basis, birth inputs and start/end instants require explicit metadata.
- Do not execute O/W records or undecoded cryptograms as verified rules. Silence is unknown, not allowed.
- No North/South/Gujarati default is inferred from language or geography alone.
