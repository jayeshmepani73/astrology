# Pass-two evidence and per-rule decision appendix

All tier T2 here means corpus-mediated source claim, not independent primary verification in this run. P/T/W/O and source_class preserved literally. Complete means a bounded source clause only.

## SAGAI_VAGDANA-001

Activity `sagai_vagdana`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 6.10–11 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Kanya-varana: Uttara Ashadha, Swati, Shravana, three Purvas, Anuradha, Dhanishtha, Krittika, or marriage-appropriate stars. Vara-varana separately: dhruva stars, Krittika and three Purvas.

Pointer: `frozen_pass2/rules.json#/sagai_vagdana/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Stage mapping, class expansion and marriage-star cross-reference remain unresolved; no invented union or weekday list.

Exceptions: No executable exact target edge for this clause.

## SAGAI_VAGDANA-002

Activity `sagai_vagdana`; factor `vara`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 6.11 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Verse 6.11 says an auspicious day; no numeric weekday whitelist supplied here.

Pointer: `frozen_pass2/rules.json#/sagai_vagdana/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Auspicious day not a numeric weekday whitelist.

Exceptions: No executable exact target edge for this clause.

## VIVAH-001

Activity `vivah`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 6.55–58 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Without vedha: Mrigashira, Hasta, Mula, Anuradha, Magha, Rohini, Revati, three Uttaras and Swati. Do not globally reject Mula/Magha as gandamula.

Pointer: `frozen_pass2/rules.json#/vivah/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIVAH-002

Activity `vivah`; factor `tithi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 6.55 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Reject rikta (4,9,14) and amavasya in this verse; it does not give Raman’s additional exclusions.

Pointer: `frozen_pass2/rules.json#/vivah/rules/1`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## VIVAH-003

Activity `vivah`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 6.67,86–88 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: No planet in seventh from lagna or Moon (jamitra); Mars eighth and Venus sixth disfavoured; Moon/lagna lord not sixth/eighth. Exact planet-placement prescriptions and exceptions must remain separate, not compressed to one empty-house rule.

Pointer: `frozen_pass2/rules.json#/vivah/rules/2`.

Disposition: EXCLUDED SOURCE BUNDLE; children: VIVAH-003-C01, VIVAH-003-C02, VIVAH-003-C03, VIVAH-003-C04.

## VIVAH-004

Activity `vivah`; factor `other_doshas`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 6.43–51,56–71,81–88,108–110 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Three gandantas, kartari, Moon conjunction, birth-lagna/rashi eighth and twelfth amsha issues; vedha/lata/pata/upagraha; rising/setting/navamsha defects.

Pointer: `frozen_pass2/rules.json#/vivah/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIVAH-005

Activity `vivah`; factor `varjyam`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 6.49–51 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Visha-nadi starts are encoded by star in 6.49–51; length four nadis scaled by actual star duration /60. Numeric table not decoded here because typed witness is visibly broken; U for executable offsets.

Pointer: `frozen_pass2/rules.json#/vivah/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIVAH-006

Activity `vivah`; factor `apavada`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 6.68,88–91 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Budha/Shukra/Guru in kendra/trikona cancel specified defect groups in 6.89, not every imaginable ban. Additional cancellation claims in 6.68,90–91; keep all scopes distinct.

Pointer: `frozen_pass2/rules.json#/vivah/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIVAH-007

Activity `vivah`; factor `abhijit`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 6.52–55 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Wednesday Abhijit is prohibited among weekday durmuhurtas; Abhijit nakshatra definition in 6.55 is a DIFFERENT entity.

Pointer: `frozen_pass2/rules.json#/vivah/rules/6`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## VIVAH-008

Activity `vivah`; factor `regional`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 6.63,69 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Upagraha in Kuru/Bahlika; pata-star in Kalinga/Vanga; lata in Saurashtra/Shalva; vedha all countries.

Pointer: `frozen_pass2/rules.json#/vivah/rules/7`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIVAH-009

Activity `vivah`; factor `apavada`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 6.100–102 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Godhuli declared free of many election checks in 6.100, yet 6.102 gives restrictions. Preserve both.

Pointer: `frozen_pass2/rules.json#/vivah/rules/8`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIVAH-010

Activity `vivah`; factor `masa`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Good Magha, Phalguna, Vaishakha, Jyeshtha; ordinary Kartika/Margashirsha. Some allow Pausha with Sun Capricorn and Chaitra with Sun Aries. Tamil Ashadha before Sun Cancer differs from Andhra/Karnataka objection.

Pointer: `frozen_pass2/rules.json#/vivah/rules/9`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIVAH-011

Activity `vivah`; factor `tithi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Reject Krishna 11 through amavasya, rikta, 8,12,6; best Shukla 2,3,5,7,10,11,13.

Pointer: `frozen_pass2/rules.json#/vivah/rules/10`.

Disposition: EXCLUDED SOURCE BUNDLE; children: VIVAH-011-C01, VIVAH-011-C02, VIVAH-011-C03, VIVAH-011-C04.

## VIVAH-012

Activity `vivah`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Mon/Wed/Thu/Fri best; Sun/Sat middling; Tue rejected.

Pointer: `frozen_pass2/rules.json#/vivah/rules/11`.

Disposition: EXCLUDED SOURCE BUNDLE; children: VIVAH-012-C01, VIVAH-012-C02, VIVAH-012-C03.

## VIVAH-013

Activity `vivah`; factor `yoga`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, IX p.102 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Scan confirms printed Dhruva in rejected list with Vyatipata,Mrityu,Ganda,Vajra,Shula,Vishkambha,Atiganda,Vyaghata,Parigha. This is not merely an OCR error; keep printed reading unresolved.

Pointer: `frozen_pass2/rules.json#/vivah/rules/12`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Printed Dhruva retained, not repaired. Namespace preserves source list identity; this does not resolve nitya/other meanings of Mrityu.

Exceptions: No executable exact target edge for this clause.

## VIVAH-014

Activity `vivah`; factor `abhijit`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

Drik, About Abhijit Muhurat — https://www.drikpanchang.com/muhurat/daily/abhijit-muhurat.html

Raw interpretation: Drik expressly says Abhijit unsuitable for marriage and upanayana; contrast Narada witness below.

Pointer: `frozen_pass2/rules.json#/vivah/rules/13`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## VIVAH-015

Activity `vivah`; factor `abhijit`; source_class `jyotisha`; supplied verification `W`; independent primary verification **false**.

Naradasamhita blog witness 27.144–148 — https://ptvaishnavi.blogspot.com/2022/02/Narad-samhita-adhyay-27.html

Raw interpretation: Narada marriage chapter in blog witness allows Abhijit and godhuli, including regional godhuli preference. Blog chapter numbering 27 differs from 1906 contents chapter 29; edition unresolved.

Pointer: `frozen_pass2/rules.json#/vivah/rules/14`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIVAH-011-C01

Activity `vivah`; factor `paksha`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman marriage rejectsKrishna11 throughamavasya.

Pointer: `frozen_pass2/rules.json#/vivah/rules/15`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: VIVAH-011. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Krishna 11–14 and explicitly supplied amavasya; do not silently infer a phase boundary or a Krishna ordinal15→amavasya mapping.

Exceptions: No executable exact target edge for this clause.

## VIVAH-011-C02

Activity `vivah`; factor `tithi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman marriage rejectsrikta4/9/14.

Pointer: `frozen_pass2/rules.json#/vivah/rules/16`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: VIVAH-011. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## VIVAH-011-C03

Activity `vivah`; factor `tithi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman marriage rejects8/12/6.

Pointer: `frozen_pass2/rules.json#/vivah/rules/17`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: VIVAH-011. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## VIVAH-011-C04

Activity `vivah`; factor `tithi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman marriage prefersShukla2/3/5/7/10/11/13.

Pointer: `frozen_pass2/rules.json#/vivah/rules/18`.

Disposition: COMPLETE_CLAUSE; effect RECOMMEND.

Parent context: VIVAH-011. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## VIVAH-012-C01

Activity `vivah`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman marriage prefersMon/Wed/Thu/Fri.

Pointer: `frozen_pass2/rules.json#/vivah/rules/19`.

Disposition: COMPLETE_CLAUSE; effect RECOMMEND.

Parent context: VIVAH-012. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## VIVAH-012-C02

Activity `vivah`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman marriage treatsSun/Sat asmiddling.

Pointer: `frozen_pass2/rules.json#/vivah/rules/20`.

Disposition: COMPLETE_CLAUSE; effect ORDINARY.

Parent context: VIVAH-012. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## VIVAH-012-C03

Activity `vivah`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman marriage rejectsTuesday.

Pointer: `frozen_pass2/rules.json#/vivah/rules/21`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: VIVAH-012. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## VIVAH-003-C01

Activity `vivah`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 6.67,86–88 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: MC marriage: no planet7from lagna orMoon (jamitra).

Pointer: `frozen_pass2/rules.json#/vivah/rules/22`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: VIVAH-003. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIVAH-003-C02

Activity `vivah`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 6.67,86–88 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: MC marriage: Mars8 disfavoured, exceptions in6.88 remain.

Pointer: `frozen_pass2/rules.json#/vivah/rules/23`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: VIVAH-003. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIVAH-003-C03

Activity `vivah`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 6.67,86–88 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: MC marriage: Venus6 disfavoured, exceptions in6.88 remain.

Pointer: `frozen_pass2/rules.json#/vivah/rules/24`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: VIVAH-003. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIVAH-003-C04

Activity `vivah`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 6.67,86–88 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: MC marriage: Moon/lagna lord not6/8, preserve6.86–88 context.

Pointer: `frozen_pass2/rules.json#/vivah/rules/25`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: VIVAH-003. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIVAH-016

Activity `vivah`; factor `ayana`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Uttarayana prescribed for the four explicitly named rites; no unlisted activity inherits it.

Pointer: `frozen_pass2/rules.json#/vivah/rules/26`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIVAH-017

Activity `vivah`; factor `paksha`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Waxing fortnight prescribed for the four explicitly named rites.

Pointer: `frozen_pass2/rules.json#/vivah/rules/27`.

Disposition: COMPLETE_CLAUSE; effect REQUIRE.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## VIVAH-018

Activity `vivah`; factor `nakshatra`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: An auspicious star required, but this sutra gives no exhaustive named-star list.

Pointer: `frozen_pass2/rules.json#/vivah/rules/28`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIVAH-019

Activity `vivah`; factor `apavada`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.4.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Some authorities allow marriage at all times; retained as a separate authorial alternative, not a cancellation of every later dosha.

Pointer: `frozen_pass2/rules.json#/vivah/rules/29`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Some-author all-time alternative, not cancellation of all later jyotisha doshas.

Exceptions: No executable exact target edge for this clause.

## VIVAH-020

Activity `vivah`; factor `regional`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.7.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Marriage must take account of high/low local and village customs; no modern state mapping is supplied.

Pointer: `frozen_pass2/rules.json#/vivah/rules/30`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIVAH-021

Activity `vivah`; factor `ritual_location`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Sankhayana Grhyasutra1.5.2; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9) — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm

Raw interpretation: These five rites performed outside the hall/house (bahih-salayam); no automatic application to unnamed rites.

Pointer: `frozen_pass2/rules.json#/vivah/rules/31`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIVAH-022

Activity `vivah`; factor `tara_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42 — https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

Raw interpretation: Same verse disapproves birth star for marriage/simanta/travel and similar auspicious acts; preserve named scope.

Pointer: `frozen_pass2/rules.json#/vivah/rules/32`.

Disposition: COMPLETE_CLAUSE; effect DISFAVOUR.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Disapproval is not silently upgraded to universal FORBID. Nuptials/marriage wording conflict retained where applicable.

Exceptions: No executable exact target edge for this clause.

## VIVAH-023

Activity `vivah`; factor `panchaka`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman MuhurthaIII printed21/PDF26 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman activity-scoped arithmetic-panchaka: avoid Roga remainder8; other panchaka families not imported. For new_job this records the source term occupation, not every hiring stage.

Pointer: `frozen_pass2/rules.json#/vivah/rules/33`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Conditional on explicit source-profile remainder assertion; source tithi-index convention unresolved. No automatic use of computed arithmetic as religiously verified panchaka.

Exceptions: No executable exact target edge for this clause.

## VIVAH-024

Activity `vivah`; factor `panchaka`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman MuhurthaIII printed21/PDF26 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman activity-scoped arithmetic-panchaka: avoid Mrityu remainder1; other panchaka families not imported. For new_job this records the source term occupation, not every hiring stage.

Pointer: `frozen_pass2/rules.json#/vivah/rules/34`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Conditional on explicit source-profile remainder assertion; source tithi-index convention unresolved. No automatic use of computed arithmetic as religiously verified panchaka.

Exceptions: No executable exact target edge for this clause.

## VIVAH-025

Activity `vivah`; factor `tara_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman MuhurthaIII printed22/PDF27 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman explicitly calls natal star inauspicious for marriage; same paragraph says nuptials favourable. The word-scope ambiguity is retained, not silently reconciled.

Pointer: `frozen_pass2/rules.json#/vivah/rules/35`.

Disposition: COMPLETE_CLAUSE; effect DISFAVOUR.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Disapproval is not silently upgraded to universal FORBID. Nuptials/marriage wording conflict retained where applicable.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-001

Activity `simantonnayana`; factor `masa`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.8–10 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Sixth or eighth pregnancy month. Month-lord strong; male sign/navamsha.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-002

Activity `simantonnayana`; factor `vara`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.8 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Guru, Ravi, Bhauma (Thu/Sun/Tue), unlike Raman.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-003

Activity `simantonnayana`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.8 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Mrigashira, Pushya, Mula, Shravana, Punarvasu, Hasta; verse also adds dhruva and Revati in later clause.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-004

Activity `simantonnayana`; factor `tithi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.8 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Reject rikta, amavasya, 12,6,8 (arka=12 in numeric context); retain Sanskrit for specialist collation.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/3`.

Disposition: PARTIAL; effect FORBID.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Rikta/amavasya residual and arka reading/context not independently collated.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-005

Activity `simantonnayana`; factor `chandra_bala`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.9 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Use woman’s Moon strength for marriage and pregnancy samskara; other works husband’s strength.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-006

Activity `simantonnayana`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.8 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Benefics kendra/trikona, malefics 3/6/11.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-007

Activity `simantonnayana`; factor `masa`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, VII pp.57–58 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Fifth or seventh month, first conception; if missed, before delivery (attributed to Shankha).

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/6`.

Disposition: EXCLUDED SOURCE BUNDLE; children: SIMANTONNAYANA-007-C01, SIMANTONNAYANA-007-C02, SIMANTONNAYANA-007-C03.

## SIMANTONNAYANA-008

Activity `simantonnayana`; factor `guru_shukra_asta`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, VII p.58 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Month predominates, so combustion can be ignored.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/7`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-009

Activity `simantonnayana`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, VII p.57 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Reject Sun/Tue/Sat; Mon/Wed/Thu/Fri good.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/8`.

Disposition: PARTIAL; effect FORBID.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Negative weekday clause complete; favourable weekday clause remains separate residual.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-010

Activity `simantonnayana`; factor `masa`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Dharmasindhu, Simantakala — https://www.transliteral.org/pages/z80512015839/view

Raw interpretation: Fourth, eighth, sixth, fifth or ninth month; terminal time birth; if not performed before delivery, rite with son in hand allowed.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/9`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-011

Activity `simantonnayana`; factor `apavada`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Dharmasindhu, Simantakala — https://www.transliteral.org/pages/z80512015839/view

Raw interpretation: Uses pumsavana factors; some extend Krishna to tenth. In difficulty allow 6,8,12,14,full moon; first 8/14/10 ghatis respectively excluded for 6/8/12. Fallback Rohini, Revati, three Uttaras; text recommends middle padas.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/10`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-012

Activity `simantonnayana`; factor `guru_shukra_asta`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

MC Samskaraprakarana5.8 commentary, Piyushadhara printed234/PDF288 — https://archive.org/details/muhurta-chintamani-kedar-datt-joshi

Raw interpretation: Piyushadhara quotes Brhaspati: Guru/Shukra combustion not a defect in month-prescribed rites; applied here in simanta commentary.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/11`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Asta exemption evidenced but no exact active atomic prohibition target; no invented edge.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-007-C01

Activity `simantonnayana`; factor `masa`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, VII pp.57–58 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman simanta in pregnancy month5 or7.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/12`.

Disposition: COMPLETE_CLAUSE; effect REQUIRE.

Parent context: SIMANTONNAYANA-007. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Pregnancy month counting/endpoints not derived. Named school remains selectable.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-007-C02

Activity `simantonnayana`; factor `other_doshas`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, VII pp.57–58 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman simanta ordained onlyfirstconception.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/13`.

Disposition: COMPLETE_CLAUSE; effect REQUIRE.

Parent context: SIMANTONNAYANA-007. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-007-C03

Activity `simantonnayana`; factor `apavada`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, VII pp.57–58 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman simanta missed prescribed month: performbefore delivery (Shankha attribution).

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/14`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: SIMANTONNAYANA-007. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-013

Activity `simantonnayana`; factor `masa`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.14.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Fourth pregnancy month.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/15`.

Disposition: COMPLETE_CLAUSE; effect REQUIRE.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Pregnancy month counting/endpoints not derived. Named school remains selectable.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-014

Activity `simantonnayana`; factor `paksha`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.14.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Waxing fortnight.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/16`.

Disposition: COMPLETE_CLAUSE; effect REQUIRE.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-015

Activity `simantonnayana`; factor `nakshatra`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.14.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Moon conjoined with a masculine star; no named-star list silently inferred.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/17`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-016

Activity `simantonnayana`; factor `regional`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.14.8; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Follow detailed guidance given by elder women whose husbands and offspring live; records ritual authority as written, not an endorsement of exclusion.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/18`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-017

Activity `simantonnayana`; factor `masa`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Apastamba Grhyasutra14.1; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm

Raw interpretation: First pregnancy, fourth month (month clause).

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/19`.

Disposition: COMPLETE_CLAUSE; effect REQUIRE.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Pregnancy month counting/endpoints not derived. Named school remains selectable.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-018

Activity `simantonnayana`; factor `other_doshas`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Apastamba Grhyasutra14.1; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm

Raw interpretation: First pregnancy (eligibility clause).

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/20`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-019

Activity `simantonnayana`; factor `masa`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Sankhayana Grhyasutra1.22.1; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9) — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm

Raw interpretation: Seventh month, first pregnancy. Month differs from Asvalayana/Apastamba fourth.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/21`.

Disposition: COMPLETE_CLAUSE; effect REQUIRE.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Pregnancy month counting/endpoints not derived. Named school remains selectable.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-020

Activity `simantonnayana`; factor `ritual_location`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Sankhayana Grhyasutra1.5.2; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9) — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm

