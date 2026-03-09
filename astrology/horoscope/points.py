from astronomy.ephemeris import normalize, to_dms, SIDM_MAP
from astrology.constants import (
    PLANETARY_RAYS,
    SIGN_LORDS,
    MOVABLE_SIGNS,
    FIXED_SIGNS,
    DUAL_SIGNS,
    MANDI_GHATI_DAY,
    MANDI_GHATI_NIGHT,
)
from astronomy.sun_times import (
    get_sunrise_sunset,
    get_birth_datetime,
    get_interval_and_start,
)
from config import AYANAMSA
import datetime
import math
import swisseph as swe

# ==============================================================================
# HELPERS
# ==============================================================================


def _ensure_sidereal():
    sid_mode = SIDM_MAP.get(AYANAMSA.upper(), swe.SIDM_LAHIRI)
    swe.set_sid_mode(sid_mode)


def _dt_to_jd_ut(dt):
    if dt.tzinfo is not None:
        dt_utc = dt.astimezone(datetime.timezone.utc)
    else:
        dt_utc = dt
    return swe.julday(
        dt_utc.year,
        dt_utc.month,
        dt_utc.day,
        dt_utc.hour + dt_utc.minute / 60.0 + dt_utc.second / 3600.0,
    )


def _last_sunrise_before(birth):
    birth_dt = get_birth_datetime(birth)
    sr_today, _ = get_sunrise_sunset(birth)
    if birth_dt >= sr_today:
        return sr_today
    prev = birth_dt.date() - datetime.timedelta(days=1)
    prev_birth = birth.copy()
    prev_birth.update({"year": prev.year, "month": prev.month, "day": prev.day})
    sr_prev, _ = get_sunrise_sunset(prev_birth)
    return sr_prev


# ==============================================================================
# SPECIAL LAGNAS & POINTS
# ==============================================================================


def get_ishta_ghati(birth):
    sunrise, _ = get_sunrise_sunset(birth)
    birth_dt = get_birth_datetime(birth)
    if birth_dt < sunrise:
        relevant_sunrise = _last_sunrise_before(birth)
    else:
        relevant_sunrise = sunrise
    delta_seconds = (birth_dt - relevant_sunrise).total_seconds()
    return delta_seconds / 1440.0


def hora_lagna(birth, sun_lon):
    ishta = get_ishta_ghati(birth)
    return normalize(sun_lon + (ishta * 12.0))


def ghati_lagna(birth, sun_lon):
    ishta = get_ishta_ghati(birth)
    return normalize(sun_lon + (ishta * 30.0))


def vighati_lagna(birth, sun_lon):
    ishta = get_ishta_ghati(birth)
    return normalize(sun_lon + (ishta * 1800.0))


def bhava_lagna(birth, sun_lon):
    ishta = get_ishta_ghati(birth)
    # 1 Sign per 5 Ghatis -> Ishta/5 * 30 = Ishta * 6
    return normalize(sun_lon + (ishta * 6.0))


def sree_lagna(birth, moon_lon, asc_lon=0.0):
    # Rule: Ascendant + ((Moon passed in Nakshatra / Total Nakshatra) * 360)
    # Nakshatra span = 13 deg 20 min = 13.3333 deg
    nak_span = 13.3333333333
    moon_in_nak = moon_lon % nak_span
    progress_ratio = moon_in_nak / nak_span

    # Add to Ascendant
    sl = asc_lon + (progress_ratio * 360.0)
    return normalize(sl)


def indu_lagna(asc_lon, moon_lon):
    asc_sign = int(asc_lon / 30)
    mon_sign = int(moon_lon / 30)
    ninth_asc = (asc_sign + 8) % 12
    lord_asc = SIGN_LORDS[ninth_asc]
    ninth_mon = (mon_sign + 8) % 12
    lord_mon = SIGN_LORDS[ninth_mon]
    total_rays = PLANETARY_RAYS[lord_asc] + PLANETARY_RAYS[lord_mon]
    remainder = total_rays % 12
    if remainder == 0:
        remainder = 12
    indu_sign_idx = (mon_sign + remainder - 1) % 12
    moon_relative_deg = moon_lon % 30
    return normalize((indu_sign_idx * 30) + moon_relative_deg)


