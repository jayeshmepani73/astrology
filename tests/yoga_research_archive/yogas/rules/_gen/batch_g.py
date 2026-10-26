from common import (
    G7,
    LAG,
    MOON_OPT,
    NOD,
    SHB,
    STRONG_OPT,
    unv,
    yoga_rule,
)

Y_ = []
A = Y_.append
BH = """    IF mode = "WITH" THEN bh = GARGA_BHANGA(chart)                 # GH 20,21,22,24,25 (see below)
        IF bh NOT EMPTY THEN RETURN RESULT("FORMED_CANCELLED", FALSE, bh, "{c}.C") END IF END IF
"""
BHE = [
    (
        "Bhanga GH20 Jupiter in 1/4/7/10/5/9 (or lagna Sg/Pi/Cn)",
        "T0",
        "Garga Hora 20 (Santhanam)",
    ),
    (
        "GH21 Jup/Ven/Mer in kendra with sthana bala ≥ minimum",
        "T0",
        "GH 21; BPHS 27.34-35 (G-3); ALT dignity proxy",
    ),
    ("GH22 Saturn 1/3/6 in Li/Aq/Cp", "T0", "GH 22"),
    ("GH24 Sun Le/Ar in 6/11 aspected by friend", "T0 (house restriction T1)", "GH 24"),
    ("GH25 Rahu in lagna Ar/Ta/Cn aspected by benefic", "T0", "GH 25; Moon per P3"),
]


def garga_rule(name, code, need, body, ev, paths, tests, **k):
    return yoga_rule(
        name,
        "G",
        k.pop("status", "DEFINED (T0)"),
        code,
        need,
        body,
        ev,
        paths,
        tests,
        **k,
    )


def unsourced_garga(name, code, need, db, searched, body, tests, **k):
    return unv(name, "G", code, need, db, searched, body, tests, **k)