Raw interpretation: These five rites performed outside the hall/house (bahih-salayam); no automatic application to unnamed rites.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/22`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-021

Activity `simantonnayana`; factor `masa`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

VrddhaVasisthaSamhita25.4; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed20/PDF34 — https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

Raw interpretation: After pumsavana in first pregnancy, month4/6/8 for simanta.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/23`.

Disposition: COMPLETE_CLAUSE; effect REQUIRE.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Pregnancy month counting/endpoints not derived. Named school remains selectable.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-022

Activity `simantonnayana`; factor `tara_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42 — https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

Raw interpretation: Same verse disapproves birth star for marriage/simanta/travel and similar auspicious acts; preserve named scope.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/24`.

Disposition: COMPLETE_CLAUSE; effect DISFAVOUR.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Disapproval is not silently upgraded to universal FORBID. Nuptials/marriage wording conflict retained where applicable.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-023

Activity `simantonnayana`; factor `masa`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Jyotirnibandha, unnumbered Simantonnayana section v1 quoting Narada, printed110/PDF129; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U — https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H

Raw interpretation: Quoted Narada gives simanta month4/6/8.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/25`.

Disposition: COMPLETE_CLAUSE; effect REQUIRE.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Pregnancy month counting/endpoints not derived. Named school remains selectable.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-024

Activity `simantonnayana`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Jyotirnibandha, unnumbered Simantonnayana section v1 quoting Narada, printed110/PDF129; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U — https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H

Raw interpretation: Quoted Narada excludes Tuesday for simanta.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/26`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-025

Activity `simantonnayana`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Jyotirnibandha, unnumbered Simantonnayana section v1 quoting Narada, printed110/PDF129; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U — https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H

Raw interpretation: Quoted Narada excludes Sunday for simanta.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/27`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-026

Activity `simantonnayana`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Jyotirnibandha, unnumbered Simantonnayana section v1 quoting Narada, printed110/PDF129; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U — https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H

Raw interpretation: Quoted Narada excludes Saturday for simanta.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/28`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## SIMANTONNAYANA-027

Activity `simantonnayana`; factor `paksha`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Jyotirnibandha Simantonnayana v8 quoting Kaladipika, printed110/PDF129; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U — https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H

Raw interpretation: Kaladipika quotation in simanta section prescribes bright fortnight; do not promote to direct Kaladipika-edition verification.

Pointer: `frozen_pass2/rules.json#/simantonnayana/rules/29`.

Disposition: COMPLETE_CLAUSE; effect REQUIRE.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-001

Activity `pumsavana`; factor `masa`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.10 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Third pregnancy month; previous simanta factors imported by explicit cross-reference.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-002

Activity `pumsavana`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.8–10 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Explicit previous-rule cross-reference to MC 5.8, not a modern universal list.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-003

Activity `pumsavana`; factor `masa`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Dharmasindhu, Pumsavana — https://www.transliteral.org/pages/z80512015706/view

Raw interpretation: Marathi Dharmasindhu witness: when pregnancy evident, second/fourth/sixth/eighth months, or along with simanta; every pregnancy.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-004

Activity `pumsavana`; factor `paksha`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Dharmasindhu, Pumsavana — https://www.transliteral.org/pages/z80512015706/view

Raw interpretation: Shukla fifth through Krishna fifth, excluding 4/9/14 and full moon.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-005

Activity `pumsavana`; factor `vara`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Dharmasindhu, Pumsavana — https://www.transliteral.org/pages/z80512015706/view

Raw interpretation: Sun/Tue/Thu; some books also Mon/Wed/Fri.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-006

Activity `pumsavana`; factor `nakshatra`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Dharmasindhu, Pumsavana — https://www.transliteral.org/pages/z80512015706/view

Raw interpretation: Pushya, Shravana, Hasta, Punarvasu, Mrigashira, Abhijit, Mula, Anuradha, Ashvini; priority Pushya, then Shravana, then Hasta.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-007

Activity `pumsavana`; factor `lagna`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, VII p.56 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: All except Gemini, Cancer, Virgo.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-008

Activity `pumsavana`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, VII pp.56–57 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Eighth empty; benefics kendra/trikona; Moon lagna or twelfth and Venus aspecting lagna favoured.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/7`.

Disposition: EXCLUDED SOURCE BUNDLE; children: PUMSAVANA-008-C01, PUMSAVANA-008-C02, PUMSAVANA-008-C03, PUMSAVANA-008-C04.

## PUMSAVANA-009

Activity `pumsavana`; factor `masa`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Pumsavana, named quotations — https://www.transliteral.org/pages/z130624051105/view

Raw interpretation: Jatukarnya in Prayogaparijata: second/third or with simanta; Brhaspati: third except grsti (previously delivered woman), for whom4/6/8; Yama first/second. Preserve distinctions rather than choose one month.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/8`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-010

Activity `pumsavana`; factor `vara`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Vasishtha via Jyotirnibandha — https://www.transliteral.org/pages/z130624051105/view

Raw interpretation: Jyotirnibandha quoting Vasishtha: Sunday/Tuesday/Thursday beneficial, Monday/Wednesday/Friday/Saturday adverse. Not an independently verified Vasishtha-samhita verse.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/9`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-011

Activity `pumsavana`; factor `masa`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha first-edition1948, printed56/PDF61 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Third pregnancy month when pregnancy signs evident.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/10`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-012

Activity `pumsavana`; factor `tithi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha first-edition1948, printed56/PDF61 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Reject4/6/8/9/12/14/full/new Moon for pumsavana in Raman.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/11`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-013

Activity `pumsavana`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha first-edition1948, printed56/PDF61 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Mon/Wed/Thu/Fri favourable for pumsavana in Raman; differs from MC/NS Sun/Tue/Thu.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/12`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-008-C01

Activity `pumsavana`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, VII pp.56–57 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Pumsavana: eighth house empty.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/13`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: PUMSAVANA-008. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-008-C02

Activity `pumsavana`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, VII pp.56–57 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Pumsavana: benefics in kendra or trikona.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/14`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: PUMSAVANA-008. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-008-C03

Activity `pumsavana`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, VII pp.56–57 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Pumsavana: Moon in lagna or12 favourable.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/15`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: PUMSAVANA-008. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-008-C04

Activity `pumsavana`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, VII pp.56–57 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Pumsavana: Venus aspect on lagna favourable.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/16`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: PUMSAVANA-008. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-014

Activity `pumsavana`; factor `masa`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.13.1–2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Conditional procedure if the Upanisadic rite is not studied: third pregnancy month. Preserve the conditional context, not a universal third-month override.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/17`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-015

Activity `pumsavana`; factor `nakshatra`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.13.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: The same conditional procedure selects Tishya/Pushya.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/18`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-016

Activity `pumsavana`; factor `nakshatra`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Apastamba Grhyasutra14.9; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm

Raw interpretation: When pregnancy is manifest, Tishya/Pushya star; manifest pregnancy is a prerequisite, no numerical month in root.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/19`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-017

Activity `pumsavana`; factor `masa`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33 — https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

Raw interpretation: Pumsavana when pregnancy is evident OR in the third month; root athava is retained as an alternative, not an AND.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/20`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-018

Activity `pumsavana`; factor `nakshatra`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33 — https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

Raw interpretation: Pushya OR Shravana Moon for pumsavana.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/21`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-019

Activity `pumsavana`; factor `lagna`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33 — https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

Raw interpretation: Exclude Cancer/Gemini/Virgo.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/22`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-020

Activity `pumsavana`; factor `tithi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33 — https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

Raw interpretation: Exclude rikta tithis.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/23`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-021

Activity `pumsavana`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33 — https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

Raw interpretation: Eighth house pure in pumsavana.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/24`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PUMSAVANA-022

Activity `pumsavana`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

VrddhaVasisthaSamhita25.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed19/PDF33 — https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

Raw interpretation: Mon/Wed/Thu/Fri in this witness, contrasting MC Sun/Tue/Thu.

Pointer: `frozen_pass2/rules.json#/pumsavana/rules/25`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GARBHADHANA-001

Activity `garbhadhana`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.5–7 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Three Uttaras, Mrigashira, Hasta, Anuradha, Rohini, Swati, Shravana, Dhanishtha, Shatabhisha good; Chitra/Punarvasu/Pushya/Ashvini middling.

Pointer: `frozen_pass2/rules.json#/garbhadhana/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GARBHADHANA-002

Activity `garbhadhana`; factor `tithi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.5–7 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Avoid bhadra,6,parva,rikta, sandhya, first four menstrual nights.

Pointer: `frozen_pass2/rules.json#/garbhadhana/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GARBHADHANA-003

Activity `garbhadhana`; factor `vara`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.6 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Reject Tue/Sun/Sat.

Pointer: `frozen_pass2/rules.json#/garbhadhana/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GARBHADHANA-004

Activity `garbhadhana`; factor `eclipses`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.5–6 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Eclipse days, vyatipata, vaidhriti, first half parigha, parents’ shraddha day, day-time, gandanta and birth/eighth star exclusions.

Pointer: `frozen_pass2/rules.json#/garbhadhana/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GARBHADHANA-005

Activity `garbhadhana`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.7 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Benefics kendra/trikona, malefics 3/6/11; male-planet-aspected lagna, Moon odd navamsha, even night.

Pointer: `frozen_pass2/rules.json#/garbhadhana/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GARBHADHANA-006

Activity `garbhadhana`; factor `sequence`; source_class `shruti`; supplied verification `P`; independent primary verification **false**.

BrhadaranyakaUpanisad6.4.13; Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958 and TITUS; scan not collated here — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/4_upa/brup___u.htm

Raw interpretation: Ritual bathing after three nights from onset of menstruation in conception-rite context; historical prescription, not a claim about fertility timing.

Pointer: `frozen_pass2/rules.json#/garbhadhana/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GARBHADHANA-007

Activity `garbhadhana`; factor `time_of_day`; source_class `shruti`; supplied verification `P`; independent primary verification **false**.

BrhadaranyakaUpanisad6.4.19; Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958 and TITUS; scan not collated here — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/4_upa/brup___u.htm

Raw interpretation: Preliminary cooked-offering performed early in the morning in this conception rite; not a general hora whitelist.

Pointer: `frozen_pass2/rules.json#/garbhadhana/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## JATAKARMA-001

Activity `jatakarma`; factor `masa`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.11 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Jatakarma and related rites on 11th/12th day in this compressed passage; precise scope of adi must be checked in commentary.

Pointer: `frozen_pass2/rules.json#/jatakarma/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## JATAKARMA-002

Activity `jatakarma`; factor `tithi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.11 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Parva and rikta excluded in 5.11; auspicious day and mridu/dhruva/kshipra stars.

Pointer: `frozen_pass2/rules.json#/jatakarma/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## JATAKARMA-003

Activity `jatakarma`; factor `apavada`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Jatakarma — https://www.transliteral.org/pages/z130624051529/view

Raw interpretation: Birth-time rite and ritual-impurity handling must be separated from postponed rite. This section contains birth-triggered purification and delayed performance conditions; not a blanket auspicious-day scheduler.

Pointer: `frozen_pass2/rules.json#/jatakarma/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## JATAKARMA-004

Activity `jatakarma`; factor `apavada`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Dharmasindhu, Jatakarma-samskara-vidhi — https://www.transliteral.org/pages/z80512021020/view

Raw interpretation: If father under Jyotishtoma diksha, defer until avabhrtha; some defer under death impurity until it ends; immediate purification for birth impurity.

Pointer: `frozen_pass2/rules.json#/jatakarma/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## JATAKARMA-005

Activity `jatakarma`; factor `sequence`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.15.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: At birth, before handling by others; historical rite only, no neonatal feeding advice.

Pointer: `frozen_pass2/rules.json#/jatakarma/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## JATAKARMA-006

Activity `jatakarma`; factor `sequence`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Manusmrti2.29; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992) — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_manusmRti.htm

Raw interpretation: Jatakarma before nabhivardhana (cord-cutting); historical ritual relation, not clinical management.

Pointer: `frozen_pass2/rules.json#/jatakarma/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## JATAKARMA-007

Activity `jatakarma`; factor `sequence`; source_class `shruti`; supplied verification `P`; independent primary verification **false**.

BrhadaranyakaUpanisad6.4.24; Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958 and TITUS; scan not collated here — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/4_upa/brup___u.htm

Raw interpretation: Birth triggers lighting the fire and offering while holding the newborn; historical household rite, not neonatal clinical advice.

Pointer: `frozen_pass2/rules.json#/jatakarma/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## JATAKARMA-008

Activity `jatakarma`; factor `procedure`; source_class `shruti`; supplied verification `P`; independent primary verification **false**.

BrhadaranyakaUpanisad6.4.25; Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958 and TITUS; scan not collated here — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/4_upa/brup___u.htm

Raw interpretation: Speak vak three times close to right ear in birth-rite sequence; no planetary election supplied.

Pointer: `frozen_pass2/rules.json#/jatakarma/rules/7`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CHHATHI_SHASHTHI_PUJA-001

Activity `chhathi_shashthi_puja`; factor `event_relative_day`; source_class `purana`; supplied verification `P`; independent primary verification **false**.

Brahmavaivartapurana Prakrtikhanda2.43.46; typed Satsangdhara edition unspecified — https://www.satsangdhara.net/brahmaV/adhyaya-02-43.htm

Raw interpretation: Neonatal worship in the lying-in room on the sixth day; this passage is event-relative, not lunar tithi6.

Pointer: `frozen_pass2/rules.json#/chhathi_shashthi_puja/rules/0`.

Disposition: COMPLETE_CLAUSE; effect REQUIRE.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Birth-inclusive/sunrise counting UNKNOWN; input is an explicitly supplied ordinal. Location/procedure not folded into a day-only check.

Exceptions: No executable exact target edge for this clause.

## CHHATHI_SHASHTHI_PUJA-002

Activity `chhathi_shashthi_puja`; factor `event_relative_day`; source_class `purana`; supplied verification `P`; independent primary verification **false**.

Brahmavaivartapurana2.43.46 — https://www.satsangdhara.net/brahmaV/adhyaya-02-43.htm

Raw interpretation: The same verse also prescribes worship on the twenty-first day; distinct event from neonatal sixth-day worship.

Pointer: `frozen_pass2/rules.json#/chhathi_shashthi_puja/rules/1`.

Disposition: COMPLETE_CLAUSE; effect REQUIRE.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## CHHATHI_SHASHTHI_PUJA-003

Activity `chhathi_shashthi_puja`; factor `tithi`; source_class `purana`; supplied verification `P`; independent primary verification **false**.

Brahmavaivartapurana2.43.45 — https://www.satsangdhara.net/brahmaV/adhyaya-02-43.htm

Raw interpretation: Monthly Shukla Shashthi festival is separately prescribed; do not transfer this lunar-tithi condition to the neonatal sixth-day clause.

Pointer: `frozen_pass2/rules.json#/chhathi_shashthi_puja/rules/2`.

Disposition: COMPLETE_CLAUSE; effect REQUIRE.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## CHHATHI_SHASHTHI_PUJA-004

Activity `chhathi_shashthi_puja`; factor `event_relative_day`; source_class `purana`; supplied verification `P`; independent primary verification **false**.

Devibhagavatapurana9.46.46–47; typed Satsangdhara edition unspecified — https://satsangdhara.net/devi/devi09-46.htm

Raw interpretation: Independent named-work witness also places neonatal worship on day6; textual parallel does not establish independent transmission.

Pointer: `frozen_pass2/rules.json#/chhathi_shashthi_puja/rules/3`.

Disposition: COMPLETE_CLAUSE; effect REQUIRE.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Birth-inclusive/sunrise counting UNKNOWN; input is an explicitly supplied ordinal. Location/procedure not folded into a day-only check.

Exceptions: No executable exact target edge for this clause.

## CHHATHI_SHASHTHI_PUJA-005

Activity `chhathi_shashthi_puja`; factor `event_relative_day`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Baudhayaniya Brahmakarmasamuccaya, Samskarakanda21, opening/procedure; typed witness, print edition U — https://vishvasa.github.io/vedAH_yajuH/taittirIyam/sUtram/baudhAyanaH/gRhyam/paddhatiH/brahma-karma-samuchchayaH/2_saMskArakANDam/21_ShaShThIpUjA/

Raw interpretation: Baudhayaniya Brahmakarmasamuccaya allows the sixth OR seventh birth-relative day according to custom; this is a later paddhati, not a direct Baudhayana Grhyasutra verse.

Pointer: `frozen_pass2/rules.json#/chhathi_shashthi_puja/rules/4`.

Disposition: COMPLETE_CLAUSE; effect ALLOW.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: ALLOW is birth-relative-day permission only, not full puja/muhurta approval. Selected custom must be supplied; no automatic day6/day7 choice.

Exceptions: No executable exact target edge for this clause.

## CHHATHI_SHASHTHI_PUJA-006

Activity `chhathi_shashthi_puja`; factor `time_of_day`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Brahmakarmasamuccaya Samskarakanda21 procedure — https://vishvasa.github.io/vedAH_yajuH/taittirIyam/sUtram/baudhAyanaH/gRhyam/paddhatiH/brahma-karma-samuchchayaH/2_saMskArakANDam/21_ShaShThIpUjA/

Raw interpretation: Brahmakarmasamuccaya procedure prescribes the first yama of night; numerical definition of yama not supplied here.

Pointer: `frozen_pass2/rules.json#/chhathi_shashthi_puja/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: First night yama lacks numerical duration/endpoints; no clock conversion.

Exceptions: No executable exact target edge for this clause.

## CHHATHI_SHASHTHI_PUJA-007

Activity `chhathi_shashthi_puja`; factor `apavada`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

Drik Shashthi-puja note; modern Hindi webpage — https://www.drikpanchang.com/shubh-dates/sanskara/shashthi-puja/shashthi-puja-dates.html?lang=hi

Raw interpretation: Drik explicitly says no special muhurta is required because this is performed on the sixth birth-relative day. This is modern guidance; do not invent planetary exemptions attributed to the Purana.

Pointer: `frozen_pass2/rules.json#/chhathi_shashthi_puja/rules/6`.

Disposition: COMPLETE_CLAUSE; effect EXEMPTION_DECLARATION.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No-special-muhurta guidance retained; no exact planetary ban targets supplied, so no global cancellation edge.

Exceptions: No executable exact target edge for this clause.

## CHHATHI_SHASHTHI_PUJA-008

Activity `chhathi_shashthi_puja`; factor `ritual_location`; source_class `purana`; supplied verification `P`; independent primary verification **false**.

Brahmavaivartapurana2.43.46; typed edition unspecified — https://www.satsangdhara.net/brahmaV/adhyaya-02-43.htm

Raw interpretation: Neonatal rite in the lying-in room (location clause separate from day6).

