import sys
import os

# Ensure project root is in path
sys.path.append(os.getcwd())

from astrology.yogas.utils import is_enemy_sign, check_yoga_condition, get_node_sign_quality_bphs, get_planetary_relationship, PARASHARA_RELATIONSHIPS

def test_utils():
    print("Testing BPHS Utils...")
    
    # 1. Test Asymmetric Enmity: Sun in Capricorn
    # Host: Saturn (9). Saturn's view of Sun: Enemy?
    # PARASHARA_RELATIONSHIPS['Saturn']['enemies'] -> ['Sun', 'Moon', 'Mars']
    # So is_enemy_sign('Sun', 9) should be True.
    res = is_enemy_sign('Sun', 9)
    print(f"Sun in Capricorn (Host Saturn hates Sun): is_enemy_sign? {res} (Expected: True)")
    assert res == True, "Sun in Capricorn should be Enemy Sign"

    # 2. Test Symmetric/Neutral: Moon in Capricorn
    # Host: Saturn (9). Saturn's view of Moon: Enemy?
    # PARASHARA_RELATIONSHIPS['Saturn']['enemies'] -> ['Sun', 'Moon', 'Mars']. Yes.
    res = is_enemy_sign('Moon', 9)
    print(f"Moon in Capricorn (Host Saturn hates Moon): is_enemy_sign? {res} (Expected: True)")
    assert res == True, "Moon in Capricorn should be Enemy Sign"
    
    # Wait, reverse check? Saturn in Cancer (3). Host Moon.
    # Moon's view of Saturn: Neutral.
    # So is_enemy_sign('Saturn', 3) should be False (Neutral).
    res = is_enemy_sign('Saturn', 3)
    print(f"Saturn in Cancer (Host Moon is neutral to Saturn): is_enemy_sign? {res} (Expected: False)")
    assert res == False, "Saturn in Cancer should be Neutral Sign"

    # 3. Test Mars-Ketu update
    # Host: Mars (0 - Aries). Guest: Ketu.
    # Mars view of Ketu: Friend (Updated).
    # So is_enemy_sign('Ketu', 0) should be False.
    res = is_enemy_sign('Ketu', 0)
    print(f"Ketu in Aries (Host Mars friends Ketu): is_enemy_sign? {res} (Expected: False)")
    assert res == False, "Ketu in Aries should be Friend Sign"
    
    # 4. Test Node Dignities (BPHS)
    # Rahu in Taurus (1) -> Exalted
    qual = get_node_sign_quality_bphs('Rahu', 1)
    print(f"Rahu in Taurus: {qual} (Expected: Exalted)")
    assert qual == "Exalted"
    
    # Ketu in Scorpio (7) -> Exalted
    qual = get_node_sign_quality_bphs('Ketu', 7)
    print(f"Ketu in Scorpio: {qual} (Expected: Exalted)") # or Own/Exalted, logic returns Exalted first
    assert qual == "Exalted"
    
    # Rahu in Scorpio (7) -> Debilitated
    qual = get_node_sign_quality_bphs('Rahu', 7)
    print(f"Rahu in Scorpio: {qual} (Expected: Debilitated)")
    assert qual == "Debilitated"

    print("\n✅ All logic checks passed!")

if __name__ == "__main__":
    test_utils()
