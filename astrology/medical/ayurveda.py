from typing import Dict, Any, List
from astrology.constants import ZODIAC_SIGNS, SIGN_LORDS, NATURAL_MALEFICS
from astrology.horoscope.divisional import d3_drekkana, d9_navamsa
from astrology.core import get_house_num_from_lagna, get_sign
from astrology.strengths.combustion import is_combust
from astrology.horoscope.aspects import get_aspects_to_planet
from astrology.utils import get_planet_dignity


from astrology.constants import PLANET_DOSHAS, KALA_PURUSHA, SAPTA_DHATUS, PLANETARY_PATHOLOGIES, HOUSE_HEALTH_SIGNIFICATIONS, BPHS_DREKKANA_MATRIX

def analyze_vitality_planet(
    planet_name: str,
    lon: float,
    asc_sign_idx: int,
    sun_lon: float,
    planets: Dict[str, float],
) -> List[str]:
    """Analyzes a planet (like Lagna Lord or Moon) for strict classical afflictions."""
    afflictions = []

    # 1. Dusthana
    p_sign_idx = get_sign(lon)
    house_num = get_house_num_from_lagna(p_sign_idx, asc_sign_idx)
    if house_num in [6, 8, 12]:
        afflictions.append(f"Placed in Dusthana ({house_num}th house)")

    # 2. Combustion
    combust, _, _ = is_combust(planet_name, lon, sun_lon)
    if combust:
        afflictions.append(f"Combust (Burned by Sun)")

    # 3. Debilitation
    dignity = get_planet_dignity(planet_name, lon)
    if dignity == "Debilitated":
        afflictions.append("Debilitated (Neecha)")

    # 4. Malefic Aspects
    aspecting_planets = get_aspects_to_planet(planet_name, planets)
    malefics_aspecting = [p for p in aspecting_planets if p in NATURAL_MALEFICS]
    if malefics_aspecting:
        afflictions.append(f"Aspected by Malefics ({', '.join(malefics_aspecting)})")

    return afflictions


