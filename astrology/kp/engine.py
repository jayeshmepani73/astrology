import datetime

from astrology.constants import (
    DASHA_YEARS,
    JME_PLANET_IDS,
    NAK_SPAN_DEG,
    NAK_SPAN_MIN,
    NAKSHATRA_LORDS,
    SIDM_MAP,
    SIGN_LORDS,
    TOTAL_DASHA_YEARS,
    VIMSHOTTARI_ORDER,
)
from astrology.constants import (
    KP_EPS as EPS,
)
from astrology.constants import (
    NAKSHATRA_LORDS as NAKSHATRA_OWNERS,
)
from astrology.constants import (
    NAKSHATRA_NAMES as NAKSHATRAS,
)
from astrology.panchanga.panchanga import get_nakshatra_info
from astronomy import jme_compat as jme
from astronomy.ephemeris import normalize
from astronomy.sun_times import get_sunrise_sunset

# ==============================================================================
# CORE KP (STAR/SUB)
# ==============================================================================


def kp_sub_and_sublord(lon_deg):
    lon = normalize(lon_deg)

    # 1. Sign Lord
    sign_idx = int(lon / 30)
    sign_lord = SIGN_LORDS[sign_idx]
    nak_idx = min(26, int(lon // NAK_SPAN_DEG))
    star_lord = NAKSHATRA_OWNERS[nak_idx]
    nak_name = NAKSHATRAS[nak_idx]
    degrees_in_nak = max(0.0, lon - (nak_idx * NAK_SPAN_DEG))
    min_in_nak = degrees_in_nak * 60.0

    start_lord_idx = VIMSHOTTARI_ORDER.index(star_lord)
    cur = 0.0
    sub_lord, sub_idx, sub_start, sub_span = None, None, None, None
    for i in range(9):
        p = VIMSHOTTARI_ORDER[(start_lord_idx + i) % 9]
        span = (DASHA_YEARS[p] / TOTAL_DASHA_YEARS) * NAK_SPAN_MIN
        if (cur + span) + EPS >= min_in_nak:
            sub_lord, sub_idx, sub_start, sub_span = p, i, cur, span
            min_into_sub = min_in_nak - cur
            break
        cur += span

    if sub_lord is None:  # Fallback
        sub_idx, sub_lord = 8, VIMSHOTTARI_ORDER[(start_lord_idx + 8) % 9]
        sub_start = sum(
            (
                DASHA_YEARS[VIMSHOTTARI_ORDER[(start_lord_idx + j) % 9]]
                / TOTAL_DASHA_YEARS
            )
            * NAK_SPAN_MIN
            for j in range(8)
        )
        sub_span = (DASHA_YEARS[sub_lord] / TOTAL_DASHA_YEARS) * NAK_SPAN_MIN
        min_into_sub = min_in_nak - sub_start

    cur_ss, ss_lord, _ss_idx = 0.0, None, None
    s_sub_idx = VIMSHOTTARI_ORDER.index(sub_lord)
    for i in range(9):
        p = VIMSHOTTARI_ORDER[(s_sub_idx + i) % 9]
        ss_span = (DASHA_YEARS[p] / TOTAL_DASHA_YEARS) * sub_span
        if (cur_ss + ss_span) + EPS >= min_into_sub:
            ss_lord, _ss_idx = p, i
            break
        cur_ss += ss_span

    return {
        "sign_lord": sign_lord,
        "star_lord": star_lord,  # KP terminology synonym
        "nakshatra": nak_name,
        "nakshatra_lord": star_lord,
        "sub_lord": sub_lord,
        "sub_sub_lord": ss_lord or VIMSHOTTARI_ORDER[(s_sub_idx + 8) % 9],
        "degrees_in_nak": degrees_in_nak,
        "minutes_in_nak": min_in_nak,
        "sub_index": sub_idx,
        "minutes_into_sub": min_into_sub,
    }


# ==============================================================================
# SIGNIFICATORS
# ==============================================================================


def get_node_agents(planets, h_map):
    from astrology.utils import (
        get_sign_lord,
        is_conjunct,
    )

    agents = {"Rahu": set(), "Ketu": set()}
    for node in ["Rahu", "Ketu"]:
        if node not in planets:
            continue
        lon = planets[node]
        agents[node].add(get_sign_lord(int(lon / 30)))
        for p, _p_lon in planets.items():
            if p not in ["Rahu", "Ketu"] and is_conjunct(node, p, planets):
                agents[node].add(p)
        # for p in get_aspects_to_planet(node, planets): agents[node].add(p) # Disabled to match Reference App (Strict Rules)
    return {k: sorted(v) for k, v in agents.items()}


def calculate_all_kp_significators(planets, cusps, h_map):
    p_star_lords = {p: get_nakshatra_info(lon)[2] for p, lon in planets.items()}
    node_agents = get_node_agents(planets, h_map)
    p_rep_by = {}
    for node, ags in node_agents.items():
        for a in ags:
            if a not in p_rep_by:
                p_rep_by[a] = []
            p_rep_by[a].append(node)

    sigs = {}
    for i in range(12):
        h = i + 1
        own = SIGN_LORDS[int(cusps[i] / 30)]
        occ = [p for p, ph in h_map.items() if ph == h]
        la = []
        for p, sl in p_star_lords.items():
            if sl in occ:
                la.append(p)
                # if p in p_rep_by: la.extend(p_rep_by[p])
        lc = []
        for p, sl in p_star_lords.items():
            if sl == own:
                lc.append(p)
                # if p in p_rep_by: lc.extend(p_rep_by[p])
        ld = [own]
        # if own in p_rep_by: ld.extend(p_rep_by[own])
        sigs[h] = {
            "A": sorted(list(set(la))),
            "B": sorted(list(set(occ))),
            "C": sorted(list(set(lc))),
            "D": sorted(list(set(ld))),
        }
    return sigs


# ==============================================================================
# RULING PLANETS & HORARY
# ==============================================================================


def get_day_lord(dt, lat, lon):
    sr, _ = get_sunrise_sunset(
        {
            "year": dt.year,
            "month": dt.month,
            "day": dt.day,
            "timezone": "UTC",
            "latitude": lat,
            "longitude": lon,
        }
    )
    check = dt - datetime.timedelta(days=1) if dt < sr else dt
    return {
        0: "Moon",
        1: "Mars",
        2: "Mercury",
        3: "Jupiter",
        4: "Venus",
        5: "Saturn",
        6: "Sun",
    }[check.weekday()]


def get_kerala_ruling_planets(data):
    dl = get_day_lord(data["date"], data["latitude"], data["longitude"])
    m_lon, a_lon = data["planets"]["Moon"], data["ascendant"]
    m_info, a_info = kp_sub_and_sublord(m_lon), kp_sub_and_sublord(a_lon)
    rps = {
        "Asc_Star": a_info["nakshatra_lord"],
        "Asc_Sign": SIGN_LORDS[int(a_lon / 30)],
        "Moon_Star": m_info["nakshatra_lord"],
        "Moon_Sign": SIGN_LORDS[int(m_lon / 30)],
        "Day": dl,
    }
    return {
        "rps": rps,
        "details": {"asc_sub": a_info["sub_lord"], "moon_sub": m_info["sub_lord"]},
    }


def calculate_kp_ruling_planets(
    planets, ascendant, dt, lat, lon, retrograde_planets=None
):
    """
    Calculates KP Ruling Planets (RPs) with Node Proxies.

    Standard KP Ruling Planets Order:
    1. Ascendant Star Lord (ASTL)
    2. Ascendant Sign Lord (ASL)
    3. Moon Star Lord (MSTL)
    4. Moon Sign Lord (MSL)
    5. Day Lord (DL)

    Node Proxy Logic (Nodes act for planets they represent):
    - Conjunction: Node conjoined with an RP.
    - Aspect: Node aspected by an RP.
    - Sign Lord: Node in the sign of an RP.
    Nodes are considered stronger than the planets they replace/represent.
    """
    from astrology.kp.aspects import calculate_planetary_aspects
    from astrology.utils import get_sign_lord, is_conjunct

    dl = get_day_lord(dt, lat, lon)
    m_lon = planets["Moon"]
    m_info = kp_sub_and_sublord(m_lon)
    a_info = kp_sub_and_sublord(ascendant)

    # 1. Identify Primary RPs
    primary = {
        "Asc_Star": a_info["nakshatra_lord"],
        "Asc_Sign": a_info["sign_lord"],
        "Asc_Sub": a_info["sub_lord"],
        "Moon_Star": m_info["nakshatra_lord"],
        "Moon_Sign": m_info["sign_lord"],
        "Moon_Sub": m_info["sub_lord"],
        "Day": dl,
    }

    # Original list for reference
    raw_rps = [
        primary["Asc_Star"],
        primary["Asc_Sign"],
        primary["Asc_Sub"],
        primary["Moon_Star"],
        primary["Moon_Sign"],
        primary["Moon_Sub"],
        primary["Day"],
    ]
    rp_set = list(dict.fromkeys(raw_rps))

    # 2. Calculate Node Proxies
    # Nodes act as agents if they are:
    # a) Conjoined with an RP
    # b) Aspected by an RP
    # c) Sitting in the sign of an RP

    node_proxies = {"Rahu": [], "Ketu": []}
    aspects = calculate_planetary_aspects(planets)

    # We want to know if a Node REPLACES or ACCOMPANIES an RP.
    # Standard practice: List Nodes that represent RPs at the top or flag them.
    # We will return the standard list + a "Node Agents" list.

    active_nodes = []

    for node in ["Rahu", "Ketu"]:
        if node not in planets:
            continue
        node_lon = planets[node]
        node_sign_lord = get_sign_lord(int(node_lon / 30))

        is_agent = False
        reasons = []

        # c) Sign Lord Check: Is Node in sign of an RP?
        if node_sign_lord in rp_set:
            is_agent = True
            reasons.append(f"In Sign of {node_sign_lord}")

        # a) Conjunction Check: Is Node conjoined with an RP?
        for rp in rp_set:
            if rp in ["Rahu", "Ketu"]:
                continue  # RP itself shouldn't be a node usually, but possible
            if is_conjunct(node, rp, planets, orb_deg=3.3):  # Tight orb
                is_agent = True
                reasons.append(f"Conjunct {rp}")

        # b) Aspect Check: Is Node aspected by an RP? (Western Aspects in KP)
        # We check if an RP casts an aspect ON the Node.
        for asp in aspects:
            if asp["Target"] == node and asp["Planet"] in rp_set:
                if asp["Type"] in [
                    "Conjunction",
                    "Opposition",
                    "Trine",
                    "Square",
                    "Sextile",
                ]:
                    is_agent = True
                    reasons.append(f"Aspected by {asp['Planet']} ({asp['Type']})")

        if is_agent:
            active_nodes.append(node)
            node_proxies[node] = reasons

    # 3. Construct Final List
    # Nodes are usually listed first or marked.
    # We will provide the structured dictionary.

    retro_status = {}
    if retrograde_planets:
        all_relevant = dict.fromkeys(raw_rps + active_nodes)
        for p in all_relevant:
            retro_status[p] = p in retrograde_planets

    return {
        "primary_rps": primary,
        "node_agents": {k: v for k, v in node_proxies.items() if v},  # Only active
        "retrograde_status": retro_status,
        "ordered_candidates": active_nodes + raw_rps,
    }


def generate_kp_horary_table():
    res = []
    seed = 1
    for n in range(27):
        sl = NAKSHATRA_LORDS[n]
        st_idx = VIMSHOTTARI_ORDER.index(sl)
        prog = 0.0
        for i in range(9):
            sub = VIMSHOTTARI_ORDER[(st_idx + i) % 9]
            span = (DASHA_YEARS[sub] / TOTAL_DASHA_YEARS) * NAK_SPAN_DEG
            start, end = n * NAK_SPAN_DEG + prog, n * NAK_SPAN_DEG + prog + span
            s1, s2 = int(start / 30), int((end - 1e-9) / 30)
            if s1 == s2:
                res.append(
                    {
                        "seed": seed,
                        "sign_idx": s1,
                        "star": sl,
                        "sub": sub,
                        "start": start,
                        "end": end,
                    }
                )
                seed += 1
            else:
                res.append(
                    {
                        "seed": seed,
                        "sign_idx": s1,
                        "star": sl,
                        "sub": sub,
                        "start": start,
                        "end": (s1 + 1) * 30.0,
                    }
                )
                seed += 1
                res.append(
                    {
                        "seed": seed,
                        "sign_idx": s2,
                        "star": sl,
                        "sub": sub,
                        "start": (s1 + 1) * 30.0,
                        "end": end,
                    }
                )
                seed += 1
            prog += span
    return res


def calculate_kp_horary_chart(seed, dt, lat, lon):
    table = generate_kp_horary_table()
    ent = next((x for x in table if x["seed"] == seed), None)
    if not ent:
        raise ValueError("Invalid seed")
    target = ent["start"]

    # Save current Ayanamsa mode to restore later (Default Lahiri)
    # jme.get_sid_mode() returns (method, ayan_t0, ayan_initial_value)
    # The compatibility layer tracks the mode used by this application.

    j_start = jme.julday(
        dt.year, dt.month, dt.day, dt.hour + dt.minute / 60.0 + dt.second / 3600.0
    )

    # Calculate KP New (Balachandran) Logic
    epoch_1900_jd = 2415125.0
    t_years = (j_start - epoch_1900_jd) / 365.2422
    base_val = 22.375
    rate_p = 50.2388475
    accel_a = 0.000111
    ayan_seconds = (t_years * rate_p) + ((t_years**2) * accel_a)
    kp_ayan_formula = base_val + (ayan_seconds / 3600.0)

    # Set KP Mode
    jme.set_sid_mode(jme.SIDM_USER, j_start, kp_ayan_formula)

    try:
        # Search for time with this Asc
        low = dt.replace(hour=0, minute=0, second=0)
        ft = None
        for h in range(0, 24, 1):
            t = low + datetime.timedelta(hours=h)
            jd = jme.julday(t.year, t.month, t.day, t.hour + t.minute / 60.0)
            ayan = jme.get_ayanamsa_ut(jd, jme.SIDM_USER, true_of_date=False)
            asc = (jme.houses(jd, lat, lon, b"P")[1][0] - ayan) % 360
            if (
                abs((asc - target + 180) % 360 - 180) < 15
            ):  # Close enough to start iterative
                ft = t
                break

        # If we found a coarse time, refine it (simplified placeholder)
        if not ft:
            ft = dt  # Fallback

        # Calculate planets directly under the currently active KP sidereal mode.
        flags = jme.FLG_JME | jme.FLG_SIDEREAL
        jd_dt = jme.julday(
            dt.year, dt.month, dt.day, dt.hour + dt.minute / 60.0 + dt.second / 3600.0
        )
        planets = {}
        for p, pid in JME_PLANET_IDS.items():
            planets[p] = normalize(jme.calc_ut(jd_dt, pid, flags)[0][0])
        planets["Ketu"] = normalize(planets["Rahu"] + 180.0)
        return {
            "seed": seed,
            "asc": target,
            "ayanamsa": {
                "name": "KP New (Balachandran 2003)",
                "mode": "USER",
                "degree": float(
                    jme.get_ayanamsa_ut(jd_dt, jme.SIDM_USER, true_of_date=False)
                ),
            },
            "planets": planets,
        }

    finally:
        # Restore configured default mode (typically Lahiri).
        from config import AYANAMSA as CONFIG_AYANAMSA

        mode = SIDM_MAP.get(str(CONFIG_AYANAMSA).upper())
        if mode is None:
            raise ValueError(f"Unknown ayanamsa: {CONFIG_AYANAMSA}")
        jme.set_sid_mode(mode)


def get_house_significators(h_num, h_map, planets, cusps):
    return calculate_all_kp_significators(planets, cusps, h_map).get(
        h_num, {"A": [], "B": [], "C": [], "D": []}
    )


def calculate_fortuna(asc, sun, moon):
    return normalize(asc + moon - sun)


def get_planetary_significators(house_sigs):
    """
    Pivots House-based significators to Planet-based.
    Returns {Planet: {I: [Houses], II: [Houses], III: [Houses], IV: [Houses]}}
    """
    p_sigs = {}
    # Initialize for all planets + nodes
    all_p = [
        "Sun",
        "Moon",
        "Mars",
        "Mercury",
        "Jupiter",
        "Venus",
        "Saturn",
        "Rahu",
        "Ketu",
        "Uranus",
        "Neptune",
        "Pluto",
    ]
    for p in all_p:
        p_sigs[p] = {"I": [], "II": [], "III": [], "IV": []}

    for h, levels in house_sigs.items():
        h_int = int(h)
        # Level A -> I
        for p in levels["A"]:
            if p not in p_sigs:
                p_sigs[p] = {"I": [], "II": [], "III": [], "IV": []}
            p_sigs[p]["I"].append(h_int)
        # Level B -> II
        for p in levels["B"]:
            if p not in p_sigs:
                p_sigs[p] = {"I": [], "II": [], "III": [], "IV": []}
            p_sigs[p]["II"].append(h_int)
        # Level C -> III
        for p in levels["C"]:
            if p not in p_sigs:
                p_sigs[p] = {"I": [], "II": [], "III": [], "IV": []}
            p_sigs[p]["III"].append(h_int)
        # Level D -> IV
        for p in levels["D"]:
            if p not in p_sigs:
                p_sigs[p] = {"I": [], "II": [], "III": [], "IV": []}
            p_sigs[p]["IV"].append(h_int)

    # Sort lists and clean empty
    final_sigs = {}
    for p in p_sigs:
        has_data = False
        for k in ["I", "II", "III", "IV"]:
            p_sigs[p][k] = sorted(list(set(p_sigs[p][k])))
            if p_sigs[p][k]:
                has_data = True
        if has_data:
            final_sigs[p] = p_sigs[p]

    return final_sigs
