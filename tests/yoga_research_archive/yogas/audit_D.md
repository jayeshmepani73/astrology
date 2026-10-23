# Yoga Audit: Batch D (54 dispatched yogas + 6 dead methods)

Repo audited: /tmp/amain @ b797f46 (not touched). Work copy: /workspace/audit_D/repo.
Patch: patches/batch_D.patch (engine.py only). Tests: tests/test_batch_D.py (**78 tests, all pass**).
Full repo suite with the patch, Moon hook ON and shadbala strength default (pass 5): **187 pass, 1 skip, 1 failure**. This matches the baseline exactly (delta 0). The one failure is pre-existing and unrelated: test_panchang_module_sync, FileNotFoundError.

Pass 5 applied red-team D (redteam/D.md) and the Omniresearch defaults in open_questions/q07, q08, q22, q23 and q24.

## Global defaults (with citations)

### Strength
"Strong" (बलिनि / सबले / बलाढ्य) uses the **BPHS 27.32-33 Shadbala minimums** by default. Santhanam's translation reads: "390, 360, 300, 420, 390, 330 and 300 Virupas are the Shadbala Pindas needed" (shadbala_avastha/santhanam_v1.txt L22841-22842; the same values are in constants.MINIMUM_SHADBALA_REQUIREMENTS). A planet is strong when its pinda is at least the minimum.
- The caller passes the pindas in `yoga_options["shadbala_virupas"]` or `ctx["shadbala"]`. verify_chart has no jd, so it cannot compute them itself.
- If no pinda is supplied, the code falls back to the dignity proxy (own, MT or exalted) and records `dignity_fallback` in `ctx["_bd_strength_basis"]`.
- Option `strength_mode="dignity"` uses the proxy. It is operational, not taken from a verse.

