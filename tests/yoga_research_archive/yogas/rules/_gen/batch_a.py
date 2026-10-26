from render import write

B = "A"
LAG = ("lagna_lon", "house refs", "INPUT_MISSING")


def planet_input(p, why="formation"):
    return (f"lon_{p}", why, "INPUT_MISSING")


ALL7 = ("lon of all SEVEN_GRAHAS", "occupancy tests (P8)", "INPUT_MISSING")
STATES = (
    "planetary_states (combust, retrograde, speed)",
    "COMBUST / RETROGRADE",
    "fallback to P5 orb computation; if lon_sun missing → INPUT_MISSING",
)
NB = "No retrograde, combustion, degree/orb, nakshatra/pada or avastha qualifier is stated for this yoga in any text read (audit qualifier sweep); such nodes are deliberately absent and tests pin that they are ignored."
Y = []


# ---------- Sunapha / Anapha / Durudhara
def moonocc(name, houses, label, cite, extra_ev=()):
    hs = " AND ".join(f"occupied_{h}" for h in houses)
    pre = "\n".join(
        f"    SET occupied_{h} TO EXISTS p IN SEVEN_GRAHAS WITH NON_SUN(p) AND p <> Moon AND HOUSE_FROM(SIGN(lon_moon), SIGN(lon_p)) = {h}"
        for h in (2, 12)
    )
    code = label.upper()
    return dict(
        name=name,
        batch=B,
        status="DEFINED (T0)",
        method="_check_sunapha/_check_anapha/_check_durudhara (deduped, audit_A 0016)",
        prims=[
            "PRESENT",
            "SIGN",
            "HOUSE_FROM",
            "NON_SUN",
            "SEVEN_GRAHAS",
            "NODES",
            "MOON_WAXING",
            "P8",
        ],
        inputs=[
            planet_input("moon"),
            ALL7,
            (
                "lon_sun",
                "MOON_WAXING (grade only)",
                "formation unaffected; grade reported FULL with flag SUN_MISSING_GRADE_UNVERIFIED",
            ),
        ],
        options=[
            (
                "include_nodes",
                "FALSE",
                "TRUE (count Rahu/Ketu)",
                "Raman excludes nodes (audit_A row 3) — T2",
            ),
            (
                "waning_moon_weakens",
                "TRUE (report grade)",
                "FALSE",
                "Hora Sara 19.7 (audit_A source table) — T0",
            ),
        ],
        evidence=[
            (f"Non-Sun planet(s) in house(s) {houses} from Moon", "T0", cite),
            ("Sun excluded", "T0", "BPHS 37.7-10; Saravali 13.1; HS 19.1 (audit_A)"),
            ("Nodes excluded by default", "T2", "Raman 300 (audit_A row 3)"),
            (
                "Waning Moon weakens (grade, not cancellation)",
                "T0",
                "Hora Sara 19.7 (audit_A)",
            ),
            ("0.0° longitude is present", "T0 (defect fix)", "audit_A Systemic 1"),
        ]
        + list(extra_ev),
        pseudo=f'''FUNCTION EVALUATE_{code}(chart, config, mode)
    IF NOT PRESENT(lon_moon) THEN RETURN RESULT("INPUT_MISSING", FALSE, "lon_moon", "{code}.P0") END IF
    IF ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "{code}.P0b") END IF
{pre}
    IF config.include_nodes = TRUE THEN
        SET occupied_2 TO occupied_2 OR node_in_house_2_from_moon
        SET occupied_12 TO occupied_12 OR node_in_house_12_from_moon
    END IF
    IF {hs}{" AND NOT occupied_12" if houses == [2] else " AND NOT occupied_2" if houses == [12] else ""} THEN
        IF config.waning_moon_weakens = TRUE AND PRESENT(lon_sun) AND NOT MOON_WAXING(chart, config) THEN
            RETURN RESULT("FORMED", TRUE, grade = "WEAKENED_WANING_MOON", "{code}.P1")
        ELSE
            RETURN RESULT("FORMED", TRUE, grade = "FULL", "{code}.P2")
        END IF
    ELSE
        RETURN RESULT("NOT_FORMED", FALSE, occupancy_2_12, "{code}.P3")
    END IF
END FUNCTION
# No cancellation node exists in the cited texts; WITH and WITHOUT modes are identical.'''
        if houses != [2, 12]
        else f'''FUNCTION EVALUATE_{code}(chart, config, mode)
    IF NOT PRESENT(lon_moon) THEN RETURN RESULT("INPUT_MISSING", FALSE, "lon_moon", "{code}.P0") END IF
    IF ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "{code}.P0b") END IF
{pre}
    IF config.include_nodes = TRUE THEN
        SET occupied_2 TO occupied_2 OR node_in_house_2_from_moon
        SET occupied_12 TO occupied_12 OR node_in_house_12_from_moon
    END IF
    IF occupied_2 AND occupied_12 THEN
        IF config.waning_moon_weakens = TRUE AND PRESENT(lon_sun) AND NOT MOON_WAXING(chart, config) THEN
            RETURN RESULT("FORMED", TRUE, grade = "WEAKENED_WANING_MOON", "{code}.P1")
        ELSE
            RETURN RESULT("FORMED", TRUE, grade = "FULL", "{code}.P2")
        END IF
    ELSE
        RETURN RESULT("NOT_FORMED", FALSE, occupancy_2_12, "{code}.P3")
    END IF
END FUNCTION
# No cancellation node exists in the cited texts; WITH and WITHOUT modes are identical.''',
        paths=[
            (f"{code}.P0/P0b", "Moon or any graha missing", "both", "INPUT_MISSING"),
            (
                f"{code}.P1",
                "pattern holds AND Moon waning",
                "both",
                "FORMED, grade WEAKENED_WANING_MOON",
            ),
            (
                f"{code}.P2",
                "pattern holds AND (Moon waxing OR option off OR Sun missing)",
                "both",
                "FORMED, grade FULL",
            ),
            (f"{code}.P3", "pattern fails", "both", "NOT_FORMED"),
        ],
        tests=_moontests(code, houses),
        gaps=[
            "Sunapha/Anapha exclusivity: whether Sunapha requires the 12th to be EMPTY (else Durudhara) is implied by the three-way BPHS 37.7-10 split; T1. Engine reports Durudhara separately — confirm whether Sunapha/Anapha should also fire when Durudhara fires (default here: NO, mutually exclusive)."
            if houses != [2, 12]
            else "Saravali 13.3 180 permutations are result-level only (no formation effect).",
            "Waning-Moon threshold = G-PRIM-3.",
            NB,
        ],
    )


def _moontests(code, h):
    two = h in ([2], [2, 12])
    twelve = h in ([12], [2, 12])

    def exp(a, b):
        return "FORMED" if (a == two and b == twelve) else "NOT_FORMED"

    return [
        (
            "T1",
            "0°/360 boundary",
            "Moon 359.9 (Pisces); Mars 0.0 (Aries); others in houses 4–10 from Moon; Sun 200",
            "SIGN(359.9)=11, SIGN(0.0)=0 → HOUSE_FROM(11,0)=2 → occupied_2=T; Mars 0.0 PRESENT (not missing)",
            exp(True, False),
            exp(True, False),
        ),
        (
            "T2",
            "sign cusp",
            "Moon 29.999 Aries; Venus 30.0 (Taurus); others houses 4–10; Sun 300",
            "SIGN(29.999)=0, SIGN(30.0)=1 → Venus house 2 from Moon → occupied_2=T",
            exp(True, False),
            exp(True, False),
        ),
        (
            "T3",
            "12th only",
            "Moon 45 (Taurus); Saturn 10 (Aries); others 4–10 from Moon",
            "HOUSE_FROM(1,0)=12 → occupied_12=T, occupied_2=F",
            exp(False, True),
            exp(False, True),
        ),
        (
            "T4",
            "Sun excluded",
            "Moon 45 (Taurus); Sun 75 (Gemini) only planet adjacent; others 4–10",
            "Sun in 2nd but NON_SUN fails → occupied_2=F",
            exp(False, False),
            exp(False, False),
        ),
        (
            "T5",
            "node excluded",
            "Moon 45; Rahu 75 only in 2nd; include_nodes=FALSE",
            "occupied_2=F",
            exp(False, False),
            exp(False, False),
        ),
        (
            "T6",
            "waning grade",
            "Moon 45, Sun 100 (elong 305 → waning); Mars 75; Saturn 15",
            "MOON_WAXING: e=NORM(45−100)=305 >180 → FALSE → grade WEAKENED if formed",
            "grade WEAKENED where FORMED",
            "same",
        ),
        (
            "T7",
            "retrograde/combust ignored",
            "as T1 but Mars retrograde and combust",
            "no retrograde/combust node → identical to T1",
            exp(True, False),
            exp(True, False),
        ),
        (
            "T8",
            "missing input",
            "lon_moon missing",
            "P0",
            "INPUT_MISSING",
            "INPUT_MISSING",
        ),
        (
            "T9",
            "missing other graha",
            "Saturn missing",
            "P0b (not treated as absent)",
            "INPUT_MISSING",
            "INPUT_MISSING",
        ),
    ]


Y.append(
    moonocc(
        "sunapha yoga",
        [2],
        "sunapha",
        "BPHS 37.7-10; PD 6.5; Saravali 13.1; HS 19.1 (audit_A rows 3, 20)",
    )
)
Y.append(
    moonocc(
        "anapha yoga",
        [12],
        "anapha",
        "BPHS 37.7-10; PD 6.5; Saravali 13.1; HS 19.1 (audit_A row 3)",
    )
)
Y.append(
    moonocc(
        "durudhara",
        [2, 12],
        "durudhara",
        "BPHS 37.7-10 (audit_A row 12)",
        [("180 permutations (results only)", "T0", "Saravali 13.3 (audit_A row 12)")],
    )
)


def ysimple(**k):
    k.setdefault("batch", B)
    k.setdefault("prims", [])
    Y.append(k)


def miss(c, what="lon_moon"):
    return (
        "T-MISS",
        "missing input",
        f"{what} missing",
        f"P8 → {c}.P0",
        "INPUT_MISSING",
        "INPUT_MISSING",
    )


