"""
Astrological Knowledge Base - Zodiac Signs (Rashis)
Sources:
- BPHS (Brihat Parashara Hora Shastra) - Chapter 4 (Rashi descriptions)
- Jaimini Sutras - Rashi Aspects & Argala
- Garga Hora - Sign Attributes
- Sage-Attributed Nadi Texts (Bhrigu, Agastya, Nandi) for physical/karmic details

This file contains an extremely detailed knowledge base for the 12 Zodiac Signs.
"""

ZODIAC_SIGNS = {
    0: {
        "name": "Aries",
        "sanskrit_name": "Mesha",
        "synonyms": ["Aja", "Viswa", "Kriya", "Tamoora", "Adya", "Bhaya"],
        "ruler": "Mars",
        "element": "Fire (Agni)",
        "modality": "Movable (Chara)",
        "polarity": "Male (Odd)",
        "body_part": "Head",
        "symbol": "Ram",
        "nature": [
            "Prishthodaya (Rising with back)", "Violent (Ugra)", "Quadruped (Chatushpada)",
            "Kshatriya (Warrior)", "Rajasic", "Pitta (Bile)", "Eastern Direction", "Blood Red Color",
            "Strong at Night"
        ],
        "description": {
            "general": "The sign of the pioneer. Represents raw energy, initiative, and the spark of creation.",
            "bphs": "Blood-red in complexion, large body, four-footed, strong at night, resides in the east, relates to kings, wanders in hills.",
            "jaimini": "Sign of Dharma (Righteousness). Represents the soul's journey toward leadership and protection.",
            "garga": "The sign of Kings and Warriors. Quick thinkers but sometimes impulsive. Governs the brain.",
            "nadi": "Mesha natives often have a scar on the head or forehead. Destiny involves learning patience through action."
        },
        "attributes": {
            "physical": {
                "stature": "Middle stature, lean and muscular",
                "face": "Triangular face, prominent forehead, sharp eyes",
                "complexion": "Ruddy or copper heat",
                "marks": "Scar on head or temples",
                "constitution": "Hot, prone to fevers"
            },
            "psychological": {
                "strengths": ["Courage", "Initiative", "Honesty", "Leadership", "Resilience"],
                "weaknesses": ["Impulsiveness", "Anger", "Selfishness", "Impatience"],
                "mental_style": "Quick, direct, linear, instinctual",
                "emotional_pattern": "Passionate but short-lived anger"
            },
            "spiritual": {
                "lesson": "To channel aggression into spiritual protection.",
                "karmic_path": "Balance between action (Karma Yoga) and wisdom.",
                "nadi_insight": "Past life connection to military or leadership roles."
            }
        },
        "destiny_patterns": {
            "environment": "Mountains, Forests, Places with fire, Mines, Policed areas",
            "professions": "Military, Police, Surgery, Engineering, Sports, Mechanics",
            "relationships": "Needs a partner who can handle intensity but offer grounding (Libra)"
        },
        "planetary_nuances": {
            "exalted": "Sun (10 deg) - Supreme leadership",
            "debilitated": "Saturn (20 deg) - Frustration",
            "moolatrikona": "Mars (0-12 deg) - Warrior energy",
            "favorable": ['Sun (Friend)', 'Mars (Own)', 'Jupiter (Friend)', 'Ketu (Friend)'],
            "neutral": ['Moon (Neutral)', 'Mercury (Neutral)', 'Venus (Neutral)'],
            "unfavorable": ['Saturn (Enemy)', 'Rahu (Enemy)']
        }
    },
    1: {
        "name": "Taurus",
        "sanskrit_name": "Vrishabha",
        "synonyms": ["Uksha", "Go", "Tavuru", "Gokula", "Bhumi"],
        "ruler": "Venus",
        "element": "Earth (Prithvi)",
        "modality": "Fixed (Sthira)",
        "polarity": "Female (Even)",
        "body_part": "Face/Throat/Neck",
        "symbol": "Bull",
        "nature": [
            "Prishthodaya (Rising with back)", "Quadruped", "Vaishya (Merchant)", "Rajasic/Tamasic",
            "Vata (Wind)", "Southern Direction", "White Color", "Strong at Night"
        ],
        "description": {
            "general": "The sign of stability and accumulation. Represents wealth, speech, and endurance.",
            "bphs": "White complexion, large body, strong at night, resides in villages/farmlands, represents quadrupeds.",
            "jaimini": "Indicates accumulation of wealth through persistence. Throat represents nourishment.",
            "garga": "Tenacious and patient. Lovers of fine food and beauty.",
            "nadi": "Vrishabha natives often have a mole or mark on the neck or cheek. Resistant to change."
        },
        "attributes": {
            "physical": {
                "stature": "Short to medium, stout/stocky",
                "face": "Square or round, thick neck, beautiful eyes",
                "complexion": "Fair or wheatish",
                "marks": "Mole on neck/throat",
                "constitution": "Robust but prone to throat issues"
            },
            "psychological": {
                "strengths": ["Patience", "Loyalty", "Reliability", "Artistic sense", "Determination"],
                "weaknesses": ["Stubbornness", "Possessiveness", "Laziness", "Materialism"],
                "mental_style": "Practical, deliberate, slow to change mind",
                "emotional_pattern": "Stable, affectionate, slow to anger but furious if provoked"
            },
            "spiritual": {
                "lesson": "To find security within rather than in material things.",
                "karmic_path": "Cultivating devotion (Bhakti) through beauty and form.",
                "nadi_insight": "Past life connection to agriculture, finance, or arts."
            }
        },
        "destiny_patterns": {
            "environment": "Agricultural lands, Banks, luxury shops, Cattle sheds",
            "professions": "Banking, Farming, Singing, Arts, Jewelry, Perfumes",
            "relationships": "Seeks stability and sensual connection (Scorpio)"
        },
        "planetary_nuances": {
            "exalted": "Moon (3 deg), Rahu (BPHS)",
            "debilitated": "Ketu (BPHS-Inferred)",
            "moolatrikona": "Moon (4-30 deg)",
            "favorable": ['Mercury (Friend)', 'Venus (Own)', 'Saturn (Friend)', 'Rahu (Friend)', 'Ketu (Friend)'],
            "neutral": ['Moon (Neutral)', 'Mars (Neutral)'],
            "unfavorable": ['Sun (Enemy)', 'Jupiter (Enemy)']
        }
    },
    2: {
        "name": "Gemini",
        "sanskrit_name": "Mithuna",
        "synonyms": ["Dvandva", "Jituma", "Yuga", "Mithuna"],
        "ruler": "Mercury",
        "element": "Air (Vayu)",
        "modality": "Dual (Dwiswabhava)",
        "polarity": "Male (Odd)",
        "body_part": "Shoulders/Arms/Hands",
        "symbol": "Twins (Male & Female)",
        "nature": [
            "Shirshodaya (Rising with head)", "Biped (Human)", "Shudra (Service)", "Sattvic",
            "Tridosha (Mixed)", "Western Direction", "Green Color", "Strong at Night"
        ],
        "description": {
            "general": "The sign of duality and communication. Represents intellect, versatility, and curiosity.",
            "bphs": "Rise with head, dual form, resides in the west, fond of play/sports, intelligent.",
            "jaimini": "Significator of interaction and exchange. Represents the hands of the Cosmic Man.",
            "garga": "Skilled in mathematics, writing, and crafts. Adaptable nature.",
            "nadi": "Mithuna natives often have prominent veins on hands or marks on shoulders. Two distinct sides to personality."
        },
        "attributes": {
            "physical": {
                "stature": "Tall, upright, slender",
                "face": "Oval, quick moving eyes, sharp nose",
                "complexion": "Grass green (metaphorical) or wheatish",
                "marks": "Mole on shoulder/arm",
                "constitution": "Nervous, prone to respiratory issues"
            },
            "psychological": {
                "strengths": ["Intelligence", "Adaptability", "Wit", "Communication", "Versatility"],
                "weaknesses": ["Inconsistency", "Superficiality", "Nervousness", "Indecision"],
                "mental_style": "Analytical, multi-tasking, logical, curious",
                "emotional_pattern": "Intellectualizes emotions, can be detached"
            },
            "spiritual": {
                "lesson": "To find unity in duality and truth beyond words.",
                "karmic_path": "Spreading knowledge and connecting people.",
                "nadi_insight": "Past life connection to writing, trading, or messaging."
            }
        },
        "destiny_patterns": {
            "environment": "Cities, Parks, Gambling houses, Communication centers, Libraries",
            "professions": "Journalism, IT, Writing, Sales, Translation, Agency work",
            "relationships": "Needs intellectual stimulation and freedom (Sagittarius)"
        },
        "planetary_nuances": {
            "exalted": "None",
            "debilitated": "None",
            "moolatrikona": "Rahu (BPHS)",
            "favorable": ['Moon (Friend)', 'Mercury (Own)', 'Venus (Friend)', 'Saturn (Friend)'],
            "neutral": ['Sun (Neutral)', 'Rahu (Neutral)', 'Ketu (Neutral)'],
            "unfavorable": ['Mars (Enemy)', 'Jupiter (Enemy)']
        }
    },
    3: {
        "name": "Cancer",
        "sanskrit_name": "Karkata",
        "synonyms": ["Kulira", "Karkataka"],
        "ruler": "Moon",
        "element": "Water (Jala)",
        "modality": "Movable (Chara)",
        "polarity": "Female (Even)",
        "body_part": "Chest/Heart/Lungs",
        "symbol": "Crab",
        "nature": [
            "Prishthodaya", "Multiped (Centipede)", "Brahmin (Priest)", "Sattvic",
            "Kapha (Phlegm)", "Northern Direction", "Pale Red/Pink Color", "Strong at Night"
        ],
        "description": {
            "general": "The sign of the mother and psychological depth. Represents nurturing, home, and intuition.",
            "bphs": "Resides in the north, watery, fast moving, many feet, body like a crab.",
            "jaimini": "Sign of emotional fluctuation and support. Represents the heart of the Kalapurusha.",
            "garga": "Sensitive and attached to home. Strong maternal instincts.",
            "nadi": "Karkata natives have a broad chest or mole on the chest. Emotional cycles linked to Moon phases."
        },
        "attributes": {
            "physical": {
                "stature": "Short to medium, tendency to heaviness",
                "face": "Round, full moon face, soft eyes",
                "complexion": "Fair or pale",
                "marks": "Mole on chest/breast",
                "constitution": "Phlegmatic, water retention, chest issues"
            },
            "psychological": {
                "strengths": ["Empathy", "Nurturing", "Intuition", "Memory", "Protection"],
                "weaknesses": ["Moodiness", "Clinginess", "Insecurity", "Over-sensitivity"],
                "mental_style": "Intuitive, memory-based, emotional logic",
                "emotional_pattern": "Cyclic, deep, protective, easily hurt"
            },
            "spiritual": {
                "lesson": "To develop unconditional love without attachment.",
                "karmic_path": "Caring for others and healing emotional wounds.",
                "nadi_insight": "Past life connection to family care, healing, or water."
            }
        },
        "destiny_patterns": {
            "environment": "Water bodies, Wells, Gardens, Riverbanks, Hospitals",
            "professions": "Nursing, Hospitality, Real Estate, Marine biology, Teaching",
            "relationships": "Seeks emotional security and a parental role (Capricorn)"
        },
        "planetary_nuances": {
            "exalted": "Jupiter (5 deg)",
            "debilitated": "Mars (28 deg)",
            "moolatrikona": "None",
            "favorable": ['Sun (Friend)', 'Moon (Own)', 'Mars (Friend)', 'Jupiter (Friend)'],
            "neutral": [],
            "unfavorable": ['Mercury (Enemy)', 'Venus (Enemy)', 'Saturn (Enemy)', 'Rahu (Enemy)', 'Ketu (Enemy)']
        }
    },
    4: {
        "name": "Leo",
        "sanskrit_name": "Simha",
        "synonyms": ["Kanthirava", "Mrigendra", "Hari", "Simha"],
        "ruler": "Sun",
        "element": "Fire (Agni)",
        "modality": "Fixed (Sthira)",
        "polarity": "Male (Odd)",
        "body_part": "Stomach/Upper Abdomen/Heart",
        "symbol": "Lion",
        "nature": [
            "Shirshodaya", "Quadruped", "Kshatriya", "Sattvic",
            "Pitta (Bile)", "Eastern Direction", "Pale Yellow/Gold Color", "Strong in Day"
        ],
        "description": {
            "general": "The sign of royalty, ego, and creative expression. Represents the self and authority.",
            "bphs": "Large body, broad chest, lion-like, sparse hair, cruel but noble, resides in mountains/forests.",
            "jaimini": "Sign of political power and fame. The King of the zodiac.",
            "garga": "Generous, ambitious, and honorable. Cannot be subordinated.",
            "nadi": "Simha natives have a commanding voice and a majestic walk. Prone to heart/stomach issues."
        },
        "attributes": {
            "physical": {
                "stature": "Well-built, broad shoulders, majestic",
                "face": "Large head, commanding eyes, prominent nose",
                "complexion": "Ruddy or golden",
                "marks": "Mole on stomach/right side",
                "constitution": "Strong vitality, high metabolic fire"
            },
            "psychological": {
                "strengths": ["Leadership", "Generosity", "Loyalty", "Confidence", "Creativity"],
                "weaknesses": ["Arrogance", "Egoism", "Domineering", "Stubbornness"],
                "mental_style": "Big-picture, decisive, authoritative",
                "emotional_pattern": "Warm, dramatic, needs appreciation"
            },
            "spiritual": {
                "lesson": "To develop humility and serve rather than rule.",
                "karmic_path": "Leadership with dharma and self-realization.",
                "nadi_insight": "Past life connection to royalty, administration, or fatherhood."
            }
        },
        "destiny_patterns": {
            "environment": "Forests, Mountains, Forts, Government buildings, Palaces",
            "professions": "Government, Politics, Management, Entertainment, CEO",
            "relationships": "Needs a partner who respects their individuality (Aquarius)"
        },
        "planetary_nuances": {
            "exalted": "None",
            "debilitated": "None",
            "moolatrikona": "Sun (0-20 deg)",
            "favorable": ['Sun (Own)', 'Moon (Friend)', 'Mars (Friend)', 'Mercury (Friend)', 'Jupiter (Friend)'],
            "neutral": [],
            "unfavorable": ['Venus (Enemy)', 'Saturn (Enemy)', 'Rahu (Enemy)', 'Ketu (Enemy)']
        }
    },
    5: {
        "name": "Virgo",
        "sanskrit_name": "Kanya",
        "synonyms": ["Pathona", "Ramani", "Taruni"],
        "ruler": "Mercury",
        "element": "Earth (Prithvi)",
        "modality": "Dual (Dwiswabhava)",
        "polarity": "Female (Even)",
        "body_part": "Intestines/Hips/Wait",
        "symbol": "Virgin in a boat holding grain and fire",
        "nature": [
            "Shirshodaya", "Biped", "Vaishya", "Tamasic",
            "Vata (Wind)", "Southern Direction", "Variegated/Grey Color", "Strong in Day"
        ],
        "description": {
            "general": "The sign of purity, service, and detail. Represents analysis, health, and craftsmanship.",
            "bphs": "Resides in the south, holds grain/fire, shy, lovely, intelligent.",
            "jaimini": "Sign of intellect applied to practical matters. Represents the digestive fire.",
            "garga": "Critical, analytical, and skilled in numbers/words.",
            "nadi": "Kanya natives often look younger than their age. Distinctive walk."
        },
        "attributes": {
            "physical": {
                "stature": "Medium to tall, slender",
                "face": "Youthful, intelligent eyes, high forehead",
                "complexion": "Dark or wheatish",
                "marks": "Mole on hip/waist",
                "constitution": "Sensitive digestion, nervous system issues"
            },
            "psychological": {
                "strengths": ["Discrimination", "Service", "Practicality", "Organization", "Hygiene"],
                "weaknesses": ["Perfectionism", "Criticism", "Worry", "Hypochondria"],
                "mental_style": "Analytical, detailed, logical, skeptical",
                "emotional_pattern": "Reserved, modest, anxious about details"
            },
            "spiritual": {
                "lesson": "To serve without expectation and see perfection in imperfection.",
                "karmic_path": "Karma Yoga through service and healing.",
                "nadi_insight": "Past life connection to medicine, accounting, or craftsmanship."
            }
        },
        "destiny_patterns": {
            "environment": "Gardens, Fields, Libraries, Workshops, Hospitals",
            "professions": "Accounting, Medicine, Editing, Audit, Craftsmanship",
            "relationships": "Seeks a partner who is spiritual or chaotic to balance (Pisces)"
        },
        "planetary_nuances": {
            "exalted": "Mercury (15 deg)",
            "debilitated": "Venus (27 deg)",
            "moolatrikona": "Mercury (16-20 deg)",
            "favorable": ['Moon (Friend)', 'Mercury (Own)', 'Venus (Friend)', 'Saturn (Friend)'],
            "neutral": ['Sun (Neutral)', 'Rahu (Neutral)', 'Ketu (Neutral)'],
            "unfavorable": ['Mars (Enemy)', 'Jupiter (Enemy)']
        }
    },
    6: {
        "name": "Libra",
        "sanskrit_name": "Tula",
        "synonyms": ["Dhata", "Vanika", "Juka", "Tula"],
        "ruler": "Venus",
        "element": "Air (Vayu)",
        "modality": "Movable (Chara)",
        "polarity": "Male (Odd)",
        "body_part": "Lower Back/Kidneys",
        "symbol": "Scales/Balance",
        "nature": [
            "Shirshodaya", "Biped", "Shudra", "Rajasic",
            "Tridosha (Mixed)", "Western Direction", "Black/Dark Blue Color", "Strong in Day"
        ],
        "description": {
            "general": "The sign of balance, relationship, and trade. Represents harmony and justice.",
            "bphs": "Resides in the west, merchant nature, holds balance, wanders in roads/markets.",
            "jaimini": "Significator of business and interaction. The point of public dealing.",
            "garga": "Diplomatic, fair-minded, and aesthetic.",
            "nadi": "Tula natives have a dimple or pleasant face. Seek balance in all things."
        },
        "attributes": {
            "physical": {
                "stature": "Tall, well-proportioned, graceful",
                "face": "Oval, pleasing features, fine skin",
                "complexion": "Fair or wheatish",
                "marks": "Mole on lower back/waist",
                "constitution": "Balanced but prone to kidney/lower back issues"
            },
            "psychological": {
                "strengths": ["Diplomacy", "Fairness", "Charm", "Aesthetics", "Cooperation"],
                "weaknesses": ["Indecision", "Dependence", "People-pleasing", "Superficiality"],
                "mental_style": "Comparative, weighing pros/cons, social intelligence",
                "emotional_pattern": "Harmonious, romantic, dislikes conflict"
            },
            "spiritual": {
                "lesson": "To find inner balance regardless of external circumstances.",
                "karmic_path": "Creating harmony and justice in the world.",
                "nadi_insight": "Past life connection to trade, public relations, or law."
            }
        },
        "destiny_patterns": {
            "environment": "Markets, Cities, Roads, Courts, Bedrooms",
            "professions": "Law, Business, Arts, Fashion, Diplomacy",
            "relationships": "Ideally suited for partnership, defines self through other (Aries)"
        },
        "planetary_nuances": {
            "exalted": "Saturn (20 deg)",
            "debilitated": "Sun (10 deg)",
            "moolatrikona": "Venus (0-10 deg)",
            "favorable": ['Mercury (Friend)', 'Venus (Own)', 'Saturn (Friend)', 'Rahu (Friend)', 'Ketu (Friend)'],
            "neutral": ['Moon (Neutral)', 'Mars (Neutral)'],
            "unfavorable": ['Sun (Enemy)', 'Jupiter (Enemy)']
        }
    },
    7: {
        "name": "Scorpio",
        "sanskrit_name": "Vrischika",
        "synonyms": ["Ali", "Kite", "Kaurpi"],
        "ruler": "Mars (and Ketu - Co-lord)",
        "element": "Water (Jala)",
        "modality": "Fixed (Sthira)",
        "polarity": "Female (Even)",
        "body_part": "Genitals/Anus/Excretory",
        "symbol": "Scorpion",
        "nature": [
            "Shirshodaya", "Multiped (Centipede)", "Brahmin", "Tamasic",
            "Kapha (Phlegm)", "Northern Direction", "Golden/Brown Color", "Strong in Day"
        ],
        "description": {
            "general": "The sign of transformation, death, and occult. Represents intensity and hidden depths.",
            "bphs": "Resides in holes, hairy body, sharp stinging nature, reddish-brown.",
            "jaimini": "Sign of hidden things (Randhra). Represents the Kundalini energy.",
            "garga": "Secretive, intense, and capable of great good or great evil.",
            "nadi": "Vrischika natives have intense eyes often with heavy brows. Prone to secrets."
        },
        "attributes": {
            "physical": {
                "stature": "Medium, sturdy, compact",
                "face": "Square, intense piercing eyes, thick hair",
                "complexion": "Dark or ruddy",
                "marks": "Mole near private parts",
                "constitution": "Resilient, prone to reproductive/excretory issues"
            },
            "psychological": {
                "strengths": ["Willpower", "Insight", "Bravery", "Passion", "Resilience"],
                "weaknesses": ["Jealousy", "Vindictiveness", "Paranoia", "Obsession"],
                "mental_style": "Deep, investigative, suspicious, intuitive",
                "emotional_pattern": "Intense, extreme, secretive, loyal"
            },
            "spiritual": {
                "lesson": "To transform base desires into spiritual power (Kundalini).",
                "karmic_path": "Regeneration and occult wisdom.",
                "nadi_insight": "Past life connection to occult, research, or underground activities."
            }
        },
        "destiny_patterns": {
            "environment": "Holes, Caves, Underground, Crematoriums, Muddy places",
            "professions": "Research, Occult, Surgery, Detectives, Insurance, Chemistry",
            "relationships": "Seeks deep soul merger and loyalty (Taurus)"
        },
        "planetary_nuances": {
            "exalted": "Ketu (BPHS)",
            "debilitated": "Moon (3 deg), Rahu (BPHS-Inferred)",
            "moolatrikona": "None",
            "favorable": ['Sun (Friend)', 'Mars (Own)', 'Jupiter (Friend)', 'Ketu (Friend)'],
            "neutral": ['Moon (Neutral)', 'Mercury (Neutral)', 'Venus (Neutral)'],
            "unfavorable": ['Saturn (Enemy)', 'Rahu (Enemy)']
        }
    },
    8: {
        "name": "Sagittarius",
        "sanskrit_name": "Dhanu",
        "synonyms": ["Chapa", "Dhanus", "Haya"],
        "ruler": "Jupiter",
        "element": "Fire (Agni)",
        "modality": "Dual (Dwiswabhava)",
        "polarity": "Male (Odd)",
        "body_part": "Thighs/Hips",
        "symbol": "Centaur with Bow",
        "nature": [
            "Prishthodaya", "Biped (First half)/Quadruped (Second half)", "Kshatriya", "Sattvic",
            "Pitta (Bile)", "Eastern Direction", "Tawny/Golden Color", "Strong at Night"
        ],
        "description": {
            "general": "The sign of dharma, aim, and philosophy. Represents higher mind and truth.",
            "bphs": "Resides in the east, waist of the Kalapurusha, horse-like body/face.",
            "jaimini": "Sign of Dharma and Divine Grace. Represents the spiritual warrior.",
            "garga": "Honest, blunt, and goal-oriented. Loves freedom.",
            "nadi": "Dhanu natives have a long face and high forehead. Often athletic build."
        },
        "attributes": {
            "physical": {
                "stature": "Tall, well-proportion, athletic",
                "face": "Long, open countenance, bright eyes",
                "complexion": "Fair or tawny",
                "marks": "Mole on thigh",
                "constitution": "Healthy, prone to sciatica or hip issues"
            },
            "psychological": {
                "strengths": ["Optimism", "Wisdom", "Honesty", "Vision", "Morality"],
                "weaknesses": ["Tactlessness", "Dogmatism", "Restlessness", "Preaching"],
                "mental_style": "Philosophical, broad-minded, future-oriented",
                "emotional_pattern": "Enthusiastic, cheerful, dislikes restriction"
            },
            "spiritual": {
                "lesson": "To align personal will with Divine Will.",
                "karmic_path": "Listening to the inner Guru and seeking truth.",
                "nadi_insight": "Past life connection to priesthood, teaching, or archery/sports."
            }
        },
        "destiny_patterns": {
            "environment": "Battlefields, Temples, Stables, Forests, Courts",
            "professions": "Teaching, Law, Religion, Sports, Publishing",
            "relationships": "Needs a partner who stimulates the mind (Gemini)"
        },
        "planetary_nuances": {
            "exalted": "None",
            "debilitated": "None",
            "moolatrikona": "Jupiter (0-10 deg), Ketu (BPHS)",
            "favorable": ['Sun (Friend)', 'Mars (Friend)', 'Jupiter (Own)', 'Rahu (Friend)'],
            "neutral": ['Moon (Neutral)', 'Mercury (Neutral)', 'Venus (Neutral)', 'Saturn (Neutral)', 'Ketu (Neutral)'],
            "unfavorable": []
        }
    },
    9: {
        "name": "Capricorn",
        "sanskrit_name": "Makara",
        "synonyms": ["Mriga", "Nakra"],
        "ruler": "Saturn",
        "element": "Earth (Prithvi)",
        "modality": "Movable (Chara)",
        "polarity": "Female (Even)",
        "body_part": "Knees",
        "symbol": "Sea-Goat/Crocodile",
        "nature": [
            "Prishthodaya", "Quadruped/Aquatic", "Vaishya", "Tamasic",
            "Vata (Wind)", "Southern Direction", "Variegated Color", "Strong at Night"
        ],
        "description": {
            "general": "The sign of karma, structure, and achievement. Represents practical ambition.",
            "bphs": "Face of a deer, body of a crocodile, resides in the south, slow moving.",
            "jaimini": "Sign of practical work and social standing. Represents the knees (humility/strength).",
            "garga": "Hardworking, calculating, and persistent. Success comes late.",
            "nadi": "Makara natives often have thin legs or prominent knees. Serious demeanor."
        },
        "attributes": {
            "physical": {
                "stature": "Slender to bony, average height",
                "face": "Long, prominent nose, deep set eyes",
                "complexion": "Dark or pale",
                "marks": "Mole on knee/shin",
                "constitution": "Cold, dry skin, stiff joints"
            },
            "psychological": {
                "strengths": ["Discipline", "Organization", "Patience", "Ambition", "Prudence"],
                "weaknesses": ["Pessimism", "Coldness", "Rigidity", "Ruthlessness"],
                "mental_style": "Strategic, calculating, structural, realistic",
                "emotional_pattern": "Reserved, controlled, dutiful"
            },
            "spiritual": {
                "lesson": "To utilize power for service and master the material world.",
                "karmic_path": "Karma Yoga through duty and responsibility.",
                "nadi_insight": "Past life connection to administration, farming, or hard labor."
            }
        },
        "destiny_patterns": {
            "environment": "Rivers, Forests, Marshy lands, Offices, Mines",
            "professions": "Government, Administration, Farming, Mining, Corporate",
            "relationships": "Needs emotional nurturing to soften hardness (Cancer)"
        },
        "planetary_nuances": {
            "exalted": "Mars (28 deg)",
            "debilitated": "Jupiter (5 deg)",
            "moolatrikona": "None",
            "favorable": ['Venus (Friend)', 'Saturn (Own)', 'Rahu (Friend)', 'Ketu (Friend)'],
            "neutral": ['Moon (Neutral)', 'Mars (Neutral)', 'Mercury (Neutral)', 'Jupiter (Neutral)'],
            "unfavorable": ['Sun (Enemy)']
        }
    },
    10: {
        "name": "Aquarius",
        "sanskrit_name": "Kumbha",
        "synonyms": ["Ghata", "Hridroga", "Kumbha"],
        "ruler": "Saturn (and Rahu - Co-lord)",
        "element": "Air (Vayu)",
        "modality": "Fixed (Sthira)",
        "polarity": "Male (Odd)",
        "body_part": "Calves/Ankles",
        "symbol": "Water Bearer",
        "nature": [
            "Shirshodaya", "Biped", "Shudra", "Tamasic",
            "Tridosha (Mixed)", "Western Direction", "Brown/Dark Color", "Strong in Day"
        ],
        "description": {
            "general": "The sign of the collective, innovation, and humanitarianism. Represents network.",
            "bphs": "Pot-shaped, resides in the west, strong in day, deep thinker.",
            "jaimini": "Sign of gains and philosophy. The pot contains the nectar of immortality (or poison).",
            "garga": "Eccentric, philosophical, and oriented towards the masses.",
            "nadi": "Kumbha natives have unique eyes, often distinct teeth. Unconventionally attractive."
        },
        "attributes": {
            "physical": {
                "stature": "Medium to tall, strong frame",
                "face": "Pleasant but unusual features, magnetic eyes",
                "complexion": "Dark or wheatish",
                "marks": "Mole on calf/leg",
                "constitution": "Prone to circulation issues/nervousness"
            },
            "psychological": {
                "strengths": ["Originality", "Humanitarianism", "Independence", "Logic", "Friendliness"],
                "weaknesses": ["Detachment", "Rebellion", "Stubbornness", "Unpredictability"],
                "mental_style": "Scientific, progressive, abstract, objective",
                "emotional_pattern": "Detached friendliness, avoids deep emotional messiness"
            },
            "spiritual": {
                "lesson": "To serve humanity and break free from ego conditioning.",
                "karmic_path": "Innovation and social reform.",
                "nadi_insight": "Past life connection to science, astrology, or social movements."
            }
        },
        "destiny_patterns": {
            "environment": "Potter's house, Laboratories, Clubs, Gatherings",
            "professions": "Science, Astrology, Technology, Social Work, Aviation",
            "relationships": "Needs a partner with presence and heart (Leo)"
        },
        "planetary_nuances": {
            "exalted": "None",
            "debilitated": "None",
            "moolatrikona": "Saturn (0-20 deg)",
            "favorable": ['Venus (Friend)', 'Saturn (Own)', 'Rahu (Friend)', 'Ketu (Friend)'],
            "neutral": ['Moon (Neutral)', 'Mars (Neutral)', 'Mercury (Neutral)', 'Jupiter (Neutral)'],
            "unfavorable": ['Sun (Enemy)']
        }
    },
    11: {
        "name": "Pisces",
        "sanskrit_name": "Meena",
        "synonyms": ["Antya", "Matsya", "PrithuRoma", "Jalachara"],
        "ruler": "Jupiter",
        "element": "Water (Jala)",
        "modality": "Dual (Dwiswabhava)",
        "polarity": "Female (Even)",
        "body_part": "Feet",
        "symbol": "Fishes swimming explicitly",
        "nature": [
            "Ubhayodaya (Rising both ways)", "Aquatic", "Brahmin", "Sattvic",
            "Kapha (Phlegm)", "Northern Direction", "Silver/White Color", "Strong in Day"
        ],
        "description": {
            "general": "The sign of dissolution, dreams, and moksha. Represents the ocean of consciousness.",
            "bphs": "Fish-like, resides in the north, watery, smooth body, flawless.",
            "jaimini": "Sign of Liberation (Moksha). The end of the cycle.",
            "garga": "Compassionate, dreamy, and often lost in thought.",
            "nadi": "Meena natives have soft skin, beautiful feet, and dreamy eyes."
        },
        "attributes": {
            "physical": {
                "stature": "Short to medium, tends to plumpness",
                "face": "Full, fleshy, large liquid eyes",
                "complexion": "Fair or pale",
                "marks": "Mole on foot/sole",
                "constitution": "Weak resistance, lymphatic issues, foot problems"
            },
            "psychological": {
                "strengths": ["Compassion", "Imagination", "Intuition", "Spirituality", "Selflessness"],
                "weaknesses": ["Escapism", "Gullibility", "Vagueness", "Lack of boundaries"],
                "mental_style": "Imaginative, poetic, non-linear, impressionable",
                "emotional_pattern": "Universal empathy, sensitive, absorbent"
            },
            "spiritual": {
                "lesson": "To merge with the Divine and let go of the ego.",
                "karmic_path": "Moksha and spiritual service.",
                "nadi_insight": "Past life connection to monks, sailors, or healers."
            }
        },
        "destiny_patterns": {
            "environment": "Oceans, Holy rivers, Ashrams, Hospitals, Isolation",
            "professions": "Spirituality, Art, Music, Healing, Marine, Charity",
            "relationships": "Needs a partner who deals with details (Virgo)"
        },
        "planetary_nuances": {
            "exalted": "Venus (27 deg)",
            "debilitated": "Mercury (15 deg)",
            "moolatrikona": "None",
            "favorable": ['Sun (Friend)', 'Mars (Friend)', 'Jupiter (Own)', 'Rahu (Friend)'],
            "neutral": ['Moon (Neutral)', 'Mercury (Neutral)', 'Venus (Neutral)', 'Saturn (Neutral)', 'Ketu (Neutral)'],
            "unfavorable": []
        }
    }
}
