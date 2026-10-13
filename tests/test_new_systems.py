import json
import os
import sys

# Add project root to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../")))
# Add config path
sys.path.insert(
    0, os.path.abspath(os.path.join(os.path.dirname(__file__), "scripts/debug"))
)

from astrology.bhrigu.engine import get_bhrigu_permutation_keys
from astrology.points import compute_all_upagrahas
from astrology.satyacharya.engine import (
    calculate_rashmi,
    determine_satyacharya_birth_star,
)
from astrology.shadbala import ShadbalaCalculator
from astrology.utils import get_planet_dignity
from config import BIRTH


def test_satyacharya():
    print("\n--- Testing Satyacharya System ---")

    # Sample Data (from D1.json in context)
    planets = {
        "Sun": 149.810219,
        "Moon": 275.697295,
        "Mars": 137.654250,
        "Mercury": 169.151257,
        "Jupiter": 105.703275,
        "Venus": 192.528953,
        "Saturn": 64.634271,
        "Rahu": 48.764820,
        "Ketu": 228.764820,
    }
    asc = 54.518979

    # JD approx for 2002-09-16: 2452534.25
    # Use BIRTH from config

    try:
        sc = ShadbalaCalculator(planets, asc, 2452534.25, BIRTH)

        # 1. Birth Star
        res = determine_satyacharya_birth_star(planets, asc, sc)
        print("Birth Star Result:", json.dumps(res, indent=2))

        # 2. Rashmi
        # Mock states
        states = {"Mercury": {"is_retrograde": True}, "Mars": {"is_combust": True}}
        rays = calculate_rashmi(planets, asc, states)
        print("Rashmi Result:", json.dumps(rays, indent=2))

    except Exception as e:
        print(f"Satyacharya Test Failed: {e}")
        import traceback

        traceback.print_exc()


def test_bhrigu():
    print("\n--- Testing Bhrigu System ---")
    planets = {
        "Sun": 149.81,  # Leo (4th from Tau)
        "Moon": 275.69,  # Cap (9th from Tau)
        "Mars": 137.65,  # Leo (4th)
        "Mercury": 169.15,  # Vir (5th)
        "Jupiter": 105.70,  # Can (3rd)
        "Venus": 192.52,  # Lib (6th)
        "Saturn": 64.63,  # Gem (2nd)
        "Rahu": 48.76,  # Tau (1st)
        "Ketu": 228.76,  # Sco (7th)
    }
    asc = 54.51  # Taurus

    keys = get_bhrigu_permutation_keys(planets, asc)
    print("Bhrigu Keys:", json.dumps(keys, indent=2))


def test_points_update():
    print("\n--- Testing Points Update (Jataka Parijata) ---")
    # Just check if Paridhi/Kodanda keys exist in output
    res = compute_all_upagrahas(149.81, BIRTH)
    # They should NOT be in the raw upagraha dict anymore to avoid duplication
    if "Paridhi" not in res and "Kodanda" not in res:
        print(
            "SUCCESS: Paridhi and Kodanda removed from raw Upagrahas to avoid duplication."
        )
    else:
        print("FAILURE: Paridhi/Kodanda still present in raw dict.")
        print(res.keys())


def test_dignity_retro():
    print("\n--- Testing Dignity Retrograde Rule ---")
    # Test with is_retro=True
    # Planet in Debilitation (e.g. Sun in Libra, 190 deg)
    d1 = get_planet_dignity("Sun", 190.0, is_retro=False)
    d2 = get_planet_dignity("Sun", 190.0, is_retro=True)

    print(f"Normal Dignity (Sun in Libra): {d1}")
    print(f"Retro Dignity (Sun in Libra): {d2}")

    if d1 == "Debilitated" and d2 == "Debilitated":
        print("SUCCESS: Retrograde keeps the sign dignity.")
    else:
        print("FAILURE: Retrograde changed the sign dignity.")


if __name__ == "__main__":
    test_satyacharya()
    test_bhrigu()
    test_points_update()
    test_dignity_retro()
