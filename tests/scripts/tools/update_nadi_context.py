with open('vivah_researches/master.md', 'r') as f:
    content = f.read()

# Enhance Planets table with Nadi context from knowledge/planets.py
old_planets = """### **4. Planets for Relationships**

| Planet | Past Relationships | Next Relationships | Key Texts |
|--------|-------------------|-------------------|-----------|
| **Venus** | Past love karma, beauty standards | Next spouse, love marriage, luxury | **All texts** |
| **Rahu-Ketu** | Karmic bonds, past life connections, unconventional | Sudden relationships, foreign spouse | BPHS, Nadi, Phaladeepika |
| **Saturn** | Karmakaraka, past life debts, delays | Delayed marriage, mature spouse, stability | Bhṛgu Nadi, BPHS, Jaimini |
| **Jupiter** | Past life wisdom, dharma | Marriage blessings, ideal spouse, children | Garga Hora, BPHS |
| **Mars** | Past aggression, conflicts | Passionate next relationship, energy | Bhrigu Sutras, Saravali |
| **Moon** | Past emotional bonds, mother karma | Emotional connection, mind of spouse | Prasna Marga, Tajika |
| **Sun** | Soul purpose, father karma | Vitality in marriage, status | Garga Hora, BPHS |
| **Mercury** | Past communication, business | Intelligent spouse, communication | Jaimini, BPHS |"""

new_planets = """### **4. Planets for Relationships (Including Nāḍī Context)**

| Planet | Past/Karmic Relationships | Next Relationships & Nāḍī Context | Key Texts |
|--------|---------------------------|-----------------------------------|-----------|
| **Venus** | Past love karma, debt to divine feminine. | **Wife in male chart (Nāḍī)**. With Rahu: Inter-caste/unconventional. With Mars: Intense passion. With Saturn: Cold marriage. With Ketu: Spiritual love/renunciation. | **All texts**, Bhṛgu Nandi Nāḍī |
| **Rahu-Ketu** | Karmic bonds, past life connections. | Sudden relationships, foreign spouse. Rahu brings obsession; Ketu brings detachment/renunciation. | BPHS, Nadi, Phaladeepika |
| **Saturn** | Karmakaraka, past life debts. | Delayed marriage, mature spouse. Saturn with Venus delays/cools marriage. | Bhṛgu Nadi, BPHS, Jaimini |
| **Jupiter** | Past life wisdom, dharma. | **Husband in female chart (Nāḍī)**. Blessings, ideal spouse, expansion. | Garga Hora, BPHS, Nadi |
| **Mars** | Past aggression, conflicts. | **Husband in female chart (some traditions)**. Passionate relationship. With Venus: volatile/passionate. | Bhrigu Sutras, Nadi, Saravali |
| **Moon** | Past emotional bonds, mother karma. | Emotional connection. With Saturn (Punarphoo): Melancholy, delays in marriage. | Prasna Marga, Tajika |
| **Sun** | Soul purpose, father karma. | Vitality in marriage, status. Can cause ego clashes if in 7th. | Garga Hora, BPHS |
| **Mercury** | Past communication, business. | Intelligent spouse, communication, dual-natured. | Jaimini, BPHS |"""

content = content.replace(old_planets, new_planets)

# Enhance Signs table
old_signs = """| **Aries** | Bold, impulsive, pioneering, argumentative. Marriage requires activity and independence. |
| **Taurus** | Sensual, stubborn, loyal, focused on wealth/security. A grounding, materially stable marriage. |
| **Gemini** | Intellectual, communicative, dual-natured, playful. Friendship and conversation are foundational. |
| **Cancer** | Emotional, nurturing, home-loving, moody. Deeply bonded, protective, sensitive relationship. |
| **Leo** | Proud, generous, dramatic, authoritative. Spouse wants to be the center of attention; loyal. |"""

new_signs = """| **Aries** | Bold, impulsive, pioneering. Passionate but conflict-ridden (Kuja Dosha potential); requires independence. |
| **Taurus** | Sensual, stubborn, loyal. Stable/devoted marriage focused on wealth, but possessiveness is an issue. |
| **Gemini** | Intellectual, communicative, dual-natured. Prone to multiple relationships or duality; mental stimulation is key. |
| **Cancer** | Emotional, nurturing, home-loving. Deeply attached to family life, sensitive, but can be highly possessive. |
| **Leo** | Proud, generous, dramatic. Desires a partner they can be proud of; loyal but demanding and needs admiration. |"""

content = content.replace(old_signs, new_signs)

with open('vivah_researches/master.md', 'w') as f:
    f.write(content)
print("Updated master.md with Nadi contexts")