# ---------- Vesi / Vasi / Ubhayachari
for nm, code, hs, cond in [
    ("vesi yoga", "VESI", [2], "occ_2 AND NOT occ_12"),
    ("vasi", "VASI", [12], "occ_12 AND NOT occ_2"),
    ("ubhayachari", "UBHAYACHARI", [2, 12], "occ_2 AND occ_12"),
]:
    ysimple(
        name=nm,
        status="DEFINED (T0)",
        method="_check_vesi/_check_vasi/_check_ubhayachari (audit_A rows 21–23)",
        prims=[
            "PRESENT",
            "SIGN",
            "HOUSE_FROM",
            "SEVEN_GRAHAS",
            "IS_BENEFIC",
            "OWN/EXALTED",
            "P8",
        ],
        inputs=[
            planet_input("sun"),
            ALL7,
            ("dignity table", "quality detail", "dignified = UNKNOWN"),
        ],
        options=[
            (
                "sun_yoga_min_planets",
                "1",
                '3 (HS 19.9 translator parenthesis "3 or more", unconfirmed in Sanskrit)',
                "audit_A source table — T4",
            ),
            (
                "sun_yoga_exclusive",
                "TRUE (Vesi/Vasi exclusive of Ubhayachari)",
                "FALSE",
                "T1 inference from the three-way split in BPHS 38.1-4",
            ),
        ],
        evidence=[
            (
                f"Non-Moon planet in house(s) {hs} from Sun",
                "T0",
                "BPHS 38.1-4; PD 6.8; HS 19.9 (audit_A rows 21–23)",
            ),
            (
                "Moon excluded (nodes excluded)",
                "T0",
                'BPHS 38.1-4; HS 19.9 "Moon excluded" (audit_A)',
            ),
            (
                "Quality: benefic → subha, malefic → papa, both → mishra",
                "T0",
                "JP 7.121-124 (progress_A_pass1)",
            ),
            (
                'Planets in own/friend/exalted → "king-like" detail',
                "T0",
                "JP 7.121-124 (progress_A_pass1)",
            ),
            (
                '"3 or more planets" threshold',
                "T4",
                "HS 19.9 translator note only (audit_A)",
            ),
        ],
        pseudo=f'''FUNCTION EVALUATE_{code}(chart, config, mode)
    IF NOT PRESENT(lon_sun) THEN RETURN RESULT("INPUT_MISSING", FALSE, "lon_sun", "{code}.P0") END IF
    IF ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "{code}.P0b") END IF
    SET set_2 TO ALL p IN SEVEN_GRAHAS WITH p NOT IN {{Sun, Moon}} AND HOUSE_FROM(SIGN(lon_sun), SIGN(lon_p)) = 2
    SET set_12 TO ALL p IN SEVEN_GRAHAS WITH p NOT IN {{Sun, Moon}} AND HOUSE_FROM(SIGN(lon_sun), SIGN(lon_p)) = 12
    SET occ_2 TO COUNT(set_2) >= config.sun_yoga_min_planets
    SET occ_12 TO COUNT(set_12) >= config.sun_yoga_min_planets
    IF config.sun_yoga_exclusive = FALSE THEN SET pattern TO {" AND ".join(f"occ_{h}" for h in hs)}
    ELSE SET pattern TO {cond}
    END IF
    IF NOT pattern THEN RETURN RESULT("NOT_FORMED", FALSE, counts, "{code}.P3") END IF
    SET members TO {" UNION ".join(f"set_{h}" for h in hs)}
    IF ALL p IN members WITH IS_BENEFIC(p) THEN SET quality TO "SUBHA"
    ELSE IF ALL p IN members WITH NOT IS_BENEFIC(p) THEN SET quality TO "PAPA"
    ELSE SET quality TO "MISHRA"
    END IF
    SET dignified TO ALL p IN members WITH (OWN(p) OR EXALTED(p) OR FRIEND_SIGN(p))
    IF quality = "SUBHA" THEN RETURN RESULT("FORMED", TRUE, (quality, dignified, members), "{code}.P1")
    ELSE IF quality = "PAPA" THEN RETURN RESULT("FORMED", TRUE, (quality, dignified, members), "{code}.P2")
    ELSE RETURN RESULT("FORMED", TRUE, (quality, dignified, members), "{code}.P2m")
    END IF
END FUNCTION
# No cancellation in BPHS 38 / JP 7.121-124: WITH = WITHOUT.''',
        paths=[
            (f"{code}.P0/P0b", "Sun or a graha missing", "both", "INPUT_MISSING"),
            (f"{code}.P3", "pattern false", "both", "NOT_FORMED"),
            (
                f"{code}.P1",
                "pattern AND all members benefic",
                "both",
                "FORMED quality SUBHA",
            ),
            (f"{code}.P2", "pattern AND all malefic", "both", "FORMED quality PAPA"),
            (f"{code}.P2m", "pattern AND mixed", "both", "FORMED quality MISHRA"),
        ],
        tests=[
            (
                "T1",
                "0°/360",
                "Sun 359.0 Pisces; Mercury 0.0 Aries; Venus 340 Pisces (same sign as Sun, house 1); Moon 330 (ignored)",
                "Mercury HOUSE_FROM(11,0)=2 → set_2={Mercury}; set_12 empty",
                "VESI FORMED (SUBHA if Mercury not joined malefic); VASI NOT; UBHAYACHARI NOT",
                "same",
            ),
            (
                "T2",
                "Moon excluded",
                "Sun 100 Cancer; Moon 130 Leo only planet in 2nd",
                "Moon excluded → set_2 empty",
                "all NOT_FORMED",
                "same",
            ),
            (
                "T3",
                "cusp",
                "Sun 59.99 Taurus; Mars 60.0 Gemini; Saturn 29.99 Aries",
                "Mars house 2; Saturn house 12 → occ_2 AND occ_12",
                "UBHAYACHARI FORMED PAPA; VESI/VASI NOT (exclusive)",
                "same",
            ),
            (
                "T4",
                "threshold alt",
                "T3 with sun_yoga_min_planets=3",
                "counts 1,1 <3",
                "all NOT_FORMED",
                "same",
            ),
            (
                "T5",
                "retrograde/combust ignored",
                "T3 with Mars retrograde & combust",
                "no such node",
                "as T3",
                "as T3",
            ),
            miss(code, "lon_sun"),
        ],
        gaps=[
            '"3 or more planets" (HS 19.9) unconfirmed in Sanskrit — T4.',
            "Exclusivity of Vesi/Vasi vs Ubhayachari is T1.",
            "FRIEND_SIGN uses the engine friendship table (T3).",
            NB,
        ],
    )

# ---------- Pancha Mahapurusha
MP = {
    "ruchaka yoga": ("Mars", ["Aries", "Scorpio", "Capricorn(exalt)"], "RUCHAKA"),
    "bhadra yoga": ("Mercury", ["Gemini", "Virgo(own+exalt)"], "BHADRA"),
    "hamsa yoga": ("Jupiter", ["Sagittarius", "Pisces", "Cancer(exalt)"], "HAMSA"),
    "malavya yoga": ("Venus", ["Taurus", "Libra", "Pisces(exalt)"], "MALAVYA"),
    "sasa yoga": ("Saturn", ["Capricorn", "Aquarius", "Libra(exalt)"], "SASA"),
}
for nm, (pl, signs, code) in MP.items():
    ysimple(
        name=nm,
        status="DEFINED (T0 placement; strength node T1/T4)",
        method="_check_mahapurusha (single implementation, audit_A 0004)",
        prims=[
            "PRESENT",
            "SIGN",
            "HOUSE_FROM",
            "KENDRA",
            "OWN/EXALTED/MOOLATRIKONA",
            "COMBUST",
            "RETROGRADE",
            "STRONG_MAHAPURUSHA",
        ],
        inputs=[
            planet_input(pl.lower()),
            LAG,
            planet_input("moon", "only if mahapurusha_from_moon"),
            ("lon_sun", "COMBUST", "if mahapurusha_combust_gate: INPUT_MISSING"),
            STATES,
        ],
        options=[
            (
                "mahapurusha_from_moon",
                "FALSE (kendra from Lagna only)",
                "TRUE: kendra from Lagna OR Moon",
                "PD 6.4 [V] (audit_A) — T0 alt",
            ),
            (
                "mahapurusha_combust_gate",
                'TRUE (combust ⇒ not "bali")',
                "FALSE",
                'BPHS 75.1 [S] "balibhih" operationalised; owner decision audit_A open 2 — T4',
            ),
            (
                "include_moolatrikona",
                "TRUE",
                "FALSE",
                "JP 7.59 [V]; no practical effect (every MT sign is also own) — T0",
            ),
        ],
        evidence=[
            (
                f"{pl} in own or exaltation sign",
                "T2/T0",
                "BPHS 75.1 [S, secondary only]; PD 6.1 [V]; JP 7.59 [V] (audit_A rows 5–9)",
            ),
            ("in kendra from Lagna", "T0", "PD 6.1 [V]; JP 7.59 [V]"),
            ("ALT kendra from Moon", "T0", "PD 6.4 [V]"),
            ('"strong" (bali / balishtha)', "T2/T0", "BPHS 75.1 [S]; JP 7.59 [V]"),
            (
                "strong := NOT COMBUST",
                "T1/T4",
                'audit_A_trees MP node 3 — "interpretation, no verse for combust per se"',
            ),
            (
                "combust orb values incl. retrograde orbs (Mercury 12, Venus 8)",
                "T3",
                "engine constants; no verse (primitives P5)",
            ),
            (
                "Retrograde: no formation effect except via retrograde combust orb",
                "T3",
                "audit_A_trees MP node 4",
            ),
        ],
        pseudo=f'''FUNCTION EVALUATE_{code}(chart, config, mode)
    IF NOT PRESENT(lon_{pl.lower()}) OR NOT PRESENT(lagna_lon) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "{code}.P0") END IF
    SET dignity_ok TO OWN({pl}) OR EXALTED({pl}) OR (config.include_moolatrikona AND MOOLATRIKONA({pl}))
    IF NOT dignity_ok THEN RETURN RESULT("NOT_FORMED", FALSE, sign_of_{pl.lower()}, "{code}.P1") END IF
    SET kendra_lagna TO HOUSE_FROM(SIGN(lagna_lon), SIGN(lon_{pl.lower()})) IN KENDRA
    SET kendra_moon TO FALSE
    IF config.mahapurusha_from_moon = TRUE THEN
        IF NOT PRESENT(lon_moon) THEN RETURN RESULT("INPUT_MISSING", FALSE, "lon_moon", "{code}.P0m") END IF
        SET kendra_moon TO HOUSE_FROM(SIGN(lon_moon), SIGN(lon_{pl.lower()})) IN KENDRA
    END IF
    IF NOT (kendra_lagna OR kendra_moon) THEN RETURN RESULT("NOT_FORMED", FALSE, houses, "{code}.P2") END IF
    IF config.mahapurusha_combust_gate = TRUE THEN
        IF NOT PRESENT(lon_sun) AND state_combust_missing THEN RETURN RESULT("INPUT_MISSING", FALSE, "lon_sun", "{code}.P0s") END IF
        IF COMBUST({pl}, chart, config) THEN RETURN RESULT("NOT_FORMED", FALSE, "not strong: combust", "{code}.P3") END IF
    END IF
    IF kendra_lagna THEN RETURN RESULT("FORMED", TRUE, (dignity, house_from_lagna), "{code}.P4")
    ELSE RETURN RESULT("FORMED", TRUE, (dignity, house_from_moon), "{code}.P5")
    END IF
END FUNCTION
# The combust gate is a FORMATION condition ("balibhih"), not a cancellation: it runs in both modes.
# No cancellation verse exists in the input set; WITH = WITHOUT.''',
        paths=[
            (
                f"{code}.P0/P0m/P0s",
                "required longitude missing",
                "both",
                "INPUT_MISSING",
            ),
            (f"{code}.P1", "not own/exalted/MT", "both", "NOT_FORMED"),
            (
                f"{code}.P2",
                "not in kendra (Lagna, or Moon if option)",
                "both",
                "NOT_FORMED",
            ),
            (f"{code}.P3", "combust AND gate on", "both", "NOT_FORMED (not strong)"),
            (
                f"{code}.P4",
                "dignity AND kendra from Lagna AND (not combust OR gate off)",
                "both",
                "FORMED (from Lagna)",
            ),
            (
                f"{code}.P5",
                "dignity AND kendra only from Moon (option)",
                "both",
                "FORMED (from Moon)",
            ),
        ],
        tests=[
            (
                "T1",
                "sign cusp",
                "Lagna 0.0 Aries; "
                + pl
                + " at last degree of an own/exalt sign that is a kendra (e.g. 29.9999 of that sign); Sun 120° away",
                "dignity_ok TRUE; kendra TRUE; not combust",
                "FORMED P4",
                "FORMED P4",
            ),
            (
                "T2",
                "cusp just past",
                "same but " + pl + " at next sign 0.0",
                "SIGN changes → dignity or kendra fails (unless next sign also qualifies)",
                "NOT_FORMED P1/P2",
                "same",
            ),
            (
                "T3",
                "combust borderline",
                "qualifying placement; ANG_SEP(planet,Sun) = orb exactly",
                "COMBUST uses strict <  → FALSE",
                "FORMED P4",
                "FORMED P4",
            ),
            (
                "T4",
                "combust inside",
                "ANG_SEP = orb − 0.0001",
                "COMBUST TRUE, gate on",
                "NOT_FORMED P3",
                "NOT_FORMED P3",
            ),
            (
                "T5",
                "retrograde orb",
                "retrograde "
                + pl
                + (
                    " (retro orb 12)"
                    if pl == "Mercury"
                    else " (retro orb 8)"
                    if pl == "Venus"
                    else " (no retro orb in table)"
                )
                + " ANG_SEP between retro and direct orbs",
                "orb switches when RETROGRADE and table has entry",
                "depends on table: NOT_FORMED if retro orb larger and sep inside",
                "same",
            ),
            (
                "T6",
                "0°/360 combust wrap",
                "planet 359.5, Sun 0.5",
                "ANG_SEP=1.0 (not 359.0) → combust",
                "NOT_FORMED P3 if placement qualifies",
                "same",
            ),
            (
                "T7",
                "from-Moon option",
                "planet in own sign in 11th from Lagna but 4th from Moon; option TRUE",
                "kendra_moon TRUE",
                "FORMED P5",
                "FORMED P5",
            ),
            miss(code, "lon_" + pl.lower()),
        ],
        gaps=[
            "BPHS 75.1 read only via secondary quotes (audit_A open 5).",
            "Combust gate default is an owner decision (audit_A open 2).",
            "DB says Bhadra combust 7°, code 14° (audit_A row 5–9) — G-PRIM-1."
            if pl == "Mercury"
            else "Orb value: G-PRIM-1.",
            "No dignity cancellation (e.g. neecha-bhanga interplay) in source; none modelled.",
        ],
    )

