# Per-rule source, evidence and decision appendix

All T2 assignments below mean corpus-mediated interpretation, not independent primary verification. Source P/T/O/W claims remain verbatim. T4 variant relations are in variants.json and the complete raw C01–C19 register. Local clause PASS is not activity ALLOW.

## SAGAI_VAGDANA-001

Activity: `sagai_vagdana`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 6.10–11 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Kanya-varana: Uttara Ashadha, Swati, Shravana, three Purvas, Anuradha, Dhanishtha, Krittika, or marriage-appropriate stars. Vara-varana separately: dhruva stars, Krittika and three Purvas.

Reversible pointer: `snapshot/rules.json#/sagai_vagdana/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Kanya-varana/vara-varana stages and modern sagai mapping must be selected; marriage-appropriate cross-reference and class expansion unresolved.

Cancellation: No executable cancellation asserted by this normalized record.

## SAGAI_VAGDANA-002

Activity: `sagai_vagdana`; primary factor: `vara`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 6.11 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Verse 6.11 says an auspicious day; no numeric weekday whitelist supplied here.

Reversible pointer: `snapshot/rules.json#/sagai_vagdana/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Auspicious day has no weekday whitelist; do not invent one.

Cancellation: No executable cancellation asserted by this normalized record.

## VIVAH-001

Activity: `vivah`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 6.55–58 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Without vedha: Mrigashira, Hasta, Mula, Anuradha, Magha, Rohini, Revati, three Uttaras and Swati. Do not globally reject Mula/Magha as gandamula.

Reversible pointer: `snapshot/rules.json#/vivah/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Vedha is required but not defined; three Uttaras expansion not imported; no blanket Mula/Magha rejection.

Cancellation: No executable cancellation asserted by this normalized record.

## VIVAH-002

Activity: `vivah`; primary factor: `tithi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 6.55 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Reject rikta (4,9,14) and amavasya in this verse; it does not give Raman’s additional exclusions.

Reversible pointer: `snapshot/rules.json#/vivah/rules/1`; formalization: **COMPLETE**.

Paths: P06–P16.

Gaps: No residual within this categorical prohibition check; full activity gaps and exceptions remain.

Cancellation: No executable cancellation asserted by this normalized record.

## VIVAH-003

Activity: `vivah`; primary factor: `lagna_shuddhi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 6.67,86–88 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): No planet in seventh from lagna or Moon (jamitra); Mars eighth and Venus sixth disfavoured; Moon/lagna lord not sixth/eighth. Exact planet-placement prescriptions and exceptions must remain separate, not compressed to one empty-house rule.

Reversible pointer: `snapshot/rules.json#/vivah/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Reference frames, planet universe and differing forbidden/disfavoured effects cannot be collapsed; exact exceptions unresolved.

Cancellation: No executable cancellation asserted by this normalized record.

## VIVAH-004

Activity: `vivah`; primary factor: `other_doshas`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 6.43–51,56–71,81–88,108–110 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Three gandantas, kartari, Moon conjunction, birth-lagna/rashi eighth and twelfth amsha issues; vedha/lata/pata/upagraha; rising/setting/navamsha defects.

Reversible pointer: `snapshot/rules.json#/vivah/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Compound dosha definitions, endpoints, region/scope and exception edges unnormalized.

Cancellation: No executable cancellation asserted by this normalized record.

## VIVAH-005

Activity: `vivah`; primary factor: `varjyam`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 6.49–51 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Visha-nadi starts are encoded by star in 6.49–51; length four nadis scaled by actual star duration /60. Numeric table not decoded here because typed witness is visibly broken; U for executable offsets.

Reversible pointer: `snapshot/rules.json#/vivah/rules/4`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Broken offset table; four nadis times actual star-duration/60 retained symbolically; offsets, units/endpoints UNKNOWN.

Cancellation: No executable cancellation asserted by this normalized record.

## VIVAH-006

Activity: `vivah`; primary factor: `apavada`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 6.68,88–91 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Budha/Shukra/Guru in kendra/trikona cancel specified defect groups in 6.89, not every imaginable ban. Additional cancellation claims in 6.68,90–91; keep all scopes distinct.

Reversible pointer: `snapshot/rules.json#/vivah/rules/5`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Specified defect groups and cancellation targets unenumerated; no universal benefic override.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## VIVAH-007

Activity: `vivah`; primary factor: `abhijit`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 6.52–55 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Wednesday Abhijit is prohibited among weekday durmuhurtas; Abhijit nakshatra definition in 6.55 is a DIFFERENT entity.

Reversible pointer: `snapshot/rules.json#/vivah/rules/6`; formalization: **COMPLETE**.

Paths: P06–P16.

Gaps: No residual within this categorical prohibition check; full activity gaps and exceptions remain.

Cancellation: No executable cancellation asserted by this normalized record.

## VIVAH-008

Activity: `vivah`; primary factor: `regional`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 6.63,69 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Upagraha in Kuru/Bahlika; pata-star in Kalinga/Vanga; lata in Saurashtra/Shalva; vedha all countries.

Reversible pointer: `snapshot/rules.json#/vivah/rules/7`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Ancient-region mapping unknown; no inferred modern geography.

Cancellation: No executable cancellation asserted by this normalized record.

## VIVAH-009

Activity: `vivah`; primary factor: `apavada`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 6.100–102 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Godhuli declared free of many election checks in 6.100, yet 6.102 gives restrictions. Preserve both.

Reversible pointer: `snapshot/rules.json#/vivah/rules/8`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Godhuli freedom qualified by following restrictions; scope, duration/endpoints and targets unresolved.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## VIVAH-010

Activity: `vivah`; primary factor: `masa`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, IX pp.100–102 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Good Magha, Phalguna, Vaishakha, Jyeshtha; ordinary Kartika/Margashirsha. Some allow Pausha with Sun Capricorn and Chaitra with Sun Aries. Tamil Ashadha before Sun Cancer differs from Andhra/Karnataka objection.

Reversible pointer: `snapshot/rules.json#/vivah/rules/9`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: OCR-only; calendar basis and regional alternatives cannot be blended.

Cancellation: No executable cancellation asserted by this normalized record.

## VIVAH-011

Activity: `vivah`; primary factor: `tithi`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Reject Krishna 11 through amavasya, rikta, 8,12,6; best Shukla 2,3,5,7,10,11,13.

Reversible pointer: `snapshot/rules.json#/vivah/rules/10`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: OCR-only; no MC/Raman union or silent additional MC bans.

Cancellation: No executable cancellation asserted by this normalized record.

## VIVAH-012

Activity: `vivah`; primary factor: `vara`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, IX pp.101–102 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Mon/Wed/Thu/Fri best; Sun/Sat middling; Tue rejected.

Reversible pointer: `snapshot/rules.json#/vivah/rules/11`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: OCR-only; best/middling/reject are distinct effects.

Cancellation: No executable cancellation asserted by this normalized record.

## VIVAH-013

Activity: `vivah`; primary factor: `yoga`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, IX p.102 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): OCR lists Vyatipata, Dhruva, Mrityu, Ganda, Vajra, Shula, Vishkambha, Atiganda, Vyaghata, Parigha; Dhruva reading requires scan verification, do not silently replace with Vaidhriti.

Reversible pointer: `snapshot/rules.json#/vivah/rules/12`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: OCR-only Dhruva reading unresolved; do not replace by Vaidhriti.

Cancellation: No executable cancellation asserted by this normalized record.

## VIVAH-014

Activity: `vivah`; primary factor: `abhijit`; profile: `DRIK_MODERN`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Drik, About Abhijit Muhurat — https://www.drikpanchang.com/muhurat/daily/abhijit-muhurat.html

Interpretation (raw): Drik expressly says Abhijit unsuitable for marriage and upanayana; contrast Narada witness below.

Reversible pointer: `snapshot/rules.json#/vivah/rules/13`; formalization: **COMPLETE**.

Paths: P06–P16.

Gaps: No residual within this categorical prohibition check; full activity gaps and exceptions remain.

Cancellation: No executable cancellation asserted by this normalized record.

## VIVAH-015

Activity: `vivah`; primary factor: `abhijit`; profile: `NARADA_BLOG`; source status: **W**; tier **T2**; primary verified here: **false**.

Citation supplied: Naradasamhita blog witness 27.144–148 — https://ptvaishnavi.blogspot.com/2022/02/Narad-samhita-adhyay-27.html

Interpretation (raw): Narada marriage chapter in blog witness allows Abhijit and godhuli, including regional godhuli preference. Blog chapter numbering 27 differs from 1906 contents chapter 29; edition unresolved.

Reversible pointer: `snapshot/rules.json#/vivah/rules/14`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Attributed blog, edition/chapter unresolved; Abhijit/godhuli semantics and region scope not independently verified.

Cancellation: No executable cancellation asserted by this normalized record.

## SIMANTONNAYANA-001

Activity: `simantonnayana`; primary factor: `masa`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.8–10 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Sixth or eighth pregnancy month. Month-lord strong; male sign/navamsha.

Reversible pointer: `snapshot/rules.json#/simantonnayana/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Pregnancy-month basis/endpoints, month-lord strength and male sign/navamsha undefined; do not reduce conjunction to month membership.

Cancellation: No executable cancellation asserted by this normalized record.

## SIMANTONNAYANA-002

Activity: `simantonnayana`; primary factor: `vara`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.8 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Guru, Ravi, Bhauma (Thu/Sun/Tue), unlike Raman.

Reversible pointer: `snapshot/rules.json#/simantonnayana/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Weekday names preserved; whitelist strength/effect not explicitly require versus prefer. Raman difference retained, no complement prohibition.

Cancellation: No executable cancellation asserted by this normalized record.

## SIMANTONNAYANA-003

Activity: `simantonnayana`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.8 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Mrigashira, Pushya, Mula, Shravana, Punarvasu, Hasta; verse also adds dhruva and Revati in later clause.

Reversible pointer: `snapshot/rules.json#/simantonnayana/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Dhruva expansion and connective/scope not formalized; no whitelist complement inferred.

Cancellation: No executable cancellation asserted by this normalized record.

## SIMANTONNAYANA-004

Activity: `simantonnayana`; primary factor: `tithi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.8 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Reject rikta, amavasya, 12,6,8 (arka=12 in numeric context); retain Sanskrit for specialist collation.

Reversible pointer: `snapshot/rules.json#/simantonnayana/rules/3`; formalization: **PARTIAL**.

Paths: P06–P17, P26.

Gaps: Rikta expansion and amavasya clause not atomized here; numeric arka reading retained as supplied, not independently collated.

Cancellation: No executable cancellation asserted by this normalized record.

## SIMANTONNAYANA-005

Activity: `simantonnayana`; primary factor: `chandra_bala`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.9 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Use woman’s Moon strength for marriage and pregnancy samskara; other works husband’s strength.

