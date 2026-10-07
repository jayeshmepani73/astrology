"""
Satyacharya Methodology Engine.

Implements specific calculations attributed to Sage Satyacharya, particularly:
1. Determination of the 'Birth Star' (Janma Nakshatra) for Dasha purposes,
   based on the relative strength of the Moon and the Lagna Lord.
2. Calculation of Planetary Rays (Rashmi), which Satyacharya used extensively
   for predicting the quantum of results (wealth, status, etc.).

References:
- Satyacharya's works (Satya Jatakam).
- BPHS (Brihat Parashara Hora Shastra) for Rashmi fundamentals.
"""

from typing import Any

# Deep Exaltation Degrees (Paramoucha)
from astrology.constants import (
    EXALTATION_SIGNS,
    SHADBALA_GRAHAS,
    SIGN_LORDS,
)
from astrology.core import get_sign
from astrology.panchanga.panchanga import get_nakshatra_info
from astrology.strengths.shadbala import ShadbalaCalculator


def determine_satyacharya_birth_star(
    planets: dict[str, float], ascendant: float, shadbala_calc: ShadbalaCalculator
) -> dict[str, Any]:
    """
    Determines the effective 'Birth Star' for Satyacharya Dasha.

    Logic:
    1. Calculate Shadbala of the Moon.
    2. Identify Lagna Lord.
    3. Calculate Shadbala of the Lagna Lord.
    4. Compare. The stronger one determines the seed Nakshatra.
       - If Moon is stronger: Use Moon's Nakshatra (Janma Tara).
       - If Lagna Lord is stronger: Use Lagna's Nakshatra (Lagna Tara).

    Tie-breaker: Moon is karka for mind, Lagna for body.
    Standard practice favors Moon in ties for Dasha, but Lagna for longevity.
    Satyacharya emphasizes Lagna heavily. If exact tie, we default to Lagna.
    """

    # 1. Get Shadbala Totals
    totals, _ = shadbala_calc.calculate_all()
    moon_bala = totals.get("Moon", 0.0)

    # 2. Identify Lagna Lord
    asc_sign = int(get_sign(ascendant))
    lagna_lord = SIGN_LORDS[asc_sign]
    lagna_lord_bala = totals.get(lagna_lord, 0.0)

    # 3. Determine Winner
    # Satyacharya Logic: Stronger of (Lagna Lord, Moon)
    if moon_bala > lagna_lord_bala:
        winner = "Moon"
        source_lon = planets["Moon"]
        strength_desc = (
            f"Moon ({moon_bala:.2f}) > Lagna Lord {lagna_lord} ({lagna_lord_bala:.2f})"
        )
    else:
        winner = "Lagna"
        source_lon = ascendant
        strength_desc = (
            f"Lagna Lord {lagna_lord} ({lagna_lord_bala:.2f}) >= Moon ({moon_bala:.2f})"
        )

    # 4. Get Nakshatra Details for the source
    nak_name, pada, lord = get_nakshatra_info(source_lon)

    return {
        "method": "Satyacharya Strength Comparison",
        "winner": winner,
        "description": strength_desc,
        "seed_nakshatra": nak_name,
        "seed_pada": pada,
        "seed_lord": lord,
        "seed_longitude": source_lon,
        "moon_shadbala": moon_bala,
        "lagna_lord": lagna_lord,
        "lagna_lord_shadbala": lagna_lord_bala,
    }


def calculate_rashmi(
    planets: dict[str, float], ascendant: float, planetary_states: dict[str, Any] = None
) -> dict[str, Any]:
    """Planetary rays according to each classical text that states a rule.

    ``rays``, ``total_rays``, and ``interpretation`` follow Parashara.
    The other texts are under ``systems`` and are not added together.
    ``ascendant`` is accepted so existing callers stay valid; ray counts
    do not use the ascendant.
    """
    from astrology.rashmi.engine import calculate_rashmi_systems

    systems = calculate_rashmi_systems(planets, planetary_states)
    parashara = systems["parashara"]
    return {
        "rays": parashara["rays"],
        "total_rays": parashara["total_rays"],
        "interpretation": parashara["reading"],
        "systems": systems,
    }


