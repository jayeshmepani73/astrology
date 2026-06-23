import pprint
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
import sys

# Add project to path
sys.path.append(str(ROOT))
from astrology.knowledge.planets import PLANETS

USER_SUN = {
    "name": "Sun",
    "sanskrit_name": "Sūrya",
    "synonyms": [
        "Āditya",
        "Arka",
        "Bhānu",
        "Ravi",
        "Dinakara",
        "Puṣā",
        "Hiraṇyagarbha",
        "Savita",
        "Bhāskara",
        "Viṣṇu",
        "Mitra",
        "Vivasvān",
        "Mārtanda",
        "Tapana",
        "Divākara",
        "Prabhākara",
        "Sahasrāṁśu",
        "Jagaccakṣu",
        "Lokacakṣu",
        "Graharāja",
        "Ātmā",
        "Pitra",
        "Jagatpati",
        "Karmasākṣī",
        "Sarvātmak",
        "Puruṣa",
        "Prajāpati",
    ],
    "nature": {
        "guna": "Sattva",
        "element": "Fire",
        "caste": "Kshatriya",
        "gender": "Male",
        "dosha": "Pitta",
        "temperament": "Stable/Cruel",
        "malefic_benefic": "Natural Malefic",
        "direction": "East",
        "color": "Blood-red",
        "metal": "Gold/Copper",
        "gemstone": "Ruby",
        "taste": "Pungent",
        "season": "Summer",
        "time": "Day",
        "age": "50 Years",
        "height": "Short",
        "body_constitution": "Bilious",
        "deity_association": "Vishnu/Shiva",
        "mantra": "Om Hram Hrim Hraum Sah Suryaya Namah",
        "yantra": "Surya Yantra",
        "symbol": "Circle with Dot",
        "varna": "Red",
        "vaya": "Old",
        "gotra": "Kashyapa",
        "tree": "Arka Plant",
        "cloth": "Coarse Red Cloth",
        "flower": "Red Lotus",
        "food": "Wheat",
        "residence": "Temple",
        "motion": "Upward",
        "gaze": "Upward",
        "quality": "Royal",
        "shape": "Square",
        "sensory_organ": "Sight",
        "abode": "Fire Places/Palaces",
        "profession": "King/Government",
    },
    "karakas": [
        "Soul",
        "Father",
        "Authority",
        "Vitality",
        "Right Eye",
        "Willpower",
        "Fame",
        "Gold",
        "East Direction",
        "Intelligence",
        "Bones/Heart",
        "Self-Realization",
        "Royal Favor",
        "Temple Worship",
        "Medicine",
        "Copper",
        "Forest/Fire",
        "Politics",
        "Eyesight",
        "Digestion",
        "Confidence",
        "Honor",
        "Summer Crops",
        "Mountains",
        "Cattle",
        "Wood",
        "Bile Disorders",
        "Fever",
        "Wheat Products",
        "Red Fruits",
        "Saffron",
        "Royal Insignia",
        "Sun Temples",
        "Solar Deities",
        "Paternal Lineage",
        "Soul Evolution",
        "Karmic Authority",
    ],
    "description": "The King of the planetary cabinet. He represents the immutable soul (Atman) and physical vitality. A strong Sun confers leadership, purity, and strong constitution. He has honey-colored eyes, a square body, and scanty hair. He is intelligent and forceful.",
    "psychological_profile": {
        "strengths": [
            "Confidence",
            "Leadership",
            "Dignity",
            "Honesty",
            "Willpower",
            "Courage",
            "Generosity",
            "Purity",
            "Determination",
            "Self-Respect",
            "Ambition",
            "Charisma",
            "Integrity",
            "Nobility",
            "Optimism",
        ],
        "weaknesses": [
            "Arrogance",
            "Egoism",
            "Domineering nature",
            "Cruelty",
            "Pride",
            "Stubbornness",
            "Self-Centeredness",
            "Intolerance",
            "Anger",
            "Impatience",
            "Vanity",
            "Tyranny",
            "Lack of Empathy",
            "Over-Confidence",
            "Rigidity",
        ],
        "mental_tendencies": "Focus on self, desire for recognition, authoritative thinking, logical, philosophical, strategic, inspirational, self-reflective, goal-oriented, visionary.",
    },
    "spiritual_significance": "Represents the Divine Self, the spark of God within. The path of Jnana Yoga.",
    "relationships": {
        "friends": ["Moon", "Mars", "Jupiter"],
        "neutrals": ["Mercury"],
        "enemies": ["Venus", "Saturn"],
    },
    "detailed_effects_by_dignity": {
        "exalted": "King-like status, supreme confidence, fame, strong father/bones.",
        "moolatrikona": "Organizational power, strong leadership, success in government.",
        "own_sign": "Independent, creative, respected, good vitality.",
        "debilitated": "Lack of confidence, ego issues, trouble from authority, weak father/eyes/heart.",
        "friendly_sign": "Enhanced vitality, good leadership, paternal support.",
        "enemy_sign": "Ego conflicts, authority troubles, paternal loss.",
        "neutral_sign": "Balanced vitality.",
    },
    "favorable_placement": {
        "houses": [10, 3, 6, 11],
        "signs": ["Aries", "Leo", "Scorpio", "Sagittarius"],
        "detailed_effects": "Royal status, health, fame, government jobs.",
    },
    "unfavorable_placement": {
        "signs": ["Libra", "Taurus", "Capricorn", "Aquarius"],
        "houses": [4, 12],
        "detailed_effects": "Ego issues, paternal loss, health decline.",
    },
    "neutral_placement": {
        "signs": ["Gemini", "Virgo", "Cancer"],
        "houses": [2, 8],
        "detailed_effects": "Moderate vitality.",
    },
    "retrograde_effects": "N/A",
    "combust_effects": "Causes combustion. Planets within orb lose external power but internalize their significations.",
    "avasthas": {
        "balya": "Weak vitality",
        "kumara": "Energetic leadership",
        "yuva": "Peak authority",
        "vriddha": "Mature wisdom but physical decay",
        "mrita": "Loss of vitality",
        "deepta": "Supreme fame",
        "swastha": "Strong body",
        "mudita": "Paternal happiness",
        "shanta": "Spiritual calm",
        "deena": "Low status",
        "dukhi": "Health suffering",
        "vikala": "Mental confusion",
        "khala": "Cruel actions",
        "kopi": "Anger issues",
    },
    "yogas": {
        "raja_yogas": "With Jupiter or Mars",
        "solar_yogas": "Veshi, Voshi, Ubhayachari",
        "graha_yogas": "Budhaditya with Mercury",
        "neecha_bhanga": "In Kendra or with exalted planet",
        "arishta_yogas": "With malefics in 1 or 8",
        "arishta_bhanga": "Benefics aspecting",
    },
    "dasha_effects": {
        "vimshottari": "6 Years: Authority rise, paternal events, health focus, fame",
        "antardasha": "With friends: Success",
    },
    "remedies": {
        "mantra": "Gayatri/Aditya Hridaya",
        "gemstone": "Ruby",
        "deity": "Surya/Vishnu",
        "fast": "Sunday",
        "donation": "Wheat/Copper",
        "ritual": "Arghya at sunrise",
    },
    "myths_puranic_stories": "Son of Aditi and Kashyapa, chariot with 7 horses, father of Karna",
    "karmic_patterns": "Strong: Past leadership; Weak: Ego lessons",
    "nadi_insights": "In 1st: Self-made; With Rahu: Eclipse karma",
}

