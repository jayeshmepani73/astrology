# Annaprashana / first solid food

Status: research tranche, not a complete or production-ready rule set.

Historical ritual timing. Infant feeding and safe food choices follow paediatric guidance; source ritual recipes are not recommendations.

## Attested activity-specific records

T = short visually checked scan passage only; P = checked typed primary-work witness (print edition not collated); W = attributed/web witness requiring edition collation; O = OCR-derived preliminary interpretation, NOT scan-verified. All paraphrases below are **Interp.**; quoted snippets are VQ only from typed pages, never OCR.

### ANNAPRASHANA-001 — masa [P]

Interp. Boys even months beginning sixth; girls odd months beginning fifth.

Source: [MC 5.17–18](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

VQ: “षष्ठात्समे मास्यथ हि मृगदृशां पञ्चमादोजमासे”

### ANNAPRASHANA-002 — tithi [P]

Interp. Exclude rikta,nanda,8,amavasya,dvadashi.

Source: [MC 5.17](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### ANNAPRASHANA-003 — vara [P]

Interp. Exclude Sat/Tue/Sun.

Source: [MC 5.17](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### ANNAPRASHANA-004 — nakshatra [P]

Interp. Dhruva,mridu,laghu,chara. Some reject Anuradha/Shatabhisha/Swati/birth-star; this is explicitly some authors, not consensus.

Source: [MC 5.17–18](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### ANNAPRASHANA-005 — lagna [P]

Interp. Avoid birth-lagna’s eighth (including amsha), Pisces/Aries/Scorpio.

Source: [MC 5.17](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### ANNAPRASHANA-006 — lagna_shuddhi [P]

Interp. Tenth empty; benefics kendra/trikona/third, malefics 3/6/11; Moon not 1/6/8.

Source: [MC 5.18](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### ANNAPRASHANA-007 — masa [P]

Interp. Narada in Parijata: solar sixth, or eighth/ninth/tenth/twelfth or completed year. Laugakshi permits after teeth; Shankha half-year/year. Jyotirnibandha: boys sixth/eighth, girls fifth/seventh.

Source: [Nirnayasindhu III purvardha, Annaprashana](https://www.transliteral.org/pages/z130710001733/view). Edition/witness limitations: see corpus.md source register.

### ANNAPRASHANA-008 — tara_bala [P]

Interp. Vasishtha quoted: birth-star favourable for annaprashana, upanayana, coronation; unfavourable marriage/simanta/travel. Direct conflict with MC some-authors restriction.

Source: [Nirnayasindhu III purvardha, Vasishtha](https://www.transliteral.org/pages/z130710001733/view). Edition/witness limitations: see corpus.md source register.

VQ: “बालान्नभुक्तौव्रतबंधनेचराजाभिषेकेखलुजन्मधिष्ण्यं शुभं”

### ANNAPRASHANA-009 — guru_shukra_asta [O]

Interp. Month is most important; combustion ignored.

Source: [Raman, Muhurtha, 1948 first-edition witness, VIII p.60](https://archive.org/details/in.ernet.dli.2015.128092). Edition/witness limitations: see corpus.md source register.

## Complete requested-factor audit

A = direct activity record above (may be partial); O = OCR/web-attributed preliminary only; shared rules are **not inherited automatically**; U = no verified activity-specific rule in this tranche. U never means permission.

| Factor | Coverage |
|---|---|
| tithi | A: ANNAPRASHANA-002 |
| paksha | U; see shared-rule register for scoped candidates only |
| vara | A: ANNAPRASHANA-003 |
| nakshatra | A: ANNAPRASHANA-004 |
| tara_bala | A: ANNAPRASHANA-008 |
| chandra_bala | U; see shared-rule register for scoped candidates only |
| yoga | U; see shared-rule register for scoped candidates only |
| karana | U; see shared-rule register for scoped candidates only |
| lagna | A: ANNAPRASHANA-005 |
| lagna_shuddhi | A: ANNAPRASHANA-006 |
| masa | A: ANNAPRASHANA-001, ANNAPRASHANA-007 |
| ayana | U; see shared-rule register for scoped candidates only |
| ritu | U; see shared-rule register for scoped candidates only |
| guru_shukra_asta | O: ANNAPRASHANA-009 |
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
