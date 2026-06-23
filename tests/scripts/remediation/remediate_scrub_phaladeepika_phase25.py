import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def remediate_scrub_phaladeepika_phase25():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    count = 0
    for yoga in data["yogas"]:
        # Scrub Description
        if "Phaladeepika" in yoga.get("description", ""):
            old = yoga["description"]
            new = (
                old.replace(", Phaladeepika, and Uttar Kalamrit", "")
                .replace("Phaladeepika", "Classical Texts")
                .replace("/Phaladeepika", "")
            )
            yoga["description"] = new
            if old != new:
                count += 1

        # Scrub Rule
        if "Phaladeepika" in yoga.get("rule", ""):
            old = yoga["rule"]
            new = old.replace("/Phaladeepika", "").replace("Phaladeepika", "")
            yoga["rule"] = new
            if old != new:
                count += 1

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

    print("\nPhase 25: Scrub Complete.")
    print(f"Updates made: {count}")


if __name__ == "__main__":
    remediate_scrub_phaladeepika_phase25()
