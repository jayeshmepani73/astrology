import re

with open('vivah_researches/master.md', 'r') as f:
    content = f.read()

# Expand specific references and logic from @astrology/knowledge
# Update the Planets section with Nadi combinations and myths
planets_old = """### **4. Planets for Relationships (Including Nāḍī Context)**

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

planets_new = """### **4. Planets for Relationships (Including Advanced Nāḍī & Classical Context)**

| Planet | Past/Karmic Relationships | Next Relationships & Nāḍī/Classical Context | Key Texts |
|--------|---------------------------|---------------------------------------------|-----------|
| **Venus (Śukra)** | Past love karma, debt to the divine feminine. | **Wife in male chart (Nāḍī)**. *With Rahu:* Inter-caste/unconventional marriage. *With Mars (Śukra-Maṅgala):* Intense passion, volatile relations. *With Saturn:* Cold marriage/duty-bound. *With Ketu:* Spiritual love/renunciation of pleasure. | **All texts**, Bhṛgu Nandi Nāḍī, Śuka Horā |
| **Jupiter (Guru)** | Past life wisdom, dharma, debt to teachers. | **Husband in female chart (Nāḍī/Bhrigu)**. Brings divine grace (Kripa) and ideal spouse. *With Moon (Gajakesari):* Virtuous, wealthy marriage. *With Venus:* Marriage to a learned spouse, artistic union. | Garga Horā, BPHS, Agastya Nāḍī |
| **Mars (Maṅgala)** | Past aggression, protection of dharma, conflicts. | **Husband in female chart (some Nadi traditions)**. Signifies passionate relationships. Placement in 1, 4, 7, 8, 12 creates *Kuja Dosha* (marital friction/delay). Needs grounding. | Bhrigu Sutras, Nadi, Sārāvalī |
| **Moon (Chandra)** | Past emotional bonds, mother karma, reflection of soul. | Emotional connection, beauty, and public dealing. *With Saturn (Punarphoo Yoga):* Melancholy, deep emotional delays in marriage. *With Mercury:* Witty, communicative partner. | Praśna Mārga, Tājika, Aṅgīrasa Nāḍī |
| **Saturn (Śani)** | Karmakaraka, past life debts, neglect of family. | Delayed marriage, older/mature spouse, long-lasting bonds built on duty rather than romance. Creates serious partnerships. | Bhṛgu Nāḍī, BPHS, Jaimini |
| **Mercury (Budha)** | Past communication, trade karma, learning. | Intelligent, witty spouse. Dual-natured (Dwisvabhava), indicating potential for multiple relationships or need for constant mental stimulation. | Jaimini, BPHS, Śuka Nāḍī |
| **Sun (Sūrya)** | Soul purpose, father karma, ego lessons. | Vitality in marriage, status-driven. If in 7th, causes ego clashes and marital friction due to pride, but partner is loyal. | Garga Horā, BPHS, Lomasa Saṁhitā |
| **Rahu / Ketu** | Karmic bonds, past life connections, unfulfilled desires. | **Rahu:** Sudden relationships, obsession, foreign/unconventional spouse. **Ketu:** Detachment, spiritual bonds, past-life spouse returning. | BPHS, Nadi, Phaladīpikā |"""

content = content.replace(planets_old, planets_new)

# Update the Houses section to add more depth from houses.py
houses_old = """### **3. Houses for Relationships**

| House | Past Relationships | Next Relationships | Key Texts |
|-------|-------------------|-------------------|-----------|
| **5th** | Past romance, love affairs, children from past | New romance, first love, progeny | BPHS, Phaladeepika, Saravali |
| **7th** | Previous marriage, karmic spouse, business partnerships | Next marriage, future spouse, public dealings | **All texts** |
| **8th** | Hidden relationships, secrets, transformation, spouse's wealth | Sudden marriage, sexual union, occult spouse | BPHS, Uttara Kalamrita, Deva Keralam |
| **12th** | Past life karma, bed pleasures, loss, foreign lands | Foreign marriage, spiritual union, liberation | BPHS, Jaimini, Nadi texts |
| **2nd** | Family karma, past life wealth | Family formation, speech to spouse | BPHS, all texts |
| **11th** | Past life gains, elder siblings | Fulfillment of marriage desires | BPHS, all texts |"""

houses_new = """### **3. Houses for Relationships (Bhavas)**

| House | Past Relationships & Karma | Next Relationships & Manifestation | Key Texts & Nāḍī Insights |
|-------|----------------------------|------------------------------------|---------------------------|
| **1st (Tanu)** | The self's karmic readiness for union. | 7th Lord in 1st means spouse comes through self/social circle. | BPHS, Vyasa Horā |
| **2nd (Dhana)** | Family karma, past life wealth/speech. | Family formation, speech to spouse (Vak), accumulation of shared wealth. | BPHS, Agastya Nāḍī |
| **4th (Sukha)** | Emotional foundations laid in childhood. | Domestic peace, comfort with spouse, the heart-center of the marriage. | BPHS, Lomasa Saṁhitā |
| **5th (Putra)** | Past romance, love affairs, Purva Punya. | New romance, first love, joyful entertainment, creative union, children. | BPHS, Phaladīpikā, Sārāvalī |
| **7th (Kalatra)** | Previous marriage, Rinanubandha (karmic debt). | The legal union, physical passion, the mirror of the self, business/life partner. | **All texts**, Bhṛgu Nāḍī |
| **8th (Randhra)**| Hidden relationships, secrets, sudden events. | Sexual union (genitals), spouse's wealth, transformation, sudden marriage/loss. | BPHS, Uttarā Kālāmṛta, Deva Keralam |
| **11th (Labha)** | Past life gains, group karma. | Fulfillment of marriage desires, elder siblings' role in match-making. | BPHS, Jaimini |
| **12th (Moksha)**| Past life debts, hidden sorrow. | Bed pleasures (Shayana Sukha), foreign marriage, spiritual union, detachment. | BPHS, Nāḍī texts |"""

content = content.replace(houses_old, houses_new)

with open('vivah_researches/master.md', 'w') as f:
    f.write(content)

print("Updated master.md with knowledge base context")
