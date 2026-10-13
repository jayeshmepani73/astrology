from astrology.constants import (
    HADDA_TERMS,
    PARASHARA_RELATIONSHIPS,
    SAHAMS,
    SIGN_LORDS,
)
from astrology.constants import (
    TAJIKA_DEEPTAMSHA as TA_ORBS,
)
from astrology.constants import (
    TAJIKA_SPEED_ORDER as SPEED,
)
from astrology.core import normalize

# ==============================================================================
# HELPERS
# ==============================================================================


def get_temporal_relationship(p1_name, p1_lon, p2_name, p2_lon):
    s1, s2 = int(p1_lon / 30), int(p2_lon / 30)
    dist = ((s2 - s1) % 12) + 1
    return "Friend" if dist in [2, 3, 4, 10, 11, 12] else "Enemy"


def get_natural_relationship(p1, p2):
    rel = PARASHARA_RELATIONSHIPS.get(p1, {})
    if p2 in rel.get("Friends", []):
        return "Friend"
    if p2 in rel.get("Neutrals", []):
        return "Neutral"
    if p2 in rel.get("Enemies", []):
        return "Enemy"
    return "Neutral"


def get_compound_relationship(p1_name, p1_lon, p2_name, p2_lon):
    if p1_name == p2_name:
        return "Own"
    nat, temp = (
        get_natural_relationship(p1_name, p2_name),
        get_temporal_relationship(p1_name, p1_lon, p2_name, p2_lon),
    )
    if nat == "Friend":
        return "Friend" if temp == "Friend" else "Neutral"
    if nat == "Neutral":
        return "Friend" if temp == "Friend" else "Enemy"
    return "Neutral" if temp == "Friend" else "Enemy"


def _score(base, rel):
    return base * {"Own": 1.0, "Friend": 0.75, "Neutral": 0.5, "Enemy": 0.25}.get(
        rel, 0
    )


# ==============================================================================
# PANCHAVARGIYA BALA
# ==============================================================================


def calculate_panchavargiya_bala(planets, asc_lon):
    tajika_planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    out = {}
    for p in tajika_planets:
        if p not in planets:
            continue
        lon = planets[p]
        deg = lon % 30
        sign = int(lon / 30)

        # Kshetra
        lrd = SIGN_LORDS[sign]
        kshetra = _score(
            30,
            (
                "Own"
                if lrd == p
                else get_compound_relationship(p, lon, lrd, planets.get(lrd, 0))
            ),
        )

        # Uchcha
        eb = {
            "Sun": 190,
            "Moon": 213,
            "Mars": 118,
            "Mercury": 345,
            "Jupiter": 275,
            "Venus": 177,
            "Saturn": 20,
        }
        dist = abs(lon - eb.get(p, 0))
        uchcha = (min(dist, 360 - dist) / 180) * 20

        # Hadda
        h_lrd = None
        for lim, lord in HADDA_TERMS.get(sign, []):
            if deg < lim:
                h_lrd = lord
                break
        hadda = (
            _score(
                15,
                (
                    "Own"
                    if h_lrd == p
                    else get_compound_relationship(p, lon, h_lrd, planets.get(h_lrd, 0))
                ),
            )
            if h_lrd
            else 0
        )

        # Drekkana (Tajika Cyclic)
        d_lrd = ["Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Sun", "Moon"][
            (sign * 3 + int(deg / 10)) % 7
        ]
        drekkana = _score(
            10,
            (
                "Own"
                if d_lrd == p
                else get_compound_relationship(p, lon, d_lrd, planets.get(d_lrd, 0))
            ),
        )

        # Navamsa
        nav_part = int(deg / 3.333333333)
        s_sign = (
            sign
            if sign in [0, 3, 6, 9]
            else ((sign + 8) % 12 if sign in [1, 4, 7, 10] else (sign + 4) % 12)
        )
        n_lrd = SIGN_LORDS[(s_sign + nav_part) % 12]
        navamsa = _score(
            5,
            (
                "Own"
                if n_lrd == p
                else get_compound_relationship(p, lon, n_lrd, planets.get(n_lrd, 0))
            ),
        )

        tot = kshetra + uchcha + hadda + drekkana + navamsa
        cls = (
            "Weak"
            if tot <= 5
            else ("Medium" if tot <= 10 else ("Full" if tot <= 15 else "Extraordinary"))
        )
        out[p] = {
            "Kshetra": kshetra,
            "Uchcha": uchcha,
            "Hadda": hadda,
            "Drekkana": drekkana,
            "Navamsa": navamsa,
            "Total": tot,
            "Class": cls,
        }
    return out


