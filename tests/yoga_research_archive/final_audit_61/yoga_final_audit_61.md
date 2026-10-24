# Final Source & Deduplication Audit — 61 Jyotiṣa Entries

**Audit date:** 24 October 2026

**Scope:** All 61 entries in the actual `UNSOURCED_RULES` constant of the supplied `engine.py`, cross-checked with the supplied `yogas_merged_comprehensive.json`, the earlier 61-entry source audit, and newly verified published passages. This is a source-and-data remediation audit, not a claim of applied/tested code changes.

## Executive disposition

| Final disposition | Original records | Practical meaning |
|---|---:|---|
| **RETAIN_CORRECT** | **8** | Source-bounded resolution path; keep after JSON/code correction and tests. One original housing entry splits into two published-source rules. |
| **MERGE** | **4** | Remove a duplicate database row and map legacy label to an existing canonical yoga. |
| **REMOVE_FROM_NATAL_YOGAS** | **4** | Wrong domain, a derived karaka, or a falsely distinct invented rule. |
| **HOLD** | **45** | Do not silently enable; textual authentication and/or definition disagreement unresolved. |
| **TOTAL** | **61** | Exactly matches the Python exclusion set and input database entries. |

**Counting rule:** 16/61 are **actionably closable once repairs are implemented**, and 45/61 remain unresolved. Nothing in the uploaded `engine.py` has yet been changed or tested. The 8 retained original entries become **9 proposed source-backed definitions** because the one English housing label contains TWO separable rules. Across the initial 61-item subset, completion would leave 54 database records: 9 retained/split + 45 held; the four merges map to canonical entries already present outside the 61, and four entries are removed/reclassified.

**Evidence status for the remaining 45:** 18 later-school/list attestations requiring original-source validation; 8 conflicts/misnamings; 19 exact sources not established. These are *not* equivalent to 45 proven fabrications.

## Eight original entries that can be resolved by correction

| Existing entry | Canonical target | Exact evidence | Required fix |
|---|---|---|---|
| Brahma Yoga (Specific) | Brahma Yoga — Raman no. 63 | https://studylib.net/doc/27411399/300-important-combinations-b.v.-raman | Replace contradictory JSON formula with Raman no. 63: Jupiter kendra from 9L; Venus kendra from 11L; Mercury kendra from 1L or 10L. Correct engine docstring #65 -> #63. Separate from BPHS Brahma. |
| Devendra Yoga | Devendra Yoga | https://studylib.net/doc/27411399/300-important-combinations-b.v.-raman | Raman, Three Hundred Important Combinations, no. 55; replace unverified BPHS attribution. Current double exchange matches the cited definition; check strong-lord qualification. |
| Homeless Yoga | Śuka Nāḍī — Housing conditions (rules 60–61) | https://ashramsofindia.com/wp-content/uploads/2026/02/Doctrines-of-Suka-Nadi-Retold.pdf, https://books.google.com/books/about/Doctrines_of_Suka_Nadi_Retold.html?id=44NRAQAAIAAJ | Retire English name and split into r60 (rules 58+59+60: Venus debilitated and conjoined 4L; Saturn aspects 4L; Saturn conjunct Ketu) and r61 (Rahu 4th with a malefic, aspected by Saturn). Former “rule 81” is a scan/OCR numbering error: 61. |
| Jaimini Kemadruma Yoga | Jaimini Kemadruma Yoga | https://www.vedische-astrologie-schule.de/index_htm_files/Jaimini.pdf | Jaimini Upadesa Sutras 1.2.119–120 (edition-dependent); include lagna and AL/pada context, equality/count interpretation and moon influence as separate flags. Remove unsourced automatic cancellation. |
| Makuta Yoga | Makuta Yoga | https://studylib.net/doc/27411399/300-important-combinations-b.v.-raman | Raman no. 56; preserve Jupiter 9th from 9L, benefic 9th from Jupiter, Saturn in 10th; remove unverified direct BPHS claim. |
| Satkalatra Yoga | Satkalatra Yoga | https://studylib.net/doc/27411399/300-important-combinations-b.v.-raman | Raman no. 239; 7L OR Venus joins/receives aspect of Mercury or Jupiter; change incorrect Bhrigu Yogavali attribution. Note gendered original language without asserting outcomes as fact. |
| Sthira-Rashi Raja Yoga | Garga Hora — Raja Yoga (statement 39) | https://indiagramnews.com/bhakti/astrology/astrology-books/garga-hora-2/, https://storage.yandexcloud.net/j108/library/jrymerbt/Sage_Gargacharya_-_Garga_Hora.pdf | Retain exact Saturn+Moon Virgo; Mars Capricorn; Rahu Aquarius; Jupiter Leo geometry. Remove uncorroborated name Sthira-Rashi; Garga numbering is 39 in one edition, 41–42 in another. |
| Venus-Node Raja Yoga | Śuka Nāḍī — Raja Yoga (rule 16) | https://ashramsofindia.com/wp-content/uploads/2026/02/Doctrines-of-Suka-Nadi-Retold.pdf, https://books.google.com/books/about/Doctrines_of_Suka_Nadi_Retold.html?id=44NRAQAAIAAJ | Retire invented English label; Venus must occupy lagna AND Rahu or Ketu must occupy 6th or 8th. Current checker incorrectly searches Venus-node conjunction; replace condition. Record sixth versus eighth branch. |

