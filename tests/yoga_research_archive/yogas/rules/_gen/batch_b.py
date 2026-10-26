from render import write

B = "B"
Y = []
LAG = ("lagna_lon", "house refs", "INPUT_MISSING")
G7 = ("lon of all SEVEN_GRAHAS", "N0 gate (all 7 known)", "INPUT_MISSING")
NBQ = "Qualifier sweep (audit_B Task 3): no text in BPHS 35/36, BJ 12, Saravali 21, JP 7, PD 6, HS 19, Raman 71–107 attaches retrograde, combustion, debilitation, strength, degree, aspect, nakshatra/pada or dasha conditions to any Nabhasa yoga or Subha; none are modelled and tests pin that planetary_states are ignored. Results operate in all dashas (BPHS 35.50; Saravali 21.20)."
NOCANC = 'BPHS 35.50: Nabhasa yogas have no classical cancellation clause; the DB "reduced if weak/afflicted" text is non-classical boilerplate (audit_B decision 8). WITH = WITHOUT except the optional BJ 12.12 / Saravali 21.7 Ashraya-suppression (OPEN-B1), which is modelled as a named precedence override.'
GATE = """    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "{c}.P0") END IF
    SET occupied TO SET OF H(p) FOR p IN SEVEN_GRAHAS          # Rahu/Ketu excluded (BPHS 35 "sapta")"""
EV0 = [
    (
        "N0: seven grahas only; all positions known",
        "T0",
        'BPHS 35 "sapta"; BJ 12.1 (audit_B decision 1, N0)',
    ),
    ("Whole-sign houses from Lagna", "T0", "audit_B N0"),
]


def add(**k):
    k.setdefault("batch", B)
    Y.append(k)


# Ashraya
for nm, code, grp, word in [
    ("rajju", "RAJJU", "MOVABLE", "movable"),
    ("musala", "MUSALA", "FIXED", "fixed"),
    ("nala", "NALA", "DUAL", "dual"),
]:
    add(
        name=nm,
        status="DEFINED (T0)",
        method=f"_check_{nm} (audit_B: Correct)",
        prims=["PRESENT", "SIGN", "HOUSE_FROM", grp, "SEVEN_GRAHAS"],
        inputs=[
            G7,
            (
                "lagna_lon / lon_moon",
                "only for ashraya_reference",
                "not needed: sign-based",
            ),
        ],
        options=[
            (
                "ashraya_suppressed_by_dala_akriti",
                "FALSE",
                "TRUE (Ashraya gives no result when a Dala/Akriti yoga coexists — BJ 12.12; Saravali 21.7)",
                "OPEN-B1 — T4",
            ),
            (
                "ashraya_require_all_group_signs",
                "FALSE",
                'TRUE (all 4 signs of the group occupied — "some commentators"; Garga per Raman rejects)',
                "audit_B Task 3 — T2",
            ),
            (
                "ashraya_reference",
                '"sign" (sign quality is reference-free)',
                '"moon" (HS 19 note)',
                "audit_B addendum — T2 (no effect: sign quality does not depend on reference)",
            ),
        ],
        evidence=EV0
        + [
            (
                f"All 7 grahas in {word} signs",
                "T0",
                "BPHS 35.7; BJ 12.2; Saravali 21 (audit_B)",
            ),
            (
                "Ashraya mixed with other yoga gives no result",
                "T0 (alt text)",
                "BJ 12.12; Saravali 21.7 (audit_B OPEN-B1)",
            ),
            ("All 4 signs occupied", "T2", "commentators via Raman; Garga rejects"),
        ],
        pseudo=f'''FUNCTION EVALUATE_{code}(chart, config, mode)
    IF ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "{code}.P0") END IF
    SET all_in TO ALL p IN SEVEN_GRAHAS WITH {grp}(SIGN(lon_p))
    IF NOT all_in THEN RETURN RESULT("NOT_FORMED", FALSE, "a graha outside {word} signs", "{code}.P1") END IF
    IF config.ashraya_require_all_group_signs AND COUNT(DISTINCT SIGN(lon_p) FOR p IN SEVEN_GRAHAS) < 4 THEN RETURN RESULT("NOT_FORMED", FALSE, "not all 4 {word} signs occupied", "{code}.P2") END IF
    IF mode = "WITH_CANCELLATIONS" AND config.ashraya_suppressed_by_dala_akriti = TRUE THEN
        IF ANY_DALA_OR_AKRITI_FORMED(chart, config) THEN RETURN RESULT("SUPPRESSED_BY_PRECEDENCE", FALSE, list_of_coexisting, "{code}.P3") END IF
    END IF
    RETURN RESULT("FORMED", TRUE, distinct_signs, "{code}.P4")
END FUNCTION
# ANY_DALA_OR_AKRITI_FORMED = OR over Maala, Sarpa and every Akriti file (Gada…Samudra, Vajra, Yava, Kamala, Vapi, Ardhachandra), each in WITHOUT mode.''',
        paths=[
            (f"{code}.P0", "missing", "both", "INPUT_MISSING"),
            (f"{code}.P1", "a graha not in group", "both", "NOT_FORMED"),
            (f"{code}.P2", "option all-4 and fewer occupied", "both", "NOT_FORMED"),
            (
                f"{code}.P3",
                "OPEN-B1 option AND Dala/Akriti coexists",
                "WITH",
                "SUPPRESSED_BY_PRECEDENCE",
            ),
            (f"{code}.P4", "else", "both / WITH when not suppressed", "FORMED"),
        ],
        tests=[
            (
                "T1",
                "0° start of group sign",
                {
                    "MOVABLE": "all seven in Aries/Cancer/Libra/Capricorn, Sun at exactly 0.0 Aries",
                    "FIXED": "all seven in Taurus/Leo/Scorpio/Aquarius, Sun at exactly 30.0 (Taurus 0°)",
                    "DUAL": "all seven in Gemini/Virgo/Sagittarius/Pisces, Sun at exactly 60.0 (Gemini 0°)",
                }[grp],
                "closed lower bound: SIGN(0.0)=0, SIGN(30.0)=1, SIGN(60.0)=2 → all in group",
                "FORMED P4",
                "FORMED P4 (default option)",
            ),
            (
                "T2",
                "sign cusp",
                "six in group; seventh at 29.9999 of a group sign vs 30.0 (next sign, other group)",
                "30.0 leaves the group",
                "NOT_FORMED",
                "same",
            ),
            (
                "T3",
                "OPEN-B1 chain",
                "all seven in two opposite group signs that are Lagna and 7th (also Sakata) with option TRUE",
                "Sakata formed → suppression",
                "FORMED",
                "SUPPRESSED_BY_PRECEDENCE (option TRUE) / FORMED (default)",
            ),
            (
                "T4",
                "nodes ignored",
                "Rahu in another group",
                "nodes excluded",
                "unchanged",
                "same",
            ),
            (
                "T5",
                "states ignored",
                "all retrograde/combust",
                "no node",
                "unchanged",
                "same",
            ),
            (
                "T-MISS",
                "missing input",
                "Saturn missing",
                "P0",
                "INPUT_MISSING",
                "INPUT_MISSING",
            ),
        ],
        gaps=[
            "OPEN-B1 Ashraya suppression (BJ 12.12 / Saravali 21.7) — owner.",
            "BJ 12.3 / JP 7.167 say Ashraya coincides with Yava, Abja, Vajra, Andaja, Gola — ordering vs Sankhya unresolved.",
            NBQ,
        ],
    )

