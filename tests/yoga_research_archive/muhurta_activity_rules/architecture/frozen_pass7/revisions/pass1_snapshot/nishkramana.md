# Nishkramana / first outing

Status: research tranche, not a complete or production-ready rule set.



## Attested activity-specific records

T = short visually checked scan passage only; P = checked typed primary-work witness (print edition not collated); W = attributed/web witness requiring edition collation; O = OCR-derived preliminary interpretation, NOT scan-verified. All paraphrases below are **Interp.**; quoted snippets are VQ only from typed pages, never OCR.

### NISHKRAMANA-001 — masa [P]

Interp. Fourth month or twelfth day; use travel times by explicit cross-reference.

Source: [MC 5.15](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

VQ: “निष्क्रमणं चतुर्थमासे गमोक्तसमयेऽर्कमितेऽह्नि वा स्यात्”

### NISHKRAMANA-002 — masa [P]

Interp. Jyotirnibandha quoting Yama: third/fourth month; Sun sight in third, Moon in fourth. Madanaratna permits at annaprashana.

Source: [Nirnayasindhu III purvardha, Nishkramana, Yama / Vyasa / Madanaratna](https://www.transliteral.org/pages/z130710000944/view). Edition/witness limitations: see corpus.md source register.

### NISHKRAMANA-003 — nakshatra [P]

Interp. Anuradha, Pushya, Punarvasu, Ashvini, Revati, Hasta, Jyeshtha, Mrigashira; favourable tara and Moon.

Source: [Nirnayasindhu III purvardha, Vyasa](https://www.transliteral.org/pages/z130710000944/view). Edition/witness limitations: see corpus.md source register.

### NISHKRAMANA-004 — vara [P]

Interp. Wed/Thu/Fri; no rikta; lagna benefic-aspected. Sanskrit sign string includes mrgari; Marathi rendering only Virgo/Aquarius/Libra/Leo; exact sign parsing U.

Source: [Nirnayasindhu III purvardha, Vyasa](https://www.transliteral.org/pages/z130710000944/view). Edition/witness limitations: see corpus.md source register.

## Complete requested-factor audit

A = direct activity record above (may be partial); O = OCR/web-attributed preliminary only; shared rules are **not inherited automatically**; U = no verified activity-specific rule in this tranche. U never means permission.

| Factor | Coverage |
|---|---|
| tithi | U; see shared-rule register for scoped candidates only |
| paksha | U; see shared-rule register for scoped candidates only |
| vara | A: NISHKRAMANA-004 |
| nakshatra | A: NISHKRAMANA-003 |
| tara_bala | U; see shared-rule register for scoped candidates only |
| chandra_bala | U; see shared-rule register for scoped candidates only |
| yoga | U; see shared-rule register for scoped candidates only |
| karana | U; see shared-rule register for scoped candidates only |
| lagna | U; see shared-rule register for scoped candidates only |
| lagna_shuddhi | U; see shared-rule register for scoped candidates only |
| masa | A: NISHKRAMANA-001, NISHKRAMANA-002 |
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
