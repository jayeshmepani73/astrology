from common import (
    G7,
    LAG,
    MOON_OPT,
    NOD,
    unv,
    yoga_rule,
)

TJ = [
    LAG,
    G7,
    (
        "speed_deg_per_day per graha",
        "SWIFTER (P9)",
        "mean order used, RESULT flagged UNVERIFIED",
    ),
    ("karya house (default 10)", "K", "default 10"),
]
ORBO = (
    "tajika_orb_mode",
    '"swifter_own", inclusive (TN comm. 2.5-6; HR 3.3; q12b)',
    '"either_own" (max, q12), "moiety" (MODERN, T3), "tilaka12"',
    "T2 default",
)
SIG = """    L = LORD(1); K = LORD(config.karya_house)                    # G1 significators (audit_F)
    IF L = K THEN RETURN RESULT("NOT_EVALUABLE", FALSE, "L = K", "{c}.NE") END IF
    f, s = SWIFTER(L,K), the other                                # P9; tie → NOT_EVALUABLE
"""


def tajika_rule(name, code, body, ev, paths, tests, opts=(), gaps=(), moon_sig=False):
    b = (
        SIG.format(c=code)
        + (
            f'    IF Moon IN [L,K] THEN RETURN RESULT("NOT_EVALUABLE", FALSE, "Moon is a significator (ST 2.36)", "{code}.NE") END IF\n'
            if moon_sig
            else ""
        )
        + body
    )
    p = [
        (
            f"{code}.NE",
            "L = K, speed tie" + (" or Moon significator" if moon_sig else ""),
            "both",
            "NOT_EVALUABLE",
        )
    ] + list(paths)
    return yoga_rule(
        name,
        "F",
        "DEFINED (T0)",
        code,
        "lagna_lon, lon of 7 grahas",
        b,
        ev,
        p,
        tests,
        inputs=TJ,
        options=[ORBO] + list(opts),
        prims=["P1", "P9", "P8"],
        gaps=list(gaps)
        or ["none beyond tiers; Tajika has no cancellation layer, WITH = WITHOUT."],
    )


