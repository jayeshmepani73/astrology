from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]


def remediate_final_deep_fix_phase21():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    planets = [
        "Sun",
        "Moon",
        "Mars",
        "Mercury",
        "Jupiter",
        "Venus",
        "Saturn",
        "Rahu",
        "Ketu",
    ]

    for yoga in data["yogas"]:
        name = yoga["name"]

        # 1. Nadi Fixes (Bhrigu Nandi Nadi)
        if "Nadi" in yoga.get("system", "") or "Bhrigu" in name:
            rule = yoga.get("rule", "")
            # Count planets in rule
            count = 0
            for p in planets:
                if p in rule:
                    count += 1

            # Determine Part
            part = "Part II: Two Planet Combinations"  # Default
            if count == 3:
                part = "Part III: Three Planet Combinations"
            elif count >= 4:
                part = "Part IV: Four Planet Combinations"

            # Update source
            # Only update if text is Bhrigu or Unspecified or Nadi-like
            src = yoga.get("sources", [{}])[0]
            if (
                "Bhrigu" in src.get("text", "")
                or "Unspecified" in src.get("text", "")
                or "Nadi" in src.get("text", "")
            ):
                yoga["sources"] = [{"text": "Bhrigu Nandi Nadi", "chapter": part}]
                # Print update
                print(f"Updated {name} to {part} (Rule: {rule})")

        # 2. Asubha Fix
        if name == "Asubha Yoga":
            yoga["sources"] = [{"text": "BPHS", "chapter": "13 (Effects of 1st House)"}]

        # 3. Rajalakshana Fix
        if name == "Rajalakshana":
            yoga["sources"] = [{"text": "Jataka Parijata", "chapter": "7 (Raja Yogas)"}]

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

    print("\nPhase 21: Deep Research Fix Complete.")


if __name__ == "__main__":
    remediate_final_deep_fix_phase21()
