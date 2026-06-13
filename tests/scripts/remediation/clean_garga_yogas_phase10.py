from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]


def clean_garga_yogas_phase10():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    # Names to remove
    to_remove = ["Garga Daridra Yoga"]  # Confirmed BV Raman

    len(data["yogas"])

    # Filter removals
    data["yogas"] = [y for y in data["yogas"] if y["name"] not in to_remove]

    # Corrections
    updated_count = 0
    for yoga in data["yogas"]:
        # Fix Gemini 9th back to Garga Rule (Mercury + Moon) or remove if unsure.
        # Research says Garga specific rule is Moon + Mercury = Rajayoga.
        # Saravali says Mercury alone = Rajayoga.
        # User wants Garga. So we revert to Moon+Mercury and note the distinction.
        if "Mercury in Ninth in Gemini" in yoga[
            "name"
        ] or "Gemini Ninth Rajayoga" in str(yoga.get("aliases")):
            print(f"Reverting {yoga['name']} to strictly Garga (Moon+Mercury)")
            yoga["name"] = "Rajayoga (Garga - Moon & Mercury in Gemini 9th)"
            yoga["aliases"] = ["Garga Gemini Rajayoga (Moon+Mer)"]
            yoga["description"] = (
                "According to Garga Hora Shastra (Sutra 51), the specific conjunction of Moon and Mercury in the 9th house in Gemini forms a Rajayoga. (Note: Saravali attributes Rajayoga to Mercury alone, but Garga specifies the pair)."
            )
            yoga["rule"] = "Moon and Mercury in 9th house in Gemini."
            updated_count += 1

        # Dainya Yoga (4 Planets in 6th) - Research says 6th house focus is unique to Garga but "Dainya" term usually Parivartana.
        # Garga calls it "Arishta" or "Daridra" equivalent.
        # I will rename it to "Arishta/Dainya (Garga - Malefics in 6th)" to be precise and keep the verification note.
        if "Dainya Yoga (Garga - Sun/Moon/Mars/Sat 6th)" in yoga["name"]:
            print(f"Refining name for {yoga['name']}")
            yoga["name"] = "Arishta Yoga (Garga - Sun/Moon/Mars/Sat 6th)"
            yoga["aliases"] = ["Garga Malefic Combination in 6th"]
            yoga["description"] = (
                "A combination of Sun, Moon, Mars, and Saturn in the 6th house (or 6th/8th/12th focus). Indicates adversity or short life unless mitigated. Often termed 'Dainya' or 'Arishta' in extracts."
            )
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

    print(f"\nRemoved {len(to_remove)} misattributed yogas.")
    print(f"Updated {updated_count} descriptions/names.")
    print(f"Total Yogas: {len(data['yogas'])}")


if __name__ == "__main__":
    clean_garga_yogas_phase10()
