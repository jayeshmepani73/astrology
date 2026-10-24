# Source audit of 61 excluded Jyotiṣa rules

**Date:** 24 October 2026  \
**Scope:** `engine.py` `UNSOURCED_RULES` cross-compared with `yogas_merged_comprehensive.json` and the supplied occult bibliography; externally checked against cited scripture transcriptions, printed authors and source commentary.

**Critical distinction:** an exact older Sanskrit verse is stronger evidence of traditional usage than a recently compiled website; however this audit does not authenticate the historicity of the named sage or the textual manuscript. Astrology is a belief system; traditional citations do not establish predictive scientific validity.

## Evidence legend

- **T** — direct primary-text wording for the rule (implementation qualifications still require review).
- **B** — exact published rule in an identifiable authored later book (not equivalent to ancient scripture).
- **L** — identifiable later teacher/tradition/list, lacking authoritative original verse for precise rule.
- **M** — name/concept supported but rule, attribution or type mismatches the actual source.
- **U** — claimed source and exact formula were not independently established.

**Counts (exclusive evidence classes):** T=1, B=3, L=18, M=16, U=23.

## Critical implementation findings

1. **Disable by default remains correct for all 61 until audited fixes are implemented.** Verified evidence does not mean the exact database + engine definition is safe to activate.
2. **Brahma (Specific):** `engine.py` documents “Raman #65”, but Raman’s book lists Brahma as **#63** and Ravi as **#65**. Database formula conflicts with the implemented Raman #63 formula.
3. **Hari (Specific) and Hara (Specific):** BPHS 36.35 authenticates the general formulations, but code handlers implement *other* conditions; do not clear the unsourced flag simply on a name match.
4. **Trimurti:** BPHS 36.35–36 uses the heading for the *three* Hari/Hara/Brahma yogas. It does not validate generic benefics in 2, 9, and 11.
5. **Sharada:** BPHS 36.19 describes a different Śāradā formula than the JSON’s Śuka Nāḍī 4L–10L exchange. The engine already has a separate `_check_sarada`, so removing the exclusion would risk an unverified duplicate.
6. **Jaimini Kemadruma:** the sutra supports lagna *or* lagna-pada, whereas the current handler tests only Arudha Lagna and adds a cancellation not yet pinned to an original text.
7. **Jaimini Maheśvara:** a defined significator, not a yoga. The engine handler correctly returns `False`; remove it from named-yoga definitions or put it in a derived-karaka output.
8. **Saunaka Vajra/Kamala:** specific patterns are already classical Nabhasa yogas in Bṛhat Jātaka 12.5. Their distinct Śaunaka origin is not established, creating likely duplicates.
9. **Garga positional Raja Yoga (statement 39):** exact planetary distribution occurs in a consulted English Garga Hora compilation. The descriptive label “Sthira-Rashi Raja Yoga” appears to have been assigned by the database, not quoted from the text.
10. **Argala grading:** Rangacharya provides named Poornargala/Tripadargala/Ardhargala formulations and attributes underlying verses to Krishna Miśra’s *Phalaratnamālā*. Keep source classification explicit, including differences between modern expositions and Jaimini’s terse root sutras.
11. **Bhrigu Nandi Nadi:** R. G. Rao’s published work is a concrete bibliographic source, but a circulated “BNN yoga list” cannot be assumed to be its verbatim content. Extensions from a conjunction to mutual aspects or trines are not automatically authorized.
12. **Horse omens:** Deva Mani and Jayamangala, even if established in a horse science manuscript, should not be conflated with natal chart yogas.

## Exhaustive item-by-item findings