Y_ = []
A = Y_.append
A(
    yoga_rule(
        "Ikkabala Yoga",
        "F",
        "DEFINED (T0)",
        "IKKA",
        "lagna_lon, lon of 7 grahas",
        """    st = ALL p IN 7 grahas: H(p) IN [1,2,4,5,7,8,10,11]          # ST 2.17 (kendra + panaphara)
    yad = EXISTS pair (a,b) in angles/succedents with T_ASPECT(a,b)   # TYS 6.5 (Yadava), reported always
    r = st IF config.ikkavala_mode = "st" ELSE yad
    IF r THEN RETURN RESULT("FORMED", TRUE, [st,yad], "IKKA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, [st,yad], "IKKA.N")""",
        [
            (
                "All 7 planets in 1,2,4,5,7,8,10,11",
                "T0",
                "ST 2.17 (HR quote; audit_F §1)",
            ),
            ("Pair form", "T0 (rejected by Balabhadra)", "TYS 6.5"),
            ("Whole-sign houses", "T1", "bhava cusps absent; ALT HR 1.9 quadrant"),
        ],
        [
            ("IKKA.F", "selected form true", "both", "FORMED"),
            ("IKKA.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "all non-cadent",
                "Lagna Ar; planets in Ar, Ta, Cn, Le, Li",
                "all in 1,2,4,5,7",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "one cadent",
                "as T1 + Sa in Ge (H3)",
                "st false",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        inputs=[LAG, G7],
        options=[("ikkavala_mode", '"st"', '"yadava"', "red-team F-1")],
        prims=["P1", "P9", "P8"],
    )
)
A(
    yoga_rule(
        "Induvara Yoga",
        "F",
        "DEFINED (T0)",
        "INDU",
        "lagna_lon, lon of 7 grahas",
        """    IF ALL p IN 7 grahas: H(p) IN [3,6,9,12] THEN RETURN RESULT("FORMED", TRUE, NONE, "INDU.F") END IF     # ST 2.17
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "INDU.N")""",
        [
            (
                "All 7 planets in cadents 3,6,9,12",
                "T0",
                "ST 2.17 (engine Moon-benefic test is Wrong)",
            )
        ],
        [
            ("INDU.F", "all cadent", "both", "FORMED"),
            ("INDU.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Lagna Ar; planets only in Ge, Vi, Sg, Pi",
                "all cadent",
                "FORMED",
                "FORMED",
            ),
            ("T2", "one angular", "+ Ma in Ar", "fails", "NOT_FORMED", "NOT_FORMED"),
        ],
        inputs=[LAG, G7],
        prims=["P1", "P8"],
    )
)
A(
    tajika_rule(
        "Ithasala Yoga",
        "ITHA",
        """    IF NOT T_ASPECT(f,s) AND NOT boundary case THEN RETURN RESULT("NOT_FORMED", FALSE, "no sign aspect", "ITHA.N0") END IF
    IF RETRO(f) THEN RETURN RESULT("NOT_FORMED", FALSE, "swifter retrograde", "ITHA.N1") END IF        # HR 3.3
    d = DEG(s) - DEG(f)
    IF T_ASPECT AND 0 <= d <= 0.5 THEN RETURN RESULT("FORMED", TRUE, ["perfected", STRENGTH], "ITHA.F1") END IF   # TYS 6.7
    IF T_ASPECT AND 0.5 < d <= ORB THEN RETURN RESULT("FORMED", TRUE, ["ongoing", (ORB-d)/ORB*20, d*12 days], "ITHA.F2") END IF
    IF T_ASPECT AND -1 < d < 0 THEN RETURN RESULT("FORMED", TRUE, "within 1° past", "ITHA.F3") END IF         # TBh 4.10 comm.
    IF SIGN(s) = SIGN(f)+1 AND (30 - DEG f) + DEG s <= ORB THEN RETURN RESULT("FORMED", TRUE, "future boundary", "ITHA.F4") END IF   # Vamana
    RETURN RESULT("NOT_FORMED", FALSE, "future beyond orb / separated", "ITHA.N2")""",
        [
            (
                "Applying swifter within orb, sign aspect",
                "T0",
                "ST; Tajikalamkara (HR 3.3)",
            ),
            ("Perfected ≤ 0°30′", "T0", "TYS 6.7"),
            ("Swifter retrograde → none", "T0", "HR 3.3 (tradition)"),
            ("<1° past still ithasala", "T2", "ancient commentator on TBh 4.10"),
            ("Cross-sign future", "T0", "Vamana (HR quote)"),
            ("Strength, days", "T0", "HR 3.3; TYS 6.35"),
            ("Orb owner", "T2", "q12b"),
        ],
        [
            ("ITHA.N0", "no aspect, no boundary", "both", "NOT_FORMED"),
            ("ITHA.N1", "swifter retro", "both", "NOT_FORMED"),
            ("ITHA.F1", "perfected", "both", "FORMED"),
            ("ITHA.F2", "ongoing", "both", "FORMED"),
            ("ITHA.F3", "<1° past", "both", "FORMED"),
            ("ITHA.F4", "future boundary", "both", "FORMED"),
            ("ITHA.N2", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "ongoing",
                "Lagna Sc (L=Mars), K=L10=Sun; Ma 10 Ar (speed 0.6), Su 15 Le (speed 1.0) → f = Sun",
                "f=Sun DEG 15 > s=Mars 10: d = −5 → not applying; separated",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
            (
                "T2",
                "ongoing",
                "Lagna Sc; Ma 15 Ar (0.6), Su 10 Le (1.0); Ar→Le count 5",
                "f=Sun 10, s=Mars 15, d=5 ≤ 15 → strength (15−5)/15×20 = 13.333…",
                "FORMED",
                "FORMED",
            ),
            (
                "T3",
                "orb edge inclusive",
                "TYS 6.21: Ve 8, Ju 16 Pisces (same sign), Venus swifter orb 7",
                "d = 8 > 7 → default N2; either_own (9) → F2",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
    )
)
A(
    tajika_rule(
        "Isharafa Yoga",
        "ISH",
        """    IF NOT T_ASPECT(f,s) THEN RETURN RESULT("NOT_FORMED", FALSE, "no aspect", "ISH.N") END IF
    g = DEG(f) - DEG(s)
    IF g >= 1 AND g <= ORB THEN RETURN RESULT("FORMED", TRUE, [g*20/ORB, benefic_pair_flag, yadava_12_flag], "ISH.F") END IF     # TBh 4.10
    RETURN RESULT("NOT_FORMED", FALSE, g, "ISH.N")""",
        [
            ("Swifter ≥1° past slower within orb", "T0", "TBh 4.10; TBh 2.10 1° rule"),
            ("Benefic pair non-destructive (flag)", "T0", "Hillaja (HR)"),
            ("≥12° good (flag)", "T0", "TYS 6.12-13"),
        ],
        [
            ("ISH.F", "1 ≤ g ≤ orb", "both", "FORMED"),
            ("ISH.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Lagna Sc; Su 15 Le, Ma 10 Ar",
                "g=5, strength 5×20/15 = 6.666…",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "<1°",
                "Su 10.5, Ma 10",
                "g=0.5 → ithasala F3, not isharafa",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
    )
)
A(
    tajika_rule(
        "Nakta Yoga",
        "NAKTA",
        """    IF T_ASPECT(L,K) THEN RETURN RESULT("NOT_FORMED", FALSE, "lords aspect", "NAKTA.N0") END IF          # ST 2.25 (ALT within orbs TYS 6.14)
    FOR m IN 7 grahas - [L,K]:
        IF m swifter than both AND T_ASPECT(m,L) AND T_ASPECT(m,K) AND DEG(giver) <= DEG(m) <= DEG(receiver) AND gaps within orb AND ITHASALA(m, receiver)
           AND giver = SWIFTER(L,K) THEN RETURN RESULT("FORMED", TRUE, m, "NAKTA.F") END IF          # ST 2.25-27; HR 3.5 comm.
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "NAKTA.N")""",
        [
            ("No sign aspect between lords", "T0", "ST 2.25"),
            (
                "Swifter mediator aspects both, transfers light",
                "T0",
                "ST 2.25-27; HR 3.5 commentary (T2 for direction)",
            ),
        ],
        [
            ("NAKTA.N0", "lords aspect", "both", "NOT_FORMED"),
            ("NAKTA.F", "mediator found", "both", "FORMED"),
            ("NAKTA.N", "none", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Lagna Ar, karya_house 9 (L=Mars, K=Jupiter); Ma 5 Ar, Ju 12 Ta (2nd: no aspect); Mo 8 Cn (aspects Ar by 4, Ta by 3); Mars swifter than Jupiter = giver",
                "5 ≤ 8 ≤ 12; Moon applies to Jupiter within 12",
                "FORMED",
                "FORMED",
            ),
            ("T2", "lords aspect", "K in Le", "N0", "NOT_FORMED", "NOT_FORMED"),
        ],
    )
)
A(
    tajika_rule(
        "Yamaya Yoga",
        "YAMAYA",
        """    IF T_ASPECT(L,K) THEN RETURN RESULT("NOT_FORMED", FALSE, NONE, "YAMAYA.N0") END IF                     # TBh 4.13
    FOR m slower than both with T_ASPECT(m,L) AND T_ASPECT(m,K) AND DEG(giver) <= DEG(m) <= DEG(receiver) AND each gap <= ORB(m) AND giver = SWIFTER(L,K):
        RETURN RESULT("FORMED", TRUE, m, "YAMAYA.F")                                                       # ST 2.29-30
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "YAMAYA.N")""",
        [
            ("Slower mediator collects light, own orb", "T0", "TBh 4.13; ST 2.29-30"),
            ("Sahl variant", "T2", "reported only"),
        ],
        [
            ("YAMAYA.N0", "lords aspect", "both", "NOT_FORMED"),
            ("YAMAYA.F", "mediator", "both", "FORMED"),
            ("YAMAYA.N", "none", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Lagna Ta, karya_house 2 (L=Venus, K=Mercury); Me 4 Ar, Ve 10 Ta (no aspect); Sa 7 Le (aspects Ar 5th, Ta 4th); Mercury swifter",
                "gaps 3,3 ≤ 9",
                "FORMED",
                "FORMED",
            )
        ],
    )
)
A(
    tajika_rule(
        "Manau Yoga",
        "MANAU",
        """    IF NOT ITHASALA(f,s) THEN RETURN RESULT("NOT_FORMED", FALSE, NONE, "MANAU.N0") END IF
    FOR m IN [Mars,Saturn] - [L,K]: IF HOUSE_FROM(m,f) IN [1,4,7,10] AND ABS(DEG m - DEG f) <= ORB(m) THEN RETURN RESULT("FORMED", TRUE, m, "MANAU.F") END IF   # TYS 6.19; MJ 3.8
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "MANAU.N")""",
        [
            ("Ithasala present", "T0", "TYS 6.19"),
            (
                "Mars/Saturn inimical aspect (1/4/7/10) on swifter within malefic own orb",
                "T0",
                "TYS 6.19; Samarasimha MJ 3.8",
            ),
            ("Haribhatta variant", "T2", "reported"),
        ],
        [
            ("MANAU.N0", "no ithasala", "both", "NOT_FORMED"),
            ("MANAU.F", "malefic cut", "both", "FORMED"),
            ("MANAU.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "T2 of Ithasala (f=Sun 10 Le) + Sa 12 Sc (4th from Le)",
                "|12−10|=2 ≤ 9",
                "FORMED",
                "FORMED",
            )
        ],
    )
)
A(
    tajika_rule(
        "Kamboola Yoga",
        "KAMB",
        """    IF NOT ITHASALA(f,s) THEN RETURN RESULT("NOT_FORMED", FALSE, NONE, "KAMB.N0") END IF
    hits = [x IN [L,K] with ITHASALA(Moon,x) or ITHASALA(x,Moon)]
    IF (config.kamboola_moon = "both" AND COUNT(hits) = 2) OR (config.kamboola_moon = "either" AND COUNT(hits) >= 1) THEN
        RETURN RESULT("FORMED", TRUE, [GRADE16(Moon, hits), mean strength, ST 2.53 flag], "KAMB.F") END IF   # ST 2.36-47, 2.53-54; HR 3.6
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KAMB.N")""",
        [
            ("Lords ithasala and Moon ithasala with them", "T0", "ST 2.36"),
            ("Both (Balabhadra) default; either ALT", "T0", "HR; TYS 6.24"),
            (
                "16 grades; friendship = aspect scheme",
                "T0",
                "ST 2.37-47; TN 2.22-27 (q12)",
            ),
            (
                "Sandhi width 1″",
                "T3 (operational)",
                "ST 2.42 commentary gives no number",
            ),
        ],
        [
            ("KAMB.N0", "no ithasala", "both", "NOT_FORMED"),
            ("KAMB.F", "Moon links", "both", "FORMED"),
            ("KAMB.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Ithasala T2 + Mo 9 Sg (aspects Ar 5th/Le 9th; Moon swifter, DEG 9 < 10, < 15)",
                "Moon applies to both",
                "FORMED",
                "FORMED",
            )
        ],
        opts=[
            ("kamboola_moon", '"both"', '"either" (TYS 6.24)', "HR"),
            ("kamboola_friendship", '"aspect"', '"tajikasara_73"', "q12"),
            ("sandhi_arcsec", "1.0", "None", "T3"),
        ],
        moon_sig=True,
    )
)
A(
    tajika_rule(
        "Gairi-Kamboola Yoga",
        "GAIRI",
        """    IF NOT ITHASALA(f,s) THEN RETURN RESULT("NOT_FORMED", FALSE, NONE, "GAIRI.N0") END IF
    IF NOT T_ASPECT(L,Moon) AND NOT T_ASPECT(K,Moon) AND Moon has no present ithasala AND Moon future-boundary ithasala with P in next sign THEN
        RETURN RESULT("FORMED", TRUE, "auspicious" IF next sign is own/exaltation of P ELSE "evil", "GAIRI.F") END IF     # TYS 6.25-26; ST 2.58-60
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "GAIRI.N")""",
        [
            (
                "Moon void, at sign end, future ithasala in next sign",
                "T0",
                "TYS 6.25-26; ST 2.58-60",
            )
        ],
        [
            ("GAIRI.N0", "no ithasala", "both", "NOT_FORMED"),
            ("GAIRI.F", "conditions", "both", "FORMED"),
            ("GAIRI.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Ithasala T2 (Ar/Le) + Mo 29.5 Ta (Le→Ta count 10: aspected by K)",
                "Moon sign aspected by K → fails",
                "NOT_FORMED",
                "NOT_FORMED",
            )
        ],
        moon_sig=True,
    )
)
A(
    tajika_rule(
        "Khallasara Yoga",
        "KHALL",
        """    m = NOT T_ASPECT(Moon,L) AND NOT T_ASPECT(Moon,K)
    lk = ITHASALA(f,s)
    IF m AND (lk IF config.khallasara_mode = "tys" ELSE NOT lk) THEN RETURN RESULT("FORMED", TRUE, NONE, "KHALL.F") END IF   # TYS 6.27; ALT Jirnatajika
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KHALL.N")""",
        [
            (
                "Moon unconnected, lords in ithasala",
                "T0",
                "TYS 6.27 (Balabhadra default)",
            ),
            ("Lords without ithasala", "T0", "Jirnatajika (ALT)"),
        ],
        [
            ("KHALL.F", "conditions", "both", "FORMED"),
            ("KHALL.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Ithasala T2 (Ma Ar, Su Le); Mo in Ta (2nd from Ar; Leo→Ta = 10 → aspect)",
                "Moon aspects Sun → N",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
            (
                "T2",
                "formed",
                "Ma 15 Ar, Su 10 Le; Mo in Vi (Ar→Vi count 6, Le→Vi count 2: no aspect)",
                "m true, lk true",
                "FORMED",
                "FORMED",
            ),
        ],
        opts=[("khallasara_mode", '"tys"', '"jirna"', "T0 both")],
        moon_sig=True,
    )
)
A(
    tajika_rule(
        "Rudda Yoga",
        "RUDDA",
        """    IF NOT ITHASALA(f,s) THEN RETURN RESULT("NOT_FORMED", FALSE, NONE, "RUDDA.N0") END IF
    IF EXISTS x IN [L,K]: RETRO(x) OR COMBUST(x) OR H(x) IN [6,8,12] THEN RETURN RESULT("FORMED", TRUE, [x, TBh 4.26 timing], "RUDDA.F") END IF   # TYS 6.28
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "RUDDA.N")""",
        [
            ("Ithasala with significator retro/set/6-8-12", "T0", "TYS 6.28"),
            ("Combustion (set) orbs", "T0", "P5 (Surya Siddhanta)"),
            ("Timing", "T0", "TBh 4.26"),
            ('"Approaching rays", "overcome"', "no source", "not evaluated"),
        ],
        [
            ("RUDDA.N0", "no ithasala", "both", "NOT_FORMED"),
            ("RUDDA.F", "spoiler", "both", "FORMED"),
            ("RUDDA.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Ithasala T2 with Mars retrograde",
                "spoiler",
                "FORMED",
                "FORMED",
            )
        ],
    )
)
A(
    tajika_rule(
        "Duphali-Kuttha Yoga",
        "DUPH",
        """    IF ITHASALA(f,s) AND DIGNIFIED_T(s) AND NOT DIGNIFIED_T(f) THEN RETURN RESULT("FORMED", TRUE, NONE, "DUPH.F") END IF   # TBh 4.27; dignity = own/exalt/decan
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "DUPH.N")""",
        [("Slower dignified, swifter undignified, ithasala", "T0", "TBh 4.27")],
        [
            ("DUPH.F", "conditions", "both", "FORMED"),
            ("DUPH.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Ithasala T2: s = Mars 15 Ar (own), f = Sun 10 Le — Sun own sign → dignified",
                "f dignified → N",
                "NOT_FORMED",
                "NOT_FORMED",
            )
        ],
    )
)
A(
    tajika_rule(
        "Dutthottha-Davira Yoga",
        "DUTT",
        """    w = weak(x) := FALLEN(x) OR ENEMY_DOMICILE(x)                     # operational (T3)
    form1 = w(L) AND w(K) AND ITHASALA(f,s) AND EXISTS dignified third planet with ithasala to L or K
    form2 = two dignified planets swifter than weaker slower significator, both ithasala with it
    IF form1 OR form2 THEN RETURN RESULT("FORMED", TRUE, [form1,form2], "DUTT.F") END IF       # Jirnatajika (HR quote)
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "DUTT.N")""",
        [
            ("Forms 1 and 2", "T0", "Jirnatajika (HR)"),
            ('"Weak" = fall/enemy domicile', "T3", "operational"),
        ],
        [
            ("DUTT.F", "form", "both", "FORMED"),
            ("DUTT.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "none",
                "Ithasala T2 chart (both dignified)",
                "form1 fails",
                "NOT_FORMED",
                "NOT_FORMED",
            )
        ],
    )
)
A(
    tajika_rule(
        "Tambira Yoga",
        "TAMB",
        """    IF ITHASALA(L,K) OR ISHRAFA(L,K) THEN RETURN RESULT("NOT_FORMED", FALSE, NONE, "TAMB.N0") END IF
    IF EXISTS x IN [L,K] dignified at sign end, swifter than dignified P in next sign, (30-DEG x)+DEG P <= ORB(x) THEN RETURN RESULT("FORMED", TRUE, [x,P], "TAMB.F") END IF   # Hayanasindhu
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "TAMB.N")""",
        [
            (
                "Dignified significator transfers to dignified planet in next sign",
                "T0",
                "Hayanasindhu (HR quote)",
            )
        ],
        [
            ("TAMB.N0", "lords connected", "both", "NOT_FORMED"),
            ("TAMB.F", "conditions", "both", "FORMED"),
            ("TAMB.N", "else", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "text example",
                "Sa 29 Aq (own, true speed > Jupiter), Ju 5 Pi (own)",
                "(30−29)+5 = 6 ≤ 9",
                "FORMED",
                "FORMED",
            )
        ],
    )
)
A(
    yoga_rule(
        "Kuttha Yoga",
        "F",
        "DEFINED (T0)",
        "KUTTHA",
        "lagna_lon, lon of 7 grahas",
        """    FOR p IN 7 grahas:
        IF DIGNIFIED_T(p) AND H(p) IN [1,4,7,10] AND (joined or aspected by Jupiter/Venus/Mercury/Moon) AND NO malefic contact AND NOT COMBUST(p) AND NOT RETRO(p)
           THEN RETURN RESULT("FORMED", TRUE, p, "KUTTHA.F") END IF          # TBh 4.29a
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "KUTTHA.N")""",
        [
            (
                "Dignified, angular, benefic contact, no malefic, direct, not set",
                "T0",
                "TBh 4.29a",
            ),
            ("Mercury/Moon benefic", "T1", "convention; Moon per P3"),
            ("Kala-bala", "no source", "not evaluated"),
        ],
        [
            ("KUTTHA.F", "some planet", "both", "FORMED"),
            ("KUTTHA.N", "none", "both", "NOT_FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Lagna Ar; Ma 10 Ar (own, direct); Su 40 Ta (count 2, no aspect; 30° > 17 not combust); Sa 160 Vi (count 6); Ju 250 Sg (Sg→Ar count 5 aspect)",
                "benefic aspect, no malefic",
                "FORMED",
                "FORMED",
            )
        ],
        inputs=TJ,
        options=[MOON_OPT],
        prims=["P1", "P3", "P5", "P9", "P8"],
    )
)
A(
    yoga_rule(
        "Durpaha Yoga",
        "F",
        "DEFINED (T0)",
        "DURPHA",
        "lagna_lon, lon of 7 grahas",
        """    FOR p IN 7 grahas:
        IF COMBUST(p) OR RETRO(p) OR malefic contact OR H(p) IN [6,8,12] OR SIGN(p) = 7th from own domicile OR ITHASALA with a fallen planet
           THEN collect p END IF                                   # TBh 4.30
    IF collected THEN RETURN RESULT("FORMED", TRUE, collected, "DURPHA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "DURPHA.N")""",
        [
            ("Any of six afflictions", "T0", "TBh 4.30"),
            ("Rahu mouth/tail, ST 2.73-74 Moon rules", "no source", "not evaluated"),
        ],
        [
            (
                "DURPHA.F",
                "any planet afflicted (reported per planet)",
                "both",
                "FORMED",
            ),
            ("DURPHA.N", "none", "both", "NOT_FORMED"),
        ],
        [("T1", "formed", "Sa retrograde", "retro", "FORMED", "FORMED")],
        inputs=TJ,
        prims=["P1", "P5", "P9", "P8"],
    )
)
A(
    yoga_rule(
        "Mangal Dosha",
        "F",
        "DEFINED (T0 houses; T0/T1 cancellations)",
        "MANGAL",
        "lagna_lon, lon Mars/Moon/Venus/Jupiter",
        """    hs = [1,4,7,8,12] IF config.mangal_scheme = "A" ELSE [2,4,7,8,12]          # R-KJ-01 (q11, q11b)
    refs = [lagna] + ([Moon, Venus] IF config.mangal_refs = "lagna_moon_venus" ELSE [])   # R-KJ-02
    hit = [r IN refs with HOUSE_FROM(r, Mars) IN hs]
    IF hit EMPTY THEN RETURN RESULT("NOT_FORMED", FALSE, NONE, "MANGAL.N") END IF
    IF mode = "WITH" THEN
        IF sign exception (R-KJ-03 table for the house) THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "R-KJ-03", "MANGAL.C1") END IF
        IF JOINED(Mars, Jupiter) OR JOINED(Mars, Moon) THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "R-KJ-04", "MANGAL.C2") END IF
        IF config.mangal_mg_options AND (R-KJ-07 OR R-KJ-09) THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "Muhurta Ganapati", "MANGAL.C3") END IF
    END IF
    RETURN RESULT("FORMED", TRUE, hit, "MANGAL.F")""",
        [
            (
                "Scheme A houses 1,12,4,7,8",
                "T0",
                "anonymous verse in Piyushadhara comm. on MC 6.7 (q11b; RULESET R-KJ-01)",
            ),
            ("Scheme B 2,12,4,7,8", "T0 variant", "Raman Muhurtha p98 (Kerala verse)"),
            ("From lagna, Moon, Venus", "T0", "Raman Muhurtha p98-99 (R-KJ-02)"),
            (
                "Sign exceptions",
                "T0 (secondary)",
                "Raman Muhurtha p99-100; Muhurta Ganapati 63 (R-KJ-03/08)",
            ),
            ("Mars with Jupiter/Moon cancels", "T0", "Raman Muhurtha p100 (R-KJ-04)"),
            (
                "Saturn 7/1/5/8/10; strong Ju/Ve in 1/7; Mars retro/debilitated/enemy/combust",
                "T1",
                "Muhurta Ganapati 62, 64, 66 (R-KJ-07/09), options off",
            ),
            ("Mutual dosha (R-KJ-05)", "T0", "matchmaking only, not natal"),
        ],
        [
            ("MANGAL.N", "Mars not in houses", "both", "NOT_FORMED"),
            ("MANGAL.C1", "sign exception", "WITH", "FORMED_CANCELLED"),
            ("MANGAL.C2", "Mars with Ju/Mo", "WITH", "FORMED_CANCELLED"),
            ("MANGAL.C3", "MG option", "WITH", "FORMED_CANCELLED"),
            ("MANGAL.F", "else", "both", "FORMED"),
        ],
        [
            (
                "T1",
                "formed",
                "Lagna Ge; Ma 250 Sg (H7)",
                "H7; Sg not a 7th exception (Cp/Cn)",
                "FORMED",
                "FORMED",
            ),
            (
                "T2",
                "exception",
                "Lagna Cn; Ma 280 Cp (H7)",
                "R-KJ-03 7th Cp",
                "FORMED",
                "FORMED_CANCELLED",
            ),
            (
                "T3",
                "scheme B",
                "Lagna Ar; Ma 40 Ta (H2)",
                "A: N; B: F",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        inputs=[LAG, G7],
        options=[
            ("mangal_scheme", '"A"', '"B"', "q11 — T0"),
            ("mangal_refs", '"lagna"', '"lagna_moon_venus"', "R-KJ-02"),
            ("mangal_mg_options", "FALSE", "TRUE", "q11b — T1"),
        ],
        prims=["P1", "P8"],
        gaps=[
            "doshas/engine.py uses {1,2,4,7,8,12} (union, no source) — default here is Scheme A."
        ],
    )
)
A(
    unv(
        "Pitra Dosha",
        "F",
        "PITRA",
        "lagna_lon, lon Sun/Rahu/Saturn",
        "Engine modern convention (Sun afflicted by Rahu/Saturn, 9th house affliction)",
        "BPHS purvajanma-shapa chapter gives different (curse) rules; audit_F #38 modern",
        """    IF JOINED(Sun, Rahu) OR JOINED(Sun, Saturn) OR malefic in H9 THEN RETURN RESULT("FORMED", TRUE, NONE, "PITRA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "PITRA.N")""",
        [("T1", "allow TRUE", "Su, Ra same sign", "joined", "FORMED", "FORMED")],
        inputs=[LAG, G7, NOD],
        gaps=[
            "Owner option: map to BPHS purvajanma-shapa (pitri-shapa) verses instead; not drafted (outside input set)."
        ],
    )
)
A(
    dict(
        name="Kaalsarp (doshas module)",
        batch="F",
        status="ALIAS → Kaal Sarp Yoga (batch E)",
        method="doshas.check_kaalsarp",
        prims=["P8"],
        note="Routes to kaal_sarp_yoga.md; same rule, same NO SOURCE status.",
        inputs=[G7, NOD],
        options=[],
        evidence=[
            (
                "Same rule as Kaal Sarp Yoga",
                "T3 (no source)",
                "audit_F #36; audit_E pass 4",
            )
        ],
        pseudo="FUNCTION EVALUATE_KAALSARP_ALIAS(chart, config, mode)\n    RETURN EVALUATE_KAALSARP(chart, config, mode)\nEND FUNCTION",
        paths=[("ALIAS", "delegates", "both", "as kaal_sarp_yoga.md")],
        tests=[("T1", "alias", "any", "delegates", "= Kaal Sarp", "= Kaal Sarp")],
        gaps=["none"],
    )
)
SS = {
    "Sun": "0,7,11,12,18,20,25",
    "Mon": "3,4,7,16,21",
    "Tue": "0,2,8,25",
    "Wed": "2,3,4,12,16",
    "Thu": "0,6,7,16,26",
    "Fri": "0,6,16,21,26",
    "Sat": "3,14,21",
}
A(
    yoga_rule(
        "Sarvartha-Siddhi Yoga",
        "F",
        "DEFINED (T0, OCR-transcribed)",
        "SARVA",
        "vara, nakshatra index (27, 0 = Ashwini)",
        """    T = table below (MC 1.28-29)
"""
        + "\n".join(f"    T[{k}] = [{v}]" for k, v in SS.items())
        + """
    IF config.sarva_wed = "commentary" THEN T[Wed] = [2,8,12,16] END IF            # Ashlesha for Rohini/Mrigashira
    IF config.sarva_fri = "commentary" THEN T[Fri] = [0,6,10,21,26] END IF         # P.Phalguni for Anuradha
    IF nak IN T[vara] THEN RETURN RESULT("FORMED", TRUE, [vara,nak], "SARVA.F") END IF
    RETURN RESULT("NOT_FORMED", FALSE, NONE, "SARVA.N")""",
        [
            (
                "Weekday × nakshatra table",
                "T0 (verse transcribed from OCR, q10)",
                "MC 1.28-29 (Khemraj ed. l.934-946)",
            ),
            (
                "Mercury/Venus commentary variants",
                "T2",
                "Mahidhara Hindi commentary (q10)",
            ),
            (
                "Engine table (Sun +3, Tue +12, Wed +24/25, Fri 16→10 etc.)",
                "T3",
                'panchang-core "package rule mappings" (audit_F #41)',
            ),
        ],
        [
            ("SARVA.F", "nak in T[vara]", "both", "FORMED"),
            ("SARVA.N", "else", "both", "NOT_FORMED"),
        ],
        [
            ("T1", "Sunday Pushya", "vara Sun, nak 7", "in list", "FORMED", "FORMED"),
            (
                "T2",
                "Friday Anuradha",
                "vara Fri, nak 16",
                "verse default in; commentary → N",
                "FORMED",
                "FORMED",
            ),
            (
                "T3",
                "Sunday Rohini",
                "vara Sun, nak 3",
                "engine-only entry",
                "NOT_FORMED",
                "NOT_FORMED",
            ),
        ],
        inputs=[
            ("vara (sunrise-based weekday)", "table", "INPUT_MISSING"),
            ("nakshatra index", "table", "INPUT_MISSING"),
        ],
        options=[
            ("sarva_wed", '"verse"', '"commentary"', "q10"),
            ("sarva_fri", '"verse"', '"commentary"', "q10"),
        ],
        prims=["P8"],
        gaps=[
            "Owner decision resolved: verse table default (q10); applies to panchang-core, nirnay and astrology together — change not made in those repos."
        ],
    )
)
Y = Y_
