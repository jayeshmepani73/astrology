from render import write

B = "C"
Y = []
LAG = ("lagna_lon", "house refs, lordship", "INPUT_MISSING")
G7 = ("lon of all SEVEN_GRAHAS", "lordship / placement", "INPUT_MISSING")
NQ = 'Qualifier sweep (audit_C "Qualifiers asked for"): no verse fetched for these yogas (BPHS 34/36/39/40, PD 6.57 & 7.26-30, JP 7.13 & 7.156, JUS 1.3.24/31-36, Raman) states retrograde, combustion, orb, nakshatra/pada, avastha or shadbala thresholds; none modelled. Only qualifiers found: PD 7.28 (strength+), BPHS 34.15 (dual evil lordship), UK 4.22 (no link with other lords).'


def add(**k):
    k.setdefault("batch", B)
    Y.append(k)


def miss(c, w="lagna_lon"):
    return (
        "T-MISS",
        "missing input",
        f"{w} missing",
        f"P8 → {c}.P0",
        "INPUT_MISSING",
        "INPUT_MISSING",
    )


def unv(
    name,
    code,
    rule,
    cite_note,
    core,
    tests,
    method,
    inputs=(LAG, G7),
    status=None,
    extra_gaps=(),
):
    add(
        name=name,
        status=status
        or "NO SOURCE in input set (Unverifiable); DB/engine rule recorded at T3; default NOT_EVALUABLE",
        method=method,
        prims=["H", "LORD_OF_HOUSE", "KENDRA", "TRIKONA", "JOINED"],
        inputs=list(inputs),
        options=[
            (
                "allow_unsourced_rules",
                "FALSE → NOT_EVALUABLE_NO_SOURCE",
                "TRUE → evaluate engine/DB rule (T3)",
                "owner",
            )
        ],
        evidence=[
            ("Engine/DB rule: " + rule, "T3 (no source)", cite_note),
            (
                "Classical source",
                "no source",
                "searched BPHS, Raman 1947 OCR, PD, JP, web — not found (audit_C)",
            ),
        ],
        pseudo=f'''FUNCTION EVALUATE_{code}(chart, config, mode)
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "{rule}", "{code}.P0n") END IF
{core}
END FUNCTION
# No cancellation attested: WITH = WITHOUT.''',
        paths=[
            (f"{code}.P0n", "default", "both", "NOT_EVALUABLE_NO_SOURCE"),
            (f"{code}.P0", "inputs missing", "both", "INPUT_MISSING"),
            (f"{code}.P1", "rule true", "both", "FORMED (T3)"),
            (f"{code}.P2", "rule false", "both", "NOT_FORMED"),
        ],
        tests=[("T1", "default", "any chart", "P0n", "NOT_EVALUABLE_NO_SOURCE", "same")]
        + tests
        + [
            (
                "T-MISS",
                "missing input",
                "allow TRUE; lagna missing",
                "P0",
                "INPUT_MISSING",
                "INPUT_MISSING",
            )
        ],
        gaps=["Owner must supply a verse or drop the yoga."] + list(extra_gaps),
    )


# Viparita
for nm, code, n in [
    ("harsha yoga", "HARSHA", 6),
    ("sarala yoga", "SARALA", 8),
    ("vimala yoga", "VIMALA", 12),
]:
    add(
        name=nm,
        status="DEFINED (T0/T2); was a stub that never fired",
        method="_check_viparita_named (C01, C15, C19)",
        prims=[
            "LORD_OF_HOUSE",
            "H",
            "DUSTHANA",
            "IS_MALEFIC",
            "JOINED",
            "GRAHA_ASPECTS",
        ],
        inputs=[LAG, G7],
        options=[
            (
                "viparita_require_malefic_on_bhava",
                "FALSE",
                "TRUE: the "
                + str(n)
                + "th bhava also joined/aspected by a malefic (PD 6.57 as read by some translators)",
                "audit_C §1 ALT-1, C15 — T4",
            ),
            (
                "viparita_mode",
                '"pd": L' + str(n) + " in 6/8/12",
                '"uk": UK 4.22 — L8 in 6/12, L6 in 8/12, L12 in 6/8, linked by exchange/conjunction/aspect with no link to any other lord; own house excluded',
                "audit_C §1 ALT-2, C19 — T2 (secondary quote)",
            ),
        ],
        evidence=[
            (
                f"Lord of {n} in 6/8/12",
                "T0/T2",
                "PD 6.57; Raman 1947 #109-111 (audit_C §1)",
            ),
            (
                "ALT bhava joined/aspected by malefic",
                "T4",
                "PD 6.57 translator reading (audit_C)",
            ),
            (
                "ALT UK 4.22 linked dusthana lords, no other link, own house excluded",
                "T2",
                "Uttara Kalamrita 4.22 secondary quote (audit_C)",
            ),
            ("BPHS under these names", "no source", "audit_C §1"),
        ],
        pseudo=f'''FUNCTION EVALUATE_{code}(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "{code}.P0") END IF
    SET L TO LORD_OF_HOUSE({n})
    IF config.viparita_mode = "uk" THEN
        SET allowed TO DUSTHANA MINUS [{n}]                      # L8 → 6/12, L6 → 8/12, L12 → 6/8
        IF H(L) NOT IN allowed THEN RETURN RESULT("NOT_FORMED", FALSE, H(L), "{code}.U1") END IF
        SET partners TO ALL dusthana lords D <> L WITH (EXCHANGE(L, D) OR JOINED(L, D) OR GRAHA_ASPECTS(L, D) OR GRAHA_ASPECTS(D, L))
        IF COUNT(partners) = 0 THEN RETURN RESULT("NOT_FORMED", FALSE, "no dusthana-lord link", "{code}.U2") END IF
        IF EXISTS other lord X NOT a dusthana lord WITH (JOINED(L, X) OR GRAHA_ASPECTS(X, L) OR EXCHANGE(L, X)) THEN RETURN RESULT("NOT_FORMED", FALSE, "linked to other lord", "{code}.U3") END IF
        RETURN RESULT("FORMED", TRUE, partners, "{code}.U4")
    END IF
    IF H(L) NOT IN {{6, 8, 12}} THEN RETURN RESULT("NOT_FORMED", FALSE, H(L), "{code}.P1") END IF
    IF config.viparita_require_malefic_on_bhava THEN
        IF NOT EXISTS q WITH IS_MALEFIC(q) AND (H(q) = {n} OR GRAHA_ASPECTS_HOUSE(q, {n})) THEN RETURN RESULT("NOT_FORMED", FALSE, "bhava not afflicted", "{code}.P2") END IF
    END IF
    RETURN RESULT("FORMED", TRUE, H(L), "{code}.P3")
END FUNCTION
# Note: in "pd" mode L{n} in its own house {n} qualifies (it is a dusthana). UK excludes own house. No cancellation verse: WITH = WITHOUT.''',
        paths=[
            (f"{code}.P0", "missing", "both", "INPUT_MISSING"),
            (f"{code}.P1", f"pd: L{n} not in 6/8/12", "both", "NOT_FORMED"),
            (f"{code}.P2", "malefic option fails", "both", "NOT_FORMED"),
            (f"{code}.P3", "pd pass", "both", "FORMED"),
            (f"{code}.U1", "uk: wrong house", "both", "NOT_FORMED"),
            (f"{code}.U2", "uk: no partner link", "both", "NOT_FORMED"),
            (f"{code}.U3", "uk: other-lord link", "both", "NOT_FORMED"),
            (f"{code}.U4", "uk pass", "both", "FORMED"),
        ],
        tests=[
            (
                "T1",
                "construct",
                f"Lagna Aries; L{n} = "
                + {6: "Mercury (Virgo)", 8: "Mars (Scorpio)", 12: "Jupiter (Pisces)"}[n]
                + " placed in house 8 (Scorpio)"
                if n != 8
                else "Lagna Aries; L8 Mars placed in Virgo (6th)",
                "H(L) in dusthana",
                "FORMED P3",
                "same",
            ),
            (
                "T2",
                "own house",
                "L in its own house " + str(n),
                "pd: FORMED; uk: U1 (own excluded)",
                "FORMED P3 (pd)",
                "same",
            ),
            (
                "T3",
                "0°/360",
                "Lagna 359.9999 Pisces vs 0.0 Aries",
                "lordships rotate entirely",
                "recompute",
                "same",
            ),
            (
                "T4",
                "retro/combust",
                "L retrograde and combust",
                "no node",
                "unchanged",
                "same",
            ),
            miss(code),
        ],
        gaps=[
            "Malefic-on-bhava reading (T4) and UK mode — owner.",
            "Lagna-lord-is-also-dusthana-lord (e.g. Mars for Aries owns 8) not addressed by any text in input set — no source.",
            NQ,
        ],
    )

