
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from astrology.sudarshana import get_sudarshana_chakra
from astrology.kp_fortuna import calculate_fortuna
from astrology.tajika.tripataki import calculate_tripataki_vedha
from astrology.argala import calculate_argala
from astrology.dasha.drig import calculate_drig_dasha
from astrology.constants import D60_DEITIES

def test_phase7_features():
    print("=== Testing Phase 7 Features ===")
    
    # Mock Data
    planet_positions = {
        "Sun": 10.0,      # Aries 10
        "Moon": 40.0,     # Taurus 10
        "Mars": 280.0,    # Capricorn 10 (Exalted)
        "Mercury": 350.0, # Pisces 20
        "Jupiter": 95.0,  # Cancer 5 (Exalted)
        "Venus": 355.0,   # Pisces 25 (Exalted)
        "Saturn": 20.0,   # Aries 20 (Debilitated)
        "Rahu": 60.0,     # Gemini 0
        "Ketu": 240.0     # Sagittarius 0
    }
    asc_lon = 0.0 # Aries Ascendant
    asc_sign = 0
    
    # 1. Sudarshana Chakra
    print("\n[1] Sudarshana Chakra")
    sc = get_sudarshana_chakra(asc_lon, planet_positions)
    print(f"Lagna Chart Ring: House 1 Occupants: {sc['Lagna_Chart'][1]}")
    print(f"Moon Chart Ring: House 1 (Taurus): {sc['Moon_Chart'][1]}")
    # Verify: Moon is in Tau. Mars in Cap (9th from Tau). 
    assert "Moon" in sc['Moon_Chart'][1], "Moon should be in House 1 of Moon Chart"
    
    # 2. KP Fortuna
    print("\n[2] KP Fortuna")
    # Asc(0) + Moon(40) - Sun(10) = 30 (Taurus 0)
    fortuna = calculate_fortuna(asc_lon, planet_positions["Sun"], planet_positions["Moon"])
    print(f"Fortuna Longitude: {fortuna}")
    assert abs(fortuna - 30.0) < 0.1, f"Expected 30.0, got {fortuna}"
    
    # 3. Tri-Pataki Chakra
    print("\n[3] Tri-Pataki Chakra")
    # Birth 2000, Curr 2026. Age = 27.
    birth_year = 2000
    curr_year = 2026
    # Natal Sign Indices
    natal_pos_idx = {k: int(v/30) for k, v in planet_positions.items()}
    # Annual Lagna: Let's assume Aries (0)
    tp = calculate_tripataki_vedha(birth_year, curr_year, natal_pos_idx, 0)
    print(f"Points: {tp['Points']}")
    print(f"Vedha on Lagna: {tp['Vedha_on_Lagna']}")
    
    # 4. Argala (With Ketu Check)
    print("\n[4] Argala")
    # House Map
    house_map = {}
    for p, lon in planet_positions.items():
        s = int(lon / 30)
        if s not in house_map: house_map[s] = []
        house_map[s].append(p)
        
    # Standard Argala for Aries (0)
    # 2nd (Tau) has Moon. 4th (Can) has Jup. 11th (Aq) Empty.
    arg = calculate_argala(house_map, 0)
    print(f"Argala on Aries: {arg['Argala']}")
    assert 2 in arg['Argala'], "House 2 should provide Argala"
    
    # Ketu Exception Argala
    # Ketu in Sag (8). Check Argala for Sag.
    # Should use Reverse.
    # Standard 2nd from Sag is Cap (Mars). 
    # Reverse 2nd means 12th (Scorpio)?
    # Is it? "Argala from a sign occupied by Ketu... reckoning is reverse".
    # Usually means "Houses ... reckoned in reverse".
    # 2nd Reverse = 12th Forward = Scorpio.
    # 4th Reverse = 10th Forward = Virgo.
    # 11th Reverse = 3rd Forward = Aquarius.
    
    # Our code: `calculate_argala(..., 8)` should detect Ketu in 8 and switch to reverse.
    k_arg = calculate_argala(house_map, 8) # Sagittarius
    print(f"Argala on Sagittarius (Ketu): {k_arg['Argala']}")
    # If standard: 2nd=Cap(Mars). 4th=Pis(Mer,Ven).
    # If reverse: 2nd=Scp(Empty). 4th=Vir(Empty). 11th=Aq(Empty).
    # Wait, Mars is in Cap(9). Sag is 8.
    # Reverse 2nd (Scorpio) Empty.
    # Reverse 4th (Virgo) Empty.
    # Reverse 11th (Aquarius) Empty.
    # So if code works, we should see NO Argala from Mars (which is in standard 2nd).
    has_mars = False
    for h, planets in k_arg['Argala'].items():
        if "Mars" in planets: has_mars = True
    print(f"Does Mars (in 2nd Forward) cause Argala? {has_mars}")
    assert not has_mars, "Mars in 2nd Forward should NOT cause Argala if Ketu reverses reckoning."
    
    # 5. Drig Dasha
    print("\n[5] Drig Dasha")
    # Aries Lagna.
    # 9th: Sagittarius. 10th: Capricorn. 11th: Aquarius.
    # Sequence starts 9th.
    dashas = calculate_drig_dasha(0, planet_positions)
    print(f"First 3 Dashas: {[d['sign'] for d in dashas[:3]]}")
    # Root 1: Sag. Aspects: Gem, Vir, Pis.
    # So first 4 signs should be Sag, Gem, Vir, Pis (sorted aspects).
    # Let's check logic implementation.
    expected_order = [8] # Sag
    # Gem(2), Vir(5), Pis(11). Sorted Aspects: 2, 5, 11
    expected_order.extend([2, 5, 11])
    
    calc_order = [d['sign'] for d in dashas[:4]]
    print(f"Calculated: {calc_order}")
    print(f"Expected: {expected_order}")
    assert calc_order == expected_order, "Drig Dasha sequence mismatch"
    
    # 6. D60 Constant Check
    print("\n[6] D60 Deities")
    print(f"Total D60 Deities: {len(D60_DEITIES)}")
    assert len(D60_DEITIES) == 60, "D60 list must have 60 items"
    
    print("\nAll Phase 7 Tests Passed!")

if __name__ == "__main__":
    test_phase7_features()
