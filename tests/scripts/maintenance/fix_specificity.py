import json

with open('tests/data/yogas_merged_comprehensive.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Reverting/Fixing specificity for Garga yogas
updates = {
    'Dhana Yoga (Garga - Saturn/Mars/Moon/Sun)': {
        'description': "Dhana Yoga (Saturn/Mars/Moon/Sun) from Garga Hora is a highly specific wealth combination. **Formation Logic**: Saturn must be in Aquarius; Mars must be in Capricorn; Moon must be in Aries; and Sun must be in the 2nd house. This describes a specific powerful chart configuration. **Effects per Garga Hora**: The native inherits paternal wealth or accumulates significant self-earned wealth; prosperity through authority and land; financial stability. **Context**: Garga Hora often defines yogas with specific sign placements - this one combines Saturn (Moolatrikona), Mars (Exalted), and Moon in a friendly martial sign to create a specific wealth vortex.",
        'rule': "Saturn in Aquarius; Mars in Capricorn; Moon in Aries; Sun in 2nd house. Strict sign/house specific formation per Garga Hora."
    },
    'Dhana Yoga (Garga - Jupiter/Saturn/Mercury)': {
        'description': "Dhana Yoga (Jupiter/Saturn/Mercury) from Garga Hora is a specific wealth yoga formed when Jupiter is in its OWN sign (Sagittarius or Pisces) and is conjunct Saturn and Mercury. **Formation Logic**: Jupiter must be in Sagittarius or Pisces (Own Sign) AND conjunct both Saturn and Mercury in the same house. **Effects per Garga Hora**: Sustained wealth and financial stability; long life; earnings through commerce/wisdom; success in intellectual or structured business pursuits. **Context**: Combines Jupiter's expansion (in strength) with Saturn's discipline and Mercury's commerce.",
        'rule': "Jupiter in OWN SIGN (Sagittarius/Pisces) AND conjunct Saturn AND conjunct Mercury. Strict sign/conjunction requirement."
    },
    # Ensuring other Garga yogas are specific
    'Arishta Yoga (Garga - Mars/Jupiter Exchange)': {
        'description': "Arishta Yoga (Mars/Jupiter Exchange) from Garga Hora is formed when Mars and Jupiter exchange houses (Parivartana). **Formation Logic**: Mars in Sagittarius or Pisces (Jupiter's signs) AND Jupiter in Aries or Scorpio (Mars' signs). **Effects per Garga Hora**: Mixed results depending on houses; strength through courage/wisdom exchange but potential for conflict; can reduce other Arishta effects if well-placed. **Context**: Specific Parivartana between Mars and Jupiter.",
        'rule': "Mars in Sagittarius/Pisces AND Jupiter in Aries/Scorpio (Mutual Exchange). Strict sign exchange."
    }
}

# Apply updates
updated_count = 0
for name, new_data in updates.items():
    for y in data['yogas']:
        if y['name'].lower() == name.lower():
            y['description'] = new_data['description']
            y['rule'] = new_data['rule']
            print(f"FIXED specificity for: {y['name']}")
            updated_count += 1
            break

# Save
with open('tests/data/yogas_merged_comprehensive.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"\n{updated_count} yogas reverted to strict specific rules!")