def varnada_lagna(asc_lon, hora_lagna_lon):
    """
    Calculates Varnada Lagna (BPHS Ch 6).
    Returns the longitude (start of the sign).
    """
    from astrology.constants import ODD_SIGNS

    asc_sign = int(asc_lon / 30)
    hl_sign = int(hora_lagna_lon / 30)

    def get_count(sign_idx):
        if sign_idx in ODD_SIGNS:
            return sign_idx + 1  # Aries(0) -> 1
        else:
            return 12 - sign_idx  # Pisces(11) -> 1

    l_count = get_count(asc_sign)
    h_count = get_count(hl_sign)

    same_parity = (asc_sign in ODD_SIGNS) == (hl_sign in ODD_SIGNS)

    if same_parity:
        val = l_count + h_count
    else:
        val = abs(l_count - h_count)

    # Handle wrap / zero
    if val == 0:
        val = 12
    while val > 12:
        val -= 12

    # Result Parity
    if val % 2 != 0:  # Odd
        # Forward from Aries
        res_sign = val - 1
    else:  # Even
        # Reverse from Pisces
        res_sign = 12 - val

    return float(res_sign * 30.0)


# ==============================================================================
# PRANAPADA
# ==============================================================================


def compute_pranapada(birth, sun_reference="natal"):
    _ensure_sidereal()
    birth_dt = get_birth_datetime(birth)
    sunrise_ref = _last_sunrise_before(birth)
    elapsed_seconds = (birth_dt - sunrise_ref).total_seconds()
    x_deg = (elapsed_seconds / 24.0 / 15.0) * 30.0

    if sun_reference == "natal":
        from astronomy.ephemeris import get_planets

        planets = get_planets(birth)
        sun_lon = planets["Sun"]
    else:
        # Sunrise sun
        jd_sr = _dt_to_jd_ut(sunrise_ref)
        sun_lon = swe.calc_ut(jd_sr, swe.SUN, swe.FLG_SWIEPH | swe.FLG_SIDEREAL)[0][0]

    sun_sign = int(math.floor(sun_lon / 30.0))
    rem3 = sun_sign % 3
    add_adj = [0.0, 240.0, 120.0][rem3]  # 0=Movable, 1=Fixed(+240), 2=Dual(+120)

    pranapada_deg = normalize(sun_lon + x_deg + add_adj)
    return {
        "pranapada_deg": pranapada_deg,
        "pranapada_sign_index": int(pranapada_deg / 30),
        "pranapada_deg_in_sign": pranapada_deg % 30,
    }


# ==============================================================================
# UPAGRAHAS (11)
# ==============================================================================


def compute_all_upagrahas(sun_lon, birth):
    # Dhumadi
    dhuma = normalize(sun_lon + 133.3333333333)
    vyatipata = normalize(360.0 - dhuma)
    parivesha = normalize(vyatipata + 180.0)
    indrachapa = normalize(360.0 - parivesha)
    upaketu = normalize(indrachapa + 16.6666666667)

    # Gulikadi
    idx, start, is_day = get_interval_and_start(birth)
    weekday = (get_birth_datetime(birth).weekday() + 1) % 7  # Sun=0

    def _asc_at(dt):
        _ensure_sidereal()
        jd = _dt_to_jd_ut(dt)
        ayan = swe.get_ayanamsa_ut(jd)
        _, ascmc = swe.houses(jd, birth["latitude"], birth["longitude"])
        return normalize(ascmc[0] - ayan)

    def _get_time(p_idx, pos="middle"):
        # Night cycle starts from 5th lord
        s = weekday if is_day else (weekday + 4) % 7
        part = 1
        curr = s
        while curr != p_idx:
            curr = (curr + 1) % 7
            part += 1

        base = idx / 8.0
        offset = base * (part - (1.0 if pos == "beginning" else 0.5))
        return start + datetime.timedelta(seconds=offset)

    kaala = _asc_at(_get_time(0))
    gulika = _asc_at(_get_time(6, "beginning"))
    mrityu = _asc_at(_get_time(2))
    artha = _asc_at(_get_time(3))
    yama = _asc_at(_get_time(4))

    m_ghati = MANDI_GHATI_DAY[weekday] if is_day else MANDI_GHATI_NIGHT[weekday]
    mandi = _asc_at(start + datetime.timedelta(seconds=idx * (m_ghati / 30)))

    return {
        "Dhuma": dhuma,
        "Vyatipata": vyatipata,
        "Parivesha": parivesha,
        "Indrachapa": indrachapa,
        "Upaketu": upaketu,
        "Kaala": kaala,
        "Gulika": gulika,
        "Mrityu": mrityu,
        "Artha Prahara": artha,
        "Yama Ghantaka": yama,
        "Mandi": mandi,
    }