### Exact Śuka Nāḍī correction (two misleading English names)

**Published witness:** R. Santhanam, *Doctrines of Suka Nadi—Retold* (Ranjan Publications, 1984), chapter IV *Mātṛ Bhāva*, pp. 61 and 66–67. This is a published English retelling, **not independent authentication of a historical Tamil or Sanskrit manuscript.**

- **Shelter/housing rule 60:** Rule **58** starts with **debilitated Venus conjunct the 4th lord**; rule **59** adds **Saturn aspecting the 4th lord**; rule **60** adds **Saturn conjunct Ketu** to the previously established yoga. Require all prerequisites, not just Saturn–Ketu conjunction.
- **Residence rule 61:** **Rahu in the 4th, conjunct a malefic, receiving Saturn's aspect**. The old database's “rule 81” is an OCR/reading error for **61** in this chapter.
- **Raja Yoga rule 16:** **Venus in lagna** and **Rahu or Ketu in the 6th or 8th**; record which branch. The current Venus–node conjunction checker is inconsistent with the book.
- **Names:** use source-specific identifiers; **“Homeless Yoga”** and **“Venus-Node Raja Yoga”** are descriptive database labels, not attested formal source titles. Traditional claims about homelessness or life span are not scientific predictions.

### Other high-priority correctness issues

- **Raman Brahma no. 63:** Jupiter kendra from 9th lord, Venus kendra from 11th lord, Mercury kendra from lagna lord **or** 10th lord. The JSON currently describes an unrelated second clause; engine docstring calls it #65, which is Ravi Yoga.
- **Devendra no. 55:** fixed ascendant, exchange 1L↔11L and exchange 2L↔10L; Raman additionally notes participating lords must be powerful. Do not describe this as verified BPHS-origin without a verse. **Delete the database alias “Indra Yoga”: Raman no. 64 is a DIFFERENT yoga (5L–11L exchange and Moon in the 5th).**
- **Makuta no. 56:** Jupiter 9th from 9L, a benefic 9th from Jupiter, Saturn 10th from lagna.
- **Satkalatra no. 239:** 7L or Venus is conjunct/aspected by Mercury or Jupiter; change false Bhrigu Yogavali attribution to Raman. Exact aspect settings and self-lord cases need tests.
- **Jaimini Kemadruma:** evaluate textually supported reference points (not only Arudha Lagna), check edition-dependent readings, and do not impose invented blanket benefic-cancellation.
- **Garga royal configuration:** Saturn+Moon Virgo; Mars Capricorn; Rahu Aquarius; Jupiter Leo. Document statement **39 in one compilation**, but **41–42 in another**. Descriptive code name is preferable to unverified “Sthira-Rashi” honorific.

## Four merges: no additional independent yoga