# ---------- Adhi
ysimple(
    name="adhi yoga",
    status="DEFINED (T0)",
    method="_check_adhi_yoga (audit_A row 1)",
    prims=["PRESENT", "SIGN", "HOUSE_FROM", "IS_BENEFIC", "P8"],
    inputs=[
        planet_input("moon"),
        planet_input("mercury"),
        planet_input("jupiter"),
        planet_input("venus"),
        LAG,
        ("lon_sun", "MOON_WAXING/MERCURY association via IS_BENEFIC", "INPUT_MISSING"),
    ],
    options=[
        (
            "adhi_reference",
            '"moon"',
            '"moon_or_lagna" (HS 19.1)',
            "audit_A source table — T0 alt",
        ),
        (
            "adhi_min_benefics",
            "1 (grade by count 1/2/3)",
            "3 (all benefics required)",
            "BPHS 37.5 grades by strength; Raman 1/2/3 grade (audit_A row 1) — T2",
        ),
        ("benefic_scheme", '"bphs_3_11"', '"static","garga_bj12_2"', "primitives P3"),
    ],
    evidence=[
        (
            "Benefics in 6/7/8 from Moon",
            "T0",
            "BPHS 37.5 (audit_A row 1); JP 7.113 = BPHS (progress_A_pass1)",
        ),
        ("Strength grades result (Raja/Mantri/Senapati)", "T0", "BPHS 37.5"),
        ("ALT: one benefic suffices; grade by count", "T2", "Raman (audit_A row 1)"),
        ("ALT: from Moon or Lagna", "T0", "Hora Sara 19.1 (audit_A)"),
        ("benefic definition", "T0", "BPHS 3.11 (primitives P3)"),
    ],
    pseudo="""FUNCTION EVALUATE_ADHI(chart, config, mode)
    IF NOT PRESENT(lon_moon) THEN RETURN RESULT("INPUT_MISSING", FALSE, "lon_moon", "ADHI.P0") END IF
    IF ANY p IN {Mercury, Jupiter, Venus, Sun} WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "ADHI.P0b") END IF
    SET refs TO [SIGN(lon_moon)]
    IF config.adhi_reference = "moon_or_lagna" THEN APPEND SIGN(lagna_lon) TO refs END IF
    SET best TO EMPTY
    FOR EACH r IN refs
        SET members TO ALL p IN {Mercury, Jupiter, Venus, Moon} WITH p <> reference_body(r) AND IS_BENEFIC(p, chart, config) AND HOUSE_FROM(r, SIGN(lon_p)) IN {6, 7, 8}
        IF COUNT(members) > COUNT(best) THEN SET best TO members END IF
    END FOR
    IF COUNT(best) >= config.adhi_min_benefics AND COUNT(best) >= 1 THEN
        IF COUNT(best) >= 3 THEN RETURN RESULT("FORMED", TRUE, (best, grade = 3), "ADHI.P1")
        ELSE IF COUNT(best) = 2 THEN RETURN RESULT("FORMED", TRUE, (best, grade = 2), "ADHI.P2")
        ELSE RETURN RESULT("FORMED", TRUE, (best, grade = 1), "ADHI.P3")
        END IF
    ELSE
        RETURN RESULT("NOT_FORMED", FALSE, best, "ADHI.P4")
    END IF
END FUNCTION
# Moon can be a member only when reference is Lagna (a body is never in a house from itself in this test).
# No cancellation verse: WITH = WITHOUT. DB "reduced if weak" boilerplate has no source (audit_B decision 8).""",
    paths=[
        ("ADHI.P0/P0b", "missing", "both", "INPUT_MISSING"),
        ("ADHI.P1", "≥3 benefics in 6/7/8", "both", "FORMED grade 3"),
        ("ADHI.P2", "2", "both", "FORMED grade 2"),
        ("ADHI.P3", "1 (and min=1)", "both", "FORMED grade 1"),
        ("ADHI.P4", "count < min", "both", "NOT_FORMED"),
    ],
    tests=[
        (
            "T1",
            "0°/360",
            "Moon 180.0 Libra; Jupiter 0.0 Aries (7th); Venus 359.99 Pisces (6th); Mercury 150 Virgo (12th); Sun 160",
            "J 7th, V 6th; Mercury not in 6–8 → 2",
            "FORMED P2",
            "FORMED P2",
        ),
        (
            "T2",
            "cusp",
            "Moon 180.0; Jupiter 29.9999 Aries; Venus 30.0 Taurus (8th); Mercury 330 Pisces (6th); Sun 335 (Mercury joined Sun → malefic)",
            "J 7, V 8, Mercury malefic by association → 2",
            "FORMED P2",
            "same",
        ),
        (
            "T3",
            "Mercury association off",
            "T2 with benefic_scheme=static",
            "Mercury benefic → 3",
            "FORMED P1",
            "same",
        ),
        (
            "T4",
            "min alt",
            "T1 with adhi_min_benefics=3",
            "2<3",
            "NOT_FORMED P4",
            "same",
        ),
        (
            "T5",
            "combust/retro ignored",
            "T1 with Jupiter retrograde & combust",
            "no node",
            "FORMED P2",
            "same",
        ),
        miss("ADHI"),
    ],
    gaps=[
        '"strength grades the result" (BPHS 37.5) is not defined numerically; grade here = count (Raman, T2).',
        "HS 19.1 Lagna reference is an alternate.",
        NB,
    ],
)

# ---------- Lagnadhi
ysimple(
    name="lagnadhi yoga",
    status="DEFINED (T0); ALT readings T0",
    method="_check_lagnadhi (audit_A row 18)",
    prims=["SIGN", "HOUSE_FROM", "IS_BENEFIC", "IS_MALEFIC", "JOINED", "GRAHA_ASPECTS"],
    inputs=[
        LAG,
        ALL7,
        (
            "lon_rahu, lon_ketu",
            "malefic conjunction/aspect",
            "treated per G-PRIM-6 (nodes cast no aspect); conjunction needs lon → INPUT_MISSING",
        ),
    ],
    options=[
        (
            "lagnadhi_mode",
            '"bphs": benefics in 7 and 8 from Lagna',
            '"jp": benefics in 6/7/8, unafflicted, AND 4th free of malefics (JP 7.114); "raman_678": 6/7/8 without 4th test',
            "audit_A row 18; progress_A_pass1 — T0/T2",
        ),
        (
            "lagnadhi_require_all_houses",
            "FALSE (any benefic in the set)",
            "TRUE (each listed house holds a benefic)",
            "no source either way — T4",
        ),
    ],
    evidence=[
        ("Benefics in 7th and 8th from Lagna", "T0", "BPHS 36.37 (audit_A row 18)"),
        ("free of malefic conjunction or aspect", "T0", "BPHS 36.37"),
        ("ALT 6/7/8 + 4th free of malefics", "T0", "JP 7.114-115 (progress_A_pass1)"),
        ("ALT 6/7/8", "T2", "Raman-style (audit_A row 18)"),
    ],
    pseudo="""FUNCTION EVALUATE_LAGNADHI(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "LAGNADHI.P0") END IF
    IF config.lagnadhi_mode = "bphs" THEN SET houses TO {7, 8} ELSE SET houses TO {6, 7, 8} END IF
    SET members TO ALL p IN SEVEN_GRAHAS WITH IS_BENEFIC(p) AND H(p) IN houses
    IF COUNT(members) = 0 THEN RETURN RESULT("NOT_FORMED", FALSE, "no benefic", "LAGNADHI.P1") END IF
    IF config.lagnadhi_require_all_houses AND NOT (EVERY h IN houses HAS SOME m IN members WITH H(m) = h) THEN RETURN RESULT("NOT_FORMED", FALSE, "house unfilled", "LAGNADHI.P2") END IF
    IF config.lagnadhi_mode IN {"bphs", "jp"} THEN
        SET afflicted TO EXISTS m IN members, q WITH IS_MALEFIC(q) AND (JOINED(m, q) OR GRAHA_ASPECTS(q, m))
        IF afflicted THEN RETURN RESULT("NOT_FORMED", FALSE, "benefic joined/aspected by malefic", "LAGNADHI.P3") END IF
    END IF
    IF config.lagnadhi_mode = "jp" AND EXISTS q WITH IS_MALEFIC(q) AND H(q) = 4 THEN RETURN RESULT("NOT_FORMED", FALSE, "malefic in 4th", "LAGNADHI.P4") END IF
    RETURN RESULT("FORMED", TRUE, members, "LAGNADHI.P5")
END FUNCTION
# Affliction tests are FORMATION conditions in the verse ("free of"), so they run in both modes. WITH = WITHOUT.""",
    paths=[
        ("LAGNADHI.P0", "missing", "both", "INPUT_MISSING"),
        ("LAGNADHI.P1", "no benefic in houses", "both", "NOT_FORMED"),
        ("LAGNADHI.P2", "require_all and a house empty", "both", "NOT_FORMED"),
        ("LAGNADHI.P3", "benefic joined/aspected by malefic", "both", "NOT_FORMED"),
        ("LAGNADHI.P4", "jp mode AND malefic in 4th", "both", "NOT_FORMED"),
        ("LAGNADHI.P5", "else", "both", "FORMED"),
    ],
    tests=[
        (
            "T1",
            "0°/360",
            "Lagna 180.0 Libra; Jupiter 0.0 Aries (7th); Saturn 300 Aquarius; others non-afflicting",
            "Saturn special 3rd aspect: HOUSE_FROM(10,0)=3 → aspects Aries → Jupiter afflicted",
            "NOT_FORMED P3",
            "same",
        ),
        (
            "T2",
            "clean",
            "Lagna 180; Jupiter 0.0 Aries (7th); Venus 225 Scorpio (8th); Sun 245, Mars 250, Saturn 255, Mercury 260 (all Sagittarius); Moon 80 Gemini (elong 195 → waning, malefic)",
            "Sag aspects: Sun/Mercury/Saturn-7th Gemini, Saturn 3rd Aquarius,10th Virgo, Mars 4th Pisces,8th Cancer; Moon in Gemini aspects Sag. None hits Aries/Scorpio; no malefic joined J or V",
            "FORMED P5 members {Jupiter, Venus}",
            "same",
        ),
        (
            "T3",
            "cusp",
            "Lagna 179.9999 Virgo; Jupiter 0.0 Aries",
            "Lagna sign 5 → Aries is 8th → in houses",
            "depends on affliction; formation candidate",
            "same",
        ),
        (
            "T4",
            "jp mode 4th",
            "T2 + Mars in Capricorn (4th) with lagnadhi_mode=jp",
            "malefic in 4th",
            "NOT_FORMED P4",
            "same",
        ),
        miss("LAGNADHI", "lagna_lon"),
    ],
    gaps=[
        "Whether every listed house must hold a benefic (T4).",
        "Node aspects: G-PRIM-6.",
        '"aspect" uses full graha drishti only (T3).',
        NB,
    ],
)

