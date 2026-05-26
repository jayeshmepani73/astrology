"""
Traditional and Interpretive Knowledge Base - Houses (Bhavas)
This file contains psychological profiles, remedial measures, and
nadi-based interpretive patterns removed from the core sage-only KB.
"""

HOUSE_TRADITIONS = {
    1: {
        "psychological_profile": {
            "strengths": ["Confidence", "Leadership", "Vitality", "Self-awareness"],
            "weaknesses": ["Egoism", "Impulsiveness", "Narcissism"],
            "orientation": "Self-focused, pioneering",
        },
        "remedial_measures": {
            "deity": "Ganesha, Surya",
            "activity": "Surya Namaskar, physical fitness",
            "gemstone": "Lagna Lord Gemstone",
        },
        "nadi_insights": [
            "Prarabdha Karma chosen for this life",
            "Head of the Kalapurusha",
        ],
    },
    2: {
        "psychological_profile": {
            "strengths": ["Eloquence", "Value-driven", "Strong Memory"],
            "weaknesses": ["Acquisitiveness", "Harsh speech", "Eating disorders"],
            "orientation": "Resource-focused, family-oriented",
        },
        "remedial_measures": {
            "deity": "Lakshmi, Saraswati",
            "activity": "Speaking truth, Annadana (food donation)",
            "gemstone": "Jupiter/Mercury gemstones",
        },
        "nadi_insights": [
            "Karmic resources from past lives",
            "Family connections as karmic debts/credits",
        ],
    },
    3: {
        "psychological_profile": {
            "strengths": ["Courage", "Initiative", "Manual Skills", "Communication"],
            "weaknesses": ["Cowardice", "Restlessness", "Conflict-prone"],
            "orientation": "Effort-focused, expressive",
        },
        "remedial_measures": {
            "deity": "Kartikeya, Hanuman",
            "activity": "Writing, physical exercise, helping siblings",
            "gemstone": "Red Coral",
        },
        "nadi_insights": [
            "Level of effort required to overcome destiny",
            "Siblings as past-life rivals or helpers",
        ],
    },
    4: {
        "psychological_profile": {
            "strengths": [
                "Emotional stability",
                "Nurturing",
                "Inner peace",
                "Contentment",
            ],
            "weaknesses": ["Moodiness", "Deep-seated insecurities", "Depression"],
            "orientation": "Home-focused, emotional foundation",
        },
        "remedial_measures": {
            "deity": "Parvati, Chandra",
            "activity": "Respecting mother, maintaining peaceful home environment",
            "gemstone": "Pearl, Diamond",
        },
        "nadi_insights": [
            "Karma with the mother",
            "Properties/comforts earned in past lives",
        ],
    },
    5: {
        "psychological_profile": {
            "strengths": [
                "Intellect",
                "Creativity",
                "Romantic intensity",
                "Speculative insight",
            ],
            "weaknesses": [
                "Poor judgment",
                "Mental confusion",
                "Arrogance of knowledge",
            ],
            "orientation": "Intelligence-focused, generative",
        },
        "remedial_measures": {
            "deity": "Vishnu, Ishta Devata",
            "activity": "Mantra chanting, supporting students",
            "gemstone": "Yellow Sapphire, Emerald",
        },
        "nadi_insights": [
            "Storehouse of Purva Punya (past merit)",
            "Children as returning past-life connections",
        ],
    },
    6: {
        "psychological_profile": {
            "strengths": [
                "Discipline",
                "Service mentality",
                "Competitiveness",
                "Resilience",
            ],
            "weaknesses": ["Anxiety", "Fear of failure", "Harshness"],
            "orientation": "Struggle-focused, service-oriented",
        },
        "remedial_measures": {
            "deity": "Kartikeya, Hanuman",
            "activity": "Seva (selfless service), paying debts promptly",
            "gemstone": "Generally avoided for Dusthana",
        },
        "nadi_insights": [
            "Runanubandha (karmic debts) to society",
            "Enemies as past-life debtors",
        ],
    },
    7: {
        "psychological_profile": {
            "strengths": ["Diplomacy", "Cooperation", "Charm", "Passion"],
            "weaknesses": ["Dependence", "Sexual obsession", "Indecision"],
            "orientation": "Other-focused, contractual",
        },
        "remedial_measures": {
            "deity": "Lakshmi-Narayana, Shiva-Parvati",
            "activity": "Fidelity, honoring partner",
            "gemstone": "Diamond",
        },
        "nadi_insights": [
            "Spouse as a karmic mirror",
            "Partners as soul-mates or adversaries",
        ],
    },
    8: {
        "psychological_profile": {
            "strengths": ["Intensity", "Resilience", "Occult depth", "Investigation"],
            "weaknesses": ["Fear", "Secretiveness", "Self-destruction"],
            "orientation": "Transformation-focused, hidden",
        },
        "remedial_measures": {
            "deity": "Maha Mrityunjaya, Bhairava",
            "activity": "Meditation, studying astrology/occult",
            "gemstone": "Cat's Eye (for Ketu/suddenness)",
        },
        "nadi_insights": [
            "House of Sanchita Karma discharge",
            "Nature of previous death and unfinished business",
        ],
    },
    9: {
        "psychological_profile": {
            "strengths": ["Faith", "Wisdom", "Broad-mindedness", "Righteousness"],
            "weaknesses": ["Dogmatism", "Over-optimism", "Preachiness"],
            "orientation": "Dharma-focused, expansive",
        },
        "remedial_measures": {
            "deity": "Vishnu, Guru",
            "activity": "Respecting elders, pilgrimages",
            "gemstone": "Yellow Sapphire",
        },
        "nadi_insights": [
            "Absolute measure of past-life Punya",
            "Father/Guru as karmic guides",
        ],
    },
    10: {
        "psychological_profile": {
            "strengths": ["Ambition", "Responsibility", "Persistence", "Authority"],
            "weaknesses": ["Ruthlessness", "Status obsession", "Workaholism"],
            "orientation": "Action-focused, social",
        },
        "remedial_measures": {
            "deity": "Matsya Avatar, Saturn",
            "activity": "Dutiful work, respecting authority",
            "gemstone": "Blue Sapphire (if favorable)",
        },
        "nadi_insights": [
            "Kriyaman Karma (actions of the present)",
            "Unfinished collective tasks",
        ],
    },
    11: {
        "psychological_profile": {
            "strengths": [
                "Hope",
                "Social intelligence",
                "Philanthropy",
                "Expansiveness",
            ],
            "weaknesses": ["Greed", "Clinginess to results", "Materialism"],
            "orientation": "Gain-focused, collective",
        },
        "remedial_measures": {
            "deity": "Kubera, Maha Lakshmi",
            "activity": "Networking, charity to groups",
            "gemstone": "Yellow Sapphire",
        },
        "nadi_insights": ["Karmic Phala (fruits of labor)", "Friends as karmic allies"],
    },
    12: {
        "psychological_profile": {
            "strengths": ["Detachment", "Fantasy", "Imagination", "Compassion"],
            "weaknesses": ["Escapism", "Procrastination", "Self-undoing"],
            "orientation": "Dissolution-focused, isolated",
        },
        "remedial_measures": {
            "deity": "Anantasayana Vishnu, Shiva",
            "activity": "Dana (charity), meditation, visiting ashrams",
            "gemstone": "Cat's Eye (for Moksha)",
        },
        "nadi_insights": [
            "Karmic Dissolution",
            "Nature of previous death or between-lives state",
        ],
    },
}
