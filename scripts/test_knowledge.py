
import sys
import os
import json

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from astrology.knowledge import ZODIAC_SIGNS, HOUSES, PLANETS

def test_knowledge_base():
    print("Verifying Astrological Knowledge Base...")
    
    # Check Counts
    print(f"Signs Loaded: {len(ZODIAC_SIGNS)}")
    assert len(ZODIAC_SIGNS) == 12, "Should be 12 signs"
    
    print(f"Houses Loaded: {len(HOUSES)}")
    assert len(HOUSES) == 12, "Should be 12 houses"
    
    # Check Planets
    print(f"Planets Loaded: {len(PLANETS) - 1}") # Exclude Upagrahas key
    assert "Sun" in PLANETS
    assert "Ketu" in PLANETS
    
    # Deep Check - Aquarius Attributes (per User Example)
    aq = ZODIAC_SIGNS[10]
    print("\n[Deep Check] Aquarius (Kumbha):")
    print(f" - Ruler: {aq['ruler']}")
    print(f" - Element: {aq['element']}")
    print(f" - Nadi Environment: {aq['nadi_attributes']['environment']}")
    
    # Deep Check - 2nd House (per User Example)
    h2 = HOUSES[2]
    print("\n[Deep Check] 2nd House (Dhana):")
    print(f" - Significations: {h2['significations'][:3]}...")
    print(f" - Karaka: {h2['karaka']}")
    
    # Deep Check - Mercury (per User Example)
    mer = PLANETS["Mercury"]
    print("\n[Deep Check] Mercury (Budha):")
    print(f" - Karaka For: {mer['karakas'][:3]}...")
    print(f" - Retrograde Effect: {mer['retrograde_effects']}")
    print(f" - Combust Effect: {mer['combust_effects']}")
    
    print("\nVerifiction Passed! Knowledge base is accessible.")

if __name__ == "__main__":
    test_knowledge_base()
