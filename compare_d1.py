import json
import os

def normalize(d):
    return d % 360

def to_dms(deg):
    d = int(deg)
    m = int((deg - d) * 60)
    s = round((deg - d - m/60) * 3600, 2)
    return f"{d}° {m}' {s}\""

def compare():
    path = "output/D1.json"
    if not os.path.exists(path):
        print("D1.json not found.")
        return

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    print("--- D1.json Analysis ---")
    asc = None
    planets = {}
    
    # Extract Planets
    for h in data.get("houses", []):
        for p in h.get("planets", []):
            name = p.get("planet")
            lon = p.get("longitude") # If present
            # If logic uses standardized output, longitude might be in a different key or inferred.
            # D1.json structure from prior steps puts data in "planets" list inside house?
            # Let's inspect known structure.
            # Based on previous output, D1.json has lists of houses.
            if name:
                planets[name] = lon

    # If simple list separate
    # Actually current D1.json likely matches generic export. Let's look for known keys.
    # We will print everything found.
    
    # Reloading to inspect structure raw if needed, but let's assume it has 'houses'
    # And check 'bodies' if available. 
    # Actually, main.py constructs `all_bodies_d1`.
    
    # Let's just print the raw bodies if available
    # Or iterate houses.
    
    print(json.dumps(data, indent=2))

if __name__ == "__main__":
    compare()