| # | Database yoga | Evidence | What source audit establishes | Required action |
|---:|---|:---:|---|---|
| 1 | Ardhargala | **L** | Rangacharya describes a Yogada in a dual sign with one qualifying Argala; says underlying classification derives from Krishna Mishra, but specific Sanskrit witness needs independent edition check. | Treat as later Jaimini commentary; separate from generic Argala, verify specific obstruction/sign-modal conditions. |
| 2 | Ashta Lakshmi Yoga | **M** | Circulating BNN list gives Jupiter or Venus + Saturn + Rahu, NOT either of the database’s supplied alternatives. | Do not enable DB formulas as a BNN rule; identify exact Śuka source, or add correctly attributed later alternative. |
| 3 | Bahistree Yoga | **U** | No traceable Lomaśa verse for the Moon-aspecting-4th and multiple malefics-to-10th formula. | Keep excluded until manuscript/edition and line references are obtained. |
| 4 | Bhu Dhana Yoga | **M** | BNN teaching lists Venus + Rahu as bahu/brihat dhana; Bhu Dhana naming is not authenticated. | Merge only after resolving whether name is Bahu Dhana, Bhu Dhana, or Brihat Dhana. |
| 5 | Brahma Yoga (Specific) | **M** | Engine implements Raman #63 (Jupiter kendra from 9L; Venus from 11L; Mercury from 1L or 10L). JSON instead describes Jupiter from 9L AND 11L from 2L; engine mistakenly cites #65. | Correct citation to Raman #63 and align JSON/engine; do not merge with BPHS 36 Brahma Yoga. |
| 6 | Brahmanda Buddhi Yoga | **L** | Mercury + Rahu occurs under this name in circulating BNN lists; no specific passage in R. G. Rao or historic manuscript checked. | Optional BNN-modern rule only pending authored page/quotation. |
| 7 | Brihaspati Raja Yoga | **U** | No original Bṛhaspati Horā verse verified for Saturn 10th + Moon 4th in signs Cancer/Capricorn. | Keep excluded. |
| 8 | Brihat Dhana Yoga | **M** | BNN lists call Venus + Rahu brihat/bahu dhana; JSON ORs this with Jupiter+Venus and generic wealth links without proof for these alternatives. | Restrict any BNN option to attested listed pairing and require an authored source before classical activation. |
| 9 | Chandratreya Yoga | **U** | Atri/Chandratreya as a mythic name is not textual evidence of Moon–Mercury–Jupiter trines. | Keep excluded. |
| 10 | Dattatreya Yoga | **L** | Circulating BNN list records Sun + Mercury + Jupiter; the engine/JSON also allow mutual-trine variant unverified. | Optionally retain conjunction as BNN-list variant only; do not assume trines are supported. |
| 11 | Deva Mani Yoga | **U** | No verifiable Aśvaśāstra/Śālihotra horse-whorl entry located; moreover this describes equine markings, not a natal chart configuration. | Move to equine-omen domain; exclude from natal YogaVerifier. |
| 12 | Devendra Yoga | **B** | Exact fixed-Lagna plus double-exchange formula published as B. V. Raman, Three Hundred Important Combinations #55. Ancient BPHS provenance has not been established. | Reattribute to Raman #55; strength qualifier noted in his commentary. |
| 13 | Dhana-Karma Yoga | **U** | Saturn–Venus pair claimed as Kāśyapa Horā yoga but no text/page or verse located; pairing alone is generic. | Keep excluded. |
| 14 | Dharma-Karma Yoga (Kashyapa) | **U** | Saturn–Jupiter pair ascribed to Kāśyapa Horā without a citable original passage. | Keep excluded. |
| 15 | Dharma-Karma Yoga (Saptarishi) | **U** | Exact Mesha-lagna configuration claims Saptarishi Nāḍī Jātakam 36 verse 32; verse has not been independently located/compared. | Keep excluded pending folio/verse copy; if verified classify as chart-specific combination, not universal named rule. |
| 16 | Dharma-Karmadhipati Yoga (Bhrigu) | **L** | Modern BNN yoga list gives Jupiter + Saturn as Dharma Karmādhipati yoga; this is not the Parāśarī 9L–10L relationship rule. Mutual aspect extension not demonstrated. | Separate BNN label from classical Dharma-Karmadhipati; investigate original BNN authored pages. |
| 17 | Guru Gangadhara Yoga | **L** | BNN circulating list gives Saturn + Moon + Jupiter; mutual-trine extension is not evidenced by list. | Only later-school list provenance; leave classical gate disabled. |
| 18 | Guru-Chandra Yoga | **M** | Jupiter–Moon association is relevant to well-known Gajakeśarī rules but database BNN name plus broad conjunction/trikona conditions lack an exact original passage. | Avoid duplicate/overbroad BNN formulation without source; distinguish Gajakeśarī. |
| 19 | Gurumangala Yoga | **L** | A BNN teaching list contains Jupiter + Mars as guru-maṅgala yoga; no primary Bṛhaspati Horā verse verified. | Later-school option, not verified ancient attribution. |
| 20 | Hara Yoga (Specific) | **M** | BPHS 36.35 defines Hara by benefics in 4/9/8 from 7th lord. The engine’s _check_hara_specific instead tests 7L and 9L near 10L—an unrelated unverified rule. | Use sourced general Hara rule already coded, or rename custom variant as unsourced; do not enable as equivalent. |
| 21 | Hari Yoga (Specific) | **M** | BPHS 36.35 defines Hari by benefics 2/12/8 counted from 2L; engine instead tests Venus in kendra from 2L and 11L conjunct Venus. | Use BPHS Hari general implementation, not unrelated engine variant. |
| 22 | Homeless Yoga | **U** | “Śuka Jātaka rules 60/81” is not a specific independently verified source here; the two asserted formulas need edition and page. | Keep excluded and do not make definitive housing predictions from it. |
| 23 | Jaimini Kemadruma Yoga | **T** | Jaimini Upadeśa Sūtras 1.2.119 text identifies equal malefics in 2nd/8th from lagna or pada; 1.2.120 adds lunar aspect emphasis. Engine checks AL only, plus a benefic cancellation requiring separate support. | Promote only after implementing textual reference options and documenting cancellation separately; distinct from lunar Kemadruma. |
| 24 | Jaimini Rajayoga (AK-AmK) | **L** | Jaimini chara-kārakas are textual; AK–AmK as a Raja Yoga is used in later interpretation and BPHS karaka relationship discussion, but exact rule including conjunction/aspect/exchange needs edition-specific proof. | Treat as Jaimini-school derived, label rules and rāśi-dṛṣṭi details; do not attribute directly to unsupported sūtra number. |
| 25 | Jaimini Rajayoga (AK-DK) | **L** | AK–DK pairing appears in broad Jaimini-school Raja Yoga combinatorics; exact universal named sūtra and methods not established. | Later interpretation only pending classical textual witness. |
| 26 | Jaimini Rajayoga (AmK-PK) | **L** | AmK–PK is part of modern all-pair karaka implementations, not independently demonstrated as a named Jaimini original sūtra. | Later interpretation only; do not cite Jaimini 1 generically. |
| 27 | Jayamangala Yoga | **U** | No Śālihotra Aśvaśāstra primary verse found for Mars-related horse-whorl pattern; this is not natal astrology. | Remove from natal verifier and route to veterinary/equine omen module if evidence is found. |
| 28 | Jivatma Yoga | **U** | Sun + Jupiter as Kāśyapa-Horā Jīvātmā Yoga not supported by identified original verse. | Keep excluded. |
| 29 | Kaal Sarp Yoga | **L** | Rāhu–Ketu hemispheric enclosure is a documented modern/popular pattern, not established in the cited Devala Horā or primary classical Nabhasa yoga sources; Sarpa Nabhasa is different. | Optional clearly labelled modern calculation; never imply classical Devala authority or automatic harmful outcome. |
| 30 | Kala Yoga | **U** | No distinct textual “Kalā/Kāla Yoga” defined exactly by Jupiter + Saturn in 10th verified. | Keep excluded; disambiguate from calendrical Yoga or other Kālā usage. |
| 31 | Kamala Yoga (Saunaka) | **M** | Kamala Nabhasa yoga is directly recorded in Bṛhat Jātaka 12.5, all planets in 4 kendras; database mixed benefic/malefic wording needs exact occupancy; attribution to Śaunaka unverified. | Map to existing Kamala rather than new independent Śaunaka yoga unless separate Saunaka verse found. |
| 32 | Kantaka Yoga (Nadi) | **M** | BNN circulating list calls Mars + Ketu thorn/mullu yoga; other versions use Mars + Rahu as Kantaka. These are conflicting modern list labels. | Keep precise school-dependent alias; verify before assigning Mars+Ketu to Kantaka universally. |
| 33 | Karma-Klesha Yoga | **U** | Saturn + Rahu is recognized in later teaching lists as different names, not independently sourced as Kāśyapa Karma-Kleśa. | Keep excluded under this name. |
| 34 | Karmadhipati Yoga | **U** | A 10th-lord kendra placement is a generic house-lord condition; no exact eponymous primary yogā verse was found. | Keep separate from house-lord interpretation; do not promote generic location to named yoga. |
| 35 | Lakshmi-Narayana Yoga | **L** | Mercury–Venus association commonly bears this later popular name; no identifiable BPHS verse for named yoga with kendra/trikona requirement. | Later-school yoga only if separate from classical Lakshmi Yoga. |
| 36 | Maheshwara Yoga | **M** | Jaimini 2.1.46–48 defines Maheśvara as a significator (often 8L from AK with exceptions), NOT an activated yoga. Engine handler already returns False. | Move to derived-karaka metadata, not YogaVerifier detected yogas. |
| 37 | Makuta Yoga | **B** | Exact formula documented in B. V. Raman, Three Hundred Important Combinations #56; original BPHS attribution not established. | Enable as Raman-documented school with exact rule and citation, subject to tests. |
| 38 | Narayana Yoga | **U** | No precise primary verse found defining 3 benefics (Mercury, Jupiter, Venus) all in kendra as a named Nārāyaṇa Yoga. | Keep excluded; do not confuse with Sarasvatī/Adhi or calendrical Nārāyaṇa references. |
| 39 | Paramparagat Vivah Yoga | **L** | The exact Moon-7th aspected by Jupiter formula appears in later astrology report templates, but not as a sourced Bhṛgu Yoga-vālī verse. | Modern-school label, no primary Bhaṛgu witness; do not guarantee arranged marriage outcomes. |
| 40 | Pitra-Dosha Yoga (Kashyapa) | **U** | Sun + Rahu pair exists as popular Pitṛ-doṣa shorthand; named Kāśyapa Hora verse unverified. | Keep disabled as Kāśyapa yoga, separate non-deterministic later-school tradition. |
| 41 | Pitra-Matra Yoga | **U** | Sun + Moon pair is basic conjunction geometry, not an independently sourced Kāśyapa yoga by that name. | Keep excluded. |
| 42 | Poornargala | **L** | Rangacharya explicitly describes graded Argala Rajayogas (from Krishna Miśra’s Phalaratnamālā) involving a qualifying Yogada, movable sign and Argala occupancy/obstruction. | Reattribute to later school and independently examine Phalaratnamālā edition before primary-level promotion. |
| 43 | Rashmi Yoga | **M** | BPHS chapter 73 contains Raśmiphala (planetary rays); this does not validate the database’s Sun–Moon conjunction/trine without nodes as a named Yoga. | Keep custom Sun/Moon formula excluded; separately support Rasmi Bala calculation if desired. |
| 44 | Sanjeevani Yoga | **L** | BNN teaching list names Jupiter + Venus as Sañjīvanī/Athi Kāma, but an authored BNN original page/verse remains unverified. | Modern BNN-list variant only pending independent primary. |
| 45 | Satkalatra Yoga | **B** | Raman, Three Hundred Important Combinations #239 explicitly defines 7L or Venus conjoined/aspected by Jupiter/Mercury; exact formula matches database. | Enable with Raman #239 citation, consider school-specific aspect definitions. |
| 46 | Shakra Yoga | **U** | No exact classical text identified for Venus 9th from Moon and Jupiter 4th from Venus; name Shakra/Indra can produce false search matches. | Keep excluded; do not conflate with Raman Indra Yoga #64 (5L–11L exchange + Moon 5th). |
| 47 | Sharada Yoga | **M** | BPHS 36.19–20 defines Śāradā via 10L 5th, Mercury kendra, strong own-sign Sun, Jupiter/Mercury trine from Moon, Mars 11th (interpretation variants). Database instead supplies a 4L–10L exchange under Śuka Nāḍī. Engine already implements classic _check_sarada separately. | Retain verified Śāradā handler, keep Śuka-labelled 4L/10L variant excluded or rename with evidence. |
| 48 | Shoola Yoga (Arishta) | **M** | The named classical Śūla is a Nabhasa/Saṅkhyā yoga for seven planets confined to three houses; the database malefics-in-6/8/12 rule is a different unsourced combination, not BPHS ch35 Śūla. | Keep unverified Arishta-specific rule disabled, distinct from Nabhasa Śūla. |
| 49 | Shrapit Yoga | **L** | Saturn + Rahu “Shrapit” appears in 2004 practitioner discussion; no ancient original text for name/formula established. Some BNN lists instead call Saturn + Rahu Kāla Bhairava. | Modern belief only with clear school/source, not classical BNN blanket attribution. |
| 50 | Sivaraja Yoga | **L** | BNN circulated list uses Jupiter + Sun = Śivarāja/Jīvātmā; 1-5-9 variation not evidenced there. | Later BNN-list only for pair; trines need separate source. |
| 51 | Sthira-Rashi Raja Yoga | **M** | Garga Horā compilation statement 39 records exact Saturn/Moon Virgo + Mars Capricorn + Rahu Aquarius + Jupiter Leo arrangement and favorable Raja Yoga effect, but does not name it Sthira-Rashi Raja Yoga. | Enable as Garga statement 39 configuration under neutral unique ID, not classical named Sthira-Rashi without corroboration. |
| 52 | Subhapada Yoga | **U** | Own/exalted lords of 1/4/9 is a plausible generic auspicious arrangement but an exact named classical Subhapada verse was not identified. | Keep excluded. |
| 53 | Subharya Yoga | **U** | No source recovered naming strong lagna lord plus benefic-supported 2nd as Subhārya Yoga; generic marital/wealth prediction is unsupported. | Keep excluded. |
| 54 | Suki Nadi Yoga | **U** | No identifiable Śuka Nāḍī page/verse for Venus lagna plus Saturn aspect and node axis. | Keep excluded. |
| 55 | Tejo Agni Yoga | **L** | A circulating BNN list uses Sun + Mars = Tejo Agni; database adds mutual-aspect option not established. | BNN-list-only conjunction; withhold broader aspects. |
| 56 | Trimurti Yoga | **M** | BPHS 36.35–36 names Hari, Hara and Brahma together as Trimūrti Yogas; this is NOT 2nd/9th/11th from lagna populated by benefics. | Exclude custom 2/9/11 rule; use the existing individually attested trio. |
| 57 | Tripadargala | **L** | Rangacharya defines a Yogada in fixed sign with two qualifying Argala occupancy positions, citing Krishna Miśra’s Phalaratnamālā; source is modern authored exposition pending edition check. | Later-school option with careful occupancy/obstruction algorithm. |
| 58 | Vajra Yoga (Saunaka) | **M** | Exact all-benefics 1/7, all-malefics 4/10 is Bṛhat Jātaka 12.5 Vajra (also BPHS nabhasa), not a newly verified Śaunaka formulation. | Merge alias with existing Vajra yoga unless Śaunaka source independently located. |
| 59 | Venus-Node Raja Yoga | **U** | Śuka Jātaka attribution for Venus Lagna plus Rahu/Ketu 6th/8th not independently verified. | Keep excluded. |
| 60 | Vidya Yoga | **U** | Conjunction of 2L/5L is a generic education-related relation; exact named verse in Phaladīpikā/BPHS not identified. | Keep distinct from other named Vidyā yogas; do not invent source citation. |
| 61 | Vishwa Yoga | **U** | Jupiter and Venus together in 10th has no verified original reference under the specific name Viśva Yoga. | Keep excluded. |

