# Activity-specific Hindu muhurta: cited research corpus

Research date: 7 November 2026 (IST / Asia–Calcutta).

## 1. Status and limits — read first

**Substantial but incomplete research tranche, NOT an exhaustive corpus or a production-ready lossless the rule specificationure.** There are 59 activity files, 214 activity-indexed evidence records, and an explicit 36-factor audit. Every requested activity has a file; a file is NOT a claim that its rules have been fully recovered. One record may contain several conditions and still has only one primary factor tag. The matrix therefore audits **primary-tag extraction**, not every word in the records, and is not an executable whitelist. Shared rules below are not automatically inherited into every cell.

Primary-work typed witnesses, scan-derived OCR and modern commentary are deliberately distinguished. Most Sanskrit typed witnesses lack an identified printed edition. Exact chapter/verse is supplied where present; unnumbered sections are identified by work/section/attributed authority and stable URL. **Missing edition/page/verse is an unresolved bibliographic gap, not silently supplied.** The Piyushadhara, Martanda, Ganapati and Jyotirnibandha editions have not been collated against these readings. This tranche does not satisfy that part of the requested exhaustive edition-level verification.

Historical medical, obstetric and sex-prediction claims are recorded only as historical evidence: never delay treatment, surgery or medicines for these rules. Do not use muhurta to schedule avoidable premature delivery. No ritual changes fetal sex. Ritual honey preparations for infants are not feeding advice. Legal deadlines, engineering, water safety and agricultural evidence take precedence over historical timing prescriptions. Historical social categories are source scope, not endorsed discrimination.

### Evidence labels

- **VQ**: short quotation copied from an opened typed electronic witness; typography/whitespace may be normalized. This proves that witness's wording, not agreement with a printed archetype. Sanskrit and Marathi are identified separately.
- **TRANSCRIBED**: short excerpt read directly from a rendered scan, with printed/PDF page indicated. Only two page-level checks currently qualify.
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

MC1.41–42 explicitly preserves opinions about cancellation, good Moon, waiting a yama, journey-only condemnation and lagna purity. VQ MC1.42: “अयोगे सुयोगोऽपि चेत्”. This does not justify an unscoped global priority switch. Raman's marriage OCR reads **Dhruva** in a rejected-yoga list; this is an unresolved reading, not silently corrected to Vaidhriti.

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

MC5.27–28 gives alternative infancy/old-age margins and urgent concessions (10/7/3-day alternatives appear). The full planet/direction/margin mapping is NOT safely normalized here. MC5.26 also mentions Ketu rising and author variants. **Asta is not identical to retrogression, debility or planetary war**, which have separate clauses. No angular combustion model is derived or supplied. Raman simanta and annaprashana allow combustion to be ignored because the prescribed month dominates (OCR preliminary). MC13.2 old/emergency entry exemption is directly typed.

### G10. Kharmas, Holashtak, Pitru Paksha, Chaturmas
No source-verified universal four-period blackout applies to all59 activities in this tranche. MC1.40 gives Holika-preceding eight days for marriage and similar work **on Vipasha/Iravati/Shutudru banks and at Tripushkara**. VQ: “विपाशेरावतीतीरे”. Do not silently expand ancient named geography to all North India or all India. Exact modern geographical mapping remains U.