Pointer: `frozen_pass2/rules.json#/chhathi_shashthi_puja/rules/7`.

Disposition: COMPLETE_CLAUSE; effect REQUIRE.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## CHHATHI_SHASHTHI_PUJA-009

Activity `chhathi_shashthi_puja`; factor `procedure`; source_class `purana`; supplied verification `P`; independent primary verification **false**.

Brahmavaivartapurana2.43.49 — https://www.satsangdhara.net/brahmaV/adhyaya-02-43.htm

Raw interpretation: Puja representation may be on salagrama, pot, banyan base OR a wall doll; alternatives preserved, not jointly required.

Pointer: `frozen_pass2/rules.json#/chhathi_shashthi_puja/rules/8`.

Disposition: COMPLETE_CLAUSE; effect ALLOW.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: ALLOW is representation-alternative permission only; no date approval.

Exceptions: No executable exact target edge for this clause.

## CHHATHI_SHASHTHI_PUJA-010

Activity `chhathi_shashthi_puja`; factor `time_of_day`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Brahmakarmasamuccaya Samskarakanda21 quoting Samskararatnamala; typed witness, print edition U — https://vishvasa.github.io/vedAH_yajuH/taittirIyam/sUtram/baudhAyanaH/gRhyam/paddhatiH/brahma-karma-samuchchayaH/2_saMskArakANDam/21_ShaShThIpUjA/

Raw interpretation: Samskararatnamala quotation gives pradosha worship; mediated witness only, not direct verification of that quoted work.

Pointer: `frozen_pass2/rules.json#/chhathi_shashthi_puja/rules/9`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Pradosha span/endpoints unknown; mediated quotation only.

Exceptions: No executable exact target edge for this clause.

## CHHATHI_SHASHTHI_PUJA-011

Activity `chhathi_shashthi_puja`; factor `deity`; source_class `purana`; supplied verification `P`; independent primary verification **false**.

Brahmavaivartapurana2.43.4–6; typed edition U — https://www.satsangdhara.net/brahmaV/adhyaya-02-43.htm

Raw interpretation: Purana identifies Shashthi as Devaseṇa, wife of Skanda; preserve named identity without harmonizing with modern Katyayani description.

Pointer: `frozen_pass2/rules.json#/chhathi_shashthi_puja/rules/10`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Deity identity is evidence, not a timing predicate; Devaseṇa preserved.

Exceptions: No executable exact target edge for this clause.

## CHHATHI_SHASHTHI_PUJA-012

Activity `chhathi_shashthi_puja`; factor `deity`; source_class `custom`; supplied verification `P`; independent primary verification **false**.

Drik Shashthi-puja Hindi note; modern witness — https://www.drikpanchang.com/shubh-dates/sanskara/shashthi-puja/shashthi-puja-dates.html?lang=hi

Raw interpretation: Drik modern ritual account identifies deity as Katyayani/sixth Durga; this is a modern documented custom-account, not direct Purana evidence.

Pointer: `frozen_pass2/rules.json#/chhathi_shashthi_puja/rules/11`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Modern Katyayani identity is an explicit alternative, not harmonized.

Exceptions: No executable exact target edge for this clause.

## NAMKARANA-001

Activity `namkarana`; factor `masa`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Dharmasindhu, Namakarana — https://www.transliteral.org/pages/z80517015359/view

Raw interpretation: Main time: Brahmana 12th or 11th day (some 10th); Kshatriya/Vaishya 13th/16th; Shudra 22nd day or month. Secondary times month/100 days/year stated. These are historical source categories, not recommended discrimination.

Pointer: `frozen_pass2/rules.json#/namkarana/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NAMKARANA-002

Activity `namkarana`; factor `apavada`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Dharmasindhu, Namakarana — https://www.transliteral.org/pages/z80517015359/view

Raw interpretation: At main prescribed time auspicious tithi/nakshatra/chandrabala need not be checked; after it, check. Yet vaidhriti/vyatipata/sankranti/eclipse/amavasya/bhadra prohibited even at main time. Adhika and Guru/Shukra asta no defect. Afternoon/night prohibited.

Pointer: `frozen_pass2/rules.json#/namkarana/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NAMKARANA-003

Activity `namkarana`; factor `vara`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Dharmasindhu, Namakarana — https://www.transliteral.org/pages/z80517015359/view

Raw interpretation: Mon/Wed/Thu/Fri for postponed performance.

Pointer: `frozen_pass2/rules.json#/namkarana/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NAMKARANA-004

Activity `namkarana`; factor `nakshatra`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Dharmasindhu, Namakarana — https://www.transliteral.org/pages/z80517015359/view

Raw interpretation: Ashvini, three Uttaras, Rohini, Mrigashira, Punarvasu, Pushya, Hasta, Swati, Anuradha, Shravana, Dhanishtha, Shatabhisha, Revati.

Pointer: `frozen_pass2/rules.json#/namkarana/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NAMKARANA-005

Activity `namkarana`; factor `lagna`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Dharmasindhu, Namakarana — https://www.transliteral.org/pages/z80517015359/view

Raw interpretation: Taurus/Leo/Scorpio recommended.

Pointer: `frozen_pass2/rules.json#/namkarana/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NAMKARANA-006

Activity `namkarana`; factor `masa`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, VIII pp.58–59 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: 10th,12th,16th day; otherwise auspicious day.

Pointer: `frozen_pass2/rules.json#/namkarana/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NAMKARANA-007

Activity `namkarana`; factor `tithi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha first-edition1948, printed58/PDF63 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman naming rejects4/6/8/9/12/14/full/new Moon.

Pointer: `frozen_pass2/rules.json#/namkarana/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NAMKARANA-008

Activity `namkarana`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha first-edition1948, printed58/PDF63 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman naming requires eighth house unoccupied.

Pointer: `frozen_pass2/rules.json#/namkarana/rules/7`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NAMKARANA-009

Activity `namkarana`; factor `procedure`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.15.4; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: A name is assigned in the birth-rite sequence; do not confuse this with a universally mandated public naming date.

Pointer: `frozen_pass2/rules.json#/namkarana/rules/8`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NAMKARANA-010

Activity `namkarana`; factor `procedure`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.15.4–5; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Male name may have two OR four syllables; alternatives not cumulative.

Pointer: `frozen_pass2/rules.json#/namkarana/rules/9`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NAMKARANA-011

Activity `namkarana`; factor `procedure`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Apastamba Grhyasutra15.2; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm

Raw interpretation: Birth-star name is declared at birth.

Pointer: `frozen_pass2/rules.json#/namkarana/rules/10`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NAMKARANA-012

Activity `namkarana`; factor `procedure`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Apastamba Grhyasutra15.3; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm

Raw interpretation: Birth-star name is secret.

Pointer: `frozen_pass2/rules.json#/namkarana/rules/11`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NAMKARANA-013

Activity `namkarana`; factor `event_relative_day`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Apastamba Grhyasutra15.8; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm

Raw interpretation: Public naming on tenth day after mother rises and bathes; retain procedure condition.

Pointer: `frozen_pass2/rules.json#/namkarana/rules/12`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NAMKARANA-014

Activity `namkarana`; factor `event_relative_day`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Manusmrti2.30; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992) — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_manusmRti.htm

Raw interpretation: Naming tenth OR twelfth day; auspicious tithi/muhurta/star alternatives in second half not normalized as universal hard AND.

Pointer: `frozen_pass2/rules.json#/namkarana/rules/13`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NAMKARANA-015

Activity `namkarana`; factor `procedure`; source_class `shruti`; supplied verification `P`; independent primary verification **false**.

BrhadaranyakaUpanisad6.4.26; Kanva recension, GRETIL SanskritNet root extracted from Sankara-commented text; checked by editors against Limaye/Vadekar, EighteenPrincipalUpanisadsI,Poona1958 and TITUS; scan not collated here — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/4_upa/brup___u.htm

Raw interpretation: Secret birth-rite name Veda; distinct from later public name and not a conflicting10/12-day public ceremony rule.

Pointer: `frozen_pass2/rules.json#/namkarana/rules/14`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NISHKRAMANA-001

Activity `nishkramana`; factor `masa`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.15 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Fourth month or twelfth day; use travel times by explicit cross-reference.

Pointer: `frozen_pass2/rules.json#/nishkramana/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NISHKRAMANA-002

Activity `nishkramana`; factor `masa`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Nishkramana, Yama / Vyasa / Madanaratna — https://www.transliteral.org/pages/z130710000944/view

Raw interpretation: Jyotirnibandha quoting Yama: third/fourth month; Sun sight in third, Moon in fourth. Madanaratna permits at annaprashana.

Pointer: `frozen_pass2/rules.json#/nishkramana/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NISHKRAMANA-003

Activity `nishkramana`; factor `nakshatra`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Vyasa — https://www.transliteral.org/pages/z130710000944/view

Raw interpretation: Anuradha, Pushya, Punarvasu, Ashvini, Revati, Hasta, Jyeshtha, Mrigashira; favourable tara and Moon.

Pointer: `frozen_pass2/rules.json#/nishkramana/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NISHKRAMANA-004

Activity `nishkramana`; factor `vara`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Vyasa — https://www.transliteral.org/pages/z130710000944/view

Raw interpretation: Wed/Thu/Fri; no rikta; lagna benefic-aspected. Sanskrit sign string includes mrgari; Marathi rendering only Virgo/Aquarius/Libra/Leo; exact sign parsing U.

Pointer: `frozen_pass2/rules.json#/nishkramana/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NISHKRAMANA-005

Activity `nishkramana`; factor `masa`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Manusmrti2.34; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992) — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_manusmRti.htm

Raw interpretation: Fourth month for infant leaving the house.

Pointer: `frozen_pass2/rules.json#/nishkramana/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-001

Activity `annaprashana`; factor `masa`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.17–18 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Boys even months beginning sixth; girls odd months beginning fifth.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-002

Activity `annaprashana`; factor `tithi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.17 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Exclude rikta,nanda,8,amavasya,dvadashi.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/1`.

Disposition: EXCLUDED SOURCE BUNDLE; children: ANNAPRASHANA-002-C01, ANNAPRASHANA-002-C02, ANNAPRASHANA-002-C03.

## ANNAPRASHANA-003

Activity `annaprashana`; factor `vara`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.17 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Exclude Sat/Tue/Sun.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-004

Activity `annaprashana`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.17–18 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Dhruva,mridu,laghu,chara. Some reject Anuradha/Shatabhisha/Swati/birth-star; this is explicitly some authors, not consensus.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-005

Activity `annaprashana`; factor `lagna`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.17 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Avoid birth-lagna’s eighth (including amsha), Pisces/Aries/Scorpio.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-006

Activity `annaprashana`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.18 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Tenth empty; benefics kendra/trikona/third, malefics 3/6/11; Moon not 1/6/8.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-007

Activity `annaprashana`; factor `masa`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Annaprashana — https://www.transliteral.org/pages/z130710001733/view

Raw interpretation: Narada in Parijata: solar sixth, or eighth/ninth/tenth/twelfth or completed year. Laugakshi permits after teeth; Shankha half-year/year. Jyotirnibandha: boys sixth/eighth, girls fifth/seventh.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-008

Activity `annaprashana`; factor `tara_bala`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Vasishtha — https://www.transliteral.org/pages/z130710001733/view

Raw interpretation: Vasishtha quoted: birth-star favourable for annaprashana, upanayana, coronation; unfavourable marriage/simanta/travel. Direct conflict with MC some-authors restriction.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/7`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-009

Activity `annaprashana`; factor `guru_shukra_asta`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, VIII p.60 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Month is most important; combustion ignored.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/8`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-010

Activity `annaprashana`; factor `masa`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha first-edition1948, printed59/PDF64 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman first food months6/8/9/12.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/9`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-011

Activity `annaprashana`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha first-edition1948, printed59/PDF64 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman first food requires tenth house unoccupied.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/10`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-002-C01

Activity `annaprashana`; factor `tithi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.17 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: MC annaprashana rejectsrikta4/9/14.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/11`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: ANNAPRASHANA-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-002-C02

Activity `annaprashana`; factor `tithi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.17 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: MC annaprashana rejectsnanda; exactscopeconflictswithMarathipratipadaglossa andrequirescommentary.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/12`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: ANNAPRASHANA-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-002-C03

Activity `annaprashana`; factor `tithi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.17 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: MC annaprashana rejects8/amavasya/dvadashi.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/13`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: ANNAPRASHANA-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-012

Activity `annaprashana`; factor `masa`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.16.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Sixth month.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/14`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-013

Activity `annaprashana`; factor `other_doshas`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.16.6; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Same ritual procedure for a girl; sutra does not establish an odd-month rule.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/15`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-014

Activity `annaprashana`; factor `masa`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Apastamba Grhyasutra16.1; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm

Raw interpretation: Sixth month counted from birth.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/16`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-015

Activity `annaprashana`; factor `masa`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Sankhayana Grhyasutra1.27.1; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9) — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm

Raw interpretation: Sixth month.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/17`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-016

Activity `annaprashana`; factor `masa`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Manusmrti2.34; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992) — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_manusmRti.htm

Raw interpretation: Sixth month; family auspicious custom is explicitly acknowledged in same verse.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/18`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-017

Activity `annaprashana`; factor `masa`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

VrddhaVasisthaSamhita27.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed27/PDF41 — https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

Raw interpretation: Even month from sixth OR after a year, for boys; keep timing alternatives rather than automatic intersection with all named-month lists.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/19`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-018

Activity `annaprashana`; factor `masa`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

VrddhaVasisthaSamhita27.1; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed27/PDF41 — https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

Raw interpretation: Odd months prescribed for girls.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/20`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-019

Activity `annaprashana`; factor `tara_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42 — https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

Raw interpretation: Birth star favourable in the four explicitly named rites (annabhukti/chaula/vratabandha/coronation).

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/21`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ANNAPRASHANA-020

Activity `annaprashana`; factor `tara_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman MuhurthaIII printed22/PDF27 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman lists first feeding/upanayana/coronation/land buying/alphabet learning/sacrifices as favourable at natal star; this record applies only to its named activity, not every event called auspicious.

Pointer: `frozen_pass2/rules.json#/annaprashana/rules/22`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-001

Activity `mundan_chudakarana`; factor `masa`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.29 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Odd years from third; avoid Chaitra; uttarayana.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-002

Activity `mundan_chudakarana`; factor `vara`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.29 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Wed/Mon/Fri/Thu; favourable matching lagna and amsha.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-003

Activity `mundan_chudakarana`; factor `tithi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.29 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Avoid 8,12,rikta,pratipada,6,parva.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-004

Activity `mundan_chudakarana`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.29 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Mridu/chara/laghu with Jyeshtha, but not Anuradha; not birth star.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-005

Activity `mundan_chudakarana`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.29–30 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Avoid natal-lagna eighth; eighth empty; malefics 3/6/11.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-006

Activity `mundan_chudakarana`; factor `apavada`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.31–33 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Mother pregnancy beyond fifth month prohibits for young child; older than fifth year allowed; menstruating/puerperal mother prohibition. Taradosha can be mitigated by Moon strength under 5.32.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-007

Activity `mundan_chudakarana`; factor `masa`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Dharmasindhu, Atha chaulam — https://www.transliteral.org/pages/z80513225817/view

Raw interpretation: From birth or conception: first/second/third/fifth year or with upanayana per family custom; Magha/Phalguna/Vaishakha/Jyeshtha; no birth month or adhika; eldest not Jyeshtha.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-008

Activity `mundan_chudakarana`; factor `paksha`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Dharmasindhu, Atha chaulam — https://www.transliteral.org/pages/z80513225817/view

Raw interpretation: Shukla good; Krishna except last three tithis.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/7`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-009

Activity `mundan_chudakarana`; factor `tithi`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Dharmasindhu, Atha chaulam — https://www.transliteral.org/pages/z80513225817/view

Raw interpretation: 2,3,5,7,10,11,13 recommended.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/8`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-010

Activity `mundan_chudakarana`; factor `ayana`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Uttarayana prescribed for the four explicitly named rites; no unlisted activity inherits it.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/9`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-011

Activity `mundan_chudakarana`; factor `paksha`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Waxing fortnight prescribed for the four explicitly named rites.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/10`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-012

Activity `mundan_chudakarana`; factor `nakshatra`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: An auspicious star required, but this sutra gives no exhaustive named-star list.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/11`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-013

Activity `mundan_chudakarana`; factor `age`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.17.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Third year OR according to family custom.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/12`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-014

Activity `mundan_chudakarana`; factor `regional`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.17.18; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Arrange hair according to family custom.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/13`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-015

Activity `mundan_chudakarana`; factor `age`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Apastamba Grhyasutra16.3; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm

Raw interpretation: Third year counted from birth.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/14`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-016

Activity `mundan_chudakarana`; factor `nakshatra`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Apastamba Grhyasutra16.3; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm

Raw interpretation: Punarvasu for caula.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/15`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-017

Activity `mundan_chudakarana`; factor `regional`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Apastamba Grhyasutra16.6–7; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm

Raw interpretation: Hair arrangement according to family practice, root following Rshi-pattern clause.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/16`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-018

Activity `mundan_chudakarana`; factor `ritual_location`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Sankhayana Grhyasutra1.5.2; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9) — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm

Raw interpretation: These five rites performed outside the hall/house (bahih-salayam); no automatic application to unnamed rites.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/17`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-019

Activity `mundan_chudakarana`; factor `age`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Manusmrti2.35; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992) — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_manusmRti.htm

Raw interpretation: First OR third year for the named dvijati population; the verse cites sruti but remains direct Smriti evidence here.

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/18`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MUNDAN_CHUDAKARANA-020

Activity `mundan_chudakarana`; factor `tara_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42 — https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

Raw interpretation: Birth star favourable in the four explicitly named rites (annabhukti/chaula/vratabandha/coronation).

Pointer: `frozen_pass2/rules.json#/mundan_chudakarana/rules/19`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KARNAVEDHA-001

Activity `karnavedha`; factor `masa`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.24 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: 6th/7th/8th month or odd year; day 12/16 alternative. Avoid Chaitra/Pausha/avama, Hari-sleep, birth month, even year.

Pointer: `frozen_pass2/rules.json#/karnavedha/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KARNAVEDHA-002

Activity `karnavedha`; factor `vara`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.24 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Wed/Thu/Fri/Mon.

Pointer: `frozen_pass2/rules.json#/karnavedha/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KARNAVEDHA-003

Activity `karnavedha`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.24 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Shravana,Dhanishtha,Punarvasu,mridu,laghu; birth star excluded.

Pointer: `frozen_pass2/rules.json#/karnavedha/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KARNAVEDHA-004

Activity `karnavedha`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.25 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Eighth clear, benefics kendra/trikona/3/11, malefics3/6/11; Jupiter lagna especially good.

Pointer: `frozen_pass2/rules.json#/karnavedha/rules/3`.

