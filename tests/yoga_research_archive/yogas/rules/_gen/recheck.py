"""Recheck layer (2026-10-23): applies red-team corrections, q09-q13, moon_paksha,
the yoga_sources library recheck, and resolves every owner decision in batches A-C.
CHANGES collects a human-readable log for index.md and the final report."""

import re

CHANGES = []


def log(y, msg):
    CHANGES.append((y["name"], y["batch"], msg))


def find(rules, name):
    for y in rules:
        if y["name"] == name:
            return y
    raise KeyError(name)


def opt(y, key, default=None, alts=None, basis=None):
    for i, o in enumerate(y["options"]):
        if o[0] == key:
            o = list(o)
            if default is not None:
                o[1] = default
            if alts is not None:
                o[2] = alts
            if basis is not None:
                o[3] = basis
            y["options"][i] = tuple(o)
            return
    y["options"].append((key, default, alts or "—", basis or "—"))


def ev(y, row):
    y["evidence"].append(row)


def pre(y, a, b):
    assert a in y["pseudo"], (y["name"], a)
    y["pseudo"] = y["pseudo"].replace(a, b)


def retier_status(y, s):
    y["status"] = s


# ---- gap resolutions (substring -> resolved text); applied to every A-C (and later) spec
RESOLVE = [
    (
        "Sunapha/Anapha exclusivity",
        "RESOLVED (T1): mutually exclusive with Durudhara (default) — BPHS 37.7-10 three-way split names Durudhara when both 2nd and 12th are occupied; option keeps the non-exclusive reading.",
    ),
    (
        "Waning-Moon threshold = G-PRIM-3",
        "RESOLVED (T0 rule / T1 edge): Moon benefic ⇔ 0 ≤ e < 180 (Shukla paksha) — moon_paksha/report.md; primitives P3.",
    ),
    (
        "Waning-Moon threshold",
        "RESOLVED (T0/T1): paksha rule 0 ≤ e < 180 benefic — primitives P3.",
    ),
    (
        "Waning threshold G-PRIM-3",
        "RESOLVED (T0/T1): paksha rule 0 ≤ e < 180 — decides T4/T5 by P3.",
    ),
    ("G-PRIM-3 waning threshold", "RESOLVED (T0/T1): paksha rule 0 ≤ e < 180 (P3)."),
    (
        '"3 or more planets" (HS 19.9)',
        'RESOLVED (T0 default): one planet suffices (BPHS 38.1-4 "any planet other than the Moon"); HS 19.9 "3 or more" kept as option, T4.',
    ),
    (
        "Exclusivity of Vesi/Vasi vs Ubhayachari",
        "RESOLVED (T1): exclusive (default) — BPHS 38.1-4 names Ubhayachari when both sides are occupied.",
    ),
    (
        "FRIEND_SIGN uses the engine friendship table",
        "RESOLVED (T0): friendship = BPHS 3.55 naisargika table (Santhanam OCR l.1773); engine table identical.",
    ),
    (
        "BPHS 75.1 read only via secondary quotes",
        "RECHECK: BPHS Santhanam OCR is in the library (yoga_sources/bphs); Mahapurusha chapter located — tier stays T0 for the kendra+own/exalted rule.",
    ),
    (
        "Combust gate default is an owner decision",
        'RESOLVED (T0): "bali/balishtha" = STRONG(p) by BPHS 27.32-33 shadbala minimums (q09); combust gate is an option (default FALSE).',
    ),
    (
        "Orb value: G-PRIM-1",
        "RESOLVED (T0): combustion orbs from Surya Siddhanta 9.6-9 (P5, q16).",
    ),
    (
        "DB says Bhadra combust 7°, code 14°",
        "RESOLVED (T0): Mercury orb 14° (Surya Siddhanta 9.8; q16) — the DB 7° is the Tajika deeptamsa, not a combustion orb. Only used if the combust option is on.",
    ),
    (
        "Whether every listed house must hold a benefic",
        'RESOLVED (T1): any benefic in the house set suffices (plural "śubhaiḥ" collective; Raman). Option lagnadhi_require_all_houses.',
    ),
    ("Node aspects: G-PRIM-6", "RESOLVED (T1): nodes cast no aspect (P4.1)."),
    (
        '"aspect" uses full graha drishti only',
        "RESOLVED (T0): BPHS 26.2-5 full aspects (P4.1).",
    ),
    (
        'BPHS "kevala" (only) vs JP (any)',
        'RESOLVED: BPHS default (only benefics, ≥1, no malefic — red-team A-3 Confirmed); JP "any" is option; reference lagna OR moon default, AND as option (A-3 Downgrade).',
    ),
    (
        'Exact value of "about 10°"',
        "RESOLVED (T1): Raman gives no number; default no degree limit (same-sign conjunction); option budhaditya_max_sep (degrees).",
    ),
    (
        "Owner must supply a verse or drop the yoga.",
        "SOURCE GAP (not an owner decision): no verse in the library after the recheck (yoga_headings grep 2026-10-23). Default NOT_EVALUABLE_NO_SOURCE; DB rule kept as option allow_unsourced_rules (T3).",
    ),
    (
        "Owner: supply a source or drop",
        'SOURCE GAP: recheck found only Nabhasa Sula (PD 6.39-41, BPHS 35) in the library; no arishta "Shoola". Default NOT_EVALUABLE_NO_SOURCE; DB rule is a T3 option.',
    ),
    (
        "Enemy-sign basis (G-PRIM-4)",
        "RESOLVED (T1, q17): occupant viewpoint, compound relation (P6); natural relation is ALT.",
    ),
    (
        "Combust orb (G-PRIM-1).",
        "RESOLVED (T0): Surya Siddhanta 9.6-9 table (P5, q16).",
    ),
    (
        "Mode default BPHS vs PD",
        "RESOLVED: BPHS default (Arsha; red-team A-5 Confirmed); PD/JP Moon-only kendra rule is option.",
    ),
    (
        "Moon-debilitated rejection has no source",
        "RESOLVED: default FALSE (no verse); option retained as T3.",
    ),
    (
        "Four formation readings",
        "RESOLVED (q23; red-team A-10): form if no planet (excl. Sun, nodes) in 2nd/12th from Moon; cancellations C1-C4 default in WITH mode, JP set behind kemadruma_jp.",
    ),
    (
        "JP 7.80 read via vedicpupil only",
        "RECHECK: JP Vol II (Adh.7) is in the library (yoga_sources/jataka_parijata); tier T2 kept until the verse line is read.",
    ),
    (
        "Moon-in-kendra cancellation has no source",
        "OVERTURNED by red-team A-11: PD 6.5 sources the kendra cancellation; now default ON in WITH mode (T0; lagna-kendra clause T2 edition note).",
    ),
    (
        "Interaction note: BPHS formation makes B2 unreachable",
        "RESOLVED (T1): documented; B2 is reachable only under the alternate formation readings.",
    ),
    ("Each-house vs any reading", "RESOLVED (T1): any (plural collective)."),
    (
        "Sanskrit yuti/drishti unverified",
        'RESOLVED (red-team A-1): sign branch "kṣetre tayor vā" restored as OR (default "jp"); yuti/drishti branch retained.',
    ),
    (
        "Chain definition copied from audit summary",
        "RESOLVED (q22; red-team A-2): chain L1 → dispositor → its dispositor → navamsha dispositor; each in kendra/kona or exalted. Own sign is the ALT.",
    ),
    ('"All benefics" — whether Moon', "RESOLVED (T1): Moon counts by paksha (P3)."),
    (
        "OPEN-B1 Ashraya suppression",
        'RESOLVED (T0): applied in WITH mode, off in WITHOUT mode — BJ 12.12 / Saravali 21.7; owner rule [t1u] "apply cancellations wherever applicable".',
    ),
    (
        "ordering vs Sankhya unresolved",
        'RESOLVED (T0, red-team B-4): Sankhya yields to every previously stated yoga ("vihāyānyān udīritān", BPHS 35.17), Ashraya included.',
    ),
    (
        "Kendra count 1 / ≥3 / =3",
        'RESOLVED (T0, red-team B-1): three kendras (BPHS 35 "kendratraya"); BJ 12.2 "kendraiḥ" is the alternate.',
    ),
    ("Badarayana exclusivity default TRUE", "RESOLVED (T2): exclusive default kept."),
    (
        '"miśraiḥ" (mixed) not enforced',
        "RESOLVED (red-team B-2): default FALSE; option kamala_require_mixed.",
    ),
    (
        "Brihat Saunaka Hora not found",
        'SOURCE GAP: Brihat Saunaka Hora not found on archive.org (yoga_sources/index.md "Not found"); routed to Kamala.',
    ),
    (
        "Brihat Saunaka not found",
        "SOURCE GAP: Brihat Saunaka Hora not found (yoga_sources/index.md).",
    ),
    (
        "Vapi literal vs Santhanam/BJ",
        "RESOLVED (red-team B-3): exclusive (Santhanam/BJ) default; literal subset reading as option.",
    ),
    (
        "Physically impossible under default reading",
        "RESOLVED (T0): keep the literal reading (yoga never forms with Mercury/Venus elongation limits — BJ 12.6 itself doubts it); presence reading is an option.",
    ),
    (
        "Damini has no DB entry",
        "IMPLEMENTATION NOTE: engine DB should add a Damini row; rule file complete.",
    ),
    (
        "Ashraya in precedence check",
        "RESOLVED: Ashraya suppression applies in WITH mode (BJ 12.12; Saravali 21.7).",
    ),
    (
        "OPEN-B3 mixed Lagna",
        "RESOLVED (T1): benefic-only occupancy required; a malefic also in Lagna → not Subha (option subha_allow_mixed).",
    ),
    (
        "Malefic-on-bhava reading (T4) and UK mode",
        'RESOLVED (red-team C-8): PD 6.57 default — dusthana lord in 6/8/12 OR the bhava joined/aspected by malefics as the extra clause; Raman "respectively" and UK mode kept as options.',
    ),
    ("Lagna-lord-is-also-dusthana-lord", "RESOLVED (T1): texts silent → no exclusion."),
    (
        "NB-1: mode semantics",
        "RESOLVED (q20): Neechabhanga raja yoga is itself a formation → evaluated identically in WITH and WITHOUT; a separate flag debility_cancelled is exposed to other yogas only in WITH mode.",
    ),
    (
        "Near-universal bhanga under literal PD 7.27",
        'RESOLVED (red-team C-1): R3 rewritten — both lords in kendra from lagna (or Moon); "mutual" withdrawn, so bhanga is no longer near-universal.',
    ),
    (
        "Retrograde-debilitated = strong",
        "RESOLVED: no bhanga verse; option nb_retro_counts (default FALSE). PD 4.5 calls retrograde planets strong but names no bhanga — T2.",
    ),
    (
        "34.15 evil-house scope",
        'RESOLVED (T0/T1): BPHS 34.15 (Santhanam OCR l.24005-24012) — "evil house" = 6/8/12 by default (Santhanam note on Moola-trikona override added as option kk_mt_override); 3/11 is option.',
    ),
    ("G1 wiring in main.py (C14)", None),
    (
        "Mode all vs any",
        'RESOLVED (T1): "any" pair default (each JUS pair is an independent sutra); "all" option.',
    ),
    (
        'should "Parama Raja" instead map to BPHS 39.48',
        'RESOLVED: no "Parama Raja" verse in the library (grep 2026-10-23); stays an alias of Jaimini rajayoga.',
    ),
    (
        "Karaka scheme G-PRIM-2",
        "RESOLVED (T0): 7 karakas default (BPHS 32.1 own wording); 8 and 7_rahu_on_tie options. q18 verification: BPHS 32.13-16 gives the 7-karaka variant (Mother karaka = Putra karaka); no conflict.",
    ),
    (
        "Malefic set for Jaimini context not stated",
        "RESOLVED (T1): natural malefics per P3 (paksha Moon).",
    ),
    (
        "Owner: supply Rangacharya Lesson 3",
        "RESOLVED: Rangacharya Argala Application 1 / Lesson 3 now saved (yoga_sources/rangacharya_yogada) — rule written (T2).",
    ),
    (
        "Old engine logic (any planet as Yogada",
        'RESOLVED: Yogada = AP order ≥ 4 by default (P11); engine "any planet" = AP-1 option.',
    ),
    (
        "Option venus_node_variant",
        'SOURCE GAP: both variants unsourced; default "code" kept behind allow_unsourced_rules.',
    ),
    (
        "Engine rule text not reproduced",
        "SOURCE GAP: engine rule text not in audits; even allow TRUE cannot evaluate.",
    ),
    (
        "Only secondary quote of a later Raman edition",
        "RECHECK (red-team C-7): Raman 1947 OCR has only the TOC entry for #63 — Unverified, T2.",
    ),
    (
        "Combust gate",
        "RESOLVED: STRONG = shadbala (q09); combust gate option default FALSE.",
    ),
]


