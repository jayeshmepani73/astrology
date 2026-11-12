# Vidyarambha / aksharabhyasa / first alphabet

Status: research tranche, not a complete or production-ready rule set.



## Attested activity-specific records

T = short visually checked scan passage only; P = checked typed primary-work witness (print edition not collated); W = attributed/web witness requiring edition collation; O = OCR-derived preliminary interpretation, NOT scan-verified. All paraphrases below are **Interp.**; quoted snippets are VQ only from typed pages, never OCR.

### VIDYARAMBHA-001 — masa [P]

Interp. Fifth year, Sun north; worship Ganesh,Vishnu,Sarasvati,Lakshmi.

Source: [MC 5.37](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### VIDYARAMBHA-002 — nakshatra [P]

Interp. Laghu,Shravana,Swati,Revati,Punarvasu,Ardra,Chitra,Anuradha.

Source: [MC 5.37](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### VIDYARAMBHA-003 — lagna [P]

Interp. Auspicious non-movable lagna. Exact tithi cryptogram left U rather than guessed.

Source: [MC 5.37](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### VIDYARAMBHA-004 — masa [P]

Interp. Nrsimha in Madanaratna: fifth year, uttarayana, exclude Kumbha month.

Source: [Nirnayasindhu III purvardha, Vidyarambha](https://www.transliteral.org/pages/z130726001917/view). Edition/witness limitations: see corpus.md source register.

### VIDYARAMBHA-005 — tithi [P]

Interp. Shridhara: exclude1,rikta,6,8; full Moon strength, fixed or dual sign, eighth clear. Avoid Tue/Sat weekday, sign and amsha. Dipika excludes rainy season and anadhyaya.

Source: [Nirnayasindhu III purvardha, Shridhara / Dipika](https://www.transliteral.org/pages/z130726001917/view). Edition/witness limitations: see corpus.md source register.

## Complete requested-factor audit

A = direct activity record above (may be partial); O = OCR/web-attributed preliminary only; shared rules are **not inherited automatically**; U = no verified activity-specific rule in this tranche. U never means permission.

| Factor | Coverage |
|---|---|
| tithi | A: VIDYARAMBHA-005 |
| paksha | U; see shared-rule register for scoped candidates only |
| vara | U; see shared-rule register for scoped candidates only |
| nakshatra | A: VIDYARAMBHA-002 |
| tara_bala | U; see shared-rule register for scoped candidates only |
| chandra_bala | U; see shared-rule register for scoped candidates only |
| yoga | U; see shared-rule register for scoped candidates only |
| karana | U; see shared-rule register for scoped candidates only |
| lagna | A: VIDYARAMBHA-003 |
| lagna_shuddhi | U; see shared-rule register for scoped candidates only |
| masa | A: VIDYARAMBHA-001, VIDYARAMBHA-004 |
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
