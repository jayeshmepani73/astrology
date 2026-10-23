# Red-team — Batch E v2 (audit_E.md, audit_E_trees.md passes 4–5, audit_E/patches/batch_E.patch, tests)
Date: 2026-10-23 (IST). Revised files: mtime 22:45:05 IST. The audits, code and patches were not modified.

Fetched live from vedicpupil.in:
- BPHS 10.8–10.10, BPHS 6.33–6.41, PD 3.5
- Jatakabharana ch.16 (→ src/jb16.txt), Saravali ch.11 and ch.12 (→ src/sar11.txt, src/sar12.txt)

Also checked:
- Santhanam's BPHS OCR at /workspace/research/yoga_sources/bphs/…Santhanam_djvu.txt (~L6171ff)
- enjoylearningsanskrit.com BPHS 10.9
- PVR class notes at docs.astrosk.com/pvr/v1/class-98 and parasara.net
- trendingastro.com and the srivarahamihira Medium page (secondary, for edition lists)

## Executive judgment
Pass 5 fixed every open v1 finding:
- Pravrajya now carries BPHS 79 order labels.
- Maheshwara is now Unverified.
- Strength now uses the BPHS 27 shadbala minima.

Three new problems:
1. **BPHS 10.9:** "hemmed by benefics in adjacent signs" is a supported reading, but the code adds two quantifiers the verse does not state:
   - *every* benefic must be in a kendra or trikona;
   - *every* malefic must be hemmed, with the hemming benefics drawn from that same kendra/trikona set.

   These quantifiers are what make the yoga "provably impossible" with the nodes. With them the yoga can form only when every malefic sits in house 6 or 8. PVR's reading lets the hemming benefics sit anywhere, for example in the 9th and 11th.
2. **Krura shashtyamshas:** the BPHS Sanskrit (6.34–41) names the 60 deities but gives no nature. The coded list is Santhanam's translator markings, and it is transcribed faithfully. There is a real Sanskrit list in **Phaladeepika 3.5** (katapayādi), and it differs from Santhanam:
   - Santhanam adds 7, 36, 41, 51 and 55.
   - Santhanam omits 39.
   - Editions also disagree on deity order at positions 31–41.
3. **Moon bhangas:** each coded condition is found in JB 16 or Saravali 11/12. However:
   - The JB 16.2 "full Moon" is coded as "any shukla Moon". Saravali 11.3's "āpūryamāṇa" (waxing) supports this, but it differs from JB's text.
   - JB 16.12 is read as independent ORs. A conjunctive reading is possible.
   - Saravali 12.3 and 12.13 are general bhangas, not Moon bhangas.

## v1 → v2 status
| v1 ID | v1 finding | v2 status |
|---|---|---|
| E-1 PD 6.57 | Confirmed | Unchanged; still Confirmed |
| E-2 Vishti | Confirmed | Unchanged |
| E-3 Pravrajya labels | Goluka/Hamsa/Shakti/Vibhuka unsourced | **FIXED.** `order` uses the BPHS 79.2-3 list (tapasvi, kapali, raktavastra, ekadandi, yati, chakradhara, nirgranthika); it matches 79.2-3 as fetched in v1. The old names are kept as DB keys and labelled Interp. |
| E-4/E-5 Jaimini ayu, Amitayu/Muni | Confirmed | Unchanged |
| E-6 Daridra 42.5 ripu-bha | Asked for an option | **FIXED** (`daridra_42_5_ripu="enemy_sign"`) |
| E-7 Gulika 10th, E-8 Parajata | Confirmed | Unchanged |
| E-9 Maheshwara | Unverified | **FIXED.** The audit now marks it UNVERIFIED and does not call the code wrong |
| E-10 "strong" = dignity proxy | Operational note | **FIXED.** Default is now BPHS 27.32-33 shadbala minima (390/360/300/420/390/330/300 virupas); dignity is kept as an option |

