# Removed YogaVerifier functions

These `_check_` methods of `YogaVerifier` in `astrology/yogas/engine.py` were never called through `self.<name>` from any non-test code, so no yoga in `yogas_merged_comprehensive.json` (236 yogas) reached them. They were removed. The line ranges refer to the file at parent commit `e86b715`.

Restore one with: `git show e86b715:astrology/yogas/engine.py | sed -n '<start>,<end>p'` and paste it back into the class.

| # | Function | Lines at e86b715 |
|---|---|---|
| 1 | `_check_nabhasa_sankhya` | 1190-1212 |
| 2 | `_check_nabhasa_ashraya` | 1228-1244 |
| 3 | `_check_nabhasa_dala` | 1246-1289 |
| 4 | `_check_nabhasa_akriti` | 1291-1332 |
| 5 | `_check_gouri` | 1484-1495 |
| 6 | `_check_saraswati` | 1497-1522 |
| 7 | `_check_parivartana` | 1699-1803 |
| 8 | `_check_chatussagara` | 1923-1926 |
| 9 | `_check_rajalakshana` | 1928-1953 |
| 10 | `_check_damini` | 3396-3397 |
| 11 | `_check_hara` | 3467-3495 |
| 12 | `_check_bhrigu_mangala` | 3511-3519 |
| 13 | `_check_mala` | 3657-3693 |
| 14 | `_check_siva` | 3695-3745 |
| 15 | `_check_garga_moon_mercury_gemini` | 3747-3769 |
| 16 | `_check_garga_sun_leo` | 3771-3786 |
| 17 | `_check_garga_saturn_libra` | 3788-3803 |
| 18 | `_check_sanyasa` | 3867-3879 |
| 19 | `_check_vanchana_chora_bheethi` | 3963-3972 |
| 20 | `_check_jaimini_amk_dk` | 4061-4062 |
| 21 | `_check_manipravala` | 4107-4126 |
| 22 | `_check_gandharva` | 4248-4259 |
| 23 | `_check_garuda` | 4261-4270 |
| 24 | `_check_angaraka` | 4278-4280 |
| 25 | `_check_niska` | 4282-4292 |
| 26 | `_check_prasiddhi` | 4391-4393 |
| 27 | `_check_argala_on_sign` | 4601-4617 |
| 28 | `_check_dhana_lunar` | 4624-4642 |
| 29 | `_check_rajabhanga` | 4647-4674 |
| 30 | `_check_karakamsa_guru` | 4722-4776 |
| 31 | `_check_agni_marutha` | 4778-4789 |
| 32 | `_check_arishta_bhanga` | 4791-4816 |
| 33 | `_check_garga_auspicious_jupiter_lagna` | 4865-4899 |
| 34 | `_check_garga_jupiter_8th_venus_3rd` | 4901-4913 |
| 35 | `_check_garga_jupiter_lagna_venus_12th` | 4915-4940 |
| 36 | `_check_garga_libra_lagna` | 4942-4986 |
| 37 | `_check_garga_moon_mercury_gemini_9th` | 4988-5005 |
| 38 | `_check_garga_moon_saturn_2nd` | 5007-5036 |
| 39 | `_check_garga_arishta_mars_jupiter` | 5042-5058 |
| 40 | `_check_garga_chatra` | 5060-5071 |
| 41 | `_check_garga_dhana_jupiter_saturn_mercury` | 5073-5088 |
| 42 | `_check_garga_dhana_saturn_mars_moon_sun` | 5090-5113 |
| 43 | `_check_garga_saturn_6th_libra` | 5115-5129 |
| 44 | `_check_garga_saturn_moon_lagna` | 5131-5163 |
| 45 | `_check_garga_sun_9th_leo` | 5165-5179 |
| 46 | `_check_garga_sun_mercury_10th` | 5181-5195 |
| 47 | `_check_garga_venus_jupiter_moon_pisces` | 5197-5208 |
| 48 | `_check_garga_generic` | 5210-5214 |
| 49 | `_check_garga_moon_saturn_2nd_jupiter_aries` | 5797-5823 |
| 50 | `_check_garga_saturn_6th_libra_new` | 5825-5840 |
| 51 | `_check_garga_sun_9th_leo_new` | 5842-5857 |
| 52 | `_check_garga_venus_jupiter_moon_pisces_new` | 5859-5867 |
| 53 | `_check_bhrigu_dharma_karma` | 5873-5878 |
| 54 | `_check_bhrigu_jeevatma` | 5880-5885 |
| 55 | `_check_bhrigu_wealth` | 5887-5895 |
| 56 | `_check_garga_arishta_bhanga_shirshodaya` | 5901-5917 |
| 57 | `_check_medical_sun_afflicted` | 5919-5943 |
| 58 | `_check_medical_malefics_6th` | 5945-5959 |
| 59 | `_check_shubha_garga_jiva_lagna` | 5961-5979 |
| 60 | `_check_arishta_garga_mars_jup` | 6019-6039 |
| 61 | `_check_arishta_garga_rahu_moon` | 6041-6046 |
| 62 | `_check_unique_raja_garga` | 6048-6066 |
| 63 | `_check_solar_penury_garga` | 6068-6110 |
| 64 | `_check_dhana_garga_specific` | 6157-6178 |
| 65 | `_check_raja_garga_jup1_ven12` | 6180-6190 |
| 66 | `_check_raja_garga_jup8_ven3` | 6192-6202 |
| 67 | `_check_raja_garga_libra_specific` | 6204-6214 |
| 68 | `_check_raja_garga_pisces` | 6216-6229 |
| 69 | `_check_surya_vyaya` | 6231-6236 |
| 70 | `_check_sage_life_span` | 6349-6404 |
| 71 | `_check_limitless_longevity` | 6406-6424 |
| 72 | `_check_mullu` | 6438-6443 |
| 73 | `_check_shani_pravrajya` | 7031-7058 |
| 74 | `_check_tirthakrit` | 7060-7070 |
| 75 | `_check_diksha_raja` | 7072-7080 |
| 76 | `_check_hora_sara_sannyasa` | 7082-7116 |
| 77 | `_check_dharma_karma_bhrigu` | 7749-7788 |
| 78 | `_check_vipareeta_raja` | 8060-8064 |
| 79 | `_check_asubha_yoga` | 8066-8067 |
| 80 | `_check_ithasala_general` | 8324-8343 |
| 81 | `_check_isharafa_general` | 8345-8360 |
| 82 | `_check_ikkabala` | 8362-8382 |
| 83 | `_check_induvara` | 8384-8396 |
| 84 | `_check_nakta` | 8398-8443 |
| 85 | `_check_yamaya` | 8445-8469 |
| 86 | `_check_manau` | 8471-8486 |
| 87 | `_check_khallasara` | 8547-8556 |
| 88 | `_check_rudda` | 8558-8577 |
| 89 | `_check_dutthottha_davira` | 8587-8601 |
| 90 | `_check_tambira` | 8603-8611 |
| 91 | `_check_kuttha` | 8613-8616 |
| 92 | `_check_durpaha` | 8618-8625 |

