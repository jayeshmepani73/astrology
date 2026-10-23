# Batch E — full decision trees (pass 2–3)

Conventions:
- [v] = verse text read this session (vedicpupil translation from the Sanskrit, or the cited site). UNV = not verified.
- ALT = alternate reading, exposed as `options={...}`. The default is Arsha (BPHS) or, where BPHS is silent, the verified classical text.
- "Joined" = same sign. "Aspected" = BPHS 26 graha drishti (`ASPECT_RULES`).
- Malefics: Sun, Mars, Saturn, Rahu, Ketu. Benefics: Jupiter, Venus, Mercury, Moon (no paksha split, project convention, flagged).
- **Strong** [BPHS 27.32–33 v; corroborated by PD 4.22–23 v] = total shadbala ≥ Sun 390, Moon 360, Mars 300, Mercury 420, Jupiter 390, Venus 330, Saturn 300 virupas (6.5/6/5/7/6.5/5.5/5 rupas).
  - Input: `planetary_states[p]["shadbala"]` (rupas) or `["shadbala_virupas"]`.
  - If missing → undecidable (the branch does not fire).
  - ALT `strength_mode="dignity"` (exalted/MT/own, not combust; labelled non-textual).
- No qualifier for retrograde, nakshatra/pada or avastha appears in any verse read for these yogas, except Jatakabharana 16.12–13 (nakshatra/pada arishta-bhanga). Where no text states a qualifier, the tree has no node for it.

## 1 Amitayu — BPHS 43.55 [v]
- AND, all of:
  - Lagna = Cancer
  - Moon AND Jupiter in the lagna
  - Mercury AND Venus in kendras
  - "other planets" (Sun, Mars, Saturn) in 3/6/11
- Nodes are not mentioned → not tested. No strength, combustion or bhanga in the text.
- Neighbour: 43.56 divine life (benefics in kendra/trikona, malefics in 3/6/11, 8th a benefic sign). Separate, not this yoga.
- Code: matches. Tests: test_amitayu_* (original file) and amitayu_negative_random.

## 2 Bhadra dosha — BPHS 85.1–2 [v]
- Birth in Vishti karana (karana numbers 8, 15, …, 57) → formed.
- 85.1: a good lagna or benefics do NOT nullify it → no bhanga node.
- ALT `bhadra_jupiter_cancel` (DB; unsourced).
- Tests: bhadra_vishti_formed; original file non-vishti test.

## 3 Daridra — BPHS 42 [v]
OR over the clauses below. Maraka = lords of the 2nd and 7th.

| Clause | Rule |
|---|---|
| 42.2 | L1 in 12th ∧ L12 in 1st ∧ (L1 ∨ L12 joined/aspected by a maraka) |
| 42.3 | same with the 6th |
| 42.4 | Ketu ∧ Moon in the lagna ∧ L1 in 8th ∧ maraka contact on L1 |
| 42.5 | L1 in 6/8/12 joined with a malefic ∧ (L2 in "ripu" ∨ L2 debilitated). Ripu = 6th house (default); ALT `daridra_42_5_ripu="enemy_sign"` |
| 42.6 | L1 joined with a trika lord ∧ (aspected by malefics ∨ with Saturn ∨ no benefic aspect) |
| 42.7 | L5 in 6th ∧ L9 in 12th ∧ aspected by a maraka |
| 42.8 | malefic (not L9/L10) in the lagna ∧ maraka contact |
| 42.9 | trika lord in sign S ∧ lord of S in a trika ∧ malefic contact on S |
| 42.10 | lord of the Moon's D9 sign joined with a maraka ∨ in 2/7 |
| 42.11 | L1 ∧ D9-lagna lord both in 6/8/12 ∧ maraka contact |
| 42.16 | Mars ∧ Saturn in the 2nd ∧ ¬Mercury aspect |
| 42.17 | Sun in the 2nd aspected by Saturn |

- 42.12–15 are dasha/general statements → not chart nodes.
- No bhanga verse in ch. 42.
- Other texts: Saravali / JP / Sarvartha Chintamani / Manasagari daridra lists were not merged (different yogas). PD 6.57 Daridra is yoga #10 below.
- Tests: one chart per clause where that clause alone fires, plus the enemy_sign option.

## 4–7 Pravrajya: Goluka = Moon, Hamsa = Jupiter, Shakti = Mars, Vibhuka = Venus (project labels; not found in texts)
1. Gate: ≥4 STRONG grahas in one sign [BPHS 79.2 v]. Nodes are excluded. BJ 15.1 and Saravali 20.1 agree on "four or more" [v].
   - ALT `pravrajya_kendra_trikona`: the group in a kendra/trikona [JP 15.15 v; PD 27.8 v].
