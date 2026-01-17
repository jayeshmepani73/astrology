"""
Zodiac Signs Knowledge Base
Sources: BPHS, Jaimini Sutras, Garga Hora, Sage-Nadi Texts
"""

ZODIAC_SIGNS = {
    0: {
        "name": "Aries",
        "sanskrit_name": "Mesha",
        "synonyms": ["Aja", "Viswa", "Kriya", "Tamoora", "Adya"],
        "ruler": "Mars",
        "element": "Fire",
        "modality": "Movable (Chara)",
        "polarity": "Male (Odd)",
        "body_part": "Head",
        "symbol": "Ram",
        "nature": [
            "Prishthodaya (Rising with back)", 
            "Violent", 
            "Quadruped (Chatushpada)",
            "Kshatriya (Warrior caste)",
            "Dominant Rajasic",
            "Bile (Pitta)"
        ],
        "description": "Blood-red in complexion, huge body, four-footed, strong at night, resides in the east, relates to kings, wanders in hills/mountains.",
        "nadi_attributes": {
            "trine_group": "Dharma",
            "direction": "East",
            "environment": "Forests, hills, mineral rich lands"
        },
        "strengths": ["Night"],
        "positives": ["Initiative", "Courage", "Leadership", "Energy", "Directness"],
        "negatives": ["Impulsive", "Aggressive", "Headstrong", "Impatient", "Dominating"]
    },
    1: {
        "name": "Taurus",
        "sanskrit_name": "Vrishabha",
        "synonyms": ["Uksha", "Go", "Tavuru", "Gokula"],
        "ruler": "Venus",
        "element": "Earth",
        "modality": "Fixed (Sthira)",
        "polarity": "Female (Even)",
        "body_part": "Face/Throat",
        "symbol": "Bull",
        "nature": [
            "Prishthodaya",
            "Quadruped",
            "Vaishya (Merchant caste)",
            "Dominant Rajasic",
            "Wind (Vata)"
        ],
        "description": "White in complexion, lord of the south, strong at night, quadruped, bulky body, resides in villages/agricultural lands.",
        "nadi_attributes": {
            "trine_group": "Artha",
            "direction": "South",
            "environment": "Agricultural fields, cattle sheds, villages"
        },
        "strengths": ["Night"],
        "positives": ["Stability", "Reliability", "Endurance", "Artistic", "Practical"],
        "negatives": ["Stubborn", "Possessive", "Lazy", "Materialistic", "Resistance to change"]
    },
    2: {
        "name": "Gemini",
        "sanskrit_name": "Mithuna",
        "synonyms": ["Dvandva", "Jituma", "Yuga", "Mithuna"],
        "ruler": "Mercury",
        "element": "Air",
        "modality": "Dual (Dwiswabhava)",
        "polarity": "Male (Odd)",
        "body_part": "Arms/Shoulders/Upper Chest",
        "symbol": "Twins (Male with Club, Female with Lute)",
        "nature": [
            "Shirshodaya (Rising with head)",
            "Biped (Human/Nara)",
            "Shudra (Service caste)",
            "Dominant Satvic",
            "Mixed Analysis (Tridosha)"
        ],
        "description": "Green/Grass color, strong at night, resides in the west, duality, intellectual, witty, joyful, resides in pleasure houses/bedrooms.",
        "nadi_attributes": {
            "trine_group": "Kama",
            "direction": "West",
            "environment": "Cities, parks, gambling houses, bedrooms"
        },
        "strengths": ["Night"],
        "positives": ["Adaptable", "Communicative", "Intellectual", "Witty", "Versatile"],
        "negatives": ["Inconsistent", "Superficial", "Restless", "Indecisive", "Gossipy"]
    },
    3: {
        "name": "Cancer",
        "sanskrit_name": "Karkata",
        "synonyms": ["Kulira", "Karkataka"],
        "ruler": "Moon",
        "element": "Water",
        "modality": "Movable (Chara)",
        "polarity": "Female (Even)",
        "body_part": "Heart/Chest",
        "symbol": "Crab",
        "nature": [
            "Prishthodaya",
            "Multiped (Centipede classification in some contexts - reptile/aquatic)",
            "Brahmin (Priest caste)",
            "Dominant Satvic",
            "Phlegm (Kapha)"
        ],
        "description": "Pink/Pale Red, strong at night, aquatic, many-footed, resides in the north, heavy body, emotional, intuitive.",
        "nadi_attributes": {
            "trine_group": "Moksha",
            "direction": "North",
            "environment": "Water bodies, rivers, wells, cleaning places"
        },
        "strengths": ["Night"],
        "positives": ["Nurturing", "Intuitive", "Emotional", "Protective", "Tenacious"],
        "negatives": ["Moody", "Clinging", "Oversensitive", "Manipulative", "Insecure"]
    },
    4: {
        "name": "Leo",
        "sanskrit_name": "Simha",
        "synonyms": ["Kanthirava", "Mrigendra", "Hari"],
        "ruler": "Sun",
        "element": "Fire",
        "modality": "Fixed (Sthira)",
        "polarity": "Male (Odd)",
        "body_part": "Stomach/Upper Abdomen",
        "symbol": "Lion",
        "nature": [
            "Shirshodaya",
            "Quadruped",
            "Kshatriya",
            "Dominant Satvic",
            "Bile (Pitta)"
        ],
        "description": "Smoky/Yellowish, large body, strong during day, resides in east, majestic, lord of beasts, sparse hair, courageous.",
        "nadi_attributes": {
            "trine_group": "Dharma",
            "direction": "East",
            "environment": "Forests, mountains, caves, forts"
        },
        "strengths": ["Day"],
        "positives": ["Regal", "Generous", "Loyal", "Charismatic", "Confident"],
        "negatives": ["Arrogant", "Domineering", "Egoistic", "Stubborn", "Pompus"]
    },
    5: {
        "name": "Virgo",
        "sanskrit_name": "Kanya",
        "synonyms": ["Pathona", "Ramani", "Taruni"],
        "ruler": "Mercury",
        "element": "Earth",
        "modality": "Dual (Dwiswabhava)",
        "polarity": "Female (Even)",
        "body_part": "Hips/Waist",
        "symbol": "Virgin with Grain/Fire",
        "nature": [
            "Shirshodaya",
            "Biped",
            "Vaishya",
            "Dominant Tamasic",
            "Wind (Vata)"
        ],
        "description": "Variegated color, strong during day, resides in south, intelligent, shy, holds fire and grain, pure.",
        "nadi_attributes": {
            "trine_group": "Artha",
            "direction": "South",
            "environment": "Gardens, granaries, libraries, workshops"
        },
        "strengths": ["Day"],
        "positives": ["Analytical", "Detail-oriented", "Modest", "Service-oriented", "Practical"],
        "negatives": ["Critical", "Perfectionist", "Nervous", "Fussy", "Skeptical"]
    },
    6: {
        "name": "Libra",
        "sanskrit_name": "Tula",
        "synonyms": ["Dhata", "Vanika", "Juka"],
        "ruler": "Venus",
        "element": "Air",
        "modality": "Movable (Chara)",
        "polarity": "Male (Odd)",
        "body_part": "Lower Abdomen/Kidneys",
        "symbol": "Scales (Man holding scales)",
        "nature": [
            "Shirshodaya",
            "Biped",
            "Shudra",
            "Dominant Rajasic",
            "Mixed (Tridosha)"
        ],
        "description": "Black/Dark complexion, strong during day, resides in west, merchant nature, balancing, decisive yet fluctuating.",
        "nadi_attributes": {
            "trine_group": "Kama",
            "direction": "West",
            "environment": "Marketplaces, courts, roads, business centers"
        },
        "strengths": ["Day"],
        "positives": ["Diplomatic", "Fair", "Social", "Harmonious", "Aesthetic"],
        "negatives": ["Indecisive", "Superficial", "Dependent", "Avoids conflict", "Flirtatious"]
    },
    7: {
        "name": "Scorpio",
        "sanskrit_name": "Vrischika",
        "synonyms": ["Ali", "Kite", "Kaurpi"],
        "ruler": "Mars (Primary), Ketu (Co-ruler Jaimini)",
        "element": "Water",
        "modality": "Fixed (Sthira)",
        "polarity": "Female (Even)",
        "body_part": "Genitals/Anus",
        "symbol": "Scorpion",
        "nature": [
            "Shirshodaya",
            "Multiped (Keeta/Insect)",
            "Brahmin",
            "Dominant Tamasic",
            "Phlegm (Kapha)"
        ],
        "description": "Golden/Reddish-Brown, strong during day, resides in north, secretive, poisonous/fierce, hidden places, intense.",
        "nadi_attributes": {
            "trine_group": "Moksha",
            "direction": "North",
            "environment": "Holes, underground, muddy places, crematoriums"
        },
        "strengths": ["Day"],
        "positives": ["Intense", "Passionate", "Resilient", "Investigative", "Transformative"],
        "negatives": ["Jealous", "Vindictive", "Secretive", "Manipulative", "Destructive"]
    },
    8: {
        "name": "Sagittarius",
        "sanskrit_name": "Dhanu",
        "synonyms": ["Chapa", "Dhanus", "Haya"],
        "ruler": "Jupiter",
        "element": "Fire",
        "modality": "Dual (Dwiswabhava)",
        "polarity": "Male (Odd)",
        "body_part": "Thighs/Hips",
        "symbol": "Centaur with Bow (First half human, second half horse)",
        "nature": [
            "Prishthodaya",
            "Biped (First half) / Quadruped (Second half)",
            "Kshatriya",
            "Dominant Satvic",
            "Bile (Pitta)"
        ],
        "description": "Golden/Tawny, strong at night, resides in east, righteous, philosophical, archer, spirited.",
        "nadi_attributes": {
            "trine_group": "Dharma",
            "direction": "East",
            "environment": "Battlefields, king's residence, stables, religious places"
        },
        "strengths": ["Night"],
        "positives": ["Optimistic", "Philosophical", "Honest", "Adventurous", "Inspiring"],
        "negatives": ["Blindly optimistic", "Tactless", "Restless", "Dogmatic", "Undisciplined"]
    },
    9: {
        "name": "Capricorn",
        "sanskrit_name": "Makara",
        "synonyms": ["Mriga", "Nakra"],
        "ruler": "Saturn",
        "element": "Earth",
        "modality": "Movable (Chara)",
        "polarity": "Female (Even)",
        "body_part": "Knees",
        "symbol": "Sea-Goat (Crocodile face, deer/goat body)",
        "nature": [
            "Prishthodaya",
            "Quadruped (First half) / Aquatic (Second half)",
            "Vaishya",
            "Dominant Tamasic",
            "Wind (Vata)"
        ],
        "description": "Variegated/Dark, strong at night, resides in south, hard-working, persistent, aquatic/forest dweller mix.",
        "nadi_attributes": {
            "trine_group": "Artha",
            "direction": "South",
            "environment": "Rivers, forests, marshy lands"
        },
        "strengths": ["Night"],
        "positives": ["Ambitious", "Disciplined", "Patient", "Cautious", "Structured"],
        "negatives": ["Pessimistic", "Rigid", "Status-conscious", "Cold", "Melancholic"]
    },
    10: {
        "name": "Aquarius",
        "sanskrit_name": "Kumbha",
        "synonyms": ["Ghata", "Hridroga"],
        "ruler": "Saturn (Primary), Rahu (Co-ruler Jaimini)",
        "element": "Air",
        "modality": "Fixed (Sthira)",
        "polarity": "Male (Odd)",
        "body_part": "Calves/Ankles",
        "symbol": "Pot/Water Bearer",
        "nature": [
            "Shirshodaya",
            "Biped",
            "Shudra",
            "Dominant Tamasic",
            "Mixed (Tridosha)"
        ],
        "description": "Brown/Dark, strong during day, resides in west, hidden, philosophical/scientific, holding a pot, deep.",
        "nadi_attributes": {
            "trine_group": "Kama",
            "direction": "West",
            "environment": "Potter's place, toddy shops, water storage, research places"
        },
        "strengths": ["Day"],
        "positives": ["Innovative", "Humanitarian", "Independent", "Logical", "Visionary"],
        "negatives": ["Unpredictable", "Detached", "Rebellious", "Aloof", "Eccentric"]
    },
    11: {
        "name": "Pisces",
        "sanskrit_name": "Meena",
        "synonyms": ["Antya", "Matsya", "PrithuRoma"],
        "ruler": "Jupiter",
        "element": "Water",
        "modality": "Dual (Dwiswabhava)",
        "polarity": "Female (Even)",
        "body_part": "Feet",
        "symbol": "Two Fish (swimming opposite directions)",
        "nature": [
            "Ubhayodaya (Rising both ways) or Shirshodaya often",
            "Aquatic (Jalachara)",
            "Brahmin",
            "Dominant Satvic",
            "Phlegm (Kapha)"
        ],
        "description": "Clear/Fish color, strong during day (some say twilight), resides in north, watery, smooth body, intuitive/spiritual.",
        "nadi_attributes": {
            "trine_group": "Moksha",
            "direction": "North",
            "environment": "Oceans, holy rivers, pilgrimage centers, hospitals"
        },
        "strengths": ["Day"],
        "positives": ["Compassionate", "Imaginative", "Spiritual", "Selfless", "Mystical"],
        "negatives": ["Escapist", "Vague", "Impractical", "Gullible", "Weak-willed"]
    }
}
