"""
Astrological Knowledge Base - Planets (Grahas) & Upagrahas
Sources:
- BPHS (Brihat Parashara Hora Shastra) - Chapters 3 (Graha Swarupa), 25 (Upagrahas), 47 (Dashas)
- Jaimini Sutras - Karakas, Argalas
- Garga Hora - Planetary Effects
- Phaladeepika - Chapter 2 (Grahas), Chapter 25 (Upagrahas)
- Sage-Attributed Nadi Texts (Nadi Karakas)

This file contains an extremely detailed knowledge base for the 9 Navagrahas and
the 11 Primary Upagrahas (Sub-planets).
"""

PLANETS = {
    "Sun": {
        "name": "Sun",
        "sanskrit_name": "Surya",
        "synonyms": ["Aditya", "Arka", "Bhanu", "Ravi", "Dinakara", "Pusha", "Hiranyagarbha", "Savita"],
        "nature": {
            "guna": "Sattva (Dominant)",
            "element": "Fire (Agni)",
            "caste": "Kshatriya (Warrior)",
            "gender": "Male",
            "dosha": "Pitta (Bile)",
            "temperament": "Stable/Cruel",
            "malefic_benefic": "Natural Malefic (Krura) - due to heat"
        },
        "karakas": [
            "Soul (Atma)", "Father (Pitri)", "King/Government", "Authority",
            "Vitality (Ayu)", "Right Eye", "Willpower", "Fame", "Gold",
            "East Direction", "Intelligence (Prakriti)", "Bones", "Heart"
        ],
        "description": (
            "The King of the planetary cabinet. He represents the immutable soul (Atman) and "
            "physical vitality. A strong Sun confers leadership, purity, and strong constitution. "
            "He has honey-colored eyes, a square body, and scanty hair. He is intelligent and "
            "forceful. (BPHS Ch. 3)"
        ),
        "psychological_profile": {
            "strengths": ["Confidence", "Leadership", "Dignity", "Honesty", "Willpower"],
            "weaknesses": ["Arrogance", "Egoism", "Domineering nature", "Cruelty", "Pride"],
            "mental_tendencies": "Focus on self, desire for recognition, authoritative thinking."
        },
        "spiritual_significance": "Represents the Divine Self, the spark of God within. The path of Jnana Yoga.",
        "relationships": {
            "friends": ["Moon", "Mars", "Jupiter"],
            "neutrals": ["Mercury"],
            "enemies": ["Venus", "Saturn"]
        },
        "detailed_effects_by_dignity": {
            "exalted": "King-like status, supreme confidence, fame, strong father/bones.",
            "moolatrikona": "Organizational power, strong leadership, success in government.",
            "own_sign": "Independent, creative, respected, good vitality.",
            "debilitated": "Lack of confidence, ego issues, trouble from authority, weak father/eyes/heart."
        },
        "favorable_placement": {
            "houses": [10, 3, 6, 11], # 10th is Digbala
            "signs": ["Aries (Exalted)", "Leo (Own)", "Scorpio", "Sagittarius"]
        },
        "unfavorable_placement": {
            "signs": ["Libra (Debilitated)", "Taurus (Enemy)", "Capricorn (Enemy)", "Aquarius (Enemy)"],
            "houses": ["4th (Loss of direction)", "12th (Loss of ego/vitality)"]
        },
        "neutral_placement": {
            "signs": ["Gemini (Neutral)", "Virgo (Neutral)"],
            "houses": ["2nd (Accumulation)", "8th (Transformation)"]
        },
        "retrograde_effects": "N/A (Sun never retrogrades).",
        "combust_effects": "Sun causes combustion (Asta). Planets within orb lose their external power but may internalize their significations.",
        "avasthas": {
            "deep_infancy": "Weak vitality, lack of purpose.",
            "deep_old_age": "Mature wisdom but physical decay."
        }
    },
    "Moon": {
        "name": "Moon",
        "sanskrit_name": "Chandra",
        "synonyms": ["Soma", "Indu", "Shashi", "Nishakara", "Kumudini-Pati", "Rijanikara"],
        "nature": {
            "guna": "Sattva (Dominant)",
            "element": "Water (Jala)",
            "caste": "Vaishya (Merchant/Social)",
            "gender": "Female",
            "dosha": "Vata & Kapha",
            "temperament": "Fickle/Changeable",
            "malefic_benefic": "Natural Benefic (if waxing/bright), Malefic (if waning/dark)"
        },
        "karakas": [
            "Mind (Manas)", "Mother (Matru)", "Emotions", "Queen", "Fluids",
            "Left Eye", "General Well-being", "Face", "Sleep", "North-West Direction",
            "Psychology", "Blood", "Breasts"
        ],
        "description": (
            "The Queen. Represents the Mind and emotions. She is learned, round-bodied, "
            "beautiful, and lovely in speech. She is fickle-minded and lustful. "
            "A strong Moon gives emotional stability and popularity. (BPHS Ch. 3)"
        ),
        "psychological_profile": {
            "strengths": ["Empathy", "Adaptability", "Creativity", "Nurturing", "Intuition"],
            "weaknesses": ["Moodiness", "Insecurity", "Depression", "Over-sensitivity", "Irrationality"],
            "mental_tendencies": "Constant thought flow, emotional reactions, social connection."
        },
        "spiritual_significance": "Divine Mother. The receptivity of the soul (Jiva). Path of Bhakti Yoga.",
        "relationships": {
            "friends": ["Sun", "Mercury"],
            "neutrals": ["Mars", "Jupiter", "Venus", "Saturn"],
            "enemies": []
        },
        "detailed_effects_by_dignity": {
            "exalted": "Stable mind, creative genius, wealthy, popular, high status mother.",
            "moolatrikona": "Strong emotional intelligence, nurturing, social success.",
            "own_sign": "Sensitive, intuitive, home-loving, protective.",
            "debilitated": "Mental anxiety, phobias, mother's ill-health, fickleness."
        },
        "favorable_placement": {
            "houses": [4, 1, 2, 5, 9, 11], # 4th is Digbala
            "signs": ["Taurus (Exalted)", "Cancer (Own)"]
        },
        "unfavorable_placement": {
            "signs": ["Scorpio (Debilitated)"],
            "houses": ["6th (Anxiety)", "8th (Fear/Psychosis)", "12th (Isolation)"]
        },
        "neutral_placement": {
            "signs": ["Aries (Neutral)", "Libra (Neutral)", "Sagittarius (Neutral)", "Capricorn (Neutral)", "Aquarius (Neutral)", "Pisces (Neutral)"],
            "houses": []
        },
        "retrograde_effects": "N/A (Moon never retrogrades).",
        "combust_effects": "The Moon is 'New Moon' (Amavasya). Very weak for worldly matters, strong for occult/tantra.",
        "avasthas": {
            "shayana": "Sleepiness, lethargy if afflicted.",
            "prakashana": "Generosity, fame."
        }
    },
    "Mars": {
        "name": "Mars",
        "sanskrit_name": "Mangala",
        "synonyms": ["Kuja", "Angaraka", "Bhauma", "Lohitanga", "Dhara-suta", "Skanda"],
        "nature": {
            "guna": "Tamas (Dominant)",
            "element": "Fire (Agni)",
            "caste": "Kshatriya (Warrior)",
            "gender": "Male",
            "dosha": "Pitta (Bile)",
            "temperament": "Cruel/Aggressive",
            "malefic_benefic": "Natural Malefic (Krura)"
        },
        "karakas": [
            "Courage (Parakrama)", "Younger Siblings", "Army/Commander", "Lands/Property",
            "Strength", "Violence", "Surgery", "Blood (Marrow)", "South Direction",
            "Logic", "Technical Skills", "Debts"
        ],
        "description": (
            "The Commander-in-Chief. He has blood-red eyes, a thin waist, and a fickle mind. "
            "He is liberal but bilious and prone to anger. He represents physical strength "
            "and the ability to overcome obstacles. (BPHS Ch. 3)"
        ),
        "psychological_profile": {
            "strengths": ["Bravery", "Initiative", "Willpower", "Focus", "Protectiveness"],
            "weaknesses": ["Anger", "Impulsiveness", "Aggression", "Violence", "Recklessness"],
            "mental_tendencies": "Logical, strategic, quick-tempered, goal-oriented."
        },
        "spiritual_significance": "The Spiritual Warrior. The drive to conquer internal enemies (Shadripu). Discipline.",
        "relationships": {
            "friends": ["Sun", "Moon", "Jupiter"],
            "neutrals": ["Venus", "Saturn"],
            "enemies": ["Mercury"]
        },
        "detailed_effects_by_dignity": {
            "exalted": "Invincible courage, high technical skill, landed property, disciplined.",
            "moolatrikona": "Strong drive, athletic, competitive success.",
            "own_sign": "Independent, bold, energetic.",
            "debilitated": "Cowardice or suppressed anger, blood diseases, bad debts, reckless behavior."
        },
        "favorable_placement": {
            "houses": [10, 3, 6, 11, 1], # 10th is Digbala
            "signs": ["Capricorn (Exalted)", "Aries (Moolatrikona)", "Scorpio (Own)"]
        },
        "unfavorable_placement": {
            "signs": ["Cancer (Debilitated)", "Gemini (Enemy)", "Virgo (Enemy)"],
            "houses": ["7th (Kuujadosha - Relationship conflict)", "8th (Accidents)", "12th (Violence/Losses)"]
        },
        "neutral_placement": {
            "signs": ["Taurus (Neutral)", "Libra (Neutral)", "Aquarius (Neutral)"],
            "houses": ["2nd", "11th"]
        },
        "retrograde_effects": "Unpredictable anger, twisted logic, unconventional methods of warfare.",
        "combust_effects": "Frustrated energy, irritation, inflammation, suppressed drive.",
        "avasthas": {
            "kopa": "Extreme anger.",
            "hasya": "Mockery."
        }
    },
    "Mercury": {
        "name": "Mercury",
        "sanskrit_name": "Budha",
        "synonyms": ["Saumya", "Rauhineya", "Tunga", "Vid", "Jna", "Kumar"],
        "nature": {
            "guna": "Rajas (Dominant)",
            "element": "Earth (Prithvi)",
            "caste": "Vaishya (Merchant)",
            "gender": "Neutral/Eunuch",
            "dosha": "Tridosha (Vata/Pitta/Kapha)",
            "temperament": "Mixed/Adaptable",
            "malefic_benefic": "Natural Benefic (if alone/with benefics), Malefic (if with malefics)"
        },
        "karakas": [
            "Speech (Vak)", "Intelligence (Buddhi)", "Communication", "Writing",
            "Mathematics", "Astrology", "Trade/Commerce", "Maternal Uncle", "Skin",
            "North Direction", "Humor", "Friendship"
        ],
        "description": (
            "The Prince. He is endowed with an attractive physique and the capacity to "
            "use words with many meanings. He is fond of fun and is learned. He governs "
            "intellect, speech, and communication. (BPHS Ch. 3)"
        ),
        "psychological_profile": {
            "strengths": ["Intelligence", "Wit", "Adaptability", "Eloquence", "Dexterity"],
            "weaknesses": ["Cunning", "Deceit", "Nervousness", "Indecision", "Superficiality"],
            "mental_tendencies": "Analytical, logical, curious, restless, communicative."
        },
        "spiritual_significance": "Discriminative Intellect (Viveka). The bridge between matter and spirit.",
        "relationships": {
            "friends": ["Sun", "Venus"],
            "neutrals": ["Mars", "Jupiter", "Saturn"],
            "enemies": ["Moon"]
        },
        "detailed_effects_by_dignity": {
            "exalted": "Brilliant intellect, humor, scientific genius, business success.",
            "moolatrikona": "Detailed analysis, critical thinking, linguistic ability.",
            "own_sign": "Smart, communicative, adaptable.",
            "debilitated": "Foolishness, nervous disorders, speech defects, bad decisions."
        },
        "favorable_placement": {
            "houses": [1, 10, 2, 4, 5, 9, 11], # 1st is Digbala
            "signs": ["Virgo (Exalted/Own)", "Gemini (Own)"]
        },
        "unfavorable_placement": {
            "signs": ["Pisces (Debilitated)", "Cancer (Enemy)"],
            "houses": ["6th (Nervous strain - sometimes good for details)", "8th (Good for research but bad for nerves)", "12th (Mental isolation)"]
        },
        "neutral_placement": {
            "signs": ["Aries (Neutral)", "Scorpio (Neutral)", "Sagittarius (Neutral)", "Capricorn (Neutral)", "Aquarius (Neutral)"],
            "houses": []
        },
        "retrograde_effects": "Deep thinker, unconventional logic, re-evaluates decisions, speech impediments.",
        "combust_effects": "Budhaditya Yoga (Brilliance) if close but not too close. If deep combustion -> Nervous burnout.",
        "avasthas": {
            "gamana": "Always moving.",
            "agumana": "Stationary/Fixed ideas."
        }
    },
    "Jupiter": {
        "name": "Jupiter",
        "sanskrit_name": "Guru",
        "synonyms": ["Brihaspati", "Vachaspati", "Jiva", "Suracharya", "Angirasa", "Ijya"],
        "nature": {
            "guna": "Sattva (Dominant)",
            "element": "Ether (Akasha)",
            "caste": "Brahmin (Priest)",
            "gender": "Male",
            "dosha": "Kapha (Phlegm)",
            "temperament": "Gentle/Benevolent",
            "malefic_benefic": "Natural Benefic (Subha) - The Greatest Benefic"
        },
        "karakas": [
            "Wisdom (Jnana)", "Children (Putra)", "Guru/Teacher", "Wealth (Dhana)",
            "Husband (Pati - in female charts)", "Religion", "Dharma", "Fat/Expansion",
            "North-East Direction", "Optimism", "Liver", "Hearing"
        ],
        "description": (
            "The Preceptor of Gods. He has a big body, tawny hair and eyes, and is intelligent. "
            "He is the bestower of wisdom, wealth, and happiness. He governs expansion and "
            "higher learning. (BPHS Ch. 3)"
        ),
        "psychological_profile": {
            "strengths": ["Wisdom", "Optimism", "Generosity", "Justice", "Faith"],
            "weaknesses": ["Hypocrisy", "Over-indulgence", "Blind faith", "Laziness", "Pomposity"],
            "mental_tendencies": "Philosophical, broad-minded, ethical, hopeful."
        },
        "spiritual_significance": "Divine Grace. The Guru principle. Expansion of consciousness.",
        "relationships": {
            "friends": ["Sun", "Moon", "Mars"],
            "neutrals": ["Saturn"],
            "enemies": ["Mercury", "Venus"]
        },
        "detailed_effects_by_dignity": {
            "exalted": "Supreme wisdom, saintly nature, great wealth, divine protection.",
            "moolatrikona": "Strong ethics, religious leadership, lucky children.",
            "own_sign": "Good nature, optimistic, wealthy, learned.",
            "debilitated": "Misguided philosophy, legal trouble, liver issues, trouble to children."
        },
        "favorable_placement": {
            "houses": [1, 5, 9, 2, 11, 4, 10], # 1st is Digbala
            "signs": ["Cancer (Exalted)", "Sagittarius (Moolatrikona)", "Pisces (Own)"]
        },
        "unfavorable_placement": {
            "signs": ["Capricorn (Debilitated)", "Gemini (Enemy)", "Virgo (Enemy)", "Taurus (Enemy)", "Libra (Enemy)"],
            "houses": ["6th (Health issues)", "8th (Humiliation/Scandal - though peaceful death)", "12th (Good for Moksha only)"]
        },
        "neutral_placement": {
            "signs": ["Aquarius (Neutral)"],
            "houses": ["3rd", "11th"]
        },
        "retrograde_effects": "Unconventional wisdom, questions dogma, returns to past life teachings.",
        "combust_effects": "Frustration in finding a Guru, wisdom not recognized, cynicism.",
        "avasthas": {
            "netrapani": "Financial gain.",
            "shayana": "Laziness."
        }
    },
    "Venus": {
        "name": "Venus",
        "sanskrit_name": "Shukra",
        "synonyms": ["Bhargava", "Bhrigu", "Sita", "Kavi", "Daityaguru", "Kamad"],
        "nature": {
            "guna": "Rajas (Dominant)",
            "element": "Water (Jala)",
            "caste": "Brahmin (Priest/Teacher)",
            "gender": "Female",
            "dosha": "Kapha & Vata",
            "temperament": "Easy-going/Pleasurable",
            "malefic_benefic": "Natural Benefic (Subha)"
        },
        "karakas": [
            "Spouse (Kalatra)", "Love/Romance", "Beauty", "Arts/Music", "Vehicles",
            "Luxury", "Semen/Potency (Virya)", "Kidneys", "South-East Direction",
            "Flowers", "Perfumes", "Poetry"
        ],
        "description": (
            "The Preceptor of Demons. He is beautiful, has long arms, broad chest, and is dark-haired. "
            "He is the embodiment of desire (Kama) and aesthetic enjoyment. He confers "
            "virility and artistic talent. (BPHS Ch. 3)"
        ),
        "psychological_profile": {
            "strengths": ["Diplomacy", "Refinement", "Affection", "Artistic sense", "Harmony"],
            "weaknesses": ["Lust", "Vanity", "Laziness", "Indulgence", "Superficiality"],
            "mental_tendencies": "Pleasure-seeking, compromise-oriented, aesthetic, social."
        },
        "spiritual_significance": "Divine Love (Prema). The path of Tantra and sublimation of desire.",
        "relationships": {
            "friends": ["Mercury", "Saturn"],
            "neutrals": ["Mars", "Jupiter"],
            "enemies": ["Sun", "Moon"]
        },
        "detailed_effects_by_dignity": {
            "exalted": "Supreme artistic talent, pure love, luxury, spiritual devotion (Bhakti).",
            "moolatrikona": "Strong relationships, comfort, vehicles, diplomatic success.",
            "own_sign": "Charming, artistic, balanced, wealthy.",
            "debilitated": "Perversions, marital discord, kidney issues, scandal."
        },
        "favorable_placement": {
            "houses": [4, 2, 5, 9, 11, 7, 12], # 4th is Digbala. 12th is exceptional for Venus (Bhoga).
            "signs": ["Pisces (Exalted)", "Libra (Moolatrikona)", "Taurus (Own)"]
        },
        "unfavorable_placement": {
            "signs": ["Virgo (Debilitated)", "Leo (Enemy)", "Cancer (Enemy)"],
            "houses": ["6th (Reproductive health issues - though can beat enemies through diplomacy)"]
        },
        "neutral_placement": {
            "signs": ["Aries (Neutral)", "Scorpio (Neutral)", "Sagittarius (Neutral)"],
            "houses": ["3rd", "8th"]
        },
        "retrograde_effects": "Intense passions, unconventional relationships, artistic genius, karmic love.",
        "combust_effects": "Frustration in love, lack of luxury, reproductive issues.",
        "avasthas": {
            "shayana": "Excessive indulgence.",
            "upavesana": "Material comfort."
        }
    },
    "Saturn": {
        "name": "Saturn",
        "sanskrit_name": "Shani",
        "synonyms": ["Manda", "Sauri", "Chayaputra", "Yama", "Pangu", "Asita", "Suryaputra", "Senasuru", "Kona", "Krishna", "Shanaiścharam"],
        "nature": {
            "guna": "Tamas (Dominant)",
            "element": "Air (Vayu)",
            "caste": "Shudra (Worker/Service)",
            "gender": "Neutral (Eunuch)",
            "dosha": "Vata (Wind)",
            "temperament": "Cruel/Sorrowful/Cold",
            "malefic_benefic": "Natural Malefic (Krura) - The Great Malefic"
        },
        "karakas": [
            "Longevity (Ayush)", "Death (Mrityu)", "Sorrow/Grief", "Labor/Work",
            "Discipline", "Delay", "Obstacles", "Separation", "Old Age", "West Direction",
            "Minerals/Iron", "Nerves", "Legs/Feet"
        ],
        "description": (
            "The Son of Chaya (Shadow). He is dark, lame, deep-set eyes, and has a emaciated body. "
            "He is cruel and has no pity. He causes grief, poverty, and death, but also "
            "confers detachment and renunciation. (BPHS Ch. 3)"
        ),
        "psychological_profile": {
            "strengths": ["Patience", "Discipline", "Perseverance", "Realism", "Detachment"],
            "weaknesses": ["Pessimism", "Depression", "Fear", "Rigidity", "Coldness"],
            "mental_tendencies": "Serious, cautious, slow, melancholic, skeptical."
        },
        "spiritual_significance": "Renunciation (Vairagya). The Karmic Taskmaster. Forces growth through suffering.",
        "relationships": {
            "friends": ["Mercury", "Venus"],
            "neutrals": ["Jupiter"],
            "enemies": ["Sun", "Moon", "Mars"]
        },
        "detailed_effects_by_dignity": {
            "exalted": "Leader of masses, disciplined success, long life, constructive labor.",
            "moolatrikona": "Strong work ethic, organizational skill, duty-bound.",
            "own_sign": "Responsible, steady, reliable.",
            "debilitated": "Fear, humiliation, poverty, chronic disease, servitude."
        },
        "favorable_placement": {
            "houses": [7, 3, 6, 10, 11, 8, 12], # 7th is Digbala. 3,6,11 Upachaya are best.
            "signs": ["Libra (Exalted)", "Aquarius (Moolatrikona)", "Capricorn (Own)"]
        },
        "unfavorable_placement": {
            "signs": ["Aries (Debilitated)", "Leo (Enemy)", "Cancer (Enemy)", "Scorpio (Enemy)"],
            "houses": ["1st (Pessimism/Health)", "4th (Sorrow/Heart)", "5th (Melancholy/Childlessness)"]
        },
        "neutral_placement": {
            "signs": ["Sagittarius (Neutral)", "Pisces (Neutral)"],
            "houses": ["2nd", "9th"]
        },
        "retrograde_effects": "Intense karma, delays are exaggerated or surprisingly removed, rigid nature.",
        "combust_effects": "Bitter, frustrated, feels oppressed by authority, chronic health issues.",
        "avasthas": {
            "nidra": "Laziness/Inefficiency.",
            "bhojana": "Hunger/Poverty."
        }
    },
    "Rahu": {
        "name": "Rahu",
        "sanskrit_name": "Rahu",
        "synonyms": ["Tama", "Agu", "Asura", "Phani", "Svarbhanu", "Vidhuntuda"],
        "nature": {
            "guna": "Tamas (Dominant)",
            "element": "Air (Vayu) - undefined/smoky",
            "caste": "Outcaste (Mleccha)",
            "gender": "Female (some say Neutral)",
            "dosha": "Vata (Wind)",
            "temperament": "Cruel/Deceptive",
            "malefic_benefic": "Natural Malefic (Papagraha)"
        },
        "karakas": [
            "Obsession", "Illusion (Maya)", "Foreigners", "Poisons", "Snakes",
            "Technology", "Innovation", "Rebellion", "South-West Direction",
            "Skin diseases", "Phobias", "Ambition"
        ],
        "description": (
            "The North Node. He has a smoky appearance, is blue-bodied, and lives in forests. "
            "He is terrible and frightful. He represents worldly desire, obsession, and mass "
            "trends. He behaves like Saturn. (BPHS Ch. 3)"
        ),
        "psychological_profile": {
            "strengths": ["Innovation", "Ambition", "Out-of-box thinking", "Fearlessness"],
            "weaknesses": ["Obsession", "Addiction", "Paranoia", "Deceit", "Restlessness"],
            "mental_tendencies": "Unconventional, ambitious, cunning, dissatisfied."
        },
        "spiritual_significance": "The Attachment to Maya. The force that propels incarnation.",
        "relationships": {
            "friends": ["Jupiter", "Venus", "Saturn"],
            "neutrals": ["Mercury"],
            "enemies": ["Sun", "Moon", "Mars"],
            "note": "Consensus of Garga Hora / Jaimini / Nadi (BPHS silent)"
        },
        "detailed_effects_by_dignity": {
            "exalted": "Mighty ambition realized, foreign success, technical genius (Taurus).",
            "moolatrikona": "Strong drive, unconventional success, occult power (Gemini).",
            "own_sign": "Independent, clever, scientific (Aquarius, Virgo).",
            "debilitated": "Madness, addiction, phobias, humiliation, loss of direction (Scorpio)."
        },
        "favorable_placement": {
            "houses": [3, 6, 10, 11], # Upachayas are best.
            "signs": ["Taurus (Exalted)", "Gemini (Moolatrikona)", "Aquarius (Own)", "Virgo (Own - variant)"]
        },
        "unfavorable_placement": {
            "signs": ["Scorpio (Debilitated)", "Aries (Enemy)", "Leo (Enemy)", "Cancer (Enemy)"],
            "houses": ["8th (Spiritual or occult but danger)", "4th (Heart trouble/Unhappiness)"]
        },
        "neutral_placement": {
            "signs": ["Aries (Neutral)", "Sagittarius (Neutral)", "Capricorn (Neutral)", "Pisces (Neutral)", "Libra (Neutral)"],
            "houses": []
        },
        "retrograde_effects": "Always retrograde. Direct motion is rare and very karmic.",
        "combust_effects": "N/A (Rahu eclipses the Sun).",
        "avasthas": {}
    },
    "Ketu": {
        "name": "Ketu",
        "sanskrit_name": "Ketu",
        "synonyms": ["Sikhi", "Dhvaja", "Brahma", "Mokshakaraka", "Shikhi"],
        "nature": {
            "guna": "Tamas (Dominant) - Leading to transcendence",
            "element": "Fire (Agni)",
            "caste": "Mixed",
            "gender": "Neutral",
            "dosha": "Pitta (Bile)",
            "temperament": "Cruel/Detached",
            "malefic_benefic": "Natural Malefic (Papagraha) - but Moksha Karaka"
        },
        "karakas": [
            "Liberation (Moksha)", "Detachment", "Asceticism", "Occult", "Mathematics",
            "Micro-organisms", "Injuries/Cuts", "Dogs", "Maternal Grandfather",
            "Electronics", "Subtle world"
        ],
        "description": (
            "The South Node. He has a serpentine body and is headless. He is smoky and "
            "vari-colored. He represents detachment, loss, and spiritual liberation. "
            "He behaves like Mars. (BPHS Ch. 3)"
        ),
        "psychological_profile": {
            "strengths": ["Detachment", "Intuition", "Concentration", "Insight", "Non-attachment"],
            "weaknesses": ["Apathy", "Confusion", "Self-destruction", "Isolation", "Unpredictability"],
            "mental_tendencies": "Introverted, abstract, critical, dissatisfied with matter."
        },
        "spiritual_significance": "The Breaker of Forms. The force of liberation and enlightenment.",
        "relationships": {
            "friends": ["Mars", "Venus", "Saturn"],
            "neutrals": ["Mercury", "Jupiter"],
            "enemies": ["Sun", "Moon"],
            "note": "Consensus of Garga Hora / Jaimini / Nadi (BPHS silent)"
        },
        "detailed_effects_by_dignity": {
            "exalted": "Deep spiritual insight, occult powers, liberation (Scorpio).",
            "moolatrikona": "Strong intuition, successful renunciation (Sagittarius).",
            "own_sign": "Detached, mystical (Scorpio, Pisces).",
            "debilitated": "Mental confusion, phantom pains, loss without wisdom (Taurus)."
        },
        "favorable_placement": {
            "houses": [12, 8, 9, 5], # Moksha houses.
            "signs": ["Scorpio (Exalted/Own)", "Sagittarius (Moolatrikona)", "Pisces (Own - variant)"]
        },
        "unfavorable_placement": {
            "signs": ["Taurus (Debilitated)", "Cancer (Enemy)", "Leo (Enemy)"],
            "houses": ["2nd (Loss of wealth/speech)", "4th (Unhappiness)"]
        },
        "neutral_placement": {
            "signs": ["Gemini (Neutral)", "Virgo (Neutral)", "Aries (Friend)", "Capricorn (Friend)", "Aquarius (Friend)", "Libra (Friend)"],
            "houses": []
        },
        "retrograde_effects": "Always retrograde.",
        "combust_effects": "N/A (Ketu eclipses the Sun).",
        "avasthas": {}
    }
}

