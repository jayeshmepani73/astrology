
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from astrology.divisional import (
    d5_panchamsa, d6_shasthamsa, d8_ashtamsa, d11_rudramsa,
    d72_ashta_navamsa, d81_nav_navamsa, d108_ashtottaramsa,
    d144_dwadasha_dwadashamsa, d150_nadi_amsha, d300_ardha_nadi_amsha
)

def test_charts():
    # Test Data: Use a simple position
    # Aries 10 deg -> Sign 0, Deg 10.
    lon_ar_10 = 10.0
    
    # D5: Aries(0) part 1 (6-12). 2nd Part.
    # Odd Table Part 2 -> Aquarius(10).
    print(f"D5 Ar 10: {d5_panchamsa(lon_ar_10)[0]} (Expected 10 Aqu)")
    
    # Taurus 10 deg -> Sign 1, Deg 10.
    lon_ta_10 = 40.0
    # D5 Ta 10: Even. Part 1 (6-12). 2nd Part.
    # Even Table Part 2 -> Virgo(5).
    print(f"D5 Ta 10: {d5_panchamsa(lon_ta_10)[0]} (Expected 5 Vir)")
    
    # D6: Ar 10. Part 2 (10-15). Wait, Part 0(0-5), 1(5-10), 2(10-15).
    # 10.0 exactly is boundary. usually float division 10/5=2. Part 2.
    # Odd sign -> From Aries. 0 + 2 = 2 (Gemini).
    print(f"D6 Ar 10: {d6_shasthamsa(lon_ar_10)[0]} (Expected 2 Gem)")
    
    # D8: Ar 10. Part 10 / 3.75 = 2.66 -> Part 2.
    # Movable -> From Aries. 0 + 2 = 2 (Gemini).
    print(f"D8 Ar 10: {d8_ashtamsa(lon_ar_10)[0]} (Expected 2 Gem)")
    
    # D11: Ar 10. Part 10 / (30/11 ~2.72) = 3.66 -> Part 3.
    # Start: Ari -> -0 = 0.
    # ds = 0 + 3 = 3 (Cancer).
    print(f"D11 Ar 10: {d11_rudramsa(lon_ar_10)[0]} (Expected 3 Can)")
    
    # D150: Ar 10. Part = 10 / 0.2 = 50.
    # Mov -> 50 % 12 = 2 (Gemini).
    print(f"D150 Ar 10: {d150_nadi_amsha(lon_ar_10)[0]} (Expected 2 Gem)")
    
    # D150 Fixed: Ta 10. Part 50.
    # Fix -> Reverse. (149 - 50) % 12 = 99 % 12 = 3 (Cancer).
    print(f"D150 Ta 10: {d150_nadi_amsha(lon_ta_10)[0]} (Expected 3 Can)")
    
    # D150 Dual: Gem 10.
    lon_ge_10 = 70.0
    # Dual -> Start 76. (75 + 50) = 125. 
    # 125 % 12 = 5 (Virgo).
    print(f"D150 Ge 10: {d150_nadi_amsha(lon_ge_10)[0]} (Expected 5 Vir)")

if __name__ == "__main__":
    test_charts()