# ---------- Amala
ysimple(
    name="amala",
    status="DEFINED (T0); exclusivity T4",
    method="_check_amala (audit_A row 2, patch 0002)",
    prims=["SIGN", "HOUSE_FROM", "IS_BENEFIC"],
    inputs=[LAG, planet_input("moon"), ALL7],
    options=[
        (
            "amala_exclusive",
            'TRUE: only benefic(s) in the 10th ("kevala")',
            "FALSE: a benefic in the 10th suffices (JP 7.118-119)",
            "BPHS 36.5 vs JP (progress_A_pass1) — T4",
        ),
        (
            "amala_reference",
            '"lagna_or_moon"',
            '"lagna","moon"',
            "BPHS 36.5-6; PD 6.19 — T0",
        ),
        (
            "amala_moon_as_benefic",
            "TRUE",
            "FALSE (Moon by paksha per P3)",
            "engine option (audit_A 0002) — T3",
        ),
    ],
    evidence=[
        (
            "Only benefic(s) in 10th from Lagna or Moon",
            "T0",
            "BPHS 36.5-6; PD 6.19 (audit_A row 2)",
        ),
        (
            'ALT: a benefic in 10th (no "exclusively")',
            "T0",
            "JP 7.118-119 (progress_A_pass1)",
        ),
        ("Moon-as-benefic switch", "T3", "audit_A 0002"),
    ],
    pseudo="""FUNCTION EVALUATE_AMALA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR NOT PRESENT(lon_moon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "AMALA.P0") END IF
    SET refs TO reference signs per config.amala_reference
    FOR EACH r IN refs (Lagna first, then Moon)
        SET occ TO ALL p IN SEVEN_GRAHAS WITH p <> body_of(r) AND HOUSE_FROM(r, SIGN(lon_p)) = 10
        SET ben TO ALL p IN occ WITH (IS_BENEFIC(p) OR (p = Moon AND config.amala_moon_as_benefic))
        IF COUNT(ben) >= 1 AND (config.amala_exclusive = FALSE OR COUNT(ben) = COUNT(occ)) THEN
            RETURN RESULT("FORMED", TRUE, (r, ben), "AMALA.P1_" + r)
        END IF
    END FOR
    IF ANY r HAD COUNT(ben) >= 1 THEN RETURN RESULT("NOT_FORMED", FALSE, "malefic shares the 10th", "AMALA.P2") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "no benefic in 10th", "AMALA.P3")
END FUNCTION
# Exclusivity is a formation condition. No cancellation verse: WITH = WITHOUT.""",
    paths=[
        ("AMALA.P0", "missing", "both", "INPUT_MISSING"),
        (
            "AMALA.P1_lagna",
            "benefic(s) in 10th from Lagna and (non-exclusive or no malefic)",
            "both",
            "FORMED",
        ),
        ("AMALA.P1_moon", "same from Moon", "both", "FORMED"),
        (
            "AMALA.P2",
            "benefic present but malefic too, exclusive on",
            "both",
            "NOT_FORMED",
        ),
        ("AMALA.P3", "no benefic in any 10th", "both", "NOT_FORMED"),
    ],
    tests=[
        (
            "T1",
            "0°/360",
            "Lagna 270.0 Capricorn; Venus 180.0 Libra; Moon 0.0 Aries; no other planet in Libra",
            "Libra = HOUSE_FROM(9,6)=10 → Venus benefic, alone",
            "FORMED P1_lagna",
            "same",
        ),
        (
            "T2",
            "exclusive",
            "T1 + Saturn 200 Libra",
            "occ={V,Sa}, exclusive → fail from Lagna; check Moon ref",
            "NOT_FORMED P2 unless Moon ref passes",
            "same",
        ),
        (
            "T3",
            "exclusive off",
            "T2, amala_exclusive=FALSE",
            "ben≥1",
            "FORMED P1_lagna",
            "same",
        ),
        (
            "T4",
            "cusp",
            "Lagna 269.9999 Sagittarius; Venus 180.0 Libra",
            "HOUSE_FROM(8,6)=11 → not 10th from Lagna",
            "NOT_FORMED (from Lagna)",
            "same",
        ),
        (
            "T5",
            "Mercury association",
            "Mercury alone in 10th but joined Mars there",
            "Mercury malefic, Mars malefic → ben empty",
            "NOT_FORMED P3",
            "same",
        ),
        miss("AMALA", "lagna_lon"),
    ],
    gaps=['BPHS "kevala" (only) vs JP (any) — T4, owner.', NB],
)

# ---------- Asubha
ysimple(
    name="asubha yoga",
    status="DEFINED (T0)",
    method="_check_asubha (audit_A row 4, patch 0003)",
    prims=["H", "IS_MALEFIC"],
    inputs=[
        LAG,
        ALL7,
        ("lon_rahu, lon_ketu", "malefic set", "INPUT_MISSING if include_nodes"),
    ],
    options=[
        (
            "asubha_mode",
            '"bphs": malefic in Lagna OR malefics in both 12 and 2',
            '"jp": malefic in Lagna only (JP 7.125); "require_all": 1 AND 2 AND 12 (old engine)',
            "BPHS 36.1-2; JP 7.125 (progress_A_pass1); audit_A 0003 — T0/T3",
        ),
        (
            "include_nodes",
            "TRUE (BPHS 3.11 lists Rahu/Ketu as krura)",
            "FALSE",
            "primitives P3 — T0",
        ),
    ],
    evidence=[
        (
            "Malefic in Lagna, OR malefics in both 12th and 2nd",
            "T0",
            "BPHS 36.1-2 (audit_A row 4)",
        ),
        ("ALT: Lagna only", "T0", "JP 7.125 (progress_A_pass1)"),
        ("old require-all", "T3", "engine before 0003"),
    ],
    pseudo="""FUNCTION EVALUATE_ASUBHA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY needed planet NOT PRESENT THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "ASUBHA.P0") END IF
    SET m1 TO EXISTS q WITH IS_MALEFIC(q) AND H(q) = 1
    SET m2 TO EXISTS q WITH IS_MALEFIC(q) AND H(q) = 2
    SET m12 TO EXISTS q WITH IS_MALEFIC(q) AND H(q) = 12
    IF config.asubha_mode = "require_all" THEN SET formed TO m1 AND m2 AND m12
    ELSE IF config.asubha_mode = "jp" THEN SET formed TO m1
    ELSE SET formed TO m1 OR (m2 AND m12)
    END IF
    IF formed AND m1 THEN RETURN RESULT("FORMED", TRUE, "malefic in Lagna", "ASUBHA.P1") END IF
    IF formed THEN RETURN RESULT("FORMED", TRUE, "papakartari 2/12", "ASUBHA.P2") END IF
    RETURN RESULT("NOT_FORMED", FALSE, (m1, m2, m12), "ASUBHA.P3")
END FUNCTION
# No cancellation verse: WITH = WITHOUT.""",
    paths=[
        ("ASUBHA.P0", "missing", "both", "INPUT_MISSING"),
        ("ASUBHA.P1", "malefic in Lagna (and mode condition)", "both", "FORMED"),
        ("ASUBHA.P2", "malefics in 2 and 12 (bphs mode)", "both", "FORMED"),
        ("ASUBHA.P3", "else", "both", "NOT_FORMED"),
    ],
    tests=[
        (
            "T1",
            "0°/360",
            "Lagna 359.0 Pisces; Saturn 0.0 Aries (2nd); Mars 330 Aquarius (12th)",
            "m2,m12 TRUE, m1 FALSE",
            "FORMED P2",
            "same",
        ),
        ("T2", "jp mode", "T1, asubha_mode=jp", "m1 FALSE", "NOT_FORMED", "same"),
        (
            "T3",
            "waning Moon",
            "Lagna 100 Cancer; Moon 110 Cancer, Sun 300 (elong 170 → waxing)",
            "Moon benefic → m1 FALSE",
            "NOT_FORMED",
            "same",
        ),
        (
            "T4",
            "waning Moon in Lagna",
            "Moon 110, Sun 290 → elong 180 → waxing (closed 180)",
            "benefic → NOT",
            "NOT_FORMED",
            "same",
        ),
        (
            "T5",
            "elong 180.0001",
            "Moon 110, Sun 289.9999",
            "e=180.0001 → waning → malefic in Lagna",
            "FORMED P1",
            "same",
        ),
        miss("ASUBHA", "lagna_lon"),
    ],
    gaps=["Waning threshold G-PRIM-3 decides T4/T5.", NB],
)

# ---------- Budhaditya
ysimple(
    name="budhaditya",
    status="DEFINED (T2 — Raman only; BPHS 38 citation unverifiable)",
    method="_check_budhaditya (audit_A row 10, 0005)",
    prims=["JOINED", "ANG_SEP", "COMBUST"],
    inputs=[planet_input("sun"), planet_input("mercury")],
    options=[
        (
            "budhaditya_min_separation",
            "NONE (same sign suffices)",
            '10 (Mercury must be ≥ 10° from Sun — "about 10°", Raman)',
            "audit_A row 10 — T2; numeric = T1",
        )
    ],
    evidence=[
        ("Sun and Mercury in the same sign", "T2", "Raman 300 (audit_A row 10)"),
        ("BPHS 38 citation", "—", "unverifiable (audit_A row 10)"),
        (
            "ALT Mercury not within ~10° of Sun",
            "T2/T1",
            'Raman (audit_A); "about" → threshold 10 inclusive-excluded is T1',
        ),
    ],
    pseudo="""FUNCTION EVALUATE_BUDHADITYA(chart, config, mode)
    IF NOT PRESENT(lon_sun) OR NOT PRESENT(lon_mercury) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "BUDHADITYA.P0") END IF
    IF SIGN(lon_sun) <> SIGN(lon_mercury) THEN RETURN RESULT("NOT_FORMED", FALSE, "different signs", "BUDHADITYA.P1") END IF
    SET sep TO ANG_SEP(lon_sun, lon_mercury)
    IF config.budhaditya_min_separation IS NOT NONE AND sep < config.budhaditya_min_separation THEN
        RETURN RESULT("NOT_FORMED", FALSE, sep, "BUDHADITYA.P2")
    END IF
    RETURN RESULT("FORMED", TRUE, sep, "BUDHADITYA.P3")
END FUNCTION
# Separation threshold endpoint: sep = threshold → FORMED (closed lower bound). T1.""",
    paths=[
        ("BUDHADITYA.P0", "missing", "both", "INPUT_MISSING"),
        ("BUDHADITYA.P1", "signs differ", "both", "NOT_FORMED"),
        ("BUDHADITYA.P2", "option set and sep < threshold", "both", "NOT_FORMED"),
        ("BUDHADITYA.P3", "else", "both", "FORMED"),
    ],
    tests=[
        (
            "T1",
            "0°/360",
            "Sun 0.5 Aries, Mercury 359.5 Pisces",
            "signs differ (0 vs 11) though ANG_SEP=1",
            "NOT_FORMED P1",
            "same",
        ),
        (
            "T2",
            "cusp",
            "Sun 29.99, Mercury 0.01 Aries",
            "same sign, sep 29.98",
            "FORMED P3",
            "same",
        ),
        (
            "T3",
            "threshold endpoint",
            "Sun 10, Mercury 20, threshold 10",
            "sep=10, not <10",
            "FORMED P3",
            "same",
        ),
        (
            "T4",
            "combust",
            "Sun 10, Mercury 12, threshold NONE",
            "no combust node in Raman default",
            "FORMED",
            "same",
        ),
        ("T5", "retrograde", "Mercury retrograde", "no node", "as non-retro", "same"),
        miss("BUDHADITYA", "lon_mercury"),
    ],
    gaps=[
        "No classical (Arsha) source in input set; Raman only (T2).",
        'Exact value of "about 10°" — T1.',
    ],
)

# ---------- Chandra-Mangala
ysimple(
    name="chandra mangala yoga",
    status="DEFINED (T2 — Raman #6; not in BPHS)",
    method="_check_chandra_mangala (audit_A row 11, 0006)",
    prims=["JOINED", "MUTUAL_ASPECT"],
    inputs=[planet_input("moon"), planet_input("mars")],
    options=[
        (
            "chandra_mangala_mutual_aspect",
            "FALSE",
            "TRUE (mutual aspect also counts — Raman's own view)",
            "audit_A row 11 — T2",
        )
    ],
    evidence=[
        ("Moon and Mars conjunct (same sign)", "T2", "Raman 300 #6 (audit_A row 11)"),
        ("ALT mutual aspect", "T2", "Raman (audit_A row 11)"),
        ("BPHS", "—", "searched, not found (audit_A source table)"),
    ],
    pseudo="""FUNCTION EVALUATE_CHANDRA_MANGALA(chart, config, mode)
    IF NOT PRESENT(lon_moon) OR NOT PRESENT(lon_mars) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "CHANDRA_MANGALA.P0") END IF
    IF JOINED(Moon, Mars) THEN RETURN RESULT("FORMED", TRUE, "conjunction", "CHANDRA_MANGALA.P1") END IF
    IF config.chandra_mangala_mutual_aspect = TRUE AND MUTUAL_ASPECT(Moon, Mars) THEN RETURN RESULT("FORMED", TRUE, "mutual aspect", "CHANDRA_MANGALA.P2") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "CHANDRA_MANGALA.P3")
END FUNCTION""",
    paths=[
        ("CHANDRA_MANGALA.P0", "missing", "both", "INPUT_MISSING"),
        ("CHANDRA_MANGALA.P1", "same sign", "both", "FORMED"),
        ("CHANDRA_MANGALA.P2", "option AND mutual aspect", "both", "FORMED"),
        ("CHANDRA_MANGALA.P3", "else", "both", "NOT_FORMED"),
    ],
    tests=[
        (
            "T1",
            "0°/360",
            "Moon 359.9, Mars 0.1",
            "different signs; mutual aspect? HOUSE_FROM(11,0)=2 no",
            "NOT_FORMED",
            "same",
        ),
        (
            "T2",
            "mutual aspect",
            "Moon 10 Aries, Mars 190 Libra, option TRUE",
            "7th both ways",
            "FORMED P2",
            "same",
        ),
        (
            "T3",
            "one-way special aspect",
            "Moon 10 Aries, Mars 100 Cancer (Mars 10th? Mars aspects 4/7/8: Cancer→Aries is HOUSE 10 → no)",
            "not mutual",
            "NOT_FORMED",
            "same",
        ),
        ("T4", "retro/combust", "Mars retrograde", "no node", "unchanged", "same"),
        miss("CHANDRA_MANGALA", "lon_mars"),
    ],
    gaps=["No Arsha source; Raman only."],
)


