# Mundan / chudakarana / chaula

Status: research tranche, not a complete or production-ready rule set.



## Attested activity-specific records

T = short visually checked scan passage only; P = checked typed primary-work witness (print edition not collated); W = attributed/web witness requiring edition collation; O = OCR-derived preliminary interpretation, NOT scan-verified. All paraphrases below are **Interp.**; quoted snippets are VQ only from typed pages, never OCR.

### MUNDAN_CHUDAKARANA-001 — masa [P]

Interp. Odd years from third; avoid Chaitra; uttarayana.

Source: [MC 5.29](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### MUNDAN_CHUDAKARANA-002 — vara [P]

Interp. Wed/Mon/Fri/Thu; favourable matching lagna and amsha.

Source: [MC 5.29](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### MUNDAN_CHUDAKARANA-003 — tithi [P]

Interp. Avoid 8,12,rikta,pratipada,6,parva.

Source: [MC 5.29](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### MUNDAN_CHUDAKARANA-004 — nakshatra [P]

Interp. Mridu/chara/laghu with Jyeshtha, but not Anuradha; not birth star.

Source: [MC 5.29](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### MUNDAN_CHUDAKARANA-005 — lagna_shuddhi [P]

Interp. Avoid natal-lagna eighth; eighth empty; malefics 3/6/11.

Source: [MC 5.29–30](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### MUNDAN_CHUDAKARANA-006 — apavada [P]

Interp. Mother pregnancy beyond fifth month prohibits for young child; older than fifth year allowed; menstruating/puerperal mother prohibition. Taradosha can be mitigated by Moon strength under 5.32.

Source: [MC 5.31–33](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### MUNDAN_CHUDAKARANA-007 — masa [P]

Interp. From birth or conception: first/second/third/fifth year or with upanayana per family custom; Magha/Phalguna/Vaishakha/Jyeshtha; no birth month or adhika; eldest not Jyeshtha.

Source: [Dharmasindhu, Atha chaulam](https://www.transliteral.org/pages/z80513225817/view). Edition/witness limitations: see corpus.md source register.

### MUNDAN_CHUDAKARANA-008 — paksha [P]

Interp. Shukla good; Krishna except last three tithis.

Source: [Dharmasindhu, Atha chaulam](https://www.transliteral.org/pages/z80513225817/view). Edition/witness limitations: see corpus.md source register.

### MUNDAN_CHUDAKARANA-009 — tithi [P]

Interp. 2,3,5,7,10,11,13 recommended.

Source: [Dharmasindhu, Atha chaulam](https://www.transliteral.org/pages/z80513225817/view). Edition/witness limitations: see corpus.md source register.

## Complete requested-factor audit

A = direct activity record above (may be partial); O = OCR/web-attributed preliminary only; shared rules are **not inherited automatically**; U = no verified activity-specific rule in this tranche. U never means permission.

| Factor | Coverage |
|---|---|
| tithi | A: MUNDAN_CHUDAKARANA-003, MUNDAN_CHUDAKARANA-009 |
| paksha | A: MUNDAN_CHUDAKARANA-008 |
| vara | A: MUNDAN_CHUDAKARANA-002 |
| nakshatra | A: MUNDAN_CHUDAKARANA-004 |
| tara_bala | U; see shared-rule register for scoped candidates only |
| chandra_bala | U; see shared-rule register for scoped candidates only |
| yoga | U; see shared-rule register for scoped candidates only |
| karana | U; see shared-rule register for scoped candidates only |
| lagna | U; see shared-rule register for scoped candidates only |
| lagna_shuddhi | A: MUNDAN_CHUDAKARANA-005 |
| masa | A: MUNDAN_CHUDAKARANA-001, MUNDAN_CHUDAKARANA-007 |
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
| apavada | A: MUNDAN_CHUDAKARANA-006 |
| regional | U; see shared-rule register for scoped candidates only |
| chandra_vasa | U; see shared-rule register for scoped candidates only |

## Explicit gaps / implementation guardrails

- All requested factors are audited, but most are not independently attested for every activity. General bans must carry source, scope and exception edges.
- Modern activity-to-Sanskrit mappings, regional school, calendrical month convention, age basis, birth inputs and start/end instants require explicit metadata.
- Do not execute O/W records or undecoded cryptograms as verified rules. Silence is unknown, not allowed.
- No North/South/Gujarati default is inferred from language or geography alone.