# Neechabhanga
add(
    name="neechabhanga",
    status="DEFINED (T0, PD/JP); BPHS no source",
    method="_check_neechabhanga (C02, C16)",
    prims=[
        "DEBILITATED",
        "LORD",
        "H",
        "HOUSE_FROM",
        "KENDRA",
        "DUSTHANA",
        "GRAHA_ASPECTS",
        "SEVEN_GRAHAS",
    ],
    inputs=[
        LAG,
        G7,
        ("dignity table", "debilitation/exaltation signs", "INPUT_MISSING"),
    ],
    options=[
        (
            "nb_include_exalted_here_variant",
            "FALSE",
            'TRUE: the planet exalted in p\'s sign is in kendra ("according to some", translator note — old engine rule 2)',
            "audit_C §2 OPT a, C16 — T2",
        ),
        (
            "nb_include_self_in_kendra",
            "FALSE",
            "TRUE: p itself in kendra from Lagna/Moon (translator note)",
            "audit_C §2 OPT b, C16 — T2",
        ),
        ("nb_kendra_reference", '"lagna_or_moon"', '"lagna","moon"', "PD 7.26 — T0"),
    ],
    note="This yoga IS a cancellation (bhanga) of debilitation. Mode semantics: WITHOUT_CANCELLATIONS reports the debilitated planets and returns NOT_FORMED (no bhanga is evaluated, because the bhanga rules are what form the yoga); WITH_CANCELLATIONS evaluates the bhanga rules. This follows the owner rule literally; owner may prefer to treat the bhanga as formation (then both modes = WITH) — gap NB-1.",
    evidence=[
        (
            "Applies to grahas Sun..Saturn with dignity Debilitated; nodes excluded",
            "T0 (absence)",
            "audit_C §2: no classical node neechabhanga",
        ),
        (
            "R1 lord of debilitation sign in kendra from Lagna or Moon",
            "T0",
            "PD 7.26, 7.29, 7.30; JP 7.13",
        ),
        (
            "R2 lord of p's exaltation sign in kendra from Lagna or Moon",
            "T0",
            "PD 7.26, 7.29, 7.30; JP 7.13",
        ),
        (
            'R3 debilitation-sign lord and exaltation-sign lord in mutual kendra ("chakravarti")',
            "T0",
            "PD 7.27",
        ),
        ("R4 p aspected by its sign lord", "T0", "PD 7.28"),
        ("strength+: p not in 6/8/12", "T0", "PD 7.28 second half"),
        ("OPT a planet exalted in p's sign in kendra", "T2", "translator note"),
        ("OPT b p itself in kendra", "T2", "translator note"),
        ("BPHS", "no source", "audit_C §2"),
    ],
    pseudo="""FUNCTION EVALUATE_NEECHABHANGA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "NB.P0") END IF
    SET deb TO ALL p IN SEVEN_GRAHAS WITH DEBILITATED(p)
    IF COUNT(deb) = 0 THEN RETURN RESULT("NOT_FORMED", FALSE, "no debilitated graha", "NB.P1") END IF
    IF mode = "WITHOUT_CANCELLATIONS" THEN RETURN RESULT("NOT_FORMED", FALSE, (deb, "bhanga not evaluated"), "NB.P2") END IF
    SET out TO EMPTY
    FOR EACH p IN deb
        SET dl TO LORD(SIGN(lon_p))                       # lord of debilitation sign
        SET xl TO LORD(EXALTATION_SIGN(p))                # lord of exaltation sign
        SET fired TO EMPTY
        IF IN_KENDRA_REF(dl, config.nb_kendra_reference) THEN APPEND "R1" TO fired END IF
        IF IN_KENDRA_REF(xl, config.nb_kendra_reference) THEN APPEND "R2" TO fired END IF
        IF HOUSE_FROM(SIGN(lon_dl), SIGN(lon_xl)) IN KENDRA THEN APPEND "R3" TO fired END IF
        IF dl <> p AND GRAHA_ASPECTS(dl, p) THEN APPEND "R4" TO fired END IF
        IF config.nb_include_exalted_here_variant AND IN_KENDRA_REF(PLANET_EXALTED_IN(SIGN(lon_p)), config.nb_kendra_reference) THEN APPEND "OPT_A" TO fired END IF
        IF config.nb_include_self_in_kendra AND IN_KENDRA_REF(p, config.nb_kendra_reference) THEN APPEND "OPT_B" TO fired END IF
        SET strength_plus TO "R4" IN fired AND H(p) NOT IN DUSTHANA
        APPEND (p, fired, strength_plus) TO out
    END FOR
    IF EXISTS entry IN out WITH COUNT(entry.fired) > 0 THEN RETURN RESULT("FORMED", TRUE, out, "NB.P3") END IF
    RETURN RESULT("NOT_FORMED", FALSE, out, "NB.P4")
END FUNCTION
# IN_KENDRA_REF(x, "lagna_or_moon") = H(x) IN KENDRA OR HOUSE_FROM(SIGN(lon_moon), SIGN(lon_x)) IN KENDRA.
# PLANET_EXALTED_IN(sign) may be none (e.g. Leo, Scorpio as used by the engine table) → OPT_A cannot fire.
# Finding (audit_C): R1 OR R2 OR R3 covers every sign whenever both lords are present — literal PD 7.27 makes bhanga near-universal. Reported, not altered.""",
    paths=[
        ("NB.P0", "missing", "both", "INPUT_MISSING"),
        ("NB.P1", "no debilitated graha", "both", "NOT_FORMED"),
        (
            "NB.P2",
            "debilitated graha(s), bhanga not evaluated",
            "WITHOUT",
            "NOT_FORMED",
        ),
        (
            "NB.P3",
            "≥1 rule fires for some graha",
            "WITH",
            "FORMED (per-graha rule list, strength+ flag)",
        ),
        ("NB.P4", "none fires", "WITH", "NOT_FORMED"),
    ],
    tests=[
        (
            "T1",
            "construct R1",
            "Lagna Aries; Sun 190 Libra (debilitated); Venus 280 Capricorn (10th, kendra)",
            "R1 dl=Venus in kendra",
            "NOT_FORMED P2",
            "FORMED P3 [Sun: R1,…]",
        ),
        (
            "T2",
            "0° debilitation boundary",
            "Saturn 0.0 Aries (debilitated); Mars (dl) and Venus? xl = Venus (Libra) ",
            "SIGN(0.0)=0 → debilitated; R1 if Mars in kendra",
            "NOT_FORMED P2",
            "depends: compute R1–R4",
        ),
        (
            "T3",
            "sign cusp",
            "Sun 179.9999 Virgo (not debilitated) vs 180.0 Libra",
            "only 180.0 debilitated",
            "P1 vs P2",
            "P1 vs P3/P4",
        ),
        (
            "T4",
            "chain",
            "Moon 220 Scorpio debilitated; Mars (dl) aspects Moon by 7th from Taurus; Mars in 2nd (not kendra)",
            "R4 fires; strength_plus if Moon not in 6/8/12",
            "NOT_FORMED P2",
            "FORMED P3",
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
            "debilitated Jupiter retrograde",
            "no retro node (some traditions treat retro-debilitated as exalted — not in inputs, no source)",
            "unchanged",
            "unchanged",
        ),
        miss("NB"),
    ],
    gaps=[
        "NB-1: mode semantics for a yoga that is itself a cancellation.",
        "Near-universal bhanga under literal PD 7.27 (audit_C).",
        "Retrograde-debilitated = strong — no source in inputs.",
        NQ,
    ],
)

