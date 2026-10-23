# Batch A audit: Pancha Mahapurusha + Chandra/Surya yogas

Repo audited: `/tmp/amain` @ `b797f46` (left unmodified; `git status` clean). Work copy: `/workspace/audit_A/repo` with 18 commits on top of b797f46.
Patches: `patches/0001…0018-*.patch` (one per fix, apply with `git am` in order), plus `patches/batch_A_combined.diff` (`git apply --check` passes cleanly on b797f46).
Tests: `tests/test_batch_A.py`, 35 constructed-chart tests. **35/35 pass on the patched copy; 28/35 fail on b797f46.** The 7 that also pass on the baseline are regression and negative guards.

Variant policy: by default the code follows the Arsha (BPHS) reading. Alternate readings are selected through `ctx["yoga_options"][key]` (helper `_opt`). The output only changes from the Arsha reading when an option is set.

## Source coverage (every listed source was searched)
| Source | Where searched | Result |
|---|---|---|
| BPHS (Santhanam) ch. 34, 36, 37, 38 | sanskritdocuments.org horaashaastraEng34-45; jyotishvidya.com ch36 | **Read.** Primary basis. |
| BPHS 75.1 (Mahapurusha) | web | **Secondary-verified only.** The sloka "svabhoccagata-kendrasthair balibhiś ca kujādibhiḥ" is quoted on secondary sites; I did not read the chapter itself. |
| Saravali (Kalyana Varma, Santhanam tr.) | astrojyoti.com saravalipage3; csu-lucknow e-book p14 (Sanskrit); vedicpupil.in ch. 13 | **Read ch. 13.1-9.** Sunapha/Anapha/Durudhara same as BPHS. Kemadruma (13.2) has an alternate reading: no Sunapha/Anapha/Durudhara, *and* no planets in kendras **from the Moon**, *and* Moon aspected by no planet. Translations disagree on "or" vs "and"; the Sanskrit "…kendragrahavarjitaḥ… samastagrahādṛṣṭe" reads conjunctively. GK at Saravali 31.34-37 is cited by vedicpupil, but **I did not read it**. |
| Phaladeepika (Subrahmanya Sastri) ch. 6 | siva.sh | **Read** vv. 1, 4, 5, 8, 14, 19. vedicpupil gives GK effects at 6.16; I did not read that verse. |
| Jataka Parijata (Subrahmanya Sastri) ch. 7 | scribd TOC; vedicpupil.in ch. 7 | **Partly read.** 7.59: Mahapurusha planets "strong, in moolatrikona/own/exaltation, in kendra". MT adds nothing in practice, because every MT sign of these five is also an own sign. 7.71: an alternate Kemadruma (Moon in 1st or 7th unaspected by Jupiter). 7.80: Kemadruma exceptions (Moon or Venus in a kendra aspected by Jupiter; Moon with benefics, or between malefics, aspected by Jupiter). 7.113 Adhi, 7.114-115 Lagnadhi, 7.116-117 GK (vedicpupil: kendra from Moon), 7.118-120 Amala, 7.121-124 Vesi/Vasi/Ubhayachari, 7.125-127 Subha/Asubha/Kartari, 7.158-159 Kalanidhi: these are **located from the TOC but the verse text was not read**. |
| Hora Sara (Prithuyasas, Santhanam) ch. 19 | siva.sh/horasara/19; archive.org full text | **Read 19.1-9.** 19.1: Sunapha/Anapha/Durudhara same as BPHS; Adhi counted "from the Moon **or the Lagna**" (alternate). 19.7: waning Moon weakens Sunapha etc. 19.8: Kemadruma when no planets in kendras from the Moon (alternate). 19.9: Vasi/Vesi/Ubhayachari, Moon excluded; the translator's parenthesis says "3 or more planets", and I have **not confirmed that in the Sanskrit**. |
| Raman, *300 Important Combinations* (1947 ed.) | archive.org | **Read.** This edition lacks Kalanidhi and Harihara. |
| JHora / PyJHora (software only, not an authority) | github naturalstupid/PyJHora README | **Listed only.** It implements gaja_kesari, kemadruma, kalaanidhi, kalpadruma, lagnaadhi, vasumati, subha/asubha and others; **I did not inspect its code.** Not used as a citation. |
| BNN / Atri (Chandra Mouleeswara, Guru-Chandra, Chandratreya) | web, archive.org | **Searched, not found.** Only modern secondary lists turned up. **Unverifiable.** |
| Gurumangala, Chandra-Mangala in BPHS | BPHS 36-38 | **Searched, not found** as named yogas. Chandra-Mangala comes only from Raman #6. Gurumangala: **no classical source found.** |

