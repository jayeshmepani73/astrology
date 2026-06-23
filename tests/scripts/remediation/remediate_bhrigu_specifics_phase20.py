import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def remediate_bhrigu_specifics_phase20():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    for yoga in data["yogas"]:
        if yoga["name"] == "Bhrigu-Mangala":
            yoga["sources"] = [
                {
                    "text": "Bhrigu Nandi Nadi",
                    "chapter": "Part II: Two Planet Combinations",
                }
            ]
            print("Fixed Bhrigu-Mangala to Part II.")

        # Standardize other Nadi pairs if needed
        if "Bhrigu Nandi Nadi" in yoga.get("sources", [{}])[0].get("text", ""):
            # Check if it's a 2-planet pair
            if "Pair" in yoga.get("category", "") or "Combination" in yoga.get(
                "name", ""
            ):
                # Angaraka (Mars-Rahu), Shrapit (Saturn-Rahu), etc
                if yoga["sources"][0]["chapter"] in ["General", "Combination"]:
                    yoga["sources"][0]["chapter"] = "Part II: Two Planet Combinations"

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

    print("\nPhase 20: Nadi Specifics Complete.")


if __name__ == "__main__":
    remediate_bhrigu_specifics_phase20()