# Kendra/Kona
add(
    name="kendra/kona rajayoga",
    status="DEFINED (T0)",
    method="_check_kendra_kona_rajayoga (live line 4749; C03, C17)",
    prims=[
        "LORD_OF_HOUSE",
        "KENDRA",
        "TRIKONA",
        "DUSTHANA",
        "JOINED",
        "MUTUAL_ASPECT",
        "H",
    ],
    inputs=[LAG, G7],
    options=[
        (
            "evil_houses",
            "{6,8,12}",
            "{3,6,8,11,12}",
            "BPHS 34.15 scope unverifiable (audit_C §3, C17) — T4",
        ),
        (
            "kk_use_placement",
            "TRUE (tl in kendra or kl in trikona counts)",
            "FALSE",
            "BPHS 34.11-12 (audit_C) — T0; C17",
        ),
        ("kk_lagna_lord_exempt", "TRUE", "FALSE", 'audit_C §3 "L1 exempt" — T1'),
    ],
    evidence=[
        (
            "Yogakaraka: one planet owns a kendra and a trikona (not only L1), not owning 6/8/12",
            "T0",
            "BPHS 34.13; 34.15 (audit_C §3)",
        ),
        (
            "kl and tl joined / full mutual aspect / exchange / placement",
            "T0",
            "BPHS 34.11-12",
        ),
        (
            "exclusion: either owns an evil house (L1 exempt)",
            "T0 rule / T4 scope",
            "BPHS 34.15",
        ),
        (
            "extra readings 39.33-34, 39.37",
            "T0 (recorded, not separate gates)",
            "audit_C §3",
        ),
        ("graha drishti incl. special", "T3", "P4.1"),
    ],
    pseudo="""FUNCTION EVALUATE_KENDRA_KONA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KK.P0") END IF
    SET KL TO SET OF LORD_OF_HOUSE(h) FOR h IN {1, 4, 7, 10}
    SET TL TO SET OF LORD_OF_HOUSE(h) FOR h IN {1, 5, 9}
    SET evil(x) TO EXISTS h IN config.evil_houses WITH LORD_OF_HOUSE(h) = x AND NOT (config.kk_lagna_lord_exempt AND x = LORD_OF_HOUSE(1))
    SET hits TO EMPTY
    # Priority 1: yogakaraka
    FOR EACH x IN KL INTERSECT TL
        IF x owns a kendra other than 1 OR a trikona other than 1 (i.e. not solely via house 1) AND NOT evil(x) THEN APPEND ("YOGAKARAKA", x) TO hits END IF
    END FOR
    # Priority 2: pairs
    FOR EACH kl IN KL, tl IN TL WITH kl <> tl
        IF evil(kl) OR evil(tl) THEN CONTINUE END IF                    # exclusion (formation, both modes)
        IF JOINED(kl, tl) THEN APPEND ("JOINED", kl, tl) TO hits
        ELSE IF MUTUAL_ASPECT(kl, tl) THEN APPEND ("ASPECT", kl, tl) TO hits
        ELSE IF EXCHANGE(kl, tl) THEN APPEND ("EXCHANGE", kl, tl) TO hits
        ELSE IF config.kk_use_placement AND (H(tl) IN KENDRA OR H(kl) IN TRIKONA) THEN APPEND ("PLACEMENT", kl, tl) TO hits
        END IF
    END FOR
    IF COUNT(hits) > 0 THEN RETURN RESULT("FORMED", TRUE, hits, "KK.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "KK.P2")
END FUNCTION
# BPHS 34.15 exclusion is part of the definition → both modes. No cancellation clause: WITH = WITHOUT.""",
    paths=[
        ("KK.P0", "missing", "both", "INPUT_MISSING"),
        ("KK.P1", "yogakaraka or any qualifying pair", "both", "FORMED (list)"),
        ("KK.P2", "none", "both", "NOT_FORMED"),
    ],
    tests=[
        (
            "T1",
            "yogakaraka",
            "Lagna Taurus → Saturn owns 9 and 10",
            "Saturn not evil (owns 9,10) → YOGAKARAKA",
            "FORMED",
            "same",
        ),
        (
            "T2",
            "34.15 exclusion",
            "Lagna Aries: Jupiter owns 9 and 12; Saturn owns 10, 11",
            "pair (Saturn, Jupiter): Jupiter evil(12) → skip; with evil_houses alt also Saturn(11)",
            "depends on other pairs",
            "same",
        ),
        (
            "T3",
            "placement",
            "Lagna Aries; Sun (L5) in Cancer (4th)",
            "tl in kendra → PLACEMENT",
            "FORMED",
            "same",
        ),
        (
            "T4",
            "0°/360",
            "Lagna 0.0 vs 359.9999",
            "all lordships rotate",
            "recompute",
            "same",
        ),
        miss("KK"),
    ],
    gaps=[
        "34.15 evil-house scope (3/11?) — owner.",
        "L1 counts as both kendra and trikona lord; whether L1 alone pairs with itself — excluded (kl≠tl).",
        NQ,
    ],
)

add(
    name="dharma-karmadhipati",
    status="DEFINED (T0)",
    method="_check_dharma_karmadhipati (C04)",
    prims=["LORD_OF_HOUSE", "JOINED", "MUTUAL_ASPECT"],
    inputs=[LAG, G7],
    options=[],
    evidence=[
        (
            "L9 = L10, or conjunct, or full mutual aspect, or exchange",
            "T0/T2",
            "BPHS 34.11, 39.37; Raman (audit_C §4)",
        ),
        ('"mutual kendra/trikona" removed', "—", "no classical support (audit_C §4)"),
    ],
    pseudo="""FUNCTION EVALUATE_DHARMA_KARMADHIPATI(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "DK.P0") END IF
    SET a TO LORD_OF_HOUSE(9)
    SET b TO LORD_OF_HOUSE(10)
    IF a = b THEN RETURN RESULT("FORMED", TRUE, "same planet", "DK.P1") END IF
    IF JOINED(a, b) THEN RETURN RESULT("FORMED", TRUE, "conjunct", "DK.P2") END IF
    IF MUTUAL_ASPECT(a, b) THEN RETURN RESULT("FORMED", TRUE, "mutual aspect", "DK.P3") END IF
    IF EXCHANGE(a, b) THEN RETURN RESULT("FORMED", TRUE, "exchange", "DK.P4") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "DK.P5")
END FUNCTION""",
    paths=[
        ("DK.P0", "missing", "both", "INPUT_MISSING"),
        ("DK.P1", "L9 = L10", "both", "FORMED"),
        ("DK.P2", "joined", "both", "FORMED"),
        ("DK.P3", "mutual aspect", "both", "FORMED"),
        ("DK.P4", "exchange", "both", "FORMED"),
        ("DK.P5", "else", "both", "NOT_FORMED"),
    ],
    tests=[
        ("T1", "same planet", "Lagna Taurus (Saturn L9+L10)", "P1", "FORMED", "same"),
        (
            "T2",
            "mutual special aspect",
            "Lagna Aries: L9 Jupiter, L10 Saturn; Jupiter Aries, Saturn Libra",
            "7th both ways",
            "FORMED P3",
            "same",
        ),
        (
            "T3",
            "one-way",
            "Jupiter Aries, Saturn Leo (Jupiter 5th aspect Leo; Saturn from Leo 3rd=Libra,7th=Aquarius,10th=Taurus)",
            "not mutual",
            "NOT_FORMED (unless joined/exchange)",
            "same",
        ),
        ("T4", "0° present", "Jupiter 0.0", "PRESENT", "evaluated", "same"),
        miss("DK"),
    ],
    gaps=[NQ],
)

