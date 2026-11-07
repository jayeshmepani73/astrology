# Window algorithms — second-pass evidence profiles

All prose/formulas **Interp.**; definitions are not activity approval. Index bases, day/night anchors and uncertainty are explicit in JSON. No ephemeris or licensed implementation copied.

## WINDOW-001 rahu_kala

WhatsMyTithi guide; opened7Nov2026 IST — https://whatsmytithi.com/guides/rahu-kaal-yamaganda-gulika

```json
{
  "id": "WINDOW-001",
  "name": "rahu_kala",
  "profile": "modern_daytime_eighths",
  "citation": "WhatsMyTithi guide; opened7Nov2026 IST",
  "url": "https://whatsmytithi.com/guides/rahu-kaal-yamaganda-gulika",
  "source_class": "jyotisha",
  "text_type": "modern_compilation",
  "quote_kind": "Interp.",
  "change_status": "new",
  "revision": "pass2",
  "verification": "modern_secondary",
  "scope": "shared window definition, not universal activity approval",
  "endpoint_convention": "not prescribed; [start,end) is a proposed software convention only",
  "weekday_order": [
    "Sun",
    "Mon",
    "Tue",
    "Wed",
    "Thu",
    "Fri",
    "Sat"
  ],
  "index_base": 1,
  "segments": [
    8,
    2,
    7,
    5,
    6,
    4,
    3
  ],
  "formula": "D=sunset-sunrise; i=segments[weekday]; start=sunrise+(i-1)*D/8; end=sunrise+i*D/8",
  "inputs": [
    "local_sunrise",
    "local_sunset",
    "local_weekday"
  ],
  "limitations": [
    "daytime only in this witness",
    "not primary-text attribution",
    "night Gulika and regional alternatives uncollated"
  ]
}
```

## WINDOW-002 yamaganda

WhatsMyTithi guide; opened7Nov2026 IST — https://whatsmytithi.com/guides/rahu-kaal-yamaganda-gulika

```json
{
  "id": "WINDOW-002",
  "name": "yamaganda",
  "profile": "modern_daytime_eighths",
  "citation": "WhatsMyTithi guide; opened7Nov2026 IST",
  "url": "https://whatsmytithi.com/guides/rahu-kaal-yamaganda-gulika",
  "source_class": "jyotisha",
  "text_type": "modern_compilation",
  "quote_kind": "Interp.",
  "change_status": "new",
  "revision": "pass2",
  "verification": "modern_secondary",
  "scope": "shared window definition, not universal activity approval",
  "endpoint_convention": "not prescribed; [start,end) is a proposed software convention only",
  "weekday_order": [
    "Sun",
    "Mon",
    "Tue",
    "Wed",
    "Thu",
    "Fri",
    "Sat"
  ],
  "index_base": 1,
  "segments": [
    5,
    4,
    3,
    2,
    1,
    7,
    6
  ],
  "formula": "D=sunset-sunrise; i=segments[weekday]; start=sunrise+(i-1)*D/8; end=sunrise+i*D/8",
  "inputs": [
    "local_sunrise",
    "local_sunset",
    "local_weekday"
  ],
  "limitations": [
    "daytime only in this witness",
    "not primary-text attribution",
    "night Gulika and regional alternatives uncollated"
  ]
}
```

## WINDOW-003 gulika

WhatsMyTithi guide; opened7Nov2026 IST — https://whatsmytithi.com/guides/rahu-kaal-yamaganda-gulika

```json
{
  "id": "WINDOW-003",
  "name": "gulika",
  "profile": "modern_daytime_eighths",
  "citation": "WhatsMyTithi guide; opened7Nov2026 IST",
  "url": "https://whatsmytithi.com/guides/rahu-kaal-yamaganda-gulika",
  "source_class": "jyotisha",
  "text_type": "modern_compilation",
  "quote_kind": "Interp.",
  "change_status": "new",
  "revision": "pass2",
  "verification": "modern_secondary",
  "scope": "shared window definition, not universal activity approval",
  "endpoint_convention": "not prescribed; [start,end) is a proposed software convention only",
  "weekday_order": [
    "Sun",
    "Mon",
    "Tue",
    "Wed",
    "Thu",
    "Fri",
    "Sat"
  ],
  "index_base": 1,
  "segments": [
    7,
    6,
    5,
    4,
    3,
    2,
    1
  ],
  "formula": "D=sunset-sunrise; i=segments[weekday]; start=sunrise+(i-1)*D/8; end=sunrise+i*D/8",
  "inputs": [
    "local_sunrise",
    "local_sunset",
    "local_weekday"
  ],
  "limitations": [
    "daytime only in this witness",
    "not primary-text attribution",
    "night Gulika and regional alternatives uncollated"
  ]
}
```

