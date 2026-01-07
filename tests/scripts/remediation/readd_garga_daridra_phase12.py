
import json

def readd_garga_daridra_phase12():
    filepath = '/home/shreesoftech/projects/astrology/tests/data/yogas_merged_comprehensive.json'
    
    with open(filepath, 'r') as f:
        data = json.load(f)
    
    # Check if exists (it shouldn't, we removed it)
    existing_names = {y['name'] for y in data['yogas']}
    
    garga_daridra = {
      "name": "Garga Daridra Yoga",
      "category": "Arishta",
      "system": "Garga Hora",
      "description": "A specific combination for poverty described in Garga Hora. Leads to self-destruction of wealth. Occurs when malefic planets occupy Libra in a Kendra or the 2nd house.",
      "rule": "Malefic planets placed in Libra in a Kendra (1, 4, 7, 10) or in the 2nd house.",
      "aliases": [
        "Daridrya Yoga (Garga)"
      ],
      "sources": [
        {
          "text": "Garga Hora Shastra",
          "chapter": "Daridrya Yoga Section"
        }
      ],
      "cancellation_rules": [],
      "strength_conditions": []
    }
    
    if garga_daridra['name'] not in existing_names:
        print(f"Re-adding: {garga_daridra['name']}")
        data['yogas'].append(garga_daridra)
    else:
        print("Garga Daridra Yoga already exists (unexpected).")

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
    
    print(f"\nPhase 12: Re-integrated 1 yoga.")
    print(f"Total Yogas: {len(data['yogas'])}")

if __name__ == "__main__":
    readd_garga_daridra_phase12()