Disposition: EXCLUDED SOURCE BUNDLE; children: KARNAVEDHA-004-C01, KARNAVEDHA-004-C02, KARNAVEDHA-004-C03, KARNAVEDHA-004-C04.

## KARNAVEDHA-005

Activity `karnavedha`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

BS 99.6 and apparatus at 97 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm

Raw interpretation: GRETIL base at 99.6: Pushya,Mrigashira,Chitra,Shravana,Revati; variant parallel at Kern 98.17 has similar text. Do not duplicate as independent authorities.

Pointer: `frozen_pass2/rules.json#/karnavedha/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KARNAVEDHA-006

Activity `karnavedha`; factor `time_of_day`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha first-edition1948, printed60/PDF65 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman ear boring allows forenoon or afternoon, never night.

Pointer: `frozen_pass2/rules.json#/karnavedha/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KARNAVEDHA-004-C01

Activity `karnavedha`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.25 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: MC karnavedha eighthclear.

Pointer: `frozen_pass2/rules.json#/karnavedha/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: KARNAVEDHA-004. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KARNAVEDHA-004-C02

Activity `karnavedha`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.25 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: MC karnavedha beneficskendra/trikona/3/11.

Pointer: `frozen_pass2/rules.json#/karnavedha/rules/7`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: KARNAVEDHA-004. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KARNAVEDHA-004-C03

Activity `karnavedha`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.25 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: MC karnavedha malefics3/6/11.

Pointer: `frozen_pass2/rules.json#/karnavedha/rules/8`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: KARNAVEDHA-004. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KARNAVEDHA-004-C04

Activity `karnavedha`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.25 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: MC karnavedha Jupiterlagnaespeciallygood.

Pointer: `frozen_pass2/rules.json#/karnavedha/rules/9`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: KARNAVEDHA-004. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIDYARAMBHA-001

Activity `vidyarambha`; factor `masa`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.37 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Fifth year, Sun north; worship Ganesh,Vishnu,Sarasvati,Lakshmi.

Pointer: `frozen_pass2/rules.json#/vidyarambha/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIDYARAMBHA-002

Activity `vidyarambha`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.37 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Laghu,Shravana,Swati,Revati,Punarvasu,Ardra,Chitra,Anuradha.

Pointer: `frozen_pass2/rules.json#/vidyarambha/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIDYARAMBHA-003

Activity `vidyarambha`; factor `lagna`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.37 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Auspicious non-movable lagna. Exact tithi cryptogram left U rather than guessed.

Pointer: `frozen_pass2/rules.json#/vidyarambha/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIDYARAMBHA-004

Activity `vidyarambha`; factor `masa`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Vidyarambha — https://www.transliteral.org/pages/z130726001917/view

Raw interpretation: Nrsimha in Madanaratna: fifth year, uttarayana, exclude Kumbha month.

Pointer: `frozen_pass2/rules.json#/vidyarambha/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIDYARAMBHA-005

Activity `vidyarambha`; factor `tithi`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Shridhara / Dipika — https://www.transliteral.org/pages/z130726001917/view

Raw interpretation: Shridhara: exclude1,rikta,6,8; full Moon strength, fixed or dual sign, eighth clear. Avoid Tue/Sat weekday, sign and amsha. Dipika excludes rainy season and anadhyaya.

Pointer: `frozen_pass2/rules.json#/vidyarambha/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VIDYARAMBHA-006

Activity `vidyarambha`; factor `tara_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman MuhurthaIII printed22/PDF27 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman lists first feeding/upanayana/coronation/land buying/alphabet learning/sacrifices as favourable at natal star; this record applies only to its named activity, not every event called auspicious.

Pointer: `frozen_pass2/rules.json#/vidyarambha/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-001

Activity `upanayana`; factor `masa`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.39 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Brahmana8th or5th, Kshatriya6th/11th, Vaishya8th/12th from conception or birth; twice stated age is secondary limit. Preserve historical social scope as source metadata.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-002

Activity `upanayana`; factor `tithi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.40 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: 2,3,5,11,12,10; Krishna first third permitted; not afternoon.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-003

Activity `upanayana`; factor `vara`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.40,48 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Sun/Wed/Thu/Fri/Mon in 5.40. Saturday/night/afternoon/pradosha/anadhyaya prohibitions 5.48.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-004

Activity `upanayana`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.40 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Kshipra,dhruva,Ashlesha,chara,Mula,mridu,three Purvas,Ardra. Keep this broad MC list distinct from modern restricted lists.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-005

Activity `upanayana`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.41–47 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Benefics not6/8/12; malefics3/6/11; Venus/Moon not12; malefics not1/5/8; full Moon Taurus/Cancer lagna allowed. Jupiter dignity exception for 4/8/12 from natal Moon.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-006

Activity `upanayana`; factor `tara_bala`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.45 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Birth star/month/lagna expressly favourable for specified first-born Brahmana case; other categories not first-born in 5.45.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-007

Activity `upanayana`; factor `apavada`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.56 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Anadhyaya/utpata arising after brahmaudana preparation / commencement can continue after shanti.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-008

Activity `upanayana`; factor `tithi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, VIII pp.64–65 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Printed p64: Shukla2/3/5/7/10/13 and Krishna1/2/3 auspicious; reject4/8/9/11/12/14/full/new Moon. Some favour13;14 allowed if boy above prescribed age. First-pass OCR interpretation includingShukla6 was wrong.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/7`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-009

Activity `upanayana`; factor `time_of_day`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha first-edition1948, printed65/PDF68 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman upanayana before noon.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/8`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-010

Activity `upanayana`; factor `ayana`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Uttarayana prescribed for the four explicitly named rites; no unlisted activity inherits it.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/9`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-011

Activity `upanayana`; factor `paksha`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Waxing fortnight prescribed for the four explicitly named rites.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/10`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-012

Activity `upanayana`; factor `nakshatra`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: An auspicious star required, but this sutra gives no exhaustive named-star list.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/11`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-013

Activity `upanayana`; factor `age`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.19.1–2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Brahmana eighth year, with conception-eighth alternative; birth/conception anchors remain explicit. Historical social scope not normative.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/12`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-014

Activity `upanayana`; factor `ritual_location`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.20.2; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Teacher stands north of the fire facing east.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/13`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-015

Activity `upanayana`; factor `ritual_location`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.20.3; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Pupil stands east of the fire facing west (paired with teacher position).

Pointer: `frozen_pass2/rules.json#/upanayana/rules/14`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-016

Activity `upanayana`; factor `ritual_location`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Sankhayana Grhyasutra1.5.2; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9) — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm

Raw interpretation: These five rites performed outside the hall/house (bahih-salayam); no automatic application to unnamed rites.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/15`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-017

Activity `upanayana`; factor `age`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Manusmrti2.36; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992) — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_manusmRti.htm

Raw interpretation: Brahmana eighth year from conception; historical social scope, not current inclusion policy.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/16`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-018

Activity `upanayana`; factor `age`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Manusmrti2.36; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992) — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_manusmRti.htm

Raw interpretation: Kshatriya eleventh year from conception, historical scope.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/17`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-019

Activity `upanayana`; factor `age`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Manusmrti2.36; GRETIL Yano/Ikari, Kulluka base (Shastri1983 compared Sastri/Nene1982), Medhatithi variants (Calcutta1967/Jha1992) — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_manusmRti.htm

Raw interpretation: Vaishya twelfth year from conception, historical scope.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/18`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-020

Activity `upanayana`; factor `age`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

BaudhayanaDharmasutra1.2.3.7–9; GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/sutra/baudhd_u.htm

Raw interpretation: Year count begins at conception; eighth for Brahmana,11thKshatriya,12thVaishya (latter numerical readings are context expansion of next two sutras). Historical social scope retained, not endorsed.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/19`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-021

Activity `upanayana`; factor `ritu`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

BaudhayanaDharmasutra1.2.3.10; GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/sutra/baudhd_u.htm

Raw interpretation: Initiation season spring for historically scoped Brahmana, according to sequential mapping in the sutra.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/20`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-022

Activity `upanayana`; factor `ritu`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

BaudhayanaDharmasutra1.2.3.10; GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/sutra/baudhd_u.htm

Raw interpretation: Initiation season summer for historically scoped Kshatriya, according to sequential mapping in the sutra.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/21`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-023

Activity `upanayana`; factor `ritu`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

BaudhayanaDharmasutra1.2.3.10; GRETIL Fujii/Kajihara/Yagi1992, Hultzsch1922 and U.C.Pandeya1972 editions — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/sutra/baudhd_u.htm

Raw interpretation: Initiation season autumn for historically scoped Vaishya, according to sequential mapping in the sutra.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/22`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-024

Activity `upanayana`; factor `tara_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42 — https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

Raw interpretation: Birth star favourable in the four explicitly named rites (annabhukti/chaula/vratabandha/coronation).

Pointer: `frozen_pass2/rules.json#/upanayana/rules/23`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-025

Activity `upanayana`; factor `panchaka`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman MuhurthaIII printed21/PDF26 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman activity-scoped arithmetic-panchaka: avoid Roga remainder8; other panchaka families not imported. For new_job this records the source term occupation, not every hiring stage.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/24`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-026

Activity `upanayana`; factor `panchaka`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman MuhurthaIII printed21/PDF26 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman activity-scoped arithmetic-panchaka: avoid Mrityu remainder1; other panchaka families not imported. For new_job this records the source term occupation, not every hiring stage.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/25`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPANAYANA-027

Activity `upanayana`; factor `tara_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman MuhurthaIII printed22/PDF27 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman lists first feeding/upanayana/coronation/land buying/alphabet learning/sacrifices as favourable at natal star; this record applies only to its named activity, not every event called auspicious.

Pointer: `frozen_pass2/rules.json#/upanayana/rules/26`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KESHANTA-001

Activity `keshanta`; factor `masa`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.60 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Sixteenth year; days prescribed for chaula explicitly imported.

Pointer: `frozen_pass2/rules.json#/keshanta/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KESHANTA-002

Activity `keshanta`; factor `apavada`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.60 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Cross-reference mundan_chudakarana only for choulokta-divasa, not all age/child-specific conditions.

Pointer: `frozen_pass2/rules.json#/keshanta/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KESHANTA-003

Activity `keshanta`; factor `ayana`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Uttarayana prescribed for the four explicitly named rites; no unlisted activity inherits it.

Pointer: `frozen_pass2/rules.json#/keshanta/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KESHANTA-004

Activity `keshanta`; factor `paksha`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Waxing fortnight prescribed for the four explicitly named rites.

Pointer: `frozen_pass2/rules.json#/keshanta/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KESHANTA-005

Activity `keshanta`; factor `nakshatra`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.4.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: An auspicious star required, but this sutra gives no exhaustive named-star list.

Pointer: `frozen_pass2/rules.json#/keshanta/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KESHANTA-006

Activity `keshanta`; factor `age`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.18.1–3; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Godana/first beard-shaving in sixteenth year; not a generic cattle-gift election.

Pointer: `frozen_pass2/rules.json#/keshanta/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KESHANTA-007

Activity `keshanta`; factor `age`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Apastamba Grhyasutra16.12; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm

Raw interpretation: Godana in sixteenth year.

Pointer: `frozen_pass2/rules.json#/keshanta/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KESHANTA-008

Activity `keshanta`; factor `apavada`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Apastamba Grhyasutra16.12; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm

Raw interpretation: Godana may be in another star, unlike caula Punarvasu prescription.

Pointer: `frozen_pass2/rules.json#/keshanta/rules/7`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## KESHANTA-009

Activity `keshanta`; factor `ritual_location`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Sankhayana Grhyasutra1.5.2; H.Oldenberg, Indische StudienXV13–116; GRETIL witness (Sehgal edition noted through2.9) — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zAGkhAyanagRhyasUtra.htm

Raw interpretation: These five rites performed outside the hall/house (bahih-salayam); no automatic application to unnamed rites.

Pointer: `frozen_pass2/rules.json#/keshanta/rules/8`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SAMAVARTANA-001

Activity `samavartana`; factor `apavada`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.60 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Upanayana-prescribed day and related factors explicitly imported.

Pointer: `frozen_pass2/rules.json#/samavartana/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SAMAVARTANA-002

Activity `samavartana`; factor `vara`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Samavartana, Sureshvara — https://www.transliteral.org/pages/z130726003514/view

Raw interpretation: Sureshvara: Tue/Sat, with upanayana stars and tara/chandra shuddhi. Direct tension with wholesale inheritance of upanayana weekday rules.

Pointer: `frozen_pass2/rules.json#/samavartana/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SAMAVARTANA-003

Activity `samavartana`; factor `hora`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Vasishtha / Sudarshana — https://www.transliteral.org/pages/z130726003514/view

Raw interpretation: Vasishtha: midday auspicious hora; failing that forenoon. Sudarshana bhashya permits dakshinayana when followed by dakshinayana marriage.

Pointer: `frozen_pass2/rules.json#/samavartana/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_NEW-001

Activity `griha_pravesh_new`; factor `masa`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 13.1 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Jyeshtha,Magha,Phalguna,Vaishakha; uttarayana.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_new/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_NEW-002

Activity `griha_pravesh_new`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 13.1 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Mridu and dhruva; fixed rising sign in natal lagna/Moon upachaya.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_new/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_NEW-003

Activity `griha_pravesh_new`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 13.3–4 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Fourth/eighth clear; no natal-star/eighth; avoid Sun/Tue,rikta,movable,amavasya,Chaitra.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_new/rules/2`.

Disposition: PARTIAL; effect FORBID.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Composite residual placements/classes/months not atomized.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_NEW-004

Activity `griha_pravesh_new`; factor `tithi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 13.5 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Door-specific: fulla group east, nanda south,bhadra west,jaya north; broad prohibitions still recorded separately.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_new/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_NEW-005

Activity `griha_pravesh_new`; factor `nakshatra`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Griha-pravesha — https://www.transliteral.org/pages/z130731000521/view

Raw interpretation: Ratnakosha quoted allows Pushya,Dhanishtha,Mrigashira,Shatabhisha,Rohini,three Uttaras; Vrddha Garga mridu+dhruva. Different quoted authorities in one source, not one union whitelist.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_new/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_NEW-006

Activity `griha_pravesh_new`; factor `vara`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Vasishtha — https://www.transliteral.org/pages/z130731000521/view

Raw interpretation: Vasishtha Wed/Thu/Fri auspicious; Sat stable but theft fear.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_new/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_NEW-007

Activity `griha_pravesh_new`; factor `lagna`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Fixed best,dual ordinary,movable prohibited unless navamsha Taurus; eighth empty. Natal rashi/star/lagna praised.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_new/rules/6`.

Disposition: EXCLUDED SOURCE BUNDLE; children: GRIHA_PRAVESH_NEW-007-C01, GRIHA_PRAVESH_NEW-007-C02, GRIHA_PRAVESH_NEW-007-C03, GRIHA_PRAVESH_NEW-007-C04, GRIHA_PRAVESH_NEW-007-C05, GRIHA_PRAVESH_NEW-007-C06, GRIHA_PRAVESH_NEW-007-C07.

## GRIHA_PRAVESH_NEW-008

Activity `griha_pravesh_new`; factor `guru_shukra_asta`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

Drik 2026 griha-pravesha notes — https://www.drikpanchang.com/shubh-dates/griha-pravesh-dates-with-muhurat.html?year=2026

Raw interpretation: Drik removes Guru/Shukra set/combust dates and leap lunar month; published windows need location and further lagna selection.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_new/rules/7`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_NEW-009

Activity `griha_pravesh_new`; factor `apavada`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha first-edition1948, printed136/PDF129 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman house-entry not when wife pregnancy exceeds six months.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_new/rules/8`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_NEW-007-C01

Activity `griha_pravesh_new`; factor `lagna`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman new-entry fixedsign best.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_new/rules/9`.

Disposition: COMPLETE_CLAUSE; effect RECOMMEND.

Parent context: GRIHA_PRAVESH_NEW-007. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_NEW-007-C02

Activity `griha_pravesh_new`; factor `lagna`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman new-entry dualsign ordinary.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_new/rules/10`.

Disposition: COMPLETE_CLAUSE; effect ORDINARY.

Parent context: GRIHA_PRAVESH_NEW-007. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_NEW-007-C03

Activity `griha_pravesh_new`; factor `lagna`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman new-entry movablesign prohibited unlessnavamshaTaurus.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_new/rules/11`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: GRIHA_PRAVESH_NEW-007. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Original unless navamsha Taurus is an explicit separate exception edge; all other inherited parent clauses stay outside this local check.

Exceptions: EX-RAMAN-NEWENTRY-NAVAMSHA

## GRIHA_PRAVESH_NEW-007-C04

Activity `griha_pravesh_new`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman new-entry eighth empty.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_new/rules/12`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: GRIHA_PRAVESH_NEW-007. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_NEW-007-C05

Activity `griha_pravesh_new`; factor `tara_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman new-entry natalstar praised.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_new/rules/13`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: GRIHA_PRAVESH_NEW-007. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_NEW-007-C06

Activity `griha_pravesh_new`; factor `chandra_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman new-entry natalMoonsign praised.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_new/rules/14`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: GRIHA_PRAVESH_NEW-007. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_NEW-007-C07

Activity `griha_pravesh_new`; factor `lagna`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman new-entry natallagna praised.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_new/rules/15`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: GRIHA_PRAVESH_NEW-007. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_NEW-010

Activity `griha_pravesh_new`; factor `ritual_location`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Apastamba Grhyasutra17.7; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm

Raw interpretation: Domestic fire installed in the northeast part of house.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_new/rules/16`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_OLD-001

Activity `griha_pravesh_old`; factor `masa`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 13.2 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Old house or even new after fire/emergency: Margashirsha,Kartika,Shravana additionally good.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_old/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_OLD-002

Activity `griha_pravesh_old`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 13.2 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Shatabhisha,Pushya,Swati,Dhanishtha additional stars.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_old/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_OLD-003

Activity `griha_pravesh_old`; factor `guru_shukra_asta`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 13.2 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: No necessary asta etc consideration in this scoped old/emergency clause, NOT blanket exemption for all new entries.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_old/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Old/emergency asta exemption, not global new-entry approval; exact source ban edge absent.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_AFTER_TRAVEL-001

Activity `griha_pravesh_after_travel`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.109 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Return-entry mridu/dhruva; next departure kshipra/chara. Chitra,Krittika,daruna/ugra have distinct feared results.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_after_travel/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRIHA_PRAVESH_AFTER_TRAVEL-002

Activity `griha_pravesh_after_travel`; factor `apavada`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.80–82 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Same-day royal departure/entry: do not consider vara/star-shula,pratishukra,yogini; consider entry time rather than departure. Scope royal same-day case, not every journey.

