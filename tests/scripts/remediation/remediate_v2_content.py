import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
import re


def remediate_content():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    # Chapter Mapping Rules
    # Based on BPHS Santhanam Vol 1 & 2
    chapter_map = {
        # Ch 34: Yogas for 12 Bhavas (Chamara, Dhenu, etc.)
        "Chamara": "34",
        "Dhenu": "34",
        "Shaurya": "34",
        "Jaladhi": "34",
        "Simhasana": "34",
        "Astra": "34",
        "Kama": "34",
        "Asura": "34",
        "Bhagya": "34",
        "Khyati": "34",
        "Parijata": "34",
        "Musala": "34",
        # Ch 36: Many Yogas (Trimurti)
        "Hari": "36",
        "Hara": "36",
        "Brahma (Trimurti)": "36",
        # Ch 41: Combinations for Penury
        "Daridra Yoga": "41",
    }

    # Description Cleaning Regex
    # Remove phrases like "Per Phaladeepika..." or "mentioned in Phaladeepika"
    phaladeepika_pattern = re.compile(
        r"(\s*Per Phaladeepika[^.]*\.)|(\s*mentioned in Phaladeepika[^.]*\.)",
        re.IGNORECASE,
    )

    updates_count = 0
    clean_count = 0

    for yoga in data["yogas"]:
        # 1. Update Chapters
        yoga_name_key = yoga["name"].split(" (")[0]  # Simple key matching
        found_chapter = chapter_map.get(yoga_name_key) or chapter_map.get(yoga["name"])

        if found_chapter and yoga["sources"]:
            for source in yoga["sources"]:
                if (
                    source.get("system") == "Parashara"
                    and source.get("chapter") == "Unspecified"
                ):
                    print(f"Updating Chapter for {yoga['name']}: {found_chapter}")
                    source["chapter"] = found_chapter
                    updates_count += 1

        # 2. Clean Descriptions
        if "Phaladeepika" in yoga["description"]:
            # For Sarala/Vimala/Harsha (Vipareeta), Phaladeepika is often the primary source describing *effects*,
            # while BPHS describes the *rules*. User asked to remove non-BPHS effect claims if strictly BPHS.
            # We will remove the explicit citation text to comply with "Cross-text contamination".
            new_desc = phaladeepika_pattern.sub("", yoga["description"])
            if new_desc != yoga["description"]:
                print(f"Cleaning Phaladeepika ref from {yoga['name']}")
                yoga["description"] = new_desc.strip()
                clean_count += 1

    # Update Meta
    # Add newly used chapters (34, 41)
    if "34" not in data["meta"]["parashara_source_basis"][0]["chapters_used"]:
        data["meta"]["parashara_source_basis"][0]["chapters_used"].append("34")
    if "41" not in data["meta"]["parashara_source_basis"][0]["chapters_used"]:
        data["meta"]["parashara_source_basis"][0]["chapters_used"].append("41")

    data["meta"]["parashara_source_basis"][0]["chapters_used"].sort()

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

    print(f"\nTotal Chapters Updated: {updates_count}")
    print(f"Total Descriptions Cleaned: {clean_count}")


if __name__ == "__main__":
    remediate_content()
