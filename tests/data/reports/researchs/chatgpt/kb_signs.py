# NOTE: Ignore multiline comments/docstrings per project instruction.
# Knowledge Base: Rāśi / Signs (12)
# Implemented primary source: BPHS (Bṛhat Parāśara Horā Śāstra), plus BPHS chapter on Rāśi Dṛṣṭi as hosted on saptamatrika.ru.
# This file is structured for expansion to additional user-allowed sage-attributed sources.
# Generated: 2026-02-09T05:57:55

ZODIAC_SIGN_NAMES_EN = [
    "Aries",
    "Taurus",
    "Gemini",
    "Cancer",
    "Leo",
    "Virgo",
    "Libra",
    "Scorpio",
    "Sagittarius",
    "Capricorn",
    "Aquarius",
    "Pisces",
]

ZODIAC_SIGN_NAMES_SA_IAST = [
    "Meṣa",
    "Vṛṣabha",
    "Mithuna",
    "Karka",
    "Siṃha",
    "Kanyā",
    "Tulā",
    "Vṛścika",
    "Dhanu",
    "Makara",
    "Kumbha",
    "Mīna",
]

SIGN_LORDS = {
    0: "Mars",
    1: "Venus",
    2: "Mercury",
    3: "Moon",
    4: "Sun",
    5: "Mercury",
    6: "Venus",
    7: "Mars",
    8: "Jupiter",
    9: "Saturn",
    10: "Saturn",
    11: "Jupiter",
}

BPHS_RASI_CLASSIFICATION_RULES = {
    "summary": "BPHS states the 12 signs are (in order) alternating male/female; alternating malefic/benefic; and "
    "repeating movable/fixed/dual.",
    "interpretation_applied": {
        "male_signs": "odd signs starting from Aries",
        "female_signs": "even signs starting from Taurus",
        "movable_fixed_dual": "Aries movable; Taurus fixed; Gemini dual; then repeats",
        "malefic_benefic_rasi": "alternating starting from Aries as malefic",
    },
    "source": {
        "text": "BPHS",
        "chapter": 4,
        "verses": [3, 4],
        "pdf_line_hint": "P5-P6",
    },
}

BPHS_RASI_DRISHTI_RULES = {
    "summary": "BPHS rasi-dr̥ṣṭi: movable signs aspect fixed signs except the adjacent one; fixed signs aspect movable "
    "signs except the adjacent one; dual signs mutually aspect other dual signs.",
    "source": {
        "text": "BPHS",
        "chapter": 8,
        "verses": [1, 2, 3, 4, 5],
        "url": "https://saptamatrika.ru/brihat-parashara-hora-shastra/chapter-09-rashi-drishthi/",
    },
}

BPHS_RASI_DRISHTI_DIAGRAM_SECTORS = {
    "Aries": "east",
    "Taurus": "east",
    "Gemini": "north_east",
    "Cancer": "north",
    "Leo": "north",
    "Virgo": "north_west",
    "Libra": "west",
    "Scorpio": "west",
    "Sagittarius": "south_west",
    "Capricorn": "south",
    "Aquarius": "south",
    "Pisces": "south_east",
}

