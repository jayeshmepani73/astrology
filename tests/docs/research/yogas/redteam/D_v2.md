# Red-team: Batch D v2

**Scope:** audit_D.md (22:55 IST), patches/batch_D.patch (22:54), tests/test_batch_D.py.
**Date:** 2026-10-23 IST. I did not modify any audit, code or patch.

**Sources:**
- phaladeepika/SANSKRITDOCS_phaladIpika.itx
- bphs/*.itx

**Tests: confirmed, 78/78 passed.**
- Method: copied /workspace/audit_D/orig to /tmp/dv2, then `git apply` of the patch (clean, apart from one trailing-blank-line warning).
- Interpreter: /workspace/venv-astro/bin/python.
- The system python3 lacks pytz and `jpl_moshier_ephemeris`.

## Checks
| ID | Item | Primary text | Classification | Note |
|---|---|---|---|---|
| D2-1 | PD 6.44 now defaults to "and" (`pd_bhava_conjunctive`) | itx L551–552: "bhAvaiH saumyayutekShitaistadadhipaiH susthAnagairbhAsvaraiH \| svochchasvarkShagatairvilagnabhavanAdyogAH kramAddvAdasha". A run of instrumentals with no "vA". | **FIXED / Confirmed** (v1 PD 6.44 Downgrade resolved). Sastri's "or" is kept as an option. | "saumya-yuta-īkṣitaiḥ" = joined **or** aspected (an internal compound). Check that the code allows either one, not both. |
| D2-2 | "Strong" = BPHS 27.32 pinda minimums by default | BPHS 27.32–33 itx: "aMkAgnayo.a~NgarAmAshcha khAgnayA karasindhavaH \| navAgnayaH surAstriMshad dashasaMguNitAH" = 390/360/300/420/390/330/300 | **Confirmed** | — |
| D2-3 | Dignity fallback (own/MT/exalted) when no shadbala is passed | No verse equates bala with own/MT/exalted. BPHS 27 defines strength only as shadbala. | **Invented assumption (operational).** Mitigated: the fallback is recorded in `ctx["_bd_strength_basis"]="dignity_fallback"`. | Recommend that output in fallback mode is shown as "provisional" in user-facing results, or that the caller is required to pass shadbala. It is not a textual rule and must not be presented as one. |
| D2-4 | Bheri: 7 grahas only; `bheri_exclusive` and `bheri_include_nodes` options | BPHS 36.15 (v1 D-5); Raman "the seven planets" | **FIXED / Confirmed.** Now consistent with batch B. | — |
| D2-5 | Srinatha `srinatha_school="raman"` (Raman #32: "exalted lord of the 7th occupies the 10th and the lord of the 10th is in the 9th") can never form | **Proof by exhaustive enumeration** over the 12 lagnas, with exaltation signs Su Ar, Mo Ta, Ma Cp, Me Vi, Ju Cn, Ve Pi, Sa Li. Only one lagna has L7 exalted in the 10th sign: **Sagittarius** (L7 = Mercury, exalted in Virgo = 10th). There L10 is also Mercury, which would have to be in Leo (9th) at the same time. That is impossible. | **Claim Confirmed.** It holds for every chart under sign-based exaltation. | So Raman's wording, read literally, is self-contradictory. Either Raman meant something else (e.g. a different house or lord; the scan is not checked) or the yoga is null. Keep the option but document it as never forming. Do not use it as a default. |
| D2-6 | 8 DB-only yogas marked Unverified (Devendra, Vidya, Lakshmi-Narayana, Ashta Lakshmi, Bhu Dhana, Brahmanda Buddhi, Guru Gangadhara, Makuta) | No hits in the typed BPHS/PD/JP/BJ/LJ/CC e-texts | **Confirmed Unverified** | The "DB-only" flag was asked for in v1 and is now in the audit table. Code changes only align with the DB rule. OK. |
| D2-7 | Dasavarga gates | BPHS 6.52–53 (par0110 L490–493): "asta~NgatA grahajitA nIchagA durbalAshcha ye \| shayanAdigatAstebhya utpannA yoganAshakAH", and 6.52 "svAruDhAt kendranAthAnAM" | **RESOLVED.** The gates are sourced. The audit still says "Unverified": update it. Also check that the code covers debilitated, weak and śayana. | — |
| D2-8 | Kahala/Bheri/Lakshmi table wording (v1 audit-text errors) | — | **FIXED** (pass 5 wording) | — |
| D2-9 | Harihara rewire | BPHS 36.35–36 located (Hari 2/12/8 from L2; Hara 4/9/8 from L7; Brahma 4/10/11 from L1) | Source located. Dispatch not re-checked. | — |
| D2-10 | Mridanga "≥2 planets" | Not in the verse (v1 D-6) | **OPEN** (labelled in the audit) | — |

## v1 → v2
- **Fixed:** PD 6.44 default, Bheri nodes, Bheri exclusive option, Srinatha Raman option, table wording, strength basis.
- **Resolved by the e-texts:** Dasavarga gates; Harihara source.
- **Open:**
  - the dignity fallback (an invented, labelled assumption);
  - Mridanga "≥2";
  - the DB-only yogas (Unverified by nature);
  - the Raman #32 null result (needs the page scan).

## Go / no-go
**GO**, provided the dignity fallback is surfaced as provisional and the audit's Dasavarga "Unverified" note is updated.
