# Yoga rules: defaults and options

Every default below cites a primary verse; a variant reading is an option, never
the default. Arsha texts (BPHS) are preferred where they speak. Options are
passed to `YogaVerifier.verify_chart(..., yoga_options={...})` unless marked
"constructor" (`YogaVerifier(options={...})`).

## Engine-wide

| Topic | Default | Options | Source |
|---|---|---|---|
| Rules with no primary source | not evaluated; chart JSON does not list them. The verifier keeps them on `not_evaluated` as "not evaluated (no primary source)" | `allow_unsourced_rules=True` tries all 34; a string or list tries only those names. A match is status `Experimental` and keeps `evidence_status`, `source_class`, `source_ref`, and `rule_version` | 34 rules remain without a settled source matching the stored formula |
| Mercury's nature | benefic only when not in the same sign as a malefic (Sun, Mars, Saturn, Rahu, Ketu, waning Moon); applied to every benefic test, Amala included | `mercury_benefic_rule="always"` (earlier rule) | BPHS 3.11 "krurah krurayuto budhah" |
| Strength ("strong", "balavan") | Shadbala at or above the BPHS minimum; the pipeline passes `shadbala_virupas` | dignity fallback when Shadbala is absent (result marked provisional) | BPHS 27.32-33 |
| 0 deg longitudes | treated as valid everywhere (`is None` tests) | - | - |

## Moon yogas

| Yoga | Default | Options | Source |
|---|---|---|---|
| Kemadruma formation | no non-Sun planet in the 2nd/12th from the Moon, with the Moon, or in a kendra from the Lagna | `kema_lagna_kendra_cancels`, `kema_conjunction_cancels` (BJ 13.3 / Jatakabharana 13.7), `kema_jp71_formation` (JP 7.71), `kema_mode="jaimini"` (JUS 1.2.119) | BPHS 37.11-13 |
| Kemadruma cancellation | on: a planet in a kendra from the Moon; the Moon in a kendra; JP 7.80 (Moon or Venus in a kendra aspected by Jupiter). The result is kept both with and without cancellation (`kemadruma_detail`) | `kema_kendra_from_moon_cancels`, `kema_moon_in_kendra_cancels`, `kema_jp_bhanga` set False; `kema_aspect_on_moon_cancels` (Saravali 13.2), `kema_aspected_by_all_cancels` (Manasagari 4.13.1), `kema_all_four_kendras_cancels` (JB 13.14), `kema_jb_13_15` | PD 6.5, BJ 13.3, JP 7.80 |
| Amala | 10th from the Lagna or from the Moon held only by benefics; Rahu and Ketu count as malefics | `amala_reference="lagna"`/`"moon"`; `amala_occupants="seven_grahas"` (BJ 2.5); `amala_exclusive=False` (JP 7.118) | BPHS 36.5 with 3.11; JP 7.119 |

## Raja yogas and Neechabhanga

| Yoga | Default | Options | Source |
|---|---|---|---|
| Dharma-Karmadhipati | 9th and 10th lords related; one-sided occupation counts | `one_sided_occupation=False` | BPHS 34.11 |
| Neechabhanga | PD 7.26/7.29 from the Lagna or the Moon; PD 7.27/7.30 also from the Lagna or the Moon (Interp.: the reference the neighbouring verses state) | `pd727_reference="lagna"` / `"mutual"`; `include_pd_7_30`, `include_jp_7_14`, `include_pd_7_28_aspect` | PD 7.26-30; JP 7.13-14 |

## Nabhasa

| Yoga | Default | Options | Source |
|---|---|---|---|
| Asubha | malefics by BPHS 3.11 | `asubha_mode`, `asubha_require_all` | BPHS 3.11 |
| Vapi | all four panaparas (or all four apoklimas) occupied, kendras empty | Saravali 21.14 subset (`VAPI_REQUIRE_ALL_FOUR=False`) | BJ 12.5 (Sastri's gloss), BJ 12.3 |
| Dala | Moon not counted | Moon counted (`DALA_KENDRAS`, Saravali 21.18) | BJ 12 |
| Vibhuka | Gada with all planets in the 7th and 10th | - | Yavana name in the BJ commentaries |

## Pravrajya

The strongest of four or more planets in one sign gives the order, BPHS 79.2-3:
Sun tapasvi, Moon kapali, Mars raktavastra, Mercury ekadandi, Jupiter yati,
Venus chakradhara, Saturn nirgranthika. BJ 15.1 names (Venus charaka, Saturn
nirgrantha) are an option (constructor `pravrajya_order_table="bj_15_1"`). There is no "Vibhuka Pravrajya" in either text.

## Arishta

| Yoga | Default | Options | Source |
|---|---|---|---|
| Shashta-varsha | Jupiter in a sign of Mars in the 2nd, 6th or 8th (constructor `shashta_mode="garga_1_7"`) | `shashta_garga_houses=(6, 8, 12)` (Pathak's Hindi); `shashta_mode="saravali_10_8"` (Saravali 10.9 in the 1907 ed.; the literal reading never fires), `"jp_4_44"`, `"any"` | Garga Hora 1.7 (Eng.) = 1.5 (Pathak) |
| Vimsati-dina (20 days) | Rahu in the lagna and Moon in the 6th or 8th; or Rahu in the 4th and Moon in a kendra | `VIMSATI_GARGA_MOON_HOUSES=(6, 9)`, Saravali 10.81, Manasagari | Garga Hora 1.6-7 (Pathak) |

Deva Mani and Jayamangala are horse-omen texts and are not natal yogas (removed from the catalog). Trimurti is the BPHS 36.35-36 heading for Hari, Hara, and Brahma, not a separate combination of benefics in the 2nd, 9th, and 11th.

## Doshas (`astrology/doshas`)

| Dosha | Default | Options | Source |
|---|---|---|---|
| Mangal | Mars in the 1st, 4th, 7th, 8th or 12th from the Lagna; result with and without the sign exceptions and Mars with Jupiter or the Moon | `mangal_scheme="B"` (2nd instead of 1st, Kerala verse); `mangal_refs="lagna_moon"` / `"lagna_moon_venus"` | anonymous verse in Piyushadhara on Muhurta Chintamani 6.7; Raman, Muhurtha pp. 98-100 |
| Pitra | a malefic in the 9th, the 5th lord with Saturn, and Mandi in a trine (needs Mandi) | `pitra_dosha_mode="bphs_pitrishapa"` (Sun debilitated in the 5th in a Saturn navamsa, hemmed by malefics); `"db"` (earlier rule, unsourced) | Jataka Parijata, putra ch. v.34; BPHS purvajanma-shapa v.20 |