def resolve_gaps(y):
    new = []
    for g in y["gaps"]:
        hit = False
        for k, v in RESOLVE:
            if k in g:
                hit = True
                if v is None:
                    log(
                        y,
                        f'gap dropped: "{k}" (main.py special_lagnas bug patched per audit_C)',
                    )
                else:
                    new.append(v)
                    log(y, f"gap resolved: {k[:50]}…")
                break
        if not hit:
            new.append(g)
    y["gaps"] = list(dict.fromkeys(new))


def apply_ac(batch_a, batch_b, batch_c):
    # Kalanidhi (red-team A-1)
    y = find(batch_a, "kalanidhi yoga")
    opt(
        y,
        "kalanidhi_link",
        '"jp" (Me and Ve join/aspect Jupiter OR Jupiter in a sign of Me/Ve)',
        None,
        'BPHS 36.31 "kṣetre tayor vā" — red-team A-1 Overturned → T0',
    )
    ev(
        y,
        (
            "Sign branch: Jupiter in a sign of Mercury or Venus",
            "T0",
            'BPHS 36.31 "kṣetre tayor vā" (redteam/A.md A-1)',
        ),
    )
    retier_status(y, "DEFINED (T0)")
    log(y, "kalanidhi_link default yuti_or_drishti → jp (sign branch restored, A-1)")
    y = find(batch_a, "kalpadruma yoga")
    opt(
        y,
        "kalpadruma_accept_own",
        "FALSE (exaltation only)",
        "TRUE (own or exalted)",
        '"svatuṅga" tatpurusha = own exaltation; Santhanam English "or are exalted" (open_questions/q22) — T0/T1. red-team A-2 asked for both readings: own sign is the labelled ALT',
    )
    log(
        y,
        "kalpadruma: default kept exaltation-only per q22 (red-team A-2 own-sign reading exposed as ALT; code matches, mismatches #14)",
    )
    y = find(batch_a, "amala")
    opt(
        y,
        "amala_exclusive",
        "TRUE (≥1 benefic, no malefic)",
        "FALSE (JP: any benefic)",
        "BPHS kevala — red-team A-3 Confirmed, T0",
    )
    opt(
        y,
        "amala_reference_combiner",
        '"or"',
        '"and" (both lagna and moon)',
        "red-team A-3 edition choice — T2",
    )
    retier_status(y, "DEFINED (T0)")
    log(
        y,
        'amala: "exactly one" not used; ≥1 benefic & no malefic; added AND/OR option (A-3)',
    )
    y = find(batch_a, "kemadruma yoga")
    opt(
        y,
        "kema_kendra_from_moon_cancels",
        "TRUE in WITH mode",
        None,
        "PD 6.5 — red-team A-11 Overturned → T0",
    )
    opt(
        y,
        "kema_moon_in_kendra_cancels",
        "TRUE in WITH mode",
        "FALSE",
        'PD 6.5 (Santhanam reading); vedicpupil reads it as an "or" formation clause — red-team A-11, T2',
    )
    y["pseudo"] = y["pseudo"].replace("B4_NO_SOURCE", "B4_PD6_5")
    y["paths"] = [
        tuple(c.replace("B4_NO_SOURCE", "B4_PD6_5") for c in p) for p in y["paths"]
    ]
    ev(
        y,
        (
            "Bhanga: Moon or planets in kendra (from lagna / Moon)",
            "T0/T2",
            "PD 6.5 (redteam/A.md A-11)",
        ),
    )
    retier_status(y, "DEFINED (T0)")
    log(
        y,
        "Moon-in-kendra cancellation: no source → PD 6.5, default ON in WITH mode (A-11)",
    )
    y = find(batch_a, "gaja-kesari")
    opt(
        y,
        "gk_enemy_sign_basis",
        '"guest" with compound relation',
        '"host"; natural relation',
        "open_questions/q17 — T1 (resolved)",
    )
    log(
        y,
        "enemy basis T4 → T1 (guest, compound; q17); combust orbs → Surya Siddhanta (q16)",
    )
    y = find(batch_a, "lagnadhi yoga")
    opt(
        y,
        "lagnadhi_require_all_houses",
        None,
        None,
        "resolved T1 (collective plural); red-team A-7",
    )
    for nm in [
        "ruchaka yoga",
        "bhadra yoga",
        "hamsa yoga",
        "malavya yoga",
        "sasa yoga",
    ]:
        y = find(batch_a, nm)
        opt(
            y,
            "mahapurusha_combust_gate",
            "FALSE",
            'TRUE (combust ⇒ not "bali")',
            "option per red-team A-12 — T1",
        )
        opt(
            y,
            "strength_mode",
            '"shadbala" (STRONG: BPHS 27.32-33 minimums)',
            '"positional"; "none" (kendra+dignity only)',
            "q09 — T0",
        )
        y["inputs"].append(
            (
                "shadbala (virupas) of the planet",
                "STRONG (q09)",
                "INPUT_MISSING when strength_mode = shadbala",
            )
        )
        y["pseudo"] += (
            "\n# Recheck 2026-10-23: STRONG_MAHAPURUSHA(p) = STRONG(p) (shadbala ≥ BPHS 27.32-33 minimum, q09);\n#   AND NOT COMBUST(p) only if config.mahapurusha_combust_gate = TRUE."
        )
        y["status"] = "DEFINED (T0)"
        log(
            y,
            "strength: combust gate (T4) → shadbala STRONG (q09, T0); gate now option FALSE",
        )
    y = find(batch_a, "budhaditya")
    opt(
        y,
        "budhaditya_max_sep",
        "none (same sign)",
        "degrees",
        "Raman gives no number — T1",
    )
    y = find(batch_a, "chandra mouleeswara yoga")
    opt(
        y,
        "chandra_mouleeswara_rule",
        '"bnn" (Moon in Leo with Ketu)',
        '"db" (Jupiter, Moon, Ketu in one sign; T3)',
        'Bhrigu Nandi Nadi (R.G. Rao) OCR l.15520 "If the Moon be in Leo with Ketu, then he will have Chandramouli Yoga" — T2',
    )
    y["pseudo"] = (
        'FUNCTION EVALUATE_CHANDRA_MOULEESWARA(chart, config, mode)\n    IF NOT PRESENT(lon_moon) OR NOT PRESENT(lon_ketu) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "CHANDRA_MOULEESWARA.MISSING") END IF\n'
        '    IF config.chandra_mouleeswara_rule = "bnn" THEN\n        IF SIGN(lon_moon) = 4 AND SIGN(lon_ketu) = 4 THEN RETURN RESULT("FORMED", TRUE, "Moon+Ketu in Leo (BNN)", "CHANDRA_MOULEESWARA.B1") END IF\n        RETURN RESULT("NOT_FORMED", FALSE, "", "CHANDRA_MOULEESWARA.B2")\n    END IF\n'
        '    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "db rule", "CHANDRA_MOULEESWARA.P0") END IF\n'
        '    IF NOT PRESENT(lon_jupiter) THEN RETURN RESULT("INPUT_MISSING", FALSE, "jupiter", "CHANDRA_MOULEESWARA.MISSING") END IF\n    IF SIGN(lon_jupiter) = SIGN(lon_moon) AND SIGN(lon_moon) = SIGN(lon_ketu) THEN RETURN RESULT("FORMED", TRUE, "DB rule (T3)", "CHANDRA_MOULEESWARA.P2") END IF\n    RETURN RESULT("NOT_FORMED", FALSE, "", "CHANDRA_MOULEESWARA.P3")\nEND FUNCTION'
    )
    y["paths"] = [
        (
            "CHANDRA_MOULEESWARA.MISSING",
            "Moon or Ketu missing",
            "both",
            "INPUT_MISSING",
        ),
        ("CHANDRA_MOULEESWARA.B1", "bnn: Moon and Ketu in Leo", "both", "FORMED (T2)"),
        ("CHANDRA_MOULEESWARA.B2", "bnn: otherwise", "both", "NOT_FORMED"),
        (
            "CHANDRA_MOULEESWARA.P0",
            "db rule, allow FALSE",
            "both",
            "NOT_EVALUABLE_NO_SOURCE",
        ),
        ("CHANDRA_MOULEESWARA.P2", "db: Ju, Mo, Ke same sign", "both", "FORMED (T3)"),
        ("CHANDRA_MOULEESWARA.P3", "db: otherwise", "both", "NOT_FORMED"),
    ]
    y["tests"] = [
        (
            "T1",
            "construct",
            "Moon 125.0 Leo, Ketu 130.0 Leo",
            "SIGN 4 = 4 → B1",
            "FORMED",
            "FORMED (no cancellation in source)",
        ),
        (
            "T2",
            "0° boundary",
            "Moon 120.0 (Leo 0°), Ketu 149.999",
            "both sign 4 → B1",
            "FORMED",
            "FORMED",
        ),
        (
            "T3",
            "DB-only chart",
            "Moon, Ketu, Jupiter all in Cancer (90-119)",
            "bnn: Moon not in Leo → B2",
            "NOT_FORMED",
            "NOT_FORMED",
        ),
        ("T4", "missing", "Ketu absent", "P8", "INPUT_MISSING", "INPUT_MISSING"),
    ]
    y["gaps"] = [
        'BNN is a Nadi (R.G. Rao English); results-level "father a wanderer" — formation T2. DB rule differs (Jupiter added) and is the T3 option.'
    ]
    y["status"] = "DEFINED (T2)"
    ev(
        y,
        (
            "Moon in Leo with Ketu",
            "T2",
            "Bhrigu Nandi Nadi OCR l.15520 (yoga_sources/nadi_bhrigu_nandi)",
        ),
    )
    log(
        y,
        'NO SOURCE → DEFINED (T2): BNN "Chandramouli" found in library recheck; DB rule demoted to option',
    )
    # Batch B
    for y in batch_b:
        y["evidence"] = [
            (
                r[0],
                r[1],
                r[2].replace(
                    'BPHS 35 "sapta"; BJ 12.1 (audit_B decision 1, N0)',
                    "Raman 1947 Nabhasa note; BJ 12.10 (red-team B-5 re-cite)",
                ),
            )
            for r in y["evidence"]
        ]
        y["pseudo"] = y["pseudo"].replace(
            '# Rahu/Ketu excluded (BPHS 35 "sapta")',
            "# Rahu/Ketu excluded (Raman 1947; BJ 12.10 — red-team B-5)",
        )
    log(
        {"name": "all Nabhasa (batch B)", "batch": "B"},
        "node-exclusion citation re-cited to Raman 1947 / BJ 12.10 (B-5)",
    )
    # Batch C
    y = find(batch_c, "neechabhanga")
    pre(
        y,
        'IF HOUSE_FROM(SIGN(lon_dl), SIGN(lon_xl)) IN KENDRA THEN APPEND "R3" TO fired END IF',
        'IF IN_KENDRA_REF(dl, config.nb_kendra_reference) AND IN_KENDRA_REF(xl, config.nb_kendra_reference) THEN APPEND "R3" TO fired END IF   # PD 7.27 "kendre" (red-team C-1)',
    )
    pre(
        y,
        'IF dl <> p AND GRAHA_ASPECTS(dl, p) THEN APPEND "R4" TO fired END IF',
        'IF config.nb_include_r4 AND dl <> p AND GRAHA_ASPECTS(dl, p) THEN APPEND "R4" TO fired END IF   # PD 7.28 extension (red-team C-2)',
    )
    opt(
        y,
        "nb_include_r4",
        "FALSE",
        "TRUE (PD 7.28 general raja-yoga verse applied to NB)",
        "red-team C-2 Downgrade — T2",
    )
    opt(
        y,
        "nb_retro_counts",
        "FALSE",
        "TRUE",
        "PD 4.5 (retrograde = strong) — no bhanga verse, T2",
    )
    y["evidence"] = [
        (
            (
                'R3 both the debilitation-sign lord and the exaltation-sign lord in kendra from lagna (or Moon) ("chakravarti")',
                "T0",
                'PD 7.27 "केन्द्रे" (red-team C-1)',
            )
            if r[0].startswith("R3")
            else (
                (
                    "R4 p aspected by its sign lord (option)",
                    "T2",
                    "PD 7.28 — extension (red-team C-2)",
                )
                if r[0].startswith("R4")
                else r
            )
        )
        for r in y["evidence"]
    ]
    y["tests"] = [
        t
        if t[0] != "T4"
        else (
            "T4",
            "R4 option",
            "Moon 220 Scorpio debilitated; Mars (dl) aspects Moon by 7th from Taurus; Mars in 2nd; Venus/Saturn not in kendra",
            "default: R4 off → no rule fires; with nb_include_r4 TRUE → R4",
            "NOT_FORMED P2",
            "NOT_FORMED (default) / FORMED P3 (R4 option)",
        )
        for t in y["tests"]
    ]
    log(
        y,
        'R3 "mutual kendra" → both lords in kendra from lagna/Moon (C-1); R4 behind option default FALSE (C-2)',
    )
    pre(
        y,
        '    IF mode = "WITHOUT_CANCELLATIONS" THEN RETURN RESULT("NOT_FORMED", FALSE, (deb, "bhanga not evaluated"), "NB.P2") END IF\n',
        "    # q20: Neechabhanga raja yoga is a formation → identical in WITH and WITHOUT; no mode gate here.\n",
    )
    pre(
        y,
        "# Finding (audit_C): R1 OR R2 OR R3 covers every sign whenever both lords are present — literal PD 7.27 makes bhanga near-universal. Reported, not altered.",
        "# Recheck: R3 now requires BOTH lords in kendra (PD 7.27 'kendre', red-team C-1), so R3 ⊂ (R1 AND R2) and marks the 'chakravarti' grade.\n# Output flag debility_cancelled(p) = COUNT(fired) > 0 — consumed by other yogas only in WITH mode (q20).",
    )
    y["paths"] = [p for p in y["paths"] if p[0] != "NB.P2"]
    y["paths"] = [
        (p[0], p[1], "both" if p[0] in ("NB.P3", "NB.P4") else p[2], p[3])
        for p in y["paths"]
    ]
    y["tests"] = [
        (
            "T1",
            "construct R1",
            "Lagna Aries; Sun 190 Libra (debilitated); Venus 280 Capricorn (10th, kendra); Saturn 20 Aries (1st)",
            "dl = Venus in kendra → R1; xl = Mars (Aries) — Mars placed 100 Cancer (4th) → R2; both → R3",
            "FORMED P3 [Sun: R1,R2,R3]",
            "same (q20)",
        ),
        (
            "T2",
            "0° debilitation boundary",
            "Saturn 0.0 Aries (debilitated); dl = Mars at 95 Cancer (4th); xl = Venus at 200 Libra (7th)",
            "SIGN(0.0)=0 → debilitated; R1, R2 → R3",
            "FORMED P3",
            "same",
        ),
        (
            "T3",
            "sign cusp",
            "Sun 179.9999 Virgo (not debilitated) vs 180.0 Libra",
            "only 180.0 debilitated",
            "P1 vs per-rules",
            "same",
        ),
        (
            "T4",
            "R4 option",
            "Moon 220 Scorpio debilitated (Lagna Aries); Mars (dl) at 40 Taurus (2nd) aspects Moon by 7th; xl = Venus at 70 Gemini (3rd); Moon-ref: Mars 7th from Moon → R1 via Moon",
            "lagna_or_moon: Mars is 7th from Moon → R1 fires; R4 only if nb_include_r4",
            "FORMED P3 [R1 via Moon]",
            "same",
        ),
        (
            "T5",
            "node",
            'Rahu in "debilitation" sign',
            "nodes excluded",
            "NOT_FORMED P1",
            "same",
        ),
        (
            "T6",
            "retro",
            "debilitated Jupiter retrograde, no rule fires",
            "nb_retro_counts FALSE → no rule",
            "NOT_FORMED P4",
            "same",
        ),
    ]

    y = find(batch_c, "kendra/kona rajayoga")
    opt(
        y,
        "kk_use_placement",
        "FALSE",
        "TRUE (trikona lord in kendra or vice versa)",
        "red-team C-5 Unverified in vedicpupil Sanskrit; Santhanam English 34.11-12 (OCR l.23964-23966) does include it — T4→ default textually-closest Sanskrit (FALSE), T2 option",
    )
    opt(
        y,
        "evil_houses",
        "{6,8,12}",
        "{3,6,8,11,12}",
        "BPHS 34.15 (Santhanam OCR l.24005) — T1 (resolved)",
    )
    opt(
        y,
        "kk_mt_override",
        "FALSE",
        "TRUE (Santhanam note: if the kendra/trikona sign is the lord's moolatrikona the evil lordship is suppressed)",
        "Santhanam note on 34.15 — T2",
    )
    ev(
        y,
        (
            "Evil-lord exclusion",
            "T0",
            "BPHS 34.15 (Santhanam OCR l.24005-24012; red-team C-4)",
        ),
    )
    log(
        y,
        "kk_use_placement TRUE → FALSE (C-5); evil-house scope resolved 6/8/12; MT-override option added",
    )
    y = find(batch_c, "shiva yoga")
    y["status"] = "DEFINED (T2, Unverified — red-team C-7)"
    log(y, "status → Unverified (C-7)")
    for nm in ["harsha yoga", "sarala yoga", "vimala yoga"]:
        y = find(batch_c, nm)
        opt(
            y,
            "viparita_mode",
            '"pd657" (lord in 6/8/12; malefic clause per PD 6.57)',
            '"raman_respectively"; "uk"',
            "red-team C-8 Confirmed — T0",
        )
        log(y, "malefic-on-bhava/UK mode resolved to PD 6.57 default (C-8)")
    y = find(batch_c, "jaimini rajayoga")
    opt(y, "jaimini_ry_mode", '"any"', '"all"', "resolved T1")
    for nm in ["jaimini rajayoga (ak-pk)", "jaimini rajayoga"]:
        y = find(batch_c, nm)
        opt(y, "karaka_scheme", "7", "8", "BPHS 32.1-2 (Santhanam l.22685) — T0")
    # argala family
    for nm in ["ardhargala", "tripadargala", "poornargala", "padargala", "subhargala"]:
        argala(find(batch_c, nm))
    for y in batch_a + batch_b + batch_c:
        resolve_gaps(y)