## Tests removed with them

These test functions called a removed method directly. Restore with `git show e86b715:<file> | sed -n '<start>,<end>p'`.

| File | Test | Lines at e86b715 | Calls |
|---|---|---|---|
| `tests/test_batch_D.py` | `test_gandharva` | 274-275 | `_check_gandharva` |
| `tests/test_batch_D.py` | `test_garuda` | 277-279 | `_check_garuda` |
| `tests/test_batch_D.py` | `test_gouri` | 281-283 | `_check_gouri` |
| `tests/test_raja_yogas_3.py` | `test_parivartana_dead` | 64-70 | `_check_parivartana` |
| `tests/test_raja_yogas_3.py` | `test_manipravala_dead` | 71-73 | `_check_manipravala` |
| `tests/test_raja_yogas_3.py` | `test_prasiddhi_dead` | 74-76 | `_check_prasiddhi` |
| `tests/test_raja_yogas_3.py` | `test_rajabhanga_dead` | 77-80 | `_check_rajabhanga` |
| `tests/test_raja_yogas_3.py` | `test_agni_marutha_dead_zero_longitude` | 81-84 | `_check_agni_marutha` |
| `tests/test_raja_yogas_branches.py` | `test_rajalakshana_raman_and_jaimini` | 121-125 | `_check_rajalakshana` |
| `tests/test_raja_yogas_2.py` | `test_hara_jp_and_bphs` | 42-45 | `_check_hara` |
| `tests/test_batch_A.py` | `test_dhana_lunar_grading` | 260-262 | `_check_dhana_lunar` |
| `tests/test_arishta_yogas_options.py` | `test_shani_pravrajya_79_6` | 66-71 | `_check_shani_pravrajya` |
| `tests/test_arishta_yogas_options.py` | `test_shani_pravrajya_79_6_blocked_by_other_aspect` | 73-77 | `_check_shani_pravrajya` |
| `tests/test_arishta_yogas_options.py` | `test_shani_pravrajya_79_8_drekkana` | 79-84 | `_check_shani_pravrajya` |
| `tests/test_arishta_yogas_options.py` | `test_tirthakrit_79_14` | 86-94 | `_check_tirthakrit` |
| `tests/test_arishta_yogas_options.py` | `test_diksha_raja_79_15` | 96-101 | `_check_diksha_raja` |
| `tests/test_arishta_yogas_options.py` | `test_hora_sara_24_50` | 282-294 | `_check_hora_sara_sannyasa` |
