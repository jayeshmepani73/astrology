# Upanayana / maunji / vratabandha

Status: research tranche, not a complete or production-ready rule set.



## Attested activity-specific records

T = short visually checked scan passage only; P = checked typed primary-work witness (print edition not collated); W = attributed/web witness requiring edition collation; O = OCR-derived preliminary interpretation, NOT scan-verified. All paraphrases below are **Interp.**; quoted snippets are VQ only from typed pages, never OCR.

### UPANAYANA-001 — masa [P]

Interp. Brahmana8th or5th, Kshatriya6th/11th, Vaishya8th/12th from conception or birth; twice stated age is secondary limit. Preserve historical social scope as source metadata.

Source: [MC 5.39](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### UPANAYANA-002 — tithi [P]

Interp. 2,3,5,11,12,10; Krishna first third permitted; not afternoon.

Source: [MC 5.40](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### UPANAYANA-003 — vara [P]

Interp. Sun/Wed/Thu/Fri/Mon in 5.40. Saturday/night/afternoon/pradosha/anadhyaya prohibitions 5.48.

Source: [MC 5.40,48](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### UPANAYANA-004 — nakshatra [P]

Interp. Kshipra,dhruva,Ashlesha,chara,Mula,mridu,three Purvas,Ardra. Keep this broad MC list distinct from modern restricted lists.

Source: [MC 5.40](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### UPANAYANA-005 — lagna_shuddhi [P]

Interp. Benefics not6/8/12; malefics3/6/11; Venus/Moon not12; malefics not1/5/8; full Moon Taurus/Cancer lagna allowed. Jupiter dignity exception for 4/8/12 from natal Moon.

Source: [MC 5.41–47](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### UPANAYANA-006 — tara_bala [P]

Interp. Birth star/month/lagna expressly favourable for specified first-born Brahmana case; other categories not first-born in 5.45.

Source: [MC 5.45](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### UPANAYANA-007 — apavada [P]

Interp. Anadhyaya/utpata arising after brahmaudana preparation / commencement can continue after shanti.

Source: [MC 5.56](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### UPANAYANA-008 — tithi [O]

Interp. OCR pp64–65 has a different list including Shukla6/7 and Krishna1–3, rejects11/12; late-age14 exception. Must scan-collate before encoding.

Source: [Raman, Muhurtha, 1948 first-edition witness, VIII pp.64–65](https://archive.org/details/in.ernet.dli.2015.128092). Edition/witness limitations: see corpus.md source register.

## Complete requested-factor audit

A = direct activity record above (may be partial); O = OCR/web-attributed preliminary only; shared rules are **not inherited automatically**; U = no verified activity-specific rule in this tranche. U never means permission.

| Factor | Coverage |
|---|---|
| tithi | A: UPANAYANA-002, UPANAYANA-008 |
| paksha | U; see shared-rule register for scoped candidates only |
| vara | A: UPANAYANA-003 |
| nakshatra | A: UPANAYANA-004 |
| tara_bala | A: UPANAYANA-006 |
| chandra_bala | U; see shared-rule register for scoped candidates only |
| yoga | U; see shared-rule register for scoped candidates only |
| karana | U; see shared-rule register for scoped candidates only |
| lagna | U; see shared-rule register for scoped candidates only |
| lagna_shuddhi | A: UPANAYANA-005 |
| masa | A: UPANAYANA-001 |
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
| apavada | A: UPANAYANA-007 |
| regional | U; see shared-rule register for scoped candidates only |
| chandra_vasa | U; see shared-rule register for scoped candidates only |

## Explicit gaps / implementation guardrails

- All requested factors are audited, but most are not independently attested for every activity. General bans must carry source, scope and exception edges.
- Modern activity-to-Sanskrit mappings, regional school, calendrical month convention, age basis, birth inputs and start/end instants require explicit metadata.
- Do not execute O/W records or undecoded cryptograms as verified rules. Silence is unknown, not allowed.
- No North/South/Gujarati default is inferred from language or geography alone.