ARG_PSEUDO = """FUNCTION EVALUATE_{code}(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY lon_p MISSING FOR p IN SEVEN_GRAHAS + NODES THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "{code}.MISSING") END IF
    IF config.yogada_min_order >= 5 AND (NOT PRESENT(d9_lagna) OR NOT PRESENT(d3_lagna)) THEN RETURN RESULT("INPUT_MISSING", FALSE, "D9/D3 lagna", "{code}.MISSING") END IF
{unsourced}    SET aps TO [ (p, AP_ORDER(p)) FOR p IN SEVEN_GRAHAS WHERE AP_ORDER(p) >= config.yogada_min_order ]   # P11; AP_ORDER uses Jaimini rashi drishti (P4.2)
    IF aps IS EMPTY THEN RETURN RESULT("NOT_FORMED", FALSE, "no aspecting planet of required order", "{code}.N0") END IF
    SET best TO NONE
    FOR EACH (ap, order) IN aps DO
        FOR EACH dir IN ["forward"] + (["reverse"] IF SIGN(lon_ap) IS EVEN-NUMBERED SIGN (Taurus, Cancer, ...) ELSE []) DO
            SET hits TO []
            FOR EACH (a, v) IN [(2, 12), (4, 10), (11, 3)] DO          # primary argala / virodha (JUS 1.1.5-6; Rangacharya)
                SET ga TO GRAHAS_IN(COUNT_FROM(ap, a, dir)) EXCLUDING NODES
                SET gv TO GRAHAS_IN(COUNT_FROM(ap, v, dir)) EXCLUDING NODES
                IF ga NOT EMPTY AND (gv EMPTY OR COUNT(gv) < COUNT(ga) OR (config.argala_strength_concession AND WEAKER(gv, ga))) THEN APPEND a TO hits END IF
            END FOR
            SET g3 TO GRAHAS_IN(COUNT_FROM(ap, 3, dir)) EXCLUDING NODES
            IF COUNT(MALEFICS IN g3) > 2 THEN APPEND 3 TO hits END IF           # nirabhasa (Rangacharya rule 2)
            FOR EACH (a, v) IN [(5, 9), (9, 5)] DO                               # secondary, benefic-only (rule 3)
                SET ga TO GRAHAS_IN(COUNT_FROM(ap, a, dir)) EXCLUDING NODES
                IF ga NOT EMPTY AND ALL x IN ga WITH (IS_BENEFIC(x) OR EXALTED(x)) AND GRAHAS_IN(COUNT_FROM(ap, v, dir)) EXCLUDING NODES IS EMPTY THEN APPEND a TO hits END IF
            END FOR
            SET q TO {test}
            IF q THEN SET best TO (ap, order, dir, hits) END IF
        END FOR
    END FOR
    IF best IS NONE THEN RETURN RESULT("NOT_FORMED", FALSE, "no qualifying argala", "{code}.N1") END IF
    IF mode = "WITH" AND JOINED(best.ap, Rahu) THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "Rahu with Yogada destroys (Rangacharya demerit 1)", "{code}.C1") END IF
    IF mode = "WITH" AND JOINED(best.ap, Ketu) THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "Ketu with Yogada: viparitam ketoh (JUS 1.1.9)", "{code}.C2") END IF
    RETURN RESULT("FORMED", TRUE, best, "{code}.F")
END FUNCTION"""


