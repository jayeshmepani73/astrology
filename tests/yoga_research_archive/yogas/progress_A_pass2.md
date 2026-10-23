# Batch A — pass 2 (Brihat Jataka, Uttara Kalamrita, Sarvartha Chintamani, Manasagari)
Saved 2026-10-23 (IST). Raw extracts: /workspace/audit_A/src/{bj13.txt, brihat-jataka_chapter-1[1-4].html, manasagari_c4_all.txt (614 vv), sarvartha-chintamani_c9_all.txt (101 vv), sarvartha-chintamani_c3_all.txt, uk.txt}.

## Brihat Jataka (Varahamihira) — vedicpupil.in, Sanskrit + English [V]
- 13.1 Moon in kendra/panaphara/apoklima from the Sun: low/middling/best results; Moon in own/adhimitra navamsa aspected by Jupiter or Venus: wealthy (result grading, no new yoga gate).
- 13.2 Adhi: benefics in 7th, 6th, 8th from the Moon. Same as BPHS default.
- 13.3 Sunapha/Anapha/Durudhara: planets other than the Sun in 2nd/12th/both from Moon; else Kemadruma. "kendre shitakare atha va graha-yute kemadrumo neshyate" — Kemadruma NOT accepted when the Moon is in a kendra or joined by a planet; the navamsa-kendra variant is reported and rejected ("ukti prasiddha na te"). → verse basis for `kema_moon_in_kendra_cancels` (previously "no verse located").
- 13.4 31/31/180 permutations (counting only).
- 13.5-8 effects; 13.8: Moon visible by day and waning gives inauspicious results (results modifier, cf. HS 19.7).
- 13.9 Vasumati-type: ALL benefics in upachayas from Lagna = very wealthy; from Moon = wealthy; two = moderate; fewer = little. → grading; confirms `vasumati_min_benefics` and the Lagna-stronger-than-Moon ranking.
- 12.4 / 12.5 / 12.13 Nabhasa Shakata = planets in 1st and 7th (different yoga from Jupiter-Moon Shakata). Confirms the split.
- 14.1-14.4 two-planet conjunction results: Sun+Mercury (14.1), Moon+Mars and Moon+Jupiter (14.2), Mars+Jupiter (14.3: "city head, king or wealthy brahmin"). → classical conjunction basis for Budhaditya, Chandra-Mangala, Guru-Chandra (conjunction limb) and Gurumangala (conjunction limb). BJ gives no names and no aspect limb.
- 11.x raja yogas: exaltation-based royal yogas; no Mahapurusha definition in BJ 11 (searched, not found).

## Sarvartha Chintamani (Venkatesha) — vedicpupil.in [V]
- 9.1.7 = BJ 13.3 verbatim content (Kemadruma bhanga: Moon in kendra or joined).
- 9.1.8 = Adhi, benefics in 6/7/8 from Moon.
- 9.2.14 Kemadruma results. 9.2.7 Vesi-with-Saturn defect (result).
- ch. 3 (155 vv): searched for all batch-A names — not found.

## Manasagari — vedicpupil.in ch. 4 (614 vv) [V]
- 4.2.3-4.7.2 Mahapurusha results (Ruchaka 4.2.3, Bhadra 4.3.1, Hamsa 4.4.1, Shasha 4.6.1). Defining verses 4.1.x / 4.2.1-2 are NOT on the source pages (gap) — searched, not found.
- 4.7.4 "kendroccaga yadyapi bhusutadya martanda-shitamshu-vasha bhavanti / kurvanti norvipatim": Mars etc. in kendra/exaltation but under the sway of the Sun or Moon do not make a king; only good results. → `mahapurusha_luminary_conjunction_denies`.
- 4.9-4.11 Sunapha/Anapha/Durudhara results per planet pair (results only).
- 4.12.1 Kemadruma results; 4.13.1 "vikshyamanah samastair gagana-griha-nivasaih": the Moon aspected by ALL planets cancels Kemadruma → `kema_aspected_by_all_cancels`.
- 4.14.1 Vesi/Vasi/Ubhayachari = planets other than the Moon in 2nd/12th/both from the Sun (same as BPHS).
- 4.27.101.1 Shakata = planets in Lagna and 7th (Nabhasa form).
- 4.27.102 Lalatika (Kemadruma + Moon in 8th...) — not a batch-A yoga; recorded.
- Amala, Kalanidhi, Kalpadruma, Lagnadhi, Vasumati, Hara, Gaja-Kesari, Asubha/Subhakartari, Budhaditya, Chandra-Mangala, Guru-Chandra, Gurumangala, Chandra-Mouleeswara, Chandratreya: searched (English+names), not found.

## Uttara Kalamrita (Kalidasa; P.S. Sastri tr.) — archive.org kupdf.net_uttkalamrita-kalidas-ps-sastri, djvu OCR [S: English of a translation; Sanskrit OCR illegible]
- Adhi (p.96, verse number illegible in OCR): benefics in 6/7/8 from Moon "and there should be no malefics in these houses" → `adhi_no_malefics`. Translator's note (Srutakirti): 1/2/3 planets grade leader/minister/eminent.
- Kanda 4 v.32 (as numbered by translator, OCR): a two-planet yoga acts within 12°, fully within 1°; nil at 12°; proportional between → `yuti_max_orb` (Budhaditya, Chandra-Mangala). v.33: Moon's applying aspect strengthens.
- Other batch-A names: searched, not found.
