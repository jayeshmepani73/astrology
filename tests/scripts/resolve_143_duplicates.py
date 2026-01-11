
import json

def resolve():
    path = 'tests/data/yogas_merged_comprehensive.json'
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    yogas = data['yogas']
    initial_count = len(yogas)
    print(f"Initial Count: {initial_count}")
    
    # Track removals
    to_remove = []
    
    # 1. KHADAGA -> KHADGA
    khadaga = next((y for y in yogas if y['name'] == 'Khadaga Yoga'), None)
    khadga = next((y for y in yogas if y['name'] == 'Khadga'), None)
    
    if khadaga and khadga:
        print("Merging Khadaga into Khadga...")
        if 'Khadaga Yoga' not in khadga.get('aliases', []):
            khadga.setdefault('aliases', []).append('Khadaga Yoga')
        to_remove.append(khadaga)
        
    # 2. VALLAKI -> VEENA
    vallaki = next((y for y in yogas if y['name'] == 'Vallaki'), None)
    veena = next((y for y in yogas if 'Veena' in y['name']), None) # Veena Yoga
    
    if vallaki and veena:
        print("Merging Vallaki into Veena...")
        if 'Vallaki' not in veena.get('aliases', []):
            veena.setdefault('aliases', []).append('Vallaki')
        if 'Vallaki Yoga' not in veena.get('aliases', []):
             veena.setdefault('aliases', []).append('Vallaki Yoga')
        to_remove.append(vallaki)

    # 3. RENAME SHOOLA / SOOLA
    shoola_nabhasa = next((y for y in yogas if y['name'] == 'Shoola Yoga'), None)
    soola_arishta = next((y for y in yogas if y['name'] == 'Soola'), None)
    
    if shoola_nabhasa:
        print("Renaming Shoola Yoga -> Shoola Yoga (Nabhasa)...")
        shoola_nabhasa['name'] = "Shoola Yoga (Nabhasa)"
        
    if soola_arishta:
        print("Renaming Soola -> Shoola Yoga (Arishta)...")
        soola_arishta['name'] = "Shoola Yoga (Arishta)"
        if 'Soola' not in soola_arishta.get('aliases', []):
            soola_arishta.setdefault('aliases', []).append('Soola')

    # 4. CLEAN SRIKANTHA ALIASES
    srikantha = next((y for y in yogas if 'Srikantha' in y['name']), None)
    if srikantha:
        aliases = srikantha.get('aliases', [])
        if "Hara Yoga" in aliases:
            print("Removing 'Hara Yoga' alias from Srikantha...")
            aliases.remove("Hara Yoga")
        if "Hara" in aliases:
             print("Removing 'Hara' alias from Srikantha...")
             aliases.remove("Hara")
        srikantha['aliases'] = aliases

    # 5. CORRECT VIRINCHI YOGA (Research Based)
    # Old Rule: 12th lord in Kendra/Trikona...
    # New Rule: Jupiter, Saturn, and 5th Lord in Kendra/Trikona...
    virinchi = next((y for y in yogas if 'Virinchi' in y['name']), None)
    if virinchi:
        print("Updating Virinchi Yoga definition...")
        virinchi['rule'] = "Jupiter, Saturn, and 5th Lord in Kendra/Trikona houses."
        virinchi['description'] = "Virinchi Yoga is a powerful yoga named after Lord Brahma (Virinchi). It forms when Jupiter, Saturn, and the 5th House Lord are all placed in Kendra (Angle) or Trikona (Trine) houses. **Effects**: The native is highly intelligent, fully absorbed in spiritual knowledge (Brahma Gnyana), virtuous, strictly adheres to principles, usually widely respected, and has good disciples. It confers a long life, control over senses, and spiritual luminosity."

    # EXECUTE REMOVALS
    for item in to_remove:
        if item in yogas:
            yogas.remove(item)
            
    print(f"Final Count: {len(yogas)}")
    
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    resolve()
