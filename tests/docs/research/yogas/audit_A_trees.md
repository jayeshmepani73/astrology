# Batch A — decision trees (owner directive: placement alone != yoga)
Updated 2026-10-23 (IST) after passes 1-3. Repo copy HEAD: see audit_A.md.
Status: [V] verse read (Sanskrit or full translation); [S] secondary/translation-only or OCR; [L] located, not read; [SNF] searched, not found.
Default branch = Arsha (BPHS). ALT = alternate reading, option key in `code`. "NOT coded" = recorded only.
Texts searched for every yoga: BPHS, Saravali, Phaladeepika (PD), Jataka Parijata (JP), Hora Sara (HS), Raman 300, Brihat Jataka (BJ), Uttara Kalamrita (UK), Sarvartha Chintamani (SC), Manasagari (MS), Jaimini (JS), Brihat Samhita (BS), Nadi (BNN). A text not named under a yoga = [SNF] for that yoga.
Qualifiers with no textual basis found for ANY yoga below unless stated: retrograde, nakshatra/pada, avastha. Combustion orbs: engine constants, no verse.

## 1 Adhi
1. Moon present (0.0° valid). 
2. Reference: Moon — BPHS 37.5 [S as recorded], BJ 13.2 [V], SC 9.1.8 [V], UK [S]. ALT Moon OR Lagna — HS 19.1 [V] (`adhi_reference`="lagna"|"either").
3. >=1 of Mercury/Jupiter/Venus in 6/7/8 from reference — BJ 13.2 [V]; count grades result (UK note/Srutakirti [S], BPHS 37.5) (`adhi_min_benefics`, default 1).
4. ALT no malefic in 6/7/8 — UK [S] (`adhi_no_malefics`).
5. ALT JP 7.113 — read pass 1: no extra gate.
Tests: test_adhi_moon_zero_aries, test_adhi_reference_lagna_and_either, test_adhi_no_malefics_and_min_benefics.

## 2 Amala
1. 10th from Lagna OR from Moon occupied — BPHS 36.5-6 [V], PD 6.19 [V].
2. Every occupant a natural benefic (exclusive) — BPHS 36.5-6 [V]. ALT any benefic in 10th — JP 7.118 [V] (`amala_exclusive`=False).
3. Moon counts as benefic? BPHS 34 waxing only [V] (`amala_moon_as_benefic`).
Tests: amala block (pre-existing) + test_amala_non_exclusive_jp.

## 3 Sunapha / 4 Anapha / 5 Durudhara
1. Moon present.
2. Count Mars, Mercury, Jupiter, Venus, Saturn only (Sun excluded — BPHS 37.7-10 [V], BJ 13.3 "hitva arkam" [V], SC 9.1.7 [V], JS Rao note [S]; nodes excluded — Raman [V]).
3. Sunapha: >=1 in 2nd from Moon; Anapha: >=1 in 12th; Durudhara: both — BPHS 37.7-10, Saravali 13.1, HS 19.1, BJ 13.3, MS 4.9-4.11 (results) [V].
4. Result modifier: waning Moon weakens — HS 19.7 [V], BJ 13.8 [V] (result only, NOT coded as gate).
Tests: sunapha/durudhara (pre-existing).

## 6 Asubha
1. Malefic (Sun, Mars, Saturn, nodes) in Lagna → YES — BPHS 36.1-2 [V].
2. ELSE malefics in BOTH 12th and 2nd → YES — BPHS 36.1-2 [V].
3. ALT Lagna only — JP 7.125 [V] (`asubha_mode`="jp"). ALT old 1+2+12 (`asubha_require_all`, no textual basis).
Tests: asubha block + test_asubha_jp_lagna_only.

## 7-11 Pancha Mahapurusha (Ruchaka Mars, Bhadra Mercury, Hamsa Jupiter, Malavya Venus, Sasa Saturn)
1. Planet in own or exaltation sign — BPHS 75.1 [S], BS 69.1 [V], PD 6.1 [V]; MT JP 7.59 [V] (no practical effect).
2. In kendra from Lagna — same. ALT also from Moon — PD 6.4 [V] (`mahapurusha_from_moon`).
3. Strong (balibhih / balayutaih) — BPHS 75.1, BS 69.1-2 [V]; coded as not combust (`mahapurusha_combust_gate`, interpretation).
4. ALT NOT joined with Sun/Moon — MS 4.7.4 [V] (`mahapurusha_luminary_conjunction_denies`).
5. ALT NOT aspected by malefics — BS 69.6 [V] (`mahapurusha_malefic_aspect_denies`); limb "aspected by benefics in enemy/debilitation sign or fallen from exaltation" NOT coded.
Tests: mahapurusha block + test_ruchaka_luminary_conjunction_option, test_ruchaka_malefic_aspect_option.

