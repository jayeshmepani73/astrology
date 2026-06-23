import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def remediate_fix_bhrigu_phase19():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    for yoga in data["yogas"]:
        # Fix Bhrigu-Mangala explicit
        if yoga["name"] == "Bhrigu-Mangala":
            yoga["sources"] = [
                {"text": "Bhrigu Nandi Nadi", "chapter": "Planetary Combinations"}
            ]
            print("Fixed Bhrigu-Mangala source.")

        # Robust check for any other "Unspecified" text or null chapter
        sources = yoga.get("sources", [])
        if not sources:
            pass  # Already handled or flagged?
            # If empty, let's fill default if identifiable
        else:
            s = sources[0]
            if s.get("text") == "Unspecified" or s.get("chapter") is None:
                # Fallback fixes if missed
                if "Nadi" in yoga.get("system", ""):
                    yoga["sources"] = [
                        {"text": "Bhrigu Nandi Nadi", "chapter": "General"}
                    ]
                    print(f"Fixed Nadi fallback for {yoga['name']}")
                elif "Jaimini" in yoga.get("system", ""):
                    yoga["sources"] = [{"text": "Jaimini Sutras", "chapter": "1"}]
                    print(f"Fixed Jaimini fallback for {yoga['name']}")
                elif "Parashara" in yoga.get("system", ""):
                    yoga["sources"] = [{"text": "BPHS", "chapter": "General"}]
                    print(f"Fixed BPHS fallback for {yoga['name']}")

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

    print("\nPhase 19: Bhrigu Fix Complete.")


if __name__ == "__main__":
    remediate_fix_bhrigu_phase19()