## WINDOW-004 choghadiya

Shri Bhuma Niketan shubh-muhurt tables; cross-checked Drik outputs7–13Nov2026 IST — https://shribhumaniketan.com/shubh-muhurt/

```json
{
  "id": "WINDOW-004",
  "name": "choghadiya",
  "profile": "Bhumaniketan_Drik_concordance",
  "citation": "Shri Bhuma Niketan shubh-muhurt tables; cross-checked Drik outputs7–13Nov2026 IST",
  "url": "https://shribhumaniketan.com/shubh-muhurt/",
  "source_class": "jyotisha",
  "text_type": "modern_compilation",
  "quote_kind": "Interp.",
  "change_status": "new",
  "revision": "pass2",
  "verification": "modern_secondary",
  "scope": "shared window definition, not universal activity approval",
  "endpoint_convention": "not prescribed; [start,end) is a proposed software convention only",
  "day": [
    [
      "Udveg",
      "Char",
      "Labh",
      "Amrit",
      "Kal",
      "Shubh",
      "Rog",
      "Udveg"
    ],
    [
      "Amrit",
      "Kal",
      "Shubh",
      "Rog",
      "Udveg",
      "Char",
      "Labh",
      "Amrit"
    ],
    [
      "Rog",
      "Udveg",
      "Char",
      "Labh",
      "Amrit",
      "Kal",
      "Shubh",
      "Rog"
    ],
    [
      "Labh",
      "Amrit",
      "Kal",
      "Shubh",
      "Rog",
      "Udveg",
      "Char",
      "Labh"
    ],
    [
      "Shubh",
      "Rog",
      "Udveg",
      "Char",
      "Labh",
      "Amrit",
      "Kal",
      "Shubh"
    ],
    [
      "Char",
      "Labh",
      "Amrit",
      "Kal",
      "Shubh",
      "Rog",
      "Udveg",
      "Char"
    ],
    [
      "Kal",
      "Shubh",
      "Rog",
      "Udveg",
      "Char",
      "Labh",
      "Amrit",
      "Kal"
    ]
  ],
  "night": [
    [
      "Shubh",
      "Amrit",
      "Char",
      "Rog",
      "Kal",
      "Labh",
      "Udveg",
      "Shubh"
    ],
    [
      "Char",
      "Rog",
      "Kal",
      "Labh",
      "Udveg",
      "Shubh",
      "Amrit",
      "Char"
    ],
    [
      "Kal",
      "Labh",
      "Udveg",
      "Shubh",
      "Amrit",
      "Char",
      "Rog",
      "Kal"
    ],
    [
      "Udveg",
      "Shubh",
      "Amrit",
      "Char",
      "Rog",
      "Kal",
      "Labh",
      "Udveg"
    ],
    [
      "Amrit",
      "Char",
      "Rog",
      "Kal",
      "Labh",
      "Udveg",
      "Shubh",
      "Amrit"
    ],
    [
      "Rog",
      "Kal",
      "Labh",
      "Udveg",
      "Shubh",
      "Amrit",
      "Char",
      "Rog"
    ],
    [
      "Labh",
      "Udveg",
      "Shubh",
      "Amrit",
      "Char",
      "Rog",
      "Kal",
      "Labh"
    ]
  ],
  "weekday_order": [
    "Sun",
    "Mon",
    "Tue",
    "Wed",
    "Thu",
    "Fri",
    "Sat"
  ],
  "index_base": 1,
  "formula": "day_i=[rise+(i-1)*D/8,rise+i*D/8]; night_i=[set+(i-1)*N/8,set+i*N/8]; N=nextRise-set",
  "limitations": [
    "No blanket activity inheritance",
    "Char/Chal and Kal/Kaal are spelling aliases only in this profile"
  ]
}
```

## WINDOW-005 choghadiya_subwindows

Drik daily choghadiya outputs on7–13Nov2026 IST; arrays are editorial extraction, not quoted classical verse — https://www.drikpanchang.com/muhurat/choghadiya.html

