from astrology.bhava_chalit import (
    bhava_chalit_cusps,
    calculate_bhava_bala,
    get_house_planet_mapping,
)

from astronomy.ephemeris import get_julian_day, get_planets, to_dms
from config import BIRTH


def verify():
    print("--- Sripati Bhava Chalit Verification ---")
    jd = get_julian_day(BIRTH)
    lat = BIRTH["latitude"]
    lon = BIRTH["longitude"]

    # 1. Calculate Sandhis and Midpoints
    sandhis, midpoints = bhava_chalit_cusps(jd, lat, lon)

    print("\n[Midpoints (Bhavas)]")
    for i, mid in enumerate(midpoints):
        print(f"House {i + 1} Midpoint: {to_dms(mid)}")

    print("\n[Sandhis (Junctions - Starts)]")
    for i, san in enumerate(sandhis):
        print(f"House {i + 1} Start: {to_dms(san)}")

    # 2. Check Containment
    # If Start H1 < Mid H1 < Start H2 (Logic check)
    # Note: 12->1 wraparound makes linear check hard, but manual check ok.

    # 3. Planet Strengths
    planets = get_planets(BIRTH)
    mapping = get_house_planet_mapping(planets, (sandhis, midpoints))

    print("\n[Planet Placements & Strength]")
    for p, p_lon in planets.items():
        h = mapping[p]
        bala = calculate_bhava_bala(p_lon, h, sandhis, midpoints)
        print(
            f"{p:<10} | Lon: {to_dms(p_lon):<15} | House: {h} | Strength: {bala:.2f}%"
        )


if __name__ == "__main__":
    verify()