# Trimurti
for nm, code, L, hs, c in [
    ("brahma (trimurti)", "BRAHMA_T", "1", [4, 10, 11], "BPHS 36.35-36"),
    ("hari (trimurti)", "HARI_T", "2", [2, 12, 8], "BPHS 36.35-36"),
]:
    add(
        name=nm,
        status="DEFINED (T0)",
        method="trimurti (audit_C §5–6 Correct)",
        prims=["LORD_OF_HOUSE", "HOUSE_FROM", "IS_BENEFIC"],
        inputs=[LAG, G7],
        options=[
            ("trimurti_require_each_house", "TRUE", "FALSE", "plural reading T1"),
            ("benefic_scheme", '"bphs_3_11"', '"static" (engine; G3 audit_C)', "P3"),
        ],
        evidence=[
            (f"Benefics in {hs} from L{L}", "T0", c + " (audit_C §5–6)"),
            ("No strength/combust qualifier", "T0 (absence)", "audit_C"),
        ],
        pseudo=f'''FUNCTION EVALUATE_{code}(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "{code}.P0") END IF
    SET ref TO SIGN(lon_of(LORD_OF_HOUSE({L})))
    SET filled TO SET OF h IN {{{",".join(map(str, hs))}}} WITH EXISTS b WITH IS_BENEFIC(b) AND HOUSE_FROM(ref, SIGN(lon_b)) = h
    IF (config.trimurti_require_each_house AND COUNT(filled) = 3) OR (NOT config.trimurti_require_each_house AND COUNT(filled) >= 1) THEN RETURN RESULT("FORMED", TRUE, filled, "{code}.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, filled, "{code}.P2")
END FUNCTION''',
        paths=[
            (f"{code}.P0", "missing", "both", "INPUT_MISSING"),
            (f"{code}.P1", "houses filled per option", "both", "FORMED"),
            (f"{code}.P2", "else", "both", "NOT_FORMED"),
        ],
        tests=[
            (
                "T1",
                "construct",
                f"place benefics (Jupiter, Venus, waxing Moon) in {hs} counted from L{L}'s sign",
                "filled = all",
                "FORMED",
                "same",
            ),
            (
                "T2",
                "Mercury malefic",
                "Mercury the only benefic in one house but joined Mars",
                "house unfilled",
                "NOT_FORMED",
                "same",
            ),
            (
                "T3",
                "0°/360",
                "a benefic at 0.0 Aries with ref Pisces",
                "HOUSE_FROM(11,0)=2",
                "counted in house 2",
                "same",
            ),
            miss(code),
        ],
        gaps=['"Hara (trimurti)" is in batch A as `hara yoga`.', NQ],
    )
unv(
    "trimurti yoga",
    "TRIMURTI",
    "benefics in 2, 9 and 11",
    'audit_C §10: in BPHS 36 "Trimurti" is only the umbrella name for Hari/Hara/Brahma',
    """    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "TRIMURTI.P0") END IF
    IF ALL h IN {2, 9, 11} HAVE EXISTS b WITH IS_BENEFIC(b) AND H(b) = h THEN RETURN RESULT("FORMED", TRUE, "", "TRIMURTI.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "TRIMURTI.P2")""",
    [
        (
            "T2",
            "allow",
            "Lagna Aries; Venus Taurus, Jupiter Sag, Moon (waxing) Aquarius",
            "all",
            "FORMED",
            "same",
        )
    ],
    "_check_trimurti",
)

add(
    name="brahma yoga (specific)",
    status="DEFINED (T2 — Raman 1947 #65); BPHS no source",
    method="_check_brahma_specific (C08)",
    prims=["LORD_OF_HOUSE", "HOUSE_FROM", "KENDRA"],
    inputs=[LAG, G7],
    options=[("brahma_mercury_ref", '"l1_or_l10"', '"l1","l10"', "Raman #65 — T2")],
    evidence=[
        (
            "Jupiter in kendra from L9 AND Venus in kendra from L11 AND Mercury in kendra from L1 or L10",
            "T2",
            "Raman 1947 #65 (audit_C §7)",
        ),
        ("BPHS", "no source", "audit_C §7"),
    ],
    pseudo="""FUNCTION EVALUATE_BRAHMA_SPECIFIC(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "BRAHMA_S.P0") END IF
    SET k(x, y) TO HOUSE_FROM(SIGN(lon_of(y)), SIGN(lon_x)) IN KENDRA
    IF NOT k(Jupiter, LORD_OF_HOUSE(9)) THEN RETURN RESULT("NOT_FORMED", FALSE, "Jupiter", "BRAHMA_S.P1") END IF
    IF NOT k(Venus, LORD_OF_HOUSE(11)) THEN RETURN RESULT("NOT_FORMED", FALSE, "Venus", "BRAHMA_S.P2") END IF
    IF NOT (k(Mercury, LORD_OF_HOUSE(1)) OR k(Mercury, LORD_OF_HOUSE(10))) THEN RETURN RESULT("NOT_FORMED", FALSE, "Mercury", "BRAHMA_S.P3") END IF
    RETURN RESULT("FORMED", TRUE, "", "BRAHMA_S.P4")
END FUNCTION
# When Jupiter is itself L9, it is in house 1 from itself → kendra → condition TRUE (T1, literal).""",
    paths=[
        ("BRAHMA_S.P0", "missing", "both", "INPUT_MISSING"),
        ("BRAHMA_S.P1", "Jupiter fails", "both", "NOT_FORMED"),
        ("BRAHMA_S.P2", "Venus fails", "both", "NOT_FORMED"),
        ("BRAHMA_S.P3", "Mercury fails", "both", "NOT_FORMED"),
        ("BRAHMA_S.P4", "all", "both", "FORMED"),
    ],
    tests=[
        (
            "T1",
            "self-reference",
            "Lagna Aries: L9 Jupiter → Jupiter kendra from itself",
            "TRUE",
            "continues",
            "same",
        ),
        (
            "T2",
            "0°/360",
            "Venus 0.0 Aries, L11 Saturn 270 Capricorn",
            "HOUSE_FROM(9,0)=4 kendra",
            "Venus OK",
            "same",
        ),
        miss("BRAHMA_S"),
    ],
    gaps=["Self-reference when the planet is the lord (T1).", NQ],
)
unv(
    "hari yoga (specific)",
    "HARI_S",
    "engine _check_hari_specific rule",
    "audit_C §8–9: likely invented",
    '    RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "engine rule not specified in inputs", "HARI_S.P0n")',
    [],
    "_check_hari_specific",
    extra_gaps=[
        "Rule text not reproduced in audit; cannot be evaluated even with allow TRUE."
    ],
)
unv(
    "hara yoga (specific)",
    "HARA_S",
    "engine _check_hara_specific rule",
    "audit_C §8–9: likely invented; also dispatched for guru gangadhara (wrong-dispatch risk)",
    '    RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "engine rule not specified in inputs", "HARA_S.P0n")',
    [],
    "_check_hara_specific",
    extra_gaps=["Distinct from BPHS Hara (batch A)."],
)