## Source register (evidence, not automatic authentication)

**RAMAN**

- https://studylib.net/doc/27411399/300-important-combinations-b.v.-raman

**BPHS**

- https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-36

**GARGA**

- https://www.lakshminarayanlenasia.com/articles/GargaHora.pdf

**BRIHATJATAKA**

- https://vedicpupil.in/library/books/brihat-jataka/chapter-12/verse-5

**JAIMINI**

- https://vedicreader.com/j/learn/yogas/kemadruma

**JAIRAJ**

- https://udaya.app/method/
- https://jaiminicommentary.wordpress.com/2010/01/30/sutra-1-1-13-1-1-14-1-1-15-1-1-16-1-1-17-1-1-18/

**RANG**

- https://saptarishisastrology.com/argala-application-2-by-iranganti-rangacharya/
- https://saptarishisshop.com/lessons-in-jaimini-astrology-4-by-iranganti-rangacharya/

**MAHES**

- https://www.astroneemo.net/articles/jaimini-sutras.html?showall=1

**SHARADA**

- https://vedicpupil.in/hi/library/books/brihat-parashara-hora-shastra/chapter-36/verse-19

**RASHMI**

- https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-73/verse-1

**SHOOLA**

- https://www.futuresamachar.com/en/nabhasa-yogas-1025
- https://chestofbooks.com/new-age/astrology/Brihat-Jataka/Chapter-XII-On-Nabhasa-Yogas.html