# ---------- Gurumangala / unverifiable trio
def unverif(name, code, rule, dbcite, method, note, inputs, pseudo_core, tests):
    ysimple(
        name=name,
        status="NO SOURCE in input set (Unverifiable) — rule recorded from engine DB only; config default = NOT_EVALUABLE",
        method=method,
        prims=["JOINED", "HOUSE_FROM", "TRIKONA"],
        inputs=inputs,
        options=[
            (
                "allow_unsourced_rules",
                "FALSE (return NOT_EVALUABLE_NO_SOURCE)",
                "TRUE (evaluate the DB rule, tier T3)",
                "owner — no verse found",
            )
        ],
        evidence=[
            ("DB rule: " + rule, "T3 (no source)", dbcite),
            ("Classical source", "no source", note),
        ],
        pseudo=f'''FUNCTION EVALUATE_{code}(chart, config, mode)
    IF config.allow_unsourced_rules = FALSE THEN RETURN RESULT("NOT_EVALUABLE_NO_SOURCE", FALSE, "{rule}", "{code}.P0") END IF
{pseudo_core}
END FUNCTION
# No cancellation is attested. WITH = WITHOUT.''',
        paths=[
            (
                f"{code}.P0",
                "allow_unsourced_rules = FALSE",
                "both",
                "NOT_EVALUABLE_NO_SOURCE",
            ),
            (f"{code}.P1", "inputs missing", "both", "INPUT_MISSING"),
            (f"{code}.P2", "DB rule true", "both", "FORMED (T3)"),
            (f"{code}.P3", "DB rule false", "both", "NOT_FORMED"),
        ],
        tests=tests,
        gaps=["Owner must supply a verse or drop the yoga.", note],
    )


unverif(
    "gurumangala yoga",
    "GURUMANGALA",
    "Jupiter and Mars conjunct (DB) or mutual 7th (code)",
    "audit_A row 29",
    "dispatch _check_gurumangala; dead duplicate _check_guru_mangala deleted (0017)",
    "No classical source found (audit_A source table). DB says conjunction only; code also allows mutual 7th — option gurumangala_mutual_7th (default FALSE per DB).",
    [planet_input("jupiter"), planet_input("mars")],
    """    IF NOT PRESENT(lon_jupiter) OR NOT PRESENT(lon_mars) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GURUMANGALA.P1") END IF
    IF JOINED(Jupiter, Mars) THEN RETURN RESULT("FORMED", TRUE, "conjunction (T3)", "GURUMANGALA.P2") END IF
    IF config.gurumangala_mutual_7th = TRUE AND HOUSE_FROM(SIGN(lon_jupiter), SIGN(lon_mars)) = 7 THEN RETURN RESULT("FORMED", TRUE, "mutual 7th (T3)", "GURUMANGALA.P2b") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "GURUMANGALA.P3")""",
    [
        (
            "T1",
            "default",
            "any chart",
            "allow_unsourced_rules FALSE",
            "NOT_EVALUABLE_NO_SOURCE",
            "same",
        ),
        (
            "T2",
            "0°/360",
            "allow TRUE; Jupiter 359.9, Mars 0.0",
            "different signs; 7th? no",
            "NOT_FORMED",
            "same",
        ),
        (
            "T3",
            "opposition",
            "allow TRUE, mutual_7th TRUE; Jupiter 10, Mars 190",
            "7th",
            "FORMED P2b",
            "same",
        ),
        (
            "T4",
            "missing",
            "allow TRUE; Mars missing",
            "P1",
            "INPUT_MISSING",
            "INPUT_MISSING",
        ),
    ],
)
unverif(
    "chandra mouleeswara yoga",
    "CHANDRA_MOULEESWARA",
    "Jupiter, Moon and Ketu in the same sign",
    "audit_A row 26 (BNN per DB)",
    "_check_chandra_mouleeswara (0018 0.0 fix)",
    "BNN / Atri searched, not found (audit_A source table).",
    [planet_input("jupiter"), planet_input("moon"), planet_input("ketu")],
    """    IF NOT PRESENT(lon_jupiter) OR NOT PRESENT(lon_moon) OR NOT PRESENT(lon_ketu) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "CHANDRA_MOULEESWARA.P1") END IF
    IF SIGN(lon_jupiter) = SIGN(lon_moon) AND SIGN(lon_moon) = SIGN(lon_ketu) THEN RETURN RESULT("FORMED", TRUE, SIGN(lon_moon), "CHANDRA_MOULEESWARA.P2") END IF
    RETURN RESULT("NOT_FORMED", FALSE, "", "CHANDRA_MOULEESWARA.P3")""",
    [
        ("T1", "default", "any", "no source", "NOT_EVALUABLE_NO_SOURCE", "same"),
        (
            "T2",
            "0.0 present",
            "allow TRUE; Jupiter 0.0, Moon 5, Ketu 29.99",
            "all sign 0; 0.0 not missing",
            "FORMED P2",
            "same",
        ),
        ("T3", "cusp", "Ketu 30.0", "sign 1", "NOT_FORMED", "same"),
        ("T4", "missing", "Ketu missing", "P1", "INPUT_MISSING", "INPUT_MISSING"),
    ],
)
unverif(
    "guru-chandra yoga",
    "GURU_CHANDRA",
    "Jupiter and Moon in the same sign or mutually 1/5/9",
    "audit_A row 27 (BNN per DB)",
    "_check_guru_chandra (0018)",
    "BNN not found. Saravali 31.34-37 gives results of Jupiter+Moon conjunct in kendras but names no yoga (progress_A_pass1) — supports only the conjunction branch, results-level, T2.",
    [planet_input("jupiter"), planet_input("moon")],
    """    IF NOT PRESENT(lon_jupiter) OR NOT PRESENT(lon_moon) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GURU_CHANDRA.P1") END IF
    SET n TO HOUSE_FROM(SIGN(lon_moon), SIGN(lon_jupiter))
    IF n IN {1, 5, 9} THEN RETURN RESULT("FORMED", TRUE, n, "GURU_CHANDRA.P2") END IF
    RETURN RESULT("NOT_FORMED", FALSE, n, "GURU_CHANDRA.P3")""",
    [
        ("T1", "default", "any", "no source", "NOT_EVALUABLE_NO_SOURCE", "same"),
        (
            "T2",
            "0°/360",
            "allow; Moon 359.9 Pisces, Jupiter 120.0 Leo",
            "HOUSE_FROM(11,4)=6",
            "NOT_FORMED",
            "same",
        ),
        (
            "T3",
            "trine",
            "Moon 359.9, Jupiter 119.9 Cancer",
            "HOUSE_FROM(11,3)=5",
            "FORMED P2",
            "same",
        ),
        ("T4", "missing", "Moon missing", "P1", "INPUT_MISSING", "INPUT_MISSING"),
    ],
)
unverif(
    "chandratreya yoga",
    "CHANDRATREYA",
    "Moon in trine (5/9, or 1/5/9) to Mercury and Jupiter",
    "audit_A row 28 (Atri per DB)",
    "_check_chandratreya (0018; one dead statement)",
    "Atri searched, not found (audit_A).",
    [planet_input("moon"), planet_input("mercury"), planet_input("jupiter")],
    """    IF NOT PRESENT(lon_moon) OR NOT PRESENT(lon_mercury) OR NOT PRESENT(lon_jupiter) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "CHANDRATREYA.P1") END IF
    SET a TO HOUSE_FROM(SIGN(lon_moon), SIGN(lon_mercury))
    SET b TO HOUSE_FROM(SIGN(lon_moon), SIGN(lon_jupiter))
    IF a IN {1, 5, 9} AND b IN {1, 5, 9} THEN RETURN RESULT("FORMED", TRUE, (a, b), "CHANDRATREYA.P2") END IF
    RETURN RESULT("NOT_FORMED", FALSE, (a, b), "CHANDRATREYA.P3")
    # whether house 1 (conjunction) counts as "trine" is no source (T4)""",
    [
        ("T1", "default", "any", "no source", "NOT_EVALUABLE_NO_SOURCE", "same"),
        (
            "T2",
            "trine",
            "allow; Moon 0.0, Mercury 120.0, Jupiter 240.0",
            "5 and 9",
            "FORMED P2",
            "same",
        ),
        ("T3", "cusp", "Jupiter 239.9999", "HOUSE 8", "NOT_FORMED", "same"),
        ("T4", "missing", "Mercury missing", "P1", "INPUT_MISSING", "INPUT_MISSING"),
    ],
)