# ==============================================================================
# SAHAMS (20 CORE)
# ==============================================================================


def calculate_sahams(planets, asc_lon, is_day):
    """
    Calculates all Sahams defined in constants.SAHAMS.
    Returns a dictionary name -> degree.
    """
    s = {}

    # Pre-calculate common points
    ll = SIGN_LORDS[int(asc_lon / 30)]
    asc_lord_lon = planets.get(ll, 0)

    # Helper to resolve "A", "B", "C" from strings to values
    def parse_component(comp):
        if comp == "Ascendant":
            return asc_lon
        if comp == "Asc_Lord":
            return asc_lord_lon
        if comp == "Cusp8":
            return normalize(
                asc_lon + 210
            )  # Simple Equal House approximation for Sahams (usually fine)
        if comp == "Cusp2":
            return normalize(asc_lon + 30)
        if comp == "Cusp9":
            return normalize(asc_lon + 240)
        if comp == "Cusp11":
            return normalize(asc_lon + 300)
        if comp == "Cusp4":
            return normalize(asc_lon + 90)

        # If it's a planet name
        if comp in planets:
            return planets[comp]

        # If it's a Saham (Recursive dependency) - handle strictly ordered or dynamic
        # Punya is needed for Yasha/Mahatmya.
        # We might need 2 passes or specific order.
        if comp in s:
            return s[comp]

        return 0  # Fallback

    # Order of calculation matters for dependencies (e.g. Yasha needs Punya)
    # We will do Punya first, then others.
    # SAHAMS dict is unordered in Python < 3.7 (but we use 3.x).
    # Safe approach: Multi-pass or specific order.

    # Pass 1: Independent Sahams
    # Pass 2: Dependent Sahams (upto 2 levels is enough for classic list)

    # We know Punya is the main dependency.
    ordered_keys = ["Punya"] + [k for k in SAHAMS.keys() if k != "Punya"]

    for name in ordered_keys:
        rule = SAHAMS[name]["Day" if is_day else "Night"]
        a, b, c = rule

        va = parse_component(a)
        vb = parse_component(b)
        vc = parse_component(c)

        val = normalize(va - vb + vc)
        s[name] = val

    return s


def calculate_saham(name, planets, asc_lon, is_day):
    """Bridge for main.py."""
    if name not in SAHAMS:
        return None
    a, b, c = SAHAMS[name]["Day" if is_day else "Night"]
    pa, pb, pc = [asc_lon if x == "Ascendant" else planets.get(x, 0) for x in [a, b, c]]
    return normalize(pa - pb + pc)


# ==============================================================================
# YOGAS
# ==============================================================================


def calculate_tajika_yogas(planets):
    y = []
    p_names = [p for p in SPEED if p in planets]
    for i in range(len(p_names)):
        for j in range(i + 1, len(p_names)):
            f, sl = p_names[i], p_names[j]
            lf, lsl = planets[f], planets[sl]
            orb = (TA_ORBS[f] + TA_ORBS[sl]) / 2.0
            df, dsl = lf % 30, lsl % 30
            asp = (int(lsl / 30) - int(lf / 30)) % 12 + 1
            if asp in [1, 3, 4, 5, 7, 9, 10, 11]:
                if df < dsl and (dsl - df) <= orb:
                    y.append(
                        {
                            "type": "Ithashala",
                            "subtype": "Purna" if (dsl - df) < 1 else "Ithashala",
                            "planets": [f, sl],
                            "desc": f"{f} applying to {sl}",
                        }
                    )
                elif df > dsl and (df - dsl) <= orb:
                    y.append(
                        {
                            "type": "Easarpha",
                            "planets": [f, sl],
                            "desc": f"{f} separating from {sl}",
                        }
                    )
    return y


# ==============================================================================
# TRIPATAKI & MUNTHA
# ==============================================================================


def calculate_tripataki_vedha(by, cy, natal, annual_lagna):
    age = cy - by + 1
    prog = {"Moon": (natal.get("Moon", 0) + (age % 9 or 9) - 1) % 12}
    for p in ["Sun", "Mercury", "Jupiter", "Venus", "Saturn"]:
        prog[p] = (natal.get(p, 0) + (age % 4 or 4) - 1) % 12
    prog["Mars"] = (natal.get("Mars", 0) + (age % 6 or 6) - 1) % 12
    if "Rahu" in natal:
        prog["Rahu"] = (natal["Rahu"] - (age % 6 or 6) + 1 + 12) % 12
        prog["Ketu"] = (prog["Rahu"] + 6) % 12
    v_pts = [0, 3, 7, 8, 11]
    vl = [p for p, s in prog.items() if (s - annual_lagna + 12) % 12 in v_pts]
    vm = [
        p
        for p, s in prog.items()
        if p != "Moon" and (s - prog["Moon"] + 12) % 12 in v_pts
    ]
    return {"Points": prog, "Vedha_on_Lagna": vl, "Vedha_on_Moon": vm}


