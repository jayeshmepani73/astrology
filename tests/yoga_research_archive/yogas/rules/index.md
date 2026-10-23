# Yoga rule architectures — index

- Scope: batches A–G plus shared [primitives.md](primitives.md). Every file has inputs, config options, a T0–T4 evidence table, pseudocode returning RESULT, a decision table, hand-traced edge tests and gaps; every file is evaluated WITH and WITHOUT cancellations (P0).
- Tiers: T0 verse · T1 inference from verse · T2 secondary source · T3 convention/DB · T4 contested.
- Status: DEFINED (cited rule) · ALIAS · CONDITIONAL · NO SOURCE (DB rule only, runs only with `allow_unsourced_rules = TRUE`, T3) · BLOCKED.
- Every citation was rechecked against `/workspace/research/yoga_sources/index.md`; tiers were corrected where the cited text was not in the library or did not state the rule.

## Owner decisions (resolved)

| # | Decision | Default | Labelled alternatives | Basis / tier |
|---|---|---|---|---|
| 1 | Moon benefic | Shukla paksha, 0 ≤ elongation < 180 | `moon_benefic_rule` | moon_paksha report, T1 |
| 2 | Aspects | Graha drishti, BPHS 26 | rasi drishti where Jaimini | T0 |
| 3 | Combustion | Surya Siddhanta orbs | Santhanam table | T0; conflict noted |
| 4 | Friendship | compound (q17) | natural | T0 |
| 5 | STRONG | Shadbala minimums 390/360/300/420/390/330/300 virupas (q09) | dignity proxy (old batch-D fallback) | T0; overrides D fallback |
| 6 | Chara karakas | 7 karakas (BPHS 32.1-2 "saptaiva"; 32.16 MK = PK) | 8 karakas, 7_rahu_on_tie | T0 (q18 verified) |
| 7 | Tajika ithasala orb | faster planet's own orb, inclusive | either_own (max; TYS 6.20-22 example), slower_own (TBh 4.13), moiety, tilaka12 | T1 interpretation (TN comm. 2.5-6, HR 3.3-3.4; q12b) |
| 8 | Ithasala / Ishrafa | perfected ≤ 0°30′ / separation ≥ 1° | — | audit_F, P9 |
| 9 | Shashta-varsha | `garga_1_7`, Jupiter in a Mars sign in houses 2/6/8 | houses 6/8/12 (Pathak Hindi); Saravali 10.8 (= 10.9 in 1907 ed.) literal never fires; jp_4_44 | T0 (q30 M10) |
| 10 | Sarvartha-siddhi | verse table (q10), Fri {0,6,16,21,26} | commentary Wed {2,8,12,16}, Fri {0,6,10,21,26} | T0 vs T2; conflict |
| 11 | Mangal dosha | houses 1, 4, 7, 8, 12 from Lagna; WITH cancels R-KJ-03/04 | Scheme B, Lagna+Moon+Venus, MG options (off) | T0 (Piyushadhara verse on MC 6.7; q11) |
| 12 | Vibhuka | Gada form: all grahas in 7th and 10th (Yavana name, BJ 12.6 notes) — not a Pravrajya | subset reading | T1 (q29); vibhuka_planet retired |
| 13 | Krishi | D9 chart, 9th house | — | T1 |
| 14 | Vahan | prasada reading | — | T1 |
| 15 | Pushkala | PD 6.19 dispositor; any strong aspector | — | T0 |
| 16 | Chatra | nodes excluded | — | T1 |
| 17 | Sun 9th Leo | CONDITIONAL (GH 27) | GH 54(a) | T0 |
| 18 | Deva Mani, Jayamangala | not evaluated (NOT_EVALUABLE_NO_SOURCE) | — | no natal verse; horse-marking origin unverified, T3 (q30 M12) |
| 19 | BPHS 36 yogas (D) | BPHS 36 Sanskrit reading per yoga | JP 7 / PD 6 / Raman as `*_school` options | T0 |
| 20 | PD 6.44 bhava yogas | conjunctive (no वा) | `pd_bhava_conjunctive = FALSE` (Sastri "or") | T0 / T2 |
| 21 | Dasavarga yogas | exact count, D60 list, WITH cancels combust/debilitated (BPHS 6.53) | `dv_count = at_least` | T0 |
| 22 | Harihara Brahma | any of the three (JP 7.162 "three yogas") | `all` (DB) | T0 / T3 |
| 24 | Neechabhanga | DEFINED from PD 7.26-30; PD 7.27/7.30 both lords in kendra from Lagna or Moon (no "mutual" in e-text) | pd727_reference lagna / mutual; include_pd_7_30; include_jp_7_14 (JP 7.14 = e-text 7.24) | T0 verse, Interp. reference (q30 M8) |
| 25 | Vimsati-dina | DEFINED, Garga Hora 1.6-7; Moon 6/8 (Sanskrit) | 6/9 (English ed., DB) | T0 (q29) |
| 26 | Kemadruma | cancellations ON in WITH mode (BJ 13.3, PD 6.5, JP 7.80) | navamsa-kendra variant OFF | T0 (q30 M4) |
| 27 | Amala | Moon by paksha; Rahu/Ketu count as malefics; Lagna OR Moon | seven_grahas; reference/combiner options | T0 (q30 M1-M3) |
| 28 | Pitra Dosha | JP ch.13 v.34 (e-text l.3640-41) | BPHS pitri-shapa vv.20-26; DB rule (unsourced) | T0 (q30 M13) |
| 23 | main.py special_lagnas gap | dropped (bug patched, audit_C) | — | — |

## Engine divergences (from reconcile/mismatches.md; code not edited)

- The engine has no WITH/WITHOUT dual evaluation (P0) and no `allow_unsourced_rules` gate: the NO SOURCE rules still fire by default in code.
- NATURAL_BENEFICS is static; Mercury is never conditional (rule follows BPHS 3.11).
- Per-yoga notes (Kalanidhi, Kemadruma, Harihara Brahma, Shashta-varsha, Mangal dosha, Vimsati-dina 0° bug, Deva Mani/Jayamangala still fire, Maheshwara, Pitra Dosha, duplicate _check_srinatha) are in each file's gaps.

## Counts

- Files: 241 — A 29, B 38, C 37, D 54, E 29, F 20, G 34
- Status: DEFINED 176, NO SOURCE 61, ALIAS 4

## Index

