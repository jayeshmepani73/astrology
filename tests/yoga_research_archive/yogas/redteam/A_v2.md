# Red-team: Batch A v2

**Scope:** audit_A.md, audit_A_trees.md, progress_A_pass4.md, patches 0001–0021, tests/test_batch_A.py.
**Date:** 2026-10-23 IST. I did not modify any audit, code or patch.

**Sources (typed e-texts preferred over OCR):**
- yoga_sources/bphs/SANSKRITDOCS_par3140.itx (BPHS 36–37)
- vedicpupil BPHS 36.3
- enjoylearningsanskrit BPHS 36.3
- Santhanam BPHS (OCR, L24934)

## Go / no-go: CONDITIONAL GO for merging A to astrology main
No default rule in A contradicts a primary verse.

Conditions:
1. **Tests: reproduced.** `tests/test_batch_A.py` gives **67/67 passed** with /workspace/venv-astro on a copy of /workspace/audit_A/repo. The system python3 fails at import (it lacks `jpl_moshier_ephemeris`). I did not re-run the full suite.
2. **Owner decisions:**
   - Kalpadruma `kalpadruma_accept_own` (default False; see A-2 below).
   - GK enemy-sign basis: natural vs compound relationship.
   - Mahapurusha combust gate default ON. Its only support is the secondary-quoted BPHS 75.1 "balibhiḥ".
3. **Unverifiable (no primary text exists):** Chandra Mouleeswara, Guru-Chandra, Chandratreya and Gurumangala. They must stay flagged "unverifiable"; none of them is code-wrong.

## BPHS 36.3: the "nīcāstārigṛhairhīne" claim (CONFIRMED)
Three editions agree, letter for letter:
- **sanskritdocuments** (par3140.itx L543–544): "kendre devagurau lagnAchchandrAdvA shubhadR^igyute | nIchAstArigR^ihairhIne yogo.ayaM gajakesarI || 3||"
- **vedicpupil:** "केन्द्रे देवगुरौ लग्नाच्चन्द्राद्वा शुभदृग्युते । नीचास्तारिगृहैर्हीने योगोऽयं गजकेसरी". Its translation reads: "not in debilitation, combustion or an enemy's house".
- **enjoylearningsanskrit:** same Devanagari as vedicpupil. Its word-gloss transliterates "nīcāstarigṛhaiḥ" (short a), which is a typo in the gloss only. It analyses the word as dvandva nīca + asta + ari + gṛha.
- **Santhanam's translation:** "avoiding at the same time debilitation, combustion and inimical sign".

**Word split:**
- The words are nīca + asta (nīca-asta → nīcāsta, by savarṇa-dīrgha sandhi) + ari-gṛhaiḥ (instrumental plural), followed by hīne.
- hīne is the locative of hīna ("free of"). It agrees with devagurau.
- No other split gives sense: "astāri" is not a word.

**Consequences for the code:**
1. The three gates apply to **Jupiter only**. The code gates Jupiter only, and `gk_reject_moon_debilitated` defaults to False. Correct.
2. "ari-gṛha" means "a house of an enemy". The verse does not say whose enemy, or whether the relationship is natural (naisargika) or compound (pañcadhā). The guest-centric natural default (Mercury/Venus signs) is a reasonable reading but an **Interp.** Offering the host basis as an option is right.
3. "asta" means combust. The orb is operational: the verse gives none.
4. "शुभदृग्युते" means joined or aspected by a benefic. The code implements this.
   - It counts the Moon as a benefic via the paksha hook.
   - It excludes Mercury when Mercury is with a malefic, which follows BPHS 3.
- **Verdict:** keeping the gates ON by default is **Confirmed**. My v1 note "extra gates = operational" is withdrawn for the gates themselves; it now covers only the orbs and the enemy basis.

## v1 → v2 status
| v1 ID | v1 classification | v2 status |
|---|---|---|
| A-1 Kalanidhi sign branch | Overturned: the patch had deleted the BPHS 36.31 "vā" branch | **FIXED.** `kalanidhi_sign_branch=True` by default; `kalanidhi_link="strict"` gives the old behaviour |
| A-2 Kalpadruma own sign | Downgrade (svatuṅga = own or exalted) | **OPEN.** `kalpadruma_accept_own` stays False by default. The auditor logged this as an owner item. Not a merge blocker, since the option exists. |
| A-3 Amala "exactly one" | Confirmed | **FIXED** (`amala_exclusive`; 10th from lagna OR Moon) |
| A-4 Subha/Asubha | Confirmed | Applied (`asubha_mode`) |
| A-5 GK lagna kendra; Moon-only rule as alternate | Confirmed / Downgrade | **FIXED.** `gaja_kesari_mode="phaladeepika"` and `"jp"` exist; the gates are now Confirmed (above) |
| A-6 Hara | Confirmed | Unchanged |
| A-7 Lagnadhi house set | Downgrade | **FIXED** (`lagnadhi_mode="jp"`, `lagnadhi_houses`) |
| A-10 Kemadruma formation | Confirmed | Unchanged |
| A-11 Kemadruma Moon-in-kendra "no verse" | Overturned | **FIXED.** Now cited to PD 6.5 and BJ 13.3, as the option `kema_moon_in_kendra_cancels` |
| A-12 Mahapurusha combust gate | Operational | **OPEN** (default ON; owner item) |
| A-x BNN/Atri items | Unverified | **Still Unverified.** No BNN or Atri e-text is in the round-2 library. |

## New findings (pass 4)
| ID | Item | Classification | Note |
|---|---|---|---|
| A2-1 | `kema_all_four_kendras_cancels` (JB 13.14 "caturṣu kendreṣu") | Downgrade to Alternate (the audit already marks it Interp.) | Default off. OK. |
| A2-2 | Chandra Kala Nadi options (Lagnadhi fixed lagna; Kalanidhi "ckn") | Unverified (Santhanam translation only) | Default off. OK. Labelling the "day = Sun in 7–12" proxy as Interp. is correct. |
| A2-3 | Moon nature hook (paksha default) | Unverified here (separate moon_paksha research) | Pluggable. OK. |
| A2-4 | Tests | **Confirmed:** 67/67 with venv-astro | — |