# Dala
for nm, code, good, other in [
    ("maala", "MAALA", "benefic", "malefic"),
    ("sarpa", "SARPA", "malefic", "benefic"),
]:
    add(
        name=nm,
        status="DEFINED (T0)",
        method="_check_dala / _check_sarpa (audit_B)",
        prims=[
            "H",
            "KENDRA",
            "IS_BENEFIC",
            "SEVEN_GRAHAS",
            "MOON_WAXING",
            "MERCURY_JOINED_MALEFIC",
        ],
        inputs=[LAG, G7],
        options=[
            (
                "dala_min_kendras",
                "3 (distinct kendras)",
                '1 (Saravali/BJ give no "three"); "exactly_3" (PyJHora — software, not a source)',
                "BPHS 35.8; BJ 12.2 Garga (audit_B) — T4",
            ),
            (
                "dala_exclusive_kendras",
                "TRUE (no planet of the other group in any kendra — Badarayana)",
                "FALSE",
                "BJ 12.2 note (audit_B decision 4) — T2",
            ),
            (
                "benefic_scheme",
                '"bphs_3_11"',
                '"static"; "garga_bj12_2" (Me/Ju/Ve only); "raman_no_moon" (Moon excluded from both groups)',
                "audit_B decision 3, Task 3 — T0/T2",
            ),
        ],
        evidence=EV0
        + [
            (
                f"{good.capitalize()}s in three kendras",
                "T0",
                "BPHS 35.8 (audit_B key verses)",
            ),
            ("three kendras", "T2", "Garga via BJ 12.2 note"),
            ("none of other group in kendras", "T2", "Badarayana via BJ 12.2 note"),
            (
                "benefic/malefic by BPHS 3.11 incl. waning Moon, Mercury association",
                "T0",
                "BPHS 3.11 (audit_B Task 3)",
            ),
            ("Moon excluded", "T2", "Raman 300 (audit_B addendum)"),
        ],
        pseudo=f'''FUNCTION EVALUATE_{code}(chart, config, mode)
{GATE.format(c=code)}
    SET g_kendras TO SET OF H(p) FOR p IN SEVEN_GRAHAS WITH {"IS_BENEFIC(p)" if good == "benefic" else "NOT IS_BENEFIC(p)"} AND H(p) IN KENDRA AND NOT EXCLUDED_BY_SCHEME(p)
    SET o_in_kendra TO EXISTS p IN SEVEN_GRAHAS WITH {"NOT IS_BENEFIC(p)" if good == "benefic" else "IS_BENEFIC(p)"} AND H(p) IN KENDRA AND NOT EXCLUDED_BY_SCHEME(p)
    IF config.dala_min_kendras = "exactly_3" THEN SET count_ok TO COUNT(g_kendras) = 3 ELSE SET count_ok TO COUNT(g_kendras) >= config.dala_min_kendras END IF
    IF NOT count_ok THEN RETURN RESULT("NOT_FORMED", FALSE, g_kendras, "{code}.P1") END IF
    IF config.dala_exclusive_kendras AND o_in_kendra THEN RETURN RESULT("NOT_FORMED", FALSE, "{other} in a kendra", "{code}.P2") END IF
    RETURN RESULT("FORMED", TRUE, g_kendras, "{code}.P3")
END FUNCTION
# EXCLUDED_BY_SCHEME(p) is TRUE only for p = Moon under benefic_scheme = "raman_no_moon". {NOCANC}''',
        paths=[
            (f"{code}.P0", "missing", "both", "INPUT_MISSING"),
            (
                f"{code}.P1",
                "fewer than required distinct kendras",
                "both",
                "NOT_FORMED",
            ),
            (f"{code}.P2", "other group in kendra (exclusive)", "both", "NOT_FORMED"),
            (f"{code}.P3", "else", "both", "FORMED"),
        ],
        tests=(
            [
                (
                    "T1",
                    "distinct kendras",
                    "Lagna Aries; Jupiter, Venus, Mercury all at 5–15 Aries; Moon (waxing) at 100 Cancer; Sun 330, Mars 300, Saturn 60",
                    "benefic kendras {1,4}=2 → fail (old code counted 3 planets)",
                    "NOT_FORMED P1",
                    "same",
                ),
                (
                    "T2",
                    "waning Moon flips group",
                    "Lagna Aries; Jupiter 5 Aries, Venus 95 Cancer, Moon 185 Libra with Sun 300 (elong 245 → waning, malefic); Mercury 320 Aquarius with Sun → malefic; Mars 60, Saturn 150",
                    "benefic kendras {1,4}; Moon (malefic) in Libra kendra → fail",
                    "NOT_FORMED P1",
                    "same",
                ),
                (
                    "T3",
                    "scheme static",
                    "T2 with benefic_scheme=static",
                    "Moon benefic → {1,4,7}, malefics none in kendra (Sun Aquarius 11, Mars Gemini 3, Saturn Virgo 6, Mercury benefic in 11)",
                    "FORMED P3",
                    "same",
                ),
            ]
            if good == "benefic"
            else [
                (
                    "T1",
                    "construct",
                    "Lagna Aries; Sun 10 Aries, Mars 100 Cancer, Saturn 190 Libra; Moon/Mercury/Jupiter/Venus in 2,3,5,6 (Mercury 40 Taurus, not joined malefic; Moon waxing)",
                    "malefic kendras {1,4,7}; no benefic in kendra",
                    "FORMED P3",
                    "same",
                ),
                (
                    "T2",
                    "waning Moon in kendra",
                    "T1 with Moon at 280 Capricorn waning",
                    "Moon malefic → also fine (malefic in kendra)",
                    "FORMED",
                    "same",
                ),
                (
                    "T3",
                    "Mercury with Sun",
                    "Mercury 15 Aries (joined Sun)",
                    "Mercury malefic → no benefic in kendra",
                    "FORMED",
                    "same",
                ),
            ]
        )
        + [
            (
                "T4",
                "0°/360",
                "Lagna 359.99 Pisces vs 0.0 Aries changes every H()",
                "SIGN boundary closed-lower",
                "recompute",
                "same",
            ),
            (
                "T5",
                "states ignored",
                "all combust/retro",
                "no node",
                "unchanged",
                "same",
            ),
            (
                "T-MISS",
                "missing input",
                "Venus missing",
                "P0",
                "INPUT_MISSING",
                "INPUT_MISSING",
            ),
        ],
        gaps=[
            "Kendra count 1 / ≥3 / =3 — owner (default BPHS/Garga ≥3).",
            "Badarayana exclusivity default TRUE (T2).",
            "G-PRIM-3 waning threshold.",
            NBQ,
        ],
    )


