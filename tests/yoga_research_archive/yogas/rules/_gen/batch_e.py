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
A(
    yoga_rule(
        "Amitayu Yoga",
        "E",
        "DEFINED (T0)",
        "AMITAYU",
        "lagna_lon, lon Moon/Jupiter/Mercury/Venus/Sun/Mars/Saturn",
        """    f1 = SIGN(lagna) = Cancer                                   # BPHS 43.55
    f2 = H(Moon) = 1 AND H(Jupiter) = 1                         # BPHS 43.55
    f3 = H(Mercury) IN [1,4,7,10] AND H(Venus) IN [1,4,7,10]     # BPHS 43.55
    f4 = H(Sun) IN [3,6,11] AND H(Mars) IN [3,6,11] AND H(Saturn) IN [3,6,11]   # "other planets", BPHS 43.55
    IF f1 AND f2 AND f3 AND f4 THEN RETURN RESULT("FORMED", TRUE, "amita ayu", "AMITAYU.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, first_failed(f1,f2,f3,f4), "AMITAYU.N")""",
        [
            (
                "Cancer lagna; Moon+Jupiter in lagna; Mercury, Venus in kendras; other planets in 3/6/11",
                "T0",
                "BPHS 43.55 (audit_E_trees §1)",
            ),
            ("Nodes not tested", "T1", "verse silent"),
            ("No cancellation exists", "T0", "BPHS 43.55 silent"),
        ],
        [
            ("AMITAYU.F", "f1-f4 all true", "both", "FORMED"),
            ("AMITAYU.N", "any of f1-f4 false", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Lagna Cn 5; Mo 10, Ju 20 (Cn); Me 190 (Li=H4), Ve 280 (Cp=H7); Su 155 (Vi=H3), Ma 255 (Sg=H6), Sa 50 (Ta=H11)",
                "f1..f4 true",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "one malefic outside",
                "as T1 but Sa 100 (Cn=H1)",
                "f4 false",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
            (
                "T3",
                "wrong lagna",
                "Lagna Le 125, rest as T1",
                "f1 false",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
    )
)
A(
    yoga_rule(
        "Bhadra Dosha",
        "E",
        "DEFINED (T0)",
        "BHADRA",
        "lon_sun, lon_moon",
        """    k = KARANA_NUMBER(lon_moon - lon_sun)                       # P12
    IF IS_VISHTI(k) THEN                                         # k IN [8,15,22,29,36,43,50,57]; BPHS 85.1-2
        IF mode = "WITH" AND config.bhadra_jupiter_cancel = TRUE AND H(Jupiter) IN [1,4,7,10] THEN
            RETURN RESULT("FORMED_CANCELLED", FALSE, "Vishti; DB Jupiter cancel (T3)", "BHADRA.C") END IF
        RETURN RESULT("FORMED", TRUE, "Vishti karana", "BHADRA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, k, "BHADRA.N")""",
        [
            ("Birth in Vishti karana", "T0", "BPHS 85.1-2 (audit_E_trees §2)"),
            ("Good lagna/benefics do NOT nullify", "T0", "BPHS 85.1"),
            ("Jupiter cancellation", "T3 (no source)", "engine DB only"),
            ("Karana index", "T0", "P12, BPHS 85.1-2"),
        ],
        [
            ("BHADRA.F", "Vishti", "both (WITH if option off)", "FORMED"),
            (
                "BHADRA.C",
                "Vishti AND option on AND Jupiter in kendra",
                "WITH",
                "FORMED_CANCELLED",
            ),
            ("BHADRA.N", "not Vishti", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "vishti",
                "Su 0, Mo 45 (e=45 → k = floor(45/6)+1 = 8)",
                "k=8 Vishti",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "boundary",
                "Su 0, Mo 48 (k=9 Kaulava)",
                "not Vishti",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
            (
                "T3",
                "option",
                "T1 with bhadra_jupiter_cancel TRUE, Ju H4",
                "WITH cancels",
                "FORMED",
                "FORMED_CANCELLED",
            ),
        ],
        inputs=[("lon_sun, lon_moon", "karana", "INPUT_MISSING"), LAG],
        options=[
            (
                "bhadra_jupiter_cancel",
                "FALSE (BPHS 85.1 forbids nullification)",
                "TRUE (DB, T3)",
                "BPHS 85.1",
            )
        ],
        prims=["P12", "P8"],
    )
)
A(
    yoga_rule(
        "Daridra Yoga",
        "E",
        "DEFINED (T0)",
        "DARIDRA",
        "lagna_lon, lon of 9 grahas, d9 lagna, d9 Moon",
        """    M = [LORD(2), LORD(7)]                                       # marakas, BPHS 42
    c = []
    c.add("42.2" IF H(LORD(1))=12 AND H(LORD(12))=1 AND CONTACT(LORD(1) OR LORD(12), M))
    c.add("42.3" IF H(LORD(1))=6 AND H(LORD(6))=1 AND CONTACT(LORD(1) OR LORD(6), M))
    c.add("42.4" IF H(Ketu)=1 AND H(Moon)=1 AND H(LORD(1))=8 AND CONTACT(LORD(1), M))
    ripu = 6 IF config.daridra_42_5_ripu = "sixth" ELSE enemy-sign test (P6)
    c.add("42.5" IF H(LORD(1)) IN [6,8,12] AND JOINED_MALEFIC(LORD(1)) AND (L2 in ripu OR DEBILITATED(LORD(2))))
    c.add("42.6" IF JOINED(LORD(1), any of LORD(6),LORD(8),LORD(12)) AND (MALEFIC_ASPECT(LORD(1)) OR JOINED(LORD(1),Saturn) OR NOT BENEFIC_ASPECT(LORD(1))))
    c.add("42.7" IF H(LORD(5))=6 AND H(LORD(9))=12 AND ASPECTED_BY(LORD(5) OR LORD(9), M))
    c.add("42.8" IF exists malefic p NOT IN [LORD(9),LORD(10)] with H(p)=1 AND CONTACT(p, M))
    c.add("42.9" IF exists trika lord T in sign S AND H(LORD(S)) IN [6,8,12] AND MALEFIC_CONTACT(S))
    c.add("42.10" IF JOINED(LORD(D9SIGN(Moon)), M) OR H(LORD(D9SIGN(Moon))) IN [2,7])
    c.add("42.11" IF H(LORD(1)) IN [6,8,12] AND H(LORD(D9LAGNA)) IN [6,8,12] AND CONTACT(LORD(1) OR LORD(D9LAGNA), M))
    c.add("42.16" IF H(Mars)=2 AND H(Saturn)=2 AND NOT ASPECTS(Mercury, 2))
    c.add("42.17" IF H(Sun)=2 AND ASPECTS(Saturn, H(Sun)))
    IF c NOT EMPTY THEN RETURN RESULT("FORMED", TRUE, c, "DARIDRA.F") END IF      # no bhanga verse in ch.42
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "DARIDRA.N")""",
        [
            (
                "Clauses 42.2-42.11, 42.16, 42.17 (OR)",
                "T0",
                "BPHS 42.2-17 (audit_E_trees §3)",
            ),
            ("CONTACT = joined or graha-aspected", "T1", "P4.1"),
            ("42.5 ripu = 6th house", "T1", "audit_E §3; ALT enemy sign"),
            ("No bhanga", "T0", "ch.42 silent"),
            ("42.12-15 dasha statements not nodes", "T1", "audit_E"),
        ],
        [
            ("DARIDRA.F", "any clause true (clauses listed)", "both", "FORMED"),
            ("DARIDRA.N", "no clause true", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "42.17",
                "Lagna Ar 5; Su 40 (Ta=H2), Sa 250 (Sg=H9; Saturn aspects 3rd/7th/10th → H11, H3, H6)…",
                "Saturn from H9 aspects H11/H3/H6, not H2 → 42.17 false; place Sa 220 (Sc=H8): 7th = H2 → TRUE",
                "FORMED (Sa 220)",
                "FORMED",
            ),
            (
                "T2",
                "42.16 negated",
                "Lagna Ar; Ma 35, Sa 50 (Ta H2); Me 230 (Sc H8, 7th aspect = H2)",
                "Mercury aspects H2 → 42.16 false; no other clause",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        inputs=[
            LAG,
            G7,
            NOD,
            ("d9 lagna, d9 sign of Moon", "42.10, 42.11", "INPUT_MISSING"),
        ],
        options=[
            ("daridra_42_5_ripu", '"sixth"', '"enemy_sign"', "audit_E §3 — T1"),
            MOON_OPT,
        ],
        prims=["P1", "P2", "P3", "P4.1", "P6", "P8"],
    )
)
for nm, pl, code in (
    ("Goluka Pravrajya Yoga", "Moon", "GOLUKA"),
    ("Hamsa Pravrajya Yoga", "Jupiter", "HAMSA_PR"),
    ("Shakti Pravrajya Yoga", "Mars", "SHAKTI_PR"),
):  # q29: Vibhuka is a Gada form, defined in reconcile.py
    opt = [
        STRONG_OPT,
        (
            "pravrajya_kendra_trikona",
            "FALSE",
            "TRUE (group in kendra/trikona, JP 15.15; PD 27.8)",
            "T0 alt",
        ),
        (
            "pravrajya_war_mode",
            '"bphs_79_10"',
            '"bj_15_2" (defeated AND aspected)',
            "T0 alt",
        ),
        (
            "pravrajya_jataka_tattva",
            "FALSE",
            "TRUE (JT bhangas, OCR-garbled sutra nos.)",
            "T2",
        ),
    ]
    A(
        yoga_rule(
            nm,
            "E",
            "DEFINED (T0 rule; T3 label)",
            code,
            "lon of 7 grahas, shadbala",
            f'''    target = {pl}
    FOR EACH sign s: G = [p IN 7 grahas with SIGN(p)=s AND STRONG(p)]        # BPHS 79.2; BJ 15.1 order; q14
    pick s with COUNT(G) >= 4; IF none THEN RETURN RESULT("NOT_FORMED", FALSE, "no 4-strong group", "{code}.N0") END IF
    IF config.pravrajya_kendra_trikona AND H(s) NOT IN [1,4,5,7,9,10] THEN RETURN RESULT("NOT_FORMED", FALSE, "group not kendra/kona", "{code}.N1") END IF
    top = argmax shadbala over G                                  # BPHS 79.3; tie → multiple_orders (79.12-13)
    IF target NOT IN top THEN RETURN RESULT("NOT_FORMED", FALSE, top, "{code}.N2") END IF
    IF mode = "WITH" THEN
        IF COMBUST(target) THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "combust: devoted, uninitiated", "{code}.C1") END IF     # BPHS 79.4; BJ 15.2
        IF WAR_DEFEATED(target) AND (config.pravrajya_war_mode = "bphs_79_10" OR ASPECTED_BY_OTHERS(target)) THEN
            RETURN RESULT("FORMED_CANCELLED", FALSE, "defeated in war", "{code}.C2") END IF                                         # BPHS 79.10
    END IF
    RETURN RESULT("FORMED", TRUE, ORDER(target), "{code}.F")      # BPHS 79.2-3 order names''',
            [
                (
                    "≥4 strong grahas in one sign",
                    "T0",
                    "BPHS 79.2; BJ 15.1; Saravali 20.1",
                ),
                ("Type = strongest member", "T0", "BPHS 79.3"),
                (
                    f'Label "{nm.split()[0]}" ↔ {pl}',
                    "T3 (no source)",
                    "DB key only; audit_E pass 5 E-3",
                ),
                ("Combust strongest → not formed", "T0", "BPHS 79.4; BJ 15.2"),
                ("War-defeated → not formed", "T0", "BPHS 79.10; ALT BJ 15.2"),
                ("STRONG", "T0", "q09; BPHS 27.32-33"),
            ],
            [
                (f"{code}.N0", "no sign with ≥4 strong grahas", "both", "NOT_FORMED"),
                (f"{code}.N1", "kendra/kona option fails", "both", "NOT_FORMED"),
                (f"{code}.N2", "target not strongest", "both", "NOT_FORMED"),
                (f"{code}.C1", "target combust", "WITH", "FORMED_CANCELLED"),
                (f"{code}.C2", "target war-defeated", "WITH", "FORMED_CANCELLED"),
                (f"{code}.F", "else", "both", "FORMED"),
            ],
            [
                (
                    "T1",
                    "formed",
                    f"4 strong grahas in Sg incl. {pl} with the highest shadbala; {pl} not combust",
                    "gate, top, no cancel",
                    "FORMED",
                    "FORMED",
                ),
                (
                    "T2",
                    "combust",
                    f"as T1 but {pl} within its combustion orb (P5)",
                    "WITHOUT ignores; WITH C1",
                    "FORMED",
                    "FORMED_CANCELLED",
                ),
                (
                    "T3",
                    "three only",
                    "3 strong grahas in one sign",
                    "N0",
                    "NOT_FORMED",
                    "NOT_FORMED",
                ),
            ],
            inputs=[G7, SHB, ("combust/war flags", "WITH mode", "INPUT_MISSING")],
            options=opt,
            prims=["P1", "P5", "P8", "STRONG(q09)"],
            gaps=[
                "Name ↔ planet mapping is not textual (E-3); the order name (BPHS 79.2-3) is reported instead."
            ],
        )
    )
A(
    yoga_rule(
        "Gulika Dosha",
        "E",
        "DEFINED (T0)",
        "GULIKA",
        "lagna_lon, lon_gulika",
        """    hs = [1] IF config.gulika_houses = "1" ELSE [1,7]          # BPHS 25.62; ALT 25.68 / PD 25.12
    IF H(Gulika) IN hs THEN RETURN RESULT("FORMED", TRUE, H(Gulika) + "; PD 25.30 lord report", "GULIKA.F") END IF   # 10th favourable, 25.71
    RETURN RESULT("NOT_FORMED", FALSE, H(Gulika), "GULIKA.N")""",
        [
            ("Gulika in lagna adverse", "T0", "BPHS 25.62; PD 25.8"),
            ("10th favourable (excluded)", "T0", "BPHS 25.71"),
            ("7th adverse (option)", "T0", "BPHS 25.68; PD 25.12"),
            ("PD 25.30 lord strength: reported, not a bhanga", "T1", "audit_E pass 5"),
        ],
        [
            ("GULIKA.F", "Gulika in configured houses", "both", "FORMED"),
            ("GULIKA.N", "else", "both", "NOT_FORMED"),
        ],
        [
            ("T1", "lagna", "Lagna Ar 10, Gulika 20", "H1", "FORMED", "FORMED"),
            (
                "T2",
                "10th",
                "Gulika 280 (Cp=H10)",
                "excluded",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
            (
                "T3",
                "7th option",
                "Gulika 190, gulika_houses=1,7",
                "H7",
                "FORMED",
                "FORMED",
            ),
        ],
        inputs=[LAG, ("lon_gulika", "formation", "INPUT_MISSING")],
        options=[("gulika_houses", '"1"', '"1,7"', "BPHS 25.68 — T0 alt")],
        prims=["P1", "P8"],
    )
)
A(
    yoga_rule(
        "Muni Ayu Yoga",
        "E",
        "DEFINED (T0)",
        "MUNI",
        "lagna_lon, dashavarga signs of Jupiter/Mars/Saturn",
        """    cmp = "=" IF config.muni_varga_count = "exact" ELSE ">="
    f = H(Jupiter)=1 AND DV(Jupiter) cmp 5 AND DV(Mars) cmp 6 AND DV(Saturn) cmp 7        # BPHS 43.58; P13
    IF NOT f THEN RETURN RESULT("NOT_FORMED", FALSE, [DV(Jupiter),DV(Mars),DV(Saturn)], "MUNI.N") END IF
    IF mode = "WITH" AND ANY p IN [Jupiter,Mars,Saturn] (COMBUST(p) OR DEBILITATED(p)) THEN
        RETURN RESULT("FORMED_CANCELLED", FALSE, "combust/debilitated", "MUNI.C") END IF               # BPHS 6.53
    RETURN RESULT("FORMED", TRUE, "muni ayu", "MUNI.F")""",
        [
            (
                "Jupiter in lagna in Simhasana (5), Mars Paravata (6), Saturn Devaloka (7)",
                "T0",
                "BPHS 43.58; 6.45-47",
            ),
            ("Dashavarga counts", "T0", "P13 (BPHS Santhanam l.6681)"),
            ("Combust/debilitated spoils the varga yoga", "T0", "BPHS 6.53"),
        ],
        [
            ("MUNI.F", "counts met, no spoiler", "both", "FORMED"),
            ("MUNI.C", "counts met, a spoiler", "WITH", "FORMED_CANCELLED"),
            ("MUNI.N", "counts not met", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Ju H1 DV=5, Ma DV=6, Sa DV=7, none combust",
                "f true",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "exact vs at_least",
                "Ju DV=6",
                "exact fails; at_least passes",
                "NOT_FORMED (exact)",
                "NOT_FORMED (exact)",
            ),
            (
                "T3",
                "spoiler",
                "T1 with Ma debilitated in D1",
                "WITH cancels",
                "FORMED",
                "FORMED_CANCELLED",
            ),
        ],
        inputs=[LAG, ("D1/2/3/7/9/10/12/16/30/60 signs", "DV counts", "INPUT_MISSING")],
        options=[("muni_varga_count", '"exact"', '"at_least"', "audit_E §9 — T1")],
        prims=["P1", "P5", "P13", "P8"],
    )
)
for nm, h, code in (
    ("Nihsva Yoga", "2", "NIHSVA"),
    ("Mriti Yoga", "3", "MRITI"),
    ("Kuhu Yoga", "4", "KUHU"),
    ("Pamara Yoga", "5", "PAMARA"),
    ("Duskrti Yoga", "7", "DUSKRTI"),
    ("Nirbhagya Yoga", "9", "NIRBHAGYA"),
    ("Dur Yoga", "10", "DUR"),
    ("Daridra Yoga (Phaladeepika)", "11", "DARIDRA_PD"),
):
    A(
        yoga_rule(
            nm,
            "E",
            "DEFINED (T0)",
            code,
            "lagna_lon, lon of 9 grahas",
            f'''    h = {h}                                                       # PD 6.57 bhava list
    a = H(LORD(h)) IN [6,8,12]
    b = EXISTS malefic p (Sun,Mars,Saturn,Rahu,Ketu) with H(p) = h
    c = EXISTS p IN [Sun,Mars,Saturn] with ASPECTS(p, h)      # nodes only if config.node_aspects
    IF config.pd_bhava_mode = "lord_only" THEN b = FALSE; c = FALSE END IF
    IF a OR b OR c THEN RETURN RESULT("FORMED", TRUE, [a,b,c], "{code}.F") END IF      # no bhanga, PD 6.57-69
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "{code}.N")''',
            [
                (
                    f"Lord of H{h} in 6/8/12, or H{h} joined/aspected by malefic",
                    "T0",
                    "PD 6.57 (audit_E_trees §10-17)",
                ),
                ("OR (not AND) of the three", "T0", "PD 6.57 vā"),
                ("No cancellation", "T0", "PD 6.57-69 silent"),
                (
                    'Replaces DB "lord in dusthana" (DB = lord_only option)',
                    "T1",
                    "audit_E",
                ),
            ],
            [
                (f"{code}.F", "a OR b OR c", "both", "FORMED"),
                (f"{code}.N", "none", "both", "NOT_FORMED"),
            ],
            [
                (
                    "T1",
                    "lord only",
                    f"lord of H{h} in H8, H{h} empty and unaspected",
                    "a true",
                    "FORMED",
                    "FORMED",
                ),
                (
                    "T2",
                    "aspect only",
                    f"Saturn 3rd/7th/10th aspect on H{h}, lord well placed",
                    "c true; lord_only → N",
                    "FORMED",
                    "FORMED",
                ),
                (
                    "T3",
                    "clean",
                    "lord in kendra, no malefic contact",
                    "none",
                    "NOT_FORMED",
                    "NOT_FORMED",
                ),
            ],
            inputs=[LAG, G7, NOD],
            options=[
                (
                    "pd_bhava_mode",
                    '"full" (lord OR join OR aspect)',
                    '"lord_only" (DB)',
                    "PD 6.57",
                ),
                ("node_aspects", "FALSE", "TRUE (q19)", "T1"),
            ],
            prims=["P1", "P2", "P4.1", "P8"],
        )
    )
A(
    yoga_rule(
        "Jaimini Ayu Yoga",
        "E",
        "DEFINED (T0)",
        "JAYU",
        "lagna_lon, lon of 7 grahas, hora lagna",
        """    T(a,b) = table 43.36-38 on modalities of the two signs: mov+mov|fix+dual → LONG; mov+fix|dual+dual → MED; mov+dual|fix+fix → SHORT
    p1 = T(SIGN(LORD(1)), SIGN(LORD(8))); p2 = T(SIGN(Saturn), SIGN(Moon)); p3 = T(SIGN(lagna), SIGN(HL))
    IF H(Moon) IN [1,7] THEN r = p2                              # BPHS 43.40
    ELSE IF two of p1,p2,p3 equal THEN r = that ELSE r = p3       # 43.39
    IF config.jaimini_kakshya THEN r = r -1 step if Saturn yogahetu (exceptions 43.47); r = r +1 if Jupiter H1/H7 benefic-only (43.48-49) END IF
    IF r IN [LONG, BEYOND] THEN RETURN RESULT("FORMED", TRUE, r, "JAYU.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, r, "JAYU.N")""",
        [
            ("Three pairs and modality table", "T0", "BPHS 43.33-38"),
            ("Moon 1/7 → Saturn-Moon pair", "T0", "BPHS 43.40"),
            ("Majority / all differ → lagna-HL", "T0", "BPHS 43.39"),
            ("Kakshya shifts", "T0 (Saturn exception wording T1)", "BPHS 43.47-50"),
            ("Formed = long span", "T1", "yes/no convention (audit_E)"),
        ],
        [
            ("JAYU.F", "final r long or beyond", "both", "FORMED"),
            ("JAYU.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "majority",
                "p1 LONG, p2 LONG, p3 MED; Moon H3; kakshya off",
                "r=LONG",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "all differ",
                "p1 LONG, p2 SHORT, p3 MED",
                "r=MED",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
            (
                "T3",
                "Moon in 7",
                "p2 SHORT, p1=p3=LONG, Moon H7",
                "r=SHORT",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        inputs=[LAG, G7, ("hora lagna lon", "pair 3", "INPUT_MISSING")],
        options=[("jaimini_kakshya", "TRUE", "FALSE", "BPHS 43.47-50")],
        prims=["P1", "P8"],
    )
)
A(
    yoga_rule(
        "Jaimini Daridra Yoga",
        "E",
        "DEFINED (T0 partial; T3 branch b)",
        "JDAR",
        "lagna_lon, lon of 9 grahas, AL",
        """    AL = ARUDHA(1)                                                 # P10
    IF config.jaimini_daridra_mode = "bphs_29_32" THEN
        IF HOUSE_FROM(AL, ARUDHA(7)) IN [6,8,12] THEN RETURN RESULT("FORMED", TRUE, "A7 in 6/8/12 from AL", "JDAR.F2") END IF
        RETURN RESULT("NOT_FORMED", FALSE, NONE, "JDAR.N") END IF
    a = EXISTS p IN [Sun,Venus,Rahu,Mercury] with HOUSE_FROM(AL, p) = 12        # JUS 1.3.7, 1.3.9 (loss/expense)
    b = config.allow_unsourced_rules AND kendra lords from karakamsa debilitated or in 6/8/12   # NO SOURCE
    IF a OR b THEN RETURN RESULT("FORMED", TRUE, [a,b], "JDAR.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "JDAR.N")""",
        [
            (
                "Sun/Rahu/Venus or Mercury in 12th from AL",
                'T0 (meaning "expense", not poverty, T1)',
                "JUS 1.3.7, 1.3.9 (astrojyoti)",
            ),
            ("Branch b", "T3 (no source)", 'DB "1.2.34" not found'),
            ("ALT A7 in 6/8/12 from AL", "T0", "BPHS 29.32"),
            ("Arudha", "T0", "P10, BPHS 29.1-7"),
        ],
        [
            ("JDAR.F", "a (or b if allowed)", "both", "FORMED"),
            ("JDAR.F2", "bphs_29_32 mode and A7 in 6/8/12 from AL", "both", "FORMED"),
            ("JDAR.N", "else", "both", "NOT_FORMED"),
        ],
        [
            ("T1", "a", "AL = Le; Ve in Cn", "12th from AL", "FORMED", "FORMED"),
            (
                "T2",
                "clean",
                "AL = Le; none of the four in Cn",
                "a false",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        inputs=[LAG, G7, NOD, ("D9 of AK (branch b only)", "b", "INPUT_MISSING")],
        options=[
            ("jaimini_daridra_mode", '"jus_1_3"', '"bphs_29_32"', "T0 both"),
            ("allow_unsourced_rules", "FALSE", "TRUE", "branch b"),
        ],
        prims=["P1", "P10", "P8"],
    )
)
A(
    unv(
        "Jaimini Kemadruma Yoga",
        "E",
        "JKEM",
        "lagna_lon, lon of 9 grahas",
        "Equal number (>0) of natural malefics in 2nd and 8th from AL; benefic there cancels (JUS 1.2.119-121 claimed)",
        "BPHS 29/30/37 and JUS 1.3 searched; DB sutra not found",
        """    AL = ARUDHA(1); m2 = COUNT malefics in AL+1; m8 = COUNT malefics in AL+7
    IF m2 = m8 AND m2 > 0 THEN
        IF mode = "WITH" AND benefic in AL+1 or AL+7 THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "benefic", "JKEM.C") END IF
        RETURN RESULT("FORMED", TRUE, m2, "JKEM.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, [m2,m8], "JKEM.N")""",
        [
            (
                "T1",
                "allow TRUE",
                "AL Ar; Sa in Ta, Ma in Sc",
                "1=1",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "allow TRUE + benefic",
                "T1 plus Ju in Ta",
                "WITH cancels",
                "FORMED",
                "FORMED_CANCELLED",
            ),
        ],
        cancel="benefic in 2nd or 8th from AL",
    )
)
A(
    unv(
        "Maheshwara Yoga",
        "E",
        "MAHESH",
        "lagna_lon, lon of 7 grahas, D9 of AK",
        "8th lord from Karakamsa (significator, q27)",
        "Raman Studies in Jaimini §38 (secondary) defines a significator, no formation; BPHS 44-48 no महेश्वर",
        """    m = LORD(8th from KK)                                          # significator only (q27); formation = DB convention
    IF DIGNIFIED(m) THEN RETURN RESULT("FORMED", TRUE, m, "MAHESH.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, m, "MAHESH.N")""",
        [
            (
                "T1",
                "allow TRUE",
                "KK Ar; L8 from KK = Mars, placed in Cp (exalted)",
                "dignified",
                "FORMED",
                "FORMED",
            )
        ],
        gaps=['q27: Maheshwara is a significator; "formed" has no source.'],
    )
)
A(
    yoga_rule(
        "Parajata Yoga",
        "E",
        "DEFINED (T0)",
        "PARAJATA",
        "lon Sun/Moon/Jupiter, lagna_lon, malefics",
        """    a = NOT (ASPECTS(Jupiter, 1) OR H(Jupiter)=1) OR NOT (ASPECTS(Jupiter, H(Moon)) OR JOINED(Jupiter,Moon))   # BJ 5.6 clause 1
    b = JOINED(Sun,Moon) AND NOT ASPECTS(Jupiter, H(Sun))
    c = JOINED(Sun,Moon) AND JOINED_MALEFIC(Sun)
    IF config.parajata_mode = "karakamsa" THEN use DB rule (NO SOURCE) END IF
    IF a OR b OR c THEN RETURN RESULT("FORMED", TRUE, [a,b,c], "PARAJATA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "PARAJATA.N")""",
        [
            (
                "Jupiter not aspecting lagna and Moon; or Sun-Moon unaspected by Jupiter; or with malefic",
                "T0",
                "BJ 5.6 (audit_E_trees §22)",
            ),
            ("Joined counted as occupying for clause a", "T1", "convention"),
            ("Karakamsa form", "T3 (no source)", "DB JUS 1.4.44-49 not found"),
        ],
        [
            ("PARAJATA.F", "a OR b OR c", "both", "FORMED"),
            ("PARAJATA.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "a",
                "Lagna Ar; Ju Ge (aspects Li, Sg, Aq); Moon Le",
                "Ju aspects neither H1 nor Moon",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "none",
                "Ju Li (aspects Ar=H1, Aq, Ge); Moon Ge; Su Le",
                "a false; Su ≠ Mo sign",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        options=[("parajata_mode", '"bj_5_6"', '"karakamsa" (T3)', "BJ 5.6")],
    )
)
A(
    unv(
        "Shrapit Yoga",
        "E",
        "SHRAPIT",
        "lon_saturn, lon_rahu",
        "Saturn and Rahu in the same sign",
        "~30 library texts searched (audit_E pass 4): not found; modern",
        """    IF SIGN(Saturn) = SIGN(Rahu) THEN RETURN RESULT("FORMED", TRUE, SIGN(Saturn), "SHRAPIT.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "SHRAPIT.N")""",
        [
            (
                "T1",
                "allow TRUE; Saturn 0.0",
                "Sa 0.0, Ra 15",
                "same sign (0.0 is present, not missing)",
                "FORMED",
                "FORMED",
            )
        ],
        inputs=[NOD, G7],
    )
)
A(
    unv(
        "Homeless Yoga",
        "E",
        "HOMELESS",
        "lagna_lon, lon Saturn/Ketu/Rahu, malefics",
        "(Saturn with Ketu) OR (Rahu in 4th with a malefic, aspected by Saturn) — Suka Nadi rules 60/81",
        "Suka Nadi not found",
        """    a = JOINED(Saturn, Ketu)
    b = H(Rahu)=4 AND JOINED_MALEFIC(Rahu) AND ASPECTS(Saturn, 4)
    IF a OR b THEN RETURN RESULT("FORMED", TRUE, [a,b], "HOMELESS.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "HOMELESS.N")""",
        [("T1", "allow TRUE", "Sa 100, Ke 110", "a", "FORMED", "FORMED")],
        inputs=[LAG, G7, NOD],
    )
)
A(
    yoga_rule(
        "Arishta Bhanga (Kendra-Shubha)",
        "E",
        "DEFINED (T0)",
        "ABHANGA",
        "lagna_lon, lon of 9 grahas, shadbala, sun/moon",
        """    r = []
    r.add("10.2" IF EXISTS p IN [Mercury,Jupiter,Venus] with H(p) IN [1,4,7,10])
    r.add("10.3" IF H(Jupiter)=1 AND STRONG(Jupiter))
    r.add("10.4" IF H(LORD(1)) IN [1,4,7,10] AND STRONG(LORD(1)))
    r.add("10.5" IF config.arishta_bhanga_10_5 AND ((PAKSHA=Shukla AND NOT DAY AND BENEFIC_ASPECT(1)) OR (PAKSHA=Krishna AND DAY)))   # P3, P14
    r.add("10.7" IF JOINED(Jupiter,Mars) OR ASPECTS(Jupiter, H(Mars)))
    r.add("10.9" IF EXISTS malefic m (nodes per arishta_10_9_nodes) with benefics in both adjacent signs)
    + options: arishta_hora_sara (HS 5.49-51), arishta_sc_11 (SC 11.1/11.5/11.11), arishta_moon_bhanga (JB 16, Sar 11/12)
    IF r NOT EMPTY THEN RETURN RESULT("FORMED", TRUE, r, "ABHANGA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "ABHANGA.N")""",
        [
            ("Mercury/Jupiter/Venus in kendra", "T0", "BPHS 10.2"),
            ("Strong Jupiter in lagna", "T0", "BPHS 10.3"),
            ("Strong L1 in kendra", "T0", "BPHS 10.4"),
            (
                "Paksha/day-night clause",
                "T0 (day = Sun in H7-12, T1)",
                "BPHS 10.5; P3; P14",
            ),
            ("Jupiter with/aspecting Mars", "T0", "BPHS 10.7"),
            ("Hemmed malefic", "T0 (hemmed = both adjacent signs, T1)", "BPHS 10.9"),
            ("Option sets", "T0", "HS 5.49-51; SC 11; JB 16; Saravali 11-12"),
        ],
        [
            (
                "ABHANGA.F",
                "any clause",
                "both (this yoga IS a cancellation layer)",
                "FORMED",
            ),
            ("ABHANGA.N", "none", "both", "NOT_FORMED"),
        ],
        [
            ("T1", "10.2", "Lagna Ar; Ve 95 (Cn=H4)", "10.2", "FORMED", "FORMED"),
            (
                "T2",
                "none",
                "Me/Ju/Ve in H2,H3,H11; L1 weak; Jupiter not on Mars; paksha clause false",
                "none",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        inputs=[LAG, G7, NOD, SHB],
        options=[
            STRONG_OPT,
            MOON_OPT,
            ("arishta_bhanga_10_5", "TRUE", "FALSE", "BPHS 10.5"),
            (
                "arishta_10_9_nodes",
                "FALSE",
                "TRUE (provably impossible)",
                "audit_E pass 5",
            ),
            (
                "arishta_hora_sara / arishta_sc_11 / arishta_moon_bhanga",
                "FALSE",
                "TRUE",
                "T0 alternates",
            ),
            ("arishta_bhanga_mode", '"bphs_10"', '"db_garga"', "T3"),
        ],
        prims=["P1", "P3", "P4.1", "P14", "STRONG(q09)", "P8"],
    )
)
A(
    yoga_rule(
        "Shashta-Varsha Mrityu Yoga",
        "E",
        "DEFINED (T0)",
        "SHASHTA",
        "lagna_lon, lon of 7 grahas, D9",
        """    s1 = SIGN(Venus) IN [Cancer,Leo] AND ASPECTS(Jupiter, H(Venus)) AND ASPECTS(Mercury, H(Venus)) AND H(Venus) IN [6,8,12]   # Saravali 10.8 (literal: impossible)
    s2 = D9SIGN(Saturn)=Cancer AND ASPECTS(Moon, H(Saturn)) AND ASPECTS(Moon, H(LORD(1)))          # JP 4.44
    s3 = SIGN(Jupiter) IN [Aries,Scorpio] AND H(Jupiter) IN [2,6,8]                                 # Garga Hora 1.7
    pick by config.shashta_mode: "saravali_10_8" → s1; "jp_4_44" → s2; "garga_1_7" → s3; "any" → s1 OR s2 OR s3
    IF picked THEN RETURN RESULT("FORMED", TRUE, which, "SHASHTA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "SHASHTA.N")""",
        [
            (
                "Venus Cn/Le aspected by Jupiter and Mercury, in 6/8/12",
                "T0 (literal reading impossible: Mercury cannot aspect Venus)",
                "Saravali 10.8 = JB 15.17",
            ),
            (
                "Saturn in Cancer navamsa aspected by Moon, L1 aspected by Moon",
                "T0",
                "JP 4.44",
            ),
            (
                "Jupiter in Mars sign in 2/6/8",
                "T0",
                "Garga Hora 1.7 (verifies DB rule)",
            ),
        ],
        [
            ("SHASHTA.F", "selected branch true", "both", "FORMED"),
            ("SHASHTA.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "garga",
                "Lagna Ge; Ju 215 (Sc=H6); mode garga_1_7",
                "s3",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "default saravali",
                "same chart, default mode",
                "s1 false",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        inputs=[LAG, G7, ("D9 Saturn", "s2", "INPUT_MISSING")],
        options=[
            (
                "shashta_mode",
                '"garga_1_7" (only branch that is verified and satisfiable; changed from saravali_10_8)',
                '"saravali_10_8" (with saravali_10_8_benefics), "jp_4_44", "any"',
                "textually closest satisfiable reading — T0",
            )
        ],
        gaps=[
            "Owner decision resolved: default changed to garga_1_7 because Saravali 10.8 read literally can never fire (T0 fact); DB rule matches GH 1.7."
        ],
    )
)
A(
    unv(
        "Vimsati-Dina Mrityu Yoga",
        "E",
        "VIMSATI",
        "lagna_lon, lon Rahu/Moon",
        "(Rahu in lagna AND Moon in 6/9) OR (Rahu in 4th AND Moon in a kendra)",
        "audit_E searched BPHS 9-10, Saravali 10-12, BJ 6, JP 4, PD 13, SC 10-12, JB 15; BUT Garga Hora 8-9 (audit_G) gives exactly this rule",
        """    IF (H(Rahu)=1 AND H(Moon) IN [6,9]) OR (H(Rahu)=4 AND H(Moon) IN [1,4,7,10]) THEN RETURN RESULT("FORMED", TRUE, "death ≤ 20 days", "VIMSATI.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "VIMSATI.N")""",
        [
            (
                "T1",
                "allow TRUE",
                "Lagna Ar; Ra 10; Mo 160 (Vi=H6)",
                "first clause",
                "FORMED",
                "FORMED",
            )
        ],
        inputs=[LAG, NOD, G7],
        gaps=[
            'RECHECK: Garga Hora 8-9 (Santhanam) states this rule (audit_G). Set allow_unsourced_rules TRUE or route to "Arishta Yoga (Garga - Rahu/Moon)" GH8/GH9 paths, which are T0.'
        ],
    )
)
A(
    unv(
        "Kaal Sarp Yoga",
        "E",
        "KAALSARP",
        "lon of 7 grahas, lon_rahu",
        "All 7 grahas strictly inside one node-to-node arc (Raman 300, App. I — modern)",
        "not in ~30 classical library texts",
        """    a = ALL p: 0 < (lon p - lon Rahu) mod 360 < 180 ; b = ALL p: 0 < (lon p - lon Ketu) mod 360 < 180
    IF config.kaalsarp_mode = "same_sign_breaks" AND any p shares a sign with a node THEN RETURN RESULT("NOT_FORMED", FALSE, "broken", "KAALSARP.N") END IF
    IF a OR b THEN RETURN RESULT("FORMED", TRUE, "anuloma" IF a ELSE "viloma", "KAALSARP.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KAALSARP.N")""",
        [
            (
                "T1",
                "allow TRUE",
                "Ra 0, Ke 180; all grahas 10-170",
                "a",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "boundary",
                "one graha at exactly 180 (on Ketu)",
                "not strictly inside",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        inputs=[G7, NOD],
    )
)
A(
    unv(
        "Bahistree Yoga",
        "E",
        "BAHISTREE",
        "lagna_lon, lon of 9 grahas",
        "Moon aspects/occupies 4th AND ≥2 malefics join/aspect 10th; Jupiter on 4th or lagna cancels (Lomasa)",
        "Lomasa Samhita not found",
        """    f = (H(Moon)=4 OR ASPECTS(Moon,4)) AND COUNT malefics joining or aspecting H10 >= 2
    IF f THEN
        IF mode = "WITH" AND (ASPECTS(Jupiter,4) OR ASPECTS(Jupiter,1) OR H(Jupiter) IN [1,4]) THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "Jupiter", "BAHISTREE.C") END IF
        RETURN RESULT("FORMED", TRUE, NONE, "BAHISTREE.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "BAHISTREE.N")""",
        [
            (
                "T1",
                "allow TRUE",
                "Moon H10 (aspects H4); Sa H10, Ma H10; Ju H11",
                "f, no Jupiter",
                "FORMED",
                "FORMED",
            )
        ],
        inputs=[LAG, G7, NOD],
        cancel="Jupiter aspects 4th or lagna",
    )
)
Y = Y_
