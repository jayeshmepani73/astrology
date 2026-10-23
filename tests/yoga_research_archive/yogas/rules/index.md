# Yoga rule architectures — index

- Scope: batches A–C (104 rule files: 29 + 38 + 37), plus shared [primitives.md](primitives.md). Batch B includes Damini, which the engine DB lacks.
- Every file contains: inputs, configuration options, an evidence table (rule | tier | citation), pseudocode, a decision table of every path, edge-case tests with hand traces, and gaps.
- Every file is evaluated in both modes (WITH and WITHOUT cancellations) per primitives P0.
- Status values:
  - DEFINED: at least one cited formation rule exists.
  - ALIAS: routes to another file's logic.
  - NO SOURCE: no verse found in the input set; the rule is evaluated only when `allow_unsourced_rules = TRUE` (T3).
  - BLOCKED: a required definition is missing from the inputs.
- Pending: batches D–G are not yet written. Note that `/workspace/research/yogas/audit_D.md` does not exist.

| Yoga | Batch | File | Status | Open gaps |
|---|---|---|---|---|
| sunapha yoga | A | [sunapha_yoga.md](sunapha_yoga.md) | DEFINED (T0) | Sunapha/Anapha exclusivity: whether Sunapha requires the 12th to be EMPTY (else Durudhara) is implied by the three-way BPHS 37.7-10 split; T1. Engine reports Durudhara separately — confirm whether Sunapha/Anapha should also fire when Durudhara fires (default here: NO, mutually exclusive).; Waning-Moon threshold = G-PRIM-3. |
| anapha yoga | A | [anapha_yoga.md](anapha_yoga.md) | DEFINED (T0) | Sunapha/Anapha exclusivity: whether Sunapha requires the 12th to be EMPTY (else Durudhara) is implied by the three-way BPHS 37.7-10 split; T1. Engine reports Durudhara separately — confirm whether Sunapha/Anapha should also fire when Durudhara fires (default here: NO, mutually exclusive).; Waning-Moon threshold = G-PRIM-3. |
| durudhara | A | [durudhara.md](durudhara.md) | DEFINED (T0) | Saravali 13.3 180 permutations are result-level only (no formation effect).; Waning-Moon threshold = G-PRIM-3. |
| vesi yoga | A | [vesi_yoga.md](vesi_yoga.md) | DEFINED (T0) | "3 or more planets" (HS 19.9) unconfirmed in Sanskrit — T4.; Exclusivity of Vesi/Vasi vs Ubhayachari is T1.; FRIEND_SIGN uses the engine friendship table (T3). |
| vasi | A | [vasi.md](vasi.md) | DEFINED (T0) | "3 or more planets" (HS 19.9) unconfirmed in Sanskrit — T4.; Exclusivity of Vesi/Vasi vs Ubhayachari is T1.; FRIEND_SIGN uses the engine friendship table (T3). |
| ubhayachari | A | [ubhayachari.md](ubhayachari.md) | DEFINED (T0) | "3 or more planets" (HS 19.9) unconfirmed in Sanskrit — T4.; Exclusivity of Vesi/Vasi vs Ubhayachari is T1.; FRIEND_SIGN uses the engine friendship table (T3). |
| ruchaka yoga | A | [ruchaka_yoga.md](ruchaka_yoga.md) | DEFINED (T0/T1/T4) | BPHS 75.1 read only via secondary quotes (audit_A open 5).; Combust gate default is an owner decision (audit_A open 2).; Orb value: G-PRIM-1.; No dignity cancellation (e.g. neecha-bhanga interplay) in source; none modelled. |
| bhadra yoga | A | [bhadra_yoga.md](bhadra_yoga.md) | DEFINED (T0/T1/T4) | BPHS 75.1 read only via secondary quotes (audit_A open 5).; Combust gate default is an owner decision (audit_A open 2).; DB says Bhadra combust 7°, code 14° (audit_A row 5–9) — G-PRIM-1.; No dignity cancellation (e.g. neecha-bhanga interplay) in source; none modelled. |
| hamsa yoga | A | [hamsa_yoga.md](hamsa_yoga.md) | DEFINED (T0/T1/T4) | BPHS 75.1 read only via secondary quotes (audit_A open 5).; Combust gate default is an owner decision (audit_A open 2).; Orb value: G-PRIM-1.; No dignity cancellation (e.g. neecha-bhanga interplay) in source; none modelled. |
| malavya yoga | A | [malavya_yoga.md](malavya_yoga.md) | DEFINED (T0/T1/T4) | BPHS 75.1 read only via secondary quotes (audit_A open 5).; Combust gate default is an owner decision (audit_A open 2).; Orb value: G-PRIM-1.; No dignity cancellation (e.g. neecha-bhanga interplay) in source; none modelled. |
| sasa yoga | A | [sasa_yoga.md](sasa_yoga.md) | DEFINED (T0/T1/T4) | BPHS 75.1 read only via secondary quotes (audit_A open 5).; Combust gate default is an owner decision (audit_A open 2).; Orb value: G-PRIM-1.; No dignity cancellation (e.g. neecha-bhanga interplay) in source; none modelled. |
| adhi yoga | A | [adhi_yoga.md](adhi_yoga.md) | DEFINED (T0) | "strength grades the result" (BPHS 37.5) is not defined numerically; grade here = count (Raman, T2).; HS 19.1 Lagna reference is an alternate. |
| lagnadhi yoga | A | [lagnadhi_yoga.md](lagnadhi_yoga.md) | DEFINED (T0) | Whether every listed house must hold a benefic (T4).; Node aspects: G-PRIM-6.; "aspect" uses full graha drishti only (T3). |
| amala | A | [amala.md](amala.md) | DEFINED (T0/T4) | BPHS "kevala" (only) vs JP (any) — T4, owner. |
| asubha yoga | A | [asubha_yoga.md](asubha_yoga.md) | DEFINED (T0) | Waning threshold G-PRIM-3 decides T4/T5. |
| budhaditya | A | [budhaditya.md](budhaditya.md) | DEFINED (T2) | No classical (Arsha) source in input set; Raman only (T2).; Exact value of "about 10°" — T1. |
| chandra mangala yoga | A | [chandra_mangala_yoga.md](chandra_mangala_yoga.md) | DEFINED (T2) | No Arsha source; Raman only. |
| gurumangala yoga | A | [gurumangala_yoga.md](gurumangala_yoga.md) | NO SOURCE | Owner must supply a verse or drop the yoga.; No classical source found (audit_A source table). DB says conjunction only; code also allows mutual 7th — option gurumangala_mutual_7th (default FALSE per DB). |
| chandra mouleeswara yoga | A | [chandra_mouleeswara_yoga.md](chandra_mouleeswara_yoga.md) | NO SOURCE | Owner must supply a verse or drop the yoga.; BNN / Atri searched, not found (audit_A source table). |
| guru-chandra yoga | A | [guru_chandra_yoga.md](guru_chandra_yoga.md) | NO SOURCE | Owner must supply a verse or drop the yoga.; BNN not found. Saravali 31.34-37 gives results of Jupiter+Moon conjunct in kendras but names no yoga (progress_A_pass1) — supports only the conjunction branch, results-level, T2. |
| chandratreya yoga | A | [chandratreya_yoga.md](chandratreya_yoga.md) | NO SOURCE | Owner must supply a verse or drop the yoga.; Atri searched, not found (audit_A). |
| gaja-kesari | A | [gaja_kesari.md](gaja_kesari.md) | DEFINED (T0/T4) | Enemy-sign basis (G-PRIM-4) — owner.; Combust orb (G-PRIM-1).; Mode default BPHS vs PD (most popular) — owner may override.; Moon-debilitated rejection has no source. |
| kemadruma yoga | A | [kemadruma_yoga.md](kemadruma_yoga.md) | DEFINED (T0/T2) | Four formation readings — owner picks default (BPHS used).; JP 7.80 read via vedicpupil only (T2).; Moon-in-kendra cancellation has no source.; Interaction note: BPHS formation makes B2 unreachable — confirm intended. |
| hara yoga | A | [hara_yoga.md](hara_yoga.md) | DEFINED (T0) | Each-house vs any reading (T1).; Name collision: "hara yoga (specific)" (batch C) is a different, unsourced rule. |
| kalanidhi yoga | A | [kalanidhi_yoga.md](kalanidhi_yoga.md) | DEFINED (T0/T4) | Sanskrit yuti/drishti unverified (audit_A open 4). |
| kalpadruma yoga | A | [kalpadruma_yoga.md](kalpadruma_yoga.md) | DEFINED (T0) | Chain definition copied from audit summary "Chain A→B→C→D"; exact verse wording of each link not quoted in inputs (verify navamsa link at D). |
| shakata yoga | A | [shakata_yoga.md](shakata_yoga.md) | DEFINED (T0/T2) | Only cancellation sourced (PD 6.14). DB generic boilerplate not used. |
| vasumati yoga | A | [vasumati_yoga.md](vasumati_yoga.md) | DEFINED (T0) | "All benefics" — whether Moon is a benefic member in the Lagna frame is not stated (T4). |
| subhakartari yoga | A | [subhakartari_yoga.md](subhakartari_yoga.md) | DEFINED (T0) | — |
| rajju | B | [rajju.md](rajju.md) | DEFINED (T0) | OPEN-B1 Ashraya suppression (BJ 12.12 / Saravali 21.7) — owner.; BJ 12.3 / JP 7.167 say Ashraya coincides with Yava, Abja, Vajra, Andaja, Gola — ordering vs Sankhya unresolved. |
| musala | B | [musala.md](musala.md) | DEFINED (T0) | OPEN-B1 Ashraya suppression (BJ 12.12 / Saravali 21.7) — owner.; BJ 12.3 / JP 7.167 say Ashraya coincides with Yava, Abja, Vajra, Andaja, Gola — ordering vs Sankhya unresolved. |
| nala | B | [nala.md](nala.md) | DEFINED (T0) | OPEN-B1 Ashraya suppression (BJ 12.12 / Saravali 21.7) — owner.; BJ 12.3 / JP 7.167 say Ashraya coincides with Yava, Abja, Vajra, Andaja, Gola — ordering vs Sankhya unresolved. |
| maala | B | [maala.md](maala.md) | DEFINED (T0) | Kendra count 1 / ≥3 / =3 — owner (default BPHS/Garga ≥3).; Badarayana exclusivity default TRUE (T2).; G-PRIM-3 waning threshold. |
| sarpa | B | [sarpa.md](sarpa.md) | DEFINED (T0) | Kendra count 1 / ≥3 / =3 — owner (default BPHS/Garga ≥3).; Badarayana exclusivity default TRUE (T2).; G-PRIM-3 waning threshold. |
| gada | B | [gada.md](gada.md) | DEFINED (T0) | Yavana four-way split not modelled as separate names. |
| sakata | B | [sakata.md](sakata.md) | DEFINED (T0) | Distinct from Chandra Shakata (batch A). |
| vihaga | B | [vihaga.md](vihaga.md) | DEFINED (T0) | — |
| sringataka | B | [sringataka.md](sringataka.md) | DEFINED (T0) | — |
| hala | B | [hala.md](hala.md) | DEFINED (T0) | Hora Sara variant conflicts with every other text; recorded only. |
| kamala | B | [kamala.md](kamala.md) | DEFINED (T0) | "miśraiḥ" (mixed) not enforced as an extra test; option kamala_require_mixed (default FALSE) — T4. |
| kamala yoga (saunaka) | B | [kamala_yoga_saunaka.md](kamala_yoga_saunaka.md) | ALIAS | Brihat Saunaka Hora not found — citation is "no source"; routed to Kamala logic. |
| vapi | B | [vapi.md](vapi.md) | DEFINED (T0) | Vapi literal vs Santhanam/BJ — owner (audit_B open 2). |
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
| vajra | B | [vajra.md](vajra.md) | DEFINED (T0) | Physically impossible under default reading — owner may accept (BJ 12.6 doubt) or pick presence. |
| vajra yoga (parashara) | B | [vajra_yoga_parashara.md](vajra_yoga_parashara.md) | ALIAS | Physically impossible under default reading — owner may accept (BJ 12.6 doubt) or pick presence. |
| vajra yoga (saunaka) | B | [vajra_yoga_saunaka.md](vajra_yoga_saunaka.md) | ALIAS | Physically impossible under default reading — owner may accept (BJ 12.6 doubt) or pick presence.; Brihat Saunaka not found. |
| yava | B | [yava.md](yava.md) | DEFINED (T0) | Physically impossible under default reading — owner may accept (BJ 12.6 doubt) or pick presence. |
| veena yoga | B | [veena_yoga.md](veena_yoga.md) | DEFINED (T0) | Ashraya in precedence check — owner (OPEN-B1). |
| damini (dama) yoga — not in DB | B | [damini_dama_yoga_not_in_db.md](damini_dama_yoga_not_in_db.md) | DEFINED (T0) | Damini has no DB entry (audit_B open 5).; Ashraya in precedence check — owner (OPEN-B1). |
| pasha yoga | B | [pasha_yoga.md](pasha_yoga.md) | DEFINED (T0) | Ashraya in precedence check — owner (OPEN-B1). |
| kedara yoga | B | [kedara_yoga.md](kedara_yoga.md) | DEFINED (T0) | Ashraya in precedence check — owner (OPEN-B1). |
| shoola yoga (nabhasa) | B | [shoola_yoga_nabhasa.md](shoola_yoga_nabhasa.md) | DEFINED (T0) | Ashraya in precedence check — owner (OPEN-B1). |
| yuga yoga | B | [yuga_yoga.md](yuga_yoga.md) | DEFINED (T0) | Ashraya in precedence check — owner (OPEN-B1). |
| gola | B | [gola.md](gola.md) | DEFINED (T0) | Ashraya in precedence check — owner (OPEN-B1). |
| subha yoga | B | [subha_yoga.md](subha_yoga.md) | DEFINED (T0/T4) | OPEN-B3 mixed Lagna. |
| shoola yoga (arishta) | B | [shoola_yoga_arishta.md](shoola_yoga_arishta.md) | NO SOURCE | Owner: supply a source or drop (audit_B open 4). |
| harsha yoga | C | [harsha_yoga.md](harsha_yoga.md) | DEFINED (T0/T2) | Malefic-on-bhava reading (T4) and UK mode — owner.; Lagna-lord-is-also-dusthana-lord (e.g. Mars for Aries owns 8) not addressed by any text in input set — no source. |
| sarala yoga | C | [sarala_yoga.md](sarala_yoga.md) | DEFINED (T0/T2) | Malefic-on-bhava reading (T4) and UK mode — owner.; Lagna-lord-is-also-dusthana-lord (e.g. Mars for Aries owns 8) not addressed by any text in input set — no source. |
| vimala yoga | C | [vimala_yoga.md](vimala_yoga.md) | DEFINED (T0/T2) | Malefic-on-bhava reading (T4) and UK mode — owner.; Lagna-lord-is-also-dusthana-lord (e.g. Mars for Aries owns 8) not addressed by any text in input set — no source. |
| neechabhanga | C | [neechabhanga.md](neechabhanga.md) | DEFINED (T0) | NB-1: mode semantics for a yoga that is itself a cancellation.; Near-universal bhanga under literal PD 7.27 (audit_C).; Retrograde-debilitated = strong — no source in inputs. |
| kendra/kona rajayoga | C | [kendra_kona_rajayoga.md](kendra_kona_rajayoga.md) | DEFINED (T0) | 34.15 evil-house scope (3/11?) — owner.; L1 counts as both kendra and trikona lord; whether L1 alone pairs with itself — excluded (kl≠tl). |
| dharma-karmadhipati | C | [dharma_karmadhipati.md](dharma_karmadhipati.md) | DEFINED (T0) | — |
| brahma (trimurti) | C | [brahma_trimurti.md](brahma_trimurti.md) | DEFINED (T0) | "Hara (trimurti)" is in batch A as `hara yoga`. |
| hari (trimurti) | C | [hari_trimurti.md](hari_trimurti.md) | DEFINED (T0) | "Hara (trimurti)" is in batch A as `hara yoga`. |
| trimurti yoga | C | [trimurti_yoga.md](trimurti_yoga.md) | NO SOURCE (T3) | Owner must supply a verse or drop the yoga. |
| brahma yoga (specific) | C | [brahma_yoga_specific.md](brahma_yoga_specific.md) | DEFINED (T2) | Self-reference when the planet is the lord (T1). |
| hari yoga (specific) | C | [hari_yoga_specific.md](hari_yoga_specific.md) | NO SOURCE (T3) | Owner must supply a verse or drop the yoga.; Rule text not reproduced in audit; cannot be evaluated even with allow TRUE. |
| hara yoga (specific) | C | [hara_yoga_specific.md](hara_yoga_specific.md) | NO SOURCE (T3) | Owner must supply a verse or drop the yoga.; Distinct from BPHS Hara (batch A). |
| shiva yoga | C | [shiva_yoga.md](shiva_yoga.md) | DEFINED (T2) | Only secondary quote of a later Raman edition. |
| indra yoga | C | [indra_yoga.md](indra_yoga.md) | DEFINED (T2) | — |
| gauri yoga | C | [gauri_yoga.md](gauri_yoga.md) | DEFINED (T2) | — |
| parijata yoga | C | [parijata_yoga.md](parijata_yoga.md) | DEFINED (T0) | — |
| parijata yoga (parashara) | C | [parijata_yoga_parashara.md](parijata_yoga_parashara.md) | DEFINED (T0) | Alias of Parijata; "Parashara" attribution unsupported. |
| jaimini rajayoga | C | [jaimini_rajayoga.md](jaimini_rajayoga.md) | DEFINED (T0) | G1 wiring in main.py (C14).; Mode all vs any — owner. |
| parama raja yoga (jaimini) | C | [parama_raja_yoga_jaimini.md](parama_raja_yoga_jaimini.md) | ALIAS | Owner: should "Parama Raja" instead map to BPHS 39.48 (benefics in kendras, malefics 3/6/11)? Verse not read in inputs. |
| jaimini rajayoga (ak-pk) | C | [jaimini_rajayoga_ak_pk.md](jaimini_rajayoga_ak_pk.md) | DEFINED (T0) | Karaka scheme G-PRIM-2. |
| jaimini rajayoga (ak-amk) | C | [jaimini_rajayoga_ak_amk.md](jaimini_rajayoga_ak_amk.md) | NO SOURCE (T3) | Owner must supply a verse or drop the yoga. |
| jaimini rajayoga (ak-dk) | C | [jaimini_rajayoga_ak_dk.md](jaimini_rajayoga_ak_dk.md) | NO SOURCE (T3) | Owner must supply a verse or drop the yoga. |
| jaimini rajayoga (amk-pk) | C | [jaimini_rajayoga_amk_pk.md](jaimini_rajayoga_amk_pk.md) | NO SOURCE (T3) | Owner must supply a verse or drop the yoga. |
| senadhipa yoga | C | [senadhipa_yoga.md](senadhipa_yoga.md) | DEFINED (T0) | Malefic set for Jaimini context not stated (T1). |
| ardhargala | C | [ardhargala.md](ardhargala.md) | BLOCKED (T2) | Owner: supply Rangacharya Lesson 3 (Yogada) or an Arsha source; until then not evaluable.; Old engine logic (any planet as Yogada; occupation of 2/4/11) disagrees with the only source. |
| tripadargala | C | [tripadargala.md](tripadargala.md) | BLOCKED (T2) | Owner: supply Rangacharya Lesson 3 (Yogada) or an Arsha source; until then not evaluable.; Old engine logic (any planet as Yogada; occupation of 2/4/11) disagrees with the only source. |
| poornargala | C | [poornargala.md](poornargala.md) | BLOCKED (T2) | Owner: supply Rangacharya Lesson 3 (Yogada) or an Arsha source; until then not evaluable.; Old engine logic (any planet as Yogada; occupation of 2/4/11) disagrees with the only source. |
| padargala | C | [padargala.md](padargala.md) | BLOCKED (T2) | Owner: supply Rangacharya Lesson 3 (Yogada) or an Arsha source; until then not evaluable.; Old engine logic (any planet as Yogada; occupation of 2/4/11) disagrees with the only source. |
| subhargala | C | [subhargala.md](subhargala.md) | BLOCKED (T2) | Owner: supply Rangacharya Lesson 3 (Yogada) or an Arsha source; until then not evaluable.; Old engine logic (any planet as Yogada; occupation of 2/4/11) disagrees with the only source. |
| venus-node raja yoga | C | [venus_node_raja_yoga.md](venus_node_raja_yoga.md) | NO SOURCE (T3) | Owner must supply a verse or drop the yoga.; Option venus_node_variant ("code" default / "db") — both unsourced. |
| sthira-rashi raja yoga | C | [sthira_rashi_raja_yoga.md](sthira_rashi_raja_yoga.md) | NO SOURCE (T3) | Owner must supply a verse or drop the yoga. |
| karmadhipati yoga | C | [karmadhipati_yoga.md](karmadhipati_yoga.md) | NO SOURCE (T3) | Owner must supply a verse or drop the yoga. |
| subhapada yoga | C | [subhapada_yoga.md](subhapada_yoga.md) | NO SOURCE (T3) | Owner must supply a verse or drop the yoga. |
| shakra yoga | C | [shakra_yoga.md](shakra_yoga.md) | NO SOURCE (T3) | Owner must supply a verse or drop the yoga.; Engine rule text not reproduced in audits — even allow TRUE cannot be specified here. |
| vishwa yoga | C | [vishwa_yoga.md](vishwa_yoga.md) | NO SOURCE (T3) | Owner must supply a verse or drop the yoga.; Engine rule text not reproduced in audits — even allow TRUE cannot be specified here. |
| kala yoga | C | [kala_yoga.md](kala_yoga.md) | NO SOURCE (T3) | Owner must supply a verse or drop the yoga.; Engine rule text not reproduced in audits — even allow TRUE cannot be specified here. |
| narayana yoga | C | [narayana_yoga.md](narayana_yoga.md) | NO SOURCE (T3) | Owner must supply a verse or drop the yoga.; Engine rule text not reproduced in audits — even allow TRUE cannot be specified here. |
