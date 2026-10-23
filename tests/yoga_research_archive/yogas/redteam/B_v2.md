# Red-team B v2 (2026-10-23 IST)
Branch wip/yoga-audit-B (0e55833), /workspace/audit_B/repo. Nothing modified. Tests on copy /tmp/rtB with venv-astro: **51/51 passed** (tests/test_nabhasa_batch_b.py).
Texts: BPHS par3140.itx ch.35/36, par0110.itx ch.3; BJ GRETIL ch.12 + Sastri 2nd ed. OCR; Saravali (Santhanam OCR) ch.21; PD itx 6.39.

## v1 status
- B-1..B-4: Confirmed earlier; unchanged.
- B-3 (subset vs exclusive): **Fixed** – `AKRITI_OCCUPANCY` option.
- B-5 (node exclusion citation): **Fixed** – re-cited.
- B-6 (180° waning edge): **Fixed** – labelled Interp.
- OPEN-B1 Ashraya precedence: **Fixed** – `NABHASA_PRECEDENCE="bj_12_12"` default, matching BJ 12.12 "āśraya-uktās tu viphalā bhavanty anyair vimiśritāḥ" and Saravali 21.7.

## Specific checks
1. **Vapi vs Gola/Ashraya – Downgrade to Alternate (owner).**
   - The precedence order is **Confirmed**: BPHS 35.17 "vīṇā saptabhagaiḥ sarvair vihāyānyān udīritān", BJ 12.10 "anyān pūrvam uktān vihāya", and PD 6.39 (same words). Sankhya yields to every earlier Dala/Akriti, Vapi included.
   - No verse puts Gola or Ashraya above Vapi; BJ 12.12 / Sar 21.7 make Ashraya yield instead. So the Gola-loses-to-Vapi outcome is not a precedence error.
   - The problem is Vapi's **default definition**. `VAPI_REQUIRE_ALL_FOUR=False` makes Vapi a subset rule. On the copy, all 7 planets in house 2 give vapi=True, gola=False. Every 1–4-sign pattern lying wholly in panaphara or apoklima houses becomes Vapi, which suppresses Gola, Yuga, Shula and Kedara there.
   - Texts:
     - BJ 12.5 "kamalaṃ tu vimiśra-saṃsthitair vāpī tad yadi kendra-bāhyataḥ": "tad" means "the same", i.e. like Kamala.
     - Sastri's gloss: "when the 7 planets occupy **the 4** succedent or **the 4** cadent houses", in parallel with Kamala's "the 4 houses". This supports all four.
     - BJ 12.3 lists "golaka" among the yogas that coincide with Ashraya, so it treats Gola as a live yoga.
     - Saravali 21.14 (Santhanam): "relegated either to Apoklima Houses … or to Panapharas". This supports the subset reading.
   - Both readings are sourced, so the code is not wrong. However, it is inconsistent: Kamala is exclusive (all four), Vapi is subset, and the in-code comment still argues that a loose Vapi "would swallow every Gola/Yuga".
   - **Recommend:** the owner should choose. If the batch's exclusive principle is to hold, BJ 12.5 favours `VAPI_REQUIRE_ALL_FOUR=True`.
2. **Asubha – Confirmed.**
   - BPHS 36.1 reads "lagne śubhayute yogaḥ śubhaḥ pāpayute 'śubhaḥ / vyayasvagaiḥ śubhaiḥ pāpaiḥ kramād yogau śubhāśubhau", i.e. a malefic in the lagna OR malefics in the 12th and 2nd.
   - BPHS 3.11 reads "arkaśanibhūputrāḥ kṣīṇendurāhuketavaḥ krūrāḥ … krūraḥ krūrayuto budhaḥ". Nodes are counted, and Mercury becomes krura when with a node. The code matches both verses.
   - The mixed-lagna flag is an acceptable Interp (the text is silent).
3. **Mala/Sarpa – the Moon exclusion and 3 kendras are Confirmed; the 4-kendra option is a BUG (engineering, not textual).**
   - BPHS 35.8 "kendratrayagataiḥ" gives 3 kendras.
   - Sastri on BJ 12.2 (p.254) reports Bhattotpala, quoting Garga and Badarayana: "the Moon should be left out of consideration". This supports `DALA_MOON="exclude"`.
   - With the Moon excluded, at most three benefics remain (Ju, Ve, Me), so `DALA_KENDRAS=4` can never form Mala. Sarpa (Su, Ma, Sa, plus Mercury only when it shares a malefic's sign) also occupies at most 3 distinct kendras, so it can never form either.
   - The 4-kendra source, Saravali 21.18 ("all Angles … occupied exclusively by benefics"), does not exclude the Moon.
   - **Recommend:** make `DALA_KENDRAS=4` imply that the Moon is counted (Saravali reading), or reject that combination.

## New
- N-B1: the Vapi docstring and comment contradict the default (see item 1).
- N-B2: the 4-kendra Dala option is dead under default Moon exclusion (see item 3).

## Counts
Confirmed 3 (precedence, Asubha, Mala/Sarpa base rule) · Downgrade to Alternate 1 (Vapi default) · Bug 1 (Dala option coupling) · Overturned 0 · Unverified 0 · Fixed from v1: 4.

## Go/no-go
**Conditional GO.** Conditions:
- the owner picks a Vapi default (all-four is recommended per BJ 12.5 / Sastri);
- the Dala 4-kendra option is fixed so it counts the Moon.