2. Type = the highest-shadbala member of the strong set [BPHS 79.3 v]. A tie → several orders in their dashas [79.12–13 v] → `multiple_orders`.
3. Strongest combust → devoted but uninitiated → NOT formed [79.4 v; BJ 15.2 v].
   - 79.5: combust ones weak ∧ Sun strong → Sun's order. That is not one of these four yogas.
4. Strongest defeated in planetary war (`war_defeated`) → renunciation abandoned → NOT formed [79.10 v].
   - ALT `pravrajya_war_mode="bj_15_2"`: blocked only if also aspected by others [BJ 15.2 v].
   - Jatakabharana 14.6 [v]: if the birth-sign lord is defeated → falls away. Recorded.
5. Recorded alternates:
   - PD 27.2 [v]: some say the order follows the 10th lord when joined with the group. Not coded (needs a new type map).
   - Saravali 20.2–19 [v]: specific planet lists → subsumed by gate 1.
   - Raja yoga present → king-ascetic [Saravali 20.37, PD 27.7 v]: interpretation only.
6. Separate Saturn pravrajyas, now coded (no DB rows; wire if wanted):
   - `_check_shani_pravrajya`:
     - 79.6: Moon-sign lord unaspected by others ∧ aspected by Saturn [BJ 15.3 v; Saravali 20.23 v; PD 27.4 v]
     - 79.7: the same with the lord weak (BPHS 27)
     - 79.8: Moon in a Saturn drekkana ∨ a Saturn/Mars navamsha, aspected by Saturn [BJ 15.3; Saravali 20.22; PD 27.3 v]
     - Jatakabharana 14.3 reads "does NOT look at Saturn" (a contrary variant; recorded only).
   - `_check_tirthakrit`: 79.14 — Moon, Jupiter and lagna aspected by Saturn ∧ Jupiter in the 9th [BJ 15.4; JP 15.21/22; JB 14.5 v].
   - `_check_diksha_raja`: 79.15 — Saturn in the 9th unaspected [BJ 15.4; JP 15.23 v].

## 8 Gulika dosha — BPHS 25.62 [v], PD 25.8 [v]
- Gulika in the 1st → formed.
- 25.71: 10th is favourable → excluded.
- ALT `gulika_houses=(1,7)` adds BPHS 25.68 / PD 25.12 [v] (7th adverse).
- PD 25.30 [v]: lord of Gulika's sign strong in a kendra/trikona gives good results. Recorded as a possible bhanga; not coded, since no text states that it cancels the 1st-house result.

## 9 Muni ayu — BPHS 43.58 [v] + 6.45–47, 6.52–53
- AND, all of:
  - Jupiter in the lagna ∧ in Simhasanamsha (exactly 5 good vargas)
  - Mars Paravata (6)
  - Saturn Devaloka (7)
- Dashavarga D1/2/3/7/9/10/12/16/30/60.
- NOT if any of the three is combust or debilitated (6.53).
- ALT `muni_varga_count="at_least"`.

## 10–17 PD 6.57 bhava yogas [v]
| Yoga | House |
|---|---|
| Nihsva | 2 |
| Mriti | 3 |
| Kuhu | 4 |
| Pamara | 5 |
| Dushkriti | 7 |
| Nirbhagya | 9 |
| Duryoga | 10 |
| Daridra(PD) | 11 |

- Formed = (lord of H in 6/8/12) ∨ (H joined by a malefic) ∨ (H aspected by Sun/Mars/Saturn).
- ALT `pd_bhava_mode="lord_only"`; ALT `node_aspects`.
- No bhanga verse in 6.57–69 [v].
- Tests: for each of the 8 houses, four charts (lord-only, join-only, aspect-only, none).

## 18 Jaimini ayu — BPHS 43.33–49 [v]
1. Pairs: (L1, L8), (Saturn, Moon), (Lagna, Hora Lagna).
2. Table 43.36–38: mov+mov / fix+dual = Long; mov+fix / dual+dual = Medium; mov+dual / fix+fix = Short.
3. If the Moon is in the 1st or 7th → the Saturn/Moon pair decides (43.40).
4. Else majority; if all three differ → Lagna/HL (43.39).
5. Kakshya (43.47–50), default on, ALT `jaimini_kakshya=False`:
   - Decrease one step if Saturn is a yogahetu (in a deciding pair), unless Saturn is own/exalted/MT or Saturn's sign has malefic-only contact (translation literal; flagged).
   - Increase one step if Jupiter is in the 1st or 7th with benefic-only contact (43.48–49).
