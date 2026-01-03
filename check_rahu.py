import json

def check():
    try:
        with open("output/D1.json", "r") as f:
            data = json.load(f)
        
        for h in data["houses"]:
            for p in h["planetary_positions"]:
                if p["planet"] == "Rahu":
                    print(f"Rahu: {p['longitude']}")
                    return
        print("Rahu not found.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check()
