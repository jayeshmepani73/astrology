# Sowing / bijopti

Status: research tranche, not a complete or production-ready rule set.



## Attested activity-specific records

T = short visually checked scan passage only; P = checked typed primary-work witness (print edition not collated); W = attributed/web witness requiring edition collation; O = OCR-derived preliminary interpretation, NOT scan-verified. All paraphrases below are **Interp.**; quoted snippets are VQ only from typed pages, never OCR.

### SOWING-001 — nakshatra [P]

Interp. MC2.29 refers back to ploughing stars and names Shravana,Shatabhisha,Punarvasu,Vishakha; Tue excluded. The exact additive scope of eteshu requires commentary collation; do not implement a subtractive list. Underlying ploughing includes Mula,Vishakha,Magha,chara,dhruva,mridu,kshipra.

Source: [MC 2.28–29](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### SOWING-002 — other_doshas [P]

Interp. Solar-star relative sowing/ploughing chakra in2.29 encoded numbers; not decoded here, executable table U.

Source: [MC 2.29](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### SOWING-003 — karana [P]

Interp. Gara explicitly supports agriculture and seed sowing.

Source: [BS99.4](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm). Edition/witness limitations: see corpus.md source register.

VQ: “kṛṣi^bīja^gṛha^āśraya^jāni gare”

### SOWING-004 — nakshatra [P]

Interp. Rajamartanda quoted: Rohini,Shravana,three Uttaras,Punarvasu,Magha,Hasta,Pushya,Ashvini,Revati,Mrigashira,Shatabhisha,Swati,Vishakha;Thu/Sun/Mon/Fri/Wed;good lagna for sowing,planting AND harvesting. Do not confuse Rajamartanda with Muhurta Martanda.

Source: [Nirnayasindhu III purvardha, Krshi, Rajamartanda](https://www.transliteral.org/pages/z130730234637/view). Edition/witness limitations: see corpus.md source register.

## Complete requested-factor audit

A = direct activity record above (may be partial); O = OCR/web-attributed preliminary only; shared rules are **not inherited automatically**; U = no verified activity-specific rule in this tranche. U never means permission.

| Factor | Coverage |
|---|---|
| tithi | U; see shared-rule register for scoped candidates only |
| paksha | U; see shared-rule register for scoped candidates only |
| vara | U; see shared-rule register for scoped candidates only |
| nakshatra | A: SOWING-001, SOWING-004 |
| tara_bala | U; see shared-rule register for scoped candidates only |
| chandra_bala | U; see shared-rule register for scoped candidates only |
| yoga | U; see shared-rule register for scoped candidates only |
| karana | A: SOWING-003 |
| lagna | U; see shared-rule register for scoped candidates only |
| lagna_shuddhi | U; see shared-rule register for scoped candidates only |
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
| other_doshas | A: SOWING-002 |
| apavada | U; see shared-rule register for scoped candidates only |
| regional | U; see shared-rule register for scoped candidates only |
| chandra_vasa | U; see shared-rule register for scoped candidates only |

## Explicit gaps / implementation guardrails

- All requested factors are audited, but most are not independently attested for every activity. General bans must carry source, scope and exception edges.
- Modern activity-to-Sanskrit mappings, regional school, calendrical month convention, age basis, birth inputs and start/end instants require explicit metadata.
- Do not execute O/W records or undecoded cryptograms as verified rules. Silence is unknown, not allowed.
- No North/South/Gujarati default is inferred from language or geography alone.
