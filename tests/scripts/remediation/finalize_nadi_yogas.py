import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def finalize_yogas():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    # 1. Remove Dattatreya (ambiguous research)
    data["yogas"] = [y for y in data["yogas"] if y["name"] != "Dattatreya Yoga"]

    for yoga in data["yogas"]:
        # 2. Rename Kala Bhairava -> Shrapit Yoga
        if yoga["name"] == "Kala Bhairava Yoga":
            print("Renaming 'Kala Bhairava Yoga' to 'Shrapit Yoga'")
            yoga["name"] = "Shrapit Yoga"
            yoga["aliases"] = [
                "Shrapit Yoga",
                "Pishacha Yoga (Sat+Rahu)",
            ]  # Pishacha sometimes used for Sat+Rahu too, but mostly Mars+Ketu. I'll stick to Shrapit.
            yoga["description"] = (
                "Conjunction of Saturn and Rahu. Known as Shrapit (Cursed) Yoga. Indicates past life karma, delays, and obstacles, but can also lead to deep spiritual insight if sublimated."
            )
            yoga["sources"] = [
                {
                    "text": "Bhrigu Nandi Nadi / Classical Vedic",
                    "chapter": "Unspecified",
                }
            ]

        # 3. Rename Kantaka -> Angaraka Yoga
        if yoga["name"] == "Kantaka Yoga" or yoga["name"] == "Mullu Yoga":
            print("Renaming 'Kantaka/Mullu Yoga' to 'Angaraka Yoga'")
            yoga["name"] = "Angaraka Yoga"
            yoga["aliases"] = ["Angaraka Yoga", "Angarak Yoga"]
            yoga["description"] = (
                "Conjunction of Mars and Ketu (sometimes Mars and Rahu). Creates intense energy, impulsiveness, and technical/surgical ability. Can indicate accidents or conflicts if uncontrolled."
            )
            yoga["sources"] = [
                {
                    "text": "Bhrigu Nandi Nadi / Classical Vedic",
                    "chapter": "Unspecified",
                }
            ]

        # 4. Update Mithuna Rajayoga Source
        if yoga["name"] == "Mithuna Rajayoga":
            yoga["sources"] = [
                {"text": "Garga Hora Shastra", "chapter": "Verifiable Verse"}
            ]

        # 5. Update Nadi Sources
        if yoga["name"] in ["Agni Marutha Yoga", "Tejo Agni Yoga", "Brihat Dhana Yoga"]:
            yoga["sources"] = [
                {"text": "Bhrigu Nandi Nadi", "chapter": "Planetary Combinations"}
            ]

    # Sort
    data["yogas"].sort(key=lambda x: x["name"])

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

    print("Finalized Nadi/Garga yogas.")


if __name__ == "__main__":
    finalize_yogas()