# ==============================================================================
# BHRIGU BINDU & SPHUTAS
# ==============================================================================


def calculate_bhrigu_bindu(moon_lon, rahu_lon):
    # classical BNN rule: R + ((M - R) mod 360) / 2
    # represents the midpoint of the forward arc travelled by the Moon from Rahu
    forward_arc = (moon_lon - rahu_lon) % 360.0
    return normalize(rahu_lon + (forward_arc / 2.0))


def calculate_sphutas(planets, asc_lon, gulika_lon):
    sun, moon, mars, jup, ven, rahu = [
        planets.get(k, 0.0) for k in ["Sun", "Moon", "Mars", "Jupiter", "Venus", "Rahu"]
    ]
    tri = normalize(asc_lon + moon + gulika_lon)
    chatus = normalize(tri + sun)
    return {
        "Beeja Sphuta": normalize(sun + ven + jup),
        "Kshetra Sphuta": normalize(moon + mars + jup),
        "Tithi Sphuta": normalize(moon - sun),
        "Yoga Sphuta": normalize(sun + moon),
        "TriSphuta": tri,
        "ChatusSphuta": chatus,
        "PanchaSphuta": normalize(chatus + rahu),
    }


# ==============================================================================
# WRAPPERS & UTILS
# ==============================================================================


def get_sudarshana_chakra(asc_lon, planet_positions):
    from astrology.core import get_sign
    from astrology.utils import get_house_num_from_lagna

    def _chart(ref):
        rs = get_sign(ref)
        h = {i: [] for i in range(1, 13)}
        for p, lon in planet_positions.items():
            h[get_house_num_from_lagna(get_sign(lon), rs)].append(p)
        return h

    return {
        "Lagna_Chart": _chart(asc_lon),
        "Moon_Chart": _chart(planet_positions.get("Moon", 0.0)),
        "Sun_Chart": _chart(planet_positions.get("Sun", 0.0)),
    }


def get_all_special_lagnas_raw(birth, sun_lon, moon_lon, asc_lon, pp_lon):
    hl = hora_lagna(birth, sun_lon)
    return {
        "Hora Lagna": hl,
        "Ghati Lagna": ghati_lagna(birth, sun_lon),
        "Vighati Lagna": vighati_lagna(birth, sun_lon),
        "Bhava Lagna": bhava_lagna(birth, sun_lon),
        "Pranapada Lagna": pp_lon,
        "Indu Lagna": indu_lagna(asc_lon, moon_lon),
        "Sree Lagna": sree_lagna(birth, moon_lon, asc_lon),
        "Varnada Lagna": varnada_lagna(asc_lon, hl),
    }


def get_all_special_lagnas(birth, sun_lon, moon_lon, asc_lon, pp_lon):
    raw = get_all_special_lagnas_raw(birth, sun_lon, moon_lon, asc_lon, pp_lon)
    return {k: to_dms(v) for k, v in raw.items()}


def get_bhrigu_bindu_info(bindu_lon, asc_lon):
    from astrology.core import get_sign
    from astrology.utils import get_house_num_from_lagna

    s = get_sign(bindu_lon)
    return {
        "longitude": bindu_lon,
        "sign": s,
        "house": get_house_num_from_lagna(s, get_sign(asc_lon)),
    }


def get_formatted_sphutas(planets, asc_lon, gulika_lon):
    raw = calculate_sphutas(planets, asc_lon, gulika_lon)
    return {k: to_dms(v) for k, v in raw.items()}


def check_mrityu_bhaga(p_name, lon, sign_idx=None):
    """
    Checks if body is in Mrityu Bhaga (Fatal Degree).
    """
    from astrology.constants import MRITYU_BHAGA_TABLE

    if sign_idx is None:
        sign_idx = int(lon / 30)
    deg_in = lon % 30

    sign_data = MRITYU_BHAGA_TABLE.get(sign_idx, {})
    target_deg = sign_data.get(p_name)

    if target_deg is not None:
        # Check within 1 degree
        diff = abs(deg_in - target_deg)
        if diff < 1.0:
            return {"is_active": True, "target": target_deg, "diff": diff}

    return {"is_active": False}