## 12 Budhaditya
1. Sun and Mercury in same sign — Raman [V]; classical conjunction result BJ 14.1 [V] (unnamed). BPHS 38 citation [SNF].
2. ALT orb <= 12° — UK 4.32 (translator numbering) [S] (`yuti_max_orb`).
3. ALT Mercury not too close to Sun — Raman [V] (`budhaditya_min_separation`).
Tests: budhaditya block + test_yuti_orb_budhaditya_and_chandra_mangala.

## 13 Chandra-Mangala
1. Moon and Mars same sign — Raman [V]; BJ 14.2 conjunction result [V] (unnamed).
2. ALT mutual aspect — Raman [V] (`chandra_mangala_mutual_aspect`). ALT orb — UK 4.32 [S] (`yuti_max_orb`).
Tests: chandra-mangala block + orb test.

## 14 Gaja-Kesari
1. Jupiter & Moon present.
2. Jupiter in kendra from Lagna OR Moon — BPHS 36.3 [V]. ALT Moon only, no further gates — PD 6.14 [V], Raman [V] (`gaja_kesari_mode`="phaladeepika").
3. Jupiter yuti/drishti with benefic — BPHS 36.3 [V]; Mercury with malefic not benefic — BPHS 34 [V]; Moon as benefic (`gk_moon_counts_as_benefic`).
4. NOT debilitated; NOT combust; NOT inimical sign — BPHS 36.4 [V] (`gk_enemy_sign_basis` guest|host|off — owner decision).
5. ALT JP 7.116 [V]: (Jupiter kendra from Moon) OR (Moon aspected by Venus, Jupiter AND Mercury); planets used not debilitated/combust (`gaja_kesari_mode`="jp").
6. Saravali 31.34-37 [V]: results of Jupiter+Moon in kendras, no new gate. ALT Moon not debilitated — no verse (`gk_reject_moon_debilitated`).
Tests: GK block + test_gk_jp_branch_a_and_combust, test_gk_jp_branch_b_trio_aspect.

## 15 Hara
1. From the 7th lord's sign: benefics in 4th, 9th and 8th — BPHS 36.35-36 [V]. All other texts [SNF].
Tests: hara block.

## 16 Kalanidhi
1. Jupiter in 2nd or 5th from Lagna — BPHS 36.31-32 [V], JP 7.158 [V].
2. Mercury AND Venus each yuti or drishti with Jupiter — BPHS 36.31-32 (`kalanidhi_link` yuti_or_drishti|yuti|drishti).
3. ALT OR Jupiter in a sign of Mercury/Venus — JP 7.158 [V] (`kalanidhi_link`="jp"). JP 7.159 results.
Tests: kalanidhi block + test_kalanidhi_jp_sign_of_venus.

## 17 Kalpadruma (Parijata chain)
1. Lagna lord L → dispositor D1 → D1's dispositor D2 → navamsa dispositor of D2 — BPHS 36.33-34 [V].
2. Each in kendra/kona from Lagna OR exalted — same. ALT own sign accepted — SJC [S] (`kalpadruma_accept_own`). Other texts [SNF].
Tests: kalpadruma block.

## 18 Kemadruma (formation → bhanga)
F1. Moon present.
F2. No Mars–Saturn in 2nd/12th from Moon (Sun excluded) — BPHS 37.11 [V], BJ 13.3 [V], SC 9.1.7 [V], Saravali 13.2 [V], HS 19.8 [V].
F3. No planet conjunct Moon — BPHS 37.11-13 [V], BJ 13.3 "graha-yute" [V].
F4. No planet (excl. Sun) in kendra from Lagna — BPHS 37.11-13 [V].
ALT-F5 independent formation: Moon in 1st/7th unaspected by Jupiter — JP 7.71 [V] (`kema_jp71_formation`).
ALT-F6 Jaimini formation: equal malefics in 2nd & 8th from Lagna or AL — JS 1.2.119 [S] (`kema_mode`="jaimini").
B1 ALT planet in kendra from Moon cancels — PD 6.5, HS 19.8, Saravali 13.2 [V] (`kema_kendra_from_moon_cancels`).
B2 ALT Moon in kendra cancels — BJ 13.3, SC 9.1.7 [V] (`kema_moon_in_kendra_cancels`); navamsa-kendra variant rejected by BJ 13.3.
B3 ALT any planet aspecting Moon cancels — Saravali 13.2 [V] (`kema_aspect_on_moon_cancels`).
B4 ALT Moon aspected by all planets cancels — MS 4.13.1 [V] (`kema_aspected_by_all_cancels`).
B5 ALT Moon in kendra aspected by Jupiter cancels — JP 7.80 [V] (`kema_jp_bhanga`; other JP 7.80 limbs already covered by F2-F4).
Tests: kemadruma block + test_kema_* (7 tests).

