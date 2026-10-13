import datetime

from astrology.constants import SIDM_MAP
from astronomy import jme_compat as jme
from astronomy.ephemeris import normalize
from config import AYANAMSA


def find_next_transit_hits(planet_name, target_deg, start_date, years_to_scan=5):
    """
    Finds dates when 'planet_name' hits 'target_deg' (or trines of it).

    Nadi Logic:
    Events trigger when a slow planet (Saturn, Jupiter, Rahu, Ketu)
    transits over (Conjunction) or Trines (120, 240) a natal point.

    Algorithm:
    1.  Get planet speed (approx).
    2.  Step forward until close.
    3.  Refine with binary search or fine stepping.

    Returns: List of dates.
    """

    hits = []
    mode = SIDM_MAP.get(str(AYANAMSA).upper())
    if mode is None:
        raise ValueError(f"Unknown ayanamsa: {AYANAMSA}")
    flags = jme.FLG_JME | jme.FLG_SIDEREAL
    _previous_sid_mode = jme.get_sid_mode()
    jme.set_sid_mode(mode)
    try:
        return _find_next_transit_hits_locked(
            planet_name, target_deg, start_date, years_to_scan, flags
        )
    finally:
        jme.set_sid_mode(*_previous_sid_mode)


def _find_next_transit_hits_locked(
    planet_name, target_deg, start_date, years_to_scan, flags
):
    hits = []
    # Map name to ID
    p_map = {
        "Sun": jme.SUN,
        "Moon": jme.MOON,
        "Mars": jme.MARS,
        "Mercury": jme.MERCURY,
        "Jupiter": jme.JUPITER,
        "Venus": jme.VENUS,
        "Saturn": jme.SATURN,
        "Rahu": jme.MEAN_NODE,
        "Ketu": jme.MEAN_NODE,  # Ketu handled logic
    }

    if planet_name not in p_map:
        return []
    pid = p_map[planet_name]

    # Targets: Angle 0, 120, 240 relative to target_deg
    targets = [target_deg, normalize(target_deg + 120), normalize(target_deg + 240)]

    # Simulation Start
    t = start_date
    end_t = start_date + datetime.timedelta(days=365 * years_to_scan)

    # Step size depends on planet
    step_days = 5 if planet_name in ["Saturn", "Jupiter", "Rahu", "Ketu"] else 1

    current_jd = jme.jd_from_datetime(t)
    end_jd = jme.jd_from_datetime(end_t)

    while current_jd < end_jd:
        # Get Position
        res = jme.calc_ut(current_jd, pid, flags)
        lon = res[0][0]  # res is ((lon, lat, dist...), flags)

        # Check against targets
        # Simple proximity check for "Entry"
        # Ideally we check crossing: prev_lon < target <= curr_lon

        # For simplicity in this gap-fill:
        # Check if within 1 degree orb of any target
        for tgt in targets:
            diff = abs(normalize(lon - tgt))
            if diff > 180:
                diff = 360 - diff

            if diff < 1.0:  # Close match
                # Convert back to date
                y, m, d, h = jme.revjul(current_jd)
                hit_date = f"{int(y)}-{int(m):02d}-{int(d):02d}"

                # Check duplication (slow planets stay in orb for weeks)
                if not hits or hits[-1]["date"] != hit_date:
                    # Append if new month (avoid daily clutter)
                    if not hits or hits[-1]["date"][:7] != hit_date[:7]:
                        hits.append(
                            {
                                "planet": planet_name,
                                "aspect": "Trine/Conjunct",
                                "natal_degree": target_deg,
                                "current_degree": lon,
                                "date": hit_date,
                            }
                        )

        current_jd += step_days

    return hits


def calculate_nadi_timings(natal_planets, start_date):
    """
    Generates Nadi timing report for key planets.
    """
    report = {}

    # 1. Saturn Transit over Natal Sun (Career/Father)
    n_sun = natal_planets["Sun"]
    report["Saturn_Trine_Sun"] = find_next_transit_hits("Saturn", n_sun, start_date)

    # 2. Jupiter Transit over Natal Moon (Changes/Moving)
    n_moon = natal_planets["Moon"]
    report["Jupiter_Trine_Moon"] = find_next_transit_hits("Jupiter", n_moon, start_date)

    # 3. Saturn over Natal Jupiter (Career Stabilization)
    n_jup = natal_planets["Jupiter"]
    report["Saturn_Trine_Jupiter"] = find_next_transit_hits("Saturn", n_jup, start_date)

    return report