# Akriti — equality reading
def akriti(
    nm,
    code,
    sets,
    cite,
    alts=(),
    extra_ev=(),
    gaps=(),
    status="DEFINED (T0)",
    method=None,
    tests_extra=(),
):
    sets_txt = " OR ".join("occupied = {" + ",".join(map(str, s)) + "}" for s in sets)
    lines = "\n".join(
        f'    IF occupied = {{{",".join(map(str, s))}}} THEN RETURN RESULT("FORMED", TRUE, "{{{",".join(map(str, s))}}}", "{code}.P{i + 1}") END IF'
        for i, s in enumerate(sets)
    )
    sub = "\n".join(
        f'        IF occupied IS SUBSET OF {{{",".join(map(str, s))}}} THEN RETURN RESULT("FORMED", TRUE, "subset of {{{",".join(map(str, s))}}} (alt)", "{code}.S{i + 1}") END IF'
        for i, s in enumerate(sets)
    )
    n = len(sets)
    s0 = sets[0]
    # test: build chart occupying s0 exactly
    add(
        name=nm,
        status=status,
        method=method or f"_check_{code.lower()} (audit_B)",
        prims=["H", "SEVEN_GRAHAS", "KENDRA"],
        inputs=[LAG, G7],
        options=[
            (
                "akriti_reading",
                '"equality": every listed house occupied and no graha elsewhere',
                '"subset": all grahas within the listed houses, occupancy not required (PyJHora — software only)',
                "audit_B decision 2 — T1 (Santhanam 35.14 explicit; Vijnanananda table)",
            )
        ]
        + list(alts),
        evidence=EV0
        + [
            ("Pattern: " + sets_txt, "T0", cite),
            (
                "Every listed house occupied (equality reading)",
                "T1",
                'audit_B decision 2: Santhanam "seven continuous houses"; structural argument (subset makes Gola impossible)',
            ),
        ]
        + list(extra_ev),
        pseudo=f'''FUNCTION EVALUATE_{code}(chart, config, mode)
{GATE.format(c=code)}
    IF config.akriti_reading = "subset" THEN
{sub}
        RETURN RESULT("NOT_FORMED", FALSE, occupied, "{code}.N")
    END IF
{lines}
    RETURN RESULT("NOT_FORMED", FALSE, occupied, "{code}.N")
END FUNCTION
# Variants are tested in the listed order; at most one can match under equality because the sets differ. {NOCANC}''',
        paths=[(f"{code}.P0", "missing", "both", "INPUT_MISSING")]
        + [
            (
                f"{code}.P{i + 1}",
                f"occupied = {{{','.join(map(str, s))}}}",
                "both",
                "FORMED",
            )
            for i, s in enumerate(sets)
        ]
        + [
            (
                f"{code}.S{i + 1}",
                f"subset reading, occupied ⊆ {{{','.join(map(str, s))}}}",
                "both",
                "FORMED (alt)",
            )
            for i, s in enumerate(sets)
        ]
        + [(f"{code}.N", "no variant matches", "both", "NOT_FORMED")],
        tests=[
            (
                "T1",
                "exact pattern",
                f"Lagna Aries (0.0); grahas spread so occupied = {{{','.join(map(str, s0))}}} exactly (Lagna graha at 0.0 Aries)",
                "H uses SIGN(0.0)=0; occupied equals set",
                f"FORMED {code}.P1",
                "same",
            ),
            (
                "T2",
                "one house empty",
                f"all grahas in {{{','.join(map(str, s0[:-1]))}}} only"
                if len(s0) > 1
                else "n/a (single-house pattern)",
                "equality fails; subset passes",
                "NOT_FORMED (equality) / FORMED S1 (subset alt)",
                "same",
            ),
            (
                "T3",
                "one graha outside",
                f"pattern filled plus one graha in house {[h for h in range(1, 13) if h not in s0][0]}",
                "not equal",
                "NOT_FORMED",
                "same",
            ),
            (
                "T4",
                "Lagna cusp",
                "same planets, Lagna moved from 0.0 Aries to 359.9999 Pisces",
                "every H shifts +1 → pattern breaks",
                "NOT_FORMED",
                "same",
            ),
            (
                "T5",
                "states ignored",
                "pattern exact, Mercury combust and Saturn retrograde",
                "no node",
                "FORMED",
                "same",
            ),
            (
                "T-MISS",
                "missing input",
                "Moon missing",
                "P0",
                "INPUT_MISSING",
                "INPUT_MISSING",
            ),
        ]
        + list(tests_extra),
        gaps=list(gaps) + [NBQ],
    )