add(
    name="shiva yoga",
    status="DEFINED (T2 — Raman later ed. #50 via secondary quote)",
    method="_check_siva (C06)",
    prims=["LORD_OF_HOUSE", "H"],
    inputs=[LAG, G7],
    options=[],
    evidence=[
        (
            "H(L5)=9 AND H(L9)=10 AND H(L10)=5",
            "T2",
            "Raman 300 later edition #50 (secondary astrojyoti quote) (audit_C §11)",
        ),
        ("old L5–L10 conjunction/aspect", "no source", "audit_C"),
    ],
    pseudo="""FUNCTION EVALUATE_SHIVA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SHIVA.P0") END IF
    IF H(LORD_OF_HOUSE(5)) = 9 AND H(LORD_OF_HOUSE(9)) = 10 AND H(LORD_OF_HOUSE(10)) = 5 THEN RETURN RESULT("FORMED", TRUE, "", "SHIVA.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "SHIVA.P2")
END FUNCTION""",
    paths=[
        ("SHIVA.P0", "missing", "both", "INPUT_MISSING"),
        ("SHIVA.P1", "all three", "both", "FORMED"),
        ("SHIVA.P2", "else", "both", "NOT_FORMED"),
    ],
    tests=[
        (
            "T1",
            "construct",
            "Lagna Aries: Sun (L5) in Sagittarius, Jupiter (L9) in Capricorn, Saturn (L10) in Leo",
            "all hold",
            "FORMED",
            "same",
        ),
        (
            "T2",
            "shared lord",
            "Lagna where one planet owns two of 5/9/10 (e.g. Taurus: Saturn L9,L10)",
            "Saturn cannot be in 10 and 5 at once → impossible",
            "NOT_FORMED",
            "same",
        ),
        miss("SHIVA"),
    ],
    gaps=["Only secondary quote of a later Raman edition.", NQ],
)
add(
    name="indra yoga",
    status="DEFINED (T2 — Raman 1947 #66, OCR verified)",
    method="_check_indra (C07)",
    prims=["LORD_OF_HOUSE", "H"],
    inputs=[LAG, G7],
    options=[],
    evidence=[
        ("L5 in 11 AND L11 in 5 AND Moon in 5", "T2", "Raman 1947 #66 (audit_C §12)"),
        ("old Mars/Jupiter rule", "no source", "audit_C"),
    ],
    pseudo="""FUNCTION EVALUATE_INDRA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "INDRA.P0") END IF
    IF H(LORD_OF_HOUSE(5)) = 11 AND H(LORD_OF_HOUSE(11)) = 5 AND H(Moon) = 5 THEN RETURN RESULT("FORMED", TRUE, "", "INDRA.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "INDRA.P2")
END FUNCTION""",
    paths=[
        ("INDRA.P0", "missing", "both", "INPUT_MISSING"),
        ("INDRA.P1", "all", "both", "FORMED"),
        ("INDRA.P2", "else", "both", "NOT_FORMED"),
    ],
    tests=[
        (
            "T1",
            "construct",
            "Lagna Aries: Sun in Aquarius, Saturn (L11) in Leo, Moon in Leo",
            "all",
            "FORMED",
            "same",
        ),
        (
            "T2",
            "Moon cusp",
            "Moon at 149.9999 (Leo) vs 150.0 (Virgo)",
            "150.0 fails",
            "FORMED vs NOT_FORMED",
            "same",
        ),
        miss("INDRA"),
    ],
    gaps=[NQ],
)
add(
    name="gauri yoga",
    status="DEFINED (T2 — Raman 1947 #28, verified)",
    method="_check_gauri (C05)",
    prims=[
        "LORD_OF_HOUSE",
        "NAVAMSA_SIGN",
        "LORD",
        "H",
        "EXALTED",
        "JOINED",
        "OWN",
        "KENDRA",
        "TRIKONA",
    ],
    inputs=[LAG, G7],
    options=[
        (
            "gauri_school",
            '"raman"',
            '"raman_alternate": L9 and Moon both in own/exaltation signs that are kendra or trikona ("another school")',
            "Raman 1947 #28 — T2",
        )
    ],
    evidence=[
        (
            "NL = lord of navamsa sign of L10; NL in 10th AND NL exalted AND L1 joined NL",
            "T2",
            "Raman 1947 #28 (audit_C §13)",
        ),
        ("ALT another school", "T2", "Raman #28"),
        ("navamsa = FLOOR(lon×9/30) MOD 12", "T0 formula", "audit_C §13"),
    ],
    pseudo="""FUNCTION EVALUATE_GAURI(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GAURI.P0") END IF
    IF config.gauri_school = "raman_alternate" THEN
        SET ok(x) TO (OWN(x) OR EXALTED(x)) AND (H(x) IN KENDRA OR H(x) IN TRIKONA)
        IF ok(LORD_OF_HOUSE(9)) AND ok(Moon) THEN RETURN RESULT("FORMED", TRUE, "alt school", "GAURI.A1") END IF
        RETURN RESULT("NOT_FORMED", FALSE, "", "GAURI.A2")
    END IF
    SET NL TO LORD(NAVAMSA_SIGN(lon_of(LORD_OF_HOUSE(10))))
    IF H(NL) <> 10 THEN RETURN RESULT("NOT_FORMED", FALSE, "NL not in 10", "GAURI.P1") END IF
    IF NOT EXALTED(NL) THEN RETURN RESULT("NOT_FORMED", FALSE, "NL not exalted", "GAURI.P2") END IF
    IF NOT (JOINED(LORD_OF_HOUSE(1), NL) OR LORD_OF_HOUSE(1) = NL) THEN RETURN RESULT("NOT_FORMED", FALSE, "L1 not with NL", "GAURI.P3") END IF
    RETURN RESULT("FORMED", TRUE, NL, "GAURI.P4")
END FUNCTION""",
    paths=[
        ("GAURI.P0", "missing", "both", "INPUT_MISSING"),
        ("GAURI.P1", "NL not in 10", "both", "NOT_FORMED"),
        ("GAURI.P2", "NL not exalted", "both", "NOT_FORMED"),
        ("GAURI.P3", "L1 not joined", "both", "NOT_FORMED"),
        ("GAURI.P4", "all", "both", "FORMED"),
        ("GAURI.A1", "alt pass", "both", "FORMED"),
        ("GAURI.A2", "alt fail", "both", "NOT_FORMED"),
    ],
    tests=[
        (
            "T1",
            "navamsa cusp",
            "L10 at 3.3333 vs 3.3334 (navamsa boundary 10/3°)",
            "exact rational boundary closed-lower → NL may change",
            "recompute",
            "same",
        ),
        (
            "T2",
            "construct",
            "Lagna Cancer: L10 Mars; Mars navamsa → Aries (Mars at 0.0–3.3333 Aries) → NL Mars; Mars needs Aries=10th from Cancer ✓ but exalted only in Capricorn ✗",
            "P2",
            "NOT_FORMED",
            "same",
        ),
        miss("GAURI"),
    ],
    gaps=[NQ],
)
for nm, code in [
    ("parijata yoga", "PARIJATA"),
    ("parijata yoga (parashara)", "PARIJATA_P"),
]:
    add(
        name=nm,
        status="DEFINED (T0 — JP 7.156)"
        + (
            ' — DB label "Parashara" has no BPHS source' if code == "PARIJATA_P" else ""
        ),
        method="_check_parijata (C10)",
        prims=[
            "LORD",
            "LORD_OF_HOUSE",
            "NAVAMSA_SIGN",
            "H",
            "KENDRA",
            "TRIKONA",
            "EXALTED",
            "OWN",
            "MOOLATRIKONA",
        ],
        inputs=[LAG, G7],
        options=[
            (
                "parijata_allow_own_sign",
                "FALSE",
                "TRUE: own sign / MT also counts (Raman 1947 #49; OCR partly truncated)",
                "audit_C §14–15 — T2",
            )
        ],
        evidence=[
            (
                "L1 in S1; D1 = lord(S1); D2 = lord of sign of D1; N = lord of navamsa of D1; D2 or N in kendra/trikona or exalted",
                "T0",
                "JP 7.156 verse text fetched (audit_C §14–15)",
            ),
            ("ALT own/MT", "T2", "Raman #49"),
            ("BPHS ch.36", "no source", '"Parijatamsa" there is a varga dignity'),
        ],
        pseudo=f'''FUNCTION EVALUATE_{code}(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "{code}.P0") END IF
    SET D1 TO LORD(SIGN(lon_of(LORD_OF_HOUSE(1))))
    SET D2 TO LORD(SIGN(lon_D1))
    SET N TO LORD(NAVAMSA_SIGN(lon_D1))
    FOR EACH c IN [D2, N]
        IF H(c) IN KENDRA OR H(c) IN TRIKONA OR EXALTED(c) OR (config.parijata_allow_own_sign AND (OWN(c) OR MOOLATRIKONA(c))) THEN RETURN RESULT("FORMED", TRUE, c, "{code}.P1") END IF
    END FOR
    RETURN RESULT("NOT_FORMED", FALSE, (D2, N), "{code}.P2")
END FUNCTION''',
        paths=[
            (f"{code}.P0", "missing", "both", "INPUT_MISSING"),
            (f"{code}.P1", "D2 or N qualifies", "both", "FORMED"),
            (f"{code}.P2", "neither", "both", "NOT_FORMED"),
        ],
        tests=[
            (
                "T1",
                "navamsa cusp",
                "D1 at exactly 10.0° of a sign (navamsa boundary 3×10/3)",
                "closed-lower: 10.0 → 4th navamsa of that sign",
                "N changes at boundary",
                "same",
            ),
            (
                "T2",
                "0°/360",
                "D1 at 0.0 Aries → navamsa Aries → N Mars",
                "exact",
                "evaluate Mars",
                "same",
            ),
            miss(code),
        ],
        gaps=(
            ['Alias of Parijata; "Parashara" attribution unsupported.']
            if code == "PARIJATA_P"
            else []
        )
        + [NQ],
    )

