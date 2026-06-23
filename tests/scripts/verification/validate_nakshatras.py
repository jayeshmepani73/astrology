import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

# Add the project root to sys.path to ensure imports work if needed,
# though we are just importing the file directly.
sys.path.append(str(ROOT))

try:
    from astrology.knowledge.nakshatras import NAKSHATRAS

    print("Successfully imported NAKSHATRAS dictionary.")

    expected_fields = [
        "gender",
        "element",
        "quality",
        "direction",
        "body_part",
        "syllables",
        "yoni",
        "gana",
        "nadi",
        "caste",
        "purushartha",
        "guna",
        "animal",
        "bird",
        "tree",
    ]

    error_count = 0
    for key, data in NAKSHATRAS.items():
        if key == 28:
            continue  # Skip Abhijit for now

        nature = data.get("nature", {})
        name = data.get("name")

        missing = []
        for field in expected_fields:
            if field not in nature:
                missing.append(field)

        if missing:
            print(
                f"Error: Nakshatra {key} ({name}) is missing fields in 'nature': {missing}"
            )
            error_count += 1

        # Basic logical checks (can be expanded)
        if (
            "male" in nature.get("yoni", "").lower()
            and "female" in nature.get("gender", "").lower()
        ):
            pass  # This is actually common (e.g., Male Elephant yoni for Bharani which is Female gender), so we don't flag as error, just note.
            # print(f"Info: Nakshatra {key} ({name}) has disparate Yoni gender vs Nakshatra gender: {nature.get('yoni')} vs {nature.get('gender')}")

    if error_count == 0:
        print("All 27 Nakshatras have the required nature fields.")
    else:
        print(f"Found {error_count} Nakshatras with missing nature fields.")

except Exception as e:
    print(f"Failed to import or validate nakshatras.py: {e}")
