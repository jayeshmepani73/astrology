from astrology.constants import FIXED_SIGNS, MOVABLE_SIGNS, ZODIAC_SIGNS

# ==============================================================================
# PROGRESSIONS
# ==============================================================================


def calculate_nadi_progression(name, natal_lon, age):
    movement = (
        age * (30.0 if name == "Jupiter" else 12.0)
        if name in ["Jupiter", "Saturn"]
        else 0.0
    )
    return (natal_lon + movement) % 360


# ==============================================================================
# NADIAMSA (D-150)
# ==============================================================================


def calculate_d150_nadiamsa(lon):
    ps = 0.2
    sid, deg = int(lon / 30), lon % 30
    if sid in MOVABLE_SIGNS:
        num = int(deg / ps) + 1
    elif sid in FIXED_SIGNS:
        num = 150 - min(149, int(deg / ps))
    else:
        num = (int((deg - 15.0) / ps) + 1) if deg >= 15.0 else (76 + int(deg / ps))
    num = max(1, min(150, num))
    return {"sign_index": sid, "d150_number": num, "note": "Nadi Amsa Number (1-150)"}


def calculate_nadiamsa_600_progression(birth_data, age_years):
    """
    Hyper-precise Nadi 600-Amsha Progression.
    A sign (30 deg) is divided into 600 parts of 0.05 degrees (3' arc) each.
    Rate: 30 degrees per year (Progressed planet moves 1 sign/yr).
    """
    planets = birth_data["planets"]
    res = {}

    rate = 30.0  # 30 deg per year

    for p, lon in planets.items():
        prog_lon = (lon + age_years * rate) % 360
        sign_idx = int(prog_lon / 30)
        deg_in_sign = prog_lon % 30

        div_idx = int(deg_in_sign / 0.05) + 1

        res[p] = {
            "longitude": round(float(prog_lon), 9),
            "sign": ZODIAC_SIGNS[sign_idx],
            "nadiamsa_600_index": div_idx,
            "degree_in_sign": round(float(deg_in_sign), 9),
        }

    return res


def calculate_bnn_transits(n_chart, t_chart):
    from astrology.nadi.transits import analyze_bnn_transits

    return analyze_bnn_transits(n_chart, t_chart)