def calculate_satyacharya_longevity(
    planets: dict[str, float],
    ascendant: float,
    planetary_states: dict[str, Any] = None,
    varga_charts: dict[str, dict[str, float]] = None,
) -> dict[str, Any]:
    """
    Calculates Longevity (Ayurdaya) based on Satyacharya's method.

    Formula:
    1. Convert Longitude to Minutes (Kalas).
    2. Years = Minutes / 200.

    Multipliers (Bharana):
    - Exalted OR Retrograde: x3
    - Vargottama OR Own Sign OR Own Navamsa OR Own Drekkana: x2
    - (Highest multiplier applies if multiple conditions met)

    Note: Reductions (Harana) are complex and standard Pindayu reductions
    are often applied. Here we calculate the Gross Years (before reductions)
    as per Satyacharya's unique contribution.
    """
    from astrology.core import get_sign

    # Needs D9 and D1 for Vargottama/Own Navamsa check
    # If varga_charts not provided, we can't do full checks.
    # We will assume basic Dignity/Retrograde checks are possible.

    contributions = {}
    total_years = 0.0

    # Planets + Ascendant
    targets = list(SHADBALA_GRAHAS) + ["Ascendant"]

    # Helper to check Own Navamsa/Drekkana if charts missing
    # (Simplified: Skip complex varga checks if data missing, or calculate on fly)
    # We will calculate D1/D9/D3 positions on the fly for the check.
    from astrology.horoscope.divisional import divisional

    for p in targets:
        if p == "Ascendant":
            lon = ascendant
            is_retro = False
        else:
            lon = planets[p]
            state = planetary_states.get(p, {}) if planetary_states else {}
            is_retro = state.get("is_retrograde", False)
            state.get(
                "is_combust", False
            )  # Combust usually reduces, but Satya focuses on Multipliers here

        # 1. Base Years
        lon_minutes = lon * 60.0
        base_years = lon_minutes / 200.0

        # 2. Determine Multiplier
        multiplier = 1.0
        details = []

        # Check x3 Conditions (Exalted / Retro)
        # Note: Ascendant cannot be Retrograde.

        # Exalted?
        # Satya uses Deep Exaltation proximity or just Sign?
        # Text says "Planet who is Exalted". Usually implies Sign.
        sign_idx = int(get_sign(lon))
        is_exalted = EXALTATION_SIGNS.get(p) == sign_idx

        if is_exalted:
            multiplier = 3.0
            details.append("Exalted (x3)")
        elif is_retro:
            multiplier = 3.0
            details.append("Retrograde (x3)")

        # Check x2 Conditions (Only if not x3)
        if multiplier < 3.0:
            # Vargottama?
            # Calc D9 sign
            d9_s, _ = divisional(lon, 9)
            is_varg = int(d9_s) == sign_idx

            # Own Sign (D1)?
            is_own_d1 = SIGN_LORDS[sign_idx] == p

            # Own Navamsa (D9)?
            is_own_d9 = SIGN_LORDS[int(d9_s)] == p

            # Own Drekkana (D3)?
            d3_s, _ = divisional(lon, 3)
            is_own_d3 = SIGN_LORDS[int(d3_s)] == p

            if is_varg:
                multiplier = 2.0
                details.append("Vargottama (x2)")
            elif is_own_d1:
                multiplier = 2.0
                details.append("Own Sign (x2)")
            elif is_own_d9:
                multiplier = 2.0
                details.append("Own Navamsa (x2)")
            elif is_own_d3:
                multiplier = 2.0
                details.append("Own Drekkana (x2)")

        # Calculate Final
        final_years = base_years * multiplier

        contributions[p] = {
            "longitude": lon,
            "base_years": base_years,
            "multiplier": int(multiplier),
            "details": ", ".join(details) if details else "Normal",
            "final_years": final_years,
        }

        total_years += final_years

    return {
        "contributions": contributions,
        "total_gross_years": total_years,
        "note": "Gross years before Harana (Reductions). Satyacharya Method (Lon/200).",
    }
