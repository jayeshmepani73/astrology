# NOTE: Ignore multiline comments/docstrings per project instruction.
# Knowledge Base: Graha (Navagraha) + Upagrahas (Sub-Planets)
# Implemented primary source: BPHS (Bṛhat Parāśara Horā Śāstra).
# Upagraha computation rules: BPHS (kāla-vela portions + computed Dhuma..Upaketu).
# Generated: 2026-02-09T05:57:55

import math

BPHS_CH3_URL = "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-3/"

BPHS_CH4_URL = "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-4/"

NAVAGRAHA_ORDER = [
    "Sun",
    "Moon",
    "Mars",
    "Mercury",
    "Jupiter",
    "Venus",
    "Saturn",
    "Rahu",
    "Ketu",
]

RASA_LORDS = {
    "Sun": "bitter",
    "Moon": "saline",
    "Mars": "pungent",
    "Mercury": "mixed",
    "Jupiter": "sweet",
    "Venus": "sour",
    "Saturn": "astringent",
}

DIRECTION_LORDS = {
    "Sun": "east",
    "Moon": "west",
    "Mars": "south",
    "Mercury": "north",
    "Jupiter": "northeast",
    "Venus": "southeast",
    "Saturn": "southwest",
}

DAY_NIGHT_STRENGTH = {
    "Sun": "day",
    "Moon": "night",
    "Mars": "night",
    "Mercury": "always",
    "Jupiter": "day",
    "Venus": "day",
    "Saturn": "night",
}

FORTNIGHT_STRENGTH_NOTE = {
    "bright_half": "benefics are stronger in the bright half (śukla pakṣa)",
    "dark_half": "malefics are stronger in the dark half (kṛṣṇa pakṣa)",
}

AYANA_STRENGTH_NOTE = {
    "uttarayana": "benefics are stronger in the northward course",
    "dakshinayana": "malefics are stronger in the southward course",
}

TISSUE_LORDS = {
    "Sun": "bone",
    "Moon": "blood",
    "Mars": "marrow",
    "Mercury": "skin",
    "Jupiter": "fat",
    "Venus": "semen (vīrya)",
    "Saturn": "sinew (snāyu)",
}

METAL_GEM_ASSOC = {
    "Sun": "copper",
    "Moon": "pearl",
    "Mars": "coral",
    "Mercury": "emerald",
    "Jupiter": "gold",
    "Venus": "diamond",
    "Saturn": "iron",
    "Rahu": "lead",
    "Ketu": "blue sapphire",
}

EXALTATION_SIGNS = {
    "Sun": "Aries",
    "Moon": "Taurus",
    "Mars": "Capricorn",
    "Mercury": "Virgo",
    "Jupiter": "Cancer",
    "Venus": "Pisces",
    "Saturn": "Libra",
}

EXALTATION_DEGREES = {
    "Sun": 10,
    "Moon": 3,
    "Mars": 28,
    "Mercury": 15,
    "Jupiter": 5,
    "Venus": 9,
    "Saturn": 20,
}

MOOLATRIKONA = {
    "Sun": {"sign": "Leo", "range_deg": [0, 20], "rest_is_own_house": True},
    "Moon": {"sign": "Taurus", "range_deg": [3, 30]},
    "Mars": {"sign": "Aries", "range_deg": [0, 12], "rest_is_own_house": True},
    "Mercury": {"sign": "Virgo", "range_deg": [15, 20]},
    "Jupiter": {"sign": "Sagittarius", "range_deg": [0, 10], "rest_is_own_house": True},
    "Venus": {"sign": "Libra", "range_deg": [0, 15], "rest_is_own_house": True},
    "Saturn": {"sign": "Aquarius", "range_deg": [0, 20], "rest_is_own_house": True},
}

FRIENDSHIP_RULES_BPHS = {
    "natural_friend_definition": "lords of 2,4,8,12,1,5,9 and exaltation-sign lord from a planet are friends; others "
    "enemies/neutrals (BPHS Ch.3 v55)",
    "temporary_friend_definition": "planets in 10,4,11,3,2,12 from a planet are temporary friends; others temporary "
    "enemies (BPHS Ch.3 v56)",
    "compound_friendship_definition": "combine natural and temporary to classify adhimitra, mitra, sama, śatru, adhiśatru "
    "(BPHS Ch.3 v57-58)",
    "source": {
        "text": "BPHS",
        "chapter": 3,
        "verses": [55, 56, 57, 58],
        "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-3/",
    },
}

