# Karnavedha / ear piercing

Status: research tranche, not a complete or production-ready rule set.



## Attested activity-specific records

T = short visually checked scan passage only; P = checked typed primary-work witness (print edition not collated); W = attributed/web witness requiring edition collation; O = OCR-derived preliminary interpretation, NOT scan-verified. All paraphrases below are **Interp.**; quoted snippets are VQ only from typed pages, never OCR.

### KARNAVEDHA-001 — masa [P]

Interp. 6th/7th/8th month or odd year; day 12/16 alternative. Avoid Chaitra/Pausha/avama, Hari-sleep, birth month, even year.

Source: [MC 5.24](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### KARNAVEDHA-002 — vara [P]

Interp. Wed/Thu/Fri/Mon.

Source: [MC 5.24](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### KARNAVEDHA-003 — nakshatra [P]

Interp. Shravana,Dhanishtha,Punarvasu,mridu,laghu; birth star excluded.

Source: [MC 5.24](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### KARNAVEDHA-004 — lagna_shuddhi [P]

Interp. Eighth clear, benefics kendra/trikona/3/11, malefics3/6/11; Jupiter lagna especially good.

Source: [MC 5.25](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### KARNAVEDHA-005 — nakshatra [P]

Interp. GRETIL base at 99.6: Pushya,Mrigashira,Chitra,Shravana,Revati; variant parallel at Kern 98.17 has similar text. Do not duplicate as independent authorities.

Source: [BS 99.6 and apparatus at 97](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm). Edition/witness limitations: see corpus.md source register.

VQ: “vedhyau ca karṇāv amarejyalagne puṣya^indu^citrā^hari^pauṣṇa^bheṣu//”

## Complete requested-factor audit

A = direct activity record above (may be partial); O = OCR/web-attributed preliminary only; shared rules are **not inherited automatically**; U = no verified activity-specific rule in this tranche. U never means permission.

| Factor | Coverage |
|---|---|
| tithi | U; see shared-rule register for scoped candidates only |
| paksha | U; see shared-rule register for scoped candidates only |
| vara | A: KARNAVEDHA-002 |
| nakshatra | A: KARNAVEDHA-003, KARNAVEDHA-005 |
| tara_bala | U; see shared-rule register for scoped candidates only |
| chandra_bala | U; see shared-rule register for scoped candidates only |
| yoga | U; see shared-rule register for scoped candidates only |
| karana | U; see shared-rule register for scoped candidates only |
| lagna | U; see shared-rule register for scoped candidates only |
| lagna_shuddhi | A: KARNAVEDHA-004 |
| masa | A: KARNAVEDHA-001 |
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