akriti(
    "gada",
    "GADA",
    [[1, 4], [4, 7], [7, 10], [10, 1]],
    "BPHS 35.9 (audit_B key verses)",
    extra_ev=[
        (
            "Yavanas split Gada into Gada, Sanaha, Vibhuka, Dhuriya",
            "T2",
            "Raman (audit_B addendum)",
        )
    ],
    gaps=["Yavana four-way split not modelled as separate names."],
)
akriti(
    "sakata",
    "SAKATA",
    [[1, 7]],
    "BPHS 35.9",
    gaps=["Distinct from Chandra Shakata (batch A)."],
)
akriti("vihaga", "VIHAGA", [[4, 10]], "BPHS 35.9")
akriti("sringataka", "SRINGATAKA", [[1, 5, 9]], "BPHS 35.10")
akriti(
    "hala",
    "HALA",
    [[2, 6, 10], [3, 7, 11], [4, 8, 12]],
    "BPHS 35.10",
    alts=[
        (
            "hala_variant",
            '"bphs"',
            '"hora_sara": Lagna and 12th hold all planets (HS 19, Santhanam; OCR unclear)',
            "audit_B addendum — T4",
        )
    ],
    gaps=["Hora Sara variant conflicts with every other text; recorded only."],
)
akriti(
    "kamala",
    "KAMALA",
    [[1, 4, 7, 10]],
    "BPHS 35.12 सर्वकेन्द्र … मिश्रैः",
    extra_ev=[
        (
            '"mixed" benefics and malefics',
            "T0 (word) / T1 (no extra test)",
            "BPHS 35.12 — mixture not separately tested in audit patch",
        )
    ],
    gaps=[
        '"miśraiḥ" (mixed) not enforced as an extra test; option kamala_require_mixed (default FALSE) — T4.'
    ],
)
akriti(
    "kamala yoga (saunaka)",
    "KAMALA_SAUNAKA",
    [[1, 4, 7, 10]],
    "DB rule; Brihat Saunaka Hora UNVERIFIED (audit_B)",
    status="ALIAS of Kamala; source no source (Saunaka text not found)",
    gaps=[
        'Brihat Saunaka Hora not found — citation is "no source"; routed to Kamala logic.'
    ],
)
akriti(
    "vapi",
    "VAPI",
    [[2, 5, 8, 11], [3, 6, 9, 12]],
    "BPHS 35.12 (Santhanam); BJ 12.5 वापि तद्यदि केन्द्रबाह्यतः; Raman",
    alts=[
        (
            "vapi_variant",
            '"panaphara_or_apoklima"',
            '"literal_outside_kendras": all grahas outside kendras (swallows non-kendra Gola/Yuga)',
            "audit_B decision 5 — T4",
        )
    ],
    gaps=["Vapi literal vs Santhanam/BJ — owner (audit_B open 2)."],
)
for nm, code, s in [
    ("yupa", "YUPA", [1, 2, 3, 4]),
    ("sara", "SARA", [4, 5, 6, 7]),
    ("shakti", "SHAKTI", [7, 8, 9, 10]),
    ("danda", "DANDA", [10, 11, 12, 1]),
]:
    akriti(nm, code, [s], "BPHS 35.13; BJ 12.7")
