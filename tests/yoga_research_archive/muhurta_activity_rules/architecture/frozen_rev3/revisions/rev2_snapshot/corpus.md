# Activity-specific Hindu muhurta: cited research corpus

Research date: 7 November 2026 (IST / Asia–Calcutta).

## 1. Status and limits — read first

**Second-pass update (2026-11-07 08:36 IST): 462 indexed records, all214 original IDs retained; 166 new evidence records + 82 split children, 21 retained split parents. 46 factors, 59 activities. Incomplete research, not a production whitelist.** Full changes: [CHANGELOG](CHANGELOG.md); exact status: [validation](validation.json).

**Substantial but incomplete research tranche, NOT an exhaustive corpus or a production-ready lossless the rule specificationure.** The first pass had59 activity files/214 records/36 factors; the updated counts above supersede those counts. Every requested activity has a file; a file is NOT a claim that its rules have been fully recovered. One record may contain several conditions and still has only one primary factor tag. The matrix therefore audits **primary-tag extraction**, not every word in the records, and is not an executable whitelist. Shared rules below are not automatically inherited into every cell.

Primary-work typed witnesses, scan-derived OCR and modern commentary are deliberately distinguished. Most Sanskrit typed witnesses lack an identified printed edition. Exact chapter/verse is supplied where present; unnumbered sections are identified by work/section/attributed authority and stable URL. **Missing edition/page/verse is an unresolved bibliographic gap, not silently supplied.** Selected Piyushadhara, Martanda and VrddhaVasistha passages are now visually collated; Ganapati/Jyotirnibandha and the remainder still require full collation. This tranche does not satisfy that part of the requested exhaustive edition-level verification.

Historical medical, obstetric and sex-prediction claims are recorded only as historical evidence: never delay treatment, surgery or medicines for these rules. Do not use muhurta to schedule avoidable premature delivery. No ritual changes fetal sex. Ritual honey preparations for infants are not feeding advice. Legal deadlines, engineering, water safety and agricultural evidence take precedence over historical timing prescriptions. Historical social categories are source scope, not endorsed discrimination.

### Evidence labels

- **VQ**: short quotation copied from an opened typed electronic witness; typography/whitespace may be normalized. This proves that witness's wording, not agreement with a printed archetype. Sanskrit and Marathi are identified separately.
- **TRANSCRIBED**: short excerpt read directly from a rendered scan, with printed/PDF page indicated. All25 original Raman OCR activity records now have direct scan checks; additional selected source pages checked. T marks visually checked source assertions, but a paraphrase remains Interp.
- **Interp.**: editorial reading/paraphrase, including every rules.json `interpretation` value. Not a direct quotation, and not a machine predicate.
- Record status **P** = checked typed primary-work witness, printed edition uncollated; **T** = explicitly identified visually checked scan excerpt only; **W** = attributed/secondary web witness; **O** = OCR-derived preliminary, not visually scan-verified. Drik is a modern typed source, not classical authority, despite P status in the first-stage export.
- Matrix **A** = at least one typed or scan record under this factor; **O** = only preliminary/attributed evidence under it; **U** = no independently indexed activity-specific record. A does not mean exhaustive, agreed or implementation-ready. A composite record under another factor can still mention this factor. Shared rules must be evaluated for scope, not treated as default permissions.

## 2. Proposed lossless the rule specificationure (Interp.; design, not historical quotation)

Store evidence before decisions. Separate (1) source witness/edition, (2) exact passage, (3) attributed authority, (4) proposed reading, (5) activity/stage/person/region applicability, (6) astronomical inputs, (7) logical predicate, (8) effect: require/prefer/forbid/neutral, (9) exception and precise target, (10) conflicts. Keep versioned assertions rather than one blended allowlist.

Minimum future atomic record: `rule_id, activity_id, stage, factor_tags[], source_work, witness_id, edition, chapter, verse, printed_page, pdf_page, url, quote_kind, quote_language, short_quote, interpretation, verification_level, predicate_ast, effect, subject, prerequisites, region_as_written, regional_mapping_status, calendar_convention, alternative_group, cancels_rule_ids[], conflict_ids[], uncertainty, reviewer`. The present JSON preserves source/reading but is **not yet atomized or type-complete**.

Use a nonbinary evaluation: **pass / fail / unknown / conflicting / not-applicable**. No source = unknown, never pass. Do not turn `prefer` into `require`. Do not combine competing authorities by union or intersection without an explicit user-selected school. `some authors` is a separate alternative group. An apavada cancels named defects only; it does not erase every other factor. Distinguish mandatory event-triggered rites from elective/postponed rites. Preserve both a quoting work and its quoted authority: Nirnayasindhu quoting Vasishtha is not direct verification of Vasishtha-samhita.

Astronomical calculations are a separate clean-room layer. Define location, timezone, sunrise/day boundary, sunrise model, ayanamsha, lunar-month convention (amanta/purnimanta), solar vs lunar month, 27/28-star mode, tithi numbering, endpoint inclusivity, fixed vs proportional ghati and interval splitting before coding. Compute actual factor-change boundaries; a printed calendar date is not an all-day approval. No ephemeris or licensed implementation was used here.

Do not conflate: Abhijit nakshatra / midday Abhijit; vara / planetary hora / rashi hora; natal chandrabala / travel chandra-vasa; dishashula / parigha / yogini / facing Venus; upanayana / samavartana; gold buying / wearing / manufacture; surgery / starting drugs / preparing drugs; well digging / water consecration; new-house / old-house / return-entry; civil / royal military travel; Dhanishtha-panchaka / arithmetic panchaka / five-arrow bāṇa.

## 3. Shared-rule register

All prose in this section is **Interp.** unless explicitly introduced as VQ. MC citations refer to [Muhurttacintamani, typed Wikisource witness](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः), printed edition unspecified. BS refers to the [GRETIL Brhatsamhita](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm), chapter numbering as that witness, not assumed identical to Kern.

### G01. Tithi classes, paksha, vara
MC1.4: nanda/bhadra/jaya/rikta/purna classes; corresponding auspicious weekday association Friday/Wednesday/Tuesday/Saturday/Thursday. The same verse ranks groups differently in bright/dark fortnight; the exact group subdivision requires commentary, not a single all-purpose list. Bhadra **tithi class** is not Vishti/Bhadra **karana**. Activity-specific rikta exclusions are not universal: surgery/debt repayment and hostile acts can prefer them. BS98 gives deity/activity-specific tithi uses. No universal auspicious tithi/paksha/weekday whitelist is justified.

MC1.20–22 distinguish combined tithi–weekday–star defects and activity-specific combinations: Tuesday Ashvini for house-entry, Saturday Rohini for travel, Thursday Pushya for marriage. MC1.31 assigns geographical scope to compound kuyogas; exact scope and readings require print/commentary verification. Generic weekday bans in modern compilations must not override these activity rules silently.

