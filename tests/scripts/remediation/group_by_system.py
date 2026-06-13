from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]


def group_by_system():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    # helper for sorting order
    # We want a specific order of systems maybe? or just alphabetical?
    # Usually: Parashara (Base), Jaimini, Nadi, Garga

    system_order = {"Parashara": 1, "Jaimini": 2, "Nadi": 3, "Garga Hora": 4}

    def sort_key(yoga):
        sys_name = yoga.get("system", "Unknown")
        # specific order or 99 if unknown
        sys_rank = system_order.get(sys_name, 99)
        name = yoga.get("name", "")
        return (sys_rank, sys_name, name)

    data["yogas"].sort(key=sort_key)

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

    print(
        "Yogas grouped by System (Parashara -> Jaimini -> Nadi -> Garga) and then Name."
    )


if __name__ == "__main__":
    group_by_system()
