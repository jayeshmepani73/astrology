from typing import Any

from astrology.constants import ZODIAC_SIGNS
from astrology.jaimini.engine import all_arudhas, chara_karakas, get_karakamsha_info
from astrology.jaimini.longevity import (
    calculate_brahma,
    calculate_maheshwara,
    calculate_rudra,
)


def get_sign_index(lon: float) -> int:
    return int(lon / 30) % 12


def check_arudha_lagna_transit(
    transit_planets: dict[str, float], natal_planets: dict[str, float], asc_lon: float
) -> dict[str, Any]:
    """
    Evaluates the transit of planets relative to the natal Arudha Lagna (AL).
    Calculates Kantaka Shani, Jupiter's blessings, and nodal effects.
    """
    arudhas = all_arudhas(asc_lon, natal_planets)
    al_lon = arudhas.get("AL", 0.0)
    al_sign_idx = get_sign_index(al_lon)

    report = {"Arudha_Lagna_Sign": ZODIAC_SIGNS[al_sign_idx], "Transits": {}}

    for planet, lon in transit_planets.items():
        if planet not in ["Saturn", "Jupiter", "Moon", "Sun", "Rahu", "Ketu"]:
            continue

        t_sign_idx = get_sign_index(lon)
        house_from_al = (t_sign_idx - al_sign_idx) % 12 + 1

        effects = []
        is_favorable = False

        if planet == "Saturn":
            if house_from_al in [1, 4, 8, 10]:
                effects.append(
                    f"Kantaka Shani (Transit in {house_from_al}H from AL): Obstacles, fall in status, or intense pressure."
                )
                is_favorable = False
            elif house_from_al in [3, 6, 11, 12]:
                effects.append(
                    f"Favorable Saturn (Transit in {house_from_al}H from AL): Success, overcoming challenges."
                )
                is_favorable = True

        elif planet == "Jupiter":
            if house_from_al in [1, 4, 7, 10]:
                effects.append(
                    f"Blessing of Jupiter (Transit in {house_from_al}H from AL): Major expansion, increase in public trust, and prosperity."
                )
                is_favorable = True
            elif house_from_al in [6, 8, 12]:
                effects.append(
                    f"Challenging Jupiter (Transit in {house_from_al}H from AL): Potential loss of reputation or over-extension."
                )
                is_favorable = False

        elif planet == "Moon":
            if house_from_al in [5, 9, 12]:
                effects.append(
                    f"Favorable Moon (Transit in {house_from_al}H from AL): Fruitful emotional and material period."
                )
                is_favorable = True
            elif house_from_al == 8:
                effects.append(
                    "Challenging Moon (Transit in 8H from AL): Sudden damage to image or emotional turmoil."
                )
                is_favorable = False

        elif planet == "Sun":
            if house_from_al in [1, 5, 9]:
                effects.append(
                    f"Sun in Trines (Transit in {house_from_al}H from AL): Energizes the Arudha, bringing focus and authority."
                )
                is_favorable = True
            elif house_from_al == 10:
                effects.append(
                    "Sun in 10H from AL: Professional pressure and visibility."
                )
                is_favorable = True

        elif planet == "Rahu":
            if house_from_al in [3, 6, 11, 1, 5, 9]:
                effects.append(
                    f"Rahu Transit (in {house_from_al}H from AL): Material gains, ambition, potentially volatile success."
                )
                is_favorable = True
            elif house_from_al in [1, 2, 5, 9]:
                # 1, 5, 9 are trines (mixed), 2 is challenging
                if house_from_al == 2:
                    effects.append(
                        "Rahu in 2H from AL: Financial volatility, sudden changes in wealth."
                    )
                    is_favorable = False

        elif planet == "Ketu":
            if house_from_al in [1, 5, 9]:
                effects.append(
                    f"Ketu in Trines (Transit in {house_from_al}H from AL): Triggers spiritual pursuits, detachment, or loss of interest in material status."
                )
                is_favorable = False

        if effects:
            report["Transits"][planet] = {
                "House_From_AL": house_from_al,
                "Effects": effects,
                "Is_Favorable": is_favorable,
            }

    return report