| Entry to retire | Keep canonical | Justification |
|---|---|---|
| Hara Yoga (Specific) | Hara Yoga | DB lists BPHS 36.35 formation; *_specific code has unrelated house-lord condition. Remove separate record and route to canonical Hara only. |
| Hari Yoga (Specific) | Hari (Trimurti) | DB lists root BPHS 36.35 formation; existing *_specific code instead applies unrelated Venus 2L / 11L condition. Delete custom handler/alias and use canonical Hari, retaining only source-matched geometry. |
| Kamala Yoga (Saunaka) | Kamala | Duplicate Nabhasa Kamala in Bṛhat Jātaka 12.5; original Śaunaka attribution unverified. Remove separate record; do not claim Śaunaka as authoritative alias. |
| Vajra Yoga (Saunaka) | Vajra | Duplicate Nabhasa Vajra in Bṛhat Jātaka 12.5; unverified separate Śaunaka authorship; merge into canonical Vajra. |

## Four removals or relocations

| Entry | Treatment | Why |
|---|---|---|
| Deva Mani Yoga | — | Horse-whorl/markings claim not sourced; not a natal planetary combination. Delete from natal database (may study equine text separately if original found). |
| Jayamangala Yoga | — | Alleged horse-marking concept not established by a verified passage; does not belong in natal yoga engine. Delete, not reassign as authentic elsewhere. |
| Maheshwara Yoga | Jaimini Maheśvara derived significator | A karaka/significator calculation, not a yoga event. Retain as derived-kāraka computation if useful; remove from named-yoga catalog. |
| Trimurti Yoga | Hari/Hara/Brahma group heading | BPHS 36.35–36 uses Trimurti as a group for Hari, Hara, Brahma; no support for distinct fixed benefics in 2nd,9th,11th rule. Delete false distinct rule; keep group metadata only. |

## All 45 remaining unresolved cases

The following cases are **not** recommended for release as “ancient verified yogas.” A later-school feature can be supported independently, but it must be explicitly labeled and must not recycle an unsupported scripture citation.