SIGNS = {
    0: {
        "index_1_based": 1,
        "key": "aries",
        "name_en": "Aries",
        "name_sa": {"iast": "Meṣa", "devanagari": "मेष"},
        "lord": "Mars",
        "color_terms": ["red"],
        "body_form": {"quadruped": True, "size": "short"},
        "strength": {"day_night": "night"},
        "direction_region": ["east"],
        "habitat": ["mountain"],
        "varna": ["royal/kingly-kin"],
        "guna": ["rajas"],
        "rising_type": "back_rising",
        "element_term": "fiery",
        "notes": [
            "BPHS describes Meṣa as red, short-bodied, quadruped, strong at night, eastern, mountainous, rajasic, "
            "back-rising, and fiery."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 4,
                "verses": [6, 7],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-4/",
            }
        ],
        "odd_even": "odd",
        "gender": "male",
        "mobility": "movable",
        "beneficence_class": "malefic",
        "bphs_rasi_aspect_diagram_sector": "east",
        "rasi_aspects": [
            {"index_1_based": 5, "name_en": "Leo"},
            {"index_1_based": 8, "name_en": "Scorpio"},
            {"index_1_based": 11, "name_en": "Aquarius"},
        ],
        "rasi_aspected_by": [
            {"index_1_based": 5, "name_en": "Leo"},
            {"index_1_based": 8, "name_en": "Scorpio"},
            {"index_1_based": 11, "name_en": "Aquarius"},
        ],
    },
    1: {
        "index_1_based": 2,
        "key": "taurus",
        "name_en": "Taurus",
        "name_sa": {"iast": "Vṛṣabha", "devanagari": "वृषभ"},
        "lord": "Venus",
        "color_terms": ["white"],
        "body_form": {"quadruped": True, "size": "long"},
        "strength": {"day_night": "night"},
        "direction_region": ["south"],
        "habitat": ["village/rural"],
        "varna": ["merchant"],
        "guna": ["rajas"],
        "rising_type": "back_rising",
        "element_term": "earthy",
        "notes": [
            "BPHS describes Vṛṣabha as white, long-bodied, quadruped, strong at night, southern, rural, mercantile, "
            "rajasic, back-rising, and earthy."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 4,
                "verses": [8],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-4/",
            }
        ],
        "odd_even": "even",
        "gender": "female",
        "mobility": "fixed",
        "beneficence_class": "benefic",
        "bphs_rasi_aspect_diagram_sector": "east",
        "rasi_aspects": [
            {"index_1_based": 4, "name_en": "Cancer"},
            {"index_1_based": 7, "name_en": "Libra"},
            {"index_1_based": 10, "name_en": "Capricorn"},
        ],
        "rasi_aspected_by": [
            {"index_1_based": 4, "name_en": "Cancer"},
            {"index_1_based": 7, "name_en": "Libra"},
            {"index_1_based": 10, "name_en": "Capricorn"},
        ],
    },
    2: {
        "index_1_based": 3,
        "key": "gemini",
        "name_en": "Gemini",
        "name_sa": {"iast": "Mithuna", "devanagari": "मिथुन"},
        "lord": "Mercury",
        "color_terms": ["green", "pale red"],
        "body_form": {"biped": True, "shape": "pair (couple)"},
        "strength": {"day_night": "night"},
        "direction_region": ["west"],
        "habitat": ["village/rural", "forest"],
        "varna": ["brahmin"],
        "rising_type": "head_rising",
        "element_term": "airy/windy",
        "notes": [
            "BPHS depicts Mithuna as a pair of humans (with a mace and a lute), biped, head-rising, strong at "
            "night, western, airy, green/pale-red, and brāhmaṇa."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 4,
                "verses": [9, 10],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-4/",
            }
        ],
        "odd_even": "odd",
        "gender": "male",
        "mobility": "dual",
        "beneficence_class": "malefic",
        "bphs_rasi_aspect_diagram_sector": "north_east",
        "rasi_aspects": [
            {"index_1_based": 6, "name_en": "Virgo"},
            {"index_1_based": 9, "name_en": "Sagittarius"},
            {"index_1_based": 12, "name_en": "Pisces"},
        ],
        "rasi_aspected_by": [
            {"index_1_based": 6, "name_en": "Virgo"},
            {"index_1_based": 9, "name_en": "Sagittarius"},
            {"index_1_based": 12, "name_en": "Pisces"},
        ],
    },
    3: {
        "index_1_based": 4,
        "key": "cancer",
        "name_en": "Cancer",
        "name_sa": {"iast": "Karka", "devanagari": "कर्क"},
        "lord": "Moon",
        "body_form": {"many_footed": True, "size": "bulky"},
        "guna": ["sattva"],
        "rising_type": "back_rising",
        "element_term": "watery",
        "notes": [
            "BPHS describes Karka as many-footed, bulky, sattvic, watery, back-rising; ruled by the Moon."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 4,
                "verses": [11],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-4/",
            }
        ],
        "odd_even": "even",
        "gender": "female",
        "mobility": "movable",
        "beneficence_class": "benefic",
        "bphs_rasi_aspect_diagram_sector": "north",
        "rasi_aspects": [
            {"index_1_based": 2, "name_en": "Taurus"},
            {"index_1_based": 8, "name_en": "Scorpio"},
            {"index_1_based": 11, "name_en": "Aquarius"},
        ],
        "rasi_aspected_by": [
            {"index_1_based": 2, "name_en": "Taurus"},
            {"index_1_based": 8, "name_en": "Scorpio"},
            {"index_1_based": 11, "name_en": "Aquarius"},
        ],
    },
    4: {
        "index_1_based": 5,
        "key": "leo",
        "name_en": "Leo",
        "name_sa": {"iast": "Siṃha", "devanagari": "सिंह"},
        "lord": "Sun",
        "guna": ["sattva"],
        "body_form": {"quadruped": True, "size": "large"},
        "varna": ["kshatriya"],
        "habitat": ["forest"],
        "rising_type": "head_rising",
        "direction_region": ["east"],
        "strength": {"day_night": "day"},
        "color_terms": ["pale"],
        "notes": [
            "BPHS describes Siṃha as sattvic, quadruped, kṣatriya, forest-dwelling, head-rising, large-bodied, "
            "pale, eastern, and strong by day; ruled by the Sun."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 4,
                "verses": [12],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-4/",
            }
        ],
        "odd_even": "odd",
        "gender": "male",
        "mobility": "fixed",
        "beneficence_class": "malefic",
        "bphs_rasi_aspect_diagram_sector": "north",
        "rasi_aspects": [
            {"index_1_based": 1, "name_en": "Aries"},
            {"index_1_based": 7, "name_en": "Libra"},
            {"index_1_based": 10, "name_en": "Capricorn"},
        ],
        "rasi_aspected_by": [
            {"index_1_based": 1, "name_en": "Aries"},
            {"index_1_based": 7, "name_en": "Libra"},
            {"index_1_based": 10, "name_en": "Capricorn"},
        ],
    },
    5: {
        "index_1_based": 6,
        "key": "virgo",
        "name_en": "Virgo",
        "name_sa": {"iast": "Kanyā", "devanagari": "कन्या"},
        "lord": "Mercury",
        "habitat": ["mountain"],
        "strength": {"day_night": "day"},
        "rising_type": "head_rising",
        "body_form": {"biped": True, "size": "medium"},
        "direction_motion": ["moves southward"],
        "varna": ["vaishya"],
        "color_terms": ["variegated/multicolored"],
        "guna": ["tamas"],
        "other_terms": ["virgin/maiden", "childlike"],
        "notes": [
            "BPHS describes Kanyā as mountainous, day-strong, head-rising, medium-bodied, biped, southward-moving, "
            "vaiśya, variegated, tamasic, virgin/maiden, and childlike; ruled by Mercury."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 4,
                "verses": [13, 14],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-4/",
            }
        ],
        "odd_even": "even",
        "gender": "female",
        "mobility": "dual",
        "beneficence_class": "benefic",
        "bphs_rasi_aspect_diagram_sector": "north_west",
        "rasi_aspects": [
            {"index_1_based": 3, "name_en": "Gemini"},
            {"index_1_based": 9, "name_en": "Sagittarius"},
            {"index_1_based": 12, "name_en": "Pisces"},
        ],
        "rasi_aspected_by": [
            {"index_1_based": 3, "name_en": "Gemini"},
            {"index_1_based": 9, "name_en": "Sagittarius"},
            {"index_1_based": 12, "name_en": "Pisces"},
        ],
    },
    6: {
        "index_1_based": 7,
        "key": "libra",
        "name_en": "Libra",
        "name_sa": {"iast": "Tulā", "devanagari": "तुला"},
        "lord": "Venus",
        "rising_type": "head_rising",
        "strength": {"day_night": "day"},
        "color_terms": ["dark/black", "reddish-brown"],
        "guna": ["rajas"],
        "direction_region": ["west"],
        "nature_terms": ["earthy", "also described with water+earth mixture"],
        "varna": [
            "shudra",
            "also described as brahmin-class in another verse of the same description",
        ],
        "body_form": {"biped": True, "size": "medium", "also_many_footed_term": True},
        "habitat": ["cavities/holes"],
        "temperament_terms": ["gentle"],
        "notes": [
            "BPHS provides a two-verse composite description for Tulā (ruled by Venus) including day-strength, "
            "west, rajas, and multiple physical descriptors."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 4,
                "verses": [15, 16],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-4/",
            }
        ],
        "odd_even": "odd",
        "gender": "male",
        "mobility": "movable",
        "beneficence_class": "malefic",
        "bphs_rasi_aspect_diagram_sector": "west",
        "rasi_aspects": [
            {"index_1_based": 2, "name_en": "Taurus"},
            {"index_1_based": 5, "name_en": "Leo"},
            {"index_1_based": 11, "name_en": "Aquarius"},
        ],
        "rasi_aspected_by": [
            {"index_1_based": 2, "name_en": "Taurus"},
            {"index_1_based": 5, "name_en": "Leo"},
            {"index_1_based": 11, "name_en": "Aquarius"},
        ],
    },
    7: {
        "index_1_based": 8,
        "key": "scorpio",
        "name_en": "Scorpio",
        "name_sa": {"iast": "Vṛścika", "devanagari": "वृश्चिक"},
        "lord": "Mars",
        "rising_type": "back_rising",
        "other_terms": ["rich in hair", "very sharp-pointed"],
        "notes": [
            "BPHS describes Vṛścika as rich in hair, very sharp-pointed, ruled by Mars, and back-rising."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 4,
                "verses": [17],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-4/",
            }
        ],
        "odd_even": "even",
        "gender": "female",
        "mobility": "fixed",
        "beneficence_class": "benefic",
        "bphs_rasi_aspect_diagram_sector": "west",
        "rasi_aspects": [
            {"index_1_based": 1, "name_en": "Aries"},
            {"index_1_based": 4, "name_en": "Cancer"},
            {"index_1_based": 10, "name_en": "Capricorn"},
        ],
        "rasi_aspected_by": [
            {"index_1_based": 1, "name_en": "Aries"},
            {"index_1_based": 4, "name_en": "Cancer"},
            {"index_1_based": 10, "name_en": "Capricorn"},
        ],
    },
    8: {
        "index_1_based": 9,
        "key": "sagittarius",
        "name_en": "Sagittarius",
        "name_sa": {"iast": "Dhanu", "devanagari": "धनु"},
        "lord": "Jupiter",
        "guna": ["sattva"],
        "color_terms": ["reddish-brown"],
        "strength": {"day_night": "night"},
        "element_term": "fiery",
        "varna": ["kshatriya"],
        "body_form": {
            "biped_at_start": True,
            "quadruped_at_end": True,
            "well_proportioned": True,
        },
        "symbol_terms": ["archer (bowman)"],
        "notes": [
            "BPHS describes Dhanu as ruled by Jupiter and sattvic; also reddish-brown, night-strong, fiery, "
            "kṣatriya, biped at the start and quadruped at the end, and an archer."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 4,
                "verses": [17, 18],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-4/",
            }
        ],
        "odd_even": "odd",
        "gender": "male",
        "mobility": "dual",
        "beneficence_class": "malefic",
        "bphs_rasi_aspect_diagram_sector": "south_west",
        "rasi_aspects": [
            {"index_1_based": 3, "name_en": "Gemini"},
            {"index_1_based": 6, "name_en": "Virgo"},
            {"index_1_based": 12, "name_en": "Pisces"},
        ],
        "rasi_aspected_by": [
            {"index_1_based": 3, "name_en": "Gemini"},
            {"index_1_based": 6, "name_en": "Virgo"},
            {"index_1_based": 12, "name_en": "Pisces"},
        ],
    },
    9: {
        "index_1_based": 10,
        "key": "capricorn",
        "name_en": "Capricorn",
        "name_sa": {"iast": "Makara", "devanagari": "मकर"},
        "lord": "Saturn",
        "direction_region": [
            "east (verse statement)",
            "south-oriented (verse statement)",
        ],
        "nature_terms": ["terrestrial", "lustrous", "earthy", "dark"],
        "strength": {"day_night": "night"},
        "rising_type": "back_rising",
        "body_form": {
            "size": "large",
            "variegated": True,
            "quadruped_at_start": True,
            "footless_at_end": True,
            "water_dwelling": True,
        },
        "habitat": ["forest"],
        "notes": [
            "BPHS describes Makara across two verses: terrestrial/lustrous and created by Brahmā; ruled by Saturn; "
            "dark and earthy, south-oriented, night-strong; back-rising; large, variegated, forest-dwelling; "
            "quadruped at start and footless at end; water-dwelling."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 4,
                "verses": [19, 20],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-4/",
            }
        ],
        "odd_even": "even",
        "gender": "female",
        "mobility": "movable",
        "beneficence_class": "benefic",
        "bphs_rasi_aspect_diagram_sector": "south",
        "rasi_aspects": [
            {"index_1_based": 2, "name_en": "Taurus"},
            {"index_1_based": 5, "name_en": "Leo"},
            {"index_1_based": 8, "name_en": "Scorpio"},
        ],
        "rasi_aspected_by": [
            {"index_1_based": 2, "name_en": "Taurus"},
            {"index_1_based": 5, "name_en": "Leo"},
            {"index_1_based": 8, "name_en": "Scorpio"},
        ],
    },
    10: {
        "index_1_based": 11,
        "key": "aquarius",
        "name_en": "Aquarius",
        "name_sa": {"iast": "Kumbha", "devanagari": "कुम्भ"},
        "lord": "Saturn",
        "strength": {"day_night": "day"},
        "body_form": {"half_body": True},
        "symbol_terms": ["pot"],
        "varna": ["shudra"],
        "element_term": "windy",
        "nature_terms": ["deep-water sign", "sign of gains"],
        "notes": [
            "BPHS describes Kumbha as half-bodied (with a pot), day-strong, a deep-water sign indicating gains; "
            "śūdra; windy; ruled by Saturn."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 4,
                "verses": [21],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-4/",
            }
        ],
        "odd_even": "odd",
        "gender": "male",
        "mobility": "fixed",
        "beneficence_class": "malefic",
        "bphs_rasi_aspect_diagram_sector": "south",
        "rasi_aspects": [
            {"index_1_based": 1, "name_en": "Aries"},
            {"index_1_based": 4, "name_en": "Cancer"},
            {"index_1_based": 7, "name_en": "Libra"},
        ],
        "rasi_aspected_by": [
            {"index_1_based": 1, "name_en": "Aries"},
            {"index_1_based": 4, "name_en": "Cancer"},
            {"index_1_based": 7, "name_en": "Libra"},
        ],
    },
    11: {
        "index_1_based": 12,
        "key": "pisces",
        "name_en": "Pisces",
        "name_sa": {"iast": "Mīna", "devanagari": "मीन"},
        "lord": "Jupiter",
        "element_term": "watery",
        "strength": {"day_night": "night", "part_of_sign": "latter part strong"},
        "body_form": {
            "no_arms": True,
            "strong": True,
            "water_dwelling": True,
            "size": "large",
        },
        "complexion_terms": ["yellow-white"],
        "direction_region": ["west"],
        "nature_terms": ["mixed nature", "indicates liberation"],
        "notes": [
            "BPHS describes Mīna as watery, night-strong, large-bodied and strong, water-dwelling; without arms; "
            "mixed nature; yellow-white complexion; latter part strong; western sign; ruled by Jupiter; indicates "
            "liberation."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 4,
                "verses": [22, 23],
                "url": "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-4/",
            }
        ],
        "odd_even": "even",
        "gender": "female",
        "mobility": "dual",
        "beneficence_class": "benefic",
        "bphs_rasi_aspect_diagram_sector": "south_east",
        "rasi_aspects": [
            {"index_1_based": 3, "name_en": "Gemini"},
            {"index_1_based": 6, "name_en": "Virgo"},
            {"index_1_based": 9, "name_en": "Sagittarius"},
        ],
        "rasi_aspected_by": [
            {"index_1_based": 3, "name_en": "Gemini"},
            {"index_1_based": 6, "name_en": "Virgo"},
            {"index_1_based": 9, "name_en": "Sagittarius"},
        ],
    },
}

helpers = {
    "rasi_aspects_indices": "rasi_aspects_indices(i_0_based) -> list[int]",
    "rasi_aspects_by_name": "Use SIGNS[i]['rasi_aspects']",
    "rasi_aspected_by": "Use SIGNS[i]['rasi_aspected_by']",
    "classification": "Use SIGNS[i]['odd_even'], ['gender'], ['mobility'], ['beneficence_class']",
}