Pointer: `frozen_pass2/rules.json#/griha_pravesh_after_travel/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Royal same-day exemption; no automatic transfer to civil departure or new-entry.

Exceptions: No executable exact target edge for this clause.

## BHOOMI_PUJAN_SHILANYAS-001

Activity `bhoomi_pujan_shilanyas`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 12.15 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Dhruva,mridu,Shatabhisha,Swati,Dhanishtha,Hasta,Pushya. Sutikagriha special Punarvasu.

Pointer: `frozen_pass2/rules.json#/bhoomi_pujan_shilanyas/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BHOOMI_PUJAN_SHILANYAS-002

Activity `bhoomi_pujan_shilanyas`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 12.18 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Reject Sun/Tue,rikta,amavasya; lagna not movable; no panchaka; benefics exclude8/12, malefics3/6/11. Full exact compound in 12.18 merits commentary collation.

Pointer: `frozen_pass2/rules.json#/bhoomi_pujan_shilanyas/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BHOOMI_PUJAN_SHILANYAS-003

Activity `bhoomi_pujan_shilanyas`; factor `masa`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 12.15–17 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Door orientation conditioned by solar and lunar month, with alternative authors in12.16. Do NOT reduce these verses to month-only whitelist.

Pointer: `frozen_pass2/rules.json#/bhoomi_pujan_shilanyas/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BHOOMI_PUJAN_SHILANYAS-004

Activity `bhoomi_pujan_shilanyas`; factor `other_doshas`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 12.13–14,19 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Rahu-mukha direction and digging side in12.19; vrsavastu chakra12.13–14. Diagram and index expansion U.

Pointer: `frozen_pass2/rules.json#/bhoomi_pujan_shilanyas/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BHOOMI_PUJAN_SHILANYAS-005

Activity `bhoomi_pujan_shilanyas`; factor `masa`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Grharambha, named quotations — https://www.transliteral.org/pages/z130731000349/view

Raw interpretation: Jyotirnibandha quoting Badarayana explicitly prescribes sutrarambha,shilanyasa,stambharambha in Vaishakha,Phalguna,Pausha,Shravana,Margashirsha. Narada quoted gives Margashirsha,Phalguna,Vaishakha,Magha,Shravana,Kartika for building. Kaladarsha interprets Vaishakha/Shravana/Kartika as SOLAR Taurus/Leo/Scorpio; do not conflate lunar months.

Pointer: `frozen_pass2/rules.json#/bhoomi_pujan_shilanyas/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BHOOMI_PUJAN_SHILANYAS-006

Activity `bhoomi_pujan_shilanyas`; factor `apavada`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Kaladarsha / Karanatantra — https://www.transliteral.org/pages/z130731000349/view

Raw interpretation: Pausha/Ashadha prohibitions scoped to principal house; allowed road-house/mathas. Kumbha month allowed buildings except granary; kitchen/dining have separate months. This is the source’s own scope interpretation, not corpus reconciliation.

Pointer: `frozen_pass2/rules.json#/bhoomi_pujan_shilanyas/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BHOOMI_PUJAN_SHILANYAS-007

Activity `bhoomi_pujan_shilanyas`; factor `ritual_location`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Apastamba Grhyasutra17.1; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm

Raw interpretation: House-site slope south/west in this house-building rite; record as ritual prescription, not engineering advice.

Pointer: `frozen_pass2/rules.json#/bhoomi_pujan_shilanyas/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BHOOMI_PUJAN_SHILANYAS-008

Activity `bhoomi_pujan_shilanyas`; factor `panchaka`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman MuhurthaIII printed21/PDF26 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman activity-scoped arithmetic-panchaka: avoid Raja remainder4; other panchaka families not imported. For new_job this records the source term occupation, not every hiring stage.

Pointer: `frozen_pass2/rules.json#/bhoomi_pujan_shilanyas/rules/7`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BHOOMI_PUJAN_SHILANYAS-009

Activity `bhoomi_pujan_shilanyas`; factor `panchaka`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman MuhurthaIII printed21/PDF26 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman activity-scoped arithmetic-panchaka: avoid Agni remainder2; other panchaka families not imported. For new_job this records the source term occupation, not every hiring stage.

Pointer: `frozen_pass2/rules.json#/bhoomi_pujan_shilanyas/rules/8`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VASTU_SHANTI-001

Activity `vastu_shanti`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 13.3 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Mridu,dhruva,kshipra,chara,Mula for vastu worship and bhutabali.

Pointer: `frozen_pass2/rules.json#/vastu_shanti/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VASTU_SHANTI-002

Activity `vastu_shanti`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 13.3 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Benefics1/2/3/4/5/7/9/10/11; malefics3/6/11 from verse’s kendra/trikona/aya/dhana/tri expression.

Pointer: `frozen_pass2/rules.json#/vastu_shanti/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VASTU_SHANTI-003

Activity `vastu_shanti`; factor `apavada`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Matsya quote — https://www.transliteral.org/pages/z130731000521/view

Raw interpretation: Matsya quoted: vastu-shamana before renovation,garden,house-entry,new-prasada,building transformation,door transformation. Separate ritual prerequisite, not new-day filter.

Pointer: `frozen_pass2/rules.json#/vastu_shanti/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VASTU_SHANTI-004

Activity `vastu_shanti`; factor `procedure`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Apastamba Grhyasutra17.13; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm

Raw interpretation: House/site sprinkled three times clockwise in this house-establishment rite; not a lunar election.

Pointer: `frozen_pass2/rules.json#/vastu_shanti/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PROPERTY_PURCHASE-001

Activity `property_purchase`; factor `vara`; source_class `jyotisha`; supplied verification `O`; independent primary verification **false**.

Kalaprakasika, N. P. Subramonia Iyer translation, XXI p.112 — https://archive.org/details/Kalaprakashika

Raw interpretation: To buy land and cattle: Mon/Tue/Wed/Sat; weekday lord lagna.

Pointer: `frozen_pass2/rules.json#/property_purchase/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PROPERTY_PURCHASE-002

Activity `property_purchase`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII p.137 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Mon/Wed/Thu/Sat; some ancient authors allow Tue but Raman rejects it.

Pointer: `frozen_pass2/rules.json#/property_purchase/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PROPERTY_PURCHASE-003

Activity `property_purchase`; factor `nakshatra`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII p.137 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Ashvini,Rohini,Mrigashira,Punarvasu,Pushya,UPhalguni,Hasta,Swati,Anuradha,UAshadha,Shravana,Dhanishtha,Shatabhisha,UBhadrapada; avoid rikta.

Pointer: `frozen_pass2/rules.json#/property_purchase/rules/2`.

Disposition: EXCLUDED SOURCE BUNDLE; children: PROPERTY_PURCHASE-003-C01, PROPERTY_PURCHASE-003-C02.

## PROPERTY_PURCHASE-004

Activity `property_purchase`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII p.137 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Final negotiations fixed lagna,Jupiter kendra/trikona,Mars11 not1; lagna/seventh lords harmonious; no11th lord12.

Pointer: `frozen_pass2/rules.json#/property_purchase/rules/3`.

Disposition: EXCLUDED SOURCE BUNDLE; children: PROPERTY_PURCHASE-004-C01, PROPERTY_PURCHASE-004-C02, PROPERTY_PURCHASE-004-C03, PROPERTY_PURCHASE-004-C04, PROPERTY_PURCHASE-004-C05, PROPERTY_PURCHASE-004-C06.

## PROPERTY_PURCHASE-005

Activity `property_purchase`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Kalaprakasika XXI printed112 / PDF142 — https://archive.org/details/Kalaprakashika

Raw interpretation: Tuesday is explicitly included in this scanned translation.

Pointer: `frozen_pass2/rules.json#/property_purchase/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PROPERTY_PURCHASE-004-C01

Activity `property_purchase`; factor `lagna`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII p.137 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman final landnegotiations preferfixedlagna.

Pointer: `frozen_pass2/rules.json#/property_purchase/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: PROPERTY_PURCHASE-004. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PROPERTY_PURCHASE-004-C02

Activity `property_purchase`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII p.137 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman final landnegotiations Jupiterkendra/trikona.

Pointer: `frozen_pass2/rules.json#/property_purchase/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: PROPERTY_PURCHASE-004. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PROPERTY_PURCHASE-004-C03

Activity `property_purchase`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII p.137 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman final landnegotiations Mars11.

Pointer: `frozen_pass2/rules.json#/property_purchase/rules/7`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: PROPERTY_PURCHASE-004. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PROPERTY_PURCHASE-004-C04

Activity `property_purchase`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII p.137 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman final landnegotiations Marsnotlagna.

Pointer: `frozen_pass2/rules.json#/property_purchase/rules/8`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: PROPERTY_PURCHASE-004. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PROPERTY_PURCHASE-004-C05

Activity `property_purchase`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII p.137 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman landnegotiations lagna/seventh lords harmonious.

Pointer: `frozen_pass2/rules.json#/property_purchase/rules/9`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: PROPERTY_PURCHASE-004. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PROPERTY_PURCHASE-004-C06

Activity `property_purchase`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII p.137 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman landnegotiations avoid11thlord12.

Pointer: `frozen_pass2/rules.json#/property_purchase/rules/10`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: PROPERTY_PURCHASE-004. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PROPERTY_PURCHASE-003-C01

Activity `property_purchase`; factor `nakshatra`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII p.137 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman landpurchase star list exactly as parent PROPERTY_PURCHASE-003.

Pointer: `frozen_pass2/rules.json#/property_purchase/rules/11`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: PROPERTY_PURCHASE-003. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PROPERTY_PURCHASE-003-C02

Activity `property_purchase`; factor `tithi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XII p.137 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman landpurchase rejectsrikta4/9/14.

Pointer: `frozen_pass2/rules.json#/property_purchase/rules/12`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: PROPERTY_PURCHASE-003. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PROPERTY_PURCHASE-006

Activity `property_purchase`; factor `tara_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman MuhurthaIII printed22/PDF27 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman lists first feeding/upanayana/coronation/land buying/alphabet learning/sacrifices as favourable at natal star; this record applies only to its named activity, not every event called auspicious.

Pointer: `frozen_pass2/rules.json#/property_purchase/rules/13`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VEHICLE_PURCHASE-001

Activity `vehicle_purchase`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

Drik vehicle purchase notes — https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026

Raw interpretation: Movable Punarvasu,Swati,Shravana,Dhanishtha,Shatabhisha best; sweet/small stars also first drive.

Pointer: `frozen_pass2/rules.json#/vehicle_purchase/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VEHICLE_PURCHASE-002

Activity `vehicle_purchase`; factor `lagna`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

Drik vehicle purchase notes — https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026

Raw interpretation: Movable Aries/Cancer/Libra/Capricorn; dual Gemini/Virgo/Sagittarius/Pisces. Fortify auspicious lagna.

Pointer: `frozen_pass2/rules.json#/vehicle_purchase/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VEHICLE_PURCHASE-003

Activity `vehicle_purchase`; factor `rahu_kala`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

Drik vehicle purchase notes — https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026

Raw interpretation: Avoid Rahu-kala overlap; reject windows shorter5min; windows starting after21:00 omitted by display policy, not a classical prohibition.

Pointer: `frozen_pass2/rules.json#/vehicle_purchase/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VEHICLE_PURCHASE-004

Activity `vehicle_purchase`; factor `pitru_paksha`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

Drik 2026 vehicle calendar — https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026

Raw interpretation: Page explicitly rejects Pitru Paksha; no complete timeless date-rule inferred from generated calendar.

Pointer: `frozen_pass2/rules.json#/vehicle_purchase/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GOLD_JEWELLERY_PURCHASE-001

Activity `gold_jewellery_purchase`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.110–111 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Buying jewellery: Sun and Moon well placed/aspected; usual unfavourable tithis/stars omitted here rather than guessed.

Pointer: `frozen_pass2/rules.json#/gold_jewellery_purchase/rules/0`.

Disposition: EXCLUDED SOURCE BUNDLE; children: GOLD_JEWELLERY_PURCHASE-001-C01, GOLD_JEWELLERY_PURCHASE-001-C02.

## GOLD_JEWELLERY_PURCHASE-002

Activity `gold_jewellery_purchase`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.16 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Generic BUYING stars MC2.16: Revati,Shatabhisha,Ashvini,Swati,Shravana,Chitra. This is generic purchase, not a gold-specific auspicious-festival rule.

Pointer: `frozen_pass2/rules.json#/gold_jewellery_purchase/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GOLD_JEWELLERY_PURCHASE-001-C01

Activity `gold_jewellery_purchase`; factor `other_doshas`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.110–111 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman jewellerypurchase Sunwellplaced/aspected.

Pointer: `frozen_pass2/rules.json#/gold_jewellery_purchase/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: GOLD_JEWELLERY_PURCHASE-001. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GOLD_JEWELLERY_PURCHASE-001-C02

Activity `gold_jewellery_purchase`; factor `other_doshas`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.110–111 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman jewellerypurchase Moonwellplaced/aspected; notanatalMoonrelativepredicate.

Pointer: `frozen_pass2/rules.json#/gold_jewellery_purchase/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: GOLD_JEWELLERY_PURCHASE-001. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BUSINESS_SHOP_OPENING-001

Activity `business_shop_opening`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.17 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Mitra(Anuradha),dhruva,kshipra; avoid rikta,Tue,Aquarius lagna. Moon/Venus lagna; malefics not8/12; benefics2/11/10.

Pointer: `frozen_pass2/rules.json#/business_shop_opening/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BUSINESS_SHOP_OPENING-002

Activity `business_shop_opening`; factor `apavada`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.112 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Buying stock for business is separate: Thu,tenth tithi,Pushya; reject Tue; Mercury/second lord/second house strong; avoid Mercury-Mars affliction. Do not silently apply to opening.

Pointer: `frozen_pass2/rules.json#/business_shop_opening/rules/1`.

Disposition: EXCLUDED SOURCE BUNDLE; children: BUSINESS_SHOP_OPENING-002-C01, BUSINESS_SHOP_OPENING-002-C02, BUSINESS_SHOP_OPENING-002-C03, BUSINESS_SHOP_OPENING-002-C04, BUSINESS_SHOP_OPENING-002-C05, BUSINESS_SHOP_OPENING-002-C06, BUSINESS_SHOP_OPENING-002-C07, BUSINESS_SHOP_OPENING-002-C08.

## BUSINESS_SHOP_OPENING-002-C01

Activity `business_shop_opening`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.112 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman buyingstockforbusiness prefersThursday.

Pointer: `frozen_pass2/rules.json#/business_shop_opening/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: BUSINESS_SHOP_OPENING-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BUSINESS_SHOP_OPENING-002-C02

Activity `business_shop_opening`; factor `tithi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.112 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman buyingstockforbusiness prefers10.

Pointer: `frozen_pass2/rules.json#/business_shop_opening/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: BUSINESS_SHOP_OPENING-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BUSINESS_SHOP_OPENING-002-C03

Activity `business_shop_opening`; factor `nakshatra`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.112 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman buyingstockforbusiness prefersPushya.

Pointer: `frozen_pass2/rules.json#/business_shop_opening/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: BUSINESS_SHOP_OPENING-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BUSINESS_SHOP_OPENING-002-C04

Activity `business_shop_opening`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.112 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman buyingstockforbusiness rejectsTuesday.

Pointer: `frozen_pass2/rules.json#/business_shop_opening/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: BUSINESS_SHOP_OPENING-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BUSINESS_SHOP_OPENING-002-C05

Activity `business_shop_opening`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.112 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman buyingstockforbusiness strengthensMercury.

Pointer: `frozen_pass2/rules.json#/business_shop_opening/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: BUSINESS_SHOP_OPENING-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BUSINESS_SHOP_OPENING-002-C06

Activity `business_shop_opening`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.112 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman buyingstockforbusiness strengthenssecondlord.

Pointer: `frozen_pass2/rules.json#/business_shop_opening/rules/7`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: BUSINESS_SHOP_OPENING-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BUSINESS_SHOP_OPENING-002-C07

Activity `business_shop_opening`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.112 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman buyingstockforbusiness strengthenssecondhouse.

Pointer: `frozen_pass2/rules.json#/business_shop_opening/rules/8`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: BUSINESS_SHOP_OPENING-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BUSINESS_SHOP_OPENING-002-C08

Activity `business_shop_opening`; factor `other_doshas`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.112 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman buyingstockforbusiness avoidsMercuryafflictedbyMars.

Pointer: `frozen_pass2/rules.json#/business_shop_opening/rules/9`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: BUSINESS_SHOP_OPENING-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NEW_JOB-001

Activity `new_job`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.26 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Kshipra or Anuradha.

Pointer: `frozen_pass2/rules.json#/new_job/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NEW_JOB-002

Activity `new_job`; factor `vara`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.26 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Wed/Fri/Sun/Thu. Benefic lagna; Sun or Mars11; master-servant yoni and sign-lord friendship.

Pointer: `frozen_pass2/rules.json#/new_job/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NEW_JOB-003

Activity `new_job`; factor `panchaka`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman MuhurthaIII printed21/PDF26 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman activity-scoped arithmetic-panchaka: avoid Raja remainder4; other panchaka families not imported. For new_job this records the source term occupation, not every hiring stage.

Pointer: `frozen_pass2/rules.json#/new_job/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-001

Activity `contracts`; factor `karana`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

BS99.3–4 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm

Raw interpretation: BS kaulava promotes friendship/choice of friends, vanij commerce; these are thematic support, not proof of a contract-signature rule.

Pointer: `frozen_pass2/rules.json#/contracts/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-002

Activity `contracts`; factor `hora`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

Drik Hora, Mercury Hora subsection — https://www.drikpanchang.com/muhurat/hora.html

Raw interpretation: Mercury hora is specifically recommended for finalizing a written agreement.

Pointer: `frozen_pass2/rules.json#/contracts/rules/1`.

Disposition: COMPLETE_CLAUSE; effect RECOMMEND.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-003

Activity `contracts`; factor `nakshatra`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162 — https://archive.org/details/muhurta-chintamani-kedar-datt-joshi

Raw interpretation: For sandhana (friendship/alliance), Pushya/Anuradha/Purva Phalguni.

Pointer: `frozen_pass2/rules.json#/contracts/rules/2`.

Disposition: COMPLETE_CLAUSE; effect RECOMMEND.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Part of sandhana context, not a complete generic contract-signing approval.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-004

Activity `contracts`; factor `tithi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162 — https://archive.org/details/muhurta-chintamani-kedar-datt-joshi

Raw interpretation: For sandhana, Ashtami or Dvadashi (the Hari term is glossed Dvadashi by Piyushadhara).

Pointer: `frozen_pass2/rules.json#/contracts/rules/3`.

Disposition: COMPLETE_CLAUSE; effect RECOMMEND.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Part of sandhana context, not a complete generic contract-signing approval.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-005