| # | Name | Earlier evidence | Reason / next action |
|---:|---|:---:|---|
| 1 | Ardhargala | L | Documented Rangacharya/Jaimini-school exposition; needs Krishna Miśra textual check and obstruction algorithm. |
| 2 | Ashta Lakshmi Yoga | M | Do not enable DB formulas as a BNN rule; identify exact Śuka source, or add correctly attributed later alternative. |
| 3 | Bahistree Yoga | U | Keep excluded until manuscript/edition and line references are obtained. |
| 4 | Bhu Dhana Yoga | M | Possible Venus–Rahu duplication of Brihat Dhana, but name Bahu/Bhu/Brihat and canonical authored source unresolved: DO NOT auto-merge. |
| 6 | Brahmanda Buddhi Yoga | L | Optional BNN-modern rule only pending authored page/quotation. |
| 7 | Brihaspati Raja Yoga | U | Keep excluded. |
| 8 | Brihat Dhana Yoga | M | Venus–Rahu branch overlaps Bhu Dhana; extra Jupiter–Venus/wealth-lord OR branches unverified: resolve before deduping. |
| 9 | Chandratreya Yoga | U | Keep excluded. |
| 10 | Dattatreya Yoga | L | Optionally retain conjunction as BNN-list variant only; do not assume trines are supported. |
| 13 | Dhana-Karma Yoga | U | Keep excluded. |
| 14 | Dharma-Karma Yoga (Kashyapa) | U | Keep excluded. |
| 15 | Dharma-Karma Yoga (Saptarishi) | U | Keep excluded pending folio/verse copy; if verified classify as chart-specific combination, not universal named rule. |
| 16 | Dharma-Karmadhipati Yoga (Bhrigu) | L | Separate BNN label from classical Dharma-Karmadhipati; investigate original BNN authored pages. |
| 17 | Guru Gangadhara Yoga | L | Only later-school list provenance; leave classical gate disabled. |
| 18 | Guru-Chandra Yoga | M | Moon–Jupiter themes overlap Gajakesari but not necessarily same rule; DO NOT automatically merge. |
| 19 | Gurumangala Yoga | L | BNN modern list pairing Jupiter–Mars is traceable; original Bṛhaspati verse claim unverified. |
| 24 | Jaimini Rajayoga (AK-AmK) | L | Treat as Jaimini-school derived, label rules and rāśi-dṛṣṭi details; do not attribute directly to unsupported sūtra number. |
| 25 | Jaimini Rajayoga (AK-DK) | L | Later interpretation only pending classical textual witness. |
| 26 | Jaimini Rajayoga (AmK-PK) | L | Later interpretation only; do not cite Jaimini 1 generically. |
| 28 | Jivatma Yoga | U | Sun–Jupiter pair potentially overlaps Sivaraja; no independent exact named source verified. Candidate for later-school group, not source-closed. |
| 29 | Kaal Sarp Yoga | L | Common later astrology rule, but not reliably established as classical named yoga; only enable if explicitly supporting modern-school rules. |
| 30 | Kala Yoga | U | Keep excluded; disambiguate from calendrical Yoga or other Kālā usage. |
| 32 | Kantaka Yoga (Nadi) | M | Keep precise school-dependent alias; verify before assigning Mars+Ketu to Kantaka universally. |
| 33 | Karma-Klesha Yoga | U | Keep excluded under this name. |
| 34 | Karmadhipati Yoga | U | Keep separate from house-lord interpretation; do not promote generic location to named yoga. |
| 35 | Lakshmi-Narayana Yoga | L | Later-school yoga only if separate from classical Lakshmi Yoga. |
| 38 | Narayana Yoga | U | Keep excluded; do not confuse with Sarasvatī/Adhi or calendrical Nārāyaṇa references. |
| 39 | Paramparagat Vivah Yoga | L | Modern-school label, no primary Bhaṛgu witness; do not guarantee arranged marriage outcomes. |
| 40 | Pitra-Dosha Yoga (Kashyapa) | U | Keep disabled as Kāśyapa yoga, separate non-deterministic later-school tradition. |
| 41 | Pitra-Matra Yoga | U | Keep excluded. |
| 42 | Poornargala | L | Documented Rangacharya/Jaimini-school exposition; needs Krishna Miśra original and obstruction algorithm. |
| 43 | Rashmi Yoga | M | Keep custom Sun/Moon formula excluded; separately support Rasmi Bala calculation if desired. |
| 44 | Sanjeevani Yoga | L | Modern BNN-list variant only pending independent primary. |
| 46 | Shakra Yoga | U | Keep excluded; do not conflate with Raman Indra Yoga #64 (5L–11L exchange + Moon 5th). |
| 47 | Sharada Yoga | M | Database Śuka-specific 4L↔10L exchange is NOT BPHS Śāradā; keep source-hold, separate from canonical Sarada Yoga. |
| 48 | Shoola Yoga (Arishta) | M | Do not conflate with fully different classical Nabhasa Śūla; keep source-hold. |
| 49 | Shrapit Yoga | L | Contemporary Saturn–Rahu label; do not attribute to ancient source without witness; optional modern tag only. |
| 50 | Sivaraja Yoga | L | Sun–Jupiter conjunction overlaps Jivatma pair; trine extension unverified. Optional modern/BNN group pending original. |
| 52 | Subhapada Yoga | U | Keep excluded. |
| 53 | Subharya Yoga | U | Keep excluded. |
| 54 | Suki Nadi Yoga | U | Keep excluded. |
| 55 | Tejo Agni Yoga | L | BNN-list-only conjunction; withhold broader aspects. |
| 57 | Tripadargala | L | Documented Rangacharya/Jaimini-school exposition; needs Krishna Miśra original and obstruction algorithm. |
| 60 | Vidya Yoga | U | Keep distinct from other named Vidyā yogas; do not invent source citation. |
| 61 | Vishwa Yoga | U | Keep excluded. |

### Unresolved evidence class definitions

- **L (18):** Later teaching, commentary, practice, or secondary lists mention the name/pairing, without proving the specific claimed original work/verse.
- **M (8):** Misattribution, overgeneralized rule, alternate formula, or similar-name issue; do not force-merge.
- **U (19):** No dependable exact primary/published source found for the particular claimed formula. “Not found” is not proof of nonexistence.

## Complete 61-record disposition registry

