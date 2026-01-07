
import sys
import os
sys.path.append(os.path.abspath("."))
sys.path.append(os.path.abspath("tests/scripts/debug"))

from config import BIRTH
from astronomy.ephemeris import get_planets, get_ascendant
from astrology.yogas.engine import YogaVerifier

def main():
    print("Fetching planets and ascendant...")
    planets = get_planets(BIRTH)
    asc = get_ascendant(BIRTH)
    
    print("Initializing Yoga Verifier...")
    db_path = os.path.abspath("tests/data/yogas_merged_comprehensive.json")
    verifier = YogaVerifier(db_path)
    
    print("Verifying Chart...")
    results = verifier.verify_chart(planets, asc)
    
    print(f"\n[RESULT] Detected {len(results)} Yogas:")
    for y in results:
        print(f"- {y['name']}")

if __name__ == "__main__":
    main()
