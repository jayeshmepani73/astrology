from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]


def remediate_verify_saraswati_phase23():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    for yoga in data["yogas"]:
        if yoga["name"] == "Saraswati Yoga (Nadi)":
            # Fix Source
            yoga["sources"] = [
                {
                    "text": "Bhrigu Nandi Nadi",
                    "chapter": "Part III: Three Planet Combinations",
                }
            ]
            print("Fixed Saraswati Yoga (Nadi) source to BNN Part III.")

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

    print("\nPhase 23: Discrepancy Fix Complete.")


if __name__ == "__main__":
    remediate_verify_saraswati_phase23()
