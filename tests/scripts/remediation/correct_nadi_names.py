from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]


def correct_names():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    modified = False
    for yoga in data["yogas"]:
        if yoga["name"] == "Mullu Yoga":
            print("Renaming 'Mullu Yoga' to 'Kantaka Yoga'")
            yoga["name"] = "Kantaka Yoga"
            yoga["description"] = (
                "Known as 'Mullu Yoga' in Tamil Nadi texts, this corresponds to 'Kantaka Yoga' (Thorn Yoga) in Sanskrit. Indicates sharpness, precision, surgical skill, but also potential for injuries or obstacles."
            )
            if "Mullu Yoga" not in yoga["aliases"]:
                yoga["aliases"].append("Mullu Yoga")
            modified = True

    # Sort again by name
    data["yogas"].sort(key=lambda x: x["name"])

    if modified:
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)
        print("Successfully renamed Mullu Yoga to Kantaka Yoga.")
    else:
        print("Mullu Yoga not found or already renamed.")


if __name__ == "__main__":
    correct_names()