def calculate_ayurvedic_profile(
    planets: Dict[str, float], asc_deg: float, shadbala: Dict[str, float] = None
) -> Dict[str, Any]:
    """
    Calculates a comprehensive Ayurvedic and Medical Astrology profile based on the D1 chart.
    Implements classical BPHS Medical Astrology with:
    - Tridosha Constitutional Analysis
    - Core Vitality (Lagna Lord & Moon afflictions)
    - 22nd Drekkana (Khara Drekkana) for physical crisis
    - 64th Navamsa from Moon for traumatic crisis
    - Kala Purusha (Cosmic Anatomy) vulnerability mapping
    - Sapta Dhatu (Seven Tissues) analysis
    - Planetary Pathologies for all planets in Dusthana houses
    - House-based health significations for the 6th, 8th, and 12th houses
    """
    asc_deg = round(float(asc_deg), 9)
    asc_sign_idx = int(asc_deg / 30)

    # 1. Tridosha Calculation
    lagna_lord = SIGN_LORDS[asc_sign_idx]
    moon_lon = round(float(planets.get("Moon", 0.0)), 9)
    moon_sign_idx = int(moon_lon / 30)
    moon_lord = SIGN_LORDS[moon_sign_idx]

    strongest_planet = None
    if shadbala:
        classical = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        valid_bals = {p: shadbala[p] for p in classical if p in shadbala}
        if valid_bals:
            strongest_planet = max(valid_bals, key=valid_bals.get)

    if strongest_planet:
        dominant_dosha = f"Primary: {PLANET_DOSHAS[strongest_planet]} (Strongest Planet), Secondary: {PLANET_DOSHAS[lagna_lord]} (Lagna Lord)"
    else:
        dominant_dosha = f"{PLANET_DOSHAS[lagna_lord]} & {PLANET_DOSHAS[moon_lord]}"

    # --- DEEP CLASSICAL HEALTH CHECKS ---
    sun_lon = planets.get("Sun", 0.0)

    # 2. Core Vitality Analysis (Lagna Lord and Moon)
    lagna_lord_lon = planets.get(lagna_lord, 0.0)
    ll_afflictions = analyze_vitality_planet(
        lagna_lord, lagna_lord_lon, asc_sign_idx, sun_lon, planets
    )
    moon_afflictions = analyze_vitality_planet(
        "Moon", moon_lon, asc_sign_idx, sun_lon, planets
    )

    vitality_report = "Strong baseline immunity."
    if ll_afflictions or moon_afflictions:
        vitality_report = "Compromised immunity detected."

    # 3. Khara Drekkana (22nd Drekkana from Lagna)
    khara_deg = (asc_deg + 210.0) % 360.0
    khara_sign_idx, _ = d3_drekkana(khara_deg)
    kharesh = SIGN_LORDS[khara_sign_idx]

    asc_drekkana_idx = int((asc_deg % 30) / 10)
    if asc_drekkana_idx > 2:
        asc_drekkana_idx = 2
    khara_body_part = BPHS_DREKKANA_MATRIX[7][asc_drekkana_idx]

    # 4. 64th Navamsa from Moon
    nav64_deg = (moon_lon + 210.0) % 360.0
    nav64_sign_idx, _ = d9_navamsa(nav64_deg)
    nav64_lord = SIGN_LORDS[nav64_sign_idx]

    # --- COMPREHENSIVE MEDICAL ANALYSIS ---

    # 5. Kala Purusha Vulnerability Map — Which body regions are under stress?
    kala_purusha_vulnerabilities = []
    for planet_name in [
        "Sun",
        "Moon",
        "Mars",
        "Mercury",
        "Jupiter",
        "Venus",
        "Saturn",
        "Rahu",
        "Ketu",
    ]:
        p_lon = planets.get(planet_name, 0.0)
        p_sign_idx = get_sign(p_lon)
        p_house = get_house_num_from_lagna(p_sign_idx, asc_sign_idx)

        if p_house in [6, 8, 12]:
            body_info = KALA_PURUSHA.get(p_sign_idx, {})
            kala_purusha_vulnerabilities.append(
                {
                    "planet": planet_name,
                    "sign_placement": ZODIAC_SIGNS[p_sign_idx],
                    "house": p_house,
                    "vulnerable_body_region": body_info.get("body_region", "Unknown"),
                    "interpretation": f"{planet_name} in {ZODIAC_SIGNS[p_sign_idx]} ({p_house}th house) creates vulnerability in the {body_info.get('body_region', 'Unknown')} region.",
                }
            )

    # 6. Sapta Dhatu Analysis — Which tissues are weakened?
    dhatu_vulnerabilities = []
    for planet_name in [
        "Sun",
        "Moon",
        "Mars",
        "Mercury",
        "Jupiter",
        "Venus",
        "Saturn",
        "Rahu",
        "Ketu",
    ]:
        p_lon = planets.get(planet_name, 0.0)
        p_sign_idx = get_sign(p_lon)
        p_house = get_house_num_from_lagna(p_sign_idx, asc_sign_idx)

        dignity = get_planet_dignity(planet_name, p_lon)
        combust, _, _ = is_combust(planet_name, p_lon, sun_lon)
        aspecting = get_aspects_to_planet(planet_name, planets)
        mal_aspects = [p for p in aspecting if p in NATURAL_MALEFICS]
        is_afflicted = (
            (p_house in [6, 8, 12])
            or (dignity == "Debilitated")
            or combust
            or len(mal_aspects) >= 2
        )

        if is_afflicted and planet_name in SAPTA_DHATUS:
            dhatu_info = SAPTA_DHATUS[planet_name]
            reasons = []
            if p_house in [6, 8, 12]:
                reasons.append(f"placed in Dusthana ({p_house}th house)")
            if dignity == "Debilitated":
                reasons.append("debilitated")
            if combust:
                reasons.append("combust")
            if len(mal_aspects) >= 2:
                reasons.append(
                    f"heavily aspected by malefics ({', '.join(mal_aspects)})"
                )
            dhatu_vulnerabilities.append(
                {
                    "planet": planet_name,
                    "dhatu": dhatu_info["dhatu"],
                    "tissue_function": dhatu_info["tissue_function"],
                    "affliction_reasons": reasons,
                    "interpretation": f"{planet_name} is afflicted ({', '.join(reasons)}), weakening the {dhatu_info['dhatu']} tissue. This may cause issues related to: {dhatu_info['tissue_function']}.",
                }
            )

    # 7. Planetary Pathology Scanner — Which specific diseases are indicated?
    pathological_susceptibilities = []
    for planet_name in [
        "Sun",
        "Moon",
        "Mars",
        "Mercury",
        "Jupiter",
        "Venus",
        "Saturn",
        "Rahu",
        "Ketu",
    ]:
        p_lon = planets.get(planet_name, 0.0)
        p_sign_idx = get_sign(p_lon)
        p_house = get_house_num_from_lagna(p_sign_idx, asc_sign_idx)

        dignity = get_planet_dignity(planet_name, p_lon)
        combust, _, _ = is_combust(planet_name, p_lon, sun_lon)
        aspecting = get_aspects_to_planet(planet_name, planets)
        mal_aspects = [p for p in aspecting if p in NATURAL_MALEFICS]

        # A planet is pathologically active if it's in 6, 8, or 12, or debilitated, or combust
        is_pathologically_active = (
            (p_house in [6, 8, 12]) or (dignity == "Debilitated") or combust
        )

        if is_pathologically_active and planet_name in PLANETARY_PATHOLOGIES:
            patho = PLANETARY_PATHOLOGIES[planet_name]
            pathological_susceptibilities.append(
                {
                    "planet": planet_name,
                    "placement": f"{ZODIAC_SIGNS[p_sign_idx]} ({p_house}th house)",
                    "dignity": dignity if dignity else "Normal",
                    "is_combust": combust,
                    "body_rulership": patho["body_rulership"],
                    "susceptible_diseases": patho["afflicted_diseases"],
                    "malefic_aspects": mal_aspects if mal_aspects else ["None"],
                }
            )

    # 8. House-based Health Analysis for Dusthana Houses (6, 8, 12)
    dusthana_health = {}
    for dh in [6, 8, 12]:
        dh_sign_idx = (asc_sign_idx + dh - 1) % 12
        dh_lord = SIGN_LORDS[dh_sign_idx]
        dh_lord_lon = planets.get(dh_lord, 0.0)
        dh_lord_sign = get_sign(dh_lord_lon)
        dh_lord_house = get_house_num_from_lagna(dh_lord_sign, asc_sign_idx)
        dh_lord_dignity = get_planet_dignity(dh_lord, dh_lord_lon)

        # Planets occupying this Dusthana
        occupants = []
        for pname in [
            "Sun",
            "Moon",
            "Mars",
            "Mercury",
            "Jupiter",
            "Venus",
            "Saturn",
            "Rahu",
            "Ketu",
        ]:
            pl = planets.get(pname, 0.0)
            ps = get_sign(pl)
            ph = get_house_num_from_lagna(ps, asc_sign_idx)
            if ph == dh:
                occupants.append(pname)

        dusthana_health[f"{dh}th_house"] = {
            "sign": ZODIAC_SIGNS[dh_sign_idx],
            "signification": HOUSE_HEALTH_SIGNIFICATIONS.get(dh, ""),
            "lord": dh_lord,
            "lord_placement": f"{ZODIAC_SIGNS[dh_lord_sign]} ({dh_lord_house}th house)",
            "lord_dignity": dh_lord_dignity if dh_lord_dignity else "Normal",
            "occupying_planets": occupants if occupants else ["Empty"],
        }

    # 9. Complete Dosha Breakdown per Planet
    dosha_breakdown = {}
    for planet_name in [
        "Sun",
        "Moon",
        "Mars",
        "Mercury",
        "Jupiter",
        "Venus",
        "Saturn",
        "Rahu",
        "Ketu",
    ]:
        dosha_breakdown[planet_name] = PLANET_DOSHAS.get(planet_name, "Unknown")

    return {
        "constitutional_dosha": {
            "lagna_lord": lagna_lord,
            "moon_lord": moon_lord,
            "strongest_planet": strongest_planet,
            "primary_dosha_makeup": dominant_dosha,
            "dosha_breakdown_by_planet": dosha_breakdown,
        },
        "vitality_and_immunity": {
            "status": vitality_report,
            "lagna_lord_afflictions": ll_afflictions if ll_afflictions else ["None"],
            "moon_afflictions": moon_afflictions if moon_afflictions else ["None"],
        },
        "bphs_critical_health_points": {
            "khara_drekkana_22nd": {
                "kharesh_lord": kharesh,
                "highly_susceptible_body_part": khara_body_part,
                "description": "The 22nd Drekkana from Lagna. Its lord (Kharesh) and the body part it signifies are highly vulnerable to disease, surgery, or crisis during its periods.",
            },
            "64th_navamsa_from_moon": {
                "lord": nav64_lord,
                "description": "The 64th Navamsa lord indicates sudden health crises, psychological trauma, or severe illness when activated by malefic transits or dashas.",
            },
        },
        "kala_purusha_anatomy": {
            "description": "Planets placed in Dusthana houses (6th, 8th, 12th) activate disease in the body region ruled by their sign in the Kala Purusha (Cosmic Man) framework.",
            "vulnerable_regions": (
                kala_purusha_vulnerabilities
                if kala_purusha_vulnerabilities
                else [
                    {
                        "status": "No planets in Dusthana signs — strong anatomical resilience."
                    }
                ]
            ),
        },
        "sapta_dhatu_tissue_analysis": {
            "description": "Each planet governs a specific bodily tissue (Dhatu). When a planet is severely afflicted (Dusthana, Debilitation, Combustion, or heavy malefic aspects), its corresponding tissue weakens.",
            "weakened_tissues": (
                dhatu_vulnerabilities
                if dhatu_vulnerabilities
                else [{"status": "All planetary Dhatus are adequately supported."}]
            ),
        },
        "pathological_susceptibilities": {
            "description": "Based on classical texts (BPHS, Phaladeepika, Saravali), planets placed in Dusthana houses or suffering from debilitation/combustion indicate susceptibility to specific diseases.",
            "active_pathologies": (
                pathological_susceptibilities
                if pathological_susceptibilities
                else [
                    {
                        "status": "No major pathological indicators detected in this chart."
                    }
                ]
            ),
        },
        "dusthana_house_health_analysis": {
            "description": "Detailed analysis of the 6th (Disease), 8th (Chronic/Death), and 12th (Hospitalization) houses — their lords, occupants, and health implications.",
            "houses": dusthana_health,
        },
        "ayurvedic_advice": "Focus on pacifying the dominant Dosha through diet and lifestyle. Extra caution is advised during the planetary periods of the Kharesh, 64th Navamsa Lord, and any planet triggering active pathologies. Consult an Ayurvedic practitioner for personalized Dosha management.",
    }