Activity `contracts`; factor `karana`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162 — https://archive.org/details/muhurta-chintamani-kedar-datt-joshi

Raw interpretation: For sandhana, Taitila karana.

Pointer: `frozen_pass2/rules.json#/contracts/rules/4`.

Disposition: COMPLETE_CLAUSE; effect RECOMMEND.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Part of sandhana context, not a complete generic contract-signing approval.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-006

Activity `contracts`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162 — https://archive.org/details/muhurta-chintamani-kedar-datt-joshi

Raw interpretation: For sandhana, a benefic weekday; no new decoded numerical whitelist inferred here.

Pointer: `frozen_pass2/rules.json#/contracts/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-007

Activity `contracts`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

MC Nakshatraprakarana2.42 with Govinda Piyushadhara; Joshi Pitambara edition, printed107–108 / PDF161–162 — https://archive.org/details/muhurta-chintamani-kedar-datt-joshi

Raw interpretation: For sandhana, lagna aspected by Venus in the root; commentary additionally quotes Venus in lagna as an alternative authority.

Pointer: `frozen_pass2/rules.json#/contracts/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-008

Activity `contracts`; factor `nakshatra`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

MC2.16 with Piyushadhara/Pitambara, printed84–85/PDF138–139 — https://archive.org/details/muhurta-chintamani-kedar-datt-joshi

Raw interpretation: Generic purchasing: Revati,Shatabhisha,Ashvini,Swati,Shravana,Chitra (MC2.16).

Pointer: `frozen_pass2/rules.json#/contracts/rules/7`.

Disposition: COMPLETE_CLAUSE; effect RECOMMEND.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-009

Activity `contracts`; factor `nakshatra`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

MC2.16 with Piyushadhara/Pitambara, printed84–85/PDF138–139 — https://archive.org/details/muhurta-chintamani-kedar-datt-joshi

Raw interpretation: Do not sell in buying-stars or buy in selling-stars; preserve transaction side rather than intersecting the lists (MC2.16).

Pointer: `frozen_pass2/rules.json#/contracts/rules/8`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-010

Activity `contracts`; factor `other_doshas`; source_class `jyotisha`; supplied verification `W`; independent primary verification **false**.

Editorial disambiguation based on MC2.16–17,27,42 and Manu8.4–7 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Vyavahara is polysemous: legal procedure, commercial dealing and lending are not automatically a single modern contract activity. No election inferred from a dharma-law document-form prescription.

Pointer: `frozen_pass2/rules.json#/contracts/rules/9`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-011

Activity `contracts`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha first-edition1948, printed112/PDF105 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman selling for profit prefersMonday/Wednesday/Thursday; transaction stage is sales, not all contracts.

Pointer: `frozen_pass2/rules.json#/contracts/rules/10`.

Disposition: COMPLETE_CLAUSE; effect RECOMMEND.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: No additional residual within this categorical clause; full activity/astronomical applicability remains incomplete.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-012

Activity `contracts`; factor `procedure`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Yajnavalkyasmrti Lekhyaprakarana2.84; Narayan Ram Acharya, Nirnayasagara Press Bombay1949 with Mitaksara; GRETIL Tokunaga/Ikari plain root — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/smrti/yajn2_pu.htm

Raw interpretation: Mutually agreed transaction recorded in writing with witnesses. This is documentary law, not election.

Pointer: `frozen_pass2/rules.json#/contracts/rules/11`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-013

Activity `contracts`; factor `procedure`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Yajnavalkyasmrti Lekhyaprakarana2.84; Narayan Ram Acharya, Nirnayasagara Press Bombay1949 with Mitaksara; GRETIL Tokunaga/Ikari plain root — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/smrti/yajn2_pu.htm

Raw interpretation: Document begins with creditor; scope financial transaction, not every modern contract.

Pointer: `frozen_pass2/rules.json#/contracts/rules/12`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-014

Activity `contracts`; factor `calendar_recording`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Yajnavalkyasmrti Lekhyaprakarana2.85; Narayan Ram Acharya, Nirnayasagara Press Bombay1949 with Mitaksara; GRETIL Tokunaga/Ikari plain root — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/smrti/yajn2_pu.htm

Raw interpretation: Record year/month/half-month/day in instrument; recording date is NOT a favourable-date selection rule.

Pointer: `frozen_pass2/rules.json#/contracts/rules/13`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-015

Activity `contracts`; factor `procedure`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Yajnavalkyasmrti Lekhyaprakarana2.86; Narayan Ram Acharya, Nirnayasagara Press Bombay1949 with Mitaksara; GRETIL Tokunaga/Ikari plain root — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/smrti/yajn2_pu.htm

Raw interpretation: Borrower writes own name after the agreed matter; consent statement specified.

Pointer: `frozen_pass2/rules.json#/contracts/rules/14`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-016

Activity `contracts`; factor `procedure`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Yajnavalkyasmrti Lekhyaprakarana2.87; Narayan Ram Acharya, Nirnayasagara Press Bombay1949 with Mitaksara; GRETIL Tokunaga/Ikari plain root — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/4_dharma/smrti/yajn2_pu.htm

Raw interpretation: Witnesses write attestation in their own hand with paternal identity.

Pointer: `frozen_pass2/rules.json#/contracts/rules/15`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-017

Activity `contracts`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha1948 printed112/PDF105 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman selling for profit avoidsTuesday.

Pointer: `frozen_pass2/rules.json#/contracts/rules/16`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-018

Activity `contracts`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha1948 printed112/PDF105 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman selling for profit treatsFriday unpropitious.

Pointer: `frozen_pass2/rules.json#/contracts/rules/17`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-019

Activity `contracts`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha1948 printed112/PDF105 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman selling for profit treatsSaturday middling.

Pointer: `frozen_pass2/rules.json#/contracts/rules/18`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-020

Activity `contracts`; factor `nakshatra`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

VrddhaVasisthaSamhita Raina vol1 printed203/PDF231, quoting Kasyapasamhita14.5–10 — https://archive.org/details/vriddha-vasishtha-samhita-vol-1-chander-mauli-raina

Raw interpretation: Kasyapasamhita quotation recommends Krittika for sandhi as well as vigraha; this is alliance/political scope, not all written contracts. Direct VrddhaVasistha ROOT verification is not claimed.

Pointer: `frozen_pass2/rules.json#/contracts/rules/19`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CONTRACTS-021

Activity `contracts`; factor `procedure`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

MC2.16 commentary printed84–85/PDF138–139 — https://archive.org/details/muhurta-chintamani-kedar-datt-joshi

Raw interpretation: Piyushadhara/Pitambara2.16 discusses distinct purchasing/selling roles and the apparent impossibility of simultaneous opposite-side timing. Do not mechanically turn these into a universal daily prohibition on all signatures; full commentarial logical normalization remains unfinished.

Pointer: `frozen_pass2/rules.json#/contracts/rules/20`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-001

Activity `travel`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.9 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Ashvini,Punarvasu,Anuradha,Mrigashira,Pushya,Revati,Hasta,Shravana,Dhanishtha.

Pointer: `frozen_pass2/rules.json#/travel/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-002

Activity `travel`; factor `tithi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.9 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Reject6,12,8,Shukla1,full/new Moon,rikta.

Pointer: `frozen_pass2/rules.json#/travel/rules/1`.

Disposition: PARTIAL; effect FORBID.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Full/new-Moon and rikta residual not atomized.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-003

Activity `travel`; factor `other_doshas`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.10 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Directional shula: east Jyeshtha and Mon/Sat; south Purvabhadrapada and Thu; west Rohini and Sun/Fri; north Uttaraphalguni and Tue/Wed.

Pointer: `frozen_pass2/rules.json#/travel/rules/2`.

Disposition: EXCLUDED SOURCE BUNDLE; children: TRAVEL-003-C01, TRAVEL-003-C02, TRAVEL-003-C03, TRAVEL-003-C04.

## TRAVEL-004

Activity `travel`; factor `apavada`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.37–38 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Anuradha,Hasta,Pushya,Ashvini support all directions; urgent parigha exception subject direction-lagna shuddhi11.37.

Pointer: `frozen_pass2/rules.json#/travel/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: All-direction stars and urgent parigha exception are distinct; exact shula targets not supplied.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-005

Activity `travel`; factor `abhijit`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.54 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Dawn except east,godhuli except west,midnight except north,Abhijit except south.

Pointer: `frozen_pass2/rules.json#/travel/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Time-of-day directional exceptions lack boundaries/scope links.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-006

Activity `travel`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.56 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Benefics kendra/trikona; malefics3/6/10/11; Moon not1/6/8/12; Saturn not10,Venus not7; lagna lord not7/6/8/12.

Pointer: `frozen_pass2/rules.json#/travel/rules/5`.

Disposition: EXCLUDED SOURCE BUNDLE; children: TRAVEL-006-C01, TRAVEL-006-C02, TRAVEL-006-C03, TRAVEL-006-C04, TRAVEL-006-C05, TRAVEL-006-C06.

## TRAVEL-007

Activity `travel`; factor `regional`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.93–95 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Definitions of departure attributed: Garga house-to-house,Bhrgu boundary-to-boundary,Bharadvaja arrow-distance,Vasishtha outside town; further distance variants in11.94. These are genuine rule disagreements, not unit conversions.

Pointer: `frozen_pass2/rules.json#/travel/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-008

Activity `travel`; factor `other_doshas`; source_class `jyotisha`; supplied verification `W`; independent primary verification **false**.

Unidentified travel compilation vv27–34 — https://www.transliteral.org/pages/z130617044118/view

Raw interpretation: Yogini tithi directions in unidentified TransLiteral travel compilation:1/9 E,2/10 N,3/11 SE,4/12 SW,5/13 S,6/14 W,7/15 NW,8/amavasya NE. Left/behind favourable; right/front prohibited for civil travel, but right allowed enemy-conquest travel. Attribution to Jyotirnibandha is mediated quote, not direct verification.

Pointer: `frozen_pass2/rules.json#/travel/rules/7`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-009

Activity `travel`; factor `ritual_direction`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Apastamba Grhyasutra22.14–15; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm

Raw interpretation: After mounting the chariot first move east OR north, then go where required; not a dishashula prohibition on the final destination.

Pointer: `frozen_pass2/rules.json#/travel/rules/8`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-003-C01

Activity `travel`; factor `disha_shool`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.10 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: East travel shula onMon/Sat or Jyeshtha.

Pointer: `frozen_pass2/rules.json#/travel/rules/9`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: TRAVEL-003. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Pass-two child explicitly says OR; supplied interpretation, not new primary verification. Departure subtype/exception precedence remain outside this clause.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-003-C02

Activity `travel`; factor `disha_shool`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.10 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: South travel shula onThu or PurvaBhadrapada.

Pointer: `frozen_pass2/rules.json#/travel/rules/10`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: TRAVEL-003. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Pass-two child explicitly says OR; supplied interpretation, not new primary verification. Departure subtype/exception precedence remain outside this clause.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-003-C03

Activity `travel`; factor `disha_shool`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.10 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: West travel shula onSun/Fri or Rohini.

Pointer: `frozen_pass2/rules.json#/travel/rules/11`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: TRAVEL-003. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Pass-two child explicitly says OR; supplied interpretation, not new primary verification. Departure subtype/exception precedence remain outside this clause.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-003-C04

Activity `travel`; factor `disha_shool`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.10 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: North travel shula onTue/Wed or UttaraPhalguni.

Pointer: `frozen_pass2/rules.json#/travel/rules/12`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: TRAVEL-003. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Pass-two child explicitly says OR; supplied interpretation, not new primary verification. Departure subtype/exception precedence remain outside this clause.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-006-C01

Activity `travel`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.56 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Travel beneficskendra/trikona.

Pointer: `frozen_pass2/rules.json#/travel/rules/13`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: TRAVEL-006. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-006-C02

Activity `travel`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.56 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Travel malefics3/6/10/11.

Pointer: `frozen_pass2/rules.json#/travel/rules/14`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: TRAVEL-006. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-006-C03

Activity `travel`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.56 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Travel Moonnot1/6/8/12.

Pointer: `frozen_pass2/rules.json#/travel/rules/15`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: TRAVEL-006. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-006-C04

Activity `travel`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.56 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Travel Saturnnot10.

Pointer: `frozen_pass2/rules.json#/travel/rules/16`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: TRAVEL-006. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-006-C05

Activity `travel`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.56 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Travel Venusnot7.

Pointer: `frozen_pass2/rules.json#/travel/rules/17`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: TRAVEL-006. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-006-C06

Activity `travel`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 11.56 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Travel lagnalordnot7/6/8/12.

Pointer: `frozen_pass2/rules.json#/travel/rules/18`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: TRAVEL-006. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-010

Activity `travel`; factor `chandra_vasa`; source_class `jyotisha`; supplied verification `W`; independent primary verification **false**.

Shri BhumaNiketan ShubhMuhurt, Chandra-vasa section — https://shribhumaniketan.com/shubh-muhurt/

Raw interpretation: BhumaNiketan transit-Moon abode: firetrinesE,earthtrinesS,airtrinesW,watertrinesN. Absolute direction only; relative travel judgement and natalMoon strength not inferred.

Pointer: `frozen_pass2/rules.json#/travel/rules/19`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-011

Activity `travel`; factor `tara_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42 — https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

Raw interpretation: Same verse disapproves birth star for marriage/simanta/travel and similar auspicious acts; preserve named scope.

Pointer: `frozen_pass2/rules.json#/travel/rules/20`.

Disposition: COMPLETE_CLAUSE; effect DISFAVOUR.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Disapproval is not silently upgraded to universal FORBID. Nuptials/marriage wording conflict retained where applicable.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-012

Activity `travel`; factor `panchaka`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman MuhurthaIII printed21/PDF26 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman activity-scoped arithmetic-panchaka: avoid Chora remainder6; other panchaka families not imported. For new_job this records the source term occupation, not every hiring stage.

Pointer: `frozen_pass2/rules.json#/travel/rules/21`.

Disposition: COMPLETE_CLAUSE; effect FORBID.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Conditional on explicit source-profile remainder assertion; source tithi-index convention unresolved. No automatic use of computed arithmetic as religiously verified panchaka.

Exceptions: EX-RAMAN-SHORT-TRAVEL-PANCHAKA

## TRAVEL-013

Activity `travel`; factor `tara_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman MuhurthaIII printed22/PDF27 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman explicitly calls natal star inauspicious for travel; distinguish the separate short-journey panchaka exemption.

Pointer: `frozen_pass2/rules.json#/travel/rules/22`.

Disposition: COMPLETE_CLAUSE; effect DISFAVOUR.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Disapproval is not silently upgraded to universal FORBID. Nuptials/marriage wording conflict retained where applicable.

Exceptions: No executable exact target edge for this clause.

## TRAVEL-014

Activity `travel`; factor `apavada`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman MuhurthaIII printed19/PDF24 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: For ordinary short journeys Raman says favourable tarabala suffices without panchaka consideration; not an unrestricted travel exemption.

Pointer: `frozen_pass2/rules.json#/travel/rules/23`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Exception trigger/target modeled separately; no universal travel permission.

Exceptions: No executable exact target edge for this clause.

## SURGERY_MEDICAL-001

Activity `surgery_medical`; factor `vara`; source_class `jyotisha`; supplied verification `O`; independent primary verification **false**.

Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.162 — https://archive.org/details/Kalaprakashika

Raw interpretation: Tue/Sat,Mars strong,eighth empty; Ardra/Jyeshtha/Ashlesha/Mula with rikta4/9/14; Aries/Cancer/Virgo/Taurus lagna.

Pointer: `frozen_pass2/rules.json#/surgery_medical/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SURGERY_MEDICAL-002

Activity `surgery_medical`; factor `paksha`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XV p.167 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Waxing Moon preferred; exact full Moon avoided; do not operate body-part ruled by transiting Moon sign, natal Moon sign avoided. Historical claims, not validated surgical advice.

Pointer: `frozen_pass2/rules.json#/surgery_medical/rules/1`.

Disposition: EXCLUDED SOURCE BUNDLE; children: SURGERY_MEDICAL-002-C01, SURGERY_MEDICAL-002-C02, SURGERY_MEDICAL-002-C03, SURGERY_MEDICAL-002-C04.

## SURGERY_MEDICAL-003

Activity `surgery_medical`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XV pp.167–168 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Empty eighth,strong Mars,fortify body-part house,avoid Mars-Saturn mutual aspects.

Pointer: `frozen_pass2/rules.json#/surgery_medical/rules/2`.

Disposition: EXCLUDED SOURCE BUNDLE; children: SURGERY_MEDICAL-003-C01, SURGERY_MEDICAL-003-C02, SURGERY_MEDICAL-003-C03, SURGERY_MEDICAL-003-C04.

## SURGERY_MEDICAL-004

Activity `surgery_medical`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha first-edition1948, printed167/PDF155 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Historical Raman surgical election: Tuesday or Saturday; never delay actual clinical care.

Pointer: `frozen_pass2/rules.json#/surgery_medical/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SURGERY_MEDICAL-005

Activity `surgery_medical`; factor `tithi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha first-edition1948, printed167/PDF155 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Historical Raman surgery: rikta4/9/14.

Pointer: `frozen_pass2/rules.json#/surgery_medical/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SURGERY_MEDICAL-006

Activity `surgery_medical`; factor `nakshatra`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha first-edition1948, printed167/PDF155 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Historical Raman surgery: Ardra,Jyeshtha,Ashlesha,Mula.

Pointer: `frozen_pass2/rules.json#/surgery_medical/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SURGERY_MEDICAL-002-C01

Activity `surgery_medical`; factor `paksha`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XV p.167 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Historical Raman surgery preferswaxingMoon; clinicalcareoverrides.

Pointer: `frozen_pass2/rules.json#/surgery_medical/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: SURGERY_MEDICAL-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SURGERY_MEDICAL-002-C02

Activity `surgery_medical`; factor `tithi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XV p.167 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Historical Raman surgery avoidsexactfullMoon; clinicalcareoverrides.

Pointer: `frozen_pass2/rules.json#/surgery_medical/rules/7`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: SURGERY_MEDICAL-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SURGERY_MEDICAL-002-C03

Activity `surgery_medical`; factor `chandra_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XV p.167 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Historical Raman surgery avoidsMooninnatalMoonsign.

Pointer: `frozen_pass2/rules.json#/surgery_medical/rules/8`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: SURGERY_MEDICAL-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SURGERY_MEDICAL-002-C04

Activity `surgery_medical`; factor `other_doshas`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XV p.167 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Historical Raman surgery avoidsbodypart correspondingtotransitMoonsign; no anatomicaltablederived.

Pointer: `frozen_pass2/rules.json#/surgery_medical/rules/9`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: SURGERY_MEDICAL-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SURGERY_MEDICAL-003-C01

