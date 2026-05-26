# -*- coding: utf-8 -*-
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

from typing import Dict, List, Tuple, Any
import math
from astronomy import jme_compat as jme

from astrology.constants import SIGN_LORDS, ZODIAC_SIGNS
from astrology.core import normalize  # normalize(angle)->0..360


# -----------------------------------------------------------------------------
# Helpers
# -----------------------------------------------------------------------------

from astrology.core import r9  # Use centralized r9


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

def bhava_chalit_cusps(jd_ut: float, lat: float, lon: float, hsys: bytes = b'O') -> Tuple[List[float], List[float]]:
    """
    Compute Sripati Bhava-Chalit boundaries from JPL Moshier Ephemeris house cusps.
    Sripati is Porphyry (Trisection of Ecliptic Quadrants).
    
    :param hsys: House system code. b'O' = Porphyry.
    :return: (sandhis, midpoints) - both lists of 12 floats (degrees 0-360)
    """
    cusps_trop = jme.houses(jd_ut, lat, lon, hsys)[0]  # list length 12
    ay = float(jme.get_ayanamsa_ut(jd_ut))

    midpoints = [normalize(float(cusps_trop[i]) - ay) for i in range(12)]
    sandhis: List[float] = []
    for i in range(12):
        prev_i = (i - 1) % 12
        sandhis.append(midpoint_circular(midpoints[prev_i], midpoints[i]))

    return [r9(x) for x in sandhis], [r9(x) for x in midpoints]


def get_house_planet_mapping(planets: Dict[str, float], bhava_data: Tuple[List[float], List[float]]) -> Dict[str, int]:
    """
    Map each planet longitude to Sripati house number (1..12).

    bhava_data: (sandhis, midpoints) from bhava_chalit_cusps()

    Returns:
      {planet: house_number}  (house_number = -1 if not found, but should not happen)
    """
    sandhis, _ = bhava_data
    out: Dict[str, int] = {}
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
# 2) Bhava "percentage strength" inside a house (for bhava-chalit export)
# -----------------------------------------------------------------------------

def calculate_bhava_bala(planet_lon: float, house_num: int, sandhis: List[float], midpoints: List[float]) -> float:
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
# 3) Bhava Bala (Parashari) : Bhavadhipati + Dig + Drishti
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
    if s in {3, 11}:        # Cancer, Pisces
        return "Jalachara"
    if s in {0, 1, 4}:      # Aries, Taurus, Leo
        return "Chatushpada"

    return "Nara"


def calculate_bhava_dig_bala(midpoints: List[float]) -> Dict[int, float]:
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
    out: Dict[int, float] = {}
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
        out[bhava_num] = r9(diff * 10.0)
    return out


def _is_mercury_benefic(planets: Dict[str, float]) -> bool:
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


def _drishti_value_curve(angle: float) -> float:
    """
    Parashari drishti curve (0..60) used in B.V. Raman Art. 114 / 132.
    angle is reduced to 0..180.
    """
    a = float(angle) % 360.0
    if a > 180.0:
        a = 360.0 - a
    if a < 30.0:
        return 0.0
    if a < 60.0:
        return (a - 30.0) / 2.0
    if a < 90.0:
        return (a - 60.0) + 15.0
    if a < 120.0:
        return ((120.0 - a) / 2.0) + 30.0
    if a < 150.0:
        return 150.0 - a
    return (a - 150.0) * 2.0


def _visesha_drishti_bonus(planet: str, angle: float) -> float:
    """
    Visesha drishti additions:
      Mars: 90° (and 210°) => +15
      Jupiter: 120° (and 240°) => +30
      Saturn: 60° (and 300°) => +45
    Applied only when reduced angle matches exactly (floating tolerance).
    """
    a = float(angle) % 360.0
    if a > 180.0:
        a = 360.0 - a
    tol = 1e-9
    if planet == "Mars" and abs(a - 90.0) <= tol:
        return 15.0
    if planet == "Jupiter" and abs(a - 120.0) <= tol:
        return 30.0
    if planet == "Saturn" and abs(a - 60.0) <= tol:
        return 45.0
    return 0.0