Reversible pointer: `snapshot/rules.json#/simantonnayana/rules/4`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Woman identified as subject, but Moon-strength truth table not supplied.

Cancellation: No executable cancellation asserted by this normalized record.

## SIMANTONNAYANA-006

Activity: `simantonnayana`; primary factor: `lagna_shuddhi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.8 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Benefics kendra/trikona, malefics 3/6/11.

Reversible pointer: `snapshot/rules.json#/simantonnayana/rules/5`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Benefic/malefic classification, kendra/trikona expansion, quantifiers and placement requirements unresolved.

Cancellation: No executable cancellation asserted by this normalized record.

## SIMANTONNAYANA-007

Activity: `simantonnayana`; primary factor: `masa`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, VII pp.57–58 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Fifth or seventh month, first conception; if missed, before delivery (attributed to Shankha).

Reversible pointer: `snapshot/rules.json#/simantonnayana/rules/6`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: OCR-only; month basis, first conception and missed-time fallback unresolved.

Cancellation: No executable cancellation asserted by this normalized record.

## SIMANTONNAYANA-008

Activity: `simantonnayana`; primary factor: `guru_shukra_asta`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, VII p.58 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Month predominates, so combustion can be ignored.

Reversible pointer: `snapshot/rules.json#/simantonnayana/rules/7`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: OCR-only cancellation; combustion definition, exact targets and prescribed-month applicability unresolved.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## SIMANTONNAYANA-009

Activity: `simantonnayana`; primary factor: `vara`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, VII p.57 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Reject Sun/Tue/Sat; Mon/Wed/Thu/Fri good.

Reversible pointer: `snapshot/rules.json#/simantonnayana/rules/8`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: OCR-only; cannot execute competing weekday recommendation as verified.

Cancellation: No executable cancellation asserted by this normalized record.

## SIMANTONNAYANA-010

Activity: `simantonnayana`; primary factor: `masa`; profile: `DS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Dharmasindhu, Simantakala — https://www.transliteral.org/pages/z80512015839/view

Interpretation (raw): Fourth, eighth, sixth, fifth or ninth month; terminal time birth; if not performed before delivery, rite with son in hand allowed.

Reversible pointer: `snapshot/rules.json#/simantonnayana/rules/9`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Birth fallback and multiple pregnancy-month alternatives preserved; month counting/boundaries unresolved.

Cancellation: No executable cancellation asserted by this normalized record.

## SIMANTONNAYANA-011

Activity: `simantonnayana`; primary factor: `apavada`; profile: `DS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Dharmasindhu, Simantakala — https://www.transliteral.org/pages/z80512015839/view

Interpretation (raw): Uses pumsavana factors; some extend Krishna to tenth. In difficulty allow 6,8,12,14,full moon; first 8/14/10 ghatis respectively excluded for 6/8/12. Fallback Rohini, Revati, three Uttaras; text recommends middle padas.

Reversible pointer: `snapshot/rules.json#/simantonnayana/rules/10`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Difficulty, some-authors variant, pumsavana cross-reference, ghati model/endpoints and middle-pada meanings unresolved; not a blanket exception.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## PUMSAVANA-001

Activity: `pumsavana`; primary factor: `masa`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.10 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Third pregnancy month; previous simanta factors imported by explicit cross-reference.

Reversible pointer: `snapshot/rules.json#/pumsavana/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## PUMSAVANA-002

Activity: `pumsavana`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.8–10 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Explicit previous-rule cross-reference to MC 5.8, not a modern universal list.

Reversible pointer: `snapshot/rules.json#/pumsavana/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## PUMSAVANA-003

Activity: `pumsavana`; primary factor: `masa`; profile: `DS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Dharmasindhu, Pumsavana — https://www.transliteral.org/pages/z80512015706/view

Interpretation (raw): Marathi Dharmasindhu witness: when pregnancy evident, second/fourth/sixth/eighth months, or along with simanta; every pregnancy.

Reversible pointer: `snapshot/rules.json#/pumsavana/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## PUMSAVANA-004

Activity: `pumsavana`; primary factor: `paksha`; profile: `DS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Dharmasindhu, Pumsavana — https://www.transliteral.org/pages/z80512015706/view

Interpretation (raw): Shukla fifth through Krishna fifth, excluding 4/9/14 and full moon.

Reversible pointer: `snapshot/rules.json#/pumsavana/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## PUMSAVANA-005

Activity: `pumsavana`; primary factor: `vara`; profile: `DS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Dharmasindhu, Pumsavana — https://www.transliteral.org/pages/z80512015706/view

Interpretation (raw): Sun/Tue/Thu; some books also Mon/Wed/Fri.

Reversible pointer: `snapshot/rules.json#/pumsavana/rules/4`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## PUMSAVANA-006

Activity: `pumsavana`; primary factor: `nakshatra`; profile: `DS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Dharmasindhu, Pumsavana — https://www.transliteral.org/pages/z80512015706/view

Interpretation (raw): Pushya, Shravana, Hasta, Punarvasu, Mrigashira, Abhijit, Mula, Anuradha, Ashvini; priority Pushya, then Shravana, then Hasta.

Reversible pointer: `snapshot/rules.json#/pumsavana/rules/5`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## PUMSAVANA-007

Activity: `pumsavana`; primary factor: `lagna`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, VII p.56 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): All except Gemini, Cancer, Virgo.

Reversible pointer: `snapshot/rules.json#/pumsavana/rules/6`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## PUMSAVANA-008

Activity: `pumsavana`; primary factor: `lagna_shuddhi`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, VII pp.56–57 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Eighth empty; benefics kendra/trikona; Moon lagna or twelfth and Venus aspecting lagna favoured.

Reversible pointer: `snapshot/rules.json#/pumsavana/rules/7`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## PUMSAVANA-009

Activity: `pumsavana`; primary factor: `masa`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Pumsavana, named quotations — https://www.transliteral.org/pages/z130624051105/view

Interpretation (raw): Jatukarnya in Prayogaparijata: second/third or with simanta; Brhaspati: third except grsti (previously delivered woman), for whom4/6/8; Yama first/second. Preserve distinctions rather than choose one month.

Reversible pointer: `snapshot/rules.json#/pumsavana/rules/8`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## PUMSAVANA-010

Activity: `pumsavana`; primary factor: `vara`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Vasishtha via Jyotirnibandha — https://www.transliteral.org/pages/z130624051105/view

Interpretation (raw): Jyotirnibandha quoting Vasishtha: Sunday/Tuesday/Thursday beneficial, Monday/Wednesday/Friday/Saturday adverse. Not an independently verified Vasishtha-samhita verse.

Reversible pointer: `snapshot/rules.json#/pumsavana/rules/9`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## GARBHADHANA-001

Activity: `garbhadhana`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.5–7 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Three Uttaras, Mrigashira, Hasta, Anuradha, Rohini, Swati, Shravana, Dhanishtha, Shatabhisha good; Chitra/Punarvasu/Pushya/Ashvini middling.

Reversible pointer: `snapshot/rules.json#/garbhadhana/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## GARBHADHANA-002

Activity: `garbhadhana`; primary factor: `tithi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.5–7 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Avoid bhadra,6,parva,rikta, sandhya, first four menstrual nights.

Reversible pointer: `snapshot/rules.json#/garbhadhana/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## GARBHADHANA-003

Activity: `garbhadhana`; primary factor: `vara`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.6 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Reject Tue/Sun/Sat.

Reversible pointer: `snapshot/rules.json#/garbhadhana/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## GARBHADHANA-004

Activity: `garbhadhana`; primary factor: `eclipses`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.5–6 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Eclipse days, vyatipata, vaidhriti, first half parigha, parents’ shraddha day, day-time, gandanta and birth/eighth star exclusions.

Reversible pointer: `snapshot/rules.json#/garbhadhana/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## GARBHADHANA-005

Activity: `garbhadhana`; primary factor: `lagna_shuddhi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.7 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Benefics kendra/trikona, malefics 3/6/11; male-planet-aspected lagna, Moon odd navamsha, even night.

Reversible pointer: `snapshot/rules.json#/garbhadhana/rules/4`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## JATAKARMA-001

Activity: `jatakarma`; primary factor: `masa`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.11 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Jatakarma and related rites on 11th/12th day in this compressed passage; precise scope of adi must be checked in commentary.

Reversible pointer: `snapshot/rules.json#/jatakarma/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## JATAKARMA-002

Activity: `jatakarma`; primary factor: `tithi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.11 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Parva and rikta excluded in 5.11; auspicious day and mridu/dhruva/kshipra stars.

Reversible pointer: `snapshot/rules.json#/jatakarma/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## JATAKARMA-003

Activity: `jatakarma`; primary factor: `apavada`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Jatakarma — https://www.transliteral.org/pages/z130624051529/view

Interpretation (raw): Birth-time rite and ritual-impurity handling must be separated from postponed rite. This section contains birth-triggered purification and delayed performance conditions; not a blanket auspicious-day scheduler.

Reversible pointer: `snapshot/rules.json#/jatakarma/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## JATAKARMA-004

Activity: `jatakarma`; primary factor: `apavada`; profile: `DS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Dharmasindhu, Jatakarma-samskara-vidhi — https://www.transliteral.org/pages/z80512021020/view

Interpretation (raw): If father under Jyotishtoma diksha, defer until avabhrtha; some defer under death impurity until it ends; immediate purification for birth impurity.

Reversible pointer: `snapshot/rules.json#/jatakarma/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## NAMKARANA-001

Activity: `namkarana`; primary factor: `masa`; profile: `DS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Dharmasindhu, Namakarana — https://www.transliteral.org/pages/z80517015359/view

Interpretation (raw): Main time: Brahmana 12th or 11th day (some 10th); Kshatriya/Vaishya 13th/16th; Shudra 22nd day or month. Secondary times month/100 days/year stated. These are historical source categories, not recommended discrimination.

Reversible pointer: `snapshot/rules.json#/namkarana/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## NAMKARANA-002

Activity: `namkarana`; primary factor: `apavada`; profile: `DS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Dharmasindhu, Namakarana — https://www.transliteral.org/pages/z80517015359/view

Interpretation (raw): At main prescribed time auspicious tithi/nakshatra/chandrabala need not be checked; after it, check. Yet vaidhriti/vyatipata/sankranti/eclipse/amavasya/bhadra prohibited even at main time. Adhika and Guru/Shukra asta no defect. Afternoon/night prohibited.

Reversible pointer: `snapshot/rules.json#/namkarana/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## NAMKARANA-003

Activity: `namkarana`; primary factor: `vara`; profile: `DS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Dharmasindhu, Namakarana — https://www.transliteral.org/pages/z80517015359/view

Interpretation (raw): Mon/Wed/Thu/Fri for postponed performance.

Reversible pointer: `snapshot/rules.json#/namkarana/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## NAMKARANA-004