# ---------- Gaja-Kesari
ysimple(
    name="gaja-kesari",
    status="DEFINED (T0) with T4 alternates",
    method="_check_gaja_kesari (audit_A row 13, 0007)",
    prims=[
        "SIGN",
        "HOUSE_FROM",
        "KENDRA",
        "IS_BENEFIC",
        "JOINED",
        "GRAHA_ASPECTS",
        "DEBILITATED",
        "COMBUST",
        "ENEMY_SIGN",
    ],
    inputs=[
        planet_input("jupiter"),
        planet_input("moon"),
        LAG,
        (
            "lon_mercury, lon_venus, lon_sun, malefics",
            "benefic link, Mercury association, combustion",
            "INPUT_MISSING",
        ),
        STATES,
    ],
    options=[
        (
            "gaja_kesari_mode",
            '"bphs": Jupiter kendra from Lagna OR Moon + benefic link + 3 exclusions',
            '"phaladeepika": kendra from Moon only, no further nodes (PD 6.14, Raman); "jp": (a) kendra from Moon OR (b) Moon aspected by Venus, Jupiter and Mercury, none debilitated/combust (JP 7.116)',
            "audit_A row 13; progress_A_pass1 — T4",
        ),
        ("gk_moon_counts_as_benefic", "TRUE", "FALSE (P3 paksha)", "audit_A 0007 — T3"),
        ("gk_enemy_sign_basis", '"guest"', '"host"', "audit_A Systemic 5 — T4 owner"),
        (
            "gk_reject_moon_debilitated",
            "FALSE",
            "TRUE",
            "no verse found (audit_A_trees GK node 7) — no source",
        ),
    ],
    evidence=[
        (
            "Jupiter in kendra from Lagna OR Moon",
            "T0",
            "BPHS 36.3 [V] (audit_A_trees GK 2)",
        ),
        ("Jupiter joined or aspected by a benefic", "T0", "BPHS 36.3 [V]"),
        (
            "Mercury counts only if not joined a malefic",
            "T0",
            "BPHS 34 [V] (audit_A_trees GK 3)",
        ),
        ("NOT Jupiter debilitated", "T0", "BPHS 36.4 [V]"),
        ("NOT Jupiter combust", "T0", "BPHS 36.4 [V]; orb T3 (P5)"),
        (
            "NOT Jupiter in inimical sign",
            "T0 (rule) / T4 (basis)",
            "BPHS 36.4 [V]; audit_A Systemic 5",
        ),
        ("ALT kendra from Moon only", "T0", "PD 6.14 [V]; Raman; JP 7.116(a)"),
        (
            "ALT Moon aspected by Ve, Ju, Me (not debilitated/combust)",
            "T0",
            "JP 7.116(b) (progress_A_pass1)",
        ),
        ("ALT Moon not debilitated", "no source", "audit_A_trees GK 7"),
        (
            "Saravali 31.34-37",
            "T0 (results only)",
            "progress_A_pass1: no named yoga, no qualifier",
        ),
    ],
    pseudo="""FUNCTION EVALUATE_GAJA_KESARI(chart, config, mode)
    IF NOT PRESENT(lon_jupiter) OR NOT PRESENT(lon_moon) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GK.P0") END IF
    SET jup_kendra_moon TO HOUSE_FROM(SIGN(lon_moon), SIGN(lon_jupiter)) IN KENDRA
    # Priority 1: mode PD
    IF config.gaja_kesari_mode = "phaladeepika" THEN
        IF jup_kendra_moon THEN RETURN RESULT("FORMED", TRUE, "kendra from Moon", "GK.P1") ELSE RETURN RESULT("NOT_FORMED", FALSE, "", "GK.P2") END IF
    END IF
    # Priority 2: mode JP
    IF config.gaja_kesari_mode = "jp" THEN
        IF jup_kendra_moon THEN RETURN RESULT("FORMED", TRUE, "JP 7.116(a)", "GK.P3") END IF
        IF ANY p IN {Venus, Mercury, Sun} WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GK.P0j") END IF
        SET b_ok TO ALL p IN {Venus, Jupiter, Mercury} WITH GRAHA_ASPECTS(p, Moon) AND NOT DEBILITATED(p) AND NOT COMBUST(p)
        IF b_ok THEN RETURN RESULT("FORMED", TRUE, "JP 7.116(b)", "GK.P4") ELSE RETURN RESULT("NOT_FORMED", FALSE, "", "GK.P5") END IF
    END IF
    # Priority 3: default BPHS
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "GK.P0b") END IF
    SET jup_kendra_lagna TO H(Jupiter) IN KENDRA
    IF NOT (jup_kendra_lagna OR jup_kendra_moon) THEN RETURN RESULT("NOT_FORMED", FALSE, "Jupiter not in kendra", "GK.P6") END IF
    SET benefic_link TO EXISTS b IN SEVEN_GRAHAS WITH b <> Jupiter AND (IS_BENEFIC(b) OR (b = Moon AND config.gk_moon_counts_as_benefic)) AND (JOINED(b, Jupiter) OR GRAHA_ASPECTS(b, Jupiter))
    IF NOT benefic_link THEN RETURN RESULT("NOT_FORMED", FALSE, "no benefic yuti/drishti", "GK.P7") END IF
    IF DEBILITATED(Jupiter) THEN RETURN RESULT("NOT_FORMED", FALSE, "Jupiter debilitated", "GK.P8") END IF
    IF COMBUST(Jupiter, chart, config) THEN RETURN RESULT("NOT_FORMED", FALSE, "Jupiter combust", "GK.P9") END IF
    IF ENEMY_SIGN(Jupiter, config.gk_enemy_sign_basis) THEN RETURN RESULT("NOT_FORMED", FALSE, "Jupiter in enemy sign", "GK.P10") END IF
    IF config.gk_reject_moon_debilitated AND DEBILITATED(Moon) THEN RETURN RESULT("NOT_FORMED", FALSE, "Moon debilitated (no source)", "GK.P11") END IF
    RETURN RESULT("FORMED", TRUE, (kendra_basis, benefic_list), "GK.P12")
END FUNCTION
# BPHS 36.4 exclusions are written as formation conditions ("not debilitated, combust or in an enemy sign") and run in BOTH modes.
# No separate cancellation clause exists: WITH = WITHOUT.""",
    paths=[
        ("GK.P0/P0b/P0j", "missing", "both", "INPUT_MISSING"),
        ("GK.P1", "pd mode, Jupiter kendra from Moon", "both", "FORMED"),
        ("GK.P2", "pd mode, not", "both", "NOT_FORMED"),
        ("GK.P3", "jp (a)", "both", "FORMED"),
        ("GK.P4", "jp (b)", "both", "FORMED"),
        ("GK.P5", "jp neither", "both", "NOT_FORMED"),
        ("GK.P6", "bphs: no kendra", "both", "NOT_FORMED"),
        ("GK.P7", "no benefic link", "both", "NOT_FORMED"),
        ("GK.P8", "Jupiter debilitated", "both", "NOT_FORMED"),
        ("GK.P9", "Jupiter combust", "both", "NOT_FORMED"),
        ("GK.P10", "enemy sign", "both", "NOT_FORMED"),
        ("GK.P11", "option & Moon debilitated", "both", "NOT_FORMED"),
        ("GK.P12", "all pass", "both", "FORMED"),
    ],
    tests=[
        (
            "T1",
            "0°/360",
            "Lagna 5 Aries; Moon 359.9 Pisces (waxing: Sun 300); Jupiter 90.0 Cancer",
            "Jupiter H=4 kendra; Moon aspects Jupiter? HOUSE_FROM(11,3)=5 no; Moon JOINED? no → check others; place Venus 95 Cancer → link",
            "FORMED P12 (Jupiter exalted, not enemy)",
            "same",
        ),
        (
            "T2",
            "debilitated",
            "Jupiter 280 Capricorn in 10th from Aries Lagna, Venus joined",
            "P8",
            "NOT_FORMED P8",
            "same",
        ),
        (
            "T3",
            "combust border",
            "Jupiter 100, Sun at ANG_SEP = COMBUSTION_ORBS[Jupiter] exactly",
            "strict < → not combust",
            "FORMED if others pass",
            "same",
        ),
        (
            "T4",
            "enemy basis",
            "Jupiter in Taurus (Venus sign) in kendra with Moon joined",
            "guest: Venus is an enemy of Jupiter → P10; host: Venus treats Jupiter neutral → passes",
            "NOT_FORMED P10 (guest)",
            "same",
        ),
        (
            "T5",
            "pd mode",
            "Jupiter debilitated in 4th from Moon, mode=phaladeepika",
            "no exclusions in PD",
            "FORMED P1",
            "same",
        ),
        (
            "T6",
            "retrograde",
            "Jupiter retrograde",
            "no retro node; combust uses normal orb (no retro entry for Jupiter)",
            "unchanged",
            "same",
        ),
        (
            "T7",
            "Mercury link with malefic",
            "only benefic touching Jupiter is Mercury, joined with Saturn",
            "Mercury malefic → P7",
            "NOT_FORMED P7",
            "same",
        ),
        miss("GK", "lon_jupiter"),
    ],
    gaps=[
        "Enemy-sign basis (G-PRIM-4) — owner.",
        "Combust orb (G-PRIM-1).",
        "Mode default BPHS vs PD (most popular) — owner may override.",
        "Moon-debilitated rejection has no source.",
    ],
)

# ---------- Kemadruma
ysimple(
    name="kemadruma yoga",
    status="DEFINED (T0) with cancellations (bhanga) T0/T2/no-source",
    method="_check_kemadruma (audit_A row 17, 0011)",
    prims=[
        "SIGN",
        "HOUSE_FROM",
        "KENDRA",
        "NON_SUN",
        "GRAHA_ASPECTS",
        "JOINED",
        "IS_BENEFIC",
        "IS_MALEFIC",
        "P8",
    ],
    inputs=[
        planet_input("moon"),
        LAG,
        ALL7,
        ("lon_rahu, lon_ketu", "only if include_nodes", "INPUT_MISSING"),
    ],
    options=[
        (
            "kema_formation",
            '"bphs": no planet (ex-Sun) conj Moon, in 2/12 from Moon, or in kendra from Lagna',
            '"saravali": no 2/12, no kendra-from-Moon planet AND Moon unaspected (Saravali 13.2); "hs": no 2/12, no kendra from Moon (HS 19.8); "jp71": Moon in 1st/7th unaspected by Jupiter (JP 7.71)',
            "audit_A row 17; audit_A_trees — T4",
        ),
        (
            "kema_kendra_from_moon_cancels",
            "FALSE",
            'TRUE (planet in kendra from Moon cancels — PD 6.5 "some")',
            "audit_A 0011 — T0 alt",
        ),
        (
            "kema_moon_in_kendra_cancels",
            "FALSE",
            "TRUE",
            "no verse located (audit_A_trees 7) — no source",
        ),
        (
            "kema_jp80_bhanga",
            "TRUE in WITH mode",
            "FALSE",
            "JP 7.80 [V via vedicpupil] — T2",
        ),
        ("include_nodes", "FALSE", "TRUE", "Raman excludes nodes — T2"),
    ],
    evidence=[
        (
            "No planet (ex-Sun, ex-nodes) in 2nd/12th from Moon",
            "T0",
            "BPHS 37.11; Saravali 13.2; HS 19.8 (audit_A_trees)",
        ),
        ("No planet conjunct Moon", "T0", "BPHS 37.11-13"),
        ("No planet (ex-Sun) in kendra from Lagna", "T0", "BPHS 37.11-13"),
        ("ALT no planet in kendra from Moon", "T0", "PD 6.5; Saravali 13.2; HS 19.8"),
        (
            "ALT Moon unaspected by all planets",
            "T0",
            "Saravali 13.2 (conjunctive Sanskrit reading)",
        ),
        (
            "ALT formation Moon in 1/7 unaspected by Jupiter",
            "T2",
            "JP 7.71 via vedicpupil",
        ),
        (
            "BHANGA-1 Moon or Venus in kendra aspected by Jupiter",
            "T2",
            "JP 7.80 via vedicpupil",
        ),
        (
            "BHANGA-2 Moon with benefics, or between malefics, aspected by Jupiter",
            "T2",
            "JP 7.80 via vedicpupil",
        ),
        ("BHANGA-3 planet in kendra from Moon", "T0 (alt)", 'PD 6.5 "some"'),
        ("BHANGA-4 Moon in kendra from Lagna", "no source", "audit_A_trees 7"),
    ],
    pseudo="""FUNCTION EVALUATE_KEMADRUMA(chart, config, mode)
    IF NOT PRESENT(lon_moon) OR NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KEMA.P0") END IF
    SET others TO ALL p IN SEVEN_GRAHAS WITH p NOT IN {Moon, Sun}            # nodes added only if include_nodes
    SET occ_2_12 TO EXISTS p IN others WITH HOUSE_FROM(SIGN(lon_moon), SIGN(lon_p)) IN {2, 12}
    SET conj_moon TO EXISTS p IN others WITH SIGN(lon_p) = SIGN(lon_moon)
    SET kendra_lagna TO EXISTS p IN others WITH H(p) IN KENDRA
    SET kendra_moon TO EXISTS p IN others WITH HOUSE_FROM(SIGN(lon_moon), SIGN(lon_p)) IN {4, 7, 10}
    SET moon_aspected TO EXISTS p IN SEVEN_GRAHAS WITH p <> Moon AND GRAHA_ASPECTS(p, Moon)
    # ---- formation (both modes)
    IF config.kema_formation = "bphs" THEN SET formed TO NOT occ_2_12 AND NOT conj_moon AND NOT kendra_lagna
    ELSE IF config.kema_formation = "saravali" THEN SET formed TO NOT occ_2_12 AND NOT kendra_moon AND NOT moon_aspected
    ELSE IF config.kema_formation = "hs" THEN SET formed TO NOT occ_2_12 AND NOT kendra_moon
    ELSE IF config.kema_formation = "jp71" THEN SET formed TO H(Moon) IN {1, 7} AND NOT GRAHA_ASPECTS(Jupiter, Moon)
    ELSE RETURN RESULT("INPUT_MISSING", FALSE, "unknown kema_formation", "KEMA.P0c")
    END IF
    IF NOT formed THEN RETURN RESULT("NOT_FORMED", FALSE, (occ_2_12, conj_moon, kendra_lagna), "KEMA.P1") END IF
    IF mode = "WITHOUT_CANCELLATIONS" THEN RETURN RESULT("FORMED", TRUE, "no bhanga evaluated", "KEMA.P2") END IF
    # ---- cancellations, numbered priority (WITH mode); first firing rule is reported, all firing rules are listed
    SET fired TO EMPTY
    IF config.kema_jp80_bhanga AND ((H(Moon) IN KENDRA AND GRAHA_ASPECTS(Jupiter, Moon)) OR (H(Venus) IN KENDRA AND GRAHA_ASPECTS(Jupiter, Venus))) THEN APPEND "B1_JP7.80a" TO fired END IF
    SET moon_with_benefic TO EXISTS b WITH b <> Moon AND IS_BENEFIC(b) AND JOINED(b, Moon)
    SET moon_hemmed TO EXISTS q1 WITH IS_MALEFIC(q1) AND HOUSE_FROM(SIGN(lon_moon), SIGN(lon_q1)) = 2 AND EXISTS q2 WITH IS_MALEFIC(q2) AND HOUSE_FROM(SIGN(lon_moon), SIGN(lon_q2)) = 12
    IF config.kema_jp80_bhanga AND (moon_with_benefic OR moon_hemmed) AND GRAHA_ASPECTS(Jupiter, Moon) THEN APPEND "B2_JP7.80b" TO fired END IF
    IF config.kema_kendra_from_moon_cancels AND kendra_moon THEN APPEND "B3_PD6.5" TO fired END IF
    IF config.kema_moon_in_kendra_cancels AND H(Moon) IN KENDRA THEN APPEND "B4_NO_SOURCE" TO fired END IF
    IF COUNT(fired) > 0 THEN RETURN RESULT("FORMED_CANCELLED", FALSE, fired, "KEMA.P3_" + FIRST(fired)) END IF
    RETURN RESULT("FORMED", TRUE, "no bhanga fired", "KEMA.P4")
END FUNCTION
# Note: under kema_formation="bphs", B2 (Moon with benefic) can never fire because conj_moon is already FALSE; B2 hemmed needs 2/12 occupied, also excluded. Recorded, not hidden (chain-consistency note).""",
    paths=[
        ("KEMA.P0/P0c", "missing / bad config", "both", "INPUT_MISSING"),
        ("KEMA.P1", "formation false", "both", "NOT_FORMED"),
        ("KEMA.P2", "formed", "WITHOUT", "FORMED"),
        (
            "KEMA.P3_B1_JP7.80a",
            "formed AND (Moon or Venus in kendra aspected by Jupiter)",
            "WITH",
            "FORMED_CANCELLED",
        ),
        (
            "KEMA.P3_B2_JP7.80b",
            "formed AND Moon with benefic/hemmed AND Jupiter aspect",
            "WITH",
            "FORMED_CANCELLED",
        ),
        (
            "KEMA.P3_B3_PD6.5",
            "formed AND planet in kendra from Moon (option)",
            "WITH",
            "FORMED_CANCELLED",
        ),
        (
            "KEMA.P3_B4_NO_SOURCE",
            "formed AND Moon in kendra (option)",
            "WITH",
            "FORMED_CANCELLED",
        ),
        ("KEMA.P4", "formed, no bhanga", "WITH", "FORMED"),
    ],
    tests=[
        (
            "T1",
            "0° present (old false positive) + bhanga",
            "Lagna 15 Aries; Moon 0.0 Aries; Sun 270 Capricorn (elong 90, waxing); Mars 60 Gemini; Jupiter 120 Leo; Mercury 250, Venus 240 Sagittarius; Saturn 300 Aquarius",
            "Moon PRESENT at 0.0. Taurus/Pisces empty → occ_2_12 F; nothing else in Aries → conj F; kendras Cancer/Libra empty, Capricorn holds only Sun (excluded) → kendra_lagna F → formed. WITH: H(Moon)=1 kendra; Jupiter in Leo 9th aspect HOUSE_FROM(4,0)=9 → aspects Moon → B1",
            "FORMED P2",
            "FORMED_CANCELLED P3_B1_JP7.80a",
        ),
        (
            "T2",
            "0°/360 2nd",
            "Moon 359.9 Pisces; Saturn 0.0 Aries",
            "HOUSE_FROM(11,0)=2 → occ_2_12",
            "NOT_FORMED P1",
            "NOT_FORMED P1",
        ),
        (
            "T3",
            "Sun excluded",
            "Moon 100 Cancer alone; Sun 130 Leo (2nd); Lagna such that no kendra planet",
            "Sun ignored",
            "FORMED P2",
            "FORMED P4 if no bhanga",
        ),
        (
            "T4",
            "cancellation chain",
            "formed chart where B1 and B3 both true (options on)",
            "fired=[B1,B3], first=B1",
            "FORMED",
            "FORMED_CANCELLED P3_B1 (lists both)",
        ),
        (
            "T5",
            "formation alt",
            "kema_formation=saravali, Moon aspected by Saturn 3rd",
            "moon_aspected TRUE",
            "NOT_FORMED",
            "same",
        ),
        (
            "T6",
            "retro/combust",
            "planets retrograde/combust",
            "no node",
            "unchanged",
            "unchanged",
        ),
        miss("KEMA"),
    ],
    gaps=[
        "Four formation readings — owner picks default (BPHS used).",
        "JP 7.80 read via vedicpupil only (T2).",
        "Moon-in-kendra cancellation has no source.",
        "Interaction note: BPHS formation makes B2 unreachable — confirm intended.",
    ],
)