for nm, code, s in [
    ("nauka", "NAUKA", [1, 2, 3, 4, 5, 6, 7]),
    ("koota", "KOOTA", [4, 5, 6, 7, 8, 9, 10]),
    ("chatra", "CHATRA", [7, 8, 9, 10, 11, 12, 1]),
    ("chapa", "CHAPA", [10, 11, 12, 1, 2, 3, 4]),
]:
    akriti(
        nm,
        code,
        [s],
        'BPHS 35.14 (Santhanam: seven continuous houses); Raman "without a break"',
    )
akriti(
    "kuta yoga",
    "KUTA",
    [[4, 5, 6, 7, 8, 9, 10]],
    "alias of Koota, BPHS 35.14",
    status="ALIAS of Koota (DEFINED T0)",
    method='was wrong-dispatch "kuta"≠"koota" (audit_B)',
)
starts = [2, 3, 5, 6, 8, 9, 11, 12]
akriti(
    "ardhachandra",
    "ARDHACHANDRA",
    [[((s - 1 + i) % 12) + 1 for i in range(7)] for s in starts],
    "BJ 12.8 अर्धचन्द्रस्तु नावाद्यैः…; Raman lists 8 variants; BPHS 35.5 names, 35.40 effects, no defining verse found",
    extra_ev=[("BPHS defining verse", "no source", "audit_B key verses")],
)
akriti(
    "chakra",
    "CHAKRA",
    [[1, 3, 5, 7, 9, 11]],
    "BPHS 35.15; BJ 12.9",
    alts=[
        (
            "chakra_variant",
            '"from_lagna"',
            '"odd_signs": six odd rasis Aries, Gemini… (HS 19)',
            "audit_B addendum — T4",
        )
    ],
)
akriti("samudra", "SAMUDRA", [[2, 4, 6, 8, 10, 12]], "BPHS 35.15; BJ 12.9")