Activity: `namkarana`; primary factor: `nakshatra`; profile: `DS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Dharmasindhu, Namakarana — https://www.transliteral.org/pages/z80517015359/view

Interpretation (raw): Ashvini, three Uttaras, Rohini, Mrigashira, Punarvasu, Pushya, Hasta, Swati, Anuradha, Shravana, Dhanishtha, Shatabhisha, Revati.

Reversible pointer: `snapshot/rules.json#/namkarana/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## NAMKARANA-005

Activity: `namkarana`; primary factor: `lagna`; profile: `DS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Dharmasindhu, Namakarana — https://www.transliteral.org/pages/z80517015359/view

Interpretation (raw): Taurus/Leo/Scorpio recommended.

Reversible pointer: `snapshot/rules.json#/namkarana/rules/4`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## NAMKARANA-006

Activity: `namkarana`; primary factor: `masa`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, VIII pp.58–59 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): 10th,12th,16th day; otherwise auspicious day.

Reversible pointer: `snapshot/rules.json#/namkarana/rules/5`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## NISHKRAMANA-001

Activity: `nishkramana`; primary factor: `masa`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.15 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Fourth month or twelfth day; use travel times by explicit cross-reference.

Reversible pointer: `snapshot/rules.json#/nishkramana/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## NISHKRAMANA-002

Activity: `nishkramana`; primary factor: `masa`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Nishkramana, Yama / Vyasa / Madanaratna — https://www.transliteral.org/pages/z130710000944/view

Interpretation (raw): Jyotirnibandha quoting Yama: third/fourth month; Sun sight in third, Moon in fourth. Madanaratna permits at annaprashana.

Reversible pointer: `snapshot/rules.json#/nishkramana/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## NISHKRAMANA-003

Activity: `nishkramana`; primary factor: `nakshatra`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Vyasa — https://www.transliteral.org/pages/z130710000944/view

Interpretation (raw): Anuradha, Pushya, Punarvasu, Ashvini, Revati, Hasta, Jyeshtha, Mrigashira; favourable tara and Moon.

Reversible pointer: `snapshot/rules.json#/nishkramana/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## NISHKRAMANA-004

Activity: `nishkramana`; primary factor: `vara`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Vyasa — https://www.transliteral.org/pages/z130710000944/view

Interpretation (raw): Wed/Thu/Fri; no rikta; lagna benefic-aspected. Sanskrit sign string includes mrgari; Marathi rendering only Virgo/Aquarius/Libra/Leo; exact sign parsing U.

Reversible pointer: `snapshot/rules.json#/nishkramana/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## ANNAPRASHANA-001

Activity: `annaprashana`; primary factor: `masa`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.17–18 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Boys even months beginning sixth; girls odd months beginning fifth.

Reversible pointer: `snapshot/rules.json#/annaprashana/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## ANNAPRASHANA-002

Activity: `annaprashana`; primary factor: `tithi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.17 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Exclude rikta,nanda,8,amavasya,dvadashi.

Reversible pointer: `snapshot/rules.json#/annaprashana/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## ANNAPRASHANA-003

Activity: `annaprashana`; primary factor: `vara`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.17 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Exclude Sat/Tue/Sun.

Reversible pointer: `snapshot/rules.json#/annaprashana/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## ANNAPRASHANA-004

Activity: `annaprashana`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.17–18 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Dhruva,mridu,laghu,chara. Some reject Anuradha/Shatabhisha/Swati/birth-star; this is explicitly some authors, not consensus.

Reversible pointer: `snapshot/rules.json#/annaprashana/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## ANNAPRASHANA-005

Activity: `annaprashana`; primary factor: `lagna`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.17 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Avoid birth-lagna’s eighth (including amsha), Pisces/Aries/Scorpio.

Reversible pointer: `snapshot/rules.json#/annaprashana/rules/4`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## ANNAPRASHANA-006

Activity: `annaprashana`; primary factor: `lagna_shuddhi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.18 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Tenth empty; benefics kendra/trikona/third, malefics 3/6/11; Moon not 1/6/8.

Reversible pointer: `snapshot/rules.json#/annaprashana/rules/5`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## ANNAPRASHANA-007

Activity: `annaprashana`; primary factor: `masa`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Annaprashana — https://www.transliteral.org/pages/z130710001733/view

Interpretation (raw): Narada in Parijata: solar sixth, or eighth/ninth/tenth/twelfth or completed year. Laugakshi permits after teeth; Shankha half-year/year. Jyotirnibandha: boys sixth/eighth, girls fifth/seventh.

Reversible pointer: `snapshot/rules.json#/annaprashana/rules/6`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## ANNAPRASHANA-008

Activity: `annaprashana`; primary factor: `tara_bala`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Vasishtha — https://www.transliteral.org/pages/z130710001733/view

Interpretation (raw): Vasishtha quoted: birth-star favourable for annaprashana, upanayana, coronation; unfavourable marriage/simanta/travel. Direct conflict with MC some-authors restriction.

Reversible pointer: `snapshot/rules.json#/annaprashana/rules/7`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## ANNAPRASHANA-009

Activity: `annaprashana`; primary factor: `guru_shukra_asta`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, VIII p.60 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Month is most important; combustion ignored.

Reversible pointer: `snapshot/rules.json#/annaprashana/rules/8`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## MUNDAN_CHUDAKARANA-001

Activity: `mundan_chudakarana`; primary factor: `masa`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.29 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Odd years from third; avoid Chaitra; uttarayana.

Reversible pointer: `snapshot/rules.json#/mundan_chudakarana/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## MUNDAN_CHUDAKARANA-002

Activity: `mundan_chudakarana`; primary factor: `vara`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.29 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Wed/Mon/Fri/Thu; favourable matching lagna and amsha.

Reversible pointer: `snapshot/rules.json#/mundan_chudakarana/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## MUNDAN_CHUDAKARANA-003

Activity: `mundan_chudakarana`; primary factor: `tithi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.29 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Avoid 8,12,rikta,pratipada,6,parva.

Reversible pointer: `snapshot/rules.json#/mundan_chudakarana/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## MUNDAN_CHUDAKARANA-004

Activity: `mundan_chudakarana`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.29 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Mridu/chara/laghu with Jyeshtha, but not Anuradha; not birth star.

Reversible pointer: `snapshot/rules.json#/mundan_chudakarana/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## MUNDAN_CHUDAKARANA-005

Activity: `mundan_chudakarana`; primary factor: `lagna_shuddhi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.29–30 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Avoid natal-lagna eighth; eighth empty; malefics 3/6/11.

Reversible pointer: `snapshot/rules.json#/mundan_chudakarana/rules/4`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## MUNDAN_CHUDAKARANA-006

Activity: `mundan_chudakarana`; primary factor: `apavada`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.31–33 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Mother pregnancy beyond fifth month prohibits for young child; older than fifth year allowed; menstruating/puerperal mother prohibition. Taradosha can be mitigated by Moon strength under 5.32.

Reversible pointer: `snapshot/rules.json#/mundan_chudakarana/rules/5`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## MUNDAN_CHUDAKARANA-007

Activity: `mundan_chudakarana`; primary factor: `masa`; profile: `DS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Dharmasindhu, Atha chaulam — https://www.transliteral.org/pages/z80513225817/view

Interpretation (raw): From birth or conception: first/second/third/fifth year or with upanayana per family custom; Magha/Phalguna/Vaishakha/Jyeshtha; no birth month or adhika; eldest not Jyeshtha.

Reversible pointer: `snapshot/rules.json#/mundan_chudakarana/rules/6`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## MUNDAN_CHUDAKARANA-008

Activity: `mundan_chudakarana`; primary factor: `paksha`; profile: `DS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Dharmasindhu, Atha chaulam — https://www.transliteral.org/pages/z80513225817/view

Interpretation (raw): Shukla good; Krishna except last three tithis.

Reversible pointer: `snapshot/rules.json#/mundan_chudakarana/rules/7`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## MUNDAN_CHUDAKARANA-009

Activity: `mundan_chudakarana`; primary factor: `tithi`; profile: `DS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Dharmasindhu, Atha chaulam — https://www.transliteral.org/pages/z80513225817/view

Interpretation (raw): 2,3,5,7,10,11,13 recommended.

Reversible pointer: `snapshot/rules.json#/mundan_chudakarana/rules/8`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## KARNAVEDHA-001

Activity: `karnavedha`; primary factor: `masa`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.24 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): 6th/7th/8th month or odd year; day 12/16 alternative. Avoid Chaitra/Pausha/avama, Hari-sleep, birth month, even year.

Reversible pointer: `snapshot/rules.json#/karnavedha/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## KARNAVEDHA-002

Activity: `karnavedha`; primary factor: `vara`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.24 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Wed/Thu/Fri/Mon.

Reversible pointer: `snapshot/rules.json#/karnavedha/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## KARNAVEDHA-003

Activity: `karnavedha`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.24 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Shravana,Dhanishtha,Punarvasu,mridu,laghu; birth star excluded.

Reversible pointer: `snapshot/rules.json#/karnavedha/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## KARNAVEDHA-004

Activity: `karnavedha`; primary factor: `lagna_shuddhi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.25 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Eighth clear, benefics kendra/trikona/3/11, malefics3/6/11; Jupiter lagna especially good.

Reversible pointer: `snapshot/rules.json#/karnavedha/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## KARNAVEDHA-005

Activity: `karnavedha`; primary factor: `nakshatra`; profile: `BS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: BS 99.6 and apparatus at 97 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm

Interpretation (raw): GRETIL base at 99.6: Pushya,Mrigashira,Chitra,Shravana,Revati; variant parallel at Kern 98.17 has similar text. Do not duplicate as independent authorities.

Reversible pointer: `snapshot/rules.json#/karnavedha/rules/4`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## VIDYARAMBHA-001

Activity: `vidyarambha`; primary factor: `masa`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.37 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Fifth year, Sun north; worship Ganesh,Vishnu,Sarasvati,Lakshmi.

Reversible pointer: `snapshot/rules.json#/vidyarambha/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## VIDYARAMBHA-002

Activity: `vidyarambha`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.37 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Laghu,Shravana,Swati,Revati,Punarvasu,Ardra,Chitra,Anuradha.

Reversible pointer: `snapshot/rules.json#/vidyarambha/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## VIDYARAMBHA-003

Activity: `vidyarambha`; primary factor: `lagna`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.37 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Auspicious non-movable lagna. Exact tithi cryptogram left U rather than guessed.

