import json
import os

def verify():
    path = "output/D1.json"
    if not os.path.exists(path):
        print("D1.json missing")
        return

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    positions = {}
    for h in data.get("houses", []):
        for p in h.get("planetary_positions", []):
            name = p.get("planet")
            positions[name] = {
                "sign": p.get("rashi"),
                "house": h.get("house"),
                "long": p.get("longitude")
            }
            
    print("--- Verification Results ---")
    keys = ["Gulika", "Mandi", "Pranapada"]
    for k in keys:
        if k in positions:
            print(f"{k}: House {positions[k]['house']} ({positions[k]['sign']})")
        else:
            print(f"{k}: NOT FOUND in D1")

if __name__ == "__main__":
    verify()
