import json

with open('tests/data/yogas_merged_comprehensive.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"Total Yogas: {len(data['yogas'])}")
print("Potential Weak Yogas (candidates for re-enrichment):\n")

weak_count = 0
for y in data['yogas']:
    name = y['name']
    desc = y.get('description', '')
    rule = y.get('rule', '')
    
    reasons = []
    if len(desc) < 600:
        reasons.append(f"Short Description ({len(desc)} chars)")
    if len(rule) < 80:
        reasons.append(f"Short Rule ({len(rule)} chars)")
    if "Formation Logic" not in desc:
        reasons.append("Missing 'Formation Logic'")
    if "**Context**" not in desc and "**Context**:" not in desc:
        reasons.append("Missing 'Context'")
        
    if reasons:
        weak_count += 1
        print(f"{name}: {', '.join(reasons)}")

print(f"\nTotal Weak Candidates: {weak_count}")