Reversible pointer: `snapshot/rules.json#/vidyarambha/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## VIDYARAMBHA-004

Activity: `vidyarambha`; primary factor: `masa`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Vidyarambha — https://www.transliteral.org/pages/z130726001917/view

Interpretation (raw): Nrsimha in Madanaratna: fifth year, uttarayana, exclude Kumbha month.

Reversible pointer: `snapshot/rules.json#/vidyarambha/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## VIDYARAMBHA-005

Activity: `vidyarambha`; primary factor: `tithi`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Shridhara / Dipika — https://www.transliteral.org/pages/z130726001917/view

Interpretation (raw): Shridhara: exclude1,rikta,6,8; full Moon strength, fixed or dual sign, eighth clear. Avoid Tue/Sat weekday, sign and amsha. Dipika excludes rainy season and anadhyaya.

Reversible pointer: `snapshot/rules.json#/vidyarambha/rules/4`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## UPANAYANA-001

Activity: `upanayana`; primary factor: `masa`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.39 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Brahmana8th or5th, Kshatriya6th/11th, Vaishya8th/12th from conception or birth; twice stated age is secondary limit. Preserve historical social scope as source metadata.

Reversible pointer: `snapshot/rules.json#/upanayana/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## UPANAYANA-002

Activity: `upanayana`; primary factor: `tithi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.40 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): 2,3,5,11,12,10; Krishna first third permitted; not afternoon.

Reversible pointer: `snapshot/rules.json#/upanayana/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## UPANAYANA-003

Activity: `upanayana`; primary factor: `vara`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.40,48 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Sun/Wed/Thu/Fri/Mon in 5.40. Saturday/night/afternoon/pradosha/anadhyaya prohibitions 5.48.

Reversible pointer: `snapshot/rules.json#/upanayana/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## UPANAYANA-004

Activity: `upanayana`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.40 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Kshipra,dhruva,Ashlesha,chara,Mula,mridu,three Purvas,Ardra. Keep this broad MC list distinct from modern restricted lists.

Reversible pointer: `snapshot/rules.json#/upanayana/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## UPANAYANA-005

Activity: `upanayana`; primary factor: `lagna_shuddhi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.41–47 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Benefics not6/8/12; malefics3/6/11; Venus/Moon not12; malefics not1/5/8; full Moon Taurus/Cancer lagna allowed. Jupiter dignity exception for 4/8/12 from natal Moon.

Reversible pointer: `snapshot/rules.json#/upanayana/rules/4`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## UPANAYANA-006

Activity: `upanayana`; primary factor: `tara_bala`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.45 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Birth star/month/lagna expressly favourable for specified first-born Brahmana case; other categories not first-born in 5.45.

Reversible pointer: `snapshot/rules.json#/upanayana/rules/5`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## UPANAYANA-007

Activity: `upanayana`; primary factor: `apavada`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.56 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Anadhyaya/utpata arising after brahmaudana preparation / commencement can continue after shanti.

Reversible pointer: `snapshot/rules.json#/upanayana/rules/6`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## UPANAYANA-008

Activity: `upanayana`; primary factor: `tithi`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, VIII pp.64–65 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): OCR pp64–65 has a different list including Shukla6/7 and Krishna1–3, rejects11/12; late-age14 exception. Must scan-collate before encoding.

Reversible pointer: `snapshot/rules.json#/upanayana/rules/7`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## KESHANTA-001

Activity: `keshanta`; primary factor: `masa`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.60 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Sixteenth year; days prescribed for chaula explicitly imported.

Reversible pointer: `snapshot/rules.json#/keshanta/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## KESHANTA-002

Activity: `keshanta`; primary factor: `apavada`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.60 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Cross-reference mundan_chudakarana only for choulokta-divasa, not all age/child-specific conditions.

Reversible pointer: `snapshot/rules.json#/keshanta/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## SAMAVARTANA-001

Activity: `samavartana`; primary factor: `apavada`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.60 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Upanayana-prescribed day and related factors explicitly imported.

Reversible pointer: `snapshot/rules.json#/samavartana/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## SAMAVARTANA-002

Activity: `samavartana`; primary factor: `vara`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Samavartana, Sureshvara — https://www.transliteral.org/pages/z130726003514/view

Interpretation (raw): Sureshvara: Tue/Sat, with upanayana stars and tara/chandra shuddhi. Direct tension with wholesale inheritance of upanayana weekday rules.

Reversible pointer: `snapshot/rules.json#/samavartana/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## SAMAVARTANA-003

Activity: `samavartana`; primary factor: `hora`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Vasishtha / Sudarshana — https://www.transliteral.org/pages/z130726003514/view

Interpretation (raw): Vasishtha: midday auspicious hora; failing that forenoon. Sudarshana bhashya permits dakshinayana when followed by dakshinayana marriage.

Reversible pointer: `snapshot/rules.json#/samavartana/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## GRIHA_PRAVESH_NEW-001

Activity: `griha_pravesh_new`; primary factor: `masa`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 13.1 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Jyeshtha,Magha,Phalguna,Vaishakha; uttarayana.

Reversible pointer: `snapshot/rules.json#/griha_pravesh_new/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Lunar/solar month convention and ayana boundaries unresolved; no date calculator inferred.

Cancellation: No executable cancellation asserted by this normalized record.

## GRIHA_PRAVESH_NEW-002

Activity: `griha_pravesh_new`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 13.1 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Mridu and dhruva; fixed rising sign in natal lagna/Moon upachaya.

Reversible pointer: `snapshot/rules.json#/griha_pravesh_new/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Star classes, fixed sign and natal lagna/Moon upachaya dependency require collation.

Cancellation: No executable cancellation asserted by this normalized record.

## GRIHA_PRAVESH_NEW-003

Activity: `griha_pravesh_new`; primary factor: `lagna_shuddhi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 13.3–4 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Fourth/eighth clear; no natal-star/eighth; avoid Sun/Tue,rikta,movable,amavasya,Chaitra.

Reversible pointer: `snapshot/rules.json#/griha_pravesh_new/rules/2`; formalization: **PARTIAL**.

Paths: P06–P17, P26.

Gaps: Remaining placement, natal-star/eighth, class and month conditions require distinct predicates and reference-frame collation.

Cancellation: No executable cancellation asserted by this normalized record.

## GRIHA_PRAVESH_NEW-004

Activity: `griha_pravesh_new`; primary factor: `tithi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 13.5 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Door-specific: fulla group east, nanda south,bhadra west,jaya north; broad prohibitions still recorded separately.

Reversible pointer: `snapshot/rules.json#/griha_pravesh_new/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Door direction and fulla/nanda/bhadra/jaya mappings not guessed; Bhadra tithi class not Vishti.

Cancellation: No executable cancellation asserted by this normalized record.

## GRIHA_PRAVESH_NEW-005

Activity: `griha_pravesh_new`; primary factor: `nakshatra`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Griha-pravesha — https://www.transliteral.org/pages/z130731000521/view

Interpretation (raw): Ratnakosha quoted allows Pushya,Dhanishtha,Mrigashira,Shatabhisha,Rohini,three Uttaras; Vrddha Garga mridu+dhruva. Different quoted authorities in one source, not one union whitelist.

Reversible pointer: `snapshot/rules.json#/griha_pravesh_new/rules/4`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Ratnakosha and Vrddha Garga are separate quoted options; not one union whitelist.

Cancellation: No executable cancellation asserted by this normalized record.

## GRIHA_PRAVESH_NEW-006

Activity: `griha_pravesh_new`; primary factor: `vara`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Vasishtha — https://www.transliteral.org/pages/z130731000521/view

Interpretation (raw): Vasishtha Wed/Thu/Fri auspicious; Sat stable but theft fear.

Reversible pointer: `snapshot/rules.json#/griha_pravesh_new/rules/5`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Auspicious versus stable/theft-fear effects distinct; Saturday not silently accepted/rejected.

Cancellation: No executable cancellation asserted by this normalized record.

## GRIHA_PRAVESH_NEW-007

Activity: `griha_pravesh_new`; primary factor: `lagna`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, XII pp.135–136 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Fixed best,dual ordinary,movable prohibited unless navamsha Taurus; eighth empty. Natal rashi/star/lagna praised.

Reversible pointer: `snapshot/rules.json#/griha_pravesh_new/rules/6`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: OCR-only; movable/navamsha Taurus exception and natal praise versus MC prohibitions unresolved.

Cancellation: No executable cancellation asserted by this normalized record.

## GRIHA_PRAVESH_NEW-008

Activity: `griha_pravesh_new`; primary factor: `guru_shukra_asta`; profile: `DRIK_MODERN`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Drik 2026 griha-pravesha notes — https://www.drikpanchang.com/shubh-dates/griha-pravesh-dates-with-muhurat.html?year=2026

Interpretation (raw): Drik removes Guru/Shukra set/combust dates and leap lunar month; published windows need location and further lagna selection.

Reversible pointer: `snapshot/rules.json#/griha_pravesh_new/rules/7`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Modern calendar filter; no angular asta criteria, leap-month calculation or window-wide semantics supplied.

Cancellation: No executable cancellation asserted by this normalized record.

## GRIHA_PRAVESH_OLD-001

Activity: `griha_pravesh_old`; primary factor: `masa`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 13.2 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Old house or even new after fire/emergency: Margashirsha,Kartika,Shravana additionally good.

Reversible pointer: `snapshot/rules.json#/griha_pravesh_old/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Additional months are not an exhaustive allowlist; old/emergency scope must not inherit all new-entry rules.

Cancellation: No executable cancellation asserted by this normalized record.

## GRIHA_PRAVESH_OLD-002

Activity: `griha_pravesh_old`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 13.2 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Shatabhisha,Pushya,Swati,Dhanishtha additional stars.

Reversible pointer: `snapshot/rules.json#/griha_pravesh_old/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Additional stars are not exhaustive; baseline inheritance not fully specified.

Cancellation: No executable cancellation asserted by this normalized record.

## GRIHA_PRAVESH_OLD-003

Activity: `griha_pravesh_old`; primary factor: `guru_shukra_asta`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 13.2 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): No necessary asta etc consideration in this scoped old/emergency clause, NOT blanket exemption for all new entries.

Reversible pointer: `snapshot/rules.json#/griha_pravesh_old/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Evidenced scoped exemption; asta-etc scope and precise target edges remain unknown.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## GRIHA_PRAVESH_AFTER_TRAVEL-001

Activity: `griha_pravesh_after_travel`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 11.109 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Return-entry mridu/dhruva; next departure kshipra/chara. Chitra,Krittika,daruna/ugra have distinct feared results.

Reversible pointer: `snapshot/rules.json#/griha_pravesh_after_travel/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Return versus next departure, star classes and feared-result effects remain separate.

Cancellation: No executable cancellation asserted by this normalized record.

## GRIHA_PRAVESH_AFTER_TRAVEL-002

