
import sys
import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../"))
sys.path.append(project_root)
sys.path.append(os.path.join(project_root, "tests/scripts/debug"))

from astrology.yogas.utils import (
    get_rashi_aspects, 
    get_house_lord, 
    is_vargottama,
    JAIMINI_RASHI_ASPECTS
)

def run_tests():
    print("--- Full Coverage Utils Verification ---")
    
    # 1. Jaimini Aspects
    # Aries (0) is Chara. Aspects Sthira (Fixed) signs: Leo(4), Scorpio(7), Aquarius(10).
    # (Adjacent Sthira Taurus(1) is excluded). correct.
    aries_aspects = get_rashi_aspects(0)
    print(f"Aries Aspects: {aries_aspects}")
    assert set(aries_aspects) == {4, 7, 10}
    
    # Gemini (2) is Dual. Aspects other Duals: Virgo(5), Sag(8), Pisces(11).
    gemini_aspects = get_rashi_aspects(2)
    print(f"Gemini Aspects: {gemini_aspects}")
    assert set(gemini_aspects) == {5, 8, 11}
    
    # 2. House Lord
    # Lagna Aries (0). 2nd House = Taurus (1). Lord = Venus.
    h2_lord = get_house_lord(2, 0)
    print(f"Lord of 2nd (Aries Lagna): {h2_lord}")
    assert h2_lord == "Venus"
    
    # Lagna Cancer (3). 9th House = Pisces (11). Lord = Jupiter.
    h9_lord = get_house_lord(9, 3)
    print(f"Lord of 9th (Cancer Lagna): {h9_lord}")
    assert h9_lord == "Jupiter"

    # 3. Vargottama
    # Case: Jup D1=Leo (4), D9=Leo (4) -> True
    d1 = {"Jupiter": 4*30 + 10}
    d9 = {"Jupiter": 4*30 + 15}
    v_status = is_vargottama("Jupiter", d1, d9)
    print(f"Vargottama (D1=Leo, D9=Leo): {v_status}")
    assert v_status == True
    
    # Case: Jup D1=Leo (4), D9=Virgo (5) -> False
    d9_diff = {"Jupiter": 5*30 + 5}
    v_status_bad = is_vargottama("Jupiter", d1, d9_diff)
    print(f"Vargottama (D1=Leo, D9=Virgo): {v_status_bad}")
    assert v_status_bad == False

if __name__ == "__main__":
    run_tests()
