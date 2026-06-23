import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def refine_garga():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    updated = False
    for yoga in data["yogas"]:
        if yoga["name"] == "Mithuna Rajayoga":
            print(f"Refining name for: {yoga['name']}")
            yoga["name"] = "Rajayoga (Moon & Mercury in Ninth house in Gemini)"
            yoga["aliases"] = ["Gemini Ninth Rajayoga"]
            yoga["description"] = (
                "According to Garga Hora Shastra, when the Moon and Mercury are both in the 9th house in Gemini at birth, this combination is considered a Rajayoga conferring honor, status, and auspicious outcomes."
            )
            yoga["rule"] = (
                "Moon and Mercury together in the 9th house in the sign of Gemini (as per traditional Garga Hora list of rajayogas)."
            )
            yoga["sources"] = [
                {
                    "text": "Garga Hora Shastra (compilation as quoted in available texts)",
                    "chapter": "Rajayoga combinations (traditional enumerated list, no verse numbering in available source)",
                }
            ]
            updated = True
            break

    if updated:
        # Resort
        data["yogas"].sort(key=lambda x: x["name"])
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)
        print("Garga entry refined successfully.")
    else:
        print("Mithuna Rajayoga entry not found.")


if __name__ == "__main__":
    refine_garga()