def check_pushkara_status(lon):
    """
    Checks Pushkara Navamsa and Pushkara Bhaga.
    """
    from astrology.constants import PUSHKARA_BHAGA_SIGNS, PUSHKARA_NAVAMSA_PARTS

    sign_idx = int(lon / 30)
    deg_in = lon % 30

    # 1. Bhaga
    is_bhaga = False
    target_bhaga = PUSHKARA_BHAGA_SIGNS.get(sign_idx)
    if target_bhaga is not None:
        if abs(deg_in - target_bhaga) < 1.0:
            is_bhaga = True

    # 2. Navamsa
    is_navamsa = False
    # Identify Element
    elements = ["Fire", "Earth", "Air", "Water"]
    elem = elements[sign_idx % 4]

    nav_part = int(deg_in / (30 / 9.0)) + 1  # 1-9
    if nav_part in PUSHKARA_NAVAMSA_PARTS[elem]:
        is_navamsa = True

    return {"Pushkara_Bhaga": is_bhaga, "Pushkara_Navamsa": is_navamsa}


# ==============================================================================
# COMPLEX CHAKRAS & YANTRAS (Occult / Muhurta / Electional)
# ==============================================================================


def get_28_nakshatra(longitude: float) -> dict:
    """
    Returns the 28-Nakshatra system details for a given longitude.
    Standard 27 Nakshatras span 13deg 20min each.
    In the 28 system, Abhijit is inserted between Uttarashada and Shravana.
    Approximation: Abhijit spans from 276.66 deg (Capricorn 6°40') to 280.90 deg (Capricorn 10°54').
    """
    from astrology.constants import NAKSHATRAS_28

    lon = normalize(longitude)

    # Abhijit special span: 276°40'00" to 280°53'20"
    abhijit_start = 276.666666667
    abhijit_end = 280.888888889

    if abhijit_start <= lon <= abhijit_end:
        idx = 21  # Abhijit is index 21 in NAKSHATRAS_28
        nk = "Abhijit"
    else:
        # Standard 27 calculation, but shift index if past Abhijit
        standard_idx = int(round(lon, 9) / 13.333333333)
        if standard_idx >= 21:  # Passed Uttarashadha (index 20)
            idx = standard_idx + 1
        else:
            idx = standard_idx
        nk = NAKSHATRAS_28[idx]

    return {"index": idx, "name": nk, "longitude": lon}


def calculate_sarvatobhadra_chakra(planets: dict) -> dict:
    """
    Calculates the Sarvatobhadra Chakra (SBC) placements.
    Returns which planets are in which of the 28 Nakshatras.
    Includes basic Vedha mapping vectors (Across, Fore, Hind) based on Nakshatras.
    """
    sbc_data = {
        "nakshatra_placements": {},
        "vowels": {"NE": "A", "SE": "I", "SW": "U", "NW": "E"},
        "vedhas": {},
    }

    # Place planets in 28 Nakshatra system
    for p_name, lon in planets.items():
        nk_info = get_28_nakshatra(lon)
        nk_name = nk_info["name"]

        if nk_name not in sbc_data["nakshatra_placements"]:
            sbc_data["nakshatra_placements"][nk_name] = []
        sbc_data["nakshatra_placements"][nk_name].append(p_name)

        # Simplified Vedha vectors (Across = opposite Nakshatra in 28 grid)
        # 14 steps away in a 28 Nak grid is direct opposition (Across Vedha)
        opposite_idx = (nk_info["index"] + 14) % 28
        from astrology.constants import NAKSHATRAS_28

        opp_name = NAKSHATRAS_28[opposite_idx]

        sbc_data["vedhas"][p_name] = {
            "source_nakshatra": nk_name,
            "across_vedha_target": opp_name,
            "fore_vedha_target": NAKSHATRAS_28[(nk_info["index"] + 7) % 28],
            "hind_vedha_target": NAKSHATRAS_28[(nk_info["index"] - 7) % 28],
        }

    return sbc_data


