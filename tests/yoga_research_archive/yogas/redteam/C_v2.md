# Red-team: Batch C v2

**Scope:** audit_C.md, audit_C/patches C20–C24, tests test_raja_batch_c*.py.
**Date:** 2026-10-23 IST. I did not modify any audit, code or patch.

**Sources (typed e-texts):**
- jataka_parijata/SANSKRITDOCS_jAtakapArijAtaH.itx
- phaladeepika/SANSKRITDOCS_phaladIpika.itx
- bphs/SANSKRITDOCS_par3140.itx
- vedicpupil JP 7.14 and 7.156

**Rule applied:** no code is called wrong without a primary verse.

## Executive judgment
- The Neechabhanga fixes match PD 7.26–28 exactly.
- Hara is fine.
- **JP 7.156:** the new D2 default is supported by Sastri, but the Sanskrit is ambiguous. The old D1 code should be described as an alternate reading, not as wrong.
- **Argala family:** it is now driven by Rangacharya (modern) **by default**. No Arsha verse exists for either the old or the new rules. The default switch is a policy choice, not a correction.
- **Unconfirmed yogas:** each one was re-searched in the typed e-texts, and every one is still unconfirmed.

## Table
| ID | Item | Primary text (quote) | Classification | Invented / note | Action |
|---|---|---|---|---|---|
| C2-1 | JP 7.156 `navamsa_of="D2"` default (old D1 called wrong) | itx L1956: "vilagnanAthasthitarAshinAthasthAneshvaro vA.api tadaMshanAdhaH \| kendratrikoNopagatae yadi syAtsvatu~Ngago vA yadi parijAtaH". vedicpupil: same. | D2: **Confirmed as Sastri's reading.** His English: "the lord of the Navamsa occupied by the lord of the secondly found Rasi". The Sanskrit pronoun "tad-" can refer to the sthāneśvara (D2) or to the rāśinātha (D1). **D1 = Alternate, not Wrong.** | Calling the old code "wrong" goes too far. | Keep the D2 default per Sastri. Relabel D1 as "alternate parse of tad-". |
| C2-2 | JP 7.156 "svatuṅgago" (own vs exaltation) | Same compound as BPHS 36.33 (red-team A-2) | **Downgrade:** `allow_own_sign=False` default is the same open issue as Kalpadruma | — | Same owner decision as A-2 |
| C2-3 | Neechabhanga R3 "mutual" removed | PD 7.27 (itx L709): "yadyeko nIchagatattadrAshyadhipastadUchchapaH kendre" (no "mutual"; kendra) | **FIXED / Confirmed** (v1 C-1) | — | — |
| C2-4 | R4 behind `include_pd_7_28_aspect=False` | PD 7.28: "yasmingrashau vartate khecharastadrAshIshena prekShitashchetsa kheTaH" is about any planet, not specifically a debilitated one | **FIXED / Confirmed** (v1 C-2) | — | — |
| C2-5 | `include_jp_7_14` option | itx L1579: "nIchasthitagrahanavAMshapatau trikoNe kendre.athavA charagR^ihe yadi janmalagne \| tadbhAvape charagR^ihAMshasamanvite vA". Verse 14 of the rajayoga chapter. | **Confirmed** as an option, default off | Whether this is a neechabhanga or a separate rajayoga: the verse names neither. Leave it off. | — |
| C2-6 | `_check_hara` 4/9/8 from L7 | BPHS 36.35 (v1 A-6) | **Confirmed.** Note that the old set {4,8,9} is the same set of houses; the only real change is `_is_benefic`. | — | — |
| C2-7 | Kendra-kona placement branch (v1 C-5) | BPHS 34.11 (itx): "kendrakoNapatI syAtAM parasparagR^ihopagau \| ekabhe dvau sthitau vApi hyekabhe.anyataraH sthitaH \|\| pUrNadR^iShTyexitau…". This is exchange, conjunction, one planet in the other's sign, or mutual full aspect. 34.13: a planet owning both a kendra and a kona, "kendre koNe sthito vā", is a special yogakaraka. | **RESOLVED.** A generic "trikona lord in a kendra" placement has no textual support. C17/C20 make `use_placement=False` the default: **Confirmed.** | Check that the "anyataraH" (one-sided occupation) relation is coded | Verify that the one-way sign occupation is in the sambandha test |
| C2-8 | Argala family (Subhargala, Poornargala, Tripadargala, Ardhargala, Padargala) on Rangacharya | No Jaimini Upadesa Sutra e-text exists (index.md). There is no "argala" yoga in the BPHS/PD/JP/BJ/LJ/CC itx files. | **Unverified** (both old and new) | Rangacharya's Yogada order, `min_order=4` and `reverse_even` all come from a modern source | Make `school="legacy"` the default, or flag both as non-Arsha. Do not describe the change as a fix. |
| C2-9 | Shakra, Vishwa, Kala, Narayana, Subhapada, Karmadhipati, Manipravala, Prasiddhi, Rajabhanga, Agni-marutha, Siva #63, Hari/Hara specific | Name search of the typed e-texts (BPHS 1–97, PD, JP, BJ, LJ, CC): no named-yoga hits. The "shiva" hit in JP is the nitya-yoga. | **Still Unverified / unconfirmed** | — | Keep them pinned by tests and flagged |
| C2-10 | C24 Sthira/Agni zero-longitude guards | Code hygiene | **Confirmed** (no textual claim) | — | — |
| C2-11 | Tests | 4 test files are present; not run (the box environment lacks `jpl_moshier_ephemeris`) | Process gap | — | Re-run |