6. Formed if the final result is Long or Beyond-long.
- 43.41–46 year computation is not needed for the yes/no result.
- Tests: majority, all-differ → HL, Moon 1/7, increase, decrease.

## 19 Jaimini daridra
- Default (DB):
  - (a) Sun, Venus, Rahu or Mercury in the 12th from AL. This is now sourced to Jaimini Upadesa Sutra 1.3.7 (Sun/Rahu/Venus) and 1.3.9 (Mercury) [astrojyoti translation, Raman numbering; v]. Those sutras speak of loss/expense, not poverty as such. The DB's "1.2.34" is UNV.
  - (b) kendra lords from the karakamsa debilitated or in 6/8/12: UNV.
- JUS 1.3.6 [v]: planets in the 12th → expenditure exceeds income. 1.3.12: the same planets in the 11th → gain. Recorded.
- ALT `jaimini_daridra_mode="bphs_29_32"`: A7 in 6/8/12 from AL → "without wealth" [BPHS 29.32 v]. Arsha, but a different rule from the DB yoga. Kept as an option because the DB yoga is defined by its own rule.

## 20 Jaimini kemadruma
- DB rule: an equal number of malefics in the 2nd and 8th from AL; a benefic there cancels.
- Searched, not found: BPHS 29/30/37, JUS 1.3 (astrojyoti).
- BPHS 37.12 [v] is the Parashari Kemadruma (different). UNV.

## 21 Maheshwara
- 8th lord from the AK (secondary Jaimini literature). "Formed = dignified" is a project convention. UNV.

## 22 Parajata — BJ 5.6 [v]
- OR, any of:
  - ¬(Jupiter aspects the lagna ∧ the Moon)
  - Sun–Moon conjunction not aspected by Jupiter
  - Sun–Moon conjunction joined by a malefic
- ALT `parajata_mode="karakamsa"`: UNV.

## 23 Shrapit
- Saturn conjunct Rahu (modern; no classical source found).
- Fix: Saturn at 0.0° is no longer treated as missing.

## 24 Homeless — Suka Nadi rules 60/81 (UNV, not found)
- (a) Saturn with Ketu, OR (b) Rahu in the 4th with a malefic, aspected by Saturn.

## 25 Arishta-bhanga (kendra-shubha) — BPHS 10 [v]
- OR, any of:
  - 10.2: Mercury ∨ Jupiter ∨ Venus in a kendra
  - 10.3: strong Jupiter in the lagna
  - 10.4: strong L1 in a kendra
  - 10.5: (shukla ∧ night ∧ lagna aspected by benefics) ∨ (krishna ∧ day). Day = Sun in houses 7–12 (whole sign; flagged). ALT `arishta_bhanga_10_5=False`.
  - 10.7: Jupiter with Mars, or Jupiter aspects Mars
- 10.9 (malefics hemmed between benefics) is not coded: the hemming geometry is not defined.
- Not coded, recorded as ALT:
  - Sarvartha Chintamani 11.5 [v]: one of Jupiter/Venus/Mercury STRONG in a kendra, free of malefic aspect/association (a stricter 10.2).
  - Saravali 11–12, Jatakabharana 16, Sarvartha Chintamani 11 Moon-based bhangas [v].
  - Nakshatra branch: JB 16.12–13 (Moon in Ashvini/Krittika/Pushya, vargottama; Pushya pada 2–3 or Rohini pada 2 aspected by benefics).
- ALT `arishta_bhanga_mode="db_garga"`.

## 26 Shashta-varsha mrityu (death within 6 years)
- BPHS 9 has no such rule [v].
- Default `saravali_10_8` [v] (= Jatakabharana 15.17 [v]): Venus in Cancer/Leo aspected by Jupiter AND Mercury, each in 6/8/12.
- ALT `jp_4_44` [v]: Saturn in a Cancer navamsha aspected by the Moon ∧ L1 aspected by the Moon.
- ALT `db_garga` (UNV); ALT `any`.

## 27 Vimsati-dina mrityu
- DB rule: (Rahu in the lagna ∧ Moon in 6/9) ∨ (Rahu in the 4th ∧ Moon in a kendra).
- Searched, not found (no 20-day rule): BPHS 9–10, Saravali 10–12, BJ 6, JP 4, PD 13, Sarvartha Chintamani 10–12, Jatakabharana 15. UNV.

## 28 Kaal Sarp — modern (Raman *300 Combinations* App. I)
- All 7 grahas strictly inside the Rahu→Ketu arc OR the Ketu→Rahu arc.
- ALT `kaalsarp_mode="same_sign_breaks"` (Raman: a planet with a node makes it defunct).