## Table: new and revised items
| ID | Yoga | Audit verdict | Cited source | What source actually says (quote + URL) | Red-team classification | Invented assumptions | Recommended action |
|---|---|---|---|---|---|---|---|
| E2-1 | BPHS 10.9 arishta-bhanga ("between benefics") | Default ON; "hemmed = benefics in both adjacent signs (Interp.)"; nodes off, because with them the yoga is "provably impossible" | BPHS 10.9 | "सौम्यान्तरगतैः पापैः शुभैः केन्द्रत्रिकोणगैः । सद्यो नाशयतेऽरिष्टं तद्भावोत्थफलं न तत्" https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-10/verse-9 — vedicpupil: "malefics placed between benefics, and benefics in kendras and trikonas". enjoylearningsanskrit: "hemmed between benefics… benefics… in angular and trinal houses". PVR class notes: hemming = benefics on both sides, e.g. "Rahu in the 10th… Venus in the 9th and Jupiter in the 11th", with "additional benefics in kendras and trikonas". Parallel 10.8: "सौम्यमध्ये" (in the middle of benefics). | Adjacent-sign hemming: **Confirmed** (10.8 "madhye", PVR, enjoylearningsanskrit). Quantifiers: **Downgrade to Alternate**. "Antara" read as anywhere in the arc between benefics: **Unverified** (no edition found reading it that way). | ALL benefics must be in a kendra/trikona; ALL malefics must be hemmed; the hemmers must be the kendra/trikona benefics. None of the three is in the verse. The impossibility proof rests on them. | Add a PVR mode: each malefic is flanked by benefics anywhere, and at least one benefic is in a kendra/trikona. Optionally a per-house reading (the effect is limited to "that bhava": "तद्भावोत्थफलं"). Restate the impossibility claim as specific to this mode. |
| E2-2 | Krura shashtyamsha set (Jataka Tattva Moon+Rahu bhanga) | Set = Santhanam's (M) markings; the translator's classification is acknowledged | BPHS 6.34-41; Santhanam table | BPHS 6.41: "शुभषष्टयंशसंयुक्ता ग्रहाः शुभफलप्रदाः । क्रूरषष्ट्यंशसंयुक्ता नाशयन्ति खचारिणः" (no list of which are krura). Santhanam OCR (M): 1,2,7,8,9,10,11,12,15,16,30–36,40–44,48,[51],52,55,59, matching code `_KRURA_SHASHTYAMSHA_ODD`. **PD 3.5** (Sanskrit, katapayādi "यज्ञं रत्न जनं धनं नय पटं रूपं शुकं चिटि… नागं योग खगं बलं भग शिला धूलिर्नवं प्रस्वनम्…") https://vedicpupil.in/library/books/phaladipika/chapter-3/verse-5 → krura in odd signs: 1,2,8–12,15,16,30–35,39,40,42–44,48,52,59 (23 per vedicpupil; Ojha/Sastri as quoted on Medium also include 51; G.S. Kapoor's print has "18" for 16). | Transcription: **Confirmed**. Exclusive use of Santhanam: **Downgrade to Alternate**. PD 3.5 is the only Sanskrit krura list found. | Treating Santhanam's markings as the default "krura" set | Add `krura_shashtyamsha_source = "pd_3_5" \| "santhanam"`. Consider PD 3.5 as the default, since it is a textual list. Record the 51 disagreement. Note that JT's own basis is unknown. |
| E2-2b | Shashtyamsha deity order (editions) | — | BPHS 6.36-37 | vedicpupil: "गुलिको मृत्युकालश्च दावाग्निर्घोरसञ्ज्ञकः" (Mrityukala as one name) and 6.37 "विषदग्धकुलान्तश्च मुख्यो वंशक्षयः" (has Mukhya). Santhanam splits "Mrityu, Kaala" and has no Mukhya. Both total 60, but positions 31–41 shift by one. Name variants: Chandrasya/Chandramukhi, Dandabhrit/Dandayudha, Purnanishakara/Poornachandra, Kulanta/Kulanasa. trendingastro compares 8 BPHS editions and notes name variation. | **Confirmed**: the edition difference is real | — | The index-based set is not affected, but any deity-name lookup is. Document it. |
| E2-3 | Moon bhanga JB 16.2 / Sar 11.3 | Branch: shukla + aspected by all six grahas | JB 16.2; Sar 11.3 | JB: "पूर्णे कैरविणीपतिर्दिविचरैः सर्वैः प्रदृष्टः" (FULL Moon aspected by all). Sar 11.3: "सर्वैर्गगनभ्रमणैर्दृष्टश्चन्द्रो … आपूर्यमाणमूर्तिः" (waxing Moon aspected by all). https://vedicpupil.in/library/books/saravali/chapter-11 | **Confirmed** (Saravali reading). JB's "full" is stricter: **Downgrade to Alternate**. | Treating shukla as equal to JB's "pūrṇa" | Add a strict-full option. The other halves of JB 16.2 (Moon in a friend's division, bright; exalted waning Moon aspected by benefics and Venus) are uncoded; list them as gaps. |
| E2-4 | JB 16.3 / Sar 11.7 | Benefic in 6/7/8 from Moon, no malefic in 6/7/8 | JB 16.3; Sar 11.7 | JB: "शुभदाः शशांकात्पापैर्विनास्तेष्टमशत्रुसंस्थाः". Sar: "सप्ताष्टमषष्ठस्थाः शशिनः सौम्या… पापैरमिश्रचाराः" | **Confirmed** | "At least one" benefic suffices (Sar has the plural "saumyāḥ") | Note it. The JB 16.3b drekkana half is uncoded. |
| E2-5 | JB 16.9a / Sar 11.15 | Jupiter 10th, Mercury and Venus 12th, malefic 11th, all from the Moon | JB 16.9; Sar 11.15 | Sar: "शशिनोऽन्त्ये बुधसितयोराये क्रूरेषु वाक्पतौ गगने" | **Confirmed** | — | — |
| E2-6 | JB 16.9b / Sar 11.16 split | Separate branches (different house sets) | JB 16.9; Sar 11.16 | JB: "विलग्नपात्र्यंबुदृशांत्यलाभे शुभेक्षितेंदुश्च" (3/4/2/12/11 from the lagna lord), joined to 16.9a by "च". Sar: "लग्नेश्वरस्य चन्द्रः षट्त्रिदशायहिबुकेषु शुभदृष्टः" (6/3/10/11/4) | **Confirmed**. JB's "च" allows a conjunctive reading (16.9a AND 16.9b), but Saravali gives them as separate verses, so the split is defensible. | — | Optionally add a conjunctive JB mode |
| E2-7 | JB 16.12 nakshatra / vargottama | Each condition is an independent branch | JB 16.12 | "दास्रेग्निभे वा गुरुभे शशांके वर्गोत्तमे पूर्णकलाकलापे त्रिपुष्करे शीतकरे हि रिष्टं… लयं प्रयाति" | **Downgrade to Alternate**. The "वा" sits only between the nakshatras; vargottama, full and Tripushkara can be read as cumulative. | Disjunctive reading of the locative list | Add a conjunctive option, or mark it Interp. |
| E2-8 | JB 16.13 | Pushya pada 2/3 or Rohini pada 2, benefic aspect | JB 16.13 | "पादे द्वितीये यदि वा तृतीये पुष्यस्य… वा रोहिणीनां चरणे द्वितीये सौम्येक्षितः" | **Confirmed** | — | — |
| E2-9 | JB 16.14 | Moon in Cancer or Aries, in a kendra, benefic aspect | JB 16.14 | "कुलीरमेषगश्चंद्रः केंद्रस्थः शुभवीक्षितः" | **Confirmed** | — | — |
| E2-10 | Sar 12.3 (Rahu 3/6/11 aspected by benefics) | Under `arishta_moon_bhanga` | Sar 12.3 | "राहुस्त्रिषष्ठलाभे लग्नात् सौम्यैर्निरीक्षितः… नाशयति सर्वदुरितं" https://vedicpupil.in/library/books/saravali/chapter-12 | Condition **Confirmed**. Grouping it under Moon bhangas is a **mislabel**: Sar 11.1 says Moon bhangas come first, then "शेषाणाम्", the rest. | — | Move it to the general arishta options |
| E2-11 | Sar 12.13 (Jupiter and Venus in kendras) | Same | Sar 12.13 | "गुरुशुक्रौ च केन्द्रस्थौ… ग्रहानिष्टं हिनस्त्याशु चन्द्रानिष्टं तथैव च" | **Confirmed**. It covers both planetary and Moon arishta, so the label is acceptable. | — | — |
| E2-12 | Uncoded Moon bhangas | — | JB 16.4–16.8, 16.10, 16.11, 16.15; Sar 11.5, 11.9, 11.11, 11.13 | Verses exist (see src/jb16.txt, src/sar11.txt) | Gap, not an error | — | Record them as not implemented. The audit lists only 16.11/16.15 and parts of 16.12. |
| E2-13 | Hora Sara 5.49–51; SC 11.1/11.5/11.11; PD 27.2; PD 25.30; Garga 1.7; HS 24.50–54; JT pravrajya bhangas | New options | various | Not re-fetched by the red-team | **Unverified** | — | Spot-check next pass |
| E2-14 | Moon nature `moon_nature_mode="paksha"` (0 ≤ e < 180) | "final per moon_paksha/report.md" | BPHS 3 | Out of scope (separate research) | **Unverified** here | Boundary convention | Keep it pluggable |

## Notes
- The Saravali verse numbers above are vedicpupil page numbers, and each page pairs verses (11.3 contains 2 verses). The audit's "book numbers" differ by design and I did not re-map them.
- I fabricated no quotes. Every Sanskrit string comes from the cached pages in redteam/src/.

## Unverified resolved (2026-10-23 23:10 IST, using the typed e-texts in yoga_sources/)
- **E2-1:** BPHS 10.9 checked in par0110.itx L717: "saumyAntaragataiH pApaiH shubhaiH kendratrikoNagaiH". Identical to vedicpupil, so the finding stands.
- **E2-2:** PD 3.5 checked in phaladIpika.itx L243–246: "yaj~naM ratna janaM dhanaM naya paTaM rUpaM shukaM chiTinA nAgaM yoga khagaM balaM bhaga shilA dhUlirnavaM prasvanam | lAbhaM vishva divaM rama dhamaM … krUrAkhyAH". Same text as vedicpupil, so the PD-vs-Santhanam difference is confirmed against a second edition.
- **E2-13:** PD 27.2 and 25.30 not re-checked; still Unverified.