## v1 → v2
- C-1 and C-2: **FIXED.**
- C-3 (old rule 2 kept as an option): unchanged, OK.
- C-5: **RESOLVED** (see C2-7).
- C-7 Siva: **OPEN** (Raman p.#63 scan still needed).
- C-4, C-6, C-8, C-9: unchanged, Confirmed. C-9 Parijata is refined by C2-1.

## Go / no-go
**Conditional GO** for C20–C24, provided:
1. the argala default is made legacy, or its docs are relabelled "modern/non-Arsha";
2. the D1 label is softened;
3. the tests are re-run.

## Pass 7 check (2026-10-23 IST)
Branch wip/yoga-audit-C (6b24e77). Tests run on a copy (/tmp/rtC) with venv-astro, using research/yogas/audit_C/tests/test_raja_batch_c*.py with PYTHONPATH=tests: **97/97 passed**.

1. **BPHS 34.11, one-sided occupation – Confirmed.**
   - Verse (par3140.itx L363–364): "kendrakoṇapatī syātāṃ parasparagṛhopagau / ekabhe dvau sthitau vāpi hy ekabhe 'nyataraḥ sthitaḥ", i.e. exchange, OR both in one sign, OR one of them placed [in the other's sign].
   - A default of True is text-based. The code applies it to both kendra-kona (L4889) and dharma-karmadhipati (L2045); 9L/10L is a case of kendra-kona, so that is correct.
   - Interp note: "the other's sign" is coded as *any* sign the other planet owns. The verse does not narrow it.
2. **Restored legacy argala – Confirmed.** `_legacy_argala_from_sign_class` is logically identical to the b797f46 rule: all of 2/4/11 occupied from a movable/fixed sign holding a planet, or any of them for dual. It is labelled "pre-audit engine rule, unsourced", and the Rangacharya default is labelled non-Arsha/modern. Neither carries an Arsha claim, which is correct.
3. **JP 7.156 D1 – Confirmed.** `navamsa_of="D1"` is labelled an "alternate parse of tad-". The verse "vilagnanāthasthitarāśināthasthāneśvaro vā 'pi tadaṃśanāthaḥ" admits both parses.
4. **C2-2 "svatuṅga" – Confirmed (exaltation only); own sign is an Alternate.**
   - JP 7.156 reads "svatuṅgago", and sva-tuṅga is a tatpuruṣa: "its own exaltation".
   - Reading it as "own sign or exaltation" would need a dvandva such as svarkṣa-tuṅga, which the text does not have. Raman's own-sign reading is therefore an Alternate, and `allow_own_sign=False` is correct.
   - The same word occurs in BPHS 36.33 Kalpadruma (par3140.itx L604): "kendre koṇe svatuṅge vā yogaḥ kalpadrumo mataḥ". Batch A's `kalpadruma_accept_own=False` is therefore consistent, and both options should be documented with the same rationale.
   - The audit still lists C2-2 as "OPEN"; it can be closed on this parse.
- C2-9 and C-7 are still Unverified (unchanged).

**Go/no-go (C): GO.** The one item left is a documentation sync: close C2-2 and cross-reference it with A's Kalpadruma option.