def check_karakamsha_transit(
    transit_planets: dict[str, float],
    natal_planets: dict[str, float],
    natal_d9_planets: dict[str, float],
) -> dict[str, Any]:
    """
    Evaluates the transit of planets relative to the Karakamsha Lagna (KL).
    Triggers for soul-level destiny, career, and spiritual path.
    """
    kl_info = get_karakamsha_info(natal_planets, natal_d9_planets)
    if not kl_info or "Swamsha_Sign_ID" not in kl_info:
        return {"error": "Karakamsha Lagna not found."}

    kl_sign_idx = kl_info["Swamsha_Sign_ID"] - 1
    atmakaraka = kl_info["Atmakaraka"]

    report = {
        "Karakamsha_Sign": ZODIAC_SIGNS[kl_sign_idx],
        "Atmakaraka": atmakaraka,
        "Transits": {},
    }

    for planet, lon in transit_planets.items():
        if planet not in ["Saturn", "Jupiter", atmakaraka, "Ketu", "Rahu", "Mars"]:
            continue

        t_sign_idx = get_sign_index(lon)
        house_from_kl = (t_sign_idx - kl_sign_idx) % 12 + 1

        effects = []

        if planet == "Saturn":
            if house_from_kl in [1, 5, 9]:
                effects.append(
                    f"Saturn Trine to KL (Transit in {house_from_kl}H): Phenomenal rise to power, soul-testing events, and major karmic trigger."
                )
        elif planet == "Jupiter":
            if house_from_kl in [1, 5, 9]:
                effects.append(
                    f"Jupiter Trine to KL (Transit in {house_from_kl}H): Spiritual initiation, meeting a Guru, soul-level fulfillment."
                )
        elif planet == atmakaraka:
            if house_from_kl == 1:
                effects.append(
                    "Atmakaraka transiting KL: Deep introspection, personal transformation, fulfillment of a soul desire."
                )
        elif planet == "Ketu":
            if house_from_kl == 12:
                effects.append(
                    "Ketu in 12H from KL: Strong indicator of spiritual liberation (Moksha) or pilgrimages."
                )

        if house_from_kl == 10 and planet in ["Jupiter", "Venus", "Mercury"]:
            effects.append(
                f"Benefic {planet} in 10H from KL: Siddhi (success) in career and major positive professional shifts."
            )
        elif house_from_kl == 10 and planet in ["Saturn", "Mars", "Rahu", "Ketu"]:
            effects.append(
                f"Malefic {planet} in 10H from KL: Professional struggle or intense transformation in career."
            )

        if house_from_kl in [3, 6] and planet in ["Saturn", "Mars", "Rahu", "Ketu"]:
            effects.append(
                f"Malefic {planet} in {house_from_kl}H from KL: Grants courage, overcoming enemies, success in competitive fields."
            )

        if effects:
            report["Transits"][planet] = {
                "House_From_KL": house_from_kl,
                "Effects": effects,
            }

    return report


def check_upapada_transit(
    transit_planets: dict[str, float], natal_planets: dict[str, float], asc_lon: float
) -> dict[str, Any]:
    """
    Evaluates transits relative to the Upapada Lagna (UL) and its 2nd house.
    Used for timing marriage and relationship sustenance.
    """
    arudhas = all_arudhas(asc_lon, natal_planets)
    ul_lon = arudhas.get("UL", 0.0)
    ul_sign_idx = get_sign_index(ul_lon)

    karakas = chara_karakas(natal_planets)
    dk = karakas.get("Darakaraka")

    report = {
        "Upapada_Lagna_Sign": ZODIAC_SIGNS[ul_sign_idx],
        "Darakaraka": dk,
        "Transits": {},
    }

    for planet, lon in transit_planets.items():
        if planet not in [
            "Saturn",
            "Jupiter",
            "Mars",
            dk,
            "Venus",
            "Mercury",
            "Moon",
            "Rahu",
            "Ketu",
            "Sun",
        ]:
            continue

        t_sign_idx = get_sign_index(lon)
        house_from_ul = (t_sign_idx - ul_sign_idx) % 12 + 1

        effects = []
        is_marriage_trigger = False

        # Timing Marriage Triggers
        if planet == "Jupiter" and house_from_ul in [1, 2, 5, 9]:
            effects.append(
                f"Jupiter's Blessing (Transit in {house_from_ul}H from UL): Highly auspicious for marriage timing or stabilizing the union."
            )
            is_marriage_trigger = True

        if planet == "Saturn" and house_from_ul in [1, 5, 9]:
            effects.append(
                f"Saturn's Approval (Transit in {house_from_ul}H from UL): Karmic sanction for a relationship to manifest."
            )
            is_marriage_trigger = True

        if planet == dk and house_from_ul in [1, 5, 9]:
            effects.append(
                f"Darakaraka Connection (Transit in {house_from_ul}H from UL): DK activating the UL, strong marriage indicator."
            )
            is_marriage_trigger = True

        # Relationship Sustenance (2nd House from UL)
        if house_from_ul == 2:
            if planet in ["Jupiter", "Venus", "Mercury", "Moon"]:
                effects.append(
                    f"Benefic {planet} in 2H from UL: Promotes marital bliss, stability, and sustenance of the relationship."
                )
            elif planet in ["Saturn", "Mars", "Rahu", "Ketu"]:
                effects.append(
                    f"Malefic {planet} in 2H from UL: Potential for temporary separation, spouse health issues, or significant friction."
                )

        if effects:
            report["Transits"][planet] = {
                "House_From_UL": house_from_ul,
                "Effects": effects,
                "Is_Marriage_Trigger": is_marriage_trigger,
            }

    return report


