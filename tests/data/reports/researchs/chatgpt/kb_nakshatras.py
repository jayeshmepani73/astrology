# NOTE: Ignore multiline comments/docstrings per project instruction.
# Knowledge Base: Nakṣatra (27 lunar mansions)
# Implemented primary source: BPHS (Parāśara) references for nakshatra naming & Vimśottarī sequence; spans/padas are derived mathematically from 360°/27.
# Generated: 2026-02-09T05:57:55

import math

BPHS_CH3_URL = "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-3/"
BPHS_CH46_URL = "https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/"

NAKSHATRA_NAMES = [
    "Ashwini",
    "Bharani",
    "Krittika",
    "Rohini",
    "Mrigashirsha",
    "Ardra",
    "Punarvasu",
    "Pushya",
    "Ashlesha",
    "Magha",
    "Purva Phalguni",
    "Uttara Phalguni",
    "Hasta",
    "Chitra",
    "Swati",
    "Vishakha",
    "Anuradha",
    "Jyeshta",
    "Mula",
    "Purva Ashadha",
    "Uttara Ashadha",
    "Shravana",
    "Dhanishta",
    "Shatabhisha",
    "Purva Bhadrapada",
    "Uttara Bhadrapada",
    "Revati",
]

VIMSHOTTARI_LORD_CYCLE = [
    "Ketu",
    "Venus",
    "Sun",
    "Moon",
    "Mars",
    "Rahu",
    "Jupiter",
    "Saturn",
    "Mercury",
]
VIMSHOTTARI_YEARS = {
    "Ketu": 7,
    "Venus": 20,
    "Sun": 6,
    "Moon": 10,
    "Mars": 7,
    "Rahu": 18,
    "Jupiter": 16,
    "Saturn": 19,
    "Mercury": 17,
}
VIMSHOTTARI_GROUPS = {
    "Ketu": ["Ashwini", "Magha", "Mula"],
    "Venus": ["Bharani", "Purva Phalguni", "Purva Ashadha"],
    "Sun": ["Krittika", "Uttara Phalguni", "Uttara Ashadha"],
    "Moon": ["Rohini", "Hasta", "Shravana"],
    "Mars": ["Mrigashirsha", "Chitra", "Dhanishta"],
    "Rahu": ["Ardra", "Swati", "Shatabhisha"],
    "Jupiter": ["Punarvasu", "Vishakha", "Purva Bhadrapada"],
    "Saturn": ["Pushya", "Anuradha", "Uttara Bhadrapada"],
    "Mercury": ["Ashlesha", "Jyeshta", "Revati"],
}

NAKSHATRA_SPAN_DEG = 13.333333333333334  # 360/27
PADA_SPAN_DEG = 3.3333333333333335  # NAKSHATRA_SPAN_DEG/4

