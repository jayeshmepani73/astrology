import json

with open('tests/data/yogas_merged_comprehensive.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Fix specificity issues found in audit
updates = {
    'Asubha Yoga': {
        'rule': "Malefics occupying Lagna OR concentrated in Dusthanas (6/8/12) without benefic aspect."
    },
    'Subha Yoga': {
        'rule': "Natural Benefics (Jupiter/Venus/Mercury) in Lagna or Kendras (1/4/7/10)."
    },
    'Dainya Parivartana Yoga': {
        'rule': "Mutual Exchange of Signs between a Dusthana Lord (6/8/12) and a Kendra/Trikona Lord."
    },
    'Niska Yoga': {
        'rule': "Jupiter and Venus in 2nd House, OR 2nd Lord in 2nd House joined by benefics, OR Sun in Leo in 10th."
    },
    'Jaimini Rajayoga': {
        'rule': "Connection (Conjunction/Aspect) between Atmakaraka (AK) and Amoltyakaraka (AmK), Putrakaraka (PK), or Darakaraka (DK)."
    },
    # Cleaning up Sankhya rules to be purely technical (moving context to description if needed)
    'Kedara Yoga': {
        'rule': "All 7 classical planets occupy exactly 4 distinct signs (Rashis)."
    },
    'Veena Yoga': {
        'rule': "All 7 classical planets occupy exactly 7 distinct signs (Rashis)."
    },
    'Samudra Yoga': {
        'rule': "All 7 classical planets occupy 6 alternating houses (e.g. 2, 4, 6, 8, 10, 12)."
    },
    'Chakra Yoga': {
        'rule': "All 7 classical planets occupy 6 alternating houses (e.g. 1, 3, 5, 7, 9, 11)."
    },
    'Koota Yoga': {
        'rule': "All 7 classical planets occupy 7 consecutive houses."
    },
    'Sara Yoga': {
        'rule': "All 7 classical planets occupy 4 consecutive houses."
    },
    'Yupa Yoga': {
        'rule': "All 7 classical planets occupy 4 consecutive houses starting from Lagna."
    },
    # Polishing Trimurti rules
    'Hari (Trimurti)': {
        'rule': "Jupiter, Moon, Mercury in Kendras or Trikonas from each other."
    },
    'Brahma (Trimurti)': {
        'rule': "Jupiter, Venus, Mercury in Kendras or Trikonas from each other."
    }
}

updated_count = 0
for name, new_data in updates.items():
    for y in data['yogas']:
        if y['name'].lower() == name.lower():
            if 'rule' in new_data:
                y['rule'] = new_data['rule']
            if 'description' in new_data:
                y['description'] = new_data['description']
            print(f"Polished: {y['name']}")
            updated_count += 1
            break

# Save
with open('tests/data/yogas_merged_comprehensive.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"\n{updated_count} yogas polished for strict specificity!")
