
import sys
import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../"))
sys.path.append(project_root)
sys.path.append(os.path.join(project_root, "tests/scripts/debug"))

from astrology.yogas.utils import (
    get_dispositor_chain, 
    get_nakshatra_lord,
    get_dispositor
)

def run_tests():
    print("--- Advanced Dispositor & System Tests ---")
    
    # 1. Nakshatra Support
    # 0 Deg Aries = Ashwini (Ketu).
    l0 = get_nakshatra_lord(0.0)
    print(f"0 Aries Lord: {l0}")
    assert l0 == "Ketu"
    
    # 13.333 Deg Aries = End of Ashwini. 13.4 -> Bharani (Venus)
    l1 = get_nakshatra_lord(14.0)
    print(f"14 Aries Lord: {l1}")
    assert l1 == "Venus"
    
    # 2. System Specific Dispositor
    # Planet in Aries (0).
    # Parashari -> Mars.
    # Nadi (if in Ashwini) -> Ketu.
    p_data = {"TestPlanet": 5.0} # 5 deg Aries (Ashwini)
    
    disp_para = get_dispositor("TestPlanet", p_data, system="parashari")
    disp_nadi = get_dispositor("TestPlanet", p_data, system="nadi")
    
    print(f"Parashari Disp: {disp_para}")
    print(f"Nadi Disp: {disp_nadi}")
    
    assert disp_para == "Mars"
    assert disp_nadi == "Ketu"
    
    # 3. Advanced Chain Logic (Parivartana Loop)
    # A->B->A
    # Mars in Cancer (Moon), Moon in Aries (Mars)
    chains_pari = {
        "Mars": 3*30 + 10,
        "Moon": 0*30 + 10
    }
    # Trace from Mars
    res = get_dispositor_chain("Mars", chains_pari)
    print("\nParivartana Chain:")
    print(res)
    assert res["type"] == "Parivartana"
    
    # 4. Long Loop (A->B->C->A)
    # Sun(Leo Lord) in Scorp -> Jup(Scorp Lord?? No Mars) -> Sun
    # Sun in Scorpio (Mars), Mars in Sag (Jup), Jup in Leo (Sun)
    chains_loop = {
        "Sun": 7*30 + 10,
        "Mars": 8*30 + 10,
        "Jupiter": 4*30 + 10
    }
    res_loop = get_dispositor_chain("Sun", chains_loop)
    print("\nLong Loop Chain:")
    print(res_loop)
    assert res_loop["type"] == "Loop"
    assert len(res_loop["loop_planets"]) == 3

    # 5. Jaimini Node Logic check
    # Planet in Aquarius (10). Jaimini -> Rahu (test rule)
    p_aqua = {"P1": 10*30 + 5}
    disp_jai = get_dispositor("P1", p_aqua, system="jaimini")
    print(f"\nJaimini Disp for Aquarius: {disp_jai}")
    assert disp_jai == "Rahu"

if __name__ == "__main__":
    run_tests()