PLANETS = {
    "Sun": {
        "key": "sun",
        "name_sa": {"iast": "Sūrya", "devanagari": "सूर्य"},
        "order_bphs": 1,
        "benefic_malefic": "malefic (natural) (BPHS Ch.3 v11)",
        "gender": "male (BPHS Ch.3 v19)",
        "varna": "kshatriya (BPHS Ch.3 v21)",
        "guna": "sattva (BPHS Ch.3 v22)",
        "deity": "Agni (BPHS Ch.3 v18)",
        "tissue_lordship": "bone",
        "taste_rasa": "bitter",
        "direction": "east",
        "strength_day_night": "day",
        "metal_gem": "copper",
        "physical": {
            "eyes": "honey-colored and tawny",
            "body": "square",
            "constitution": "pitta",
            "hair": "sparse",
            "traits": ["pure", "intelligent"],
        },
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [10, 11, 18, 19, 21, 22, 23, 31, 34, 35, 36, 37, 43],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-3/",
            }
        ],
    },
    "Moon": {
        "key": "moon",
        "name_sa": {"iast": "Candra", "devanagari": "चन्द्र"},
        "order_bphs": 2,
        "benefic_malefic": "benefic by default; waning Moon becomes malefic (BPHS Ch.3 v11)",
        "gender": "female (BPHS Ch.3 v19)",
        "varna": "vaishya (BPHS Ch.3 v21)",
        "guna": "sattva (BPHS Ch.3 v22)",
        "deity": "Varuṇa (BPHS Ch.3 v18)",
        "tissue_lordship": "blood",
        "taste_rasa": "saline",
        "direction": "west",
        "strength_day_night": "night",
        "metal_gem": "pearl",
        "physical": {
            "body": "round",
            "humors": "abundance of vāta and kapha",
            "traits": [
                "wise",
                "auspicious eyes",
                "sweet speech",
                "restless",
                "lovesick",
            ],
        },
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [11, 18, 19, 21, 22, 24, 31, 34, 35, 36, 37, 43],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-3/",
            }
        ],
    },
    "Mars": {
        "key": "mars",
        "name_sa": {"iast": "Maṅgala / Bhauma", "devanagari": "मङ्गल"},
        "order_bphs": 3,
        "benefic_malefic": "malefic (natural) (BPHS Ch.3 v11)",
        "gender": "male (BPHS Ch.3 v19)",
        "varna": "kshatriya (BPHS Ch.3 v21)",
        "guna": "tamas (BPHS Ch.3 v22)",
        "deity": "Skanda (BPHS Ch.3 v18)",
        "tissue_lordship": "marrow",
        "taste_rasa": "pungent",
        "direction": "south",
        "strength_day_night": "night",
        "metal_gem": "coral",
        "physical": {
            "eyes": "red",
            "traits": ["cruel", "fickle", "noble physique", "prone to anger"],
            "constitution": "pitta",
            "build": "slender waist/body",
        },
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [11, 18, 19, 21, 22, 25, 31, 34, 35, 36, 37, 43],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-3/",
            }
        ],
    },
    "Mercury": {
        "key": "mercury",
        "name_sa": {"iast": "Budha", "devanagari": "बुध"},
        "order_bphs": 4,
        "benefic_malefic": "benefic by default; becomes malefic with malefics (BPHS Ch.3 v11)",
        "gender": "neuter (BPHS Ch.3 v19)",
        "varna": "vaishya (BPHS Ch.3 v21)",
        "guna": "rajas (BPHS Ch.3 v22)",
        "deity": "Viṣṇu (BPHS Ch.3 v18)",
        "tissue_lordship": "skin",
        "taste_rasa": "mixed",
        "direction": "north",
        "strength_day_night": "always",
        "metal_gem": "emerald",
        "physical": {
            "traits": ["excellent physique", "eloquent", "fond of humor"],
            "dosha": ["pitta", "kapha"],
            "constitution": "vāta (maruta)",
        },
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [11, 18, 19, 21, 22, 26, 31, 34, 35, 36, 37, 43],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-3/",
            }
        ],
    },
    "Jupiter": {
        "key": "jupiter",
        "name_sa": {"iast": "Guru / Bṛhaspati", "devanagari": "गुरु"},
        "order_bphs": 5,
        "benefic_malefic": "benefic (BPHS Ch.3 v11 implies among benefics)",
        "gender": "male (BPHS Ch.3 v19)",
        "varna": "brahmin (BPHS Ch.3 v21)",
        "guna": "sattva (BPHS Ch.3 v22)",
        "deity": "Indra (BPHS Ch.3 v18)",
        "tissue_lordship": "fat",
        "taste_rasa": "sweet",
        "direction": "northeast",
        "strength_day_night": "day",
        "metal_gem": "gold",
        "physical": {
            "build": "large physique",
            "hair_eyes": "tawny in hair and eyes",
            "constitution": "kapha",
            "traits": ["intelligent", "expert in all scriptures"],
        },
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [11, 18, 19, 21, 22, 27, 31, 34, 35, 36, 37, 43],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-3/",
            }
        ],
    },
    "Venus": {
        "key": "venus",
        "name_sa": {"iast": "Śukra / Bhṛgu-suta", "devanagari": "शुक्र"},
        "order_bphs": 6,
        "benefic_malefic": "benefic (BPHS Ch.3 v11 implies among benefics)",
        "gender": "female (BPHS Ch.3 v19)",
        "varna": "brahmin (BPHS Ch.3 v21)",
        "guna": "rajas (BPHS Ch.3 v22)",
        "deity": "Śacī (BPHS Ch.3 v18)",
        "tissue_lordship": "semen (vīrya)",
        "taste_rasa": "sour",
        "direction": "southeast",
        "strength_day_night": "day",
        "metal_gem": "diamond",
        "physical": {
            "traits": [
                "happy",
                "charming and excellent physique",
                "beautiful eyes",
                "poet/composer",
            ],
            "humor": "excess kapha",
            "constitution": "vāta (anila)",
            "hair": "curly",
        },
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [11, 18, 19, 21, 22, 28, 31, 34, 35, 36, 37, 43],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-3/",
            }
        ],
    },
    "Saturn": {
        "key": "saturn",
        "name_sa": {"iast": "Śani / Sauri", "devanagari": "शनि"},
        "order_bphs": 7,
        "benefic_malefic": "malefic (natural) (BPHS Ch.3 v11)",
        "gender": "neuter (BPHS Ch.3 v19)",
        "varna": "shudra (BPHS Ch.3 v21)",
        "guna": "tamas (BPHS Ch.3 v22)",
        "deity": None,
        "tissue_lordship": "sinew (snāyu)",
        "taste_rasa": "astringent",
        "direction": "southwest",
        "strength_day_night": "night",
        "metal_gem": "iron",
        "physical": {
            "build": "lean and tall",
            "eyes": "tawny",
            "constitution": "vāta (anila)",
            "traits": ["large teeth", "lazy", "lame", "rough body/head hair"],
        },
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [11, 19, 21, 22, 29, 31, 34, 35, 36, 37, 43],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-3/",
            }
        ],
    },
    "Rahu": {
        "key": "rahu",
        "name_sa": {"iast": "Rāhu / Svarbhānu", "devanagari": "राहु"},
        "order_bphs": 8,
        "benefic_malefic": "malefic (natural) (BPHS Ch.3 v11)",
        "metal_gem": "lead",
        "notes": ["BPHS Ch.3 v30 states Ketu is similar to Svarbhānu (Rāhu)."],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [10, 11, 30, 43],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-3/",
            }
        ],
    },
    "Ketu": {
        "key": "ketu",
        "name_sa": {"iast": "Ketu / Śikhī", "devanagari": "केतु"},
        "order_bphs": 9,
        "benefic_malefic": "malefic (natural) (BPHS Ch.3 v11)",
        "metal_gem": "blue sapphire",
        "physical": {
            "appearance": "smoky",
            "body_color": "blue",
            "habitat": "forest",
            "temperament": "formidable",
            "constitution": "vāta",
            "trait": "intelligent; similar to Svarbhānu (Rāhu)",
        },
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [10, 11, 30, 43],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-3/",
            }
        ],
    },
}

