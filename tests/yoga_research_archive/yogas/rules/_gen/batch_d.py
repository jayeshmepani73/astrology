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
KEN = "[1,4,7,10]"


def define(name, code, need, body, ev, paths, tests, **k):
    return yoga_rule(
        name,
        "D",
        k.pop("status", "DEFINED (T0)"),
        code,
        need,
        body,
        ev,
        paths,
        tests,
        **k,
    )


def simple(code):
    return [
        (f"{code}.F", "rule true", "both", "FORMED"),
        (f"{code}.N", "else", "both", "NOT_FORMED"),
    ]


SO = [STRONG_OPT]
SI = [LAG, G7, SHB]
SP = ["P1", "P2", "P4.1", "STRONG(q09)", "P8"]


def sch(o, d, a, b):
    return (o, d, a, b)


A(
    define(
        "Amsavatara Yoga",
        "AMSA",
        "lagna_lon, lon Venus/Jupiter/Saturn",
        """    IF H(Venus) IN [1,4,7,10] AND H(Jupiter) IN [1,4,7,10] AND SIGN(Saturn)=Libra AND H(Saturn) IN [1,4,7,10] AND SIGN(lagna) IN movable THEN
        RETURN RESULT("FORMED", TRUE, NONE, "AMSA.F") END IF                              # JP 7.160
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "AMSA.N")""",
        [
            (
                "Venus, Jupiter in kendras; exalted Saturn in kendra; movable lagna",
                "T0",
                "JP 7.160 (V.S. Sastri, read: audit_D jp7_128_163.txt l.380)",
            ),
            ("CKN 5374 chart-specific variant", "T2", "not implemented"),
        ],
        simple("AMSA"),
        [
            (
                "T1",
                "formed",
                "Lagna Cn; Sa Li (H4); Ju Cn (H1); Ve Cp (H7)",
                "all",
                "FORMED",
                "FORMED",
            ),
            ("T2", "fixed lagna", "Lagna Le", "N", "NOT_FORMED", "NOT_FORMED"),
        ],
    )
)
A(
    define(
        "Bheri Yoga",
        "BHERI",
        "lagna_lon, lon of 7 grahas, shadbala",
        """    IF NOT STRONG(LORD(9)) THEN RETURN RESULT("NOT_FORMED", FALSE, "L9 weak", "BHERI.N0") END IF          # भाग्यपे सबले, BPHS 36.15
    ps = 7 grahas + ([Rahu,Ketu] IF config.bheri_include_nodes)
    occ = each of houses 1,2,7,12 holds ≥1 of ps; IF config.bheri_exclusive THEN occ = occ AND ALL p IN ps: H(p) IN [1,2,7,12] END IF
    kv = H(Venus) IN [1,4,7,10] AND H(Jupiter) IN [1,4,7,10] AND H(LORD(1)) IN [1,4,7,10]
    IF occ OR kv THEN RETURN RESULT("FORMED", TRUE, [occ,kv], "BHERI.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "BHERI.N")""",
        [
            (
                "L9 strong AND (planets in 2,12,1,7 OR Venus, Jupiter, L1 in kendras)",
                "T0",
                'BPHS 36.15 "सबले भाग्यपे भेरी खगैः स्वान्त्योदयास्तगैः …"',
            ),
            ('"each house occupied" vs exclusive', "T1", "red-team D-5; option"),
            ("7 grahas only", "T1", "Raman 1947"),
            ("STRONG", "T0", "q09"),
            ("JP 7.140 (L10 in occupancy branch)", "T0 alt", "JP 7.140"),
        ],
        [
            ("BHERI.N0", "L9 weak", "both", "NOT_FORMED"),
            ("BHERI.F", "branch true", "both", "FORMED"),
            ("BHERI.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "kendra branch",
                "Lagna Ar; L9 Jupiter strong in H4 (Cn); Ve H7; Ma (L1) H1",
                "kv",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "weak L9",
                "same, Jupiter below 390 virupas",
                "N0",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        inputs=SI,
        options=SO
        + [
            ("bheri_exclusive", "FALSE", "TRUE", "D-5"),
            ("bheri_include_nodes", "FALSE", "TRUE", "T1"),
            ("bheri_school", '"bphs"', '"jataka_parijata"', "JP 7.140"),
        ],
        prims=SP,
    )
)
A(
    define(
        "Chamara",
        "CHAMARA",
        "lagna_lon, lon of 7 grahas",
        """    a = EXALTED(LORD(1)) AND H(LORD(1)) IN [1,4,7,10] AND ASPECTS(Jupiter, H(LORD(1)))          # BPHS 36.11 (tunga = exaltation, q22)
    b = EXISTS h IN [1,7,9,10] with ≥2 benefics (Jupiter, Venus, Mercury, Moon per P3) in h
    IF config.chamara_two_benefics = "across" THEN b = COUNT benefics in [1,7,9,10] >= 2 END IF
    IF a OR b THEN RETURN RESULT("FORMED", TRUE, [a,b], "CHAMARA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "CHAMARA.N")""",
        [
            (
                "L1 exalted in kendra aspected by Jupiter, OR two benefics in 1/9/10/7",
                "T0",
                'BPHS 36.11 "लग्नेशे तुङ्गगे केन्द्रे गुरुदृष्टे … शुभद्वये विलग्ने वा नवमे दशमे मदे"',
            ),
            ("Together vs across", "T1", "D-1"),
            ("tunga = exaltation only", "T0", "q22"),
        ],
        simple("CHAMARA"),
        [
            (
                "T1",
                "branch b",
                "Lagna Ar; Ju, Ve Sg (H9)",
                "two in H9",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "across",
                "Ju H9, Ve H10",
                "default N; across F",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        options=[("chamara_two_benefics", '"together"', '"across"', "D-1"), MOON_OPT],
        prims=["P1", "P2", "P3", "P4.1", "P8"],
    )
)
A(
    unv(
        "Devendra Yoga",
        "D",
        "DEVENDRA",
        "lagna_lon, lon of 7 grahas",
        "Fixed lagna AND L1-L11 exchange AND L2-L10 exchange",
        "BPHS 36 (Sanskrit) has no Devendra; Saravali 1907 OCR, JP 7, HS 19 searched (audit_D)",
        """    IF SIGN(lagna) IN fixed AND EXCHANGE(LORD(1),LORD(11)) AND EXCHANGE(LORD(2),LORD(10)) THEN RETURN RESULT("FORMED", TRUE, NONE, "DEVENDRA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "DEVENDRA.N")""",
        [
            (
                "T1",
                "allow TRUE",
                "Lagna Ta; Ve in Pi, Ju in Ta; Me in Aq, Sa in Ge",
                "both exchanges",
                "FORMED",
                "FORMED",
            )
        ],
    )
)
A(
    define(
        "Harihara Brahma Yoga",
        "HHB",
        "lagna_lon, lon of 7 grahas",
        """    IF config.harihara_school = "bphs" THEN r = [EVALUATE_HARI, EVALUATE_HARA, EVALUATE_BRAHMA_TRIMURTI]      # batch C files, BPHS 36
    ELSE r = JP 7.162: [benefics in 2,12,8 from L2; Jupiter, Moon, Mercury in 4,9,8 from L7; Sun, Venus, Mars in 4,10,11 from L1]
    k = COUNT formed in r
    IF (config.harihara_combine = "any" AND k >= 1) OR (config.harihara_combine = "all" AND k = 3) THEN RETURN RESULT("FORMED", TRUE, r, "HHB.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, r, "HHB.N")""",
        [
            (
                "Three yogas Hari, Hara, Brahma",
                "T0",
                'JP 7.162 ("the following are the three yogas", read l.399); BPHS 36 trimurti (batch C)',
            ),
            ('Combine "any" (each is its own yoga)', "T0", "JP 7.162 wording"),
            ('DB "all three"', "T3", "engine DB"),
        ],
        simple("HHB"),
        [
            ("T1", "any", "Hari formed only", "k=1", "FORMED", "FORMED"),
            ("T2", "all", "harihara_combine all, k=1", "N", "NOT_FORMED", "NOT_FORMED"),
        ],
        options=[
            ("harihara_school", '"bphs"', '"jataka_parijata", "raman"', "audit_D"),
            ("harihara_combine", '"any"', '"all" (DB)', "T0/T3"),
        ],
        prims=["P1", "P8"],
    )
)
A(
    define(
        "Kahala Yoga",
        "KAHALA",
        "lagna_lon, lon of 7 grahas, shadbala",
        """    x = Jupiter IF config.kahala_school = "bphs" ELSE LORD(9)
    a = HOUSE_FROM(LORD(4), x) IN [1,4,7,10] AND STRONG(LORD(1))                     # BPHS 36.9 सुखेशेज्यौ मिथः केन्द्रगतौ बलिनि लग्नपे
    b = (OWN(LORD(4)) OR EXALTED(LORD(4))) AND JOINED(LORD(4), LORD(10))      # स्वभोच्चस्थे सुखेशे कर्मपान्विते (Raman: or aspected)
    IF a OR b THEN RETURN RESULT("FORMED", TRUE, [a,b], "KAHALA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KAHALA.N")""",
        [
            (
                "L4 & Jupiter mutual kendras, L1 strong; OR L4 own/exalted joined L10",
                "T0",
                "BPHS 36.9",
            ),
            ("L4 & L9", "T0 alt", "JP 7.130; Raman #15"),
            ("PD 6.35", "T0 alt", "PD 6.35"),
        ],
        simple("KAHALA"),
        [
            (
                "T1",
                "a",
                "Lagna Ar; L4 Moon Cn, Jupiter Li (4th from Cn… Cn→Li = 4); Mars strong",
                "a",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "b",
                "Moon in Ta (exalted) with Saturn (L10)",
                "b",
                "FORMED",
                "FORMED",
            ),
        ],
        inputs=SI,
        options=SO
        + [("kahala_school", '"bphs"', '"jataka_parijata", "phaladeepika"', "D-2")],
        prims=SP,
    )
)
A(
    define(
        "Khadga",
        "KHADGA",
        "lagna_lon, lon of 7 grahas",
        """    IF H(LORD(9))=2 AND H(LORD(2))=9 AND H(LORD(1)) IN [1,4,5,7,9,10] THEN RETURN RESULT("FORMED", TRUE, NONE, "KHADGA.F") END IF    # BPHS 36.25
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KHADGA.N")""",
        [
            (
                "L9 in 2, L2 in 9, L1 in kendra/kona",
                "T0",
                'BPHS 36.25 "भाग्येशे धनभावास्थे … लग्नेशे केन्द्रकोणस्थे"; JP 7.150',
            )
        ],
        simple("KHADGA"),
        [
            (
                "T1",
                "formed",
                "Lagna Ar; Ju (L9) Ta; Ve (L2) Sg; Ma Ar",
                "all",
                "FORMED",
                "FORMED",
            ),
            ("T2", "no L1", "Ma in Ge (H3)", "N", "NOT_FORMED", "NOT_FORMED"),
        ],
    )
)
A(
    define(
        "Kurma Yoga",
        "KURMA",
        "lagna_lon, lon of 7 grahas, D9",
        """    B = natural benefics (Jupiter, Venus, Mercury; Moon per P3); M = [Sun, Mars, Saturn]
    bd(p) = D9 dignity own/exalted/friend IF config.kurma_benefic_dignity = "amsa" ELSE D1 dignity
    b = ALL p IN B: H(p) IN [5,6,7] AND bd(p)          # कुर्म: पुत्रारिमदगाः सौम्याः स्वभोच्चसुहृदंशगाः
    m = ALL p IN M: H(p) IN [1,3,11] AND (OWN(p) OR EXALTED(p))          # त्रिलाभोदयगाः पापाः … स्वभोच्चगाः
    IF config.kurma_each_house THEN b = b AND each of 5,6,7 occupied; m = m AND each of 1,3,11 occupied END IF
    IF b AND m THEN RETURN RESULT("FORMED", TRUE, NONE, "KURMA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, [b,m], "KURMA.N")""",
        [
            (
                "Benefics in 5,6,7 in own/exalted/friendly amsa; malefics in 3,11,1 own/exalted",
                "T0",
                "BPHS 36.23",
            ),
            ('"All benefics" scope, amsa scope', "T1", "D-9; option"),
            ("JP 7.148-149 (rasi or amsa)", "T0 alt", "JP 7.148 (l.267)"),
        ],
        simple("KURMA"),
        [
            (
                "T1",
                "formed",
                "Lagna Ar; Ma Ar (own H1), Su Ar (exalted H1), Sa Aq (own H11); Ju H5 friendly D9, Ve Li (H7), Me Vi (H6); waning Moon (malefic per P3) in Ar",
                "all",
                "FORMED",
                "FORMED",
            )
        ],
        inputs=[LAG, G7, ("D9 signs", "amsa dignity", "INPUT_MISSING")],
        options=[
            ("kurma_benefic_dignity", '"amsa"', '"chart"', "D-9"),
            ("kurma_each_house", "FALSE", "TRUE", "T1"),
            MOON_OPT,
        ],
        prims=["P1", "P2", "P3", "P6", "P8"],
    )
)
A(
    define(
        "Kusuma Yoga",
        "KUSUMA",
        "lagna_lon, lon of 7 grahas",
        """    IF config.kusuma_school = "raman" THEN f = H(Jupiter)=1 AND H(Moon)=7 AND H(Sun)=2                  # Raman variant
    ELSE f = SIGN(lagna) IN fixed AND H(Venus) IN [1,4,7,10] AND H(Moon) IN [1,5,9] AND JOINED_BENEFIC(Moon) AND H(Saturn)=10   # BPHS 36.29
    IF f THEN RETURN RESULT("FORMED", TRUE, NONE, "KUSUMA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KUSUMA.N")""",
        [
            (
                "Fixed lagna, Venus kendra, Moon kona with benefic, Saturn 10th",
                "T0",
                'BPHS 36.29 "लग्ने स्थिरे भृगौ केन्द्रे चन्द्रकोणे शुभान्विते । मानस्थानगते सौरे"',
            ),
            ("Raman version", "T2", "Raman 300"),
        ],
        simple("KUSUMA"),
        [
            (
                "T1",
                "formed",
                "Lagna Ta; Ve Le (H4); Mo + Ju Vi (H5); Sa Aq (H10)",
                "all",
                "FORMED",
                "FORMED",
            )
        ],
        options=[("kusuma_school", '"bphs"', '"raman"', "D-12")],
    )
)
A(
    define(
        "Lakshmi Yoga",
        "LAKSHMI",
        "lagna_lon, lon of 7 grahas, shadbala",
        """    l9 = LORD(9)
    IF config.lakshmi_school = "phaladeepika" THEN hs = [1,4,5,7,9,10] ELSE hs = [1,4,7,10] END IF
    IF H(l9) IN hs AND (MT(l9) OR OWN(l9) OR EXALTED(l9)) AND STRONG(LORD(1)) THEN RETURN RESULT("FORMED", TRUE, NONE, "LAKSHMI.F") END IF   # BPHS 36.27
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "LAKSHMI.N")""",
        [
            (
                "L9 in kendra in MT/own/exalted, L1 strong",
                "T0",
                'BPHS 36.27 "केन्द्रे मूलत्रिकोणस्ते भाग्येशे वा स्वभोच्चगे । लग्नाधिपे बलाढ्ये"',
            ),
            ("Kendra/kona", "T0 alt", "PD 6.21"),
            ("JP 7.152", "T0 alt", "JP"),
        ],
        simple("LAKSHMI"),
        [
            (
                "T1",
                "formed",
                "Lagna Ar; Ju (L9) Cn H4 exalted; Mars strong",
                "all",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "trine",
                "Ju Sg (H9 own)",
                "default N; PD F",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        inputs=SI,
        options=SO
        + [("lakshmi_school", '"bphs"', '"phaladeepika", "jataka_parijata"', "D-11")],
        prims=SP,
    )
)
A(
    define(
        "Mahabhagya",
        "MAHABHAGYA",
        "lagna_lon, lon Sun/Moon, gender, day/night",
        """    IF gender NOT IN [male,female] THEN RETURN RESULT("NOT_EVALUABLE", FALSE, "gender", "MAHABHAGYA.NE") END IF
    odd = ALL x IN [lagna, Sun, Moon]: SIGN(x) odd; even = ALL even
    IF (gender = male AND DAY_BIRTH AND odd) OR (gender = female AND NOT DAY_BIRTH AND even) THEN RETURN RESULT("FORMED", TRUE, NONE, "MAHABHAGYA.F") END IF   # PD 6.14
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "MAHABHAGYA.N")""",
        [
            (
                "Male: day, lagna/Sun/Moon odd; female: night, even",
                "T0",
                'PD 6.14 "ओजेष्वर्केन्दुलग्नान्यजनि दिवि पुमंश्चेन्महाभाग्ययोगः"',
            ),
            ("Day birth", "T0 / T1 fallback", "P14"),
        ],
        [
            ("MAHABHAGYA.NE", "no gender", "both", "NOT_EVALUABLE"),
            ("MAHABHAGYA.F", "rule", "both", "FORMED"),
            ("MAHABHAGYA.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "male",
                "day; Lagna Ar, Su Ge, Mo Li",
                "odd all",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "female day",
                "female, day, all even",
                "night required",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        inputs=[
            LAG,
            G7,
            ("gender", "branch", "NOT_EVALUABLE"),
            ("sun_altitude", "P14", "fallback T1"),
        ],
        prims=["P1", "P14", "P8"],
    )
)
A(
    unv(
        "Makuta Yoga",
        "D",
        "MAKUTA",
        "lagna_lon, lon of 7 grahas",
        "Jupiter in 9th from L9 AND benefic in 9th from Jupiter AND Saturn in 10th",
        "not in BPHS 36, JP 7, Saravali, HS (audit_D; D-21)",
        """    IF HOUSE_FROM(LORD(9), Jupiter)=9 AND EXISTS benefic with HOUSE_FROM(Jupiter, p)=9 AND H(Saturn)=10 THEN RETURN RESULT("FORMED", TRUE, NONE, "MAKUTA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "MAKUTA.N")""",
        [
            (
                "T1",
                "allow TRUE",
                "Lagna Ta; L9 Saturn Aq (H10); Ju Li (9th from Aq); Ve Ge (9th from Li)",
                "all",
                "FORMED",
                "FORMED",
            )
        ],
    )
)
A(
    define(
        "Matsya Yoga",
        "MATSYA",
        "lagna_lon, lon of 9 grahas",
        """    a = benefic in H1 AND benefic in H9                                   # धर्मलग्नगते सौम्ये
    b = H5 holds ≥1 benefic AND ≥1 malefic                                 # पञ्चमे सदसद्युते
    c = malefic in H4 AND malefic in H8                                     # पापे च चतुरस्रस्थे
    IF config.matsya_school = "jataka_parijata" THEN JP 7.146 tree END IF
    IF a AND b AND c THEN RETURN RESULT("FORMED", TRUE, NONE, "MATSYA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, [a,b,c], "MATSYA.N")""",
        [
            ("Benefics 1 & 9; mixed in 5; malefics in 4 & 8", "T0", "BPHS 36.21"),
            ("chaturasra = 4 & 8", "T0", "standard term"),
            ("JP 7.146", "T0 alt", "JP"),
        ],
        simple("MATSYA"),
        [
            (
                "T1",
                "formed",
                "Lagna Ar; Ju Ar; Ve Sg; Me + Sa Le; Ma Cn; Ra Sc",
                "all",
                "FORMED",
                "FORMED",
            )
        ],
        inputs=[LAG, G7, NOD],
        options=[
            ("matsya_school", '"bphs"', '"jataka_parijata"', "D-8"),
            ("matsya_chaturasra", '"4_8"', '"4_only"', "T1"),
            MOON_OPT,
        ],
        prims=["P1", "P3", "P8"],
    )
)
A(
    define(
        "Mridanga",
        "MRIDANGA",
        "lagna_lon, lon of 7 grahas, shadbala",
        """    k = COUNT p IN 7 grahas with H(p) IN [1,4,5,7,9,10] AND (OWN(p) OR EXALTED(p))        # BPHS 36.17 खेटाः … स्वभोच्चगाः
    IF STRONG(LORD(1)) AND k >= config.mridanga_min THEN RETURN RESULT("FORMED", TRUE, k, "MRIDANGA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, k, "MRIDANGA.N")""",
        [
            ("L1 strong; planets own/exalted in kendra/kona", "T0", "BPHS 36.17"),
            ("Minimum count 2 (plural)", "T1", "D-6"),
            ("JP 7.142", "T0 alt", "JP"),
        ],
        simple("MRIDANGA"),
        [
            (
                "T1",
                "formed",
                "Lagna Ar; Mars strong; Ju Cn exalted H4; Sa Li exalted H7",
                "k=2",
                "FORMED",
                "FORMED",
            ),
            ("T2", "one", "only Ju", "k=1", "NOT_FORMED", "NOT_FORMED"),
        ],
        inputs=SI,
        options=SO + [("mridanga_min", "2", "1", "T1")],
        prims=SP,
    )
)
A(
    define(
        "Parvata Yoga",
        "PARVATA",
        "lagna_lon, lon of 9 grahas",
        """    sh(h) = h empty OR only benefics in h
    k = (≥1 benefic in kendras) AND (NO malefic in kendras)                          # केन्द्रेषु शुभयुक्तेषु (T1 scope)
    hs = [7,8] IF config.parvata_houses = "bphs" ELSE [6,8]
    a = k AND sh(hs[0]) AND sh(hs[1])                                               # BPHS 36.7
    b = config.parvata_lord_variant AND HOUSE_FROM(LORD(1), LORD(12)) IN [1,4,7,10]   # "according to some" (Raman)
    IF a OR b THEN RETURN RESULT("FORMED", TRUE, [a,b], "PARVATA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "PARVATA.N")""",
        [
            (
                "Benefics in kendras; 7th and 8th pure (empty or benefic)",
                "T0",
                'BPHS 36.7 "सप्तमे चाऽष्टमे शुद्धे शुभग्रहयुतेऽथवा । केन्द्रेषु शुभयुक्तेषु"',
            ),
            ("No malefic in kendras", "T1", 'scope of "kendras with benefics"'),
            ("6/8", "T0 alt", "JP 7.128; Raman #14"),
            ("L1/L12 mutual kendras", "T2", 'Raman "some"'),
            ("PD 6.35; HS 19.19", "T0 alt", "options"),
        ],
        simple("PARVATA"),
        [
            (
                "T1",
                "formed",
                "Lagna Ar; Ju Cn (H4); H7, H8 empty; malefics in 3, 11",
                "a",
                "FORMED",
                "FORMED",
            ),
            ("T2", "8th malefic", "Sa Sc (H8)", "N", "NOT_FORMED", "NOT_FORMED"),
        ],
        inputs=[LAG, G7, NOD],
        options=[
            ("parvata_houses", '"bphs" (7,8)', '"jp" (6,8)', "D-3"),
            ("parvata_lord_variant", "FALSE", "TRUE", "T2"),
            ("parvata_school", '"bphs"', '"phaladeepika", "hora_sara"', "T0 alt"),
            MOON_OPT,
        ],
        prims=["P1", "P3", "P8"],
    )
)
A(
    define(
        "Sarada Yoga",
        "SARADA",
        "lagna_lon, lon of 7 grahas, shadbala",
        """    f = H(LORD(10))=5 AND H(Mercury) IN [1,4,7,10] AND STRONG(Sun) AND SIGN(Sun)=Leo
        AND (HOUSE_FROM(Moon, Jupiter) IN [1,5,9] OR HOUSE_FROM(Moon, Mercury) IN [1,5,9]) AND H(Mars)=11          # BPHS 36.19 single list
    IF config.sarada_split THEN f = split reading (audit_D option) END IF
    IF f THEN RETURN RESULT("FORMED", TRUE, NONE, "SARADA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "SARADA.N")""",
        [
            (
                "L10 in 5; Mercury in kendra; Sun strong in own; Jupiter or Mercury in trine from Moon; Mars in 11",
                "T0",
                'BPHS 36.19 "कर्मेशे सुतगे केन्द्रे बुधेऽर्के सबले स्वभे । चन्द्रात् कोणे गुरौ ज्ञे वा कुजे लाभे च शारदः"',
            ),
            ("Split / JP 7.144", "T0 alt", "options"),
        ],
        simple("SARADA"),
        [
            (
                "T1",
                "formed",
                "Lagna Ar; L10 Saturn Le (H5); Su Le strong; Me Cn (H4); Mo Ar; Ju Sg (9th from Mo); Ma Aq (H11)",
                "all",
                "FORMED",
                "FORMED",
            )
        ],
        inputs=SI,
        options=SO
        + [
            ("sarada_split", "FALSE", "TRUE", "audit_D"),
            ("sarada_school", '"bphs"', '"jataka_parijata"', "JP 7.144"),
        ],
        prims=SP,
    )
)
A(
    define(
        "Shankha Yoga",
        "SHANKHA",
        "lagna_lon, lon of 7 grahas, shadbala",
        """    a = HOUSE_FROM(LORD(5), LORD(6)) IN [1,4,7,10] AND STRONG(LORD(1))                    # सबले लग्नपे पुत्रषष्ठपौ केन्द्रगौ मिथः
    b = SIGN(LORD(1)) IN movable AND SIGN(LORD(10)) IN movable AND STRONG(LORD(9))        # लग्नकर्मेशौ चरे बलिनि भाग्यपे
    IF config.shankha_lords_together THEN b = b AND JOINED(LORD(1), LORD(10)) END IF
    IF a OR b THEN RETURN RESULT("FORMED", TRUE, [a,b], "SHANKHA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "SHANKHA.N")""",
        [
            (
                "L5 & L6 mutual kendras with strong L1; OR L1 & L10 in movable sign with strong L9",
                "T0",
                "BPHS 36.13",
            ),
            ("PD 6.37", "T0 alt", "option"),
        ],
        simple("SHANKHA"),
        [
            (
                "T1",
                "a",
                "Lagna Ar; L5 Sun Le, L6 Mercury Sc (Le→Sc 4); Mars strong",
                "a",
                "FORMED",
                "FORMED",
            )
        ],
        inputs=SI,
        options=SO
        + [
            ("shankha_lords_together", "FALSE", "TRUE", "T1"),
            ("shankha_school", '"bphs"', '"phaladeepika"', "PD 6.37"),
        ],
        prims=SP,
    )
)
for nm, code, trio, desc in (
    ("Srikantha Yoga", "SRIKANTHA", "[LORD(1), Sun, Moon]", "L1, Sun, Moon"),
    ("Virinchi Yoga", "VIRINCHI", "[Jupiter, LORD(5), Saturn]", "Jupiter, L5, Saturn"),
):
    A(
        define(
            nm,
            code,
            "lagna_lon, lon of 7 grahas",
            f'''    IF ALL p IN {trio}: H(p) IN [1,4,5,7,9,10] AND (EXALTED(p) OR OWN(p) OR FRIEND_SIGN(p)) THEN RETURN RESULT("FORMED", TRUE, NONE, "{code}.F") END IF     # PD 6.28
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "{code}.N")''',
            [
                (
                    f"{desc} in kendra/kona in exaltation, own or friendly sign",
                    "T0",
                    'PD 6.28 (Sastri l.5133; Sanskrit "स्वोच्चस्वर्क्षसुहृद्गृहानुपगताः")',
                ),
                ("Friend = compound relation", "T1", "q17"),
                ("DB combust/debilitation clause", "T3", "engine DB"),
            ],
            simple(code),
            [
                (
                    "T1",
                    "formed",
                    "Srikantha: Lagna Le; Su Le (own H1), Mo Ta (exalted H10); Virinchi: Lagna Li; Ju Cn (H10), L5 Saturn Li (H1), Sa = L5",
                    "all",
                    "FORMED",
                    "FORMED",
                )
            ],
            options=[("enemy_basis", '"compound" (q17)', '"natural"', "T1")],
            prims=["P1", "P2", "P6", "P8"],
        )
    )
A(
    define(
        "Srinatha Yoga",
        "SRINATHA",
        "lagna_lon, lon of 7 grahas",
        """    s = config.srinatha_school
    IF s = "bphs" THEN f = EXALTED(LORD(7)) AND H(LORD(7))=10 AND JOINED(LORD(10), LORD(9))           # BPHS 36.18 कामेशे कर्मगे तुङ्गे कर्मेशे भाग्यपान्विते
    ELSE IF s = "phaladeepika" THEN f = Venus, LORD(9), Mercury in kendra/kona own/exalted/friend   # PD 6.28
    ELSE IF s = "raman" THEN f = EXALTED(LORD(7)) AND H(LORD(7))=10 AND H(LORD(10))=9              # Raman #32 (only Sg lagna; cannot form)
    ELSE f = JP 7.143 tree
    IF f THEN RETURN RESULT("FORMED", TRUE, NONE, "SRINATHA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "SRINATHA.N")""",
        [
            ("L7 exalted in 10th, L10 with L9", "T0", "BPHS 36.18"),
            ("PD 6.28 trio", "T0 alt", "PD 6.28"),
            ("Raman #32", "T2", "D-13"),
            ("JP 7.143", "T0 alt", "JP"),
        ],
        simple("SRINATHA"),
        [
            (
                "T1",
                "formed",
                "Lagna Sg; L7 = L10 = Mercury in Vi (H10, exalted); L9 Sun in Vi with it",
                "f",
                "FORMED",
                "FORMED",
            )
        ],
        options=[
            (
                "srinatha_school",
                '"bphs"',
                '"phaladeepika", "raman", "jataka_parijata"',
                "D-13",
            )
        ],
    )
)
A(
    define(
        "Vishnu",
        "VISHNU",
        "lagna_lon, lon of 7 grahas, D9",
        """    a = LORD_OF_SIGN(D9SIGN(LORD(9)))                                              # "Amsa lord" read as navamsa dispositor of L9 (T1)
    IF H(LORD(9))=2 AND H(LORD(10))=2 AND H(a)=2 THEN RETURN RESULT("FORMED", TRUE, NONE, "VISHNU.F") END IF       # Raman #62
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "VISHNU.N")""",
        [
            (
                "L9 and L10 in 2nd combined with the Amsa lord",
                "T2",
                "Raman 300 #62 (OCR, D-17)",
            ),
            ("Amsa lord = navamsa dispositor of L9", "T1", "reading"),
            ('DB "benefics in kendras"', "T3", "engine DB"),
        ],
        simple("VISHNU"),
        [
            (
                "T1",
                "formed",
                "Lagna Ar; Ju (L9), Sa (L10) Ta (H2); Ju D9 Li → Venus, Ve Ta",
                "all",
                "FORMED",
                "FORMED",
            )
        ],
        inputs=[LAG, G7, ("D9 of L9", "amsa lord", "INPUT_MISSING")],
        status="DEFINED (T2)",
    )
)
A(
    define(
        "Sreemanta Yoga",
        "SREEMANTA",
        "lagna_lon, lon of 7 grahas",
        """    AL = ARUDHA(1)                                                     # P10
    IF EXISTS p with HOUSE_FROM(AL, p)=11 OR EXISTS p RASI_ASPECTS(AL+10) THEN RETURN RESULT("FORMED", TRUE, NONE, "SREEMANTA.F") END IF   # BPHS 29.8-9; JS 1.3.2
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "SREEMANTA.N")""",
        [
            (
                "11th from AL occupied or aspected → wealthy",
                "T0",
                'BPHS 29.8-9 "पदादेकादशे स्थाने ग्रहैर्युक्तोऽथवेक्षिते"; JS 1.3.2',
            ),
            ("Aspect = rasi drishti", "T1", "Jaimini context"),
            ("Name Sreemanta", "T3", "DB label"),
            ('DB "2nd from AL" (JUS 1.3.15)', "T3", "engine DB"),
        ],
        simple("SREEMANTA"),
        [
            ("T1", "occupied", "AL Ar; Sa Aq", "11th", "FORMED", "FORMED"),
            (
                "T2",
                "none",
                "11th from AL empty and unaspected",
                "N",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        options=[("arudha_dual_lord", '"stronger"', '"primary"', "P10")],
        prims=["P1", "P10", "P8"],
    )
)
A(
    unv(
        "Paramparagat Vivah Yoga",
        "D",
        "PARAMPARA",
        "lagna_lon, lon Moon/Jupiter",
        "Moon in 7th aspected by Jupiter (Bhrigu Samhita context)",
        "Bhrigu Samhita library dir: no named yoga (D-22)",
        """    IF H(Moon)=7 AND ASPECTS(Jupiter, 7) THEN RETURN RESULT("FORMED", TRUE, NONE, "PARAMPARA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "PARAMPARA.N")""",
        [
            (
                "T1",
                "allow TRUE",
                "Lagna Ar; Mo Li; Ju Ar",
                "7th aspect",
                "FORMED",
                "FORMED",
            )
        ],
    )
)
for nm, code, h in (
    ("Dhenu Yoga", "DHENU", 2),
    ("Saurya Yoga", "SAURYA", 3),
    ("Jaladhi Yoga", "JALADHI", 4),
    ("Astra Yoga", "ASTRA", 6),
    ("Kama Yoga", "KAMA", 7),
    ("Asura Yoga", "ASURA", 8),
    ("Khyati Yoga", "KHYATI", 10),
    ("Bhagya Yoga", "BHAGYA", 9),
):
    A(
        define(
            nm,
            code,
            "lagna_lon, lon of 7 grahas",
            f'''    h = {h}; L = LORD(h)                                                                 # PD 6.44
    s = EXISTS benefic (Jupiter, Venus, Mercury; Moon per P3) occupying h OR ASPECTS(benefic, h)
    g = H(L) NOT IN [6,8,12]                                        # good house (q08c)
    br = NOT COMBUST(L)                                             # भास्वर (P5)
    d = OWN(L) OR EXALTED(L)
    f = s AND g AND br AND d                                        # conjunctive (no वा): pd_bhava_conjunctive TRUE
    IF config.pd_bhava_conjunctive = FALSE THEN f = s AND (g OR (br AND d)) END IF    # Sastri "or"
{'    IF config.bhagya_rule = "db_l9_kendra" THEN f = H(L) IN [1,4,7,10] END IF' + chr(10) if code == "BHAGYA" else ""}    IF f THEN RETURN RESULT("FORMED", TRUE, NONE, "{code}.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, [s,g,br,d], "{code}.N")''',
            [
                (
                    f"House {h} with benefic occupation/aspect, lord in good house, brilliant, own/exalted",
                    "T0",
                    'PD 6.44 "भावैः सौम्ययुतेक्षितैस्तदधिपैः सुस्थानगैर्भास्वरैः स्वोच्चस्वर्क्षगतैः" (D-16)',
                ),
                ("Conjunctive default", "T0", "no वा in Sanskrit"),
                ('"or" reading', "T2", "Sastri translation"),
                ("Good house = not 6/8/12", "T0", "q08(c)"),
                ("Brilliant = not combust", "T1", "P5 orbs"),
            ]
            + (
                [("Raman 241 / DB L9 in kendra", "T2/T3", "options")]
                if code == "BHAGYA"
                else []
            ),
            simple(code),
            [
                (
                    "T1",
                    "formed",
                    f"lord of H{h} own sign in a good house, Jupiter aspects H{h}, lord ≥ orb from Sun",
                    "all four",
                    "FORMED",
                    "FORMED",
                ),
                (
                    "T2",
                    "combust lord",
                    "same with lord inside its combustion orb",
                    'conjunctive N; "or" F via g',
                    "NOT_FORMED",
                    "NOT_FORMED",
                ),
            ],
            options=[("pd_bhava_conjunctive", "TRUE", "FALSE", "D-16"), MOON_OPT]
            + (
                [("bhagya_rule", '"pd_6_44"', '"db_l9_kendra", "raman_241"', "audit_D")]
                if code == "BHAGYA"
                else []
            ),
            prims=["P1", "P2", "P3", "P4.1", "P5", "P8"],
        )
    )
DBO = {
    "rashmi yoga": (
        "Rashmi Yoga",
        "RASHMI",
        'Sun-Moon "ray connection" distinct from amavasya/purnima, without node interference',
        '"rashmi" hits are rays/rashmi-bala only; Saravali 1907 OCR 0 hits',
        "IF SIGN(Sun) ≠ SIGN(Moon) AND HOUSE_FROM(Sun,Moon) ≠ 7 AND T_ASPECT(Sun,Moon) AND no node with either  # DB wording operationalised (T3)",
    ),
    "satkalatra yoga": (
        "Satkalatra Yoga",
        "SATKAL",
        "L7 or Venus joined/aspecting Mercury or Jupiter",
        "Bhrigu Samhita dir: not named",
        "IF (JOINED or ASPECT)(LORD(7) OR Venus, Mercury OR Jupiter)",
    ),
    "subharya yoga": (
        "Subharya Yoga",
        "SUBHARYA",
        "L1 strong AND 2nd supported by benefics",
        "0 hits in all texts incl. Saravali 1907",
        "IF STRONG(LORD(1)) AND (benefic in or aspecting H2)",
    ),
    "bhu dhana yoga": (
        "Bhu Dhana Yoga",
        "BHUDHANA",
        "Venus + Rahu same sign (BNN)",
        "BNN read: Venus-Rahu only as occult/elopement (L1509, L4973)",
        "IF SIGN(Venus) = SIGN(Rahu)",
    ),
    "brahmanda buddhi yoga": (
        "Brahmanda Buddhi Yoga",
        "BRAHMANDA",
        "Mercury + Rahu same sign (BNN)",
        "BNN not named",
        "IF SIGN(Mercury) = SIGN(Rahu)",
    ),
    "brihat dhana yoga": (
        "Brihat Dhana Yoga",
        "BRIHATDHANA",
        "Venus+Rahu OR Jupiter+Venus same sign OR strong wealth links to 2/11",
        "not found in any library text",
        "IF SIGN(Venus)=SIGN(Rahu) OR SIGN(Jupiter)=SIGN(Venus)",
    ),
    "dattatreya yoga": (
        "Dattatreya Yoga",
        "DATTA",
        "Jupiter+Mercury+Sun conjunct or in 1-5-9",
        "BNN not named",
        "IF all three same sign OR mutually in 1/5/9",
    ),
    "guru gangadhara yoga": (
        "Guru Gangadhara Yoga",
        "GANGADHARA",
        "Saturn, Moon, Jupiter conjunct or mutual trines",
        "DB only (D-21); engine dispatched to Hara",
        "IF all three same sign OR mutually in 1/5/9",
    ),
    "sanjeevani yoga": (
        "Sanjeevani Yoga",
        "SANJEEVANI",
        "Jupiter and Venus in the same sign",
        "DB only (D-22)",
        "IF SIGN(Jupiter) = SIGN(Venus)",
    ),
    "sharada yoga": (
        "Sharada Yoga",
        "SHARADA",
        "L10 in 4 + L4 in 10 + L1 in kendra + Moon in 5/9 (Shuka Nadi)",
        "Suka Nadi not found; distinct from Sarada (BPHS 36.19)",
        "IF H(LORD(10))=4 AND H(LORD(4))=10 AND H(LORD(1)) IN kendra AND H(Moon) IN [5,9]",
    ),
    "sivaraja yoga": (
        "Sivaraja Yoga",
        "SIVARAJA",
        "Jupiter and Sun same sign or 1-5-9",
        "BNN not named; engine defines method twice",
        "IF SIGN(Jupiter)=SIGN(Sun) OR HOUSE_FROM(Sun,Jupiter) IN [5,9]",
    ),
    "tejo agni yoga": (
        "Tejo Agni Yoga",
        "TEJO",
        "Sun and Mars same sign or mutual aspect",
        "DB only",
        "IF SIGN(Sun)=SIGN(Mars) OR (ASPECTS(Sun,H(Mars)) AND ASPECTS(Mars,H(Sun)))",
    ),
    "ashta lakshmi yoga": (
        "Ashta Lakshmi Yoga",
        "ASHTAL",
        "(L4 & L9 in lagna aspected by Jupiter/Venus AND Moon in 7th) OR (Rahu in 6th AND Jupiter in kendra)",
        "DB only (D-21)",
        "IF (H(LORD(4))=1 AND H(LORD(9))=1 AND (ASPECTS(Jupiter,1) OR ASPECTS(Venus,1)) AND H(Moon)=7) OR (H(Rahu)=6 AND H(Jupiter) IN kendra)",
    ),
    "lakshmi-narayana yoga": (
        "Lakshmi-Narayana Yoga",
        "LNARAYANA",
        "Mercury and Venus conjoined in kendra or kona",
        "DB only (D-21)",
        "IF SIGN(Mercury)=SIGN(Venus) AND H(Venus) IN [1,4,5,7,9,10]",
    ),
    "vidya yoga": (
        "Vidya Yoga",
        "VIDYA",
        "L2 and L5 conjoined",
        "DB only (D-21)",
        "IF SIGN(LORD(2)) = SIGN(LORD(5))",
    ),
}
for key, (nm, code, db, srch, cond) in DBO.items():
    A(
        unv(
            nm,
            "D",
            code,
            "lagna_lon, lon of 9 grahas",
            db,
            srch,
            f'''    {cond.split("  #")[0]} THEN RETURN RESULT("FORMED", TRUE, NONE, "{code}.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "{code}.N")''',
            [
                (
                    "T1",
                    "allow TRUE",
                    "chart satisfying the DB condition literally",
                    "DB rule",
                    "FORMED",
                    "FORMED",
                )
            ],
            inputs=[LAG, G7, NOD],
        )
    )
for nm, code, n in (
    ("Parijata Yoga (Lomasa)", "DVPARI", 2),
    ("Gopura Yoga", "DVGOPURA", 4),
    ("Simhasana Yoga", "DVSIMHA", 5),
    ("Paravata Yoga", "DVPARAVATA", 6),
    ("Devaloka Yoga", "DVDEVA", 7),
    ("Brahmaloka Yoga", "DVBRAHMA", 8),
    ("Shakravahana Yoga", "DVSHAKRA", 9),
    ("Shridhama Yoga", "DVSHRI", 10),
):
    A(
        define(
            nm,
            code,
            "D1/2/3/7/9/10/12/16/30/60 signs of 7 grahas",
            f'''    P = [p IN 7 grahas with DV(p) {"= " if True else ""}{n}]          # DV = good-varga count (P13); "exact" default
    IF config.dv_count = "at_least" THEN P = [p with DV(p) >= {n}] END IF
    IF P EMPTY THEN RETURN RESULT("NOT_FORMED", FALSE, NONE, "{code}.N") END IF
    IF mode = "WITH" THEN P2 = [p IN P with NOT COMBUST(p) AND NOT DEBILITATED(p) AND NOT WAR_DEFEATED(p)]      # BPHS 6.53
        IF P2 EMPTY THEN RETURN RESULT("FORMED_CANCELLED", FALSE, P, "{code}.C") END IF
        RETURN RESULT("FORMED", TRUE, P2, "{code}.F") END IF
    RETURN RESULT("FORMED", TRUE, P, "{code}.F")''',
            [
                (
                    f"{n} good vargas in dashavarga",
                    "T0",
                    "BPHS 6.42-53 (Santhanam l.6681); BPHS 7.20 lists D10/D16/D60 (D-19)",
                ),
                ("Good = exalted, MT, own", "T0", "BPHS 6.42-53"),
                (
                    "Combust/debilitated/defeated spoils",
                    "T0 (war: T1)",
                    "BPHS 6.53 (audit_E §9); D-19 not located by red-team",
                ),
                ("DB Vargottama in the list", "T3", "engine DB"),
                ('"Lomasa" attribution', "T3", "name only"),
            ],
            [
                (f"{code}.N", "no planet with count", "both", "NOT_FORMED"),
                (f"{code}.C", "all such planets spoiled", "WITH", "FORMED_CANCELLED"),
                (f"{code}.F", "else", "both", "FORMED"),
            ],
            [
                (
                    "T1",
                    "formed",
                    f"a planet with exactly {n} good vargas, direct, not combust",
                    "count",
                    "FORMED",
                    "FORMED",
                ),
                (
                    "T2",
                    "spoiled",
                    "same planet debilitated in D1",
                    "WITH cancels",
                    "FORMED",
                    "FORMED_CANCELLED",
                ),
            ],
            inputs=[("dashavarga signs", "DV", "INPUT_MISSING"), G7],
            options=[("dv_count", '"exact"', '"at_least"', "T1")],
            prims=["P13", "P5", "P8"],
        )
    )
Y = Y_