| # | Original name | Decision | Target / next step |
|---:|---|---|---|
| 1 | Ardhargala | `HOLD` | Documented Rangacharya/Jaimini-school exposition; needs Krishna Miśra textual check and obstruction algorithm. |
| 2 | Ashta Lakshmi Yoga | `HOLD` | Do not enable DB formulas as a BNN rule; identify exact Śuka source, or add correctly attributed later alternative. |
| 3 | Bahistree Yoga | `HOLD` | Keep excluded until manuscript/edition and line references are obtained. |
| 4 | Bhu Dhana Yoga | `HOLD` | Possible Venus–Rahu duplication of Brihat Dhana, but name Bahu/Bhu/Brihat and canonical authored source unresolved: DO NOT auto-merge. |
| 5 | Brahma Yoga (Specific) | `RETAIN_CORRECT` | Brahma Yoga — Raman no. 63 |
| 6 | Brahmanda Buddhi Yoga | `HOLD` | Optional BNN-modern rule only pending authored page/quotation. |
| 7 | Brihaspati Raja Yoga | `HOLD` | Keep excluded. |
| 8 | Brihat Dhana Yoga | `HOLD` | Venus–Rahu branch overlaps Bhu Dhana; extra Jupiter–Venus/wealth-lord OR branches unverified: resolve before deduping. |
| 9 | Chandratreya Yoga | `HOLD` | Keep excluded. |
| 10 | Dattatreya Yoga | `HOLD` | Optionally retain conjunction as BNN-list variant only; do not assume trines are supported. |
| 11 | Deva Mani Yoga | `REMOVE_FROM_NATAL_YOGAS` | — |
| 12 | Devendra Yoga | `RETAIN_CORRECT` | Devendra Yoga |
| 13 | Dhana-Karma Yoga | `HOLD` | Keep excluded. |
| 14 | Dharma-Karma Yoga (Kashyapa) | `HOLD` | Keep excluded. |
| 15 | Dharma-Karma Yoga (Saptarishi) | `HOLD` | Keep excluded pending folio/verse copy; if verified classify as chart-specific combination, not universal named rule. |
| 16 | Dharma-Karmadhipati Yoga (Bhrigu) | `HOLD` | Separate BNN label from classical Dharma-Karmadhipati; investigate original BNN authored pages. |
| 17 | Guru Gangadhara Yoga | `HOLD` | Only later-school list provenance; leave classical gate disabled. |
| 18 | Guru-Chandra Yoga | `HOLD` | Moon–Jupiter themes overlap Gajakesari but not necessarily same rule; DO NOT automatically merge. |
| 19 | Gurumangala Yoga | `HOLD` | BNN modern list pairing Jupiter–Mars is traceable; original Bṛhaspati verse claim unverified. |
| 20 | Hara Yoga (Specific) | `MERGE` | Hara Yoga |
| 21 | Hari Yoga (Specific) | `MERGE` | Hari (Trimurti) |
| 22 | Homeless Yoga | `RETAIN_CORRECT` | Śuka Nāḍī — Housing conditions (rules 60–61) |
| 23 | Jaimini Kemadruma Yoga | `RETAIN_CORRECT` | Jaimini Kemadruma Yoga |
| 24 | Jaimini Rajayoga (AK-AmK) | `HOLD` | Treat as Jaimini-school derived, label rules and rāśi-dṛṣṭi details; do not attribute directly to unsupported sūtra number. |
| 25 | Jaimini Rajayoga (AK-DK) | `HOLD` | Later interpretation only pending classical textual witness. |
| 26 | Jaimini Rajayoga (AmK-PK) | `HOLD` | Later interpretation only; do not cite Jaimini 1 generically. |
| 27 | Jayamangala Yoga | `REMOVE_FROM_NATAL_YOGAS` | — |
| 28 | Jivatma Yoga | `HOLD` | Sun–Jupiter pair potentially overlaps Sivaraja; no independent exact named source verified. Candidate for later-school group, not source-closed. |
| 29 | Kaal Sarp Yoga | `HOLD` | Common later astrology rule, but not reliably established as classical named yoga; only enable if explicitly supporting modern-school rules. |
| 30 | Kala Yoga | `HOLD` | Keep excluded; disambiguate from calendrical Yoga or other Kālā usage. |
| 31 | Kamala Yoga (Saunaka) | `MERGE` | Kamala |
| 32 | Kantaka Yoga (Nadi) | `HOLD` | Keep precise school-dependent alias; verify before assigning Mars+Ketu to Kantaka universally. |
| 33 | Karma-Klesha Yoga | `HOLD` | Keep excluded under this name. |
| 34 | Karmadhipati Yoga | `HOLD` | Keep separate from house-lord interpretation; do not promote generic location to named yoga. |
| 35 | Lakshmi-Narayana Yoga | `HOLD` | Later-school yoga only if separate from classical Lakshmi Yoga. |
| 36 | Maheshwara Yoga | `REMOVE_FROM_NATAL_YOGAS` | Jaimini Maheśvara derived significator |
| 37 | Makuta Yoga | `RETAIN_CORRECT` | Makuta Yoga |
| 38 | Narayana Yoga | `HOLD` | Keep excluded; do not confuse with Sarasvatī/Adhi or calendrical Nārāyaṇa references. |
| 39 | Paramparagat Vivah Yoga | `HOLD` | Modern-school label, no primary Bhaṛgu witness; do not guarantee arranged marriage outcomes. |
| 40 | Pitra-Dosha Yoga (Kashyapa) | `HOLD` | Keep disabled as Kāśyapa yoga, separate non-deterministic later-school tradition. |
| 41 | Pitra-Matra Yoga | `HOLD` | Keep excluded. |
| 42 | Poornargala | `HOLD` | Documented Rangacharya/Jaimini-school exposition; needs Krishna Miśra original and obstruction algorithm. |
| 43 | Rashmi Yoga | `HOLD` | Keep custom Sun/Moon formula excluded; separately support Rasmi Bala calculation if desired. |
| 44 | Sanjeevani Yoga | `HOLD` | Modern BNN-list variant only pending independent primary. |
| 45 | Satkalatra Yoga | `RETAIN_CORRECT` | Satkalatra Yoga |
| 46 | Shakra Yoga | `HOLD` | Keep excluded; do not conflate with Raman Indra Yoga #64 (5L–11L exchange + Moon 5th). |
| 47 | Sharada Yoga | `HOLD` | Database Śuka-specific 4L↔10L exchange is NOT BPHS Śāradā; keep source-hold, separate from canonical Sarada Yoga. |
| 48 | Shoola Yoga (Arishta) | `HOLD` | Do not conflate with fully different classical Nabhasa Śūla; keep source-hold. |
| 49 | Shrapit Yoga | `HOLD` | Contemporary Saturn–Rahu label; do not attribute to ancient source without witness; optional modern tag only. |
| 50 | Sivaraja Yoga | `HOLD` | Sun–Jupiter conjunction overlaps Jivatma pair; trine extension unverified. Optional modern/BNN group pending original. |
| 51 | Sthira-Rashi Raja Yoga | `RETAIN_CORRECT` | Garga Hora — Raja Yoga (statement 39) |
| 52 | Subhapada Yoga | `HOLD` | Keep excluded. |
| 53 | Subharya Yoga | `HOLD` | Keep excluded. |
| 54 | Suki Nadi Yoga | `HOLD` | Keep excluded. |
| 55 | Tejo Agni Yoga | `HOLD` | BNN-list-only conjunction; withhold broader aspects. |
| 56 | Trimurti Yoga | `REMOVE_FROM_NATAL_YOGAS` | Hari/Hara/Brahma group heading |
| 57 | Tripadargala | `HOLD` | Documented Rangacharya/Jaimini-school exposition; needs Krishna Miśra original and obstruction algorithm. |
| 58 | Vajra Yoga (Saunaka) | `MERGE` | Vajra |
| 59 | Venus-Node Raja Yoga | `RETAIN_CORRECT` | Śuka Nāḍī — Raja Yoga (rule 16) |
| 60 | Vidya Yoga | `HOLD` | Keep distinct from other named Vidyā yogas; do not invent source citation. |
| 61 | Vishwa Yoga | `HOLD` | Keep excluded. |

