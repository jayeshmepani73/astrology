# Red-team — Batch B (Nabhasa; audit_B.md)
## Executive judgment
Batch B is sound. The kendra-count fixes for Mala/Sarpa and Kamala are confirmed by the Sanskrit, and so is Sankhya precedence. One reasoning error needs flagging: the audit says "BPHS 35 counts 7 planets (सप्त)", but "sapta" in 35.6 refers to the seven Sankhya yogas. Excluding the nodes is still correct per Raman 1947 and BJ 12.

## Table
| ID | Yoga | Audit verdict | Cited source | What source actually says (quote + URL) | Red-team classification | Invented assumptions | Recommended action |
|---|---|---|---|---|---|---|---|
| B-1 | Mala / Sarpa | Wrong | BPHS 35.8 | "केन्द्रत्रयगतैः" (in three kendras). https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-35 | **Confirmed** | — | Apply. BJ 12.2 says only "केन्द्रैः"; give it as an alternate. |
| B-2 | Kamala | Wrong | BPHS 35.12; BJ 12.5 | "सर्वकेन्द्रगतैः"; BJ: "कमलं तु विमिश्र संस्थितैः" (kendras) | **Confirmed** | — | Apply |
| B-3 | Akriti exclusivity (Vapi, Yupa, etc.) | Wrong (subset vs exclusive occupancy) | BPHS 35.13ff; Raman 1947 | Raman: "seven planets should occupy the seven houses"; Vapi "exclusively all the Panaparas". vedicpupil glosses "within". | **Confirmed**, with an Alternate note (subset reading) | — | Default to exclusive. Expose a subset option. |
| B-4 | Sankhya precedence | Wrong | BPHS 35.17; JP 7.173; BJ 12.10 | "विहायान्यानुदीरितान्" / "अन्यान् पूर्वम् उक्तान् विहाय" | **Confirmed** | — | Apply |
| B-5 | Node exclusion | Wrong (nodes counted) | Audit cites "सप्त" in BPHS 35 | 35.6's "सप्त" counts the yogas, not planets | **Confirmed** on substance (Raman, BJ 12.10). The audit's reasoning is a misreading. | — | Re-cite to Raman 1947 / BJ |
| B-6 | Benefic classification | Wrong | BPHS 3.11 | Waning Moon and Mercury with a malefic count as malefic | **Confirmed** | The >180° elongation threshold for "waning" | Mark the threshold as operational |

## Re-check 2026-10-23 22:50 IST
Unchanged. I compared mtimes and content against what I reviewed:
- audit_B/patches/batch_B_nabhasa_subha.patch: mtime 22:29:28 IST.
- audit_B.md: 22:30:06 IST.
- BENEFIC_CLASSIFICATION = "bphs_3_11", still using (Moon−Sun) mod 360 > 180 for waning and Mercury in the same sign as a krura → malefic. These are the same as reviewed, and B-6 still stands.
- Note: batch D treats paksha as pluggable (_bd_moon_waxing), while B hardcodes it. Unify them when the paksha research lands.

## Unverified resolved (2026-10-23 23:10 IST, using the typed e-texts in yoga_sources/)
- B had no Unverified rows; nothing to resolve.
