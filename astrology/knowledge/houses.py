"""
Astrological Knowledge Base - Houses (Bhavas)
Sources: BPHS Chapter 11 (Bhava Viveka), Garga Hora, Jaimini Sutras
"""

HOUSES = {
    1: {
        "name": "Ascendant / Lagna",
        "sanskrit_name": "Tanu Bhava",
        "aliases": ["Kalpa", "Adya", "Vartamana", "Udaya"],
        "significations": [
            "Body (Deha)", "Appearance", "Complexion", "Personality",
            "Health/Vitality", "Longevity (Start)", "Self-confidence",
            "Character", "Dignity", "General Happiness", "Head (Body Part)"
        ],
        "classifications": ["Kendra", "Trikona", "Dharma"],
        "karaka": "Sun (Health/Soul)",
        "description": "The self, physical body, and general orientation of life. Acts as both a Kendra (pillar) and Trikona (luck).",
        "positives": ["Good health", "Strong vitality", "Leadership", "Confidence"],
        "negatives": ["Ego", "Selfishness", "Physical weakness", "Narcissism"],
        "favorable_planets": ["Sun (Digbala/Karaka)", "Mars (Digbala)", "Jupiter (Digbala)", "Mercury (Digbala)", "Moon", "Venus"], # Benefics good, Digbala planets good
        "unfavorable_planets": ["Saturn (Marana Karaka Sthana - loss of vitality)", "Rahu (Confusion)", "Ketu (Detachment)"]
    },
    2: {
        "name": "Wealth House",
        "sanskrit_name": "Dhana Bhava",
        "aliases": ["Sva", "Kosh", "Vak", "Kutumba"],
        "significations": [
            "Wealth/Accumulated Assets", "Speech", "Family (Kutumba)",
            "Food/Eating habits", "Right Eye", "Early Education", "Truthfulness",
            "Face", "Gems/Jewelry"
        ],
        "classifications": ["Panapara", "Maraka", "Artha"],
        "karaka": "Jupiter (Wealth), Mercury (Speech)",
        "description": "Resources, sustenance, and verbal expression. Determining financial stability and family roots.",
        "positives": ["Wealth accumulation", "Eloquence", "Family harmony", "Truthfulness"],
        "negatives": ["Greed", "Harsh speech", "Family disputes", "Eye trouble"],
        "favorable_planets": ["Jupiter (Wealth)", "Venus (Assets)", "Mercury (Speech)", "Moon (Resources)"],
        "unfavorable_planets": ["Sun (Burns wealth/harsh speech)", "Mars (Harsh speech/Conflict)", "Saturn (Poverty/Restriction)", "Rahu (Illusion/Lying)"]
    },
    3: {
        "name": "Siblings House",
        "sanskrit_name": "Sahaja Bhava",
        "aliases": ["Vikrama", "Dairya", "Bhratru"],
        "significations": [
            "Younger Siblings", "Courage/Valor", "Effort/Initiative",
            "Short Travels", "Fine Arts/Music", "Communication/Writing",
            "Hearing (Right Ear)", "Shoulders/Arms", "Longevity (8th from 8th)"
        ],
        "classifications": ["Apoklima", "Upachaya", "Trishadaya", "Kama"],
        "karaka": "Mars (Siblings/Courage)",
        "description": "Drive, initiative, and immediate peers. A house of growth (Upachaya) where struggle leads to strength.",
        "positives": ["Bravery", "Skill in arts", "Good sibling relations", "Initiative"],
        "negatives": ["Conflict with siblings", "Recklessness", "Cowardice", "Ear issues"],
        "favorable_planets": ["Mars (Courage)", "Saturn (Persistence)", "Sun (Valor)", "Rahu (Daring)", "Mercury (Skill)"], # Malefics prefer Upachaya
        "unfavorable_planets": ["Moon (Timidity)", "Jupiter (Laziness due to contentment)", "Venus (Excess desire/laziness)"]
    },
    4: {
        "name": "Happiness House",
        "sanskrit_name": "Matru Bhava",
        "aliases": ["Sukha", "Ambu", "Bandhu", "Hibuka", "Vahan"],
        "significations": [
            "Mother", "Comforts/Happiness", "Vehicles", "Home/Property",
            "Lands/Agriculture", "Formal Education (Vidya)", "Mind/Emotions",
            "Chest/Heart", "Relatives (Maternal)"
        ],
        "classifications": ["Kendra", "Moksha"],
        "karaka": "Moon (Mother/Mind), Mercury (Education), Venus (Vehicles)",
        "description": "Emotional/internal stability and domestic environment. The pillar of private life.",
        "positives": ["Domestic peace", "Real estate gains", "Academic success", "Emotional stability"],
        "negatives": ["Domestic trouble", "Property disputes", "Unhappiness", "Chest ailments"],
        "favorable_planets": ["Moon (Digbala)", "Venus (Digbala)", "Mercury (Education)", "Jupiter (expansion)"],
        "unfavorable_planets": ["Mars (Kuujadosha/Property dispute)", "Saturn (Sorrow/Depression)", "Sun (Loss of heart)", "Rahu (Restlessness)"]
    },
    5: {
        "name": "Children/Creativity House",
        "sanskrit_name": "Putra Bhava",
        "aliases": ["Buddhi", "Vidya", "Atmaja", "Purva Punya"],
        "significations": [
            "Children (Progeny)", "Intelligence/Intellect", "Past Life Merit (Purva Punya)",
            "Mantra/Speculation", "Romance", "Creativity", "Stomach/Digestion",
            "Royal favor", "Counsel/Advice"
        ],
        "classifications": ["Trikona", "Panapara", "Dharma"],
        "karaka": "Jupiter (Children/Wisdom)",
        "description": "Creative intelligence and merit from past actions. A house of auspiciousness and future potential.",
        "positives": ["Intelligence", "Good progeny", "Devotion", "Speculative gains"],
        "negatives": ["Loss of children", "Bad judgment", "Stomach issues", "Gambling losses"],
        "favorable_planets": ["Jupiter (Wisdom)", "Sun (Royal favor)", "Moon (Creativity)", "Mercury (Intellect)", "Venus (Arts)"],
        "unfavorable_planets": ["Saturn (Delay/Sorrow)", "Mars (Abortions/Anger)", "Rahu (Confusion)", "Ketu (Mistakes)"]
    },
    6: {
        "name": "Enemies/Diseases House",
        "sanskrit_name": "Ari Bhava",
        "aliases": ["Shatru", "Roga", "Kshata", "Rina"],
        "significations": [
            "Enemies", "Diseases (Acute)", "Debts", "Litigation",
            "Theft", "Wounds/Injuries", "Maternal Uncle", "Service/Work (Daily)",
            "Competition", "Intestines/Waist"
        ],
        "classifications": ["Apoklima", "Upachaya", "Dusthana", "Trishadaya", "Artha"],
        "karaka": "Mars (Enemies), Saturn (Disease/Service)",
        "description": "Obstacles, struggles, and routine service. Malefics here destroy enemies; Benefics here can reduce hostility but may suffer themselves.",
        "positives": ["Overcoming enemies", "Competitive success", "Service oriented", "Resistance to disease"],
        "negatives": ["Chronic debt", "Serious illness", "Litigation", "Conflict"],
        "favorable_planets": ["Mars (Conquers enemies)", "Saturn (Service/Endurance)", "Sun (Overcomes rivals)", "Rahu (Success in competition)"], # Malefics best
        "unfavorable_planets": ["Venus (Marana Karaka Sthana - loss of purity/relationship issues)", "Moon (Ill health)", "Jupiter (Liver issues/Unwisdom)"]
    },
    7: {
        "name": "Partnership House",
        "sanskrit_name": "Yuvati Bhava",
        "aliases": ["Kalatra", "Jamitra", "Kama", "Dyuna"],
        "significations": [
            "Spouse/Marriage", "Partnerships (Business)", "Sexual Relations",
            "Trade/Commerce", "Foreign Travel (Short term)", "Public Image",
            "Urinary Tract/Reproductive Organs", "Death (Maraka)"
        ],
        "classifications": ["Kendra", "Maraka", "Kama"],
        "karaka": "Venus (Spouse/Desire)",
        "description": "Relationships and interactions with the 'other'. The mirror of the self.",
        "positives": ["Happy marriage", "Business success", "Diplomacy", "Popularity"],
        "negatives": ["Marital discord", "Divorce", "Sexual perversion", "Business loss"],
        "favorable_planets": ["Venus (Love)", "Jupiter (Husband/Support)", "Moon (Connection)", "Mercury (Trade)"],
        "unfavorable_planets": ["Sun (Ego clash)", "Mars (Kuujadosha/Conflict)", "Saturn (Digbala usually, but coldness)", "Rahu (Unconventional/Cheating)", "Ketu (Detachment)"]
    },
    8: {
        "name": "Longevity/Death House",
        "sanskrit_name": "Randhra Bhava",
        "aliases": ["Ayu", "Mrityu", "Chidra", "Vinasha"],
        "significations": [
            "Longevity/Death", "Transformation", "Hidden/Occult Knowledge",
            "Sudden Events", "Inheritance/Other's Money", "Chronic Diseases",
            "Sexual Strength", "Excretory Organs", "Scandals"
        ],
        "classifications": ["Panapara", "Dusthana", "Moksha"],
        "karaka": "Saturn (Longevity)",
        "description": "Crisis, transformation, and the unknown. Generally destroys the planet placed here, except for longevity/occult results.",
        "positives": ["Long life", "Occult wisdom", "Inheritance", "Regeneration"],
        "negatives": ["Short life", "Chronic illness", "Accidents", "Scandals/Disgrace"],
        "favorable_planets": ["Saturn (Increases longevity)", "Mercury (Occult research)", "Ketu (Moksha/Occult)"],
        "unfavorable_planets": ["Moon (Marana Karaka Sthana - mental anguish)", "Mars (Accidents)", "Sun (Loss of vitality)", "Venus (Scandals)", "Jupiter (Loss of wisdom)"]
    },
    9: {
        "name": "Luck/Dharma House",
        "sanskrit_name": "Dharma Bhava",
        "aliases": ["Bhagya", "Pitri", "Guru", "Tapas"],
        "significations": [
            "Father (South Indian tradition differs, BPHS assigns 9th/10th overlap)", 
            "Guru/Teacher", "Religion/Dharma", "Long Travel/Pilgrimage",
            "Luck/Fortune", "Higher Knowledge", "Virtue", "Hips/Thighs"
        ],
        "classifications": ["Trikona", "Apoklima", "Dharma"],
        "karaka": "Jupiter (Dharma/Guru), Sun (Father)",
        "description": "Ethics, philosophy, and higher guidance. The strongest Trikona house.",
        "positives": ["Good fortune", "Religious merit", "Wisdom", "Travel"],
        "negatives": ["Unlucky", "Irreligious", "Conflict with father/guru", "Dogmatic"],
        "favorable_planets": ["Jupiter (Wisdom)", "Sun (Father/Dharma)", "Moon (Faith)", "Mercury (Learning)", "Venus (Higher love)"], 
        "unfavorable_planets": ["Rahu (Rejects Dharma/Heretic)", "Saturn (Delay in luck)", "Mars (Conflict with Guru)"]
    },
    10: {
        "name": "Career/Karma House",
        "sanskrit_name": "Karma Bhava",
        "aliases": ["Rajya", "Vyoma", "Meshaarana", "Agnya"],
        "significations": [
            "Profession/Career", "Status/Reputation", "Authority/Power",
            "Father (Some texts)", "Government/State", "Ambition",
            "Knees/Joints", "Public Life"
        ],
        "classifications": ["Kendra", "Upachaya", "Artha"],
        "karaka": "Mercury (Profession), Sun (Authority), Saturn (Karma/Work)",
        "description": "Action in the world and public standing. The zenith of the chart where planets gain full Digbala strength (Sun/Mars).",
        "positives": ["Career success", "Fame", "Authority", "Contribution to society"],
        "negatives": ["Loss of status", "Scandal", "Unemployment", "Abuse of power"],
        "favorable_planets": ["Sun (Digbala - Authority)", "Mars (Digbala - Leadership)", "Mercury (Business)", "Saturn (Hard work)", "Jupiter (Prestige)"],
        "unfavorable_planets": ["Moon (Fluctuation in career)", "Ketu (Jobless/Detached)", "Rahu (Unstable career)"]
    },
    11: {
        "name": "Gains House",
        "sanskrit_name": "Labha Bhava",
        "aliases": ["Aya", "Upantya", "Prapti"],
        "significations": [
            "Gains/Income", "Friends/Social Network", "Elder Siblings",
            "Fulfillment of Desires", "Awards", "Legs/Ankles",
            "Recovery from illness"
        ],
        "classifications": ["Panapara", "Upachaya", "Trishadaya", "Kama", "Badhaka (for Chara Lagna)"],
        "karaka": "Jupiter (Gains)",
        "description": "Accumulation of results and social sphere. All planets generally thrive here according to BPHS.",
        "positives": ["Wealth", "High income", "Influential friends", "Wish fulfillment"],
        "negatives": ["Greed", "Bad friends", "Desire trap", "Instability (as 6th from 6th)"],
        "favorable_planets": ["All Planets (BPHS states 11th is good for all) - Jupiter (Gains), Sun (High friends), Moon (Social connection), Saturn (Steady income), Rahu (Massive gains)"],
        "unfavorable_planets": ["None inherently (though afflictions apply)"]
    },
    12: {
        "name": "Loss/Liberation House",
        "sanskrit_name": "Vyaya Bhava",
        "aliases": ["Moksha", "Antya", "Rina", "Sayana"],
        "significations": [
            "Losses/Expenses", "Foreign Lands", "Sleep/Bed Pleasures",
            "Imprisonment/Confinement", "Moksha/Liberation", "Charity",
            "Feet", "Secret Enemies", "Subconscious"
        ],
        "classifications": ["Apoklima", "Dusthana", "Moksha"],
        "karaka": "Saturn (Loss/Sorrow), Venus (Luxuries/Bed comfort)",
        "description": "Dissolution, letting go, and transcendence. The end of the cycle.",
        "positives": ["Spiritual liberation", "Foreign residence", "Charity", "Sleep"],
        "negatives": ["Financial ruin", "Imprisonment", "Addiction", "Insomnia"],
        "favorable_planets": ["Venus (Bed pleasures - Exceptionally good)", "Ketu (Moksha)", "Saturn (Foreign residence/Renunciation)", "Jupiter (Charity)"],
        "unfavorable_planets": ["Sun (Loss of vitality)", "Moon (Mental instability)", "Mercury (Loss of intellect/Nervous)", "Mars (Kuujadosha/Injury)"]
    }
}