A(
    garga_rule(
        "Karakamsa-Guru Krishi Yoga",
        "KRISHI",
        "lagna_lon, D9 of AK, lon Jupiter",
        """    KK = D9SIGN(AK)                                                # AK per karaka_scheme (default 7, BPHS 32.1)
    j = D9SIGN(Jupiter) IF config.krishi_chart = "d9" ELSE SIGN(Jupiter)
    n = [9] IF config.krishi_reading = "ninth" ELSE [3,6]
    IF HOUSE_FROM(KK, j) IN n THEN RETURN RESULT("FORMED", TRUE, NONE, "KRISHI.F") END IF     # JS 1.2.66-67
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KRISHI.N")""",
        [
            ('Jupiter 9th from KK ("same")', "T0 (reading T1)", "JS 1.2.67 (siva.sh)"),
            ('ALT "same" = 3rd/6th continuing 1.2.66', "T1", "JS 1.2.66"),
            (
                "Planets read in navamsa around KK",
                "T1",
                "classical practice (audit_G #1)",
            ),
        ],
        [
            ("KRISHI.F", "Jupiter in n from KK", "both", "FORMED"),
            ("KRISHI.N", "else", "both", "NOT_FORMED"),
        ],
        [
            ("T1", "formed", "KK Ar; Jupiter D9 Sg", "9th", "FORMED", "FORMED"),
            (
                "T2",
                "reading",
                "Jupiter D9 Ge (3rd); reading 3_6",
                "default N, ALT F",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        inputs=[LAG, G7, ("D9 signs", "KK", "INPUT_MISSING")],
        options=[
            ("krishi_chart", '"d9" (changed from engine D1)', '"d1"', "T1"),
            ("krishi_reading", '"ninth"', '"3_6"', "T1"),
            ("karaka_scheme", "7", "7_rahu_on_tie, 8", "BPHS 32.1"),
        ],
        prims=["P1", "P8"],
    )
)
A(
    garga_rule(
        "Upapada Yoga",
        "UPAPADA",
        "lagna_lon, lon of 7 grahas",
        """    UL = ARUDHA(12)                                               # P10; BPHS 29.1-7
    b = EXISTS benefic (Jupiter, Venus, Mercury; Moon per P3) occupying UL or RASI_ASPECTS UL     # DB rule on JS 1.4.3 basis
    IF b THEN RETURN RESULT("FORMED", TRUE, [malefic_affliction (Sun excluded, JS 1.4.2), benefic_protection (JS 1.4.3)], "UPAPADA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "UPAPADA.N")""",
        [
            ("UL = arudha of 12th", "T0", "BPHS 29.1-7; JUS 1.4.1"),
            (
                'Benefic on UL = "yoga"',
                "T2 (named yoga is DB)",
                "JUS 1.4.1-3 (KVA); Raman Studies in Jaimini",
            ),
            ("Rasi drishti", "T0", "JS 1.1"),
        ],
        [
            ("UPAPADA.F", "benefic on UL", "both", "FORMED"),
            ("UPAPADA.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Lagna Ar; L12 Jupiter in Pi → pada falls in the 12th itself → 10th from it = Sg; Ve in Sg",
                "UL Sg occupied by Venus",
                "FORMED",
                "FORMED",
            )
        ],
        options=[
            MOON_OPT,
            ("arudha_dual_lord", '"stronger"', '"primary"', "BPHS 29.6-7"),
        ],
        prims=["P1", "P3", "P10", "P8"],
    )
)
A(
    garga_rule(
        "Vahan Yoga (Jaimini)",
        "VAHAN",
        "lagna_lon, D9 of AK, lon of 9 grahas",
        """    KK = D9SIGN(AK); h4 = KK + 3
    pr = ((Moon occupies or RASI_ASPECTS h4) AND (Venus occupies or RASI_ASPECTS h4)) OR EXISTS exalted planet in h4      # JS ~1.2.45-50; BPHS Karakamsa 33-35
    IF config.vahan_reading = "db_or" THEN pr = Moon OR Venus in h4 END IF
    IF pr THEN RETURN RESULT("FORMED", TRUE, material(Ra/Sa stone; Ma/Ke brick; Ju wood; Su grass), "VAHAN.F") END IF   # malefics modify, never cancel
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "VAHAN.N")""",
        [
            (
                "Moon AND Venus (occupy/aspect) or exalted planet in 4th from KK",
                "T0",
                "JS 4th-from-KK sutras (Rao numbering, sutra no. UNVERIFIED); BPHS Karakamsa 33-35",
            ),
            ("Topic is residence (prasada), not vehicle", "T0", "same"),
            ("Malefics change material, not cancel", "T0", "same"),
            ("Exaltation by D1 dignity", "T1", "text silent"),
            ('DB "OR" reading; malefic cancellation', "T3", "engine DB"),
        ],
        [
            ("VAHAN.F", "prasada rule", "both", "FORMED"),
            ("VAHAN.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "KK Ar; h4 Cn; Moon in Cn; Venus in Cp (movable Cp rasi-aspects Ta, Le, Sc, not Cn); Jupiter in Cn (exalted)",
                "Moon+Venus branch fails; exalted-planet branch true",
                "FORMED",
                "FORMED",
            )
        ],
        inputs=[LAG, G7, NOD, ("D9 signs", "KK", "INPUT_MISSING")],
        options=[("vahan_reading", '"prasada" (JS/BPHS)', '"db_or"', "T3 alt")],
        prims=["P1", "P8"],
        gaps=[
            "Vehicle (yana) sutra belongs to Arudha pada (JS 1.3), number UNVERIFIED; not built."
        ],
    )
)
A(
    unsourced_garga(
        "Dharma-Karma Yoga (Saptarishi)",
        "DKSAP",
        "lagna_lon, lon of 9 grahas",
        'Rahu in 2nd (Taurus) + Mercury & Jupiter in 11th + Saturn in 5th (Saptarishi Nadi, "Jatakam 36")',
        "Saptarishi Nadi located (MGOS) but not read",
        """    IF SIGN(lagna)=Aries AND SIGN(Rahu)=Taurus AND H(Mercury)=11 AND H(Jupiter)=11 AND H(Saturn)=5 THEN RETURN RESULT("FORMED", TRUE, NONE, "DKSAP.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "DKSAP.N")""",
        [
            (
                "T1",
                "allow TRUE",
                "Lagna Ar; Ra Ta; Me, Ju Aq; Sa Le",
                "all",
                "FORMED",
                "FORMED",
            )
        ],
        inputs=[LAG, G7, NOD],
    )
)
A(
    unsourced_garga(
        "Dharma-Karmadhipati Yoga (Bhrigu)",
        "DKBH",
        "lon Jupiter/Saturn",
        "Jupiter + Saturn conjunction, opposition or mutual aspect (BNN)",
        "R.G. Rao BNN full-text grep: no named yoga",
        """    IF JOINED(Jupiter,Saturn) OR HOUSE_FROM(Jupiter,Saturn)=7 OR (ASPECTS(Jupiter,H(Saturn)) AND ASPECTS(Saturn,H(Jupiter))) THEN RETURN RESULT("FORMED", TRUE, NONE, "DKBH.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "DKBH.N")""",
        [("T1", "allow TRUE", "Ju Ar, Sa Li", "opposition", "FORMED", "FORMED")],
    )
)
A(
    unsourced_garga(
        "Kantaka Yoga (Nadi)",
        "KANTAKA",
        "lon Mars/Ketu",
        "Mars + Ketu in the same sign (Tamil mullu)",
        "BNN worked charts only; Chandra Kala Nadi Mars-Ketu section unread",
        """    IF SIGN(Mars) = SIGN(Ketu) THEN RETURN RESULT("FORMED", TRUE, NONE, "KANTAKA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KANTAKA.N")""",
        [("T1", "allow TRUE", "Ma 100, Ke 115", "same sign", "FORMED", "FORMED")],
        inputs=[G7, NOD],
    )
)
A(
    garga_rule(
        "Saraswati Yoga (Nadi)",
        "SARASWATI",
        "lagna_lon, lon Jupiter/Venus/Mercury, shadbala",
        """    IF ANY p IN [Jupiter,Venus,Mercury] with H(p) NOT IN [1,2,4,5,7,9,10] THEN RETURN RESULT("NOT_FORMED", FALSE, p, "SARASWATI.N") END IF   # PD 6.26
    IF DIGNITY(Jupiter) NOT IN [exalted, MT, own, friend, great friend] THEN RETURN RESULT("NOT_FORMED", FALSE, "Jupiter dignity", "SARASWATI.N2") END IF
    IF NOT STRONG(Jupiter) THEN RETURN RESULT("NOT_FORMED", FALSE, "Jupiter weak", "SARASWATI.N3") END IF
    RETURN RESULT("FORMED", TRUE, NONE, "SARASWATI.F")""",
        [
            (
                "Jup, Ven, Mer each in kendra, kona or 2nd",
                "T0",
                "PD 6.26-27 (library grep: only PD)",
            ),
            ("Jupiter own/exalted/friend", "T0", "PD 6.26"),
            (
                "Jupiter strong: sthana ≥165 (audit_G) — here STRONG per q09",
                "T0",
                "BPHS 27.32-35",
            ),
            ('BNN "linked" form', "T3", "unverifiable"),
        ],
        [
            ("SARASWATI.N", "placement fails", "both", "NOT_FORMED"),
            ("SARASWATI.N2", "dignity fails", "both", "NOT_FORMED"),
            ("SARASWATI.N3", "weak", "both", "NOT_FORMED"),
            ("SARASWATI.F", "else", "both", "FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Lagna Cn; Ju Cn (H1 exalted, strong); Ve Sc (H5); Me Le (H2)",
                "all",
                "FORMED",
                "FORMED",
            ),
            ("T2", "placement", "Me Ge (H12)", "N", "NOT_FORMED", "NOT_FORMED"),
        ],
        inputs=[LAG, G7, SHB],
        options=[
            STRONG_OPT,
            (
                "saraswati_strength",
                '"shadbala" (q09)',
                '"sthana_165" (audit_G), "dignity_proxy"',
                "T0/T3",
            ),
        ],
        prims=["P1", "P2", "STRONG(q09)", "P8"],
    )
)
A(
    unsourced_garga(
        "Suki Nadi Yoga",
        "SUKI",
        "lagna_lon, lon Venus/Saturn/nodes",
        "Venus in lagna + Saturn aspects it + Rahu/Ketu axis involved (Shuka Nadi)",
        "Suka Nadi not found",
        """    IF H(Venus)=1 AND ASPECTS(Saturn,1) AND (H(Rahu) IN [1,7]) THEN RETURN RESULT("FORMED", TRUE, NONE, "SUKI.F") END IF     # "axis involved" read as 1/7 (T3)
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "SUKI.N")""",
        [
            (
                "T1",
                "allow TRUE",
                "Lagna Ar; Ve Ar; Sa Li; Ra Ar",
                "all",
                "FORMED",
                "FORMED",
            )
        ],
        inputs=[LAG, G7, NOD],
    )
)
A(
    garga_rule(
        "Arishta Yoga (Garga - Mars/Jupiter Exchange)",
        "GMJ",
        "lon Mars/Jupiter, lagna_lon, bhanga inputs",
        """    IF NOT (LORD_OF_SIGN(SIGN(Mars)) = Jupiter AND LORD_OF_SIGN(SIGN(Jupiter)) = Mars) THEN RETURN RESULT("NOT_FORMED", FALSE, NONE, "GMJ.N") END IF   # GH 6
"""
        + BH.format(c="GMJ")
        + """    RETURN RESULT("FORMED", TRUE, "death at 12", "GMJ.F")""",
        [
            (
                "Mars-Jupiter sign exchange → death at 12",
                "T0",
                "Garga Hora 6 (Santhanam)",
            ),
            ("Taurus lagna stronger", "T2", "Santhanam note"),
        ]
        + BHE,
        [
            ("GMJ.N", "no exchange", "both", "NOT_FORMED"),
            ("GMJ.C", "bhanga", "WITH", "FORMED_CANCELLED"),
            ("GMJ.F", "else", "both", "FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Lagna Ta; Ma Sg (H8), Ju Sc (H7: kendra → GH20 bhanga)",
                "exchange; GH20",
                "FORMED",
                "FORMED_CANCELLED",
            ),
            (
                "T2",
                "no bhanga",
                "Lagna Ge; Ma Pi (H10), Ju Ar (H11); Venus, Mercury not in kendra with strength; Saturn, Sun, Rahu clauses false",
                "exchange, no bhanga",
                "FORMED",
                "FORMED",
            ),
        ],
        inputs=[LAG, G7, NOD, ("sthana bala", "GH21", "INPUT_MISSING")],
        options=[("strength_mode", '"sthana_bphs27"', '"dignity_proxy"', "G-3")],
        prims=["P1", "P4.1", "P8"],
    )
)
A(
    garga_rule(
        "Arishta Yoga (Garga - Rahu/Moon)",
        "GRM",
        "lagna_lon, lon Rahu/Moon",
        """    r = []
    r.add("GH8 ≤20 days" IF H(Rahu)=1 AND H(Moon) IN [6,9])
    r.add("GH9 ≤20 days" + (mother_excepted IF H(Moon)≠4) IF H(Rahu)=4 AND H(Moon) IN [1,4,7,10])
    r.add("GH10 10th year" IF H(Rahu)=7 AND H(Moon)=1)
    r.add("GH18 instant" IF (H(Rahu)=1 AND H(Moon)=7) OR (H(Rahu)=8 AND H(Moon)=2))        # Moon's 7th aspect only
    r.add("GH14 disease" IF (H(Rahu)=1 AND H(Moon)=6) OR (H(Rahu)=6 AND H(Moon)=6))
    IF r EMPTY THEN RETURN RESULT("NOT_FORMED", FALSE, "bare conjunction is not a rule", "GRM.N") END IF
"""
        + BH.format(c="GRM")
        + """    RETURN RESULT("FORMED", TRUE, r, "GRM.F")""",
        [
            ("GH 8, 9, 10, 18, 14", "T0", "Garga Hora (Santhanam numbering)"),
            (
                "Aspect = graha drishti (Moon 7th)",
                "T1",
                "BPHS 26; ALT rasi drishti not adopted",
            ),
            ("Bare Rahu-Moon conjunction", "no source", "DB rule rejected"),
        ]
        + BHE,
        [
            ("GRM.N", "no sutra", "both", "NOT_FORMED"),
            ("GRM.C", "bhanga", "WITH", "FORMED_CANCELLED"),
            ("GRM.F", "else", "both", "FORMED"),
        ],
        [
            (
                "T1",
                "GH8",
                "Lagna Ar; Ra Ar; Mo Vi (H6); Jupiter H2, no other bhanga",
                "GH8 and GH14 (both list)",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "conjunction only",
                "Ra, Mo both H3",
                "none",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        inputs=[LAG, G7, NOD],
        prims=["P1", "P4.1", "P8"],
    )
)
A(
    garga_rule(
        "Chatra Yoga (Garga)",
        "GCHATRA",
        "lagna_lon, lon of 7 grahas",
        """    ps = 7 grahas + ([Rahu,Ketu] IF config.chatra_include_nodes)
    IF ALL p IN ps: H(p) IN [1,2,7,12] AND (NOT config.chatra_all_occupied OR each of 1,2,7,12 occupied) THEN RETURN RESULT("FORMED", TRUE, NONE, "GCHATRA.F") END IF     # GH 32
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GCHATRA.N")""",
        [
            (
                "All planets in 7, 12, 2, 1",
                "T0",
                "Garga Hora 32 (Santhanam; astrojyoti 30)",
            ),
            ('"Planets" = 7 grahas', "T1", "G-4"),
            ("All four occupied", "no source", "ALT"),
        ],
        [
            ("GCHATRA.F", "rule", "both", "FORMED"),
            ("GCHATRA.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Lagna Ar; grahas in Ar, Ta, Li, Pi only; Ra Ge",
                "nodes excluded",
                "FORMED",
                "FORMED",
            )
        ],
        options=[
            ("chatra_include_nodes", "FALSE", "TRUE", "G-4"),
            ("chatra_all_occupied", "FALSE", "TRUE", "no source"),
        ],
    )
)
A(
    garga_rule(
        "Dhana Yoga (Garga - Saturn/Mars/Moon/Sun)",
        "GDHANA",
        "lagna_lon, lon Saturn/Mars/Moon/Sun",
        """    IF SIGN(Saturn)=Aquarius AND SIGN(Mars)=Capricorn AND SIGN(Moon)=Aries AND H(Sun)=2 THEN RETURN RESULT("FORMED", TRUE, NONE, "GDHANA.F") END IF   # GH 52
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GDHANA.N")""",
        [("Sa Aq, Ma Cp, Mo Ar, Sun 2nd", "T0", "Garga Hora 52")],
        [
            ("GDHANA.F", "all", "both", "FORMED"),
            ("GDHANA.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Lagna Cp; Sa Aq, Ma Cp, Mo Ar, Su Aq (H2)",
                "all",
                "FORMED",
                "FORMED",
            )
        ],
    )
)
A(
    garga_rule(
        "Garga Mula Raja Yoga",
        "GMULA",
        "lagna_lon, lon of 7 grahas",
        """    IF H(Saturn)=1 AND H(Moon)=1 AND H(Sun) IN [5,9] AND H(Jupiter) IN [5,9] AND H(Mars)=10 THEN RETURN RESULT("FORMED", TRUE, NONE, "GMULA.F") END IF   # GH 26
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GMULA.N")""",
        [
            (
                "Sa+Mo in lagna; Sun, Jupiter in trines; Mars 10th",
                "T0",
                "Garga Hora 26 (astrojyoti 24)",
            ),
            ("Sun and Jupiter may share a trine", "T1", "text ambiguous"),
        ],
        [
            ("GMULA.F", "all", "both", "FORMED"),
            ("GMULA.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Lagna Ar; Sa, Mo Ar; Su Le; Ju Sg; Ma Cp",
                "all",
                "FORMED",
                "FORMED",
            )
        ],
    )
)
for nm, code, jh, vh, cit in (
    ("Rajayoga (Garga - Jupiter Lagna, Venus 12th)", "GJV12", 1, 12, "GH 55"),
    ("Rajayoga (Garga - Jupiter in 8th, Venus in 3rd)", "GJ8V3", 8, 3, "GH 56"),
):
    A(
        garga_rule(
            nm,
            code,
            "lagna_lon, lon of 7 grahas",
            f'''    IF NOT (H(Jupiter)={jh} AND H(Venus)={vh}) THEN RETURN RESULT("NOT_FORMED", FALSE, NONE, "{code}.N0") END IF
    span = (lon Jupiter - lon Venus) mod 360
    IF ALL p IN [Sun,Moon,Mars,Mercury,Saturn]: 0 < (lon p - lon Venus) mod 360 < span THEN RETURN RESULT("FORMED", TRUE, NONE, "{code}.F") END IF   # Santhanam note
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "{code}.N")''',
            [
                (
                    f"Jupiter H{jh}, Venus H{vh}, others between",
                    "T0",
                    f"Garga Hora {cit[3:]} (Santhanam)",
                ),
                ('"Between" = zodiacal arc Venus→Jupiter', "T2", "Santhanam note"),
                ("Nodes excluded", "T1", "7 grahas"),
            ],
            [
                (f"{code}.N0", "placements fail", "both", "NOT_FORMED"),
                (f"{code}.F", "all between", "both", "FORMED"),
                (f"{code}.N", "someone outside", "both", "NOT_FORMED"),
            ],
            [
                (
                    "T1",
                    "formed",
                    f"Lagna Ar; Ve {(vh - 1) * 30 + 5}, Ju {(jh - 1) * 30 + 20}; others inside the arc",
                    "all inside",
                    "FORMED",
                    "FORMED",
                ),
                (
                    "T2",
                    "outside",
                    "one planet 1° behind Venus",
                    "N",
                    "NOT_FORMED",
                    "NOT_FORMED",
                ),
            ],
        )
    )
A(
    garga_rule(
        "Rajayoga (Garga - Libra Lagna Specific)",
        "GLIBRA",
        "lagna_lon, lon of 7 grahas",
        """    IF SIGN(lagna)=Libra AND SIGN(Saturn)=Libra AND SIGN(Jupiter)=Taurus AND SIGN(Moon)=Gemini AND SIGN(Mars)=Capricorn AND SIGN(Venus)=Leo AND SIGN(Mercury)=Virgo AND SIGN(Sun)=Virgo
        THEN RETURN RESULT("FORMED", TRUE, "balarishta flag: 8th or 12th year (GH 59)", "GLIBRA.F") END IF     # GH 57-58
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GLIBRA.N")""",
        [
            ("All 8 placements", "T0", "Garga Hora 57-58"),
            ("Balarishta flag", "T0", "GH 59"),
            ("DB rule (Libra + Moon/Mercury 9th)", "T3", "engine DB"),
        ],
        [
            ("GLIBRA.F", "all", "both", "FORMED"),
            ("GLIBRA.N", "else", "both", "NOT_FORMED"),
        ],
        [
            ("T1", "formed", "exact chart", "all", "FORMED", "FORMED"),
            ("T2", "partial", "Saturn in Sc", "N", "NOT_FORMED", "NOT_FORMED"),
        ],
    )
)
A(
    garga_rule(
        "Rajayoga (Garga - Moon & Mercury in Gemini 9th)",
        "GMM9",
        "lagna_lon, lon Moon/Mercury",
        """    IF SIGN(Moon)=Gemini AND SIGN(Mercury)=Gemini AND H(Moon)=9 THEN RETURN RESULT("FORMED", TRUE, NONE, "GMM9.F") END IF   # GH 54(c)
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GMM9.N")""",
        [
            (
                "Moon+Mercury in Gemini as 9th (implies Libra lagna)",
                "T0",
                "Garga Hora 54(c)",
            )
        ],
        [
            ("GMM9.F", "rule", "both", "FORMED"),
            ("GMM9.N", "else", "both", "NOT_FORMED"),
        ],
        [("T1", "formed", "Lagna Li; Mo, Me Ge", "H9", "FORMED", "FORMED")],
    )
)
A(
    garga_rule(
        "Rajayoga (Garga - Moon/Saturn 2nd, Jupiter Aries)",
        "GMS2",
        "lagna_lon, lon of 9 grahas",
        """    IF H(Moon)=2 AND H(Saturn)=2 AND SIGN(Jupiter)=Aries AND H(Rahu)=10 AND H(Venus)=10 THEN RETURN RESULT("FORMED", TRUE, NONE, "GMS2.F") END IF   # GH 35
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GMS2.N")""",
        [
            ("Mo+Sa 2nd, Jupiter Aries, Rahu+Venus 10th", "T0", "Garga Hora 35"),
            ("DB fixed Libra lagna", "T3", "unsupported"),
        ],
        [("GMS2.F", "all", "both", "FORMED"), ("GMS2.N", "else", "both", "NOT_FORMED")],
        [
            (
                "T1",
                "formed",
                "Lagna Li; Mo, Sa Sc; Ju Ar; Ra, Ve Cn",
                "all",
                "FORMED",
                "FORMED",
            )
        ],
        inputs=[LAG, G7, NOD],
    )
)
A(
    garga_rule(
        "Rajayoga (Garga - Saturn 6th Libra)",
        "GS6L",
        "lagna_lon, lon Saturn",
        """    IF SIGN(Saturn)=Libra AND H(Saturn)=6 THEN RETURN RESULT("FORMED", TRUE, NONE, "GS6L.F") END IF     # GH 54(b)
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GS6L.N")""",
        [
            (
                "Saturn in Libra as 6th (Taurus lagna)",
                "T0",
                "Garga Hora 54(b); DB Taurus lagna is consistent",
            )
        ],
        [
            ("GS6L.F", "rule", "both", "FORMED"),
            ("GS6L.N", "else", "both", "NOT_FORMED"),
        ],
        [
            ("T1", "formed", "Lagna Ta; Sa Li", "H6", "FORMED", "FORMED"),
            ("T2", "not 6th", "Lagna Pi; Sa Li (H8)", "N", "NOT_FORMED", "NOT_FORMED"),
        ],
    )
)
A(
    garga_rule(
        "Rajayoga (Garga - Sun in 9th Leo)",
        "GSUN9",
        "lagna_lon, lon Sun",
        """    IF SIGN(Sun)=Leo AND H(Sun)=9 THEN RETURN RESULT("CONDITIONAL", FALSE, "GH 27 co-born arishta; royal only if a co-born survives", "GSUN9.K") END IF
    IF config.include_gh54a AND SIGN(Sun)=Leo AND H(Sun)=10 THEN RETURN RESULT("FORMED", TRUE, "GH 54(a)", "GSUN9.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GSUN9.N")""",
        [
            (
                "Sun in Leo 9th: co-born die; survivor becomes king",
                "T0",
                "Garga Hora 27",
            ),
            ("Sun in Leo 10th Rajayoga", "T0", "Garga Hora 54(a)"),
        ],
        [
            ("GSUN9.K", "GH27", "both", "CONDITIONAL"),
            ("GSUN9.F", "GH54a option", "both", "FORMED"),
            ("GSUN9.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "conditional",
                "Lagna Sg; Su Le",
                "H9",
                "CONDITIONAL",
                "CONDITIONAL",
            ),
            (
                "T2",
                "54a",
                "Lagna Sc; Su Le (H10); include_gh54a",
                "H10",
                "FORMED",
                "FORMED",
            ),
        ],
        options=[("include_gh54a", "TRUE", "FALSE", "audit_G #20")],
    )
)
A(
    garga_rule(
        "Rajayoga (Garga - Venus/Jupiter/Moon Pisces)",
        "GPISCES",
        "lon Venus/Jupiter/Moon",
        """    IF SIGN(Venus)=Pisces AND SIGN(Jupiter)=Pisces AND SIGN(Moon)=Pisces THEN RETURN RESULT("FORMED", TRUE, NONE, "GPISCES.F") END IF   # GH 2
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GPISCES.N")""",
        [("Ve+Ju+Mo in Pisces", "T0", "Garga Hora 2")],
        [
            ("GPISCES.F", "rule", "both", "FORMED"),
            ("GPISCES.N", "else", "both", "NOT_FORMED"),
        ],
        [
            ("T1", "formed", "Ve 340, Ju 345, Mo 359.9", "all Pi", "FORMED", "FORMED"),
            ("T2", "boundary", "Mo 0.0 (Aries)", "N", "NOT_FORMED", "NOT_FORMED"),
        ],
        inputs=[G7],
    )
)
A(
    garga_rule(
        "Shubha Yoga (Garga - Jiva Lagna)",
        "GSHUBHA",
        "lagna_lon, lon Jupiter/Mars/Venus/Sun",
        """    g63 = H(Mars)=7 AND H(Venus)=8 AND H(Sun)=9
    IF config.shubha_strict THEN g63 = H(Mars)=7 OR H(Venus)=8 OR H(Sun)=9 END IF
    IF H(Jupiter)=1 AND NOT g63 THEN RETURN RESULT("FORMED", TRUE, NONE, "GSHUBHA.F") END IF      # GH 64-65
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GSHUBHA.N")""",
        [
            ("Jupiter in lagna AND GH 63 yoga absent", "T0", "Garga Hora 63-65"),
            ("Strict (any member cancels)", "T1", "dead engine method"),
            ("Benefic conjunction", "T3", "DB, invented"),
        ],
        [
            ("GSHUBHA.F", "rule", "both", "FORMED"),
            ("GSHUBHA.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Lagna Ar; Ju Ar; Ma Li (H7) only",
                "full GH63 absent",
                "FORMED",
                "FORMED",
            )
        ],
        options=[("shubha_strict", "FALSE", "TRUE", "T1")],
    )
)
for nm, code, sun, cit in (
    ("Surya-Vyaya Daridra Yoga (Garga)", "GSVD", True, "GH 33b"),
    ("Vishesha Raja Yoga (Garga)", "GVISH", False, "GH 33a"),
):
    A(
        garga_rule(
            nm,
            code,
            "lagna_lon, lon Venus/Mercury/Sun, malefics",
            f'''    base = H(Venus)=1 AND H(Mercury)=12 AND EXISTS m IN [Mars,Saturn,Rahu,Ketu] (+ waning Moon IF config.moon_malefic) with H(m)=2
    IF base AND {"H(Sun)=12" if sun else "H(Sun)≠12"} THEN RETURN RESULT("FORMED", TRUE, "{"penury" if sun else "rajayoga"}", "{code}.F") END IF       # {cit}
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "{code}.N")''',
            [
                ("Venus lagna, Mercury 12th, malefic 2nd", "T0", "Garga Hora 33"),
                ("Sun in 12th → penury", "T0", "GH 33 second clause"),
                ("Waning Moon as malefic", "T1", "GH silent; P3"),
                ("0.0° longitude is present", "T0", "audit_G bug"),
            ],
            [
                (f"{code}.F", "rule", "both", "FORMED"),
                (f"{code}.N", "else", "both", "NOT_FORMED"),
            ],
            [
                (
                    "T1",
                    "base",
                    "Lagna Ar; Ve Ar; Me Pi; Sa Ta; Su " + ("Pi" if sun else "Aq"),
                    "base + Sun",
                    "FORMED",
                    "FORMED",
                ),
                (
                    "T2",
                    "Sun flips",
                    "Su " + ("Aq" if sun else "Pi"),
                    "N",
                    "NOT_FORMED",
                    "NOT_FORMED",
                ),
            ],
            inputs=[LAG, G7, NOD],
            options=[("moon_malefic", "FALSE", "TRUE (P3)", "T1")],
        )
    )
for nm, code in (("Deva Mani Yoga", "DEVAMANI"), ("Jayamangala Yoga", "JAYAM")):
    A(
        dict(
            name=nm,
            batch="G",
            status="NOT APPLICABLE — not natal (Asva Shastra horse markings)",
            method="see inventory.md",
            prims=["P8"],
            note=None,
            inputs=[LAG],
            options=[],
            evidence=[
                (
                    "DB source is Asva Shastra (horse whorls)",
                    "T0 (category fact)",
                    "audit_G #25-26",
                ),
                ("Engine natal rule", "no source", "—"),
            ],
            pseudo=f'FUNCTION EVALUATE_{code}(chart, config, mode)\n    RETURN RESULT("NOT_APPLICABLE", FALSE, "horse-marking yoga, not natal", "{code}.NA")\nEND FUNCTION',
            paths=[(f"{code}.NA", "always", "both", "NOT_APPLICABLE")],
            tests=[
                (
                    "T1",
                    "any",
                    "any chart",
                    "constant",
                    "NOT_APPLICABLE",
                    "NOT_APPLICABLE",
                )
            ],
            gaps=[
                "Recommend removing from natal DB; engine bug .get(l11, 0) → 0° Aries."
            ],
        )
    )
A(
    garga_rule(
        "Pushkala Yoga (Bharadvaja)",
        "PUSHKALA",
        "lagna_lon, lon of 7 grahas, shadbala",
        """    D = LORD_OF_SIGN(SIGN(Moon)); LL = LORD(1)
    IF config.pushkala_reading = "phaladeepika" THEN
        f = JOINED(D,LL) AND (H(D) IN [1,4,7,10] OR SIGN(D) is a GreatFriend (compound) sign for D) AND EXISTS STRONG p (benefic only IF pushkala_aspector="benefic") with ASPECTS(p,1)   # PD 6.19
    ELSE IF "hora_sara": f = JOINED(D,LL) AND H(D) IN kendra AND sign own/friendly AND ASPECTS(D,1) AND STRONG(D)      # HS 21.12
    ELSE IF "raman": f = JOINED(D,LL) AND (kendra OR adhimitra) AND ASPECTS(D,1) AND EXISTS STRONG p with H(p)=1     # Raman #26; raman_optional drops last
    IF f THEN RETURN RESULT("FORMED", TRUE, NONE, "PUSHKALA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "PUSHKALA.N")""",
        [
            (
                "Moon-sign lord (janmesha) with lagna lord, in kendra or adhimitra sign, strong planet aspects lagna",
                "T0",
                'PD 6.19 "janmeśe sahite vilagnapatinā … kaścid balavān" (G-8)',
            ),
            ("Strong", "T0", "q09"),
            ("ALTs", "T0/T2", "Hora Sara 21.12 (Santhanam); Raman 300 #26 (l.5020)"),
            ("Bharadvaja Hora", "no source", "not found"),
        ],
        [
            ("PUSHKALA.F", "reading true", "both", "FORMED"),
            ("PUSHKALA.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Lagna Ar; Mo Ta → D = Venus; Ve and Ma in Cn (H4); strong Jupiter in Li aspects H1",
                "all",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "old reading",
                "Mo with LL, but D elsewhere",
                "N",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        inputs=[LAG, G7, SHB],
        options=[
            (
                "pushkala_reading",
                '"phaladeepika"',
                '"hora_sara", "raman", "raman_optional"',
                "audit_G",
            ),
            (
                "pushkala_aspector",
                '"any" (kaścid balavān)',
                '"benefic" (Sastri tr.)',
                "T0/T2",
            ),
            STRONG_OPT,
        ],
        prims=["P1", "P4.1", "P6", "STRONG(q09)", "P8"],
    )
)
A(
    unsourced_garga(
        "Brihaspati Raja Yoga",
        "BRIHASPATI",
        "lagna_lon, lon Saturn/Moon",
        "Saturn in 10th AND Moon in 4th in Cancer/Capricorn",
        "no classical source found (audit_G #28)",
        """    IF H(Saturn)=10 AND H(Moon)=4 AND SIGN(Moon) IN [Cancer,Capricorn] THEN RETURN RESULT("FORMED", TRUE, NONE, "BRIHASPATI.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "BRIHASPATI.N")""",
        [("T1", "allow TRUE", "Lagna Ar; Sa Cp; Mo Cn", "all", "FORMED", "FORMED")],
    )
)
for nm, code, a, b in (
    ("Dhana-Karma Yoga", "KDHK", "Saturn", "Venus"),
    ("Dharma-Karma Yoga (Kashyapa)", "KDHM", "Saturn", "Jupiter"),
    ("Jivatma Yoga", "KJIV", "Sun", "Jupiter"),
    ("Karma-Klesha Yoga", "KKK", "Saturn", "Rahu"),
    ("Pitra-Dosha Yoga (Kashyapa)", "KPIT", "Sun", "Rahu"),
    ("Pitra-Matra Yoga", "KPM", "Sun", "Moon"),
):
    A(
        unsourced_garga(
            nm,
            code,
            f"lon {a}/{b}",
            f'{a} and {b} "planetary pair" (Kashyapa)',
            "Kashyapa Hora/Samhita not found (web, archive.org)",
            f'''    IF SIGN({a}) = SIGN({b}) OR (config.kashyapa_opposition AND HOUSE_FROM({a},{b}) = 7) THEN RETURN RESULT("FORMED", TRUE, NONE, "{code}.F") END IF   # uniform rule (audit_G)
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "{code}.N")''',
            [
                (
                    "T1",
                    "allow TRUE",
                    f"{a}, {b} same sign",
                    "conjunction",
                    "FORMED",
                    "FORMED",
                )
            ],
            inputs=[G7, NOD],
            gaps=[
                "Engine dhana-karma accepts opposition, others conjunction only; uniform kashyapa_opposition option (default FALSE)."
            ],
        )
    )
Y = Y_