## Systemic findings
1. **Longitude 0.0° (start of Aries) is treated as "missing"** because the code uses `if not lon:`. In batch A this hits `_check_adj`, `_check_adj_with_subset`, `_is_strong`, `_is_weak`, adhi and the getters. Example: a Moon at 0°00' Aries gives a **false Kemadruma**. Fixed to `is None` in 0001 and the rewrites. The same pattern exists outside batch A.
2. **The Moon is always treated as benefic** (`NATURAL_BENEFICS`). BPHS 34 makes the Moon benefic only when waxing, and Mercury turns malefic when joined with malefics. Hora Sara 19.7 also says a waning Moon weakens Sunapha and the related yogas. I did not change this globally. GK applies the Mercury rule, and Amala and GK expose a switch for the Moon.
3. **Mahapurusha combustion** used fixed orbs and ignored `planetary_states` and the retrograde orbs (Mercury 12°, Venus 8°). The new `_combust_state` reads planetary states first and falls back to the retrograde orbs when a planet is retrograde.
4. **Shadowed duplicate definitions:** `_check_sunapha`, `_check_anapha` and `_check_durudhara` were each defined twice. Both copies behaved the same, and only the second was ever used, so I removed the first copy of each.
5. **Enemy sign:** `get_sign_relationship_for_planet` is host-centric. Under it, Jupiter is never in an enemy sign, because Mercury and Venus count Jupiter as neutral. That makes the BPHS GK condition meaningless. GK therefore uses the guest-centric view by default (the sign lord is one of Jupiter's natural enemies). **Owner decision needed.**

## Per-yoga spec, classification, fix
| # | Yoga | Arsha rule (source) | Alternates recorded | Engine before | Class | Fix / options |
|---|---|---|---|---|---|---|
| 1 | Adhi | Benefics in 6/7/8 from Moon; strength grades the result (BPHS 37.5) | Raman: one benefic suffices, 1/2/3 grade. Hora Sara 19.1: from Moon or Lagna. JP 7.113 not read | ≥1 benefic | **Correct** (+0.0 bug) | 0001 |
| 2 | Amala | Only benefic(s) in the 10th from Lagna or Moon (BPHS 36.5-6; PD 6.19) | JP 7.118-120 not read | required exactly one planet | **Discrepancy** | 0002; `amala_moon_as_benefic` |
| 3 | Anapha | Non-Sun planet in 12th from Moon (BPHS 37.7-10; PD 6.5; Saravali 13.1; HS 19.1) | nodes excluded (Raman) | same | **Correct** | 0016 dedupe |
| 4 | Asubha | Malefic in Lagna, OR malefics in both the 12th and 2nd (BPHS 36.1-2) | JP 7.125-127 not read | required all of 1st, 2nd and 12th | **Discrepancy** | 0003; `asubha_require_all` |
| 5–9 | Bhadra, Hamsa, Malavya, Ruchaka, Sasa | Strong planet in own or exaltation sign, in a kendra from Lagna (BPHS 75.1 [secondary]; PD 6.1; JP 7.59) | PD 6.4: also counted from the Moon. JP 7.59 adds MT (no effect) | signs and kendra correct; fixed-orb combust check; DB says Bhadra 7°, code uses 14° | **Discrepancy (minor)**; dead helper now used | 0004; `mahapurusha_combust_gate`, `mahapurusha_from_moon` |
| 10 | Budhaditya | Sun and Mercury in the same sign (Raman). The BPHS 38 citation is unverifiable | Raman: Mercury not within about 10° of the Sun | same sign | **Correct** (citation fixed); duplicate removed | 0005; `budhaditya_min_separation` |
| 11 | Chandra-Mangala | Moon and Mars conjunct (Raman #6; not in BPHS) | Raman's own view: mutual aspect also counts | conjunction | **Correct** (docs fixed) | 0006; `chandra_mangala_mutual_aspect` |
| 12 | Durudhara | Planets in both 2nd and 12th from Moon (BPHS 37.7-10) | Saravali 13.3: 180 permutations | same | **Correct** | 0016 |
| 13 | Gaja-Kesari | Jupiter in a kendra from Lagna OR Moon; joined or aspected by a benefic; not debilitated, combust or in an enemy sign (BPHS 36.3-4) | PD 6.14, Raman, JP 7.116 (vedicpupil): Jupiter in a kendra from the Moon only. Saravali 31.34-37 not read | from Moon only; no benefic link; no combust or enemy-sign check; rejected a debilitated Moon | **Discrepancy (major)** | 0007; `gaja_kesari_mode`, `gk_moon_counts_as_benefic`, `gk_enemy_sign_basis`, `gk_reject_moon_debilitated` |
| 14 | Hara | Benefics in the 4th, 9th and 8th from the 7th lord's sign (BPHS 36.35-36) | — | used the 10th lord and placed 7L/9L in kendra/kona | **Wrong logic** | 0008: `_check_hara_bphs` for "hara yoga". The old method still serves "guru gangadhara yoga" and "hara yoga (specific)" |
| 15 | Kalanidhi | Jupiter in the 2nd or 5th, joined or aspected by both Mercury and Venus (BPHS 36.31-32) | yuti vs drishti reading, Sanskrit unverified; JP 7.158-159 not read | accepted Jupiter merely in a Mercury or Venus sign; no aspect check | **Discrepancy** | 0009; `kalanidhi_link` |
| 16 | Kalpadruma | Chain A→B→C→D; each planet in a kendra or kona, or exalted (BPHS 36.33-34) | SJC adds own sign | accepted own and MT signs | **Discrepancy** | 0010; `kalpadruma_accept_own` |
| 17 | Kemadruma | Excluding the Sun: no planet conjunct the Moon, in the 2nd or 12th from it, or in a kendra from Lagna (BPHS 37.11-13) | PD 6.5 "some": planet in a kendra from the Moon. Saravali 13.2: also no kendra planets from the Moon and Moon unaspected. HS 19.8: kendras from the Moon. JP 7.71 and 7.80: variants and exceptions | Jupiter was the only planet checked for conjunction; the Sun counted in the kendra test; Moon-in-kendra cancelled; 0.0 false positive | **Discrepancy** | 0011; `kema_kendra_from_moon_cancels`, `kema_moon_in_kendra_cancels`. Saravali's aspect-on-Moon and the JP 7.80 exceptions are **recorded but not implemented** |
| 18 | Lagnadhi | Benefics in the 7th and 8th, free of malefic conjunction or aspect (BPHS 36.37) | Raman-style 6/7/8; JP 7.114-115 not read | used houses 6–8; no aspect check | **Discrepancy** | 0012; `lagnadhi_houses` |
| 19 | Shakata | Moon in the 6th, 8th or 12th from Jupiter, unless the Moon is in a kendra from Lagna (PD 6.14; Raman) | BPHS 35 Nabhasa Sakata is a different yoga | no cancellation; the DB rule held the Nabhasa definition | **Wrong DB/dispatch + Discrepancy** | 0013; `shakata_lagna_kendra_cancels` |
| 20 | Sunapha | Non-Sun planet in the 2nd from the Moon | as Anapha | same | **Correct** | 0016 |
| 21–23 | Vesi, Vasi, Ubhayachari | Non-Moon planet in the 2nd, 12th or both from the Sun (BPHS 38.1-4; PD 6.8; HS 19.9) | HS 19.9 translator: "3 or more" (unconfirmed); subha/papa split | logic correct; docs said "Sun with Moon/Rahu/Ketu" | **Correct** (docs wrong) | 0016 |
| 24 | Vasumati | All benefics in upachayas from Lagna or Moon (PD 6.19) | Raman: graded by count; BPHS 37.6 graded, from the Moon | counted from Lagna only | **Discrepancy** | 0014; `vasumati_min_benefics` |
| 25 | Subhakartari | Benefics in the 12th and 2nd (PD 6.8; BPHS 36.1) | old rule: no other planets allowed there | required every occupant benefic | **Discrepancy** | 0015; `subhakartari_pure` |
| 26 | Chandra Mouleeswara | Jupiter, Moon and Ketu together (BNN) | — | all in the same sign | **Unverifiable** | 0018 (0.0 fix) |
| 27 | Guru-Chandra | Jupiter and Moon in the same sign or 1/5/9 (BNN) | — | docs contradicted the code | **Unverifiable** (docs fixed) | 0018 |
| 28 | Chandratreya | Moon in trine to Mercury and Jupiter (Atri) | — | same; one dead statement | **Unverifiable** | 0018 |
| 29 | Gurumangala | Jupiter and Mars conjunct, or in mutual 7th aspect | — | DB rule says conjunction only | **Unverifiable**; mismatch flagged | none |

### Dead methods
| Method | Finding | Action |
|---|---|---|
| `_check_mahapurusha` | duplicated the five individual checks | made it the single implementation (0004) |
| `_check_budha_aditya` | duplicate | deleted (0005) |
| `_check_guru_mangala` | duplicate (conjunction only) | deleted (0017) |
| `_check_dhana_lunar` | the BPHS 37.6 rule, with an offset bug: it compared a 1-based house against [2,5,9,10] | fixed and graded 1/2/3 (0017); still not dispatched, so a DB entry is needed |

## Open items for owner
1. Basis for "enemy sign": guest-centric or host-centric.
2. Whether combustion should block Mahapurusha by default.
3. Kemadruma: whether to implement the Saravali 13.2 aspect-on-Moon condition and the JP 7.80 exceptions as options, and whether Moon-in-kendra should cancel by default.
4. Kalanidhi: yuti vs drishti; the Sanskrit is unverified.
5. BPHS 75.1 has been seen in secondary sources only. JP 7.113-127 and 7.158-159, Saravali 31.34-37 and PD 6.16 are located but not read.
6. Gurumangala: the DB rule and the code disagree.
7. The global Moon/Mercury benefic conditions, and the 0.0° pattern outside batch A.

## Update 2026-10-23 IST (commits 18-20)
- Engine-wide 0.0° fix (commit 18): truthiness -> `is None` at 177 engine.py sites + tajika/yogas.py:370 + strengths/avasthas.py:153; static AST test.
- Pass 4 + red-team (commit 20): see progress_A_pass4.md. Corrections to the trees: Kalanidhi sign branch IS Arsha (BPHS 36.31), now default; Kemadruma Moon-in-kendra cancellation IS sourced (PD 6.5, BJ 13.3), option; GK gates sourced by BPHS 36.3 "nīcāstārigṛhairhīne". New options: kema_lagna_kendra_cancels, kema_conjunction_cancels, kema_all_four_kendras_cancels, kema_jb_13_15, lagnadhi_fixed_lagna_only, kalanidhi_link="ckn"/"strict", kalanidhi_sign_branch, moon_nature_mode, moon_ashtami_edge, moon_benefic_aspect_override, moon_is_benefic.
- Tests: 67/67 batch A; full suite 187 passed, 1 skipped, 1 deselected (pre-existing panchang failure).
