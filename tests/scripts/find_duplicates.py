import json
from difflib import SequenceMatcher

with open('tests/data/yogas_merged_comprehensive.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

yogas = data['yogas']
n = len(yogas)
potential_duplicates = []

print(f"Scanning {n} yogas for duplicates...")

for i in range(n):
    for j in range(i + 1, n):
        y1 = yogas[i]
        y2 = yogas[j]
        
        # Name Similarity
        name1 = y1['name'].replace(' Yoga', '').replace('Yoga', '').strip().lower()
        name2 = y2['name'].replace(' Yoga', '').replace('Yoga', '').strip().lower()
        
        # Exact name match (ignoring 'Yoga')
        if name1 == name2:
            potential_duplicates.append((y1['name'], y2['name'], "Exact Name Match"))
            continue
            
        # High similarity
        ratio = SequenceMatcher(None, name1, name2).ratio()
        if ratio > 0.85:
            potential_duplicates.append((y1['name'], y2['name'], f"High Similarity ({ratio:.2f})"))
            continue
            
        # Alias overlap
        aliases1 = [a.lower() for a in y1.get('aliases', [])]
        aliases2 = [a.lower() for a in y2.get('aliases', [])]
        if set(aliases1) & set(aliases2):
            potential_duplicates.append((y1['name'], y2['name'], "Alias Overlap"))

if not potential_duplicates:
    print("No obvious duplicates found.")
else:
    print(f"Found {len(potential_duplicates)} potential duplicate pairs:")
    for pair in potential_duplicates:
        print(f" - {pair[0]} vs {pair[1]} [{pair[2]}]")
