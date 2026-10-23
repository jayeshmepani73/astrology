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

## Owner-default decisions check (2026-10-23 IST)
**Where the changes live.** The changes are **not** in /workspace/audit_A/repo (HEAD fe3db96, clean) and not in research patches 0001–0021 (all dated 22:44). They exist only as **uncommitted edits in /tmp/amain** (HEAD 3ec4659; `git diff --stat`: engine.py 86 lines changed, tests/test_batch_A.py 62 lines changed; 127 insertions and 21 deletions in total). A patch or commit for them still has to be produced.

**Tests** (/workspace/venv-astro, /tmp/amain, tests/test_batch_A.py):
- First run: 69 passed, 1 failed (test_gk_enemy_sign_compound_default).
- That test passed in isolation.
- Two more full runs: **70/70 passed**.

The failure was transient. The likeliest cause is that the working tree was being edited while the tests ran; it could also be order-dependent. Recheck once the edits are committed.

(a) **Kalpadruma own sign as an option.** This is **Confirmed, but not new.** `kalpadruma_accept_own` (default False) already existed in v1, and the default is unchanged.

(b) **Mahapurusha combustion gate off by default; 'mixed' option.**
- **Implemented**: `mahapurusha_combust_gate` now defaults to False (engine L766). The docstring states that BPHS 75.1 and PD 6.1 have no combustion gate. **Confirmed.**
- BS 68.4 (GRETIL numbering, L9101–9103) reads: "tad-dhātu-mahābhūta-prakṛti-dyuti-varṇa-sattva-rūpa-ādyaiḥ / **abala-ravi-indu-yutais taiḥ saṅkīrṇā lakṣaṇaiḥ puruṣāḥ**". BS 68.6 adds: "saṅkīrṇāḥ syur na nṛpā daśāsu teṣāṃ bhavanti sukha-bhājaḥ". So the verse makes a Mahapurusha planet joined with a **weak Sun or Moon** the "mixed" type. It does **not** speak of combustion. The new option `mahapurusha_weak_luminary_mixed` (default False) codes exactly this: same sign, weak luminary, status "Mixed". The citation is **Confirmed**.
- Caveats:
  - "Weak" falls back to debilitation when no Shadbala is supplied. That is not in the verse, and the code honestly flags it `provisional`. Using the BPHS 27.32-33 minimum is also an Interp.
  - The existing option that cites "BS 69.6" uses a different numbering edition: GRETIL 68.6 is the matching verse.
  - BS 68.1 "balayutaiḥ" and BPHS "balibhiḥ" still have no default strength test. This is an open Interp; no verse defines the test.

(c) **Gaja-Kesari uses compound friendship.**
- **Implemented**: `gk_enemy_sign_basis` defaults to "compound" (L1953); the new `_compound_relation` is at L1063.
- Checked against BPHS ch. 3 (SANSKRITDOCS_par0110.itx L227–234):
  - **3.55** defines only the *natural* friends: the lords of 2/4/5/8/9/12 and of exaltation, counted from the mūlatrikoṇa.
  - 3.56 gives the temporary friends: 10/4/11/3/2/12, "daśabandhvāyasahajasvāntya". The code's (2,3,4,10,11,12) is **correct**.
  - 3.57–58 give the five-fold compound: adhimitra / mitra / sama / śatru / adhiśatru. The code's mapping is **correct**.
  - 3.58 closes with "evaṃ vivicya daivajño jātakasya phalaṃ vadet".
- So "citing BPHS 3.55" alone is **imprecise**. The docstring correctly says 3.55-58.
- Applying the compound relation to GK's "inimical sign" condition rests on the general instruction in 3.58. BPHS 36.3 does not specify it. The default is therefore textually defensible: **Confirmed as Interp**, not a verse mandate.
- Edge case: if the sign lord's longitude is missing, the function returns None and the GK is not rejected. That is acceptable.

### Revised go/no-go (A)
**Conditional GO (unchanged level).** The decisions are correctly implemented and correctly cited. Conditions before merge:
1. Commit or export the /tmp/amain edits as a patch (they are absent from audit_A/repo and patches 0001–0021).
2. Rerun the A suite on the committed tree to rule out the one transient failure.
3. Cite "BPHS 3.55-58" (not 3.55) in the owner notes, and note the GRETIL vs 69.x numbering of BS.
