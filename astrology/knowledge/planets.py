"""
Astrological Knowledge Base - Planets (Grahas)
Sources: BPHS, Jaimini Sutras, Garga Hora, Sage-Nadi Texts
"""

PLANETS = {
    # -------------------------------------------------------------------------
    # 1. MAIN PLANETS (Grahas)
    # -------------------------------------------------------------------------
    "Sun": {
        "name": "Sun",
        "sanskrit_name": "Surya",
        "synonyms": ["Aditya", "Arka", "Bhanu", "Ravi", "Dinakara", "Pusha"],
        "nature": {
            "guna": "Sattva (Dominant) - Inspires truth",
            "element": "Fire (Agni) - Purification/Vision",
            "caste": "Kshatriya (Royal Warrior)",
            "gender": "Male",
            "dosha": "Pitta (Bile/Heat)"
        },
        "karakas": [
            "Soul (Atma/Sarvatma)", "Father (Pitri)", "King/Government", 
            "Authority", "Health/Vitality (Ayu-Karaka for vitality)", 
            "Right Eye", "Willpower", "Fame", "Gold", "East Direction",
            "Temples"
        ],
        "description": "Honey-colored eyes, square body, clean habits, bilious, intelligent, masculine, has sparse hair, noble/regal demeanor. Represents the consistent, burning center of existence.",
        "relationships": {
            "friends": ["Moon", "Mars", "Jupiter"],
            "enemies": ["Venus", "Saturn", "Rahu", "Ketu"],
            "neutral": ["Mercury"]
        },
        "favorable_placement": {
            "houses": [10, 3, 6, 11], # Upachaya + Digbala (10th)
            "signs": ["Aries (Exalted)", "Leo (Own)", "Sagittarius", "Scorpio"]
        },
        "retrograde_effects": "N/A (Sun acts as the stationary reference for retrogradation, never retrograde).",
        "combust_effects": "The source of combustion. Planets close to Sun become 'Astangata' (set), losing their external expression but internalizing their qualities."
    },
    "Moon": {
        "name": "Moon",
        "sanskrit_name": "Chandra",
        "synonyms": ["Soma", "Indu", "Kumuda", "Nishakara"],
        "nature": {
            "guna": "Sattva",
            "element": "Water (Jala)",
            "caste": "Vaishya (Merchant/Social)",
            "gender": "Female",
            "dosha": "Vata & Kapha"
        },
        "karakas": [
            "Mind (Manas)", "Mother (Matru)", "Emotions", "Water", 
            "Public", "Nurturing", "Left Eye", "Blood/Fluids", 
            "Northwest Direction", "Pearls"
        ],
        "description": "Round body, beautiful appearance, learned, auspicious, windy & phlegmatic, peace-loving, fickle-minded, lustful. Represents the fluctuating, reflective nature of consciousness.",
        "relationships": {
            "friends": ["Sun", "Mercury"],
            "enemies": ["Rahu", "Ketu"], # Note: Moon has no enemies per some texts but Rahu/Ketu are definitive enemies.
            "neutral": ["Mars", "Jupiter", "Venus", "Saturn"]
        },
        "favorable_placement": {
            "houses": [4, 1, 2, 5, 9, 11], # 4th Digbala
            "signs": ["Taurus (Exalted)", "Cancer (Own)", "Gemini", "Leo", "Virgo"] # Friends with Sun/Mer
        },
        "retrograde_effects": "N/A (Moon is never retrograde).",
        "combust_effects": "Becomes 'Amavasya' (New Moon). Deeply internalized emotions, lack of maternal nourishment, weak vitality, intuitive but possibly depressive."
    },
    "Mars": {
        "name": "Mars",
        "sanskrit_name": "Mangala",
        "synonyms": ["Kuja", "Angaraka", "Bhauma", "Lohitanga"],
        "nature": {
            "guna": "Tamas (Action-oriented)",
            "element": "Fire (Agni)",
            "caste": "Kshatriya",
            "gender": "Male",
            "dosha": "Pitta"
        },
        "karakas": [
            "Strength/Energy (Bala)", "Siblings (Younger)", "Land/Property", 
            "Courage", "Weapons", "Enemies", "Logic/Debate", "Blood/Marrow", 
            "South Direction", "Operations/Surgery"
        ],
        "description": "Cruel but protective, blood-red eyes, thin waist, bilious, liberal but fierce, fickle-minded, youthful, warrior-like.",
        "relationships": {
            "friends": ["Sun", "Moon", "Jupiter"],
            "enemies": ["Mercury", "Rahu", "Ketu"],
            "neutral": ["Venus", "Saturn"]
        },
        "favorable_placement": {
            "houses": [3, 6, 10, 11], # Upachaya + 10th Digbala
            "signs": ["Capricorn (Exalted)", "Aries (Own)", "Scorpio (Own)", "Leo", "Sagittarius", "Pisces"]
        },
        "retrograde_effects": "Effect (Cheshta Bala): Extremely powerful (like an elephant used as a barrier - BPHS). Nadi: Twisted logic, aggressive energy turned inward or delayed results, unresolved anger.",
        "combust_effects": "Loss of fighting spirit or overly aggressive (irritated). Burnout, accidents, blood disorders, frustration."
    },
    "Mercury": {
        "name": "Mercury",
        "sanskrit_name": "Budha",
        "synonyms": ["Saumya", "Kumar", "Chandra-putra", "Vidushi"],
        "nature": {
            "guna": "Rajas (Active/Adaptable)",
            "element": "Earth (Prithvi)",
            "caste": "Vaishya (some say Shudra due to mixed nature)",
            "gender": "Neutral (Eunuch)",
            "dosha": "Tridosha (Mixed)"
        },
        "karakas": [
            "Intellect (Buddhi)", "Speech (Vak)", "Education (Vidya)", "Writing",
            "Commerce", "Mathematics", "Communication", "Friends/Maternal Uncle", 
            "Skin", "North Direction"
        ],
        "description": "Beautiful, fond of fun and laughter, master of words, mixed nature (takes nature of conjoined planet), yellowish complex.",
        "relationships": {
            "friends": ["Sun", "Venus"],
            "enemies": ["Moon"],
            "neutral": ["Mars", "Jupiter", "Saturn", "Rahu", "Ketu"]
        },
        "favorable_placement": {
            "houses": [1, 2, 4, 5, 10, 11], # 1st Digbala
            "signs": ["Virgo (Exalted/Own)", "Gemini (Own)", "Taurus", "Libra", "Leo"]
        },
        "retrograde_effects": "Cheshta Bala Strength. Nadi: 'Wry' wit, unconventional thinking, rethinking decisions, stuttering or rapid speech, reviewing the past.",
        "combust_effects": "Burned intellect - can lead to nervousness, indecision, or 'invisible' intelligence (genius not recognized). Skin issues."
    },
    "Jupiter": {
        "name": "Jupiter",
        "sanskrit_name": "Guru",
        "synonyms": ["Brihaspati", "Jiva", "Suracharya", "Vachaspati"],
        "nature": {
            "guna": "Sattva",
            "element": "Ether (Akasha)",
            "caste": "Brahmin (Priest)",
            "gender": "Male",
            "dosha": "Kapha"
        },
        "karakas": [
            "Wisdom (Gyana)", "Wealth (Dhana)", "Children (Putra)", "Guru/Teacher", 
            "Dharma", "Expansion", "Luck", "Fat/Liver", "Hearing", 
            "Northeast Direction", "Husband (in female charts)"
        ],
        "description": "Big body, tawny hair and eyes, phlegmatic, intelligent, learned in shastras, virtuous, broad-minded, benevolent.",
        "relationships": {
            "friends": ["Sun", "Moon", "Mars"],
            "enemies": ["Mercury", "Venus"],
            "neutral": ["Saturn", "Rahu", "Ketu"]
        },
        "favorable_placement": {
            "houses": [1, 5, 9, 2, 4, 10, 11], # 1st Digbala
            "signs": ["Cancer (Exalted)", "Sagittarius (Own)", "Pisces (Own)", "Aries", "Leo", "Scorpio"]
        },
        "retrograde_effects": "Strong Cheshta Bala. Nadi: Returns to clear past karma, unconventional wisdom, questioning traditional dogma, delayed progeny/wealth.",
        "combust_effects": "Clouded judgment, spiritual crisis, issues with children, liver problems, lack of optimism."
    },
    "Venus": {
        "name": "Venus",
        "sanskrit_name": "Shukra",
        "synonyms": ["Bhargava", "Kavi", "Sit", "Daityacharya"],
        "nature": {
            "guna": "Rajas",
            "element": "Water (Jala)",
            "caste": "Brahmin",
            "gender": "Female",
            "dosha": "Kapha & Vata"
        },
        "karakas": [
            "Wife (Kalatra)", "Love/Romance", "Arts/Beauty", "Vehicles (Vahana)", 
            "Luxury", "Sexual pleasure", "Semen/Ovaries (Virya)", "Kidneys/Eyes", 
            "Southeast Direction"
        ],
        "description": "Charming, beautiful eyes, curly hair, poetic, phlegmatic and windy, pleasure-seeking, master of arts.",
        "relationships": {
            "friends": ["Mercury", "Saturn", "Rahu", "Ketu"],
            "enemies": ["Sun", "Moon"],
            "neutral": ["Mars", "Jupiter"]
        },
        "favorable_placement": {
            "houses": [1, 2, 4, 5, 7, 9, 11, 12], # 4th Digbala, 12th Bhoga
            "signs": ["Pisces (Exalted)", "Taurus (Own)", "Libra (Own)", "Gemini", "Capricorn", "Aquarius"]
        },
        "retrograde_effects": "Strong Cheshta Bala. Nadi: Unusual romantic interests, rethinking values, intense but unconventional desires, re-evaluating relationships.",
        "combust_effects": "Frustration in love, perversions, lack of luxury, reproductive issues, kidney trouble."
    },
    "Saturn": {
        "name": "Saturn",
        "sanskrit_name": "Shani",
        "synonyms": ["Manda", "Sauri", "Pangu", "Yama"],
        "nature": {
            "guna": "Tamas",
            "element": "Air (Vayu)",
            "caste": "Shudra (Laborer)",
            "gender": "Neutral (Eunuch)",
            "dosha": "Vata (Cold/Dry)"
        },
        "karakas": [
            "Longevity (Ayu)", "Death", "Sorrow", "Discipline", "Labour", 
            "Grief", "Detachment", "Oil/Minerals", "Nerves/Bones", 
            "West Direction", "Servants"
        ],
        "description": "Dark/Black, emaciated, tall, lame, windy constitution, cruel, large teeth, lazy, hard-hearted, dirty habits.",
        "relationships": {
            "friends": ["Mercury", "Venus", "Rahu", "Ketu"],
            "enemies": ["Sun", "Moon", "Mars"],
            "neutral": ["Jupiter"]
        },
        "favorable_placement": {
            "houses": [3, 6, 7, 10, 11], # Upachaya + 7th Digbala
            "signs": ["Libra (Exalted)", "Capricorn (Own)", "Aquarius (Own)", "Taurus", "Gemini", "Virgo"]
        },
        "retrograde_effects": "Extremely strong Cheshta Bala. Nadi: 'Vakra' (twisted) karma, heavy burdens, persistent delays, or sudden reversal of fortune. Strong status but through struggle.",
        "combust_effects": "Loss of patience, pessimism, chronic disease, bone issues, utter dejection, oppression by authority."
    },
    "Rahu": {
        "name": "Rahu",
        "sanskrit_name": "Rahu",
        "synonyms": ["Tamas", "Bhujanga", "Asura", "Swarbhanu"],
        "nature": {
            "guna": "Tamas",
            "element": "Air (Vayu) - Undefined",
            "caste": "Outcaste (Mlechha)",
            "gender": "Female (some say Male)",
            "dosha": "Vata"
        },
        "karakas": [
            "Obsession", "Foreigners", "Poisons", "Illusion/Maya", 
            "Innovation", "Rebellion", "Electronics", "Sudden Events", 
            "Mass media", "Southwest Direction"
        ],
        "description": "Smoky appearance, forest-dwelling, terrible, intelligent but cunning, creates fear, heterodox.",
        "relationships": {
            "friends": ["Jupiter", "Venus", "Saturn"],
            "enemies": ["Sun", "Moon", "Mars"],
            "neutral": ["Mercury"]
        },
        "favorable_placement": {
            "houses": [3, 6, 10, 11], # Upachaya best
            "signs": ["Taurus (Exalted)", "Gemini (Moolatrikona)", "Aquarius (Own)", "Libra", "Virgo"]
        },
        "retrograde_effects": "Naturally Retrograde. (When 'Direct' or Stationary, results are unpredictable/explosive).",
        "combust_effects": "Technically eclipse-causing. When close to Sun, it eclipses logic (Sun) and creates intense obsession or confusion."
    },
    "Ketu": {
        "name": "Ketu",
        "sanskrit_name": "Ketu",
        "synonyms": ["Shikhi", "Dhvaja"],
        "nature": {
            "guna": "Tamas (leading to Moksha)",
            "element": "Fire (Agni) - Undefined",
            "caste": "Outcaste",
            "gender": "Neutral",
            "dosha": "Pitta"
        },
        "karakas": [
            "Detachment", "Moksha", "Occult", "Asceticism", 
            "Loss", "Mistakes", "Mathematics", "Hidden Wisdom", 
            "Flags", "Computers (Micro)"
        ],
        "description": "Similar to Mars, smoky/multi-colored, flag-like, headless, spiritual, intuitive, weird.",
        "relationships": {
            "friends": ["Mars", "Venus", "Saturn"],
            "enemies": ["Sun", "Moon"],
            "neutral": ["Mercury", "Jupiter"]
        },
        "favorable_placement": {
            "houses": [8, 12], # Moksha houses best
            "signs": ["Scorpio (Exalted)", "Sagittarius (Moolatrikona/Own)", "Pisces", "Virgo"]
        },
        "retrograde_effects": "Naturally Retrograde.",
        "combust_effects": "Usually invisible, but close to Sun suggests deep spiritual burning or total negation of ego."
    },
    
    # -------------------------------------------------------------------------
    # 2. UPAGRAHAS (Non-Luminous Planets) - BPHS Ch 25
    # -------------------------------------------------------------------------
    "Upagrahas": {
        "Mandi": {
            "name": "Mandi",
            "sanskrit_name": "Mandi",
            "nature": "Malefic (Son of Saturn)",
            "description": "Causes poison, slow death, heavy obstacles. Considered most malefic Upagraha.",
            "calculation": "Derived from Saturn's portion of the day/night.",
            "effects": "Destroys the bhavas it occupies, except the 11th where it brings gains through dubious means."
        },
        "Gulika": {
            "name": "Gulika",
            "sanskrit_name": "Gulika",
            "nature": "Malefic (Son of Saturn)",
            "description": "Very similar to Mandi. Causes downfall, cruelty, and misfortune.",
            "calculation": "Derived from Saturn's portion (Yamardha).",
            "effects": "Generally evil, causing deformity or misery. In Lagna, makes one cruel and uneducated."
        },
        "Dhuma": {
            "name": "Dhuma",
            "sanskrit_name": "Dhooma",
            "nature": "Malefic (Mars-like, Fiery)",
            "description": "Smoke/Fumes/Comet. Represents heat, fire hazards, and mental anguish.",
            "calculation": "Sun Longitude + 133°20' (4 Signs 13°20')",
            "effects": "Destroys work/karma. In Lagna: Valiant but wicked/short-tempered. Causes heat troubles."
        },
        "Vyatipata": {
            "name": "Vyatipata",
            "sanskrit_name": "Pata",
            "nature": "Malefic (Rahu-like, Sudden)",
            "description": "Falling/Calamity. Indicates sudden falls, insults, or reversals.",
            "calculation": "360° - Dhuma",
            "effects": "Destroys longevity if afflicting Moon. In Lagna: Troubled by miseries, cruel nature. Good in 3/6/11."
        },
        "Parivesha": {
            "name": "Parivesha",
            "sanskrit_name": "Paridhi",
            "nature": "Malefic (Moon-like halo, deceptive)",
            "description": "Halo/Circle around Sun/Moon. Associated with fear, water, and confinement.",
            "calculation": "Vyatipata + 180° (6 Signs)",
            "effects": "Destroys wisdom in Lagna. Causes fear or watery diseases. Good in 11th."
        },
        "Indrachapa": {
            "name": "Indrachapa",
            "sanskrit_name": "Indradhanus / Chapa",
            "nature": "Malefic (Rainbow, piercing)",
            "description": "Rainbow/Arrow. Sudden changes, sometimes auspicious but generally deceptive in Parashari context.",
            "calculation": "360° - Parivesha",
            "effects": "In Lagna: Wealthy and grateful (rare positive effect among Upagrahas). Generally creates flux."
        },
        "Upaketu": {
            "name": "Upaketu",
            "sanskrit_name": "Sikhi / Dhwaja",
            "nature": "Malefic (Ketu-like)",
            "description": "Comet/Banner suitable for renunciation or eccentric behavior.",
            "calculation": "Indrachapa + 16°40'",
            "effects": "Malefic. In Lagna: Skillful but potentially eccentric. Reversed indications."
        },
        
        # Kaala Velas (Sons of other planets) - strictly BPHS mentions
        "Kaala": {
            "name": "Kaala",
            "description": "Son of Sun. Malefic time force.",
        },
        "Mrityu": {
            "name": "Mrityu",
            "description": "Son of Mars. Associated with death-like suffering.",
        },
        "Arthaprahara": {
            "name": "Arthaprahara",
            "description": "Son of Mercury. Less malefic, related to loss of wealth.",
        },
        "Yamaghantaka": {
            "name": "Yamaghantaka",
            "description": "Son of Jupiter. Generally auspicious (only benefic Upagraha), gives luck/progeny.",
        },
        "Kodanda": {
            "name": "Kodanda", # Sometimes linked to Mandi/Gulika, redundant in some texts
             "description": "Often treated as Mandi or separate malefic point."
        }
    }
}
