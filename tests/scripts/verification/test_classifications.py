
import sys
import os

# Ensure project root is in path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../"))
sys.path.append(project_root)
sys.path.append(os.path.join(project_root, "tests/scripts/debug"))

from astronomy.ephemeris import normalize
from astrology.yogas.utils import (
    get_moolatrikona_status, 
    check_kendra, check_trikona, check_upachaya, check_dusthana,
    check_panapara, check_apoklima, check_trishadaya, check_maraka,
    check_badhaka, check_purushartha,
    get_functional_nature
)

def test_moolatrikona():
    print("\n[Testing Moolatrikona]")
    
    # Sun: Leo 0-20
    # Case 1: In MT (Leo 15 deg = 4*30 + 15 = 135)
    sun_mt = 4*30 + 15
    res = get_moolatrikona_status("Sun", sun_mt)
    print(f"Sun at 15 Leo (MT range 0-20): {res} (Expected: True)")
    
    # Case 2: Out of MT (Leo 25 deg = 4*30 + 25 = 145)
    sun_mt_out = 4*30 + 25
    res = get_moolatrikona_status("Sun", sun_mt_out)
    print(f"Sun at 25 Leo (MT range 0-20): {res} (Expected: False)")
    
    # Moon: Taurus 4-20
    # Case 3: In MT (Taurus 10 deg)
    moon_mt = 1*30 + 10
    res = get_moolatrikona_status("Moon", moon_mt)
    print(f"Moon at 10 Taurus (MT range 3-30): {res} (Expected: True)")
    
    # Case 4: Moon at 25 Taurus (Old range 4-20 was False, New 3-30 is True)
    moon_mt_high = 1*30 + 25
    res = get_moolatrikona_status("Moon", moon_mt_high)
    print(f"Moon at 25 Taurus (MT range 3-30): {res} (Expected: True)")

def test_house_classification():
    print("\n[Testing House Classifications]")
    
    # Test House 11
    h = 11
    print(f"House {h}:")
    print(f"  Panapara: {check_panapara(h)}")
    print(f"  Upachaya: {check_upachaya(h)}")
    print(f"  Trishadaya: {check_trishadaya(h)}")
    print(f"  Purushartha: {check_purushartha(h)}")
    
    # Test Badhaka
    # Chara Lagna (0 = Aries) -> 11th Badhaka
    print(f"  Badhaka (Aries Lagna - Chara): {check_badhaka(h, 0)}")
    # Sthira Lagna (1 = Taurus) -> 9th Badhaka (11th False)
    print(f"  Badhaka (Taurus Lagna - Sthira): {check_badhaka(h, 1)}")

def test_functional_nature():
    print("\n[Testing Functional Nature]")
    
    # Ascendant: Taurus (1)
    # Saturn (Lord of 9 and 10) -> Yogakaraka
    nature = get_functional_nature("Saturn", 1)
    print(f"Saturn for Taurus Lagna (Rules 9, 10): {nature}")
    
    # Ascendant: Aries (0)
    # Jupiter (Rules 9 and 12) -> Trikona Lord (9) -> Benefic
    nature = get_functional_nature("Jupiter", 0)
    print(f"Jupiter for Aries Lagna (Rules 9, 12): {nature}")
    
    # Ascendant: Libra (6)
    # Jupiter (Rules 3 and 6) -> Trishadaya -> Malefic
    nature = get_functional_nature("Jupiter", 6)
    print(f"Jupiter for Libra Lagna (Rules 3, 6): {nature}")

def main():
    test_moolatrikona()
    test_house_classification()
    test_functional_nature()

if __name__ == "__main__":
    main()
