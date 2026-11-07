# Griha-pravesha: new house

Status: research tranche, not a complete or production-ready rule set.

Do not conflate new-house entry, old/emergency entry and return from travel.

## Attested activity-specific records

T = short visually checked scan passage only; P = checked typed primary-work witness (print edition not collated); W = attributed/web witness requiring edition collation; O = OCR-derived preliminary interpretation, NOT scan-verified. All paraphrases below are **Interp.**; quoted snippets are VQ only from typed pages, never OCR.

### GRIHA_PRAVESH_NEW-001 — masa [P]

Interp. Jyeshtha,Magha,Phalguna,Vaishakha; uttarayana.

Source: [MC 13.1](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### GRIHA_PRAVESH_NEW-002 — nakshatra [P]

Interp. Mridu and dhruva; fixed rising sign in natal lagna/Moon upachaya.

Source: [MC 13.1](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

VQ: “स्याद्वेशनं द्वाःस्थमृदुध्रुवोऽडुभिर्जन्मर्क्षलग्नोपचयोदये स्थिरे”

### GRIHA_PRAVESH_NEW-003 — lagna_shuddhi [P]

Interp. Fourth/eighth clear; no natal-star/eighth; avoid Sun/Tue,rikta,movable,amavasya,Chaitra.

Source: [MC 13.3–4](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### GRIHA_PRAVESH_NEW-004 — tithi [P]

Interp. Door-specific: fulla group east, nanda south,bhadra west,jaya north; broad prohibitions still recorded separately.

Source: [MC 13.5](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### GRIHA_PRAVESH_NEW-005 — nakshatra [P]

Interp. Ratnakosha quoted allows Pushya,Dhanishtha,Mrigashira,Shatabhisha,Rohini,three Uttaras; Vrddha Garga mridu+dhruva. Different quoted authorities in one source, not one union whitelist.

Source: [Nirnayasindhu III purvardha, Griha-pravesha](https://www.transliteral.org/pages/z130731000521/view). Edition/witness limitations: see corpus.md source register.

### GRIHA_PRAVESH_NEW-006 — vara [P]

Interp. Vasishtha Wed/Thu/Fri auspicious; Sat stable but theft fear.

Source: [Nirnayasindhu III purvardha, Vasishtha](https://www.transliteral.org/pages/z130731000521/view). Edition/witness limitations: see corpus.md source register.

### GRIHA_PRAVESH_NEW-007 — lagna [O]

Interp. Fixed best,dual ordinary,movable prohibited unless navamsha Taurus; eighth empty. Natal rashi/star/lagna praised.

Source: [Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136](https://archive.org/details/in.ernet.dli.2015.128092). Edition/witness limitations: see corpus.md source register.

### GRIHA_PRAVESH_NEW-008 — guru_shukra_asta [P]

Interp. Drik removes Guru/Shukra set/combust dates and leap lunar month; published windows need location and further lagna selection.

Source: [Drik 2026 griha-pravesha notes](https://www.drikpanchang.com/shubh-dates/griha-pravesh-dates-with-muhurat.html?year=2026). Edition/witness limitations: see corpus.md source register.

VQ: “All days during Leaped Lunar month are also removed during Panchangam Shuddhi.”

## Complete requested-factor audit

A = direct activity record above (may be partial); O = OCR/web-attributed preliminary only; shared rules are **not inherited automatically**; U = no verified activity-specific rule in this tranche. U never means permission.

| Factor | Coverage |
|---|---|
| tithi | A: GRIHA_PRAVESH_NEW-004 |
| paksha | U; see shared-rule register for scoped candidates only |
| vara | A: GRIHA_PRAVESH_NEW-006 |
| nakshatra | A: GRIHA_PRAVESH_NEW-002, GRIHA_PRAVESH_NEW-005 |
| tara_bala | U; see shared-rule register for scoped candidates only |
| chandra_bala | U; see shared-rule register for scoped candidates only |
| yoga | U; see shared-rule register for scoped candidates only |
| karana | U; see shared-rule register for scoped candidates only |
| lagna | O: GRIHA_PRAVESH_NEW-007 |
| lagna_shuddhi | A: GRIHA_PRAVESH_NEW-003 |
| masa | A: GRIHA_PRAVESH_NEW-001 |
| ayana | U; see shared-rule register for scoped candidates only |
| ritu | U; see shared-rule register for scoped candidates only |
| guru_shukra_asta | A: GRIHA_PRAVESH_NEW-008 |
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