def calculate_muntha(birth_asc_sign_idx, age_completed):
    """
    Calculates the Muntha sign for a given year.
    Muntha is the progressed Lagna, moving 1 sign per year.
    """
    return (birth_asc_sign_idx + age_completed) % 12


def calculate_yogini_annual_dasha(moon_lon):
    """
    Annual Yogini Dasha (Tajika).
    Compresses the 36-year cycle into 360 days (1 Tajika Year).
    Formula: (Nakshatra + 3) / 8.
    """
    span = 13.3333333333
    nk_idx = int(moon_lon / span) + 1

    # Yogini Lord
    y_idx = (nk_idx + 3) % 8
    if y_idx == 0:
        y_idx = 8

    order = [
        "Mangala",
        "Pingala",
        "Dhanya",
        "Bhramari",
        "Bhadrika",
        "Ulka",
        "Siddha",
        "Sankata",
    ]
    years = [1, 2, 3, 4, 5, 6, 7, 8]  # In the 36-year cycle

    # Scale to 360 days
    total_days = 360.0
    scale = total_days / 36.0  # 10 days per 36-cycle year

    res = []
    # Start from the calculated lord
    start_lord_idx = y_idx - 1

    curr_day = 0.0
    for i in range(8):
        idx = (start_lord_idx + i) % 8
        dur_days = years[idx] * scale
        res.append(
            {
                "yogini": order[idx],
                "duration_days": dur_days,
                "start_day": curr_day,
                "end_day": curr_day + dur_days,
            }
        )
        curr_day += dur_days

    return res


def calculate_varshpravesh(birth_data, target_year):
    from datetime import UTC, timedelta

    from astrology.constants import SIDM_MAP
    from astronomy import jme_compat as jme
    from config import AYANAMSA

    natal_sun_lon = birth_data["planets"]["Sun"]
    birth_date = birth_data["date"]
    if birth_date.tzinfo is None:
        raise ValueError("Varsha Pravesh needs a timezone-aware birth instant")
    birth_utc = birth_date.astimezone(UTC)
    approx_return = birth_utc.replace(year=target_year)
    start_window = approx_return - timedelta(days=2)
    mode = SIDM_MAP.get(str(AYANAMSA).upper())
    if mode is None:
        raise ValueError(f"Unknown ayanamsa: {AYANAMSA}")

    def get_sun_lon(dt):
        jd = jme.jd_from_datetime(dt)
        with jme.sidereal_mode(mode):
            return jme.calc_ut(jd, jme.SUN, jme.FLG_JME | jme.FLG_SIDEREAL)[0][0]

    low, high = start_window, start_window + timedelta(days=5)
    for _ in range(60):
        mid = low + (high - low) / 2
        diff = (get_sun_lon(mid) - natal_sun_lon + 180) % 360 - 180
        if diff < 0:
            low = mid
        else:
            high = mid
    return {
        "datetime": low.astimezone(birth_date.tzinfo),
        "sun_longitude": natal_sun_lon,
        "age_completed": target_year - birth_date.year,
    }


def determine_year_lord(varsha_data, natal_asc_lord, muntha_sign):
    from astrology.constants import (
        DAY_TRI_RASHI_LORDS as DTRL,
    )
    from astrology.constants import (
        NIGHT_TRI_RASHI_LORDS as NTRL,
    )
    from astrology.constants import (
        SIGN_LORDS,
    )
    from astronomy.sun_times import get_sunrise_sunset

    v_asc_sign = int(varsha_data["ascendant"] / 30)
    v_dt = varsha_data["date"]
    v_dict = {
        "year": v_dt.year,
        "month": v_dt.month,
        "day": v_dt.day,
        "latitude": varsha_data["latitude"],
        "longitude": varsha_data["longitude"],
        "timezone": "UTC",
    }
    sr, ss = get_sunrise_sunset(v_dict)
    is_day = sr <= v_dt <= ss
    cands = {
        "Munthesh": SIGN_LORDS[muntha_sign % 12],
        "Janma_Lagnesh": natal_asc_lord,
        "Varsha_Lagnesh": SIGN_LORDS[v_asc_sign],
        "Pati": SIGN_LORDS[
            int(varsha_data["planets"]["Sun" if is_day else "Moon"] / 30)
        ],
        "TriRashi": (DTRL if is_day else NTRL).get(v_asc_sign),
    }
    valid = []
    pv = calculate_panchavargiya_bala(varsha_data["planets"], varsha_data["ascendant"])
    for role, p in cands.items():
        if p and p in varsha_data["planets"]:
            dist = (int(varsha_data["planets"][p] / 30) - v_asc_sign) % 12 + 1
            if dist in [1, 3, 4, 5, 7, 9, 10, 11]:
                valid.append(
                    {
                        "planet": p,
                        "strength": pv.get(p, {}).get("total", 0),
                        "role": role,
                    }
                )
    if not valid:
        return {
            "year_lord": cands["Munthesh"],
            "candidates": cands,
            "note": "Munthesh by default",
        }
    winner = sorted(valid, key=lambda x: x["strength"], reverse=True)[0]["planet"]
    return {"year_lord": winner, "candidates": cands, "valid": valid}