def check_amsha_lagna_transit(
    transit_planets: dict[str, float], asc_lon_d9: float
) -> dict[str, Any]:
    """
    Evaluates the transit of planets relative to the Amsha Lagna (Svamsha),
    which is the D-9 Ascendant mapped to the D-1 chart.
    """
    amsha_sign_idx = get_sign_index(asc_lon_d9)

    report = {"Amsha_Lagna_Sign": ZODIAC_SIGNS[amsha_sign_idx], "Transits": {}}

    for planet, lon in transit_planets.items():
        if planet not in ["Saturn", "Jupiter", "Rahu", "Ketu"]:
            continue

        t_sign_idx = get_sign_index(lon)
        house_from_amsha = (t_sign_idx - amsha_sign_idx) % 12 + 1

        effects = []

        if house_from_amsha == 1:
            effects.append(
                f"{planet} in 1H from Amsha Lagna: Direct activation of core identity and physical health."
            )

        if planet == "Jupiter":
            if house_from_amsha in [1, 4, 7, 10, 5, 9]:
                effects.append(
                    f"Jupiter in {house_from_amsha}H from Amsha Lagna: Highly protective and auspicious, bringing growth or spiritual progress."
                )
        elif planet == "Saturn":
            if house_from_amsha in [1, 4, 8, 10]:
                effects.append(
                    f"Saturn in {house_from_amsha}H from Amsha Lagna: Challenging period of significant karmic clearing."
                )
        elif planet == "Rahu":
            if house_from_amsha in [1, 5, 9]:
                effects.append(
                    f"Rahu in {house_from_amsha}H from Amsha Lagna: Trine transit, can bring material 'Rajayoga' results."
                )
        elif planet == "Ketu":
            if house_from_amsha in [1, 5, 9]:
                effects.append(
                    f"Ketu in {house_from_amsha}H from Amsha Lagna: Excellent for spiritual renunciation or deep research."
                )

        if effects:
            report["Transits"][planet] = {
                "House_From_Amsha": house_from_amsha,
                "Effects": effects,
            }

    return report


def check_trinity_transit(
    transit_planets: dict[str, float],
    natal_planets: dict[str, float],
    asc_lon: float,
    gender: str = "Male",
) -> dict[str, Any]:
    """
    Evaluates transits over Jaimini Trinity: Brahma, Rudra, and Maheshwara.
    """
    karakas = chara_karakas(natal_planets)
    brahma_info = calculate_brahma(natal_planets, asc_lon, gender, karakas)
    rudra_info = calculate_rudra(natal_planets, asc_lon, karakas)
    maheshwara_info = calculate_maheshwara(natal_planets, karakas)

    brahma_p = brahma_info.get("planet")
    rudra_p = rudra_info.get("planet")
    maheshwara_p = maheshwara_info.get("planet")

    report = {
        "Brahma": brahma_p,
        "Rudra": rudra_p,
        "Maheshwara": maheshwara_p,
        "Transits": {},
    }

    # Check transit planets interacting with these natal positions
    for t_planet, t_lon in transit_planets.items():
        t_sign_idx = get_sign_index(t_lon)

        effects = []

        # Brahma Transit
        if brahma_p and brahma_p in natal_planets:
            b_sign_idx = get_sign_index(natal_planets[brahma_p])
            if t_sign_idx == b_sign_idx:
                effects.append(
                    f"Transit {t_planet} is conjunct natal Brahma ({brahma_p}): Activation of life creation and major new beginnings."
                )

        # Rudra Transit
        if rudra_p and rudra_p in natal_planets:
            r_sign_idx = get_sign_index(natal_planets[rudra_p])
            if t_sign_idx == r_sign_idx:
                if t_planet in ["Saturn", "Mars", "Rahu", "Ketu"]:
                    effects.append(
                        f"Malefic {t_planet} is conjunct natal Rudra ({rudra_p}): Danger, destruction, or significant physical end indicators."
                    )
                elif t_planet == "Jupiter":
                    effects.append(
                        f"Jupiter is conjunct natal Rudra ({rudra_p}): Mitigation of destructive forces."
                    )

        # Maheshwara Transit
        if maheshwara_p and maheshwara_p in natal_planets:
            m_sign_idx = get_sign_index(natal_planets[maheshwara_p])
            if t_sign_idx == m_sign_idx:
                if t_planet in ["Saturn", "Ketu"]:
                    effects.append(
                        f"{t_planet} is conjunct natal Maheshwara ({maheshwara_p}): Triggers themes of soul liberation, ultimate detachment, or closure."
                    )

        if effects:
            report["Transits"][t_planet] = effects

    return report
