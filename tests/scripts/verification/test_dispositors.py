
import sys
import os

# Ensure project root is in path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../"))
sys.path.append(project_root)
sys.path.append(os.path.join(project_root, "tests/scripts/debug"))

from astrology.yogas.utils import get_dispositor_chain, is_conjunct

def run_tests():
    print("--- Dispositor Chain Logic Tests ---")
    
    # 1. Parivartana (Exchange)
    # Mars in Cancer (3), Moon in Aries (0)
    # Chain: Mars -> Moon -> Mars
    planets_pari = {
        "Mars": 3*30 + 10, # Cancer
        "Moon": 0*30 + 10, # Aries
        "Jupiter": 5*30 # Irrelevant
    }
    print("\nCase 1: Parivartana (Mars <-> Moon)")
    res = get_dispositor_chain("Mars", planets_pari)
    print(res)
    assert res["type"] == "Parivartana"
    # Chain: [{"planet": "Mars"...}, {"planet": "Moon"...}]
    assert res["chain"][0]["planet"] == "Mars"
    assert res["chain"][1]["planet"] == "Moon"
    
    # 2. Final Dispositor
    # Sun in Leo (Own/Final). Mars in Leo.
    # Mars -> Sun -> Sun (Ends)
    planets_final = {
        "Sun": 4*30 + 10, # Leo
        "Mars": 4*30 + 5  # Leo
    }
    print("\nCase 2: Final Dispositor (Mars -> Sun [Own])")
    res = get_dispositor_chain("Mars", planets_final)
    print(res)
    assert res["type"] == "Final"
    assert res["final_lord"] == "Sun"
    # Check Dignity
    assert res["chain"][0]["dignity"] == "Neutral" # Mars in Leo
    assert res["chain"][1]["dignity"] == "Moolatrikona" # Sun in Leo 10 deg -> MT
    
    # 3. Own Sign
    print("\nCase 3: Own Sign (Sun in Leo)")
    res = get_dispositor_chain("Sun", planets_final)
    print(res)
    assert res["type"] == "Final"
    assert res["chain"][0]["dignity"] == "Moolatrikona"
    
    # 4. Long Loop
    planets_loop = {
        "Sun": 7*30 + 10, # Scorpio (Lord Mars)
        "Mars": 8*30 + 10, # Sagittarius (Lord Jup)
        "Jupiter": 4*30 + 10 # Leo (Lord Sun)
    }
    print("\nCase 4: Long Loop (Sun->Mars->Jup->Sun)")
    res = get_dispositor_chain("Sun", planets_loop)
    print(res)
    assert res["type"] == "Loop"
    assert len(res["loop_planets"]) == 3
    
    # 5. Conjunction Strictness
    print("\nCase 5: Conjunction Strictness")
    # P1: 10 deg, P2: 25 deg (Diff 15) -> Conjunct by Sign, Not Strict
    p_wide = {
        "Sun": 10.0,
        "Moon": 25.0
    }
    conj_sign = is_conjunct("Sun", "Moon", p_wide, strict=False)
    conj_strict = is_conjunct("Sun", "Moon", p_wide, strict=True)
    print(f"Wide (15 deg): Sign={conj_sign}, Strict={conj_strict}")
    assert conj_sign == True
    assert conj_strict == False
    
    # P3: 10 deg, P4: 15 deg (Diff 5) -> Conjunct Both
    p_close = {
        "Sun": 10.0,
        "Moon": 15.0
    }
    conj_strict_close = is_conjunct("Sun", "Moon", p_close, strict=True)
    print(f"Close (5 deg): Strict={conj_strict_close}")
    assert conj_strict_close == True

if __name__ == "__main__":
    run_tests()
