
import json

def add_jaimini_yogas_phase14():
    filepath = '/home/shreesoftech/projects/astrology/tests/data/yogas_merged_comprehensive.json'
    
    with open(filepath, 'r') as f:
        data = json.load(f)
    
    jaimini_additions = [
        {
            "name": "Jaimini Rajayoga (AK-AmK)",
            "category": "Raja",
            "system": "Jaimini",
            "description": "A powerful Jaimini Rajayoga formed by the conjunction or mutual aspect of the Atmakaraka (AK) and Amatyakaraka (AmK). Signifies high status and career success.",
            "rule": "Conjunction or mutual aspect between Atmakaraka (Soul / 1st highest degree) and Amatyakaraka (Career / 2nd highest degree).",
            "aliases": ["Jaimini Raja Yoga 1"],
            "sources": [{"text": "Jaimini Sutras", "chapter": "1"}]
        },
        {
            "name": "Jaimini Rajayoga (AK-PK)",
            "category": "Raja",
            "system": "Jaimini",
            "description": "A Jaimini Rajayoga formed by the Atmakaraka (AK) and Putrakaraka (PK). Indicates intellectual leadership, creativity, and capable children.",
            "rule": "Conjunction or mutual aspect between Atmakaraka and Putrakaraka (5th highest degree).",
            "aliases": ["Jaimini Raja Yoga 2"],
            "sources": [{"text": "Jaimini Sutras", "chapter": "1"}]
        },
        {
            "name": "Jaimini Rajayoga (AK-DK)",
            "category": "Raja",
            "system": "Jaimini",
            "description": "A Jaimini Rajayoga formed by the Atmakaraka (AK) and Darakaraka (DK). Signifies wealth and success through partnerships.",
            "rule": "Conjunction or mutual aspect between Atmakaraka and Darakaraka (Lowest degree).",
            "aliases": ["Jaimini Raja Yoga 3"],
            "sources": [{"text": "Jaimini Sutras", "chapter": "1"}]
        },
        {
            "name": "Jaimini Rajayoga (AmK-PK)",
            "category": "Raja",
            "system": "Jaimini",
            "description": "A Jaimini Rajayoga formed by the Amatyakaraka (AmK) and Putrakaraka (PK). Excellent for career, advising roles, and ministry.",
            "rule": "Conjunction or mutual aspect between Amatyakaraka (2nd highest) and Putrakaraka (5th highest).",
            "aliases": ["Jaimini Raja Yoga 4"],
            "sources": [{"text": "Jaimini Sutras", "chapter": "1"}]
        }
    ]
    
    for y in jaimini_additions:
        if not any(ex['name'] == y['name'] for ex in data['yogas']):
            data['yogas'].append(y)
            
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
    
    print(f"\nPhase 14: Added {len(jaimini_additions)} Jaimini yogas.")
    print(f"Total Yogas: {len(data['yogas'])}")

if __name__ == "__main__":
    add_jaimini_yogas_phase14()
