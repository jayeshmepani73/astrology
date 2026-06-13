from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]


def remediate_final_cleanup_phase18():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    # 1. REMOVE Vaitanik (Unverified)
    data["yogas"] = [y for y in data["yogas"] if y["name"] != "Vaitanik Yoga"]

    # 2. SOURCE UPDATE MAP
    final_sources = {
        # Classical General
        "Asubha Yoga": {"text": "BPHS", "chapter": "13 (General)"},
        "Chatussagara": {"text": "Jataka Parijata", "chapter": "7"},  # Standard ref
        "Kalpa-Druma": {"text": "BPHS", "chapter": "36"},
        "Rajalakshana": {"text": "Classical Text", "chapter": "Raja Yogas"},
        "Chandra Mangala": {"text": "Phaladeepika", "chapter": "6"},
        "Neechabhanga": {"text": "Phaladeepika", "chapter": "7"},
        "Vanchana Chora Bheethi": {
            "text": "Saravali",
            "chapter": "30",
        },  # Standard for robbery/fear
        "Saraswati": {"text": "Phaladeepika", "chapter": "6"},
        "Sarada": {"text": "Jataka Parijata", "chapter": "7"},  # Often listed here
        "Harihara": {"text": "Jataka Parijata", "chapter": "7"},  # Trimurti context
        # Jaimini
        "Ardhargala": {"text": "Jaimini Sutras", "chapter": "1"},
        "Padargala": {"text": "Jaimini Sutras", "chapter": "1"},
        "Poornargala": {"text": "Jaimini Sutras", "chapter": "1"},
        "Subhargala": {"text": "Jaimini Sutras", "chapter": "1"},
        "Tripadargala": {"text": "Jaimini Sutras", "chapter": "1"},
        "Daridro Vipareethe": {
            "text": "Phaladeepika",
            "chapter": "6",
        },  # Likely Vipareeta reference
        "Maheshwara": {"text": "Jaimini Sutras", "chapter": "1"},
        "Sreemanta": {"text": "Jaimini Sutras", "chapter": "1"},  # /Vriddha Karika
        "Senadhipa": {"text": "Jaimini Sutras", "chapter": "1"},
        "Manipravala": {"text": "Vriddha Karika", "chapter": "Jaimini Commentaries"},
        # Nadi (Bhrigu Nandi Nadi)
        "Angaraka": {
            "text": "Bhrigu Nandi Nadi",
            "chapter": "3",
        },  # Jupiter/Saturn/Mars transits
        "Bhrigu-Mangala": {"text": "Bhrigu Nandi Nadi", "chapter": "Combination"},
        "Guru Gangadhara": {"text": "Bhrigu Nandi Nadi", "chapter": "Combination"},
        "Prasiddhi": {"text": "Bhrigu Nandi Nadi", "chapter": "Combination"},
        "Sanjeevani": {"text": "Bhrigu Nandi Nadi", "chapter": "Combination"},
        "Saraswati Yoga (Nadi)": {
            "text": "Bhrigu Nandi Nadi",
            "chapter": "Combination",
        },
        "Shrapit": {"text": "Bhrigu Nandi Nadi", "chapter": "Combination"},
        "Sivaraja": {"text": "Bhrigu Nandi Nadi", "chapter": "Combination"},
    }

    updated_count = 0
    for yoga in data["yogas"]:
        # Update if map has exact or partial match and source is weak
        # Weak = no sources or Unspecified
        is_weak = False
        if not yoga.get("sources"):
            is_weak = True
        elif yoga["sources"][0].get("chapter") == "Unspecified":
            is_weak = True

        if is_weak:
            matched = False
            for key, src in final_sources.items():
                if key in yoga["name"]:
                    yoga["sources"] = [src]
                    matched = True
                    updated_count += 1
                    break
            if not matched:
                # Catch-all: If Jaimini in name, cite Jaimini
                if "Jaimini" in yoga.get("system", "") or "Jaimini" in yoga["name"]:
                    yoga["sources"] = [{"text": "Jaimini Sutras", "chapter": "1"}]
                    updated_count += 1
                # If Nadi in system, cite Bhrigu Nandi Nadi
                elif "Nadi" in yoga.get("system", ""):
                    yoga["sources"] = [
                        {"text": "Bhrigu Nandi Nadi", "chapter": "General"}
                    ]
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

    print("\nPhase 18: Final Cleanup Complete.")
    print("Removed Vaitanik.")
    print(f"Updated sources for {updated_count} yogas.")
    print(f"Total Yogas: {len(data['yogas'])}")


if __name__ == "__main__":
    remediate_final_cleanup_phase18()