Activity `surgery_medical`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XV pp.167–168 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Historical Raman surgery eighthunoccupied.

Pointer: `frozen_pass2/rules.json#/surgery_medical/rules/10`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: SURGERY_MEDICAL-003. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SURGERY_MEDICAL-003-C02

Activity `surgery_medical`; factor `other_doshas`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XV pp.167–168 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Historical Raman surgery Marspowerful.

Pointer: `frozen_pass2/rules.json#/surgery_medical/rules/11`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: SURGERY_MEDICAL-003. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SURGERY_MEDICAL-003-C03

Activity `surgery_medical`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XV pp.167–168 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Historical Raman surgery fortifybodyparthouse; numericmappingnotfullyextracted.

Pointer: `frozen_pass2/rules.json#/surgery_medical/rules/12`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: SURGERY_MEDICAL-003. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SURGERY_MEDICAL-003-C04

Activity `surgery_medical`; factor `other_doshas`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XV pp.167–168 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Historical Raman surgery avoidMars-Saturn mutualaspect.

Pointer: `frozen_pass2/rules.json#/surgery_medical/rules/13`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: SURGERY_MEDICAL-003. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## STARTING_MEDICINE-001

Activity `starting_medicine`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.15 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Laghu,mridu,chara,Mula; dual lagna; benefic weekdays and Sunday;12/7/8 clear; not birth star.

Pointer: `frozen_pass2/rules.json#/starting_medicine/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## STARTING_MEDICINE-002

Activity `starting_medicine`; factor `nakshatra`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Bheshaja, Candeshvara — https://www.transliteral.org/pages/z130731000107/view

Raw interpretation: Candeshvara: Mula,Anuradha,Mrigashira,Pushya,Punarvasu,Revati,Ashvini,Shravana,Jyeshtha,Hasta,Chitra,Swati. Thu/Fri/Mon.

Pointer: `frozen_pass2/rules.json#/starting_medicine/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## STARTING_MEDICINE-003

Activity `starting_medicine`; factor `nakshatra`; source_class `jyotisha`; supplied verification `O`; independent primary verification **false**.

Kalaprakasika, N. P. Subramonia Iyer translation, XXXI pp.160–162 — https://archive.org/details/Kalaprakashika

Raw interpretation: General treatment: Ashvini,Rohini,Mrigashira,Punarvasu,Pushya,three Uttaras,Hasta,Chitra,Swati,Anuradha,Shravana,Dhanishtha,Shatabhisha,Revati. Separate disease-specific prescriptions follow.

Pointer: `frozen_pass2/rules.json#/starting_medicine/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SOWING-001

Activity `sowing`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.28–29 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: MC2.29 refers back to ploughing stars and names Shravana,Shatabhisha,Punarvasu,Vishakha; Tue excluded. The exact additive scope of eteshu requires commentary collation; do not implement a subtractive list. Underlying ploughing includes Mula,Vishakha,Magha,chara,dhruva,mridu,kshipra.

Pointer: `frozen_pass2/rules.json#/sowing/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SOWING-002

Activity `sowing`; factor `other_doshas`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.29 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Solar-star relative sowing/ploughing chakra in2.29 encoded numbers; not decoded here, executable table U.

Pointer: `frozen_pass2/rules.json#/sowing/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SOWING-003

Activity `sowing`; factor `karana`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

BS99.4 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm

Raw interpretation: Gara explicitly supports agriculture and seed sowing.

Pointer: `frozen_pass2/rules.json#/sowing/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SOWING-004

Activity `sowing`; factor `nakshatra`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Krshi, Rajamartanda — https://www.transliteral.org/pages/z130730234637/view

Raw interpretation: Rajamartanda quoted: Rohini,Shravana,three Uttaras,Punarvasu,Magha,Hasta,Pushya,Ashvini,Revati,Mrigashira,Shatabhisha,Swati,Vishakha;Thu/Sun/Mon/Fri/Wed;good lagna for sowing,planting AND harvesting. Do not confuse Rajamartanda with Muhurta Martanda.

Pointer: `frozen_pass2/rules.json#/sowing/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## HARVEST-001

Activity `harvest`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.31 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: List encoded in2.31 includes tikshna,PBhadrapada,Hasta,Krittika,Dhanishtha,Shravana,Mrigashira,Swati,Magha,three Uttaras,Purvashadha,Bharani,Chitra,Pushya; preserve original for collation. Fixed lagna; no Sat/Tue/rikta.

Pointer: `frozen_pass2/rules.json#/harvest/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## HARVEST-002

Activity `harvest`; factor `lagna`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.31–33 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Fixed rising sign; distinct threshing/storage rules2.32–33 are not harvest synonyms.

Pointer: `frozen_pass2/rules.json#/harvest/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## HARVEST-003

Activity `harvest`; factor `nakshatra`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Krshi, Rajamartanda — https://www.transliteral.org/pages/z130730234637/view

Raw interpretation: Rajamartanda quoted: Rohini,Shravana,three Uttaras,Punarvasu,Magha,Hasta,Pushya,Ashvini,Revati,Mrigashira,Shatabhisha,Swati,Vishakha;Thu/Sun/Mon/Fri/Wed;good lagna for sowing,planting AND harvesting. Do not confuse Rajamartanda with Muhurta Martanda.

Pointer: `frozen_pass2/rules.json#/harvest/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## WELL_DIGGING-001

Activity `well_digging`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.25 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Anuradha,Hasta,dhruva,Dhanishtha,Shatabhisha,Magha,Purvashadha,Revati,Pushya,Mrigashira (compacted Sanskrit list; commentary collation desirable).

Pointer: `frozen_pass2/rules.json#/well_digging/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## WELL_DIGGING-002

Activity `well_digging`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.25 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Weak malefics,Jupiter lagna,Mercury/Venus10,Moon watery amsha. Digging separate from consecrating reservoir MC2.61.

Pointer: `frozen_pass2/rules.json#/well_digging/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## WELL_DIGGING-003

Activity `well_digging`; factor `nakshatra`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Kshudrakala, Varaha — https://www.transliteral.org/pages/z130727004009/view

Raw interpretation: Varaha quoted: Hasta,Shatabhisha,Revati,Shravana,Magha,Anuradha,three Uttaras,Rohini,Pushya; alternate commencement list adds Mrigashira/Dhanishtha. Mon/Wed/Thu/Fri,non-rikta/non-chidra,Taurus/Capricorn/Cancer/Aquarius/Pisces,eighth clear.

Pointer: `frozen_pass2/rules.json#/well_digging/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## WELL_DIGGING-004

Activity `well_digging`; factor `apavada`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Bhavishya / Dipika — https://www.transliteral.org/pages/z130727004009/view

Raw interpretation: Reservoir CONSECRATION distinct: Bhavishya via Hemadri says full of water,especially Kartika,some after uttarayana,and no fixed time because WATER is the cause. Dipika prescribes Magha-six-month Shukla excluding Vishnu sleep. Do not reconcile the water-event and seasonal rules.

Pointer: `frozen_pass2/rules.json#/well_digging/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## IDOL_PRATISHTHA-001

Activity `idol_pratishtha`; factor `ayana`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.61 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Uttarayana; Jupiter/Moon/Venus visible; Shukla; mridu/kshipra/chara/dhruva or deity’s own star/tithi/time.

Pointer: `frozen_pass2/rules.json#/idol_pratishtha/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## IDOL_PRATISHTHA-002

Activity `idol_pratishtha`; factor `tithi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.62 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Exclude rikta and Tue; malefics/Moon3/11,benefics not2/12/8.

Pointer: `frozen_pass2/rules.json#/idol_pratishtha/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## IDOL_PRATISHTHA-003

Activity `idol_pratishtha`; factor `lagna`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.62–63 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Sun idol Leo,Vishnu Aquarius/Virgo/Gemini,Shiva Gemini,Devi dual,minor deities movable,all fixed; planet-installation Pushya,other entities Revati,Jina Shravana. The text compact mapping needs commentary check for punctuation/scope.

Pointer: `frozen_pass2/rules.json#/idol_pratishtha/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## IDOL_PRATISHTHA-004

Activity `idol_pratishtha`; factor `masa`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Murtipratishtha, Matsya/Narada/Hemadri — https://www.transliteral.org/pages/z130727004730/view

Raw interpretation: Matsya allows Chaitra,Phalguna,Jyeshtha,Vaishakha,Magha; Narada excludes Chaitra. Hemadri restricts Magha approval to non-Vishnu installation, citing Vishnudharma. Preserve quotation context.

Pointer: `frozen_pass2/rules.json#/idol_pratishtha/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## IDOL_PRATISHTHA-005

Activity `idol_pratishtha`; factor `apavada`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Vaikhanasa via Madhaviya — https://www.transliteral.org/pages/z130727004730/view

Raw interpretation: Vaikhanasa via Madhaviya permits also dakshinayana for Matrka,Bhairava,Varaha,Narasimha,Trivikrama,Mahishasuramardini. These are deity-scoped exceptions to generic uttarayana.

Pointer: `frozen_pass2/rules.json#/idol_pratishtha/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## IDOL_PRATISHTHA-006

Activity `idol_pratishtha`; factor `tithi`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Matsya quoted — https://www.transliteral.org/pages/z130727004730/view

Raw interpretation: Matsya:1,2,3,5,6,7,8,10,11,12,13,full Moon favourable with specified fruits;4 destructive except Yama/Vinayaka;9 destructive except Bhadrakali;14/amavasya adverse. Keep deity exceptions.

Pointer: `frozen_pass2/rules.json#/idol_pratishtha/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## YAJNA_HAVAN-001

Activity `yajna_havan`; factor `other_doshas`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.35–36 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Homa-ahuti: count Sun-star to Moon-star in triplets with planetary sequence Sun,Mercury,Venus,Saturn,Moon,Mars,Jupiter,Rahu,Ketu; malefic group adverse. Agnivasa: (tithi+weekday+1)/4; remainder3/0 earth good,1/2 other realms adverse. Weekday indexing needs commentator confirmation.

Pointer: `frozen_pass2/rules.json#/yajna_havan/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## YAJNA_HAVAN-002

Activity `yajna_havan`; factor `apavada`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.34–36 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Naimittika shanti/pushti in2.34 distinguished from elective auspicious works; do not impose every asta rule on obligatory daily agnihotra.

Pointer: `frozen_pass2/rules.json#/yajna_havan/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## YAJNA_HAVAN-003

Activity `yajna_havan`; factor `ayana`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 9.1–3 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Initial agnyadhana: Sun north; mixed,dhruva,Revati,Mrigashira,Jyeshtha,Pushya stars; no rikta; Moon/Mars/Jupiter/Venus not fallen/combust/defeated/enemy. Not identical to every havan.

Pointer: `frozen_pass2/rules.json#/yajna_havan/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## YAJNA_HAVAN-004

Activity `yajna_havan`; factor `apavada`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Kriyasara — https://www.transliteral.org/pages/z130730235803/view

Raw interpretation: Kriyasara quoted: do not examine ahuti/agni chakra for nitya,naimittika,Durga and (Marathi explanatory scope) samskara homas. Explicit cancellation target is this chakra, not every muhurta factor.

Pointer: `frozen_pass2/rules.json#/yajna_havan/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Chakra exemption target described but complete chakra predicates/indexing not resolved.

Exceptions: No executable exact target edge for this clause.

## YAJNA_HAVAN-005

Activity `yajna_havan`; factor `time_of_day`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Asvalayana Grhyasutra1.2.1; A.F.Stenzler1864, Abhandlungen3,4; GRETIL Tokunaga1995/TEI2020 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_AzvalAyanagRhyasUtra.htm

Raw interpretation: Cooked-food household offerings in evening and morning; applies to this domestic offering, not every yajna.

Pointer: `frozen_pass2/rules.json#/yajna_havan/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## YAJNA_HAVAN-006

Activity `yajna_havan`; factor `tara_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman MuhurthaIII printed22/PDF27 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman lists first feeding/upanayana/coronation/land buying/alphabet learning/sacrifices as favourable at natal star; this record applies only to its named activity, not every event called auspicious.

Pointer: `frozen_pass2/rules.json#/yajna_havan/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## DIKSHA-001

Activity `diksha`; factor `masa`; source_class `jyotisha`; supplied verification `O`; independent primary verification **false**.

Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–62 — https://archive.org/details/Kalaprakashika

Raw interpretation: Month effects: Chaitra suffering,Vaishakha gems,Jyeshtha fatal,Ashadha kin harm,Shravana status,Bhadrapada child loss,Ashvina wellbeing,Kartika mind-growth,Margashirsha evil,Pausha intellect ruin,Magha intellect growth,Phalguna loved; later SAME chapter rejects Ashadha/Bhadrapada/Margashirsha/Magha as pitru-masa. Magha internal tension retained.

Pointer: `frozen_pass2/rules.json#/diksha/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## DIKSHA-002

Activity `diksha`; factor `nakshatra`; source_class `jyotisha`; supplied verification `O`; independent primary verification **false**.

Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–62 — https://archive.org/details/Kalaprakashika

Raw interpretation: Rohini,Ardra,Punarvasu,Pushya,Magha,three Uttaras,Hasta,Chitra,Swati,Anuradha,Jyeshtha,Mula,Shravana,Dhanishtha,Revati; birth/10th/19th stars and sankranti beneficial.

Pointer: `frozen_pass2/rules.json#/diksha/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## DIKSHA-003

Activity `diksha`; factor `tithi`; source_class `jyotisha`; supplied verification `O`; independent primary verification **false**.

Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64 — https://archive.org/details/Kalaprakashika

Raw interpretation: Reject4/8/amavasya,Tuesday; movable best,dual neutral,fixed useless;eighth empty; mantra-siddha chakra and deity-specific exceptions.

Pointer: `frozen_pass2/rules.json#/diksha/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## DIKSHA-004

Activity `diksha`; factor `masa`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Kalaprakasika X printed61 / PDF91 — https://archive.org/details/Kalaprakashika

Raw interpretation: The printed translation itself both praises and prohibits Magha in one page; this is not merely OCR noise.

Pointer: `frozen_pass2/rules.json#/diksha/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## LOANS-001

Activity `loans`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.27 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Lending/investing: Swati,Punarvasu,mridu,Vishakha,Pushya,karna-traya,Ashvini. Karna-traya tentatively Shravana,Dhanishtha,Shatabhisha, pending commentary. Movable lagna;5/8/9 clear. This is NOT the similar-looking fever verse2.45.

Pointer: `frozen_pass2/rules.json#/loans/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## LOANS-002

Activity `loans`; factor `vara`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.27 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Borrowing not Tue,sankranti,vrddhi-yoga,Hasta,Sunday; Wednesday do not give money. Scope borrow vs give retained.

Pointer: `frozen_pass2/rules.json#/loans/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## LOANS-003

Activity `loans`; factor `nakshatra`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.111 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Lending avoid Krittika,Magha,Mula,Shatabhisha,UPhalguni,Punarvasu,birth-star; borrowing avoid Krittika,Mula,Punarvasu,Dhanishtha,birth-star. Potential tension with MC2.27 karna-traya expansion; this expansion is not yet verified.

Pointer: `frozen_pass2/rules.json#/loans/rules/2`.

Disposition: EXCLUDED SOURCE BUNDLE; children: LOANS-003-C01, LOANS-003-C02.

## LOANS-004

Activity `loans`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.111 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Lending Tue/Fri bad; Saturday amavasya never lend; Moon Scorpio bad for lender.

Pointer: `frozen_pass2/rules.json#/loans/rules/3`.

Disposition: EXCLUDED SOURCE BUNDLE; children: LOANS-004-C01, LOANS-004-C02, LOANS-004-C03.

## LOANS-005

Activity `loans`; factor `lagna`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Muhurta Martanda, commentary to miscellaneous v14, printed128/PDF132 — https://archive.org/details/crzy-muhurta-martanda-with-martanda-vallabha-commentary

Raw interpretation: Martanda prescribes movable lagna for lending/investment under kusida-vyavahara.

Pointer: `frozen_pass2/rules.json#/loans/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## LOANS-006

Activity `loans`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Muhurta Martanda miscellaneous v14 commentary, printed128/PDF132 — https://archive.org/details/crzy-muhurta-martanda-with-martanda-vallabha-commentary

Raw interpretation: Martanda commentary says do not borrow on Tuesday.

Pointer: `frozen_pass2/rules.json#/loans/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## LOANS-003-C01

Activity `loans`; factor `nakshatra`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.111 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman lending excludesKrittika/Magha/Mula/Shatabhisha/UttaraPhalguni/Punarvasu/natalstar.

Pointer: `frozen_pass2/rules.json#/loans/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: LOANS-003. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## LOANS-003-C02

Activity `loans`; factor `nakshatra`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.111 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman borrowing excludesKrittika/Mula/Punarvasu/Dhanishtha/natalstar.

Pointer: `frozen_pass2/rules.json#/loans/rules/7`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: LOANS-003. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## LOANS-004-C01

Activity `loans`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.111 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman lendingTue/Fri inauspicious.

Pointer: `frozen_pass2/rules.json#/loans/rules/8`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: LOANS-004. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## LOANS-004-C02

Activity `loans`; factor `tithi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.111 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman lending forbidden onSaturday-amavasya conjunction; compound isone predicate, not standaloneSaturdayban.

Pointer: `frozen_pass2/rules.json#/loans/rules/9`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: LOANS-004. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## LOANS-004-C03

Activity `loans`; factor `other_doshas`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, X p.111 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman lending MoonScorpio adverse; transitingMoon signnot natalstrength.

Pointer: `frozen_pass2/rules.json#/loans/rules/10`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: LOANS-004. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## LEGAL_MATTERS-001

Activity `legal_matters`; factor `nakshatra`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XVII p.176 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Filing suit: Ashvini,Rohini,Mrigashira,Pushya,UPhalguni,Hasta,Chitra,Anuradha,Dhanishtha,Revati; no Tue/Sat.

Pointer: `frozen_pass2/rules.json#/legal_matters/rules/0`.

Disposition: EXCLUDED SOURCE BUNDLE; children: LEGAL_MATTERS-001-C01, LEGAL_MATTERS-001-C02.

## LEGAL_MATTERS-002

Activity `legal_matters`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XVII p.176 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Jupiter trikona; no malefic sixth; lagna/sixth lords far apart; Aries lagna or navamsha; benefics kendras imply peace. Do not override legal deadlines.

Pointer: `frozen_pass2/rules.json#/legal_matters/rules/1`.

Disposition: EXCLUDED SOURCE BUNDLE; children: LEGAL_MATTERS-002-C01, LEGAL_MATTERS-002-C02, LEGAL_MATTERS-002-C03, LEGAL_MATTERS-002-C04, LEGAL_MATTERS-002-C05.

## LEGAL_MATTERS-001-C01