def calculate_kota_chakra(natal_moon_lon: float, transiting_planets: dict) -> dict:
    """
    Calculates Kota Chakra (Durga Chakra) using the 28 Nakshatras.
    Divides the fort into Stambha, Madhya, Prakaara, and Bahya based on Janma Nakshatra.
    Maps transiting planets to these zones and classifies as Ingress/Egress.
    """
    from astrology.constants import NAKSHATRAS_28

    janma_nk_info = get_28_nakshatra(natal_moon_lon)
    janma_idx = janma_nk_info["index"]

    # Kota Chakra fort regions from Janma Nakshatra (1-based relative mapping)
    # Stambha: 4, 11, 18, 25
    # Madhya: 3, 5, 10, 12, 17, 19, 24, 26
    # Prakaara: 2, 6, 9, 13, 16, 20, 23, 27
    # Bahya: 1, 7, 8, 14, 15, 21, 22, 28

    # 0-based relative indices for Python
    stambha_rel = [3, 10, 17, 24]
    madhya_rel = [2, 4, 9, 11, 16, 18, 23, 25]
    prakaara_rel = [1, 5, 8, 12, 15, 19, 22, 26]
    bahya_rel = [0, 6, 7, 13, 14, 20, 21, 27]

    # Transform relative to absolute NAKSHATRAS_28 names
    def get_names(rel_list):
        return [NAKSHATRAS_28[(janma_idx + r) % 28] for r in rel_list]

    regions = {
        "Stambha (Innermost)": get_names(stambha_rel),
        "Madhya (Inner-Middle)": get_names(madhya_rel),
        "Prakaara (Boundary)": get_names(prakaara_rel),
        "Bahya (Exterior)": get_names(bahya_rel),
    }

    # Paths: Ingress (entering) vs Egress (exiting)
    # Even groups in traditional counting form ingress, odds form egress.
    ingress_rel = [0, 1, 2, 3, 7, 8, 9, 10, 14, 15, 16, 17, 21, 22, 23, 24]
    egress_rel = [4, 5, 6, 11, 12, 13, 18, 19, 20, 25, 26, 27]
    ingress_names = get_names(ingress_rel)
    egress_names = get_names(egress_rel)

    kota_status = {
        "janma_nakshatra": janma_nk_info["name"],
        "transits": {},
        "fort_analysis": {},
    }

    for p_name, lon in transiting_planets.items():
        t_nk_info = get_28_nakshatra(lon)
        t_nk_name = t_nk_info["name"]

        region_found = "Unknown"
        for r_name, nks in regions.items():
            if t_nk_name in nks:
                region_found = r_name
                break

        path = "Ingress" if t_nk_name in ingress_names else "Egress"

        # Retrograde planets reverse their path logic (Rahu/Ketu always retro)
        if p_name in ["Rahu", "Ketu"]:
            path = "Egress" if path == "Ingress" else "Ingress"

        kota_status["transits"][p_name] = {
            "nakshatra": t_nk_name,
            "region": region_found,
            "path": path,
            "danger_level": (
                "High"
                if region_found == "Stambha (Innermost)"
                and p_name in ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
                else "Low"
            ),
        }

    return kota_status


def generate_navagraha_yantra(planet_name: str) -> dict:
    """
    Generates Bhadra Ganita (Magic Square) Anka Yantra for a specific planet.
    In these 3x3 grids, all rows, columns, and diagonals sum to the same planetary number.
    Base Sums: Sun=15, Moon=18, Mars=21, Mer=24, Jup=27, Ven=30, Sat=33, Rahu=36, Ketu=39.
    Returns a 2D array of the 3x3 grid.
    """
    planet_sums = {
        "Sun": 15,
        "Moon": 18,
        "Mars": 21,
        "Mercury": 24,
        "Jupiter": 27,
        "Venus": 30,
        "Saturn": 33,
        "Rahu": 36,
        "Ketu": 39,
    }

    target_sum = planet_sums.get(planet_name, 15)

    # Generic algorithm for a 3x3 magic square with a specific sum S (divisible by 3)
    # The center is always S / 3.
    center = target_sum // 3

    # Base pattern shifts relative to the center
    # [c-1, c+4, c-3]
    # [c-2, c,   c+2]
    # [c+3, c-4, c+1] -> Traditional Indian Lo-Shu variant mapping

    grid = [
        [center - 1, center + 4, center - 3],
        [center - 2, center, center + 2],
        [center + 3, center - 4, center + 1],
    ]

    return {
        "planet": planet_name,
        "magic_sum": target_sum,
        "grid": grid,
        "is_valid_bhadra_ganita": sum(grid[0])
        == sum(grid[1])
        == sum(grid[2])
        == target_sum,
    }