# Jaimini
add(
    name="jaimini rajayoga",
    status="DEFINED (T0 — JUS 1.3.24); production input wiring defect G1",
    method="_check_jaimini_rajayoga (C11, C14)",
    prims=["RASHI_DRISHTI (P4.2)", "AL/HL/GL (P7)"],
    inputs=[
        LAG,
        G7,
        (
            'special_lagnas: Hora Lagna, Ghatika Lagna ("Ghati"/"Ghatika" both accepted)',
            "formation",
            "INPUT_MISSING (audit_C G1: main.py did not pass them)",
        ),
    ],
    options=[
        (
            "jaimini_ry_mode",
            '"all": one graha whose rashi drishti covers Janma L, HL and GL',
            '"any": aspects Lagna OR HL OR GL (BPHS 39.12, Santhanam English)',
            "audit_C §16 — T4",
        ),
        (
            "jaimini_occupation_counts",
            "FALSE",
            "TRUE (not in text)",
            "audit_C §16 — no source",
        ),
    ],
    evidence=[
        (
            "One graha aspecting (rashi drishti) Lagna, HL and GL",
            "T0",
            "JUS 1.3.24 (audit_C §16)",
        ),
        ("ALT any of the three", "T0 (translation)", "BPHS 39.12 Santhanam"),
        ("occupation is not aspect", "T0", "audit_C §16"),
        ("rashi drishti table", "T0", "JS 1.1 (audit_F row 34)"),
    ],
    pseudo="""FUNCTION EVALUATE_JAIMINI_RY(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR NOT PRESENT(HL) OR NOT PRESENT(GL) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "JRY.P0") END IF
    SET targets TO [SIGN(lagna_lon), SIGN(HL), SIGN(GL)]
    FOR EACH p IN SEVEN_GRAHAS WITH PRESENT(lon_p)
        SET cover TO COUNT(t IN targets WITH RASHI_ASPECTS(SIGN(lon_p), t) OR (config.jaimini_occupation_counts AND SIGN(lon_p) = t))
        IF config.jaimini_ry_mode = "all" AND cover = 3 THEN RETURN RESULT("FORMED", TRUE, p, "JRY.P1") END IF
        IF config.jaimini_ry_mode = "any" AND cover >= 1 THEN RETURN RESULT("FORMED", TRUE, p, "JRY.P2") END IF
    END FOR
    RETURN RESULT("NOT_FORMED", FALSE, "", "JRY.P3")
END FUNCTION
# Note: if two targets share a sign, one aspect covers both (T1, literal). No karaka-pair fallback (removed, audit_C).""",
    paths=[
        ("JRY.P0", "HL/GL/Lagna missing", "both", "INPUT_MISSING"),
        ("JRY.P1", "all mode, one graha aspects all three", "both", "FORMED"),
        ("JRY.P2", "any mode", "both", "FORMED"),
        ("JRY.P3", "else", "both", "NOT_FORMED"),
    ],
    tests=[
        (
            "T1",
            "construct",
            "Lagna Taurus, HL Leo, GL Scorpio; Jupiter in Aries (movable aspects fixed except adjacent Taurus) ",
            "Aries aspects Leo, Scorpio, Aquarius — not Taurus → cover 2",
            "NOT_FORMED (all)",
            "same",
        ),
        (
            "T2",
            "construct pass",
            "Lagna Leo, HL Scorpio, GL Aquarius; Mars in Aries",
            "Aries → Leo, Scorpio, Aquarius → 3",
            "FORMED P1",
            "same",
        ),
        (
            "T3",
            "occupation",
            "planet in Lagna sign, option FALSE",
            "no self-aspect",
            "not counted",
            "same",
        ),
        (
            "T4",
            "production defect",
            "special_lagnas absent",
            "P0",
            "INPUT_MISSING",
            "INPUT_MISSING",
        ),
    ],
    gaps=["G1 wiring in main.py (C14).", "Mode all vs any — owner.", NQ],
)
add(
    name="parama raja yoga (jaimini)",
    status="ALIAS of Jaimini Rajayoga (audit_C §17); dead BPHS-39.48-like version unused",
    method="delegates to jaimini rajayoga (C11)",
    prims=["see jaimini_rajayoga.md"],
    inputs=[("as jaimini rajayoga", "all", "INPUT_MISSING")],
    options=[("as jaimini rajayoga", "", "", "")],
    evidence=[
        ("Same rule as Jaimini Rajayoga", "T0", "JUS 1.3.24 (audit_C §17)"),
        (
            "dead version: benefics in kendras, malefics in 3/6/11",
            "T2 (resembles BPHS 39.48; thresholds wrong)",
            "audit_C §17 — not used",
        ),
    ],
    pseudo="""FUNCTION EVALUATE_PARAMA_RAJA(chart, config, mode)
    SET r TO EVALUATE_JAIMINI_RY(chart, config, mode)
    RETURN RESULT(r.status, r.valid, r.computed_value, "PARAMA." + r.reason)
END FUNCTION""",
    paths=[("PARAMA.JRY.*", "as jaimini rajayoga", "both", "same as JRY")],
    tests=[("T1", "delegation", "any", "mirrors JRY", "= JRY", "= JRY")],
    gaps=[
        'Owner: should "Parama Raja" instead map to BPHS 39.48 (benefics in kendras, malefics 3/6/11)? Verse not read in inputs.'
    ],
)
for nm, code, src, stat in [
    ("jaimini rajayoga (ak-pk)", "AK_PK", "BPHS 39.3-4", "DEFINED (T0)"),
    ("jaimini rajayoga (ak-amk)", "AK_AMK", None, None),
    ("jaimini rajayoga (ak-dk)", "AK_DK", None, None),
    ("jaimini rajayoga (amk-pk)", "AMK_PK", None, None),
]:
    a, b = code.split("_")
    core = f'''    IF NOT PRESENT({a}) OR NOT PRESENT({b}) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "{code}.P0") END IF
    IF SIGN(lon_{a}) = SIGN(lon_{b}) THEN RETURN RESULT("FORMED", TRUE, "conjunction", "{code}.P1") END IF
    IF RASHI_ASPECTS(SIGN(lon_{a}), SIGN(lon_{b})) THEN RETURN RESULT("FORMED", TRUE, "rashi drishti", "{code}.P1b") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "{code}.P2")'''
    tests = [
        (
            "T2",
            "0°/360",
            f"{a} at 359.9 Pisces, {b} at 0.0 Aries",
            "different signs; Pisces(dual) aspects only dual → no",
            "NOT_FORMED",
            "same",
        ),
        (
            "T3",
            "aspect",
            f"{a} Aries, {b} Leo",
            "movable→fixed non-adjacent",
            "FORMED P1b",
            "same",
        ),
    ]
    if src:
        add(
            name=nm,
            status=stat,
            method="_check_jaimini_karaka_pair",
            prims=["RASHI_DRISHTI (P4.2)", "chara karakas (P7, G-PRIM-2)"],
            inputs=[("AK, PK identities and longitudes", "formation", "INPUT_MISSING")],
            options=[],
            evidence=[
                (
                    "AK and PK conjunct or in Jaimini aspect",
                    "T0",
                    "BPHS 39.3-4 (audit_C §18–22)",
                ),
                ("karaka scheme 7/8", "no source", "G-PRIM-2"),
            ],
            pseudo=f"FUNCTION EVALUATE_{code}(chart, config, mode)\n{core}\nEND FUNCTION",
            paths=[
                (f"{code}.P0", "missing", "both", "INPUT_MISSING"),
                (f"{code}.P1", "conjunct", "both", "FORMED"),
                (f"{code}.P1b", "rashi aspect", "both", "FORMED"),
                (f"{code}.P2", "else", "both", "NOT_FORMED"),
            ],
            tests=tests
            + [
                (
                    "T-MISS",
                    "missing",
                    "PK unknown",
                    "P0",
                    "INPUT_MISSING",
                    "INPUT_MISSING",
                )
            ],
            gaps=["Karaka scheme G-PRIM-2.", NQ],
        )
    else:
        unv(
            nm,
            code,
            f"{a} and {b} conjunct or in Jaimini aspect",
            "audit_C §18–22: matches modern Jaimini practice; BPHS 39 / JUS searched, not found",
            core.replace('"' + code + '.P1b"', '"' + code + '.P1"'),
            [(t[0], t[1], "allow TRUE; " + t[2], t[3], t[4], t[5]) for t in tests],
            "_check_jaimini_karaka_pair",
            inputs=[(f"{a}, {b}", "formation", "INPUT_MISSING")],
        )