_SYSTEM = {
    "allowed_sources_declared_by_user": [
        "BPHS (Parashara)",
        "Jaimini Upadesa Sutras",
        "Garga Hora",
        "Bhrigu Samhita",
        "Vasistha Samhita (Hora Skandha)",
        "Vyasa Hora",
        "Shuka Jataka/Hora",
        "Kashyapa Hora",
        "Atri Hora",
        "Shaunaka Hora",
        "Chyavana Hora",
        "Bharadvaja Hora",
        "Devala Hora",
        "Lomasha Samhita",
        "Brihaspati Hora",
        "Shukra Hora",
        "Shiva Hora",
        "Shalihotra Ashva Shastra",
        "Shakuna Shastra",
        "Kurma Purana (occult sections)",
        "Vamana Purana (occult sections)",
        "Selected Rishi-krita Nadi lineages",
    ],
    "implemented_sources_in_this_file": ["BPHS (Parashara)"],
    "rasi_aspect_rule": {
        "rule_summary": "Aspects are primarily based on rāśi (sign) modality: planets in movable signs "
        "aspect fixed signs (except adjacent); planets in fixed signs aspect movable "
        "signs (except adjacent); planets in dual signs aspect other dual signs.",
        "source": {
            "text": "BPHS",
            "chapter": 8,
            "verses": [1, 2, 3, 4, 5],
            "url": "https://saptamatrika.ru/brihat-parashara-hora-shastra/chapter-09-rashi-drishthi/",
        },
    },
    "upagrahas": {
        "kala_vela": {
            "Gulika": {
                "type": "kala_vela",
                "aliases": ["Mandi"],
                "definition": "Longitude of Gulika is the ascendant degree at the beginning of "
                "Saturn's assigned portion in the day/night division scheme.",
                "calculation": {
                    "method": "day_night_eight_parts",
                    "rules": {
                        "rule_summary": "Divide day duration into 8 equal "
                        "parts; 8th is lordless; distribute "
                        "the 7 ruled parts to the 7 planets "
                        "starting from weekday lord. "
                        "Saturn's part gives Gulika; Sun's "
                        "gives Kaala; Mars gives Mrityu; "
                        "Jupiter gives Yamaghantaka; Mercury "
                        "gives Ardhaprahara. For night, "
                        "again divide into 8 parts; "
                        "distribute starting from the lord "
                        "of the 5th weekday counted from the "
                        "day.",
                        "source": {
                            "text": "BPHS",
                            "chapter": 3,
                            "verses": [69, 70],
                            "pdf_line_hint": "P4-P5",
                            "url": "https://vedic-astro.s3.amazonaws.com/books/bhrihat_parasara_hora_shastra.pdf",
                        },
                    },
                },
            },
            "Mandi": {
                "type": "kala_vela",
                "aliases": ["Gulika"],
                "definition": "Often used in later tradition as a synonym for Gulika. This BPHS "
                "edition explicitly defines Gulika; it does not separately define "
                "Mandi as distinct.",
                "calculation": {"method": "same_as_gulika"},
                "notes": [
                    "Keep as separate only if another user-allowed rishi-attributed "
                    "source explicitly distinguishes it."
                ],
            },
            "Kaala": {
                "type": "kala_vela",
                "aliases": ["Kala"],
                "definition": "Kaala (a kāla-vela) corresponds to the portion ruled by the Sun "
                "in the same day/night division scheme.",
                "calculation": {
                    "method": "day_night_eight_parts",
                    "rules": {
                        "rule_summary": "Divide day duration into 8 equal "
                        "parts; 8th is lordless; distribute "
                        "the 7 ruled parts to the 7 planets "
                        "starting from weekday lord. Saturn's "
                        "part gives Gulika; Sun's gives "
                        "Kaala; Mars gives Mrityu; Jupiter "
                        "gives Yamaghantaka; Mercury gives "
                        "Ardhaprahara. For night, again "
                        "divide into 8 parts; distribute "
                        "starting from the lord of the 5th "
                        "weekday counted from the day.",
                        "source": {
                            "text": "BPHS",
                            "chapter": 3,
                            "verses": [69, 70],
                            "pdf_line_hint": "P4-P5",
                            "url": "https://vedic-astro.s3.amazonaws.com/books/bhrihat_parasara_hora_shastra.pdf",
                        },
                    },
                },
            },
            "Mrityu": {
                "type": "kala_vela",
                "aliases": ["Mr̥tyu"],
                "definition": "Mrityu corresponds to the portion ruled by Mars in the "
                "kāla-vela scheme.",
                "calculation": {
                    "method": "day_night_eight_parts",
                    "rules": {
                        "rule_summary": "Divide day duration into 8 equal "
                        "parts; 8th is lordless; distribute "
                        "the 7 ruled parts to the 7 planets "
                        "starting from weekday lord. "
                        "Saturn's part gives Gulika; Sun's "
                        "gives Kaala; Mars gives Mrityu; "
                        "Jupiter gives Yamaghantaka; Mercury "
                        "gives Ardhaprahara. For night, "
                        "again divide into 8 parts; "
                        "distribute starting from the lord "
                        "of the 5th weekday counted from the "
                        "day.",
                        "source": {
                            "text": "BPHS",
                            "chapter": 3,
                            "verses": [69, 70],
                            "pdf_line_hint": "P4-P5",
                            "url": "https://vedic-astro.s3.amazonaws.com/books/bhrihat_parasara_hora_shastra.pdf",
                        },
                    },
                },
            },
            "Ardhaprahara": {
                "type": "kala_vela",
                "aliases": ["Arthaprahara", "Ardha-prahara"],
                "definition": "Ardhaprahara corresponds to the portion ruled by Mercury "
                "in the kāla-vela scheme.",
                "calculation": {
                    "method": "day_night_eight_parts",
                    "rules": {
                        "rule_summary": "Divide day duration into 8 "
                        "equal parts; 8th is lordless; "
                        "distribute the 7 ruled parts "
                        "to the 7 planets starting "
                        "from weekday lord. Saturn's "
                        "part gives Gulika; Sun's "
                        "gives Kaala; Mars gives "
                        "Mrityu; Jupiter gives "
                        "Yamaghantaka; Mercury gives "
                        "Ardhaprahara. For night, "
                        "again divide into 8 parts; "
                        "distribute starting from the "
                        "lord of the 5th weekday "
                        "counted from the day.",
                        "source": {
                            "text": "BPHS",
                            "chapter": 3,
                            "verses": [69, 70],
                            "pdf_line_hint": "P4-P5",
                            "url": "https://vedic-astro.s3.amazonaws.com/books/bhrihat_parasara_hora_shastra.pdf",
                        },
                    },
                },
            },
            "Yamaghantaka": {
                "type": "kala_vela",
                "aliases": ["Yama-ghantaka"],
                "definition": "Yamaghantaka corresponds to the portion ruled by Jupiter "
                "in the kāla-vela scheme.",
                "calculation": {
                    "method": "day_night_eight_parts",
                    "rules": {
                        "rule_summary": "Divide day duration into 8 "
                        "equal parts; 8th is lordless; "
                        "distribute the 7 ruled parts "
                        "to the 7 planets starting "
                        "from weekday lord. Saturn's "
                        "part gives Gulika; Sun's "
                        "gives Kaala; Mars gives "
                        "Mrityu; Jupiter gives "
                        "Yamaghantaka; Mercury gives "
                        "Ardhaprahara. For night, "
                        "again divide into 8 parts; "
                        "distribute starting from the "
                        "lord of the 5th weekday "
                        "counted from the day.",
                        "source": {
                            "text": "BPHS",
                            "chapter": 3,
                            "verses": [69, 70],
                            "pdf_line_hint": "P4-P5",
                            "url": "https://vedic-astro.s3.amazonaws.com/books/bhrihat_parasara_hora_shastra.pdf",
                        },
                    },
                },
            },
        },
        "non_luminous_upagrahas": {
            "Dhuma": {
                "type": "upagraha_non_luminous",
                "definition": "A computed non-luminous upagraha derived from the "
                "Sun's longitude.",
                "calculation": {
                    "from": "Sun",
                    "formula": "Sun + 4 signs + 13°20'",
                    "function": "compute_dhuma",
                },
                "sources": [
                    {
                        "text": "BPHS",
                        "chapter": 3,
                        "verses": [62, 63, 64, 65, 66, 67, 68],
                        "pdf_line_hint": "P4",
                    }
                ],
            },
            "Vyatipata": {
                "type": "upagraha_non_luminous",
                "aliases": ["Vyatipat"],
                "definition": "Computed as the complementary point of Dhuma "
                "(360° - Dhuma).",
                "calculation": {
                    "from": "Dhuma",
                    "formula": "360° - Dhuma",
                    "function": "compute_vyatipata",
                },
                "sources": [
                    {
                        "text": "BPHS",
                        "chapter": 3,
                        "verses": [62, 63, 64, 65, 66, 67, 68],
                        "pdf_line_hint": "P4",
                    }
                ],
            },
            "Parivesha": {
                "type": "upagraha_non_luminous",
                "aliases": ["Parivesh", "Paridhi", "Parivesh"],
                "definition": "Computed as Vyatipata + 180°.",
                "calculation": {
                    "from": "Vyatipata",
                    "formula": "Vyatipata + 180°",
                    "function": "compute_parivesha",
                },
                "sources": [
                    {
                        "text": "BPHS",
                        "chapter": 3,
                        "verses": [62, 63, 64, 65, 66, 67, 68],
                        "pdf_line_hint": "P4",
                    }
                ],
            },
            "Indrachapa": {
                "type": "upagraha_non_luminous",
                "aliases": ["IndraChapa", "Chap"],
                "definition": "Computed as the complementary point of "
                "Parivesha (360° - Parivesha).",
                "calculation": {
                    "from": "Parivesha",
                    "formula": "360° - Parivesha",
                    "function": "compute_indrachapa",
                },
                "sources": [
                    {
                        "text": "BPHS",
                        "chapter": 3,
                        "verses": [62, 63, 64, 65, 66, 67, 68],
                        "pdf_line_hint": "P4",
                    }
                ],
            },
            "Upaketu": {
                "type": "upagraha_non_luminous",
                "aliases": ["Dhwaja", "Dhwaj", "Sikhi"],
                "definition": "Computed as Indrachapa + 16°40'.",
                "calculation": {
                    "from": "Indrachapa",
                    "formula": "Indrachapa + 16°40'",
                    "function": "compute_upaketu",
                },
                "sources": [
                    {
                        "text": "BPHS",
                        "chapter": 3,
                        "verses": [62, 63, 64, 65, 66, 67, 68],
                        "pdf_line_hint": "P4",
                    }
                ],
            },
        },
        "notes": [
            "BPHS (in this common edition) explicitly describes Kaala, Mrityu, Ardhaprahara, "
            "Yamaghantaka, Gulika and the computed upagrahas Dhuma..Upaketu. It does not explicitly "
            "define 'Mandi' as a distinct body here; many later traditions use 'Mandi' as a synonym of "
            "Gulika."
        ],
    },
    "helpers": {
        "compute_dhuma": "compute_dhuma(sun_long_deg)",
        "compute_vyatipata": "compute_vyatipata(dhuma_deg)",
        "compute_parivesha": "compute_parivesha(vyatipata_deg)",
        "compute_indrachapa": "compute_indrachapa(parivesha_deg)",
        "compute_upaketu": "compute_upaketu(indrachapa_deg)",
    },
}


