"""
Astrological Knowledge Base - Houses (Bhavas)
Sources: 
- BPHS (Brihat Parashara Hora Shastra) - Chapters 11-23
- Jaimini Sutras - Chapters 1-2 (Argala, Karakas)
- Garga Hora - Bhava Effects
- Sage-Attributed Nadi Texts (Bhrigu, Agastya, etc.)

This file contains an extremely detailed knowledge base for the 12 Astrological Houses,
including significations, classical descriptions, psychological/physical attributes,
and karmic indicators.
"""

HOUSES = {
    1: {
        "name": "Ascendant / Lagna",
        "sanskrit_name": "Tanu Bhava",
        "aliases": ["Kalpa", "Adya", "Vartamana", "Udaya", "Deha", "Vapu", "Anga"],
        "classifications": {
            "primary": ["Kendra (Angular)", "Trikona (Trine)"],
            "secondary": ["Dharma (Righteousness)", "Vartamana (Present)"],
            "purushartha": "Dharma",
            "quality": "Changes with Sign (Chara/Sthira/Dwiswabhava)",
        "favorable_planets": ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus'],
        "neutral_planets": [],
        "unfavorable_planets": ['Saturn', 'Rahu', 'Ketu']
        },
        "karaka": "Sun (Soul/Health), Jupiter (Wisdom/Body Growth), Mars (Strength/Head)",
        "significations": {
            "physical": [
                "Physical Body (Deha)", "Complexion (Varna)", "Head/Face", "Brain", 
                "Overall Health", "Vitality (Ojas)", "Hair", "Skin Texture", 
                "Physical Strength", "Immunity", "Appearance", "Stature"
            ],
            "psychological": [
                "Personality", "Ego (Ahamkara)", "Self-esteem", "Willpower", 
                "Nature (Svabhava)", "Tendencies", "Character", "Courage", 
                "Determination", "Mental Disposition", "Self-Identity"
            ],
            "material": [
                "Fame (Yashas)", "Dignity", "Status", "Birth Circumstances", 
                "Early Childhood", "General Happiness", "Success", "Beginnings"
            ],
            "spiritual": [
                "The Self (Atman)", "Soul's Purpose", "Incarnation Reason", 
                "Karmic Path", "Intuition (Pratibha)"
            ]
        },
        "bphs_description": (
            "The 1st House, or Tanu Bhava, represents the body, appearance, intellect, "
            "complexion, and general happiness. It is the foundation of the horoscope. "
            "If the Lord of the Ascendant is strong and well-placed, the native enjoys "
            "health, wealth, and happiness. If weak/afflicted, the native suffers physically "
            "and mentally. (BPHS Ch. 11)"
        ),
        "jaimini_perspective": (
            "The Lagna is the seat of the soul in the material world. It is the primary "
            "factor for determining the strength of the chart (Lagna Bala). Argalas (interventions) "
            "on the Lagna significantly alter the native's destiny. Benefics here or aspecting "
            "confer 'Rajayoga' status."
        ),
        "garga_hora_insights": (
            "Garga states: 'From the Ascendant, know the form, color, and caste.' "
            "A strong Lagna Lord makes the native famous and long-lived. If the Lagna "
            "is occupied by benefics, the native is handsome, learned, and wealthy."
        ),
        "nadi_attributes": {
            "karmic_indicator": "Represents the Prarabdha Karma (ripe karma) chosen for this life.",
            "past_life_link": "Indicates the general merit brought forward from the previous birth.",
            "bhrigu_observation": "The 'Head' of the Kalapurusha. Afflictions here directly impact the brain/thinking."
        },
        "physiodynamics": {
            "body_parts": ["Head", "Brain", "Face", "Skull", "Scalp"],
            "systems": ["Central Nervous System", "Immune System (Overall Vitality)"],
            "potential_diseases": ["Headaches", "Brain disorders", "Mental illness", "Fainting", "General debility"]
        },
        "detailed_positives": [
            "Strong physical constitution and high immunity",
            "Charismatic and commanding personality",
            "Clear sense of self and direction in life",
            "Natural leadership abilities",
            "Early success and fame",
            "Resilience and ability to recover from setbacks"
        ],
        "detailed_negatives": [
            "Narcissism and excessive ego",
            "Weak physical constitution or chronic illness",
            "Lack of self-confidence or identity crisis",
            "Impulsive behavior and lack of foresight",
            "Childhood trauma or difficult birth",
            "Tendency towards accidents (head injuries)"
        ],
        "remedial_measures": {
            "deity": "Ganesha (Remover of Obstacles), Surya (for Vitality)",
            "gemstone": "Gemstone of the Lagna Lord (Lifestone)",
            "activity": "Surya Namaskar, maintaining physical fitness, developing self-awareness."
        },
        "favorable_planets": ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus'],
        "neutral_planets": [],
        "unfavorable_planets": ['Saturn', 'Rahu', 'Ketu']
    },
    2: {
        "name": "Wealth / Family",
        "sanskrit_name": "Dhana Bhava",
        "aliases": ["Artha", "Vak", "Kutumba", "Bhukthi", "Nayana", "Swa"],
        "classifications": {
            "primary": ["Panapara (Succedent)"],
            "secondary": ["Artha (Wealth)"],
            "purushartha": "Artha",
            "quality": "Maraka (Death Inflicting)",
        "favorable_planets": ['Moon', 'Mercury', 'Jupiter', 'Venus'],
        "neutral_planets": ['Sun', 'Saturn'],
        "unfavorable_planets": ['Mars', 'Rahu', 'Ketu']
        },
        "karaka": "Jupiter (Wealth), Mercury (Speech), Venus (Family/Faces)",
        "significations": {
            "physical": [
                "Face", "Right Eye", "Teeth", "Tongue", "Mouth", "Throat", "Neck", "Speech organs"
            ],
            "psychological": [
                "Speech habits", "Truthfulness", "Values", "Acquisitiveness", "Memory (retention)"
            ],
            "material": [
                "Accumulated Wealth", "Liquid Assets", "Family Lineage", "Food/Eating habits", 
                "Jewelry", "Bank Balance", "Primary Education (Early schooling)"
            ],
            "spiritual": [
                "Purity of Speech (Vak Siddhi)", "Maintenance of Dharma", "Resources for spiritual life"
            ]
        },
        "bphs_description": (
            "The 2nd House governs wealth, grains (food), family, death, enemies, metals, minerals, "
            "and gems. It is the house of speech and learning. If the 2nd Lord is in Kendra "
            "or Trikona, the native becomes wealthy. Malefics here destroy family happiness "
            "and wealth. (BPHS Ch. 11)"
        ),
        "jaimini_perspective": (
            "Determines the source of wealth and the nature of one's speech. Benefics here or "
            "aspecting give sweet speech and abundant resources. It is a Maraka sthana (killer house), "
            "so periods of planets here can bring danger to life."
        ),
        "garga_hora_insights": (
            "Garga says: 'Wealth, grains, family, death, enemies, metals, and gems are to be understood "
            "from the Dhana Bhava.' A strong 2nd house ensures the native never lacks food."
        ),
        "nadi_attributes": {
            "karmic_indicator": "Shows resources earned in past lives available for use now.",
            "past_life_link": "Family connections are often karmic debts or credits from the past.",
            "bhrigu_observation": "Affliction to 2nd house often creates eye defects or speech impediments."
        },
        "physiodynamics": {
            "body_parts": ["Face", "Right Eye", "Mouth", "Teeth", "Throat", "Nose"],
            "systems": ["Digestive (Ingestion)", "Vocal Chords"],
            "potential_diseases": ["Eye infections", "Throat issues", "Dental problems", "Speech defects", "Eating disorders"]
        },
        "detailed_positives": [
            "Accumulation of great wealth and assets",
            "Eloquent, truthful, and persuasive speech",
            "Strong family bonds and support",
            "Excellent memory and early education",
            "Enjoyment of good food and fine dining",
            "Beautiful facial features"
        ],
        "detailed_negatives": [
            "Poverty or inability to save money",
            "Harsh, lying, or abusive speech",
            "Family disputes and estrangement",
            "Bad eating habits or addictions",
            "Eye trouble or poor vision",
            "Dental decay"
        ],
        "remedial_measures": {
            "deity": "Lakshmi (Goddess of Wealth), Saraswati (Goddess of Speech)",
            "gemstone": "Yellow Sapphire (for Jupiter), or Lord's gem",
            "activity": "Speaking truth, donating food (Annadana), maintaining oral hygiene."
        },
        "favorable_planets": ['Moon', 'Mercury', 'Jupiter', 'Venus'],
        "neutral_planets": ['Sun', 'Saturn'],
        "unfavorable_planets": ['Mars', 'Rahu', 'Ketu']
    },
    3: {
        "name": "Siblings / Courage",
        "sanskrit_name": "Sahaja Bhava",
        "aliases": ["Vikrama", "Dairya", "Bratru", "Uras", "Karna", "Dushchikya"],
        "classifications": {
            "primary": ["Apoklima (Cadent)", "Upachaya (Improvement)"],
            "secondary": ["Kama (Desire)"],
            "purushartha": "Kama",
            "quality": "Changes with Planets (Growth house)",
        "favorable_planets": ['Sun', 'Moon', 'Mars', 'Venus', 'Saturn', 'Rahu', 'Ketu'],
        "neutral_planets": ['Mercury', 'Jupiter'],
        "unfavorable_planets": []
        },
        "karaka": "Mars (Courage/Siblings), Saturn (Longevity aspects)",
        "significations": {
            "physical": [
                "Shoulders", "Arms", "Hands", "Upper Chest", "Right Ear", "Throat (Lower)", "Lungs"
            ],
            "psychological": [
                "Courage", "Valor", "Initiative", "Willpower (Parakrama)", "Mental inclination", 
                "Hobbies", "Interests"
            ],
            "material": [
                "Younger Siblings", "Short Journeys", "Communication (Writing, Publishing)", 
                "Neighbors", "Skills/Arts (Crafts)", "Documentation"
            ],
            "spiritual": [
                "Sravana (Hearing Truth)", "Spiritual Initiation (Upadesha)", "Pilgrimages"
            ]
        },
        "bphs_description": (
            "Look at the 3rd House for courage, brothers, war, ears, and roots/fruits. "
            "It signifies one's prowess and ability to act. Malefics here are generally "
            "good for valor (Upachaya), but bad for younger siblings. Benefics make one timid "
            "signifying lack of courage, but good for siblings. (BPHS Ch. 11)"
        ),
        "jaimini_perspective": (
            "The 3rd house indicates the nature of death (8th from 8th). It also governs "
            "intellectual inclinations. Malefics here give courage and power."
        ),
        "garga_hora_insights": (
            "Garga emphasizes manual skills, writing ability, and the capacity to work hard. "
            "It is the house of 'Self-Effort' (Purushartha)."
        ),
        "nadi_attributes": {
            "karmic_indicator": "Shows the level of effort required to overcome destiny.",
            "past_life_link": "Siblings are often rivals or helpers from previous lives.",
            "bhrigu_observation": "Afflictions here can cause ear trouble or respiratory issues."
        },
        "physiodynamics": {
            "body_parts": ["Ears (Right)", "Neck", "Shoulders", "Arms", "Hands", "Upper Lungs"],
            "systems": ["Respiratory System", "Nervous System (Motor skills)"],
            "potential_diseases": ["Hearing loss", "Asthma", "Shoulder/Arm injuries", "Thyroid issues", "Nervous disorders"]
        },
        "detailed_positives": [
            "Great courage and adventurous spirit",
            "Success through self-effort and initiative",
            "Talent in writing, communication, or arts",
            "Good relationship with younger siblings",
            "Manual dexterity and technical skills",
            "Frequent beneficial short travels"
        ],
        "detailed_negatives": [
            "Cowardice or lack of motivation",
            "Conflict with siblings or neighbors",
            "Ear infections or deafness",
            "Respiratory problems",
            "Trouble with documentation or contracts",
            "Unnecessary wandering"
        ],
        "remedial_measures": {
            "deity": "Kartikeya (Commander of Army), Hanuman (Strength)",
            "gemstone": "Red Coral (for Mars)",
            "activity": "Physical exercise, writing, helping siblings, listening to scriptures."
        },
        "favorable_planets": ['Sun', 'Moon', 'Mars', 'Venus', 'Saturn', 'Rahu', 'Ketu'],
        "neutral_planets": ['Mercury', 'Jupiter'],
        "unfavorable_planets": []
    },
    4: {
        "name": "Mother / Happiness",
        "sanskrit_name": "Matru Bhava",
        "aliases": ["Sukha", "Hibuka", "Ambu", "Vahana", "Griha", "Bandhu"],
        "classifications": {
            "primary": ["Kendra (Angular)"],
            "secondary": ["Moksha (Liberation)"],
            "purushartha": "Moksha",
            "quality": "Emotional/Foundation",
        "favorable_planets": ['Moon', 'Mercury', 'Jupiter', 'Venus'],
        "neutral_planets": [],
        "unfavorable_planets": ['Sun', 'Mars', 'Saturn', 'Rahu', 'Ketu']
        },
        "karaka": "Moon (Mother/Mind), Mercury (Education/Relatives), Venus (Vehicles/Comforts), Mars (Land)",
        "significations": {
            "physical": [
                "Chest", "Heart", "Lungs", "Breast", "Diaphragm"
            ],
            "psychological": [
                "Emotional Stability", "Inner Peace", "Happiness", "Comfort", "Private Life"
            ],
            "material": [
                "Mother", "Home/House", "Land/Real Estate", "Vehicles", "Domestic Environment", 
                "Basic Education (Academic degree)", "Agriculture", "Crowds/Masses"
            ],
            "spiritual": [
                "Devotion (Bhakti)", "Heart Chakra", "Spiritual lineage", "End of life environment"
            ]
        },
        "bphs_description": (
            "The 4th House rules mother, vehicles, house, lands, happiness, and fragrances. "
            "It is the 'Sukha Sthana' (Abode of Happiness). Benefics here grant a large house, "
            "good vehicles, and happiness from mother. Malefics cause distress to mother and "
            "mental anguish. (BPHS Ch. 11)"
        ),
        "jaimini_perspective": (
            "Represents formal education (Vidya). It is crucial for academic degrees. "
            "Also indicates the place of residence. Malefics here can block education."
        ),
        "garga_hora_insights": (
            "Garga notes: 'One should seek knowledge of vehicles, relatives, mother, and happiness "
            "from the Bandhu Bhava.' It governs the native's capacity to feel content."
        ),
        "nadi_attributes": {
            "karmic_indicator": "Karma with the mother. The emotional foundation laid in childhood.",
            "past_life_link": "Properties and comforts earned in past lives.",
            "bhrigu_observation": "Afflicted 4th house is a primary cause of heart disease and unhappiness."
        },
        "physiodynamics": {
            "body_parts": ["Chest", "Heart", "Lungs", "Breasts"],
            "systems": ["Cardiovascular System", "Respiratory System"],
            "potential_diseases": ["Heart disease", "Lung infections", "Breast cancer", "Emotional disorders", "Chest pain"]
        },
        "detailed_positives": [
            "Emotional contentment and inner peace",
            "Loving relationship with mother",
            "Ownership of luxurious homes and vehicles",
            "High academic education",
            "Popularity with the masses",
            "Comfortable old age"
        ],
        "detailed_negatives": [
            "Mental anguish and depression",
            "Early separation from mother or mother's illness",
            "Homelessness or housing problems",
            "Vehicle accidents",
            "Heart or lung diseases",
            "Interrupted education"
        ],
        "remedial_measures": {
            "deity": "Parvati (Divine Mother), Chandra",
            "gemstone": "Pearl (for Moon), Diamond (for Venus)",
            "activity": "Respecting mother, donating to education, maintaining a peaceful home."
        },
        "favorable_planets": ['Moon', 'Mercury', 'Jupiter', 'Venus'],
        "neutral_planets": [],
        "unfavorable_planets": ['Sun', 'Mars', 'Saturn', 'Rahu', 'Ketu']
    },
    5: {
        "name": "Children / Intelligence",
        "sanskrit_name": "Putra Bhava",
        "aliases": ["Suta", "Buddhi", "Vidya", "Atma", "Pitra", "Wak"],
        "classifications": {
            "primary": ["Trikona (Trine)", "Panapara (Succedent)"],
            "secondary": ["Dharma (Righteousness)"],
            "purushartha": "Dharma",
            "quality": "Creative/Generative",
        "favorable_planets": ['Sun', 'Moon', 'Mercury', 'Jupiter', 'Venus'],
        "neutral_planets": ['Mars'],
        "unfavorable_planets": ['Saturn', 'Rahu', 'Ketu']
        },
        "karaka": "Jupiter (Children/Wisdom)",
        "significations": {
            "physical": [
                "Stomach", "Upper Abdomen", "Pancreas", "Liver", "Gallbladder"
            ],
            "psychological": [
                "Intelligence (Buddhi)", "Creativity", "Romance/Love", "Logic", 
                "Judgment", "Speculative ability"
            ],
            "material": [
                "Children (Progeny)", "Speculation (Stocks/Gambling)", "Royalty/Authority", 
                "Ministers", "Higher Learning (Creative)", "Entertainment"
            ],
            "spiritual": [
                "Mantra Siddhi (Power of Mantras)", "Past Life Merit (Purva Punya)", 
                "Ishta Devata (Preferred Deity)", "Spiritual Practices"
            ]
        },
        "bphs_description": (
            "From the 5th House, ascertain children, intelligence, fame, and future. "
            "It is the house of Purva Punya (past life credit). Benefics here give intelligence "
            "and good progeny. Malefics cause loss of children or mental aberration. "
            "(BPHS Ch. 11)"
        ),
        "jaimini_perspective": (
            "Primary indicator of intelligence and capability to advise others (Mantri). "
            "Putra Karaka placement here is significant for lineage. Indicates love affairs."
        ),
        "garga_hora_insights": (
            "Garga calls it the 'House of Kingship' - indicating one's proximity to power "
            "and ability to rule. It governs digestion (Jataragni) - both food and ideas."
        ),
        "nadi_attributes": {
            "karmic_indicator": "The distinct storehouse of merit valid for this life.",
            "past_life_link": "Children are past-life connections returning. Ancestral blessings.",
            "bhrigu_observation": "Afflictions here deny children or cause stomach ailments."
        },
        "physiodynamics": {
            "body_parts": ["Stomach", "Liver", "Pancreas", "Upper Intestines"],
            "systems": ["Digestive System"],
            "potential_diseases": ["Indigestion", "Diabetes", "Liver issues", "Stomach ulcers", "Acid reflux"]
        },
        "detailed_positives": [
            "Brilliant intellect and creativity",
            "Good progeny and happiness from children",
            "Success in speculation and investments",
            "Romantic fulfillment",
            "Mantra Siddhi and spiritual insights",
            "Ministerial or advisory positions"
        ],
        "detailed_negatives": [
            "Loss of children or fertility issues",
            "Poor judgment and gambling losses",
            "Stomach and liver diseases",
            "Romantic failures",
            "Mental confusion",
            "Lack of recognition for talents"
        ],
        "remedial_measures": {
            "deity": "Vishnu, Ishta Devata",
            "gemstone": "Yellow Sapphire (for Jupiter), Emerald (for Mercury)",
            "activity": "Chanting mantras, supporting students, worshipping family deity."
        },
        "favorable_planets": ['Sun', 'Moon', 'Mercury', 'Jupiter', 'Venus'],
        "neutral_planets": ['Mars'],
        "unfavorable_planets": ['Saturn', 'Rahu', 'Ketu']
    },
    6: {
        "name": "Enemies / Health",
        "sanskrit_name": "Shatru Bhava",
        "aliases": ["Ari", "Roga", "Rina", "Kshata", "Dwesha", "Vighna"],
        "classifications": {
            "primary": ["Dusthana (Evil)", "Upachaya (Improvement)", "Apoklima (Cadent)"],
            "secondary": ["Artha (Wealth)"],
            "purushartha": "Artha",
            "quality": "Struggle/Service",
        "favorable_planets": ['Sun', 'Mars', 'Saturn', 'Rahu', 'Ketu'],
        "neutral_planets": [],
        "unfavorable_planets": ['Moon', 'Mercury', 'Jupiter', 'Venus']
        },
        "karaka": "Mars (Enemies/Injuries), Saturn (Disease/Sorrow)",
        "significations": {
            "physical": [
                "Small Intestine", "Navel Region", "Lower Abdomen", "Kidneys (Upper)"
            ],
            "psychological": [
                "Competitiveness", "Anxiety", "Fear of enemies", "Service mentality", "Discipline"
            ],
            "material": [
                "Diseases (Acute)", "Enemies", "Debts (Rina)", "Litigation", "Service/Work", 
                "Employees/Servants", "Theft", "Maternal Uncle", "Pets"
            ],
            "spiritual": [
                "Seva (Selfless Service)", "Overcoming vices (Shadripu)", "Karma Yoga"
            ]
        },
        "bphs_description": (
            "The 6th House signifies maternal uncle, enemies, wounds, debts, and diseases. "
            "Malefics here are strong (Upachaya) and destroy enemies. Benefics may give poor "
            "health or debts, but can indicate good nature. It represents the obstacles "
            "one must overcome. (BPHS Ch. 11)"
        ),
        "jaimini_perspective": (
            "Look for legal battles and warfare here. It represents the 'Gyati' or kinsmen "
            "who may become enemies. The 6th from Arudha Lagna shows the nature of enemies."
        ),
        "garga_hora_insights": (
            "Garga emphasizes that the 6th is the house of 'Service'. A strong 6th house "
            "makes one a victor. A weak 6th house makes one a victim of disease and debt."
        ),
        "nadi_attributes": {
            "karmic_indicator": "Runanubandha (Karmic debts) to people and society.",
            "past_life_link": "Enemies are past-life debtors returning to settle scores.",
            "bhrigu_observation": "Afflicted 6th house is the primary source of 'Balarishta' (infant mortality) due to disease."
        },
        "physiodynamics": {
            "body_parts": ["Intestines", "Navel", "Appendix", "Kidneys"],
            "systems": ["Digestive (Absorption)", "Immune Response"],
            "potential_diseases": ["Hernia", "Appendicitis", "Constipation", "Kidney stones", "Wounds/Injuries"]
        },
        "detailed_positives": [
            "Victory over enemies and competition",
            "Freedom from debt and disease",
            "Success in service professions (medical, legal)",
            "Strong digestive fire",
            "Support from maternal relatives",
            "High discipline and work ethic"
        ],
        "detailed_negatives": [
            "Chronic debts and poverty",
            "Incurable or nagging diseases",
            "Harassment by enemies or litigation",
            "Accidents and injuries",
            "Mental anguish from conflicts",
            "Trouble from subordinates"
        ],
        "remedial_measures": {
            "deity": "Kartikeya (Conqueror), Hanuman (Strength)",
            "gemstone": "Usually avoided unless Lord is good.",
            "activity": "Charity to the sick, paying off debts promptly, serving animals."
        },
        "favorable_planets": ['Sun', 'Mars', 'Saturn', 'Rahu', 'Ketu'],
        "unfavorable_planets": ['Moon', 'Mercury', 'Jupiter', 'Venus']
    },
    7: {
        "name": "Spouse / Partnership",
        "sanskrit_name": "Kalatra Bhava",
        "aliases": ["Yuvati", "Dyuna", "Kama", "Madana", "Jamitra", "Chittottha"],
        "classifications": {
            "primary": ["Kendra (Angular)"],
            "secondary": ["Kama (Desire)"],
            "purushartha": "Kama",
            "quality": "Maraka (Death Inflicting)",
        "favorable_planets": ['Venus', 'Saturn'],
        "neutral_planets": ['Moon', 'Mercury', 'Jupiter'],
        "unfavorable_planets": ['Sun', 'Mars', 'Rahu', 'Ketu']
        },
        "karaka": "Venus (Spouse/Love), Jupiter (Husband in female chart)",
        "significations": {
            "physical": [
                "Lower Back", "Pelvis", "Kidneys", "Ovaries/Uterus", "Prostate", "Semen/Vagina"
            ],
            "psychological": [
                "Desire", "Passion", "Cooperation", "Diplomacy", "Other-orientedness"
            ],
            "material": [
                "Spouse (Wife/Husband)", "Business Partners", "Marriage", "Sexual Relations", 
                "Foreign Travel (Journeys)", "Trade/Commerce", "Public/Society"
            ],
            "spiritual": [
                "Divine Union", "Tantra (Sexual alchemy)", "Seeing God in others"
            ]
        },
        "bphs_description": (
            "From the 7th, consider the wife (spouse), travel, trade, and loss of sight. "
            "It is a Maraka sthana. Benefics here give a beautiful and virtuous spouse. "
            "Malefics cause marital distress, multiple marriages, or loss of spouse. "
            "(BPHS Ch. 11)"
        ),
        "jaimini_perspective": (
            "The 7th from Upapada Lagna is crucial for spouse details. It represents the "
            "nature of worldly desires and interaction with the public."
        ),
        "garga_hora_insights": (
            "Garga says: 'The 7th governs the \"Path\" (travel). It shows the sunset of life "
            "(being 7th from rising).' Sexual morality is judged here."
        ),
        "nadi_attributes": {
            "karmic_indicator": "Karma with partners. The spouse is a karmic mirror.",
            "past_life_link": "Marriage partners are often soul-mates or karmic adversaries.",
            "bhrigu_observation": "Afflictions here (Kuujadosha, etc.) cause delay or deny marriage."
        },
        "physiodynamics": {
            "body_parts": ["Pelvis", "Lumbar Region", "Internal Reproductive Organs", "Urinary Tract"],
            "systems": ["Reproductive System", "Urinary System"],
            "potential_diseases": ["Venereal diseases", "Kidney failure", "Back pain", "Infertility", "Urinary infections"]
        },
        "detailed_positives": [
            "Happy and prosperous marriage",
            "Beautiful and supportive spouse",
            "Success in business partnerships",
            "Diplomatic skills and popularity",
            "Profitable foreign travels",
            "Personal charm"
        ],
        "detailed_negatives": [
            "Marital discord or divorce",
            "Loss of spouse or bachelorhood",
            "Sexual perversions or diseases",
            "Public disgrace",
            "Losses in partnerships",
            "Exile or wandering"
        ],
        "remedial_measures": {
            "deity": "Lakshmi-Narayana, Shiva-Parvati",
            "gemstone": "Diamond (for Venus)",
            "activity": "Honoring spouse, fidelity, donating clothes/perfumes."
        },
        "favorable_planets": ['Venus', 'Saturn'],
        "neutral_planets": ['Moon', 'Mercury', 'Jupiter'],
        "unfavorable_planets": ['Sun', 'Mars', 'Rahu', 'Ketu']
    },
    8: {
        "name": "Longevity / Transformation",
        "sanskrit_name": "Randhra Bhava",
        "aliases": ["Ayu", "Mrityu", "Chidra", "Vinasha", "Ashta", "Parabhav"],
        "classifications": {
            "primary": ["Dusthana (Evil)", "Panapara (Succedent)"],
            "secondary": ["Moksha (Liberation)"],
            "purushartha": "Moksha",
            "quality": "Hidden/Occult",
        "favorable_planets": ['Ketu'],
        "neutral_planets": ['Venus'],
        "unfavorable_planets": ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Saturn', 'Rahu']
        },
        "karaka": "Saturn (Longevity), Mars (Sudden Events)",
        "significations": {
            "physical": [
                "External Genitals", "Anus", "Rectum", "Excretory System", "Chronic ailments"
            ],
            "psychological": [
                "Fear", "Anxiety", "Secrets", "Introspection", "Research", "Intensity"
            ],
            "material": [
                "Longevity", "Death (Mode of)", "Inheritance", "Wills/Legacies", "Insurance", 
                "Sudden Events", "Accidents", "Bankruptcy", "Scandals", "Underground resources"
            ],
            "spiritual": [
                "Occult Knowledge", "Tantra", "Astrology", "Kundalini Awakening", 
                "Samadhi (Deep trace)", "Transformation of Consciousness"
            ]
        },
        "bphs_description": (
            "The 8th House signifies longevity, battle, enemies, forts, dead wealth (inheritance), "
            "and things that have happened and will happen (past/future knowledge). It is the house "
            "of mystery. Malefics here shorten life unless well aspected. Benefics gives a peaceful "
            "death. (BPHS Ch. 11)"
        ),
        "jaimini_perspective": (
            "Crucial for Ayurdaya (Longevity) calculation (Kakshya). It represents the break "
            "in the physical cycle. Also governs sudden financial gains (lotteries)."
        ),
        "garga_hora_insights": (
            "Garga calls it the 'House of Holes' (Chidra). It represents vulnerability and vital "
            "points (Marma). Planets here lose their strength to protect the native, except Saturn."
        ),
        "nadi_attributes": {
            "karmic_indicator": "The house of Sanchita Karma (accumulated karma) discharge.",
            "past_life_link": "Shows the cause of death in past life and unfinished business.",
            "bhrigu_observation": "Major source of chronic, undiagnosable diseases."
        },
        "physiodynamics": {
            "body_parts": ["Genitals", "Anus", "Colon", "Pelvic bones"],
            "systems": ["Excretory System", "Reproductive (External)"],
            "potential_diseases": ["Piles", "Fistula", "Venereal diseases", "Chronic structural pain", "Incurable diseases"]
        },
        "detailed_positives": [
            "Long life and vitality (if Saturn/Lord strong)",
            "Inheritance and unearned wealth",
            "Deep intuitive and occult powers",
            "Success in research and investigation",
            "Sexual magnetism",
            "Knowledge of past and future"
        ],
        "detailed_negatives": [
            "Short life or unnatural death",
            "Chronic/Long-term illnesses",
            "Sudden bankruptcy or loss of money",
            "Scandals and humiliation",
            "Accidents and surgeries",
            "Sexual dysfunction"
        ],
        "remedial_measures": {
            "deity": "Maha Mrityunjaya (Shiva), Bhairava",
            "gemstone": "Cat's Eye (for Ketu/Suddenness)",
            "activity": "Meditation, studying astrology/occult, respecting the dead."
        },
        "favorable_planets": ['Ketu'],
        "unfavorable_planets": ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Saturn', 'Rahu']
    },
    9: {
        "name": "Luck / Dharma",
        "sanskrit_name": "Dharma Bhava",
        "aliases": ["Bhagya", "Pitri", "Guru", "Tapa", "Puja", "Daiva"],
        "classifications": {
            "primary": ["Trikona (Trine)", "Apoklima (Cadent)"],
            "secondary": ["Dharma (Righteousness)"],
            "purushartha": "Dharma",
            "quality": "Grace/Protecting",
        "favorable_planets": ['Sun', 'Moon', 'Mercury', 'Jupiter', 'Venus'],
        "neutral_planets": ['Mars'],
        "unfavorable_planets": ['Saturn', 'Rahu', 'Ketu']
        },
        "karaka": "Jupiter (Guru/Fortune), Sun (Father/Dharma)",
        "significations": {
            "physical": [
                "Thighs", "Hips", "Femoral Arteries", "Bone Marrow"
            ],
            "psychological": [
                "Faith", "Optimism", "Morality", "Wisdom", "Philosophy", "Broad-mindedness"
            ],
            "material": [
                "Luck/Fortune", "Father", "Guru/Teacher", "Long Journeys", "Higher Education", 
                "Religion", "Temples", "Law/Justice", "Charity"
            ],
            "spiritual": [
                "Dharma (Right Path)", "Divine Grace", "Spiritual Merit", "Meditation (Tapas)", 
                "Initiation"
            ]
        },
        "bphs_description": (
            "The 9th House signifies fortune, religion, preceptor (Guru), father, and Auspiciousness. "
            "It is the strongest Trikona. Benefics here make the native fortunate, religious, and "
            "respected by kings. It destroys penury. (BPHS Ch. 11)"
        ),
        "jaimini_perspective": (
            "Shows the nature of ones Mantra and deity worship. It is the house of 'Protection'. "
            "Planets here essentially support the Lagna."
        ),
        "garga_hora_insights": (
            "Garga states: 'Without the 9th house, effort (3rd) is fruitless.' It represents "
            "divine support. A weak 9th house makes life a struggle regardless of talent."
        ),
        "nadi_attributes": {
            "karmic_indicator": "The absolute measure of Punya (merit) from past lives.",
            "past_life_link": "Father and Guru are karmic guides appearing again.",
            "bhrigu_observation": "Afflictions here curse the native with bad luck (Daiva Dosha)."
        },
        "physiodynamics": {
            "body_parts": ["Thighs", "Hips", "Femur"],
            "systems": ["Arterial Circulation (Lower body)"],
            "potential_diseases": ["Sciatica", "Hip fractures", "Paralysis of legs", "Tumors in thighs"]
        },
        "detailed_positives": [
            "Divine grace and extreme good luck",
            "Wisdom and philosophical depth",
            "Guidance from a true Guru",
            "Supportive and successful relative (Father)",
            "Long distance travel and pilgrimages",
            "Charitable and righteous nature"
        ],
        "detailed_negatives": [
            "Bad luck and misfortune",
            "Loss of father or Guru",
            "Irreligious or dogmatic nature",
            "Legal troubles",
            "Hip/Thigh injuries",
            "Struggle without reward"
        ],
        "remedial_measures": {
            "deity": "Vishnu, Guru, Ishta Devata",
            "gemstone": "Yellow Sapphire (for Jupiter)",
            "activity": "Respecting elders/Gurus, pilgrimages, following Dharma, charity."
        },
        "favorable_planets": ['Sun', 'Moon', 'Mercury', 'Jupiter', 'Venus'],
        "unfavorable_planets": ['Saturn', 'Rahu', 'Ketu']
    },
    10: {
        "name": "Career / Karma",
        "sanskrit_name": "Karma Bhava",
        "aliases": ["Rajya", "Mana", "Vyapara", "Agnya", "Meshurana", "Kirtana"],
        "classifications": {
            "primary": ["Kendra (Angular)"],
            "secondary": ["Artha (Wealth)"],
            "purushartha": "Artha",
            "quality": "Zenith/Action",
        "favorable_planets": ['Sun', 'Mars', 'Mercury', 'Jupiter', 'Saturn', 'Rahu'],
        "neutral_planets": ['Moon', 'Venus'],
        "unfavorable_planets": ['Ketu']
        },
        "karaka": "Sun (Power/Fame), Mercury (Trade), Saturn (Work/Karma), Jupiter (Growth)",
        "significations": {
            "physical": [
                "Knees", "Spine (Middle)", "Joints", "Bones"
            ],
            "psychological": [
                "Ambition", "Status consciousness", "Responsibility", "Authority", "Public duty"
            ],
            "material": [
                "Profession/Job", "Fame", "Status", "Government/State", "Father (South India)", 
                "Honor", "Promotion", "Commerce", "Administration"
            ],
            "spiritual": [
                "Karma Yoga (Action)", "Dharma in Society", "Purpose of Life (External)"
            ]
        },
        "bphs_description": (
            "The 10th House rules kingship, place, profession, honor, father (according to some), "
            "and sky. It is the highest point of the zodiac (Zenith). Planets here are strong "
            "and give specific effects related to activity. Benefics give success effortlessly; "
            "Malefics give success through hard work. (BPHS Ch. 11)"
        ),
        "jaimini_perspective": (
            "Determines the source of livelihood (Vritti). The planet influencing the 10th "
            "from Lagna, Moon, or Sun indicates the profession."
        ),
        "garga_hora_insights": (
            "Garga calls it the 'Agnya' (Command) sthana. A strong 10th house gives the power "
            "to command others. It signifies the lasting mark one leaves on the world."
        ),
        "nadi_attributes": {
            "karmic_indicator": "The Kriyaman Karma (action being done now).",
            "past_life_link": "Unfinished tasks from the past taken up again.",
            "bhrigu_observation": "Afflicted 10th house creates instability in career and knee trouble."
        },
        "physiodynamics": {
            "body_parts": ["Knees", "Patella", "Joints"],
            "systems": ["Skeletal System (Structure)"],
            "potential_diseases": ["Arthritis", "Knee injuries", "Joint pain", "Spinal issues", "Leprosy (rare)"]
        },
        "detailed_positives": [
            "High status and professional success",
            "Fame and public recognition",
            "Government favor and authority",
            "Leadership positions",
            "Success in trade and commerce",
            "Dutiful and respected life"
        ],
        "detailed_negatives": [
            "Loss of honor or disgrace",
            "Unemployment or career instability",
            "Trouble from government",
            "Knee problems",
            "Lack of purpose",
            "Scandals in public life"
        ],
        "remedial_measures": {
            "deity": "Matsya Avatar (Vishnu), Saturn (for work)",
            "gemstone": "Blue Sapphire (for Saturn - if favorable)",
            "activity": "Working hard, fulfilling duties, respecting authority, donating to workers."
        },
        "favorable_planets": ['Sun', 'Mars', 'Mercury', 'Jupiter', 'Saturn', 'Rahu'],
        "unfavorable_planets": ['Ketu']
    },
    11: {
        "name": "Gains / Income",
        "sanskrit_name": "Labha Bhava",
        "aliases": ["Aya", "Agamana", "Siddhi", "Vibhava", "Prapti"],
        "classifications": {
            "primary": ["Panapara (Succedent)", "Upachaya (Improvement)"],
            "secondary": ["Kama (Desire)"],
            "purushartha": "Kama",
            "quality": "Expansive",
        "favorable_planets": ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn', 'Rahu', 'Ketu'],
        "neutral_planets": [],
        "unfavorable_planets": []
        },
        "karaka": "Jupiter (Elder Sibling/Gains)",
        "significations": {
            "physical": [
                "Calves", "Shins", "Ankles", "Left Ear"
            ],
            "psychological": [
                "Hope", "Aspirations", "Goal-orientation", "Social nature", "Greed (sometimes)"
            ],
            "material": [
                "Income/Gains", "Profits", "Elder Siblings", "Friends", "Social Network", 
                "Awards", "Fulfillment of Desires", "Easy Money"
            ],
            "spiritual": [
                "Community Service", "Universal Brotherhood", "Siddhi (Spiritual Powers - occasional)"
            ]
        },
        "bphs_description": (
            "The 11th House signifies all kinds of gains, earnings, bad desires (sometimes), "
            "and elder brother. It represents the realization of hopes. Planets here are "
            "generally auspicious as it is the highest Upachaya. Even Malefics here give wealth. "
            "(BPHS Ch. 11)"
        ),
        "jaimini_perspective": (
            "The 11th is the house of 'Hara' (destruction) of the 12th (Loss), hence it is gain. "
            "Argala from 11th obstructs the 12th. It shows the source of gains."
        ),
        "garga_hora_insights": (
            "Garga says: 'The Labha Bhava is the house of fulfillment.' Whatever is promised "
            "by the chart comes to fruition here. Afflictions here block the final receipt of karma."
        ),
        "nadi_attributes": {
            "karmic_indicator": "The fruits of labor (Karma Phala). The reward system.",
            "past_life_link": "Friends and elder siblings are karmic allies.",
            "bhrigu_observation": "Afflictions here can cause ear trouble or trouble to elder siblings."
        },
        "physiodynamics": {
            "body_parts": ["Calves", "Shins", "Left Ear", "Ankles"],
            "systems": ["Circulatory (Peripheral)", "Locomotive (Lower legs)"],
            "potential_diseases": ["Varicose veins", "Leg pains", "Ear infections", "Circulatory issues"]
        },
        "detailed_positives": [
            "Great Wealth and multiple income sources",
            "Fulfillment of all desires",
            "Helpful and influential friends",
            "Support from elder siblings",
            "Awards and honors",
            "Success in all undertakings"
        ],
        "detailed_negatives": [
            "Fluctuating or blocked income",
            "Treacherous friends",
            "Trouble to/from elder siblings",
            "Ear ailments",
            "Greed and materialism",
            "Unsatisfied cravings"
        ],
        "remedial_measures": {
            "deity": "Kubera (Lord of Wealth), Maha Lakshmi",
            "gemstone": "Yellow Sapphire (for Jupiter)",
            "activity": "Networking, charity to groups, treating friends well."
        },
        "favorable_planets": ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn', 'Rahu', 'Ketu'],
        "unfavorable_planets": []
    },
    12: {
        "name": "Loss / Liberation",
        "sanskrit_name": "Vyaya Bhava",
        "aliases": ["Moksha", "Rina", "Antya", "Prantya", "Sayana", "Bandha"],
        "classifications": {
            "primary": ["Dusthana (Evil)", "Apoklima (Cadent)"],
            "secondary": ["Moksha (Liberation)"],
            "purushartha": "Moksha",
            "quality": "Dissolution/Isolation",
        "favorable_planets": ['Venus', 'Saturn', 'Ketu'],
        "neutral_planets": [],
        "unfavorable_planets": ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Rahu']
        },
        "karaka": "Saturn (Sorrow/Loss), Venus (Bed Pleasures), Ketu (Moksha)",
        "significations": {
            "physical": [
                "Feet", "Left Eye", "Sleep", "Sexual Energy (Expenditure)"
            ],
            "psychological": [
                "Detachment", "Escapism", "Dreams", "Subconscious", "Solitude", "Fantasy"
            ],
            "material": [
                "Expenses", "Losses", "Hospitals", "Prisons", "Foreign Lands", 
                "Bed Pleasures", "Charity (Giving away)", "Secret Enemies", "Exile"
            ],
            "spiritual": [
                "Moksha (Liberation)", "Meditation", "Ashrams", "Enlightenment", 
                "Astral Travel", "Charity (Dana)"
            ]
        },
        "bphs_description": (
            "The 12th House signifies expenses, history of enemies, one's own death (nature of), "
            "sleep, and bedding. It is the house of 'Vyaya' (Decay/Loss). Benefics here give "
            "good sleep and bed pleasures (Shayana Sukha). Malefics indicate hellish mind, "
            "imprisonment, or heavy expenses. (BPHS Ch. 11)"
        ),
        "jaimini_perspective": (
            "Crucial for Ishta Devata (12th from Karakamsha). It shows the path of the soul "
            "after death. Also signifies 'Pada' (Feet/Abode)."
        ),
        "garga_hora_insights": (
            "Garga calls it the 'House of Final Exit'. It indicates how one leaves the world "
            "and what one leaves behind. It governs 'Sayana' - Sexual enjoyment and Sleep."
        ),
        "nadi_attributes": {
            "karmic_indicator": "The house of Karmic Dissolution. Paying off final debts.",
            "past_life_link": "Indicates the nature of the previous death or the state 'between' lives.",
            "bhrigu_observation": "Afflicted 12th house causes insomnia and foot defects."
        },
        "physiodynamics": {
            "body_parts": ["Feet", "Toes", "Left Eye"],
            "systems": ["Lymphatic System", "Sleep Cycle"],
            "potential_diseases": ["Insomnia", "Foot injuries", "Eye defects", "Psychological disorders", "Addictions"]
        },
        "detailed_positives": [
            "Spiritual liberation and enlightenment",
            "Foreign residency or travel",
            "Sexual fulfillment (Bed pleasures)",
            "Charitable nature",
            "Good sleep and dreams",
            "Success in foreign lands"
        ],
        "detailed_negatives": [
            "Imprisonment or confinement",
            "Heavy financial losses",
            "Insomnia and nightmares",
            "Addictions and vices",
            "Secret enemies and plots",
            "Left eye blindness or foot amputation"
        ],
        "remedial_measures": {
            "deity": "Vishnu (Anantasayana), Shiva",
            "gemstone": "Cat's Eye (for Ketu - for Moksha)",
            "activity": "Charity (Dana), meditation, sleep hygiene, visiting foreign lands or ashrams."
        },
        "favorable_planets": ['Venus', 'Saturn', 'Ketu'],
        "unfavorable_planets": ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Rahu']
    }
}
