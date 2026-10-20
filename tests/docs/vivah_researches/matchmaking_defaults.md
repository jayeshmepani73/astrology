# Matchmaking configuration defaults

Defaults of `astrology.matchmaking` follow the source classification in
`tests/docs/sources/occults/occult.md`:

1. Sage-attributed (Arsha) texts: Narada Samhita, Garga, Vasishtha, Atri,
   Brihaspati, BPHS.
2. Only where no Arsha text gives an implementable rule: non-sage (Paurusheya)
   texts: Muhurta Chintamani (MC) with its commentaries Piyushadhara and
   Maniprabha, Kalaprakasika, Prasna Marga, Jyotirnibandha.
3. Modern authors (B. V. Raman) only where nothing else exists.

Owner decisions D-1 to D-4 stand: every cancellation applies wherever possible
(D-1), Graha Maitri uses the Daivajnamanohara verse 5/4/3/1/0.5/0 (D-2), the Yoni
table is symmetric using the higher value (D-3), and every match is evaluated
with and without cancellations side by side (D-4). Every listed alternative stays
available as an option.

"KP" in option values means Kalaprakasika (Paurusheya), not Krishnamurti
Paddhati.

## Defaults by option

| option | default | source | tier |
|---|---|---|---|
| MODE | ALL | engine | - |
| VARNA_SCHEME | MC_6_22 | Narada Samhita 29.140 (same sign-varna table as MC 6.22) | Arsha |
| VARNA_LORD_EXCEPTION | true | Maniprabha p175; D-1 | Paurusheya; owner |
| VASHYA_SCHEME | MC_MANIPRABHA_4X4 | MC 6.23 + Maniprabha (Narada lists no vashya koota) | Paurusheya |
| GRAHA_MAITRI_SCHEME | DAIVAJNA_MANOHARA | D-2; Daivajnamanohara via Piyushadhara p265 | owner; Paurusheya |
| YONI_CELL_POLICY | SCAN_REREAD | Maniprabha 14x14 table (scan) | Paurusheya |
| YONI_FORCE_SYMMETRY | USE_HIGHER | D-3 | owner |
| NADI_REGION | SARVADESHA_3 | Narada Samhita 29.141 (Adi-Madhya-Antya); Narada/Garga via Piyushadhara p275 | Arsha |
| NADI_COMBINATION | ADDITIONAL | Piyushadhara p275 (Kashyapa discussion) | Paurusheya |
| NADI5_INCLUDE_ABHIJIT | false | Garga silent; unspecified | unresolved |
| NADI_GODAVARI_SOUTH | false | Piyushadhara p276 (regional variant, not a cancellation) | Paurusheya |
| NADI_PADA_FALLBACK | false | Raman Muhurtha p92 (regional variant) | modern |
| NADI_DOSHA_IS_VETO | true | Narada Samhita 29.141 (ekanadi: death) | Arsha |
| NADI_CANCELLED_COUNTS_AS_CLEAN | true | D-1 | owner |
| RAJAKOOTA_CANCELS_NADI | true | Maniprabha p185; D-1 (conflicts with the Narada veto; both modes reported) | Paurusheya; owner |
| BHAKOOT_SUBVARIANT | MC_6_31 | Narada Samhita 29.130 (6/8 death, 5/9 no progeny, 2/12 inauspicious) | Arsha |
| BHAKOOT_INIMICAL_PAIRS_BAD | false | Piyushadhara p267; scoring effect not stated | Paurusheya |
| MITRA_SHADASHTAKA_GOOD | true | Jaganmohana via p268; D-1. Narada 29.131 forbids 6/8 even with friendly lords | Paurusheya; owner |
| BHAKOOT_PARIHARA_SCHEME | ARSHA_ANY | Garga count (Jyotirnibandha via p272) or Narada 29.131 (same/friendly lords redeem 2/12 and 5/9, never 6/8) | Arsha |
| BHAKOOT_LORD_FRIENDSHIP_TEST | MUTUAL_FRIENDS | "maitri" undefined in every source | unresolved |
| REQUIRE_BHAKOOT_OR_GRAHAMAITRI | true | Maniprabha on MC 6.33 | Paurusheya |
| GANA_CANCELLATIONS | GARGA, MC_6_33, MC_6_36, ATRI | Garga, Atri; MC 6.33, 6.36; D-1 | Arsha + Paurusheya |
| MC_6_33_GANA_JOIN | OR | Atri (lords OR navamsha lords friendly) | Arsha |
| YONI_CANCELLATION | true | Piyushadhara p264; D-1 | Paurusheya |
| GM_CANCELLATIONS | VASISHTHA_NAVAMSHA, MC_6_33_BHAKOOT | Vasishtha via p270; MC 6.33 | Arsha + Paurusheya |
| TARA_VOID_MC_6_36 | true | Piyushadhara p277; D-1 | Paurusheya |
| CANCELLATION_RESTORES_POINTS | false | D-4 (both totals always reported) | owner |
| SAME_STAR_LIST | NONE | Narada Samhita 29.124-125 (same star allowed across signs, no star list) | Arsha |
| THRESHOLD_SCHEME | MANIPRABHA_BANDS | Maniprabha p174 (no older source gives guna bands) | modern |
| LOW_SCORE_PARIHARA_OVERRIDE | true | Maniprabha p190; D-1 | modern; owner |
| DK_STREE_DEERGHA | 9 | Narada Samhita 29.125-126 (within nine from the bride's star condemned) | Arsha |
| DK_DINA_TARA_1_9_PASS | true | Arsha silent; MC tara rule (only 3, 5, 7 bad) by analogy | Paurusheya |
| DK_YONI_HOSTILE_LIST | NARADA | Narada Samhita 29.139 (six enmities) | Arsha |
| DK_FRIENDSHIP | MC_6_27 | Narada Samhita 29.133-136 (identical to MC 6.27-28) | Arsha |
| DK_LORD_FRIEND_TEST | MUTUAL_FRIENDS | Kalaprakasika silent | unresolved |
| DK_GANA_14_EXCEPTION | true | Kalaprakasika p72; D-1 | Paurusheya |
| DK_KP_EXCEPTION | true | Kalaprakasika p76; D-1 | Paurusheya |
| DK_RAMAN_ANTIDOTES | true | Raman Muhurtha p93; D-1 (no older source) | modern; owner |
| DK_RAJJU_DINA_MANDATORY | false | Kalaprakasika p76 | Paurusheya |
| DK_MIN_AGREEMENTS | 5 | Kalaprakasika p76 (ten factors; Raman's twelve not used) | Paurusheya |
| KUJA_HOUSE_SCHEME | MC_PIYUSHADHARA_LAGNA_VERSE | verse 1, 12, 4, 7, 8 quoted in Piyushadhara p242 | Paurusheya |
| KUJA_REFERENCES | LAGNA | the same verse ("lagne ...") counts from the Lagna; Moon and Venus are Raman's | Paurusheya |
| KUJA_SIGN_EXCEPTIONS | true | Raman Muhurtha p99-100; D-1 | modern; owner |
| KUJA_CONJUNCTION_CANCEL | true | Raman Muhurtha p100; D-1 | modern; owner |
| KUJA_MUTUAL_CANCEL | true | Raman Muhurtha p99; D-1 | modern; owner |
| KUJA_BENEFIC_ASPECT_CANCEL | true | BPHS (Stri-jataka) known only through a secondary article; D-1 | Arsha (unverified) |
| PM_STREE_DEERGHA | 9 | Narada Samhita 29.125-126 | Arsha |
| PM_DINA_COUNT_MODE | TARA_CYCLE | Prasna Marga XXI.21 | Paurusheya |
| PM_RASI_AUTHORITY | BRIHASPATI_XXI_7 | Brihaspati via Prasna Marga XXI.7 (6/8 ruinous unless same or friendly lords) | Arsha |
| PM_FRIENDSHIP | MC_6_27 | Narada Samhita 29.133-136 | Arsha |
| PM_BHUTA_SCHEME | XXI_47 | Prasna Marga XXI.47 | Paurusheya |
| PM_CHITTA_OVERRIDE | true | Prasna Marga XXI.54-55; D-1 | Paurusheya |
| PM_RINA_59_CHOLA_ONLY | true | Prasna Marga XXI.59 notes | Paurusheya |
| CANCELLATIONS_IMPLICIT | set by mode | D-4 | owner |

## Effect on results

Over all 11,664 boy-pada x girl-pada pairs, the verdict differs between the two
modes in 2,907 Ashtakoota and 593 Dashakoota pairs (3,193 and 803 under the
previous defaults), and the restored Ashtakoota total differs from the raw total
in 3,982 pairs (4,448). With the OR join, the MC 6.33 gana parihara covers every
case the Atri parihara would, so Atri no longer fires separately.

The expected cases in `tests/data/matchmaking/cases.json` and the exhaustive
digest were regenerated under these defaults
(`tests/data/matchmaking/regenerate.py`). The original ruleset cases and digest
remain in `ruleset_reference_cases.json` and are still checked exactly by
overlaying the previous defaults.

## Unresolved

- BPHS Kuja benefic-aspect cancellation: not verifiable in the available BPHS
  text; kept on under D-1.
- Kuja, Dashakoota antidotes, guna bands and the low-score override rest on
  Raman or Maniprabha only.
- Bhakoot lord friendship, Dashakoota lord test and Abhijit in 5-nadi: no source
  defines them.
- Mitra-shadashtaka and the MC 6.32 parihara redeem 6/8, which Narada 29.131
  forbids; kept on under D-1 and reported in both modes.
- The Narada-Garga bhakoot parihara keeps the MC 6.32 nadi-purity precondition
  for uniformity; the Narada verse itself does not state it.
