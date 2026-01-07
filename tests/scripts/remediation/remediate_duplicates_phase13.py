
import json

def remediate_duplicates_phase13():
    filepath = '/home/shreesoftech/projects/astrology/tests/data/yogas_merged_comprehensive.json'
    
    with open(filepath, 'r') as f:
        data = json.load(f)
    
    # 1. FIX VASUMATI
    # Find old "Vasumathi" (long desc) and new "Vasumati Yoga" (short desc)
    vasumathi_old = next((y for y in data['yogas'] if y['name'] == "Vasumathi"), None)
    vasumati_new = next((y for y in data['yogas'] if y['name'] == "Vasumati Yoga"), None)
    
    if vasumathi_old and vasumati_new:
        print("Merging Vasumati entries...")
        # Update Old with New's strictly canonical name and source, keep Old's description
        vasumathi_old['name'] = "Vasumati Yoga"
        vasumathi_old['aliases'] = ["Vasumathi", "Vasumati", "Trayeeshwari Yoga"]
        vasumathi_old['sources'] = vasumati_new['sources'] # Use the clean BPHS source
        # Remove New
        data['yogas'] = [y for y in data['yogas'] if y['name'] != "Vasumati Yoga"]
    
    # 2. DISTINGUISH TRIMURTI (Brahma/Hari/Hara vs Virinchi/Srinatha/Srikantha)
    # Rename existing generic "Brahma/Hara/Hari" to specific variant if different rules
    for yoga in data['yogas']:
        if yoga['name'] == "Brahma Yoga" and "Virinchi" not in yoga['description']:
            yoga['name'] = "Brahma Yoga (Variant)"
            yoga['description'] += " (Distinct from Virinchi Yoga)."
        if yoga['name'] == "Hara Yoga" and "Srikantha" not in yoga['description']:
            yoga['name'] = "Hara Yoga (Variant)"
            yoga['description'] += " (Distinct from Srikantha Yoga)."
        if yoga['name'] == "Hari Yoga" and "Srinatha" not in yoga['description']:
            yoga['name'] = "Hari Yoga (Variant)"
            yoga['description'] += " (Distinct from Srinatha Yoga)."
            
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
    
    print(f"\nPhase 13 Cleanup: Fixed duplicates.")
    print(f"Total Yogas: {len(data['yogas'])}")

if __name__ == "__main__":
    remediate_duplicates_phase13()
