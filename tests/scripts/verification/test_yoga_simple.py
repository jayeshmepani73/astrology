import os
import sys

# Ensure project root is in path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../"))
sys.path.append(project_root)
sys.path.append(os.path.join(project_root, "tests/scripts/debug"))

import pathlib

ROOT = pathlib.Path(project_root)

from astrology.divisional import divisional

# -----------------------------------------------------------------------------
# REAL YOGA ENGINE INTEGRATION
# -----------------------------------------------------------------------------
from astrology.yogas.engine import YogaVerifier
from astronomy.ephemeris import get_ascendant, get_planets
from config import BIRTH


def main():
    print("--- Yoga Integration Verify (Engine) ---")
    print("Calculating Planetary Positions for Birth:", BIRTH)

    planets = get_planets(BIRTH)
    asc = get_ascendant(BIRTH)

    # Initialize Engine
    db_path = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"
    engine = YogaVerifier(db_path)

    # 1. Verify D1 Yogas
    print("\n[D1 - Rashi Chart Analysis]")
    results = engine.verify_chart(planets, asc)

    if results:
        for y in results:
            print(f"  FOUND: {y['name']}")
            print(f"         {y['description']}")
            if "strength_analysis" in y:
                print(f"         Strength Factors: {y['strength_analysis']}")
            print("-" * 40)
    else:
        print("  No supported Yogas found in D1 (Engine).")

    # 2. D9 Verification (Example of Integration)
    print("\n[D9 - Navamsa Verification Example]")
    print("Verifying strength of yoga-forming planets in D9...")

    # Calculate D9 Positions
    d9_planets = {}
    for p, lon in planets.items():
        s, d = divisional(lon, 9)
        d9_planets[p] = (s, d)  # Store (Sign, Deg)

    print("  (D9 Details calculated for downstream usage)")


if __name__ == "__main__":
    main()