```json
{
  "id": "WINDOW-005",
  "name": "choghadiya_subwindows",
  "profile": "Drik_observed_week_table",
  "citation": "Drik daily choghadiya outputs on7–13Nov2026 IST; arrays are editorial extraction, not quoted classical verse",
  "url": "https://www.drikpanchang.com/muhurat/choghadiya.html",
  "source_class": "jyotisha",
  "text_type": "modern_compilation",
  "quote_kind": "Interp.",
  "change_status": "new",
  "revision": "pass2",
  "verification": "modern_secondary",
  "scope": "shared window definition, not universal activity approval",
  "endpoint_convention": "not prescribed; [start,end) is a proposed software convention only",
  "vaar_vela": [
    [
      4
    ],
    [
      7
    ],
    [
      2
    ],
    [
      5
    ],
    [
      8
    ],
    [
      3
    ],
    [
      6
    ]
  ],
  "kaal_vela": [
    [
      5
    ],
    [
      2
    ],
    [
      6
    ],
    [
      3
    ],
    [
      7
    ],
    [
      4
    ],
    [
      1,
      8
    ]
  ],
  "kaal_ratri": [
    [
      6
    ],
    [
      4
    ],
    [
      2
    ],
    [
      7
    ],
    [
      5
    ],
    [
      3
    ],
    [
      1,
      8
    ]
  ],
  "weekday_order": [
    "Sun",
    "Mon",
    "Tue",
    "Wed",
    "Thu",
    "Fri",
    "Sat"
  ],
  "index_base": 1,
  "limitations": [
    "Saturday has TWO marked positions in KaalVela and KaalRatri",
    "Source precedence conflict C08 remains"
  ]
}
```

## WINDOW-006 hora

Drik Hora explanatory note and daily table — https://www.drikpanchang.com/muhurat/hora.html

```json
{
  "id": "WINDOW-006",
  "name": "hora",
  "profile": "Drik_planetary_unequal_day_night",
  "citation": "Drik Hora explanatory note and daily table",
  "url": "https://www.drikpanchang.com/muhurat/hora.html",
  "source_class": "jyotisha",
  "text_type": "modern_compilation",
  "quote_kind": "Interp.",
  "change_status": "new",
  "revision": "pass2",
  "verification": "modern_secondary",
  "scope": "shared window definition, not universal activity approval",
  "endpoint_convention": "not prescribed; [start,end) is a proposed software convention only",
  "cycle": [
    "Sun",
    "Venus",
    "Mercury",
    "Moon",
    "Saturn",
    "Jupiter",
    "Mars"
  ],
  "first": "weekday lord at sunrise",
  "formula": "day12 intervals D/12; night12 intervals N/12; cycle continues across sunset, ordinal12, not reset to weekday lord",
  "derivation": "Unequal day/night lengths and continuous order inferred from opened table; prose explicitly names planetary activity uses",
  "regional_notes": [
    "Tamil NallaNeram described as ShubhaHora",
    "GowriNallaNeram is separately GowriPanchang, not equated"
  ]
}
```

## WINDOW-007 abhijit

Drik Abhijit notes; MC6.54 independently rejects Wednesday — https://www.drikpanchang.com/muhurat/daily/abhijit-muhurat.html

```json
{
  "id": "WINDOW-007",
  "name": "abhijit",
  "profile": "Drik_daytime15",
  "citation": "Drik Abhijit notes; MC6.54 independently rejects Wednesday",
  "url": "https://www.drikpanchang.com/muhurat/daily/abhijit-muhurat.html",
  "source_class": "jyotisha",
  "text_type": "modern_compilation",
  "quote_kind": "Interp.",
  "change_status": "new",
  "revision": "pass2",
  "verification": "modern_secondary",
  "scope": "shared window definition, not universal activity approval",
  "endpoint_convention": "not prescribed; [start,end) is a proposed software convention only",
  "formula": "eighth of15 daytime segments: start=rise+7*D/15; end=rise+8*D/15",
  "limitations": [
    "Wednesday exception",
    "Drik excludes marriage/upanayana; C07 remains",
    "Source worked-example inconsistency C09 retained",
    "Abhijit STAR is separate"
  ]
}
```

## WINDOW-008 varjyam

MC6.49–51, Govinda Piyushadhara and Pitambara, printed372–374/PDF426–428 — https://archive.org/details/muhurta-chintamani-kedar-datt-joshi

