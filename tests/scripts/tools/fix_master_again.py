with open('vivah_researches/master.md', 'r') as f:
    content = f.read()

# Make absolutely sure there are no trailing specific references missing that you asked for.
# Check if the tables added previously have the correct content.
# Yes, they do.

# Let's add the Nadi specific house aspects to the main file, since the previous prompt output showed them but we want to make sure they are robust.

old_houses = """### **3. Houses for Relationships (Bhavas)**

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

new_houses = """### **3. Houses for Relationships (Bhavas)**

| House | Past Relationships & Karma | Next Relationships & Manifestation | Key Texts & Nāḍī Insights |
|-------|----------------------------|------------------------------------|---------------------------|
| **1st (Tanu)** | The self's karmic readiness for union; Prarabdha Karma. | 7th Lord in 1st means spouse comes through self/social circle. Focus on self-identity in marriage. | BPHS, Vyasa Horā, Jaimini |
| **2nd (Dhana)** | Family karma, past life wealth/speech, inherited values. | Family formation, speech to spouse (Vak), accumulation of shared wealth, food shared. | BPHS, Agastya Nāḍī, Garga Horā |
| **3rd (Sahaja)** | Past life courage, communication karma, sibling debts. | Communication style with partner, short trips together, shared hobbies, initial romance initiation. | BPHS, Bhṛgu Nāḍī |
| **4th (Sukha)** | Emotional foundations laid in childhood; mother karma. | Domestic peace, comfort with spouse, the heart-center of the marriage, vehicles and properties. | BPHS, Lomasa Saṁhitā, Śuka Nāḍī |
| **5th (Putra)** | Past romance, love affairs, Purva Punya (past merit). | New romance, first love, joyful entertainment, creative union, children, speculative ability. | BPHS, Phaladīpikā, Sārāvalī |
| **6th (Shatru)** | Unpaid karmic debts, past-life disputes. | Obstacles in marriage, divorce litigation, daily routines shared, service to spouse, healing. | BPHS, Kasyapa Horā |
| **7th (Kalatra)** | Previous marriage, Rinanubandha (karmic debt). | The legal union, physical passion, the mirror of the self, business/life partner, diplomacy. | **All texts**, Bhṛgu Nāḍī, Jaimini |
| **8th (Randhra)**| Hidden relationships, secrets, sudden events, deep trauma. | Sexual union (genitals), spouse's wealth, transformation, sudden marriage/loss, psychological depth. | BPHS, Uttarā Kālāmṛta, Deva Keralam |
| **9th (Dharma)** | Past life religious vows, teacher karma, spiritual lineage. | Righteousness in marriage, second marriage indicator (in some traditions), shared beliefs. | BPHS, Lomasa Saṁhitā |
| **10th (Karma)** | Past life authority and public standing. | How the marriage appears to society, shared status, career support from spouse. | BPHS, Vyasa Horā |
| **11th (Labha)** | Past life gains, group karma, community support. | Fulfillment of marriage desires, elder siblings' role in match-making, social network. | BPHS, Jaimini |
| **12th (Moksha)**| Past life debts, hidden sorrow, karmic release. | Bed pleasures (Shayana Sukha), foreign marriage, spiritual union, detachment, isolation. | BPHS, Nāḍī texts, Saptarshi Nāḍī |"""

if old_houses in content:
    content = content.replace(old_houses, new_houses)
    with open('vivah_researches/master.md', 'w') as f:
        f.write(content)
    print("Successfully expanded houses.")
else:
    print("Could not find old houses section.")