# Vajra / Yava
for nm, code, first, second, stat in [
    (
        "vajra",
        "VAJRA",
        "benefic",
        "malefic",
        "DEFINED (T0); astronomically impossible under exclusive reading",
    ),
    (
        "vajra yoga (parashara)",
        "VAJRA_PARASHARA",
        "benefic",
        "malefic",
        "ALIAS of Vajra (was wrong-dispatch)",
    ),
    (
        "vajra yoga (saunaka)",
        "VAJRA_SAUNAKA",
        "benefic",
        "malefic",
        "ALIAS of Vajra; Saunaka source no source",
    ),
    (
        "yava",
        "YAVA",
        "malefic",
        "benefic",
        "DEFINED (T0); astronomically impossible under exclusive reading",
    ),
]:
    add(
        name=nm,
        status=stat,
        method="_check_vajra_yava (audit_B)",
        prims=["H", "IS_BENEFIC", "SEVEN_GRAHAS"],
        inputs=[LAG, G7],
        options=[
            (
                "vajra_yava_reading",
                '"exclusive": the '
                + first
                + "s occupy exactly {1,7} (both filled) and the "
                + second
                + "s exactly {4,10} (both filled)",
                '"presence": ≥1 '
                + first
                + " in 1 and in 7, ≥1 "
                + second
                + " in 4 and in 10 (PyJHora — software only)",
                "audit_B decision 7 — T1/T4",
            ),
            ("benefic_scheme", '"bphs_3_11"', '"static","garga_bj12_2"', "P3"),
        ],
        evidence=EV0
        + [
            (
                f"{first.capitalize()}s in 1 and 7, {second}s in 4 and 10"
                if code != "YAVA"
                else "Reverse of Vajra: malefics in 1/7, benefics in 4/10",
                "T0",
                "BPHS 35.11",
            ),
            (
                "Doubt the yoga can occur (Mercury/Venus never 4th from Sun)",
                "T0",
                "BJ 12.6 (audit_B addendum citation fix)",
            ),
        ]
        + (
            [("Brihat Saunaka source", "no source", "audit_B")]
            if "SAUNAKA" in code
            else []
        ),
        pseudo=f'''FUNCTION EVALUATE_{code}(chart, config, mode)
{GATE.format(c=code)}
    SET A TO SET OF H(p) FOR p WITH {"IS_BENEFIC(p)" if first == "benefic" else "NOT IS_BENEFIC(p)"}
    SET Bset TO SET OF H(p) FOR p WITH {"NOT IS_BENEFIC(p)" if first == "benefic" else "IS_BENEFIC(p)"}
    IF config.vajra_yava_reading = "presence" THEN
        IF {{1, 7}} IS SUBSET OF A AND {{4, 10}} IS SUBSET OF Bset THEN RETURN RESULT("FORMED", TRUE, "presence reading", "{code}.P2") END IF
        RETURN RESULT("NOT_FORMED", FALSE, (A, Bset), "{code}.P3")
    END IF
    IF A = {{1, 7}} AND Bset = {{4, 10}} THEN RETURN RESULT("FORMED", TRUE, "exclusive", "{code}.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, (A, Bset), "{code}.P3")
END FUNCTION
# Under the exclusive reading with standard ephemerides this never fires (Sun in a kendra square to Mercury/Venus is impossible). {NOCANC}''',
        paths=[
            (f"{code}.P0", "missing", "both", "INPUT_MISSING"),
            (f"{code}.P1", "exclusive sets match", "both", "FORMED"),
            (f"{code}.P2", "presence reading matches", "both", "FORMED (alt)"),
            (f"{code}.P3", "else", "both", "NOT_FORMED"),
        ],
        tests=[
            (
                "T1",
                "synthetic (non-physical) chart",
                "Lagna Aries; "
                + (
                    "Jupiter 0.0 Aries, Venus 180 Libra, Mercury 185 Libra (Sun not in Libra), Moon 10 Aries waxing; Sun 90 Cancer, Mars 95 Cancer, Saturn 270 Capricorn"
                    if first == "benefic"
                    else "Sun 0.0 Aries, Mars 180 Libra, Saturn 185 Libra; Jupiter 90 Cancer, Venus 270 Capricorn, Mercury 275 Capricorn, Moon 95 Cancer"
                ),
                "A={1,7}, B={4,10} (Moon waxing check: synthetic, assume elong in (0,180])",
                "FORMED P1",
                "same",
            ),
            (
                "T2",
                "physical chart",
                "any real ephemeris chart",
                "Mercury within 28°, Venus within 47° of Sun → cannot be square",
                "NOT_FORMED",
                "same",
            ),
            (
                "T3",
                "presence alt",
                "T1 plus Saturn moved to 30 Taurus, reading=presence"
                if first == "benefic"
                else "T1 plus Moon moved to 30 Taurus, presence",
                "exclusive fails, presence passes",
                "NOT_FORMED (default)",
                "same",
            ),
            (
                "T-MISS",
                "missing input",
                "Sun missing",
                "P0",
                "INPUT_MISSING",
                "INPUT_MISSING",
            ),
        ],
        gaps=[
            "Physically impossible under default reading — owner may accept (BJ 12.6 doubt) or pick presence."
        ]
        + (["Brihat Saunaka not found."] if "SAUNAKA" in code else [])
        + [NBQ],
    )