def argala(y):
    nm = y["name"]
    code = nm.upper()
    spec = {
        "subhargala": (
            "hits NOT EMPTY",
            "DEFINED (T2)",
            "any argala sign (2/4/11 primary, 3 nirabhasa, 5/9 secondary) unobstructed from a Yogada — Rangacharya rules 1-3",
        ),
        "padargala": (
            "5 IN hits OR 9 IN hits",
            "DEFINED (T2)",
            'secondary 5th/9th argala: benefics (or exalted malefic) in 5th with 9th empty, or vice versa — Rangacharya rule 3 (the name "padargala" itself is engine-only)',
        ),
        "ardhargala": (
            "COUNT(hits ∩ [2,4,11]) >= 1 AND SIGN(lon_ap) IN DUAL",
            "NO SOURCE (T3 threshold on T2 base)",
            "engine: Yogada in dual sign, 1 argala sign",
        ),
        "tripadargala": (
            "COUNT(hits ∩ [2,4,11]) >= 2 AND SIGN(lon_ap) IN FIXED",
            "NO SOURCE (T3 threshold on T2 base)",
            "engine: Yogada in fixed sign, 2 argala signs",
        ),
        "poornargala": (
            "[2,4,11] ⊆ hits AND SIGN(lon_ap) IN MOVABLE",
            "NO SOURCE (T3 threshold on T2 base)",
            "engine: Yogada in movable sign, 3 argala signs",
        ),
    }[nm]
    test, status, rule = spec
    uns = status.startswith("NO SOURCE")
    y["status"] = status
    y["method"] = (
        "argala family (audit_C §24–28); unblocked by Rangacharya Lesson 3 / Argala Application 1"
    )
    y["prims"] = ["P11 YOGADA/ARGALA", "P4.2 rashi drishti", "P3", "P6 EXALTED"]
    y["inputs"] = [
        ("lagna_lon, all 9 longitudes", "formation", "INPUT_MISSING"),
        ("d9_lagna, d3_lagna", "AP-5/AP-6", "INPUT_MISSING if yogada_min_order ≥ 5"),
    ]
    y["options"] = [
        (
            "yogada_min_order",
            '4 (Moon-sign lord aspecting Moon and Lagna; texts\' "Yogada")',
            "1..6",
            "Rangacharya AP list — T2",
        ),
        (
            "argala_strength_concession",
            "FALSE",
            "TRUE (weaker virodha planets do not obstruct)",
            "Rangacharya rule 1 concession — T2",
        ),
        (
            "judge_reverse_from_even",
            "TRUE",
            "FALSE",
            'Rangacharya "Reckoning principles" 2 — T2',
        ),
        (
            "yogada_occupation_counts",
            "FALSE",
            "TRUE (planet occupying the Lagna counts as aspecting it, as in Rangacharya chart 4)",
            "P4.2 / JUS: occupation is not drishti — T4 resolved to FALSE",
        ),
    ] + (
        [
            (
                "allow_unsourced_rules",
                "FALSE",
                "TRUE (evaluate engine threshold, T3)",
                "threshold has no source",
            )
        ]
        if uns
        else []
    )
    y["evidence"] = [
        (
            "Aspecting-planet orders AP-1..6; Yogada = AP-4/AP-5",
            "T2",
            "Rangacharya, Argala Application 1 §V (yoga_sources/rangacharya_yogada)",
        ),
        (
            "Primary argala 2/4/11, virodha 12/10/3",
            "T0/T2",
            "JUS 1.1.5-6 via Rangacharya",
        ),
        ("3rd with >2 malefics unobstructed", "T2", "Rangacharya §IV.2"),
        ("5th/9th benefic-only, exalted malefic allowed", "T2", "Rangacharya §IV.3"),
        ("Nodes in argala signs do not count", "T2", "Rangacharya N.B.1"),
        (
            "Rahu with AP destroys; Ketu reverses",
            "T2",
            'Rangacharya demerit 1; JUS 1.1.9 "viparītaṁ ketoḥ"',
        ),
        (
            "Family threshold: " + rule,
            "T3" if uns else "T2",
            "engine" if uns else "Rangacharya",
        ),
    ]
    y["pseudo"] = ARG_PSEUDO.format(
        code=code,
        test=test,
        unsourced=(
            '    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "family threshold unsourced", "'
            + code
            + '.P0") END IF\n'
            if uns
            else ""
        ),
    )
    y["paths"] = (
        [
            (
                code + ".P0",
                "allow_unsourced_rules FALSE",
                "both",
                "NOT_EVALUABLE_NO_SOURCE",
            )
        ]
        if uns
        else []
    ) + [
        (code + ".MISSING", "any input missing", "both", "INPUT_MISSING"),
        (code + ".N0", "no planet of order ≥ min", "both", "NOT_FORMED"),
        (code + ".N1", "no direction/AP satisfies the threshold", "both", "NOT_FORMED"),
        (code + ".C1", "formed; Rahu joined to AP", "WITH", "FORMED_CANCELLED"),
        (code + ".C2", "formed; Ketu joined to AP", "WITH", "FORMED_CANCELLED"),
        (code + ".F", "formed (WITHOUT: always when threshold met)", "both", "FORMED"),
    ]
    y["tests"] = [
        (
            "T1",
            "construct",
            "Lagna Aries 10.0; Moon Capricorn 280.0 (lord Saturn); Saturn Scorpio 215.0; Jupiter Sagittarius 250.0; Venus Pisces 340.0; Libra, Cancer, Taurus, Virgo empty; Rahu Gemini 70.0, Ketu Sagittarius 250.0 (node — excluded from argala counts)",
            "Saturn (fixed sign) aspects Capricorn and Aries (movable, non-adjacent) → AP-4 Yogada. Forward: 2nd = Sagittarius holds Jupiter (Ketu excluded), 12th Libra empty → hit 2; 5th Pisces holds benefic Venus, 9th Cancer empty → hit 5",
            "subhargala FORMED; padargala FORMED; ardha/tripad/poorna: P0 (allow FALSE)",
            "same (Saturn not joined to Rahu/Ketu)",
        ),
        (
            "T2",
            "virodha block",
            "AP Mars in Aries; Jupiter in Taurus (2nd), Venus+Mercury in Pisces (12th)",
            "2nd: ga=1, gv=2 → blocked; no other hits",
            "NOT_FORMED (N1)",
            "NOT_FORMED",
        ),
        (
            "T3",
            "Rahu poison",
            "as T1 plus Rahu in Scorpio with Saturn",
            "formed in WITHOUT; WITH → C1",
            "FORMED",
            "FORMED_CANCELLED",
        ),
        (
            "T4",
            "nodes only",
            "AP Venus; only Rahu in 2nd from Venus",
            "nodes excluded → no hit",
            "NOT_FORMED",
            "NOT_FORMED",
        ),
        (
            "T5",
            "0° boundary",
            "AP at 30.0 (Taurus 0°, even sign) → reverse count also judged",
            "SIGN(30.0)=1 even → both directions tried",
            "per chart",
            "per chart",
        ),
        ("T-MISS", "missing", "Ketu missing", "P8", "INPUT_MISSING", "INPUT_MISSING"),
    ]
    y["gaps"] = [
        "Tier T2 throughout (modern author interpreting JUS 1.1.5-9 and 1.3.22-23); no Arsha verse names the argala yoga family.",
        "Rangacharya chart 4 treats a planet occupying the Lagna as aspecting it; P4.2 says occupation is not aspect — option yogada_occupation_counts (default FALSE, T4 → textually closest JUS: FALSE).",
    ] + (
        [
            "Family threshold (dual/fixed/movable, count) is engine-only — NO SOURCE; evaluated only with allow_unsourced_rules."
        ]
        if uns
        else []
    )
    log(y, f"BLOCKED → {status}: Yogada (P11) defined from Rangacharya; rule written")