existing_sun = PLANETS["Sun"]


def merge_lists(l1, l2):
    # Preserve order, unique
    return list(dict.fromkeys(l1 + l2))


# Synonyms
existing_sun["synonyms"] = merge_lists(
    existing_sun.get("synonyms", []), USER_SUN.get("synonyms", [])
)

# Nature merge (Update existing keys, add new keys)
current_nature = existing_sun.get("nature", {})
new_nature = USER_SUN.get("nature", {})
current_nature.update(new_nature)
existing_sun["nature"] = current_nature

# Karakas
existing_sun["karakas"] = merge_lists(
    existing_sun.get("karakas", []), USER_SUN.get("karakas", [])
)

# Psych Profile
exist_psych = existing_sun.get("psychological_profile", {})
new_psych = USER_SUN.get("psychological_profile", {})
exist_psych["strengths"] = merge_lists(
    exist_psych.get("strengths", []), new_psych.get("strengths", [])
)
exist_psych["weaknesses"] = merge_lists(
    exist_psych.get("weaknesses", []), new_psych.get("weaknesses", [])
)
exist_psych["mental_tendencies"] = new_psych.get(
    "mental_tendencies", exist_psych.get("mental_tendencies", "")
)
existing_sun["psychological_profile"] = exist_psych

# Fields to simple update
fields = [
    "description",
    "spiritual_significance",
    "relationships",
    "detailed_effects_by_dignity",
    "favorable_placement",
    "unfavorable_placement",
    "neutral_placement",
    "retrograde_effects",
    "combust_effects",
    "avasthas",
    "yogas",
    "dasha_effects",
    "remedies",
    "myths_puranic_stories",
    "karmic_patterns",
    "nadi_insights",
]

for field in fields:
    if field in USER_SUN:
        # If both are dicts, update.
        if (
            isinstance(USER_SUN[field], dict)
            and field in existing_sun
            and isinstance(existing_sun[field], dict)
        ):
            existing_sun[field].update(USER_SUN[field])
        else:
            # Overwrite or Add
            existing_sun[field] = USER_SUN[field]

# Print neatly
pprint.pprint(existing_sun, width=120, sort_dicts=False)
