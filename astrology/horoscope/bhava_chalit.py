"""
Bhava Chalit (Sripati) + Bhava Bala

This module provides:
1) Sripati Bhava-Chalit cusps (sandhi boundaries) derived from JPL Moshier Ephemeris house cusps.
2) Planet-to-house mapping in Sripati system.
3) Bhava Bala (House Strength) as per the classic 3-part composition:
   - Bhavadhipati Bala (lord's Shadbala Pinda)
   - Bhava Digbala (directional strength of bhava depending on sign-type of Bhava Madhya)
   - Bhava Drishti Bala (net benefic/malefic aspect strength on Bhava Madhya)

References (traceable):
- B.V. Raman, "Bhava and Graha Balas" (Chapter IX: Bhava Bala / House Strength):
  * Art. 124–125: Bhava Bala is composed of Bhavadhipati Bala, Bhava Digbala, Bhava Drishti Bala.
  * Art. 126–131: Bhava Digbala procedure based on Nara/Jalachara/Chatushpada/Keeta sign types.
  * Art. 132: Bhava Drishti Bala procedure (Drishti Kendra -> Drishti value curve + Visesha Drishti;
              Jupiter & Mercury taken in full, others taken as 1/4).

All angles are in degrees in [0, 360).
Numeric outputs are returned without applying project-level precision rounding.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Any

from astrology.constants import SIGN_LORDS, ZODIAC_SIGNS

# -----------------------------------------------------------------------------
# Helpers
# -----------------------------------------------------------------------------
from astrology.core import (
    normalize,  # normalize(angle)->0..360
)
from astronomy import jme_compat as jme


def norm360(x: float) -> float:
    return float(x) % 360.0


def forward_arc(a: float, b: float) -> float:
    """Forward arc length from a to b along increasing longitude, in [0, 360)."""
    return (norm360(b) - norm360(a)) % 360.0


def midpoint_circular(a: float, b: float) -> float:
    """
    Circular midpoint between angles a and b on [0, 360),
    taken along the shorter arc.
    """
    a = norm360(a)
    b = norm360(b)
    d = (b - a) % 360.0
    if d <= 180.0:
        return norm360(a + d / 2.0)
    return norm360(a - (360.0 - d) / 2.0)


def angle_in_interval(x: float, start: float, end: float) -> bool:
    """
    Check whether x lies in the circular interval [start, end),
    when moving forward from start to end (wrap allowed).
    """
    x = norm360(x)
    start = norm360(start)
    end = norm360(end)
    if start == end:
        return True
    if start < end:
        return start <= x < end
    return x >= start or x < end


def sign_index(lon: float) -> int:
    """0..11 for Aries..Pisces."""
    return int(norm360(lon) // 30.0)


def deg_in_sign(lon: float) -> float:
    return norm360(lon) % 30.0


# -----------------------------------------------------------------------------
# 1) Sripati Bhava-Chalit cusps
# -----------------------------------------------------------------------------


def bhava_chalit_cusps(
    jd_ut: float, lat: float, lon: float, hsys: bytes = b"O"
) -> tuple[list[float], list[float]]:
    """
    Compute Sripati Bhava-Chalit boundaries from JPL Moshier Ephemeris house cusps.
    Sripati is Porphyry (Trisection of Ecliptic Quadrants).

    :param hsys: House system code. b'O' = Porphyry.
    :return: (sandhis, midpoints) - both lists of 12 floats (degrees 0-360)
    """
    cusps_trop = jme.houses(jd_ut, lat, lon, hsys)[0]  # list length 12
    ay = float(jme.get_ayanamsa_ut(jd_ut, jme.SIDM_TRUE_CITRA))

    midpoints = [normalize(float(cusps_trop[i]) - ay) for i in range(12)]
    sandhis: list[float] = []
    for i in range(12):
        prev_i = (i - 1) % 12
        sandhis.append(midpoint_circular(midpoints[prev_i], midpoints[i]))

    return [x for x in sandhis], [x for x in midpoints]


def get_house_planet_mapping(
    planets: dict[str, float], bhava_data: tuple[list[float], list[float]]
) -> dict[str, int]:
    """
    Map each planet longitude to Sripati house number (1..12).

    bhava_data: (sandhis, midpoints) from bhava_chalit_cusps()

    Returns:
      {planet: house_number}  (house_number = -1 if not found, but should not happen)
    """
    sandhis, _ = bhava_data
    out: dict[str, int] = {}
    for p, lon in planets.items():
        x = norm360(lon)
        assigned = -1
        for i in range(12):
            start = sandhis[i]
            end = sandhis[(i + 1) % 12]
            if angle_in_interval(x, start, end):
                assigned = i + 1
                break
        out[p] = assigned
    return out


# -----------------------------------------------------------------------------
# 2 Bhava "percentage strength" inside a house (for bhava-chalit export)
# -----------------------------------------------------------------------------


def calculate_bhava_bala(
    planet_lon: float, house_num: int, sandhis: list[float], midpoints: list[float]
) -> float:
    """
    A geometrical bhava-strength (%) for a *planet inside its assigned Sripati bhava*:
    - 100 at Bhava Madhya (cusp)
    - 0 at the nearer boundary sandhi of that bhava
    - Linear fall-off within each half-bhava.

    Returns:
      strength in [0, 100]
    """
    if not (1 <= house_num <= 12):
        raise ValueError("house_num must be 1..12")

    i = house_num - 1
    start = norm360(sandhis[i])
    end = norm360(sandhis[(i + 1) % 12])
    mid = norm360(midpoints[i])
    x = norm360(planet_lon)

    if not angle_in_interval(x, start, end):
        raise ValueError("planet_lon is not inside the provided house interval")

    start_to_mid = forward_arc(start, mid)
    mid_to_end = forward_arc(mid, end)
    start_to_x = forward_arc(start, x)

    if start_to_mid == 0.0 and mid_to_end == 0.0:
        return 100.0

    if start_to_x <= start_to_mid:
        maxd = start_to_mid if start_to_mid != 0.0 else 1e-12
        dist = forward_arc(x, mid)
        strength = 100.0 * (1.0 - (dist / maxd))
    else:
        maxd = mid_to_end if mid_to_end != 0.0 else 1e-12
        dist = forward_arc(mid, x)
        strength = 100.0 * (1.0 - (dist / maxd))

    return float(max(0.0, min(100.0, strength)))


# -----------------------------------------------------------------------------
# 3 Bhava Bala (Parashari) : Bhavadhipati + Dig + Drishti
# -----------------------------------------------------------------------------


def _bhava_sign_type(bhava_madhya_lon: float) -> str:
    """
    Sign-type classification for Bhava Digbala (B.V. Raman Art. 127-130).

    Nara: Gemini, Virgo, Libra, Aquarius, + first half of Sagittarius
    Jalachara: Cancer, Pisces, + last half of Capricorn
    Chatushpada: Aries, Taurus, Leo, + last half of Sagittarius, + first half of Capricorn
    Keeta: Scorpio
    """
    s = sign_index(bhava_madhya_lon)
    d = deg_in_sign(bhava_madhya_lon)

    if s == 7:  # Scorpio
        return "Keeta"
    if s == 8:  # Sagittarius
        return "Nara" if d < 15.0 else "Chatushpada"
    if s == 9:  # Capricorn
        return "Chatushpada" if d < 15.0 else "Jalachara"

    if s in {2, 5, 6, 10}:  # Gemini, Virgo, Libra, Aquarius
        return "Nara"
    if s in {3, 11}:  # Cancer, Pisces
        return "Jalachara"
    if s in {0, 1, 4}:  # Aries, Taurus, Leo
        return "Chatushpada"

    return "Nara"


def calculate_bhava_dig_bala(midpoints: list[float]) -> dict[int, float]:
    """
    Bhava Digbala as per B.V. Raman Art. 131.

    Procedure:
    - Choose reference bhava number depending on sign type of Bhava Madhya:
        * Keeta (Scorpio): reference = 1
        * Chatushpada:     reference = 4
        * Nara:            reference = 7
        * Jalachara:       reference = 10
    - diff = (reference - bhava_number) mod 12
    - if diff > 6: diff = 12 - diff
    - Digbala = diff * 10  (0..60)
    """
    out: dict[int, float] = {}
    for i in range(12):
        bhava_num = i + 1
        t = _bhava_sign_type(midpoints[i])

        if t == "Keeta":
            ref = 1
        elif t == "Chatushpada":
            ref = 4
        elif t == "Nara":
            ref = 7
        else:
            ref = 10

        diff = (ref - bhava_num) % 12
        if diff > 6:
            diff = 12 - diff
        out[bhava_num] = diff * 10.0
    return out


def _is_mercury_benefic(planets: dict[str, float]) -> bool:
    """
    Deterministic Mercury rule (no orbs):
      - Association is taken as same-rasi (same sign) placement.
      - If Mercury shares sign with any benefic and no malefic -> benefic.
      - If Mercury shares sign with any malefic and no benefic -> malefic.
      - Else -> treat as benefic for Drishti sign convention.
    """
    if "Mercury" not in planets:
        return True
    ms = sign_index(planets["Mercury"])
    benefic = {"Moon", "Venus", "Jupiter"}
    malefic = {"Sun", "Mars", "Saturn"}
    has_b = any(p in planets and sign_index(planets[p]) == ms for p in benefic)
    has_m = any(p in planets and sign_index(planets[p]) == ms for p in malefic)
    if has_b and not has_m:
        return True
    if has_m and not has_b:
        return False
    return True


def drishti_kendra(aspected_lon: float, aspecting_lon: float) -> Fraction:
    """
    Directional Drishti Kendra (GBB Art.114): longitude of the aspected body
    minus longitude of the aspecting planet, taken 0..360. Exact arithmetic.
    """
    return (Fraction(aspected_lon) - Fraction(aspecting_lon)) % 360


def drishti_value(dk: Fraction) -> Fraction:
    """
    Drishti value in Virupas for a directional Drishti Kendra (GBB Art.114,
    BPHS ch.26): 30-60 (DK-30)/2; 60-90 DK-60+15; 90-120 (120-DK)/2+30;
    120-150 150-DK; 150-180 (DK-150)*2; 180-300 (300-DK)/2; otherwise 0.
    """
    if 30 <= dk < 60:
        return (dk - 30) / 2
    if 60 <= dk < 90:
        return dk - 60 + 15
    if 90 <= dk < 120:
        return (120 - dk) / 2 + 30
    if 120 <= dk < 150:
        return 150 - dk
    if 150 <= dk < 180:
        return (dk - 150) * 2
    if 180 <= dk < 300:
        return (300 - dk) / 2
    return Fraction(0)


VISESHA_DRISHTI = {
    "Mars": (Fraction(15), ((90, 120), (210, 240))),
    "Jupiter": (Fraction(30), ((120, 150), (240, 270))),
    "Saturn": (Fraction(45), ((60, 90), (270, 300))),
}


def visesha_drishti_bonus(planet: str, dk: Fraction) -> Fraction:
    """
    Flat special-aspect additions (GBB Art.115): Mars +15 for DK in 90-120
    and 210-240, Jupiter +30 for 120-150 and 240-270, Saturn +45 for 60-90
    and 270-300.
    """
    spec = VISESHA_DRISHTI.get(planet)
    if spec is None:
        return Fraction(0)
    bonus, ranges = spec
    for lo, hi in ranges:
        if lo <= dk < hi:
            return bonus
    return Fraction(0)


def total_drishti(planet: str, aspected_lon: float, aspecting_lon: float) -> Fraction:
    """Drishti value plus special-aspect addition, exact."""
    dk = drishti_kendra(aspected_lon, aspecting_lon)
    return drishti_value(dk) + visesha_drishti_bonus(planet, dk)


def calculate_bhava_drishti_bala(
    midpoints: list[float], planets: dict[str, float]
) -> dict[int, float]:
    """
    Bhava Drishti Bala per B.V. Raman Art. 132.

    For each Bhava Madhya:
      - For each planet:
          drishti_kendra = (bhava_madhya - planet_lon) mod 360
          value = drishti_value(drishti_kendra) + visesha bonus (Art.114/115)
      - Weighting:
          Jupiter & Mercury full, others quarter.
      - Sign:
          add for benefic aspectors, subtract for malefic aspectors.
    """
    mercury_benefic = _is_mercury_benefic(planets)
    benefic_planets = {"Jupiter", "Venus", "Moon"}
    malefic_planets = {"Sun", "Mars", "Saturn"}
    if "Rahu" in planets:
        malefic_planets.add("Rahu")
    if "Ketu" in planets:
        malefic_planets.add("Ketu")

    out: dict[int, float] = {}
    for i in range(12):
        bhava_num = i + 1
        total = Fraction(0)
        for p, plon in planets.items():
            v = total_drishti(p, midpoints[i], plon)

            if p not in {"Jupiter", "Mercury"}:
                v = v / 4

            is_benefic = (p in benefic_planets) or (p == "Mercury" and mercury_benefic)
            is_malefic = (p in malefic_planets) or (
                p == "Mercury" and not mercury_benefic
            )

            if is_benefic and not is_malefic:
                total += v
            elif is_malefic and not is_benefic:
                total -= v
            else:
                total += v
        out[bhava_num] = float(total)
    return out


def calculate_bhavadhipati_bala(
    midpoints: list[float], shadbala_total: dict[str, float]
) -> dict[int, float]:
    """
    Bhavadhipati Bala (Raman Art. 125):
      Shadbala Pinda of the lord of the sign containing Bhava Madhya.
    """
    out: dict[int, float] = {}
    for i in range(12):
        bhava_num = i + 1
        s = sign_index(midpoints[i])
        lord = SIGN_LORDS[s]
        out[bhava_num] = float(shadbala_total.get(lord, 0.0))
    return out


def calculate_bhava_bala_breakdown(
    midpoints: list[float],
    planets: dict[str, float],
    asc: float,
    shadbala_total: dict[str, float],
) -> dict[str, Any]:
    """
    Full Bhava Bala:
      total = Bhavadhipati Bala + Bhava Digbala + Bhava Drishti Bala
    """
    bhavadhipati = calculate_bhavadhipati_bala(midpoints, shadbala_total)
    dig = calculate_bhava_dig_bala(midpoints)
    drishti = calculate_bhava_drishti_bala(midpoints, planets)

    houses: dict[int, dict[str, Any]] = {}
    for i in range(12):
        bhava_num = i + 1
        s = sign_index(midpoints[i])
        lord = SIGN_LORDS[s]
        total = bhavadhipati[bhava_num] + dig[bhava_num] + drishti[bhava_num]
        houses[bhava_num] = {
            "bhava": bhava_num,
            "bhava_madhya_deg": midpoints[i],
            "bhava_madhya_sign": ZODIAC_SIGNS[s],
            "bhava_lord": lord,
            "bhavadhipati_bala": bhavadhipati[bhava_num],
            "bhava_dig_bala": dig[bhava_num],
            "bhava_drishti_bala": drishti[bhava_num],
            "bhava_bala_total": total,
            "bhava_bala_rupas": total / 60.0,
        }

    return {
        "houses": houses,
        "components": {
            "bhavadhipati_bala": bhavadhipati,
            "bhava_dig_bala": dig,
            "bhava_drishti_bala": drishti,
        },
    }


def calculate_bhava_midpoints(asc: float) -> list[float]:
    """
    Whole-sign bhava midpoints (15° of each whole-sign house from Lagna sign).
    """
    asc_sign = sign_index(asc)
    mids = []
    for h in range(12):
        sign = (asc_sign + h) % 12
        mids.append(sign * 30.0 + 15.0)
    return mids