### Moon paksha
- The default benefic Moon is Shukla paksha: (Moon−Sun) mod 360 in [0, 180). `moon_benefic_requires_waxing` is **ON** by default (research/moon_paksha/report.md; BPHS 3.11).
- `moon_benefic_mode="ashtami"` gives the Shukla 8 to Krishna 8 mode: 90 ≤ el < 270, or 84 ≤ el < 264 with `moon_ashtami_edge="tithi_start"`.
- `moon_benefic_aspect_override` treats the Moon as benefic when Jupiter, Venus or Mercury joins or rasi-aspects it (JP 2.10; Santhanam's note on BPHS 3.11).
- The paksha test stays pluggable through `moon_paksha_fn`.

### Nodes
Bheri counts the seven grahas only, the same as batch B (audit_B.md §1; Raman 1947 "the seven planets"). `bheri_include_nodes` adds Rahu and Ketu.

### Open-question defaults that touch batch D
- **q08(c):** "good house" means not 6, 8 or 12 (dusthana). The 3/6/8/11/12 pāpasthāna set applies only to BPHS 34.15. This governs PD 6.44 and the PD Shankha alternate; the code is consistent with it.
- **q22:** तुङ्ग means exaltation only, per BPHS idiom, where svatuṅga and svabha are listed separately. Chamara (तुङ्गगे) and Srinatha (तुङ्गे) use exaltation only, and the code is consistent. Where the verse says स्वभोच्च (own + exaltation), as in Kahala, Mridanga, Lakshmi and Kurma, both are kept.
- **q07:** no yoga text gives combustion orbs. "Brilliant" (भास्वर, PD 6.44) uses planetary_states.is_combust, so the orb convention is the caller's.
- **q23 / q24** (Kemadruma, Mahapurusha): none of these yogas is in batch D, so there was no change.

## Sources (search status)
| Source | Status |
|---|---|
| BPHS (Santhanam Eng.; ch.36 Sanskrit from vedicpupil) | FOUND. This is the Arsha default. |
| Phaladeepika ch.6 (Sastri; vedicpupil Sanskrit 6.14/6.28/6.44) | FOUND: 3.7, 6.14, 6.21, 6.28, 6.35, 6.37, 6.44. |
| Jataka Parijata Vol I (V.S. Sastri) Adh.7 sl.128-163 | READ. Alternates for Parvata 128, Kahala 130, Sankha 138, Bheri 140, Mridanga 142, Srinatha 143, Sarada 144, Matsya 146, Kurma 148, Khadga 150, Lakshmi 152, Kusuma 154, Parijata 156, Amsavatara 160, Harihara 162. |
| Hora Sara (Santhanam) ch.19 | READ. Only Parvata (19.19) is a batch-D name. Every other name was searched and not found. |
| Saravali | Santhanam Vol I (pp.1-352, ch.1-26) OCR'd with tesseract; ch.13 has no batch-D names. Vol II is not available. KalyanaVarma English ch.1-10 has no hits. The Nirnaya Sagar 1907 Sanskrit edition (all 270 pages) was OCR'd with tesseract-san. It has no पर्वत, काहल, भेरी, मृदङ्ग, श्रीनाथ, मत्स्य, कूर्म, खड्ग, अंशावतार, हरिहर, रश्मि or सुभार्य yoga. Its hits on शङ्ख, शारद, लक्ष्मी, कुसुम, चामर and महाभाग्य are ordinary words in result verses, not yoga definitions. Status: searched, not found. |
| Raman, 300 Important Combinations (1947) | FOUND. |
| Jaimini Sutras 1.3.2 + BPHS 29.8-9 | FOUND (Sreemanta). |
| Chandra Kala Nadi (Santhanam Vol 3) | READ. Sl.5374-5482 give chart-specific (Taurus-lagna, nadiamsa-based) variants of Amsavatara, Lakshmi, Kahala, Sankha, Bheri, Matsya and Chamara. They are recorded as Nadi variants only and not implemented, because they are tied to one chart. |
| Bhrigu Nandi Nadi (R.G. Rao) | READ/grepped. Bhu Dhana, Brahmanda Buddhi, Dattatreya and the others are not named. Venus–Rahu is read only as "knowledge of the occult" or elopement (L1509, L4973). The DB rules are UNCONFIRMED. |
| Brihat Jataka, Garga Hora, Uttara Kalamrita, Prasna Marga, Manasagari, Samhitas, other Nadis | Searched; no batch-D definitions. |
| PyJHora (software only) | Compared. |

## Decision trees, classification and fix
Notation: Lx = lord of the x-th house; kendra = 1/4/7/10; kona = 1/5/9; opt = a yoga_options key; "strong" = Shadbala as above.

| Yoga | Default decision tree (Arsha), then alternates | Source | Class | Fix |
|---|---|---|---|---|
| chamara | **Default:** (L1 exalted in a kendra AND graha-aspected by Jupiter) OR (2 benefics together in the 1st, 9th, 10th or 7th). **Alternate:** opt chamara_two_benefics=across. | BPHS 36.11 | Discrepancy (Confirmed, RT D-1) | rewritten |
| kahala | **Default:** (L4 and **Jupiter** (सुखेशेज्यौ) in mutual kendras AND L1 strong) OR (L4 own/exalted AND joined with L10). **Alternates:** opt kahala_school=jataka_parijata (L4 + L9, JP 7.130; Raman #15); =phaladeepika (PD 6.35). | BPHS 36.9 | Discrepancy (Confirmed, RT D-2) | rewritten. Table wording corrected in pass 5. |
| parvata | **Default:** benefics in kendras AND the 7th and 8th शुद्ध (empty or benefic only). **Alternates:** the L1 & L12 lord variant; parvata_houses (6/8 per JP 7.128); =phaladeepika (PD 6.35); =hora_sara (HS 19.19). | BPHS 36.7 | Discrepancy (Confirmed) | rewritten |
| shankha | **Default:** (L5 & L6 in mutual kendras AND L1 strong) OR (L1 & L10 in a movable sign AND L9 strong). **Alternates:** shankha_lords_together; =phaladeepika (PD 6.37). | BPHS 36.13 | Discrepancy | rewritten |
| bheri | **Default:** **L9 strong** (भाग्यपे) AND ((the 2nd, 12th, 1st and 7th each occupied by one of the 7 grahas) OR (Venus, Jupiter and L1 in kendras)). **Alternates:** bheri_exclusive (no graha elsewhere, RT D-5); bheri_include_nodes; bheri_occupants; =jataka_parijata (JP 7.140, where the occupancy branch takes L10). | BPHS 36.15 | Discrepancy (Confirmed) | rewritten. Table wording corrected in pass 5. |
| mridanga | **Default:** L1 strong AND ≥2 planets own/exalted in a kendra or kona. The "≥2" is not stated in the verse (RT D-6). **Alternate:** =jataka_parijata (JP 7.142). | BPHS 36.17 | Correct after the helper fix | helper fix |
| sarada | **Default:** the single conjunctive list in BPHS 36.19. **Alternates:** sarada_split; =jataka_parijata (JP 7.144). | BPHS 36.19 | Discrepancy | rewritten |
| matsya | **Default:** benefics in the 1st and 9th, mixed in the 5th, malefics in the 4th and 8th. **Alternates:** matsya_school (JP 7.146); matsya_chaturasra. | BPHS 36.21 | Discrepancy | rewritten |
| kurma | **Default:** benefics in the 5th, 6th and 7th in own/exalted/friendly amsa, AND malefics in the 3rd, 11th and 1st own/exalted. **Alternates:** kurma_each_house; kurma_benefic_dignity_chart (JP 7.148). | BPHS 36.23 | Discrepancy | rewritten |
| khadga | **Default:** L2 in the 9th & L9 in the 2nd AND L1 in a kendra or kona. | BPHS 36.25; JP 7.150 | Discrepancy | rewritten |
| lakshmi | **Default:** L9 in a **kendra** (केन्द्रे) in MT or own/exaltation AND L1 strong (बलाढ्ये). **Alternates:** =jataka_parijata (JP 7.152); =phaladeepika (PD 6.21, kendra or kona). | BPHS 36.27 | Correct after the helper fix | Table wording corrected in pass 5 (it had said kendra/kona). |
| kusuma | **Default:** fixed lagna, Venus in a kendra, Moon in a kona joined by a benefic (शुभान्विते), Saturn in the 10th. **Alternate:** kusuma_school=raman. | BPHS 36.29 | Discrepancy | rewritten |
| harihara brahma | **Default:** the BPHS Hari/Hara/Brahma tree via `_check_trimurti_bphs`. **Alternate:** harihara_school=raman / jataka_parijata (JP 7.162). | BPHS 36 | Wrong-dispatch | rewired |
| srinatha | **Default:** L7 exalted in the 10th AND L10 joined with L9. **Alternates:** =jataka_parijata (JP 7.143); =phaladeepika (PD 6.28); **=raman** (Raman #32, "lord of the 10th is in the 9th", added pass 5 per RT D-13). Under Raman's rule the yoga can only arise for Sagittarius lagna, where L7 = L10 = Mercury, so it can never form. | BPHS 36.18 | Correct | dedupe + options |
| srikantha / virinchi | **Default:** the PD 6.28 trio, own/exalted/friendly. | PD 6.28 | Discrepancy | `_bd_pd28_trio` |
| vishnu | **Default:** Raman #62. | Raman | Discrepancy | rewritten |
| mahabhagya | **Default:** male: day birth with Lagna, Sun and Moon in odd signs; female: night birth with even signs. | PD 6.14 (Saravali 1907 OCR: महाभाग्य appears only as a result word) | Discrepancy | rewritten |
| sreemanta | **Default:** the 11th from AL occupied or aspected. | BPHS 29.8-9; JS 1.3.2 | Discrepancy | rewritten |
| dhenu, saurya, jaladhi, astra, kama, asura, khyati | **Default (pass 5, RT D-16):** a benefic occupies or aspects the bhava AND its lord is in a good house AND not combust AND own/exalted. The Sanskrit is a run of instrumentals with no वा. **Alternate:** opt pd_bhava_conjunctive=False gives Sastri's "or". | PD 6.44 | Discrepancy | `_check_bhava_yoga_generic` |
| bhagya | **Default:** the PD 6.44 tree for the 9th. **Alternates:** bhagya_rule=db_l9_kendra / raman_241. | PD 6.44; Raman | Discrepancy | rewritten |
| Dasavarga yogas (parijata … sridhama) | **Default:** count of Dasavarga (with D60, BPHS 7.20). **Unverified:** the combust/defeated exclusion. | BPHS 7.20 | Stub / Discrepancy | rewritten |
| devendra, vidya, lakshmi-narayana, ashta lakshmi, bhu dhana, brahmanda buddhi, guru gangadhara, makuta | DB rules | DB only (Nadi/Lomasa; BNN read, not named) | **Unverified (no primary verse)**. Changes align the code to the stated DB rule only. The red-team recommends a "DB-only" flag. | as before |
| amsavatara | **Default:** as coded. | BPHS; JP 7.160 (CKN 5374 is a chart-specific variant) | Correct | — |
| dattatreya, sanjeevani, sivaraja, tejo agni, satkalatra, paramparagat vivah, sharada | DB rules | Unverified | No change | — |
| brihat dhana | DB rule | Not found in any library text | **UNCONFIRMED**, no code change | — |
| rashmi | DB rule | Library "rashmi" hits are only generic rays or rashmi-bala; the Saravali 1907 OCR has 0 hits. | **UNCONFIRMED**, no code change | — |
| subharya | DB rule | 0 hits in all texts (including Saravali 1907) | **UNCONFIRMED**, no code change | — |

## Dead methods
Same as the previous pass:
- gouri: fixed (Raman #28).
- chatussagara: Correct (Raman #8).
- harihara_brahma: deleted.
- gandharva and garuda: fixed but unused.
- guru_gangadhara: now dispatched.

## Known limits
- The Saravali Vol II English is not available.
- The Sanskrit OCR is noisy, so a missed spelling is possible.
- The Nadi/Lomasa DB citations are unverifiable.
- Shadbala must be supplied by the caller; otherwise strength falls back to the dignity proxy, and that fallback is recorded.
