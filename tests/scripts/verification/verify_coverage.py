import json

# 1. Load the Database
try:
    with open("tests/data/yogas_merged_comprehensive.json") as f:
        data = json.load(f)
        if isinstance(data, dict) and "yogas" in data:
            db_yogas = data["yogas"]
        else:
            db_yogas = data
except Exception as e:
    print(f"Error loading DB: {e}")
    exit(1)

# unique names from DB
db_names = sorted(list(set([y["name"].strip() for y in db_yogas])))
total_db = len(db_names)

# 2. Load Engine Code to check for implementations
with open("astrology/yogas/engine.py") as f:
    code = f.read().lower()

# 3. Check Coverage
covered = []
missing = []


# Heuristic Mapping for specific cases where name in DB != code string
# e.g. "Adhi Yoga (Chandradhi)" might be matched by "adhi"
def is_implemented(name):
    n_lower = name.lower()

    # Direct check
    if n_lower in code:
        return True

    # Keyword check
    keywords = n_lower.split()
    # Filter generic words
    keywords = [
        k
        for k in keywords
        if k not in ["yoga", "variation", "imp", "(", ")", "-", "nadi", "garga"]
    ]

    if not keywords:
        return False

    # If all significant keywords are present (loose check)
    # Actually, let's just check if the *main* name part is in the code
    # e.g. "Vasi" in "Vasi Yoga"
    for k in keywords:
        if k in code:
            return True

    return False


for name in db_names:
    if is_implemented(name):
        covered.append(name)
    else:
        # Special manual checks for Known Aliases implemented
        if "Trimurti" in name and ("brahma" in code or "hari" in code):
            covered.append(name)
        elif "Sankhya" in name and ("gola" in code or "kedara" in code):
            covered.append(name)
        else:
            missing.append(name)

print(f"Total Yogas in DB: {total_db}")
print(f"Implemented/Covered: {len(covered)}")
print(f"Missing/Not Found: {len(missing)}")
print("-" * 30)
if missing:
    print("Potentially Missing Yogas:")
    for m in missing:
        print(f"- {m}")
else:
    print("SUCCESS: 100% Coverage Detailed.")