add(
    name="senadhipa yoga",
    status="DEFINED (T0 — BPHS 40.7; ALT JUS 1.3.36)",
    method="_check_senadhipa (C12)",
    prims=["HOUSE_FROM", "IS_MALEFIC", "AL (P7)", "chara karakas"],
    inputs=[LAG, G7, ("AK, AL", "refs", "INPUT_MISSING")],
    options=[
        (
            "senadhipa_refs",
            "{AK, AL, Lagna}",
            "{L1, L7} (JUS 1.3.36)",
            "audit_C §23 — T0 alt",
        ),
        (
            "senadhipa_need_both",
            "TRUE: malefic in 3rd AND in 6th",
            'FALSE: 3rd OR 6th ("karmaṇi dāse vā"; katapayadi karma=3, dāsa=6)',
            "audit_C §23 — T0 alt",
        ),
    ],
    evidence=[
        (
            "malefic in 3rd AND 6th from any ref (AK, AL, Lagna)",
            "T0",
            "BPHS 40.7 (audit_C §23)",
        ),
        ("ALT refs L1/L7, 3rd OR 6th", "T0", "JUS 1.3.36"),
        (
            "related JUS 1.3.31-35 rajayogas",
            "T0 (other yoga)",
            "audit_C §23 → dead _check_rajalakshana",
        ),
    ],
    pseudo="""FUNCTION EVALUATE_SENADHIPA(chart, config, mode)
    IF ANY ref IN config.senadhipa_refs WITH NOT PRESENT(ref) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SENA.P0") END IF
    FOR EACH r IN config.senadhipa_refs
        SET m3 TO EXISTS q WITH IS_MALEFIC(q) AND HOUSE_FROM(SIGN(r), SIGN(lon_q)) = 3
        SET m6 TO EXISTS q WITH IS_MALEFIC(q) AND HOUSE_FROM(SIGN(r), SIGN(lon_q)) = 6
        IF (config.senadhipa_need_both AND m3 AND m6) OR (NOT config.senadhipa_need_both AND (m3 OR m6)) THEN RETURN RESULT("FORMED", TRUE, r, "SENA.P1") END IF
    END FOR
    RETURN RESULT("NOT_FORMED", FALSE, "", "SENA.P2")
END FUNCTION
# Malefic definition: P3 (BPHS 3.11) — not stated in 40.7 itself (T1).""",
    paths=[
        ("SENA.P0", "missing", "both", "INPUT_MISSING"),
        ("SENA.P1", "some ref satisfies", "both", "FORMED"),
        ("SENA.P2", "none", "both", "NOT_FORMED"),
    ],
    tests=[
        (
            "T1",
            "construct",
            "Lagna Aries; Mars Gemini (3rd), Saturn Virgo (6th)",
            "Lagna ref passes",
            "FORMED",
            "same",
        ),
        (
            "T2",
            "OR alt",
            "only Mars in 3rd, need_both FALSE",
            "passes",
            "FORMED (alt) / NOT (default)",
            "same",
        ),
        (
            "T3",
            "waning Moon malefic",
            "Moon waning in 6th, Mars in 3rd",
            "m6 via Moon",
            "FORMED",
            "same",
        ),
        miss("SENA", "AL"),
    ],
    gaps=["Malefic set for Jaimini context not stated (T1).", NQ],
)
for nm, code, r in [
    ("ardhargala", "ARDHARGALA", "Yogada in dual sign, 1 qualifying argala sign"),
    ("tripadargala", "TRIPADARGALA", "Yogada in fixed sign, 2 argala signs"),
    (
        "poornargala",
        "POORNARGALA",
        "Yogada in movable sign, 3 occupied argala signs covering movable/fixed/dual",
    ),
    ("padargala", "PADARGALA", "benefic or exalted malefic in 5th or 9th from Yogada"),
    ("subhargala", "SUBHARGALA", "benefic argala"),
]:
    add(
        name=nm,
        status='BLOCKED — only modern source (Rangacharya, T2); "Yogada" definition (Lesson 3) not retrieved; not evaluable',
        method="argala family (audit_C §24–28: not patched)",
        prims=["HOUSE_FROM", "argala 2/4/11, virodha 12/10/3 (JUS 1.1.5-9)"],
        inputs=[
            (
                "Yogada (aspecting planet across D1/D9/D3)",
                "formation",
                "NOT DEFINED in inputs",
            )
        ],
        options=[
            ("allow_unsourced_rules", "FALSE", "no evaluable alternate exists", "—")
        ],
        evidence=[
            (
                "Rule: " + r,
                "T2",
                "I. Rangacharya, Lessons in Jaimini Astrology 4 (audit_C §24–28)",
            ),
            (
                "virodhargala signs empty; reverse count from even signs",
                "T2",
                "Rangacharya (audit_C)",
            ),
            (
                "JUS 1.1.5-9 argala/virodha houses",
                "T0",
                "audit_C — but JUS names no such yogas",
            ),
            ("Yogada definition", "no source", "Lesson 3 not retrieved"),
        ],
        pseudo=f'''FUNCTION EVALUATE_{code}(chart, config, mode)
    RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "Yogada undefined in input set; only modern source", "{code}.P0")
END FUNCTION
# Decision tree withheld rather than invented (audit_C §24–28). Skeleton once Yogada is supplied:
#   IF NOT PRESENT(yogada) THEN INPUT_MISSING
#   count direction: forward from odd sign, reverse from even sign (Rangacharya)
#   argala houses {{2, 4, 11}} from yogada sign; virodha {{12, 10, 3}} must be empty
#   apply the family-specific threshold: {r}''',
        paths=[(f"{code}.P0", "always", "both", "NOT_EVALUABLE_NO_SOURCE")],
        tests=[("T1", "default", "any", "P0", "NOT_EVALUABLE_NO_SOURCE", "same")],
        gaps=[
            "Owner: supply Rangacharya Lesson 3 (Yogada) or an Arsha source; until then not evaluable.",
            "Old engine logic (any planet as Yogada; occupation of 2/4/11) disagrees with the only source.",
        ],
    )