## 29 Bahistree — Lomasa (not found)
- Moon aspects or occupies the 4th ∧ ≥2 malefics join/aspect the 10th.
- Cancelled by Jupiter on the 4th or the lagna. UNV.

## Texts searched, cumulative
- Read [v]: BPHS 1–97; Saravali 10, 11, 12, 20; BJ 5, 6, 15; JP 3, 4, 5, 11, 15; PD 4, 6, 13, 25, 27; Sarvartha Chintamani 3, 10, 11, 12; Jatakabharana 14, 15, 16, 17; Manasagari 4 (verses 1–60); Jaimini Upadesa Sutra 1.3.1–16 (astrojyoti).
- Searched, not found online: Uttara Kalamrita (no verse-level online text located), Hora Sara (same), Garga Hora, Lomasa Samhita, Suka Nadi, Bhrigu Nandi Nadi, Devala.
- Not read: Manasagari 4.61+.

---
## Pass 4 (2026-10-23 IST): citation fixes, wider source sweep, pluggable paksha

**Citation corrections.** vedicpupil chapter-page index ≠ book verse number.
- Saravali 10.7 → **10.8** everywhere. The option is now `saravali_10_8`; the old value is still accepted as an alias.
- JP 15.14/19/20/22 → 15.15/20/21/23.
- JB 15 six-year parallel: the verse number is unverified (page order is scrambled).
- Saravali 11 moon-bhangas: book numbers are 11.3–11.16.

**Sources swept** (occult list: /tmp/amain/tests/docs/sources/occult.md + occults/; library: /workspace/research/yoga_sources/index.md):
- **Hora Sara (Santhanam):**
  - 5.49: strong lagna lord in a kendra **or trikona** cancels arishta. This is an ALT to BPHS 10.4, which is kendra only.
  - 5.50: strong benefic in a kendra, not joined by the 8th lord.
  - 5.51: strong planet in 1/4/10, not with the Sun.
  - Coded as option `arishta_hora_sara`.
  - Ch.24 vv.50, 52–54 contain ascetic yogas outside the 4-planet scheme. Recorded, not coded.
- **Jataka Tattva** (Subrahmanya Sastri 1941, Prakirna/Navama Viveka pp.276–277; sutra numbers OCR-garbled ≈ M103–M114, unverified):
  - 4+ planets in one sign → recluse.
  - Number of strong planets = number of orders.
  - Planet-order list as in BJ.
  - Combust → reverence only.
  - Defeated in war → ousted.
  - **Saturn alone aspecting the Moon-sign lord → NOT admitted** (contradicts BPHS 79.6; agrees with JB 14.3).
  - Moon+Rahu in krura shashtyamsha or with Gulika → relinquishes.
  - Lagna lord and Saturn both weak → ascetic.
  - Tirthakrit is the same as BPHS 79.14.
  - The two bhangas are coded as option `pravrajya_jataka_tattva`. The krura-shashtyamsha half is not coded.
  - Kemadruma (Misra Viveka R84–86): definition only, no bhangas.
- **Garga Hora ch.1 v.7:** Jupiter in a sign of Mars (Aries/Scorpio) in the 2nd/6th/8th → death in the 6th year. This **verifies** the db_garga shashta rule; the label is now "Garga Hora 1.7".
- **Uttara Kalamrita (P.S. Sastri):** one remark says Jupiter in 6/8 from the Moon "gives rise to kemadruma". It sits in an Adhi-yoga discussion and is likely the translator's note, so it is not coded. Nothing on pravrajya, kaal sarp or shrapit in the text itself; the Sringeri chart remark is commentary.
- **Kaal Sarp and Shrapit:** searched, NOT FOUND in any of the ~30 library texts (BPHS, BJ, Saravali, PD, JP, HS, UK, Garga, Yavanajataka, Brihat Samhita, Prasna Marga, Bhavartha Ratnakara, Chandra Kala/Dhruva/Bhrigu Nandi/Saptarishi Nadi, Jataka Desha Marga, Shuka Jatakam, JUS/Raman). Both are confirmed non-classical and kept as DB/modern rules.
- **Manasagari, Sarvartha Chintamani, Tajika Neelakanthi, Chamatkara Chintamani:** only Hindi/Sanskrit OCR (unusable). Verse-level search there is incomplete, apart from what was read earlier on vedicpupil (SC 10–12, Manasagari 4.1–60).
- **Sage horas** (Vasishtha, Vyasa, Kashyapa, Atri, Saunaka, Chyavana, Bharadvaja, Devala, Brihaspati, Shukra, Shiva) and most Rishi Nadis: no accessible text found (see the index.md "Not found" list).

