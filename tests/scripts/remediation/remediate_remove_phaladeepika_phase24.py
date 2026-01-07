
import json

def remediate_remove_phaladeepika_phase24():
    filepath = '/home/shreesoftech/projects/astrology/tests/data/yogas_merged_comprehensive.json'
    
    with open(filepath, 'r') as f:
        data = json.load(f)
        
    original_count = len(data['yogas'])
    
    # Identify Phaladeepika yogas and decide action
    # Keep: Neechabhanga (BPHS Ch 41), Chandra Mangala (BPHS Ch 37)
    # Remove: Harsha, Sarala, Vimala, Kalanidhi, Mala (Phaladeepika specific names), Saraswati (Classic), Daridro Vipareethe
    
    kept_count = 0
    removed_names = []
    
    new_yogas = []
    
    for yoga in data['yogas']:
        sources = yoga.get('sources', [])
        is_phaladeepika = False
        for s in sources:
            if "Phaladeepika" in s.get('text', ''):
                is_phaladeepika = True
                break
        
        if is_phaladeepika:
            # Check exemption
            if "Neechabhanga" in yoga['name']:
                # Re-attribute to BPHS Ch 41
                yoga['sources'] = [{"text": "BPHS", "chapter": "41 (Raja Yogas)"}]
                new_yogas.append(yoga)
                kept_count += 1
                print(f"Re-attributed {yoga['name']} to BPHS Ch 41.")
            elif "Chandra Mangala" in yoga['name']:
                 # Re-attribute to BPHS Ch 37
                yoga['sources'] = [{"text": "BPHS", "chapter": "37 (Lunar Yogas)"}]
                new_yogas.append(yoga)
                kept_count += 1
                print(f"Re-attributed {yoga['name']} to BPHS Ch 37.")
            elif "Nadi" in yoga.get('system', ''):
                 # This should have been caught by my Saraswati Fix, but valid Nadi shouldn't be Phaladeepika sourced
                 # If it still has Phaladeepika source, it's an error or it's Saraswati (Classic).
                 # Index 125 Saraswati (Nadi) was fixed to BNN Part III. So it shouldn't trigger "is_phaladeepika" unless I missed it.
                 # Let's keep if System is Nadi.
                 new_yogas.append(yoga)
            else:
                # Remove
                removed_names.append(yoga['name'])
        else:
            new_yogas.append(yoga)
            
    data['yogas'] = new_yogas
    
    # Also remove Phaladeepika from text_metadata
    if 'text_metadata' in data and 'Phaladeepika' in data['text_metadata']:
        del data['text_metadata']['Phaladeepika']
        
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"\nPhase 24: Phaladeepika Removal Complete.")
    print(f"Removed: {removed_names}")
    print(f"Total Yogas: {len(data['yogas'])}")

if __name__ == "__main__":
    remediate_remove_phaladeepika_phase24()