## Post-audit implementation workflow (NOT applied)

1. **Preserve originals and assign stable IDs**; retain legacy names as redirect-only identifiers for past data, never as independent evidence-backed labels.
2. **Remove four** distinct bad natal entries (`Maheshwara Yoga`, `Deva Mani Yoga`, `Jayamangala Yoga`, `Trimurti Yoga`). If Jaimini Maheśvara is needed, place it in a derived-karaka subsystem, not yoga detection.
3. **Merge four duplicates** (`Kamala Yoga (Saunaka)`, `Vajra Yoga (Saunaka)`, `Hari Yoga (Specific)`, `Hara Yoga (Specific)`) into canonical forms; remove or retire their currently independent checkers.
4. **Repair eight records** into nine source-bounded definitions, including split of housing rule 60/61 and correction of rule 16.
5. **Retain 45 HOLD entries** with documented reasons and no default evaluation. Do **not** auto-merge potential BNN overlaps (Bhu/Brihat Dhana; Sivaraja/Jivatma) until an actual textual identity is established.
6. **Catalog-wide collateral cleanup:** the uploaded JSON also has `Vajra Yoga (Parashara)` as an additional Nabhasa Vajra duplicate *outside* this 61-item subset. Consolidate it into canonical `Vajra`, but do not count it as a seventeenth resolved member of the 61.
7. **Tests** must include formation-positive charts, single-constraint negative controls, equivalent-lord/planet collisions, missing-planet inputs, aspect-model and lunar-conditions switches, and discrepancies between database and checker.
8. **Enable individually**, never `allow_unsourced_rules=True` globally. Expose separate `source_status`, `implementation_status`, and `enabled_by_default` fields.