# ---------- Hara (BPHS 36.35-36)
ysimple(
    name="hara yoga",
    status="DEFINED (T0)",
    method="_check_hara_bphs (audit_A row 14, 0008)",
    prims=["LORD_OF_HOUSE", "HOUSE_FROM", "IS_BENEFIC"],
    inputs=[LAG, ALL7],
    options=[
        (
            "hara_require_each_house",
            "TRUE (benefic in each of 4, 9, 8 from L7)",
            "FALSE (any)",
            "BPHS 36.35-36 plural reading T1",
        )
    ],
    evidence=[
        (
            "Benefics in 4th, 9th and 8th from the 7th lord's sign",
            "T0",
            "BPHS 36.35-36 (audit_A row 14; audit_C §5–6)",
        ),
        ("No strength/combust qualifier", "T0 (absence)", "audit_C §5–6"),
    ],
    pseudo="""FUNCTION EVALUATE_HARA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "HARA.P0") END IF
    SET l7 TO LORD_OF_HOUSE(7)
    SET ref TO SIGN(lon_l7)
    SET filled TO SET OF h IN {4, 9, 8} WITH EXISTS b WITH IS_BENEFIC(b) AND HOUSE_FROM(ref, SIGN(lon_b)) = h
    IF config.hara_require_each_house AND COUNT(filled) = 3 THEN RETURN RESULT("FORMED", TRUE, filled, "HARA.P1") END IF
    IF NOT config.hara_require_each_house AND COUNT(filled) >= 1 THEN RETURN RESULT("FORMED", TRUE, filled, "HARA.P2") END IF
    RETURN RESULT("NOT_FORMED", FALSE, filled, "HARA.P3")
END FUNCTION""",
    paths=[
        ("HARA.P0", "missing", "both", "INPUT_MISSING"),
        ("HARA.P1", "each of 4/9/8 holds a benefic", "both", "FORMED"),
        ("HARA.P2", "option any", "both", "FORMED"),
        ("HARA.P3", "else", "both", "NOT_FORMED"),
    ],
    tests=[
        (
            "T1",
            "construct",
            "Lagna Aries → L7 Venus; Venus 180 Libra; Moon 270 Capricorn (4th from Libra, waxing with Sun 200); Jupiter 60 Gemini (9th); Mercury 30 Taurus (8th, Sun not in Taurus)",
            "filled {4,9,8}",
            "FORMED P1",
            "same",
        ),
        (
            "T2",
            "0°/360",
            "as T1 but Mercury 0.0 Aries",
            "HOUSE_FROM(6,0)=7 → 8th empty",
            "NOT_FORMED P3",
            "same",
        ),
        (
            "T3",
            "Mercury association",
            "T1 with Mars 40 Taurus",
            "Mercury malefic → 8th empty",
            "NOT_FORMED",
            "same",
        ),
        miss("HARA", "lagna_lon"),
    ],
    gaps=[
        "Each-house vs any reading (T1).",
        'Name collision: "hara yoga (specific)" (batch C) is a different, unsourced rule.',
        NB,
    ],
)

# ---------- Kalanidhi
ysimple(
    name="kalanidhi yoga",
    status="DEFINED (T0) — link type T4",
    method="_check_kalanidhi (audit_A row 15, 0009)",
    prims=["H", "JOINED", "GRAHA_ASPECTS", "LORD"],
    inputs=[
        LAG,
        planet_input("jupiter"),
        planet_input("mercury"),
        planet_input("venus"),
    ],
    options=[
        (
            "kalanidhi_link",
            '"yuti_or_drishti" (each of Mercury and Venus joins or aspects Jupiter)',
            '"yuti" only; "drishti" only; "jp": joined/aspected by Me and Ve OR Jupiter in a sign of Me/Ve (JP 7.158)',
            "audit_A row 15; progress_A_pass1 — T4",
        )
    ],
    evidence=[
        ("Jupiter in 2nd or 5th", "T0", "BPHS 36.31-32 (audit_A row 15)"),
        (
            "joined or aspected by both Mercury and Venus",
            "T0/T4",
            "BPHS 36.31-32; Sanskrit yuti/drishti unverified",
        ),
        ("ALT or in the sign of Me/Ve", "T0", "JP 7.158 (progress_A_pass1)"),
    ],
    pseudo="""FUNCTION EVALUATE_KALANIDHI(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR NOT PRESENT(lon_jupiter) OR NOT PRESENT(lon_mercury) OR NOT PRESENT(lon_venus) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KALANIDHI.P0") END IF
    IF H(Jupiter) NOT IN {2, 5} THEN RETURN RESULT("NOT_FORMED", FALSE, H(Jupiter), "KALANIDHI.P1") END IF
    SET link_me TO LINK(Mercury, Jupiter, config.kalanidhi_link)
    SET link_ve TO LINK(Venus, Jupiter, config.kalanidhi_link)
    IF link_me AND link_ve THEN RETURN RESULT("FORMED", TRUE, "linked by Me and Ve", "KALANIDHI.P2") END IF
    IF config.kalanidhi_link = "jp" AND LORD(SIGN(lon_jupiter)) IN {Mercury, Venus} THEN RETURN RESULT("FORMED", TRUE, "Jupiter in Me/Ve sign", "KALANIDHI.P3") END IF
    RETURN RESULT("NOT_FORMED", FALSE, (link_me, link_ve), "KALANIDHI.P4")
END FUNCTION
# LINK(a, b, "yuti") = JOINED(a, b); "drishti" = GRAHA_ASPECTS(a, b); "yuti_or_drishti" and "jp" = either.""",
    paths=[
        ("KALANIDHI.P0", "missing", "both", "INPUT_MISSING"),
        ("KALANIDHI.P1", "Jupiter not 2/5", "both", "NOT_FORMED"),
        ("KALANIDHI.P2", "both linked", "both", "FORMED"),
        ("KALANIDHI.P3", "jp & sign", "both", "FORMED"),
        ("KALANIDHI.P4", "else", "both", "NOT_FORMED"),
    ],
    tests=[
        (
            "T1",
            "construct",
            "Lagna Aries; Jupiter 30 Taurus (2nd); Mercury 35 Taurus; Venus 40 Taurus",
            "both joined",
            "FORMED P2",
            "same",
        ),
        (
            "T2",
            "jp alt",
            "Jupiter 30 Taurus, Mercury 100, Venus 100 (Cancer; neither aspects Taurus)",
            "default → P4; jp → Taurus lord Venus → P3",
            "NOT_FORMED P4 (default)",
            "same",
        ),
        (
            "T3",
            "0°/360 Lagna",
            "Lagna 359.99 Pisces; Jupiter 0.0 Aries",
            "H=2",
            "proceeds to link test",
            "same",
        ),
        miss("KALANIDHI", "lon_jupiter"),
    ],
    gaps=["Sanskrit yuti/drishti unverified (audit_A open 4).", NB],
)