# Sankhya
SK = [
    ("veena yoga", "VEENA", 7, "Vallaki/Veena"),
    (None, "DAMINI", 6, "Dama/Damini"),
    ("pasha yoga", "PASHA", 5, "Pasha"),
    ("kedara yoga", "KEDARA", 4, "Kedara"),
    ("shoola yoga (nabhasa)", "SHOOLA_NABHASA", 3, "Shoola"),
    ("yuga yoga", "YUGA", 2, "Yuga"),
    ("gola", "GOLA", 1, "Gola"),
]
for nm, code, n, lab in SK:
    if nm is None:
        nm = "damini (dama) yoga — not in DB"
    add(
        name=nm,
        status="DEFINED (T0); precedence T0"
        + ("; MISSING from engine DB (audit_B)" if code == "DAMINI" else ""),
        method={
            "VEENA": "_check_vallaki (was wrong-dispatch)",
            "SHOOLA_NABHASA": "_check_soola (was wrong-dispatch)",
            "DAMINI": "_check_damini added, needs DB entry",
        }.get(code, "sankhya helper with precedence (audit_B)"),
        prims=["SIGN", "SEVEN_GRAHAS"],
        inputs=[G7, LAG],
        options=[
            (
                "sankhya_precedence",
                "TRUE: suppressed when any Dala or Akriti yoga forms",
                "FALSE (Saravali 21.19 silent; PyJHora)",
                "BJ 12.10; JP 7.173; PD 6.39-41; Raman (audit_B) — T0",
            ),
            (
                "include_ashraya_in_precedence",
                "FALSE",
                "TRUE (literal; then every 1-sign chart is Rajju/Musala/Nala and Gola is impossible)",
                "audit_B decision 6 — T4",
            ),
        ],
        evidence=EV0
        + [
            (
                f"{lab}: grahas occupy exactly {n} distinct sign(s)",
                "T0",
                "BPHS 35.16-17; BJ 12.10",
            ),
            (
                "only if no earlier Nabhasa yoga forms",
                "T0",
                'BPHS 35.16-17 "vihāyānyān"; BJ 12.10; JP 7.173; PD 6.39-41; Raman',
            ),
            (
                "Ashraya excluded from precedence check",
                "T4",
                "audit_B decision 6 / OPEN-B1",
            ),
        ],
        pseudo=f'''FUNCTION EVALUATE_{code}(chart, config, mode)
    IF ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "{code}.P0") END IF
    SET k TO COUNT(DISTINCT SIGN(lon_p) FOR p IN SEVEN_GRAHAS)
    IF k <> {n} THEN RETURN RESULT("NOT_FORMED", FALSE, k, "{code}.P1") END IF
    IF config.sankhya_precedence = TRUE THEN
        IF NOT PRESENT(lagna_lon) THEN RETURN RESULT("INPUT_MISSING", FALSE, "lagna_lon (precedence)", "{code}.P0p") END IF
        SET blockers TO ALL Dala/Akriti yogas (Maala, Sarpa, Gada, Sakata, Vihaga, Sringataka, Hala, Vajra, Yava, Kamala, Vapi, Yupa, Sara, Shakti, Danda, Nauka, Koota, Chatra, Chapa, Ardhachandra, Chakra, Samudra) FORMED in WITHOUT mode
        IF config.include_ashraya_in_precedence THEN ADD formed Rajju/Musala/Nala TO blockers END IF
        IF COUNT(blockers) > 0 THEN RETURN RESULT("SUPPRESSED_BY_PRECEDENCE", FALSE, blockers, "{code}.P2") END IF
    END IF
    RETURN RESULT("FORMED", TRUE, k, "{code}.P3")
END FUNCTION
# Precedence is part of the DEFINITION (BPHS 35.17), not a cancellation, so it applies in BOTH modes. {NOCANC}''',
        paths=[
            (f"{code}.P0/P0p", "missing", "both", "INPUT_MISSING"),
            (f"{code}.P1", f"distinct signs ≠ {n}", "both", "NOT_FORMED"),
            (
                f"{code}.P2",
                "a Dala/Akriti yoga formed",
                "both",
                "SUPPRESSED_BY_PRECEDENCE",
            ),
            (f"{code}.P3", "else", "both", "FORMED"),
        ],
        tests=[
            (
                "T1",
                "count",
                f"seven grahas in exactly {n} sign(s) not forming any Akriti/Dala",
                f"k={n}",
                "FORMED P3",
                "same",
            ),
            (
                "T2",
                "precedence",
                (
                    "all seven in Lagna (Aries)"
                    if n == 1
                    else "all in Lagna and 7th"
                    if n == 2
                    else "all in 1/5/9"
                    if n == 3
                    else "all in 1/4/7/10"
                    if n == 4
                    else "grahas filling exactly houses 1,3,5,7,9"
                    if n == 5
                    else "grahas filling 1,3,5,7,9,11 (Chakra)"
                    if n == 6
                    else "seven in houses 1–7 (Nauka)"
                ),
                (
                    "Gola: is any Akriti formed? Single sign = no two-house pattern under equality → FORMED"
                    if n == 1
                    else "Akriti formed (Sakata/Sringataka/Kamala/Chakra/Nauka) → suppressed"
                    if n in (2, 3, 4, 6, 7)
                    else "five houses 1,3,5,7,9: no Akriti matches under equality → FORMED"
                ),
                "FORMED" if n in (1, 5) else "SUPPRESSED_BY_PRECEDENCE",
                "same",
            ),
            (
                "T3",
                "sign cusp",
                "one graha at 29.9999 vs 30.0 of a sign",
                "30.0 adds a new distinct sign → k changes",
                "count-dependent",
                "same",
            ),
            (
                "T4",
                "0°/360",
                "two grahas at 359.9999 and 0.0",
                "different signs (11, 0)",
                "k counts both",
                "same",
            ),
            (
                "T5",
                "precedence off",
                "T2 with sankhya_precedence=FALSE",
                "no suppression",
                "FORMED",
                "same",
            ),
            (
                "T-MISS",
                "missing input",
                "Mars missing",
                "P0",
                "INPUT_MISSING",
                "INPUT_MISSING",
            ),
        ],
        gaps=(["Damini has no DB entry (audit_B open 5)."] if code == "DAMINI" else [])
        + ["Ashraya in precedence check — owner (OPEN-B1).", NBQ],
    )

