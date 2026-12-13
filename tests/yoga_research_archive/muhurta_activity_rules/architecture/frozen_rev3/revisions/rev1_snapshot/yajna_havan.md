# Yajna / havan / homa

Status: research tranche, not a complete or production-ready rule set.



## Attested activity-specific records

T = short visually checked scan passage only; P = checked typed primary-work witness (print edition not collated); W = attributed/web witness requiring edition collation; O = OCR-derived preliminary interpretation, NOT scan-verified. All paraphrases below are **Interp.**; quoted snippets are VQ only from typed pages, never OCR.

### YAJNA_HAVAN-001 — other_doshas [P]

Interp. Homa-ahuti: count Sun-star to Moon-star in triplets with planetary sequence Sun,Mercury,Venus,Saturn,Moon,Mars,Jupiter,Rahu,Ketu; malefic group adverse. Agnivasa: (tithi+weekday+1)/4; remainder3/0 earth good,1/2 other realms adverse. Weekday indexing needs commentator confirmation.

Source: [MC 2.35–36](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### YAJNA_HAVAN-002 — apavada [P]

Interp. Naimittika shanti/pushti in2.34 distinguished from elective auspicious works; do not impose every asta rule on obligatory daily agnihotra.

Source: [MC 2.34–36](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### YAJNA_HAVAN-003 — ayana [P]

Interp. Initial agnyadhana: Sun north; mixed,dhruva,Revati,Mrigashira,Jyeshtha,Pushya stars; no rikta; Moon/Mars/Jupiter/Venus not fallen/combust/defeated/enemy. Not identical to every havan.

Source: [MC 9.1–3](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### YAJNA_HAVAN-004 — apavada [P]

Interp. Kriyasara quoted: do not examine ahuti/agni chakra for nitya,naimittika,Durga and (Marathi explanatory scope) samskara homas. Explicit cancellation target is this chakra, not every muhurta factor.

Source: [Nirnayasindhu III purvardha, Kriyasara](https://www.transliteral.org/pages/z130730235803/view). Edition/witness limitations: see corpus.md source register.

VQ: “नित्येनैमित्तिकेदुर्गाहोमादौनविचारयेत्”

## Complete requested-factor audit

A = direct activity record above (may be partial); O = OCR/web-attributed preliminary only; shared rules are **not inherited automatically**; U = no verified activity-specific rule in this tranche. U never means permission.

| Factor | Coverage |
|---|---|
| tithi | U; see shared-rule register for scoped candidates only |
| paksha | U; see shared-rule register for scoped candidates only |
| vara | U; see shared-rule register for scoped candidates only |
| nakshatra | U; see shared-rule register for scoped candidates only |
| tara_bala | U; see shared-rule register for scoped candidates only |
| chandra_bala | U; see shared-rule register for scoped candidates only |
| yoga | U; see shared-rule register for scoped candidates only |
| karana | U; see shared-rule register for scoped candidates only |
| lagna | U; see shared-rule register for scoped candidates only |
| lagna_shuddhi | U; see shared-rule register for scoped candidates only |
| masa | U; see shared-rule register for scoped candidates only |
| ayana | A: YAJNA_HAVAN-003 |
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
| other_doshas | A: YAJNA_HAVAN-001 |
| apavada | A: YAJNA_HAVAN-002, YAJNA_HAVAN-004 |
| regional | U; see shared-rule register for scoped candidates only |
| chandra_vasa | U; see shared-rule register for scoped candidates only |

## Explicit gaps / implementation guardrails

- All requested factors are audited, but most are not independently attested for every activity. General bans must carry source, scope and exception edges.
- Modern activity-to-Sanskrit mappings, regional school, calendrical month convention, age basis, birth inputs and start/end instants require explicit metadata.
- Do not execute O/W records or undecoded cryptograms as verified rules. Silence is unknown, not allowed.
- No North/South/Gujarati default is inferred from language or geography alone.
