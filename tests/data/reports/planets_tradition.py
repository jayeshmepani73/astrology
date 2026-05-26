"""
Planetary Tradition & Interpretation
This file contains psychological profiles, spiritual significance, and other
tradition-based interpretations that are not strictly found in the core
Sage-only texts (BPHS, Jaimini, Garga).
"""

PLANETS_TRADITION = {
    "Sun": {
        "psychological_profile": {
            "strengths": [
                "Confidence",
                "Leadership",
                "Dignity",
                "Honesty",
                "Willpower",
            ],
            "weaknesses": [
                "Arrogance",
                "Egoism",
                "Domineering nature",
                "Cruelty",
                "Pride",
            ],
            "mental_tendencies": "Focus on self, desire for recognition, authoritative thinking.",
        },
        "spiritual_significance": "Represents the Divine Self, the spark of God within. The path of Jnana Yoga.",
        "interpretive_placements": {
            "favorable": {
                "houses": [10, 3, 6, 11],
                "signs": ["Aries", "Leo", "Scorpio", "Sagittarius"],
            },
            "unfavorable": {
                "signs": ["Libra", "Taurus", "Capricorn", "Aquarius"],
                "houses": [4, 12],
            },
        },
    },
    "Moon": {
        "psychological_profile": {
            "strengths": [
                "Empathy",
                "Adaptability",
                "Creativity",
                "Nurturing",
                "Intuition",
            ],
            "weaknesses": [
                "Moodiness",
                "Insecurity",
                "Depression",
                "Over-sensitivity",
                "Irrationality",
            ],
            "mental_tendencies": "Constant thought flow, emotional reactions, social connection.",
        },
        "spiritual_significance": "Divine Mother. The receptivity of the soul (Jiva). Path of Bhakti Yoga.",
        "interpretive_placements": {
            "favorable": {"houses": [4, 1, 2, 5, 9, 11], "signs": ["Taurus", "Cancer"]},
            "unfavorable": {"signs": ["Scorpio"], "houses": [6, 8, 12]},
        },
    },
    "Mars": {
        "psychological_profile": {
            "strengths": [
                "Bravery",
                "Initiative",
                "Willpower",
                "Focus",
                "Protectiveness",
            ],
            "weaknesses": [
                "Anger",
                "Impulsiveness",
                "Aggression",
                "Violence",
                "Recklessness",
            ],
            "mental_tendencies": "Logical, strategic, quick-tempered, goal-oriented.",
        },
        "spiritual_significance": "The Spiritual Warrior. The drive to conquer internal enemies (Shadripu). Discipline.",
        "interpretive_placements": {
            "favorable": {
                "houses": [10, 3, 6, 11, 1],
                "signs": ["Capricorn", "Aries", "Scorpio"],
            },
            "unfavorable": {
                "signs": ["Cancer", "Gemini", "Virgo"],
                "houses": [7, 8, 12],
            },
        },
    },
    "Mercury": {
        "psychological_profile": {
            "strengths": [
                "Intelligence",
                "Wit",
                "Adaptability",
                "Eloquence",
                "Dexterity",
            ],
            "weaknesses": [
                "Cunning",
                "Deceit",
                "Nervousness",
                "Indecision",
                "Superficiality",
            ],
            "mental_tendencies": "Analytical, logical, curious, restless, communicative.",
        },
        "spiritual_significance": "Discriminative Intellect (Viveka). The bridge between matter and spirit.",
        "interpretive_placements": {
            "favorable": {
                "houses": [1, 10, 2, 4, 5, 9, 11],
                "signs": ["Virgo", "Gemini"],
            },
            "unfavorable": {"signs": ["Pisces", "Cancer"], "houses": [6, 8, 12]},
        },
    },
    "Jupiter": {
        "psychological_profile": {
            "strengths": ["Wisdom", "Optimism", "Generosity", "Justice", "Faith"],
            "weaknesses": [
                "Hypocrisy",
                "Over-indulgence",
                "Blind faith",
                "Laziness",
                "Pomposity",
            ],
            "mental_tendencies": "Philosophical, broad-minded, ethical, hopeful.",
        },
        "spiritual_significance": "Divine Grace. The Guru principle. Expansion of consciousness.",
        "interpretive_placements": {
            "favorable": {
                "houses": [1, 5, 9, 2, 11, 4, 10],
                "signs": ["Cancer", "Sagittarius", "Pisces"],
            },
            "unfavorable": {
                "signs": ["Capricorn", "Gemini", "Virgo", "Taurus", "Libra"],
                "houses": [6, 8, 12],
            },
        },
    },
    "Venus": {
        "psychological_profile": {
            "strengths": [
                "Diplomacy",
                "Refinement",
                "Affection",
                "Artistic sense",
                "Harmony",
            ],
            "weaknesses": [
                "Lust",
                "Vanity",
                "Laziness",
                "Indulgence",
                "Superficiality",
            ],
            "mental_tendencies": "Pleasure-seeking, compromise-oriented, aesthetic, social.",
        },
        "spiritual_significance": "Divine Love (Prema). The path of Tantra and sublimation of desire.",
        "interpretive_placements": {
            "favorable": {
                "houses": [4, 2, 5, 9, 11, 7, 12],
                "signs": ["Pisces", "Libra", "Taurus"],
            },
            "unfavorable": {"signs": ["Virgo", "Leo", "Cancer"], "houses": [6]},
        },
    },
    "Saturn": {
        "psychological_profile": {
            "strengths": [
                "Patience",
                "Discipline",
                "Perseverance",
                "Realism",
                "Detachment",
            ],
            "weaknesses": ["Pessimism", "Depression", "Fear", "Rigidity", "Coldness"],
            "mental_tendencies": "Serious, cautious, slow, melancholic, skeptical.",
        },
        "spiritual_significance": "Renunciation (Vairagya). The Karmic Taskmaster. Forces growth through suffering.",
        "interpretive_placements": {
            "favorable": {
                "houses": [7, 3, 6, 10, 11, 8, 12],
                "signs": ["Libra", "Aquarius", "Capricorn"],
            },
            "unfavorable": {
                "signs": ["Aries", "Leo", "Cancer", "Scorpio"],
                "houses": [1, 4, 5],
            },
        },
    },
    "Rahu": {
        "psychological_profile": {
            "strengths": [
                "Innovation",
                "Ambition",
                "Out-of-box thinking",
                "Fearlessness",
            ],
            "weaknesses": [
                "Obsession",
                "Addiction",
                "Paranoia",
                "Deceit",
                "Restlessness",
            ],
            "mental_tendencies": "Unconventional, ambitious, cunning, dissatisfied.",
        },
        "spiritual_significance": "The Attachment to Maya. The force that propels incarnation.",
        "interpretive_placements": {
            "favorable": {
                "houses": [3, 6, 10, 11],
                "signs": ["Taurus", "Gemini", "Aquarius", "Virgo"],
            },
            "unfavorable": {
                "signs": ["Scorpio", "Aries", "Leo", "Cancer"],
                "houses": [8, 4],
            },
        },
    },
    "Ketu": {
        "psychological_profile": {
            "strengths": [
                "Detachment",
                "Intuition",
                "Concentration",
                "Insight",
                "Non-attachment",
            ],
            "weaknesses": [
                "Apathy",
                "Confusion",
                "Self-destruction",
                "Isolation",
                "Unpredictability",
            ],
            "mental_tendencies": "Introverted, abstract, critical, dissatisfied with matter.",
        },
        "spiritual_significance": "The Breaker of Forms. The force of liberation and enlightenment.",
        "interpretive_placements": {
            "favorable": {
                "houses": [12, 8, 9, 5],
                "signs": ["Scorpio", "Sagittarius", "Pisces"],
            },
            "unfavorable": {"signs": ["Taurus", "Cancer", "Leo"], "houses": [2, 4]},
        },
    },
    "Upagrahas": {
        "Mandi": {
            "remedy": "Worship of Lord Shiva (Mrityunjaya) or Snake deities.",
            "notes": "Highly Malefic. Causes death, poison, and heavy karma.",
        },
        "Gulika": {
            "remedy": "Lighting sesame oil lamps on Saturdays.",
            "notes": "Slow moving, causing delays and obstructions.",
        },
        "Kaala": {"remedy": "Surya Namaskar and Aditya Hridaya Stotram."},
        "Mrityu": {"remedy": "Worship of Narasimha or Kartikeya."},
        "Arthaprahara": {"remedy": "Vishnu Sahasranama."},
        "Yamaghantaka": {"remedy": "Chanting Guru Mantra."},
    },
}