Activity: `griha_pravesh_after_travel`; primary factor: `apavada`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 11.80–82 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Same-day royal departure/entry: do not consider vara/star-shula,pratishukra,yogini; consider entry time rather than departure. Scope royal same-day case, not every journey.

Reversible pointer: `snapshot/rules.json#/griha_pravesh_after_travel/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Royal same-day exemption and entry-time selection evidenced; exact cross-activity target/reference links unresolved.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## BHOOMI_PUJAN_SHILANYAS-001

Activity: `bhoomi_pujan_shilanyas`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 12.15 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Dhruva,mridu,Shatabhisha,Swati,Dhanishtha,Hasta,Pushya. Sutikagriha special Punarvasu.

Reversible pointer: `snapshot/rules.json#/bhoomi_pujan_shilanyas/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## BHOOMI_PUJAN_SHILANYAS-002

Activity: `bhoomi_pujan_shilanyas`; primary factor: `lagna_shuddhi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 12.18 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Reject Sun/Tue,rikta,amavasya; lagna not movable; no panchaka; benefics exclude8/12, malefics3/6/11. Full exact compound in 12.18 merits commentary collation.

Reversible pointer: `snapshot/rules.json#/bhoomi_pujan_shilanyas/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## BHOOMI_PUJAN_SHILANYAS-003

Activity: `bhoomi_pujan_shilanyas`; primary factor: `masa`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 12.15–17 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Door orientation conditioned by solar and lunar month, with alternative authors in12.16. Do NOT reduce these verses to month-only whitelist.

Reversible pointer: `snapshot/rules.json#/bhoomi_pujan_shilanyas/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## BHOOMI_PUJAN_SHILANYAS-004

Activity: `bhoomi_pujan_shilanyas`; primary factor: `other_doshas`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 12.13–14,19 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Rahu-mukha direction and digging side in12.19; vrsavastu chakra12.13–14. Diagram and index expansion U.

Reversible pointer: `snapshot/rules.json#/bhoomi_pujan_shilanyas/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## BHOOMI_PUJAN_SHILANYAS-005

Activity: `bhoomi_pujan_shilanyas`; primary factor: `masa`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Grharambha, named quotations — https://www.transliteral.org/pages/z130731000349/view

Interpretation (raw): Jyotirnibandha quoting Badarayana explicitly prescribes sutrarambha,shilanyasa,stambharambha in Vaishakha,Phalguna,Pausha,Shravana,Margashirsha. Narada quoted gives Margashirsha,Phalguna,Vaishakha,Magha,Shravana,Kartika for building. Kaladarsha interprets Vaishakha/Shravana/Kartika as SOLAR Taurus/Leo/Scorpio; do not conflate lunar months.

Reversible pointer: `snapshot/rules.json#/bhoomi_pujan_shilanyas/rules/4`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## BHOOMI_PUJAN_SHILANYAS-006

Activity: `bhoomi_pujan_shilanyas`; primary factor: `apavada`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Kaladarsha / Karanatantra — https://www.transliteral.org/pages/z130731000349/view

Interpretation (raw): Pausha/Ashadha prohibitions scoped to principal house; allowed road-house/mathas. Kumbha month allowed buildings except granary; kitchen/dining have separate months. This is the source’s own scope interpretation, not corpus reconciliation.

Reversible pointer: `snapshot/rules.json#/bhoomi_pujan_shilanyas/rules/5`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## VASTU_SHANTI-001

Activity: `vastu_shanti`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 13.3 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Mridu,dhruva,kshipra,chara,Mula for vastu worship and bhutabali.

Reversible pointer: `snapshot/rules.json#/vastu_shanti/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## VASTU_SHANTI-002

Activity: `vastu_shanti`; primary factor: `lagna_shuddhi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 13.3 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Benefics1/2/3/4/5/7/9/10/11; malefics3/6/11 from verse’s kendra/trikona/aya/dhana/tri expression.

Reversible pointer: `snapshot/rules.json#/vastu_shanti/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## VASTU_SHANTI-003

Activity: `vastu_shanti`; primary factor: `apavada`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Matsya quote — https://www.transliteral.org/pages/z130731000521/view

Interpretation (raw): Matsya quoted: vastu-shamana before renovation,garden,house-entry,new-prasada,building transformation,door transformation. Separate ritual prerequisite, not new-day filter.

Reversible pointer: `snapshot/rules.json#/vastu_shanti/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## PROPERTY_PURCHASE-001

Activity: `property_purchase`; primary factor: `vara`; profile: `KP_TRANSLATION`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Kalaprakasika, N. P. Subramonia Iyer translation, XXI p.112 — https://archive.org/details/Kalaprakashika

Interpretation (raw): To buy land and cattle: Mon/Tue/Wed/Sat; weekday lord lagna.

Reversible pointer: `snapshot/rules.json#/property_purchase/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## PROPERTY_PURCHASE-002

Activity: `property_purchase`; primary factor: `vara`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, XII p.137 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Mon/Wed/Thu/Sat; some ancient authors allow Tue but Raman rejects it.

Reversible pointer: `snapshot/rules.json#/property_purchase/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## PROPERTY_PURCHASE-003

Activity: `property_purchase`; primary factor: `nakshatra`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, XII p.137 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Ashvini,Rohini,Mrigashira,Punarvasu,Pushya,UPhalguni,Hasta,Swati,Anuradha,UAshadha,Shravana,Dhanishtha,Shatabhisha,UBhadrapada; avoid rikta.

Reversible pointer: `snapshot/rules.json#/property_purchase/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## PROPERTY_PURCHASE-004

Activity: `property_purchase`; primary factor: `lagna_shuddhi`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, XII p.137 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Final negotiations fixed lagna,Jupiter kendra/trikona,Mars11 not1; lagna/seventh lords harmonious; no11th lord12.

Reversible pointer: `snapshot/rules.json#/property_purchase/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## PROPERTY_PURCHASE-005

Activity: `property_purchase`; primary factor: `vara`; profile: `KP_TRANSLATION`; source status: **T**; tier **T2**; primary verified here: **false**.

Citation supplied: Kalaprakasika XXI printed112 / PDF142 — https://archive.org/details/Kalaprakashika

Interpretation (raw): Tuesday is explicitly included in this scanned translation.

Reversible pointer: `snapshot/rules.json#/property_purchase/rules/4`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## VEHICLE_PURCHASE-001

Activity: `vehicle_purchase`; primary factor: `nakshatra`; profile: `DRIK_MODERN`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Drik vehicle purchase notes — https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026

Interpretation (raw): Movable Punarvasu,Swati,Shravana,Dhanishtha,Shatabhisha best; sweet/small stars also first drive.

Reversible pointer: `snapshot/rules.json#/vehicle_purchase/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## VEHICLE_PURCHASE-002

Activity: `vehicle_purchase`; primary factor: `lagna`; profile: `DRIK_MODERN`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Drik vehicle purchase notes — https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026

Interpretation (raw): Movable Aries/Cancer/Libra/Capricorn; dual Gemini/Virgo/Sagittarius/Pisces. Fortify auspicious lagna.

Reversible pointer: `snapshot/rules.json#/vehicle_purchase/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## VEHICLE_PURCHASE-003

Activity: `vehicle_purchase`; primary factor: `rahu_kala`; profile: `DRIK_MODERN`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Drik vehicle purchase notes — https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026

Interpretation (raw): Avoid Rahu-kala overlap; reject windows shorter5min; windows starting after21:00 omitted by display policy, not a classical prohibition.

Reversible pointer: `snapshot/rules.json#/vehicle_purchase/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## VEHICLE_PURCHASE-004

Activity: `vehicle_purchase`; primary factor: `pitru_paksha`; profile: `DRIK_MODERN`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Drik 2026 vehicle calendar — https://www.drikpanchang.com/shubh-dates/vehicle-buying-auspicious-dates-with-muhurat.html?year=2026

Interpretation (raw): Page explicitly rejects Pitru Paksha; no complete timeless date-rule inferred from generated calendar.

Reversible pointer: `snapshot/rules.json#/vehicle_purchase/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## GOLD_JEWELLERY_PURCHASE-001

Activity: `gold_jewellery_purchase`; primary factor: `lagna_shuddhi`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, X p.110–111 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Buying jewellery: Sun and Moon well placed/aspected; usual unfavourable tithis/stars omitted here rather than guessed.

Reversible pointer: `snapshot/rules.json#/gold_jewellery_purchase/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## GOLD_JEWELLERY_PURCHASE-002

Activity: `gold_jewellery_purchase`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.16 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Generic BUYING stars MC2.16: Revati,Shatabhisha,Ashvini,Swati,Shravana,Chitra. This is generic purchase, not a gold-specific auspicious-festival rule.

Reversible pointer: `snapshot/rules.json#/gold_jewellery_purchase/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## BUSINESS_SHOP_OPENING-001

Activity: `business_shop_opening`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.17 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Mitra(Anuradha),dhruva,kshipra; avoid rikta,Tue,Aquarius lagna. Moon/Venus lagna; malefics not8/12; benefics2/11/10.

Reversible pointer: `snapshot/rules.json#/business_shop_opening/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## BUSINESS_SHOP_OPENING-002

Activity: `business_shop_opening`; primary factor: `apavada`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, X p.112 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Buying stock for business is separate: Thu,tenth tithi,Pushya; reject Tue; Mercury/second lord/second house strong; avoid Mercury-Mars affliction. Do not silently apply to opening.

Reversible pointer: `snapshot/rules.json#/business_shop_opening/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## NEW_JOB-001

Activity: `new_job`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.26 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Kshipra or Anuradha.

Reversible pointer: `snapshot/rules.json#/new_job/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## NEW_JOB-002

Activity: `new_job`; primary factor: `vara`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.26 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Wed/Fri/Sun/Thu. Benefic lagna; Sun or Mars11; master-servant yoni and sign-lord friendship.

Reversible pointer: `snapshot/rules.json#/new_job/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## CONTRACTS-001

Activity: `contracts`; primary factor: `karana`; profile: `BS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: BS99.3–4 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm

Interpretation (raw): BS kaulava promotes friendship/choice of friends, vanij commerce; these are thematic support, not proof of a contract-signature rule.

Reversible pointer: `snapshot/rules.json#/contracts/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## TRAVEL-001

Activity: `travel`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 11.9 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Ashvini,Punarvasu,Anuradha,Mrigashira,Pushya,Revati,Hasta,Shravana,Dhanishtha.

Reversible pointer: `snapshot/rules.json#/travel/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Plain star list retained; no forbid-complement or universal subtype transfer.

Cancellation: No executable cancellation asserted by this normalized record.

## TRAVEL-002

Activity: `travel`; primary factor: `tithi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 11.9 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Reject6,12,8,Shukla1,full/new Moon,rikta.