MC references to **pitrdina/parents' shraddha day** do not establish a fortnight-wide Pitru Paksha prohibition for every activity. Drik's vehicle page explicitly withholds dates in Pitru Paksha; preserve as that modern activity rule. Hari-sleep exclusions occur in particular samskara/consecration passages; Chaturmasya can also mean a ritual named in the asta list, not automatically the four-month blackout. Kharmas term/complete regional calendar not independently verified; NS building-start [section](https://www.transliteral.org/pages/z130731000349/view) quotes rejection of Sun in Sagittarius/Pisces/Gemini/Virgo for that building context, which is not proof of the same rule for all activities.

### G11. Panchaka is not one phenomenon
MC2.48 concerns funeral/death-context five stars when Moon Aquarius/Pisces, with construction/roofing/bed and other named restrictions in a compound list needing commentary. MC6.72–74 explicitly calls its arithmetic **bāṇa** South-famous and gives activity/time-dependent uses. Raman III pp19–22 gives another common arithmetic panchaka method using tithi+weekday+star+lagna, modulo9, then activity-specific avoidances (OCR preliminary). These are distinct named algorithms with indexing issues; do not merge them into a single `is_panchaka` switch. Death-rite urgency/ashaucha conditions must not be reused for elective housewarming.

### G12. Dwi/tri-pushkara
MC2.50: Bhadra tithis2/7/12 + Sunday/Tuesday/Saturday + Vishakha/Uttara Phalguni/Purva Bhadrapada/Punarvasu/Krittika/Uttara Ashadha constitute tripushkara; Dhanishtha/Chitra/Mrigashira under the same weekday/tithi conditions give double. The verse describes repetition of death/loss/growth; this is not universally good. MC2.19 specifically permits tripushkara in ornament manufacture. Delayed symbolic funeral has a separate rejection in2.51. Exact boundary handling and alternatives remain uncollated.

### G13. Ganda-mula / gandanta
MC6.43 defines nakshatra junction end/start two ghatis, rashi junction half-ghati, fulla-end/nanda-start tithi one ghati. MC2.53 attributes different **abhukta-mula** extents to Narada,Vasishtha,Brhaspati;2.54 adds another opinion. These must not be collapsed into the6-star popular ganda-mula birth category. MC marriage explicitly accepts Mula/Magha under other conditions; a blanket ban loses source rules. Harmful historical infant-abandonment statements are not adopted as advice or application behaviour.

### G14. Eclipses and other celestial disturbances
MC1.32–33: pre-eclipse3-day restriction, surrounding-day conditions for eclipsed rise/set, and eclipse-star exclusion6/3/1 month for full/half/quarter obscuration. Preserve exact astronomy and scope; these are not the same as modern visibility-dependent sutak hours. MC6.108–110 marriage list additionally names eclipse/war/comet/afflicted/utpata stars and other doshas. MC1.32 includes utpata-specific days. Site-specific visibility, obscuration endpoint interpretation and separate sutak rules are U here.

### G15. Hora, choghadiya, Abhijit
MC1.55–56 gives planetary-hora computation and weekday/star-lord analogies; it retains directional shula/parigha. Full algorithm not normalized here. Distinguish planetary hora from varga hora in6.40–42.

[Drik choghadiya notes](https://www.drikpanchang.com/muhurat/choghadiya.html): divide sunrise-to-sunset and sunset-to-next-sunrise into8 each, not fixed90-minute intervals. Amrit/Shubh/Labh/Char broadly good, Rog/Kaal/Udveg broadly adverse, but government/Udveg, wealth-accumulation/Kaal, war/enemy-defeat/Rog are explicit activity exceptions. Vaar Vela/Kaal Vela/Kaal Ratri overlap is rejected even in an auspicious slot. The complete weekday day/night order arrays have not been independently serialized. No pan-Gujarati universal inheritance is claimed.

[Drik Abhijit notes](https://www.drikpanchang.com/muhurat/daily/abhijit-muhurat.html): eighth of15 equal daytime intervals around solar midday, duration variable. Not Wednesday and not marriage/upanayana per this modern page. MC6.54 independently prohibits Wednesday Abhijit muhurta; MC6.55's Abhijit **star** is different. Narada blog permits marriage in Abhijit (C07). The Drik prose example has an arithmetic inconsistency (C09), not a reason to change the astronomical formula silently.

### G16. Rahu-kala, yamaganda, gulika, durmuhurta
[Drik Rahu notes](https://www.drikpanchang.com/tutorials/panchang-utilities/rahu-kalam.html) describe daytime-only duration and several methods, most commonly yamardha=1/8 daylight, emphasizing South India. It disputes simple overlap priority while its choghadiya page recommends rejecting overlap (C08). Exact weekday segment arrays for Rahu/yamaganda/gulika are **not verified in this tranche**. Do not mistake MC yamaghanta, kulika, kala-vela, half-yama calculations for identical modern time windows solely from similar names.

MC6.52–54 names15 day and15 night muhurtas and weekday prohibited ones: Sun Aryaman; Mon Brahma/Rakshasa; Tue Pitrya/Agneya; Wed Abhijit; Thu Apa/Rakshasa; Fri Brahma/Pitrya; Sat Isha/Sarpa. Need map each name to day/night sequence and proportional duration before generating clock windows; a hardcoded12:00 slot is not justified. MC1.37–39 and6.64–65 contain further weekday interval rules not decoded. NS debt repayment can use kulika; this is an activity exception to generic adverse language.

### G17. Varjyam / visha-ghati
MC6.49–51 encoded offsets are broken in the typed witness;6.51 specifies4-nadi base windows scaled by actual star duration divided60. Raman II p15 gives another OCR offset list, with possible Mula and other disagreements. No numeric offset table is approved. Preserve star-start, elapsed fraction, duration, formula/witness and endpoints as separate data. A blanket whole-star exclusion is not equivalent.

### G18. Travel direction: dishashula, yogini, chandra-vasa
MC11.10 shula: E Jyeshtha/Mon/Sat; S Purva Bhadrapada/Thu; W Rohini/Sun/Fri; N Uttara Phalguni/Tue/Wed. MC11.37–38 have necessary-travel and all-direction star exceptions,11.54 time-of-day direction exceptions,11.80–81 same-day royal departure-entry exemption. Retain royal/civil distinction.

Unidentified [typed travel compilation vv27–34](https://www.transliteral.org/pages/z130617044118/view), W attribution only: yogini tithi1/9 E,2/10 N,3/11 SE,4/12 SW,5/13 S,6/14 W,7/15 NW,8/amavasya NE. Civil travel left/behind good; conquest travel may accept right. This is not direct Jyotirnibandha collation. **Chandra-vasa directional table remains entirely U**, separate from natal chandra-bala. Travel chapter's vāma/prstha Moon clause is located atMC11.111 but not normalized into a chandra-vasa table.

### G19. Region and apavada must be first-class
Explicit ancient regions include Madhyadesha,Gauda,Malava,Huna,Vanga,Khasha,Kalinga,Gurjara,Kuru/Bahlika,Saurashtra/Shalva and river-bounded areas (MC1.18–19,31,40,49–53;4.5;6.63,69). Preserve **as written**, not guessed modern states. Gujarati is a language/modern practice profile, not synonymous with all ancient Gurjara or Saurashtra rules. Tamil/Andhra/Karnataka marriage-month differences are only Raman OCR at present. A North/South/Gujarati fully validated profile remains U. Every regional/apavada item needs a target rule and subject; no universal precedence list is extracted.

## 4. Master activity × factor matrix

All36 factors are shown in6 panels. This is a primary-tag extraction audit; shared rules above are not copied to each row. Exact activity rules and citations are in linked files.

### Panel 1

|Activity|tithi|paksha|vara|nakshatra|tara_bala|chandra_bala|
|---|---|---|---|---|---|---|
|[sagai_vagdana](sagai_vagdana.md)|U|U|A|A|U|U|
|[vivah](vivah.md)|A|U|O|A|U|U|
|[simantonnayana](simantonnayana.md)|A|U|A|A|U|A|
|[pumsavana](pumsavana.md)|U|A|A|A|U|U|
|[garbhadhana](garbhadhana.md)|A|U|A|A|U|U|
|[jatakarma](jatakarma.md)|A|U|U|U|U|U|
|[chhathi_shashthi_puja](chhathi_shashthi_puja.md)|U|U|U|U|U|U|
|[namkarana](namkarana.md)|U|U|A|A|U|U|
|[nishkramana](nishkramana.md)|U|U|A|A|U|U|
|[annaprashana](annaprashana.md)|A|U|A|A|A|U|
|[mundan_chudakarana](mundan_chudakarana.md)|A|A|A|A|U|U|
|[karnavedha](karnavedha.md)|U|U|A|A|U|U|
|[vidyarambha](vidyarambha.md)|A|U|U|A|U|U|
|[upanayana](upanayana.md)|A|U|A|A|A|U|
|[keshanta](keshanta.md)|U|U|U|U|U|U|
|[samavartana](samavartana.md)|U|U|A|U|U|U|
|[griha_pravesh_new](griha_pravesh_new.md)|A|U|A|A|U|U|
|[griha_pravesh_old](griha_pravesh_old.md)|U|U|U|A|U|U|
|[griha_pravesh_after_travel](griha_pravesh_after_travel.md)|U|U|U|A|U|U|
|[bhoomi_pujan_shilanyas](bhoomi_pujan_shilanyas.md)|U|U|U|A|U|U|
|[vastu_shanti](vastu_shanti.md)|U|U|U|A|U|U|
|[property_purchase](property_purchase.md)|U|U|A|O|U|U|
|[vehicle_purchase](vehicle_purchase.md)|U|U|U|A|U|U|
|[gold_jewellery_purchase](gold_jewellery_purchase.md)|U|U|U|A|U|U|
|[business_shop_opening](business_shop_opening.md)|U|U|U|A|U|U|
|[new_job](new_job.md)|U|U|A|A|U|U|
|[contracts](contracts.md)|U|U|U|U|U|U|
|[travel](travel.md)|A|U|U|A|U|U|
|[surgery_medical](surgery_medical.md)|U|O|O|U|U|U|
|[starting_medicine](starting_medicine.md)|U|U|U|A|U|U|
|[sowing](sowing.md)|U|U|U|A|U|U|
|[harvest](harvest.md)|U|U|U|A|U|U|
|[well_digging](well_digging.md)|U|U|U|A|U|U|
|[idol_pratishtha](idol_pratishtha.md)|A|U|U|U|U|U|
|[yajna_havan](yajna_havan.md)|U|U|U|U|U|U|
|[diksha](diksha.md)|O|U|U|O|U|U|
|[loans](loans.md)|U|U|A|A|U|U|
|[legal_matters](legal_matters.md)|U|U|U|O|U|U|
|[cradling](cradling.md)|U|U|U|U|U|U|
|[upaveshana](upaveshana.md)|U|U|U|U|U|U|
|[tree_planting](tree_planting.md)|U|U|U|A|U|U|
|[ploughing](ploughing.md)|U|U|U|A|U|U|
|[grain_storage](grain_storage.md)|U|U|U|A|U|U|
|[new_grain_eating](new_grain_eating.md)|U|U|U|A|U|U|
|[new_clothes](new_clothes.md)|U|U|U|A|U|U|
|[jewellery_wearing](jewellery_wearing.md)|U|U|U|U|U|U|
|[jewellery_manufacture](jewellery_manufacture.md)|U|U|U|A|U|U|
|[cattle_trade](cattle_trade.md)|U|U|U|A|U|U|
|[debt_repayment](debt_repayment.md)|U|U|A|U|U|U|
|[shaving](shaving.md)|A|U|U|U|U|U|
|[medicine_preparation](medicine_preparation.md)|O|U|U|U|U|U|
|[bath_after_illness](bath_after_illness.md)|U|U|U|A|U|U|
|[bride_entry](bride_entry.md)|U|U|U|A|U|U|
|[dviragamana](dviragamana.md)|U|U|U|U|U|U|
|[royal_coronation](royal_coronation.md)|U|U|U|A|U|U|
|[vedarambha](vedarambha.md)|U|U|U|A|U|U|
|[upakarma](upakarma.md)|U|U|U|U|U|U|
|[boat_building](boat_building.md)|U|U|U|A|U|U|
|[coin_minting](coin_minting.md)|U|U|A|A|U|U|

### Panel 2

|Activity|yoga|karana|lagna|lagna_shuddhi|masa|ayana|
|---|---|---|---|---|---|---|
|[sagai_vagdana](sagai_vagdana.md)|U|U|U|U|U|U|
|[vivah](vivah.md)|O|U|U|A|O|U|
|[simantonnayana](simantonnayana.md)|U|U|U|A|A|U|
|[pumsavana](pumsavana.md)|U|U|O|O|A|U|
|[garbhadhana](garbhadhana.md)|U|U|U|A|U|U|
|[jatakarma](jatakarma.md)|U|U|U|U|A|U|
|[chhathi_shashthi_puja](chhathi_shashthi_puja.md)|U|U|U|U|U|U|
|[namkarana](namkarana.md)|U|U|A|U|A|U|
|[nishkramana](nishkramana.md)|U|U|U|U|A|U|
|[annaprashana](annaprashana.md)|U|U|A|A|A|U|
|[mundan_chudakarana](mundan_chudakarana.md)|U|U|U|A|A|U|
|[karnavedha](karnavedha.md)|U|U|U|A|A|U|
|[vidyarambha](vidyarambha.md)|U|U|A|U|A|U|
|[upanayana](upanayana.md)|U|U|U|A|A|U|
|[keshanta](keshanta.md)|U|U|U|U|A|U|
|[samavartana](samavartana.md)|U|U|U|U|U|U|
|[griha_pravesh_new](griha_pravesh_new.md)|U|U|O|A|A|U|
|[griha_pravesh_old](griha_pravesh_old.md)|U|U|U|U|A|U|
|[griha_pravesh_after_travel](griha_pravesh_after_travel.md)|U|U|U|U|U|U|
|[bhoomi_pujan_shilanyas](bhoomi_pujan_shilanyas.md)|U|U|U|A|A|U|
|[vastu_shanti](vastu_shanti.md)|U|U|U|A|U|U|
|[property_purchase](property_purchase.md)|U|U|U|O|U|U|
|[vehicle_purchase](vehicle_purchase.md)|U|U|A|U|U|U|
|[gold_jewellery_purchase](gold_jewellery_purchase.md)|U|U|U|O|U|U|
|[business_shop_opening](business_shop_opening.md)|U|U|U|U|U|U|
|[new_job](new_job.md)|U|U|U|U|U|U|
|[contracts](contracts.md)|U|A|U|U|U|U|
|[travel](travel.md)|U|U|U|A|U|U|
|[surgery_medical](surgery_medical.md)|U|U|U|O|U|U|
|[starting_medicine](starting_medicine.md)|U|U|U|U|U|U|
|[sowing](sowing.md)|U|A|U|U|U|U|
|[harvest](harvest.md)|U|U|A|U|U|U|
|[well_digging](well_digging.md)|U|U|U|A|U|U|
|[idol_pratishtha](idol_pratishtha.md)|U|U|A|U|A|A|
|[yajna_havan](yajna_havan.md)|U|U|U|U|U|A|
|[diksha](diksha.md)|U|U|U|U|A|U|
|[loans](loans.md)|U|U|U|U|U|U|
|[legal_matters](legal_matters.md)|U|U|U|O|U|U|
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
|[medicine_preparation](medicine_preparation.md)|U|U|O|U|U|U|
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
|[simantonnayana](simantonnayana.md)|U|O|U|U|U|U|
|[pumsavana](pumsavana.md)|U|U|U|U|U|U|
|[garbhadhana](garbhadhana.md)|U|U|U|U|U|U|
|[jatakarma](jatakarma.md)|U|U|U|U|U|U|
|[chhathi_shashthi_puja](chhathi_shashthi_puja.md)|U|U|U|U|U|U|
|[namkarana](namkarana.md)|U|U|U|U|U|U|
|[nishkramana](nishkramana.md)|U|U|U|U|U|U|
|[annaprashana](annaprashana.md)|U|O|U|U|U|U|
|[mundan_chudakarana](mundan_chudakarana.md)|U|U|U|U|U|U|
|[karnavedha](karnavedha.md)|U|U|U|U|U|U|
|[vidyarambha](vidyarambha.md)|U|U|U|U|U|U|
|[upanayana](upanayana.md)|U|U|U|U|U|U|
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
|[vivah](vivah.md)|U|U|U|U|U|A|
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
|[samavartana](samavartana.md)|U|U|U|A|U|U|
|[griha_pravesh_new](griha_pravesh_new.md)|U|U|U|U|U|U|
|[griha_pravesh_old](griha_pravesh_old.md)|U|U|U|U|U|U|
|[griha_pravesh_after_travel](griha_pravesh_after_travel.md)|U|U|U|U|U|U|
|[bhoomi_pujan_shilanyas](bhoomi_pujan_shilanyas.md)|U|U|U|U|U|U|
|[vastu_shanti](vastu_shanti.md)|U|U|U|U|U|U|
|[property_purchase](property_purchase.md)|U|U|U|U|U|U|
|[vehicle_purchase](vehicle_purchase.md)|U|U|U|U|U|U|
|[gold_jewellery_purchase](gold_jewellery_purchase.md)|U|U|U|U|U|U|
|[business_shop_opening](business_shop_opening.md)|U|U|U|U|U|U|
|[new_job](new_job.md)|U|U|U|U|U|U|
|[contracts](contracts.md)|U|U|U|U|U|U|
|[travel](travel.md)|U|U|U|U|U|A|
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
|[simantonnayana](simantonnayana.md)|U|U|U|A|U|U|
|[pumsavana](pumsavana.md)|U|U|U|U|U|U|
|[garbhadhana](garbhadhana.md)|U|A|U|U|U|U|
|[jatakarma](jatakarma.md)|U|U|U|A|U|U|
|[chhathi_shashthi_puja](chhathi_shashthi_puja.md)|U|U|U|U|U|U|
|[namkarana](namkarana.md)|U|U|U|A|U|U|
|[nishkramana](nishkramana.md)|U|U|U|U|U|U|
|[annaprashana](annaprashana.md)|U|U|U|U|U|U|
|[mundan_chudakarana](mundan_chudakarana.md)|U|U|U|A|U|U|
|[karnavedha](karnavedha.md)|U|U|U|U|U|U|
|[vidyarambha](vidyarambha.md)|U|U|U|U|U|U|
|[upanayana](upanayana.md)|U|U|U|A|U|U|
|[keshanta](keshanta.md)|U|U|U|A|U|U|
|[samavartana](samavartana.md)|U|U|U|A|U|U|
|[griha_pravesh_new](griha_pravesh_new.md)|U|U|U|U|U|U|
|[griha_pravesh_old](griha_pravesh_old.md)|U|U|U|U|U|U|
|[griha_pravesh_after_travel](griha_pravesh_after_travel.md)|U|U|U|A|U|U|
|[bhoomi_pujan_shilanyas](bhoomi_pujan_shilanyas.md)|U|U|A|A|U|U|
|[vastu_shanti](vastu_shanti.md)|U|U|U|A|U|U|
|[property_purchase](property_purchase.md)|U|U|U|U|U|U|
|[vehicle_purchase](vehicle_purchase.md)|U|U|U|U|U|U|
|[gold_jewellery_purchase](gold_jewellery_purchase.md)|U|U|U|U|U|U|
|[business_shop_opening](business_shop_opening.md)|U|U|U|O|U|U|
|[new_job](new_job.md)|U|U|U|U|U|U|
|[contracts](contracts.md)|U|U|U|U|U|U|
|[travel](travel.md)|U|U|A|A|A|U|
|[surgery_medical](surgery_medical.md)|U|U|U|U|U|U|
|[starting_medicine](starting_medicine.md)|U|U|U|U|U|U|
|[sowing](sowing.md)|U|U|A|U|U|U|
|[harvest](harvest.md)|U|U|U|U|U|U|
|[well_digging](well_digging.md)|U|U|U|A|U|U|
|[idol_pratishtha](idol_pratishtha.md)|U|U|U|A|U|U|
|[yajna_havan](yajna_havan.md)|U|U|A|A|U|U|
|[diksha](diksha.md)|U|U|U|U|U|U|
|[loans](loans.md)|U|U|U|U|U|U|
|[legal_matters](legal_matters.md)|U|U|U|U|U|U|
|[cradling](cradling.md)|U|U|U|U|U|U|
|[upaveshana](upaveshana.md)|U|U|U|U|U|U|
|[tree_planting](tree_planting.md)|U|U|U|U|U|U|
|[ploughing](ploughing.md)|U|U|U|U|U|U|
|[grain_storage](grain_storage.md)|U|U|U|U|U|U|
|[new_grain_eating](new_grain_eating.md)|U|U|U|U|U|U|
|[new_clothes](new_clothes.md)|U|U|U|A|U|U|
|[jewellery_wearing](jewellery_wearing.md)|U|U|U|A|U|U|
|[jewellery_manufacture](jewellery_manufacture.md)|U|U|U|U|U|U|
|[cattle_trade](cattle_trade.md)|U|U|U|U|U|U|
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

## 5. Activity inventory and coverage

Counts are evidence records, not independent verses or complete rules. Factors listed are primary tags only. All activity files additionally enumerate all36 audit factors.

|File / activity|Records|Typed/scan|OCR/web preliminary|Primary tags extracted|
|---|---:|---:|---:|---|
|[sagai_vagdana.md](sagai_vagdana.md)|2|2|0|nakshatra, vara|
|[vivah.md](vivah.md)|15|10|5|nakshatra, tithi, lagna_shuddhi, other_doshas, varjyam, apavada, abhijit, regional, masa, vara, yoga|
|[simantonnayana.md](simantonnayana.md)|11|8|3|masa, vara, nakshatra, tithi, chandra_bala, lagna_shuddhi, guru_shukra_asta, apavada|
|[pumsavana.md](pumsavana.md)|10|8|2|masa, nakshatra, paksha, vara, lagna, lagna_shuddhi|
|[garbhadhana.md](garbhadhana.md)|5|5|0|nakshatra, tithi, vara, eclipses, lagna_shuddhi|
|[jatakarma.md](jatakarma.md)|4|4|0|masa, tithi, apavada|
|[chhathi_shashthi_puja.md](chhathi_shashthi_puja.md)|0|0|0|**NONE: entirely U**|
|[namkarana.md](namkarana.md)|6|5|1|masa, apavada, vara, nakshatra, lagna|
|[nishkramana.md](nishkramana.md)|4|4|0|masa, nakshatra, vara|
|[annaprashana.md](annaprashana.md)|9|8|1|masa, tithi, vara, nakshatra, lagna, lagna_shuddhi, tara_bala, guru_shukra_asta|
|[mundan_chudakarana.md](mundan_chudakarana.md)|9|9|0|masa, vara, tithi, nakshatra, lagna_shuddhi, apavada, paksha|
|[karnavedha.md](karnavedha.md)|5|5|0|masa, vara, nakshatra, lagna_shuddhi|
|[vidyarambha.md](vidyarambha.md)|5|5|0|masa, nakshatra, lagna, tithi|
|[upanayana.md](upanayana.md)|8|7|1|masa, tithi, vara, nakshatra, lagna_shuddhi, tara_bala, apavada|
|[keshanta.md](keshanta.md)|2|2|0|masa, apavada|
|[samavartana.md](samavartana.md)|3|3|0|apavada, vara, hora|
|[griha_pravesh_new.md](griha_pravesh_new.md)|8|7|1|masa, nakshatra, lagna_shuddhi, tithi, vara, lagna, guru_shukra_asta|
|[griha_pravesh_old.md](griha_pravesh_old.md)|3|3|0|masa, nakshatra, guru_shukra_asta|
|[griha_pravesh_after_travel.md](griha_pravesh_after_travel.md)|2|2|0|nakshatra, apavada|
|[bhoomi_pujan_shilanyas.md](bhoomi_pujan_shilanyas.md)|6|6|0|nakshatra, lagna_shuddhi, masa, other_doshas, apavada|
|[vastu_shanti.md](vastu_shanti.md)|3|3|0|nakshatra, lagna_shuddhi, apavada|
|[property_purchase.md](property_purchase.md)|5|1|4|vara, nakshatra, lagna_shuddhi|
|[vehicle_purchase.md](vehicle_purchase.md)|4|4|0|nakshatra, lagna, rahu_kala, pitru_paksha|
|[gold_jewellery_purchase.md](gold_jewellery_purchase.md)|2|1|1|lagna_shuddhi, nakshatra|
|[business_shop_opening.md](business_shop_opening.md)|2|1|1|nakshatra, apavada|
|[new_job.md](new_job.md)|2|2|0|nakshatra, vara|
|[contracts.md](contracts.md)|1|1|0|karana|
|[travel.md](travel.md)|8|7|1|nakshatra, tithi, other_doshas, apavada, abhijit, lagna_shuddhi, regional|
|[surgery_medical.md](surgery_medical.md)|3|0|3|vara, paksha, lagna_shuddhi|
|[starting_medicine.md](starting_medicine.md)|3|2|1|nakshatra|
|[sowing.md](sowing.md)|4|4|0|nakshatra, other_doshas, karana|
|[harvest.md](harvest.md)|3|3|0|nakshatra, lagna|
|[well_digging.md](well_digging.md)|4|4|0|nakshatra, lagna_shuddhi, apavada|
|[idol_pratishtha.md](idol_pratishtha.md)|6|6|0|ayana, tithi, lagna, masa, apavada|
|[yajna_havan.md](yajna_havan.md)|4|4|0|other_doshas, apavada, ayana|
|[diksha.md](diksha.md)|4|1|3|masa, nakshatra, tithi|
|[loans.md](loans.md)|4|2|2|nakshatra, vara|
|[legal_matters.md](legal_matters.md)|2|0|2|nakshatra, lagna_shuddhi|
|[cradling.md](cradling.md)|1|1|0|masa|
|[upaveshana.md](upaveshana.md)|1|1|0|masa|
|[tree_planting.md](tree_planting.md)|2|2|0|nakshatra|
|[ploughing.md](ploughing.md)|2|2|0|nakshatra, lagna|
|[grain_storage.md](grain_storage.md)|2|2|0|nakshatra|
|[new_grain_eating.md](new_grain_eating.md)|1|1|0|nakshatra|
|[new_clothes.md](new_clothes.md)|2|2|0|nakshatra, apavada|
|[jewellery_wearing.md](jewellery_wearing.md)|1|1|0|apavada|
|[jewellery_manufacture.md](jewellery_manufacture.md)|1|1|0|nakshatra|
|[cattle_trade.md](cattle_trade.md)|1|1|0|nakshatra|
|[debt_repayment.md](debt_repayment.md)|2|1|1|vara, gulika|
|[shaving.md](shaving.md)|2|2|0|tithi, apavada|
|[medicine_preparation.md](medicine_preparation.md)|2|0|2|tithi, lagna|
|[bath_after_illness.md](bath_after_illness.md)|1|1|0|nakshatra|
|[bride_entry.md](bride_entry.md)|2|2|0|masa, nakshatra|
|[dviragamana.md](dviragamana.md)|2|2|0|masa, other_doshas|
|[royal_coronation.md](royal_coronation.md)|2|2|0|ayana, nakshatra|
|[vedarambha.md](vedarambha.md)|1|1|0|nakshatra|
|[upakarma.md](upakarma.md)|1|0|1|masa|
|[boat_building.md](boat_building.md)|2|2|0|nakshatra|
|[coin_minting.md](coin_minting.md)|2|2|0|nakshatra, vara|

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

### C11. Tuesday land purchase (one side scan-verified)
- TRANSCRIBED Kalaprakasika XXI printed112/PDF142: “Monday, Tuesday, Wednesday and Saturday are good.” [scan](https://archive.org/details/Kalaprakashika).
- Interp. Raman XII p137 OCR: Mon/Wed/Thu/Sat, says some ancients permitTue but rejects it himself. **Raman-side verbatim scan quote still unverified.** Local visual evidence for first side: `sources/verified_scan_pages/KP_print112_pdf142.png`.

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
All following are **Interp., OCR preliminary, not verified verbatim conflicts**:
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
- No independent edition verified. Quotations throughMC/NS/Jyotirnibandha chains are explicitly labelled mediated. Work identity itself must be disambiguated from other Vasishtha texts before assigning verse numbers.

### S09–S11. Martanda, Ganapati, Jyotirnibandha (available, not collated)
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

## 8. Unverified, uncollated and inaccessible register

### Explicitly unverified / unfinished
1. **Exhaustiveness:** all named works, all activity subtypes, all verses/commentaries and regional variants are not exhausted. New activities below59 may still be listed in the classics.
2. **Principal gap:** chhathi/shashthi neonatal sixth-day puja has no verified rule record; file entirelyU. Do not substitute monthly Skanda-Shashthi.
3. Contract signing has only thematic karana evidence, not a verified general contract election. Gold purchase has generic-buying evidence and OCR-specific guidance, not a complete gold-specific classical whitelist. New job, sagai and some extra activities have narrow rule coverage only.
4. Raman-only legal/surgical rules need scan transcription. Upakarma chapter is located but not extracted; its record is an index pointer, not a timing rule.
5. All36 factors per activity are **not** independently sourced. Particularly ritu,kharmas,holashtak,pitru-paksha,chaturmas,panchaka,bhadra,hora,choghadiya,rahu/yamaganda/gulika,durmuhurta,varjyam,eclipses and regional/apavada coverage is incomplete. Shared rules do not turn U into a verified activity result.
6. Full chandra-vasa; direct Jyotirnibandha yogini; directional shula lengths/remedies; day/night/window arrays; lagna-tyajya; safe varjyam offsets; numeric Bhadra face/tail/loka mapping; all tara cycles/cancellations; asta angular criteria and infancy margins remain unnormalized.
7. Verse/edition crosswalks: Piyushadhara,Martanda,Ganapati,independentVasishtha/Narada,NS/DS printed witnesses,Kalaprakasika Sanskrit,all Raman pages. Page missingness/edition pagination and source-language discrepancies need inspection.
8. Modern North/South/Gujarati profiles not fully sourced. Ancient geographic names must be mapped with evidence, not language or modern state assumptions.
9. Quoted-source identities/variants, exception targeting and compound logical AND/OR remain unresolved in many compact verses. Composite records are not atomic executable rules. The corpus is not ready for automatic date rejection/approval.
10. Source snapshots: Drik/Wikisource passages read through fetch are cited but full typed pages are not all saved; brief quotes remain in corpus/activity files. TransLiteralHTML/text and IA metadata/PDF/OCR are preserved.

### Access outcomes (not claims of inexistence)
- Some direct HTTP requests for Wikisource/Drik returned403, while sanctioned public WebFetch succeeded; content was used from the latter. No page is called nonexistent for that reason.
- A third-party Tripod Raman mirror failed500; actual Archive scan/OCR were obtained instead. No dependency on mirror remains.
- No authenticated inaccessible edition was bypassed. Named works that remain uncollated are labelled **unprocessed/located**, not “unavailable”.

### Clean-room and licensing boundary
No Swiss Ephemeris, GPL/AGPL software source or repo code was used. Only research documents and local research-generation scripts were written. Nothing was committed or copied into an app repository. Source downloads remain under`sources/`, existing source files were only read. **MIT clean-room is a process boundary, not a claim that quoted editions or modern translations are MIT-licensed**. Re-express independently verified factual rules in app data/code, retain citations, and review source licences/translation copyright before distributing quotations or bundled texts.

## 9. Deliverables and validation
- `corpus.md` — this overview/shared rules,6-panel matrix,per-activity inventory,19-entry conflict/variant register,edition/provenance and gap register.
- 59 activity markdown files — scope,source-indexed evidence,short quotation where checked,interpretation and full36-factor audit.
- `rules.json` —214 records preserving the same activity evidence, not executable predicates.
- `activity_factor_matrix.tsv` —59×36 primary-tag audit.
- `build_corpus.py`, `finish_corpus.py` —reproducible research-output generators, not app code.
- `file_inventory.tsv`, `sources_sha256.tsv` —local inventory and downloaded-source checksums.
- `sources/` —PDFs,OCR,metadata,typed-section snapshots,2visually checked scan images. Original `/workspace/research/yoga_sources/` resources are referenced, not duplicated.

Counts and link existence are programmatically validated. Textual correctness and exhaustiveness have **not** been independently reviewed. Next practical step: verify principal editions, atomize each clause and apavada, add missing activity/factor evidence, then create source-profile-specific test cases before implementation.