## Suggested per-rule database schema

```json
{
  "id": "suka_nadi_raja_r16",
  "display_name": "Śuka Nāḍī — Rāja Yoga (Rule 16)",
  "aliases_deprecated": ["Venus-Node Raja Yoga"],
  "school": "Suka Nadi (published English retelling)",
  "source": {"book": "Doctrines of Suka Nadi—Retold", "author": "R. Santhanam", "publication_year": 1984, "chapter": "Mātṛ Bhāva", "rule": "16", "page": "61", "source_quality": "published_retelling"},
  "formation": "Venus in Lagna AND (Rahu OR Ketu in house 6 OR 8)",
  "implementation_status": "needs_repair_and_tests",
  "enabled_by_default": false
}
```

## Traceable evidence links

- **raman:** https://studylib.net/doc/27411399/300-important-combinations-b.v.-raman
- **suka:** https://ashramsofindia.com/wp-content/uploads/2026/02/Doctrines-of-Suka-Nadi-Retold.pdf
- **suka_biblio:** https://books.google.com/books/about/Doctrines_of_Suka_Nadi_Retold.html?id=44NRAQAAIAAJ
- **jaimini:** https://www.vedische-astrologie-schule.de/index_htm_files/Jaimini.pdf
- **bphs:** https://sanskritdocuments.org/doc_z_misc_sociology_astrology/horaashaastraEng34-45.html
- **bphs_sanskrit:** https://enjoylearningsanskrit.com/scriptures/parashara/chapter-36/
- **brjataka:** https://www.siva.sh/brihat-jataka/12
- **garga:** https://indiagramnews.com/bhakti/astrology/astrology-books/garga-hora-2/
- **garga_alt:** https://storage.yandexcloud.net/j108/library/jrymerbt/Sage_Gargacharya_-_Garga_Hora.pdf

## Provenance and methodological limitations

- The starting 61 is validated against the actual exclusion constant in the uploaded `engine.py`; all 61 names appear in the original JSON.
- Published formulations in Raman and Santhanam are textual evidence; they do not validate traditional predictive claims by modern scientific standards.
- The Śuka PDF is a scanned copy; searchable text can contain OCR errors. Rule numbering is triangulated from contiguous chapter text (58→59→60→61), not from a standalone web snippet numbered “81.” Physical-page cross-check remains advisable before release.
- Garga item numbering varies across circulating editions, so do not embed a universal unqualified “sūtra 39” provenance without edition data.
- No automatic editing of `engine.py` or `yogas_merged_comprehensive.json` has occurred, and external runtime dependencies were not available for complete integration tests.
- A genuinely exhaustive scan of unpublished manuscripts is not possible from searchable online evidence.
