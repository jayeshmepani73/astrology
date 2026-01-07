
import json
import re
import os
import sys

# Ensure project root is in path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../"))
sys.path.append(project_root)

def analyze_coverage():
    path = os.path.join(project_root, "tests/data/yogas_merged_comprehensive.json")
    with open(path, 'r') as f:
        data = json.load(f)
        
    yogas = data.get("yogas", []) if isinstance(data, dict) else data
    
    keywords = {
        "Navamsa": 0, "D9": 0,
        "Drekkana": 0, "D3": 0,
        "Vargottama": 0,
        "Retrograde": 0,
        "Aspect": 0, "Aspected": 0,
        "Conjunction": 0, "Conjunct": 0,
        "Lord": 0, # Lord of X
        "Exchange": 0, "Parivartana": 0,
        "Exalted": 0, "Debilitated": 0,
        "Moolatrikona": 0,
        "Combust": 0,
        "Kendra": 0, "Trikona": 0, "Dusthana": 0,
        "Chara": 0, "Fixed": 0, "Mutable": 0, # Signs
        "Mobile": 0,
        "Benefic": 0, "Malefic": 0,
        "Sign": 0
    }
    
    missing_features_suspect = []
    
    print(f"Scanning {len(yogas)} Yoga Rules...\n")
    
    for y in yogas:
        rule = y.get("rule", "").lower()
        
        # Check keywords
        for k in keywords:
            if k.lower() in rule:
                keywords[k] += 1
                
        # Specific Missing Logic Checks
        if "rahu" in rule or "ketu" in rule:
            # check if Nodes handled
            pass
            
    # Report
    print("--- Concept Frequency ---")
    for k, v in sorted(keywords.items(), key=lambda x: x[1], reverse=True):
        if v > 0:
            print(f"{k}: {v}")
            
    print("\n--- Potential Gaps Analysis ---")
    
    # 1. Jaimini Aspects (Rashi Drishti)
    # If "Aspect" is high, we need to distinguish Graha vs Rashi drishti if Jaimini is involved.
    jaimini_count = sum(1 for y in yogas if y.get("system") == "Jaimini")
    print(f"Jaimini Yogas: {jaimini_count}")
    
    # 2. Varga Checks
    varga_mentions = keywords["Navamsa"] + keywords["D9"] + keywords["Vargottama"]
    print(f"Varga/Navamsa Mentions: {varga_mentions}")
    
    # 3. Retrograde
    print(f"Retrograde Mentions: {keywords['Retrograde']}")

if __name__ == "__main__":
    analyze_coverage()
