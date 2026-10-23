# Vedic Matchmaking Rule Set (lossless) - Jayesh's MIT astrology engine

Built 2026-10-20 from /workspace/research/matchmaking/ only (README_index.txt, tables/, the five excerpt files, sources/piyushadhara_jainqq/, scan PNGs). No outside source was used. Machine-readable twin: `ruleset/` (see section 0.5). Reference implementation: `ruleset/engine_reference.py`; every expected value in section 6 was computed by it and checked against the hand trace.

## 0. Subject, mode, shape, assumptions

- **Subject**: compatibility of a boy (vara) and a girl (kanya) from Moon nakshatra + pada (plus optional Kuja inputs, mutual-love flag, navamsha-lord strength flags, name nakshatra).
- **Mode**: four independent systems evaluated in a fixed order, each returning its own RESULT: (A) Ashtakoota 36-point (Muhurta Chintamani 6.21-6.37 with Piyushadhara and Maniprabha), (B) Dashakoota / 10 poruthams (Kalaprakasika ch. XIII, with Raman antidotes optional), (C) Kuja dosha (Piyushadhara p242, Raman Muhurtha p98-100), (D) Prasna Marga XXI anukulya report. Owner decision D-4: `evaluate()` runs every system twice, WITH_CANCELLATIONS and WITHOUT_CANCELLATIONS, and returns `report_both_modes` with both results per system, `verdict_differs`, and `cancellations_fired` (id, tier, source). The end user chooses; schools and modes are never merged into one verdict (R-EN-01). `evaluate_single()` runs one explicit config for variant studies.
- **Shape**: RESULT(status="...", valid=true|false, computed_value=..., reason="..."). `valid=false` means input/config could not be evaluated; `valid=true` means the rule ran (pass or reject).
- **Evidence tiers**: T0 directly attested primary source (VQ, or TRANSCRIBED from a scan and re-verified); T1 necessary inference (numeric operationalization, e.g. endpoints, formulae); T2 secondary commentary/practice (commentator, quoted later authority, secondary web report); T3 engineering convention; T4 unresolved/contested.
- **Assumptions**: (a1) Moon nakshatra/pada are correct and sidereal (ayanamsha choice is outside the sources). (a2) 27-star scheme everywhere except where a rule names Abhijit (4-nadi, KP gotra, PM gotra). (a3) Rows = girl, columns = boy in every grid, as in the source CSVs and the Maniprabha printed tables (kanya rows, vara columns). (a4) A cancellation removes the dosha, not the lost points (CANCELLATION_RESTORES_POINTS=false). (a5) Inputs that sources require but do not define computably (navamsha-lord strength, mutual love, name nakshatra) are boolean / direct inputs; absent = false.

### 0.5 Files

