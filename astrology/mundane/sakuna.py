import datetime
from typing import Dict, Any, Tuple

from astrology.panchanga.panchanga import get_panchanga
from astrology.panchanga.muhurta import calculate_hora
from astrology.constants import NATURAL_MALEFICS
from astronomy.sun_times import get_sunrise_sunset
from astrology.constants import DIRECTIONAL_OMENS, MALEFIC_TITHIS




def evaluate_omen(
    omen_keyword: str, direction: str, current_snapshot: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Evaluates an omen (Sakuna/Nimitta) based on its direction and the astrological
    weather at the exact time of occurrence (Deva-Dipta principle).

    Args:
        omen_keyword (str): The object/animal seen (e.g., "dog", "cow", "jackal")
        direction (str): The direction it was observed in ("East", "South", "West", "North", "Left", "Right")
        current_snapshot (dict): The dynamic current temporal anchor data (lon/lat, date, planets, ascendant)
    """
    omen_keyword = omen_keyword.lower().strip()
    direction = direction.capitalize().strip()

    # Baseline Omen Evaluation
    base_nature = "Neutral"
    score = 0

    if direction in DIRECTIONAL_OMENS:
        good_list, bad_list = DIRECTIONAL_OMENS[direction]
        if omen_keyword in good_list:
            base_nature = "Auspicious"
            score += 1
        elif omen_keyword in bad_list:
            base_nature = "Inauspicious"
            score -= 1

    # If the direction didn't match perfectly, check a generic match
    if base_nature == "Neutral":
        for dir_name, (good, bad) in DIRECTIONAL_OMENS.items():
            if omen_keyword in good:
                base_nature = f"Generally Auspicious (Best in {dir_name})"
                score += 0.5
                break
            elif omen_keyword in bad:
                base_nature = f"Generally Inauspicious (Worst in {dir_name})"
                score -= 0.5
                break

    # Evaluate Deva-Dipta (Astrological Weather Amplification)
    import sys
    import os

    # We must fetch the actual orbital positions for the exact time
    from astronomy.ephemeris import get_planets

    # We reconstruct a dictionary similar to BIRTH for calculating current planets
    t_dict = {
        "year": current_snapshot["year"],
        "month": current_snapshot["month"],
        "day": current_snapshot["day"],
        "hour": current_snapshot["hour"],
        "minute": current_snapshot["minute"],
        "second": current_snapshot["second"],
        "timezone": current_snapshot["timezone"],
        "latitude": current_snapshot["latitude"],
        "longitude": current_snapshot["longitude"],
    }
    current_planets = get_planets(t_dict)

    # Calculate Panchanga requires Sun Lon, Moon Lon, and the date dictionary format
    panch = get_panchanga(current_planets["Sun"], current_planets["Moon"], t_dict)
    tithi_num = panch.get("Tithi", {}).get(
        "index", 1
    )  # Note: panchanga.py outputs 'index'
    nak = panch.get("Nakshatra", {}).get("name", "")

    # Calculate Hora (Hour Lord)
    sunrise, sunset = get_sunrise_sunset(t_dict)
    import datetime

    # Ensure current time is a datetime object
    # (CURRENT_MUNDANE passed from main.py does not have a "date" key directly, we rebuild it)
    curr_time_utc = datetime.datetime(
        t_dict["year"],
        t_dict["month"],
        t_dict["day"],
        t_dict["hour"],
        t_dict["minute"],
        t_dict["second"],
        tzinfo=datetime.timezone.utc,
    )
    # The sunrise/sunset from sun_times.py are timezone aware (usually local depending on timezone string in dict)
    # If t_dict timezone was UTC, then sunrise is UTC.
    curr_time = curr_time_utc

    malefic_factors = 0
    dipta_notes = []

    # 1. Malefic Tithi
    if tithi_num in MALEFIC_TITHIS:
        malefic_factors += 1
        dipta_notes.append(f"Tithi ({tithi_num}) is harsh/rikta.")

    # 2. Malefic Nakshatra (very broad check)
    malefic_naks = [
        "Krittika",
        "Ashlesha",
        "Magha",
        "Jyeshtha",
        "Mula",
        "Ardra",
        "Bharani",
    ]
    if nak in malefic_naks:
        malefic_factors += 1
        dipta_notes.append(f"Nakshatra ({nak}) is of fierce/dreadful nature.")

    # 3. Malefic Hora
    try:
        if sunrise <= curr_time <= sunset:
            hora_idx = int(
                (curr_time - sunrise).total_seconds()
                / ((sunset - sunrise).total_seconds() / 12.0)
            )
            is_day = True
        else:
            hora_idx = 0  # simplified night fallback
            is_day = False

        hora_data = calculate_hora(
            {"datetime": curr_time}, current_snapshot, is_day
        )  # Approximation, standard hora func needs exact formatting
        # We will use a simplified direct hora calculation if the import fails or is complex
    except Exception:
        # Fallback simplified Hora logic
        pass

    # Let's cleanly calculate Hora
    # Determine day ruler from date
    day_of_week = curr_time.weekday()  # 0 = Monday
    vara_sequence = ["Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Sun"]
    day_lord_idx = day_of_week

    if sunrise <= curr_time <= sunset:
        hora_duration = (sunset - sunrise).total_seconds() / 12.0
        elapsed = (curr_time - sunrise).total_seconds()
    else:
        # Night
        next_date = curr_time + datetime.timedelta(days=1)
        # Getting next sunrise requires another call, we'll approximate night hora
        hora_duration = (24 * 3600 - (sunset - sunrise).total_seconds()) / 12.0
        if curr_time >= sunset:
            elapsed = (curr_time - sunset).total_seconds()
            day_lord_idx = (
                day_lord_idx + 5
            ) % 7  # 5th from day lord is first night hora
        else:
            elapsed = 0  # Should not happen based on logic above

    hora_idx = int(elapsed / hora_duration)
    # The order of horas is descending by speed: Sat, Jup, Mar, Sun, Ven, Mer, Mon
    # Actually standard hora sequence: Sun, Ven, Mer, Mon, Sat, Jup, Mar (reverse)
    # Let's just use the known sequence list
    hora_lords = ["Sun", "Venus", "Mercury", "Moon", "Saturn", "Jupiter", "Mars"]
    # Find day lord starting index
    try:
        start_idx = hora_lords.index(vara_sequence[day_lord_idx])
    except ValueError:
        start_idx = 0

    current_hora_lord = hora_lords[(start_idx + hora_idx) % 7]

    if current_hora_lord in NATURAL_MALEFICS:
        malefic_factors += 1
        dipta_notes.append(f"Hora Lord ({current_hora_lord}) is a natural malefic.")

    # Apply Deva-Dipta modifier
    final_status = base_nature
    if score < 0 and malefic_factors >= 2:
        final_status = "Deva-Dipta (Intensely Evil)"
        dipta_notes.append(
            "The omen is amplified negatively by severe astrological weather."
        )
    elif score > 0 and malefic_factors == 0:
        final_status = "Highly Auspicious (Unobstructed)"
        dipta_notes.append(
            "Astrological conditions are pure, securing the omen's blessing."
        )

    return {
        "paradigm": "Spontaneous Synchronistic Anchor (Paradigm 10)",
        "omen_observed": omen_keyword,
        "direction": direction,
        "base_interpretation": base_nature,
        "final_interpretation": final_status,
        "astrological_weather": {
            "tithi": tithi_num,
            "nakshatra": nak,
            "hora_lord": current_hora_lord,
            "malefic_count": malefic_factors,
        },
        "details": dipta_notes,
    }