```json
{
  "id": "WINDOW-008",
  "name": "varjyam",
  "profile": "MC_Piyushadhara_6_49_51",
  "citation": "MC6.49–51, Govinda Piyushadhara and Pitambara, printed372–374/PDF426–428",
  "url": "https://archive.org/details/muhurta-chintamani-kedar-datt-joshi",
  "source_class": "jyotisha",
  "text_type": "electional_treatise_with_commentary",
  "quote_kind": "Interp.",
  "change_status": "new",
  "revision": "pass2",
  "verification": "visual_scan",
  "scope": "shared window definition, not universal activity approval",
  "endpoint_convention": "not prescribed; [start,end) is a proposed software convention only",
  "scan_pages": [
    426,
    427,
    428
  ],
  "offset_coefficients": {
    "Ashvini": 50,
    "Bharani": 24,
    "Krittika": 30,
    "Rohini": 40,
    "Mrigashira": 14,
    "Ardra": 21,
    "Punarvasu": 30,
    "Pushya": 20,
    "Ashlesha": 32,
    "Magha": 30,
    "PurvaPhalguni": 20,
    "UttaraPhalguni": 18,
    "Hasta": 21,
    "Chitra": 20,
    "Swati": 14,
    "Vishakha": 14,
    "Anuradha": 10,
    "Jyeshtha": 14,
    "Mula": 56,
    "PurvaAshadha": 24,
    "UttaraAshadha": 20,
    "Shravana": 10,
    "Dhanishtha": 10,
    "Shatabhisha": 18,
    "PurvaBhadrapada": 16,
    "UttaraBhadrapada": 24,
    "Revati": 30
  },
  "normalization": 60,
  "duration_coefficient": 4,
  "formula": "L=actual nakshatra duration; start=starStart+offset*L/60; duration=4*L/60",
  "limitations": [
    "MC star-visha only; do not merge tithi/vara visha",
    "Hindi example begins Revati but later says Ashvini: printed inconsistency retained",
    "Raman offset list remains separate OCR evidence"
  ],
  "apavada": "6.49–51 commentary quotes scoped benefic/Moon/lagna cancellation authorities; not blanket approval"
}
```

## WINDOW-009 dur_muhurta

MC6.52–54 with Piyushadhara/Pitambara printed374–375/PDF428–429 — https://archive.org/details/muhurta-chintamani-kedar-datt-joshi

```json
{
  "id": "WINDOW-009",
  "name": "dur_muhurta",
  "profile": "MC_named_sequence_partial",
  "citation": "MC6.52–54 with Piyushadhara/Pitambara printed374–375/PDF428–429",
  "url": "https://archive.org/details/muhurta-chintamani-kedar-datt-joshi",
  "source_class": "jyotisha",
  "text_type": "electional_treatise_with_commentary",
  "quote_kind": "Interp.",
  "change_status": "new",
  "revision": "pass2",
  "verification": "visual_scan",
  "scope": "shared window definition, not universal activity approval",
  "endpoint_convention": "not prescribed; [start,end) is a proposed software convention only",
  "scan_pages": [
    428,
    429
  ],
  "day_names": [
    "Girisha",
    "Bhujaga",
    "Mitra",
    "Pitrya",
    "Vasu",
    "Ambu",
    "Vishvedeva",
    "Abhijit",
    "Vidhata",
    "Indra",
    "Indragni",
    "Nirriti",
    "Udakanatha",
    "Aryaman",
    "Bhaga"
  ],
  "night_names": [
    "Shiva",
    "Ajapada",
    "Ahirbudhnya",
    "Pushan",
    "Ashvini",
    "Yama",
    "Agni",
    "Brahma",
    "Soma",
    "Aditi",
    "Jiva",
    "Vishnu",
    "Arka",
    "Tvashtara",
    "Marut"
  ],
  "formula": "day duration=D/15; night duration=N/15 (explicit Hindi commentary)",
  "weekday_bad_names": {
    "Sun": [
      "Aryaman"
    ],
    "Mon": [
      "Brahma",
      "Rakshasa"
    ],
    "Tue": [
      "Vahni",
      "Pitrya"
    ],
    "Wed": [
      "Abhijit"
    ],
    "Thu": [
      "Toya",
      "Rakshasa"
    ],
    "Fri": [
      "Brahma",
      "Pitrya"
    ],
    "Sat": [
      "Isha",
      "Sarpa"
    ]
  },
  "inferred_unambiguous_indices": {
    "Sun": {
      "day": [
        14
      ]
    },
    "Mon": {
      "day": [
        9,
        12
      ]
    },
    "Tue": {
      "day": [
        4
      ],
      "night": [
        7
      ]
    },
    "Wed": {
      "day": [
        8
      ]
    },
    "Fri": {
      "day": [
        9,
        4
      ]
    },
    "Sat": {
      "day": [
        1,
        2
      ]
    }
  },
  "limitations": [
    "Thursday Toya ambiguous between Ambu6 and Udakanatha13 in this named sequence; not silently mapped",
    "Quoted Narada at6.54 has Rakshasa/Sarpa for Thursday against root Toya/Rakshasa (P2-C08)",
    "No full production-ready modern durmuhurta profile claimed"
  ]
}
```