def _wrap360(x: float) -> float:
    x = x % 360.0
    return x if x >= 0 else x + 360.0


def compute_dhuma(sun_long_deg: float) -> float:
    # Dhuma = Sun + 4 signs + 13°20' = Sun + 133°20'
    return _wrap360(sun_long_deg + (4 * 30.0 + 13.0 + 20.0 / 60.0))


def compute_vyatipata(dhuma_deg: float) -> float:
    # Vyatipata = 360° - Dhuma
    return _wrap360(360.0 - dhuma_deg)


def compute_parivesha(vyatipata_deg: float) -> float:
    # Parivesha = Vyatipata + 180°
    return _wrap360(vyatipata_deg + 180.0)


def compute_indrachapa(parivesha_deg: float) -> float:
    # Indrachapa = 360° - Parivesha
    return _wrap360(360.0 - parivesha_deg)


def compute_upaketu(indrachapa_deg: float) -> float:
    # Upaketu = Indrachapa + 16°40'
    return _wrap360(indrachapa_deg + (16.0 + 40.0 / 60.0))


__all__ = [
    "BPHS_CH3_URL",
    "BPHS_CH4_URL",
    "NAVAGRAHA_ORDER",
    "RASA_LORDS",
    "DIRECTION_LORDS",
    "DAY_NIGHT_STRENGTH",
    "FORTNIGHT_STRENGTH_NOTE",
    "AYANA_STRENGTH_NOTE",
    "TISSUE_LORDS",
    "METAL_GEM_ASSOC",
    "EXALTATION_SIGNS",
    "EXALTATION_DEGREES",
    "MOOLATRIKONA",
    "FRIENDSHIP_RULES_BPHS",
    "PLANETS",
    "_SYSTEM",
    "compute_dhuma",
    "compute_vyatipata",
    "compute_parivesha",
    "compute_indrachapa",
    "compute_upaketu",
]