| Yoga | Batch | File | Status | Open gaps |
|---|---|---|---|---|
| sunapha yoga | A | [sunapha_yoga.md](sunapha_yoga.md) | DEFINED (T0) | RESOLVED (T1): mutually exclusive with Durudhara (default) — BPHS 37.7-10 three-way split names Durudhara when both 2nd and 12th are occupied; option keeps the non-exclusive reading.; RESOLVED (T0 rule / T1 edge): Moon benefic ⇔ 0 ≤ e < 180 (Shukla paksha) — moon_paksha/report.md; primitives P3. |
| anapha yoga | A | [anapha_yoga.md](anapha_yoga.md) | DEFINED (T0) | RESOLVED (T1): mutually exclusive with Durudhara (default) — BPHS 37.7-10 three-way split names Durudhara when both 2nd and 12th are occupied; option keeps the non-exclusive reading.; RESOLVED (T0 rule / T1 edge): Moon benefic ⇔ 0 ≤ e < 180 (Shukla paksha) — moon_paksha/report.md; primitives P3. |
| durudhara | A | [durudhara.md](durudhara.md) | DEFINED (T0) | Saravali 13.3 180 permutations are result-level only (no formation effect).; RESOLVED (T0 rule / T1 edge): Moon benefic ⇔ 0 ≤ e < 180 (Shukla paksha) — moon_paksha/report.md; primitives P3. |
| vesi yoga | A | [vesi_yoga.md](vesi_yoga.md) | DEFINED (T0) | RESOLVED (T0 default): one planet suffices (BPHS 38.1-4 "any planet other than the Moon"); HS 19.9 "3 or more" kept as option, T4.; RESOLVED (T1): exclusive (default) — BPHS 38.1-4 names Ubhayachari when both sides are occupied.; RESOLVED (T0): friendship = BPHS 3.55 naisargika table (Santhanam OCR l.1773); engine table identical. |
| vasi | A | [vasi.md](vasi.md) | DEFINED (T0) | RESOLVED (T0 default): one planet suffices (BPHS 38.1-4 "any planet other than the Moon"); HS 19.9 "3 or more" kept as option, T4.; RESOLVED (T1): exclusive (default) — BPHS 38.1-4 names Ubhayachari when both sides are occupied.; RESOLVED (T0): friendship = BPHS 3.55 naisargika table (Santhanam OCR l.1773); engine table identical. |
| ubhayachari | A | [ubhayachari.md](ubhayachari.md) | DEFINED (T0) | RESOLVED (T0 default): one planet suffices (BPHS 38.1-4 "any planet other than the Moon"); HS 19.9 "3 or more" kept as option, T4.; RESOLVED (T1): exclusive (default) — BPHS 38.1-4 names Ubhayachari when both sides are occupied.; RESOLVED (T0): friendship = BPHS 3.55 naisargika table (Santhanam OCR l.1773); engine table identical. |
| ruchaka yoga | A | [ruchaka_yoga.md](ruchaka_yoga.md) | DEFINED (T0) | RECHECK: BPHS Santhanam OCR is in the library (yoga_sources/bphs); Mahapurusha chapter located — tier stays T0 for the kendra+own/exalted rule.; RESOLVED (T0): "bali/balishtha" = STRONG(p) by BPHS 27.32-33 shadbala minimums (q09); combust gate is an option (default FALSE).; RESOLVED (T0): combustion orbs from Surya Siddhanta 9.6-9 (P5, q16).; No dignity cancellation (e.g. neecha-bhanga interplay) in source; none modelled. |
| bhadra yoga | A | [bhadra_yoga.md](bhadra_yoga.md) | DEFINED (T0) | RECHECK: BPHS Santhanam OCR is in the library (yoga_sources/bphs); Mahapurusha chapter located — tier stays T0 for the kendra+own/exalted rule.; RESOLVED (T0): "bali/balishtha" = STRONG(p) by BPHS 27.32-33 shadbala minimums (q09); combust gate is an option (default FALSE).; RESOLVED (T0): Mercury orb 14° (Surya Siddhanta 9.8; q16) — the DB 7° is the Tajika deeptamsa, not a combustion orb. Only used if the combust option is on.; No dignity cancellation (e.g. neecha-bhanga interplay) in source; none modelled. |
| hamsa yoga | A | [hamsa_yoga.md](hamsa_yoga.md) | DEFINED (T0) | RECHECK: BPHS Santhanam OCR is in the library (yoga_sources/bphs); Mahapurusha chapter located — tier stays T0 for the kendra+own/exalted rule.; RESOLVED (T0): "bali/balishtha" = STRONG(p) by BPHS 27.32-33 shadbala minimums (q09); combust gate is an option (default FALSE).; RESOLVED (T0): combustion orbs from Surya Siddhanta 9.6-9 (P5, q16).; No dignity cancellation (e.g. neecha-bhanga interplay) in source; none modelled. |
| malavya yoga | A | [malavya_yoga.md](malavya_yoga.md) | DEFINED (T0) | RECHECK: BPHS Santhanam OCR is in the library (yoga_sources/bphs); Mahapurusha chapter located — tier stays T0 for the kendra+own/exalted rule.; RESOLVED (T0): "bali/balishtha" = STRONG(p) by BPHS 27.32-33 shadbala minimums (q09); combust gate is an option (default FALSE).; RESOLVED (T0): combustion orbs from Surya Siddhanta 9.6-9 (P5, q16).; No dignity cancellation (e.g. neecha-bhanga interplay) in source; none modelled. |
| sasa yoga | A | [sasa_yoga.md](sasa_yoga.md) | DEFINED (T0) | RECHECK: BPHS Santhanam OCR is in the library (yoga_sources/bphs); Mahapurusha chapter located — tier stays T0 for the kendra+own/exalted rule.; RESOLVED (T0): "bali/balishtha" = STRONG(p) by BPHS 27.32-33 shadbala minimums (q09); combust gate is an option (default FALSE).; RESOLVED (T0): combustion orbs from Surya Siddhanta 9.6-9 (P5, q16).; No dignity cancellation (e.g. neecha-bhanga interplay) in source; none modelled. |
| adhi yoga | A | [adhi_yoga.md](adhi_yoga.md) | DEFINED (T0) | "strength grades the result" (BPHS 37.5) is not defined numerically; grade here = count (Raman, T2).; HS 19.1 Lagna reference is an alternate. |
| lagnadhi yoga | A | [lagnadhi_yoga.md](lagnadhi_yoga.md) | DEFINED (T0) | RESOLVED (T1): any benefic in the house set suffices (plural "śubhaiḥ" collective; Raman). Option lagnadhi_require_all_houses.; RESOLVED (T1): nodes cast no aspect (P4.1).; RESOLVED (T0): BPHS 26.2-5 full aspects (P4.1). |
| amala | A | [amala.md](amala.md) | DEFINED (T0) | RESOLVED: BPHS default (only benefics, ≥1, no malefic — red-team A-3 Confirmed); JP "any" is option; reference lagna OR moon default, AND as option (A-3 Downgrade).; Engine: Moon and nodes handled as in this rule (q30 M1-M2); engine Mercury is static benefic (should follow BPHS 3.11); engine lacks reference/combiner options.; No PD or Saravali Amala definition verse found (q30). |
| asubha yoga | A | [asubha_yoga.md](asubha_yoga.md) | DEFINED (T0) | RESOLVED (T0/T1): paksha rule 0 ≤ e < 180 — decides T4/T5 by P3. |
| budhaditya | A | [budhaditya.md](budhaditya.md) | DEFINED (T2) | No classical (Arsha) source in input set; Raman only (T2).; RESOLVED (T1): Raman gives no number; default no degree limit (same-sign conjunction); option budhaditya_max_sep (degrees). |
| chandra mangala yoga | A | [chandra_mangala_yoga.md](chandra_mangala_yoga.md) | DEFINED (T2) | No Arsha source; Raman only. |
| gurumangala yoga | A | [gurumangala_yoga.md](gurumangala_yoga.md) | NO SOURCE | SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).; No classical source found (audit_A source table). DB says conjunction only; code also allows mutual 7th — option gurumangala_mutual_7th (default FALSE per DB). |
| chandra mouleeswara yoga | A | [chandra_mouleeswara_yoga.md](chandra_mouleeswara_yoga.md) | DEFINED (T2) | BNN is a Nadi (R.G. Rao English); results-level "father a wanderer" — formation T2. DB rule differs (Jupiter added) and is the T3 option. |
| guru-chandra yoga | A | [guru_chandra_yoga.md](guru_chandra_yoga.md) | NO SOURCE | SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).; BNN not found. Saravali 31.34-37 gives results of Jupiter+Moon conjunct in kendras but names no yoga (progress_A_pass1) — supports only the conjunction branch, results-level, T2. |
| chandratreya yoga | A | [chandratreya_yoga.md](chandratreya_yoga.md) | NO SOURCE | SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).; Atri searched, not found (audit_A). |
| gaja-kesari | A | [gaja_kesari.md](gaja_kesari.md) | DEFINED (T0/T4) | RESOLVED (T1, q17): occupant viewpoint, compound relation (P6); natural relation is ALT.; RESOLVED (T0): Surya Siddhanta 9.6-9 table (P5, q16).; RESOLVED: BPHS default (Arsha; red-team A-5 Confirmed); PD/JP Moon-only kendra rule is option.; RESOLVED: default FALSE (no verse); option retained as T3. |
| kemadruma yoga | A | [kemadruma_yoga.md](kemadruma_yoga.md) | DEFINED (T0/T1) | RESOLVED (q23; red-team A-10): form if no planet (excl. Sun, nodes) in 2nd/12th from Moon; cancellations C1-C4 default in WITH mode, JP set behind kemadruma_jp.; RECHECK: JP Vol II (Adh.7) is in the library (yoga_sources/jataka_parijata); tier T2 kept until the verse line is read.; OVERTURNED by red-team A-11: PD 6.5 sources the kendra cancellation; now default ON in WITH mode (T0; lagna-kendra clause T2 edition note).; RESOLVED (T1): documented; B2 is reachable only under the alternate formation readings.; Engine labels these cancellations "non-Arsha, default False"; BJ 13.3 and PD 6.5 state them in their own voice (q30 M4) — code should flip defaults and add WITH/WITHOUT. |
| hara yoga | A | [hara_yoga.md](hara_yoga.md) | DEFINED (T0) | RESOLVED (T1): any (plural collective).; Name collision: "hara yoga (specific)" (batch C) is a different, unsourced rule. |
| kalanidhi yoga | A | [kalanidhi_yoga.md](kalanidhi_yoga.md) | DEFINED (T0) | RESOLVED (red-team A-1): sign branch "kṣetre tayor vā" restored as OR (default "jp"); yuti/drishti branch retained.; Engine names: kalanidhi_sign_branch + kalanidhi_link "yuti_or_drishti" (same behaviour); engine options "strict", "ckn" have no cited verse — not added (mismatches #5). |
| kalpadruma yoga | A | [kalpadruma_yoga.md](kalpadruma_yoga.md) | DEFINED (T0) | RESOLVED (q22; red-team A-2): chain L1 → dispositor → its dispositor → navamsha dispositor; each in kendra/kona or exalted. Own sign is the ALT. |
| shakata yoga | A | [shakata_yoga.md](shakata_yoga.md) | DEFINED (T0/T2) | Only cancellation sourced (PD 6.14). DB generic boilerplate not used. |
| vasumati yoga | A | [vasumati_yoga.md](vasumati_yoga.md) | DEFINED (T0) | RESOLVED (T1): Moon counts by paksha (P3). |
| subhakartari yoga | A | [subhakartari_yoga.md](subhakartari_yoga.md) | DEFINED (T0) | — |
| rajju | B | [rajju.md](rajju.md) | DEFINED (T0) | RESOLVED (T0): applied in WITH mode, off in WITHOUT mode — BJ 12.12 / Saravali 21.7; owner rule [t1u] "apply cancellations wherever applicable".; RESOLVED (T0, red-team B-4): Sankhya yields to every previously stated yoga ("vihāyānyān udīritān", BPHS 35.17), Ashraya included. |
| musala | B | [musala.md](musala.md) | DEFINED (T0) | RESOLVED (T0): applied in WITH mode, off in WITHOUT mode — BJ 12.12 / Saravali 21.7; owner rule [t1u] "apply cancellations wherever applicable".; RESOLVED (T0, red-team B-4): Sankhya yields to every previously stated yoga ("vihāyānyān udīritān", BPHS 35.17), Ashraya included. |
| nala | B | [nala.md](nala.md) | DEFINED (T0) | RESOLVED (T0): applied in WITH mode, off in WITHOUT mode — BJ 12.12 / Saravali 21.7; owner rule [t1u] "apply cancellations wherever applicable".; RESOLVED (T0, red-team B-4): Sankhya yields to every previously stated yoga ("vihāyānyān udīritān", BPHS 35.17), Ashraya included. |
| maala | B | [maala.md](maala.md) | DEFINED (T0) | RESOLVED (T0, red-team B-1): three kendras (BPHS 35 "kendratraya"); BJ 12.2 "kendraiḥ" is the alternate.; RESOLVED (T2): exclusive default kept.; RESOLVED (T0/T1): paksha rule 0 ≤ e < 180 (P3). |
| sarpa | B | [sarpa.md](sarpa.md) | DEFINED (T0) | RESOLVED (T0, red-team B-1): three kendras (BPHS 35 "kendratraya"); BJ 12.2 "kendraiḥ" is the alternate.; RESOLVED (T2): exclusive default kept.; RESOLVED (T0/T1): paksha rule 0 ≤ e < 180 (P3). |
| gada | B | [gada.md](gada.md) | DEFINED (T0) | Yavana split: 7-10 variant = Vibhuka, engine _check_vibhuka in audit_B, rule in vibhuka_pravrajya_yoga.md (q29); others not separate DB names. |
| sakata | B | [sakata.md](sakata.md) | DEFINED (T0) | Distinct from Chandra Shakata (batch A). |
| vihaga | B | [vihaga.md](vihaga.md) | DEFINED (T0) | — |
| sringataka | B | [sringataka.md](sringataka.md) | DEFINED (T0) | — |
| hala | B | [hala.md](hala.md) | DEFINED (T0) | Hora Sara variant conflicts with every other text; recorded only. |
| kamala | B | [kamala.md](kamala.md) | DEFINED (T0) | RESOLVED (red-team B-2): default FALSE; option kamala_require_mixed. |
| kamala yoga (saunaka) | B | [kamala_yoga_saunaka.md](kamala_yoga_saunaka.md) | NO SOURCE | SOURCE GAP: Brihat Saunaka Hora not found on archive.org (yoga_sources/index.md "Not found"); routed to Kamala. |
| vapi | B | [vapi.md](vapi.md) | DEFINED (T0) | RESOLVED (red-team B-3): exclusive (Santhanam/BJ) default; literal subset reading as option. |
| yupa | B | [yupa.md](yupa.md) | DEFINED (T0) | — |
| sara | B | [sara.md](sara.md) | DEFINED (T0) | — |
| shakti | B | [shakti.md](shakti.md) | DEFINED (T0) | — |
| danda | B | [danda.md](danda.md) | DEFINED (T0) | — |
| nauka | B | [nauka.md](nauka.md) | DEFINED (T0) | — |
| koota | B | [koota.md](koota.md) | DEFINED (T0) | — |
| chatra | B | [chatra.md](chatra.md) | DEFINED (T0) | — |
| chapa | B | [chapa.md](chapa.md) | DEFINED (T0) | — |
| kuta yoga | B | [kuta_yoga.md](kuta_yoga.md) | ALIAS (T0) | — |
| ardhachandra | B | [ardhachandra.md](ardhachandra.md) | DEFINED (T0) | — |
| chakra | B | [chakra.md](chakra.md) | DEFINED (T0) | — |
| samudra | B | [samudra.md](samudra.md) | DEFINED (T0) | — |
| vajra | B | [vajra.md](vajra.md) | DEFINED (T0) | RESOLVED (T0): keep the literal reading (yoga never forms with Mercury/Venus elongation limits — BJ 12.6 itself doubts it); presence reading is an option. |
| vajra yoga (parashara) | B | [vajra_yoga_parashara.md](vajra_yoga_parashara.md) | ALIAS | RESOLVED (T0): keep the literal reading (yoga never forms with Mercury/Venus elongation limits — BJ 12.6 itself doubts it); presence reading is an option. |
| vajra yoga (saunaka) | B | [vajra_yoga_saunaka.md](vajra_yoga_saunaka.md) | NO SOURCE | RESOLVED (T0): keep the literal reading (yoga never forms with Mercury/Venus elongation limits — BJ 12.6 itself doubts it); presence reading is an option.; SOURCE GAP: Brihat Saunaka Hora not found on archive.org (yoga_sources/index.md "Not found"); routed to Kamala. |
| yava | B | [yava.md](yava.md) | DEFINED (T0) | RESOLVED (T0): keep the literal reading (yoga never forms with Mercury/Venus elongation limits — BJ 12.6 itself doubts it); presence reading is an option. |
| veena yoga | B | [veena_yoga.md](veena_yoga.md) | DEFINED (T0) | RESOLVED: Ashraya suppression applies in WITH mode (BJ 12.12; Saravali 21.7). |
| damini (dama) yoga — not in DB | B | [damini_dama_yoga_not_in_db.md](damini_dama_yoga_not_in_db.md) | DEFINED (T0) | IMPLEMENTATION NOTE: engine DB should add a Damini row; rule file complete.; RESOLVED: Ashraya suppression applies in WITH mode (BJ 12.12; Saravali 21.7). |
| pasha yoga | B | [pasha_yoga.md](pasha_yoga.md) | DEFINED (T0) | RESOLVED: Ashraya suppression applies in WITH mode (BJ 12.12; Saravali 21.7). |
| kedara yoga | B | [kedara_yoga.md](kedara_yoga.md) | DEFINED (T0) | RESOLVED: Ashraya suppression applies in WITH mode (BJ 12.12; Saravali 21.7). |
| shoola yoga (nabhasa) | B | [shoola_yoga_nabhasa.md](shoola_yoga_nabhasa.md) | DEFINED (T0) | RESOLVED: Ashraya suppression applies in WITH mode (BJ 12.12; Saravali 21.7). |
| yuga yoga | B | [yuga_yoga.md](yuga_yoga.md) | DEFINED (T0) | RESOLVED: Ashraya suppression applies in WITH mode (BJ 12.12; Saravali 21.7). |
| gola | B | [gola.md](gola.md) | DEFINED (T0) | RESOLVED: Ashraya suppression applies in WITH mode (BJ 12.12; Saravali 21.7). |
| subha yoga | B | [subha_yoga.md](subha_yoga.md) | DEFINED (T0/T4) | RESOLVED (T1): benefic-only occupancy required; a malefic also in Lagna → not Subha (option subha_allow_mixed). |
| shoola yoga (arishta) | B | [shoola_yoga_arishta.md](shoola_yoga_arishta.md) | NO SOURCE | SOURCE GAP: recheck found only Nabhasa Sula (PD 6.39-41, BPHS 35) in the library; no arishta "Shoola". Default NOT_EVALUABLE_NO_SOURCE; DB rule is a T3 option. |
| harsha yoga | C | [harsha_yoga.md](harsha_yoga.md) | DEFINED (T0/T2) | RESOLVED (red-team C-8): PD 6.57 default — dusthana lord in 6/8/12 OR the bhava joined/aspected by malefics as the extra clause; Raman "respectively" and UK mode kept as options.; RESOLVED (T1): texts silent → no exclusion. |
| sarala yoga | C | [sarala_yoga.md](sarala_yoga.md) | DEFINED (T0/T2) | RESOLVED (red-team C-8): PD 6.57 default — dusthana lord in 6/8/12 OR the bhava joined/aspected by malefics as the extra clause; Raman "respectively" and UK mode kept as options.; RESOLVED (T1): texts silent → no exclusion. |
| vimala yoga | C | [vimala_yoga.md](vimala_yoga.md) | DEFINED (T0/T2) | RESOLVED (red-team C-8): PD 6.57 default — dusthana lord in 6/8/12 OR the bhava joined/aspected by malefics as the extra clause; Raman "respectively" and UK mode kept as options.; RESOLVED (T1): texts silent → no exclusion. |
| neechabhanga | C | [neechabhanga.md](neechabhanga.md) | DEFINED (T0) | JP 7.14 option: the second half ("tadbhAvape charagR^ihAMshasamanvite") is modelled loosely; refine if enabled.; RESOLVED: no bhanga verse; option nb_retro_counts (default FALSE). PD 4.5 calls retrograde planets strong but names no bhanga — T2.; Engine pd727_reference default "lagna" now differs from the rule default lagna_or_moon (q30 M8). |
| kendra/kona rajayoga | C | [kendra_kona_rajayoga.md](kendra_kona_rajayoga.md) | DEFINED (T0) | RESOLVED (T0/T1): BPHS 34.15 (Santhanam OCR l.24005-24012) — "evil house" = 6/8/12 by default (Santhanam note on Moola-trikona override added as option kk_mt_override); 3/11 is option.; L1 counts as both kendra and trikona lord; whether L1 alone pairs with itself — excluded (kl≠tl). |
| dharma-karmadhipati | C | [dharma_karmadhipati.md](dharma_karmadhipati.md) | DEFINED (T0) | — |
| brahma (trimurti) | C | [brahma_trimurti.md](brahma_trimurti.md) | DEFINED (T0) | "Hara (trimurti)" is in batch A as `hara yoga`. |
| hari (trimurti) | C | [hari_trimurti.md](hari_trimurti.md) | DEFINED (T0) | "Hara (trimurti)" is in batch A as `hara yoga`. |
| trimurti yoga | C | [trimurti_yoga.md](trimurti_yoga.md) | NO SOURCE (T3) | SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3). |
| brahma yoga (specific) | C | [brahma_yoga_specific.md](brahma_yoga_specific.md) | NO SOURCE (T2) | Self-reference when the planet is the lord (T1). |
| hari yoga (specific) | C | [hari_yoga_specific.md](hari_yoga_specific.md) | NO SOURCE (T3) | SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).; Rule text not reproduced in audit; cannot be evaluated even with allow TRUE. |
| hara yoga (specific) | C | [hara_yoga_specific.md](hara_yoga_specific.md) | NO SOURCE (T3) | SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).; Distinct from BPHS Hara (batch A). |
| shiva yoga | C | [shiva_yoga.md](shiva_yoga.md) | DEFINED (T2) | RECHECK (red-team C-7): Raman 1947 OCR has only the TOC entry for #63 — Unverified, T2. |
| indra yoga | C | [indra_yoga.md](indra_yoga.md) | DEFINED (T2) | — |
| gauri yoga | C | [gauri_yoga.md](gauri_yoga.md) | DEFINED (T2) | — |
| parijata yoga | C | [parijata_yoga.md](parijata_yoga.md) | DEFINED (T0) | — |
| parijata yoga (parashara) | C | [parijata_yoga_parashara.md](parijata_yoga_parashara.md) | DEFINED (T0) | Alias of Parijata; "Parashara" attribution unsupported. |
| jaimini rajayoga | C | [jaimini_rajayoga.md](jaimini_rajayoga.md) | DEFINED (T0) | RESOLVED (T1): "any" pair default (each JUS pair is an independent sutra); "all" option. |
| parama raja yoga (jaimini) | C | [parama_raja_yoga_jaimini.md](parama_raja_yoga_jaimini.md) | ALIAS | RESOLVED: no "Parama Raja" verse in the library (grep 2026-10-23); stays an alias of Jaimini rajayoga. |
| jaimini rajayoga (ak-pk) | C | [jaimini_rajayoga_ak_pk.md](jaimini_rajayoga_ak_pk.md) | DEFINED (T0) | RESOLVED (T0): 7 karakas default (BPHS 32.1 own wording); 8 and 7_rahu_on_tie options. q18 verification: BPHS 32.13-16 gives the 7-karaka variant (Mother karaka = Putra karaka); no conflict. |
| jaimini rajayoga (ak-amk) | C | [jaimini_rajayoga_ak_amk.md](jaimini_rajayoga_ak_amk.md) | NO SOURCE (T3) | SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3). |
| jaimini rajayoga (ak-dk) | C | [jaimini_rajayoga_ak_dk.md](jaimini_rajayoga_ak_dk.md) | NO SOURCE (T3) | SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3). |
| jaimini rajayoga (amk-pk) | C | [jaimini_rajayoga_amk_pk.md](jaimini_rajayoga_amk_pk.md) | NO SOURCE (T3) | SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3). |
| senadhipa yoga | C | [senadhipa_yoga.md](senadhipa_yoga.md) | DEFINED (T0) | RESOLVED (T1): natural malefics per P3 (paksha Moon). |
| ardhargala | C | [ardhargala.md](ardhargala.md) | NO SOURCE (T3/T2) | Tier T2 throughout (modern author interpreting JUS 1.1.5-9 and 1.3.22-23); no Arsha verse names the argala yoga family.; Rangacharya chart 4 treats a planet occupying the Lagna as aspecting it; P4.2 says occupation is not aspect — option yogada_occupation_counts (default FALSE, T4 → textually closest JUS: FALSE).; Family threshold (dual/fixed/movable, count) is engine-only — NO SOURCE; evaluated only with allow_unsourced_rules. |
| tripadargala | C | [tripadargala.md](tripadargala.md) | NO SOURCE (T3/T2) | Tier T2 throughout (modern author interpreting JUS 1.1.5-9 and 1.3.22-23); no Arsha verse names the argala yoga family.; Rangacharya chart 4 treats a planet occupying the Lagna as aspecting it; P4.2 says occupation is not aspect — option yogada_occupation_counts (default FALSE, T4 → textually closest JUS: FALSE).; Family threshold (dual/fixed/movable, count) is engine-only — NO SOURCE; evaluated only with allow_unsourced_rules. |
| poornargala | C | [poornargala.md](poornargala.md) | NO SOURCE (T3/T2) | Tier T2 throughout (modern author interpreting JUS 1.1.5-9 and 1.3.22-23); no Arsha verse names the argala yoga family.; Rangacharya chart 4 treats a planet occupying the Lagna as aspecting it; P4.2 says occupation is not aspect — option yogada_occupation_counts (default FALSE, T4 → textually closest JUS: FALSE).; Family threshold (dual/fixed/movable, count) is engine-only — NO SOURCE; evaluated only with allow_unsourced_rules. |
| padargala | C | [padargala.md](padargala.md) | DEFINED (T2) | Tier T2 throughout (modern author interpreting JUS 1.1.5-9 and 1.3.22-23); no Arsha verse names the argala yoga family.; Rangacharya chart 4 treats a planet occupying the Lagna as aspecting it; P4.2 says occupation is not aspect — option yogada_occupation_counts (default FALSE, T4 → textually closest JUS: FALSE). |
| subhargala | C | [subhargala.md](subhargala.md) | DEFINED (T2) | Tier T2 throughout (modern author interpreting JUS 1.1.5-9 and 1.3.22-23); no Arsha verse names the argala yoga family.; Rangacharya chart 4 treats a planet occupying the Lagna as aspecting it; P4.2 says occupation is not aspect — option yogada_occupation_counts (default FALSE, T4 → textually closest JUS: FALSE). |
| venus-node raja yoga | C | [venus_node_raja_yoga.md](venus_node_raja_yoga.md) | NO SOURCE (T3) | SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).; SOURCE GAP: both variants unsourced; default "code" kept behind allow_unsourced_rules. |
| sthira-rashi raja yoga | C | [sthira_rashi_raja_yoga.md](sthira_rashi_raja_yoga.md) | NO SOURCE (T3) | SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3). |
| karmadhipati yoga | C | [karmadhipati_yoga.md](karmadhipati_yoga.md) | NO SOURCE (T3) | SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3). |
| subhapada yoga | C | [subhapada_yoga.md](subhapada_yoga.md) | NO SOURCE (T3) | SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3). |
| shakra yoga | C | [shakra_yoga.md](shakra_yoga.md) | NO SOURCE (T3) | SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).; SOURCE GAP: engine rule text not in audits; even allow TRUE cannot evaluate. |
| vishwa yoga | C | [vishwa_yoga.md](vishwa_yoga.md) | NO SOURCE (T3) | SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).; SOURCE GAP: engine rule text not in audits; even allow TRUE cannot evaluate. |
| kala yoga | C | [kala_yoga.md](kala_yoga.md) | NO SOURCE (T3) | SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).; SOURCE GAP: engine rule text not in audits; even allow TRUE cannot evaluate. |
| narayana yoga | C | [narayana_yoga.md](narayana_yoga.md) | NO SOURCE (T3) | SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).; SOURCE GAP: engine rule text not in audits; even allow TRUE cannot evaluate. |
| Amsavatara Yoga | D | [amsavatara_yoga.md](amsavatara_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Bheri Yoga | D | [bheri_yoga.md](bheri_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Chamara | D | [chamara.md](chamara.md) | DEFINED (T0) | none beyond the tiers shown. |
| Devendra Yoga | D | [devendra_yoga.md](devendra_yoga.md) | NO SOURCE (T3) | SOURCE GAP: BPHS 36 (Sanskrit) has no Devendra; Saravali 1907 OCR, JP 7, HS 19 searched (audit_D). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Harihara Brahma Yoga | D | [harihara_brahma_yoga.md](harihara_brahma_yoga.md) | DEFINED (T0) | Engine: "any" only, no "all" option; raman and jataka_parijata share one branch (mismatches #16). |
| Kahala Yoga | D | [kahala_yoga.md](kahala_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Khadga | D | [khadga.md](khadga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Kurma Yoga | D | [kurma_yoga.md](kurma_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Kusuma Yoga | D | [kusuma_yoga.md](kusuma_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Lakshmi Yoga | D | [lakshmi_yoga.md](lakshmi_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Mahabhagya | D | [mahabhagya.md](mahabhagya.md) | DEFINED (T0) | none beyond the tiers shown. |
| Makuta Yoga | D | [makuta_yoga.md](makuta_yoga.md) | NO SOURCE (T3) | SOURCE GAP: not in BPHS 36, JP 7, Saravali, HS (audit_D; D-21). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Matsya Yoga | D | [matsya_yoga.md](matsya_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Mridanga | D | [mridanga.md](mridanga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Parvata Yoga | D | [parvata_yoga.md](parvata_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Sarada Yoga | D | [sarada_yoga.md](sarada_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Shankha Yoga | D | [shankha_yoga.md](shankha_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Srikantha Yoga | D | [srikantha_yoga.md](srikantha_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Virinchi Yoga | D | [virinchi_yoga.md](virinchi_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Srinatha Yoga | D | [srinatha_yoga.md](srinatha_yoga.md) | DEFINED (T0) | Engine has two def _check_srinatha; Python keeps the last (mismatches #23). |
| Vishnu | D | [vishnu.md](vishnu.md) | DEFINED (T2) | none beyond the tiers shown. |
| Sreemanta Yoga | D | [sreemanta_yoga.md](sreemanta_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Paramparagat Vivah Yoga | D | [paramparagat_vivah_yoga.md](paramparagat_vivah_yoga.md) | NO SOURCE (T3) | SOURCE GAP: Bhrigu Samhita library dir: no named yoga (D-22). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Dhenu Yoga | D | [dhenu_yoga.md](dhenu_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Saurya Yoga | D | [saurya_yoga.md](saurya_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Jaladhi Yoga | D | [jaladhi_yoga.md](jaladhi_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Astra Yoga | D | [astra_yoga.md](astra_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Kama Yoga | D | [kama_yoga.md](kama_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Asura Yoga | D | [asura_yoga.md](asura_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Khyati Yoga | D | [khyati_yoga.md](khyati_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Bhagya Yoga | D | [bhagya_yoga.md](bhagya_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Rashmi Yoga | D | [rashmi_yoga.md](rashmi_yoga.md) | NO SOURCE (T3) | SOURCE GAP: "rashmi" hits are rays/rashmi-bala only; Saravali 1907 OCR 0 hits. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Satkalatra Yoga | D | [satkalatra_yoga.md](satkalatra_yoga.md) | NO SOURCE (T3) | SOURCE GAP: Bhrigu Samhita dir: not named. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Subharya Yoga | D | [subharya_yoga.md](subharya_yoga.md) | NO SOURCE (T3) | SOURCE GAP: 0 hits in all texts incl. Saravali 1907. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Bhu Dhana Yoga | D | [bhu_dhana_yoga.md](bhu_dhana_yoga.md) | NO SOURCE (T3) | SOURCE GAP: BNN read: Venus-Rahu only as occult/elopement (L1509, L4973). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Brahmanda Buddhi Yoga | D | [brahmanda_buddhi_yoga.md](brahmanda_buddhi_yoga.md) | NO SOURCE (T3) | SOURCE GAP: BNN not named. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Brihat Dhana Yoga | D | [brihat_dhana_yoga.md](brihat_dhana_yoga.md) | NO SOURCE (T3) | SOURCE GAP: not found in any library text. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Dattatreya Yoga | D | [dattatreya_yoga.md](dattatreya_yoga.md) | NO SOURCE (T3) | SOURCE GAP: BNN not named. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Guru Gangadhara Yoga | D | [guru_gangadhara_yoga.md](guru_gangadhara_yoga.md) | NO SOURCE (T3) | SOURCE GAP: DB only (D-21); engine dispatched to Hara. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Sanjeevani Yoga | D | [sanjeevani_yoga.md](sanjeevani_yoga.md) | NO SOURCE (T3) | SOURCE GAP: DB only (D-22). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Sharada Yoga | D | [sharada_yoga.md](sharada_yoga.md) | NO SOURCE (T3) | SOURCE GAP: Suka Nadi not found; distinct from Sarada (BPHS 36.19). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Sivaraja Yoga | D | [sivaraja_yoga.md](sivaraja_yoga.md) | NO SOURCE (T3) | SOURCE GAP: BNN not named; engine defines method twice. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Tejo Agni Yoga | D | [tejo_agni_yoga.md](tejo_agni_yoga.md) | NO SOURCE (T3) | SOURCE GAP: DB only. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Ashta Lakshmi Yoga | D | [ashta_lakshmi_yoga.md](ashta_lakshmi_yoga.md) | NO SOURCE (T3) | SOURCE GAP: DB only (D-21). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Lakshmi-Narayana Yoga | D | [lakshmi_narayana_yoga.md](lakshmi_narayana_yoga.md) | NO SOURCE (T3) | SOURCE GAP: DB only (D-21). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Vidya Yoga | D | [vidya_yoga.md](vidya_yoga.md) | NO SOURCE (T3) | SOURCE GAP: DB only (D-21). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Parijata Yoga (Lomasa) | D | [parijata_yoga_lomasa.md](parijata_yoga_lomasa.md) | DEFINED (T0) | none beyond the tiers shown. |
| Gopura Yoga | D | [gopura_yoga.md](gopura_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Simhasana Yoga | D | [simhasana_yoga.md](simhasana_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Paravata Yoga | D | [paravata_yoga.md](paravata_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Devaloka Yoga | D | [devaloka_yoga.md](devaloka_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Brahmaloka Yoga | D | [brahmaloka_yoga.md](brahmaloka_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Shakravahana Yoga | D | [shakravahana_yoga.md](shakravahana_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Shridhama Yoga | D | [shridhama_yoga.md](shridhama_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Amitayu Yoga | E | [amitayu_yoga.md](amitayu_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Bhadra Dosha | E | [bhadra_dosha.md](bhadra_dosha.md) | DEFINED (T0) | none beyond the tiers shown. |
| Daridra Yoga | E | [daridra_yoga.md](daridra_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Goluka Pravrajya Yoga | E | [goluka_pravrajya_yoga.md](goluka_pravrajya_yoga.md) | DEFINED (T0/T3) | Name ↔ planet mapping is not textual (E-3); the order name (BPHS 79.2-3) is reported instead. |
| Hamsa Pravrajya Yoga | E | [hamsa_pravrajya_yoga.md](hamsa_pravrajya_yoga.md) | DEFINED (T0/T3) | Name ↔ planet mapping is not textual (E-3); the order name (BPHS 79.2-3) is reported instead. |
| Shakti Pravrajya Yoga | E | [shakti_pravrajya_yoga.md](shakti_pravrajya_yoga.md) | DEFINED (T0/T3) | Name ↔ planet mapping is not textual (E-3); the order name (BPHS 79.2-3) is reported instead. |
| Gulika Dosha | E | [gulika_dosha.md](gulika_dosha.md) | DEFINED (T0) | none beyond the tiers shown. |
| Muni Ayu Yoga | E | [muni_ayu_yoga.md](muni_ayu_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Nihsva Yoga | E | [nihsva_yoga.md](nihsva_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Mriti Yoga | E | [mriti_yoga.md](mriti_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Kuhu Yoga | E | [kuhu_yoga.md](kuhu_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Pamara Yoga | E | [pamara_yoga.md](pamara_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Duskrti Yoga | E | [duskrti_yoga.md](duskrti_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Nirbhagya Yoga | E | [nirbhagya_yoga.md](nirbhagya_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Dur Yoga | E | [dur_yoga.md](dur_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Daridra Yoga (Phaladeepika) | E | [daridra_yoga_phaladeepika.md](daridra_yoga_phaladeepika.md) | DEFINED (T0) | none beyond the tiers shown. |
| Jaimini Ayu Yoga | E | [jaimini_ayu_yoga.md](jaimini_ayu_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Jaimini Daridra Yoga | E | [jaimini_daridra_yoga.md](jaimini_daridra_yoga.md) | DEFINED (T0/T3) | none beyond the tiers shown. |
| Jaimini Kemadruma Yoga | E | [jaimini_kemadruma_yoga.md](jaimini_kemadruma_yoga.md) | NO SOURCE (T3) | SOURCE GAP: BPHS 29/30/37 and JUS 1.3 searched; DB sutra not found. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Maheshwara Yoga | E | [maheshwara_yoga.md](maheshwara_yoga.md) | NO SOURCE (T3) | SOURCE GAP: Raman Studies in Jaimini §38 (secondary) defines a significator, no formation; BPHS 44-48 no महेश्वर. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.; q27: Maheshwara is a significator; "formed" has no source.; Engine returns False always; no allow_unsourced option (mismatches #21). |
| Parajata Yoga | E | [parajata_yoga.md](parajata_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Shrapit Yoga | E | [shrapit_yoga.md](shrapit_yoga.md) | NO SOURCE (T3) | SOURCE GAP: ~30 library texts searched (audit_E pass 4): not found; modern. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Homeless Yoga | E | [homeless_yoga.md](homeless_yoga.md) | NO SOURCE (T3) | SOURCE GAP: Suka Nadi not found. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Arishta Bhanga (Kendra-Shubha) | E | [arishta_bhanga_kendra_shubha.md](arishta_bhanga_kendra_shubha.md) | DEFINED (T0) | none beyond the tiers shown. |
| Shashta-Varsha Mrityu Yoga | E | [shashta_varsha_mrityu_yoga.md](shashta_varsha_mrityu_yoga.md) | DEFINED (T0) | Owner decision resolved: default changed to garga_1_7 because Saravali 10.8 read literally can never fire (T0 fact); DB rule matches GH 1.7.; Engine default still saravali_10_8; code must change to garga_1_7 (q30 M10).; Saravali renaming 10.8 → 10.9 pending a Santhanam numbering check. |
| Vimsati-Dina Mrityu Yoga | E | [vimsati_dina_mrityu_yoga.md](vimsati_dina_mrityu_yoga.md) | DEFINED (T0) | SOURCE NOTE: Garga Hora read from an OCR scan of the Pathak edition; not verified against a typed text.; Engine fixed (q29, audit_A/B/G _check_vimsati_dina_mrityu): default 6/8, 0.0° handled as present, options above.; Engine docstring cites "BPHS" — wrong; BPHS has no 20-day rule (q30 M11). |
| Kaal Sarp Yoga | E | [kaal_sarp_yoga.md](kaal_sarp_yoga.md) | NO SOURCE (T3) | SOURCE GAP: not in ~30 classical library texts. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Bahistree Yoga | E | [bahistree_yoga.md](bahistree_yoga.md) | NO SOURCE (T3) | SOURCE GAP: Lomasa Samhita not found. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Vibhuka Pravrajya Yoga | E | [vibhuka_pravrajya_yoga.md](vibhuka_pravrajya_yoga.md) | DEFINED (T1) | Bhattotpala Vivriti Sanskrit for the Yavana names not in the library (q29).; Engine (q29): Pravrajya dispatch and _check_vibhuka_pravrajya removed from audit_E and the DB entry dropped; audit_B adds _check_vibhuka (Gada 7-10, dispatch "vibhuka"/"vibhuka yoga") and replaces the DB entry with Nabhasa "Vibhuka". vibhuka_planet retired. |
| Ikkabala Yoga | F | [ikkabala_yoga.md](ikkabala_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Induvara Yoga | F | [induvara_yoga.md](induvara_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Ithasala Yoga | F | [ithasala_yoga.md](ithasala_yoga.md) | DEFINED (T0/T1) | none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT. |
| Isharafa Yoga | F | [isharafa_yoga.md](isharafa_yoga.md) | DEFINED (T0/T1) | none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT. |
| Nakta Yoga | F | [nakta_yoga.md](nakta_yoga.md) | DEFINED (T0/T1) | none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT. |
| Yamaya Yoga | F | [yamaya_yoga.md](yamaya_yoga.md) | DEFINED (T0/T1) | none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT. |
| Manau Yoga | F | [manau_yoga.md](manau_yoga.md) | DEFINED (T0/T1) | none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT. |
| Kamboola Yoga | F | [kamboola_yoga.md](kamboola_yoga.md) | DEFINED (T0/T1) | none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT. |
| Gairi-Kamboola Yoga | F | [gairi_kamboola_yoga.md](gairi_kamboola_yoga.md) | DEFINED (T0/T1) | none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT. |
| Khallasara Yoga | F | [khallasara_yoga.md](khallasara_yoga.md) | DEFINED (T0/T1) | none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT. |
| Rudda Yoga | F | [rudda_yoga.md](rudda_yoga.md) | DEFINED (T0/T1) | none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT. |
| Duphali-Kuttha Yoga | F | [duphali_kuttha_yoga.md](duphali_kuttha_yoga.md) | DEFINED (T0/T1) | none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT. |
| Dutthottha-Davira Yoga | F | [dutthottha_davira_yoga.md](dutthottha_davira_yoga.md) | DEFINED (T0/T1) | none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT. |
| Tambira Yoga | F | [tambira_yoga.md](tambira_yoga.md) | DEFINED (T0/T1) | none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT. |
| Kuttha Yoga | F | [kuttha_yoga.md](kuttha_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Durpaha Yoga | F | [durpaha_yoga.md](durpaha_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Mangal Dosha | F | [mangal_dosha.md](mangal_dosha.md) | DEFINED (T0/T1) | doshas/engine.py uses {1,2,4,7,8,12} (union, no source) — default here is Scheme A.; Engine union [1,2,4,7,8,12] from Lagna OR Moon and always-on exception list have no source (mismatches #18). |
| Pitra Dosha | F | [pitra_dosha.md](pitra_dosha.md) | DEFINED (T0) | JP chapter: q30 guessed "8.34"; the e-text puts v.34 in ch.13 (pañcama-ṣaṣṭha bhāva), so the key is jp_13_34. Sastri numbering not checked.; BPHS chapter number unconfirmed.; Engine always evaluates the DB rule (q30 M13). |
| Kaalsarp (doshas module) | F | [kaalsarp_doshas_module.md](kaalsarp_doshas_module.md) | ALIAS | none |
| Sarvartha-Siddhi Yoga | F | [sarvartha_siddhi_yoga.md](sarvartha_siddhi_yoga.md) | DEFINED (T0) | Owner decision resolved: verse table default (q10); applies to panchang-core, nirnay and astrology together — change not made in those repos. |
| Karakamsa-Guru Krishi Yoga | G | [karakamsa_guru_krishi_yoga.md](karakamsa_guru_krishi_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Upapada Yoga | G | [upapada_yoga.md](upapada_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Vahan Yoga (Jaimini) | G | [vahan_yoga_jaimini.md](vahan_yoga_jaimini.md) | DEFINED (T0) | Vehicle (yana) sutra belongs to Arudha pada (JS 1.3), number UNVERIFIED; not built. |
| Dharma-Karma Yoga (Saptarishi) | G | [dharma_karma_yoga_saptarishi.md](dharma_karma_yoga_saptarishi.md) | NO SOURCE (T3) | SOURCE GAP: Saptarishi Nadi located (MGOS) but not read. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Dharma-Karmadhipati Yoga (Bhrigu) | G | [dharma_karmadhipati_yoga_bhrigu.md](dharma_karmadhipati_yoga_bhrigu.md) | NO SOURCE (T3) | SOURCE GAP: R.G. Rao BNN full-text grep: no named yoga. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Kantaka Yoga (Nadi) | G | [kantaka_yoga_nadi.md](kantaka_yoga_nadi.md) | NO SOURCE (T3) | SOURCE GAP: BNN worked charts only; Chandra Kala Nadi Mars-Ketu section unread. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Saraswati Yoga (Nadi) | G | [saraswati_yoga_nadi.md](saraswati_yoga_nadi.md) | DEFINED (T0) | none beyond the tiers shown. |
| Suki Nadi Yoga | G | [suki_nadi_yoga.md](suki_nadi_yoga.md) | NO SOURCE (T3) | SOURCE GAP: Suka Nadi not found. Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Arishta Yoga (Garga - Mars/Jupiter Exchange) | G | [arishta_yoga_garga_mars_jupiter_exchange.md](arishta_yoga_garga_mars_jupiter_exchange.md) | DEFINED (T0) | none beyond the tiers shown. |
| Arishta Yoga (Garga - Rahu/Moon) | G | [arishta_yoga_garga_rahu_moon.md](arishta_yoga_garga_rahu_moon.md) | DEFINED (T0) | none beyond the tiers shown. |
| Chatra Yoga (Garga) | G | [chatra_yoga_garga.md](chatra_yoga_garga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Dhana Yoga (Garga - Saturn/Mars/Moon/Sun) | G | [dhana_yoga_garga_saturn_mars_moon_sun.md](dhana_yoga_garga_saturn_mars_moon_sun.md) | DEFINED (T0) | none beyond the tiers shown. |
| Garga Mula Raja Yoga | G | [garga_mula_raja_yoga.md](garga_mula_raja_yoga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Rajayoga (Garga - Jupiter Lagna, Venus 12th) | G | [rajayoga_garga_jupiter_lagna_venus_12th.md](rajayoga_garga_jupiter_lagna_venus_12th.md) | DEFINED (T0) | none beyond the tiers shown. |
| Rajayoga (Garga - Jupiter in 8th, Venus in 3rd) | G | [rajayoga_garga_jupiter_in_8th_venus_in_3rd.md](rajayoga_garga_jupiter_in_8th_venus_in_3rd.md) | DEFINED (T0) | none beyond the tiers shown. |
| Rajayoga (Garga - Libra Lagna Specific) | G | [rajayoga_garga_libra_lagna_specific.md](rajayoga_garga_libra_lagna_specific.md) | DEFINED (T0) | none beyond the tiers shown. |
| Rajayoga (Garga - Moon & Mercury in Gemini 9th) | G | [rajayoga_garga_moon_mercury_in_gemini_9th.md](rajayoga_garga_moon_mercury_in_gemini_9th.md) | DEFINED (T0) | none beyond the tiers shown. |
| Rajayoga (Garga - Moon/Saturn 2nd, Jupiter Aries) | G | [rajayoga_garga_moon_saturn_2nd_jupiter_aries.md](rajayoga_garga_moon_saturn_2nd_jupiter_aries.md) | DEFINED (T0) | none beyond the tiers shown. |
| Rajayoga (Garga - Saturn 6th Libra) | G | [rajayoga_garga_saturn_6th_libra.md](rajayoga_garga_saturn_6th_libra.md) | DEFINED (T0) | none beyond the tiers shown. |
| Rajayoga (Garga - Sun in 9th Leo) | G | [rajayoga_garga_sun_in_9th_leo.md](rajayoga_garga_sun_in_9th_leo.md) | DEFINED (T0) | none beyond the tiers shown. |
| Rajayoga (Garga - Venus/Jupiter/Moon Pisces) | G | [rajayoga_garga_venus_jupiter_moon_pisces.md](rajayoga_garga_venus_jupiter_moon_pisces.md) | DEFINED (T0) | none beyond the tiers shown. |
| Shubha Yoga (Garga - Jiva Lagna) | G | [shubha_yoga_garga_jiva_lagna.md](shubha_yoga_garga_jiva_lagna.md) | DEFINED (T0) | none beyond the tiers shown. |
| Surya-Vyaya Daridra Yoga (Garga) | G | [surya_vyaya_daridra_yoga_garga.md](surya_vyaya_daridra_yoga_garga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Vishesha Raja Yoga (Garga) | G | [vishesha_raja_yoga_garga.md](vishesha_raja_yoga_garga.md) | DEFINED (T0) | none beyond the tiers shown. |
| Deva Mani Yoga | G | [deva_mani_yoga.md](deva_mani_yoga.md) | NO SOURCE (T3) | No natal verse; engine still fires it — code should stop (q30 M12). |
| Jayamangala Yoga | G | [jayamangala_yoga.md](jayamangala_yoga.md) | NO SOURCE (T3) | No natal verse; engine still fires it — code should stop (q30 M12). |
| Pushkala Yoga (Bharadvaja) | G | [pushkala_yoga_bharadvaja.md](pushkala_yoga_bharadvaja.md) | DEFINED (T0) | none beyond the tiers shown. |
| Brihaspati Raja Yoga | G | [brihaspati_raja_yoga.md](brihaspati_raja_yoga.md) | NO SOURCE (T3) | SOURCE GAP: no classical source found (audit_G #28). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option. |
| Dhana-Karma Yoga | G | [dhana_karma_yoga.md](dhana_karma_yoga.md) | NO SOURCE (T3) | SOURCE GAP: Kashyapa Hora/Samhita not found (web, archive.org). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.; Engine dhana-karma accepts opposition, others conjunction only; uniform kashyapa_opposition option (default FALSE). |
| Dharma-Karma Yoga (Kashyapa) | G | [dharma_karma_yoga_kashyapa.md](dharma_karma_yoga_kashyapa.md) | NO SOURCE (T3) | SOURCE GAP: Kashyapa Hora/Samhita not found (web, archive.org). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.; Engine dhana-karma accepts opposition, others conjunction only; uniform kashyapa_opposition option (default FALSE). |
| Jivatma Yoga | G | [jivatma_yoga.md](jivatma_yoga.md) | NO SOURCE (T3) | SOURCE GAP: Kashyapa Hora/Samhita not found (web, archive.org). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.; Engine dhana-karma accepts opposition, others conjunction only; uniform kashyapa_opposition option (default FALSE). |
| Karma-Klesha Yoga | G | [karma_klesha_yoga.md](karma_klesha_yoga.md) | NO SOURCE (T3) | SOURCE GAP: Kashyapa Hora/Samhita not found (web, archive.org). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.; Engine dhana-karma accepts opposition, others conjunction only; uniform kashyapa_opposition option (default FALSE). |
| Pitra-Dosha Yoga (Kashyapa) | G | [pitra_dosha_yoga_kashyapa.md](pitra_dosha_yoga_kashyapa.md) | NO SOURCE (T3) | SOURCE GAP: Kashyapa Hora/Samhita not found (web, archive.org). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.; Engine dhana-karma accepts opposition, others conjunction only; uniform kashyapa_opposition option (default FALSE). |
| Pitra-Matra Yoga | G | [pitra_matra_yoga.md](pitra_matra_yoga.md) | NO SOURCE (T3) | SOURCE GAP: Kashyapa Hora/Samhita not found (web, archive.org). Default NOT_EVALUABLE_NO_SOURCE; DB rule is the T3 option.; Engine dhana-karma accepts opposition, others conjunction only; uniform kashyapa_opposition option (default FALSE). |

## Reconcile changes (mismatches.md, q12b, q18, q20, q29)

| Yoga | Batch | Change |
|---|---|---|
| neechabhanga | C | status NO SOURCE → DEFINED (T0) from PD 7.26-30; R2 (PD 7.27) both lords in kendra from Lagna by default (no "mutual" in e-text), mutual/lagna_or_moon options; PD 7.30 and JP 7.14 options added (mismatches #12-13, q20) |
| Vibhuka Pravrajya Yoga | E | Vibhuka re-defined as Gada sub-variant (7th+10th) per BJ 12.6 notes; vibhuka_planet Saturn/Venus option retired (q29, mismatches #15) |
| gada | B | Yavana name evidence upgraded to BJ 12.6 notes (q29) |
| Vimsati-Dina Mrityu Yoga | E | NO SOURCE → DEFINED (T0) from Garga Hora 1.6-7 (Pathak Sanskrit); Moon houses default 6/8, English 6/9 option; 0° test added (q29, mismatches #19) |
| Ithasala Yoga | F | orb rule tier T2 → T1 interpretation (q12b); citations HR 3.4 added (mismatches #10) |
| Isharafa Yoga | F | orb rule tier T2 → T1 interpretation (q12b); citations HR 3.4 added (mismatches #10) |
| Nakta Yoga | F | orb rule tier T2 → T1 interpretation (q12b); citations HR 3.4 added (mismatches #10) |
| Yamaya Yoga | F | orb rule tier T2 → T1 interpretation (q12b); citations HR 3.4 added (mismatches #10) |
| Manau Yoga | F | orb rule tier T2 → T1 interpretation (q12b); citations HR 3.4 added (mismatches #10) |
| Kamboola Yoga | F | orb rule tier T2 → T1 interpretation (q12b); citations HR 3.4 added (mismatches #10) |
| Gairi-Kamboola Yoga | F | orb rule tier T2 → T1 interpretation (q12b); citations HR 3.4 added (mismatches #10) |
| Khallasara Yoga | F | orb rule tier T2 → T1 interpretation (q12b); citations HR 3.4 added (mismatches #10) |
| Rudda Yoga | F | orb rule tier T2 → T1 interpretation (q12b); citations HR 3.4 added (mismatches #10) |
| Duphali-Kuttha Yoga | F | orb rule tier T2 → T1 interpretation (q12b); citations HR 3.4 added (mismatches #10) |
| Dutthottha-Davira Yoga | F | orb rule tier T2 → T1 interpretation (q12b); citations HR 3.4 added (mismatches #10) |
| Tambira Yoga | F | orb rule tier T2 → T1 interpretation (q12b); citations HR 3.4 added (mismatches #10) |
| amala | A | BPHS 3.11 Moon evidence + amala_include_nodes option; engine divergences noted (#1-3) |
| kalanidhi yoga | A | JP 7.158 added; engine option-name divergence noted (#5) |
| kemadruma yoga | A | engine-only bhanga options added as labelled T4 options (citations unverified); PD 6.5 tier note (#6-7) |
| Harihara Brahma Yoga | D | BPHS 36.35-36 citation added; engine notes (#16) |
| Shashta-Varsha Mrityu Yoga | E | engine default divergence noted (#17) |
| Mangal Dosha | F | Scheme A 1,4,7,8,12 default confirmed; engine union noted (#18) |
| Deva Mani Yoga | G | Engine still dispatches it; .get(l11,0) bug (mismatches #20). |
| Jayamangala Yoga | G | Engine still dispatches it (mismatches #20). |
| Maheshwara Yoga | E | Engine returns False always; no allow_unsourced option (mismatches #21). |
| Pitra Dosha | F | doshas/engine.py always evaluates it (mismatches #22). |
| Srinatha Yoga | D | engine duplicate-def noted (#23) |
| kemadruma yoga | A | cancellations ON in WITH mode re-tiered T0 (BJ 13.3, PD 6.5 own voice, JP 7.80 typed); "some" note removed; kema_navamsa_kendra FALSE added; engine-only options T4 → T1 (q30 M4-M5) |
| amala | A | Moon by paksha default (amala_moon_as_benefic FALSE); amala_occupants default grahas_plus_nodes (BPHS 36.5 + 3.11), seven_grahas alt; reference/combiner options re-cited to JP 7.119 (q30 M1-M3) |
| neechabhanga | C | pd727_reference default lagna → lagna_or_moon (Interp., q30 M8); PD 7.30 uses the same reference; JP 7.14 = e-text 7.24 noted; nb_retro_counts T3; test T2b added |
| Ithasala Yoga | F | orb tier labelled Interp.; slower_own (TBh 4.13) alt and TYS evidence added (q30 M6) |
| Isharafa Yoga | F | orb tier labelled Interp.; slower_own (TBh 4.13) alt and TYS evidence added (q30 M6) |
| Nakta Yoga | F | orb tier labelled Interp.; slower_own (TBh 4.13) alt and TYS evidence added (q30 M6) |
| Yamaya Yoga | F | orb tier labelled Interp.; slower_own (TBh 4.13) alt and TYS evidence added (q30 M6) |
| Manau Yoga | F | orb tier labelled Interp.; slower_own (TBh 4.13) alt and TYS evidence added (q30 M6) |
| Kamboola Yoga | F | orb tier labelled Interp.; slower_own (TBh 4.13) alt and TYS evidence added (q30 M6) |
| Gairi-Kamboola Yoga | F | orb tier labelled Interp.; slower_own (TBh 4.13) alt and TYS evidence added (q30 M6) |
| Khallasara Yoga | F | orb tier labelled Interp.; slower_own (TBh 4.13) alt and TYS evidence added (q30 M6) |
| Rudda Yoga | F | orb tier labelled Interp.; slower_own (TBh 4.13) alt and TYS evidence added (q30 M6) |
| Duphali-Kuttha Yoga | F | orb tier labelled Interp.; slower_own (TBh 4.13) alt and TYS evidence added (q30 M6) |
| Dutthottha-Davira Yoga | F | orb tier labelled Interp.; slower_own (TBh 4.13) alt and TYS evidence added (q30 M6) |
| Tambira Yoga | F | orb tier labelled Interp.; slower_own (TBh 4.13) alt and TYS evidence added (q30 M6) |
| Vibhuka Pravrajya Yoga | E | BPHS 79.2-3 negative evidence and vibhuka_db_alias option added (q30 M9) |
| Shashta-Varsha Mrityu Yoga | E | default garga_1_7 with houses [2,6,8] (Sanskrit), [6,8,12] alt; saravali_benefics "capable" option; Saravali = 10.9 in 1907 ed. (q30 M10) |
| Vimsati-Dina Mrityu Yoga | E | source confirmed (GH 1.6-7, OCR T0); extra-source options listed; BPHS docstring error noted (q30 M11) |
| Deva Mani Yoga | G | NOT APPLICABLE → NOT_EVALUABLE_NO_SOURCE, never evaluated; horse-marking reason re-tiered T3 unverified (q30 M12) |
| Jayamangala Yoga | G | NOT APPLICABLE → NOT_EVALUABLE_NO_SOURCE, never evaluated; horse-marking reason re-tiered T3 unverified (q30 M12) |
| Pitra Dosha | F | NO SOURCE → DEFINED (T0): default JP pitri-dosha verse (e-text l.3640-41, ch.13 v.34); BPHS pitri-shapa vv.20-26 option; DB rule behind allow_unsourced_rules (q30 M13) |
| jaimini rajayoga (ak-pk) | C | karaka citation: 7-karaka variant is BPHS 32.16, not 32.3-4 (q30 M7) |
| jaimini rajayoga | C | karaka citation: 7-karaka variant is BPHS 32.16, not 32.3-4 (q30 M7) |


## A–C changes log (citation recheck)

| Yoga | Batch | Change |
|---|---|---|
| kalanidhi yoga | A | kalanidhi_link default yuti_or_drishti → jp (sign branch restored, A-1) |
| kalpadruma yoga | A | kalpadruma: default kept exaltation-only per q22 (red-team A-2 own-sign reading exposed as ALT; code matches, mismatches #14) |
| amala | A | amala: "exactly one" not used; ≥1 benefic & no malefic; added AND/OR option (A-3) |
| kemadruma yoga | A | Moon-in-kendra cancellation: no source → PD 6.5, default ON in WITH mode (A-11) |
| gaja-kesari | A | enemy basis T4 → T1 (guest, compound; q17); combust orbs → Surya Siddhanta (q16) |
| ruchaka yoga | A | strength: combust gate (T4) → shadbala STRONG (q09, T0); gate now option FALSE |
| bhadra yoga | A | strength: combust gate (T4) → shadbala STRONG (q09, T0); gate now option FALSE |
| hamsa yoga | A | strength: combust gate (T4) → shadbala STRONG (q09, T0); gate now option FALSE |
| malavya yoga | A | strength: combust gate (T4) → shadbala STRONG (q09, T0); gate now option FALSE |
| sasa yoga | A | strength: combust gate (T4) → shadbala STRONG (q09, T0); gate now option FALSE |
| chandra mouleeswara yoga | A | NO SOURCE → DEFINED (T2): BNN "Chandramouli" found in library recheck; DB rule demoted to option |
| all Nabhasa (batch B) | B | node-exclusion citation re-cited to Raman 1947 / BJ 12.10 (B-5) |
| neechabhanga | C | R3 "mutual kendra" → both lords in kendra from lagna/Moon (C-1); R4 behind option default FALSE (C-2) |
| kendra/kona rajayoga | C | kk_use_placement TRUE → FALSE (C-5); evil-house scope resolved 6/8/12; MT-override option added |
| shiva yoga | C | status → Unverified (C-7) |
| harsha yoga | C | malefic-on-bhava/UK mode resolved to PD 6.57 default (C-8) |
| sarala yoga | C | malefic-on-bhava/UK mode resolved to PD 6.57 default (C-8) |
| vimala yoga | C | malefic-on-bhava/UK mode resolved to PD 6.57 default (C-8) |
| ardhargala | C | BLOCKED → NO SOURCE (T3 threshold on T2 base): Yogada (P11) defined from Rangacharya; rule written |
| tripadargala | C | BLOCKED → NO SOURCE (T3 threshold on T2 base): Yogada (P11) defined from Rangacharya; rule written |
| poornargala | C | BLOCKED → NO SOURCE (T3 threshold on T2 base): Yogada (P11) defined from Rangacharya; rule written |
| padargala | C | BLOCKED → DEFINED (T2): Yogada (P11) defined from Rangacharya; rule written |
| subhargala | C | BLOCKED → DEFINED (T2): Yogada (P11) defined from Rangacharya; rule written |
| sunapha yoga | A | gap resolved: Sunapha/Anapha exclusivity… |
| sunapha yoga | A | gap resolved: Waning-Moon threshold = G-PRIM-3… |
| anapha yoga | A | gap resolved: Sunapha/Anapha exclusivity… |
| anapha yoga | A | gap resolved: Waning-Moon threshold = G-PRIM-3… |
| durudhara | A | gap resolved: Waning-Moon threshold = G-PRIM-3… |
| vesi yoga | A | gap resolved: "3 or more planets" (HS 19.9)… |
| vesi yoga | A | gap resolved: Exclusivity of Vesi/Vasi vs Ubhayachari… |
| vesi yoga | A | gap resolved: FRIEND_SIGN uses the engine friendship table… |
| vasi | A | gap resolved: "3 or more planets" (HS 19.9)… |
| vasi | A | gap resolved: Exclusivity of Vesi/Vasi vs Ubhayachari… |
| vasi | A | gap resolved: FRIEND_SIGN uses the engine friendship table… |
| ubhayachari | A | gap resolved: "3 or more planets" (HS 19.9)… |
| ubhayachari | A | gap resolved: Exclusivity of Vesi/Vasi vs Ubhayachari… |
| ubhayachari | A | gap resolved: FRIEND_SIGN uses the engine friendship table… |
| ruchaka yoga | A | gap resolved: BPHS 75.1 read only via secondary quotes… |
| ruchaka yoga | A | gap resolved: Combust gate default is an owner decision… |
| ruchaka yoga | A | gap resolved: Orb value: G-PRIM-1… |
| bhadra yoga | A | gap resolved: BPHS 75.1 read only via secondary quotes… |
| bhadra yoga | A | gap resolved: Combust gate default is an owner decision… |
| bhadra yoga | A | gap resolved: DB says Bhadra combust 7°, code 14°… |
| hamsa yoga | A | gap resolved: BPHS 75.1 read only via secondary quotes… |
| hamsa yoga | A | gap resolved: Combust gate default is an owner decision… |
| hamsa yoga | A | gap resolved: Orb value: G-PRIM-1… |
| malavya yoga | A | gap resolved: BPHS 75.1 read only via secondary quotes… |
| malavya yoga | A | gap resolved: Combust gate default is an owner decision… |
| malavya yoga | A | gap resolved: Orb value: G-PRIM-1… |
| sasa yoga | A | gap resolved: BPHS 75.1 read only via secondary quotes… |
| sasa yoga | A | gap resolved: Combust gate default is an owner decision… |
| sasa yoga | A | gap resolved: Orb value: G-PRIM-1… |
| lagnadhi yoga | A | gap resolved: Whether every listed house must hold a benefic… |
| lagnadhi yoga | A | gap resolved: Node aspects: G-PRIM-6… |
| lagnadhi yoga | A | gap resolved: "aspect" uses full graha drishti only… |
| amala | A | gap resolved: BPHS "kevala" (only) vs JP (any)… |
| asubha yoga | A | gap resolved: Waning threshold G-PRIM-3… |
| budhaditya | A | gap resolved: Exact value of "about 10°"… |
| gurumangala yoga | A | gap resolved: Owner must supply a verse or drop the yoga.… |
| guru-chandra yoga | A | gap resolved: Owner must supply a verse or drop the yoga.… |
| chandratreya yoga | A | gap resolved: Owner must supply a verse or drop the yoga.… |
| gaja-kesari | A | gap resolved: Enemy-sign basis (G-PRIM-4)… |
| gaja-kesari | A | gap resolved: Combust orb (G-PRIM-1).… |
| gaja-kesari | A | gap resolved: Mode default BPHS vs PD… |
| gaja-kesari | A | gap resolved: Moon-debilitated rejection has no source… |
| kemadruma yoga | A | gap resolved: Four formation readings… |
| kemadruma yoga | A | gap resolved: JP 7.80 read via vedicpupil only… |
| kemadruma yoga | A | gap resolved: Moon-in-kendra cancellation has no source… |
| kemadruma yoga | A | gap resolved: Interaction note: BPHS formation makes B2 unreacha… |
| hara yoga | A | gap resolved: Each-house vs any reading… |
| kalanidhi yoga | A | gap resolved: Sanskrit yuti/drishti unverified… |
| kalpadruma yoga | A | gap resolved: Chain definition copied from audit summary… |
| vasumati yoga | A | gap resolved: "All benefics" — whether Moon… |
| rajju | B | gap resolved: OPEN-B1 Ashraya suppression… |
| rajju | B | gap resolved: ordering vs Sankhya unresolved… |
| musala | B | gap resolved: OPEN-B1 Ashraya suppression… |
| musala | B | gap resolved: ordering vs Sankhya unresolved… |
| nala | B | gap resolved: OPEN-B1 Ashraya suppression… |
| nala | B | gap resolved: ordering vs Sankhya unresolved… |
| maala | B | gap resolved: Kendra count 1 / ≥3 / =3… |
| maala | B | gap resolved: Badarayana exclusivity default TRUE… |
| maala | B | gap resolved: G-PRIM-3 waning threshold… |
| sarpa | B | gap resolved: Kendra count 1 / ≥3 / =3… |
| sarpa | B | gap resolved: Badarayana exclusivity default TRUE… |
| sarpa | B | gap resolved: G-PRIM-3 waning threshold… |
| kamala | B | gap resolved: "miśraiḥ" (mixed) not enforced… |
| kamala yoga (saunaka) | B | gap resolved: Brihat Saunaka Hora not found… |
| vapi | B | gap resolved: Vapi literal vs Santhanam/BJ… |
| vajra | B | gap resolved: Physically impossible under default reading… |
| vajra yoga (parashara) | B | gap resolved: Physically impossible under default reading… |
| vajra yoga (saunaka) | B | gap resolved: Physically impossible under default reading… |
| vajra yoga (saunaka) | B | gap resolved: Brihat Saunaka not found… |
| yava | B | gap resolved: Physically impossible under default reading… |
| veena yoga | B | gap resolved: Ashraya in precedence check… |
| damini (dama) yoga — not in DB | B | gap resolved: Damini has no DB entry… |
| damini (dama) yoga — not in DB | B | gap resolved: Ashraya in precedence check… |
| pasha yoga | B | gap resolved: Ashraya in precedence check… |
| kedara yoga | B | gap resolved: Ashraya in precedence check… |
| shoola yoga (nabhasa) | B | gap resolved: Ashraya in precedence check… |
| yuga yoga | B | gap resolved: Ashraya in precedence check… |
| gola | B | gap resolved: Ashraya in precedence check… |
| subha yoga | B | gap resolved: OPEN-B3 mixed Lagna… |
| shoola yoga (arishta) | B | gap resolved: Owner: supply a source or drop… |
| harsha yoga | C | gap resolved: Malefic-on-bhava reading (T4) and UK mode… |
| harsha yoga | C | gap resolved: Lagna-lord-is-also-dusthana-lord… |
| sarala yoga | C | gap resolved: Malefic-on-bhava reading (T4) and UK mode… |
| sarala yoga | C | gap resolved: Lagna-lord-is-also-dusthana-lord… |
| vimala yoga | C | gap resolved: Malefic-on-bhava reading (T4) and UK mode… |
| vimala yoga | C | gap resolved: Lagna-lord-is-also-dusthana-lord… |
| neechabhanga | C | gap resolved: NB-1: mode semantics… |
| neechabhanga | C | gap resolved: Near-universal bhanga under literal PD 7.27… |
| neechabhanga | C | gap resolved: Retrograde-debilitated = strong… |
| kendra/kona rajayoga | C | gap resolved: 34.15 evil-house scope… |
| trimurti yoga | C | gap resolved: Owner must supply a verse or drop the yoga.… |
| hari yoga (specific) | C | gap resolved: Owner must supply a verse or drop the yoga.… |
| hara yoga (specific) | C | gap resolved: Owner must supply a verse or drop the yoga.… |
| shiva yoga | C | gap resolved: Only secondary quote of a later Raman edition… |
| jaimini rajayoga | C | gap dropped: "G1 wiring in main.py (C14)" (main.py special_lagnas bug patched per audit_C) |
| jaimini rajayoga | C | gap resolved: Mode all vs any… |
| parama raja yoga (jaimini) | C | gap resolved: should "Parama Raja" instead map to BPHS 39.48… |
| jaimini rajayoga (ak-pk) | C | gap resolved: Karaka scheme G-PRIM-2… |
| jaimini rajayoga (ak-amk) | C | gap resolved: Owner must supply a verse or drop the yoga.… |
| jaimini rajayoga (ak-dk) | C | gap resolved: Owner must supply a verse or drop the yoga.… |
| jaimini rajayoga (amk-pk) | C | gap resolved: Owner must supply a verse or drop the yoga.… |
| senadhipa yoga | C | gap resolved: Malefic set for Jaimini context not stated… |
| venus-node raja yoga | C | gap resolved: Owner must supply a verse or drop the yoga.… |
| venus-node raja yoga | C | gap resolved: Option venus_node_variant… |
| sthira-rashi raja yoga | C | gap resolved: Owner must supply a verse or drop the yoga.… |
| karmadhipati yoga | C | gap resolved: Owner must supply a verse or drop the yoga.… |
| subhapada yoga | C | gap resolved: Owner must supply a verse or drop the yoga.… |
| shakra yoga | C | gap resolved: Owner must supply a verse or drop the yoga.… |
| shakra yoga | C | gap resolved: Engine rule text not reproduced… |
| vishwa yoga | C | gap resolved: Owner must supply a verse or drop the yoga.… |
| vishwa yoga | C | gap resolved: Engine rule text not reproduced… |
| kala yoga | C | gap resolved: Owner must supply a verse or drop the yoga.… |
| kala yoga | C | gap resolved: Engine rule text not reproduced… |
| narayana yoga | C | gap resolved: Owner must supply a verse or drop the yoga.… |
| narayana yoga | C | gap resolved: Engine rule text not reproduced… |
| kamala yoga (saunaka) | B | gap resolved: Brihat Saunaka Hora not found… |
| vajra yoga (saunaka) | B | gap resolved: Brihat Saunaka Hora not found… |
| neechabhanga | C | gap resolved: Retrograde-debilitated = strong… |