def calculate_bhava_drishti_bala(midpoints: List[float], planets: Dict[str, float]) -> Dict[int, float]:
    """
    Bhava Drishti Bala per B.V. Raman Art. 132.

    For each Bhava Madhya:
      - For each planet:
          drishti_kendra = (bhava_madhya - planet_lon) reduced 0..360
          value = curve(drishti_kendra) + visesha_bonus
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

    out: Dict[int, float] = {}
    for i in range(12):
        bhava_num = i + 1
        bh_lon = float(midpoints[i])
        total = 0.0
        for p, plon in planets.items():
            ang = norm360(bh_lon - float(plon))
            v = _drishti_value_curve(ang) + _visesha_drishti_bonus(p, ang)

            w = 1.0 if p in {"Jupiter", "Mercury"} else 0.25
            v *= w

            is_benefic = (p in benefic_planets) or (p == "Mercury" and mercury_benefic)
            is_malefic = (p in malefic_planets) or (p == "Mercury" and not mercury_benefic)

            if is_benefic and not is_malefic:
                total += v
            elif is_malefic and not is_benefic:
                total -= v
            else:
                total += v
        out[bhava_num] = r9(total)
    return out


def calculate_bhavadhipati_bala(midpoints: List[float], shadbala_total: Dict[str, float]) -> Dict[int, float]:
    """
    Bhavadhipati Bala (Raman Art. 125):
      Shadbala Pinda of the lord of the sign containing Bhava Madhya.
    """
    out: Dict[int, float] = {}
    for i in range(12):
        bhava_num = i + 1
        s = sign_index(midpoints[i])
        lord = SIGN_LORDS[s]
        out[bhava_num] = r9(float(shadbala_total.get(lord, 0.0)))
    return out


def calculate_bhava_bala_breakdown(
    midpoints: List[float],
    planets: Dict[str, float],
    asc: float,
    shadbala_total: Dict[str, float],
) -> Dict[str, Any]:
    """
    Full Bhava Bala:
      total = Bhavadhipati Bala + Bhava Digbala + Bhava Drishti Bala
    """
    bhavadhipati = calculate_bhavadhipati_bala(midpoints, shadbala_total)
    dig = calculate_bhava_dig_bala(midpoints)
    drishti = calculate_bhava_drishti_bala(midpoints, planets)

    houses: Dict[int, Dict[str, Any]] = {}
    for i in range(12):
        bhava_num = i + 1
        s = sign_index(midpoints[i])
        lord = SIGN_LORDS[s]
        total = bhavadhipati[bhava_num] + dig[bhava_num] + drishti[bhava_num]
        houses[bhava_num] = {
            "bhava": bhava_num,
            "bhava_madhya_deg": r9(midpoints[i]),
            "bhava_madhya_sign": ZODIAC_SIGNS[s],
            "bhava_lord": lord,
            "bhavadhipati_bala": r9(bhavadhipati[bhava_num]),
            "bhava_dig_bala": r9(dig[bhava_num]),
            "bhava_drishti_bala": r9(drishti[bhava_num]),
            "bhava_bala_total": r9(total),
            "bhava_bala_rupas": r9(total / 60.0),
        }

    return {
        "houses": houses,
        "components": {
            "bhavadhipati_bala": bhavadhipati,
            "bhava_dig_bala": dig,
            "bhava_drishti_bala": drishti,
        },
    }


def calculate_bhava_midpoints(asc: float) -> List[float]:
    """
    Whole-sign bhava midpoints (15° of each whole-sign house from Lagna sign).
    """
    asc_sign = sign_index(asc)
    mids = []
    for h in range(12):
        sign = (asc_sign + h) % 12
        mids.append(r9(sign * 30.0 + 15.0))
    return mids