## 19 Lagnadhi
1. Benefics in 7th and 8th from Lagna (>=1) — BPHS 36.37 [V] (`lagnadhi_houses`).
2. None conjunct or aspected by a malefic — BPHS 36.37 [V].
3. ALT 6/7/8 + 4th free of malefics — JP 7.114 [V] (`lagnadhi_mode`="jp").
Tests: lagnadhi block + test_lagnadhi_jp_*.

## 20 Shakata (Jupiter-Moon)
1. Moon in 6th/8th/12th from Jupiter — PD 6.14 [V], Raman [V].
2. Cancelled if Moon in kendra from Lagna — PD 6.14, Raman (`shakata_lagna_kendra_cancels`).
3. Distinct Nabhasa Shakata (planets in 1st & 7th) — BPHS 35 [V], BJ 12.4 [V], MS 4.27.101.1 [V]: different yoga, not dispatched here.
Tests: shakata block.

## 21 Vesi / 22 Vasi / 23 Ubhayachari
1. Planets other than Moon (nodes excluded) in 2nd / 12th / both from the Sun — BPHS 38.1-4 [V], PD 6.8 [V], HS 19.9 [V], MS 4.14.1 [V].
2. Benefic vs malefic quality, dignified case king-like — JP 7.121-124 [V] (result detail, NOT coded as gate). HS 19.9 "3 or more" [S, unconfirmed] NOT coded.
Tests: vasi/ubhayachari blocks.

## 24 Vasumati
1. Benefics in upachayas (3/6/10/11) from Lagna or Moon — PD 6.19 [V], BJ 13.9 [V].
2. Count grades: all = strong (Lagna > Moon), two = moderate — BJ 13.9 [V], BPHS 37.6 (`vasumati_min_benefics`).
Tests: vasumati block.

## 25 Subhakartari
1. Benefics in 12th and 2nd from Lagna — BPHS 36.1 [V], PD 6.8 [V]. ALT pure (no others) (`subhakartari_pure`). Kartari concept JS (Rao note) [S].
Tests: subhakartari block.

## 26 Chandra Mouleeswara — Jupiter, Moon, Ketu together (BNN compilation) — primary [SNF]. Unverifiable.
## 27 Guru-Chandra — Jupiter & Moon same sign or 1/5/9 (BNN) — conjunction limb has BJ 14.2 result support [V]; trine limb [SNF]. Unverifiable (partial).
## 28 Chandratreya — Moon trine Mercury & Jupiter (Atri) — [SNF]. Unverifiable.
## 29 Gurumangala — Jupiter & Mars conjunct (BJ 14.3 result, unnamed [V]) OR mutual 7th (no text found). DB = conjunction only; code also mutual aspect → owner decision.

## Dead methods
_check_mahapurusha (now the single implementation), _check_budha_aditya (deleted), _check_guru_mangala (deleted), _check_dhana_lunar (see audit_A.md).

## Update 2026-10-23 IST (commits 18-20)
- Engine-wide 0.0° fix (commit 18): truthiness -> `is None` at 177 engine.py sites + tajika/yogas.py:370 + strengths/avasthas.py:153; static AST test.
- Pass 4 + red-team (commit 20): see progress_A_pass4.md. Corrections to the trees: Kalanidhi sign branch IS Arsha (BPHS 36.31), now default; Kemadruma Moon-in-kendra cancellation IS sourced (PD 6.5, BJ 13.3), option; GK gates sourced by BPHS 36.3 "nīcāstārigṛhairhīne". New options: kema_lagna_kendra_cancels, kema_conjunction_cancels, kema_all_four_kendras_cancels, kema_jb_13_15, lagnadhi_fixed_lagna_only, kalanidhi_link="ckn"/"strict", kalanidhi_sign_branch, moon_nature_mode, moon_ashtami_edge, moon_benefic_aspect_override, moon_is_benefic.
- Tests: 67/67 batch A; full suite 187 passed, 1 skipped, 1 deselected (pre-existing panchang failure).
