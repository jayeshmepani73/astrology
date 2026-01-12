import json

with open('tests/data/yogas_merged_comprehensive.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Fix specificity PASS 2 - Addressing remaining items from user list
updates = {
    # Sankhya Yogas - removing "some" or "associated" vagueness
    'Chakra Yoga': {
        'rule': "All 7 classical planets occupy 6 alternating houses starting from Lagna (1, 3, 5, 7, 9, 11). Rule: 7 Planets in 6 Odd Houses."
    },
    'Samudra Yoga': {
        'rule': "All 7 classical planets occupy 6 alternating houses starting from 2nd (2, 4, 6, 8, 10, 12). Rule: 7 Planets in 6 Even Houses."
    },
    
    # Specific Conjunctions - Explicitly stating 'Conjunction' or 'Same Sign'
    'Angaraka Yoga': {
        'rule': "Mars and Rahu in Conjunction (occupying the same sign)."
    },
    'Shrapit Yoga': {
        'rule': "Saturn and Rahu in Conjunction (occupying the same sign)."
    },
    'Prasiddhi Yoga': {
        'rule': "Jupiter and Sun in Conjunction (occupying the same sign)."
    },
    'Sanjeevani Yoga': {
        'rule': "Jupiter and Venus in Conjunction (occupying the same sign)."
    },
    'Guru Gangadhara Yoga': {
        'rule': "Saturn, Moon, and Jupiter in Conjunction or Mutual Trines (1-5-9 relationship)."
    },
    'Agni Marutha Yoga': {
        'rule': "Mars and Saturn in Conjunction (Same Sign) or Mutual Aspect."
    },
    'Tejo Agni Yoga': {
        'rule': "Sun and Mars in Conjunction (Same Sign) or Mutual Aspect."
    },
    'Bhrigu-Mangala': {
        'rule': "Venus and Mars in Conjunction (Same Sign) or Mutual Aspect."
    },
    'Chandra Mangala Yoga': {
        'rule': "Moon and Mars in Conjunction (Same Sign) or Mutual Aspect."
    },

    # Jaimini specific
    'Jaimini Rajayoga (AK-DK)': {
        'rule': "Connection (Conjunction or Aspect) between Atmakaraka (AK) and Darakaraka (DK)."
    },
    
    # Ensuring Garga specificity
    'Arishta Yoga (Garga - Mars/Jupiter Exchange)': {
        'rule': "Mars in Sagittarius/Pisces AND Jupiter in Aries/Scorpio (Mutual Exchange of Signs)."
    },
    'Dhana Yoga (Garga - Jupiter/Saturn/Mercury)': {
        'rule': "Jupiter in Own Sign (Sagittarius/Pisces) AND Conjunct Saturn AND Conjunct Mercury."
    },
    'Rajayoga (Garga - Venus/Jupiter/Moon Pisces)': {
        'rule': "Venus + Jupiter + Moon all conjunct in Pisces."
    }
}

updated_count = 0
for name, new_data in updates.items():
    found = False
    for y in data['yogas']:
        if y['name'].lower() == name.lower():
            if 'rule' in new_data:
                y['rule'] = new_data['rule']
            # Only update description if needed, but mainly rule was the complaint
            print(f"Refined: {y['name']}")
            updated_count += 1
            found = True
            break
            
    if not found:
        print(f"Warning: Could not find {name}")

# Save
with open('tests/data/yogas_merged_comprehensive.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"\n{updated_count} yogas refined in Pass 2!")
