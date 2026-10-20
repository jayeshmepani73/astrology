import os
import sys

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from astrology.knowledge import HOUSES, PLANETS, ZODIAC_SIGNS


def test_knowledge_base():
    print("Verifying Astrological Knowledge Base...")

    # ---------------------------------------------------------
    # 1. Validate ZODIAC SIGNS (Expanded)
    # ---------------------------------------------------------
    print(f"\n[SIGNS] Count: {len(ZODIAC_SIGNS)}")
    assert len(ZODIAC_SIGNS) == 12, "Should be 12 signs"

    for s_id, s_data in ZODIAC_SIGNS.items():
        # Check Base Fields
        for key in ["name", "sanskrit_name", "ruler", "element", "nature"]:
            assert key in s_data, f"Sign {s_id} missing {key}"

        # Classical descriptions are grouped by tradition.
        assert "descriptive_traditions" in s_data, (
            f"Sign {s_id} missing descriptive_traditions"
        )
        desc = s_data["descriptive_traditions"]
        assert "bphs" in desc, f"Sign {s_id} descriptive_traditions missing BPHS"
        assert "nadi" in desc, f"Sign {s_id} descriptive_traditions missing Nadi"

        assert "attributes" in s_data, f"Sign {s_id} missing attributes"
        attrs = s_data["attributes"]
        assert "physical" in attrs, f"Sign {s_id} missing physical attributes"
        assert "psychological" in attrs, f"Sign {s_id} missing psychological attributes"
        assert "spiritual" in attrs, f"Sign {s_id} missing spiritual attributes"

        assert "destiny_patterns" in s_data, f"Sign {s_id} missing destiny_patterns"
        assert "planetary_nuances" in s_data, f"Sign {s_id} missing planetary_nuances"
        for key in ("exalted", "debilitated", "moolatrikona", "planetary_relations"):
            assert key in s_data["planetary_nuances"], (
                f"Sign {s_id} planetary_nuances missing '{key}'"
            )

    # Check Sagittarius Moolatrikona correction
    sagittarius = ZODIAC_SIGNS[8]
    assert sagittarius["planetary_nuances"]["moolatrikona"]["planet"] == "Jupiter", (
        "Sagittarius Moolatrikona should be Jupiter"
    )

    print("✅ Signs Structure Verified (Deep Check Passed)")

    # ---------------------------------------------------------
    # 2. Validate HOUSES (Expanded)
    # ---------------------------------------------------------
    print(f"\n[HOUSES] Count: {len(HOUSES)}")
    assert len(HOUSES) == 12, "Should be 12 houses"

    for h_id, h_data in HOUSES.items():
        # Check New Fields
        assert "significations" in h_data, f"House {h_id} missing significations"
        sigs = h_data["significations"]
        assert "physical" in sigs, f"House {h_id} missing physical significations"
        assert "spiritual" in sigs, f"House {h_id} missing spiritual significations"

        assert "bphs" in h_data["classical_perspectives"], (
            f"House {h_id} classical_perspectives missing BPHS"
        )
        assert "karmic_framework" in h_data, f"House {h_id} missing karmic_framework"
        assert "physiodynamics" in h_data, f"House {h_id} missing physiodynamics"
        assert "remedial_measures" in h_data, f"House {h_id} missing remedial_measures"

    print("✅ Houses Structure Verified (Deep Check Passed)")

    # ---------------------------------------------------------
    # 3. Validate PLANETS & UPAGRAHAS (Expanded)
    # ---------------------------------------------------------
    print(f"\n[PLANETS] Main Count: {len(PLANETS) - 1}")  # Minus Upagrahas key

    # Check Sun
    sun = PLANETS["Sun"]
    assert "psychological_profile" in sun, "Sun missing psychological_profile"
    assert "detailed_effects_by_dignity" in sun, (
        "Sun missing detailed_effects_by_dignity"
    )
    assert "spiritual_significance" in sun, "Sun missing spiritual_significance"
    assert "neutral_placement" in sun, "Sun missing neutral_placement"

    # Check that all planets have neutral_placement
    for p_name, p_val in PLANETS.items():
        if p_name != "Upagrahas":
            assert "neutral_placement" in p_val, f"{p_name} missing neutral_placement"

    # Check Upagrahas
    assert "Upagrahas" in PLANETS, "PLANETS dictionary missing 'Upagrahas' key"
    upas = PLANETS["Upagrahas"]
    print(f"[UPAGRAHAS] Count: {len(upas)}")
    assert len(upas) >= 11, "Should have at least 11 Upagrahas"

    mh = upas["Mandi"]
    assert "calculation" in mh, "Mandi missing calculation"
    assert "nature" in mh, "Mandi missing nature"

    print("✅ Planets & Upagrahas Structure Verified (Deep Check Passed)")

    # ---------------------------------------------------------
    # 4. Content Spot Checks
    # ---------------------------------------------------------
    print("\n[Content Sampling]")
    print(
        f" -> Aries Nadi Insight: {ZODIAC_SIGNS[0]['attributes']['spiritual'].get('nadi_insight')}"
    )
    print(
        f" -> 5th House Karma: {HOUSES[5]['karmic_framework'].get('prarabdha_karma')}"
    )
    print(f" -> Mandi Effects: {PLANETS['Upagrahas']['Mandi'].get('effects')}")

    print("\n✅ Verification COMPLETE. All checks passed.")


if __name__ == "__main__":
    test_knowledge_base()
