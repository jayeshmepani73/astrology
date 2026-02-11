
import json
import math

# Load kb_signs.py
def load_kb_data():
    with open('/home/shreesoftech/projects/astrology/astrology/knowledge/researchs/chatgpt/kb_signs.py', 'r') as f:
        content = f.read()
        g_vars = {'math': math}
        exec(content, g_vars)
        return g_vars

# Load signs.py
def load_existing_data():
    with open('/home/shreesoftech/projects/astrology/astrology/knowledge/signs.py', 'r') as f:
        content = f.read()
        g_vars = {}
        exec(content, g_vars)
        return g_vars

def merge_signs():
    kb_vars = load_kb_data()
    existing_vars = load_existing_data()
    
    kb_signs = kb_vars.get('SIGNS', {})
    existing_signs = existing_vars.get('ZODIAC_SIGNS', {})
    
    for i in range(12):
        if i in existing_signs and i in kb_signs:
            e_s = existing_signs[i]
            k_s = kb_signs[i]
            
            # Merge BPHS data
            e_s['name_sa'] = k_s.get('name_sa')
            e_s['bphs_classification'] = k_s.get('classification')
            e_s['bphs_attributes'] = k_s.get('attributes')
            e_s['bphs_sources'] = k_s.get('sources')
            
    return existing_signs, kb_vars

if __name__ == "__main__":
    merged_signs, kb_vars = merge_signs()
    
    # Extract constants from kb_vars to add to file
    bphs_rasi_drishti = kb_vars.get('BPHS_RASI_DRISHTI_RULES', {})
    
    # Generate Output
    output = '"""\nAstrological Knowledge Base - Zodiac Signs (Rashis)\nSources:\n- BPHS (Brihat Parashara Hora Shastra) - Chapter 4 (Rashi descriptions)\n- Jaimini Sutras - Rashi Aspects & Argala\n- Garga Hora - Sign Attributes\n- Sage-Attributed Nadi Texts (Bhrigu, Agastya, Nandi) for physical/karmic details\n\nThis file contains an extremely detailed knowledge base for the 12 Zodiac Signs.\n"""\n\n'
    
    # Add the extracted constant
    output += f"BPHS_RASI_DRISHTI_RULES = {repr(bphs_rasi_drishti)}\n\n"
    
    output += "ZODIAC_SIGNS = {\n"
    for i in range(12):
        output += f"    {i}: " + repr(merged_signs[i]) + ",\n"
    output += "}\n"
    
    with open('/home/shreesoftech/projects/astrology/astrology/knowledge/signs.py', 'w') as f:
        f.write(output)
