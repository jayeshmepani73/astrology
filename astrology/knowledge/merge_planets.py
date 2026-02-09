
import json
import math

# Load kb_planets.py
def load_kb_data():
    with open('/home/shreesoftech/projects/astrology/astrology/knowledge/researchs/chatgpt/kb_planets.py', 'r') as f:
        content = f.read()
        g_vars = {'math': math}
        exec(content, g_vars)
        return g_vars

# Load planets.py
def load_existing_data():
    with open('/home/shreesoftech/projects/astrology/astrology/knowledge/planets.py', 'r') as f:
        content = f.read()
        g_vars = {}
        exec(content, g_vars)
        return g_vars

def merge_planets():
    kb_vars = load_kb_data()
    existing_vars = load_existing_data()
    
    kb_planets = kb_vars.get('PLANETS', {})
    existing_planets = existing_vars.get('PLANETS', {}) # This might contain Upagrahas if executed fully
    
    # We want to access the raw dictionary of 9 planets, excluding Upagrahas if they were inserted
    # But in the file, UPAGRAHAS is separate. When we exec, PLANETS['Upagrahas'] will allow access.
    
    # 1. Merge Navagrahas
    for p_name in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]:
        if p_name in existing_planets:
            e_p = existing_planets[p_name]
            k_p = kb_planets.get(p_name, {})
            
            if k_p:
                # Merge structured BPHS data
                e_p['bphs_order'] = k_p.get('order_bphs')
                e_p['bphs_nature'] = {
                    'benefic_malefic': k_p.get('benefic_malefic'),
                    'gender': k_p.get('gender'),
                    'varna': k_p.get('varna'),
                    'guna': k_p.get('guna'),
                    'deity': k_p.get('deity'),
                }
                e_p['bphs_attributes'] = {
                    'tissue': k_p.get('tissue_lordship'),
                    'rasa': k_p.get('taste_rasa'),
                    'direction': k_p.get('direction'),
                    'metal_gem': k_p.get('metal_gem'),
                }
                e_p['bphs_physical'] = k_p.get('physical')
                e_p['bphs_sources'] = k_p.get('sources')
                e_p['name_sa'] = k_p.get('name_sa')

    # 2. Merge Upagrahas
    # Upagrahas in existing are in PLANETS['Upagrahas'] or existing_vars['UPAGRAHAS']
    existing_upagrahas = existing_vars.get('UPAGRAHAS', {})
    if not existing_upagrahas and 'Upagrahas' in existing_planets:
        existing_upagrahas = existing_planets['Upagrahas']
        
    kb_upagrahas = kb_vars.get('_SYSTEM', {}).get('upagrahas', {})
    
    # Flatten kb upagrahas
    kb_up_flat = {}
    if 'kala_vela' in kb_upagrahas:
        kb_up_flat.update(kb_upagrahas['kala_vela'])
    if 'non_luminous_upagrahas' in kb_upagrahas:
        kb_up_flat.update(kb_upagrahas['non_luminous_upagrahas'])
        
    for up_name, k_up in kb_up_flat.items():
        # Match names (handle case sensitivity or aliases if needed, but names look standard)
        if up_name in existing_upagrahas:
            e_up = existing_upagrahas[up_name]
            
            # Merge
            e_up['bphs_type'] = k_up.get('type')
            e_up['bphs_definition'] = k_up.get('definition')
            e_up['bphs_calculation'] = k_up.get('calculation')
            e_up['bphs_sources'] = k_up.get('sources')
            
            # If aliases exist, merge them
            if 'aliases' in k_up:
                current_aliases = set(e_up.get('aliases', []))
                current_aliases.update(k_up['aliases'])
                e_up['aliases'] = list(current_aliases)
                
    return existing_planets, existing_upagrahas

if __name__ == "__main__":
    merged_planets, merged_upagrahas = merge_planets()
    
    # Remove 'Upagrahas' key from merged_planets if it exists to avoid duplication in print
    if 'Upagrahas' in merged_planets:
        del merged_planets['Upagrahas']
    
    # Generate Output
    output = '"""\nAstrological Knowledge Base - Planets (Grahas) & Upagrahas\nSources:\n- BPHS (Brihat Parashara Hora Shastra) - Chapters 3 (Graha Swarupa), 25 (Upagrahas), 47 (Dashas)\n- Jaimini Sutras - Karakas, Argalas\n- Garga Hora - Planetary Effects\n- Phaladeepika - Chapter 2 (Grahas), Chapter 25 (Upagrahas)\n- Sage-Attributed Nadi Texts (Nadi Karakas)\n\nThis file contains an extremely detailed knowledge base for the 9 Navagrahas and\nthe 11 Primary Upagrahas (Sub-planets).\n"""\n\n'
    
    output += "PLANETS = {\n"
    for k, v in merged_planets.items():
        output += f'    "{k}": ' + repr(v) + ",\n"
    output += "}\n\n"
    
    output += "UPAGRAHAS = {\n"
    for k, v in merged_upagrahas.items():
        output += f'    "{k}": ' + repr(v) + ",\n"
    output += "}\n\n"
    
    output += 'PLANETS["Upagrahas"] = UPAGRAHAS\n'
    
    with open('/home/shreesoftech/projects/astrology/astrology/knowledge/planets.py', 'w') as f:
        f.write(output)
