# Idol / deity pratishtha

Status: research tranche, not a complete or production-ready rule set.



## Attested activity-specific records

T = short visually checked scan passage only; P = checked typed primary-work witness (print edition not collated); W = attributed/web witness requiring edition collation; O = OCR-derived preliminary interpretation, NOT scan-verified. All paraphrases below are **Interp.**; quoted snippets are VQ only from typed pages, never OCR.

### IDOL_PRATISHTHA-001 — ayana [P]

Interp. Uttarayana; Jupiter/Moon/Venus visible; Shukla; mridu/kshipra/chara/dhruva or deity’s own star/tithi/time.

Source: [MC 2.61](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

VQ: “जलाशयारामसुरप्रतिष्ठा सौम्यायने जीवशशाङ्कशुक्रे दृश्ये”

### IDOL_PRATISHTHA-002 — tithi [P]

Interp. Exclude rikta and Tue; malefics/Moon3/11,benefics not2/12/8.

Source: [MC 2.62](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### IDOL_PRATISHTHA-003 — lagna [P]

Interp. Sun idol Leo,Vishnu Aquarius/Virgo/Gemini,Shiva Gemini,Devi dual,minor deities movable,all fixed; planet-installation Pushya,other entities Revati,Jina Shravana. The text compact mapping needs commentary check for punctuation/scope.

Source: [MC 2.62–63](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः). Edition/witness limitations: see corpus.md source register.

### IDOL_PRATISHTHA-004 — masa [P]

Interp. Matsya allows Chaitra,Phalguna,Jyeshtha,Vaishakha,Magha; Narada excludes Chaitra. Hemadri restricts Magha approval to non-Vishnu installation, citing Vishnudharma. Preserve quotation context.

Source: [Nirnayasindhu III purvardha, Murtipratishtha, Matsya/Narada/Hemadri](https://www.transliteral.org/pages/z130727004730/view). Edition/witness limitations: see corpus.md source register.

VQ: “नारदस्तुचैत्रंनिषेधति”

### IDOL_PRATISHTHA-005 — apavada [P]

Interp. Vaikhanasa via Madhaviya permits also dakshinayana for Matrka,Bhairava,Varaha,Narasimha,Trivikrama,Mahishasuramardini. These are deity-scoped exceptions to generic uttarayana.

Source: [Nirnayasindhu III purvardha, Vaikhanasa via Madhaviya](https://www.transliteral.org/pages/z130727004730/view). Edition/witness limitations: see corpus.md source register.

VQ: “मातृभैरववाराहनरसिंहत्रिविक्रमाः”

### IDOL_PRATISHTHA-006 — tithi [P]

Interp. Matsya:1,2,3,5,6,7,8,10,11,12,13,full Moon favourable with specified fruits;4 destructive except Yama/Vinayaka;9 destructive except Bhadrakali;14/amavasya adverse. Keep deity exceptions.

Source: [Nirnayasindhu III purvardha, Matsya quoted](https://www.transliteral.org/pages/z130727004730/view). Edition/witness limitations: see corpus.md source register.

## Complete requested-factor audit

A = direct activity record above (may be partial); O = OCR/web-attributed preliminary only; shared rules are **not inherited automatically**; U = no verified activity-specific rule in this tranche. U never means permission.

| Factor | Coverage |
|---|---|
| tithi | A: IDOL_PRATISHTHA-002, IDOL_PRATISHTHA-006 |
| paksha | U; see shared-rule register for scoped candidates only |
| vara | U; see shared-rule register for scoped candidates only |
| nakshatra | U; see shared-rule register for scoped candidates only |
| tara_bala | U; see shared-rule register for scoped candidates only |
| chandra_bala | U; see shared-rule register for scoped candidates only |
| yoga | U; see shared-rule register for scoped candidates only |
| karana | U; see shared-rule register for scoped candidates only |
| lagna | A: IDOL_PRATISHTHA-003 |
| lagna_shuddhi | U; see shared-rule register for scoped candidates only |
| masa | A: IDOL_PRATISHTHA-004 |
| ayana | A: IDOL_PRATISHTHA-001 |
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
| apavada | A: IDOL_PRATISHTHA-005 |
| regional | U; see shared-rule register for scoped candidates only |
| chandra_vasa | U; see shared-rule register for scoped candidates only |

## Explicit gaps / implementation guardrails

- All requested factors are audited, but most are not independently attested for every activity. General bans must carry source, scope and exception edges.
- Modern activity-to-Sanskrit mappings, regional school, calendrical month convention, age basis, birth inputs and start/end instants require explicit metadata.
- Do not execute O/W records or undecoded cryptograms as verified rules. Silence is unknown, not allowed.
- No North/South/Gujarati default is inferred from language or geography alone.