Reversible pointer: `snapshot/rules.json#/travel/rules/1`; formalization: **PARTIAL**.

Paths: P06–P17, P26.

Gaps: Full/new Moon and rikta clauses retained in prose; no imported class expansion or phase-boundary mapping.

Cancellation: No executable cancellation asserted by this normalized record.

## TRAVEL-003

Activity: `travel`; primary factor: `other_doshas`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 11.10 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Directional shula: east Jyeshtha and Mon/Sat; south Purvabhadrapada and Thu; west Rohini and Sun/Fri; north Uttaraphalguni and Tue/Wed.

Reversible pointer: `snapshot/rules.json#/travel/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Directional weekday/star markers explicit; AND versus independent prohibitions not safely atomized from corpus prose. No OR default.

Cancellation: No executable cancellation asserted by this normalized record.

## TRAVEL-004

Activity: `travel`; primary factor: `apavada`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 11.37–38 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Anuradha,Hasta,Pushya,Ashvini support all directions; urgent parigha exception subject direction-lagna shuddhi11.37.

Reversible pointer: `snapshot/rules.json#/travel/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: All-direction support is not automatically cancellation of dishashula; urgent parigha requires direction-lagna shuddhi. Exact targets unknown.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## TRAVEL-005

Activity: `travel`; primary factor: `abhijit`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 11.54 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Dawn except east,godhuli except west,midnight except north,Abhijit except south.

Reversible pointer: `snapshot/rules.json#/travel/rules/4`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Dawn/godhuli/midnight/Abhijit durations and endpoints not defined; except-direction effect not promoted to blanket journey ban.

Cancellation: No executable cancellation asserted by this normalized record.

## TRAVEL-006

Activity: `travel`; primary factor: `lagna_shuddhi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 11.56 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Benefics kendra/trikona; malefics3/6/10/11; Moon not1/6/8/12; Saturn not10,Venus not7; lagna lord not7/6/8/12.

Reversible pointer: `snapshot/rules.json#/travel/rules/5`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Benefic/malefic membership, reference frames, lagna-lord identification and quantifiers undefined.

Cancellation: No executable cancellation asserted by this normalized record.

## TRAVEL-007

Activity: `travel`; primary factor: `regional`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 11.93–95 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Definitions of departure attributed: Garga house-to-house,Bhrgu boundary-to-boundary,Bharadvaja arrow-distance,Vasishtha outside town; further distance variants in11.94. These are genuine rule disagreements, not unit conversions.

Reversible pointer: `snapshot/rules.json#/travel/rules/6`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Garga/Bhrgu/Bharadvaja/Vasishtha departure definitions are selectable but not unit-convertible; distance endpoints undefined.

Cancellation: No executable cancellation asserted by this normalized record.

## TRAVEL-008

Activity: `travel`; primary factor: `other_doshas`; profile: `UNIDENTIFIED_WEB`; source status: **W**; tier **T2**; primary verified here: **false**.

Citation supplied: Unidentified travel compilation vv27–34 — https://www.transliteral.org/pages/z130617044118/view

Interpretation (raw): Yogini tithi directions in unidentified TransLiteral travel compilation:1/9 E,2/10 N,3/11 SE,4/12 SW,5/13 S,6/14 W,7/15 NW,8/amavasya NE. Left/behind favourable; right/front prohibited for civil travel, but right allowed enemy-conquest travel. Attribution to Jyotirnibandha is mediated quote, not direct verification.

Reversible pointer: `snapshot/rules.json#/travel/rules/7`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Unidentified W witness; yogini not dishashula or chandra-vasa; orientation/left/right conventions unnormalized.

Cancellation: No executable cancellation asserted by this normalized record.

## SURGERY_MEDICAL-001

Activity: `surgery_medical`; primary factor: `vara`; profile: `KP_TRANSLATION`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.162 — https://archive.org/details/Kalaprakashika

Interpretation (raw): Tue/Sat,Mars strong,eighth empty; Ardra/Jyeshtha/Ashlesha/Mula with rikta4/9/14; Aries/Cancer/Virgo/Taurus lagna.

Reversible pointer: `snapshot/rules.json#/surgery_medical/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## SURGERY_MEDICAL-002

Activity: `surgery_medical`; primary factor: `paksha`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, XV p.167 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Waxing Moon preferred; exact full Moon avoided; do not operate body-part ruled by transiting Moon sign, natal Moon sign avoided. Historical claims, not validated surgical advice.

Reversible pointer: `snapshot/rules.json#/surgery_medical/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## SURGERY_MEDICAL-003

Activity: `surgery_medical`; primary factor: `lagna_shuddhi`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, XV pp.167–168 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Empty eighth,strong Mars,fortify body-part house,avoid Mars-Saturn mutual aspects.

Reversible pointer: `snapshot/rules.json#/surgery_medical/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## STARTING_MEDICINE-001

Activity: `starting_medicine`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.15 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Laghu,mridu,chara,Mula; dual lagna; benefic weekdays and Sunday;12/7/8 clear; not birth star.

Reversible pointer: `snapshot/rules.json#/starting_medicine/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## STARTING_MEDICINE-002

Activity: `starting_medicine`; primary factor: `nakshatra`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Bheshaja, Candeshvara — https://www.transliteral.org/pages/z130731000107/view

Interpretation (raw): Candeshvara: Mula,Anuradha,Mrigashira,Pushya,Punarvasu,Revati,Ashvini,Shravana,Jyeshtha,Hasta,Chitra,Swati. Thu/Fri/Mon.

Reversible pointer: `snapshot/rules.json#/starting_medicine/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## STARTING_MEDICINE-003

Activity: `starting_medicine`; primary factor: `nakshatra`; profile: `KP_TRANSLATION`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI pp.160–162 — https://archive.org/details/Kalaprakashika

Interpretation (raw): General treatment: Ashvini,Rohini,Mrigashira,Punarvasu,Pushya,three Uttaras,Hasta,Chitra,Swati,Anuradha,Shravana,Dhanishtha,Shatabhisha,Revati. Separate disease-specific prescriptions follow.

Reversible pointer: `snapshot/rules.json#/starting_medicine/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## SOWING-001

Activity: `sowing`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.28–29 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): MC2.29 refers back to ploughing stars and names Shravana,Shatabhisha,Punarvasu,Vishakha; Tue excluded. The exact additive scope of eteshu requires commentary collation; do not implement a subtractive list. Underlying ploughing includes Mula,Vishakha,Magha,chara,dhruva,mridu,kshipra.

Reversible pointer: `snapshot/rules.json#/sowing/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## SOWING-002

Activity: `sowing`; primary factor: `other_doshas`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.29 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Solar-star relative sowing/ploughing chakra in2.29 encoded numbers; not decoded here, executable table U.

Reversible pointer: `snapshot/rules.json#/sowing/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## SOWING-003

Activity: `sowing`; primary factor: `karana`; profile: `BS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: BS99.4 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm

Interpretation (raw): Gara explicitly supports agriculture and seed sowing.

Reversible pointer: `snapshot/rules.json#/sowing/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## SOWING-004

Activity: `sowing`; primary factor: `nakshatra`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Krshi, Rajamartanda — https://www.transliteral.org/pages/z130730234637/view

Interpretation (raw): Rajamartanda quoted: Rohini,Shravana,three Uttaras,Punarvasu,Magha,Hasta,Pushya,Ashvini,Revati,Mrigashira,Shatabhisha,Swati,Vishakha;Thu/Sun/Mon/Fri/Wed;good lagna for sowing,planting AND harvesting. Do not confuse Rajamartanda with Muhurta Martanda.

Reversible pointer: `snapshot/rules.json#/sowing/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## HARVEST-001

Activity: `harvest`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.31 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): List encoded in2.31 includes tikshna,PBhadrapada,Hasta,Krittika,Dhanishtha,Shravana,Mrigashira,Swati,Magha,three Uttaras,Purvashadha,Bharani,Chitra,Pushya; preserve original for collation. Fixed lagna; no Sat/Tue/rikta.

Reversible pointer: `snapshot/rules.json#/harvest/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## HARVEST-002

Activity: `harvest`; primary factor: `lagna`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.31–33 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Fixed rising sign; distinct threshing/storage rules2.32–33 are not harvest synonyms.

Reversible pointer: `snapshot/rules.json#/harvest/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## HARVEST-003

Activity: `harvest`; primary factor: `nakshatra`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Krshi, Rajamartanda — https://www.transliteral.org/pages/z130730234637/view

Interpretation (raw): Rajamartanda quoted: Rohini,Shravana,three Uttaras,Punarvasu,Magha,Hasta,Pushya,Ashvini,Revati,Mrigashira,Shatabhisha,Swati,Vishakha;Thu/Sun/Mon/Fri/Wed;good lagna for sowing,planting AND harvesting. Do not confuse Rajamartanda with Muhurta Martanda.

Reversible pointer: `snapshot/rules.json#/harvest/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## WELL_DIGGING-001

Activity: `well_digging`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.25 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Anuradha,Hasta,dhruva,Dhanishtha,Shatabhisha,Magha,Purvashadha,Revati,Pushya,Mrigashira (compacted Sanskrit list; commentary collation desirable).

Reversible pointer: `snapshot/rules.json#/well_digging/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## WELL_DIGGING-002

Activity: `well_digging`; primary factor: `lagna_shuddhi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.25 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Weak malefics,Jupiter lagna,Mercury/Venus10,Moon watery amsha. Digging separate from consecrating reservoir MC2.61.

Reversible pointer: `snapshot/rules.json#/well_digging/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## WELL_DIGGING-003

Activity: `well_digging`; primary factor: `nakshatra`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Kshudrakala, Varaha — https://www.transliteral.org/pages/z130727004009/view

Interpretation (raw): Varaha quoted: Hasta,Shatabhisha,Revati,Shravana,Magha,Anuradha,three Uttaras,Rohini,Pushya; alternate commencement list adds Mrigashira/Dhanishtha. Mon/Wed/Thu/Fri,non-rikta/non-chidra,Taurus/Capricorn/Cancer/Aquarius/Pisces,eighth clear.

Reversible pointer: `snapshot/rules.json#/well_digging/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## WELL_DIGGING-004

Activity: `well_digging`; primary factor: `apavada`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Bhavishya / Dipika — https://www.transliteral.org/pages/z130727004009/view

Interpretation (raw): Reservoir CONSECRATION distinct: Bhavishya via Hemadri says full of water,especially Kartika,some after uttarayana,and no fixed time because WATER is the cause. Dipika prescribes Magha-six-month Shukla excluding Vishnu sleep. Do not reconcile the water-event and seasonal rules.

