import json
import os
import math

# Reference from my-chart.md
# Format: "Deg Sign Min Sec" -> Convert to Decimal
# Signs: Ar=0, Ta=1, Ge=2, Cn=3, Le=4, Vi=5, Li=6, Sc=7, Sg=8, Cp=9, Aq=10, Pi=11
REF_DATA = {
    "Lagna":     (1, 24, 32, 5.08),  # 24 Ta 32' ...
    "Sun":       (4, 29, 49, 53.91), # 29 Le 49' ...
    "Moon":      (9, 5, 42, 46.98),  # 5 Cp 42' ...
    "Mars":      (4, 17, 40, 46.90),
    "Mercury":   (5, 19, 9, 58.09),
    "Jupiter":   (3, 15, 43, 31.65),
    "Venus":     (6, 12, 32, 47.83),
    "Saturn":    (2, 4, 39, 8.85),
    "Rahu":      (1, 18, 46, 50.11), # Mean Node aligned
    "Ketu":      (7, 18, 46, 50.11),
    "Gulika":        (11, 29, 10, 1.11),
    "Mandi":         (0, 13, 7, 35.91),
    "Pranapada":     (2, 6, 30, 10.27),
    # Aprakasha
    "Dhuma":         (9, 13, 9, 53.91),  # 13 Cp ...
    "Vyatipata":     (2, 16, 50, 6.09),  # 16 Ge ...
    "Parivesha":     (8, 16, 50, 6.09),  # 16 Sg ...
    "Indrachapa":    (3, 13, 9, 53.91),  # 13 Cn ...
    "Upaketu":       (3, 29, 49, 53.91), # 29 Cn ...
    # Time-based (Missing in current code)
    "Kaala":         (2, 0, 27, 37.06),  # 0 Ge ...
    "Mrityu":        (3, 10, 9, 50.44),  # 10 Cn ...
    "Artha Prahara": (3, 29, 48, 21.83), # 29 Cn ...
    "Yama Ghantaka": (4, 19, 54, 56.15)  # 19 Le ...
}

KEYS_MAP = {
    "Lagna": "Asc",
    "Sun": "Sun",
    "Moon": "Moon",
    "Mars": "Mars",
    "Mercury": "Mercury",
    "Jupiter": "Jupiter",
    "Venus": "Venus",
    "Saturn": "Saturn",
    "Rahu": "Rahu",
    "Ketu": "Ketu",
    "Gulika": "Gulika",
    "Mandi": "Mandi",
    "Pranapada": "Pranapada Lagna",
    "Dhuma": "Dhuma",
    "Vyatipata": "Vyatipata",
    "Parivesha": "Parivesha",
    "Indrachapa": "Indrachapa",
    "Upaketu": "Upaketu",
    "Kaala": "Kaala",
    "Mrityu": "Mrityu",
    "Artha Prahara": "Artha Prahara",
    "Yama Ghantaka": "Yama Ghantaka"
}

SIGNS_MAP = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", 
    "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"
]

def dms_to_dec(sign_idx, d, m, s):
    return (sign_idx * 30) + d + (m/60) + (s/3600)

def verify():
    path = "output/D1.json"
    if not os.path.exists(path):
        print("D1.json missing")
        return

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Flatten D1 data
    d1_vals = {}
    for h in data.get("houses", []):
        for p in h.get("planetary_positions", []):
            name = p.get("planet")
            lon = p.get("longitude") # String "345° 51' 56.05\"" usually? 
            # Wait, export sends float to to_dms?
            # to_dms returns string.
            # D1.json longitude assumes string?
            # Actually export stores string representation.
            # But wait, logic stores "degree" (in sign) and "longitude" (total?).
            # Let's check format. "longitude": "24 Ta 32' 05.08\"" ??
            # `to_dms` output is "D° M' S"". 
            # Ah, `divisional` export uses absolute longitude for calculations but exports formatted string.
            # Let's rely on parsing the string or better, finding if raw values exist.
            # They don't in JSON.
            d1_vals[name] = {
                "str": lon,
                "sign": p.get("rashi"),
                "nak": p.get("nakshatra"),
                "pada": p.get("pada")
            }

    print(f"{'Body':<10} | {'Ref Sign':<10} | {'Calc Sign':<10} | {'Match'}")
    print("-" * 50)
    
    for ref_name, ref_tuple in REF_DATA.items():
        ref_sign_id, d, m, s = ref_tuple
        ref_sign = SIGNS_MAP[ref_sign_id]
        ref_abs = dms_to_dec(ref_sign_id, d, m, s)
        
        calc_name = KEYS_MAP.get(ref_name)
        calc_data = d1_vals.get(calc_name)
        
        if not calc_data:
            print(f"{ref_name:<10} | {ref_sign:<10} | {'MISSING':<10} | FAIL")
            continue
            
        calc_sign = calc_data.get("sign")
        calc_str = calc_data.get("str", "N/A")
        
        if calc_sign is None:
             print(f"{ref_name:<10} | {ref_sign:<10} | {'None':<10} | FAIL (Sign Missing, Data: {calc_str})")
             continue
             
        match = "OK" if calc_sign == ref_sign else "MISMATCH"
        print(f"{ref_name:<10} | {ref_sign:<10} | {calc_sign:<10} | {match} ({calc_str})")

if __name__ == "__main__":
    verify()
