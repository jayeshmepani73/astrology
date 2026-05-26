import os
import re
import sys

sys.path.append(os.getcwd())

# Re-creation of update_houses_logic.py
HOUSE_LOGIC = {
    "Sun": {"fav": [1, 3, 5, 6, 9, 10, 11], "unf": [4, 7, 8, 12], "neu": [2]},
    "Moon": {"fav": [1, 2, 3, 4, 5, 9, 11], "unf": [6, 8, 12], "neu": [7, 10]},
    "Mars": {"fav": [1, 3, 6, 10, 11], "unf": [2, 4, 7, 8, 12], "neu": [5, 9]},
    "Mercury": {"fav": [1, 2, 4, 5, 9, 10, 11], "unf": [6, 8, 12], "neu": [3, 7]},
    "Jupiter": {"fav": [1, 2, 4, 5, 9, 10, 11], "unf": [6, 8, 12], "neu": [3, 7]},
    "Venus": {"fav": [1, 2, 3, 4, 5, 7, 9, 11, 12], "unf": [6], "neu": [8, 10]},
    "Saturn": {"fav": [3, 6, 7, 10, 11, 12], "unf": [1, 4, 5, 8, 9], "neu": [2]},
    "Rahu": {"fav": [3, 6, 10, 11], "unf": [1, 2, 4, 5, 7, 8, 9, 12], "neu": []},
    "Ketu": {"fav": [3, 6, 8, 11, 12], "unf": [1, 2, 4, 5, 7, 9, 10], "neu": []},
}


def get_house_planets(house_num):
    fav = []
    neu = []
    unf = []

    for planet, logic in HOUSE_LOGIC.items():
        if house_num in logic["fav"]:
            fav.append(planet)
        elif house_num in logic["unf"]:
            unf.append(planet)
        else:
            neu.append(planet)
    return fav, neu, unf


def update_houses_file():
    filepath = "astrology/knowledge/houses.py"
    with open(filepath) as f:
        lines = f.readlines()

    new_lines = []
    current_house = -1
    house_start = re.compile(r"^\s*(\d+):\s*\{")

    iterator = iter(lines)

    while True:
        try:
            line = next(iterator)
        except StopIteration:
            break

        match = house_start.match(line)
        if match:
            current_house = int(match.group(1))
            new_lines.append(line)
            continue

        if current_house != -1:
            clean_line = line.strip()

            if clean_line.startswith('"favorable_planets":') or clean_line.startswith(
                "'favorable_planets':"
            ):
                fav, neu, unf = get_house_planets(current_house)
                indent = line.split('"')[0] if '"' in line else line.split("'")[0]
                new_lines.append(
                    f'{indent}"favorable_planets": {str(fav)},\n'
                )  # usually comma

                if "]" not in line:
                    while True:
                        sub = next(iterator)
                        if "]" in sub:
                            break
                continue

            elif clean_line.startswith('"neutral_planets":') or clean_line.startswith(
                "'neutral_planets':"
            ):
                fav, neu, unf = get_house_planets(current_house)
                indent = line.split('"')[0] if '"' in line else line.split("'")[0]
                new_lines.append(f'{indent}"neutral_planets": {str(neu)},\n')
                if "]" not in line:
                    while True:
                        sub = next(iterator)
                        if "]" in sub:
                            break
                continue

            elif clean_line.startswith(
                '"unfavorable_planets":'
            ) or clean_line.startswith("'unfavorable_planets':"):
                fav, neu, unf = get_house_planets(current_house)
                indent = line.split('"')[0] if '"' in line else line.split("'")[0]
                new_lines.append(f'{indent}"unfavorable_planets": {str(unf)}\n')
                if "]" not in line:
                    while True:
                        sub = next(iterator)
                        if "]" in sub:
                            break
                continue

        new_lines.append(line)

    with open(filepath, "w") as f:
        f.writelines(new_lines)
    print("Updated houses.py")


if __name__ == "__main__":
    update_houses_file()