Reversible pointer: `snapshot/rules.json#/well_digging/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## IDOL_PRATISHTHA-001

Activity: `idol_pratishtha`; primary factor: `ayana`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.61 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Uttarayana; Jupiter/Moon/Venus visible; Shukla; mridu/kshipra/chara/dhruva or deity’s own star/tithi/time.

Reversible pointer: `snapshot/rules.json#/idol_pratishtha/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## IDOL_PRATISHTHA-002

Activity: `idol_pratishtha`; primary factor: `tithi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.62 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Exclude rikta and Tue; malefics/Moon3/11,benefics not2/12/8.

Reversible pointer: `snapshot/rules.json#/idol_pratishtha/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## IDOL_PRATISHTHA-003

Activity: `idol_pratishtha`; primary factor: `lagna`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.62–63 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Sun idol Leo,Vishnu Aquarius/Virgo/Gemini,Shiva Gemini,Devi dual,minor deities movable,all fixed; planet-installation Pushya,other entities Revati,Jina Shravana. The text compact mapping needs commentary check for punctuation/scope.

Reversible pointer: `snapshot/rules.json#/idol_pratishtha/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## IDOL_PRATISHTHA-004

Activity: `idol_pratishtha`; primary factor: `masa`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Murtipratishtha, Matsya/Narada/Hemadri — https://www.transliteral.org/pages/z130727004730/view

Interpretation (raw): Matsya allows Chaitra,Phalguna,Jyeshtha,Vaishakha,Magha; Narada excludes Chaitra. Hemadri restricts Magha approval to non-Vishnu installation, citing Vishnudharma. Preserve quotation context.

Reversible pointer: `snapshot/rules.json#/idol_pratishtha/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## IDOL_PRATISHTHA-005

Activity: `idol_pratishtha`; primary factor: `apavada`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Vaikhanasa via Madhaviya — https://www.transliteral.org/pages/z130727004730/view

Interpretation (raw): Vaikhanasa via Madhaviya permits also dakshinayana for Matrka,Bhairava,Varaha,Narasimha,Trivikrama,Mahishasuramardini. These are deity-scoped exceptions to generic uttarayana.

Reversible pointer: `snapshot/rules.json#/idol_pratishtha/rules/4`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## IDOL_PRATISHTHA-006

Activity: `idol_pratishtha`; primary factor: `tithi`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Matsya quoted — https://www.transliteral.org/pages/z130727004730/view

Interpretation (raw): Matsya:1,2,3,5,6,7,8,10,11,12,13,full Moon favourable with specified fruits;4 destructive except Yama/Vinayaka;9 destructive except Bhadrakali;14/amavasya adverse. Keep deity exceptions.

Reversible pointer: `snapshot/rules.json#/idol_pratishtha/rules/5`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## YAJNA_HAVAN-001

Activity: `yajna_havan`; primary factor: `other_doshas`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.35–36 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Homa-ahuti: count Sun-star to Moon-star in triplets with planetary sequence Sun,Mercury,Venus,Saturn,Moon,Mars,Jupiter,Rahu,Ketu; malefic group adverse. Agnivasa: (tithi+weekday+1)/4; remainder3/0 earth good,1/2 other realms adverse. Weekday indexing needs commentator confirmation.

Reversible pointer: `snapshot/rules.json#/yajna_havan/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## YAJNA_HAVAN-002

Activity: `yajna_havan`; primary factor: `apavada`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.34–36 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Naimittika shanti/pushti in2.34 distinguished from elective auspicious works; do not impose every asta rule on obligatory daily agnihotra.

Reversible pointer: `snapshot/rules.json#/yajna_havan/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## YAJNA_HAVAN-003

Activity: `yajna_havan`; primary factor: `ayana`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 9.1–3 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Initial agnyadhana: Sun north; mixed,dhruva,Revati,Mrigashira,Jyeshtha,Pushya stars; no rikta; Moon/Mars/Jupiter/Venus not fallen/combust/defeated/enemy. Not identical to every havan.

Reversible pointer: `snapshot/rules.json#/yajna_havan/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## YAJNA_HAVAN-004

Activity: `yajna_havan`; primary factor: `apavada`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Kriyasara — https://www.transliteral.org/pages/z130730235803/view

Interpretation (raw): Kriyasara quoted: do not examine ahuti/agni chakra for nitya,naimittika,Durga and (Marathi explanatory scope) samskara homas. Explicit cancellation target is this chakra, not every muhurta factor.

Reversible pointer: `snapshot/rules.json#/yajna_havan/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## DIKSHA-001

Activity: `diksha`; primary factor: `masa`; profile: `KP_TRANSLATION`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–62 — https://archive.org/details/Kalaprakashika

Interpretation (raw): Month effects: Chaitra suffering,Vaishakha gems,Jyeshtha fatal,Ashadha kin harm,Shravana status,Bhadrapada child loss,Ashvina wellbeing,Kartika mind-growth,Margashirsha evil,Pausha intellect ruin,Magha intellect growth,Phalguna loved; later SAME chapter rejects Ashadha/Bhadrapada/Margashirsha/Magha as pitru-masa. Magha internal tension retained.

Reversible pointer: `snapshot/rules.json#/diksha/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## DIKSHA-002

Activity: `diksha`; primary factor: `nakshatra`; profile: `KP_TRANSLATION`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–62 — https://archive.org/details/Kalaprakashika

Interpretation (raw): Rohini,Ardra,Punarvasu,Pushya,Magha,three Uttaras,Hasta,Chitra,Swati,Anuradha,Jyeshtha,Mula,Shravana,Dhanishtha,Revati; birth/10th/19th stars and sankranti beneficial.

Reversible pointer: `snapshot/rules.json#/diksha/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## DIKSHA-003

Activity: `diksha`; primary factor: `tithi`; profile: `KP_TRANSLATION`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Kalaprakasika, N. P. Subramonia Iyer translation, X pp.61–64 — https://archive.org/details/Kalaprakashika

Interpretation (raw): Reject4/8/amavasya,Tuesday; movable best,dual neutral,fixed useless;eighth empty; mantra-siddha chakra and deity-specific exceptions.

Reversible pointer: `snapshot/rules.json#/diksha/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## DIKSHA-004

Activity: `diksha`; primary factor: `masa`; profile: `KP_TRANSLATION`; source status: **T**; tier **T2**; primary verified here: **false**.

Citation supplied: Kalaprakasika X printed61 / PDF91 — https://archive.org/details/Kalaprakashika

Interpretation (raw): The printed translation itself both praises and prohibits Magha in one page; this is not merely OCR noise.

Reversible pointer: `snapshot/rules.json#/diksha/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## LOANS-001

Activity: `loans`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.27 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Lending/investing: Swati,Punarvasu,mridu,Vishakha,Pushya,karna-traya,Ashvini. Karna-traya tentatively Shravana,Dhanishtha,Shatabhisha, pending commentary. Movable lagna;5/8/9 clear. This is NOT the similar-looking fever verse2.45.

Reversible pointer: `snapshot/rules.json#/loans/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## LOANS-002

Activity: `loans`; primary factor: `vara`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.27 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Borrowing not Tue,sankranti,vrddhi-yoga,Hasta,Sunday; Wednesday do not give money. Scope borrow vs give retained.

Reversible pointer: `snapshot/rules.json#/loans/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## LOANS-003

Activity: `loans`; primary factor: `nakshatra`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, X p.111 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Lending avoid Krittika,Magha,Mula,Shatabhisha,UPhalguni,Punarvasu,birth-star; borrowing avoid Krittika,Mula,Punarvasu,Dhanishtha,birth-star. Potential tension with MC2.27 karna-traya expansion; this expansion is not yet verified.

Reversible pointer: `snapshot/rules.json#/loans/rules/2`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## LOANS-004

Activity: `loans`; primary factor: `vara`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, X p.111 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Lending Tue/Fri bad; Saturday amavasya never lend; Moon Scorpio bad for lender.

Reversible pointer: `snapshot/rules.json#/loans/rules/3`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## LEGAL_MATTERS-001

Activity: `legal_matters`; primary factor: `nakshatra`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, XVII p.176 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Filing suit: Ashvini,Rohini,Mrigashira,Pushya,UPhalguni,Hasta,Chitra,Anuradha,Dhanishtha,Revati; no Tue/Sat.

Reversible pointer: `snapshot/rules.json#/legal_matters/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## LEGAL_MATTERS-002

Activity: `legal_matters`; primary factor: `lagna_shuddhi`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, XVII p.176 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): Jupiter trikona; no malefic sixth; lagna/sixth lords far apart; Aries lagna or navamsha; benefics kendras imply peace. Do not override legal deadlines.

Reversible pointer: `snapshot/rules.json#/legal_matters/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## CRADLING-001

Activity: `cradling`; primary factor: `masa`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.14–15 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Cradle raising on12/16/6/10 days, auspicious day,mridu/laghu/dhruva. Solar-star cradle chakra separate.

Reversible pointer: `snapshot/rules.json#/cradling/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## UPAVESHANA-001

Activity: `upaveshana`; primary factor: `masa`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.21 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Fifth month; worship Earth/Varaha; Mars favourable,non-rikta. Dhruva,Mrigashira,Jyeshtha,Anuradha,laghu.

Reversible pointer: `snapshot/rules.json#/upaveshana/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## TREE_PLANTING-001

Activity: `tree_planting`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.13 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Vishakha,Mula,mridu,dhruva,Shatabhisha,kshipra.

Reversible pointer: `snapshot/rules.json#/tree_planting/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## TREE_PLANTING-002

Activity: `tree_planting`; primary factor: `nakshatra`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Vrksaropana — https://www.transliteral.org/pages/z130727004628/view

Interpretation (raw): Candeshvara: Punarvasu,Mrigashira,Magha,Pushya,Vishakha,Revati,Mula,three Uttaras,Ashvini,Shatabhisha. Differs from MC generic mridu/dhruva expansion.

Reversible pointer: `snapshot/rules.json#/tree_planting/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## PLOUGHING-001

Activity: `ploughing`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.28 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Mula,Vishakha,Magha,chara,dhruva,mridu,kshipra; avoid Sun/Sat; weak malefics,well-grown Moon in watery navamsha,Jupiter lagna.

Reversible pointer: `snapshot/rules.json#/ploughing/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## PLOUGHING-002

Activity: `ploughing`; primary factor: `lagna`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.28 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Not Leo/Aquarius; verse repeats Cancer/Aries/Capricorn/Aquarius as loss-signs; no rikta/6. Keep textual repeat not silently repair.

Reversible pointer: `snapshot/rules.json#/ploughing/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## GRAIN_STORAGE-001

Activity: `grain_storage`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.33 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Exclude mixed,ugra,Ardra,Ashlesha,Jyeshtha; avoid Cancer/Aries/Libra lagna; auspicious day. Separate grain growth stars dhruva,Pushya,Vishakha,Jyeshtha,Ashvini,chara.