### G02. Nakshatra classes and activities
MC2.2–8: **dhruva** Rohini + three Uttaras; **chara** Swati/Punarvasu/Shravana/Dhanishtha/Shatabhisha; **ugra** three Purvas/Bharani/Magha; **mishra** Vishakha/Krittika; **kshipra** Hasta/Ashvini/Pushya/**Abhijit**; **mrdu** Mrigashira/Revati/Chitra/Anuradha; **tikshna** Mula/Jyeshtha/Ardra/Ashlesha. Corresponding weekday natures Sun/Mon/Tue/Wed/Thu/Fri/Sat are given there. Fixed work, motion, hostile work, mixed/fire, quick/trade/arts, friendly/ornamental and harsh work have different uses; no single good/bad-star boolean is lossless.

BS97.6–13 has analogous classes, but BS97.9 lists only Hasta/Ashvini/Pushya as kshipra. Abhijit inclusion is a witness difference (C01). MC2.9 additionally classifies upward/downward/transverse activities. Detailed application of that second classification is not yet extracted.

### G03. Tara-bala and chandra-bala
MC4.11–13: ninefold cycle from natal star, repeated three times: janma/sampat/vipat/kshema/pratyari/sadhaka/vadha/maitra/atimitra. The verse has round-specific exclusions, partial restrictions and remedies. Do not implement `reject 1,3,5,7 forever` as if that were the complete text. MC5.32 gives a Moon-strength tara exception for shaving/travel; MC5.45 explicitly favours janma factors for a scoped upanayana case. NS annaprashana quotes Vasishtha favouring janma-star in annaprashana/upanayana/coronation. Naming at its principal prescribed time has a distinct exemption in DS.

Raman III pp17–23 (OCR preliminary): count natal-to-election star inclusively, ninefold remainder; Moon6/8/12 from natal sign adverse, partial tara intervals/remedies and female-marriage birth-star exception. OCR contains `0` for `9` and `G` for `6`: never execute raw OCR. MC4.7–8 also qualify lunar strength by conjunction, aspect, dignity and fortnight; no universal chandra-bala truth table has been fully collated. MC5.9 distinguishes woman's Moon for marriage/pregnancy rites versus husband's for other rites. Which person's birth data applies is an explicit rule input.

### G04. Nitya yoga and other meanings of yoga
MC1.34–35 rejects vyatipata/vaidhriti and specifies partial periods: Vishkambha and Vajra first3 ghatis, Shula5, Ganda/Atiganda6, Vyaghata9, Parigha first half. Preserve units and offsets. These are not the same as Anandadi yogas (MC1.23–26), Raviyoga1.27, Sarvarthasiddhi1.28–29, compound weekday–tithi–star yogas, or planetary yogas. A `yoga` field needs a namespace.

MC1.41–42 explicitly preserves opinions about cancellation, good Moon, waiting a yama, journey-only condemnation and lagna purity. VQ MC1.42: “अयोगे सुयोगोऽपि चेत्”. This does not justify an unscoped global priority switch. Raman marriage scan confirms printed **Dhruva** in the rejected-yoga list; not an OCR-only issue. No correction to Vaidhriti is made.

### G05. Karana: activity-specific, not blanket fixed-karana rejection
BS99.3–5: Bava stable/movable/pushti; Balava dharmic works; Kaulava friendship/choice; Taitila household support; Gara agriculture/sowing/house-related work; Vanij trade/stable work. Vishti unsuitable for auspicious work but usable in hostile/poison/fire/enemy actions. **Fixed karanas also have positive scopes**: Shakuni medicine/root/mantra; Chatushpada cattle/ancestral; Naga stable/harsh; Kimstughna auspicious/ishti/pushti. VQ BS99.5: “auṣadhādi śakunau mūlāni mantrās tathā” (typed encoding retained). A blanket rejection of all fixed karanas loses classical rules.

### G06. Bhadra / Vishti halves, face/tail and locus
MC1.43 places Vishti in Shukla8/full Moon first half,4/11 second; Krishna3/10 second,7/14 first. MC1.44 distinguishes face/tail and day/night placement; its numeric face/tail schedule is NOT yet safely decoded. MC1.45 assigns loka by Moon-sign groups; **the sign-group cryptogram remains uncollated**, so no executable locus table is supplied. Do not infer face/tail exemption from karana name alone, nor import funeral use into marriage. Narada's general karana chapter supplies a stricter maxim, but the electronic dump is corrupt and not an edition-verified contradiction.

### G07. Lagna and lagna-shuddhi
MC2.44 is a broad commencement combination: lagna in upachaya, strength/benefic relationship,12/8 purity, Moon3/6/10/11. Its wording is not a substitute for each activity's lagna-shuddhi: annaprashana10 clear (5.18), karnavedha8 clear(5.25), marriage jamitra/Mars8/Venus6 and exceptions(6.67,86–91), house-entry4/8 clear(13.4), medicine12/7/8 clear(2.15), loans5/8/9 clear(2.27). Fixed, movable and dual preferences differ by act. Do not make `empty8` a universal predicate.

MC6.43 has three gandantas;6.44 kartari;6.46–48 natal8/12/navamsha issues;6.81–83 blind/deaf/crippled lagnas with alternative descriptions and cancellation. MC1.18–19 geographically limit empty-month/tithi/lagna and blind/deaf/crippled-lagna rules. Exact lagna-tyajya numeric windows in Raman II p14 remain OCR-only and are not yet executable.

### G08. Masa, ayana, ritu, adhika and kshaya
MC3.20 defines adhika lunar month by absence of solar ingress and kshaya by two ingresses. Do not infer month identity from a civil calendar month. MC5.26 names rites barred in dakshinayana, including deity/water consecration, marriage, initial fire establishment, house-entry, chaula, coronation and upanayana. MC2.61 prescribes uttarayana/Shukla for deity/water consecration, with own-deity star/tithi exceptions. NS quotes Vaikhanasa allowing named deities also in dakshinayana; it is a scoped exception, not wholesale repeal.

DS [adhikamasa section](https://www.transliteral.org/pages/z80422022058/view), Marathi typed edition unspecified: elective/postponed rites differ from immediate naimittika acts; delayed naimittika acts may require clean month; famine agrayana exception. MC1.46–47 lists affected rites rather than saying every activity is prohibited. No complete ritu table has been extracted. NS house-building explicitly distinguishes solar/lunar months and building type; copy the author's scope explanation, not a guessed modern kharmas policy.

### G09. Guru/Shukra asta, infancy and old age
MC1.46–47: specifically enumerated reservoir/garden/building start, consecration, vrata start/end, bride-entry, major gifts, agrayana/upakarma/Veda-vrata, delayed infant samskaras, diksha, upanayana, marriage, mundan, first deity/pilgrimage, sannyasa/agni acceptance, royal encounter/coronation, travel, samavartana, ear piercing and other named rites are subject to Guru/Shukra infancy/old age/asta and deficient/intercalary month restrictions. The exact compound list needs commentary; do not broaden it to every purchase.

MC5.27–28 gives alternative infancy/old-age margins and urgent concessions (10/7/3-day alternatives appear). The full planet/direction/margin mapping is NOT safely normalized here. MC5.26 also mentions Ketu rising and author variants. **Asta is not identical to retrogression, debility or planetary war**, which have separate clauses. No angular combustion model is derived or supplied. Raman simanta and annaprashana combustion exemptions are now scan-checked; Piyushadhara simanta commentary independently quotes the month-prescribed-rite exemption. MC13.2 old/emergency entry exemption is directly typed.

### G10. Kharmas, Holashtak, Pitru Paksha, Chaturmas
No source-verified universal four-period blackout applies to all59 activities in this tranche. MC1.40 gives Holika-preceding eight days for marriage and similar work **on Vipasha/Iravati/Shutudru banks and at Tripushkara**. VQ: “विपाशेरावतीतीरे”. Do not silently expand ancient named geography to all North India or all India. Exact modern geographical mapping remains U.

MC references to **pitrdina/parents' shraddha day** do not establish a fortnight-wide Pitru Paksha prohibition for every activity. Drik's vehicle page explicitly withholds dates in Pitru Paksha; preserve as that modern activity rule. Hari-sleep exclusions occur in particular samskara/consecration passages; Chaturmasya can also mean a ritual named in the asta list, not automatically the four-month blackout. Kharmas term/complete regional calendar not independently verified; NS building-start [section](https://www.transliteral.org/pages/z130731000349/view) quotes rejection of Sun in Sagittarius/Pisces/Gemini/Virgo for that building context, which is not proof of the same rule for all activities.

### G11. Panchaka is not one phenomenon
MC2.48 concerns funeral/death-context five stars when Moon Aquarius/Pisces, with construction/roofing/bed and other named restrictions in a compound list needing commentary. MC6.72–74 explicitly calls its arithmetic **bāṇa** South-famous and gives activity/time-dependent uses. Raman III pp19–22 arithmetic panchaka is now scan-checked (WINDOW-017), with source-specific activity avoidances; Krishna/month tithi indexing still needs clarification. These are distinct named algorithms with indexing issues; do not merge them into a single `is_panchaka` switch. Death-rite urgency/ashaucha conditions must not be reused for elective housewarming.

### G12. Dwi/tri-pushkara
MC2.50: Bhadra tithis2/7/12 + Sunday/Tuesday/Saturday + Vishakha/Uttara Phalguni/Purva Bhadrapada/Punarvasu/Krittika/Uttara Ashadha constitute tripushkara; Dhanishtha/Chitra/Mrigashira under the same weekday/tithi conditions give double. The verse describes repetition of death/loss/growth; this is not universally good. MC2.19 specifically permits tripushkara in ornament manufacture. Delayed symbolic funeral has a separate rejection in2.51. Exact boundary handling and alternatives remain uncollated.

### G13. Ganda-mula / gandanta
MC6.43 defines nakshatra junction end/start two ghatis, rashi junction half-ghati, fulla-end/nanda-start tithi one ghati. MC2.53 attributes different **abhukta-mula** extents to Narada,Vasishtha,Brhaspati;2.54 adds another opinion. These must not be collapsed into the6-star popular ganda-mula birth category. MC marriage explicitly accepts Mula/Magha under other conditions; a blanket ban loses source rules. Harmful historical infant-abandonment statements are not adopted as advice or application behaviour.

### G14. Eclipses and other celestial disturbances
MC1.32–33: pre-eclipse3-day restriction, surrounding-day conditions for eclipsed rise/set, and eclipse-star exclusion6/3/1 month for full/half/quarter obscuration. Preserve exact astronomy and scope; these are not the same as modern visibility-dependent sutak hours. MC6.108–110 marriage list additionally names eclipse/war/comet/afflicted/utpata stars and other doshas. MC1.32 includes utpata-specific days. Site-specific visibility, obscuration endpoint interpretation and separate sutak rules are U here.

### G15. Hora, choghadiya, Abhijit
MC1.55–56 gives planetary-hora computation and weekday/star-lord analogies; it retains directional shula/parigha. Full algorithm not normalized here. Distinguish planetary hora from varga hora in6.40–42.

[Drik choghadiya notes](https://www.drikpanchang.com/muhurat/choghadiya.html): divide sunrise-to-sunset and sunset-to-next-sunrise into8 each, not fixed90-minute intervals. Amrit/Shubh/Labh/Char broadly good, Rog/Kaal/Udveg broadly adverse, but government/Udveg, wealth-accumulation/Kaal, war/enemy-defeat/Rog are explicit activity exceptions. Vaar Vela/Kaal Vela/Kaal Ratri overlap is rejected even in an auspicious slot. Complete day/night arrays and observed VaarVela/KaalVela/KaalRatri indices are now serialized in WINDOW-004/005; Saturday carries two indices in two tables. No pan-Gujarati universal inheritance is claimed.

[Drik Abhijit notes](https://www.drikpanchang.com/muhurat/daily/abhijit-muhurat.html): eighth of15 equal daytime intervals around solar midday, duration variable. Not Wednesday and not marriage/upanayana per this modern page. MC6.54 independently prohibits Wednesday Abhijit muhurta; MC6.55's Abhijit **star** is different. Narada blog permits marriage in Abhijit (C07). The Drik prose example has an arithmetic inconsistency (C09), not a reason to change the astronomical formula silently.

### G16. Rahu-kala, yamaganda, gulika, durmuhurta
[Drik Rahu notes](https://www.drikpanchang.com/tutorials/panchang-utilities/rahu-kalam.html) describe daytime-only duration and several methods, most commonly yamardha=1/8 daylight, emphasizing South India. It disputes simple overlap priority while its choghadiya page recommends rejecting overlap (C08). Modern secondary weekday arrays are now recorded in WINDOW-001/002/003, explicitly1-based Sun→Sat; no new classical attribution is claimed. Do not mistake MC yamaghanta, kulika, kala-vela, half-yama calculations for identical modern time windows solely from similar names.

MC6.52–54 names15 day and15 night muhurtas and weekday prohibited ones: Sun Aryaman; Mon Brahma/Rakshasa; Tue Pitrya/Agneya; Wed Abhijit; Thu Apa/Rakshasa; Fri Brahma/Pitrya; Sat Isha/Sarpa. Need map each name to day/night sequence and proportional duration before generating clock windows; a hardcoded12:00 slot is not justified. MC1.37–39 and6.64–65 contain further weekday interval rules not decoded. NS debt repayment can use kulika; this is an activity exception to generic adverse language.

### G17. Varjyam / visha-ghati
MC6.49–51 encoded offsets are broken in the typed witness;6.51 specifies4-nadi base windows scaled by actual star duration divided60. Raman II p15 table is now scan-checked: printed Bharani4/Uttara1/Mula20 and other differences are preserved in WINDOW-016/P2-C09, not repaired. MC/Piyushadhara numeric offsets and proportional formula now scan-checked in WINDOW-008. Raman printed table separately checked in WINDOW-016; its unusual digits and conflicts are preserved, not repaired. Preserve star-start, elapsed fraction, duration, formula/witness and endpoints as separate data. A blanket whole-star exclusion is not equivalent.

### G18. Travel direction: dishashula, yogini, chandra-vasa
MC11.10 shula: E Jyeshtha/Mon/Sat; S Purva Bhadrapada/Thu; W Rohini/Sun/Fri; N Uttara Phalguni/Tue/Wed. MC11.37–38 have necessary-travel and all-direction star exceptions,11.54 time-of-day direction exceptions,11.80–81 same-day royal departure-entry exemption. Retain royal/civil distinction.

Unidentified [typed travel compilation vv27–34](https://www.transliteral.org/pages/z130617044118/view), W attribution only: yogini tithi1/9 E,2/10 N,3/11 SE,4/12 SW,5/13 S,6/14 W,7/15 NW,8/amavasya NE. Civil travel left/behind good; conquest travel may accept right. This is not direct Jyotirnibandha collation. A modern institutional Chandra-vasa direction table is now recorded in WINDOW-012 (not a primary-text validation), separate from natal chandra-bala. Travel chapter's vāma/prstha Moon clause is located atMC11.111 but not normalized into a chandra-vasa table.

### G19. Region and apavada must be first-class
Explicit ancient regions include Madhyadesha,Gauda,Malava,Huna,Vanga,Khasha,Kalinga,Gurjara,Kuru/Bahlika,Saurashtra/Shalva and river-bounded areas (MC1.18–19,31,40,49–53;4.5;6.63,69). Preserve **as written**, not guessed modern states. Gujarati is a language/modern practice profile, not synonymous with all ancient Gurjara or Saurashtra rules. Tamil/Andhra/Karnataka marriage-month differences in VIVAH-010 are now Raman scan-checked. A North/South/Gujarati fully validated profile remains U. Every regional/apavada item needs a target rule and subject; no universal precedence list is extracted.

## 4. Master activity × factor matrix

46 factors; A=typed/scan assertion, O=secondary/OCR only, U=no independently indexed assertion. Shared windows never auto-fill activities; evidence bundles and children are not independent authorities.

### Panel 1

|Activity|tithi|paksha|vara|nakshatra|tara_bala|chandra_bala|
|---|---|---|---|---|---|---|
|[sagai_vagdana](sagai_vagdana.md)|U|U|A|A|U|U|
|[vivah](vivah.md)|A|A|A|A|A|U|
|[simantonnayana](simantonnayana.md)|A|A|A|A|A|A|
|[pumsavana](pumsavana.md)|A|A|A|A|U|U|
|[garbhadhana](garbhadhana.md)|A|U|A|A|U|U|
|[jatakarma](jatakarma.md)|A|U|U|U|U|U|
|[chhathi_shashthi_puja](chhathi_shashthi_puja.md)|A|U|U|U|U|U|
|[namkarana](namkarana.md)|A|U|A|A|U|U|
|[nishkramana](nishkramana.md)|U|U|A|A|U|U|
|[annaprashana](annaprashana.md)|A|U|A|A|A|U|
|[mundan_chudakarana](mundan_chudakarana.md)|A|A|A|A|A|U|
|[karnavedha](karnavedha.md)|U|U|A|A|U|U|
|[vidyarambha](vidyarambha.md)|A|U|U|A|A|U|
|[upanayana](upanayana.md)|A|A|A|A|A|U|
|[keshanta](keshanta.md)|U|A|U|A|U|U|
|[samavartana](samavartana.md)|U|U|A|U|U|U|
|[griha_pravesh_new](griha_pravesh_new.md)|A|U|A|A|A|A|
|[griha_pravesh_old](griha_pravesh_old.md)|U|U|U|A|U|U|
|[griha_pravesh_after_travel](griha_pravesh_after_travel.md)|U|U|U|A|U|U|
|[bhoomi_pujan_shilanyas](bhoomi_pujan_shilanyas.md)|U|U|U|A|U|U|
|[vastu_shanti](vastu_shanti.md)|U|U|U|A|U|U|
|[property_purchase](property_purchase.md)|A|U|A|A|A|U|
|[vehicle_purchase](vehicle_purchase.md)|U|U|U|A|U|U|
|[gold_jewellery_purchase](gold_jewellery_purchase.md)|U|U|U|A|U|U|
|[business_shop_opening](business_shop_opening.md)|A|U|A|A|U|U|
|[new_job](new_job.md)|U|U|A|A|U|U|
|[contracts](contracts.md)|A|U|A|A|U|U|
|[travel](travel.md)|A|U|U|A|A|U|
|[surgery_medical](surgery_medical.md)|A|A|A|A|U|A|
|[starting_medicine](starting_medicine.md)|U|U|U|A|U|U|
|[sowing](sowing.md)|U|U|U|A|U|U|
|[harvest](harvest.md)|U|U|U|A|U|U|
|[well_digging](well_digging.md)|U|U|U|A|U|U|
|[idol_pratishtha](idol_pratishtha.md)|A|U|U|U|U|U|
|[yajna_havan](yajna_havan.md)|U|U|U|U|A|U|
|[diksha](diksha.md)|O|U|U|O|U|U|
|[loans](loans.md)|A|U|A|A|U|U|
|[legal_matters](legal_matters.md)|U|U|A|A|U|U|
|[cradling](cradling.md)|U|U|U|U|U|U|
|[upaveshana](upaveshana.md)|U|U|U|U|U|U|
|[tree_planting](tree_planting.md)|U|U|U|A|U|U|
|[ploughing](ploughing.md)|U|U|U|A|U|U|
|[grain_storage](grain_storage.md)|U|U|U|A|U|U|
|[new_grain_eating](new_grain_eating.md)|U|U|U|A|U|U|
|[new_clothes](new_clothes.md)|U|U|U|A|U|U|
|[jewellery_wearing](jewellery_wearing.md)|U|U|U|U|U|U|
|[jewellery_manufacture](jewellery_manufacture.md)|U|U|U|A|U|U|
|[cattle_trade](cattle_trade.md)|A|U|U|A|U|U|
|[debt_repayment](debt_repayment.md)|U|U|A|U|U|U|
|[shaving](shaving.md)|A|U|U|U|U|U|
|[medicine_preparation](medicine_preparation.md)|A|U|A|U|U|U|
|[bath_after_illness](bath_after_illness.md)|U|U|U|A|U|U|
|[bride_entry](bride_entry.md)|U|U|U|A|U|U|
|[dviragamana](dviragamana.md)|U|U|U|U|U|U|
|[royal_coronation](royal_coronation.md)|U|U|U|A|A|U|
|[vedarambha](vedarambha.md)|U|U|U|A|U|U|
|[upakarma](upakarma.md)|U|U|U|U|U|U|
|[boat_building](boat_building.md)|U|U|U|A|U|U|
|[coin_minting](coin_minting.md)|U|U|A|A|U|U|

### Panel 2

|Activity|yoga|karana|lagna|lagna_shuddhi|masa|ayana|
|---|---|---|---|---|---|---|
|[sagai_vagdana](sagai_vagdana.md)|U|U|U|U|U|U|
|[vivah](vivah.md)|A|U|U|A|A|A|
|[simantonnayana](simantonnayana.md)|U|U|U|A|A|U|
|[pumsavana](pumsavana.md)|U|U|A|A|A|U|
|[garbhadhana](garbhadhana.md)|U|U|U|A|U|U|
|[jatakarma](jatakarma.md)|U|U|U|U|A|U|
|[chhathi_shashthi_puja](chhathi_shashthi_puja.md)|U|U|U|U|U|U|
|[namkarana](namkarana.md)|U|U|A|A|A|U|
|[nishkramana](nishkramana.md)|U|U|U|U|A|U|
|[annaprashana](annaprashana.md)|U|U|A|A|A|U|
|[mundan_chudakarana](mundan_chudakarana.md)|U|U|U|A|A|A|
|[karnavedha](karnavedha.md)|U|U|U|A|A|U|
|[vidyarambha](vidyarambha.md)|U|U|A|U|A|U|
|[upanayana](upanayana.md)|U|U|U|A|A|A|
|[keshanta](keshanta.md)|U|U|U|U|A|A|
|[samavartana](samavartana.md)|U|U|U|U|U|U|
|[griha_pravesh_new](griha_pravesh_new.md)|U|U|A|A|A|U|
|[griha_pravesh_old](griha_pravesh_old.md)|U|U|U|U|A|U|
|[griha_pravesh_after_travel](griha_pravesh_after_travel.md)|U|U|U|U|U|U|
|[bhoomi_pujan_shilanyas](bhoomi_pujan_shilanyas.md)|U|U|U|A|A|U|
|[vastu_shanti](vastu_shanti.md)|U|U|U|A|U|U|
|[property_purchase](property_purchase.md)|U|U|A|A|U|U|
|[vehicle_purchase](vehicle_purchase.md)|U|U|A|U|U|U|
|[gold_jewellery_purchase](gold_jewellery_purchase.md)|U|U|U|A|U|U|
|[business_shop_opening](business_shop_opening.md)|U|U|U|A|U|U|
|[new_job](new_job.md)|U|U|U|U|U|U|
|[contracts](contracts.md)|U|A|U|A|U|U|
|[travel](travel.md)|U|U|U|A|U|U|
|[surgery_medical](surgery_medical.md)|U|U|U|A|U|U|
|[starting_medicine](starting_medicine.md)|U|U|U|U|U|U|
|[sowing](sowing.md)|U|A|U|U|U|U|
|[harvest](harvest.md)|U|U|A|U|U|U|
|[well_digging](well_digging.md)|U|U|U|A|U|U|
|[idol_pratishtha](idol_pratishtha.md)|U|U|A|U|A|A|
|[yajna_havan](yajna_havan.md)|U|U|U|U|U|A|
|[diksha](diksha.md)|U|U|U|U|A|U|
|[loans](loans.md)|U|U|A|U|U|U|
|[legal_matters](legal_matters.md)|U|U|A|A|U|U|
|[cradling](cradling.md)|U|U|U|U|A|U|
|[upaveshana](upaveshana.md)|U|U|U|U|A|U|
|[tree_planting](tree_planting.md)|U|U|U|U|U|U|
|[ploughing](ploughing.md)|U|U|A|U|U|U|
|[grain_storage](grain_storage.md)|U|U|U|U|U|U|
|[new_grain_eating](new_grain_eating.md)|U|U|U|U|U|U|
|[new_clothes](new_clothes.md)|U|U|U|U|U|U|
|[jewellery_wearing](jewellery_wearing.md)|U|U|U|U|U|U|
|[jewellery_manufacture](jewellery_manufacture.md)|U|U|U|U|U|U|
|[cattle_trade](cattle_trade.md)|U|U|U|U|U|U|
|[debt_repayment](debt_repayment.md)|U|U|U|U|U|U|
|[shaving](shaving.md)|U|U|U|U|U|U|
|[medicine_preparation](medicine_preparation.md)|U|U|A|A|U|U|
|[bath_after_illness](bath_after_illness.md)|U|U|U|U|U|U|
|[bride_entry](bride_entry.md)|U|U|U|U|A|U|
|[dviragamana](dviragamana.md)|U|U|U|U|A|U|
|[royal_coronation](royal_coronation.md)|U|U|U|U|U|A|
|[vedarambha](vedarambha.md)|U|U|U|U|U|U|
|[upakarma](upakarma.md)|U|U|U|U|O|U|
|[boat_building](boat_building.md)|U|U|U|U|U|U|
|[coin_minting](coin_minting.md)|U|U|U|U|U|U|

### Panel 3

|Activity|ritu|guru_shukra_asta|adhika_masa|kharmas|holashtak|pitru_paksha|
|---|---|---|---|---|---|---|
|[sagai_vagdana](sagai_vagdana.md)|U|U|U|U|U|U|
|[vivah](vivah.md)|U|U|U|U|U|U|
|[simantonnayana](simantonnayana.md)|U|A|U|U|U|U|
|[pumsavana](pumsavana.md)|U|U|U|U|U|U|
|[garbhadhana](garbhadhana.md)|U|U|U|U|U|U|
|[jatakarma](jatakarma.md)|U|U|U|U|U|U|
|[chhathi_shashthi_puja](chhathi_shashthi_puja.md)|U|U|U|U|U|U|
|[namkarana](namkarana.md)|U|U|U|U|U|U|
|[nishkramana](nishkramana.md)|U|U|U|U|U|U|
|[annaprashana](annaprashana.md)|U|A|U|U|U|U|
|[mundan_chudakarana](mundan_chudakarana.md)|U|U|U|U|U|U|
|[karnavedha](karnavedha.md)|U|U|U|U|U|U|
|[vidyarambha](vidyarambha.md)|U|U|U|U|U|U|
|[upanayana](upanayana.md)|A|U|U|U|U|U|
|[keshanta](keshanta.md)|U|U|U|U|U|U|
|[samavartana](samavartana.md)|U|U|U|U|U|U|
|[griha_pravesh_new](griha_pravesh_new.md)|U|A|U|U|U|U|
|[griha_pravesh_old](griha_pravesh_old.md)|U|A|U|U|U|U|
|[griha_pravesh_after_travel](griha_pravesh_after_travel.md)|U|U|U|U|U|U|
|[bhoomi_pujan_shilanyas](bhoomi_pujan_shilanyas.md)|U|U|U|U|U|U|
|[vastu_shanti](vastu_shanti.md)|U|U|U|U|U|U|
|[property_purchase](property_purchase.md)|U|U|U|U|U|U|
|[vehicle_purchase](vehicle_purchase.md)|U|U|U|U|U|A|
|[gold_jewellery_purchase](gold_jewellery_purchase.md)|U|U|U|U|U|U|
|[business_shop_opening](business_shop_opening.md)|U|U|U|U|U|U|
|[new_job](new_job.md)|U|U|U|U|U|U|
|[contracts](contracts.md)|U|U|U|U|U|U|
|[travel](travel.md)|U|U|U|U|U|U|
|[surgery_medical](surgery_medical.md)|U|U|U|U|U|U|
|[starting_medicine](starting_medicine.md)|U|U|U|U|U|U|
|[sowing](sowing.md)|U|U|U|U|U|U|
|[harvest](harvest.md)|U|U|U|U|U|U|
|[well_digging](well_digging.md)|U|U|U|U|U|U|
|[idol_pratishtha](idol_pratishtha.md)|U|U|U|U|U|U|
|[yajna_havan](yajna_havan.md)|U|U|U|U|U|U|
|[diksha](diksha.md)|U|U|U|U|U|U|
|[loans](loans.md)|U|U|U|U|U|U|
|[legal_matters](legal_matters.md)|U|U|U|U|U|U|
|[cradling](cradling.md)|U|U|U|U|U|U|
|[upaveshana](upaveshana.md)|U|U|U|U|U|U|
|[tree_planting](tree_planting.md)|U|U|U|U|U|U|
|[ploughing](ploughing.md)|U|U|U|U|U|U|
|[grain_storage](grain_storage.md)|U|U|U|U|U|U|
|[new_grain_eating](new_grain_eating.md)|U|U|U|U|U|U|
|[new_clothes](new_clothes.md)|U|U|U|U|U|U|
|[jewellery_wearing](jewellery_wearing.md)|U|U|U|U|U|U|
|[jewellery_manufacture](jewellery_manufacture.md)|U|U|U|U|U|U|
|[cattle_trade](cattle_trade.md)|U|U|U|U|U|U|
|[debt_repayment](debt_repayment.md)|U|U|U|U|U|U|
|[shaving](shaving.md)|U|U|U|U|U|U|
|[medicine_preparation](medicine_preparation.md)|U|U|U|U|U|U|
|[bath_after_illness](bath_after_illness.md)|U|U|U|U|U|U|
|[bride_entry](bride_entry.md)|U|U|U|U|U|U|
|[dviragamana](dviragamana.md)|U|U|U|U|U|U|
|[royal_coronation](royal_coronation.md)|U|U|U|U|U|U|
|[vedarambha](vedarambha.md)|U|U|U|U|U|U|
|[upakarma](upakarma.md)|U|U|U|U|U|U|
|[boat_building](boat_building.md)|U|U|U|U|U|U|
|[coin_minting](coin_minting.md)|U|U|U|U|U|U|

### Panel 4

|Activity|chaturmas|panchaka|bhadra|hora|choghadiya|abhijit|
|---|---|---|---|---|---|---|
|[sagai_vagdana](sagai_vagdana.md)|U|U|U|U|U|U|
|[vivah](vivah.md)|U|A|U|U|U|A|
|[simantonnayana](simantonnayana.md)|U|U|U|U|U|U|
|[pumsavana](pumsavana.md)|U|U|U|U|U|U|
|[garbhadhana](garbhadhana.md)|U|U|U|U|U|U|
|[jatakarma](jatakarma.md)|U|U|U|U|U|U|
|[chhathi_shashthi_puja](chhathi_shashthi_puja.md)|U|U|U|U|U|U|
|[namkarana](namkarana.md)|U|U|U|U|U|U|
|[nishkramana](nishkramana.md)|U|U|U|U|U|U|
|[annaprashana](annaprashana.md)|U|U|U|U|U|U|
|[mundan_chudakarana](mundan_chudakarana.md)|U|U|U|U|U|U|
|[karnavedha](karnavedha.md)|U|U|U|U|U|U|
|[vidyarambha](vidyarambha.md)|U|U|U|U|U|U|
|[upanayana](upanayana.md)|U|A|U|U|U|U|
|[keshanta](keshanta.md)|U|U|U|U|U|U|
|[samavartana](samavartana.md)|U|U|U|A|U|U|
|[griha_pravesh_new](griha_pravesh_new.md)|U|U|U|U|U|U|
|[griha_pravesh_old](griha_pravesh_old.md)|U|U|U|U|U|U|
|[griha_pravesh_after_travel](griha_pravesh_after_travel.md)|U|U|U|U|U|U|
|[bhoomi_pujan_shilanyas](bhoomi_pujan_shilanyas.md)|U|A|U|U|U|U|
|[vastu_shanti](vastu_shanti.md)|U|U|U|U|U|U|
|[property_purchase](property_purchase.md)|U|U|U|U|U|U|
|[vehicle_purchase](vehicle_purchase.md)|U|U|U|U|U|U|
|[gold_jewellery_purchase](gold_jewellery_purchase.md)|U|U|U|U|U|U|
|[business_shop_opening](business_shop_opening.md)|U|U|U|U|U|U|
|[new_job](new_job.md)|U|A|U|U|U|U|
|[contracts](contracts.md)|U|U|U|A|U|U|
|[travel](travel.md)|U|A|U|U|U|A|
|[surgery_medical](surgery_medical.md)|U|U|U|U|U|U|
|[starting_medicine](starting_medicine.md)|U|U|U|U|U|U|
|[sowing](sowing.md)|U|U|U|U|U|U|
|[harvest](harvest.md)|U|U|U|U|U|U|
|[well_digging](well_digging.md)|U|U|U|U|U|U|
|[idol_pratishtha](idol_pratishtha.md)|U|U|U|U|U|U|
|[yajna_havan](yajna_havan.md)|U|U|U|U|U|U|
|[diksha](diksha.md)|U|U|U|U|U|U|
|[loans](loans.md)|U|U|U|U|U|U|
|[legal_matters](legal_matters.md)|U|U|U|U|U|U|
|[cradling](cradling.md)|U|U|U|U|U|U|
|[upaveshana](upaveshana.md)|U|U|U|U|U|U|
|[tree_planting](tree_planting.md)|U|U|U|U|U|U|
|[ploughing](ploughing.md)|U|U|U|U|U|U|
|[grain_storage](grain_storage.md)|U|U|U|U|U|U|
|[new_grain_eating](new_grain_eating.md)|U|U|U|U|U|U|
|[new_clothes](new_clothes.md)|U|U|U|U|U|U|
|[jewellery_wearing](jewellery_wearing.md)|U|U|U|U|U|U|
|[jewellery_manufacture](jewellery_manufacture.md)|U|U|U|U|U|U|
|[cattle_trade](cattle_trade.md)|U|U|U|U|U|U|
|[debt_repayment](debt_repayment.md)|U|U|U|U|U|U|
|[shaving](shaving.md)|U|U|U|U|U|U|
|[medicine_preparation](medicine_preparation.md)|U|U|U|U|U|U|
|[bath_after_illness](bath_after_illness.md)|U|U|U|U|U|U|
|[bride_entry](bride_entry.md)|U|U|U|U|U|U|
|[dviragamana](dviragamana.md)|U|U|U|U|U|U|
|[royal_coronation](royal_coronation.md)|U|U|U|U|U|U|
|[vedarambha](vedarambha.md)|U|U|U|U|U|U|
|[upakarma](upakarma.md)|U|U|U|U|U|U|
|[boat_building](boat_building.md)|U|U|U|U|U|U|
|[coin_minting](coin_minting.md)|U|U|U|U|U|U|

### Panel 5

|Activity|rahu_kala|yamaganda|gulika|dur_muhurta|varjyam|dwi_tri_pushkara|
|---|---|---|---|---|---|---|
|[sagai_vagdana](sagai_vagdana.md)|U|U|U|U|U|U|
|[vivah](vivah.md)|U|U|U|U|A|U|
|[simantonnayana](simantonnayana.md)|U|U|U|U|U|U|
|[pumsavana](pumsavana.md)|U|U|U|U|U|U|
|[garbhadhana](garbhadhana.md)|U|U|U|U|U|U|
|[jatakarma](jatakarma.md)|U|U|U|U|U|U|
|[chhathi_shashthi_puja](chhathi_shashthi_puja.md)|U|U|U|U|U|U|
|[namkarana](namkarana.md)|U|U|U|U|U|U|
|[nishkramana](nishkramana.md)|U|U|U|U|U|U|
|[annaprashana](annaprashana.md)|U|U|U|U|U|U|
|[mundan_chudakarana](mundan_chudakarana.md)|U|U|U|U|U|U|
|[karnavedha](karnavedha.md)|U|U|U|U|U|U|
|[vidyarambha](vidyarambha.md)|U|U|U|U|U|U|
|[upanayana](upanayana.md)|U|U|U|U|U|U|
|[keshanta](keshanta.md)|U|U|U|U|U|U|
|[samavartana](samavartana.md)|U|U|U|U|U|U|
|[griha_pravesh_new](griha_pravesh_new.md)|U|U|U|U|U|U|
|[griha_pravesh_old](griha_pravesh_old.md)|U|U|U|U|U|U|
|[griha_pravesh_after_travel](griha_pravesh_after_travel.md)|U|U|U|U|U|U|
|[bhoomi_pujan_shilanyas](bhoomi_pujan_shilanyas.md)|U|U|U|U|U|U|
|[vastu_shanti](vastu_shanti.md)|U|U|U|U|U|U|
|[property_purchase](property_purchase.md)|U|U|U|U|U|U|
|[vehicle_purchase](vehicle_purchase.md)|A|U|U|U|U|U|
|[gold_jewellery_purchase](gold_jewellery_purchase.md)|U|U|U|U|U|U|
|[business_shop_opening](business_shop_opening.md)|U|U|U|U|U|U|
|[new_job](new_job.md)|U|U|U|U|U|U|
|[contracts](contracts.md)|U|U|U|U|U|U|
|[travel](travel.md)|U|U|U|U|U|U|
|[surgery_medical](surgery_medical.md)|U|U|U|U|U|U|
|[starting_medicine](starting_medicine.md)|U|U|U|U|U|U|
|[sowing](sowing.md)|U|U|U|U|U|U|
|[harvest](harvest.md)|U|U|U|U|U|U|
|[well_digging](well_digging.md)|U|U|U|U|U|U|
|[idol_pratishtha](idol_pratishtha.md)|U|U|U|U|U|U|
|[yajna_havan](yajna_havan.md)|U|U|U|U|U|U|
|[diksha](diksha.md)|U|U|U|U|U|U|
|[loans](loans.md)|U|U|U|U|U|U|
|[legal_matters](legal_matters.md)|U|U|U|U|U|U|
|[cradling](cradling.md)|U|U|U|U|U|U|
|[upaveshana](upaveshana.md)|U|U|U|U|U|U|
|[tree_planting](tree_planting.md)|U|U|U|U|U|U|
|[ploughing](ploughing.md)|U|U|U|U|U|U|
|[grain_storage](grain_storage.md)|U|U|U|U|U|U|
|[new_grain_eating](new_grain_eating.md)|U|U|U|U|U|U|
|[new_clothes](new_clothes.md)|U|U|U|U|U|U|
|[jewellery_wearing](jewellery_wearing.md)|U|U|U|U|U|U|
|[jewellery_manufacture](jewellery_manufacture.md)|U|U|U|U|U|U|
|[cattle_trade](cattle_trade.md)|U|U|U|U|U|U|
|[debt_repayment](debt_repayment.md)|U|U|O|U|U|U|
|[shaving](shaving.md)|U|U|U|U|U|U|
|[medicine_preparation](medicine_preparation.md)|U|U|U|U|U|U|
|[bath_after_illness](bath_after_illness.md)|U|U|U|U|U|U|
|[bride_entry](bride_entry.md)|U|U|U|U|U|U|
|[dviragamana](dviragamana.md)|U|U|U|U|U|U|
|[royal_coronation](royal_coronation.md)|U|U|U|U|U|U|
|[vedarambha](vedarambha.md)|U|U|U|U|U|U|
|[upakarma](upakarma.md)|U|U|U|U|U|U|
|[boat_building](boat_building.md)|U|U|U|U|U|U|
|[coin_minting](coin_minting.md)|U|U|U|U|U|U|

### Panel 6

|Activity|ganda_moola|eclipses|other_doshas|apavada|regional|chandra_vasa|
|---|---|---|---|---|---|---|
|[sagai_vagdana](sagai_vagdana.md)|U|U|U|U|U|U|
|[vivah](vivah.md)|U|U|A|A|A|U|
|[simantonnayana](simantonnayana.md)|U|U|A|A|A|U|
|[pumsavana](pumsavana.md)|U|U|U|U|U|U|
|[garbhadhana](garbhadhana.md)|U|A|U|U|U|U|
|[jatakarma](jatakarma.md)|U|U|U|A|U|U|
|[chhathi_shashthi_puja](chhathi_shashthi_puja.md)|U|U|U|A|U|U|
|[namkarana](namkarana.md)|U|U|U|A|U|U|
|[nishkramana](nishkramana.md)|U|U|U|U|U|U|
|[annaprashana](annaprashana.md)|U|U|A|U|U|U|
|[mundan_chudakarana](mundan_chudakarana.md)|U|U|U|A|A|U|
|[karnavedha](karnavedha.md)|U|U|U|U|U|U|
|[vidyarambha](vidyarambha.md)|U|U|U|U|U|U|
|[upanayana](upanayana.md)|U|U|U|A|U|U|
|[keshanta](keshanta.md)|U|U|U|A|U|U|
|[samavartana](samavartana.md)|U|U|U|A|U|U|
|[griha_pravesh_new](griha_pravesh_new.md)|U|U|U|A|U|U|
|[griha_pravesh_old](griha_pravesh_old.md)|U|U|U|U|U|U|
|[griha_pravesh_after_travel](griha_pravesh_after_travel.md)|U|U|U|A|U|U|
|[bhoomi_pujan_shilanyas](bhoomi_pujan_shilanyas.md)|U|U|A|A|U|U|
|[vastu_shanti](vastu_shanti.md)|U|U|U|A|U|U|
|[property_purchase](property_purchase.md)|U|U|U|U|U|U|
|[vehicle_purchase](vehicle_purchase.md)|U|U|U|U|U|U|
|[gold_jewellery_purchase](gold_jewellery_purchase.md)|U|U|A|U|U|U|
|[business_shop_opening](business_shop_opening.md)|U|U|A|A|U|U|
|[new_job](new_job.md)|U|U|U|U|U|U|
|[contracts](contracts.md)|U|U|O|U|U|U|
|[travel](travel.md)|U|U|A|A|A|O|
|[surgery_medical](surgery_medical.md)|U|U|A|U|U|U|
|[starting_medicine](starting_medicine.md)|U|U|U|U|U|U|
|[sowing](sowing.md)|U|U|A|U|U|U|
|[harvest](harvest.md)|U|U|U|U|U|U|
|[well_digging](well_digging.md)|U|U|U|A|U|U|
|[idol_pratishtha](idol_pratishtha.md)|U|U|U|A|U|U|
|[yajna_havan](yajna_havan.md)|U|U|A|A|U|U|
|[diksha](diksha.md)|U|U|U|U|U|U|
|[loans](loans.md)|U|U|A|U|U|U|
|[legal_matters](legal_matters.md)|U|U|U|A|U|U|
|[cradling](cradling.md)|U|U|U|U|U|U|
|[upaveshana](upaveshana.md)|U|U|U|U|U|U|
|[tree_planting](tree_planting.md)|U|U|U|U|U|U|
|[ploughing](ploughing.md)|U|U|U|U|U|U|
|[grain_storage](grain_storage.md)|U|U|U|U|U|U|
|[new_grain_eating](new_grain_eating.md)|U|U|U|U|U|U|
|[new_clothes](new_clothes.md)|U|U|U|A|U|U|
|[jewellery_wearing](jewellery_wearing.md)|U|U|U|A|U|U|
|[jewellery_manufacture](jewellery_manufacture.md)|U|U|U|U|U|U|
|[cattle_trade](cattle_trade.md)|U|U|A|U|U|U|
|[debt_repayment](debt_repayment.md)|U|U|U|U|U|U|
|[shaving](shaving.md)|U|U|U|A|U|U|
|[medicine_preparation](medicine_preparation.md)|U|U|U|U|U|U|
|[bath_after_illness](bath_after_illness.md)|U|U|U|U|U|U|
|[bride_entry](bride_entry.md)|U|U|U|U|U|U|
|[dviragamana](dviragamana.md)|U|U|A|U|U|U|
|[royal_coronation](royal_coronation.md)|U|U|U|U|U|U|
|[vedarambha](vedarambha.md)|U|U|U|U|U|U|
|[upakarma](upakarma.md)|U|U|U|U|U|U|
|[boat_building](boat_building.md)|U|U|U|U|U|U|
|[coin_minting](coin_minting.md)|U|U|U|U|U|U|

### Panel 7

|Activity|age|calendar_recording|deity|disha_shool|event_relative_day|procedure|
|---|---|---|---|---|---|---|
|[sagai_vagdana](sagai_vagdana.md)|U|U|U|U|U|U|
|[vivah](vivah.md)|U|U|U|U|U|U|
|[simantonnayana](simantonnayana.md)|U|U|U|U|U|U|
|[pumsavana](pumsavana.md)|U|U|U|U|U|U|
|[garbhadhana](garbhadhana.md)|U|U|U|U|U|U|
|[jatakarma](jatakarma.md)|U|U|U|U|U|A|
|[chhathi_shashthi_puja](chhathi_shashthi_puja.md)|U|U|A|U|A|A|
|[namkarana](namkarana.md)|U|U|U|U|A|A|
|[nishkramana](nishkramana.md)|U|U|U|U|U|U|
|[annaprashana](annaprashana.md)|U|U|U|U|U|U|
|[mundan_chudakarana](mundan_chudakarana.md)|A|U|U|U|U|U|
|[karnavedha](karnavedha.md)|U|U|U|U|U|U|
|[vidyarambha](vidyarambha.md)|U|U|U|U|U|U|
|[upanayana](upanayana.md)|A|U|U|U|U|U|
|[keshanta](keshanta.md)|A|U|U|U|U|U|
|[samavartana](samavartana.md)|U|U|U|U|U|U|
|[griha_pravesh_new](griha_pravesh_new.md)|U|U|U|U|U|U|
|[griha_pravesh_old](griha_pravesh_old.md)|U|U|U|U|U|U|
|[griha_pravesh_after_travel](griha_pravesh_after_travel.md)|U|U|U|U|U|U|
|[bhoomi_pujan_shilanyas](bhoomi_pujan_shilanyas.md)|U|U|U|U|U|U|
|[vastu_shanti](vastu_shanti.md)|U|U|U|U|U|A|
|[property_purchase](property_purchase.md)|U|U|U|U|U|U|
|[vehicle_purchase](vehicle_purchase.md)|U|U|U|U|U|U|
|[gold_jewellery_purchase](gold_jewellery_purchase.md)|U|U|U|U|U|U|
|[business_shop_opening](business_shop_opening.md)|U|U|U|U|U|U|
|[new_job](new_job.md)|U|U|U|U|U|U|
|[contracts](contracts.md)|U|A|U|U|U|A|
|[travel](travel.md)|U|U|U|A|U|U|
|[surgery_medical](surgery_medical.md)|U|U|U|U|U|U|
|[starting_medicine](starting_medicine.md)|U|U|U|U|U|U|
|[sowing](sowing.md)|U|U|U|U|U|U|
|[harvest](harvest.md)|U|U|U|U|U|U|
|[well_digging](well_digging.md)|U|U|U|U|U|U|
|[idol_pratishtha](idol_pratishtha.md)|U|U|U|U|U|U|
|[yajna_havan](yajna_havan.md)|U|U|U|U|U|U|
|[diksha](diksha.md)|U|U|U|U|U|U|
|[loans](loans.md)|U|U|U|U|U|U|
|[legal_matters](legal_matters.md)|U|U|U|U|U|U|
|[cradling](cradling.md)|U|U|U|U|U|U|
|[upaveshana](upaveshana.md)|U|U|U|U|U|U|
|[tree_planting](tree_planting.md)|U|U|U|U|U|U|
|[ploughing](ploughing.md)|U|U|U|U|U|U|
|[grain_storage](grain_storage.md)|U|U|U|U|U|U|
|[new_grain_eating](new_grain_eating.md)|U|U|U|U|U|U|
|[new_clothes](new_clothes.md)|U|U|U|U|U|U|
|[jewellery_wearing](jewellery_wearing.md)|U|U|U|U|U|U|
|[jewellery_manufacture](jewellery_manufacture.md)|U|U|U|U|U|U|
|[cattle_trade](cattle_trade.md)|U|U|U|U|U|U|
|[debt_repayment](debt_repayment.md)|U|U|U|U|U|U|
|[shaving](shaving.md)|U|U|U|U|U|U|
|[medicine_preparation](medicine_preparation.md)|U|U|U|U|U|U|
|[bath_after_illness](bath_after_illness.md)|U|U|U|U|U|U|
|[bride_entry](bride_entry.md)|U|U|U|U|U|U|
|[dviragamana](dviragamana.md)|U|U|U|U|U|U|
|[royal_coronation](royal_coronation.md)|U|U|U|U|U|U|
|[vedarambha](vedarambha.md)|U|U|U|U|U|U|
|[upakarma](upakarma.md)|U|U|U|U|U|U|
|[boat_building](boat_building.md)|U|U|U|U|U|U|
|[coin_minting](coin_minting.md)|U|U|U|U|U|U|

### Panel 8

|Activity|ritual_direction|ritual_location|sequence|time_of_day|
|---|---|---|---|---|
|[sagai_vagdana](sagai_vagdana.md)|U|U|U|U|
|[vivah](vivah.md)|U|A|U|U|
|[simantonnayana](simantonnayana.md)|U|A|U|U|
|[pumsavana](pumsavana.md)|U|U|U|U|
|[garbhadhana](garbhadhana.md)|U|U|A|A|
|[jatakarma](jatakarma.md)|U|U|A|U|
|[chhathi_shashthi_puja](chhathi_shashthi_puja.md)|U|A|U|A|
|[namkarana](namkarana.md)|U|U|U|U|
|[nishkramana](nishkramana.md)|U|U|U|U|
|[annaprashana](annaprashana.md)|U|U|U|U|
|[mundan_chudakarana](mundan_chudakarana.md)|U|A|U|U|
|[karnavedha](karnavedha.md)|U|U|U|A|
|[vidyarambha](vidyarambha.md)|U|U|U|U|
|[upanayana](upanayana.md)|U|A|U|A|
|[keshanta](keshanta.md)|U|A|U|U|
|[samavartana](samavartana.md)|U|U|U|U|
|[griha_pravesh_new](griha_pravesh_new.md)|U|A|U|U|
|[griha_pravesh_old](griha_pravesh_old.md)|U|U|U|U|
|[griha_pravesh_after_travel](griha_pravesh_after_travel.md)|U|U|U|U|
|[bhoomi_pujan_shilanyas](bhoomi_pujan_shilanyas.md)|U|A|U|U|
|[vastu_shanti](vastu_shanti.md)|U|U|U|U|
|[property_purchase](property_purchase.md)|U|U|U|U|
|[vehicle_purchase](vehicle_purchase.md)|U|U|U|U|
|[gold_jewellery_purchase](gold_jewellery_purchase.md)|U|U|U|U|
|[business_shop_opening](business_shop_opening.md)|U|U|U|U|
|[new_job](new_job.md)|U|U|U|U|
|[contracts](contracts.md)|U|U|U|U|
|[travel](travel.md)|A|U|U|U|
|[surgery_medical](surgery_medical.md)|U|U|U|U|
|[starting_medicine](starting_medicine.md)|U|U|U|U|
|[sowing](sowing.md)|U|U|U|U|
|[harvest](harvest.md)|U|U|U|U|
|[well_digging](well_digging.md)|U|U|U|U|
|[idol_pratishtha](idol_pratishtha.md)|U|U|U|U|
|[yajna_havan](yajna_havan.md)|U|U|U|A|
|[diksha](diksha.md)|U|U|U|U|
|[loans](loans.md)|U|U|U|U|
|[legal_matters](legal_matters.md)|U|U|U|U|
|[cradling](cradling.md)|U|U|U|U|
|[upaveshana](upaveshana.md)|U|U|U|U|
|[tree_planting](tree_planting.md)|U|U|U|U|
|[ploughing](ploughing.md)|U|U|U|U|
|[grain_storage](grain_storage.md)|U|U|U|U|
|[new_grain_eating](new_grain_eating.md)|U|U|A|U|
|[new_clothes](new_clothes.md)|U|U|U|U|
|[jewellery_wearing](jewellery_wearing.md)|U|U|U|U|
|[jewellery_manufacture](jewellery_manufacture.md)|U|U|U|U|
|[cattle_trade](cattle_trade.md)|U|U|U|U|
|[debt_repayment](debt_repayment.md)|U|U|U|U|
|[shaving](shaving.md)|U|U|U|U|
|[medicine_preparation](medicine_preparation.md)|U|U|U|U|
|[bath_after_illness](bath_after_illness.md)|U|U|U|U|
|[bride_entry](bride_entry.md)|U|U|U|U|
|[dviragamana](dviragamana.md)|U|U|U|U|
|[royal_coronation](royal_coronation.md)|U|U|U|U|
|[vedarambha](vedarambha.md)|U|U|U|U|
|[upakarma](upakarma.md)|U|U|U|U|
|[boat_building](boat_building.md)|U|U|U|U|
|[coin_minting](coin_minting.md)|U|U|U|U|

## 5. Activity inventory and coverage

|Activity|Total records|New incl.split|Scan checked|Typed|Preliminary|Indexed factors|
|---|---|---|---|---|---|---|
|[sagai_vagdana](sagai_vagdana.md)|2|0|0|2|0|2/46|
|[vivah](vivah.md)|36|21|15|20|1|16/46|
|[simantonnayana](simantonnayana.md)|30|19|14|16|0|13/46|
|[pumsavana](pumsavana.md)|26|16|15|11|0|7/46|
|[garbhadhana](garbhadhana.md)|7|2|0|7|0|7/46|
|[jatakarma](jatakarma.md)|8|4|0|8|0|5/46|
|[chhathi_shashthi_puja](chhathi_shashthi_puja.md)|12|12|0|12|0|7/46|
|[namkarana](namkarana.md)|15|9|3|12|0|9/46|
|[nishkramana](nishkramana.md)|5|1|0|5|0|3/46|
|[annaprashana](annaprashana.md)|23|14|7|16|0|9/46|
|[mundan_chudakarana](mundan_chudakarana.md)|20|11|1|19|0|12/46|
|[karnavedha](karnavedha.md)|10|5|1|9|0|5/46|
|[vidyarambha](vidyarambha.md)|6|1|1|5|0|5/46|
|[upanayana](upanayana.md)|27|19|6|21|0|14/46|
|[keshanta](keshanta.md)|9|7|0|9|0|7/46|
|[samavartana](samavartana.md)|3|0|0|3|0|3/46|
|[griha_pravesh_new](griha_pravesh_new.md)|17|9|9|8|0|11/46|
|[griha_pravesh_old](griha_pravesh_old.md)|3|0|0|3|0|3/46|
|[griha_pravesh_after_travel](griha_pravesh_after_travel.md)|2|0|0|2|0|2/46|
|[bhoomi_pujan_shilanyas](bhoomi_pujan_shilanyas.md)|9|3|2|7|0|7/46|
|[vastu_shanti](vastu_shanti.md)|4|1|0|4|0|4/46|
|[property_purchase](property_purchase.md)|14|9|13|0|1|6/46|
|[vehicle_purchase](vehicle_purchase.md)|4|0|0|4|0|4/46|
|[gold_jewellery_purchase](gold_jewellery_purchase.md)|4|2|3|1|0|3/46|
|[business_shop_opening](business_shop_opening.md)|10|8|9|1|0|6/46|
|[new_job](new_job.md)|3|1|1|2|0|3/46|
|[contracts](contracts.md)|21|20|13|7|1|9/46|
|[travel](travel.md)|24|16|4|18|2|12/46|
|[surgery_medical](surgery_medical.md)|14|11|13|0|1|7/46|
|[starting_medicine](starting_medicine.md)|3|0|0|2|1|1/46|
|[sowing](sowing.md)|4|0|0|4|0|3/46|
|[harvest](harvest.md)|3|0|0|3|0|2/46|
|[well_digging](well_digging.md)|4|0|0|4|0|3/46|
|[idol_pratishtha](idol_pratishtha.md)|6|0|0|6|0|5/46|
|[yajna_havan](yajna_havan.md)|6|2|1|5|0|5/46|
|[diksha](diksha.md)|4|0|1|0|3|3/46|
|[loans](loans.md)|11|7|9|2|0|5/46|
|[legal_matters](legal_matters.md)|9|7|9|0|0|5/46|
|[cradling](cradling.md)|1|0|0|1|0|1/46|
|[upaveshana](upaveshana.md)|1|0|0|1|0|1/46|
|[tree_planting](tree_planting.md)|2|0|0|2|0|1/46|
|[ploughing](ploughing.md)|2|0|0|2|0|2/46|
|[grain_storage](grain_storage.md)|2|0|0|2|0|1/46|
|[new_grain_eating](new_grain_eating.md)|2|1|0|2|0|2/46|
|[new_clothes](new_clothes.md)|2|0|0|2|0|2/46|
|[jewellery_wearing](jewellery_wearing.md)|1|0|0|1|0|1/46|
|[jewellery_manufacture](jewellery_manufacture.md)|1|0|0|1|0|1/46|
|[cattle_trade](cattle_trade.md)|3|2|2|1|0|3/46|
|[debt_repayment](debt_repayment.md)|3|1|1|1|1|2/46|
|[shaving](shaving.md)|2|0|0|2|0|2/46|
|[medicine_preparation](medicine_preparation.md)|7|5|6|0|1|4/46|
|[bath_after_illness](bath_after_illness.md)|1|0|0|1|0|1/46|
|[bride_entry](bride_entry.md)|2|0|0|2|0|2/46|
|[dviragamana](dviragamana.md)|2|0|0|2|0|2/46|
|[royal_coronation](royal_coronation.md)|4|2|2|2|0|3/46|
|[vedarambha](vedarambha.md)|1|0|0|1|0|1/46|
|[upakarma](upakarma.md)|1|0|0|0|1|1/46|
|[boat_building](boat_building.md)|2|0|0|2|0|1/46|
|[coin_minting](coin_minting.md)|2|0|0|2|0|2/46|

Detailed missing factors: coverage_rev2.tsv.

## 6. Conflicts and variants register — do not resolve

Quoted spans are intentionally short. VQ is the wording of the named electronic witness, not a claim of print collation. “Variant” can mean explicit alternative, scoped exception, textual difference or translation discrepancy, not necessarily a contradiction in the underlying tradition. OCR-only pairs are labelled preliminary and are NOT counted as verbatim scan verification.

### C01. Abhijit inclusion in kshipra stars (textual difference)
- VQ [MC2.6](https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः): “हस्ताश्विपुष्याभिजितः”.
- VQ [BS97.9](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm): “hasta^aśvina^puṣyāḥ”.
- Interp.: the first includes Abhijit; the second lists3. Preserve27/28-star convention and edition apparatus; no union default.

### C02. Simanta month and weekdays (source differences)
- VQ MC5.8: “सीमन्तोऽष्टमषष्ठमासि”; “जीवार्कारदिने”.
- Interp. Raman VII pp57–58, OCR only:5/7 months, Mon/Wed/Thu/Fri, unlike MC6/8 and Sun/Tue/Thu. **No verified verbatim Raman quote yet.**
- DS typed Marathi simanta section gives4/8/6/5/9-month options and postbirth fallback; a separate alternative family, not forced reconciliation. [DS witness](https://www.transliteral.org/pages/z80512015839/view).

### C03. Samavartana weekday (direct alternative)
- VQ MC5.60: “व्रतोक्तदिवसादौ हि समावर्तनमिष्यते”. MC5.40 listsSun/Wed/Thu/Fri/Mon.
- VQ [NS III, Samavartana, Sureshvara](https://www.transliteral.org/pages/z130726003514/view): “भौमभानुजयोर्वारेनक्षत्रेचव्रतोदिते”.
- Interp.: NS's quoted authority saysTue/Sat; MC imports upanayana day. Preserve both and the quotation chain.

### C04. Annaprashana janma-star (explicit some-authors vs quoted Vasishtha)
- VQ MC5.18: “मैत्राम्बुपानिलजनुर्भमसच्च केचित्”.
- VQ [NS III, Annaprashana, Vasishtha](https://www.transliteral.org/pages/z130710001733/view): “राजाभिषेकेखलुजन्मधिष्ण्यं शुभं”.
- Interp.: MC reports **some** reject birth-star; quoted Vasishtha permits for first food/upanayana/coronation. Do not turn MC's `kecit` into consensus.

### C05. Annaprashana Krishna last3 vs last5 (same-page translation discrepancy)
- VQ Sanskrit, [NS III annaprashana](https://www.transliteral.org/pages/z130710001733/view): “कृष्णेचांत्यत्रिकंविना”.
- VQ Marathi same section: “कृष्ण पक्षांतील शेवटचे पांच दिवस टाकून”.
- Interp.:3 vs5; Sanskrit context follows Monday-praise. Exact scope of exclusion requires syntax/commentary; preserve language layers, do not silently choose.

### C06. Recovery bath Krishna vs Shukla (same-page translation discrepancy)
- VQ Sanskrit, [NS III medicine/recovery-bath, Shripati](https://www.transliteral.org/pages/z130731000107/view): “स्याद्बहुलेचपक्षे”.
- VQ Marathi: “व शुक्लपक्ष अशा कालीं”.
- Interp.: bahula=dark fortnight versus translation bright fortnight. The typed translation has whitespace normalization in the quotation. No correction silently made.

### C07. Abhijit for marriage (modern vs attributed witness)
- VQ [Drik Abhijit notes](https://www.drikpanchang.com/muhurat/daily/abhijit-muhurat.html): “not suitable for Manglik activities like marriage and Upanayana ceremonies”.
- VQ [Narada blog27.144](https://ptvaishnavi.blogspot.com/2022/02/Narad-samhita-adhyay-27.html): “गोधूलिकं तदुभयं विवाहे पुत्रपौत्रदम्”.
- Interp.: the preceding half-verse names Abhijit; attributed Narada permits it. **Narada edition/numbering unresolved** (blog27 vs1906 contents29); this is W-level, not a verified Narada print disagreement.

### C08. Rahu-kala overlap priority (two modern pages)
- VQ [Drik choghadiya](https://www.drikpanchang.com/muhurat/choghadiya.html): “better to abandon that auspicious Choghadiya Muhurta which overlaps with Rahu Kala”.
- VQ [Drik Rahu notes](https://www.drikpanchang.com/tutorials/panchang-utilities/rahu-kalam.html): “the results of benefic Yogas will prevail”.
- Interp.: second page calls overlap debatable and attributes benefic precedence to MC. Keep both recommendations; MC1.42 itself needs scope interpretation. No universal override chosen.

### C09. Abhijit example arithmetic (internal modern error)
- VQ [Drik same page](https://www.drikpanchang.com/muhurat/daily/abhijit-muhurat.html): “24 minutes before midday”; separately “11:40 a.m. to 12:20 p.m.”.
- Interp.: under stated06:00–18:00 sunrise/sunset,15-way division gives48 minutes,11:36–12:24, not40 minutes. Store discrepancy as an editorial arithmetic check, not a historical rule variant.

### C10. Magha for mantra initiation (scan-verified internal tension)
- TRANSCRIBED [Kalaprakasika X printed61/PDF91](https://archive.org/details/Kalaprakashika): “Magha tends to intellectual growth”.
- TRANSCRIBED same page: “No Manthra should be commenced during the months of Ashada, Badhrapadha, Margasira and Magha”.
- Interp.: same printed translation both praises and excludes Magha. No repair proposed. Visual evidence: `sources/verified_scan_pages/KP_print61_pdf91.png`.

### C11. Tuesday land purchase (both source sides now scan-verified)
- TRANSCRIBED Kalaprakasika XXI printed112/PDF142: “Monday, Tuesday, Wednesday and Saturday are good.” [scan](https://archive.org/details/Kalaprakashika).
- TRANSCRIBED Raman XII printed137/PDF130: “Tuesday should be rejected.” Interp. Mon/Wed/Thu/Sat; some ancients permitTue but author rejects it. Local visual evidence for first side: `sources/verified_scan_pages/KP_print112_pdf142.png`.

### C12. Chaitra deity installation (explicit conflict inside a quoting work)
- VQ [NS III Murtipratishtha, Matsya](https://www.transliteral.org/pages/z130727004730/view): “चैत्रेवाफाल्गुनेवापि”.
- VQ same page, Narada: “नारदस्तुचैत्रंनिषेधति”.
- Interp.: the compiler explicitly calls this optionality. Preserve Matsya approval/Narada rejection as quoted by NS; neither original independently checked. Magha also receives a Vishnu-specific exclusion there.

### C13. Uttarayana general rule / deity-specific dakshinayana exception
- VQ MC2.61: “सौम्यायने”.
- VQ [NS Murtipratishtha, Vaikhanasa via Madhaviya](https://www.transliteral.org/pages/z130727004730/view): “स्थाप्यावैदक्षिणायने”.
- Interp.: latter applies named deities (Matrka,Bhairava,Varaha,Narasimha,Trivikrama,Mahishasuramardini). Classified **scoped exception**, not disagreement for every deity.

### C14. Reservoir consecration: seasonal rule / water-triggered condition
- VQ MC2.61: “सौम्यायने”; “पक्षे सिते”.
- VQ [NS Kshudrakala, Bhavishya via Hemadri](https://www.transliteral.org/pages/z130727004009/view): “नकालनियमस्तत्रसलिलंतत्रकारणम्‍”.
- Interp.: water-filled reservoir and especiallyKartika/no fixed time versus seasonal election. Same NS section also quotes Dipika seasonal limits. Keep all and their conditions.

### C15. Abhukta-mula extents (MC's mediated quotations)
- VQ MC2.53, Narada attribution: “घटिकाचतुष्टयं”.
- VQ same verse, Vasishtha: “एकद्विघटीमितं”; Brhaspati: “एकघटीप्रमाणकम्”.
- Interp.:4 vs1/2 vs1-ghati descriptions; exact split at Jyeshtha/Mula junction must be commentator-collated. Direct Narada/Vasishtha/Brhaspati editions not checked.

### C16. Godhuli blanket freedom / immediately following restrictions
- VQ MC6.100: “गोधूलिः सा मुनिभिरुदिता सर्वकार्येषु शस्ता”.
- VQ MC6.102: “अस्तं याते गुरुदिवसे”; “लग्नान्मृत्यौ रिपुभवने लग्ने चेन्दौ”.
- Interp.: retain the subsequent weekday/Moon/Mars qualifications. This is intra-work qualification, not a license to skip all chart checks.

### C17. New-house / old-emergency entry combustion (scope, not universal contradiction)
- MC1.46–47 lists entry among restricted activities.
- VQ MC13.2: “जीर्णे गृहेऽग्न्यादिभयान्नवेऽपि”; “नावश्यमस्तादिविचारणाऽत्र”.
- Interp.: explicit scoped exemption for old/emergency entry. A modern new-entry calendar does not invalidate it; separate activity types.

### C18. Additional preliminary discrepancies requiring scan checks
First-pass preliminary list retained below. Second-pass overrides: medicine dual/common and marriage Dhruva are now printed-scan confirmed (P2-C03/04); typhoid comparison remains unverified. Other entries retain their stated scope.
1. Raman XV p168 medicine preparation first permits movable/dual then rejects `common` signs; Kalaprakasika XXXI p163 says movable best/dual neutral/fixed reject.
2. Raman XV p164 typhoid saysSun4/9/14 **not** Ardra/Bharani/Vishakha; Kalaprakasika XXXI pp160–161 gives those stars affirmatively. Check negatives, disease labels, edition and scan.
3. Raman marriage p102 rejected-yoga **Dhruva** could be OCR or printed text; do not normalize it without a scan.
4. Pumsavana pregnancy-month and simanta-month families differ across MC/DS/NS/Raman; some are conditioned on prior pregnancy or alternate/terminal performance and must not be flattened.
5. Mundan age: MC5.29 odd years from3; DS chaula1/2/3/5 or family custom/with upanayana. Conditions need full commentary.

### C19. Rejected would-be conflict (audit correction)
MC2.20 weekday cryptogram `वीन्दुसौरे` was initially liable to be read as excludingTuesday. It is left U; **no MC-vs-NS Tuesday coin-minting conflict is claimed**. NS excludesSat/Mon. The generator was corrected before delivery. Likewise sowingMC2.29's `एतेषु` must not be turned into an unsupported subtractive star list, and the similar-looking fever verseMC2.45 must not be imported into loan verse2.27.

## 7. Sources, witnesses, editions and local provenance

### S01. Muhurta Chintamani / मुहूर्त्तचिन्तामणि, Rama Daivajna
- Used typed witness: https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः .13 prakaranas; section/verse cited in activity files and register. Page says source `muhurta chintamani.txt`; printed edition unspecified. Visible encoding damage in several passages, particularly6.49–51. **Not verified as the Piyushadhara text.**
- Located Piyushadhara-associated Kedar Datt Joshi archive item: https://archive.org/details/muhurta-chintamani-kedar-datt-joshi ; metadata saved as `sources/mc_piyushadhara_meta.json`. Title/year/publisher and commentary boundaries not visually verified. No false claim of commentary extraction.
- Reused scan available: `/workspace/research/yoga_sources/muhurta_chintamani/MC_Mahidhara.pdf` and associated OCR. Not collated in this tranche; Mahidhara and Piyushadhara are not assumed identical.

### S02. Brhatsamhita / बृहत्संहिता, Varahamihira
- Used GRETIL Sanskrit: https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm . Local text: `/workspace/research/yoga_sources/brihat_samhita/GRETIL_sa_varAhamihira-bRhatsaMhitA.txt`.
- Header basis: A.V.Tripathi, Sarasvati Bhavan Granthamala; apparatus includes Kern/Utpala variants. Yano/Sugita digitization v4.3,8May1998; TEI conversion31July2020. Print year not independently verified. Chapters97/98/99/103 used/located. Parallel Kern numbering in apparatus is not an extra independent verse.
- GRETIL TEI declares CC BY-NC-SA4.0. This research uses brief attributed quotations and paraphrases; **do not copy the electronic text into an MIT repository or assume this entire corpus is MIT-licensed**.

### S03. B.V.Raman, Muhurtha or Electional Astrology
- https://archive.org/details/in.ernet.dli.2015.128092 ; archive metadata date1948; OCR front saysFIRST EDITION1948. Publisher not visually verified; do not infer from damaged OCR.
- Local `sources/raman.pdf`, `raman_edition_ia_ocr.txt`, `raman_meta.json`. Printed chapter/page references supplied. All Raman evidence remains OCR-only, no VQ/TRANSCRIBED claims.
- PDF203 pages. OCR jumps printed61→64 and137→140; whether scan leaves are absent or OCR omitted them remains unverified. Do not cite absent transitions as continuous proof.

### S04. Kalaprakasika / कालप्रकाशिका, N.P.Subramonia Iyer translation
- https://archive.org/details/Kalaprakashika ; local `kalaprakashika.pdf`, `kalaprakashika_ocr.txt`, `kalaprakashika_pdf_text.txt`, `kalaprakashika_meta.json`.
- Title names translator. Introduction datedJanuary1917 in OCR; exact reprint publisher/year not visually verified. Archive uploader metadata creator/date (including1800) is **not reliable edition evidence**. Alternative1917 item located: https://archive.org/details/in.ernet.dli.2015.45999 ; not separately downloaded/collated.
- Scan280PDF pages. Printed61=PDF91 and112=PDF142 directly inspected and rendered locally. Only those short quotations count TRANSCRIBED. The Sanskrit archetype/verse mapping is not verified; English chapter+printed page used honestly.

### S05. Nirnayasindhu / निर्णयसिन्धु, quoting-work typed Sanskrit+Marathi witness
- Used TransLiteral sections linked in activity files, chiefly III purvardha; `sources/sections_manifest.json`, rawHTML and extracted `_body.txt` preserve the witness. Example index https://www.transliteral.org/pages/z130624051105/view . Printed editor/year/page unknown. Named internal authorities are **mediated quotations**, not directly checked independent works.
- Separate archive edition located: https://archive.org/details/in.ernet.dli.2015.313781 , catalogue titleNirnaya Sindhu-1, metadata creatorPandit Gopal Shstri,1930. `nirnayasindhu_meta.json`; not collated to typed Marathi/Sanskrit witness.

### S06. Dharmasindhu / धर्मसिन्धु
- Used TransLiteral sections individually cited. Pumsavana/simanta/naming witnesses chiefly Marathi translation; chaula includes Sanskrit. Do not label Marathi as Sanskrit original. Exact printed translation edition unspecified.
- Located archive https://archive.org/details/in.ernet.dli.2015.513461 , metadata1888, Krishnajee Ramachandra Shastri editor. `dharmasindhu_meta.json`. Not collated to TransLiteral. DS jatakarma section was opened but not included in downloaded section set: https://www.transliteral.org/pages/z80512021020/view .

### S07. Naradasamhita / नारदसंहिता
- https://sa.wikisource.org/wiki/नारदसंहिता located/opened:1906Khemraj,SriVenkateshvara-associated witness with Hindi commentary attribution, but text resembles corruptOCR; contents numbering differs from blog. Edition collation needed.
- Marriage blog https://ptvaishnavi.blogspot.com/2022/02/Narad-samhita-adhyay-27.html used only asW evidence27.144–148. Do not promote to print-verified Narada.

### S08. Vasishthasamhita / वसिष्ठसंहिता
- Second pass directly checked selected VrddhaVasistha Raina volume1/2 pages; see rules.json locators. Earlier MC/NS/Jyotirnibandha quotations remain mediated. Identity between these Vasistha works/recensions is not assumed; imprint/year stillU.

### S09–S11. Martanda, Ganapati, Jyotirnibandha (available; selected passages only)
Verified Archive metadata identifiers (not title-page collation):
- https://archive.org/details/crzy-muhurta-martanda-with-martanda-vallabha-commentary — catalogue title identifies Narayana and Martanda-vallabha, Mumbai Gangavishnu Shrikrishnadass; yearU.
- https://archive.org/details/MuhurtaGanapati1885NavalKishorePress — catalogue title1885NavalKishorePress; uploader is not the classical author.
- https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H — catalogue title Shivaraja / Ranganatha Shastri Vaidya / Anand Ashram85; actual edition yearU.
- https://archive.org/details/Jyotirnibandh — second available witness; author/editionU. Metadata for these4 is saved under`sources/*_metadata.json`.
- `/workspace/research/yoga_sources/muhurta_martanda/crzy-muhurta-martanda-with-martanda-vallabha-commentary_djvu.txt` — Muhurta Martanda with Martanda-vallabha commentary OCR. Not extracted systematically here; edition metadata/scan references U. **Rajamartanda quoted inNS agriculture is not automatically this work.**
- `/workspace/research/yoga_sources/muhurta_ganapati/MuhurtaGanapati1885NavalKishorePress_djvu.txt` — filename suggests1885NavalKishorePress, not independently title-page verified; do not treat filename as final bibliography.
- `/workspace/research/yoga_sources/jyotirnibandha/` OCR witnesses — available, not collated to quotations. No claim of exhaustive extraction from these three requested sources.

### S12. Drik Panchang modern notes (opened7Nov2026 IST)
- https://www.drikpanchang.com/muhurat/choghadiya.html
- https://www.drikpanchang.com/tutorials/panchang-utilities/rahu-kalam.html
- https://www.drikpanchang.com/muhurat/daily/abhijit-muhurat.html
- https://www.drikpanchang.com/shubh-dates/griha-pravesh-dates-with-muhurat.html?year=2026
- https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026
Dynamic displayed dates are not timeless rule evidence. Minimum5-minute windows and omission of vehicle windows starting after21:00 are website presentation filters, not necessarily shastric doshas.

### S13. Unidentified TransLiteral compilations
- https://www.transliteral.org/pages/z130617044118/view travel14–34, W attribution. Not securely identified as Martanda/MC.
- https://www.transliteral.org/pages/z130614055523/view samskara1–12, located but not used as a securely identified named primary work.
- https://www.transliteral.org/pages/z80513013938/view has garbhadhana heading but opened paragraph actually concerns **first menstruation**. Do not import it as garbhadhana timing.

### Search-surface audit
Archive.org, Wikisource, TransLiteral, Drik and existing GRETIL research supplied evidence. The requested **sanskritdocuments and Google Books have not yielded a directly collated source in this tranche**; no negative existence claim is made. Search presence is not verification. Public-source fetch problems were not treated as proof that an edition does not exist. No accounts, private data or outbound messages were used.

## 8. Unverified, uncollated and access register

- Exhaustiveness remains unfulfilled: see source_scope_register and354-cell collation ledger. No OCR negative is absence evidence.
- Chhathi now has12 typed-witness records, including primary-work day6 and paddhati6/7 options. Printed editions and event-day/night counting conventions remainU. Do not confuse monthly Shashthi or solar Chhath.
- Contracts now have stage-specific sandhana, sale/purchase, Mercury-hora written-agreement and documentary Smriti evidence; no universal classical contract-signature whitelist.
- All25 baseline Raman OCR activity records scan-checked; remaining9 originalO records are non-Raman preliminary evidence. Typhoid comparison and other uncaptured general Raman material still need collation.
- Complete six-work×59-activity collation and enlarged Shruti/Smriti/Purana/Agama/nibandha/custom universe remain unfinished; source availability is not the same as extraction.
- Primary tagged evidence is not complete factor coverage. Astronomy, interval endpoints, source-specific tithi conventions, complete apavada graphs, Gregorian region mapping and all ceremonial regional presets remain open.
- MC/Piyushadhara varjyam and named day/night windows, modern arrays and Raman panchaka checked as source profiles, not universal defaults. Bhadra face/tail, Thursday Toya ambiguity and conflicts remain unresolved.
- Most untouched original records still need atomicity review; children inherit parent context and are not independent witnesses.
- Narada full385MB PDF transfer cancelled after slow16.5min; OCR/XML retained. Public IIIF endpoint failed SSL validation, no bypass. This is not a claim that the source is unavailable.
- Candidate GRETIL paths for Paraskara/Brhadaranyaka returned404; Brhadaranyaka located successfully through official catalog legacy URL. Paraskara original not extracted here.
- Source snapshots/e-text licenses remain local; no SwissEphemeris, AGPL/GPL source code, commits or changes to architecture/. GRETIL/scan/text licenses are NOT relicensed MIT.

## 9. Deliverables and validation

- corpus.md, all59 activity markdown files, rules.json and activity_factor_matrix.tsv/json updated in place.
- CHANGELOG.md and changes.json enumerate every changed/new/split activity ID. Original214 IDs retained; revisions/rev1_snapshot preserves old data.
- validation.json gives current counts, quote/link/ID checks and limitations; coverage_rev2.tsv covers every activity/factor.
- window_algorithms.md/json (17 source profiles), regional_profiles.md/json (4 incomplete profiles), conflicts_rev2.md/json (11 unresolved additions).
- collation_register.tsv/json (354 cells) and source_scope_register.tsv/json distinguish searched/selected/unprocessed evidence.
- REV2_REPORT.md summarizes outcome, full activity record counts, integration cautions and file list. file_inventory.tsv and sources_sha256.tsv provide hashes.
- Rebuild using rev2_windows.py followed by finalize_rev2.py (imports rev2_update.py). Do NOT rerun original build_corpus.py/finish_corpus.py, which reconstruct only rev1.


## 10. Second-pass findings and expanded source scope

Updated 2026-11-07 08:36 IST. See [CHANGELOG](CHANGELOG.md), [11 new conflicts](conflicts_rev2.md), [source scope](source_scope_register.tsv), and [354-cell collation ledger](collation_register.tsv).

### Resolved verification gaps

- Neonatal Shashthi directly attested in Brahmavaivarta2.43.46 and Devibhagavata9.46.46–47. Distinct from monthly ShuklaShashthi and solar Chhath. A later paddhati permits6/7 by custom; day-counting/printed editions still U.
- Contract subtypes separated: sandhana friendship/alliance, kraya/vikraya, lending/borrowing, written agreement. Piyushadhara glosses Hari asDvadashi, NOT Leo lagna. Drik MercuryHora specifically mentions written agreements. Yajnavalkya2.84–87 adds documentary requirements, NOT auspicious timing.
- All25 baseline Raman OCR activity records visually checked. Upanayana5 versus OCR6 corrected. Dhruva and the medicine dual/common contradiction are printed.
- MC/Piyushadhara varjyam offsets, day/night durmuhurta sequences, modern day/night Choghadiya arrays, modern Rahu/Yamaganda/Gulika indices, hora cycle, Chandra-vasa and Bhadra-loka profiles serialized without universal precedence. Raman panchaka and varjyam tables independently checked, disagreements retained.
- Asvalayana/Apastamba/Sankhayana Grhyasutras, Baudhayana Dharmasutra, Manu/Yajnavalkya and Kanva Brhadaranyaka supply direct ritual what/when/where prescriptions. Their source classes are explicit; these are not automatically elective muhurta rules.

### Still unresolved — do not call this exhaustive

- Six-source×59-activity complete verse-by-verse collation is NOT done; OCR search performed across all354 cells, selected passages checked only. Ganapati/Narada have no newly emitted direct scan rule in this tranche; Jyotirnibandha selected simanta/cattle passages now checked. VrddhaVasistha recension identity versus quoted earlier Vasistha remains open.
- All-Veda/Brahmana/Grhyasutra/Dharmasutra/Smriti/Purana/Agama/nibandha/custom scope is a large explicit backlog, not fulfilled by the small verified tranche. No actual Agama record was misclassified to force the supplied enum.
- Gujarati/Marathi/North/South complete ceremonial presets and ethnographic folk customs remain unverified. Modern calendar-mode options carry Drik own disclaimer.
- Thursday Toya mapping, source differences in durmuhurta, Raman varjyam unusual digits, Bhadra face/tail, Krishna panchaka tithi-index convention, complete eclipse/apavada propagation and astronomical boundary conventions remain open.
- Curated split parents/children are an incremental migration, not full atomization. Source bundles retain compound context; records markednot_reviewed require further review. No executable predicate AST is claimed.
- Clean-room: factual/interpretive research only; no SwissEphemeris or GPL/AGPL code consulted; source quotations/e-text licenses are NOT relicensed MIT. Downloaded sources stay local, not committed. No repo or architecture directory was changed.

### Second-pass source/edition additions

- MC with Govinda Piyushadhara Sanskrit and KedarDattJoshi Pitambara Hindi, local660-page witness; selectedPDF138–139,161–162,288,426–429 checked. Imprint/year not fully verified.
- MuhurtaMartanda with Martandavallabha commentary, local148-page witness; miscellaneous14 commentary PDF132 checked; whole treatise uncollated.
- VrddhaVasisthaSamhita Raina Sanskrit/Hindi vol1/2,362/464pages, selectedvol1PDF231 andvol2PDF33–34,41–42 checked; year/imprint U.
- Asvalayana Grhyasutra Stenzler1864; Sankhayana Oldenberg IndischeStudienXV13–116; Apastamba SanskritNet witness notproofread/printU; Manu GRETILKulluka/Medhatithi editions and variants; Yajnavalkya AcharyaNirnayasagara1949; BaudhayanaDharmasutra Hultzsch1922/Pandeya1972; BrhadaranyakaKanva checked by e-text editors against Limaye/Vadekar1958. Exact URLs/locators in rules.json and source_scope_register. Typed is not scan-collated.

Current machine exports and validation are authoritative for counts; older source references are retained where scope has not been newly collated.