**KALSARP**

- https://www.amarujala.com/astrology/predictions/truth-of-kaal-sarp-yoga-in-kundli
- https://getskybond.com/learn/doshas/kaal-sarp-dosha/

**BNN**

- https://www.scribd.com/document/434171967/Bnn-Yoga-List
- https://books.google.com/books/about/Bhrigu_Nandi_Nadi.html?id=0pmtQwAACAAJ

**SHRAPIT**

- https://www.indiadivine.org/content/topic/1199758-shrapit-yoga/

**LAKSHMI**

- https://nidarshanavedh.com/blog/conjunctions/mercury-venus-conjunction/

**VIVAH**

- https://www.scribd.com/document/751488352/Adele-Vedic-Yogas

## Release policy recommendation

Use a source-backed state machine (`verified_primary_text`, `documented_later_author`, `documented_later_school`, `alias_or_conflict`, `unverified`) and separate a rule’s *textual provenance* from *code correctness*. Introduce rule-level fields for source title, edition, source language, chapter, verse/page, exact translated source passage or reviewer pointer, interpretive options, whether wording is a derived reconstruction, tests, and review status.

For the next software milestone, prioritize **Devendra, Makuta, Satkalatra** (exact published rules), **Jaimini Kemadruma** (specific primary sūtra, handler repair needed), and **Sthira-Rashi/Garga-39** (exact source geometry, rename needed). Follow with the **Argala grades** after documenting their authorial provenance, and consolidate **Kamala/Vajra** aliases instead of duplicate rules. The remaining entries should not be silently enabled or assigned fabricated verse references.

## Boundaries

- The search located material online; a true exhaustive manuscript census across institutional holdings, critical editions and every historical Nāḍī folio cannot be claimed.
- Where a source entry is a scanned/transcribed later edition, it does not prove that the named ṛṣi authored the text.
- An unidentified source is **unverified within this research**, not proven non-existent.
- The engine’s external imports and runtime dependencies were not provided; no runtime verification of `verify_chart()` is claimed.
- No user-uploaded original files were modified.