Reversible pointer: `snapshot/rules.json#/grain_storage/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## GRAIN_STORAGE-002

Activity: `grain_storage`; primary factor: `nakshatra`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Candeshvara — https://www.transliteral.org/pages/z130730234637/view

Interpretation (raw): Candeshvara: Hasta,Chitra,Punarvasu,Swati,Revati,Shravana,Dhanishtha,Shatabhisha;Thu/Wed/Fri;fixed lagna.

Reversible pointer: `snapshot/rules.json#/grain_storage/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## NEW_GRAIN_EATING-001

Activity: `new_grain_eating`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.37 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Chara/kshipra/mridu,good lagna; avoid nanda,visha-ghati,Chaitra/Pausha,Sat/Tue.

Reversible pointer: `snapshot/rules.json#/new_grain_eating/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## NEW_CLOTHES-001

Activity: `new_clothes`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.10 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Revati,dhruva,Ashvini,Hasta,Pushya,Punarvasu plus compact panchaka/vasava expression in2.10 (exact expansion U); red garment Mars day special; avoid rikta/Sat/Mon/Tue generally.

Reversible pointer: `snapshot/rules.json#/new_clothes/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## NEW_CLOTHES-002

Activity: `new_clothes`; primary factor: `apavada`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.12 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): At marriage, Brahmana’s instruction or king’s affectionate gift, clothes may be worn on otherwise rejected star/day.

Reversible pointer: `snapshot/rules.json#/new_clothes/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## JEWELLERY_WEARING-001

Activity: `jewellery_wearing`; primary factor: `apavada`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.10 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): MC2.10 includes coral,teeth,conch,gold with clothes; wearing not purchase.

Reversible pointer: `snapshot/rules.json#/jewellery_wearing/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## JEWELLERY_MANUFACTURE-001

Activity: `jewellery_manufacture`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.19 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Tri-pushkara,chara,kshipra,dhruva for making ornaments; gems exclude tikshna/ugra; Sunday/Tuesday with Aries/Scorpio/Leo lagna; pearl ornaments additional chara/dhruva/mridu/kshipra.

Reversible pointer: `snapshot/rules.json#/jewellery_manufacture/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## CATTLE_TRADE-001

Activity: `cattle_trade`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.13–17 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Kshipra,Revati,Krittika,Jyeshtha,Mrigashira,Punarvasu,Shatabhisha,Dhanishtha for cattle buying/selling; 2.16 prohibits sale in buying-star and vice versa. Keep scoped cattle exception separate.

Reversible pointer: `snapshot/rules.json#/cattle_trade/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## DEBT_REPAYMENT-001

Activity: `debt_repayment`; primary factor: `vara`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Rnamoksha — https://www.transliteral.org/pages/z130730235453/view

Interpretation (raw): Shridhara: Guru/Shani days/signs/amshas,rikta,on Saturday kulika rising; Anuradha second pada and Maitra muhurta. Exact AND/OR logical grouping requires punctuation collation, do not assume all simultaneous.

Reversible pointer: `snapshot/rules.json#/debt_repayment/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## DEBT_REPAYMENT-002

Activity: `debt_repayment`; primary factor: `gulika`; profile: `KP_TRANSLATION`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Kalaprakasika, N. P. Subramonia Iyer translation, XXXII p.165 — https://archive.org/details/Kalaprakashika

Interpretation (raw): Gulika lagna Tue/Sat/Sun with9/14/4 respectively auspicious, but Vishti+Gulika on same weekday/tithi groups in following paragraph adverse. Internal conjunction-sensitive tension; do not globally ban gulika for repayment.

Reversible pointer: `snapshot/rules.json#/debt_repayment/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## SHAVING-001

Activity: `shaving`; primary factor: `tithi`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.34–36 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Chaula weekdays/stars cross-reference; avoid vyatipata,11,12,9th day,sandhya,rikta,parva,night; context restrictions after bathing/oiling/eating and departure.

Reversible pointer: `snapshot/rules.json#/shaving/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## SHAVING-002

Activity: `shaving`; primary factor: `apavada`; profile: `BS_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: BS97.14 — https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_varAhamihira-bRhatsaMhitA.htm

Interpretation (raw): Royal order,brahmana consent,marriage,death impurity,release from bonds,sacrificial initiation permit all stars.

Reversible pointer: `snapshot/rules.json#/shaving/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: Candidate only; target links/trigger unresolved, P19/P20.

## MEDICINE_PREPARATION-001

Activity: `medicine_preparation`; primary factor: `tithi`; profile: `KP_TRANSLATION`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Kalaprakasika, N. P. Subramonia Iyer translation, XXXI p.163 — https://archive.org/details/Kalaprakashika

Interpretation (raw): 6/8/4/14/9 good;2/12 reject;some1/6/11;movable best,fixed avoid,dual neutral;6/7/8 empty;fixed karanas and nitya-yogas good,Vishti reject.

Reversible pointer: `snapshot/rules.json#/medicine_preparation/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## MEDICINE_PREPARATION-002

Activity: `medicine_preparation`; primary factor: `lagna`; profile: `RAMAN_OCR`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Raman, Muhurtha, 1948 first-edition witness, XV p.168 — https://archive.org/details/in.ernet.dli.2015.128092

Interpretation (raw): OCR says Chara OR Dwiswabhava then says common signs invariably rejected. Internal contradiction must be scanned, not repaired by assumption.

Reversible pointer: `snapshot/rules.json#/medicine_preparation/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## BATH_AFTER_ILLNESS-001

Activity: `bath_after_illness`; primary factor: `nakshatra`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Arogya-snana — https://www.transliteral.org/pages/z130731000107/view

Interpretation (raw): Shripati rejects dhruva,Ashlesha,Punarvasu,Swati,Magha,Revati and Mon/Fri. Next Sanskrit says bahula-paksha; Marathi says Shukla. Preserve Sanskrit/translation conflict.

Reversible pointer: `snapshot/rules.json#/bath_after_illness/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## BRIDE_ENTRY-001

Activity: `bride_entry`; primary factor: `masa`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 7.1 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Within16 days: even days and5/7/9; later odd year/month/day,after5th year unrestricted. Exact16-day boundary from coded astidina should be commentary-collated.

Reversible pointer: `snapshot/rules.json#/bride_entry/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## BRIDE_ENTRY-002

Activity: `bride_entry`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 7.2 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Dhruva,kshipra,mridu,Shravana,Dhanishtha,Mula,Magha,Swati; no rikta/Tue/Sun; some also Wed.

Reversible pointer: `snapshot/rules.json#/bride_entry/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## DVIRAGAMANA-001

Activity: `dviragamana`; primary factor: `masa`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 8.1 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Odd year; Sun Aquarius/Scorpio/Aries;Sun/Jupiter shuddhi;benefic weekday;Gemini/Pisces/Virgo/Libra/Taurus lagna;kshipra/dhruva/chara/Mrigashira/mridu.

Reversible pointer: `snapshot/rules.json#/dviragamana/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## DVIRAGAMANA-002

Activity: `dviragamana`; primary factor: `other_doshas`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 8.2–4 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Facing/right Venus prohibited for child,pregnant,newly married; city-entry,emergency,marriage,first deity/pilgrimage,royal harassment,bride-entry exemptions and lineage exemptions.

Reversible pointer: `snapshot/rules.json#/dviragamana/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## ROYAL_CORONATION-001

Activity: `royal_coronation`; primary factor: `ayana`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 10.1–4 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Uttarayana; Jupiter/Moon/Venus risen/strong;Mars/Sun/lagna,dasha,natal lords strong; noChaitra/rikta/Tue/night/adhika.

Reversible pointer: `snapshot/rules.json#/royal_coronation/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## ROYAL_CORONATION-002

Activity: `royal_coronation`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 10.2 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Jyeshtha,Shravana,kshipra,mridu,dhruva;shirsodaya or natal-upachaya rising;malefics3/6/11,benefics kendra/trikona/11/2/3.

Reversible pointer: `snapshot/rules.json#/royal_coronation/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## VEDARAMBHA-001

Activity: `vedarambha`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 5.38,54–57 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Veda-specific lists in5.57 (not one universal study list); broader study5.38; exact cryptogram expansions U.

Reversible pointer: `snapshot/rules.json#/vedarambha/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## UPAKARMA-001

Activity: `upakarma`; primary factor: `masa`; profile: `KP_TRANSLATION`; source status: **O**; tier **T2**; primary verified here: **false**.

Citation supplied: Kalaprakasika, N. P. Subramonia Iyer translation, IX pp.57–60 — https://archive.org/details/Kalaprakashika

Interpretation (raw): Dedicated chapter IX pp57–60, adhika/mala month and Shravana/Bhadrapada full Moon distinctions. Located and downloaded, not yet extracted losslessly.

Reversible pointer: `snapshot/rules.json#/upakarma/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## BOAT_BUILDING-001

Activity: `boat_building`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.38 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Exclusion expression yamya-traya-vishakhendra-sarpa-pitryesha is NOT fully expanded; exact yamya-traya parsing U. Thu/Fri/Sun and good lagna; see NS Candeshvara for explicit different list.

Reversible pointer: `snapshot/rules.json#/boat_building/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## BOAT_BUILDING-002

Activity: `boat_building`; primary factor: `nakshatra`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Candeshvara, nauka — https://www.transliteral.org/pages/z130730235453/view

Interpretation (raw): Candeshvara list in Rnamoksha section: Revati,Ashvini,Shatabhisha,Anuradha,Chitra,Mrigashira,Hasta,Dhanishtha,Krittika;Thu/Fri.

Reversible pointer: `snapshot/rules.json#/boat_building/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## COIN_MINTING-001

Activity: `coin_minting`; primary factor: `nakshatra`; profile: `MC_TYPED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: MC 2.20 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

Interpretation (raw): Dhruva,mridu,chara,kshipra;weekday cryptogram vindusaure is U pending commentary (do not add Tuesday);fulla/jaya tithi;not Guru/Shukra asta;benefics lagna.

Reversible pointer: `snapshot/rules.json#/coin_minting/rules/0`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.

## COIN_MINTING-002

Activity: `coin_minting`; primary factor: `vara`; profile: `NS_QUOTED`; source status: **P**; tier **T2**; primary verified here: **false**.

Citation supplied: Nirnayasindhu III purvardha, Rajamudra — https://www.transliteral.org/pages/z130730235453/view

Interpretation (raw): NS says noSat/Mon. MC weekday cryptogram is unresolved here; NO verified conflict is claimed.

Reversible pointer: `snapshot/rules.json#/coin_minting/rules/1`; formalization: **UNRESOLVED**.

Paths: P05, P26.

Gaps: Outside prioritized elaboration; natural-language record preserved, not executable.

Cancellation: No executable cancellation asserted by this normalized record.
