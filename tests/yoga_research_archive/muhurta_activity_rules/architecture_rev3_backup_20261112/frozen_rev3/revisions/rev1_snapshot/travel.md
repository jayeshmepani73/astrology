# Travel / yatra

Status: research tranche, not a complete or production-ready rule set.

Civil/mercantile, royal military, pilgrimage, return and same-day travel must remain separate. Chandra-vasa is not a synonym of chandra-bala.

## Attested activity-specific records

T = short visually checked scan passage only; P = checked typed primary-work witness (print edition not collated); W = attributed/web witness requiring edition collation; O = OCR-derived preliminary interpretation, NOT scan-verified. All paraphrases below are **Interp.**; quoted snippets are VQ only from typed pages, never OCR.

### TRAVEL-001 — nakshatra [P]

Interp. Ashvini,Punarvasu,Anuradha,Mrigashira,Pushya,Revati,Hasta,Shravana,Dhanishtha.

Source: [MC 11.9](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### TRAVEL-002 — tithi [P]

Interp. Reject6,12,8,Shukla1,full/new Moon,rikta.

Source: [MC 11.9](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### TRAVEL-003 — other_doshas [P]

Interp. Directional shula: east Jyeshtha and Mon/Sat; south Purvabhadrapada and Thu; west Rohini and Sun/Fri; north Uttaraphalguni and Tue/Wed.

Source: [MC 11.10](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### TRAVEL-004 — apavada [P]

Interp. Anuradha,Hasta,Pushya,Ashvini support all directions; urgent parigha exception subject direction-lagna shuddhi11.37.

Source: [MC 11.37–38](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### TRAVEL-005 — abhijit [P]

Interp. Dawn except east,godhuli except west,midnight except north,Abhijit except south.

Source: [MC 11.54](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

VQ: “उषःकालो विना पूर्वां गोधूलिः पश्चिमां विना”

### TRAVEL-006 — lagna_shuddhi [P]

Interp. Benefics kendra/trikona; malefics3/6/10/11; Moon not1/6/8/12; Saturn not10,Venus not7; lagna lord not7/6/8/12.

Source: [MC 11.56](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### TRAVEL-007 — regional [P]

Interp. Definitions of departure attributed: Garga house-to-house,Bhrgu boundary-to-boundary,Bharadvaja arrow-distance,Vasishtha outside town; further distance variants in11.94. These are genuine rule disagreements, not unit conversions.

Source: [MC 11.93–95](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### TRAVEL-008 — other_doshas [W]

Interp. Yogini tithi directions in unidentified TransLiteral travel compilation:1/9 E,2/10 N,3/11 SE,4/12 SW,5/13 S,6/14 W,7/15 NW,8/amavasya NE. Left/behind favourable; right/front prohibited for civil travel, but right allowed enemy-conquest travel. Attribution to Jyotirnibandha is mediated quote, not direct verification.

Source: [Unidentified travel compilation vv27–34](https://www.transliteral.org/pages/z130617044118/view). Edition/witness limitations: see corpus.md source register.

VQ: “रिपोर्ज यार्थिनां याने योगिनी दक्षिणे शुभा । व्यवहारार्थिनां याने वामे शस्ता समीरिता ॥३४॥”

## Complete requested-factor audit

A = direct activity record above (may be partial); O = OCR/web-attributed preliminary only; shared rules are **not inherited automatically**; U = no verified activity-specific rule in this tranche. U never means permission.

| Factor | Coverage |
|---|---|
| tithi | A: TRAVEL-002 |
| paksha | U; see shared-rule register for scoped candidates only |
| vara | U; see shared-rule register for scoped candidates only |
| nakshatra | A: TRAVEL-001 |
| tara_bala | U; see shared-rule register for scoped candidates only |
| chandra_bala | U; see shared-rule register for scoped candidates only |
| yoga | U; see shared-rule register for scoped candidates only |
| karana | U; see shared-rule register for scoped candidates only |
| lagna | U; see shared-rule register for scoped candidates only |
| lagna_shuddhi | A: TRAVEL-006 |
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
| abhijit | A: TRAVEL-005 |
| rahu_kala | U; see shared-rule register for scoped candidates only |
| yamaganda | U; see shared-rule register for scoped candidates only |
| gulika | U; see shared-rule register for scoped candidates only |
| dur_muhurta | U; see shared-rule register for scoped candidates only |
| varjyam | U; see shared-rule register for scoped candidates only |
| dwi_tri_pushkara | U; see shared-rule register for scoped candidates only |
| ganda_moola | U; see shared-rule register for scoped candidates only |
| eclipses | U; see shared-rule register for scoped candidates only |
| other_doshas | A: TRAVEL-003, TRAVEL-008 |
| apavada | A: TRAVEL-004 |
| regional | A: TRAVEL-007 |
| chandra_vasa | U; see shared-rule register for scoped candidates only |

## Explicit gaps / implementation guardrails

- All requested factors are audited, but most are not independently attested for every activity. General bans must carry source, scope and exception edges.
- Modern activity-to-Sanskrit mappings, regional school, calendrical month convention, age basis, birth inputs and start/end instants require explicit metadata.
- Do not execute O/W records or undecoded cryptograms as verified rules. Silence is unknown, not allowed.
- No North/South/Gujarati default is inferred from language or geography alone.