for nm, code, rule, core, tests in [
    (
        "venus-node raja yoga",
        "VENUS_NODE",
        "code: Venus with a node in kendra/trikona; DB: node in 6/8 with Venus in Lagna (code and DB disagree)",
        """    IF NOT PRESENT(lagna_lon) OR NOT PRESENT(lon_venus) OR NOT PRESENT(lon_rahu) OR NOT PRESENT(lon_ketu) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "VENUS_NODE.P0") END IF
    IF config.venus_node_variant = "db" THEN
        IF H(Venus) = 1 AND (H(Rahu) IN {6, 8} OR H(Ketu) IN {6, 8}) THEN RETURN RESULT("FORMED", TRUE, "DB", "VENUS_NODE.P1") END IF
    ELSE
        IF (JOINED(Venus, Rahu) OR JOINED(Venus, Ketu)) AND (H(Venus) IN KENDRA OR H(Venus) IN TRIKONA) THEN RETURN RESULT("FORMED", TRUE, "code", "VENUS_NODE.P1") END IF
    END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "VENUS_NODE.P2")""",
        [
            (
                "T2",
                "variant",
                "allow; Venus+Rahu in Lagna",
                "code variant FORMED; db variant NOT",
                "FORMED (code default)",
                "same",
            )
        ],
    ),
    (
        "sthira-rashi raja yoga",
        "STHIRA_RASHI",
        'Saturn and Moon in Virgo, Mars in Capricorn, Rahu in Aquarius, Jupiter in Leo (attributed "Garga Hora 39")',
        """    IF NOT PRESENT(lon_saturn) OR NOT PRESENT(lon_moon) OR NOT PRESENT(lon_mars) OR NOT PRESENT(lon_rahu) OR NOT PRESENT(lon_jupiter) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "STHIRA_RASHI.P0") END IF
    IF SIGN(lon_saturn) = 5 AND SIGN(lon_moon) = 5 AND SIGN(lon_mars) = 9 AND SIGN(lon_rahu) = 10 AND SIGN(lon_jupiter) = 4 THEN RETURN RESULT("FORMED", TRUE, "", "STHIRA_RASHI.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "STHIRA_RASHI.P2")""",
        [
            (
                "T2",
                "0.0 not missing",
                "allow; a planet at exactly 0.0 → PRESENT (old falsy guard bug)",
                "evaluate",
                "per signs",
                "same",
            )
        ],
    ),
    (
        "karmadhipati yoga",
        "KARMADHIPATI",
        "L10 in a kendra",
        """    IF NOT PRESENT(lagna_lon) OR NOT PRESENT(lon_of(LORD_OF_HOUSE(10))) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KARMADHIPATI.P0") END IF
    IF H(LORD_OF_HOUSE(10)) IN KENDRA THEN RETURN RESULT("FORMED", TRUE, "", "KARMADHIPATI.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "KARMADHIPATI.P2")""",
        [
            (
                "T2",
                "construct",
                "allow; Lagna Aries, Saturn in Libra",
                "7th",
                "FORMED",
                "same",
            )
        ],
    ),
    (
        "subhapada yoga",
        "SUBHAPADA",
        "L1, L4 and L9 exalted, own sign or moolatrikona",
        """    IF NOT PRESENT(lagna_lon) OR ANY of L1, L4, L9 NOT PRESENT THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SUBHAPADA.P0") END IF
    IF ALL x IN {LORD_OF_HOUSE(1), LORD_OF_HOUSE(4), LORD_OF_HOUSE(9)} WITH (EXALTED(x) OR OWN(x) OR MOOLATRIKONA(x)) THEN RETURN RESULT("FORMED", TRUE, "", "SUBHAPADA.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "SUBHAPADA.P2")
    # engine dignity string is "Own" (C09 fixed "Own Sign" mismatch and missing-lord TRUE bug)""",
        [
            (
                "T2",
                "missing lord",
                "allow; L4 missing",
                "was TRUE in old code",
                "INPUT_MISSING",
                "INPUT_MISSING",
            )
        ],
    ),
]:
    unv(
        nm,
        code,
        rule,
        "audit_C §29–31, §36",
        core,
        tests,
        "see audit_C",
        extra_gaps=(
            ['Option venus_node_variant ("code" default / "db") — both unsourced.']
            if code == "VENUS_NODE"
            else []
        ),
    )
for nm, code in [
    ("shakra yoga", "SHAKRA"),
    ("vishwa yoga", "VISHWA"),
    ("kala yoga", "KALA"),
    ("narayana yoga", "NARAYANA"),
]:
    unv(
        nm,
        code,
        "engine rule (kept unchanged; C13 missing-planet fix)",
        "audit_C §32–35: searched Raman 1947 OCR, BPHS, PD, JP — none found",
        f'    RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "engine rule text not reproduced in inputs", "{code}.P0n")',
        [],
        "see audit_C §32–35",
        extra_gaps=[
            "Engine rule text not reproduced in audits — even allow TRUE cannot be specified here."
        ],
    )
