with open('vivah_researches/master.md', 'r') as f:
    content = f.read()

# I want to add some details from the signs.py and nakshatras.py to really flush out the details. I know they're in there, but I'll add the Guna, Element and Lord to the signs table to make it a true 1:1 mapping with the deep knowledge base.

old_signs = """| 7th House Sign | Characteristics of Spouse / Marriage |
|----------------|--------------------------------------|
| **Aries** | Bold, impulsive, pioneering. Passionate but conflict-ridden (Kuja Dosha potential); requires independence. |
| **Taurus** | Sensual, stubborn, loyal. Stable/devoted marriage focused on wealth, but possessiveness is an issue. |
| **Gemini** | Intellectual, communicative, dual-natured. Prone to multiple relationships or duality; mental stimulation is key. |
| **Cancer** | Emotional, nurturing, home-loving. Deeply attached to family life, sensitive, but can be highly possessive. |
| **Leo** | Proud, generous, dramatic. Desires a partner they can be proud of; loyal but demanding and needs admiration. |
| **Virgo** | Analytical, practical, critical, service-oriented. A marriage focused on daily routines and improvement. |
| **Libra** | Diplomatic, social, beauty-oriented, indecisive. Seeks perfect balance; highly focused on partnership. |
| **Scorpio** | Intense, secretive, transformative, possessive. Deep psychological bonding, highs and lows. |
| **Sagittarius** | Philosophical, adventurous, optimistic, restless. Needs shared beliefs, travel, and freedom. |
| **Capricorn** | Serious, ambitious, traditional, enduring. Status-driven; slow to develop but rock-solid. |
| **Aquarius** | Unconventional, humanitarian, detached, intellectual. Friendship first; non-traditional dynamics. |
| **Pisces** | Compassionate, dreamy, spiritual, sensitive. Deeply empathetic, romantic, but sometimes ungrounded. |"""

new_signs = """| 7th House Sign (Lord) | Element & Guna | Characteristics of Spouse / Marriage & Nāḍī Focus |
|-----------------------|----------------|---------------------------------------------------|
| **Aries (Mars)** | Fire, Rajas | Bold, impulsive, pioneering. Passionate but conflict-ridden (*Kuja Dosha* potential); requires independence. |
| **Taurus (Venus)** | Earth, Rajas | Sensual, stubborn, loyal. Stable/devoted marriage focused on wealth, but possessiveness is an issue. |
| **Gemini (Mercury)** | Air, Rajas | Intellectual, communicative, dual-natured. Prone to multiple relationships or duality; mental stimulation is key. |
| **Cancer (Moon)** | Water, Sattva | Emotional, nurturing, home-loving. Deeply attached to family life, sensitive, but can be highly possessive. |
| **Leo (Sun)** | Fire, Sattva | Proud, generous, dramatic. Desires a partner they can be proud of; loyal but demanding and needs admiration. |
| **Virgo (Mercury)** | Earth, Tamas | Analytical, practical, critical, service-oriented. A marriage focused on daily routines and health improvement. |
| **Libra (Venus)** | Air, Rajas | Diplomatic, social, beauty-oriented, indecisive. Seeks perfect balance; highly focused on equal partnership. |
| **Scorpio (Mars/Ketu)** | Water, Tamas | Intense, secretive, transformative, possessive. Deep psychological bonding, highs and lows, occult connections. |
| **Sagittarius (Jupiter)**| Fire, Sattva | Philosophical, adventurous, optimistic, restless. Needs shared beliefs, spiritual travel, and absolute freedom. |
| **Capricorn (Saturn)** | Earth, Tamas | Serious, ambitious, traditional, enduring. Status-driven; slow to develop but rock-solid and dutiful. |
| **Aquarius (Saturn/Rahu)**| Air, Tamas | Unconventional, humanitarian, detached, intellectual. Friendship first; non-traditional and karmic dynamics. |
| **Pisces (Jupiter/Ketu)**| Water, Sattva | Compassionate, dreamy, spiritual, sensitive. Deeply empathetic, romantic, but sometimes ungrounded or self-sacrificing. |"""

if old_signs in content:
    content = content.replace(old_signs, new_signs)
    with open('vivah_researches/master.md', 'w') as f:
        f.write(content)
    print("Added Element, Guna and Lords to signs table")
else:
    print("Could not find the old signs table.")