## WINDOW-010 disha_shool

MC11.10 typed witness (print uncollated) — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

```json
{
  "id": "WINDOW-010",
  "name": "disha_shool",
  "profile": "MC11_10_weekday_stars",
  "citation": "MC11.10 typed witness (print uncollated)",
  "url": "https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः",
  "source_class": "jyotisha",
  "text_type": "electional_treatise",
  "quote_kind": "Interp.",
  "change_status": "new",
  "revision": "pass2",
  "verification": "typed_primary_work",
  "scope": "shared window definition, not universal activity approval",
  "endpoint_convention": "not prescribed; [start,end) is a proposed software convention only",
  "weekday_directions": {
    "Mon": "E",
    "Sat": "E",
    "Tue": "N",
    "Wed": "N",
    "Sun": "W",
    "Fri": "W",
    "Thu": "S"
  },
  "star_directions": {
    "Jyeshtha": "E",
    "PurvaBhadrapada": "S",
    "Rohini": "W",
    "UttaraPhalguni": "N"
  },
  "limitations": [
    "Directional exceptions11.37–38,54,80–81 separate",
    "No universal civil/royal precedence inferred"
  ]
}
```

## WINDOW-011 yogini

Unidentified travel compilation vv27–34; first-pass attribution W remains — https://www.transliteral.org/pages/z130617044118/view

```json
{
  "id": "WINDOW-011",
  "name": "yogini",
  "profile": "unidentified_typed_compilation",
  "citation": "Unidentified travel compilation vv27–34; first-pass attribution W remains",
  "url": "https://www.transliteral.org/pages/z130617044118/view",
  "source_class": "jyotisha",
  "text_type": "modern_compilation",
  "quote_kind": "Interp.",
  "change_status": "new",
  "revision": "pass2",
  "verification": "modern_secondary",
  "scope": "shared window definition, not universal activity approval",
  "endpoint_convention": "not prescribed; [start,end) is a proposed software convention only",
  "tithi_directions": {
    "1,9": "E",
    "2,10": "N",
    "3,11": "SE",
    "4,12": "SW",
    "5,13": "S",
    "6,14": "W",
    "7,15": "NW",
    "8,30": "NE"
  },
  "limitations": [
    "15 fullMoon/30 newMoon mapping is interpretation of source names",
    "Civil versus conquest use differs",
    "No direct Jyotirnibandha verification"
  ]
}
```

## WINDOW-012 chandra_vasa

Shri Bhuma Niketan Chandra-vasa section — https://shribhumaniketan.com/shubh-muhurt/

```json
{
  "id": "WINDOW-012",
  "name": "chandra_vasa",
  "profile": "Bhuma_Niketan_sign_direction",
  "citation": "Shri Bhuma Niketan Chandra-vasa section",
  "url": "https://shribhumaniketan.com/shubh-muhurt/",
  "source_class": "jyotisha",
  "text_type": "modern_compilation",
  "quote_kind": "Interp.",
  "change_status": "new",
  "revision": "pass2",
  "verification": "modern_secondary",
  "scope": "shared window definition, not universal activity approval",
  "endpoint_convention": "not prescribed; [start,end) is a proposed software convention only",
  "sign_directions": {
    "Aries": "E",
    "Leo": "E",
    "Sagittarius": "E",
    "Taurus": "S",
    "Virgo": "S",
    "Capricorn": "S",
    "Gemini": "W",
    "Libra": "W",
    "Aquarius": "W",
    "Cancer": "N",
    "Scorpio": "N",
    "Pisces": "N"
  },
  "limitations": [
    "Moon transit sign, not natal chandra-bala",
    "Relative front/back/side judgement is not inferred from these absolute directions"
  ]
}
```

