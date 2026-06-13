import json
import sys
from pathlib import Path

# Add project root and debug config path to sys.path
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))
sys.path.append(str(ROOT / "tests" / "scripts" / "debug"))

from astrology.yogas.engine import YogaVerifier


def sexagesimal_to_decimal(s):
    # Format: "54\u00b0 31' 8.33\""
    parts = s.replace("\u00b0", "").replace("'", "").replace('"', "").split()
    deg = float(parts[0])
    min = float(parts[1]) if len(parts) > 1 else 0
    sec = float(parts[2]) if len(parts) > 2 else 0
    return deg + min / 60 + sec / 3600


def analyze():
    json_path = ROOT / "output" / "D1.json"
    db_path = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(json_path) as f:
        data = json.load(f)

    planets = {}
    asc_lon = 0

    for house in data["houses"]:
        for pos in house.get("planetary_positions", []):
            name = pos["planet"]
            lon = sexagesimal_to_decimal(pos["longitude"])
            if name == "Asc":
                asc_lon = lon
            else:
                planets[name] = lon

    verifier = YogaVerifier(yoga_db_path=db_path)
    # The JSON also includes D9 etc if necessary, but D1 is a good start.
    # The engine calculates D9 etc automatically if not provided.
    found_yogas = verifier.verify_chart(planets, asc_lon)

    print(f"--- Yogas detected for {data['chart']} ---")
    for yoga in found_yogas:
        print(f"[{yoga['name']}] - {yoga['system']}")
        # print(f"Description: {yoga['description'][:100]}...")


if __name__ == "__main__":
    analyze()
