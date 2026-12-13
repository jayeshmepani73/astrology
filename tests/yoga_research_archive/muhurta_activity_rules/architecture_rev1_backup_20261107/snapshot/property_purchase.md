# Property / land purchase

Status: research tranche, not a complete or production-ready rule set.

Separate negotiation, purchase, possession, registration, disputed possession; no automatic equation.

## Attested activity-specific records

T = short visually checked scan passage only; P = checked typed primary-work witness (print edition not collated); W = attributed/web witness requiring edition collation; O = OCR-derived preliminary interpretation, NOT scan-verified. All paraphrases below are **Interp.**; quoted snippets are VQ only from typed pages, never OCR.

### PROPERTY_PURCHASE-001 — vara [O]

Interp. To buy land and cattle: Mon/Tue/Wed/Sat; weekday lord lagna.

Source: [Kalaprakasika, N. P. Subramonia Iyer translation, XXI p.112](https://archive.org/details/Kalaprakashika). Edition/witness limitations: see corpus.md source register.

### PROPERTY_PURCHASE-002 — vara [O]

Interp. Mon/Wed/Thu/Sat; some ancient authors allow Tue but Raman rejects it.

Source: [Raman, Muhurtha, 1948 first-edition witness, XII p.137](https://archive.org/details/in.ernet.dli.2015.128092). Edition/witness limitations: see corpus.md source register.

### PROPERTY_PURCHASE-003 — nakshatra [O]

Interp. Ashvini,Rohini,Mrigashira,Punarvasu,Pushya,UPhalguni,Hasta,Swati,Anuradha,UAshadha,Shravana,Dhanishtha,Shatabhisha,UBhadrapada; avoid rikta.

Source: [Raman, Muhurtha, 1948 first-edition witness, XII p.137](https://archive.org/details/in.ernet.dli.2015.128092). Edition/witness limitations: see corpus.md source register.

### PROPERTY_PURCHASE-004 — lagna_shuddhi [O]

Interp. Final negotiations fixed lagna,Jupiter kendra/trikona,Mars11 not1; lagna/seventh lords harmonious; no11th lord12.

Source: [Raman, Muhurtha, 1948 first-edition witness, XII p.137](https://archive.org/details/in.ernet.dli.2015.128092). Edition/witness limitations: see corpus.md source register.

### PROPERTY_PURCHASE-005 — vara [T]

Interp. Tuesday is explicitly included in this scanned translation.

Source: [Kalaprakasika XXI printed112 / PDF142](https://archive.org/details/Kalaprakashika). Edition/witness limitations: see corpus.md source register.

TRANSCRIBED (scan visually checked): “To Buy Land and Cattle—Monday, Tuesday, Wednesday and Saturday are good.”

## Complete requested-factor audit

A = direct activity record above (may be partial); O = OCR/web-attributed preliminary only; shared rules are **not inherited automatically**; U = no verified activity-specific rule in this tranche. U never means permission.

| Factor | Coverage |
|---|---|
| tithi | U; see shared-rule register for scoped candidates only |
| paksha | U; see shared-rule register for scoped candidates only |
| vara | A: PROPERTY_PURCHASE-001, PROPERTY_PURCHASE-002, PROPERTY_PURCHASE-005 |
| nakshatra | O: PROPERTY_PURCHASE-003 |
| tara_bala | U; see shared-rule register for scoped candidates only |
| chandra_bala | U; see shared-rule register for scoped candidates only |
| yoga | U; see shared-rule register for scoped candidates only |
| karana | U; see shared-rule register for scoped candidates only |
| lagna | U; see shared-rule register for scoped candidates only |
| lagna_shuddhi | O: PROPERTY_PURCHASE-004 |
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
