# Batch A — pass 4 (occult.md sweep, red-team, Moon nature) — 2026-10-23 IST
Lists: /tmp/amain/tests/docs/sources/occult.md + occults/occult.md (parent-corrected path). Library: /workspace/research/yoga_sources/.

## New verses found
- Jatakabharana (vedicpupil) 7.2 Mahapurusha: kendra + own/exalt (no Moon reference, no strength); 7.19 = MS 4.7.4 (joined Sun/Moon -> no kingship) [V].
- JB 13.1/13.5 Vesi/Vasi/Ubhayachari from Sun; result graded by Sun's strength (results only, not coded).
- JB 13.6 Sunapha/Anapha/Durudhara (Sun excluded) [V]; 13.7 Kemadruma = no planet in 2/12 (no conjunction/kendra limbs) -> options kema_conjunction_cancels/kema_lagna_kendra_cancels=False.
- JB 13.13 aspected-by-all cancels (= Manasagari 4.13.1, existing option). 13.14 planets in all four kendras cancel -> kema_all_four_kendras_cancels (Interp.: "caturshu kendreshu" read as every kendra occupied). 13.15 specific chart -> kema_jb_13_15.
- JB 9.21 Shakata results only; 6.2 rajabhanga (n/a).
- Hora Sara (Santhanam) 19.1 Adhi 6/7/8 from Moon or Lagna, benefics free of Sun's company; 19.6 malefic Adhi adverse; 19.7 Moon kendra/panaphara/apoklima from Sun = adhama/sama/varishta, waning Moon weakens Sunapha etc.; 19.8 Kemadruma = Moon's or Lagna's kendras empty; 19.17 Lagnadhi = JP 7.114 (6/7/8, no malefic, 4th clean) [V via OCR]. HS 24.13 different "Kemadruma" (9L in 12, weak 12L in 2, malefics in 3) — not coded, owner item.
- Chandra Kala Nadi (Santhanam vol.3): S.3282 Lagnadhi only for fixed Lagna -> lagnadhi_fixed_lagna_only; S.5417-18 homonymous Kala Nidhi (movable Lagna, lord in kendra with/aspected by Jupiter or Venus, day birth) -> kalanidhi_link="ckn" (day = ctx is_day_birth else Sun in 7-12 proxy, Interp.); S.3189 Parijata (9L navamsa dispositor chain) — not Kalpadruma, not coded.
- BPHS 36.3 Gaja-Kesari Sanskrit "nīcāstārigṛhairhīne" = not debilitated, not combust (asta), not in enemy house -> gates ARE sourced; kept ON by default (red-team asked for off unless verse found). Orbs/enemy basis remain operational choices.
- Not found / no named yoga text located: Yavanajataka (Pingree OCR, no hits), Sata Yoga Manjari, Hora Makaranda, Jataka Desha Marga (archive search empty; library copy has no hits), Jataka Tattva (no OCR text), Hora Ratnam (no OCR). Thin yogas still single-source: Hara (BPHS 36.35), Vasumati (BPHS 37.6/PD 6.19/BJ 13.9), Chandra Mouleeswara, Guru-Chandra, Chandratreya, Gurumangala (no primary found -> Unverifiable).

## Red-team applied
- A-1 Kalanidhi sign branch restored as default OR (kalanidhi_sign_branch, kalanidhi_link="strict" = old).
- A-11 Kemadruma Moon-in-kendra cancel cited PD 6.5 (option kema_moon_in_kendra_cancels, BPHS default off).
- A-2 Kalpadruma own sign: option kalpadruma_accept_own exists, default left False per parent "keep Arsha default" — OWNER: red-team argues "svatunga" = own-or-exalt is the Arsha reading; flip default?
- A-7 Lagnadhi 6/7/8: lagnadhi_mode="jp" / lagnadhi_houses.

## Moon nature (pluggable)
_moon_is_benefic(ctx): default paksha (elong 0-<180); moon_nature_mode="ashtami" (90-<270, or tithi_start 84-<264), "always"; moon_benefic_aspect_override (JP 2.10); moon_is_benefic bool/callable override. Used by Gaja-Kesari and Amala Moon-benefic limbs. Missing Sun -> benefic. Strength bands not used.