**Paksha** is now pluggable: `options["paksha_fn"](ctx)` → ctx["paksha"] → provisional fallback of elongation < 180° (to be replaced per /workspace/research/moon_paksha/). BPHS 10.5 uses it.

**Saravali 10.8 literal reading** (aspected by Jupiter AND Mercury) is astronomically impossible because Mercury can never aspect Venus. The benefic set is configurable via `saravali_10_8_benefics`; no reading has been invented.

Tests: 110 passed (5 new in test_batch_e_options.py).

---
## Pass 5 (2026-10-23 IST): completion pass

**Red-team E.md applied:**
- E-1 to E-8 and E-10 were confirmed; nothing to change.
- **E-3 pravrajya labels:** the result now carries `order`, taken from BPHS 79.2-3 [verified]. The orders are:

  | Planet | Order |
  |---|---|
  | Sun | tapasvi |
  | Moon | kapali |
  | Mars | raktavastra |
  | Mercury | ekadandi |
  | Jupiter | yati |
  | Venus | chakradhara |
  | Saturn | nirgranthika |

  It also carries `order_source` and `label_status` = "Interp.". None of BPHS 79, BJ 15, PD 27, JP 15, Jataka Tattva or Hora Sara 24 uses Goluka, Hamsa, Shakti or Vibhuka for pravrajya. The library grep shows Golaka and Vibhuka are Nabhasa yogas (BJ 12, JP Vol I), and Hamsa is a Mahapurusha yoga. The names are kept as DB keys only.
- **E-6:** the `daridra_42_5_ripu="enemy_sign"` option already exists.
- **E-9 Maheshwara:** the definition is from Raman, *Studies in Jaimini Astrology* §38 (secondary). No primary verse was found:
  - Abhyankar's JUS PDF has no OCR.
  - BPHS 44–48 on vedicpupil has no महेश्वर.
  - The verdict is changed to UNVERIFIED and the code is **not** called wrong.

**Moon nature:**
- `moon_nature_mode` defaults to "paksha", i.e. 0 ≤ e < 180 = benefic. This is final per moon_paksha/report.md.
- The other modes are "ashtami_90" (90–<270) and "ashtami_tithi" (84–<264).
- `moon_benefic_association` follows JP 2.10.
- The "provisional" wording has been removed.

**Strong:** q09 confirms the BPHS 27.32-33 / PD 4.22-23 shadbala default, which is already adopted.

**Pass-4 remainder, all coded with tests:**
- **SC 11.1 / 11.5 (strict) / 11.11:** option `arishta_sc_11`.
- **Moon bhangas (JB 16, Saravali 11/12 book numbers):** option `arishta_moon_bhanga`. Branches:
  - JB 16.2 / Sar 11.3
  - JB 16.3 / Sar 11.7
  - JB 16.9a / Sar 11.15
  - JB 16.9b and Sar 11.16 (the house sets differ, so they are separate branches)
  - JB 16.12 (nakshatra, vargottama)
  - JB 16.13 (Pushya pada 2/3 or Rohini pada 2, plus benefic aspect)
  - JB 16.14
  - Sar 12.3
  - Sar 12.13
  - Not coded: the "full" and Tripushkara halves of 16.12, which need definitions; and 16.11/16.15.
- **BPHS 10.9:** default ON (Arsha). "Hemmed" means benefics in both adjacent signs (Interp.). The nodes are excluded by default via `arishta_10_9_nodes=False`. With the nodes included the yoga is provably impossible: a hemmed malefic can only stand in house 6 or 8, and Rahu and Ketu are 6 signs apart.
- **PD 27.2:** option `pravrajya_pd_27_2`. If the 10th lord is in the group, the order is the 10th lord's.
- **PD 25.30:** Gulika's result now reports its sign lord's kendra/trikona position, strength, dignity and "favourable". Reading the verse's list as a conjunction is Interp. This does not cancel the dosha.
- **Hora Sara 24.50 / 24.52 / 24.53 / 24.54(OCR):** new `_check_hora_sara_sannyasa`, with no DB entry.
- **Jataka Tattva krura-shashtyamsha:** Moon+Rahu in one sign, both in malefic D60 parts → renunciation relinquished. The krura set comes from **Santhanam's translator table** to BPHS 6, because the verse names the deities but not their nature. Even signs are reversed per BPHS 6.40.

**Open questions dir:** q09 adopted. q10–q13 do not concern batch E.

**Tests:** 120/120 pass on the patch.
