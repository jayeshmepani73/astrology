from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]


def final_audit_garga_phase11():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    # Names/Aliases to remove or check
    # 1. Arishta Yoga (Sun/Moon/Mars/Saturn in 6th) - Perplexity says ZERO evidence.
    # We renamed it to "Arishta Yoga (Garga - Sun/Moon/Mars/Sat 6th)" in Phase 10.
    # We will remove it now.

    # 2. Rajayoga (Mercury/Venus 6th) - Perplexity says "NOT IN GARGA".
    # Note: Phase 7 added it. Phase 11 says remove.

    to_remove_fuzzy = [
        "Sun/Moon/Mars/Sat",  # Arishta 6th
        "Mercury/Venus 6th",  # Rajayoga 6th
    ]

    len(data["yogas"])
    yogas_kept = []
    removed_count = 0

    for yoga in data["yogas"]:
        should_remove = False
        for term in to_remove_fuzzy:
            if term in yoga["name"]:
                # Double check distinct names to avoid accidents
                if "Mercury" in term and "Venus" in term and "6th" in yoga["name"]:
                    print(f"Removing Unverified: {yoga['name']}")
                    should_remove = True
                elif "Sun/Moon/Mars/Sat" in term:
                    print(f"Removing Unverified: {yoga['name']}")
                    should_remove = True

        if not should_remove:
            yogas_kept.append(yoga)
        else:
            removed_count += 1

    data["yogas"] = yogas_kept

    # Updates for "Authentic but Incomplete"
    updated_count = 0
    for yoga in data["yogas"]:
        # 1. Moon & Mercury in Gemini 9th
        if "Moon & Mercury in Gemini 9th" in yoga["name"]:
            yoga["description"] += (
                " (Note: Sutra 51 lists this as ONE of three conditions for Rajayoga, alongside Sun 10th Leo or Saturn 6th Libra)."
            )
            updated_count += 1

        # 2. Saturn 6th Libra
        if "Saturn 6th Libra" in yoga["name"]:
            yoga["description"] += (
                " (Note: Sutra 51 lists this as ONE of three conditions for Rajayoga)."
            )
            updated_count += 1

        # 3. Rahu/Moon 10th - Perplexity says Sutra 26 requires Mars+Mercury+Venus
        if "Rahu/Moon 10th" in yoga["name"]:
            print(f"Updating {yoga['name']} to require Mars+Mercury+Venus per Sutra 26")
            yoga["rule"] += " Must be in company of Mars, Mercury, and Venus."
            yoga["description"] += (
                " Sutra 26 specifies Rahu in 10th with Mars, Mercury, and Venus."
            )
            updated_count += 1

        # 4. Sun/Moon/Mars Conjunction - Perplexity says Sutra 63 requires Venus+Mercury in Pisces
        if "Sun/Moon/Mars" in yoga["name"]:
            print(f"Updating {yoga['name']} to require Ven+Mer in Pisces per Sutra 63")
            yoga["rule"] += " with Venus and Mercury in Pisces."
            yoga["description"] += (
                " Sutra 63: Venus & Mercury in Pisces, while Asc/2nd/3rd tenanted by Sun/Moon/Mars."
            )
            updated_count += 1

        # 5. Malefic in Angle - Fix interpretation
        if "Malefic in Angle" in yoga["name"]:
            print(f"Correcting logic for {yoga['name']}")
            yoga["name"] = "Arishta Bhanga (Benefic in Angle)"
            yoga["aliases"] = ["Garga Protection from Evil"]
            yoga["description"] = (
                "Sutra 18/72: If a BENEFIC planet occupies an Angle (Kendra), there are NO Arishtas (evils) and potentially Rajayoga. (Corrected from Malefic interpretation)."
            )
            yoga["rule"] = "Benefic planet in Kendra (Angle)."
            yoga["category"] = "Arishta Bhanga"  # Changing category
            updated_count += 1

    # Resort
    system_order = {"Parashara": 1, "Jaimini": 2, "Nadi": 3, "Garga Hora": 4}

    def sort_key(yoga):
        sys_name = yoga.get("system", "Unknown")
        sys_rank = system_order.get(sys_name, 99)
        name = yoga.get("name", "")
        return (sys_rank, sys_name, name)

    data["yogas"].sort(key=sort_key)

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

    print(f"\nPhase 11: Removed {removed_count} unverified yogas.")
    print(f"Updated {updated_count} yogas with Sutra-specific conditions.")
    print(f"Total Yogas: {len(data['yogas'])}")


if __name__ == "__main__":
    final_audit_garga_phase11()
