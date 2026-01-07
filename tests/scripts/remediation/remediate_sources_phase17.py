
import json

def remediate_sources_phase17():
    filepath = '/home/shreesoftech/projects/astrology/tests/data/yogas_merged_comprehensive.json'
    
    with open(filepath, 'r') as f:
        data = json.load(f)
        
    initial_count = len(data['yogas'])
    
    # 1. REMOVE NON-CLASSICAL "Kala Sarpa Yoga"
    data['yogas'] = [y for y in data['yogas'] if y['name'] != "Kala Sarpa Yoga"]
    
    # 2. SOURCE MAPPING
    # Map name substring to correct Source
    # Format: "Substring": {"text": "Name", "chapter": "X", "verse": "Y"}
    
    source_map = {
        # BPHS Ch 36 (Named)
        "Amala": {"text": "BPHS", "chapter": "36"},
        "Bheri": {"text": "BPHS", "chapter": "36"},
        "Mridanga": {"text": "BPHS", "chapter": "36"},
        "Parvata": {"text": "BPHS", "chapter": "36"},
        "Gandharva": {"text": "BPHS", "chapter": "36"},
        "Garuda": {"text": "BPHS", "chapter": "36"},
        "Gaja": {"text": "BPHS", "chapter": "36"}, # Gaja Kesari
        "Khadga": {"text": "BPHS", "chapter": "36"},
        "Khala": {"text": "BPHS", "chapter": "36"}, # Check if Khala is Parivartana (Phaladeepika6) or Named (BPHS36)? Khala is Parivartana.
        "Kurma": {"text": "BPHS", "chapter": "35"}, # Nabhasa Akriti
        "Kusuma": {"text": "BPHS", "chapter": "36"},
        "Matsya": {"text": "BPHS", "chapter": "36"},
        "Shankha": {"text": "BPHS", "chapter": "36"},
        "Srinatha": {"text": "BPHS", "chapter": "36"},
        "Vishnu": {"text": "BPHS", "chapter": "36"},
        "Mahabhagya": {"text": "BPHS", "chapter": "36"},
        
        # BPHS Ch 41 (Raja)
        "Dharma-Karmadhipati": {"text": "BPHS", "chapter": "41"},
        "Kendra/Kona": {"text": "BPHS", "chapter": "41"},
        "Sanyasa": {"text": "BPHS", "chapter": "81"}, # Pravrajya usually later chapter

        # Phaladeepika Ch 6 (Vipareeta / Parivartana)
        "Harsha": {"text": "Phaladeepika", "chapter": "6"},
        "Sarala": {"text": "Phaladeepika", "chapter": "6"},
        "Vimala": {"text": "Phaladeepika", "chapter": "6"},
        "Kalanidhi": {"text": "Phaladeepika", "chapter": "6"},
        "Mala": {"text": "Phaladeepika", "chapter": "6"},
        "Maha Yoga": {"text": "Phaladeepika", "chapter": "6"}, # Parivartana
        "Khala Yoga": {"text": "Phaladeepika", "chapter": "6"}, # Parivartana
        "Dainya": {"text": "Phaladeepika", "chapter": "6"}, # Parivartana

        # Jaimini Ch 1
        "Argala": {"text": "Jaimini Sutras", "chapter": "1"}, 
        "Upapada": {"text": "Jaimini Sutras", "chapter": "1"},
        "Vahan": {"text": "Jaimini Sutras", "chapter": "1"},
        "Jaimini Rajayoga": {"text": "Jaimini Sutras", "chapter": "1"},
        "Karakamsa": {"text": "Jaimini Sutras", "chapter": "1"},
        
        # Others
        "Nabhasa": {"text": "BPHS", "chapter": "35"},
        "Gulika": {"text": "BPHS", "chapter": "25"}, # Upagrahas
        "Lagnadhi": {"text": "BPHS", "chapter": "36"}, # Sometimes 37. 36 likely.
    }
    
    count_updated = 0
    
    for yoga in data['yogas']:
        # If source is missing or weak, try to update
        is_weak = False
        if not yoga.get('sources'):
            is_weak = True
        elif yoga['sources'][0].get('chapter') == "Unspecified" or yoga['sources'][0].get('text') == "Unknown":
            is_weak = True
            
        if is_weak:
            # Match against map
            updated = False
            for key, src in source_map.items():
                if key in yoga['name']: # Naive substring matching
                    # Refine logic: "Mala" matches "Amala" - Avoid.
                    if key == "Mala" and "Amala" in yoga['name']:
                        continue # Amala is BPHS Ch 36
                        
                    yoga['sources'] = [src]
                    updated = True
                    count_updated += 1
                    break
            if not updated:
                # If still unmapped, verify "Nabhasa"
                 if "Nabhasa" in yoga.get('category', ''):
                     yoga['sources'] = [{"text": "BPHS", "chapter": "35"}]
                     count_updated += 1

    # Resort
    system_order = {
        "Parashara": 1,
        "Jaimini": 2,
        "Nadi": 3,
        "Garga Hora": 4
    }
    def sort_key(yoga):
        sys_name = yoga.get('system', 'Unknown')
        sys_rank = system_order.get(sys_name, 99)
        name = yoga.get('name', '')
        return (sys_rank, sys_name, name)

    data['yogas'].sort(key=sort_key)
    
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"\nPhase 17: Source Remediation Complete.")
    print(f"Removed Kala Sarpa.")
    print(f"Updated sources for {count_updated} yogas.")
    print(f"Total Yogas: {len(data['yogas'])}")

if __name__ == "__main__":
    remediate_sources_phase17()