## WINDOW-013 bhadra

Drik Bhadra-vasa and BhumaNiketan tables — https://www.drikpanchang.com/panchang/info/bhadravasa/bhadravasa.html

```json
{
  "id": "WINDOW-013",
  "name": "bhadra",
  "profile": "Drik_Bhumaniketan_loka",
  "citation": "Drik Bhadra-vasa and BhumaNiketan tables",
  "url": "https://www.drikpanchang.com/panchang/info/bhadravasa/bhadravasa.html",
  "source_class": "jyotisha",
  "text_type": "modern_compilation",
  "quote_kind": "Interp.",
  "change_status": "new",
  "revision": "pass2",
  "verification": "modern_secondary",
  "scope": "shared window definition, not universal activity approval",
  "endpoint_convention": "not prescribed; [start,end) is a proposed software convention only",
  "loka": {
    "earth": [
      "Cancer",
      "Leo",
      "Aquarius",
      "Pisces"
    ],
    "heaven": [
      "Aries",
      "Taurus",
      "Gemini",
      "Scorpio"
    ],
    "underworld": [
      "Virgo",
      "Libra",
      "Sagittarius",
      "Capricorn"
    ]
  },
  "limitations": [
    "Earth adverse, other loka auspicious per body text; reported blanket footer prohibition not returned by current refetch; second side unverified (P2-C02)",
    "Face/tail calculations still uncollated"
  ]
}
```

## WINDOW-014 dwi_tri_pushkara

MC2.50 typed root; no print upgrade — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

```json
{
  "id": "WINDOW-014",
  "name": "dwi_tri_pushkara",
  "profile": "MC2_50",
  "citation": "MC2.50 typed root; no print upgrade",
  "url": "https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः",
  "source_class": "jyotisha",
  "text_type": "electional_treatise",
  "quote_kind": "Interp.",
  "change_status": "new",
  "revision": "pass2",
  "verification": "typed_primary_work",
  "scope": "shared window definition, not universal activity approval",
  "endpoint_convention": "not prescribed; [start,end) is a proposed software convention only",
  "require_all": {
    "tithi_in": [
      2,
      7,
      12
    ],
    "weekday_in": [
      "Sun",
      "Tue",
      "Sat"
    ]
  },
  "tripushkara_stars": [
    "Vishakha",
    "UttaraPhalguni",
    "PurvaBhadrapada",
    "Punarvasu",
    "Krittika",
    "UttaraAshadha"
  ],
  "dwipushkara_stars": [
    "Dhanishtha",
    "Chitra",
    "Mrigashira"
  ],
  "limitations": [
    "Repetition not universally auspicious",
    "No all-day date boolean",
    "Stars/tithis/vara simultaneous-interval policy needs boundary convention"
  ]
}
```

## WINDOW-015 panchaka

MC2.48,6.72–74; RamanIII19–22 checked separately in WINDOW-017 — https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः

```json
{
  "id": "WINDOW-015",
  "name": "panchaka",
  "profile": "separated_namespaces_no_union",
  "citation": "MC2.48,6.72–74; RamanIII19–22 checked separately in WINDOW-017",
  "url": "https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः",
  "source_class": "jyotisha",
  "text_type": "electional_treatise",
  "quote_kind": "Interp.",
  "change_status": "new",
  "revision": "pass2",
  "verification": "mixed_unfinished",
  "scope": "shared window definition, not universal activity approval",
  "endpoint_convention": "not prescribed; [start,end) is a proposed software convention only",
  "namespaces": [
    "Dhanishtha_five_star_funeral",
    "arithmetic_mod9",
    "five_bana"
  ],
  "limitations": [
    "Krishna tithi-index convention not fully explicit even in checked Raman profile",
    "No production numeric predicate exported",
    "Not a single generic is_panchaka flag"
  ]
}
```

## WINDOW-016 varjyam

Raman MuhurthaII printed15/PDF20; direct visual check — https://archive.org/details/in.ernet.dli.2015.128092