# -----------------------------------------------------------------------------
# UPAGRAHAS (Sub-Planets) - Vital for Detailed Analysis
# Sources: BPHS Ch. 25, Phaladeepika Ch. 25
# -----------------------------------------------------------------------------

UPAGRAHAS = {
    "Mandi": {
        "name": "Mandi",
        "sanskrit_name": "Mandi",
        "aliases": ["Manda"],
        "calculation": "Derived from Saturday (Saturn's son). Rises at a specific Ghatika during day/night.",
        "nature": "Highly Malefic. Causes death, poison, and heavy karma.",
        "description": "The most dreaded Upagraha. Represents the toxic aspect of Saturn.",
        "effects": "Destroys the bhava it occupies. Good only in 11th (gains) and sometimes 6th (enemies).",
        "remedy": "Worship of Lord Shiva (Mrityunjaya) or Snake deities.",
        "own_sign": "Aquarius (Kumbha) - shared with Saturn (BPHS Tradition)",
        "bphs_notes": "Counted among Kaal-velas. Strong malefic indicator."
    },
    "Gulika": {
        "name": "Gulika",
        "sanskrit_name": "Gulika",
        "aliases": [],
        "calculation": "Derived from Saturday. Often considered same as Mandi but calculated differently in South India.",
        "nature": "Malefic. Son of Saturn.",
        "description": "Slow moving, causing delays and obstructions.",
        "effects": "Similar to Saturn but more instinctual. Causes lethargy and obstacles.",
        "remedy": "Lighting sesame oil lamps on Saturdays.",
        "own_sign": "Aquarius (Kumbha) - often treated same as Mandi",
        "bphs_notes": "BPHS Ch. 25 associates Gulika with Aquarius in some recensions."
    },
    "Kaala": {
        "name": "Kaala",
        "sanskrit_name": "Kaala",
        "aliases": [],
        "calculation": "Derived from Sunday (Sun).",
        "nature": "Malefic. Time/Death aspect of Sun.",
        "description": "Represents the destructive power of Time.",
        "effects": "Destroys vitality and brings sudden challenges.",
        "remedy": "Surya Namaskar and Aditya Hridaya Stotram."
    },
    "Mrityu": {
        "name": "Mrityu",
        "sanskrit_name": "Mrityu",
        "aliases": [],
        "calculation": "Derived from Tuesday (Mars).",
        "nature": "Malefic. Death aspect of Mars.",
        "description": "Represents sudden shocks and accidents.",
        "effects": "Danger to life, injuries, surgeries.",
        "remedy": "Worship of Narasimha or Kartikeya.",
        "own_sign": "Scorpio (Vrischika)",
        "bphs_notes": "Represents the death-tone of Mars."
    },
    "Arthaprahara": {
        "name": "Arthaprahara",
        "sanskrit_name": "Arthaprahara",
        "aliases": ["Ardhaprahara", "Ardhapraha"],
        "calculation": "Derived from Wednesday (Mercury).",
        "nature": "Benefic. Economic aspect of Mercury.",
        "description": "Related to wealth and managing resources.",
        "effects": "Good for finance and commerce.",
        "remedy": "Vishnu Sahasranama.",
        "own_sign": "Gemini (Mithuna)",
        "bphs_notes": "Associated with wealth obstruction or loss if afflicted."
    },
    "Yamaghantaka": {
        "name": "Yamaghantaka",
        "sanskrit_name": "Yamaghantaka",
        "aliases": ["Yamakantaka"],
        "calculation": "Derived from Thursday (Jupiter).",
        "nature": "Benefic. Son of Jupiter.",
        "description": "Gives auspicious results similar to Jupiter but lesser intensity.",
        "effects": "Promotes learning, progeny, and ritual success.",
        "remedy": "Chanting Guru Mantra.",
        "own_sign": "Sagittarius (Dhanu)",
        "bphs_notes": "Can protect when supported, acts like a benefic sub-planet."
    },
    "Dhuma": {
        "name": "Dhuma",
        "sanskrit_name": "Dhuma",
        "aliases": [],
        "calculation": "Sun's Longitude + 133 deg 20 min.",
        "nature": "Malefic. 'Smoke'.",
        "description": "Causes confusion, cloudiness, and heat.",
        "effects": "Trouble to eyes, fire hazards, mental heat.",
        "remedy": "Cooling measures, water charity."
    },
    "Vyatipata": {
        "name": "Vyatipata",
        "sanskrit_name": "Vyatipata",
        "aliases": ["Patha"],
        "calculation": "360 deg - (Dhuma's Longitude).",
        "nature": "Highly Malefic. 'Calamity'.",
        "description": "Indicates sudden reversals and falls.",
        "effects": "Proneness to accidents, falls from height, sudden bad luck.",
        "remedy": "Rudra Abhishekam."
    },
    "Parivesha": {
        "name": "Parivesha",
        "sanskrit_name": "Parivesha",
        "aliases": ["Paridhi"],
        "calculation": "Vyatipata + 180 deg.",
        "nature": "Malefic. 'Halo' or 'Enclosure'.",
        "description": "Represents bondage and restriction.",
        "effects": "Fear, imprisonment, social stigma.",
        "remedy": "Prayers to Mother Goddess (Durga)."
    },
    "Indrachapa": {
        "name": "Indrachapa",
        "sanskrit_name": "Indrachapa",
        "aliases": ["Kodanda", "Indradhanus"],
        "calculation": "360 deg - (Parivesha's Longitude).",
        "nature": "Benefic. 'Rainbow'.",
        "description": "Associated with Venus effects.",
        "effects": "Gives luxury but temporary status.",
        "remedy": "Vow of silence (Mauna)."
    },
    "Upaketu": {
        "name": "Upaketu",
        "sanskrit_name": "Upaketu",
        "aliases": ["Sikhi", "Ketu", "Dhwaja"],
        "calculation": "Indrachapa + 16 deg 40 min.",
        "nature": "Malefic. Associated with Ketu.",
        "description": "Sudden endings.",
        "effects": "Unexpected losses, mystical experiences.",
        "remedy": "Ganesha worship."
    }
}
PLANETS["Upagrahas"] = UPAGRAHAS