# ---------- Kalpadruma
ysimple(
    name="kalpadruma yoga",
    status="DEFINED (T0)",
    method="_check_kalpadruma (audit_A row 16, 0010)",
    prims=[
        "LORD",
        "LORD_OF_HOUSE",
        "NAVAMSA_SIGN",
        "H",
        "KENDRA",
        "TRIKONA",
        "EXALTED",
        "OWN",
    ],
    inputs=[LAG, ALL7],
    options=[
        (
            "kalpadruma_accept_own",
            "FALSE",
            "TRUE (own sign also qualifies — SJC)",
            "audit_A row 16 — T2",
        )
    ],
    evidence=[
        (
            "Chain A=L1; B=dispositor of A; C=dispositor of B; D=navamsa dispositor of C",
            "T0",
            "BPHS 36.33-34 (audit_A row 16)",
        ),
        ("each of A..D in kendra or kona or exalted", "T0", "BPHS 36.33-34"),
        ("ALT own sign", "T2", "SJC (audit_A row 16)"),
    ],
    pseudo="""FUNCTION EVALUATE_KALPADRUMA(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "KALPADRUMA.P0") END IF
    SET A TO LORD_OF_HOUSE(1)
    SET B TO LORD(SIGN(lon_A))
    SET C TO LORD(SIGN(lon_B))
    SET D TO LORD(NAVAMSA_SIGN(lon_C))
    FOR EACH x IN [A, B, C, D]
        SET ok TO H(x) IN KENDRA OR H(x) IN TRIKONA OR EXALTED(x) OR (config.kalpadruma_accept_own AND OWN(x))
        IF NOT ok THEN RETURN RESULT("NOT_FORMED", FALSE, (x, H(x)), "KALPADRUMA.P1") END IF
    END FOR
    RETURN RESULT("FORMED", TRUE, [A, B, C, D], "KALPADRUMA.P2")
END FUNCTION
# Duplicates in the chain (e.g. A = B when L1 is in own sign) are evaluated once each position; T1.""",
    paths=[
        ("KALPADRUMA.P0", "missing", "both", "INPUT_MISSING"),
        ("KALPADRUMA.P1", "some chain member fails", "both", "NOT_FORMED"),
        ("KALPADRUMA.P2", "all four pass", "both", "FORMED"),
    ],
    tests=[
        (
            "T1",
            "navamsa cusp",
            "C at 3.3333… vs 3.3334 within a sign",
            "NAVAMSA_SIGN uses exact FLOOR(lon×9/30); 3°20′ boundary closed-lower",
            "D may change at exactly 10/3°",
            "same",
        ),
        (
            "T2",
            "0° navamsa",
            "C at 0.0 Aries → NAVAMSA_SIGN 0 (Aries) → D Mars",
            "exact",
            "depends on Mars",
            "same",
        ),
        (
            "T3",
            "own option",
            "B in own sign in 11th, option FALSE",
            "fails",
            "NOT_FORMED",
            "same",
        ),
        miss("KALPADRUMA", "lagna_lon"),
    ],
    gaps=[
        'Chain definition copied from audit summary "Chain A→B→C→D"; exact verse wording of each link not quoted in inputs (verify navamsa link at D).',
        NB,
    ],
)

# ---------- Shakata (Chandra)
ysimple(
    name="shakata yoga",
    status="DEFINED (T0/T2) with cancellation",
    method="_check_shakata (audit_A row 19, 0013)",
    prims=["HOUSE_FROM", "H", "KENDRA"],
    inputs=[planet_input("moon"), planet_input("jupiter"), LAG],
    options=[
        (
            "shakata_lagna_kendra_cancels",
            "TRUE (in WITH mode)",
            "FALSE",
            "PD 6.14; Raman (audit_A row 19) — T0/T2",
        )
    ],
    evidence=[
        (
            "Moon in 6th, 8th or 12th from Jupiter",
            "T0",
            "PD 6.14 (audit_A row 19); Raman",
        ),
        ("CANCELLATION: Moon in kendra from Lagna", "T0/T2", "PD 6.14; Raman"),
        ("Not the Nabhasa Sakata (BPHS 35)", "T0", "audit_A row 19"),
    ],
    pseudo="""FUNCTION EVALUATE_SHAKATA(chart, config, mode)
    IF NOT PRESENT(lon_moon) OR NOT PRESENT(lon_jupiter) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SHAKATA.P0") END IF
    SET n TO HOUSE_FROM(SIGN(lon_jupiter), SIGN(lon_moon))
    IF n NOT IN {6, 8, 12} THEN RETURN RESULT("NOT_FORMED", FALSE, n, "SHAKATA.P1") END IF
    IF mode = "WITHOUT_CANCELLATIONS" OR config.shakata_lagna_kendra_cancels = FALSE THEN RETURN RESULT("FORMED", TRUE, n, "SHAKATA.P2") END IF
    IF NOT PRESENT(lagna_lon) THEN RETURN RESULT("INPUT_MISSING", FALSE, "lagna_lon (cancellation)", "SHAKATA.P0c") END IF
    IF H(Moon) IN KENDRA THEN RETURN RESULT("FORMED_CANCELLED", FALSE, "Moon in kendra from Lagna", "SHAKATA.P3") END IF
    RETURN RESULT("FORMED", TRUE, n, "SHAKATA.P4")
END FUNCTION""",
    paths=[
        ("SHAKATA.P0/P0c", "missing", "both / WITH", "INPUT_MISSING"),
        ("SHAKATA.P1", "Moon not 6/8/12 from Jupiter", "both", "NOT_FORMED"),
        ("SHAKATA.P2", "formed", "WITHOUT (or option off)", "FORMED"),
        ("SHAKATA.P3", "formed AND Moon kendra", "WITH", "FORMED_CANCELLED"),
        ("SHAKATA.P4", "formed, Moon not kendra", "WITH", "FORMED"),
    ],
    tests=[
        (
            "T1",
            "0°/360",
            "Jupiter 359.9 Pisces; Moon 150.0 Virgo; Lagna 60 Gemini",
            "HOUSE_FROM(11,5)=7 → not",
            "NOT_FORMED",
            "NOT_FORMED",
        ),
        (
            "T2",
            "cusp",
            "Jupiter 359.9; Moon 149.99 Leo",
            "HOUSE_FROM(11,4)=6 → formed; H(Moon) from Gemini=3",
            "FORMED P2",
            "FORMED P4",
        ),
        (
            "T3",
            "cancellation",
            "Jupiter 0 Aries; Moon 160 Virgo (6th); Lagna 70 Gemini → Moon H=4",
            "kendra",
            "FORMED P2",
            "FORMED_CANCELLED P3",
        ),
        (
            "T4",
            "missing Lagna",
            "T3 without lagna",
            "WITHOUT ok; WITH needs Lagna",
            "FORMED P2",
            "INPUT_MISSING P0c",
        ),
        miss("SHAKATA"),
    ],
    gaps=["Only cancellation sourced (PD 6.14). DB generic boilerplate not used.", NB],
)

# ---------- Vasumati
ysimple(
    name="vasumati yoga",
    status="DEFINED (T0)",
    method="_check_vasumati (audit_A row 24, 0014)",
    prims=["HOUSE_FROM", "UPACHAYA", "IS_BENEFIC"],
    inputs=[LAG, planet_input("moon"), ALL7],
    options=[
        (
            "vasumati_min_benefics",
            "3 (all benefics, i.e. Jupiter, Venus, Mercury)",
            "1/2 grade by count (Raman; BPHS 37.6 graded)",
            "audit_A row 24 — T2",
        ),
        (
            "vasumati_reference",
            '"lagna_or_moon"',
            '"lagna","moon" (BPHS 37.6 from Moon)',
            "PD 6.19; BPHS 37.6 — T0",
        ),
    ],
    evidence=[
        (
            "All benefics in upachayas from Lagna or Moon",
            "T0",
            "PD 6.19 (audit_A row 24)",
        ),
        ("graded by count", "T2", "Raman; BPHS 37.6 (audit_A row 24)"),
        ("UPACHAYA set {3,6,10,11}", "T3", "primitives P1"),
    ],
    pseudo="""FUNCTION EVALUATE_VASUMATI(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR NOT PRESENT(lon_moon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "VASUMATI.P0") END IF
    SET ben TO ALL p IN {Mercury, Jupiter, Venus} WITH IS_BENEFIC(p)
    SET best TO 0
    FOR EACH r IN refs per config.vasumati_reference
        SET k TO COUNT(p IN ben WITH HOUSE_FROM(r, SIGN(lon_p)) IN UPACHAYA)
        SET best TO MAX(best, k)
    END FOR
    IF best >= config.vasumati_min_benefics AND best >= 1 THEN RETURN RESULT("FORMED", TRUE, (best, ref), "VASUMATI.P1") END IF
    RETURN RESULT("NOT_FORMED", FALSE, best, "VASUMATI.P2")
END FUNCTION
# Moon itself is the reference in the Moon frame and is not counted as a member (T1).""",
    paths=[
        ("VASUMATI.P0", "missing", "both", "INPUT_MISSING"),
        ("VASUMATI.P1", "count ≥ threshold", "both", "FORMED"),
        ("VASUMATI.P2", "else", "both", "NOT_FORMED"),
    ],
    tests=[
        (
            "T1",
            "0°/360",
            "Lagna 300 Aquarius; Jupiter 0.0 Aries (3rd); Venus 210 Scorpio (10th); Mercury 330 Pisces? (2nd) ",
            "2 in upachaya",
            "NOT_FORMED (min 3)",
            "same",
        ),
        ("T2", "alt min", "T1 with min=2", "2≥2", "FORMED", "same"),
        (
            "T3",
            "Mercury malefic",
            "Mercury joined Saturn",
            "ben excludes Mercury → max 2",
            "NOT_FORMED at min 3",
            "same",
        ),
        miss("VASUMATI", "lagna_lon"),
    ],
    gaps=[
        '"All benefics" — whether Moon is a benefic member in the Lagna frame is not stated (T4).',
        NB,
    ],
)

# ---------- Subhakartari
ysimple(
    name="subhakartari yoga",
    status="DEFINED (T0)",
    method="_check_subhakartari (audit_A row 25, 0015)",
    prims=["H", "IS_BENEFIC", "IS_MALEFIC"],
    inputs=[LAG, ALL7],
    options=[
        (
            "subhakartari_pure",
            "FALSE",
            "TRUE (no malefic may share 2/12)",
            "old engine (audit_A row 25) — T3",
        )
    ],
    evidence=[
        (
            "Benefics in 12th and 2nd from Lagna",
            "T0",
            "PD 6.8; BPHS 36.1; JP 7.125 Saumya-kartari (audit_A row 25; progress_A_pass1)",
        ),
        ("old: only benefics there", "T3", "engine before 0015"),
    ],
    pseudo="""FUNCTION EVALUATE_SUBHAKARTARI(chart, config, mode)
    IF NOT PRESENT(lagna_lon) OR ANY p IN SEVEN_GRAHAS WITH NOT PRESENT(lon_p) THEN RETURN RESULT("INPUT_MISSING", FALSE, missing_list, "SUBHAKARTARI.P0") END IF
    SET b2 TO EXISTS p WITH IS_BENEFIC(p) AND H(p) = 2
    SET b12 TO EXISTS p WITH IS_BENEFIC(p) AND H(p) = 12
    IF NOT (b2 AND b12) THEN RETURN RESULT("NOT_FORMED", FALSE, (b2, b12), "SUBHAKARTARI.P1") END IF
    IF config.subhakartari_pure AND EXISTS q WITH IS_MALEFIC(q) AND H(q) IN {2, 12} THEN RETURN RESULT("NOT_FORMED", FALSE, "malefic shares", "SUBHAKARTARI.P2") END IF
    RETURN RESULT("FORMED", TRUE, (b2, b12), "SUBHAKARTARI.P3")
END FUNCTION""",
    paths=[
        ("SUBHAKARTARI.P0", "missing", "both", "INPUT_MISSING"),
        ("SUBHAKARTARI.P1", "not both", "both", "NOT_FORMED"),
        ("SUBHAKARTARI.P2", "pure AND malefic shares", "both", "NOT_FORMED"),
        ("SUBHAKARTARI.P3", "else", "both", "FORMED"),
    ],
    tests=[
        (
            "T1",
            "0°/360",
            "Lagna 359.9 Pisces; Venus 0.0 Aries (2nd); Jupiter 330 Aquarius (12th)",
            "both",
            "FORMED",
            "same",
        ),
        ("T2", "pure", "T1 + Saturn 10 Aries; pure TRUE", "P2", "NOT_FORMED", "same"),
        ("T3", "cusp", "Venus 30.0 Taurus", "3rd", "NOT_FORMED", "same"),
        miss("SUBHAKARTARI", "lagna_lon"),
    ],
    gaps=[NB],
)
