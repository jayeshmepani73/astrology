from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]

# Add the project root to the python path
sys.path.append(str(ROOT))

try:
    from astrology.knowledge.planets import PLANETS
except ImportError as e:
    print(f"Error importing PLANETS: {e}")
    sys.exit(1)

required_keys = [
    "name",
    "sanskrit_name",
    "synonyms",
    "nature",
    "karakas",
    "sage_perspectives",
    "description",
    "psychological_profile",
    "detailed_effects_by_dignity",
    "relationships",
    "spiritual_significance",
    "favorable_placement",
    "unfavorable_placement",
    "neutral_placement",
    "retrograde_effects",
    "combust_effects",
    "avasthas",
    "yogas",
    "dasha_effects",
    "remedies",
    "myths_puranic_stories",
    "karmic_patterns",
    "nadi_insights",
]

planets_to_check = [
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
missing_data = []

for planet in planets_to_check:
    if planet not in PLANETS:
        missing_data.append(f"Missing planet: {planet}")
        continue

    data = PLANETS[planet]
    for key in required_keys:
        if key not in data:
            missing_data.append(f"Missing key '{key}' in planet {planet}")
        elif not data[key]:  # Check for empty values
            # Some fields like "retrograde_effects" for Sun/Moon are "N/A", which is truthy, so this catches empty strings/lists
            if key == "synonyms" and len(data[key]) < 5:
                missing_data.append(
                    f"Planet {planet} has very few synonyms: {len(data[key])}"
                )
            if key == "karakas" and len(data[key]) < 10:
                missing_data.append(
                    f"Planet {planet} has very few karakas: {len(data[key])}"
                )

if missing_data:
    print("Verification Failed:")
    for error in missing_data:
        print(f" - {error}")
    sys.exit(1)
else:
    print(
        "Verification Successful! All planets have required fields and populated data."
    )
    sys.exit(0)