NAKSHATRAS_BY_INDEX_1 = {
    1: {
        "index_1_based": 1,
        "name_en": "Ashwini",
        "span_deg": {
            "start": 0.0,
            "end": 13.333333333333334,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 0.0,
                "end": 3.3333333333333335,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 3.3333333333333335,
                "end": 6.666666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 6.666666666666667,
                "end": 10.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 10.0,
                "end": 13.333333333333334,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Ketu",
        "vimshottari_years": 7,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    2: {
        "index_1_based": 2,
        "name_en": "Bharani",
        "span_deg": {
            "start": 13.333333333333334,
            "end": 26.666666666666668,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 13.333333333333334,
                "end": 16.666666666666668,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 16.666666666666668,
                "end": 20.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 20.0,
                "end": 23.333333333333336,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 23.333333333333336,
                "end": 26.666666666666668,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Venus",
        "vimshottari_years": 20,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    3: {
        "index_1_based": 3,
        "name_en": "Krittika",
        "span_deg": {
            "start": 26.666666666666668,
            "end": 40.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 26.666666666666668,
                "end": 30.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 30.0,
                "end": 33.333333333333336,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 33.333333333333336,
                "end": 36.66666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 36.66666666666667,
                "end": 40.0,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Sun",
        "vimshottari_years": 6,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    4: {
        "index_1_based": 4,
        "name_en": "Rohini",
        "span_deg": {
            "start": 40.0,
            "end": 53.333333333333336,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 40.0,
                "end": 43.333333333333336,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 43.333333333333336,
                "end": 46.666666666666664,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 46.666666666666664,
                "end": 50.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 50.0,
                "end": 53.333333333333336,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Moon",
        "vimshottari_years": 10,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    5: {
        "index_1_based": 5,
        "name_en": "Mrigashirsha",
        "span_deg": {
            "start": 53.333333333333336,
            "end": 66.66666666666667,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 53.333333333333336,
                "end": 56.66666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 56.66666666666667,
                "end": 60.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 60.0,
                "end": 63.333333333333336,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 63.333333333333336,
                "end": 66.66666666666667,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Mars",
        "vimshottari_years": 7,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    6: {
        "index_1_based": 6,
        "name_en": "Ardra",
        "span_deg": {
            "start": 66.66666666666667,
            "end": 80.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 66.66666666666667,
                "end": 70.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 70.0,
                "end": 73.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 73.33333333333334,
                "end": 76.66666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 76.66666666666667,
                "end": 80.0,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Rahu",
        "vimshottari_years": 18,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    7: {
        "index_1_based": 7,
        "name_en": "Punarvasu",
        "span_deg": {
            "start": 80.0,
            "end": 93.33333333333334,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 80.0,
                "end": 83.33333333333333,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 83.33333333333333,
                "end": 86.66666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 86.66666666666667,
                "end": 90.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 90.0,
                "end": 93.33333333333333,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Jupiter",
        "vimshottari_years": 16,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    8: {
        "index_1_based": 8,
        "name_en": "Pushya",
        "span_deg": {
            "start": 93.33333333333334,
            "end": 106.66666666666667,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 93.33333333333334,
                "end": 96.66666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 96.66666666666667,
                "end": 100.00000000000001,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 100.00000000000001,
                "end": 103.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 103.33333333333334,
                "end": 106.66666666666667,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Saturn",
        "vimshottari_years": 19,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    9: {
        "index_1_based": 9,
        "name_en": "Ashlesha",
        "span_deg": {
            "start": 106.66666666666667,
            "end": 120.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 106.66666666666667,
                "end": 110.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 110.0,
                "end": 113.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 113.33333333333334,
                "end": 116.66666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 116.66666666666667,
                "end": 120.0,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Mercury",
        "vimshottari_years": 17,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    10: {
        "index_1_based": 10,
        "name_en": "Magha",
        "span_deg": {
            "start": 120.0,
            "end": 133.33333333333334,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 120.0,
                "end": 123.33333333333333,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 123.33333333333333,
                "end": 126.66666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 126.66666666666667,
                "end": 130.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 130.0,
                "end": 133.33333333333334,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Ketu",
        "vimshottari_years": 7,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    11: {
        "index_1_based": 11,
        "name_en": "Purva Phalguni",
        "span_deg": {
            "start": 133.33333333333334,
            "end": 146.66666666666669,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 133.33333333333334,
                "end": 136.66666666666669,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 136.66666666666669,
                "end": 140.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 140.0,
                "end": 143.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 143.33333333333334,
                "end": 146.66666666666669,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Venus",
        "vimshottari_years": 20,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    12: {
        "index_1_based": 12,
        "name_en": "Uttara Phalguni",
        "span_deg": {
            "start": 146.66666666666669,
            "end": 160.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 146.66666666666669,
                "end": 150.00000000000003,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 150.00000000000003,
                "end": 153.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 153.33333333333334,
                "end": 156.66666666666669,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 156.66666666666669,
                "end": 160.00000000000003,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Sun",
        "vimshottari_years": 6,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    13: {
        "index_1_based": 13,
        "name_en": "Hasta",
        "span_deg": {
            "start": 160.0,
            "end": 173.33333333333334,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 160.0,
                "end": 163.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 163.33333333333334,
                "end": 166.66666666666666,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 166.66666666666666,
                "end": 170.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 170.0,
                "end": 173.33333333333334,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Moon",
        "vimshottari_years": 10,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    14: {
        "index_1_based": 14,
        "name_en": "Chitra",
        "span_deg": {
            "start": 173.33333333333334,
            "end": 186.66666666666669,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 173.33333333333334,
                "end": 176.66666666666669,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 176.66666666666669,
                "end": 180.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 180.0,
                "end": 183.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 183.33333333333334,
                "end": 186.66666666666669,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Mars",
        "vimshottari_years": 7,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    15: {
        "index_1_based": 15,
        "name_en": "Swati",
        "span_deg": {
            "start": 186.66666666666669,
            "end": 200.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 186.66666666666669,
                "end": 190.00000000000003,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 190.00000000000003,
                "end": 193.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 193.33333333333334,
                "end": 196.66666666666669,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 196.66666666666669,
                "end": 200.00000000000003,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Rahu",
        "vimshottari_years": 18,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    16: {
        "index_1_based": 16,
        "name_en": "Vishakha",
        "span_deg": {
            "start": 200.0,
            "end": 213.33333333333334,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 200.0,
                "end": 203.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 203.33333333333334,
                "end": 206.66666666666666,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 206.66666666666666,
                "end": 210.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 210.0,
                "end": 213.33333333333334,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Jupiter",
        "vimshottari_years": 16,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    17: {
        "index_1_based": 17,
        "name_en": "Anuradha",
        "span_deg": {
            "start": 213.33333333333334,
            "end": 226.66666666666669,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 213.33333333333334,
                "end": 216.66666666666669,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 216.66666666666669,
                "end": 220.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 220.0,
                "end": 223.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 223.33333333333334,
                "end": 226.66666666666669,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Saturn",
        "vimshottari_years": 19,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    18: {
        "index_1_based": 18,
        "name_en": "Jyeshta",
        "span_deg": {
            "start": 226.66666666666669,
            "end": 240.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 226.66666666666669,
                "end": 230.00000000000003,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 230.00000000000003,
                "end": 233.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 233.33333333333334,
                "end": 236.66666666666669,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 236.66666666666669,
                "end": 240.00000000000003,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Mercury",
        "vimshottari_years": 17,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    19: {
        "index_1_based": 19,
        "name_en": "Mula",
        "span_deg": {
            "start": 240.0,
            "end": 253.33333333333334,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 240.0,
                "end": 243.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 243.33333333333334,
                "end": 246.66666666666666,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 246.66666666666666,
                "end": 250.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 250.0,
                "end": 253.33333333333334,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Ketu",
        "vimshottari_years": 7,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    20: {
        "index_1_based": 20,
        "name_en": "Purva Ashadha",
        "span_deg": {
            "start": 253.33333333333334,
            "end": 266.6666666666667,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 253.33333333333334,
                "end": 256.6666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 256.6666666666667,
                "end": 260.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 260.0,
                "end": 263.33333333333337,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 263.33333333333337,
                "end": 266.6666666666667,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Venus",
        "vimshottari_years": 20,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    21: {
        "index_1_based": 21,
        "name_en": "Uttara Ashadha",
        "span_deg": {
            "start": 266.6666666666667,
            "end": 280.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 266.6666666666667,
                "end": 270.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 270.0,
                "end": 273.33333333333337,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 273.33333333333337,
                "end": 276.6666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 276.6666666666667,
                "end": 280.0,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Sun",
        "vimshottari_years": 6,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    22: {
        "index_1_based": 22,
        "name_en": "Shravana",
        "span_deg": {
            "start": 280.0,
            "end": 293.33333333333337,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 280.0,
                "end": 283.3333333333333,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 283.3333333333333,
                "end": 286.6666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 286.6666666666667,
                "end": 290.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 290.0,
                "end": 293.3333333333333,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Moon",
        "vimshottari_years": 10,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    23: {
        "index_1_based": 23,
        "name_en": "Dhanishta",
        "span_deg": {
            "start": 293.33333333333337,
            "end": 306.6666666666667,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 293.33333333333337,
                "end": 296.6666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 296.6666666666667,
                "end": 300.00000000000006,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 300.00000000000006,
                "end": 303.33333333333337,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 303.33333333333337,
                "end": 306.6666666666667,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Mars",
        "vimshottari_years": 7,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    24: {
        "index_1_based": 24,
        "name_en": "Shatabhisha",
        "span_deg": {
            "start": 306.6666666666667,
            "end": 320.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 306.6666666666667,
                "end": 310.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 310.0,
                "end": 313.33333333333337,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 313.33333333333337,
                "end": 316.6666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 316.6666666666667,
                "end": 320.0,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Rahu",
        "vimshottari_years": 18,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    25: {
        "index_1_based": 25,
        "name_en": "Purva Bhadrapada",
        "span_deg": {
            "start": 320.0,
            "end": 333.33333333333337,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 320.0,
                "end": 323.3333333333333,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 323.3333333333333,
                "end": 326.6666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 326.6666666666667,
                "end": 330.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 330.0,
                "end": 333.3333333333333,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Jupiter",
        "vimshottari_years": 16,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    26: {
        "index_1_based": 26,
        "name_en": "Uttara Bhadrapada",
        "span_deg": {
            "start": 333.33333333333337,
            "end": 346.6666666666667,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 333.33333333333337,
                "end": 336.6666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 336.6666666666667,
                "end": 340.00000000000006,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 340.00000000000006,
                "end": 343.33333333333337,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 343.33333333333337,
                "end": 346.6666666666667,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Saturn",
        "vimshottari_years": 19,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    27: {
        "index_1_based": 27,
        "name_en": "Revati",
        "span_deg": {
            "start": 346.6666666666667,
            "end": 360.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 346.6666666666667,
                "end": 350.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 350.0,
                "end": 353.33333333333337,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 353.33333333333337,
                "end": 356.6666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 356.6666666666667,
                "end": 360.0,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Mercury",
        "vimshottari_years": 17,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
}

NAKSHATRAS_BY_INDEX_0 = {
    0: {
        "index_1_based": 1,
        "name_en": "Ashwini",
        "span_deg": {
            "start": 0.0,
            "end": 13.333333333333334,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 0.0,
                "end": 3.3333333333333335,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 3.3333333333333335,
                "end": 6.666666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 6.666666666666667,
                "end": 10.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 10.0,
                "end": 13.333333333333334,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Ketu",
        "vimshottari_years": 7,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    1: {
        "index_1_based": 2,
        "name_en": "Bharani",
        "span_deg": {
            "start": 13.333333333333334,
            "end": 26.666666666666668,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 13.333333333333334,
                "end": 16.666666666666668,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 16.666666666666668,
                "end": 20.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 20.0,
                "end": 23.333333333333336,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 23.333333333333336,
                "end": 26.666666666666668,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Venus",
        "vimshottari_years": 20,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    2: {
        "index_1_based": 3,
        "name_en": "Krittika",
        "span_deg": {
            "start": 26.666666666666668,
            "end": 40.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 26.666666666666668,
                "end": 30.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 30.0,
                "end": 33.333333333333336,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 33.333333333333336,
                "end": 36.66666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 36.66666666666667,
                "end": 40.0,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Sun",
        "vimshottari_years": 6,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    3: {
        "index_1_based": 4,
        "name_en": "Rohini",
        "span_deg": {
            "start": 40.0,
            "end": 53.333333333333336,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 40.0,
                "end": 43.333333333333336,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 43.333333333333336,
                "end": 46.666666666666664,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 46.666666666666664,
                "end": 50.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 50.0,
                "end": 53.333333333333336,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Moon",
        "vimshottari_years": 10,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    4: {
        "index_1_based": 5,
        "name_en": "Mrigashirsha",
        "span_deg": {
            "start": 53.333333333333336,
            "end": 66.66666666666667,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 53.333333333333336,
                "end": 56.66666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 56.66666666666667,
                "end": 60.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 60.0,
                "end": 63.333333333333336,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 63.333333333333336,
                "end": 66.66666666666667,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Mars",
        "vimshottari_years": 7,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    5: {
        "index_1_based": 6,
        "name_en": "Ardra",
        "span_deg": {
            "start": 66.66666666666667,
            "end": 80.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 66.66666666666667,
                "end": 70.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 70.0,
                "end": 73.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 73.33333333333334,
                "end": 76.66666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 76.66666666666667,
                "end": 80.0,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Rahu",
        "vimshottari_years": 18,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    6: {
        "index_1_based": 7,
        "name_en": "Punarvasu",
        "span_deg": {
            "start": 80.0,
            "end": 93.33333333333334,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 80.0,
                "end": 83.33333333333333,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 83.33333333333333,
                "end": 86.66666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 86.66666666666667,
                "end": 90.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 90.0,
                "end": 93.33333333333333,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Jupiter",
        "vimshottari_years": 16,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    7: {
        "index_1_based": 8,
        "name_en": "Pushya",
        "span_deg": {
            "start": 93.33333333333334,
            "end": 106.66666666666667,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 93.33333333333334,
                "end": 96.66666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 96.66666666666667,
                "end": 100.00000000000001,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 100.00000000000001,
                "end": 103.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 103.33333333333334,
                "end": 106.66666666666667,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Saturn",
        "vimshottari_years": 19,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    8: {
        "index_1_based": 9,
        "name_en": "Ashlesha",
        "span_deg": {
            "start": 106.66666666666667,
            "end": 120.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 106.66666666666667,
                "end": 110.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 110.0,
                "end": 113.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 113.33333333333334,
                "end": 116.66666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 116.66666666666667,
                "end": 120.0,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Mercury",
        "vimshottari_years": 17,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    9: {
        "index_1_based": 10,
        "name_en": "Magha",
        "span_deg": {
            "start": 120.0,
            "end": 133.33333333333334,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 120.0,
                "end": 123.33333333333333,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 123.33333333333333,
                "end": 126.66666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 126.66666666666667,
                "end": 130.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 130.0,
                "end": 133.33333333333334,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Ketu",
        "vimshottari_years": 7,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra into "
            "4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    10: {
        "index_1_based": 11,
        "name_en": "Purva Phalguni",
        "span_deg": {
            "start": 133.33333333333334,
            "end": 146.66666666666669,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 133.33333333333334,
                "end": 136.66666666666669,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 136.66666666666669,
                "end": 140.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 140.0,
                "end": 143.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 143.33333333333334,
                "end": 146.66666666666669,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Venus",
        "vimshottari_years": 20,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    11: {
        "index_1_based": 12,
        "name_en": "Uttara Phalguni",
        "span_deg": {
            "start": 146.66666666666669,
            "end": 160.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 146.66666666666669,
                "end": 150.00000000000003,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 150.00000000000003,
                "end": 153.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 153.33333333333334,
                "end": 156.66666666666669,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 156.66666666666669,
                "end": 160.00000000000003,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Sun",
        "vimshottari_years": 6,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    12: {
        "index_1_based": 13,
        "name_en": "Hasta",
        "span_deg": {
            "start": 160.0,
            "end": 173.33333333333334,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 160.0,
                "end": 163.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 163.33333333333334,
                "end": 166.66666666666666,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 166.66666666666666,
                "end": 170.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 170.0,
                "end": 173.33333333333334,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Moon",
        "vimshottari_years": 10,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    13: {
        "index_1_based": 14,
        "name_en": "Chitra",
        "span_deg": {
            "start": 173.33333333333334,
            "end": 186.66666666666669,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 173.33333333333334,
                "end": 176.66666666666669,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 176.66666666666669,
                "end": 180.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 180.0,
                "end": 183.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 183.33333333333334,
                "end": 186.66666666666669,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Mars",
        "vimshottari_years": 7,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    14: {
        "index_1_based": 15,
        "name_en": "Swati",
        "span_deg": {
            "start": 186.66666666666669,
            "end": 200.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 186.66666666666669,
                "end": 190.00000000000003,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 190.00000000000003,
                "end": 193.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 193.33333333333334,
                "end": 196.66666666666669,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 196.66666666666669,
                "end": 200.00000000000003,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Rahu",
        "vimshottari_years": 18,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    15: {
        "index_1_based": 16,
        "name_en": "Vishakha",
        "span_deg": {
            "start": 200.0,
            "end": 213.33333333333334,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 200.0,
                "end": 203.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 203.33333333333334,
                "end": 206.66666666666666,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 206.66666666666666,
                "end": 210.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 210.0,
                "end": 213.33333333333334,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Jupiter",
        "vimshottari_years": 16,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    16: {
        "index_1_based": 17,
        "name_en": "Anuradha",
        "span_deg": {
            "start": 213.33333333333334,
            "end": 226.66666666666669,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 213.33333333333334,
                "end": 216.66666666666669,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 216.66666666666669,
                "end": 220.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 220.0,
                "end": 223.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 223.33333333333334,
                "end": 226.66666666666669,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Saturn",
        "vimshottari_years": 19,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    17: {
        "index_1_based": 18,
        "name_en": "Jyeshta",
        "span_deg": {
            "start": 226.66666666666669,
            "end": 240.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 226.66666666666669,
                "end": 230.00000000000003,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 230.00000000000003,
                "end": 233.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 233.33333333333334,
                "end": 236.66666666666669,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 236.66666666666669,
                "end": 240.00000000000003,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Mercury",
        "vimshottari_years": 17,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    18: {
        "index_1_based": 19,
        "name_en": "Mula",
        "span_deg": {
            "start": 240.0,
            "end": 253.33333333333334,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 240.0,
                "end": 243.33333333333334,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 243.33333333333334,
                "end": 246.66666666666666,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 246.66666666666666,
                "end": 250.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 250.0,
                "end": 253.33333333333334,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Ketu",
        "vimshottari_years": 7,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    19: {
        "index_1_based": 20,
        "name_en": "Purva Ashadha",
        "span_deg": {
            "start": 253.33333333333334,
            "end": 266.6666666666667,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 253.33333333333334,
                "end": 256.6666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 256.6666666666667,
                "end": 260.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 260.0,
                "end": 263.33333333333337,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 263.33333333333337,
                "end": 266.6666666666667,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Venus",
        "vimshottari_years": 20,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    20: {
        "index_1_based": 21,
        "name_en": "Uttara Ashadha",
        "span_deg": {
            "start": 266.6666666666667,
            "end": 280.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 266.6666666666667,
                "end": 270.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 270.0,
                "end": 273.33333333333337,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 273.33333333333337,
                "end": 276.6666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 276.6666666666667,
                "end": 280.0,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Sun",
        "vimshottari_years": 6,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    21: {
        "index_1_based": 22,
        "name_en": "Shravana",
        "span_deg": {
            "start": 280.0,
            "end": 293.33333333333337,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 280.0,
                "end": 283.3333333333333,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 283.3333333333333,
                "end": 286.6666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 286.6666666666667,
                "end": 290.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 290.0,
                "end": 293.3333333333333,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Moon",
        "vimshottari_years": 10,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    22: {
        "index_1_based": 23,
        "name_en": "Dhanishta",
        "span_deg": {
            "start": 293.33333333333337,
            "end": 306.6666666666667,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 293.33333333333337,
                "end": 296.6666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 296.6666666666667,
                "end": 300.00000000000006,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 300.00000000000006,
                "end": 303.33333333333337,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 303.33333333333337,
                "end": 306.6666666666667,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Mars",
        "vimshottari_years": 7,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    23: {
        "index_1_based": 24,
        "name_en": "Shatabhisha",
        "span_deg": {
            "start": 306.6666666666667,
            "end": 320.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 306.6666666666667,
                "end": 310.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 310.0,
                "end": 313.33333333333337,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 313.33333333333337,
                "end": 316.6666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 316.6666666666667,
                "end": 320.0,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Rahu",
        "vimshottari_years": 18,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    24: {
        "index_1_based": 25,
        "name_en": "Purva Bhadrapada",
        "span_deg": {
            "start": 320.0,
            "end": 333.33333333333337,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 320.0,
                "end": 323.3333333333333,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 323.3333333333333,
                "end": 326.6666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 326.6666666666667,
                "end": 330.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 330.0,
                "end": 333.3333333333333,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Jupiter",
        "vimshottari_years": 16,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    25: {
        "index_1_based": 26,
        "name_en": "Uttara Bhadrapada",
        "span_deg": {
            "start": 333.33333333333337,
            "end": 346.6666666666667,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 333.33333333333337,
                "end": 336.6666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 336.6666666666667,
                "end": 340.00000000000006,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 340.00000000000006,
                "end": 343.33333333333337,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 343.33333333333337,
                "end": 346.6666666666667,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Saturn",
        "vimshottari_years": 19,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
    26: {
        "index_1_based": 27,
        "name_en": "Revati",
        "span_deg": {
            "start": 346.6666666666667,
            "end": 360.0,
            "span": 13.333333333333334,
        },
        "padas": [
            {
                "pada": 1,
                "start": 346.6666666666667,
                "end": 350.0,
                "span": 3.3333333333333335,
            },
            {
                "pada": 2,
                "start": 350.0,
                "end": 353.33333333333337,
                "span": 3.3333333333333335,
            },
            {
                "pada": 3,
                "start": 353.33333333333337,
                "end": 356.6666666666667,
                "span": 3.3333333333333335,
            },
            {
                "pada": 4,
                "start": 356.6666666666667,
                "end": 360.0,
                "span": 3.3333333333333335,
            },
        ],
        "vimshottari_lord": "Mercury",
        "vimshottari_years": 17,
        "notes": [
            "Degree spans are derived from dividing the 360° zodiac by 27 equal nakshatras (and each nakshatra "
            "into 4 equal padas)."
        ],
        "sources": [
            {
                "text": "BPHS",
                "chapter": 3,
                "verses": [7],
                "note": "names are to be known from general scriptures (BPHS points to the standard 27).",
            },
            {
                "text": "BPHS",
                "chapter": 46,
                "verses": [12],
                "note": "nakshatra-lord sequence as used for Vimshottari (as given starting at Krittika with Sun in "
                "this excerpt).",
            },
        ],
    },
}


def _wrap360(x: float) -> float:
    x = x % 360.0
    return x if x >= 0 else x + 360.0


def get_nakshatra(longitude_deg: float) -> dict:
    # Returns nakshatra index (1-based), name, and pada (1-4), derived by equal division of the zodiac.
    lon = _wrap360(longitude_deg)
    idx0 = int(lon // NAKSHATRA_SPAN_DEG)  # 0..26
    within = lon - idx0 * NAKSHATRA_SPAN_DEG
    pada = int(within // PADA_SPAN_DEG) + 1
    nk = NAKSHATRAS_BY_INDEX_1[idx0 + 1]
    return {
        "index_1_based": idx0 + 1,
        "name_en": nk["name_en"],
        "pada": pada,
        "longitude_deg": lon,
        "within_nakshatra_deg": within,
        "vimshottari_lord": nk.get("vimshottari_lord"),
        "vimshottari_years": nk.get("vimshottari_years"),
    }


__all__ = [
    "BPHS_CH3_URL",
    "BPHS_CH46_URL",
    "NAKSHATRA_NAMES",
    "VIMSHOTTARI_LORD_CYCLE",
    "VIMSHOTTARI_YEARS",
    "VIMSHOTTARI_GROUPS",
    "NAKSHATRA_SPAN_DEG",
    "PADA_SPAN_DEG",
    "NAKSHATRAS_BY_INDEX_1",
    "NAKSHATRAS_BY_INDEX_0",
    "get_nakshatra",
]