| file | content |
|---|---|
| RULESET.md | this document |
| ruleset/rules.json, rules.csv | all 98 rules: id, section, evaluation order, rule, tier, citation, source label |
| ruleset/config_options.json, .csv; default_config.json | every named configuration option, allowed values, default, tier, basis |
| ruleset/grids.json | all grids as arrays (27x27 tara/yoni/gana/nadi, yoni SCAN_REREAD 27x27, 12x12 varna MC/Raman, vashya, graha-maitri DM and Maniprabha, bhakoot, 14x14 yoni x2, 7x7 graha-maitri x2, gana/vashya small tables, Dashakoota derived 27x27 and 12x12) |
| ruleset/tables/*.csv | the same grids as CSV + nakshatra_attributes.csv (27), pada_attributes_108.csv (108), rashi_attributes.csv (12) |
| ruleset/attributes.json | nakshatra, pada and rashi attributes + every list (friendships x3, hostile yonis x3, vedha, KP star-pair lists, same-star lists, bhakoot pair lists, PM gotra, Kuja tables, ...) |
| ruleset/conflicts.json, yoni_scan_check.json | owner conflicts, scan findings, source gaps |
| ruleset/tests.json | all test inputs, config overrides and full computed results |
| ruleset/validation_report.json | 32 automated checks (all pass): JSON parses, grid shapes 27x27/12x12/14x14/7x7, every source grid regenerated cell by cell from the cited rules and attributes, nadi zigzag = MC 6.34, etc. |
| ruleset/engine_reference.py, build.py, tests.py, gen_md.py, meta.py, conflicts_data.py, pseudocode.txt | reproducible build |

## 1. Numbered priorities (evaluation order) with justification

| # | step | justification |
|---|---|---|
| 1 | Input validation (VALIDATE_PERSON); name-nakshatra substitution for both if a birth star is unknown | nothing else is computable on bad input; Vasishtha forbids mixing janma and nama stars (R-IN-03) |
| 2 | Same star + same pada -> reject (Ashtakoota) | Narada/Vasishtha call it fatal; MC 6.36 allows a shared star only with pada-bheda; it pre-empts all scoring |
| 3 | Optional shared-star list (Jyotirnibandha / PM XXI.15) | a categorical prohibition, checked before points |
| 4 | Config support checks (Vashya scheme, unresolved Yoni cell) | refuse to fabricate missing tables |
| 5 | Compute eight koota points in MC order Varna, Vashya, Tara, Yoni, Graha-maitri, Gana, Bhakoot, Nadi | MC 6.21 order; independent of each other |
| 6 | Named overrides in order: nadi (MC 6.36, rajakoota) -> bhakoot (needs nadi clean) -> gana (6a MC 6.36, 6b Garga, 6c MC 6.33, 6d Atri) -> yoni -> graha-maitri (Vasishtha, MC 6.33) -> tara | nadi first because bhakoot parihara requires nadi-shuddhi (MC 6.32); gana parihara MC 6.36 is the most specific; the rest are independent |
| 7 | Nadi veto | Narada: ekanadi forbidden even with all gunas; Maniprabha: ekanadi destroys the other seven kootas |
| 8 | Bhakoot-or-graha-maitri gate | Maniprabha tatparya on MC 6.33: one of the two must hold |
| 9 | Total -> band (Maniprabha p174) or >18 rule | only after vetoes; bands depend on bhakoot quality |
| 10 | Low-score parihara override (optional) | Maniprabha mantavya; weakest, last |
| 11 | Dashakoota ten checks -> KP exception -> Raman antidotes -> count >= 5 | KP p76 order: checks, then the exception paragraph, then the five-of-ten rule |
| 12 | Kuja: per-person (house scheme, references, sign exceptions, conjunction) then pair (mutual cancel) | Raman p98-100 order: definition, exceptions, then 'both charts' cancellation |
| 13 | Prasna Marga report (chitta override first) | PM XXI.54: mutual love overrides every other item, so it is tested first |
| 14 | Top-level report_both_modes (D-4) | both modes per system + cancellations_fired with tiers; never merged |

## 2. Evidence table

| rule id | rule | tier | basis (citation; label) |
|---|---|---|---|
| R-IN-01 | Inputs per person: nakshatra 1..27 and pada 1..4 (closed); rashi derived = floor((gpada-1)/9)+1 with gpada=(n-1)*4+p; optional supplied rashi must agree | T1 | MC 6.36 pada/rashi relation (Piyushadhara p277 examples); 9 padas per rashi; Interp |
| R-IN-02 | Navamsha of Moon = ((gpada-1) mod 12)+1; its lord is the navamsha lord | T1 | Raman Muhurtha p87-88 worked example (Makha 2 -> Taurus, Satabhisha 2 -> Capricorn) reproduced; VQ example, Interp formula |
| R-IN-03 | Unknown birth star: use name-nakshatra for BOTH persons (also when only one is unknown); never mix janma and nama stars | T0 | Vasishtha via Piyushadhara p278 and Maniprabha p191: 'अज्ञातजन्मनां नृणां नामभे परिकल्पना ... व्यत्ययेन यदा योज्यं दंपत्योर्निधनप्रदम्'; VQ |
| R-IN-04 | Name syllable -> nakshatra table (Svarodaya shatapada chakra) is NOT in sources; engine accepts name_nakshatra as a direct input | T4 | Piyushadhara p278 refers to Svarodaya; table absent; gap |
| R-IN-05 | Abhijit = 4th pada of Uttara Ashadha + 1st pada of Shravana (needed only for 4/5-nadi and KP gotra) | T0 | Kalaprakasika p77 footnote; VQ |
| R-AK-00 | Eight kootas with points Varna 1, Vashya 2, Tara 3, Yoni 4, Graha-maitri 5, Gana 6, Bhakoot 7, Nadi 8; total 36 | T0 | MC 6.21; Daivajnamanohara via Piyushadhara p261; Maniprabha p174; VQ |
| R-AK-01 | Same star + same rashi + same pada -> reject | T0 | Narada 'एकर्क्षे चैकराशौ च विवाहः प्राणहानिदः', Vasishtha (Piyushadhara p277); MC 6.36 permits only with pada-bheda; VQ |
| R-AK-02 | Optional shared-star whitelist (Jyotirnibandha) or blacklist (PM XXI.15) | T0 | Jyotirnibandha via p278; PM XXI.15; VQ |
| R-AK-03 | Varna: 1 if boy's varna >= girl's (Brahmana>Kshatriya>Vaishya>Shudra) else 0 | T0 | MC 6.22 + Maniprabha p175 gloss; VQ |
| R-AK-04 | Varna scheme MC (Mina/Vrischika/Karka Br; Mesha/Simha/Dhanu Ks; Vrisha/Kanya/Makara Vai; Mithuna/Tula/Kumbha Sh) vs Raman/KP | T0 | MC 6.22; Raman Muhurtha p90; Kalaprakasika p77; VQ |
| R-AK-05 | Varna exception: boy's rashi-lord varna higher than girl's -> rashi varna ignored (planet varnas Ju,Ve Br; Su,Ma Ks; Mo Vai; Me Sh; Sa Chandala) | T0 | Maniprabha p175 + footnote (2); VQ (OCR) |
| R-AK-06 | Vashya points from Maniprabha 4x4 (kanya row, vara col) over MC classes | T0 | MC 6.23; Daivajnamanohara p262; Maniprabha p176-177 table (scan); TRANSCRIBED, scan-verified |
| R-AK-07 | Modern split-rashi Vashya: no primary source; option exists only to return config_unsupported | T4 | README 1.2 NOTE; gap |
| R-AK-08 | Tara: count inclusive both ways, remainder mod 9 in {3,5,7} bad; both good 3, one good 1.5, none 0 | T0 | MC 6.24; Daivajnamanohara p262; VQ |
| R-AK-09 | Yoni points 0/1/2/3/4 (mahavaira/vaira/svabhava/maitri/atimaitri) from 14x14 table | T0 verse / T4 for 4 asymmetric cells | MC 6.25-26; Daivajnamanohara p264; Maniprabha p179 table; TRANSCRIBED |
| R-AK-10 | Graha-maitri points from rashi lords: DM 5/4/3/1/0.5/0 vs Maniprabha table 5/4/3/2/1/0 | T4 (conflict) | Daivajnamanohara p265; Maniprabha p180-181 table+gloss (scan maitri.png); VQ vs TRANSCRIBED |
| R-AK-11 | Gana points (kanya,vara): DD6 DN4 DR2 ND5 NN6 NR1 RD0 RN0 RR6 | T0 | Piyushadhara p266 verse; Maniprabha p183 table + footnote (scan); VQ/TRANSCRIBED, scan-verified |
| R-AK-12 | Bhakoot: 6/8, 5/9, 2/12 -> 0, else 7 | T0 rule / T1 points | MC 6.31; README (table generated); VQ + Interp |
| R-AK-13 | Bhakoot sub-variant Jyotihprakasha: girl 5th/2nd from boy bad, 9th/12th good | T0 | Jyotihprakasha via Piyushadhara (README 1.7); VQ |
| R-AK-14 | Inimical 1/7 (Makara-Karka, Simha-Kumbha) and 4/10 pairs (Tula-Makara, Simha-Vrisha, Karka-Mesha, Mina-Mithuna, Kanya-Dhanu, Vrischika-Kumbha): flagged; scoring effect unstated | T4 | Piyushadhara p267; Maniprabha p184; VQ |
| R-AK-15 | Mitra-shadashtaka pairs treated good (optional) | T2 | Jaganmohana via p268; Maniprabha p184; VQ (OCR) |
| R-AK-16 | Nadi 3-scheme: same nadi 0, else 8; Madhya-Madhya 'death' | T0 | MC 6.34; VQ |
| R-AK-17 | Nadi 4-scheme (girl star with 3 padas in her rashi; count 28 stars from Krittika incl. Abhijit, zigzag) and 5-scheme (2 padas; from Mrigashira) | T0 rule / T1 zigzag operationalization | Garga p275; Narada (Ahalya 4, Panchala 5, 3 everywhere); VQ |
| R-AK-18 | Commentator: 3-nadi always checked; 4/5 additionally in Ahalya/Panchala (ADDITIONAL) vs literal replace (REPLACE) | T2 | Piyushadhara p275 discussion (Kashyapa); VQ |
| R-AK-19 | South of Godavari / Kshatriya etc.: side nadis (Adi, Antya) not blamed | T0 | Piyushadhara p276; VQ |
| R-AK-20 | Pada-wise nadi fallback (Vata,Pitta,Shleshma zigzag over 108 padas) | T0 rule / T1 sequence | Raman Muhurtha p92; VQ |
| R-AK-21 | Nadi dosha is a veto (ekanadi rejected even with all gunas; ekanadi destroys the other 7 kootas) | T0 | Narada (Jaganmohana) p275; Maniprabha p186 quote; VQ |
| R-AK-22 | MC 6.36: same rashi & different star, or same star & different rashi, -> no nadi and no gana dosha; same star same rashi different pada -> auspicious | T0 | MC 6.36; VQ |
| R-AK-23 | Tara dosha also void under MC 6.36 (upalakshana) | T2 | Piyushadhara p277; VQ |
| R-AK-24 | Rajakoota (same, 1/7, 4/10, 3/11 minus inimical pairs): 'no grahavaira, varna, nadi, gana dosha' (OPTIONAL, conflicts with R-AK-21) | T2 | verse in Maniprabha p184-185; VQ (OCR) |
| R-AK-25 | Bhakoot parihara (any one, nadi must be clean): same lord; friendly lords; navamsha lords friendly AND strong; both taras clean; girl's rashi vashya to boy's | T0 | MC 6.32; Maniprabha p186 gloss; VQ |
| R-AK-26 | Bhakoot parihara Garga count: of {grahamaitri, tara, rashi-vashya} 6/8 needs 3, 2/12 and 5/9 need 2 | T0 | Garga (Jyotirnibandha) via Piyushadhara p272 + 'सकलगुणसत्त्वमेव परिहारकम्'; VQ |
| R-AK-27 | Rashi-vashya relation: all but Simha are vashya to human signs (jalaja = bhakshya); all but Vrischika vashya to Simha; rest 'by usage' | T0 / T4 for 'usage' | MC 6.23 + Piyushadhara p262; VQ |
| R-AK-28 | MC 6.33: good bhakoot cancels lord enmity; lord friendship cancels bad bhakoot; at least one of the two must hold | T0 | MC 6.33; Maniprabha tatparya; VQ |
| R-AK-29 | Gana parihara MC 6.33: rashi-lords friendly AND (Piyushadhara) / OR (Maniprabha Hindi) navamsha lords friendly | T0 rule / T4 join | MC 6.33; Piyushadhara p272; Maniprabha p187; VQ |
| R-AK-30 | Gana parihara Garga: grahamaitri and rashi(bhakoot) both good | T0 | Garga via README 1.6; VQ |
| R-AK-31 | Gana parihara Atri: rashi-lords friendly OR navamsha lords friendly | T0 | Atri via README 1.6; VQ |
| R-AK-32 | Yoni parihara: if rashi (good bhakoot) and vashya exist, proceed | T0 rule / T1 operationalization | Piyushadhara p264; VQ |
| R-AK-33 | Graha-maitri parihara: navamsha lords friendly (Vasishtha; Raman p87) | T0 | Vasishtha via Maniprabha p182, Piyushadhara p270; Raman Muhurtha p87; VQ |
| R-AK-34 | Thresholds, good bhakoot: <16 censured; 16-20 middling; 20-30 good; 30-36 best. Bad bhakoot: <=20 censured; 20-25 middling; 25-30 good; 30+ best | T0 numbers / T1 endpoints | Maniprabha p174 verse + Hindi; VQ |
| R-AK-35 | Alternative threshold: more than half (>18) required | T2 | Maniprabha p174 vi.; VQ |
| R-AK-36 | Low total permitted if censured gana/bhakoot/nadi are cancelled (optional) | T2 | Maniprabha p190 mantavya; VQ (OCR) |
| R-AK-37 | Nadi remedy (only in extreme necessity): mrityunjaya japa, gold to brahmanas; bhakoot: gold dakshina | T0 (remedial, non-computational) | Maniprabha p189 (Guru); VQ |
| R-AK-38 | Varga koota (name letters; 5th varga enemy) optional | T0 | MC 6.37 + Piyushadhara p276-277; VQ |
| R-AK-39 | Nri-dura: groom's star 2nd from bride's bad unless rashi-lords and yoni friendly (Muhurta Martanda) | T2 | Maniprabha p190 vi.; VQ (OCR) |
| R-DK-00 | Ten checks; all counts from BRIDE's star to groom's inclusive; pass if at least five agree (closed); else 'be guided by omen' | T0 | Kalaprakasika p69, p76; VQ |
| R-DK-01 | Dina: tara (c-1) mod 9 +1; 2,4,6,8 good; 3,5,7 bad; 2nd paryaya only pada 1 of 3rd, pada 4 of 5th, pada 3 of 7th bad; 3rd paryaya no evil; 27th bad unless same sign; 22nd from either bad; listed good/bad star pairs | T0 / T4 for taras 1 and 9 | Kalaprakasika p69-71; VQ |
| R-DK-02 | Same janma star: excellent/neutral/avoid lists; quarter ordering rules | T0 / T4 internal contradiction | Kalaprakasika p71-72; VQ |
| R-DK-03 | Gana: same excellent; Deva-Manushya middling; Deva-Rakshasa very bad; Manushya-Rakshasa fatal; exception: bride's star beyond 14th from groom's | T0 | Kalaprakasika p72; VQ |
| R-DK-04 | Mahendra: c in {4,7,10,13,16,19,22,25} | T0 | Kalaprakasika p72; VQ |
| R-DK-05 | Stree-deergha: c > 13 (KP), > 7 (KP 'some'), > 15 (PM XXI.26) | T0 | Kalaprakasika p72; PM XXI.26; VQ |
| R-DK-06 | Yoni: same best; hostile list avoided; others neutral | T0 | Kalaprakasika p73; VQ |
| R-DK-07 | Rasi: groom 2nd fatal (good if groom's rashi even), 3rd misery, 4th poverty, 5th widowhood, 6th loss of sons (6 listed pairs good); converses good; 7th long happy life | T0 | Kalaprakasika p73-74; VQ |
| R-DK-08 | Rasyadhipati with KP friendships | T0 lists / T4 pass criterion, Saturn's friends | Kalaprakasika p74-75; VQ |
| R-DK-09 | Vasya: KP list; either direction | T0 | Kalaprakasika p75; VQ |
| R-DK-10 | Rajju: 5 groups; same group fails | T0 | Kalaprakasika p75; VQ |
| R-DK-11 | Vedha: 12 pairs + triple | T0 | Kalaprakasika p76; VQ |
| R-DK-12 | Exception: rajju, vedha, gana, rasi doshas ignored if lords same, friendly, or rashis 1/7 | T0 | Kalaprakasika p76; VQ |
| R-DK-13 | Raman antidotes (stree-deergha, graha maitri 1/7, rajju) - nadi antidote text truncated | T0 / T4 truncated | Raman Muhurtha p93; VQ |
| R-DK-14 | Dina and Rajju first in importance (optional strict mandatory flag) | T2 | Kalaprakasika p76; VQ |
| R-DK-15 | Star sex (KP p77): M+F excellent, otherwise no good; H&F, H&M, MM, FF middling (informational) | T0 | Kalaprakasika p77; VQ |
| R-DK-16 | Nakshatra gotra: 28 stars incl. Abhijit in 7 sets of 4; same set evil (informational) | T0 / T1 sequential order | Kalaprakasika p77; VQ |
| R-KJ-01 | Houses scheme A 1,12,4,7,8 (Lagna verse) vs B 2,12,4,7,8 (Kerala dhana verse) | T0 | Scheme A: anonymous verse "लग्ने व्यये च पाताले जामित्रे चाष्टमे कुजे" quoted in Govinda's Piyushadhara comm. on MC 6.7, p242 (NOT MC 6.7 mula, which is the bala-vidhava yoga and its ritual parihara; q11b); Scheme B: Raman Muhurtha p98; VQ |
| R-KJ-02 | Reckon from Lagna, Moon and Venus; strength Lagna < Moon < Venus | T0 | Raman Muhurtha p98-99; VQ |
| R-KJ-03 | Sign exceptions: 2nd Gemini/Virgo; 12th Taurus/Libra; 4th Aries/Scorpio; 7th Capricorn/Cancer; 8th Sag/Pisces; none in Aquarius/Leo | T0 | Raman Muhurtha p99-100; VQ |
| R-KJ-04 | Mars conjoined Jupiter or Moon cancels | T0 | Raman Muhurtha p100; VQ |
| R-KJ-05 | Dosha in both charts cancels | T0 | Raman Muhurtha p99; (BPHS secondary); VQ |
| R-KJ-06 | Benefic aspect cancellation (BPHS Stri-jataka 47-49) - SECONDARY only | T2 | futuresamachar.com article (README 3.4); secondary |
| R-KJ-07 | OPTION, off by default: Saturn in 7/1/5/8/10 cancels (Muhurta Ganapati 62) | T1 attributed, scan-unverified | transliteral.org z121231233143; q11b |
| R-KJ-08 | Note: sign exceptions of R-KJ-03 are attributed to Muhurta Ganapati 63; variants "धने मीने घटे चाष्टौ" / "वृषे जाये घटे रन्ध्रे" flagged | T1 attributed, scan-unverified | q11b |
| R-KJ-09 | OPTION, off by default: strong Jupiter/Venus in 1/7; Mars retrograde, debilitated, in enemy sign or combust (Muhurta Ganapati 64, 66) | T1 attributed, scan-unverified | q11b |
| R-KJ-10 | OPTION, off by default: rasi-lord friendship, same gana or high guna total cancels (Muhurta Ganapati 65) | T1 attributed, scan-unverified | q11b |
| R-PM-01 | 23 anukulyas; no units; core five Vasya, Mahendra, Yoni, Janma Rasi, Rasi lord (XXI.69); 8 most important (XXI.66) | T0 | PM XXI.2-3, 63-69; VQ |
| R-PM-02 | Rasi variants: Sarvasiddhi (boy 2-6 from girl reject), XXI.5 odd/even 6/8, Madhava, Brihaspati, XXI.8-10, Muhurta Sangraha (7-12 good, 6 madhyama, 4 conditional) | T0 | PM XXI.4-14; VQ |
| R-PM-03 | Rasi-yoni (bird/reptile/animal/human by sign) | T0 / T4 Capricorn listed twice | PM XXI.12-13; VQ |
| R-PM-04 | Same star permitted except 12 listed; same rashi diff star good; 2/12 at end of Cancer/Scorpio/Pisces reject | T0 / T1 'end' = last pada | PM XXI.15-16; VQ |
| R-PM-05 | Vasya list XXI.17 (direction notes XXI.17-18) | T0 | PM XXI.17-18; VQ |
| R-PM-06 | Rasyadhipa friendships XXI.19 (Vidyamadhaviya) vs XXI.20 Satyacharya table | T0 | PM XXI.19-20; VQ |
| R-PM-07 | Dina: avoid 3,6,7 (XXI.21) / 3,7 and 5 worse (XXI.22); 88th and 108th navamsha bad (XXI.23) | T0 / T4 count mode | PM XXI.21-23; VQ |
| R-PM-08 | Mahendra boy 4,7,10 from girl (XXI.24) vs girl 4th/7th from boy (XXI.25) | T0 / T4 direction | PM XXI.24-25; VQ |
| R-PM-09 | Streedeergha > 15 | T0 | PM XXI.26; VQ |
| R-PM-10 | Varna by star (cycles of 6 incl. anuloma/pratiloma) and grading | T0 | PM XXI.27-29; VQ |
| R-PM-11 | Yoni sex two schemes (XXI.30, XXI.31 with eunuch) | T0 | PM XXI.30-31; VQ |
| R-PM-12 | Gana grading and XXI.34 exceptions for Nara boy / Rakshasa girl | T0 | PM XXI.32-34; VQ |
| R-PM-13 | Gotra XXI.35-36 (6 gotras x 4; incomplete) | T0 / T4 incomplete | PM XXI.35-36; VQ |
| R-PM-14 | Pakshi XXI.37 (same bird good) | T0 | PM XXI.37; VQ |
| R-PM-15 | Mriga XXI.38-42 (26 animals listed for 27 stars: unmappable) | T4 | PM XXI.38-42; VQ |
| R-PM-16 | Vedha 5 divisions + vedha pairs; vedha prevails over vasya etc. | T0 | PM XXI.43-46; VQ |
| R-PM-17 | Bhuta XXI.47 / XXI.49 Sarvasiddhi | T0 / T4 overlap | PM XXI.47-49; VQ |
| R-PM-18 | Rajju 3x9 (=nadi groups); same group bad, middle worst | T0 | PM XXI.50; VQ |
| R-PM-19 | Vayas: groom 3x older good, 2x passable, few years sorrow, bride older bad | T0 / T4 gaps | PM XXI.51; VQ |
| R-PM-20 | Ashtakavarga bindus and kaksha (Sa,Ju,Ma,Su,Ve,Me,Mo,Lagna; 3deg45min each) | T0 | PM XXI.52-53; VQ |
| R-PM-21 | Chitta: mutual love overrides | T0 | PM XXI.54-55; VQ |
| R-PM-22 | Aya-vyaya (count x5 mod 7) | T0 | PM XXI.56-57; VQ |
| R-PM-23 | Rina XXI.58-60 (XXI.59 Chola only per some) | T0 / T4 | PM XXI.58-60; VQ |
| R-EN-01 | No merged verdict across systems; each reported with its own status | T3 | engineering convention (regional variants not merged); Interp |
| R-EN-02 | Points: every Ashtakoota result reports raw_total (no points restored) AND restored_total (cancelled nadi +8, cancelled bhakoot +7); bands use raw unless CANCELLATION_RESTORES_POINTS (owner D-4: report both) | T3; OWNER DECISION D-4 | sources say 'no dosha', not 'add gunas'; owner D-4; Interp |
| R-EN-03 | Dosha predicates: graha-maitri dosha = points < 3 and lords differ; gana dosha = exactly one Rakshasa; yoni dosha = 0; tara dosha = 0 | T1/T3 | operationalization; Interp |
| R-OW-01 | D-1: all cancellation/parihara options ON by default; a nadi cancelled by MC 6.36 (or rajakoota) counts as nadi-shuddhi for MC 6.32 bhakoot pariharas | T1 (owner decision) | Jayesh, 2026-10-20; owner |
| R-OW-04 | D-4: every match is evaluated in BOTH modes and returned side by side for every system: WITH_CANCELLATIONS (every cancellation/parihara/exception on, incl. rajakoota-cancels-nadi and Kuja benefic aspect, each fired cancellation listed with its tier) and WITHOUT_CANCELLATIONS (raw rules; no cancellation, parihara or exception, incl. MC 6.36, KP exception, Raman antidotes, Kuja sign exceptions, PM chitta override). End user chooses. All non-cancellation variant options stay configurable and apply to both modes | T1 (owner decision) | Jayesh, 2026-10-20 20:39 IST; owner |
| R-OW-02 | D-2: Graha Maitri default = Daivajnamanohara verse 5/4/3/1/0.5/0; Maniprabha table (2/1) and gloss (2/0) are options | T0 verse; owner choice | Daivajnamanohara via Piyushadhara p265; owner web sources T2; owner |
| R-OW-03 | D-3: Yoni symmetric, higher value: Ashva/Mesha=3, Ashva/Sarpa=2, Mahisha/Gaja=2 (both orders); Ashva/Simha=1 from scan | T2 (owner's secondary sources; not scan-verified) | Jayesh, 2026-10-20; owner |

### 2.1 Configuration options (regional variants as named options)

| option | values | default | tier | basis |
|---|---|---|---|---|
| MODE | ALL | ASHTAKOOTA | DASHAKOOTA | KUJA | PRASNA_MARGA | ALL | T3 | engine |
| VARNA_SCHEME | MC_6_22 | RAMAN_KALAPRAKASIKA | MC_6_22 | T0 | MC 6.22 vs Raman p90/KP p77 |
| VARNA_LORD_EXCEPTION | true | false | true | T0 | Maniprabha p175 |
| VASHYA_SCHEME | MC_MANIPRABHA_4X4 | MODERN_SPLIT(unsupported) | MC_MANIPRABHA_4X4 | T0/T4 | MC 6.23; modern split unsourced |
| GRAHA_MAITRI_SCHEME | DAIVAJNA_MANOHARA | MANIPRABHA_TABLE | MANIPRABHA_GLOSS | DAIVAJNA_MANOHARA | T0 verse; OWNER DECISION D-2 | owner chose the verse 1/0.5/0; Maniprabha table 2/1 and gloss 2/0 kept as non-default options; owner web sources = T2, not cited as primary |
| YONI_CELL_POLICY | AS_TRANSCRIBED | SCAN_REREAD | OWNER_DECISION_REQUIRED | SCAN_REREAD | T0 scan / T4 | base table before symmetry (Ashva/Simha = 1 from scan) |
| YONI_FORCE_SYMMETRY | USE_HIGHER | USE_LOWER | OFF (printed asymmetric values) | USE_HIGHER | T2; OWNER DECISION D-3 | owner: Ashva/Mesha=3, Ashva/Sarpa=2, Mahisha/Gaja=2 both ways; owner sources secondary |
| NADI_REGION | SARVADESHA_3 | AHALYA_4 | PANCHALA_5 | SARVADESHA_3 | T0 | Narada/Garga p275 |
| NADI_COMBINATION | ADDITIONAL | REPLACE | ADDITIONAL | T2 | Piyushadhara p275 |
| NADI5_INCLUDE_ABHIJIT | true | false | false | T4 | Garga silent for 5-nadi |
| NADI_GODAVARI_SOUTH | true | false | false | T0 | Piyushadhara p276 |
| NADI_PADA_FALLBACK | true | false | false | T0 | Raman p92 |
| NADI_DOSHA_IS_VETO | true | false | true | T0 | Narada p275 |
| NADI_CANCELLED_COUNTS_AS_CLEAN | true | false | true | T1; OWNER DECISION D-1 | owner: apply cancellations wherever applicable |
| RAJAKOOTA_CANCELS_NADI | true | false | true | T2; OWNER DECISION D-1 (conflicts with Narada veto, see open item) | Maniprabha p185 verse |
| BHAKOOT_SUBVARIANT | MC_6_31 | JYOTIHPRAKASHA | MC_6_31 | T0 | README 1.7 |
| BHAKOOT_INIMICAL_PAIRS_BAD | true | false | false | T4 | p267 |
| MITRA_SHADASHTAKA_GOOD | true | false | true | T2; OWNER DECISION D-1 | Jaganmohana p268 |
| BHAKOOT_PARIHARA_SCHEME | MC_6_32_ANY | GARGA_COUNT | NONE (forced in WITHOUT mode) | MC_6_32_ANY (WITH mode) | T0 | MC 6.32 / Garga p272 |
| BHAKOOT_LORD_FRIENDSHIP_TEST | MUTUAL_FRIENDS | ONE_FRIEND_NO_ENEMY | MUTUAL_FRIENDS | T4 | 'मैत्री' undefined |
| REQUIRE_BHAKOOT_OR_GRAHAMAITRI | true | false | true | T0 | Maniprabha on MC 6.33 |
| GANA_CANCELLATIONS | subset of GARGA, MC_6_33, ATRI, MC_6_36 | GARGA, MC_6_33, MC_6_36, ATRI | T0; OWNER DECISION D-1 | README 1.6 |
| MC_6_33_GANA_JOIN | AND | OR | AND | T4 | Piyushadhara AND vs Maniprabha OR |
| YONI_CANCELLATION | true | false | true | T0 | p264 |
| GM_CANCELLATIONS | subset of VASISHTHA_NAVAMSHA, MC_6_33_BHAKOOT | both | T0 | p270, MC 6.33 |
| TARA_VOID_MC_6_36 | true | false | true | T2 | Piyushadhara p277 |
| CANCELLATION_RESTORES_POINTS | true | false | false | T3; OWNER DECISION D-4 (both totals always reported) | band uses raw by default; restored_total always in computed_value |
| CANCELLATIONS_IMPLICIT | true | false (set by mode) | true in WITH, false in WITHOUT | T1; OWNER DECISION D-4 | gates rules that were always-on cancellations/exceptions: MC 6.36 nadi, varna lord exception, DK gana >14, PM chitta override, PM XXI.34 |
| EVALUATION_MODES | fixed: WITH_CANCELLATIONS and WITHOUT_CANCELLATIONS, both always returned | both | T1; OWNER DECISION D-4 | engine evaluate(); evaluate_single() runs one explicit config for variant studies |
| SAME_STAR_LIST | NONE | JYOTIRNIBANDHA | PRASNA_MARGA_XXI_15 | NONE | T0 | p278; PM XXI.15 |
| THRESHOLD_SCHEME | MANIPRABHA_BANDS | MORE_THAN_HALF_18 | MANIPRABHA_BANDS | T0/T2 | Maniprabha p174 |
| LOW_SCORE_PARIHARA_OVERRIDE | true | false | true | T2; OWNER DECISION D-1 | Maniprabha p190 |
| DK_STREE_DEERGHA | 13 | 7 | 15 | 13 | T0 | KP p72; PM XXI.26 |
| DK_DINA_TARA_1_9_PASS | true | false | false | T4 | KP silent |
| DK_YONI_HOSTILE_LIST | KALAPRAKASIKA | RAMAN | MC_MAHAVAIRA | KALAPRAKASIKA | T0 | KP p73; Raman p84 |
| DK_FRIENDSHIP | KALAPRAKASIKA | PM_XXI_19 | MC_6_27 | KALAPRAKASIKA | T0 | KP p74 |
| DK_LORD_FRIEND_TEST | MUTUAL_FRIENDS | EITHER_FRIEND | MUTUAL_FRIENDS | T4 | KP silent |
| DK_GANA_14_EXCEPTION | true | false | true | T0 | KP p72 |
| DK_KP_EXCEPTION | true | false | true | T0 | KP p76 |
| DK_RAMAN_ANTIDOTES | true | false | true | T0; OWNER DECISION D-1 | Raman p93 |
| DK_RAJJU_DINA_MANDATORY | true | false | false | T2 | KP p76 |
| DK_MIN_AGREEMENTS | 5 | 5 | T0 | KP p76 |
| KUJA_HOUSE_SCHEME | MC_PIYUSHADHARA_LAGNA_VERSE | KERALA_RAMAN_DHANA_VERSE | KERALA_RAMAN_DHANA_VERSE | T0 | p242 / Raman p98 |
| KUJA_REFERENCES | subset of LAGNA, MOON, VENUS | LAGNA, MOON, VENUS | T0 | Raman p98 |
| KUJA_SIGN_EXCEPTIONS | true | false | true | T0 | Raman p99-100 |
| KUJA_CONJUNCTION_CANCEL | true | false | true | T0 | Raman p100 |
| KUJA_MUTUAL_CANCEL | true | false | true | T0 | Raman p99 |
| KUJA_BENEFIC_ASPECT_CANCEL | true | false | true | T2; OWNER DECISION D-1 | secondary only (BPHS via web article) |
| PM_STREE_DEERGHA | 15 | 15 | T0 | PM XXI.26 |
| PM_DINA_COUNT_MODE | TARA_CYCLE | ABSOLUTE | TARA_CYCLE | T4 | PM XXI.21 |
| PM_RASI_AUTHORITY | SARVASIDDHI | MUHURTA_SANGRAHA | XXI_10 | SARVASIDDHI | T0 | PM XXI.4-14 |
| PM_FRIENDSHIP | PM_XXI_19 | MC_6_27 | PM_XXI_19 | T0 | PM XXI.19-20 |
| PM_BHUTA_SCHEME | XXI_47 | SARVASIDDHI_XXI_49 | XXI_47 | T0 | PM XXI.47-49 |
| PM_CHITTA_OVERRIDE | true | false | true | T0 | PM XXI.54 |
| PM_RINA_59_CHOLA_ONLY | true | false | true | T2 | PM XXI.59 notes |

## 3. Full pseudocode

```
# ===================== NAMED THRESHOLDS AND CONSTANTS =====================
SET NAKSHATRA_MIN TO 1                      # closed
SET NAKSHATRA_MAX TO 27                     # closed
SET PADA_MIN TO 1                           # closed
SET PADA_MAX TO 4                           # closed
SET PADAS_PER_RASHI TO 9
SET NAVAMSHA_CYCLE TO 12
SET TARA_CYCLE TO 9
SET TARA_BAD_REMAINDERS TO LIST(3, 5, 7)        # MC 6.24
SET TARA_POINTS_BOTH_GOOD TO 3
SET TARA_POINTS_ONE_GOOD TO 1.5
SET TARA_POINTS_NONE_GOOD TO 0
SET BHAKOOT_BAD_PAIRS TO SET_OF(PAIR(6,8), PAIR(5,9), PAIR(2,12))   # MC 6.31
SET BHAKOOT_GOOD_POINTS TO 7
SET BHAKOOT_BAD_POINTS TO 0
SET NADI_DIFFERENT_POINTS TO 8
SET NADI_SAME_POINTS TO 0
SET GM_PRESENT_MIN_POINTS TO 3              # T3: no enmity on either side
SET GARGA_NEED_SHADASHTAKA TO 3             # Garga via p272
SET GARGA_NEED_OTHER TO 2
SET GOOD_BHAKOOT_CENSURED_BELOW TO 16       # [0,16)  Maniprabha p174
SET GOOD_BHAKOOT_MADHYAMA_BELOW TO 20       # [16,20)
SET GOOD_BHAKOOT_UTTAMA_BELOW TO 30         # [20,30)  then [30,36]
SET BAD_BHAKOOT_CENSURED_AT_MOST TO 20      # [0,20]
SET BAD_BHAKOOT_MADHYAMA_BELOW TO 25        # (20,25)
SET BAD_BHAKOOT_UTTAMA_BELOW TO 30          # [25,30)  then [30,36]
SET MORE_THAN_HALF_MIN_EXCLUSIVE TO 18      # (18,36]
SET DK_MIN_AGREEMENTS TO 5                  # closed: >= 5   KP p76
SET DK_GANA_EXCEPTION_BEYOND TO 14          # open: count > 14  KP p72
SET MAHENDRA_COUNTS TO LIST(4,7,10,13,16,19,22,25)
SET DK_DINA_GOOD_TARAS TO LIST(2,4,6,8)
SET DK_DINA_BAD_TARAS TO LIST(3,5,7)
SET DK_PARYAYA2_BAD_PADA TO MAP(3 -> 1, 5 -> 4, 7 -> 3)
SET DK_VAINASIKA_COUNT TO 22
SET DK_LAST_COUNT TO 27
SET PM_NAVAMSHA_BAD_COUNTS TO LIST(88, 108)

# ===================== P1 INPUT VALIDATION =====================
FUNCTION VALIDATE_PERSON(person, label)
    IF person.nakshatra IS ABSENT OR person.pada IS ABSENT THEN
        RETURN RESULT(status=label+"_missing_star", valid=false, computed_value=NONE, reason="nakshatra or pada absent")
    END IF
    IF NOT IS_INTEGER(person.nakshatra) OR person.nakshatra < NAKSHATRA_MIN OR person.nakshatra > NAKSHATRA_MAX THEN
        RETURN RESULT(status=label+"_bad_nakshatra", valid=false, computed_value=person.nakshatra, reason="nakshatra must be integer in [1,27]")
    END IF
    IF NOT IS_INTEGER(person.pada) OR person.pada < PADA_MIN OR person.pada > PADA_MAX THEN
        RETURN RESULT(status=label+"_bad_pada", valid=false, computed_value=person.pada, reason="pada must be integer in [1,4]")
    END IF
    IF person.rashi IS PRESENT AND person.rashi NOT EQUAL DERIVE_RASHI(person.nakshatra, person.pada) THEN
        RETURN RESULT(status=label+"_rashi_inconsistent", valid=false, computed_value=person.rashi, reason="supplied rashi disagrees with nakshatra+pada")
    END IF
    RETURN RESULT(status="ok", valid=true, computed_value=NONE, reason=label+" valid")
END FUNCTION
# R-IN-03: if birth star unknown for either person, caller substitutes name_nakshatra for BOTH before calling.

# ===================== DERIVATION (selection) =====================
FUNCTION GLOBAL_PADA(n, p)          RETURN (n - 1) * 4 + p                          END FUNCTION
FUNCTION DERIVE_RASHI(n, p)         RETURN FLOOR((GLOBAL_PADA(n,p) - 1) / PADAS_PER_RASHI) + 1   END FUNCTION
FUNCTION DERIVE_NAVAMSHA(n, p)      RETURN ((GLOBAL_PADA(n,p) - 1) MOD NAVAMSHA_CYCLE) + 1       END FUNCTION
FUNCTION COUNT_INCLUSIVE(a, b, m)   RETURN ((b - a) MOD m) + 1                      END FUNCTION
FUNCTION PADAS_OF_STAR_IN_RASHI(n, p)
    RETURN number of q in 1..4 WITH DERIVE_RASHI(n,q) EQUAL DERIVE_RASHI(n,p)
END FUNCTION
FUNCTION IS_ABHIJIT(n, p)  RETURN (n = 21 AND p = 4) OR (n = 22 AND p = 1)   END FUNCTION
FUNCTION ZIGZAG(k, L)
    SET pos TO k MOD (2 * L)
    IF pos < L THEN RETURN pos + 1 ELSE RETURN 2 * L - pos END IF
END FUNCTION
FUNCTION NADI4_INDEX(n, p)   # list = Krittika..UttaraAshadha, Abhijit, Shravana..Revati, Ashvini, Bharani (28)
    RETURN ZIGZAG(position of (IF IS_ABHIJIT(n,p) THEN "Abhijit" ELSE STAR(n)) in STARS28_FROM_KRITTIKA, 4)
END FUNCTION
FUNCTION NADI5_INDEX(n, p, include_abhijit)   # list starts at Mrigashira
    RETURN ZIGZAG(position in STARS_FROM_MRIGASHIRA(include_abhijit), 5)
END FUNCTION
FUNCTION PADA_NADI(n, p)  RETURN ["Vata","Pitta","Shleshma","Shleshma","Pitta","Vata"][(GLOBAL_PADA(n,p) - 1) MOD 6]  END FUNCTION

FUNCTION DERIVE(boy, girl)
    SET d.B TO STAR(boy.nakshatra);  SET d.G TO STAR(girl.nakshatra)
    SET d.br TO RASHI(DERIVE_RASHI(boy.nakshatra, boy.pada)); SET d.gr TO RASHI(DERIVE_RASHI(girl.nakshatra, girl.pada))
    SET d.bl TO LORD(d.br); SET d.gl TO LORD(d.gr)
    SET d.bnav TO LORD(DERIVE_NAVAMSHA(boy...)); SET d.gnav TO LORD(DERIVE_NAVAMSHA(girl...))
    SET d.same_star TO boy.nakshatra = girl.nakshatra
    SET d.same_rashi TO d.br = d.gr
    SET d.same_pada TO d.same_star AND boy.pada = girl.pada
    SET d.c_gb TO COUNT_INCLUSIVE(girl.nakshatra, boy.nakshatra, 27)   # bride -> groom
    SET d.c_bg TO COUNT_INCLUSIVE(boy.nakshatra, girl.nakshatra, 27)
    SET d.r_gb TO COUNT_INCLUSIVE(index(d.gr), index(d.br), 12)
    SET d.r_bg TO COUNT_INCLUSIVE(index(d.br), index(d.gr), 12)
    SET d.mc636 TO (d.same_rashi AND NOT d.same_star) OR (d.same_star AND NOT d.same_rashi) OR (d.same_star AND d.same_rashi AND NOT d.same_pada)
    RETURN d
END FUNCTION

# ===================== ASHTAKOOTA: evaluation functions =====================
FUNCTION EVAL_VARNA(d, cfg)
    SET table TO IF cfg.VARNA_SCHEME = "MC_6_22" THEN VARNA_MC ELSE VARNA_RAMAN
    IF RANK(table[d.br]) <= RANK(table[d.gr]) THEN RETURN 1       # rank 1 = Brahmana
    ELSE IF cfg.VARNA_LORD_EXCEPTION AND RANK(PLANET_VARNA[d.bl]) < RANK(PLANET_VARNA[d.gl]) THEN
        RETURN 0 WITH FLAG "VARNA_LORD_EXCEPTION_APPLIED"         # rashi varna 'not to be considered'; points not restored (T3)
    ELSE RETURN 0
    END IF
END FUNCTION
FUNCTION EVAL_VASHYA(d, cfg)
    IF cfg.VASHYA_SCHEME NOT EQUAL "MC_MANIPRABHA_4X4" THEN RETURN UNSUPPORTED END IF
    RETURN VASHYA_POINTS[(CLASS[d.gr], CLASS[d.br])]               # (kanya, vara)
END FUNCTION
FUNCTION EVAL_TARA(d)
    SET good_gb TO (d.c_gb MOD TARA_CYCLE) NOT IN TARA_BAD_REMAINDERS
    SET good_bg TO (d.c_bg MOD TARA_CYCLE) NOT IN TARA_BAD_REMAINDERS
    IF good_gb AND good_bg THEN RETURN TARA_POINTS_BOTH_GOOD
    ELSE IF good_gb OR good_bg THEN RETURN TARA_POINTS_ONE_GOOD
    ELSE RETURN TARA_POINTS_NONE_GOOD
    END IF
END FUNCTION
FUNCTION EVAL_YONI(d, cfg)
    SET table TO IF cfg.YONI_CELL_POLICY = "AS_TRANSCRIBED" THEN YONI14_TRANSCRIBED ELSE YONI14_SCAN_REREAD
    SET symmetric_mode TO cfg.YONI_FORCE_SYMMETRY IN LIST("USE_HIGHER","USE_LOWER") AND cfg.YONI_CELL_POLICY NOT EQUAL "OWNER_DECISION_REQUIRED"
    IF symmetric_mode THEN
        SET table TO FORCE_SYMMETRY(table, cfg.YONI_FORCE_SYMMETRY)   # owner D-3: USE_HIGHER default
    ELSE
        # OFF: printed asymmetric values kept
    END IF
    SET hits_asym TO (YONI[d.G], YONI[d.B]) IN YONI_ASYMMETRIC_CELLS (either order)
    IF hits_asym AND NOT symmetric_mode AND cfg.YONI_CELL_POLICY = "OWNER_DECISION_REQUIRED" THEN RETURN UNRESOLVED END IF
    RETURN table[YONI[d.G]][YONI[d.B]]                              # row = girl yoni (orientation T4)
END FUNCTION
FUNCTION FORCE_SYMMETRY(table, mode)
    FOR EACH row yoni a, column yoni b
        IF PAIR(a,b) = PAIR("Mahisha","Gaja") in either order THEN SET out[a][b] TO 2        # owner D-3 (T2)
        ELSE IF mode = "USE_HIGHER" THEN SET out[a][b] TO MAX(table[a][b], table[b][a])  # Ashva/Mesha 3, Ashva/Sarpa 2
        ELSE SET out[a][b] TO MIN(table[a][b], table[b][a])                               # Ashva/Mesha 2, Ashva/Sarpa 1
        END IF
    END FOR
    RETURN out
END FUNCTION
FUNCTION EVAL_GRAHA_MAITRI(d, cfg)
    IF cfg.GRAHA_MAITRI_SCHEME = "DAIVAJNA_MANOHARA" THEN RETURN GM7_DM[d.gl][d.bl]          # owner D-2 default
    ELSE IF cfg.GRAHA_MAITRI_SCHEME = "MANIPRABHA_TABLE" THEN RETURN GM7_MANIPRABHA[d.gl][d.bl]
    ELSE IF cfg.GRAHA_MAITRI_SCHEME = "MANIPRABHA_GLOSS" THEN RETURN GLOSS_POINTS(relation pair)   # FF5 FN4 NN3 FE2 NE0 EE0; same lord 5
    ELSE RETURN UNSUPPORTED
    END IF
END FUNCTION
FUNCTION EVAL_GANA(d)  RETURN GANA_POINTS[(GANA[d.G], GANA[d.B])]  END FUNCTION   # (kanya, vara)
FUNCTION EVAL_BHAKOOT(d, cfg)
    SET bad TO PAIR(d.r_gb, d.r_bg) IN BHAKOOT_BAD_PAIRS
    IF bad AND cfg.BHAKOOT_SUBVARIANT = "JYOTIHPRAKASHA" AND PAIR(d.r_gb, d.r_bg) NOT EQUAL PAIR(6,8) THEN
        SET bad TO d.r_bg IN LIST(5, 2)                                 # girl 5th/2nd from boy bad; 9th/12th good
    END IF
    IF bad AND cfg.MITRA_SHADASHTAKA_GOOD AND PAIR(d.r_gb, d.r_bg) = PAIR(6,8) AND (d.gr,d.br) IN MITRA_SHADASHTAKA (either order) THEN
        SET bad TO false
    END IF
    SET inimical TO (d.gr,d.br) IN BHAKOOT_INIMICAL_1_7 + BHAKOOT_INIMICAL_4_10 (either order)
    IF inimical AND cfg.BHAKOOT_INIMICAL_PAIRS_BAD THEN SET bad TO true END IF
    IF bad THEN RETURN (BHAKOOT_BAD_POINTS, bad, inimical) ELSE RETURN (BHAKOOT_GOOD_POINTS, bad, inimical) END IF
END FUNCTION
FUNCTION EVAL_NADI(boy, girl, d, cfg)
    SET same TO NADI3[d.B] = NADI3[d.G]
    SET basis TO "NADI3"
    SET k TO PADAS_OF_STAR_IN_RASHI(girl.nakshatra, girl.pada)
    IF cfg.NADI_REGION = "AHALYA_4" AND k = 3 THEN
        SET s4 TO NADI4_INDEX(boy) = NADI4_INDEX(girl)
        IF cfg.NADI_COMBINATION = "REPLACE" THEN SET same TO s4 ELSE SET same TO same OR s4 END IF
        SET basis TO "NADI4"
    ELSE IF cfg.NADI_REGION = "PANCHALA_5" AND k = 2 THEN
        SET s5 TO NADI5_INDEX(boy, cfg.NADI5_INCLUDE_ABHIJIT) = NADI5_INDEX(girl, cfg.NADI5_INCLUDE_ABHIJIT)
        IF cfg.NADI_COMBINATION = "REPLACE" THEN SET same TO s5 ELSE SET same TO same OR s5 END IF
        SET basis TO "NADI5"
    ELSE IF cfg.NADI_REGION IN LIST("AHALYA_4","PANCHALA_5") AND k = 1 THEN
        FLAG "NADI_GIRL_STAR_1_PADA_IN_RASHI_UNCOVERED_FALLBACK_3"   # fallback: 3-nadi result kept
    ELSE
        # SARVADESHA_3 or region scheme not triggered: 3-nadi result kept
    END IF
    IF same AND cfg.NADI_GODAVARI_SOUTH AND basis = "NADI3" AND NADI3[d.B] NOT EQUAL "Madhya" THEN
        SET same TO false;  FLAG "GODAVARI_SIDE_NADI_NOT_BLAMED"
    END IF
    IF same AND cfg.NADI_PADA_FALLBACK AND PADA_NADI(boy) NOT EQUAL PADA_NADI(girl) THEN
        SET same TO false;  FLAG "RAMAN_PADA_NADI_FALLBACK"
    END IF
    IF same THEN RETURN NADI_SAME_POINTS ELSE RETURN NADI_DIFFERENT_POINTS END IF
END FUNCTION

# ---------- precomputed named booleans ----------
FUNCTION AK_BOOLEANS(d, k, cfg)       # k = koota points
    SET b.lords_same TO d.bl = d.gl
    SET b.lords_mutual_friends TO REL_MC(d.bl,d.gl) = "F" AND REL_MC(d.gl,d.bl) = "F"
    SET b.lords_loose_friends TO "E" NOT IN LIST(REL_MC(d.bl,d.gl), REL_MC(d.gl,d.bl)) AND "F" IN LIST(REL_MC(d.bl,d.gl), REL_MC(d.gl,d.bl))
    SET b.lords_friendly TO b.lords_same OR (IF cfg.BHAKOOT_LORD_FRIENDSHIP_TEST = "MUTUAL_FRIENDS" THEN b.lords_mutual_friends ELSE b.lords_loose_friends)
    SET b.nav_friendly TO d.bnav = d.gnav OR (REL_MC(d.bnav,d.gnav) = "F" AND REL_MC(d.gnav,d.bnav) = "F")
    SET b.nav_strong TO boy.navamsha_lord_strong = true AND girl.navamsha_lord_strong = true   # input; absent = false
    SET b.tara_clean TO k.tara = TARA_POINTS_BOTH_GOOD
    SET b.rashi_vashya TO (CLASS[d.br] = "Nara" AND d.gr NOT EQUAL "Simha") OR (d.br = "Simha" AND d.gr NOT EQUAL "Vrischika")
    SET b.gm_present TO k.grahamaitri >= GM_PRESENT_MIN_POINTS
    SET b.bhakoot_bad TO k.bhakoot_bad
    SET b.rajakoota TO NOT b.bhakoot_bad AND PAIR(d.r_gb, d.r_bg) IN SET_OF(PAIR(1,1), PAIR(7,7), PAIR(4,10), PAIR(3,11)) AND NOT k.bhakoot_inimical
    RETURN b
END FUNCTION

# ---------- named overrides (cancellations negating doshas) ----------
FUNCTION AK_OVERRIDES(d, k, b, cfg)
    SET dosha.nadi TO k.nadi = NADI_SAME_POINTS
    SET dosha.bhakoot TO b.bhakoot_bad
    SET dosha.gana TO (GANA[d.B] = "Rakshasa" AND NOT GANA[d.G] = "Rakshasa") OR (GANA[d.G] = "Rakshasa" AND NOT GANA[d.B] = "Rakshasa")
    SET dosha.yoni TO k.yoni = 0
    SET dosha.gm TO NOT b.gm_present AND NOT b.lords_same
    SET dosha.tara TO k.tara = TARA_POINTS_NONE_GOOD
    # O-1 NADI_CANCELLED_MC_6_36
    IF dosha.nadi AND d.mc636 AND cfg.CANCELLATIONS_IMPLICIT THEN SET dosha.nadi TO false; ADD "NADI_CANCELLED_MC_6_36"
    # O-2 NADI_CANCELLED_RAJAKOOTA (optional, conflicts with Narada)
    ELSE IF dosha.nadi AND cfg.RAJAKOOTA_CANCELS_NADI AND b.rajakoota THEN SET dosha.nadi TO false; ADD "NADI_CANCELLED_RAJAKOOTA"
    ELSE # no nadi override
    END IF
    SET nadi_clean TO k.nadi = NADI_DIFFERENT_POINTS OR (cfg.NADI_CANCELLED_COUNTS_AS_CLEAN AND NOT dosha.nadi)
    # O-3 BHAKOOT_CANCELLED (MC 6.32 any-one or Garga count); precondition nadi_clean
    IF dosha.bhakoot AND nadi_clean THEN
        IF cfg.BHAKOOT_PARIHARA_SCHEME = "MC_6_32_ANY" THEN
            IF b.lords_same OR b.lords_friendly OR (b.nav_friendly AND b.nav_strong) OR b.tara_clean OR b.rashi_vashya THEN
                SET dosha.bhakoot TO false; ADD "BHAKOOT_CANCELLED_MC_6_32:<reasons>"
            END IF
        ELSE IF cfg.BHAKOOT_PARIHARA_SCHEME = "GARGA_COUNT" THEN          # "NONE" (WITHOUT mode): no parihara
            SET count TO COUNT_TRUE(b.gm_present, b.tara_clean, b.rashi_vashya)
            SET need TO IF PAIR(d.r_gb, d.r_bg) = PAIR(6,8) THEN GARGA_NEED_SHADASHTAKA ELSE GARGA_NEED_OTHER
            IF count >= need THEN SET dosha.bhakoot TO false; ADD "BHAKOOT_CANCELLED_GARGA_<count>_OF_3" END IF
        END IF
    END IF
    # O-4 GANA (first matching enabled rule wins; order = priority 6a..6d)
    IF dosha.gana THEN
        IF "MC_6_36" IN cfg.GANA_CANCELLATIONS AND d.mc636 THEN SET dosha.gana TO false; ADD "GANA_CANCELLED_MC_6_36"
        ELSE IF "GARGA" IN cfg.GANA_CANCELLATIONS AND b.gm_present AND NOT b.bhakoot_bad THEN SET dosha.gana TO false; ADD "GANA_CANCELLED_GARGA"
        ELSE IF "MC_6_33" IN cfg.GANA_CANCELLATIONS AND JOIN(cfg.MC_6_33_GANA_JOIN, b.lords_friendly, b.nav_friendly) THEN SET dosha.gana TO false; ADD "GANA_CANCELLED_MC_6_33_<join>"
        ELSE IF "ATRI" IN cfg.GANA_CANCELLATIONS AND (b.lords_friendly OR b.nav_friendly) THEN SET dosha.gana TO false; ADD "GANA_CANCELLED_ATRI"
        ELSE # gana dosha stands
        END IF
    END IF
    # O-5 YONI_CANCELLED_P264
    IF dosha.yoni AND cfg.YONI_CANCELLATION AND NOT b.bhakoot_bad AND k.vashya > 0 THEN SET dosha.yoni TO false; ADD "YONI_CANCELLED_P264" END IF
    # O-6 GRAHA MAITRI
    IF dosha.gm THEN
        IF "VASISHTHA_NAVAMSHA" IN cfg.GM_CANCELLATIONS AND b.nav_friendly THEN SET dosha.gm TO false; ADD "GM_CANCELLED_VASISHTHA"
        ELSE IF "MC_6_33_BHAKOOT" IN cfg.GM_CANCELLATIONS AND NOT b.bhakoot_bad THEN SET dosha.gm TO false; ADD "GM_CANCELLED_MC_6_33"
        ELSE # stands
        END IF
    END IF
    # O-7 TARA_CANCELLED_MC_6_36
    IF dosha.tara AND cfg.TARA_VOID_MC_6_36 AND d.mc636 THEN SET dosha.tara TO false; ADD "TARA_CANCELLED_MC_6_36" END IF
    RETURN dosha
END FUNCTION

# ---------- comparison ----------
FUNCTION AK_BAND(total, bhakoot_bad, cfg)
    IF cfg.THRESHOLD_SCHEME = "MORE_THAN_HALF_18" THEN
        IF total > MORE_THAN_HALF_MIN_EXCLUSIVE THEN RETURN "ak_pass_more_than_half" ELSE RETURN "ak_censured_not_more_than_half" END IF
    ELSE IF NOT bhakoot_bad THEN
        IF total < GOOD_BHAKOOT_CENSURED_BELOW THEN RETURN "ak_censured_good_bhakoot"
        ELSE IF total < GOOD_BHAKOOT_MADHYAMA_BELOW THEN RETURN "ak_madhyama_good_bhakoot"
        ELSE IF total < GOOD_BHAKOOT_UTTAMA_BELOW THEN RETURN "ak_uttama_good_bhakoot"
        ELSE RETURN "ak_uttamottama_good_bhakoot"
        END IF
    ELSE
        IF total <= BAD_BHAKOOT_CENSURED_AT_MOST THEN RETURN "ak_censured_bad_bhakoot"
        ELSE IF total < BAD_BHAKOOT_MADHYAMA_BELOW THEN RETURN "ak_madhyama_bad_bhakoot"
        ELSE IF total < BAD_BHAKOOT_UTTAMA_BELOW THEN RETURN "ak_uttama_bad_bhakoot"
        ELSE RETURN "ak_uttamottama_bad_bhakoot"
        END IF
    END IF
END FUNCTION
# NOTE: band uses the RAW bhakoot (bad even if cancelled) because Maniprabha's bands are keyed to 'dushta bhakoot'.

FUNCTION ASHTAKOOTA(boy, girl, cfg)
    SET d TO DERIVE(boy, girl)
    IF d.same_pada THEN RETURN RESULT(status="ak_reject_same_star_same_pada", valid=true, computed_value=NONE, reason="Narada/Vasishtha p277") END IF
    IF d.same_star AND cfg.SAME_STAR_LIST = "JYOTIRNIBANDHA" AND d.G NOT IN JYOTIRNIBANDHA_SAME_STAR_OK THEN
        RETURN RESULT(status="ak_reject_same_star_not_in_list", valid=true, computed_value=NONE, reason="Jyotirnibandha p278")
    ELSE IF d.same_star AND cfg.SAME_STAR_LIST = "PRASNA_MARGA_XXI_15" AND d.G IN PM_SAME_STAR_FORBIDDEN THEN
        RETURN RESULT(status="ak_reject_same_star_pm_forbidden", valid=true, computed_value=NONE, reason="PM XXI.15")
    ELSE # continue
    END IF
    IF EVAL_VASHYA(d,cfg) = UNSUPPORTED THEN RETURN RESULT(status="ak_config_unsupported_vashya", valid=false, computed_value=cfg.VASHYA_SCHEME, reason="no source table") END IF
    IF EVAL_YONI(d,cfg) = UNRESOLVED THEN RETURN RESULT(status="ak_yoni_cell_unresolved", valid=false, computed_value=(YONI[d.G],YONI[d.B]), reason="asymmetric Yoni cell; owner decision") END IF
    SET k TO all eight EVAL_* results
    SET raw TO SUM(k)
    SET b TO AK_BOOLEANS(d, k, cfg)
    SET dosha TO AK_OVERRIDES(d, k, b, cfg)
    SET restored TO raw + (8 IF nadi cancelled) + (7 IF bhakoot cancelled)      # always reported (D-4)
    SET total TO (IF cfg.CANCELLATION_RESTORES_POINTS THEN restored ELSE raw)
    IF dosha.nadi AND cfg.NADI_DOSHA_IS_VETO THEN
        RETURN RESULT(status="ak_reject_nadi_dosha", valid=true, computed_value=total, reason="MC 6.34 + Narada p275")
    END IF
    IF cfg.REQUIRE_BHAKOOT_OR_GRAHAMAITRI AND dosha.bhakoot AND dosha.gm THEN
        RETURN RESULT(status="ak_reject_bhakoot_and_grahamaitri_both_bad", valid=true, computed_value=total, reason="Maniprabha on MC 6.33")
    END IF
    SET band TO AK_BAND(total, b.bhakoot_bad, cfg)
    IF band STARTS WITH "ak_censured" AND cfg.LOW_SCORE_PARIHARA_OVERRIDE AND overrides NOT EMPTY AND no dosha remains THEN
        RETURN RESULT(status="ak_censured_overridden_by_parihara", valid=true, computed_value=total, reason="Maniprabha mantavya")
    END IF
    RETURN RESULT(status=band, valid=true, computed_value=total, reason="Maniprabha p174 band")
END FUNCTION

# ===================== DASHAKOOTA (Kalaprakasika) =====================
FUNCTION DK_DINA(d, boy, cfg)
    SET tara TO ((d.c_gb - 1) MOD 9) + 1;  SET paryaya TO FLOOR((d.c_gb - 1) / 9) + 1
    IF d.c_gb = 1 THEN
        IF d.B IN KP_SAME_STAR_AVOID THEN SET ok TO false ELSE SET ok TO true END IF
    ELSE IF d.c_gb = DK_LAST_COUNT THEN SET ok TO d.same_rashi
    ELSE IF d.c_gb = DK_VAINASIKA_COUNT OR d.c_bg = DK_VAINASIKA_COUNT THEN SET ok TO false
    ELSE IF paryaya = 3 THEN SET ok TO true
    ELSE IF paryaya = 2 AND tara IN KEYS(DK_PARYAYA2_BAD_PADA) THEN SET ok TO boy.pada NOT EQUAL DK_PARYAYA2_BAD_PADA[tara]
    ELSE IF tara IN DK_DINA_GOOD_TARAS THEN SET ok TO true
    ELSE IF tara IN DK_DINA_BAD_TARAS THEN SET ok TO false
    ELSE SET ok TO cfg.DK_DINA_TARA_1_9_PASS             # taras 1, 9 unlisted (T4)
    END IF
    IF (d.B,d.G) IN KP_GOOD_PAIRS (either order) THEN SET ok TO true END IF   # p70 footnote: exception to 7th
    IF (d.B,d.G) IN KP_BAD_PAIRS (either order) THEN SET ok TO false END IF
    RETURN ok
END FUNCTION
FUNCTION DASHAKOOTA(boy, girl, cfg)
    SET d TO DERIVE(boy, girl)
    SET chk.dina TO DK_DINA(d, boy, cfg)
    IF GANA[d.B] = GANA[d.G] OR PAIR(GANA[d.B],GANA[d.G]) = PAIR("Deva","Manushya") in either order THEN SET chk.gana TO true
    ELSE IF cfg.DK_GANA_14_EXCEPTION AND d.c_bg > DK_GANA_EXCEPTION_BEYOND THEN SET chk.gana TO true
    ELSE SET chk.gana TO false
    END IF
    SET chk.mahendra TO d.c_gb IN MAHENDRA_COUNTS
    SET chk.stree_deergha TO d.c_gb > cfg.DK_STREE_DEERGHA          # open bound: 'beyond'
    SET chk.yoni TO (YONI[d.B],YONI[d.G]) NOT IN HOSTILE_LIST(cfg.DK_YONI_HOSTILE_LIST) (either order)
    IF d.r_gb = 1 THEN SET chk.rasi TO true
    ELSE IF d.r_gb = 2 THEN SET chk.rasi TO IS_EVEN_SIGN(d.br)
    ELSE IF d.r_gb = 6 THEN SET chk.rasi TO (d.gr,d.br) IN KP_RASI_6_GOOD_PAIRS
    ELSE IF d.r_gb IN LIST(3,4,5) THEN SET chk.rasi TO false
    ELSE SET chk.rasi TO true                                        # 7..12 converses and 7th
    END IF
    SET chk.rasyadhipati TO d.bl = d.gl OR FRIEND_TEST(cfg.DK_LORD_FRIEND_TEST, TABLE(cfg.DK_FRIENDSHIP), d.bl, d.gl)
    SET chk.vasya TO d.br IN KP_VASYA[d.gr] OR d.gr IN KP_VASYA[d.br]
    SET chk.rajju TO RAJJU5[d.B] NOT EQUAL RAJJU5[d.G]
    SET chk.vedha TO NOT VEDHA(d.B, d.G)
    IF cfg.DK_KP_EXCEPTION AND (d.bl = d.gl OR chk.rasyadhipati OR d.r_gb = 7) THEN
        FOR EACH x IN LIST(rajju, vedha, gana, rasi): IF NOT chk.x THEN SET chk.x TO true; ADD "KP_EXCEPTION_"+x END IF
    END IF
    IF cfg.DK_RAMAN_ANTIDOTES THEN
        IF NOT chk.stree_deergha AND chk.rasi AND chk.rasyadhipati THEN SET chk.stree_deergha TO true END IF
        IF NOT chk.rasyadhipati AND d.r_gb = 7 THEN SET chk.rasyadhipati TO true END IF
        IF NOT chk.rajju AND chk.rasyadhipati AND chk.rasi AND chk.dina AND chk.mahendra THEN SET chk.rajju TO true END IF
    END IF
    SET n TO COUNT(chk is true)
    IF cfg.DK_RAJJU_DINA_MANDATORY AND NOT (chk.rajju AND chk.dina) THEN
        RETURN RESULT(status="dk_reject_rajju_or_dina_missing", valid=true, computed_value=n, reason="KP p76 strict option")
    END IF
    IF n >= DK_MIN_AGREEMENTS THEN RETURN RESULT(status="dk_pass_min_agreements", valid=true, computed_value=n, reason="KP p76 at least five")
    ELSE RETURN RESULT(status="dk_refer_to_omen", valid=true, computed_value=n, reason="KP p76 fewer than five: be guided by omen")
    END IF
END FUNCTION

# ===================== KUJA =====================
FUNCTION KUJA_PERSON(person, cfg)
    IF person.kuja IS ABSENT THEN RETURN RESULT(status="kuja_input_missing", valid=false, computed_value=NONE, reason="kuja inputs absent") END IF
    IF person.kuja.mars_sign NOT IN RASHIS THEN RETURN RESULT(status="kuja_bad_mars_sign", valid=false, computed_value=person.kuja.mars_sign, reason="mars_sign invalid") END IF
    SET hits TO EMPTY
    FOR EACH ref IN cfg.KUJA_REFERENCES
        SET h TO person.kuja.house_from[ref]
        IF h IS ABSENT THEN CONTINUE
        ELSE IF NOT IS_INTEGER(h) OR h < 1 OR h > 12 THEN RETURN RESULT(status="kuja_bad_house", valid=false, computed_value=h, reason="house must be in [1,12]")
        ELSE IF h NOT IN KUJA_HOUSES[cfg.KUJA_HOUSE_SCHEME] THEN CONTINUE
        ELSE IF cfg.KUJA_SIGN_EXCEPTIONS AND mars_sign IN LIST("Kumbha","Simha") THEN CONTINUE
        ELSE IF cfg.KUJA_SIGN_EXCEPTIONS AND mars_sign IN KUJA_SIGN_EXEMPT[h] THEN CONTINUE
        ELSE ADD ref TO hits
        END IF
    END FOR
    IF hits IS EMPTY THEN RETURN RESULT(status="kuja_none", valid=true, computed_value=EMPTY, reason="no dosha house after exceptions") END IF
    IF cfg.KUJA_CONJUNCTION_CANCEL AND (person.kuja.conj_jupiter OR person.kuja.conj_moon) THEN
        RETURN RESULT(status="kuja_cancelled_conjunction", valid=true, computed_value=hits, reason="Raman p100")
    END IF
    IF cfg.KUJA_BENEFIC_ASPECT_CANCEL AND person.kuja.benefic_aspect THEN
        RETURN RESULT(status="kuja_cancelled_benefic_aspect", valid=true, computed_value=hits, reason="BPHS (secondary)")
    END IF
    RETURN RESULT(status="kuja_present", valid=true, computed_value=MAX strength of hits (Lagna 1 < Moon 2 < Venus 3), reason="Mars in dosha house")
END FUNCTION
FUNCTION KUJA_MATCH(boy, girl, cfg)
    SET kb TO KUJA_PERSON(boy, cfg); SET kg TO KUJA_PERSON(girl, cfg)
    IF NOT kb.valid OR NOT kg.valid THEN RETURN RESULT(status="kuja_not_evaluated", valid=false, computed_value=(kb.status,kg.status), reason="kuja input missing or malformed") END IF
    IF kb.status = "kuja_present" AND kg.status = "kuja_present" AND cfg.KUJA_MUTUAL_CANCEL THEN
        RETURN RESULT(status="kuja_cancelled_mutual", valid=true, computed_value=NONE, reason="Raman p99")
    ELSE IF kb.status = "kuja_present" AND kg.status = "kuja_present" THEN
        RETURN RESULT(status="kuja_present_both", valid=true, computed_value=(kb,kg), reason="dosha in both; mutual cancellation not applied")
    ELSE IF kb.status = "kuja_present" OR kg.status = "kuja_present" THEN
        RETURN RESULT(status="kuja_one_sided", valid=true, computed_value=(kb,kg), reason="dosha in one chart only")
    ELSE
        RETURN RESULT(status="kuja_clear", valid=true, computed_value=NONE, reason="no effective dosha")
    END IF
END FUNCTION

# ===================== PRASNA MARGA (graded report, no units) =====================
FUNCTION PRASNA_MARGA(boy, girl, cfg)
    IF cfg.PM_CHITTA_OVERRIDE AND cfg.CANCELLATIONS_IMPLICIT AND boy.mutual_love = true AND girl.mutual_love = true THEN
        RETURN RESULT(status="pm_accept_chitta_override", valid=true, computed_value=NONE, reason="PM XXI.54-55")
    END IF
    SET items TO grades for: rasi(cfg.PM_RASI_AUTHORITY), rasyadhipa(cfg.PM_FRIENDSHIP), vasya(PM list), dina(3,5,6,7 bad),
        navamsha_88_108, mahendra(4,7,10 boy-from-girl OR 4,7 girl-from-boy), stree_deergha(> PM_STREE_DEERGHA),
        varna(by star), yoni_sex_31, gana(+XXI.34 exception via stree_deergha, only IF cfg.CANCELLATIONS_IMPLICIT), pakshi, vedha, vedha_division,
        bhuta(cfg.PM_BHUTA_SCHEME), rajju_3x9, aya_vyaya
    SET core_ok TO COUNT of LIST(vasya, mahendra, rasi, rasyadhipa) graded "good"     # Yoni (animal) unmappable: gap
    IF core_ok = 4 THEN RETURN RESULT(status="pm_core_agree", valid=true, computed_value=items, reason="PM XXI.69 core items agree")
    ELSE RETURN RESULT(status="pm_core_incomplete", valid=true, computed_value=items, reason="PM XXI.69 a core item lacks")
    END IF
END FUNCTION

# ===================== TOP LEVEL (owner decision D-4: both modes) =====================
CONSTANT WITH_CANCELLATIONS = { CANCELLATIONS_IMPLICIT: true, VARNA_LORD_EXCEPTION: true, NADI_CANCELLED_COUNTS_AS_CLEAN: true,
    RAJAKOOTA_CANCELS_NADI: true, MITRA_SHADASHTAKA_GOOD: true, GANA_CANCELLATIONS: ["MC_6_36","GARGA","MC_6_33","ATRI"],
    YONI_CANCELLATION: true, GM_CANCELLATIONS: ["VASISHTHA_NAVAMSHA","MC_6_33_BHAKOOT"], TARA_VOID_MC_6_36: true,
    LOW_SCORE_PARIHARA_OVERRIDE: true, DK_GANA_14_EXCEPTION: true, DK_KP_EXCEPTION: true, DK_RAMAN_ANTIDOTES: true,
    KUJA_SIGN_EXCEPTIONS: true, KUJA_CONJUNCTION_CANCEL: true, KUJA_MUTUAL_CANCEL: true, KUJA_BENEFIC_ASPECT_CANCEL: true,
    PM_CHITTA_OVERRIDE: true }                         # BHAKOOT_PARIHARA_SCHEME: as configured (MC_6_32_ANY | GARGA_COUNT)
CONSTANT WITHOUT_CANCELLATIONS = every key above set to false / empty list, plus BHAKOOT_PARIHARA_SCHEME: "NONE"
CONSTANT CANCELLATION_TIERS = table label-prefix -> (tier, rule id)   # see engine CANCELLATION_TIERS / RULESET 7.5

FUNCTION EVALUATE_SINGLE(boy, girl, cfg)      # one explicit configuration (variant studies)
    SET vb TO VALIDATE_PERSON(boy, "boy")
    IF NOT vb.valid THEN RETURN vb END IF
    SET vg TO VALIDATE_PERSON(girl, "girl")
    IF NOT vg.valid THEN RETURN vg END IF
    IF cfg.MODE IN LIST("ALL","ASHTAKOOTA") THEN SET out.ashtakoota TO ASHTAKOOTA(boy, girl, cfg) END IF
    IF cfg.MODE IN LIST("ALL","DASHAKOOTA") THEN SET out.dashakoota TO DASHAKOOTA(boy, girl, cfg) END IF
    IF cfg.MODE IN LIST("ALL","KUJA") THEN SET out.kuja TO KUJA_MATCH(boy, girl, cfg) END IF
    IF cfg.MODE IN LIST("ALL","PRASNA_MARGA") THEN SET out.prasna_marga TO PRASNA_MARGA(boy, girl, cfg) END IF
    RETURN RESULT(status="report_only", valid=true, computed_value=out, reason="systems reported side by side; no merged verdict")
END FUNCTION

FUNCTION EVALUATE(boy, girl, cfg)             # D-4: what the end user receives
    SET w  TO EVALUATE_SINGLE(boy, girl, cfg OVERLAID WITH WITH_CANCELLATIONS)
    SET wo TO EVALUATE_SINGLE(boy, girl, cfg OVERLAID WITH WITHOUT_CANCELLATIONS)
    IF NOT w.valid THEN RETURN w END IF                                  # input errors identical in both modes
    FOR EACH system s IN w.computed_value
        SET systems[s] TO { with_cancellations: w[s], without_cancellations: wo[s], verdict_differs: w[s].status <> wo[s].status }
    END FOR
    SET fired TO for every override/exception label in w (AK overrides + MITRA_SHADASHTAKA + VARNA_LORD_EXCEPTION + LOW_SCORE override;
                 DK KP_EXCEPTION_*, RAMAN_*, gana >14; Kuja sign exceptions, conjunction, benefic aspect, mutual; PM chitta, XXI.34):
                 { system, id, tier = CANCELLATION_TIERS[id], source }
    RETURN RESULT(status="report_both_modes", valid=true,
                  computed_value={ systems, cancellations_fired: fired },
                  reason="D-4: both modes side by side; end user chooses; no merged verdict")
END FUNCTION
```

## 3.1 Tables used by the pseudocode (full, unrounded)

### Nakshatra attributes (27)

| idx | nakshatra | gana_MC6_29 | yoni_MC6_25 | sex_Raman_p82 | sex_Kalaprakasika_p77 | sex_PM_XXI_30 | sex_PM_XXI_31 | nadi3_MC6_34 | rajju5_KP | nadi4_index_Garga_if_not_Abhijit_pada | nadi5_index_Garga_no_Abhijit | nadi5_index_Garga_with_Abhijit | varna_PM_XXI_27 | pakshi_PM_XXI_37 | bhuta_PM_XXI_47 | gotra_KP_p77 | gotra_PM_XXI_35 | rina_varga_PM_XXI_60 | kp_same_star | jyotirnibandha_same_star_ok | pm_same_star_forbidden | padas_by_rashi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Ashvini | Deva | Ashva | M | M | M | M | Adi | Pada | 3 | 4 | 5 | Brahmana | Bharandha | Prithvi | Marichi | Marichi | 3 | neutral | False | False | p1:Mesha|p2:Mesha|p3:Mesha|p4:Mesha |
| 2 | Bharani | Manushya | Gaja | M | F | M | F | Madhya | Kati/Ooru | 4 | 5 | 5 | Kshatriya | Bharandha | Prithvi | Marichi | Vasishtha | 3 | avoid | False | True | p1:Mesha|p2:Mesha|p3:Mesha|p4:Mesha |
| 3 | Krittika | Rakshasa | Mesha | F | M | F | F | Antya | Nabhi/Udara | 1 | 5 | 4 | Vaishya | Bharandha | Prithvi | Marichi | Angirasa | 2 | neutral | False | False | p1:Mesha|p2:Vrishabha|p3:Vrishabha|p4:Vrishabha |
| 4 | Rohini | Manushya | Sarpa | M | M | F | M | Antya | Kantha | 2 | 4 | 3 | Shudra | Bharandha | Prithvi | Marichi | Atri | 2 | excellent | True | True | p1:Vrishabha|p2:Vrishabha|p3:Vrishabha|p4:Vrishabha |
| 5 | Mrigashira | Deva | Sarpa | F | H | F | E | Madhya | Shiro | 3 | 1 | 1 | Anuloma | Bharandha | Prithvi | Vasishtha | Pulaha | 2 | neutral | False | False | p1:Vrishabha|p2:Vrishabha|p3:Mithuna|p4:Mithuna |
| 6 | Ardra | Manushya | Shvana | F | F | F | F | Adi | Kantha | 4 | 2 | 2 | Pratiloma | Pingala | Jala | Vasishtha | UNMAPPED | 1 | excellent | True | True | p1:Mithuna|p2:Mithuna|p3:Mithuna|p4:Mithuna |
| 7 | Punarvasu | Deva | Marjara | F | M | F | M | Adi | Nabhi/Udara | 4 | 3 | 3 | Brahmana | Pingala | Jala | Vasishtha | Kratu | 3 | neutral | False | False | p1:Mithuna|p2:Mithuna|p3:Mithuna|p4:Karka |
| 8 | Pushya | Deva | Mesha | M | M | M | M | Madhya | Kati/Ooru | 3 | 4 | 4 | Kshatriya | Pingala | Jala | Vasishtha | UNMAPPED | 3 | neutral | True | True | p1:Karka|p2:Karka|p3:Karka|p4:Karka |
| 9 | Ashlesha | Rakshasa | Marjara | M | F | M | F | Antya | Pada | 2 | 5 | 5 | Vaishya | Pingala | Jala | Angiras | Vasishtha | 3 | avoid | False | True | p1:Karka|p2:Karka|p3:Karka|p4:Karka |
| 10 | Magha | Rakshasa | Mushaka | M | F | M | F | Antya | Pada | 1 | 5 | 5 | Shudra | Pingala | Jala | Angiras | Angirasa | 2 | excellent | True | True | p1:Simha|p2:Simha|p3:Simha|p4:Simha |
| 11 | PurvaPhalguni | Manushya | Mushaka | F | F | F | F | Madhya | Kati/Ooru | 1 | 4 | 4 | Anuloma | Pingala | Jala | Angiras | Marichi|Atri | 2 | neutral | False | False | p1:Simha|p2:Simha|p3:Simha|p4:Simha |
| 12 | UttaraPhalguni | Manushya | Go | M | F | M | F | Adi | Nabhi/Udara | 2 | 3 | 3 | Pratiloma | Kaka | Teja | Angiras | Pulaha | 2 | neutral | True | False | p1:Simha|p2:Kanya|p3:Kanya|p4:Kanya |
| 13 | Hasta | Deva | Mahisha | F | M | F | M | Adi | Kantha | 3 | 2 | 2 | Brahmana | Kaka | Teja | Atri | UNMAPPED | 1 | excellent | False | True | p1:Kanya|p2:Kanya|p3:Kanya|p4:Kanya |
| 14 | Chitra | Rakshasa | Vyaghra | F | F | F | F | Madhya | Shiro | 4 | 1 | 1 | Kshatriya | Kaka | Teja | Atri | Kratu | 3 | neutral | False | False | p1:Kanya|p2:Kanya|p3:Tula|p4:Tula |
| 15 | Swati | Deva | Mahisha | M | F | M | F | Antya | Kantha | 4 | 1 | 1 | Vaishya | Kaka | Teja | Atri | Marichi | 3 | avoid | False | False | p1:Tula|p2:Tula|p3:Tula|p4:Tula |
| 16 | Vishakha | Rakshasa | Vyaghra | M | F | M | F | Antya | Nabhi/Udara | 3 | 2 | 2 | Shudra | Kaka | Teja | Atri | Vasishtha | 3 | excellent | True | False | p1:Tula|p2:Tula|p3:Tula|p4:Vrischika |
| 17 | Anuradha | Deva | Mriga | F | M | F | M | Madhya | Kati/Ooru | 2 | 3 | 3 | Anuloma | Kaka | Vayu | Pulastya | Angirasa | 2 | neutral | False | False | p1:Vrischika|p2:Vrischika|p3:Vrischika|p4:Vrischika |
| 18 | Jyeshtha | Rakshasa | Mriga | M | F | M | F | Adi | Pada | 1 | 4 | 4 | Pratiloma | Kukkuta | Vayu | Pulastya | Atri | 2 | avoid | False | True | p1:Vrischika|p2:Vrischika|p3:Vrischika|p4:Vrischika |
| 19 | Mula | Rakshasa | Shvana | M | H | M | E | Adi | Pada | 1 | 5 | 5 | Brahmana | Kukkuta | Vayu | Pulastya | Pulaha | 2 | avoid | False | True | p1:Dhanu|p2:Dhanu|p3:Dhanu|p4:Dhanu |
| 20 | PurvaAshadha | Manushya | Vanara | M | F | M | F | Madhya | Kati/Ooru | 2 | 5 | 5 | Kshatriya | Kukkuta | Vayu | Pulastya | UNMAPPED | 1 | neutral | False | True | p1:Dhanu|p2:Dhanu|p3:Dhanu|p4:Dhanu |
| 21 | UttaraAshadha | Manushya | Nakula | M | F | F | F | Antya | Nabhi/Udara | 3 | 4 | 4 | Vaishya | Kukkuta | Vayu | Pulaha | Kratu | 1|3 | neutral | True | False | p1:Dhanu|p2:Makara|p3:Makara|p4:Makara |
| 22 | Shravana | Deva | Vanara | F | F | M | M | Antya | Kantha | 4 | 3 | 2 | Shudra | Kukkuta | Vayu | Pulaha | Vasishtha | 3 | excellent | True | False | p1:Makara|p2:Makara|p3:Makara|p4:Makara |
| 23 | Dhanishtha | Rakshasa | Simha | F | F | F | F | Madhya | Shiro | 3 | 2 | 1 | Anuloma | Mayura | Akasha | Pulaha | Angirasa | 2 | avoid | False | True | p1:Makara|p2:Makara|p3:Kumbha|p4:Kumbha |
| 24 | Shatabhisha | Rakshasa | Ashva | F | H | F | E | Adi | Kantha | 2 | 1 | 1 | Pratiloma | Mayura | Akasha | Kratu(OCR 'Grutha') | Atri | 2 | avoid | False | True | p1:Kumbha|p2:Kumbha|p3:Kumbha|p4:Kumbha |
| 25 | PurvaBhadrapada | Manushya | Simha | M | M | M | M | Adi | Nabhi/Udara | 1 | 1 | 2 | Brahmana | Mayura | Akasha | Kratu(OCR 'Grutha') | Pulaha | 2 | avoid | False | False | p1:Kumbha|p2:Kumbha|p3:Kumbha|p4:Mina |
| 26 | UttaraBhadrapada | Manushya | Go | F | M | M | M | Madhya | Kati/Ooru | 1 | 2 | 3 | Kshatriya | Mayura | Akasha | Kratu(OCR 'Grutha') | UNMAPPED | UNMAPPED | excellent | True | False | p1:Mina|p2:Mina|p3:Mina|p4:Mina |
| 27 | Revati | Deva | Gaja | F | M | F | F | Antya | Pada | 2 | 3 | 4 | Vaishya | Mayura | Akasha | Kratu(OCR 'Grutha') | Kratu | 3 | excellent | True | False | p1:Mina|p2:Mina|p3:Mina|p4:Mina |

Notes: gana/yoni/nadi3 MC 6.25-6.34 (VQ); rajju5 Kalaprakasika p75 (VQ); sex_Raman from Raman Muhurtha p82-83 (TRANSCRIBED from OCR; male-first table); KP/PM sex lists VQ. nadi4/nadi5 indices are Garga's zigzag (T1). Abhijit for 4-nadi: UttaraAshadha pada 4 and Shravana pada 1 take Abhijit's index (see pada table). gotra_PM: UNMAPPED = absent from XXI.35 (gap). Varna by star per PM XXI.27.

### Pada attributes (108)

| global_pada | nakshatra | pada | rashi | navamsha_sign | navamsha_lord | padas_of_star_in_this_rashi | abhijit | pada_nadi_Raman_p92 | nadi4_Garga | nadi5_no_abhijit | nadi5_with_abhijit |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Ashvini | 1 | Mesha | Mesha | Ma | 4 | False | Vata | 3 | 4 | 5 |
| 2 | Ashvini | 2 | Mesha | Vrishabha | Ve | 4 | False | Pitta | 3 | 4 | 5 |
| 3 | Ashvini | 3 | Mesha | Mithuna | Me | 4 | False | Shleshma | 3 | 4 | 5 |
| 4 | Ashvini | 4 | Mesha | Karka | Mo | 4 | False | Shleshma | 3 | 4 | 5 |
| 5 | Bharani | 1 | Mesha | Simha | Su | 4 | False | Pitta | 4 | 5 | 5 |
| 6 | Bharani | 2 | Mesha | Kanya | Me | 4 | False | Vata | 4 | 5 | 5 |
| 7 | Bharani | 3 | Mesha | Tula | Ve | 4 | False | Vata | 4 | 5 | 5 |
| 8 | Bharani | 4 | Mesha | Vrischika | Ma | 4 | False | Pitta | 4 | 5 | 5 |
| 9 | Krittika | 1 | Mesha | Dhanu | Ju | 1 | False | Shleshma | 1 | 5 | 4 |
| 10 | Krittika | 2 | Vrishabha | Makara | Sa | 3 | False | Shleshma | 1 | 5 | 4 |
| 11 | Krittika | 3 | Vrishabha | Kumbha | Sa | 3 | False | Pitta | 1 | 5 | 4 |
| 12 | Krittika | 4 | Vrishabha | Mina | Ju | 3 | False | Vata | 1 | 5 | 4 |
| 13 | Rohini | 1 | Vrishabha | Mesha | Ma | 4 | False | Vata | 2 | 4 | 3 |
| 14 | Rohini | 2 | Vrishabha | Vrishabha | Ve | 4 | False | Pitta | 2 | 4 | 3 |
| 15 | Rohini | 3 | Vrishabha | Mithuna | Me | 4 | False | Shleshma | 2 | 4 | 3 |
| 16 | Rohini | 4 | Vrishabha | Karka | Mo | 4 | False | Shleshma | 2 | 4 | 3 |
| 17 | Mrigashira | 1 | Vrishabha | Simha | Su | 2 | False | Pitta | 3 | 1 | 1 |
| 18 | Mrigashira | 2 | Vrishabha | Kanya | Me | 2 | False | Vata | 3 | 1 | 1 |
| 19 | Mrigashira | 3 | Mithuna | Tula | Ve | 2 | False | Vata | 3 | 1 | 1 |
| 20 | Mrigashira | 4 | Mithuna | Vrischika | Ma | 2 | False | Pitta | 3 | 1 | 1 |
| 21 | Ardra | 1 | Mithuna | Dhanu | Ju | 4 | False | Shleshma | 4 | 2 | 2 |
| 22 | Ardra | 2 | Mithuna | Makara | Sa | 4 | False | Shleshma | 4 | 2 | 2 |
| 23 | Ardra | 3 | Mithuna | Kumbha | Sa | 4 | False | Pitta | 4 | 2 | 2 |
| 24 | Ardra | 4 | Mithuna | Mina | Ju | 4 | False | Vata | 4 | 2 | 2 |
| 25 | Punarvasu | 1 | Mithuna | Mesha | Ma | 3 | False | Vata | 4 | 3 | 3 |
| 26 | Punarvasu | 2 | Mithuna | Vrishabha | Ve | 3 | False | Pitta | 4 | 3 | 3 |
| 27 | Punarvasu | 3 | Mithuna | Mithuna | Me | 3 | False | Shleshma | 4 | 3 | 3 |
| 28 | Punarvasu | 4 | Karka | Karka | Mo | 1 | False | Shleshma | 4 | 3 | 3 |
| 29 | Pushya | 1 | Karka | Simha | Su | 4 | False | Pitta | 3 | 4 | 4 |
| 30 | Pushya | 2 | Karka | Kanya | Me | 4 | False | Vata | 3 | 4 | 4 |
| 31 | Pushya | 3 | Karka | Tula | Ve | 4 | False | Vata | 3 | 4 | 4 |
| 32 | Pushya | 4 | Karka | Vrischika | Ma | 4 | False | Pitta | 3 | 4 | 4 |
| 33 | Ashlesha | 1 | Karka | Dhanu | Ju | 4 | False | Shleshma | 2 | 5 | 5 |
| 34 | Ashlesha | 2 | Karka | Makara | Sa | 4 | False | Shleshma | 2 | 5 | 5 |
| 35 | Ashlesha | 3 | Karka | Kumbha | Sa | 4 | False | Pitta | 2 | 5 | 5 |
| 36 | Ashlesha | 4 | Karka | Mina | Ju | 4 | False | Vata | 2 | 5 | 5 |
| 37 | Magha | 1 | Simha | Mesha | Ma | 4 | False | Vata | 1 | 5 | 5 |
| 38 | Magha | 2 | Simha | Vrishabha | Ve | 4 | False | Pitta | 1 | 5 | 5 |
| 39 | Magha | 3 | Simha | Mithuna | Me | 4 | False | Shleshma | 1 | 5 | 5 |
| 40 | Magha | 4 | Simha | Karka | Mo | 4 | False | Shleshma | 1 | 5 | 5 |
| 41 | PurvaPhalguni | 1 | Simha | Simha | Su | 4 | False | Pitta | 1 | 4 | 4 |
| 42 | PurvaPhalguni | 2 | Simha | Kanya | Me | 4 | False | Vata | 1 | 4 | 4 |
| 43 | PurvaPhalguni | 3 | Simha | Tula | Ve | 4 | False | Vata | 1 | 4 | 4 |
| 44 | PurvaPhalguni | 4 | Simha | Vrischika | Ma | 4 | False | Pitta | 1 | 4 | 4 |
| 45 | UttaraPhalguni | 1 | Simha | Dhanu | Ju | 1 | False | Shleshma | 2 | 3 | 3 |
| 46 | UttaraPhalguni | 2 | Kanya | Makara | Sa | 3 | False | Shleshma | 2 | 3 | 3 |
| 47 | UttaraPhalguni | 3 | Kanya | Kumbha | Sa | 3 | False | Pitta | 2 | 3 | 3 |
| 48 | UttaraPhalguni | 4 | Kanya | Mina | Ju | 3 | False | Vata | 2 | 3 | 3 |
| 49 | Hasta | 1 | Kanya | Mesha | Ma | 4 | False | Vata | 3 | 2 | 2 |
| 50 | Hasta | 2 | Kanya | Vrishabha | Ve | 4 | False | Pitta | 3 | 2 | 2 |
| 51 | Hasta | 3 | Kanya | Mithuna | Me | 4 | False | Shleshma | 3 | 2 | 2 |
| 52 | Hasta | 4 | Kanya | Karka | Mo | 4 | False | Shleshma | 3 | 2 | 2 |
| 53 | Chitra | 1 | Kanya | Simha | Su | 2 | False | Pitta | 4 | 1 | 1 |
| 54 | Chitra | 2 | Kanya | Kanya | Me | 2 | False | Vata | 4 | 1 | 1 |
| 55 | Chitra | 3 | Tula | Tula | Ve | 2 | False | Vata | 4 | 1 | 1 |
| 56 | Chitra | 4 | Tula | Vrischika | Ma | 2 | False | Pitta | 4 | 1 | 1 |
| 57 | Swati | 1 | Tula | Dhanu | Ju | 4 | False | Shleshma | 4 | 1 | 1 |
| 58 | Swati | 2 | Tula | Makara | Sa | 4 | False | Shleshma | 4 | 1 | 1 |
| 59 | Swati | 3 | Tula | Kumbha | Sa | 4 | False | Pitta | 4 | 1 | 1 |
| 60 | Swati | 4 | Tula | Mina | Ju | 4 | False | Vata | 4 | 1 | 1 |
| 61 | Vishakha | 1 | Tula | Mesha | Ma | 3 | False | Vata | 3 | 2 | 2 |
| 62 | Vishakha | 2 | Tula | Vrishabha | Ve | 3 | False | Pitta | 3 | 2 | 2 |
| 63 | Vishakha | 3 | Tula | Mithuna | Me | 3 | False | Shleshma | 3 | 2 | 2 |
| 64 | Vishakha | 4 | Vrischika | Karka | Mo | 1 | False | Shleshma | 3 | 2 | 2 |
| 65 | Anuradha | 1 | Vrischika | Simha | Su | 4 | False | Pitta | 2 | 3 | 3 |
| 66 | Anuradha | 2 | Vrischika | Kanya | Me | 4 | False | Vata | 2 | 3 | 3 |
| 67 | Anuradha | 3 | Vrischika | Tula | Ve | 4 | False | Vata | 2 | 3 | 3 |
| 68 | Anuradha | 4 | Vrischika | Vrischika | Ma | 4 | False | Pitta | 2 | 3 | 3 |
| 69 | Jyeshtha | 1 | Vrischika | Dhanu | Ju | 4 | False | Shleshma | 1 | 4 | 4 |
| 70 | Jyeshtha | 2 | Vrischika | Makara | Sa | 4 | False | Shleshma | 1 | 4 | 4 |
| 71 | Jyeshtha | 3 | Vrischika | Kumbha | Sa | 4 | False | Pitta | 1 | 4 | 4 |
| 72 | Jyeshtha | 4 | Vrischika | Mina | Ju | 4 | False | Vata | 1 | 4 | 4 |
| 73 | Mula | 1 | Dhanu | Mesha | Ma | 4 | False | Vata | 1 | 5 | 5 |
| 74 | Mula | 2 | Dhanu | Vrishabha | Ve | 4 | False | Pitta | 1 | 5 | 5 |
| 75 | Mula | 3 | Dhanu | Mithuna | Me | 4 | False | Shleshma | 1 | 5 | 5 |
| 76 | Mula | 4 | Dhanu | Karka | Mo | 4 | False | Shleshma | 1 | 5 | 5 |
| 77 | PurvaAshadha | 1 | Dhanu | Simha | Su | 4 | False | Pitta | 2 | 5 | 5 |
| 78 | PurvaAshadha | 2 | Dhanu | Kanya | Me | 4 | False | Vata | 2 | 5 | 5 |
| 79 | PurvaAshadha | 3 | Dhanu | Tula | Ve | 4 | False | Vata | 2 | 5 | 5 |
| 80 | PurvaAshadha | 4 | Dhanu | Vrischika | Ma | 4 | False | Pitta | 2 | 5 | 5 |
| 81 | UttaraAshadha | 1 | Dhanu | Dhanu | Ju | 1 | False | Shleshma | 3 | 4 | 4 |
| 82 | UttaraAshadha | 2 | Makara | Makara | Sa | 3 | False | Shleshma | 3 | 4 | 4 |
| 83 | UttaraAshadha | 3 | Makara | Kumbha | Sa | 3 | False | Pitta | 3 | 4 | 4 |
| 84 | UttaraAshadha | 4 | Makara | Mina | Ju | 3 | True | Vata | 4 | 4 | 3 |
| 85 | Shravana | 1 | Makara | Mesha | Ma | 4 | True | Vata | 4 | 3 | 3 |
| 86 | Shravana | 2 | Makara | Vrishabha | Ve | 4 | False | Pitta | 4 | 3 | 2 |
| 87 | Shravana | 3 | Makara | Mithuna | Me | 4 | False | Shleshma | 4 | 3 | 2 |
| 88 | Shravana | 4 | Makara | Karka | Mo | 4 | False | Shleshma | 4 | 3 | 2 |
| 89 | Dhanishtha | 1 | Makara | Simha | Su | 2 | False | Pitta | 3 | 2 | 1 |
| 90 | Dhanishtha | 2 | Makara | Kanya | Me | 2 | False | Vata | 3 | 2 | 1 |
| 91 | Dhanishtha | 3 | Kumbha | Tula | Ve | 2 | False | Vata | 3 | 2 | 1 |
| 92 | Dhanishtha | 4 | Kumbha | Vrischika | Ma | 2 | False | Pitta | 3 | 2 | 1 |
| 93 | Shatabhisha | 1 | Kumbha | Dhanu | Ju | 4 | False | Shleshma | 2 | 1 | 1 |
| 94 | Shatabhisha | 2 | Kumbha | Makara | Sa | 4 | False | Shleshma | 2 | 1 | 1 |
| 95 | Shatabhisha | 3 | Kumbha | Kumbha | Sa | 4 | False | Pitta | 2 | 1 | 1 |
| 96 | Shatabhisha | 4 | Kumbha | Mina | Ju | 4 | False | Vata | 2 | 1 | 1 |
| 97 | PurvaBhadrapada | 1 | Kumbha | Mesha | Ma | 3 | False | Vata | 1 | 1 | 2 |
| 98 | PurvaBhadrapada | 2 | Kumbha | Vrishabha | Ve | 3 | False | Pitta | 1 | 1 | 2 |
| 99 | PurvaBhadrapada | 3 | Kumbha | Mithuna | Me | 3 | False | Shleshma | 1 | 1 | 2 |
| 100 | PurvaBhadrapada | 4 | Mina | Karka | Mo | 1 | False | Shleshma | 1 | 1 | 2 |
| 101 | UttaraBhadrapada | 1 | Mina | Simha | Su | 4 | False | Pitta | 1 | 2 | 3 |
| 102 | UttaraBhadrapada | 2 | Mina | Kanya | Me | 4 | False | Vata | 1 | 2 | 3 |
| 103 | UttaraBhadrapada | 3 | Mina | Tula | Ve | 4 | False | Vata | 1 | 2 | 3 |
| 104 | UttaraBhadrapada | 4 | Mina | Vrischika | Ma | 4 | False | Pitta | 1 | 2 | 3 |
| 105 | Revati | 1 | Mina | Dhanu | Ju | 4 | False | Shleshma | 2 | 3 | 4 |
| 106 | Revati | 2 | Mina | Makara | Sa | 4 | False | Shleshma | 2 | 3 | 4 |
| 107 | Revati | 3 | Mina | Kumbha | Sa | 4 | False | Pitta | 2 | 3 | 4 |
| 108 | Revati | 4 | Mina | Mina | Ju | 4 | False | Vata | 2 | 3 | 4 |

### Rashi attributes (12)

| rashi | lord | odd_even | varna_MC6_22 | varna_Raman_KP | vashya_class_MC | vasya_Raman_p88 | vasya_KP_p75 | vasya_PM_XXI_17 | rasi_yoni_PM_XXI_12 | lord_varna_Maniprabha_p175 |
|---|---|---|---|---|---|---|---|---|---|---|
| Mesha | Ma | odd | Kshatriya | Vaishya | Chatushpada | Simha|Vrischika | Simha|Vrischika | Simha|Vrischika | Pashu | Kshatriya |
| Vrishabha | Ve | even | Vaishya | Shudra | Chatushpada | Karka|Tula | Karka|Simha | Karka|Tula | Pashu | Brahmana |
| Mithuna | Me | odd | Shudra | Vaishya | Nara | Kanya | Kanya | Kanya | Nara | Shudra |
| Karka | Mo | even | Brahmana | Brahmana | Jalachara | Vrischika|Dhanu | Vrischika|Dhanu | Vrischika|Dhanu | Sarisripa | Vaishya |
| Simha | Su | odd | Kshatriya | Kshatriya | Chatushpada | Tula | Tula | Tula | Pashu | Kshatriya |
| Kanya | Me | even | Vaishya | Shudra | Nara | Mina|Mithuna | Mithuna|Mina | Mithuna|Mina | Nara | Shudra |
| Tula | Ve | odd | Shudra | Kshatriya | Nara | Makara|Kanya | Makara | Kanya|Makara | Nara | Brahmana |
| Vrischika | Ma | even | Brahmana | Brahmana | Keeta | Karka | Kanya|Karka | Karka | Sarisripa | Kshatriya |
| Dhanu | Ju | odd | Kshatriya | Kshatriya | Chatushpada | Mina | Mina | Mina | Nara | Brahmana |
| Makara | Sa | even | Vaishya | Shudra | Jalachara | Mesha|Kumbha | Kumbha|Mesha | Mesha|Kumbha | Pakshi|Pashu | Chandala |
| Kumbha | Sa | odd | Shudra | Vaishya | Jalachara | Mesha | Mesha | Makara | Nara | Chandala |
| Mina | Ju | even | Brahmana | Brahmana | Jalachara | Makara | Makara | Makara | Pakshi | Brahmana |

### Ashtakoota grids

**Tara 27x27 (MC 6.24, DM points)** (rows = girl (kanya), cols = boy (vara))

|  | Ashvini | Bharani | Krittika | Rohini | Mrigashira | Ardra | Punarvasu | Pushya | Ashlesha | Magha | PurvaPhalguni | UttaraPhalguni | Hasta | Chitra | Swati | Vishakha | Anuradha | Jyeshtha | Mula | PurvaAshadha | UttaraAshadha | Shravana | Dhanishtha | Shatabhisha | PurvaBhadrapada | UttaraBhadrapada | Revati |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ashvini | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 |
| Bharani | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 |
| Krittika | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 |
| Rohini | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 |
| Mrigashira | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 |
| Ardra | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 |
| Punarvasu | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 |
| Pushya | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 |
| Ashlesha | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 |
| Magha | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 |
| PurvaPhalguni | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 |
| UttaraPhalguni | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 |
| Hasta | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 |
| Chitra | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 |
| Swati | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 |
| Vishakha | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 |
| Anuradha | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 |
| Jyeshtha | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 |
| Mula | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 |
| PurvaAshadha | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 |
| UttaraAshadha | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 |
| Shravana | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 |
| Dhanishtha | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 |
| Shatabhisha | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 |
| PurvaBhadrapada | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 |
| UttaraBhadrapada | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 |
| Revati | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 | 3 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 1.5 | 3 | 3 |

**Yoni 27x27 AS_TRANSCRIBED** (rows = girl (kanya), cols = boy (vara))

|  | Ashvini | Bharani | Krittika | Rohini | Mrigashira | Ardra | Punarvasu | Pushya | Ashlesha | Magha | PurvaPhalguni | UttaraPhalguni | Hasta | Chitra | Swati | Vishakha | Anuradha | Jyeshtha | Mula | PurvaAshadha | UttaraAshadha | Shravana | Dhanishtha | Shatabhisha | PurvaBhadrapada | UttaraBhadrapada | Revati |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ashvini | 4 | 1 | 3 | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 2 | 2 | 0 | 1 | 0 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 4 | 2 | 2 | 1 |
| Bharani | 1 | 4 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 2 | 2 | 1 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 1 | 2 | 1 | 0 | 1 | 0 | 1 | 4 |
| Krittika | 2 | 1 | 4 | 1 | 1 | 2 | 1 | 4 | 1 | 2 | 2 | 3 | 3 | 1 | 3 | 1 | 3 | 3 | 2 | 0 | 3 | 0 | 1 | 2 | 1 | 3 | 1 |
| Rohini | 1 | 2 | 1 | 4 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 2 | 1 | 1 | 1 | 1 | 0 | 1 | 2 | 1 | 2 | 1 | 2 |
| Mrigashira | 1 | 2 | 1 | 4 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 2 | 1 | 1 | 1 | 1 | 0 | 1 | 2 | 1 | 2 | 1 | 2 |
| Ardra | 2 | 1 | 2 | 1 | 1 | 4 | 1 | 2 | 1 | 1 | 1 | 1 | 2 | 1 | 2 | 1 | 0 | 0 | 4 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 |
| Punarvasu | 2 | 1 | 1 | 1 | 1 | 1 | 4 | 1 | 4 | 0 | 0 | 2 | 2 | 3 | 2 | 3 | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 1 |
| Pushya | 2 | 1 | 4 | 1 | 1 | 2 | 1 | 4 | 1 | 2 | 2 | 3 | 3 | 1 | 3 | 1 | 3 | 3 | 2 | 0 | 3 | 0 | 1 | 2 | 1 | 3 | 1 |
| Ashlesha | 2 | 1 | 1 | 1 | 1 | 1 | 4 | 1 | 4 | 0 | 0 | 2 | 2 | 3 | 2 | 3 | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 1 |
| Magha | 2 | 2 | 2 | 1 | 1 | 1 | 0 | 2 | 0 | 4 | 4 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| PurvaPhalguni | 2 | 2 | 2 | 1 | 1 | 1 | 0 | 2 | 0 | 4 | 4 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| UttaraPhalguni | 2 | 1 | 3 | 1 | 1 | 1 | 2 | 3 | 2 | 2 | 2 | 4 | 3 | 0 | 3 | 0 | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 1 | 4 | 1 |
| Hasta | 0 | 1 | 3 | 1 | 1 | 2 | 2 | 3 | 2 | 2 | 2 | 3 | 4 | 1 | 4 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 0 | 1 | 3 | 1 |
| Chitra | 1 | 1 | 1 | 2 | 2 | 1 | 3 | 1 | 3 | 2 | 2 | 0 | 1 | 4 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| Swati | 0 | 1 | 3 | 1 | 1 | 2 | 2 | 3 | 2 | 2 | 2 | 3 | 4 | 1 | 4 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 0 | 1 | 3 | 1 |
| Vishakha | 1 | 1 | 1 | 2 | 2 | 1 | 3 | 1 | 3 | 2 | 2 | 0 | 1 | 4 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| Anuradha | 2 | 2 | 3 | 1 | 1 | 0 | 2 | 3 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 4 | 4 | 0 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 |
| Jyeshtha | 2 | 2 | 3 | 1 | 1 | 0 | 2 | 3 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 4 | 4 | 0 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 |
| Mula | 2 | 1 | 2 | 1 | 1 | 4 | 1 | 2 | 1 | 1 | 1 | 1 | 2 | 1 | 2 | 1 | 0 | 0 | 4 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 |
| PurvaAshadha | 2 | 1 | 0 | 1 | 1 | 1 | 2 | 0 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 4 | 2 | 4 | 1 | 2 | 1 | 2 | 1 |
| UttaraAshadha | 2 | 2 | 3 | 0 | 0 | 1 | 2 | 3 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 2 | 4 | 2 | 1 | 2 | 1 | 2 | 2 |
| Shravana | 2 | 1 | 0 | 1 | 1 | 1 | 2 | 0 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 4 | 2 | 4 | 1 | 2 | 1 | 2 | 1 |
| Dhanishtha | 1 | 0 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 4 | 1 | 4 | 1 | 0 |
| Shatabhisha | 4 | 1 | 3 | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 2 | 2 | 0 | 1 | 0 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 4 | 2 | 2 | 1 |
| PurvaBhadrapada | 1 | 0 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 4 | 1 | 4 | 1 | 0 |
| UttaraBhadrapada | 2 | 1 | 3 | 1 | 1 | 1 | 2 | 3 | 2 | 2 | 2 | 4 | 3 | 0 | 3 | 0 | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 1 | 4 | 1 |
| Revati | 1 | 4 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 2 | 2 | 1 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 1 | 2 | 1 | 0 | 1 | 0 | 1 | 4 |

**Gana 27x27** (rows = girl (kanya), cols = boy (vara))

|  | Ashvini | Bharani | Krittika | Rohini | Mrigashira | Ardra | Punarvasu | Pushya | Ashlesha | Magha | PurvaPhalguni | UttaraPhalguni | Hasta | Chitra | Swati | Vishakha | Anuradha | Jyeshtha | Mula | PurvaAshadha | UttaraAshadha | Shravana | Dhanishtha | Shatabhisha | PurvaBhadrapada | UttaraBhadrapada | Revati |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ashvini | 6 | 4 | 2 | 4 | 6 | 4 | 6 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 6 | 2 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 2 | 4 | 4 | 6 |
| Bharani | 5 | 6 | 1 | 6 | 5 | 6 | 5 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 5 | 1 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 1 | 6 | 6 | 5 |
| Krittika | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 0 | 6 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 |
| Rohini | 5 | 6 | 1 | 6 | 5 | 6 | 5 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 5 | 1 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 1 | 6 | 6 | 5 |
| Mrigashira | 6 | 4 | 2 | 4 | 6 | 4 | 6 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 6 | 2 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 2 | 4 | 4 | 6 |
| Ardra | 5 | 6 | 1 | 6 | 5 | 6 | 5 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 5 | 1 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 1 | 6 | 6 | 5 |
| Punarvasu | 6 | 4 | 2 | 4 | 6 | 4 | 6 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 6 | 2 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 2 | 4 | 4 | 6 |
| Pushya | 6 | 4 | 2 | 4 | 6 | 4 | 6 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 6 | 2 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 2 | 4 | 4 | 6 |
| Ashlesha | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 0 | 6 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 |
| Magha | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 0 | 6 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 |
| PurvaPhalguni | 5 | 6 | 1 | 6 | 5 | 6 | 5 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 5 | 1 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 1 | 6 | 6 | 5 |
| UttaraPhalguni | 5 | 6 | 1 | 6 | 5 | 6 | 5 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 5 | 1 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 1 | 6 | 6 | 5 |
| Hasta | 6 | 4 | 2 | 4 | 6 | 4 | 6 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 6 | 2 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 2 | 4 | 4 | 6 |
| Chitra | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 0 | 6 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 |
| Swati | 6 | 4 | 2 | 4 | 6 | 4 | 6 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 6 | 2 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 2 | 4 | 4 | 6 |
| Vishakha | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 0 | 6 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 |
| Anuradha | 6 | 4 | 2 | 4 | 6 | 4 | 6 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 6 | 2 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 2 | 4 | 4 | 6 |
| Jyeshtha | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 0 | 6 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 |
| Mula | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 0 | 6 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 |
| PurvaAshadha | 5 | 6 | 1 | 6 | 5 | 6 | 5 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 5 | 1 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 1 | 6 | 6 | 5 |
| UttaraAshadha | 5 | 6 | 1 | 6 | 5 | 6 | 5 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 5 | 1 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 1 | 6 | 6 | 5 |
| Shravana | 6 | 4 | 2 | 4 | 6 | 4 | 6 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 6 | 2 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 2 | 4 | 4 | 6 |
| Dhanishtha | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 0 | 6 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 |
| Shatabhisha | 0 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 0 | 6 | 0 | 6 | 6 | 0 | 0 | 0 | 6 | 6 | 0 | 0 | 0 |
| PurvaBhadrapada | 5 | 6 | 1 | 6 | 5 | 6 | 5 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 5 | 1 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 1 | 6 | 6 | 5 |
| UttaraBhadrapada | 5 | 6 | 1 | 6 | 5 | 6 | 5 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 5 | 1 | 5 | 1 | 1 | 6 | 6 | 5 | 1 | 1 | 6 | 6 | 5 |
| Revati | 6 | 4 | 2 | 4 | 6 | 4 | 6 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 6 | 2 | 6 | 2 | 2 | 4 | 4 | 6 | 2 | 2 | 4 | 4 | 6 |

**Nadi 27x27 (3-nadi)** (rows = girl (kanya), cols = boy (vara))

|  | Ashvini | Bharani | Krittika | Rohini | Mrigashira | Ardra | Punarvasu | Pushya | Ashlesha | Magha | PurvaPhalguni | UttaraPhalguni | Hasta | Chitra | Swati | Vishakha | Anuradha | Jyeshtha | Mula | PurvaAshadha | UttaraAshadha | Shravana | Dhanishtha | Shatabhisha | PurvaBhadrapada | UttaraBhadrapada | Revati |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ashvini | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 |
| Bharani | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 |
| Krittika | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 |
| Rohini | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 |
| Mrigashira | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 |
| Ardra | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 |
| Punarvasu | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 |
| Pushya | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 |
| Ashlesha | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 |
| Magha | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 |
| PurvaPhalguni | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 |
| UttaraPhalguni | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 |
| Hasta | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 |
| Chitra | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 |
| Swati | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 |
| Vishakha | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 |
| Anuradha | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 |
| Jyeshtha | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 |
| Mula | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 |
| PurvaAshadha | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 |
| UttaraAshadha | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 |
| Shravana | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 |
| Dhanishtha | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 |
| Shatabhisha | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 |
| PurvaBhadrapada | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 |
| UttaraBhadrapada | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 | 8 | 0 | 8 |
| Revati | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 | 0 | 8 | 8 | 8 | 8 | 0 |

**Varna 12x12 MC 6.22** (rows = girl (kanya), cols = boy (vara))

|  | Mesha | Vrishabha | Mithuna | Karka | Simha | Kanya | Tula | Vrischika | Dhanu | Makara | Kumbha | Mina |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mesha | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 1 |
| Vrishabha | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| Mithuna | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Karka | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| Simha | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 1 |
| Kanya | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| Tula | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Vrischika | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| Dhanu | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 1 |
| Makara | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| Kumbha | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Mina | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |

**Varna 12x12 Raman/KP** (rows = girl (kanya), cols = boy (vara))

|  | Mesha | Vrishabha | Mithuna | Karka | Simha | Kanya | Tula | Vrischika | Dhanu | Makara | Kumbha | Mina |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mesha | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| Vrishabha | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Mithuna | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| Karka | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| Simha | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 0 | 1 |
| Kanya | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Tula | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 0 | 1 |
| Vrischika | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| Dhanu | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 0 | 1 |
| Makara | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Kumbha | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| Mina | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |

**Vashya 12x12 MC classes + Maniprabha 4x4** (rows = girl (kanya), cols = boy (vara))

|  | Mesha | Vrishabha | Mithuna | Karka | Simha | Kanya | Tula | Vrischika | Dhanu | Makara | Kumbha | Mina |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mesha | 2 | 2 | 1 | 1 | 2 | 1 | 1 | 0 | 2 | 1 | 1 | 1 |
| Vrishabha | 2 | 2 | 1 | 1 | 2 | 1 | 1 | 0 | 2 | 1 | 1 | 1 |
| Mithuna | 1 | 1 | 2 | 0.5 | 1 | 2 | 2 | 1 | 1 | 0.5 | 0.5 | 0.5 |
| Karka | 1 | 1 | 0.5 | 2 | 1 | 0.5 | 0.5 | 1 | 1 | 2 | 2 | 2 |
| Simha | 2 | 2 | 1 | 1 | 2 | 1 | 1 | 0 | 2 | 1 | 1 | 1 |
| Kanya | 1 | 1 | 2 | 0.5 | 1 | 2 | 2 | 1 | 1 | 0.5 | 0.5 | 0.5 |
| Tula | 1 | 1 | 2 | 0.5 | 1 | 2 | 2 | 1 | 1 | 0.5 | 0.5 | 0.5 |
| Vrischika | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 2 | 0 | 1 | 1 | 1 |
| Dhanu | 2 | 2 | 1 | 1 | 2 | 1 | 1 | 0 | 2 | 1 | 1 | 1 |
| Makara | 1 | 1 | 0.5 | 2 | 1 | 0.5 | 0.5 | 1 | 1 | 2 | 2 | 2 |
| Kumbha | 1 | 1 | 0.5 | 2 | 1 | 0.5 | 0.5 | 1 | 1 | 2 | 2 | 2 |
| Mina | 1 | 1 | 0.5 | 2 | 1 | 0.5 | 0.5 | 1 | 1 | 2 | 2 | 2 |

**Graha-maitri 12x12 DAIVAJNA_MANOHARA (DEFAULT, owner D-2)** (rows = girl (kanya), cols = boy (vara))

|  | Mesha | Vrishabha | Mithuna | Karka | Simha | Kanya | Tula | Vrischika | Dhanu | Makara | Kumbha | Mina |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mesha | 5 | 3 | 0.5 | 4 | 5 | 0.5 | 3 | 5 | 5 | 0.5 | 0.5 | 5 |
| Vrishabha | 3 | 5 | 5 | 0.5 | 0 | 5 | 5 | 3 | 0.5 | 5 | 5 | 0.5 |
| Mithuna | 0.5 | 5 | 5 | 1 | 4 | 5 | 5 | 0.5 | 0.5 | 4 | 4 | 0.5 |
| Karka | 4 | 0.5 | 1 | 5 | 5 | 1 | 0.5 | 4 | 4 | 0.5 | 0.5 | 4 |
| Simha | 5 | 0 | 4 | 5 | 5 | 4 | 0 | 5 | 5 | 0 | 0 | 5 |
| Kanya | 0.5 | 5 | 5 | 1 | 4 | 5 | 5 | 0.5 | 0.5 | 4 | 4 | 0.5 |
| Tula | 3 | 5 | 5 | 0.5 | 0 | 5 | 5 | 3 | 0.5 | 5 | 5 | 0.5 |
| Vrischika | 5 | 3 | 0.5 | 4 | 5 | 0.5 | 3 | 5 | 5 | 0.5 | 0.5 | 5 |
| Dhanu | 5 | 0.5 | 0.5 | 4 | 5 | 0.5 | 0.5 | 5 | 5 | 3 | 3 | 5 |
| Makara | 0.5 | 5 | 4 | 0.5 | 0 | 4 | 5 | 0.5 | 3 | 5 | 5 | 3 |
| Kumbha | 0.5 | 5 | 4 | 0.5 | 0 | 4 | 5 | 0.5 | 3 | 5 | 5 | 3 |
| Mina | 5 | 0.5 | 0.5 | 4 | 5 | 0.5 | 0.5 | 5 | 5 | 3 | 3 | 5 |

**Graha-maitri 12x12 MANIPRABHA_TABLE (option)** (rows = girl, cols = boy)

|  | Mesha | Vrishabha | Mithuna | Karka | Simha | Kanya | Tula | Vrischika | Dhanu | Makara | Kumbha | Mina |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mesha | 5 | 3 | 1 | 4 | 5 | 1 | 3 | 5 | 5 | 1 | 1 | 5 |
| Vrishabha | 3 | 5 | 5 | 1 | 0 | 5 | 5 | 3 | 1 | 5 | 5 | 1 |
| Mithuna | 1 | 5 | 5 | 2 | 4 | 5 | 5 | 1 | 1 | 4 | 4 | 1 |
| Karka | 4 | 1 | 2 | 5 | 5 | 2 | 1 | 4 | 4 | 1 | 1 | 4 |
| Simha | 5 | 0 | 4 | 5 | 5 | 4 | 0 | 5 | 5 | 0 | 0 | 5 |
| Kanya | 1 | 5 | 5 | 2 | 4 | 5 | 5 | 1 | 1 | 4 | 4 | 1 |
| Tula | 3 | 5 | 5 | 1 | 0 | 5 | 5 | 3 | 1 | 5 | 5 | 1 |
| Vrischika | 5 | 3 | 1 | 4 | 5 | 1 | 3 | 5 | 5 | 1 | 1 | 5 |
| Dhanu | 5 | 1 | 1 | 4 | 5 | 1 | 1 | 5 | 5 | 3 | 3 | 5 |
| Makara | 1 | 5 | 4 | 1 | 0 | 4 | 5 | 1 | 3 | 5 | 5 | 3 |
| Kumbha | 1 | 5 | 4 | 1 | 0 | 4 | 5 | 1 | 3 | 5 | 5 | 3 |
| Mina | 5 | 1 | 1 | 4 | 5 | 1 | 1 | 5 | 5 | 3 | 3 | 5 |

**Graha-maitri 12x12 MANIPRABHA_GLOSS (option)** (rows = girl, cols = boy)

|  | Mesha | Vrishabha | Mithuna | Karka | Simha | Kanya | Tula | Vrischika | Dhanu | Makara | Kumbha | Mina |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mesha | 5 | 3 | 0 | 4 | 5 | 0 | 3 | 5 | 5 | 0 | 0 | 5 |
| Vrishabha | 3 | 5 | 5 | 0 | 0 | 5 | 5 | 3 | 0 | 5 | 5 | 0 |
| Mithuna | 0 | 5 | 5 | 2 | 4 | 5 | 5 | 0 | 0 | 4 | 4 | 0 |
| Karka | 4 | 0 | 2 | 5 | 5 | 2 | 0 | 4 | 4 | 0 | 0 | 4 |
| Simha | 5 | 0 | 4 | 5 | 5 | 4 | 0 | 5 | 5 | 0 | 0 | 5 |
| Kanya | 0 | 5 | 5 | 2 | 4 | 5 | 5 | 0 | 0 | 4 | 4 | 0 |
| Tula | 3 | 5 | 5 | 0 | 0 | 5 | 5 | 3 | 0 | 5 | 5 | 0 |
| Vrischika | 5 | 3 | 0 | 4 | 5 | 0 | 3 | 5 | 5 | 0 | 0 | 5 |
| Dhanu | 5 | 0 | 0 | 4 | 5 | 0 | 0 | 5 | 5 | 3 | 3 | 5 |
| Makara | 0 | 5 | 4 | 0 | 0 | 4 | 5 | 0 | 3 | 5 | 5 | 3 |
| Kumbha | 0 | 5 | 4 | 0 | 0 | 4 | 5 | 0 | 3 | 5 | 5 | 3 |
| Mina | 5 | 0 | 0 | 4 | 5 | 0 | 0 | 5 | 5 | 3 | 3 | 5 |

**Yoni 27x27 DEFAULT (owner D-3, SCAN_REREAD + USE_HIGHER)** (rows = girl, cols = boy)

|  | Ashvini | Bharani | Krittika | Rohini | Mrigashira | Ardra | Punarvasu | Pushya | Ashlesha | Magha | PurvaPhalguni | UttaraPhalguni | Hasta | Chitra | Swati | Vishakha | Anuradha | Jyeshtha | Mula | PurvaAshadha | UttaraAshadha | Shravana | Dhanishtha | Shatabhisha | PurvaBhadrapada | UttaraBhadrapada | Revati |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ashvini | 4 | 1 | 3 | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 2 | 2 | 0 | 1 | 0 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 4 | 1 | 2 | 1 |
| Bharani | 1 | 4 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 2 | 2 | 1 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 1 | 2 | 1 | 0 | 1 | 0 | 1 | 4 |
| Krittika | 3 | 1 | 4 | 1 | 1 | 2 | 1 | 4 | 1 | 2 | 2 | 3 | 3 | 1 | 3 | 1 | 3 | 3 | 2 | 0 | 3 | 0 | 1 | 3 | 1 | 3 | 1 |
| Rohini | 2 | 2 | 1 | 4 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 2 | 1 | 1 | 1 | 1 | 0 | 1 | 2 | 2 | 2 | 1 | 2 |
| Mrigashira | 2 | 2 | 1 | 4 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 2 | 1 | 1 | 1 | 1 | 0 | 1 | 2 | 2 | 2 | 1 | 2 |
| Ardra | 2 | 1 | 2 | 1 | 1 | 4 | 1 | 2 | 1 | 1 | 1 | 1 | 2 | 1 | 2 | 1 | 0 | 0 | 4 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 |
| Punarvasu | 2 | 1 | 1 | 1 | 1 | 1 | 4 | 1 | 4 | 0 | 0 | 2 | 2 | 3 | 2 | 3 | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 1 |
| Pushya | 3 | 1 | 4 | 1 | 1 | 2 | 1 | 4 | 1 | 2 | 2 | 3 | 3 | 1 | 3 | 1 | 3 | 3 | 2 | 0 | 3 | 0 | 1 | 3 | 1 | 3 | 1 |
| Ashlesha | 2 | 1 | 1 | 1 | 1 | 1 | 4 | 1 | 4 | 0 | 0 | 2 | 2 | 3 | 2 | 3 | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 1 |
| Magha | 2 | 2 | 2 | 1 | 1 | 1 | 0 | 2 | 0 | 4 | 4 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| PurvaPhalguni | 2 | 2 | 2 | 1 | 1 | 1 | 0 | 2 | 0 | 4 | 4 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| UttaraPhalguni | 2 | 1 | 3 | 1 | 1 | 1 | 2 | 3 | 2 | 2 | 2 | 4 | 3 | 0 | 3 | 0 | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 1 | 4 | 1 |
| Hasta | 0 | 2 | 3 | 1 | 1 | 2 | 2 | 3 | 2 | 2 | 2 | 3 | 4 | 1 | 4 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 0 | 1 | 3 | 2 |
| Chitra | 1 | 1 | 1 | 2 | 2 | 1 | 3 | 1 | 3 | 2 | 2 | 0 | 1 | 4 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| Swati | 0 | 2 | 3 | 1 | 1 | 2 | 2 | 3 | 2 | 2 | 2 | 3 | 4 | 1 | 4 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 0 | 1 | 3 | 2 |
| Vishakha | 1 | 1 | 1 | 2 | 2 | 1 | 3 | 1 | 3 | 2 | 2 | 0 | 1 | 4 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| Anuradha | 2 | 2 | 3 | 1 | 1 | 0 | 2 | 3 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 4 | 4 | 0 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 |
| Jyeshtha | 2 | 2 | 3 | 1 | 1 | 0 | 2 | 3 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 4 | 4 | 0 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 |
| Mula | 2 | 1 | 2 | 1 | 1 | 4 | 1 | 2 | 1 | 1 | 1 | 1 | 2 | 1 | 2 | 1 | 0 | 0 | 4 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 |
| PurvaAshadha | 2 | 1 | 0 | 1 | 1 | 1 | 2 | 0 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 4 | 2 | 4 | 1 | 2 | 1 | 2 | 1 |
| UttaraAshadha | 2 | 2 | 3 | 0 | 0 | 1 | 2 | 3 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 2 | 4 | 2 | 1 | 2 | 1 | 2 | 2 |
| Shravana | 2 | 1 | 0 | 1 | 1 | 1 | 2 | 0 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 4 | 2 | 4 | 1 | 2 | 1 | 2 | 1 |
| Dhanishtha | 1 | 0 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 4 | 1 | 4 | 1 | 0 |
| Shatabhisha | 4 | 1 | 3 | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 2 | 2 | 0 | 1 | 0 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 4 | 1 | 2 | 1 |
| PurvaBhadrapada | 1 | 0 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 4 | 1 | 4 | 1 | 0 |
| UttaraBhadrapada | 2 | 1 | 3 | 1 | 1 | 1 | 2 | 3 | 2 | 2 | 2 | 4 | 3 | 0 | 3 | 0 | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 1 | 4 | 1 |
| Revati | 1 | 4 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 2 | 2 | 1 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 1 | 2 | 1 | 0 | 1 | 0 | 1 | 4 |

**Yoni 27x27 USE_LOWER (option)** (rows = girl, cols = boy)

|  | Ashvini | Bharani | Krittika | Rohini | Mrigashira | Ardra | Punarvasu | Pushya | Ashlesha | Magha | PurvaPhalguni | UttaraPhalguni | Hasta | Chitra | Swati | Vishakha | Anuradha | Jyeshtha | Mula | PurvaAshadha | UttaraAshadha | Shravana | Dhanishtha | Shatabhisha | PurvaBhadrapada | UttaraBhadrapada | Revati |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ashvini | 4 | 1 | 2 | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0 | 1 | 0 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 4 | 1 | 2 | 1 |
| Bharani | 1 | 4 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 2 | 2 | 1 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 1 | 2 | 1 | 0 | 1 | 0 | 1 | 4 |
| Krittika | 2 | 1 | 4 | 1 | 1 | 2 | 1 | 4 | 1 | 2 | 2 | 3 | 3 | 1 | 3 | 1 | 3 | 3 | 2 | 0 | 3 | 0 | 1 | 2 | 1 | 3 | 1 |
| Rohini | 1 | 2 | 1 | 4 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 2 | 1 | 1 | 1 | 1 | 0 | 1 | 2 | 1 | 2 | 1 | 2 |
| Mrigashira | 1 | 2 | 1 | 4 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 2 | 1 | 1 | 1 | 1 | 0 | 1 | 2 | 1 | 2 | 1 | 2 |
| Ardra | 2 | 1 | 2 | 1 | 1 | 4 | 1 | 2 | 1 | 1 | 1 | 1 | 2 | 1 | 2 | 1 | 0 | 0 | 4 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 |
| Punarvasu | 2 | 1 | 1 | 1 | 1 | 1 | 4 | 1 | 4 | 0 | 0 | 2 | 2 | 3 | 2 | 3 | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 1 |
| Pushya | 2 | 1 | 4 | 1 | 1 | 2 | 1 | 4 | 1 | 2 | 2 | 3 | 3 | 1 | 3 | 1 | 3 | 3 | 2 | 0 | 3 | 0 | 1 | 2 | 1 | 3 | 1 |
| Ashlesha | 2 | 1 | 1 | 1 | 1 | 1 | 4 | 1 | 4 | 0 | 0 | 2 | 2 | 3 | 2 | 3 | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 1 |
| Magha | 2 | 2 | 2 | 1 | 1 | 1 | 0 | 2 | 0 | 4 | 4 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| PurvaPhalguni | 2 | 2 | 2 | 1 | 1 | 1 | 0 | 2 | 0 | 4 | 4 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| UttaraPhalguni | 2 | 1 | 3 | 1 | 1 | 1 | 2 | 3 | 2 | 2 | 2 | 4 | 3 | 0 | 3 | 0 | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 1 | 4 | 1 |
| Hasta | 0 | 2 | 3 | 1 | 1 | 2 | 2 | 3 | 2 | 2 | 2 | 3 | 4 | 1 | 4 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 0 | 1 | 3 | 2 |
| Chitra | 1 | 1 | 1 | 2 | 2 | 1 | 3 | 1 | 3 | 2 | 2 | 0 | 1 | 4 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| Swati | 0 | 2 | 3 | 1 | 1 | 2 | 2 | 3 | 2 | 2 | 2 | 3 | 4 | 1 | 4 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 0 | 1 | 3 | 2 |
| Vishakha | 1 | 1 | 1 | 2 | 2 | 1 | 3 | 1 | 3 | 2 | 2 | 0 | 1 | 4 | 1 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 |
| Anuradha | 2 | 2 | 3 | 1 | 1 | 0 | 2 | 3 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 4 | 4 | 0 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 |
| Jyeshtha | 2 | 2 | 3 | 1 | 1 | 0 | 2 | 3 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 4 | 4 | 0 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 |
| Mula | 2 | 1 | 2 | 1 | 1 | 4 | 1 | 2 | 1 | 1 | 1 | 1 | 2 | 1 | 2 | 1 | 0 | 0 | 4 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 |
| PurvaAshadha | 2 | 1 | 0 | 1 | 1 | 1 | 2 | 0 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 4 | 2 | 4 | 1 | 2 | 1 | 2 | 1 |
| UttaraAshadha | 2 | 2 | 3 | 0 | 0 | 1 | 2 | 3 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 2 | 4 | 2 | 1 | 2 | 1 | 2 | 2 |
| Shravana | 2 | 1 | 0 | 1 | 1 | 1 | 2 | 0 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 4 | 2 | 4 | 1 | 2 | 1 | 2 | 1 |
| Dhanishtha | 1 | 0 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 4 | 1 | 4 | 1 | 0 |
| Shatabhisha | 4 | 1 | 2 | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0 | 1 | 0 | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 4 | 1 | 2 | 1 |
| PurvaBhadrapada | 1 | 0 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 4 | 1 | 4 | 1 | 0 |
| UttaraBhadrapada | 2 | 1 | 3 | 1 | 1 | 1 | 2 | 3 | 2 | 2 | 2 | 4 | 3 | 0 | 3 | 0 | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 2 | 1 | 4 | 1 |
| Revati | 1 | 4 | 1 | 2 | 2 | 1 | 1 | 1 | 1 | 2 | 2 | 1 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 1 | 2 | 1 | 0 | 1 | 0 | 1 | 4 |

**Bhakoot 12x12 MC 6.31** (rows = girl (kanya), cols = boy (vara))

|  | Mesha | Vrishabha | Mithuna | Karka | Simha | Kanya | Tula | Vrischika | Dhanu | Makara | Kumbha | Mina |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mesha | 7 | 0 | 7 | 7 | 0 | 0 | 7 | 0 | 0 | 7 | 7 | 0 |
| Vrishabha | 0 | 7 | 0 | 7 | 7 | 0 | 0 | 7 | 0 | 0 | 7 | 7 |
| Mithuna | 7 | 0 | 7 | 0 | 7 | 7 | 0 | 0 | 7 | 0 | 0 | 7 |
| Karka | 7 | 7 | 0 | 7 | 0 | 7 | 7 | 0 | 0 | 7 | 0 | 0 |
| Simha | 0 | 7 | 7 | 0 | 7 | 0 | 7 | 7 | 0 | 0 | 7 | 0 |
| Kanya | 0 | 0 | 7 | 7 | 0 | 7 | 0 | 7 | 7 | 0 | 0 | 7 |
| Tula | 7 | 0 | 0 | 7 | 7 | 0 | 7 | 0 | 7 | 7 | 0 | 0 |
| Vrischika | 0 | 7 | 0 | 0 | 7 | 7 | 0 | 7 | 0 | 7 | 7 | 0 |
| Dhanu | 0 | 0 | 7 | 0 | 0 | 7 | 7 | 0 | 7 | 0 | 7 | 7 |
| Makara | 7 | 0 | 0 | 7 | 0 | 0 | 7 | 7 | 0 | 7 | 0 | 7 |
| Kumbha | 7 | 7 | 0 | 0 | 7 | 0 | 0 | 7 | 7 | 0 | 7 | 0 |
| Mina | 0 | 7 | 7 | 0 | 0 | 7 | 0 | 0 | 7 | 7 | 0 | 7 |

**Yoni 27x27 SCAN_REREAD** differs from AS_TRANSCRIBED only where girl's yoni = Ashva (Ashvini, Shatabhisha) and boy's yoni = Simha (Dhanishtha, PurvaBhadrapada): 1 instead of 2. Full grid: `tables/ak_yoni_SCAN_REREAD_27x27.csv` and grids.json key `yoni_SCAN_REREAD`.

**Yoni 14x14 AS_TRANSCRIBED (Maniprabha p179 scans yoni_L/R.png)** (rows = row yoni (orientation unknown: see conflicts), cols = col yoni)

|  | Ashva | Mahisha | Simha | Gaja | Mesha | Vanara | Nakula | Sarpa | Mriga | Shvana | Marjara | Mushaka | Vyaghra | Go |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ashva | 4 | 0 | 2 | 1 | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 |
| Mahisha | 0 | 4 | 1 | 1 | 3 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 3 |
| Simha | 1 | 1 | 4 | 0 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 2 | 1 | 1 |
| Gaja | 1 | 2 | 0 | 4 | 1 | 1 | 2 | 2 | 2 | 1 | 1 | 2 | 1 | 1 |
| Mesha | 2 | 3 | 1 | 1 | 4 | 0 | 3 | 1 | 3 | 2 | 1 | 2 | 1 | 3 |
| Vanara | 2 | 2 | 1 | 1 | 0 | 4 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 2 |
| Nakula | 2 | 2 | 1 | 2 | 3 | 2 | 4 | 0 | 2 | 1 | 2 | 2 | 1 | 2 |
| Sarpa | 1 | 1 | 2 | 2 | 1 | 1 | 0 | 4 | 1 | 1 | 1 | 1 | 2 | 1 |
| Mriga | 2 | 2 | 1 | 2 | 3 | 2 | 2 | 1 | 4 | 0 | 2 | 2 | 1 | 2 |
| Shvana | 2 | 2 | 1 | 1 | 2 | 1 | 1 | 1 | 0 | 4 | 1 | 1 | 1 | 1 |
| Marjara | 2 | 2 | 1 | 1 | 1 | 2 | 2 | 1 | 2 | 1 | 4 | 0 | 3 | 2 |
| Mushaka | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 0 | 4 | 2 | 2 |
| Vyaghra | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 3 | 2 | 4 | 0 |
| Go | 2 | 3 | 1 | 1 | 3 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 0 | 4 |

**Yoni 14x14 SCAN_REREAD (= YONI_FORCE_SYMMETRY=OFF printed values)** (rows = row yoni (orientation unknown: see conflicts), cols = col yoni)

|  | Ashva | Mahisha | Simha | Gaja | Mesha | Vanara | Nakula | Sarpa | Mriga | Shvana | Marjara | Mushaka | Vyaghra | Go |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ashva | 4 | 0 | 1 | 1 | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 |
| Mahisha | 0 | 4 | 1 | 1 | 3 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 3 |
| Simha | 1 | 1 | 4 | 0 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 2 | 1 | 1 |
| Gaja | 1 | 2 | 0 | 4 | 1 | 1 | 2 | 2 | 2 | 1 | 1 | 2 | 1 | 1 |
| Mesha | 2 | 3 | 1 | 1 | 4 | 0 | 3 | 1 | 3 | 2 | 1 | 2 | 1 | 3 |
| Vanara | 2 | 2 | 1 | 1 | 0 | 4 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 2 |
| Nakula | 2 | 2 | 1 | 2 | 3 | 2 | 4 | 0 | 2 | 1 | 2 | 2 | 1 | 2 |
| Sarpa | 1 | 1 | 2 | 2 | 1 | 1 | 0 | 4 | 1 | 1 | 1 | 1 | 2 | 1 |
| Mriga | 2 | 2 | 1 | 2 | 3 | 2 | 2 | 1 | 4 | 0 | 2 | 2 | 1 | 2 |
| Shvana | 2 | 2 | 1 | 1 | 2 | 1 | 1 | 1 | 0 | 4 | 1 | 1 | 1 | 1 |
| Marjara | 2 | 2 | 1 | 1 | 1 | 2 | 2 | 1 | 2 | 1 | 4 | 0 | 3 | 2 |
| Mushaka | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 0 | 4 | 2 | 2 |
| Vyaghra | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 3 | 2 | 4 | 0 |
| Go | 2 | 3 | 1 | 1 | 3 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 0 | 4 |

**Yoni 14x14 DEFAULT owner D-3 (USE_HIGHER; Mahisha/Gaja 2)** (rows = row yoni (orientation unknown: see conflicts), cols = col yoni)

|  | Ashva | Mahisha | Simha | Gaja | Mesha | Vanara | Nakula | Sarpa | Mriga | Shvana | Marjara | Mushaka | Vyaghra | Go |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ashva | 4 | 0 | 1 | 1 | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 |
| Mahisha | 0 | 4 | 1 | 2 | 3 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 3 |
| Simha | 1 | 1 | 4 | 0 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 2 | 1 | 1 |
| Gaja | 1 | 2 | 0 | 4 | 1 | 1 | 2 | 2 | 2 | 1 | 1 | 2 | 1 | 1 |
| Mesha | 3 | 3 | 1 | 1 | 4 | 0 | 3 | 1 | 3 | 2 | 1 | 2 | 1 | 3 |
| Vanara | 2 | 2 | 1 | 1 | 0 | 4 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 2 |
| Nakula | 2 | 2 | 1 | 2 | 3 | 2 | 4 | 0 | 2 | 1 | 2 | 2 | 1 | 2 |
| Sarpa | 2 | 1 | 2 | 2 | 1 | 1 | 0 | 4 | 1 | 1 | 1 | 1 | 2 | 1 |
| Mriga | 2 | 2 | 1 | 2 | 3 | 2 | 2 | 1 | 4 | 0 | 2 | 2 | 1 | 2 |
| Shvana | 2 | 2 | 1 | 1 | 2 | 1 | 1 | 1 | 0 | 4 | 1 | 1 | 1 | 1 |
| Marjara | 2 | 2 | 1 | 1 | 1 | 2 | 2 | 1 | 2 | 1 | 4 | 0 | 3 | 2 |
| Mushaka | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 0 | 4 | 2 | 2 |
| Vyaghra | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 3 | 2 | 4 | 0 |
| Go | 2 | 3 | 1 | 1 | 3 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 0 | 4 |

**Yoni 14x14 USE_LOWER (option)** (rows = row yoni (orientation unknown: see conflicts), cols = col yoni)

|  | Ashva | Mahisha | Simha | Gaja | Mesha | Vanara | Nakula | Sarpa | Mriga | Shvana | Marjara | Mushaka | Vyaghra | Go |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ashva | 4 | 0 | 1 | 1 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 2 |
| Mahisha | 0 | 4 | 1 | 2 | 3 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 1 | 3 |
| Simha | 1 | 1 | 4 | 0 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 2 | 1 | 1 |
| Gaja | 1 | 2 | 0 | 4 | 1 | 1 | 2 | 2 | 2 | 1 | 1 | 2 | 1 | 1 |
| Mesha | 2 | 3 | 1 | 1 | 4 | 0 | 3 | 1 | 3 | 2 | 1 | 2 | 1 | 3 |
| Vanara | 2 | 2 | 1 | 1 | 0 | 4 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 2 |
| Nakula | 2 | 2 | 1 | 2 | 3 | 2 | 4 | 0 | 2 | 1 | 2 | 2 | 1 | 2 |
| Sarpa | 1 | 1 | 2 | 2 | 1 | 1 | 0 | 4 | 1 | 1 | 1 | 1 | 2 | 1 |
| Mriga | 2 | 2 | 1 | 2 | 3 | 2 | 2 | 1 | 4 | 0 | 2 | 2 | 1 | 2 |
| Shvana | 2 | 2 | 1 | 1 | 2 | 1 | 1 | 1 | 0 | 4 | 1 | 1 | 1 | 1 |
| Marjara | 2 | 2 | 1 | 1 | 1 | 2 | 2 | 1 | 2 | 1 | 4 | 0 | 3 | 2 |
| Mushaka | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 1 | 2 | 1 | 0 | 4 | 2 | 2 |
| Vyaghra | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 3 | 2 | 4 | 0 |
| Go | 2 | 3 | 1 | 1 | 3 | 2 | 2 | 1 | 2 | 1 | 2 | 2 | 0 | 4 |

**Graha-maitri 7x7 Daivajnamanohara rule (5/4/3/1/0.5/0) over MC 6.27-28** (rows = kanya lord, cols = vara lord)

|  | Su | Mo | Ma | Me | Ju | Ve | Sa |
|---|---|---|---|---|---|---|---|
| Su | 5 | 5 | 5 | 4 | 5 | 0 | 0 |
| Mo | 5 | 5 | 4 | 1 | 4 | 0.5 | 0.5 |
| Ma | 5 | 4 | 5 | 0.5 | 5 | 3 | 0.5 |
| Me | 4 | 1 | 0.5 | 5 | 0.5 | 5 | 4 |
| Ju | 5 | 4 | 5 | 0.5 | 5 | 0.5 | 3 |
| Ve | 0 | 0.5 | 3 | 5 | 0.5 | 5 | 5 |
| Sa | 0 | 0.5 | 0.5 | 4 | 3 | 5 | 5 |

**Graha-maitri 7x7 Maniprabha printed table (scan maitri.png) - option** (rows = kanya lord, cols = vara lord)

|  | Su | Mo | Ma | Me | Ju | Ve | Sa |
|---|---|---|---|---|---|---|---|
| Su | 5 | 5 | 5 | 4 | 5 | 0 | 0 |
| Mo | 5 | 5 | 4 | 2 | 4 | 1 | 1 |
| Ma | 5 | 4 | 5 | 1 | 5 | 3 | 1 |
| Me | 4 | 2 | 1 | 5 | 1 | 5 | 4 |
| Ju | 5 | 4 | 5 | 1 | 5 | 1 | 3 |
| Ve | 0 | 1 | 3 | 5 | 1 | 5 | 5 |
| Sa | 0 | 1 | 1 | 4 | 3 | 5 | 5 |

**Graha-maitri 7x7 Maniprabha gloss as visible (F+E 2, N+E 0) - option** (rows = kanya lord, cols = vara lord)

|  | Su | Mo | Ma | Me | Ju | Ve | Sa |
|---|---|---|---|---|---|---|---|
| Su | 5 | 5 | 5 | 4 | 5 | 0 | 0 |
| Mo | 5 | 5 | 4 | 2 | 4 | 0 | 0 |
| Ma | 5 | 4 | 5 | 0 | 5 | 3 | 0 |
| Me | 4 | 2 | 0 | 5 | 0 | 5 | 4 |
| Ju | 5 | 4 | 5 | 0 | 5 | 0 | 3 |
| Ve | 0 | 0 | 3 | 5 | 0 | 5 | 5 |
| Sa | 0 | 0 | 0 | 4 | 3 | 5 | 5 |

**Gana points (kanya, vara)**: Deva|Deva=6, Deva|Manushya=4, Deva|Rakshasa=2, Manushya|Deva=5, Manushya|Manushya=6, Manushya|Rakshasa=1, Rakshasa|Deva=0, Rakshasa|Manushya=0, Rakshasa|Rakshasa=6

**Vashya points (kanya class, vara class)**: Nara|Nara=2, Nara|Chatushpada=1, Nara|Jalachara=0.5, Nara|Keeta=1, Chatushpada|Nara=1, Chatushpada|Chatushpada=2, Chatushpada|Jalachara=1, Chatushpada|Keeta=0, Jalachara|Nara=0.5, Jalachara|Chatushpada=1, Jalachara|Jalachara=2, Jalachara|Keeta=1, Keeta|Nara=1, Keeta|Chatushpada=0, Keeta|Jalachara=1, Keeta|Keeta=2

### Dashakoota derived grids

**Count bride -> groom inclusive (drives Dina, Mahendra, Stree-deergha)** (rows = girl, cols = boy)

|  | Ashvini | Bharani | Krittika | Rohini | Mrigashira | Ardra | Punarvasu | Pushya | Ashlesha | Magha | PurvaPhalguni | UttaraPhalguni | Hasta | Chitra | Swati | Vishakha | Anuradha | Jyeshtha | Mula | PurvaAshadha | UttaraAshadha | Shravana | Dhanishtha | Shatabhisha | PurvaBhadrapada | UttaraBhadrapada | Revati |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ashvini | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |
| Bharani | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 |
| Krittika | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
| Rohini | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
| Mrigashira | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 |
| Ardra | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
| Punarvasu | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
| Pushya | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| Ashlesha | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
| Magha | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
| PurvaPhalguni | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
| UttaraPhalguni | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
| Hasta | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| Chitra | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| Swati | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| Vishakha | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| Anuradha | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| Jyeshtha | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| Mula | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| PurvaAshadha | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| UttaraAshadha | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| Shravana | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 | 6 |
| Dhanishtha | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 | 5 |
| Shatabhisha | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 | 4 |
| PurvaBhadrapada | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 | 3 |
| UttaraBhadrapada | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 | 2 |
| Revati | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 1 |

**Vedha (1 = vedha pair)** (rows = girl, cols = boy)

|  | Ashvini | Bharani | Krittika | Rohini | Mrigashira | Ardra | Punarvasu | Pushya | Ashlesha | Magha | PurvaPhalguni | UttaraPhalguni | Hasta | Chitra | Swati | Vishakha | Anuradha | Jyeshtha | Mula | PurvaAshadha | UttaraAshadha | Shravana | Dhanishtha | Shatabhisha | PurvaBhadrapada | UttaraBhadrapada | Revati |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ashvini | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bharani | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Krittika | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Rohini | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Mrigashira | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| Ardra | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Punarvasu | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Pushya | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Ashlesha | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Magha | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| PurvaPhalguni | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| UttaraPhalguni | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Hasta | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| Chitra | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| Swati | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Vishakha | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Anuradha | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Jyeshtha | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Mula | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PurvaAshadha | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| UttaraAshadha | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Shravana | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Dhanishtha | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Shatabhisha | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PurvaBhadrapada | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| UttaraBhadrapada | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Revati | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

**Rajju same group (1 = same = fail)** (rows = girl, cols = boy)

|  | Ashvini | Bharani | Krittika | Rohini | Mrigashira | Ardra | Punarvasu | Pushya | Ashlesha | Magha | PurvaPhalguni | UttaraPhalguni | Hasta | Chitra | Swati | Vishakha | Anuradha | Jyeshtha | Mula | PurvaAshadha | UttaraAshadha | Shravana | Dhanishtha | Shatabhisha | PurvaBhadrapada | UttaraBhadrapada | Revati |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ashvini | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Bharani | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| Krittika | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| Rohini | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| Mrigashira | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| Ardra | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| Punarvasu | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| Pushya | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| Ashlesha | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Magha | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| PurvaPhalguni | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| UttaraPhalguni | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| Hasta | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| Chitra | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| Swati | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| Vishakha | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| Anuradha | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| Jyeshtha | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Mula | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| PurvaAshadha | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| UttaraAshadha | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| Shravana | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| Dhanishtha | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| Shatabhisha | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| PurvaBhadrapada | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| UttaraBhadrapada | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| Revati | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |

**Rasi count bride -> groom** (rows = girl, cols = boy)

|  | Mesha | Vrishabha | Mithuna | Karka | Simha | Kanya | Tula | Vrischika | Dhanu | Makara | Kumbha | Mina |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mesha | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| Vrishabha | 12 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| Mithuna | 11 | 12 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| Karka | 10 | 11 | 12 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| Simha | 9 | 10 | 11 | 12 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| Kanya | 8 | 9 | 10 | 11 | 12 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| Tula | 7 | 8 | 9 | 10 | 11 | 12 | 1 | 2 | 3 | 4 | 5 | 6 |
| Vrischika | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 1 | 2 | 3 | 4 | 5 |
| Dhanu | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 1 | 2 | 3 | 4 |
| Makara | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 1 | 2 | 3 |
| Kumbha | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 1 | 2 |
| Mina | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 1 |

### Lists (verbatim membership)

- **friendships_MC_6_27**: `{"Su": {"F": ["Ma", "Ju", "Mo"], "E": ["Ve", "Sa"]}, "Mo": {"F": ["Me", "Su"], "E": []}, "Ma": {"F": ["Mo", "Ju", "Su"], "E": ["Me"]}, "Me": {"F": ["Ve", "Su"], "E": ["Mo"]}, "Ju": {"F": ["Su", "Ma", "Mo"], "E": ["Me", "Ve"]}, "Ve": {"F": ["Me", "Sa"], "E": ["Mo", "Su"]}, "Sa": {"F": ["Ve", "Me"], "E": ["Mo", "Su", "Ma"]}}`
- **friendships_Kalaprakasika_p74**: `{"Ma": {"F": ["Me", "Ve"], "E": ["Su", "Mo", "Ju", "Sa"]}, "Ve": {"F": ["Ma", "Me", "Ju", "Sa"], "E": ["Su", "Mo"]}, "Me": {"F": ["Mo", "Ma", "Ju", "Ve", "Sa"], "E": ["Su"]}, "Mo": {"F": ["Me", "Ju"], "E": []}, "Su": {"F": ["Ju"], "E": ["Mo", "Ma", "Me", "Ve", "Sa"]}, "Ju": {"F": ["Su", "Mo", "Me", "Ve", "Sa"], "E": ["Ma"]}, "Sa": {"F": [], "E": ["Ju"]}}`
- **friends_PM_XXI_19**: `{"Su": ["Ju"], "Mo": ["Me", "Ju"], "Ma": ["Me", "Ve"], "Me": ["Mo", "Ma", "Ju", "Ve", "Sa"], "Ju": ["Su", "Mo", "Me", "Sa"], "Ve": ["Ma", "Me", "Ju", "Sa"], "Sa": ["Me", "Ju", "Ve"]}`
- **KP_yoni_hostile**: `[["Vanara", "Mesha"], ["Mriga", "Gaja"], ["Ashva", "Mahisha"], ["Go", "Vyaghra"], ["Mushaka", "Marjara"], ["Sarpa", "Mushaka"], ["Sarpa", "Nakula"], ["Shvana", "Mriga"]]`
- **Raman_yoni_hostile**: `[["Go", "Vyaghra"], ["Gaja", "Simha"], ["Ashva", "Mahisha"], ["Shvana", "Mriga"], ["Sarpa", "Nakula"], ["Vanara", "Marjara"], ["Marjara", "Mushaka"]]`
- **MC_mahavaira**: `[["Ashva", "Mahisha"], ["Simha", "Gaja"], ["Mesha", "Vanara"], ["Nakula", "Sarpa"], ["Mriga", "Shvana"], ["Marjara", "Mushaka"], ["Vyaghra", "Go"]]`
- **vedha_pairs**: `[["Ashvini", "Jyeshtha"], ["Bharani", "Anuradha"], ["Krittika", "Vishakha"], ["Rohini", "Swati"], ["Ardra", "Shravana"], ["Punarvasu", "UttaraAshadha"], ["Pushya", "PurvaAshadha"], ["Ashlesha", "Mula"], ["Magha", "Revati"], ["PurvaPhalguni", "UttaraBhadrapada"], ["UttaraPhalguni", "PurvaBhadrapada"], ["Hasta", "Shatabhisha"]]`
- **vedha_triple**: `["Mrigashira", "Chitra", "Dhanishtha"]`
- **mahendra_counts**: `[4, 7, 10, 13, 16, 19, 22, 25]`
- **KP_dina_good_taras**: `[2, 4, 6, 8]`
- **KP_dina_bad_taras**: `[3, 5, 7]`
- **KP_paryaya2_bad_pada_by_tara**: `{"3": 1, "5": 4, "7": 3}`
- **KP_bad_star_pairs**: `[["Krittika", "Ashlesha"], ["Ashlesha", "Swati"], ["Chitra", "PurvaAshadha"], ["Anuradha", "Dhanishtha"], ["Dhanishtha", "Bharani"], ["Shatabhisha", "Krittika"]]`
- **KP_good_star_pairs**: `[["Ardra", "UttaraPhalguni"], ["PurvaPhalguni", "Anuradha"], ["Chitra", "Pushya"], ["Punarvasu", "Hasta"]]`
- **KP_other_pair_notes**: `[["Jyeshtha", "Shatabhisha", "incline to ruin the family"], ["UttaraPhalguni", "Mrigashira", "death"], ["Hasta", "Mula", "pecuniary loss"]]`
- **KP_ordered_pair_effects_groom_bride**: `[["Rohini", "Magha", "many sons"], ["PurvaBhadrapada", "Rohini", "many sons"], ["Ashvini", "Punarvasu", "daughters"], ["Swati", "UttaraAshadha", "daughters"], ["Revati", "Ardra", "rancour"], ["Jyeshtha", "UttaraPhalguni", "rancour"], ["Vishakha", "Magha", "wicked sons"], ["Vishakha", "Shravana", "become enemies"], ["Ashvini", "Shravana", "live apart"], ["UttaraBhadrapada", "Mrigashira", "widowhood"], ["UttaraAshadha", "Revati", "enjoyment"], ["Mula", "PurvaBhadrapada", "prosperity"], ["PurvaAshadha", "UttaraBhadrapada", "mutual affection"], ["Bharani", "Pushya", "affluence"]]`
- **KP_same_star_excellent**: `["Rohini", "Ardra", "Magha", "Hasta", "Vishakha", "Shravana", "UttaraBhadrapada", "Revati"]`
- **KP_same_star_neutral**: `["Ashvini", "Krittika", "Mrigashira", "Punarvasu", "Pushya", "PurvaPhalguni", "UttaraPhalguni", "Chitra", "Anuradha", "PurvaAshadha", "UttaraAshadha"]`
- **KP_same_star_avoid**: `["Bharani", "Ashlesha", "Swati", "Jyeshtha", "Mula", "Dhanishtha", "Shatabhisha", "PurvaBhadrapada"]`
- **KP_same_sign_order_exempt_pairs**: `[["Bharani", "Krittika"], ["Dhanishtha", "Shatabhisha"], ["Pushya", "Ashlesha"]]`
- **KP_groom_next_allowed_bride_stars**: `["Ashvini", "Krittika", "Mrigashira", "Magha", "Hasta", "Swati", "PurvaAshadha", "Shatabhisha"]`
- **KP_rasi_6th_good_pairs_bride_groom**: `[["Mesha", "Kanya"], ["Dhanu", "Vrishabha"], ["Tula", "Mina"], ["Kumbha", "Karka"], ["Simha", "Makara"], ["Mithuna", "Vrischika"]]`
- **Jyotirnibandha_same_star_ok**: `["Rohini", "Ardra", "Magha", "Vishakha", "Pushya", "Shravana", "Revati", "UttaraPhalguni", "UttaraAshadha", "UttaraBhadrapada"]`
- **PM_same_star_forbidden**: `["Jyeshtha", "Mula", "PurvaAshadha", "Pushya", "Ashlesha", "Magha", "Hasta", "Rohini", "Dhanishtha", "Shatabhisha", "Ardra", "Bharani"]`
- **bhakoot_inimical_1_7**: `[["Makara", "Karka"], ["Simha", "Kumbha"]]`
- **bhakoot_inimical_4_10**: `[["Tula", "Makara"], ["Simha", "Vrishabha"], ["Karka", "Mesha"], ["Mina", "Mithuna"], ["Kanya", "Dhanu"], ["Vrischika", "Kumbha"]]`
- **mitra_shadashtaka_Jaganmohana**: `[["Karka", "Mesha"], ["Vrishabha", "Tula"], ["Karka", "Dhanu"], ["Mina", "Simha"], ["Makara", "Mithuna"], ["Kanya", "Kumbha"]]`
- **PM_gotra_XXI_35**: `{"Marichi": ["Ashvini", "PurvaPhalguni", "Swati", "Abhijit"], "Vasishtha": ["Bharani", "Ashlesha", "Vishakha", "Shravana"], "Angirasa": ["Krittika", "Magha", "Anuradha", "Dhanishtha"], "Atri": ["Rohini", "PurvaPhalguni(OCR duplicate 'Pubba')", "Jyeshtha", "Shatabhisha"], "Pulaha": ["Mrigashira", "UttaraPhalguni('Uttara')", "Mula", "PurvaBhadrapada"], "Kratu": ["Punarvasu", "Chitra", "UttaraAshadha", "Revati"]}`
- **PM_rina_varga_XXI_60**: `{"1": ["Ardra", "Hasta", "PurvaAshadha", "UttaraAshadha"], "2": ["Krittika", "Rohini", "Mrigashira", "Magha", "PurvaPhalguni", "UttaraPhalguni", "Anuradha", "Jyeshtha", "Mula", "Dhanishtha", "Shatabhisha", "PurvaBhadrapada"], "3": ["Ashvini", "Bharani", "Punarvasu", "Pushya", "Ashlesha", "Chitra", "Swati", "Vishakha", "UttaraAshadha", "Shravana", "Revati"]}`
- **kaksha_lords_PM_XXI_53**: `["Sa", "Ju", "Ma", "Su", "Ve", "Me", "Mo", "Lagna"]`
- **kuja_houses**: `{"MC_PIYUSHADHARA_LAGNA_VERSE": [1, 12, 4, 7, 8], "KERALA_RAMAN_DHANA_VERSE": [2, 12, 4, 7, 8]}`
- **kuja_sign_exempt_Raman_p99**: `{"2": ["Mithuna", "Kanya"], "12": ["Vrishabha", "Tula"], "4": ["Mesha", "Vrischika"], "7": ["Makara", "Karka"], "8": ["Dhanu", "Mina"]}`
- **kuja_absolute_exempt_signs**: `["Kumbha", "Simha"]`
- **kuja_reference_strength_Raman_p99**: `{"LAGNA": 1, "MOON": 2, "VENUS": 3}`
- **planet_varna_Maniprabha_p175**: `{"Ju": "Brahmana", "Ve": "Brahmana", "Su": "Kshatriya", "Ma": "Kshatriya", "Mo": "Vaishya", "Me": "Shudra", "Sa": "Chandala"}`
- **pada_nadi_sequence_Raman_p92**: `["Vata", "Pitta", "Shleshma", "Shleshma", "Pitta", "Vata"]`
- **stars28_for_4nadi_from_Krittika**: `["Krittika", "Rohini", "Mrigashira", "Ardra", "Punarvasu", "Pushya", "Ashlesha", "Magha", "PurvaPhalguni", "UttaraPhalguni", "Hasta", "Chitra", "Swati", "Vishakha", "Anuradha", "Jyeshtha", "Mula", "PurvaAshadha", "UttaraAshadha", "Abhijit", "Shravana", "Dhanishtha", "Shatabhisha", "PurvaBhadrapada", "UttaraBhadrapada", "Revati", "Ashvini", "Bharani"]`
- **varga_koota_MC_6_37**: `{"vargas": ["a(vowels):Garuda", "ka:Marjara", "cha:Simha", "Ta:Shvana", "ta:Sarpa", "pa:Mushaka", "ya:Mriga", "sha:Mesha"], "enemy": "5th from own"}`

## 4. Decision table (every terminal path)

| # | system | condition (in order) | status | valid | reason / citation |
|---|---|---|---|---|---|
| 1 | top | boy nakshatra or pada absent | boy_missing_star | false | validation |
| 2 | top | boy nakshatra not integer in [1,27] | boy_bad_nakshatra | false | validation |
| 3 | top | boy pada not integer in [1,4] | boy_bad_pada | false | validation |
| 4 | top | boy supplied rashi != derived | boy_rashi_inconsistent | false | validation |
| 5-8 | top | same four checks for girl | girl_missing_star / girl_bad_nakshatra / girl_bad_pada / girl_rashi_inconsistent | false | validation |
| 9 | AK | same star, same pada | ak_reject_same_star_same_pada | true | Narada/Vasishtha p277 |
| 10 | AK | same star, SAME_STAR_LIST=JYOTIRNIBANDHA, star not listed | ak_reject_same_star_not_in_list | true | p278 |
| 11 | AK | same star, SAME_STAR_LIST=PRASNA_MARGA_XXI_15, star listed | ak_reject_same_star_pm_forbidden | true | PM XXI.15 |
| 12 | AK | VASHYA_SCHEME != MC_MANIPRABHA_4X4 | ak_config_unsupported_vashya | false | no source table |
| 13 | AK | YONI_CELL_POLICY=OWNER_DECISION_REQUIRED and pair hits asymmetric cell | ak_yoni_cell_unresolved | false | C-02 |
| 14 | AK | nadi dosha remains after overrides, NADI_DOSHA_IS_VETO | ak_reject_nadi_dosha | true | MC 6.34, Narada p275 |
| 15 | AK | bad bhakoot not cancelled AND graha-maitri dosha not cancelled, gate on | ak_reject_bhakoot_and_grahamaitri_both_bad | true | Maniprabha on MC 6.33 |
| 16 | AK | THRESHOLD=MORE_THAN_HALF_18, total > 18 | ak_pass_more_than_half | true | Maniprabha p174 |
| 17 | AK | THRESHOLD=MORE_THAN_HALF_18, total <= 18 | ak_censured_not_more_than_half | true | Maniprabha p174 |
| 18 | AK | good bhakoot, total in [0,16) | ak_censured_good_bhakoot | true | p174 |
| 19 | AK | good bhakoot, [16,20) | ak_madhyama_good_bhakoot | true | p174 |
| 20 | AK | good bhakoot, [20,30) | ak_uttama_good_bhakoot | true | p174 |
| 21 | AK | good bhakoot, [30,36] | ak_uttamottama_good_bhakoot | true | p174 |
| 22 | AK | bad bhakoot (raw), [0,20] | ak_censured_bad_bhakoot | true | p174 |
| 23 | AK | bad bhakoot, (20,25) | ak_madhyama_bad_bhakoot | true | p174 |
| 24 | AK | bad bhakoot, [25,30) | ak_uttama_bad_bhakoot | true | p174 |
| 25 | AK | bad bhakoot, [30,36] | ak_uttamottama_bad_bhakoot | true | p174 |
| 26 | AK | band censured, LOW_SCORE_PARIHARA_OVERRIDE, overrides fired, no dosha left | ak_censured_overridden_by_parihara | true | Maniprabha p190 |
| 27 | DK | DK_RAJJU_DINA_MANDATORY and (rajju or dina fails) | dk_reject_rajju_or_dina_missing | true | KP p76 (T2) |
| 28 | DK | agreements >= 5 | dk_pass_min_agreements | true | KP p76 |
| 29 | DK | agreements < 5 | dk_refer_to_omen | true | KP p76 |
| 30 | KJ | kuja input absent for a person | kuja_input_missing -> pair kuja_not_evaluated | false | - |
| 31 | KJ | mars_sign invalid | kuja_bad_mars_sign -> kuja_not_evaluated | false | - |
| 32 | KJ | house not integer in [1,12] | kuja_bad_house -> kuja_not_evaluated | false | - |
| 33 | KJ | no reference gives a dosha house after sign exceptions | kuja_none | true | Raman p99-100 |
| 34 | KJ | dosha but Mars conj Jupiter/Moon | kuja_cancelled_conjunction | true | Raman p100 |
| 35 | KJ | dosha but benefic aspect (option) | kuja_cancelled_benefic_aspect | true | BPHS secondary |
| 36 | KJ | dosha stands | kuja_present (strength 1 Lagna / 2 Moon / 3 Venus) | true | Raman p98-99 |
| 37 | KJ | both kuja_present, mutual cancel on | kuja_cancelled_mutual | true | Raman p99 |
| 38 | KJ | exactly one kuja_present (or both with mutual cancel off) | kuja_one_sided | true | - |
| 39 | KJ | neither present | kuja_clear | true | - |
| 40 | PM | both mutual_love, override on | pm_accept_chitta_override | true | PM XXI.54 |
| 41 | PM | core four items good | pm_core_agree | true | PM XXI.69 |
| 42 | PM | otherwise | pm_core_incomplete | true | PM XXI.69 |
| 43 | top | all inputs valid | report_both_modes (WITH and WITHOUT bundles, cancellations_fired) | true | R-EN-01, R-OW-04 |

## 5. Mapping of the 15 requirements to code

| # | requirement | where |
|---|---|---|
| 1 | every input, step, table, threshold, exception in evaluation order | sections 1, 3, 3.1; rules.json `order` |
| 2 | each rule tied to citation with tier | section 2; rules.json/csv |
| 3 | regional variants as named config, never merged | section 2.1; config_options.json; R-EN-01 report_only |
| 4 | Nadi 3/4/5 | NADI_REGION, NADI_COMBINATION, NADI5_INCLUDE_ABHIJIT, NADI4_INDEX/NADI5_INDEX, pada table nadi4/nadi5 columns; tests T14, T14b |
| 5 | Kuja 1-12-4-7-8 vs 2-12-4-7-8 from Lagna/Moon/Venus | KUJA_HOUSE_SCHEME, KUJA_REFERENCES, KUJA_PERSON; tests T15-T19 |
| 6 | Stree Deergha 13/7/15 | DK_STREE_DEERGHA, PM_STREE_DEERGHA; tests T22, T22b |
| 7 | Vashya MC vs modern split | VASHYA_SCHEME (modern returns ak_config_unsupported_vashya, unsourced) |
| 8 | Graha Maitri 1/0.5 vs 2/1 conflict | GRAHA_MAITRI_SCHEME; C-01; tests T12, T12b |
| 9 | 4 asymmetric Yoni cells | YONI_CELL_POLICY; C-02; yoni_scan_check.json; test T11 |
| 10 | universal pseudocode, RESULT shape | section 3 |
| 11 | named booleans, named thresholds, explicit endpoints | AK_BOOLEANS, constants block, AK_BAND comments |
| 12 | separate selection/evaluation/comparison, fallback on every branch, early RETURN | DERIVE (selection), EVAL_* (evaluation), AK_BAND / count>=5 (comparison); every IF chain ends in ELSE |
| 13 | boolean flags for optional rules; named overrides | config booleans; AK_OVERRIDES O-1..O-7, KP_EXCEPTION_*, RAMAN_* |
| 14 | unique status + reason per terminal path | section 4 |
| 15 | edge-case tests incl. same nakshatra/rashi, pada boundaries, cancellation chains, malformed input | section 6; tests.json |

## 6. Test run with hand traces (both modes per case, D-4)

Notation: boy/girl = nakshatra#pada. Counts are inclusive. Points listed Varna, Vashya, Tara, Yoni, Graha-maitri, Gana, Bhakoot, Nadi.

### T01_same_star_same_pada
- boy Rohini#2, girl Rohini#2; config overrides: `{}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_reject_same_star_same_pada` | `ak_reject_same_star_same_pada` | no |
| dashakoota | `dk_pass_min_agreements` | `dk_pass_min_agreements` | no |
| kuja | `kuja_not_evaluated` | `kuja_not_evaluated` | no |
| prasna_marga | `pm_core_incomplete` | `pm_core_incomplete` | no |

- [WITH] Ashtakoota -> `ak_reject_same_star_same_pada` (Narada/Vasishtha via Piyushadhara p277: same star and same rashi and no pada difference)
- [WITH] Dashakoota: count bride->groom 1 (tara 1, paryaya 1), rasi count 1; checks {"dina": true, "gana": true, "mahendra": false, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides ['KP_EXCEPTION_RAJJU', 'RAMAN_SD'] -> 8/10 -> `dk_pass_min_agreements`
- [WITH] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITH] Prasna Marga -> `pm_core_incomplete` core agreeing 1/4; gana item `good`
- [WITHOUT] Ashtakoota -> `ak_reject_same_star_same_pada` (Narada/Vasishtha via Piyushadhara p277: same star and same rashi and no pada difference)
- [WITHOUT] Dashakoota: count bride->groom 1 (tara 1, paryaya 1), rasi count 1; checks {"dina": true, "gana": true, "mahendra": false, "stree_deergha": false, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": false, "vedha": true}; overrides none -> 6/10 -> `dk_pass_min_agreements`
- [WITHOUT] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITHOUT] Prasna Marga -> `pm_core_incomplete` core agreeing 1/4; gana item `good`
- cancellations fired (WITH): dashakoota:KP_EXCEPTION_RAJJU [T0], dashakoota:RAMAN_SD [T0 / T4 truncated]

### T02_same_star_diff_pada_same_rashi
- boy Bharani#1, girl Bharani#2; config overrides: `{}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_uttama_good_bhakoot` | `ak_reject_nadi_dosha` | yes |
| dashakoota | `dk_pass_min_agreements` | `dk_pass_min_agreements` | no |
| kuja | `kuja_not_evaluated` | `kuja_not_evaluated` | no |
| prasna_marga | `pm_core_incomplete` | `pm_core_incomplete` | no |

- derive: boy rashi Mesha (lord Ma, navamsha lord Su); girl rashi Mesha (lord Ma, navamsha lord Me); bhakoot pair [1]
- [WITH] AK points: 1, 2, 3, 4, 5, 6, 7, 0 = raw 28 (restored 36); overrides ['NADI_CANCELLED_MC_6_36']; flags none; doshas remaining none
- [WITH] Ashtakoota -> `ak_uttama_good_bhakoot` (20<=t<30 good)
- [WITH] Dashakoota: count bride->groom 1 (tara 1, paryaya 1), rasi count 1; checks {"dina": false, "gana": true, "mahendra": false, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides ['KP_EXCEPTION_RAJJU', 'RAMAN_SD'] -> 7/10 -> `dk_pass_min_agreements`
- [WITH] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITH] Prasna Marga -> `pm_core_incomplete` core agreeing 1/4; gana item `good`
- [WITHOUT] AK points: 1, 2, 3, 4, 5, 6, 7, 0 = raw 28 (restored 28); overrides none; flags none; doshas remaining ['nadi']
- [WITHOUT] Ashtakoota -> `ak_reject_nadi_dosha` (MC 6.34 + Narada (p275): ekanadi rejected even with all gunas)
- [WITHOUT] Dashakoota: count bride->groom 1 (tara 1, paryaya 1), rasi count 1; checks {"dina": false, "gana": true, "mahendra": false, "stree_deergha": false, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": false, "vedha": true}; overrides none -> 5/10 -> `dk_pass_min_agreements`
- [WITHOUT] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITHOUT] Prasna Marga -> `pm_core_incomplete` core agreeing 1/4; gana item `good`
- cancellations fired (WITH): ashtakoota:NADI_CANCELLED_MC_6_36 [T0], dashakoota:KP_EXCEPTION_RAJJU [T0], dashakoota:RAMAN_SD [T0 / T4 truncated]

### T03_same_star_diff_rashi_pada_boundary_chain
- boy Krittika#1, girl Krittika#2; config overrides: `{}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_censured_overridden_by_parihara` | `ak_reject_nadi_dosha` | yes |
| dashakoota | `dk_pass_min_agreements` | `dk_pass_min_agreements` | no |
| kuja | `kuja_not_evaluated` | `kuja_not_evaluated` | no |
| prasna_marga | `pm_core_incomplete` | `pm_core_incomplete` | no |

- derive: boy rashi Mesha (lord Ma, navamsha lord Ju); girl rashi Vrishabha (lord Ve, navamsha lord Sa); bhakoot pair [2, 12]
- [WITH] AK points: 1, 2, 3, 4, 3, 6, 0, 0 = raw 19 (restored 34); overrides ['NADI_CANCELLED_MC_6_36', 'BHAKOOT_CANCELLED_MC_6_32:tara_clean']; flags none; doshas remaining none
- [WITH] Ashtakoota -> `ak_censured_overridden_by_parihara` (Maniprabha mantavya: low gunas but doshas cancelled)
- [WITH] Dashakoota: count bride->groom 1 (tara 1, paryaya 1), rasi count 12; checks {"dina": true, "gana": true, "mahendra": false, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides ['KP_EXCEPTION_RAJJU', 'RAMAN_SD'] -> 8/10 -> `dk_pass_min_agreements`
- [WITH] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITH] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `good`
- [WITHOUT] AK points: 1, 2, 3, 4, 3, 6, 0, 0 = raw 19 (restored 19); overrides none; flags none; doshas remaining ['nadi', 'bhakoot']
- [WITHOUT] Ashtakoota -> `ak_reject_nadi_dosha` (MC 6.34 + Narada (p275): ekanadi rejected even with all gunas)
- [WITHOUT] Dashakoota: count bride->groom 1 (tara 1, paryaya 1), rasi count 12; checks {"dina": true, "gana": true, "mahendra": false, "stree_deergha": false, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": false, "vedha": true}; overrides none -> 6/10 -> `dk_pass_min_agreements`
- [WITHOUT] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITHOUT] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `good`
- cancellations fired (WITH): ashtakoota:NADI_CANCELLED_MC_6_36 [T0], ashtakoota:BHAKOOT_CANCELLED_MC_6_32:tara_clean [T0], ashtakoota:LOW_SCORE_PARIHARA_OVERRIDE [T2], dashakoota:KP_EXCEPTION_RAJJU [T0], dashakoota:RAMAN_SD [T0 / T4 truncated]

### T03b_same_chain_previous_default_not_clean
- boy Krittika#1, girl Krittika#2; config overrides: `{"NADI_CANCELLED_COUNTS_AS_CLEAN": false}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_censured_overridden_by_parihara` | `ak_reject_nadi_dosha` | yes |
| dashakoota | `dk_pass_min_agreements` | `dk_pass_min_agreements` | no |
| kuja | `kuja_not_evaluated` | `kuja_not_evaluated` | no |
| prasna_marga | `pm_core_incomplete` | `pm_core_incomplete` | no |

- derive: boy rashi Mesha (lord Ma, navamsha lord Ju); girl rashi Vrishabha (lord Ve, navamsha lord Sa); bhakoot pair [2, 12]
- [WITH] AK points: 1, 2, 3, 4, 3, 6, 0, 0 = raw 19 (restored 34); overrides ['NADI_CANCELLED_MC_6_36', 'BHAKOOT_CANCELLED_MC_6_32:tara_clean']; flags none; doshas remaining none
- [WITH] Ashtakoota -> `ak_censured_overridden_by_parihara` (Maniprabha mantavya: low gunas but doshas cancelled)
- [WITH] Dashakoota: count bride->groom 1 (tara 1, paryaya 1), rasi count 12; checks {"dina": true, "gana": true, "mahendra": false, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides ['KP_EXCEPTION_RAJJU', 'RAMAN_SD'] -> 8/10 -> `dk_pass_min_agreements`
- [WITH] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITH] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `good`
- [WITHOUT] AK points: 1, 2, 3, 4, 3, 6, 0, 0 = raw 19 (restored 19); overrides none; flags none; doshas remaining ['nadi', 'bhakoot']
- [WITHOUT] Ashtakoota -> `ak_reject_nadi_dosha` (MC 6.34 + Narada (p275): ekanadi rejected even with all gunas)
- [WITHOUT] Dashakoota: count bride->groom 1 (tara 1, paryaya 1), rasi count 12; checks {"dina": true, "gana": true, "mahendra": false, "stree_deergha": false, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": false, "vedha": true}; overrides none -> 6/10 -> `dk_pass_min_agreements`
- [WITHOUT] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITHOUT] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `good`
- cancellations fired (WITH): ashtakoota:NADI_CANCELLED_MC_6_36 [T0], ashtakoota:BHAKOOT_CANCELLED_MC_6_32:tara_clean [T0], ashtakoota:LOW_SCORE_PARIHARA_OVERRIDE [T2], dashakoota:KP_EXCEPTION_RAJJU [T0], dashakoota:RAMAN_SD [T0 / T4 truncated]
- single-config variant (`evaluate_single` with the pinned option): `{"ashtakoota": "ak_censured_bad_bhakoot", "dashakoota": "dk_pass_min_agreements", "kuja": "kuja_not_evaluated", "prasna_marga": "pm_core_incomplete"}`

### T04_same_rashi_diff_star_same_nadi
- boy Krittika#3, girl Rohini#2; config overrides: `{}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_uttama_good_bhakoot` | `ak_reject_nadi_dosha` | yes |
| dashakoota | `dk_pass_min_agreements` | `dk_pass_min_agreements` | no |
| kuja | `kuja_not_evaluated` | `kuja_not_evaluated` | no |
| prasna_marga | `pm_core_incomplete` | `pm_core_incomplete` | no |

- derive: boy rashi Vrishabha (lord Ve, navamsha lord Sa); girl rashi Vrishabha (lord Ve, navamsha lord Ve); bhakoot pair [1]
- [WITH] AK points: 1, 2, 3, 1, 5, 1, 7, 0 = raw 20 (restored 28); overrides ['NADI_CANCELLED_MC_6_36', 'GANA_CANCELLED_MC_6_36']; flags none; doshas remaining none
- [WITH] Ashtakoota -> `ak_uttama_good_bhakoot` (20<=t<30 good)
- [WITH] Dashakoota: count bride->groom 27 (tara 9, paryaya 3), rasi count 1; checks {"dina": true, "gana": true, "mahendra": false, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides ['KP_EXCEPTION_GANA'] -> 8/10 -> `dk_pass_min_agreements`
- [WITH] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITH] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `ordinary`
- [WITHOUT] AK points: 1, 2, 3, 1, 5, 1, 7, 0 = raw 20 (restored 20); overrides none; flags none; doshas remaining ['nadi', 'gana']
- [WITHOUT] Ashtakoota -> `ak_reject_nadi_dosha` (MC 6.34 + Narada (p275): ekanadi rejected even with all gunas)
- [WITHOUT] Dashakoota: count bride->groom 27 (tara 9, paryaya 3), rasi count 1; checks {"dina": true, "gana": false, "mahendra": false, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides none -> 7/10 -> `dk_pass_min_agreements`
- [WITHOUT] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITHOUT] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `ordinary`
- cancellations fired (WITH): ashtakoota:NADI_CANCELLED_MC_6_36 [T0], ashtakoota:GANA_CANCELLED_MC_6_36 [T0], dashakoota:KP_EXCEPTION_GANA [T0]

### T05_pada_boundary_punarvasu3_vs_4
- boy Punarvasu#3, girl Punarvasu#4; config overrides: `{}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_censured_bad_bhakoot` | `ak_reject_nadi_dosha` | yes |
| dashakoota | `dk_pass_min_agreements` | `dk_pass_min_agreements` | no |
| kuja | `kuja_not_evaluated` | `kuja_not_evaluated` | no |
| prasna_marga | `pm_core_incomplete` | `pm_core_incomplete` | no |

- derive: boy rashi Mithuna (lord Me, navamsha lord Me); girl rashi Karka (lord Mo, navamsha lord Mo); bhakoot pair [2, 12]
- [WITH] AK points: 0, 0.5, 3, 4, 1, 6, 0, 0 = raw 14.5 (restored 29.5); overrides ['NADI_CANCELLED_MC_6_36', 'BHAKOOT_CANCELLED_MC_6_32:tara_clean+rashi_vashya']; flags none; doshas remaining ['grahamaitri']
- [WITH] Ashtakoota -> `ak_censured_bad_bhakoot` (Maniprabha p174: <=20 censured (bad bhakoot))
- [WITH] Dashakoota: count bride->groom 1 (tara 1, paryaya 1), rasi count 12; checks {"dina": true, "gana": true, "mahendra": false, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides ['KP_EXCEPTION_RAJJU', 'RAMAN_SD'] -> 8/10 -> `dk_pass_min_agreements`
- [WITH] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITH] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `good`
- [WITHOUT] AK points: 0, 0.5, 3, 4, 1, 6, 0, 0 = raw 14.5 (restored 14.5); overrides none; flags none; doshas remaining ['nadi', 'bhakoot', 'grahamaitri']
- [WITHOUT] Ashtakoota -> `ak_reject_nadi_dosha` (MC 6.34 + Narada (p275): ekanadi rejected even with all gunas)
- [WITHOUT] Dashakoota: count bride->groom 1 (tara 1, paryaya 1), rasi count 12; checks {"dina": true, "gana": true, "mahendra": false, "stree_deergha": false, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": false, "vedha": true}; overrides none -> 6/10 -> `dk_pass_min_agreements`
- [WITHOUT] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITHOUT] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `good`
- cancellations fired (WITH): ashtakoota:NADI_CANCELLED_MC_6_36 [T0], ashtakoota:BHAKOOT_CANCELLED_MC_6_32:tara_clean+rashi_vashya [T0], dashakoota:KP_EXCEPTION_RAJJU [T0], dashakoota:RAMAN_SD [T0 / T4 truncated]

### T06_reject_nadi
- boy Ashvini#1, girl Ardra#1; config overrides: `{}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_madhyama_good_bhakoot` | `ak_reject_nadi_dosha` | yes |
| dashakoota | `dk_pass_min_agreements` | `dk_pass_min_agreements` | no |
| kuja | `kuja_not_evaluated` | `kuja_not_evaluated` | no |
| prasna_marga | `pm_core_incomplete` | `pm_core_incomplete` | no |

- derive: boy rashi Mesha (lord Ma, navamsha lord Ma); girl rashi Mithuna (lord Me, navamsha lord Ju); bhakoot pair [3, 11]
- [WITH] AK points: 1, 1, 1.5, 2, 0.5, 5, 7, 0 = raw 18 (restored 26); overrides ['NADI_CANCELLED_RAJAKOOTA', 'GM_CANCELLED_VASISHTHA']; flags none; doshas remaining none
- [WITH] Ashtakoota -> `ak_madhyama_good_bhakoot` (16<=t<20 middling)
- [WITH] Dashakoota: count bride->groom 23 (tara 5, paryaya 3), rasi count 11; checks {"dina": true, "gana": true, "mahendra": false, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides none -> 8/10 -> `dk_pass_min_agreements`
- [WITH] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITH] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `fairly_good`
- [WITHOUT] AK points: 1, 1, 1.5, 2, 0.5, 5, 7, 0 = raw 18 (restored 18); overrides none; flags none; doshas remaining ['nadi', 'grahamaitri']
- [WITHOUT] Ashtakoota -> `ak_reject_nadi_dosha` (MC 6.34 + Narada (p275): ekanadi rejected even with all gunas)
- [WITHOUT] Dashakoota: count bride->groom 23 (tara 5, paryaya 3), rasi count 11; checks {"dina": true, "gana": true, "mahendra": false, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides none -> 8/10 -> `dk_pass_min_agreements`
- [WITHOUT] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITHOUT] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `fairly_good`
- cancellations fired (WITH): ashtakoota:NADI_CANCELLED_RAJAKOOTA [T2], ashtakoota:GM_CANCELLED_VASISHTHA [T0]

### T07_bhakoot_6_8_cancel_same_lord
- boy Ashvini#1, girl Anuradha#1; config overrides: `{}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_madhyama_bad_bhakoot` | `ak_madhyama_bad_bhakoot` | no |
| dashakoota | `dk_pass_min_agreements` | `dk_pass_min_agreements` | no |
| kuja | `kuja_not_evaluated` | `kuja_not_evaluated` | no |
| prasna_marga | `pm_core_incomplete` | `pm_core_incomplete` | no |

- derive: boy rashi Mesha (lord Ma, navamsha lord Ma); girl rashi Vrischika (lord Ma, navamsha lord Su); bhakoot pair [6, 8]
- [WITH] AK points: 0, 0, 1.5, 2, 5, 6, 0, 8 = raw 22.5 (restored 29.5); overrides ['BHAKOOT_CANCELLED_MC_6_32:same_lord+friendly_lords']; flags none; doshas remaining none
- [WITH] Ashtakoota -> `ak_madhyama_bad_bhakoot` (20<t<25 middling)
- [WITH] Dashakoota: count bride->groom 12 (tara 3, paryaya 2), rasi count 6; checks {"dina": false, "gana": true, "mahendra": false, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": true, "rajju": true, "vedha": true}; overrides ['KP_EXCEPTION_RASI', 'RAMAN_SD'] -> 8/10 -> `dk_pass_min_agreements`
- [WITH] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITH] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `good`
- [WITHOUT] AK points: 0, 0, 1.5, 2, 5, 6, 0, 8 = raw 22.5 (restored 22.5); overrides none; flags none; doshas remaining ['bhakoot']
- [WITHOUT] Ashtakoota -> `ak_madhyama_bad_bhakoot` (20<t<25 middling)
- [WITHOUT] Dashakoota: count bride->groom 12 (tara 3, paryaya 2), rasi count 6; checks {"dina": false, "gana": true, "mahendra": false, "stree_deergha": false, "yoni": true, "rasi": false, "rasyadhipati": true, "vasya": true, "rajju": true, "vedha": true}; overrides none -> 6/10 -> `dk_pass_min_agreements`
- [WITHOUT] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITHOUT] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `good`
- cancellations fired (WITH): ashtakoota:BHAKOOT_CANCELLED_MC_6_32:same_lord+friendly_lords [T0], dashakoota:KP_EXCEPTION_RASI [T0], dashakoota:RAMAN_SD [T0 / T4 truncated]

### T08_pass_high
- boy Pushya#1, girl Revati#4; config overrides: `{}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_uttama_bad_bhakoot` | `ak_uttama_bad_bhakoot` | no |
| dashakoota | `dk_pass_min_agreements` | `dk_pass_min_agreements` | no |
| kuja | `kuja_not_evaluated` | `kuja_not_evaluated` | no |
| prasna_marga | `pm_core_incomplete` | `pm_core_incomplete` | no |

- derive: boy rashi Karka (lord Mo, navamsha lord Su); girl rashi Mina (lord Ju, navamsha lord Ju); bhakoot pair [5, 9]
- [WITH] AK points: 1, 2, 3, 1, 4, 6, 0, 8 = raw 25 (restored 32); overrides ['BHAKOOT_CANCELLED_MC_6_32:tara_clean']; flags none; doshas remaining none
- [WITH] Ashtakoota -> `ak_uttama_bad_bhakoot` (25<=t<30 good)
- [WITH] Dashakoota: count bride->groom 9 (tara 9, paryaya 1), rasi count 5; checks {"dina": false, "gana": true, "mahendra": false, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides ['KP_EXCEPTION_RASI', 'RAMAN_SD'] -> 7/10 -> `dk_pass_min_agreements`
- [WITH] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITH] Prasna Marga -> `pm_core_incomplete` core agreeing 1/4; gana item `good`
- [WITHOUT] AK points: 1, 2, 3, 1, 4, 6, 0, 8 = raw 25 (restored 25); overrides none; flags none; doshas remaining ['bhakoot']
- [WITHOUT] Ashtakoota -> `ak_uttama_bad_bhakoot` (25<=t<30 good)
- [WITHOUT] Dashakoota: count bride->groom 9 (tara 9, paryaya 1), rasi count 5; checks {"dina": false, "gana": true, "mahendra": false, "stree_deergha": false, "yoni": true, "rasi": false, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides none -> 5/10 -> `dk_pass_min_agreements`
- [WITHOUT] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITHOUT] Prasna Marga -> `pm_core_incomplete` core agreeing 1/4; gana item `good`
- cancellations fired (WITH): ashtakoota:BHAKOOT_CANCELLED_MC_6_32:tara_clean [T0], dashakoota:KP_EXCEPTION_RASI [T0], dashakoota:RAMAN_SD [T0 / T4 truncated]

### T08b_uttamottama
- boy Mrigashira#1, girl Rohini#1; config overrides: `{"MODE": "ASHTAKOOTA"}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_uttamottama_good_bhakoot` | `ak_uttamottama_good_bhakoot` | no |

- derive: boy rashi Vrishabha (lord Ve, navamsha lord Su); girl rashi Vrishabha (lord Ve, navamsha lord Ma); bhakoot pair [1]
- [WITH] AK points: 1, 2, 3, 4, 5, 5, 7, 8 = raw 35 (restored 35); overrides none; flags none; doshas remaining none
- [WITH] Ashtakoota -> `ak_uttamottama_good_bhakoot` (30<=t<=36 best)
- [WITHOUT] AK points: 1, 2, 3, 4, 5, 5, 7, 8 = raw 35 (restored 35); overrides none; flags none; doshas remaining none
- [WITHOUT] Ashtakoota -> `ak_uttamottama_good_bhakoot` (30<=t<=36 best)
- cancellations fired (WITH): none

### T08c_censured_good_bhakoot_veto_off
- boy Ashvini#1, girl Shatabhisha#1; config overrides: `{"MODE": "ASHTAKOOTA", "NADI_DOSHA_IS_VETO": false, "LOW_SCORE_PARIHARA_OVERRIDE": false}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_censured_overridden_by_parihara` | `ak_censured_good_bhakoot` | yes |

- derive: boy rashi Mesha (lord Ma, navamsha lord Ma); girl rashi Kumbha (lord Sa, navamsha lord Ju); bhakoot pair [3, 11]
- [WITH] AK points: 1, 1, 1.5, 4, 0.5, 0, 7, 0 = raw 15 (restored 23); overrides ['NADI_CANCELLED_RAJAKOOTA', 'GANA_CANCELLED_ATRI', 'GM_CANCELLED_VASISHTHA']; flags none; doshas remaining none
- [WITH] Ashtakoota -> `ak_censured_overridden_by_parihara` (Maniprabha mantavya: low gunas but doshas cancelled)
- [WITHOUT] AK points: 1, 1, 1.5, 4, 0.5, 0, 7, 0 = raw 15 (restored 15); overrides none; flags none; doshas remaining ['nadi', 'gana', 'grahamaitri']
- [WITHOUT] Ashtakoota -> `ak_censured_good_bhakoot` (Maniprabha p174: <16 censured (good bhakoot))
- cancellations fired (WITH): ashtakoota:NADI_CANCELLED_RAJAKOOTA [T2], ashtakoota:GANA_CANCELLED_ATRI [T0], ashtakoota:GM_CANCELLED_VASISHTHA [T0], ashtakoota:LOW_SCORE_PARIHARA_OVERRIDE [T2]
- single-config variant (`evaluate_single` with the pinned option): `{"ashtakoota": "ak_censured_good_bhakoot"}`

### T08d_threshold_more_than_half
- boy Ashvini#1, girl Shatabhisha#1; config overrides: `{"MODE": "ASHTAKOOTA", "NADI_DOSHA_IS_VETO": false, "THRESHOLD_SCHEME": "MORE_THAN_HALF_18", "LOW_SCORE_PARIHARA_OVERRIDE": false}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_censured_overridden_by_parihara` | `ak_censured_not_more_than_half` | yes |

- derive: boy rashi Mesha (lord Ma, navamsha lord Ma); girl rashi Kumbha (lord Sa, navamsha lord Ju); bhakoot pair [3, 11]
- [WITH] AK points: 1, 1, 1.5, 4, 0.5, 0, 7, 0 = raw 15 (restored 23); overrides ['NADI_CANCELLED_RAJAKOOTA', 'GANA_CANCELLED_ATRI', 'GM_CANCELLED_VASISHTHA']; flags none; doshas remaining none
- [WITH] Ashtakoota -> `ak_censured_overridden_by_parihara` (Maniprabha mantavya: low gunas but doshas cancelled)
- [WITHOUT] AK points: 1, 1, 1.5, 4, 0.5, 0, 7, 0 = raw 15 (restored 15); overrides none; flags none; doshas remaining ['nadi', 'gana', 'grahamaitri']
- [WITHOUT] Ashtakoota -> `ak_censured_not_more_than_half` (Maniprabha p174: <=18)
- cancellations fired (WITH): ashtakoota:NADI_CANCELLED_RAJAKOOTA [T2], ashtakoota:GANA_CANCELLED_ATRI [T0], ashtakoota:GM_CANCELLED_VASISHTHA [T0], ashtakoota:LOW_SCORE_PARIHARA_OVERRIDE [T2]
- single-config variant (`evaluate_single` with the pinned option): `{"ashtakoota": "ak_censured_not_more_than_half"}`

### T09_missing_pada
- boy Ashvini#1, girl Mrigashira#None; config overrides: `{}`
- trace: VALIDATE -> `girl_missing_star` (girl: nakshatra or pada absent); early RETURN, valid=false (same in both modes).

### T10_malformed_nakshatra
- boy {'nakshatra': 28, 'pada': 1}, girl Ashvini#1; config overrides: `{}`
- trace: VALIDATE -> `boy_bad_nakshatra` (boy: nakshatra must be integer 1..27 (closed)); early RETURN, valid=false (same in both modes).

### T10b_rashi_inconsistent
- boy Ashvini#1, girl Mrigashira#1; config overrides: `{}`
- trace: VALIDATE -> `boy_rashi_inconsistent` (boy: supplied rashi disagrees with nakshatra+pada); early RETURN, valid=false (same in both modes).

### T11_yoni_asym_owner_decision
- boy Krittika#2, girl Ashvini#1; config overrides: `{"YONI_CELL_POLICY": "OWNER_DECISION_REQUIRED", "YONI_FORCE_SYMMETRY": "OFF", "MODE": "ASHTAKOOTA"}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_yoni_cell_unresolved` | `ak_yoni_cell_unresolved` | no |

- [WITH] Ashtakoota -> `ak_yoni_cell_unresolved` (Pair hits an asymmetric Yoni cell; owner decision required)
- [WITHOUT] Ashtakoota -> `ak_yoni_cell_unresolved` (Pair hits an asymmetric Yoni cell; owner decision required)
- cancellations fired (WITH): none

### T11b_yoni_owner_use_higher
- boy Krittika#2, girl Ashvini#1; config overrides: `{"MODE": "ASHTAKOOTA"}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_censured_bad_bhakoot` | `ak_censured_bad_bhakoot` | no |

- derive: boy rashi Vrishabha (lord Ve, navamsha lord Sa); girl rashi Mesha (lord Ma, navamsha lord Ma); bhakoot pair [2, 12]
- [WITH] AK points: 0, 2, 1.5, 3, 3, 2, 0, 8 = raw 19.5 (restored 19.5); overrides none; flags ['VARNA_LORD_EXCEPTION_APPLIED']; doshas remaining ['bhakoot', 'gana']
- [WITH] Ashtakoota -> `ak_censured_bad_bhakoot` (Maniprabha p174: <=20 censured (bad bhakoot))
- [WITHOUT] AK points: 0, 2, 1.5, 3, 3, 2, 0, 8 = raw 19.5 (restored 19.5); overrides none; flags none; doshas remaining ['bhakoot', 'gana']
- [WITHOUT] Ashtakoota -> `ak_censured_bad_bhakoot` (Maniprabha p174: <=20 censured (bad bhakoot))
- cancellations fired (WITH): ashtakoota:VARNA_LORD_EXCEPTION_APPLIED [T0]

### T11c_yoni_use_lower
- boy Krittika#2, girl Ashvini#1; config overrides: `{"MODE": "ASHTAKOOTA", "YONI_FORCE_SYMMETRY": "USE_LOWER"}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_censured_bad_bhakoot` | `ak_censured_bad_bhakoot` | no |

- derive: boy rashi Vrishabha (lord Ve, navamsha lord Sa); girl rashi Mesha (lord Ma, navamsha lord Ma); bhakoot pair [2, 12]
- [WITH] AK points: 0, 2, 1.5, 2, 3, 2, 0, 8 = raw 18.5 (restored 18.5); overrides none; flags ['VARNA_LORD_EXCEPTION_APPLIED']; doshas remaining ['bhakoot', 'gana']
- [WITH] Ashtakoota -> `ak_censured_bad_bhakoot` (Maniprabha p174: <=20 censured (bad bhakoot))
- [WITHOUT] AK points: 0, 2, 1.5, 2, 3, 2, 0, 8 = raw 18.5 (restored 18.5); overrides none; flags none; doshas remaining ['bhakoot', 'gana']
- [WITHOUT] Ashtakoota -> `ak_censured_bad_bhakoot` (Maniprabha p174: <=20 censured (bad bhakoot))
- cancellations fired (WITH): ashtakoota:VARNA_LORD_EXCEPTION_APPLIED [T0]

### T11d_yoni_printed_asymmetric
- boy Krittika#2, girl Ashvini#1; config overrides: `{"MODE": "ASHTAKOOTA", "YONI_FORCE_SYMMETRY": "OFF"}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_censured_bad_bhakoot` | `ak_censured_bad_bhakoot` | no |

- derive: boy rashi Vrishabha (lord Ve, navamsha lord Sa); girl rashi Mesha (lord Ma, navamsha lord Ma); bhakoot pair [2, 12]
- [WITH] AK points: 0, 2, 1.5, 3, 3, 2, 0, 8 = raw 19.5 (restored 19.5); overrides none; flags ['VARNA_LORD_EXCEPTION_APPLIED', 'YONI_ASYMMETRIC_CELL_USED']; doshas remaining ['bhakoot', 'gana']
- [WITH] Ashtakoota -> `ak_censured_bad_bhakoot` (Maniprabha p174: <=20 censured (bad bhakoot))
- [WITHOUT] AK points: 0, 2, 1.5, 3, 3, 2, 0, 8 = raw 19.5 (restored 19.5); overrides none; flags ['YONI_ASYMMETRIC_CELL_USED']; doshas remaining ['bhakoot', 'gana']
- [WITHOUT] Ashtakoota -> `ak_censured_bad_bhakoot` (Maniprabha p174: <=20 censured (bad bhakoot))
- cancellations fired (WITH): ashtakoota:VARNA_LORD_EXCEPTION_APPLIED [T0]

### T11e_yoni_mahisha_gaja_owner
- boy Bharani#1, girl Hasta#1; config overrides: `{"MODE": "ASHTAKOOTA"}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_censured_bad_bhakoot` | `ak_reject_bhakoot_and_grahamaitri_both_bad` | yes |

- derive: boy rashi Mesha (lord Ma, navamsha lord Su); girl rashi Kanya (lord Me, navamsha lord Ma); bhakoot pair [6, 8]
- [WITH] AK points: 1, 1, 1.5, 2, 0.5, 4, 0, 8 = raw 18 (restored 18); overrides ['GM_CANCELLED_VASISHTHA']; flags none; doshas remaining ['bhakoot']
- [WITH] Ashtakoota -> `ak_censured_bad_bhakoot` (Maniprabha p174: <=20 censured (bad bhakoot))
- [WITHOUT] AK points: 1, 1, 1.5, 2, 0.5, 4, 0, 8 = raw 18 (restored 18); overrides none; flags none; doshas remaining ['bhakoot', 'grahamaitri']
- [WITHOUT] Ashtakoota -> `ak_reject_bhakoot_and_grahamaitri_both_bad` (Maniprabha on MC 6.33: one of bhakoot-shuddhi / grahamaitri must hold)
- cancellations fired (WITH): ashtakoota:GM_CANCELLED_VASISHTHA [T0]

### T12_gm_scheme_DM
- boy Krittika#2, girl Mula#2; config overrides: `{"MODE": "ASHTAKOOTA"}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_censured_bad_bhakoot` | `ak_reject_bhakoot_and_grahamaitri_both_bad` | yes |

- derive: boy rashi Vrishabha (lord Ve, navamsha lord Sa); girl rashi Dhanu (lord Ju, navamsha lord Ve); bhakoot pair [6, 8]
- [WITH] AK points: 0, 2, 1.5, 2, 0.5, 6, 0, 8 = raw 20 (restored 20); overrides ['GM_CANCELLED_VASISHTHA']; flags none; doshas remaining ['bhakoot']
- [WITH] Ashtakoota -> `ak_censured_bad_bhakoot` (Maniprabha p174: <=20 censured (bad bhakoot))
- [WITHOUT] AK points: 0, 2, 1.5, 2, 0.5, 6, 0, 8 = raw 20 (restored 20); overrides none; flags none; doshas remaining ['bhakoot', 'grahamaitri']
- [WITHOUT] Ashtakoota -> `ak_reject_bhakoot_and_grahamaitri_both_bad` (Maniprabha on MC 6.33: one of bhakoot-shuddhi / grahamaitri must hold)
- cancellations fired (WITH): ashtakoota:GM_CANCELLED_VASISHTHA [T0]

### T12b_gm_scheme_MP
- boy Krittika#2, girl Mula#2; config overrides: `{"MODE": "ASHTAKOOTA", "GRAHA_MAITRI_SCHEME": "MANIPRABHA_TABLE"}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_madhyama_bad_bhakoot` | `ak_reject_bhakoot_and_grahamaitri_both_bad` | yes |

- derive: boy rashi Vrishabha (lord Ve, navamsha lord Sa); girl rashi Dhanu (lord Ju, navamsha lord Ve); bhakoot pair [6, 8]
- [WITH] AK points: 0, 2, 1.5, 2, 1, 6, 0, 8 = raw 20.5 (restored 20.5); overrides ['GM_CANCELLED_VASISHTHA']; flags none; doshas remaining ['bhakoot']
- [WITH] Ashtakoota -> `ak_madhyama_bad_bhakoot` (20<t<25 middling)
- [WITHOUT] AK points: 0, 2, 1.5, 2, 1, 6, 0, 8 = raw 20.5 (restored 20.5); overrides none; flags none; doshas remaining ['bhakoot', 'grahamaitri']
- [WITHOUT] Ashtakoota -> `ak_reject_bhakoot_and_grahamaitri_both_bad` (Maniprabha on MC 6.33: one of bhakoot-shuddhi / grahamaitri must hold)
- cancellations fired (WITH): ashtakoota:GM_CANCELLED_VASISHTHA [T0]

### T12c_gm_scheme_gloss
- boy Krittika#2, girl Mula#2; config overrides: `{"MODE": "ASHTAKOOTA", "GRAHA_MAITRI_SCHEME": "MANIPRABHA_GLOSS"}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_censured_bad_bhakoot` | `ak_reject_bhakoot_and_grahamaitri_both_bad` | yes |

- derive: boy rashi Vrishabha (lord Ve, navamsha lord Sa); girl rashi Dhanu (lord Ju, navamsha lord Ve); bhakoot pair [6, 8]
- [WITH] AK points: 0, 2, 1.5, 2, 0, 6, 0, 8 = raw 19.5 (restored 19.5); overrides ['GM_CANCELLED_VASISHTHA']; flags none; doshas remaining ['bhakoot']
- [WITH] Ashtakoota -> `ak_censured_bad_bhakoot` (Maniprabha p174: <=20 censured (bad bhakoot))
- [WITHOUT] AK points: 0, 2, 1.5, 2, 0, 6, 0, 8 = raw 19.5 (restored 19.5); overrides none; flags none; doshas remaining ['bhakoot', 'grahamaitri']
- [WITHOUT] Ashtakoota -> `ak_reject_bhakoot_and_grahamaitri_both_bad` (Maniprabha on MC 6.33: one of bhakoot-shuddhi / grahamaitri must hold)
- cancellations fired (WITH): ashtakoota:GM_CANCELLED_VASISHTHA [T0]

### T06b_reject_nadi_rajakoota_off
- boy Ashvini#1, girl Ardra#1; config overrides: `{"MODE": "ASHTAKOOTA", "RAJAKOOTA_CANCELS_NADI": false}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_madhyama_good_bhakoot` | `ak_reject_nadi_dosha` | yes |

- derive: boy rashi Mesha (lord Ma, navamsha lord Ma); girl rashi Mithuna (lord Me, navamsha lord Ju); bhakoot pair [3, 11]
- [WITH] AK points: 1, 1, 1.5, 2, 0.5, 5, 7, 0 = raw 18 (restored 26); overrides ['NADI_CANCELLED_RAJAKOOTA', 'GM_CANCELLED_VASISHTHA']; flags none; doshas remaining none
- [WITH] Ashtakoota -> `ak_madhyama_good_bhakoot` (16<=t<20 middling)
- [WITHOUT] AK points: 1, 1, 1.5, 2, 0.5, 5, 7, 0 = raw 18 (restored 18); overrides none; flags none; doshas remaining ['nadi', 'grahamaitri']
- [WITHOUT] Ashtakoota -> `ak_reject_nadi_dosha` (MC 6.34 + Narada (p275): ekanadi rejected even with all gunas)
- cancellations fired (WITH): ashtakoota:NADI_CANCELLED_RAJAKOOTA [T2], ashtakoota:GM_CANCELLED_VASISHTHA [T0]
- single-config variant (`evaluate_single` with the pinned option): `{"ashtakoota": "ak_reject_nadi_dosha"}`

### T13_godavari_side_nadi
- boy Ashvini#1, girl Ardra#1; config overrides: `{"NADI_GODAVARI_SOUTH": true}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_uttama_good_bhakoot` | `ak_uttama_good_bhakoot` | no |
| dashakoota | `dk_pass_min_agreements` | `dk_pass_min_agreements` | no |
| kuja | `kuja_not_evaluated` | `kuja_not_evaluated` | no |
| prasna_marga | `pm_core_incomplete` | `pm_core_incomplete` | no |

- derive: boy rashi Mesha (lord Ma, navamsha lord Ma); girl rashi Mithuna (lord Me, navamsha lord Ju); bhakoot pair [3, 11]
- [WITH] AK points: 1, 1, 1.5, 2, 0.5, 5, 7, 8 = raw 26 (restored 26); overrides ['GM_CANCELLED_VASISHTHA']; flags ['GODAVARI_SIDE_NADI_NOT_BLAMED']; doshas remaining none
- [WITH] Ashtakoota -> `ak_uttama_good_bhakoot` (20<=t<30 good)
- [WITH] Dashakoota: count bride->groom 23 (tara 5, paryaya 3), rasi count 11; checks {"dina": true, "gana": true, "mahendra": false, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides none -> 8/10 -> `dk_pass_min_agreements`
- [WITH] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITH] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `fairly_good`
- [WITHOUT] AK points: 1, 1, 1.5, 2, 0.5, 5, 7, 8 = raw 26 (restored 26); overrides none; flags ['GODAVARI_SIDE_NADI_NOT_BLAMED']; doshas remaining ['grahamaitri']
- [WITHOUT] Ashtakoota -> `ak_uttama_good_bhakoot` (20<=t<30 good)
- [WITHOUT] Dashakoota: count bride->groom 23 (tara 5, paryaya 3), rasi count 11; checks {"dina": true, "gana": true, "mahendra": false, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides none -> 8/10 -> `dk_pass_min_agreements`
- [WITHOUT] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITHOUT] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `fairly_good`
- cancellations fired (WITH): ashtakoota:GM_CANCELLED_VASISHTHA [T0]

### T14_ahalya_4nadi_additional
- boy Jyeshtha#1, girl Krittika#2; config overrides: `{"NADI_REGION": "AHALYA_4"}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_uttama_good_bhakoot` | `ak_reject_nadi_dosha` | yes |
| dashakoota | `dk_pass_min_agreements` | `dk_pass_min_agreements` | no |
| kuja | `kuja_not_evaluated` | `kuja_not_evaluated` | no |
| prasna_marga | `pm_core_incomplete` | `pm_core_incomplete` | no |

- derive: boy rashi Vrischika (lord Ma, navamsha lord Ju); girl rashi Vrishabha (lord Ve, navamsha lord Sa); bhakoot pair [7]
- [WITH] AK points: 1, 0, 1.5, 3, 3, 6, 7, 0 = raw 21.5 (restored 29.5); overrides ['NADI_CANCELLED_RAJAKOOTA']; flags none; doshas remaining none
- [WITH] Ashtakoota -> `ak_uttama_good_bhakoot` (20<=t<30 good)
- [WITH] Dashakoota: count bride->groom 16 (tara 7, paryaya 2), rasi count 7; checks {"dina": true, "gana": true, "mahendra": true, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides none -> 9/10 -> `dk_pass_min_agreements`
- [WITH] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITH] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `good`
- [WITHOUT] AK points: 1, 0, 1.5, 3, 3, 6, 7, 0 = raw 21.5 (restored 21.5); overrides none; flags none; doshas remaining ['nadi']
- [WITHOUT] Ashtakoota -> `ak_reject_nadi_dosha` (MC 6.34 + Narada (p275): ekanadi rejected even with all gunas)
- [WITHOUT] Dashakoota: count bride->groom 16 (tara 7, paryaya 2), rasi count 7; checks {"dina": true, "gana": true, "mahendra": true, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides none -> 9/10 -> `dk_pass_min_agreements`
- [WITHOUT] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITHOUT] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `good`
- cancellations fired (WITH): ashtakoota:NADI_CANCELLED_RAJAKOOTA [T2]

### T14b_ahalya_3nadi_only_baseline
- boy Jyeshtha#1, girl Krittika#2; config overrides: `{}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| ashtakoota | `ak_uttama_good_bhakoot` | `ak_uttama_good_bhakoot` | no |
| dashakoota | `dk_pass_min_agreements` | `dk_pass_min_agreements` | no |
| kuja | `kuja_not_evaluated` | `kuja_not_evaluated` | no |
| prasna_marga | `pm_core_incomplete` | `pm_core_incomplete` | no |

- derive: boy rashi Vrischika (lord Ma, navamsha lord Ju); girl rashi Vrishabha (lord Ve, navamsha lord Sa); bhakoot pair [7]
- [WITH] AK points: 1, 0, 1.5, 3, 3, 6, 7, 8 = raw 29.5 (restored 29.5); overrides none; flags none; doshas remaining none
- [WITH] Ashtakoota -> `ak_uttama_good_bhakoot` (20<=t<30 good)
- [WITH] Dashakoota: count bride->groom 16 (tara 7, paryaya 2), rasi count 7; checks {"dina": true, "gana": true, "mahendra": true, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides none -> 9/10 -> `dk_pass_min_agreements`
- [WITH] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITH] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `good`
- [WITHOUT] AK points: 1, 0, 1.5, 3, 3, 6, 7, 8 = raw 29.5 (restored 29.5); overrides none; flags none; doshas remaining none
- [WITHOUT] Ashtakoota -> `ak_uttama_good_bhakoot` (20<=t<30 good)
- [WITHOUT] Dashakoota: count bride->groom 16 (tara 7, paryaya 2), rasi count 7; checks {"dina": true, "gana": true, "mahendra": true, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides none -> 9/10 -> `dk_pass_min_agreements`
- [WITHOUT] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITHOUT] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `good`
- cancellations fired (WITH): none

### T15_kuja_one_sided_after_exception
- boy Ashvini#1, girl Chitra#1; config overrides: `{"MODE": "KUJA"}`
- kuja inputs: boy `{"mars_sign": "Karka", "house_from_lagna": 7}`, girl `{"mars_sign": "Mesha", "house_from_moon": 8}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| kuja | `kuja_one_sided` | `kuja_present_both` | yes |

- [WITH] Kuja: boy `kuja_none`, girl `kuja_present` -> pair `kuja_one_sided`
- [WITHOUT] Kuja: boy `kuja_present`, girl `kuja_present` -> pair `kuja_present_both`
- cancellations fired (WITH): kuja:KUJA_SIGN_EXCEPTION:LAGNA (boy) [T0]

### T16_kuja_mutual_cancel
- boy Ashvini#1, girl Chitra#1; config overrides: `{"MODE": "KUJA"}`
- kuja inputs: boy `{"mars_sign": "Mesha", "house_from_venus": 2}`, girl `{"mars_sign": "Vrishabha", "house_from_lagna": 7}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| kuja | `kuja_cancelled_mutual` | `kuja_present_both` | yes |

- [WITH] Kuja: boy `kuja_present`, girl `kuja_present` -> pair `kuja_cancelled_mutual`
- [WITHOUT] Kuja: boy `kuja_present`, girl `kuja_present` -> pair `kuja_present_both`
- cancellations fired (WITH): kuja:KUJA_CANCELLED_MUTUAL [T0]

### T17_kuja_house1_MC_scheme
- boy Ashvini#1, girl Chitra#1; config overrides: `{"MODE": "KUJA", "KUJA_HOUSE_SCHEME": "MC_PIYUSHADHARA_LAGNA_VERSE"}`
- kuja inputs: boy `{"mars_sign": "Mesha", "house_from_lagna": 1}`, girl `{"mars_sign": "Simha", "house_from_lagna": 8}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| kuja | `kuja_one_sided` | `kuja_present_both` | yes |

- [WITH] Kuja: boy `kuja_present`, girl `kuja_none` -> pair `kuja_one_sided`
- [WITHOUT] Kuja: boy `kuja_present`, girl `kuja_present` -> pair `kuja_present_both`
- cancellations fired (WITH): kuja:KUJA_SIGN_EXCEPTION:LAGNA (girl) [T0]

### T17b_kuja_house1_Kerala_scheme
- boy Ashvini#1, girl Chitra#1; config overrides: `{"MODE": "KUJA"}`
- kuja inputs: boy `{"mars_sign": "Mesha", "house_from_lagna": 1}`, girl `{"mars_sign": "Simha", "house_from_lagna": 8}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| kuja | `kuja_clear` | `kuja_one_sided` | yes |

- [WITH] Kuja: boy `kuja_none`, girl `kuja_none` -> pair `kuja_clear`
- [WITHOUT] Kuja: boy `kuja_none`, girl `kuja_present` -> pair `kuja_one_sided`
- cancellations fired (WITH): kuja:KUJA_SIGN_EXCEPTION:LAGNA (girl) [T0]

### T18_kuja_conjunction_chain
- boy Ashvini#1, girl Chitra#1; config overrides: `{"MODE": "KUJA"}`
- kuja inputs: boy `{"mars_sign": "Mesha", "house_from_moon": 8, "conj_jupiter": true}`, girl `{"mars_sign": "Tula", "house_from_lagna": 12}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| kuja | `kuja_clear` | `kuja_present_both` | yes |

- [WITH] Kuja: boy `kuja_cancelled_conjunction`, girl `kuja_none` -> pair `kuja_clear`
- [WITHOUT] Kuja: boy `kuja_present`, girl `kuja_present` -> pair `kuja_present_both`
- cancellations fired (WITH): kuja:KUJA_CANCELLED_CONJUNCTION (boy) [T0], kuja:KUJA_SIGN_EXCEPTION:LAGNA (girl) [T0]

### T18b_kuja_benefic_aspect
- boy Ashvini#1, girl Chitra#1; config overrides: `{"MODE": "KUJA"}`
- kuja inputs: boy `{"mars_sign": "Mesha", "house_from_moon": 8, "benefic_aspect": true}`, girl `{"mars_sign": "Tula", "house_from_lagna": 12}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| kuja | `kuja_clear` | `kuja_present_both` | yes |

- [WITH] Kuja: boy `kuja_cancelled_benefic_aspect`, girl `kuja_none` -> pair `kuja_clear`
- [WITHOUT] Kuja: boy `kuja_present`, girl `kuja_present` -> pair `kuja_present_both`
- cancellations fired (WITH): kuja:KUJA_CANCELLED_BENEFIC_ASPECT (boy) [T2], kuja:KUJA_SIGN_EXCEPTION:LAGNA (girl) [T0]

### T19_kuja_missing
- boy Ashvini#1, girl Chitra#1; config overrides: `{"MODE": "KUJA"}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| kuja | `kuja_not_evaluated` | `kuja_not_evaluated` | no |

- [WITH] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- [WITHOUT] Kuja: boy `kuja_input_missing`, girl `kuja_input_missing` -> pair `kuja_not_evaluated`
- cancellations fired (WITH): none

### T20_dk_pass
- boy Pushya#1, girl Revati#4; config overrides: `{"MODE": "DASHAKOOTA"}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| dashakoota | `dk_pass_min_agreements` | `dk_pass_min_agreements` | no |

- [WITH] Dashakoota: count bride->groom 9 (tara 9, paryaya 1), rasi count 5; checks {"dina": false, "gana": true, "mahendra": false, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides ['KP_EXCEPTION_RASI', 'RAMAN_SD'] -> 7/10 -> `dk_pass_min_agreements`
- [WITHOUT] Dashakoota: count bride->groom 9 (tara 9, paryaya 1), rasi count 5; checks {"dina": false, "gana": true, "mahendra": false, "stree_deergha": false, "yoni": true, "rasi": false, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides none -> 5/10 -> `dk_pass_min_agreements`
- cancellations fired (WITH): dashakoota:KP_EXCEPTION_RASI [T0], dashakoota:RAMAN_SD [T0 / T4 truncated]

### T21_dk_same_pair_as_T06
- boy Ashvini#1, girl Ardra#1; config overrides: `{"MODE": "DASHAKOOTA"}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| dashakoota | `dk_pass_min_agreements` | `dk_pass_min_agreements` | no |

- [WITH] Dashakoota: count bride->groom 23 (tara 5, paryaya 3), rasi count 11; checks {"dina": true, "gana": true, "mahendra": false, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides none -> 8/10 -> `dk_pass_min_agreements`
- [WITHOUT] Dashakoota: count bride->groom 23 (tara 5, paryaya 3), rasi count 11; checks {"dina": true, "gana": true, "mahendra": false, "stree_deergha": true, "yoni": true, "rasi": true, "rasyadhipati": true, "vasya": false, "rajju": true, "vedha": true}; overrides none -> 8/10 -> `dk_pass_min_agreements`
- cancellations fired (WITH): none

### T22_dk_stree_deergha_7_vs_13_vs_15
- boy Dhanishtha#1, girl Chitra#3; config overrides: `{"MODE": "DASHAKOOTA"}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| dashakoota | `dk_refer_to_omen` | `dk_refer_to_omen` | no |

- [WITH] Dashakoota: count bride->groom 10 (tara 1, paryaya 2), rasi count 4; checks {"dina": false, "gana": true, "mahendra": true, "stree_deergha": false, "yoni": true, "rasi": false, "rasyadhipati": false, "vasya": true, "rajju": false, "vedha": false}; overrides none -> 4/10 -> `dk_refer_to_omen`
- [WITHOUT] Dashakoota: count bride->groom 10 (tara 1, paryaya 2), rasi count 4; checks {"dina": false, "gana": true, "mahendra": true, "stree_deergha": false, "yoni": true, "rasi": false, "rasyadhipati": false, "vasya": true, "rajju": false, "vedha": false}; overrides none -> 4/10 -> `dk_refer_to_omen`
- cancellations fired (WITH): none

### T22b_sd7
- boy Dhanishtha#1, girl Chitra#3; config overrides: `{"MODE": "DASHAKOOTA", "DK_STREE_DEERGHA": 7}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| dashakoota | `dk_pass_min_agreements` | `dk_pass_min_agreements` | no |

- [WITH] Dashakoota: count bride->groom 10 (tara 1, paryaya 2), rasi count 4; checks {"dina": false, "gana": true, "mahendra": true, "stree_deergha": true, "yoni": true, "rasi": false, "rasyadhipati": false, "vasya": true, "rajju": false, "vedha": false}; overrides none -> 5/10 -> `dk_pass_min_agreements`
- [WITHOUT] Dashakoota: count bride->groom 10 (tara 1, paryaya 2), rasi count 4; checks {"dina": false, "gana": true, "mahendra": true, "stree_deergha": true, "yoni": true, "rasi": false, "rasyadhipati": false, "vasya": true, "rajju": false, "vedha": false}; overrides none -> 5/10 -> `dk_pass_min_agreements`
- cancellations fired (WITH): none

### T23_pm_chitta_override
- boy Ashvini#1, girl Ardra#1; config overrides: `{"MODE": "PRASNA_MARGA"}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| prasna_marga | `pm_accept_chitta_override` | `pm_core_incomplete` | yes |

- [WITH] Prasna Marga -> `pm_accept_chitta_override`
- [WITHOUT] Prasna Marga -> `pm_core_incomplete` core agreeing 2/4; gana item `fairly_good`
- cancellations fired (WITH): prasna_marga:PM_CHITTA_OVERRIDE [T0]

### T24_pm_report
- boy Pushya#1, girl Revati#4; config overrides: `{"MODE": "PRASNA_MARGA"}`
| system | WITH_CANCELLATIONS | WITHOUT_CANCELLATIONS | differs |
|---|---|---|---|
| prasna_marga | `pm_core_incomplete` | `pm_core_incomplete` | no |

- [WITH] Prasna Marga -> `pm_core_incomplete` core agreeing 1/4; gana item `good`
- [WITHOUT] Prasna Marga -> `pm_core_incomplete` core agreeing 1/4; gana item `good`
- cancellations fired (WITH): none

### Hand-trace commentary on the edge cases (WITH_CANCELLATIONS mode = owner defaults D-1..D-3; WITHOUT mode shown in each table above)

Under D-4 every case reports both modes. In WITHOUT mode all nadi doshas stand (MC 6.36 off), so T02-T06 and T14 become `ak_reject_nadi_dosha`; T11e/T12* become `ak_reject_bhakoot_and_grahamaitri_both_bad` (no Vasishtha navamsha parihara); Kuja T16-T18b become `kuja_present_both`; T23 loses the chitta override. Cases that pin a cancellation option (T03b, T06b, T08c/d) also carry a single-config run so the variant stays visible.

- **T01 same star same pada** (Rohini#2 both): same_pada -> priority 2 -> reject before scoring. Dashakoota passes (KP: Rohini an 'excellent' common star); schools reported side by side.
- **T02** Bharani#1/#2 (Mesha): nadi Madhya=Madhya, cancelled by MC 6.36 (O-1). 28 -> uttama_good_bhakoot; restored_total 36 reported alongside (D-4).
- **T03 chain (owner D-1)** Krittika#1 Mesha / Krittika#2 Vrishabha: nadi cancelled (MC 6.36) and, per D-1, counts as clean -> tara clean (3) cancels the 2/12 bhakoot (MC 6.32). No dosha remains; raw 19 is in the bad-bhakoot censured band [0,20] (band keyed to raw bhakoot), so the LOW_SCORE_PARIHARA_OVERRIDE (now ON) fires -> ak_censured_overridden_by_parihara. **T03b** = previous default (cancelled nadi NOT clean): bhakoot dosha stays -> censured_bad_bhakoot.
- **T04** Krittika#3/Rohini#2 (Vrishabha, both Antya; Rakshasa/Manushya): nadi and gana cancelled by MC 6.36 -> 20 -> uttama_good_bhakoot (closed lower bound).
- **T05 pada boundary** Punarvasu#3 Mithuna / #4 Karka: nadi cancelled (MC 6.36) now counts as clean, so the 2/12 bhakoot is cancelled (tara clean + Karka vashya to human Mithuna). Graha-maitri Me/Mo = 1 stays a dosha (navamsha lords Me/Mo not mutual friends), but the gate needs BOTH bad -> passes the gate. 14.5 <= 20 -> censured_bad_bhakoot; the low-score override does not fire because a dosha (graha-maitri) remains. Previously: ak_reject_bhakoot_and_grahamaitri_both_bad.
- **T06** Ashvini/Ardra (both Adi), Mesha/Mithuna = 3/11 rajakoota -> RAJAKOOTA_CANCELS_NADI (now ON, D-1) removes the nadi dosha -> 18 -> madhyama_good_bhakoot. **T06b** with the rajakoota option off reproduces the Narada veto (ak_reject_nadi_dosha). Under D-4 this is exactly the WITH vs WITHOUT contrast (C-03 resolved: both reported).
- **T07** Ashvini/Anuradha 6/8, same lord Mars -> bhakoot cancelled -> 22.5 -> madhyama_bad_bhakoot.
- **T08c/T08d**: nadi veto off and low-score override off: 15 with good bhakoot -> censured; >18 rule agrees.
- **T09/T10/T10b**: malformed input -> early RETURN, valid=false.
- **T11** (YONI_FORCE_SYMMETRY=OFF, OWNER_DECISION_REQUIRED): engine refuses the asymmetric Ashva/Mesha cell. **T11b** default USE_HIGHER: Krittika (Mesha) boy / Ashvini (Ashva) girl yoni = 3. **T11c** USE_LOWER = 2. **T11d** printed (OFF) = 3 (girl row Ashva, col Mesha) with flag. **T11e** Bharani (Gaja) boy / Hasta (Mahisha) girl = 2 by owner override (printed girl-row Mahisha/col Gaja was 1).
- **T12/T12b/T12c** Krittika#2/Mula#2, lords Ve/Ju (neutral+enemy): DM default 0.5 -> 20 -> censured_bad_bhakoot; Maniprabha table 1 -> 20.5 -> madhyama; gloss 0 -> 19.5 -> censured.
- **T13** Godavari option: side nadi not blamed -> 8 points. **T14** Jyeshtha#1/Krittika#2 under AHALYA_4: 4-nadi index 1 both -> nadi dosha, but Vrischika/Vrishabha is 1/7 rajakoota -> cancelled (D-1) -> 21.5 uttama. **T14b** 3-nadi baseline 29.5.
- **T15-T19 Kuja**: T15 one-sided after the 7th-in-Karka exemption; T16 mutual cancel; T17/T17b house-1 scheme difference; T18 Jupiter conjunction; **T18b** benefic aspect cancellation (now ON, T2 secondary) -> clear; T19 missing input.
- **T21** Dashakoota 8/10 for the T06 pair. **T22/T22b** Stree-deergha 13 vs 7 moves 4/10 (omen) to 5/10 (pass). Raman antidotes (now ON) did not change any Dashakoota status in the exhaustive run.

## 7. Gaps, ambiguities and conflicts for the owner

### 7.1 Graha Maitri scoring (C-01) - RESOLVED by owner decision D-2

Daivajnamanohara verse (VQ, Piyushadhara p265): friend+enemy = 1, neutral+enemy = 0.5. Maniprabha printed 7x7 table (scan maitri.png, TRANSCRIBED and re-checked this pass): friend+enemy = 2, neutral+enemy = 1. Maniprabha Hindi gloss above the table (scan): 'एक मित्र दूसरा शत्रु हो तो २ गुण; एक सम दूसरा शत्रु हो तो ० गुण' i.e. F+E=2 and N+E printed as ० (crop ends right there; it may be a ½ sign in old notation, but cannot be verified from this scan). So three readings for N+E: 0.5 (DM), 1 (table), 0 (gloss as visible). 14 of 49 cells differ (Mo-Me, Mo-Ve, Mo-Sa, Ma-Me, Ma-Sa, Me-Ju, Ju-Ve and transposes). Over all 108x108 pada pairs, 46 Ashtakoota statuses change between the two schemes.

| kanya lord | vara lord | DM | Maniprabha table |
|---|---|---|---|
| Mo | Me | 1.0 | 2.0 |
| Mo | Ve | 0.5 | 1.0 |
| Mo | Sa | 0.5 | 1.0 |
| Ma | Me | 0.5 | 1.0 |
| Ma | Sa | 0.5 | 1.0 |
| Me | Mo | 1.0 | 2.0 |
| Me | Ma | 0.5 | 1.0 |
| Me | Ju | 0.5 | 1.0 |
| Ju | Me | 0.5 | 1.0 |
| Ju | Ve | 0.5 | 1.0 |
| Ve | Mo | 0.5 | 1.0 |
| Ve | Ju | 0.5 | 1.0 |
| Sa | Mo | 0.5 | 1.0 |
| Sa | Ma | 0.5 | 1.0 |

### 7.2 Yoni asymmetric cells: scan check (C-02) - RESOLVED by owner decision D-3

| cell | transcribed | what the scan shows | finding | confidence | engine |
|---|---|---|---|---|---|
| Ashva(row)/Simha(col) vs Simha/Ashva | 2 vs 1 | row Ashva, col Simha glyph is १ (1), same shape as Simha/Ashva १ | TRANSCRIPTION ERROR: should be 1; symmetric 1/1 | medium-high | YONI_CELL_POLICY=SCAN_REREAD |
| Ashva/Mesha vs Mesha/Ashva | 3 vs 2 | Ashva row Mesha col clearly ३ (3); Mesha row Ashva col clearly २ (2) | ASYMMETRY IS IN THE PRINTED TABLE (not a transcription error) | high | owner D-3: 3 both ways (USE_HIGHER); printed 3/2 = YONI_FORCE_SYMMETRY=OFF; 2/2 = USE_LOWER |
| Ashva/Sarpa vs Sarpa/Ashva | 2 vs 1 | Ashva row Sarpa col (yoni_R.png) clearly २ (2); Sarpa row Ashva col clearly १ (1) | ASYMMETRY IS IN THE PRINTED TABLE | high | owner D-3: 2 both ways (USE_HIGHER); printed 2/1 = OFF; 1/1 = USE_LOWER |
| Mahisha/Gaja vs Gaja/Mahisha | 1 vs 2 | Gaja row Mahisha col clearly २ (2); Mahisha row Gaja col glyph is broken/faint (reads like a damaged १) | UNRESOLVED: damaged glyph; probably printed asymmetric 1 vs 2 | low | owner D-3: 2 both ways (T2, not scan-verified); a cleaner scan is still desirable |

see yoni_scan_check.json. Orientation of the 14x14 (row = kanya or vara) is not printed in the scan crops; Maniprabha's other tables are row = kanya. 512 pada pairs touch an asymmetric cell; 12 statuses differ between AS_TRANSCRIBED and SCAN_REREAD.

### 7.3 Other conflicts

| id | topic | detail | engine handle |
|---|---|---|---|
| C-03 | Nadi veto vs Rajakoota verse | Narada: ekanadi forbidden even with all gunas; verse quoted by Maniprabha p185: in rajakoota no nadi dosha. | RESOLVED by owner D-4: both reported. WITHOUT_CANCELLATIONS applies the Narada veto; WITH_CANCELLATIONS applies rajakoota (T2), tagged in cancellations_fired. 1,170 of 11,664 pada pairs differ for this reason alone. |
| C-04 | MC 6.33 gana parihara join | Piyushadhara: lord friendship AND navamsha-lord friendship ('तस्यापि'); Maniprabha Hindi: 'अथवा' (OR); Atri: OR. | MC_6_33_GANA_JOIN |
| C-05 | Does a cancelled nadi count as 'nadi shuddhi' for bhakoot parihara | MC 6.32 requires nadi purity; MC 6.36 removes nadi dosha for same rashi/star. Sources do not say how they chain. | NADI_CANCELLED_COUNTS_AS_CLEAN; RESOLVED by owner decision D-1 = true (T1) |
| C-06 | Graha maitri friendship tables | MC 6.27-28 / Raman p86 / PM XXI.20 (Parashari) vs Kalaprakasika p74-75 vs PM XXI.19 (Vidyamadhaviya). KP: Jupiter friend of all but Mars, Saturn's enemy Jupiter; PM XXI.19: Jupiter's friends exclude Venus, Saturn's friends include Jupiter. | DK_FRIENDSHIP, PM_FRIENDSHIP |
| C-07 | Varna by rashi | MC: Mesha/Simha/Dhanu Kshatriya; Raman/KP: Tula/Simha/Dhanu Kshatriya; PM: by nakshatra. | VARNA_SCHEME |
| C-08 | Stree-deergha | >13 (KP), >7 (KP 'some writers'), >15 (PM XXI.26). | DK_STREE_DEERGHA |
| C-09 | Kuja verse | lagna (1,12,4,7,8; Piyushadhara p242) vs dhana (2,12,4,7,8; Raman p98). MC's verse names no reference point; Raman: Lagna, Moon, Venus. Raman's sign exceptions list no 1st-house exception. | KUJA_HOUSE_SCHEME, KUJA_REFERENCES |
| C-10 | Maniprabha threshold endpoints | Hindi '१६ से २० तक', '२० से ३० तक' share endpoints; verse 'निन्द्यं गुणैर्विंशतिभिः'. Engine: good bhakoot [0,16) [16,20) [20,30) [30,36]; bad bhakoot [0,20] (20,25) [25,30) [30,36]. | T1 named thresholds |
| C-11 | KP same-star straddling quarters | p71: groom's quarter should be earlier; p72: bride's quarter in the first sign, groom in the other; 2/2 split: groom gets the first two. Internally contradictory; not implemented as a pass/fail check. | informational |
| C-12 | PM Mahendra direction | XXI.24 boy's star counted from girl's (4,7,10); XXI.25 girl's star counted from boy's (4 Mahendra, 7 Upendra). | PM report accepts either |
| C-13 | PM Dina 6th vs 5th | XXI.21 avoids 3,6,7; XXI.22 names 3,7 and 5 (worse). Engine marks 3,5,6,7 bad. | PM_DINA_COUNT_MODE |
| C-14 | Vashya modern split | No primary source in the corpus. | VASHYA_SCHEME=MODERN_SPLIT returns ak_config_unsupported_vashya |
| C-15 | South vasya lists | Raman p88, KP p75 and PM XXI.17 differ (KP: Taurus->Cancer,Leo; Libra->Capricorn; Scorpio->Virgo,Cancer. PM: Aquarius->Capricorn). | attributes rashi vasya_* columns |

### 7.4 Source gaps

- Raman Muhurtha pp.78-81 (his Dina, Gana, Mahendra, Stree-deergha) and pp.94-97 (rest of nadi antidote) missing from the scan.
- Garga 4/5-nadi: case of a girl's star with only 1 pada in her rashi is not covered; Abhijit inclusion for 5-nadi not stated.
- Rashi-vashya 'by usage' (MC 6.23) for pairs other than human-sign and Simha relations is undefined.
- Navamsha-lord 'strength' (MC 6.32) has no computable definition in the sources: engine takes boolean input navamsha_lord_strong.
- Name-syllable to nakshatra table (Svarodaya) absent.
- PM XXI.38 lists 26 animals for 27 stars (one lost) - Mriga anukulya cannot be mapped.
- PM XXI.35 gotra lists 6 gotras x 4 = 24 slots for 28 stars, with 'Pubba' twice; Ardra, Pushya, Hasta, PurvaAshadha, UttaraBhadrapada unmapped.
- PM XXI.60 vargas list UttaraAshadha twice and omit UttaraBhadrapada.
- PM XXI.12 lists Capricorn as both bird and animal; bird-reptile pairing grade not stated.
- PM XXI.37 pakshi friend/enemy relations not given.
- KP Manushya gana list (p72) is OCR-truncated; MC 6.29 list used (Deva and Rakshasa lists agree).
- KP Saturn friendships: only 'Jupiter is his enemy' given.
- Papasamya: not found in any primary text.
- BPHS Stri-jataka Kuja verses: secondary source only.
- Garga 18 / Narada 12 kootas (Bhuta, Linga, Jati, Yogini, etc.) named only; no rules except those in PM.
- Bhakoot inimical 1/7 and 4/10 pairs: scoring effect not stated.
- Kuja: no rule for which reference point's dosha must be matched for mutual cancellation; engine cancels if both have any effective dosha.
- Keshavarka 'कृत्तिकारोहिणिवत्' nadi exception: scope ambiguous; not implemented.
- Dina taras 1 (janma, different star cycle) and 9 (parama-maitra) are neither in KP's good nor bad list.
- Vayas thresholds between 'few years' and '2x' not defined; equal age not covered.

### 7.5 Owner decision log (Jayesh, 2026-10-20 20:30-20:39 IST)

| id | decision | tier | engine change |
|---|---|---|---|
| D-1 | All cancellation/parihara rules ON by default wherever applicable; a nadi cancelled by MC 6.36 (or by rajakoota) counts as nadi-shuddhi for MC 6.32 bhakoot pariharas | T1 (owner decision) | NADI_CANCELLED_COUNTS_AS_CLEAN, RAJAKOOTA_CANCELS_NADI, MITRA_SHADASHTAKA_GOOD, LOW_SCORE_PARIHARA_OVERRIDE, DK_RAMAN_ANTIDOTES, KUJA_BENEFIC_ASPECT_CANCEL -> true; GANA_CANCELLATIONS += ATRI (all others were already on) |
| D-2 | GRAHA_MAITRI_SCHEME default = Daivajnamanohara verse 5/4/3/1/0.5/0; Maniprabha table (2/1) and gloss (2/0) kept as non-default options | T0 verse; owner's web sources T2, not cited as primary | new option MANIPRABHA_GLOSS |
| D-3 | Yoni symmetric, higher value: Ashva/Mesha = Mesha/Ashva = 3; Ashva/Sarpa = Sarpa/Ashva = 2; Mahisha/Gaja = Gaja/Mahisha = 2. Ashva/Simha = 1 (scan-verified transcription fix) | T2 (owner's secondary sources; not scan-verified) | YONI_FORCE_SYMMETRY = USE_HIGHER (default) | USE_LOWER | OFF (printed asymmetric) |
| D-4 | Keep all options. Every match is evaluated in BOTH modes and returned side by side for every system: (a) WITH_CANCELLATIONS - every cancellation/parihara/exception on (incl. rajakoota-cancels-nadi and Kuja benefic aspect), each fired one listed with its tier; (b) WITHOUT_CANCELLATIONS - raw rules, none at all. Points: raw and restored totals both reported. Resolves C-03 and the points question | T1 (owner decision, 20:39 IST) | evaluate() -> report_both_modes; evaluate_single(); CANCELLATIONS_IMPLICIT gate; BHAKOOT_PARIHARA_SCHEME=NONE in WITHOUT; restored_total; kuja_present_both; modes_diff.py |
| D-3 history | Earlier instruction the same evening set USE_LOWER (Ashva/Mesha 2, Ashva/Sarpa 1); superseded at 20:31 IST by USE_HIGHER. USE_LOWER kept as option | - | - |

**D-4 mode comparison** (all 11664 boy-pada x girl-pada pairs, default variants, `modes_diff_report.json`): verdict differs WITH vs WITHOUT in 3193 Ashtakoota pairs, 803 Dashakoota pairs, 0 Prasna Marga pairs (the XXI.34 gana exception fires in 576 pairs but never changes the core verdict); 3830 pairs differ in at least one system. Kuja is input-dependent (not enumerable from padas); tests T15-T18b show it. In 4448 pairs the restored total differs from the raw total. 1170 pairs have nadi cancelled only by rajakoota (T2; the former C-03).

| transition WITHOUT -> WITH | pairs |
|---|---|
| dashakoota: dk_refer_to_omen -> dk_pass_min_agreements | 803 |
| ashtakoota: ak_reject_nadi_dosha -> ak_uttama_good_bhakoot | 635 |
| ashtakoota: ak_censured_bad_bhakoot -> ak_censured_overridden_by_parihara | 545 |
| ashtakoota: ak_reject_nadi_dosha -> ak_madhyama_good_bhakoot | 428 |
| ashtakoota: ak_reject_bhakoot_and_grahamaitri_both_bad -> ak_censured_bad_bhakoot | 361 |
| ashtakoota: ak_reject_nadi_dosha -> ak_censured_overridden_by_parihara | 315 |
| ashtakoota: ak_reject_nadi_dosha -> ak_censured_good_bhakoot | 246 |
| ashtakoota: ak_censured_bad_bhakoot -> ak_uttama_good_bhakoot | 228 |
| ashtakoota: ak_madhyama_bad_bhakoot -> ak_uttama_good_bhakoot | 130 |
| ashtakoota: ak_madhyama_bad_bhakoot -> ak_uttamottama_good_bhakoot | 102 |
| ashtakoota: ak_reject_bhakoot_and_grahamaitri_both_bad -> ak_censured_overridden_by_parihara | 87 |
| ashtakoota: ak_reject_bhakoot_and_grahamaitri_both_bad -> ak_madhyama_bad_bhakoot | 86 |
| ashtakoota: ak_uttama_bad_bhakoot -> ak_uttamottama_good_bhakoot | 16 |
| ashtakoota: ak_reject_nadi_dosha -> ak_madhyama_bad_bhakoot | 8 |
| ashtakoota: ak_reject_nadi_dosha -> ak_censured_bad_bhakoot | 6 |

Cancellations fired in WITH mode, by frequency:

| system:cancellation [tier] | pairs |
|---|---|
| dashakoota:RAMAN_SD [T0 / T4 truncated] | 2916 |
| ashtakoota:BHAKOOT_CANCELLED_MC_6_32 [T0] | 2870 |
| dashakoota:DK_GANA_14_EXCEPTION [T0] | 2592 |
| ashtakoota:GM_CANCELLED_MC_6_33 [T0] | 1910 |
| ashtakoota:GANA_CANCELLED_ATRI [T0] | 1632 |
| dashakoota:KP_EXCEPTION_RASI [T0] | 1620 |
| ashtakoota:GM_CANCELLED_VASISHTHA [T0] | 1610 |
| dashakoota:KP_EXCEPTION_GANA [T0] | 1334 |
| dashakoota:KP_EXCEPTION_RAJJU [T0] | 1294 |
| ashtakoota:VARNA_LORD_EXCEPTION_APPLIED [T0] | 1215 |
| ashtakoota:GANA_CANCELLED_GARGA [T0] | 1172 |
| ashtakoota:NADI_CANCELLED_RAJAKOOTA [T2] | 1170 |
| ashtakoota:LOW_SCORE_PARIHARA_OVERRIDE [T2] | 947 |
| ashtakoota:MITRA_SHADASHTAKA [T2] | 810 |
| prasna_marga:PM_GANA_EXCEPTION_XXI_34 [T0] | 576 |
| ashtakoota:NADI_CANCELLED_MC_6_36 [T0] | 468 |
| ashtakoota:GANA_CANCELLED_MC_6_33_AND [T0 rule / T4 join] | 460 |
| ashtakoota:GANA_CANCELLED_MC_6_36 [T0] | 344 |
| ashtakoota:YONI_CANCELLED_P264 [T0 rule / T1 op.] | 324 |
| dashakoota:RAMAN_GM_1_7 [T0 / T4 truncated] | 324 |
| dashakoota:KP_EXCEPTION_VEDHA [T0] | 316 |

Tier tags used in `cancellations_fired` (engine `CANCELLATION_TIERS`):

| label prefix | tier | rule / source |
|---|---|---|
| NADI_CANCELLED_MC_6_36 | T0 | R-AK-22 MC 6.36 |
| NADI_CANCELLED_RAJAKOOTA | T2 | R-AK-24 rajakoota verse via Maniprabha p184-185 |
| BHAKOOT_CANCELLED_MC_6_32 | T0 | R-AK-25 MC 6.32 (nadi-clean via MC 6.36 = owner D-1, T1) |
| BHAKOOT_CANCELLED_GARGA | T0 | R-AK-26 Garga |
| GANA_CANCELLED_MC_6_36 | T0 | R-AK-22 MC 6.36 |
| GANA_CANCELLED_GARGA | T0 | R-AK-30 Garga |
| GANA_CANCELLED_MC_6_33 | T0 rule / T4 join | R-AK-29 MC 6.33 |
| GANA_CANCELLED_ATRI | T0 | R-AK-31 Atri |
| YONI_CANCELLED_P264 | T0 rule / T1 op. | R-AK-32 Piyushadhara p264 |
| GM_CANCELLED_VASISHTHA | T0 | R-AK-33 Vasishtha |
| GM_CANCELLED_MC_6_33 | T0 | R-AK-28 MC 6.33 |
| TARA_CANCELLED_MC_6_36 | T2 | R-AK-23 Piyushadhara p277 |
| MITRA_SHADASHTAKA | T2 | R-AK-15 Jaganmohana via p268 |
| VARNA_LORD_EXCEPTION_APPLIED | T0 | R-AK-05 Maniprabha p175 |
| LOW_SCORE_PARIHARA_OVERRIDE | T2 | R-AK-36 Maniprabha p190 mantavya |
| KP_EXCEPTION | T0 | R-DK-12 Kalaprakasika p76 |
| RAMAN_ | T0 / T4 truncated | R-DK-13 Raman Muhurtha p93 |
| DK_GANA_14_EXCEPTION | T0 | R-DK-03 Kalaprakasika p72 |
| KUJA_SIGN_EXCEPTION | T0 | R-KJ-03 Raman Muhurtha p99-100 |
| KUJA_CANCELLED_CONJUNCTION | T0 | R-KJ-04 Raman Muhurtha p100 |
| KUJA_CANCELLED_MUTUAL | T0 | R-KJ-05 Raman Muhurtha p99 |
| KUJA_CANCELLED_BENEFIC_ASPECT | T2 | R-KJ-06 SECONDARY web article |
| PM_CHITTA_OVERRIDE | T0 | R-PM-21 PM XXI.54-55 |
| PM_GANA_EXCEPTION_XXI_34 | T0 | R-PM-12 PM XXI.34 |

Note: WITH mode equals the D-1..D-3 defaults, so the D-1..D-3 change figures reported earlier (2,354 Ashtakoota status changes against the pre-D-1 defaults) still describe WITH mode.

### 7.6 Still open

- O-1 (resolved by D-4) C-03 rajakoota vs Narada veto: both reported; WITH applies rajakoota (T2, tagged), WITHOUT applies the veto.
- O-1b (resolved by D-4) cancelled doshas restoring points: both raw_total and restored_total reported; bands use raw unless CANCELLATION_RESTORES_POINTS=true.
- O-2 KUJA_BENEFIC_ASPECT_CANCEL fires in WITH mode on a secondary (T2) basis only; tagged T2 in cancellations_fired.
- O-3 Yoni D-3 values come from secondary sources, not the scans; 14x14 orientation unverified (symmetry makes it moot for these cells).
- O-4 Not mode questions, still undecided (defaults unchanged, apply to both modes): MC_6_33_GANA_JOIN AND/OR; Kuja house scheme; DK taras 1 and 9; Raman 12 vs KP 10 factors; BHAKOOT_PARIHARA_SCHEME in WITH mode (MC_6_32_ANY vs Garga count).
- O-5 Regional nadi relaxations (Godavari side-nadi, Raman pada-nadi fallback) were treated as regional variants, not cancellations, so they are NOT switched on in WITH mode; owner may want them classed as cancellations.
- O-6 Varna lord exception is currently a flag only (no point change) in both engine versions; it is listed in cancellations_fired but does not alter scores.
- O-7 All source gaps in 7.4 remain.