```json
{
  "id": "WINDOW-016",
  "name": "varjyam",
  "profile": "Raman1948_printed_15_unrepaired",
  "citation": "Raman MuhurthaII printed15/PDF20; direct visual check",
  "url": "https://archive.org/details/in.ernet.dli.2015.128092",
  "source_class": "jyotisha",
  "text_type": "modern_compilation",
  "quote_kind": "TRANSCRIBED",
  "change_status": "new",
  "revision": "pass2",
  "verification": "visual_scan",
  "scope": "shared window definition, not universal activity approval",
  "endpoint_convention": "not prescribed; [start,end) is a proposed software convention only",
  "scan_pages": [
    20
  ],
  "short_quotes": [
    "Bharani 4",
    "Uttara 1",
    "Moola 20"
  ],
  "offsets_as_printed": {
    "Ashvini": 50,
    "Bharani": 4,
    "Krittika": 30,
    "Rohini": 40,
    "Mrigashira": 14,
    "Ardra": 21,
    "Punarvasu": 30,
    "Pushya": 20,
    "Ashlesha": 32,
    "Magha": 30,
    "PurvaPhalguni": 20,
    "Uttara": 1,
    "Hasta": 21,
    "Chitra": 20,
    "Swati": 14,
    "Vishakha": 14,
    "Anuradha": 10,
    "Jyeshtha": 14,
    "Mula": 20,
    "PurvaAshadha": 20,
    "UttaraAshadha": 20,
    "Shravana": 10,
    "Dhanishtha": 10,
    "Shatabhisha": 18,
    "PurvaBhadrapada": 16,
    "UttaraBhadrapada": null,
    "Revati": 30
  },
  "duration": "4 ghatis, source does not explicitly repeat proportional scaling here",
  "limitations": [
    "Unusual digits are PRINTED, not corrected from classical expectations",
    "Uttara unnamed subtype retained as printed; context suggests Phalguni but not silently normalized",
    "Last phrase Uttarabhadra and Revati30 has no independent Uttarabhadra number; parser leaves it null",
    "Conflicts with WINDOW-008 preserved in P2-C09"
  ]
}
```

## WINDOW-017 panchaka

Raman MuhurthaIII printed19–22/PDF24–27; direct visual check — https://archive.org/details/in.ernet.dli.2015.128092

```json
{
  "id": "WINDOW-017",
  "name": "panchaka",
  "profile": "Raman_arithmetic_mod9",
  "citation": "Raman MuhurthaIII printed19–22/PDF24–27; direct visual check",
  "url": "https://archive.org/details/in.ernet.dli.2015.128092",
  "source_class": "jyotisha",
  "text_type": "modern_compilation",
  "quote_kind": "Interp.",
  "change_status": "new",
  "revision": "pass2",
  "verification": "visual_scan",
  "scope": "shared window definition, not universal activity approval",
  "endpoint_convention": "not prescribed; [start,end) is a proposed software convention only",
  "scan_pages": [
    24,
    25,
    26,
    27
  ],
  "formula": "(tithi_index + weekday_index + nakshatra_index + lagna_index) mod9",
  "indexing": {
    "weekday": "Sunday1 throughSaturday7",
    "nakshatra": "Ashvini1 throughRevati27",
    "lagna": "Aries1 throughPisces12",
    "tithi": "source says from first of the month; exact Krishna/month-system convention not fully specified"
  },
  "remainder_names": {
    "1": "Mrityu",
    "2": "Agni",
    "4": "Raja",
    "6": "Chora",
    "8": "Roga"
  },
  "other_remainders": [
    0,
    3,
    5,
    7
  ],
  "activity_rejects": {
    "occupation": [
      4
    ],
    "house_building": [
      4,
      2
    ],
    "travel": [
      6
    ],
    "marriage": [
      8,
      1
    ],
    "upanayana": [
      8,
      1
    ]
  },
  "source_example": {
    "tithi": 13,
    "star_Ashlesha": 9,
    "weekday_Sun": 1,
    "lagna_Virgo": 6,
    "sum": 29,
    "remainder": 2
  },
  "limitations": [
    "Not Dhanishtha funeral panchaka or five-bana",
    "Author says cross-activity permissiveness is an inference without explicit authority; do not represent it as classical apavada",
    "Ordinary short travel/interview exemption is scoped to favourable tarabala",
    "Five sources terminology versus four summed inputs is left as written"
  ]
}
```

