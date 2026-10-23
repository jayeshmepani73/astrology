# Pass 1 (JP 7.113-127, 7.158-159; Saravali 31.34-37; PD 6.16) — source: vedicpupil.in (Sanskrit+IAST+translation), siva.sh
Raw extract: /workspace/audit_A/src/pass1_extract.txt
- JP 7.113 Adhi: benefics in 7/6/8 from Moon. = BPHS.
- JP 7.114 Lagnadhi: benefics in 6/7/8 from Lagna, not joined/aspected by malefics, AND 4th free of malefics. ALT to BPHS 36.37 (7/8). -> option lagnadhi_mode="jp".
- JP 7.116 Gajakesari: (a) Jupiter in kendra from Moon; OR (b) Moon aspected by Venus, Jupiter and Mercury, these not debilitated/combust. -> option gaja_kesari_mode="jp".
- JP 7.118-119 Amala: a benefic in 10th from Moon or Lagna (no "exclusively"). ALT to BPHS 36.5 ("kevala"). -> option amala_exclusive=False.
- JP 7.121-124 Vasi/Vesi/Ubhayachari: planets 12th/2nd/both from Sun; benefic -> good, malefic -> bad; planets in own/friend/exalt -> king-like. -> result detail "quality" (subha/papa/mishra) + "dignified".
- JP 7.125 Subha/Asubha: benefics/malefics in Lagna; Papa/Saumya-kartari: malefics/benefics in 12th & 2nd. ALT for Asubha (lagna-only) -> asubha_mode="jp".
- JP 7.126-127, 7.117, 7.120, 7.159, PD 6.16: effects only, no formation conditions.
- JP 7.158 Kalanidhi: Jupiter in 2nd/5th, joined with or aspected by Mercury and Venus, OR in the sign of those two. -> option kalanidhi_link="jp" (old engine behaviour was this reading).
- Saravali 31.34-37: effects of Jupiter+Moon conjunct in 1/4/7/10 (no named yoga, no qualifier). Supports Guru-Chandra conjunction branch classically (results only).