Activity `legal_matters`; factor `nakshatra`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XVII p.176 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman filing suit star list as parent LEGAL_MATTERS-001.

Pointer: `frozen_pass2/rules.json#/legal_matters/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: LEGAL_MATTERS-001. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## LEGAL_MATTERS-001-C02

Activity `legal_matters`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XVII p.176 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman filing suit rejectsTue/Sat; do not misslegaldeadlines.

Pointer: `frozen_pass2/rules.json#/legal_matters/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: LEGAL_MATTERS-001. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## LEGAL_MATTERS-002-C01

Activity `legal_matters`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XVII p.176 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman filing suit Jupitertrikona.

Pointer: `frozen_pass2/rules.json#/legal_matters/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: LEGAL_MATTERS-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## LEGAL_MATTERS-002-C02

Activity `legal_matters`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XVII p.176 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman filing suit nomalefic6.

Pointer: `frozen_pass2/rules.json#/legal_matters/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: LEGAL_MATTERS-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## LEGAL_MATTERS-002-C03

Activity `legal_matters`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XVII p.176 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman filing suit lagna/sixthlords farapart; numericorb unspecified.

Pointer: `frozen_pass2/rules.json#/legal_matters/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: LEGAL_MATTERS-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## LEGAL_MATTERS-002-C04

Activity `legal_matters`; factor `lagna`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XVII p.176 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman filing suit Arieslagna OR Ariesnavamsha.

Pointer: `frozen_pass2/rules.json#/legal_matters/rules/7`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: LEGAL_MATTERS-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## LEGAL_MATTERS-002-C05

Activity `legal_matters`; factor `apavada`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XVII p.176 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman beneficskendras indicatepeace, not permissiontoignoreotherclauses.

Pointer: `frozen_pass2/rules.json#/legal_matters/rules/8`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: LEGAL_MATTERS-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CRADLING-001

Activity `cradling`; factor `masa`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.14–15 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Cradle raising on12/16/6/10 days, auspicious day,mridu/laghu/dhruva. Solar-star cradle chakra separate.

Pointer: `frozen_pass2/rules.json#/cradling/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPAVESHANA-001

Activity `upaveshana`; factor `masa`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.21 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Fifth month; worship Earth/Varaha; Mars favourable,non-rikta. Dhruva,Mrigashira,Jyeshtha,Anuradha,laghu.

Pointer: `frozen_pass2/rules.json#/upaveshana/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## TREE_PLANTING-001

Activity `tree_planting`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.13 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Vishakha,Mula,mridu,dhruva,Shatabhisha,kshipra.

Pointer: `frozen_pass2/rules.json#/tree_planting/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## TREE_PLANTING-002

Activity `tree_planting`; factor `nakshatra`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Vrksaropana — https://www.transliteral.org/pages/z130727004628/view

Raw interpretation: Candeshvara: Punarvasu,Mrigashira,Magha,Pushya,Vishakha,Revati,Mula,three Uttaras,Ashvini,Shatabhisha. Differs from MC generic mridu/dhruva expansion.

Pointer: `frozen_pass2/rules.json#/tree_planting/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PLOUGHING-001

Activity `ploughing`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.28 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Mula,Vishakha,Magha,chara,dhruva,mridu,kshipra; avoid Sun/Sat; weak malefics,well-grown Moon in watery navamsha,Jupiter lagna.

Pointer: `frozen_pass2/rules.json#/ploughing/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## PLOUGHING-002

Activity `ploughing`; factor `lagna`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.28 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Not Leo/Aquarius; verse repeats Cancer/Aries/Capricorn/Aquarius as loss-signs; no rikta/6. Keep textual repeat not silently repair.

Pointer: `frozen_pass2/rules.json#/ploughing/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRAIN_STORAGE-001

Activity `grain_storage`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.33 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Exclude mixed,ugra,Ardra,Ashlesha,Jyeshtha; avoid Cancer/Aries/Libra lagna; auspicious day. Separate grain growth stars dhruva,Pushya,Vishakha,Jyeshtha,Ashvini,chara.

Pointer: `frozen_pass2/rules.json#/grain_storage/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## GRAIN_STORAGE-002

Activity `grain_storage`; factor `nakshatra`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Candeshvara — https://www.transliteral.org/pages/z130730234637/view

Raw interpretation: Candeshvara: Hasta,Chitra,Punarvasu,Swati,Revati,Shravana,Dhanishtha,Shatabhisha;Thu/Wed/Fri;fixed lagna.

Pointer: `frozen_pass2/rules.json#/grain_storage/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NEW_GRAIN_EATING-001

Activity `new_grain_eating`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.37 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Chara/kshipra/mridu,good lagna; avoid nanda,visha-ghati,Chaitra/Pausha,Sat/Tue.

Pointer: `frozen_pass2/rules.json#/new_grain_eating/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NEW_GRAIN_EATING-002

Activity `new_grain_eating`; factor `sequence`; source_class `smriti`; supplied verification `P`; independent primary verification **false**.

Apastamba Grhyasutra19.6–7; GRETIL Sanskrit input from SanskritNet; not proofread; print edition unidentified; root separated from Haradatta/Sudarshana commentaries — https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/5_vedang/2_grhya/apastgcu.htm

Raw interpretation: Agrayana before eating new grain in the non-Ahitagni procedure; keep ritual population scope.

Pointer: `frozen_pass2/rules.json#/new_grain_eating/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NEW_CLOTHES-001

Activity `new_clothes`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.10 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Revati,dhruva,Ashvini,Hasta,Pushya,Punarvasu plus compact panchaka/vasava expression in2.10 (exact expansion U); red garment Mars day special; avoid rikta/Sat/Mon/Tue generally.

Pointer: `frozen_pass2/rules.json#/new_clothes/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## NEW_CLOTHES-002

Activity `new_clothes`; factor `apavada`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.12 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: At marriage, Brahmana’s instruction or king’s affectionate gift, clothes may be worn on otherwise rejected star/day.

Pointer: `frozen_pass2/rules.json#/new_clothes/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## JEWELLERY_WEARING-001

Activity `jewellery_wearing`; factor `apavada`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.10 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: MC2.10 includes coral,teeth,conch,gold with clothes; wearing not purchase.

Pointer: `frozen_pass2/rules.json#/jewellery_wearing/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## JEWELLERY_MANUFACTURE-001

Activity `jewellery_manufacture`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.19 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Tri-pushkara,chara,kshipra,dhruva for making ornaments; gems exclude tikshna/ugra; Sunday/Tuesday with Aries/Scorpio/Leo lagna; pearl ornaments additional chara/dhruva/mridu/kshipra.

Pointer: `frozen_pass2/rules.json#/jewellery_manufacture/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CATTLE_TRADE-001

Activity `cattle_trade`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.13–17 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Kshipra,Revati,Krittika,Jyeshtha,Mrigashira,Punarvasu,Shatabhisha,Dhanishtha for cattle buying/selling; 2.16 prohibits sale in buying-star and vice versa. Keep scoped cattle exception separate.

Pointer: `frozen_pass2/rules.json#/cattle_trade/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CATTLE_TRADE-002

Activity `cattle_trade`; factor `tithi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Jyotirnibandha Go-kraya-vikraya-adi section v2, printed228/PDF253; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U — https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H

Raw interpretation: Cattle-work section excludes rikta tithis; applies to cattle buying/selling context, not all commerce.

Pointer: `frozen_pass2/rules.json#/cattle_trade/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## CATTLE_TRADE-003

Activity `cattle_trade`; factor `other_doshas`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Jyotirnibandha Go-kraya-vikraya-adi section v2, printed228/PDF253; Sivaraja Jyotirnibandha, Anandashrama85 RanganathaSastriVaidya catalog witness; year/title-page collation U — https://archive.org/details/jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H

Raw interpretation: Cattle-work section excludes sankranti; no universal ban on all activities inferred.

Pointer: `frozen_pass2/rules.json#/cattle_trade/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## DEBT_REPAYMENT-001

Activity `debt_repayment`; factor `vara`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Rnamoksha — https://www.transliteral.org/pages/z130730235453/view

Raw interpretation: Shridhara: Guru/Shani days/signs/amshas,rikta,on Saturday kulika rising; Anuradha second pada and Maitra muhurta. Exact AND/OR logical grouping requires punctuation collation, do not assume all simultaneous.

Pointer: `frozen_pass2/rules.json#/debt_repayment/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## DEBT_REPAYMENT-002

Activity `debt_repayment`; factor `gulika`; source_class `jyotisha`; supplied verification `O`; independent primary verification **false**.

Kalaprakasika, N. P. Subramonia Iyer translation, XXXII p.165 — https://archive.org/details/Kalaprakashika

Raw interpretation: Gulika lagna Tue/Sat/Sun with9/14/4 respectively auspicious, but Vishti+Gulika on same weekday/tithi groups in following paragraph adverse. Internal conjunction-sensitive tension; do not globally ban gulika for repayment.

Pointer: `frozen_pass2/rules.json#/debt_repayment/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## DEBT_REPAYMENT-003

Activity `debt_repayment`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Muhurta Martanda miscellaneous v14 commentary, printed128/PDF132 — https://archive.org/details/crzy-muhurta-martanda-with-martanda-vallabha-commentary

Raw interpretation: Martanda commentary permits debt discharge on Tuesday; distinct from Tuesday borrowing prohibition.

Pointer: `frozen_pass2/rules.json#/debt_repayment/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SHAVING-001

Activity `shaving`; factor `tithi`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.34–36 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Chaula weekdays/stars cross-reference; avoid vyatipata,11,12,9th day,sandhya,rikta,parva,night; context restrictions after bathing/oiling/eating and departure.

Pointer: `frozen_pass2/rules.json#/shaving/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## SHAVING-002

Activity `shaving`; factor `apavada`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

BS97.14 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm

Raw interpretation: Royal order,brahmana consent,marriage,death impurity,release from bonds,sacrificial initiation permit all stars.

Pointer: `frozen_pass2/rules.json#/shaving/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MEDICINE_PREPARATION-001

Activity `medicine_preparation`; factor `tithi`; source_class `jyotisha`; supplied verification `O`; independent primary verification **false**.

Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163 — https://archive.org/details/Kalaprakashika

Raw interpretation: 6/8/4/14/9 good;2/12 reject;some1/6/11;movable best,fixed avoid,dual neutral;6/7/8 empty;fixed karanas and nitya-yogas good,Vishti reject.

Pointer: `frozen_pass2/rules.json#/medicine_preparation/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MEDICINE_PREPARATION-002

Activity `medicine_preparation`; factor `lagna`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XV p.168 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: The printed text itself permits Chara or Dwiswabhava and immediately rejects common signs. Both incompatible clauses verified; do not repair to fixed signs.

Pointer: `frozen_pass2/rules.json#/medicine_preparation/rules/1`.

Disposition: EXCLUDED SOURCE BUNDLE; children: MEDICINE_PREPARATION-002-C01, MEDICINE_PREPARATION-002-C02.

## MEDICINE_PREPARATION-003

Activity `medicine_preparation`; factor `lagna_shuddhi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha first-edition1948, printed168/PDF156 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Historical Raman medicine preparation: sixth,seventh,eighth unoccupied.

Pointer: `frozen_pass2/rules.json#/medicine_preparation/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MEDICINE_PREPARATION-004

Activity `medicine_preparation`; factor `vara`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha first-edition1948, printed168/PDF156 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Historical Raman medicine preparation: Sun/Mon/Wed/Thu/Fri.

Pointer: `frozen_pass2/rules.json#/medicine_preparation/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MEDICINE_PREPARATION-005

Activity `medicine_preparation`; factor `tithi`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman Muhurtha first-edition1948, printed168/PDF156 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Historical Raman medicine preparation:1/6/8/4/9/14/11.

Pointer: `frozen_pass2/rules.json#/medicine_preparation/rules/4`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MEDICINE_PREPARATION-002-C01

Activity `medicine_preparation`; factor `lagna`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XV p.168 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman medicinepreparation permitsmovableORdualsigns, printedclause1.

Pointer: `frozen_pass2/rules.json#/medicine_preparation/rules/5`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: MEDICINE_PREPARATION-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## MEDICINE_PREPARATION-002-C02

Activity `medicine_preparation`; factor `lagna`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman, Muhurtha, 1948 first-edition witness, XV p.168 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman medicinepreparation rejectscommonsigns, printedclause2; conflictswithdualinclusion.

Pointer: `frozen_pass2/rules.json#/medicine_preparation/rules/6`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: MEDICINE_PREPARATION-002. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BATH_AFTER_ILLNESS-001

Activity `bath_after_illness`; factor `nakshatra`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Arogya-snana — https://www.transliteral.org/pages/z130731000107/view

Raw interpretation: Shripati rejects dhruva,Ashlesha,Punarvasu,Swati,Magha,Revati and Mon/Fri. Next Sanskrit says bahula-paksha; Marathi says Shukla. Preserve Sanskrit/translation conflict.

Pointer: `frozen_pass2/rules.json#/bath_after_illness/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BRIDE_ENTRY-001

Activity `bride_entry`; factor `masa`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 7.1 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Within16 days: even days and5/7/9; later odd year/month/day,after5th year unrestricted. Exact16-day boundary from coded astidina should be commentary-collated.

Pointer: `frozen_pass2/rules.json#/bride_entry/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BRIDE_ENTRY-002

Activity `bride_entry`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 7.2 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Dhruva,kshipra,mridu,Shravana,Dhanishtha,Mula,Magha,Swati; no rikta/Tue/Sun; some also Wed.

Pointer: `frozen_pass2/rules.json#/bride_entry/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## DVIRAGAMANA-001

Activity `dviragamana`; factor `masa`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 8.1 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Odd year; Sun Aquarius/Scorpio/Aries;Sun/Jupiter shuddhi;benefic weekday;Gemini/Pisces/Virgo/Libra/Taurus lagna;kshipra/dhruva/chara/Mrigashira/mridu.

Pointer: `frozen_pass2/rules.json#/dviragamana/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## DVIRAGAMANA-002

Activity `dviragamana`; factor `other_doshas`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 8.2–4 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Facing/right Venus prohibited for child,pregnant,newly married; city-entry,emergency,marriage,first deity/pilgrimage,royal harassment,bride-entry exemptions and lineage exemptions.

Pointer: `frozen_pass2/rules.json#/dviragamana/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ROYAL_CORONATION-001

Activity `royal_coronation`; factor `ayana`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 10.1–4 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Uttarayana; Jupiter/Moon/Venus risen/strong;Mars/Sun/lagna,dasha,natal lords strong; noChaitra/rikta/Tue/night/adhika.

Pointer: `frozen_pass2/rules.json#/royal_coronation/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ROYAL_CORONATION-002

Activity `royal_coronation`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 10.2 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Jyeshtha,Shravana,kshipra,mridu,dhruva;shirsodaya or natal-upachaya rising;malefics3/6/11,benefics kendra/trikona/11/2/3.

Pointer: `frozen_pass2/rules.json#/royal_coronation/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ROYAL_CORONATION-003

Activity `royal_coronation`; factor `tara_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

VrddhaVasisthaSamhita27.5; VrddhaVasisthaSamhita, ChanderMauliRaina Sanskrit/Hindi witness, vol2; imprint/year U; printed28/PDF42 — https://archive.org/details/vriddha-vasishtha-samhita-vol-2-chander-mauli-raina

Raw interpretation: Birth star favourable in the four explicitly named rites (annabhukti/chaula/vratabandha/coronation).

Pointer: `frozen_pass2/rules.json#/royal_coronation/rules/2`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## ROYAL_CORONATION-004

Activity `royal_coronation`; factor `tara_bala`; source_class `jyotisha`; supplied verification `T`; independent primary verification **false**.

Raman MuhurthaIII printed22/PDF27 — https://archive.org/details/in.ernet.dli.2015.128092

Raw interpretation: Raman lists first feeding/upanayana/coronation/land buying/alphabet learning/sacrifices as favourable at natal star; this record applies only to its named activity, not every event called auspicious.

Pointer: `frozen_pass2/rules.json#/royal_coronation/rules/3`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## VEDARAMBHA-001

Activity `vedarambha`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 5.38,54–57 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Veda-specific lists in5.57 (not one universal study list); broader study5.38; exact cryptogram expansions U.

Pointer: `frozen_pass2/rules.json#/vedarambha/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## UPAKARMA-001

Activity `upakarma`; factor `masa`; source_class `jyotisha`; supplied verification `O`; independent primary verification **false**.

Kalaprakasika, N. P. Subramonia Iyer translation, IX pp.57–60 — https://archive.org/details/Kalaprakashika

Raw interpretation: Dedicated chapter IX pp57–60, adhika/mala month and Shravana/Bhadrapada full Moon distinctions. Located and downloaded, not yet extracted losslessly.

Pointer: `frozen_pass2/rules.json#/upakarma/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BOAT_BUILDING-001

Activity `boat_building`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.38 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Exclusion expression yamya-traya-vishakhendra-sarpa-pitryesha is NOT fully expanded; exact yamya-traya parsing U. Thu/Fri/Sun and good lagna; see NS Candeshvara for explicit different list.

Pointer: `frozen_pass2/rules.json#/boat_building/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## BOAT_BUILDING-002

Activity `boat_building`; factor `nakshatra`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Candeshvara, nauka — https://www.transliteral.org/pages/z130730235453/view

Raw interpretation: Candeshvara list in Rnamoksha section: Revati,Ashvini,Shatabhisha,Anuradha,Chitra,Mrigashira,Hasta,Dhanishtha,Krittika;Thu/Fri.

Pointer: `frozen_pass2/rules.json#/boat_building/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## COIN_MINTING-001

Activity `coin_minting`; factor `nakshatra`; source_class `jyotisha`; supplied verification `P`; independent primary verification **false**.

MC 2.20 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Raw interpretation: Dhruva,mridu,chara,kshipra;weekday cryptogram vindusaure is U pending commentary (do not add Tuesday);fulla/jaya tithi;not Guru/Shukra asta;benefics lagna.

Pointer: `frozen_pass2/rules.json#/coin_minting/rules/0`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.

## COIN_MINTING-002

Activity `coin_minting`; factor `vara`; source_class `nibandha`; supplied verification `P`; independent primary verification **false**.

Nirnayasindhu III purvardha, Rajamudra — https://www.transliteral.org/pages/z130730235453/view

Raw interpretation: NS says noSat/Mon. MC weekday cryptogram is unresolved here; NO verified conflict is claimed.

Pointer: `frozen_pass2/rules.json#/coin_minting/rules/1`.

Disposition: UNRESOLVED; effect UNRESOLVED.

Parent context: NONE. Entire parent raw context retained; no child implies satisfaction of sibling conditions.

Gaps: Unformalized source condition/scope/effect. No predicate inferred from tags, textual keywords, documentary fields or source status.

Exceptions: No executable exact target edge for this clause.