# Subha
add(
    name="subha yoga",
    status="DEFINED (T0); mixed-Lagna case T4",
    method="_check_subha (audit_B)",
    prims=["H", "IS_BENEFIC", "IS_MALEFIC"],
    inputs=[LAG, G7],
    options=[
        (
            "subha_malefic_in_lagna_blocks",
            "FALSE",
            "TRUE (PyJHora requires unafflicted Lagna — software only)",
            "OPEN-B3 — T4",
        ),
        ("benefic_scheme", '"bphs_3_11"', '"static"', "P3"),
    ],
    evidence=[
        (
            "Benefic in Lagna, OR benefics in both 2nd and 12th",
            "T0",
            "BPHS 36.1 लग्ने शुभयुते योगः शुभः … व्ययस्वगैः शुभैः; JP 7.125 (audit_B)",
        ),
        ("mixed Lagna (benefic + malefic) undefined", "T4", 'JP "शुभाशुभाढ्ये" (OPEN-B3)'),
    ],
    pseudo="""FUNCTION EVALUATE_SUBHA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SUBHA.P0") END IF
    SET b1 TO EXISTS p WITH IS_BENEFIC(p) AND H(p) = 1
    SET b2 TO EXISTS p WITH IS_BENEFIC(p) AND H(p) = 2
    SET b12 TO EXISTS p WITH IS_BENEFIC(p) AND H(p) = 12
    SET m1 TO EXISTS p WITH IS_MALEFIC(p) AND H(p) = 1
    IF NOT (b1 OR (b2 AND b12)) THEN RETURN RESULT("NOT_FORMED", FALSE, (b1, b2, b12), "SUBHA.P1") END IF
    IF config.subha_malefic_in_lagna_blocks AND m1 THEN RETURN RESULT("NOT_FORMED", FALSE, "malefic in Lagna (alt)", "SUBHA.P2") END IF
    IF b1 THEN RETURN RESULT("FORMED", TRUE, "benefic in Lagna", "SUBHA.P3") END IF
    RETURN RESULT("FORMED", TRUE, "benefics in 2 and 12", "SUBHA.P4")
END FUNCTION""",
    paths=[
        ("SUBHA.P0", "missing", "both", "INPUT_MISSING"),
        ("SUBHA.P1", "neither branch", "both", "NOT_FORMED"),
        ("SUBHA.P2", "option AND malefic in Lagna", "both", "NOT_FORMED"),
        ("SUBHA.P3", "benefic in Lagna", "both", "FORMED"),
        ("SUBHA.P4", "benefics in 2 and 12", "both", "FORMED"),
    ],
    tests=[
        (
            "T1",
            "0°/360",
            "Lagna 359.9 Pisces; Venus 0.0 Aries (2nd); Jupiter 300 Aquarius (12th)",
            "b2,b12",
            "FORMED P4",
            "same",
        ),
        (
            "T2",
            "waning Moon",
            "Lagna Aries; only Moon in Lagna, elong 200",
            "Moon malefic",
            "NOT_FORMED",
            "same",
        ),
        (
            "T3",
            "mixed Lagna",
            "Jupiter and Saturn in Lagna",
            "default FORMED P3; option → P2",
            "FORMED P3",
            "same",
        ),
        (
            "T4",
            "Mercury+Rahu",
            "Mercury in Lagna with Rahu",
            "Mercury malefic (BPHS 3.11 joined krura)",
            "NOT_FORMED",
            "same",
        ),
        (
            "T-MISS",
            "missing input",
            "Jupiter missing",
            "P0",
            "INPUT_MISSING",
            "INPUT_MISSING",
        ),
    ],
    gaps=["OPEN-B3 mixed Lagna.", NBQ],
)

add(
    name="shoola yoga (arishta)",
    status="NO SOURCE (Unverifiable) — every text treats Shoola only as the 3-sign Sankhya yoga",
    method="DB: malefics incl. nodes in 6, 8 and 12 (audit_B)",
    prims=["H", "IS_MALEFIC"],
    inputs=[LAG, G7, ("lon_rahu, lon_ketu", "DB rule", "INPUT_MISSING")],
    options=[
        (
            "allow_unsourced_rules",
            "FALSE → NOT_EVALUABLE_NO_SOURCE",
            "TRUE → evaluate DB rule as T3",
            "owner",
        )
    ],
    evidence=[
        (
            "DB: malefics (incl. nodes) in each of 6, 8, 12",
            "T3 (no source)",
            "audit_B per-yoga table",
        ),
        (
            "Classical source",
            "no source",
            "audit_B addendum: Manasagari ch.4 has no Shoola; all texts give Shoola only as Sankhya",
        ),
    ],
    pseudo="""FUNCTION EVALUATE_SHOOLA_ARISHTA(chart, config, mode)
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "no classical source", "SHOOLA_A.P0") END IF
    IF NOT PRESENT(lagna_lon) OR ANY needed planet NOT PRESENT THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SHOOLA_A.P1") END IF
    IF ALL h IN {6, 8, 12} HAVE EXISTS q WITH IS_MALEFIC(q) AND H(q) = h THEN RETURN RESULT("FORMED", TRUE, "DB rule T3", "SHOOLA_A.P2") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "SHOOLA_A.P3")
END FUNCTION""",
    paths=[
        ("SHOOLA_A.P0", "default", "both", "NOT_EVALUABLE_NO_SOURCE"),
        ("SHOOLA_A.P1", "missing", "both", "INPUT_MISSING"),
        ("SHOOLA_A.P2", "DB rule", "both", "FORMED (T3)"),
        ("SHOOLA_A.P3", "else", "both", "NOT_FORMED"),
    ],
    tests=[
        ("T1", "default", "any", "P0", "NOT_EVALUABLE_NO_SOURCE", "same"),
        (
            "T2",
            "allow",
            "Lagna Aries; Saturn 160 Virgo, Mars 220 Scorpio, Rahu 350 Pisces",
            "all three",
            "FORMED",
            "same",
        ),
        (
            "T3",
            "missing",
            "allow; Rahu missing",
            "P1",
            "INPUT_MISSING",
            "INPUT_MISSING",
        ),
    ],
    gaps=["Owner: supply a source or drop (audit_B open 4)."],
)
