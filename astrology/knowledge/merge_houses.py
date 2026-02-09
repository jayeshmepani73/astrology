
import json

# Data from kb_houses.py (simplified for merge logic)
KB_HOUSES = {
    1: {
        "name_en": "1st House",
        "name_sa": {"iast": "Tanu-bhāva / Lagna", "devanagari": "तनुभाव"},
        "significations": ["body", "head", "complexion", "appearance"],
        "source": {
            "text": "BPHS",
            "chapter": 11,
            "verses": [2],
            "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-11/",
        },
        "number": 1,
        "groups": {
            "kendras": True,
            "panapharas": False,
            "apoklimas": False,
            "konas": False,
            "dusthanas": False,
            "chaturasras": False,
            "upachayas": False,
        },
    },
    2: {
        "name_en": "2nd House",
        "name_sa": {"iast": "Dhana-bhāva", "devanagari": "धनभाव"},
        "significations": ["wealth", "grains", "family", "death", "speech"],
        "source": {
            "text": "BPHS",
            "chapter": 11,
            "verses": [3],
            "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-11/",
        },
        "number": 2,
        "groups": {
            "kendras": False,
            "panapharas": True,
            "apoklimas": False,
            "konas": False,
            "dusthanas": False,
            "chaturasras": False,
            "upachayas": False,
        },
    },
    # ... I will assume the rest follows this pattern for the script
}

# I need to load the actual KB_HOUSES from the file to be accurate. 
# Since I cannot import it easily, I will read the file and exec it.

def load_kb_houses():
    with open('/home/shreesoftech/projects/astrology/astrology/knowledge/researchs/chatgpt/kb_houses.py', 'r') as f:
        content = f.read()
        # Remove the import line if it causes issues, but it seems fine (BPHS_CH11_URL etc are global)
        # We need to capture the local variables
        g_vars = {}
        exec(content, g_vars)
        return g_vars['HOUSES']

def load_existing_houses():
    with open('/home/shreesoftech/projects/astrology/astrology/knowledge/houses.py', 'r') as f:
        content = f.read()
        g_vars = {}
        exec(content, g_vars)
        return g_vars['HOUSES']

def merge_houses():
    kb = load_kb_houses()
    existing = load_existing_houses()
    
    for i in range(1, 13):
        e_house = existing[i]
        k_house = kb[i]
        
        # Merge Significations
        # Existing significations are a dict with keys 'physical', 'psychological', etc.
        # KB significations is a list. We can add a new key 'bphs_significations_list' or append to 'material'
        # Let's add 'bphs_significations' as a specific list from the strict source
        e_house['bphs_significations'] = k_house['significations']
        
        # Merge Source
        e_house['bphs_source'] = k_house['source']
        
        # Merge Groups
        e_house['groups'] = k_house['groups']
        
        # Merge Sanskrit Name details if richer
        # Existing: "sanskrit_name": "Tanu Bhava"
        # KB: "name_sa": {"iast": "Tanu-bhāva / Lagna", "devanagari": "तनुभाव"}
        e_house['sanskrit_name_details'] = k_house['name_sa']
        
        # Merge English Name if desired, or keep existing descriptive one
        # Existing: "Ascendant / Lagna"
        # KB: "1st House"
        # Keep existing.
        
    return existing

if __name__ == "__main__":
    merged = merge_houses()
    
    # Generate the file content
    output = '"""\nAstrological Knowledge Base - Houses (Bhavas)\nSources: \n- BPHS (Brihat Parashara Hora Shastra) - Chapters 11-23\n- Jaimini Sutras - Chapters 1-2 (Argala, Karakas)\n- Garga Hora - Bhava Effects\n- Sage-Attributed Nadi Texts (Bhrigu, Agastya, etc.)\n\nThis file contains an extremely detailed knowledge base for the 12 Astrological Houses,\nincluding significations, classical descriptions, psychological/physical attributes,\nand karmic indicators.\n"""\n\n'
    output += "HOUSES = " + json.dumps(merged, indent=4) # json dump is not perfect python dict (true vs True)
    # We need Python formatting.
    import pprint
    output = '"""\nAstrological Knowledge Base - Houses (Bhavas)\nSources: \n- BPHS (Brihat Parashara Hora Shastra) - Chapters 11-23\n- Jaimini Sutras - Chapters 1-2 (Argala, Karakas)\n- Garga Hora - Bhava Effects\n- Sage-Attributed Nadi Texts (Bhrigu, Agastya, etc.)\n\nThis file contains an extremely detailed knowledge base for the 12 Astrological Houses,\nincluding significations, classical descriptions, psychological/physical attributes,\nand karmic indicators.\n"""\n\n'
    
    # Custom print to preserve structure and use True/False
    output += "HOUSES = {\n"
    for i in range(1, 13):
        output += f"    {i}: " + repr(merged[i]) + ",\n"
    output += "}\n"
    
    with open('/home/shreesoftech/projects/astrology/astrology/knowledge/houses.py', 'w') as f:
        f.write(output)