# ==============================================================================
# HARSHA BALA (4-FOLD STRENGTH)
# ==============================================================================


def calculate_harsha_bala(planets, asc_lon, is_day):
    """
    Calculates Harsha Bala for the 7 planets.
    Standard 4-point scoring (Max 4):
    1. Sthana (House): If in specific house relative to Varsh Lagna.
    2. Swavarga: If in Own Sign.
    3. Dina-Ratri: If in proper Day/Night half or according to planetary nature.
    4. Sex/Sign: If in Masculine/Feminine sign according to nature.
    """
    tajika_planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    out = {}
    asc_sign = int(asc_lon / 30)

    # 1. House Placement Rules
    # Sun(9), Moon(4), Mars(6), Merc(4), Jup(11), Ven(5), Sat(12)
    house_rules = {
        "Sun": 9,
        "Moon": 4,
        "Mars": 6,
        "Mercury": 4,
        "Jupiter": 11,
        "Venus": 5,
        "Saturn": 12,
    }

    for p in tajika_planets:
        if p not in planets:
            continue
        lon = planets[p]
        sign = int(lon / 30)
        house = (sign - asc_sign + 12) % 12 + 1

        score = 0
        breakdown = {}

        # Rule 1: Sthana (House)
        if house == house_rules.get(p):
            score += 1
            breakdown["Sthana_Bala"] = True

        # Rule 2: Swavarga (Own Sign)
        if SIGN_LORDS[sign] == p:
            score += 1
            breakdown["Swavarga_Bala"] = True

        # Rule 3: Dina-Ratri (Diurnal/Nocturnal)
        # Day: Sun, Mars, Jupiter. Night: Moon, Venus, Saturn. Merc depends on sequence.
        # But standard Harsha Bala uses:
        # Sun, Mars, Jupiter, Saturn are strong in DAY charts.
        # Moon, Mercury, Venus are strong in NIGHT charts.
        day_planets = ["Sun", "Mars", "Jupiter", "Saturn"]
        night_planets = ["Moon", "Mercury", "Venus"]

        if (is_day and p in day_planets) or (not is_day and p in night_planets):
            score += 1
            breakdown["Dina_Ratri_Bala"] = True

        # Rule 4: Sex affinity (Stri-Purusha)
        # Masculine signs (Aries, Gemini, etc. - Odd index 0, 2, 4...)
        # Feminine signs (Taurus, Cancer, etc. - Even index 1, 3, 5...)
        # Sun, Mars, Jupiter are Masculine -> Odd Signs
        # Moon, Venus are Feminine -> Even Signs
        # Saturn/Mercury are Neutral but often grouped.
        is_masculine_sign = sign % 2 == 0  # Aries=0, Gem=2...
        if p in ["Sun", "Mars", "Jupiter"] and is_masculine_sign:
            score += 1
            breakdown["Sex_Sign_Bala"] = True
        elif p in ["Moon", "Venus"] and not is_masculine_sign:
            score += 1
            breakdown["Sex_Sign_Bala"] = True
        elif p in ["Mercury", "Saturn"]:
            # Standard: Merc strong in masc, Sat strong in fem?
            # Actually Harsha Bala specifies: Sun, Mars, Jup, Sat in Masc. Moon, Merc, Ven in Fem.
            if p == "Saturn" and is_masculine_sign:
                score += 1
                breakdown["Sex_Sign_Bala"] = True
            elif p == "Mercury" and not is_masculine_sign:
                score += 1
                breakdown["Sex_Sign_Bala"] = True

        out[p] = {"score": score, "details": breakdown}

    return out
