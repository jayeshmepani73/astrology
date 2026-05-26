import json


def merge_vcb():
    path = "tests/data/yogas_merged_comprehensive.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    # Definitive Merged Definition
    # Integrating Sarvartha Chintamani (Lagna Lord) + General Classical (Gulika)
    # Acknowledging Moon's role in 'Fear' as Context.
    vcb = {
        "name": "Vanchana Chora Bheethi",
        "rule": "Primary: Lagna Lord associated with Rahu, Saturn, or Ketu. Secondary: Malefic in Lagna with Gulika in Trikona (5/9); OR Gulika associated with Kendra/Trikona Lords.",
        "description": "Vanchana Chora Bheethi Yoga ('Fear of Deception and Theft') is a specific Arishta Yoga defined in **Sarvartha Chintamani** (2/76) and other texts. **Formation Logic**: It forms primarily when the Self (Lagna Lord) is besieged by agents of deception (Rahu), fear (Saturn), or loss (Ketu). Additional classical variations involve **Gulika** (the son of Saturn, indicating toxicity) generally affecting the Lagna or House Lords. **Effects**: The native suffers from constant suspicion, deep-seated insecurity, fear of theft, and likelihood of being swindled or betrayed by trusted people. **Context**: While general afflictions to the Moon (Mind) in 6/8/12 can cause fear, this specific yoga indicates a karmic predisposition to *material and relational deception*.",
        "aliases": ["Vanchana Chora Bheethi Yoga", "Vanchana Chora Bhiti"],
        "sources": [
            {"text": "Sarvartha Chintamani", "chapter": "2/76"},
            {"text": "Classical Tradition"},
        ],
    }

    found = False
    for i, y in enumerate(data["yogas"]):
        if "Vanchana" in y["name"]:
            data["yogas"][i] = vcb  # Replace strictly
            print(f"MERGED/UPDATED: {y['name']}")
            found = True
            break  # Assuming only one entry exists after dedupe

    if found:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    else:
        print("Vanchana Chora Bheethi NOT FOUND to update.")


if __name__ == "__main__":
    merge_vcb()
