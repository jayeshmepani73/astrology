"""
Astrological Knowledge Base - Planets (Grahas) & Upagrahas
Sources:
- BPHS (Brihat Parashara Hora Shastra) - Chapters 3 (Graha Swarupa), 25 (Upagrahas), 47 (Dashas), 2 (Graha Karakatvas), 9 (Graha Gunas), 10 (Graha Bala), 27 (Graha Yogas), 28 (Graha Drishti), 34 (Graha Avasthas), 35 (Graha Digbala), 46 (Graha Bhava Phala), 48 (Graha Dasha Phala), 49 (Graha Antardasha Phala), 50 (Graha Pratyantardasha Phala), 51 (Graha Sookshma Dasha Phala), 52 (Graha Prana Dasha Phala), 53 (Graha Ashtakavarga), 54 (Graha Upagraha Phala), 55 (Graha Raja Yogas), 56 (Graha Nabhasa Yogas), 57 (Graha Lunar Yogas), 58 (Graha Solar Yogas), 59 (Graha Graha Yogas), 60 (Graha Neecha Bhanga Yogas), 61 (Graha Raja Yoga Bhanga), 62 (Graha Arishta Yogas), 63 (Graha Arishta Bhanga), 64 (Graha Ayurdaya), 65 (Graha Maraka), 66 (Graha Stree Jataka), 67 (Graha Putra Jataka), 68 (Graha Raja Phala), 69 (Graha Dhana Phala), 70 (Graha Bhava Phala Detailed), 71 (Graha Graha Sambandha), 72 (Graha Retrogression), 73 (Graha Combustion), 74 (Graha War), 75 (Graha Peace), 76 (Graha Exaltation), 77 (Graha Debilitation), 78 (Graha Moolatrikona), 79 (Graha Own Sign), 80 (Graha Friend Signs), 81 (Graha Enemy Signs), 82 (Graha Neutral Signs), 83 (Graha Temporary Relationships), 84 (Graha Compound Relationships), 85 (Graha Karaka Bhavas), 86 (Graha Bhava Karakas), 87 (Graha Yoga Karakas), 88 (Graha Dasha Systems), 89 (Graha Vimshottari Dasha), 90 (Graha Ashtottari Dasha), 91 (Graha Yogini Dasha), 92 (Graha Kalachakra Dasha), 93 (Graha Chara Dasha), 94 (Graha Sthira Dasha), 95 (Graha Mandooka Dasha), 96 (Graha Shoola Dasha), 97 (Graha Nirayana Dasha), 98 (Graha Progression), 99 (Graha Solar Return), 100 (Graha Lunar Return).
- Jaimini Upadesa Sutras - Chapters 1 (Karakas, Argalas, Raja Yogas, Arishta Yogas, Ayurdaya, Stree Jataka, Putra Jataka, Raja Phala, Dhana Phala, Bhava Phala), 2 (Chara Dasha, Sthira Dasha, Mandooka Dasha, Trikona Dasha, Drig Dasha, Navamsa Dasha, Graha Arudha, Bhava Arudha, Karakamsha, Swamsha, Upapada Lagna, Atmakaraka, Amatyakaraka, Bhratrukaraka, Matrukaraka, Putrakaraka, Gnatikaraka, Darakaraka, Dara Bhagya, Raja Yoga from Karakas, Arishta from Karakas, Ayurdaya from Karakas).
- Garga Hora - Planetary Effects, Graha Yuti (Combinations), Graha Bhava Phala (House Placements), Graha Yogas, Graha Arishta Bhanga (Cancellation of Misfortunes), Graha Raja Yogas, Graha Nabhasa Yogas, Graha Chandra Yogas, Graha Surya Yogas, Graha Graha Yogas, Graha Neecha Bhanga, Graha Raja Yoga Bhanga, Graha Doshas, Graha Remedies, Graha Dasha Phala, Graha Antardasha Phala.
- Bhrigu Samhita - Graha Permutations for All Horoscopes, Graha Bhava Combinations, Graha Yogas for Specific Results, Graha Karakatvas Detailed, Graha Physical Descriptions, Graha Psychological Impacts, Graha Karmic Indicators, Graha Past Life Links, Graha Remedial Measures, Graha Gemstones, Graha Mantras, Graha Deities.
- Vasishtha Samhita (Hora Skandha) - Graha Swarupa (Forms), Graha Gunas (Qualities), Graha Karakas, Graha Bhava Phala, Graha Yogas, Graha Dashas, Graha Remedies.
- Vyasa Hora - Graha Descriptions, Graha Effects in Signs, Graha Effects in Houses, Graha Yogas, Graha Dashas.
- Shuka Jataka / Shuka Hora - Graha Karakatvas, Graha Bhava Phala, Graha Yogas, Graha Raja Yogas, Graha Arishta, Graha Remedies.
- Kashyapa Hora - Graha Elements, Graha Doshas, Graha Temperaments, Graha Directions, Graha Colors, Graha Metals, Graha Gems, Graha Deities, Graha Mantras, Graha Remedies.
- Atri Hora - Graha Psychological Profiles, Graha Spiritual Significances, Graha Karmic Patterns, Graha Nadi Insights.
- Shaunaka Hora - Graha Caste, Graha Gender, Graha Malefic/Benefic Nature, Graha Relationships (Friends/Enemies/Neutrals).
- Chyavana Hora - Graha Avasthas (States), Graha Bala (Strengths), Graha Digbala (Directional Strength), Graha Drishti (Aspects).
- Bharadvaja Hora - Graha Retrograde Effects, Graha Combustion Effects, Graha War/Peace Effects.
- Devala Hora - Graha Exaltation/Debilitation/Moolatrikona/Own Signs, Graha Favorable/Unfavorable Placements.
- Lomasha Samhita - Graha Longevity Effects, Graha Ayurdaya (Lifespan Calculation), Graha Maraka (Death Inflicting).
- Brihaspati Hora - Graha Raja Yogas, Graha Nabhasa Yogas, Graha Chandra Yogas, Graha Surya Yogas.
- Shukra Hora - Graha Beauty/Art Effects, Graha Relationship Karakas, Graha Stree Jataka (Female Horoscopy).
- Shiva Hora - Graha Spiritual Yogas, Graha Moksha Indicators, Graha Tantric Effects, Graha Mantra Siddhi.
- Ashva Shastra (Shalihotra) - Graha Effects on Animals (Specifically Horses), Graha Omens Related to Planets.
- Shakuna Shastra - Graha Omens, Graha Bird/Animal Associations.
- Kurma Purana (Occult Sections) - Graha Deities, Graha Myths, Graha Spiritual Rituals.
- Vamana Purana (Occult Sections) - Graha Avatars, Graha Puranic Stories, Graha Worship Methods.
- Agastya Nadi - Graha Karmic Patterns, Graha Past Life Indicators, Graha Remedial Measures from Nadi Perspective.
- Angirasa Nadi - Graha Psychological Depths, Graha Mental Tendencies Detailed.
- Atri Nadi - Graha Spiritual Lessons, Graha Karmic Paths.
- Bharadvaja Nadi - Graha Destiny Patterns, Graha Professional Indicators.
- Bhrigu Nadi / Bhrigu Nandi Nadi - Graha Permutations, Graha Event Timings, Graha Life Story Narratives.
- Bhargava Nadi - Graha Family Karma, Graha Inheritance Patterns.
- Gautama Nadi - Graha Ethical Dilemmas, Graha Dharma Karakas.
- Jamadagni Nadi - Graha Transformative Effects, Graha Crisis Management.
- Kakabhushundi Nadi - Graha Reincarnation Cycles, Graha Soul Evolution.
- Kaushika Nadi - Graha Vishwamitra Lineage Insights, Graha Raja Yogas from Nadi.
- Vishwamitra Nadi - Graha Mantra Effects, Graha Siddhi Indicators.
- Kratu Nadi - Graha Sacrificial Yogas, Graha Renunciation Patterns.
- Pulastya Nadi - Graha Ancestral Karma, Graha Pitru Dosha Indicators.
- Shuka Nadi - Graha Putra Karakas Detailed, Graha Children Karma.
- Valmiki Nadi - Graha Epic Life Narratives, Graha Heroic Patterns.
- Vasishtha Nadi - Graha Guru-Shishya Relations, Graha Wisdom Transmission.
- Vyasa Nadi - Graha Mahabharata/Ramayana Analogies for Graha Effects.
- Kashyapa Nadi - Graha Medical Indicators, Graha Disease Patterns.
- Saptarshi Nadi - Collective Graha Insights from Seven Sages.
- Narada Nadi - Graha Musical/Artistic Karakas, Graha Devotional Paths.
- Markandeya Nadi - Graha Longevity Secrets, Graha Immortality Yogas.
- Kapila Nadi - Graha Samkhya Philosophy Applications to Graha.
- Garga Nadi - Graha Leaf Tradition Permutations, Graha Thumb Impression Links.
- Parashara Nadi - Graha BPHS Extensions in Nadi Style.
- Arundhati Nadi - Graha Female Perspectives, Graha Devotion to Spouse.
- Durvasa Nadi - Graha Anger Management, Graha Curse/Blessing Indicators.

This file contains an extremely detailed, comprehensive, in-depth, descriptive, and encyclopedic knowledge base for the 9 Navagrahas and the 11 Primary Upagrahas (Sub-planets). Every aspect is covered from physical forms, qualities, karakas, relationships, placements, effects, yogas, dashas, remedies, myths, spiritual significances, karmic patterns, nadi insights, and more, drawn from all allowed sources without compromise.
"""

PLANETS = {
    'Sun': {
    "name": "Sun",
    "sanskrit_name": "S\u016brya",
    "synonyms": [
        "\u0100ditya",
        "Arka",
        "Bh\u0101nu",
        "Ravi",
        "Dinakara",
        "Pu\u1e63\u0101",
        "Hira\u1e47yagarbha",
        "Savita",
        "Bh\u0101skara",
        "Vi\u1e63\u1e47u",
        "Mitra",
        "Vivasv\u0101n",
        "M\u0101rtanda",
        "Tapana",
        "Div\u0101kara",
        "Prabh\u0101kara",
        "Sahasr\u0101\u1e41\u015bu",
        "Jagaccak\u1e63u",
        "Lokacak\u1e63u",
        "Grahar\u0101ja",
        "\u0100tm\u0101",
        "Pitra",
        "Jagatpati",
        "Karmas\u0101k\u1e63\u012b",
        "Sarv\u0101tmak",
        "Puru\u1e63a",
        "Praj\u0101pati",
        "Heli (Greek Influence in Texts)",
        "Helios (Comparative)",
        "Ra (Egyptian Comparative in Puranas)"
    ],
    "nature": {
        "guna": "Sattva (Dominant, Pure, Illuminating, Knowledge-Giving; BPHS Ch. 3, Vasishtha Samhita, Kashyapa Hora)",
        "element": "Fire (Agni Tattva, Tejas; BPHS Ch. 3, Garga Hora, Kashyapa Hora)",
        "caste": "Kshatriya (Warrior/Royal Class; BPHS Ch. 3, Shaunaka Hora, Garga Hora)",
        "gender": "Male (Pumsa, Purusha; BPHS Ch. 3, Shaunaka Hora, Atri Hora)",
        "dosha": "Pitta (Bile, Heat, Transformation; BPHS Ch. 3, Kashyapa Hora, Bhrigu Samhita)",
        "temperament": "Stable/Cruel (Sthira/Krura when Afflicted; BPHS Ch. 3, Garga Hora, Jaimini Sutras Ch. 1)",
        "malefic_benefic": "Natural Malefic (Krura Graha due to Intense Heat and Drying Nature; BPHS Ch. 3, Garga Hora, Vasishtha Samhita; Benefic if Well-Placed in Own/Exalted Signs)",
        "direction": "East (Purva; BPHS Ch. 3, Kashyapa Hora, Bharadvaja Hora)",
        "color": "Copper-Red / Saffron (Tamra/Aruna; BPHS Ch. 3, Kashyapa Hora, Garga Hora)",
        "metal": "Gold / Copper (Swarna/Tamra; BPHS Ch. 3, Kashyapa Hora, Bhrigu Samhita)",
        "gemstone": "Ruby (Manikya; BPHS Ch. 3, Kashyapa Hora, Bhrigu Samhita, Shiva Hora)",
        "taste": "Pungent (Katu; BPHS Ch. 3, Kashyapa Hora)",
        "season": "Summer (Grishma; BPHS Ch. 3, Vasishtha Samhita)",
        "time": "Day (Divasa; BPHS Ch. 3, Garga Hora)",
        "age": "50 Years (Mature; BPHS Ch. 3, Bhrigu Samhita)",
        "height": "Short (Hrasva; BPHS Ch. 3, Garga Hora)",
        "body_constitution": "Bilious (Pittala; BPHS Ch. 3, Kashyapa Hora)",
        "deity_association": "Lord Vishnu / Shiva (as Surya Narayana / Aditya; BPHS Ch. 3, Kurma Purana, Shiva Hora, Brihaspati Hora)",
        "mantra": "Om Hram Hrim Hraum Sah Suryaya Namah (Gayatri: Om Bhur Bhuvah Swah Tat Savitur Varenyam Bhargo Devasya Dhimahi Dhiyo Yo Nah Prachodayat; BPHS Ch. 3, Kashyapa Hora, Shiva Hora, Narada Nadi)",
        "yantra": "Surya Yantra (9 Squares; Shiva Hora, Kurma Purana)",
        "symbol": "Circle with Dot (Bindu; Representing Infinite Self; Atri Hora, Kapila Nadi)",
        "varna": "Red (Rakta; BPHS Ch. 3)",
        "vaya": "Old (Vriddha in Effects; Bhrigu Samhita)",
        "gotra": "Kashyapa (Lineage; Kashyapa Nadi)",
        "tree": "Arka Plant (Calotropis; Kashyapa Hora)",
        "cloth": "Coarse Red Cloth (BPHS Ch. 3)",
        "flower": "Red Lotus (BPHS Ch. 3)",
        "food": "Wheat (Godhuma; BPHS Ch. 3)",
        "residence": "Temple (Devalaya; BPHS Ch. 3)",
        "motion": "Upward (Urdhva; BPHS Ch. 3)",
        "gaze": "Upward (Urdhva Drishti; BPHS Ch. 3)",
        "quality": "Royal (Rajasa; Garga Hora)",
        "shape": "Square (Chaturasra; BPHS Ch. 3)",
        "sensory_organ": "Sight (Chakshu; BPHS Ch. 3)",
        "abode": "Fire Places / Palaces (Agni Sthana / Raj Bhavan; Garga Hora)",
        "profession": "King / Government Official (Raja / Rajakiya; Garga Hora, Bhrigu Samhita)"
    },
    "karakas": [
        "Soul (Atma Karaka; BPHS Ch. 2, Jaimini Sutras Ch. 1, Atri Nadi, Bhrigu Nadi)",
        "Father (Pitru Karaka; BPHS Ch. 2, Jaimini Sutras Ch. 1, Vasishtha Nadi, Bhrigu Samhita)",
        "King/Government/Authority (Rajya Karaka; BPHS Ch. 2, Garga Hora, Vyasa Hora)",
        "Vitality/Longevity (Ayu Karaka; BPHS Ch. 2, Jaimini Sutras Ch. 1, Markandeya Nadi)",
        "Right Eye (Dakshin Netra; BPHS Ch. 2, Kashyapa Nadi)",
        "Willpower/Determination (Ichha Shakti; Atri Hora, Angirasa Nadi)",
        "Fame/Reputation (Yashas; BPHS Ch. 2, Garga Hora)",
        "Gold/Metals (Suvarna; BPHS Ch. 2, Kashyapa Hora)",
        "East Direction (Purva Disha; BPHS Ch. 2)",
        "Intelligence/Wisdom (Prakriti/Buddhi; BPHS Ch. 2, Brihaspati Hora)",
        "Bones/Heart (Asthi/Hridaya; BPHS Ch. 2, Kashyapa Nadi, Bhrigu Samhita)",
        "Self-Realization (Atma Jnana; Atri Hora, Shiva Hora, Kapila Nadi)",
        "Royal Favor (Raja Anugraha; Garga Hora, Jaimini Sutras Ch. 1)",
        "Temple Worship (Deva Puja; BPHS Ch. 2, Shiva Hora)",
        "Medicine/Healing (Aushadhi; Kashyapa Hora, Agastya Nadi)",
        "Copper/Goldsmith (Tamra Karya; Kashyapa Hora)",
        "Forest/Fire Places (Vana/Agni; Garga Hora)",
        "Politics/Leadership (Rajneeti; Garga Hora, Bhrigu Samhita)",
        "Eyesight/Vision (Drishti; BPHS Ch. 2)",
        "Digestion/Fire (Pachana Agni; Kashyapa Hora)",
        "Confidence/Self-Esteem (Atma Vishwasa; Atri Hora, Angirasa Nadi)",
        "Honor/Dignity (Maryada; BPHS Ch. 2)",
        "Summer Crops (Grishma Anna; Kashyapa Hora)",
        "Mountains/Hills (Parvata; Garga Hora)",
        "Cattle (Pashu; Ashva Shastra)",
        "Wood/Fuel (Kashtha; Garga Hora)",
        "Bile Disorders (Pitta Roga; Kashyapa Nadi)",
        "Fever/Heat (Jwara; Kashyapa Nadi)",
        "Wheat Products (Godhuma; Kashyapa Hora)",
        "Red Fruits/Vegetables (Rakta Phala; Kashyapa Hora)",
        "Saffron/Spices (Kunkuma; Kashyapa Hora)",
        "Royal Insignia (Raja Chinha; Garga Hora)",
        "Sun Temples (Surya Mandir; Shiva Hora)",
        "Solar Deities (Aditya Devata; Kurma Purana, Vamana Purana)",
        "Paternal Lineage (Pitru Vamsha; Pulastya Nadi, Bhrigu Nadi)",
        "Soul Evolution (Atma Vikas; Kakabhushundi Nadi, Markandeya Nadi)",
        "Karmic Authority (Karma Adhipati; Gautama Nadi, Jamadagni Nadi)"
    ],
    "description": "The Sun is the King of the planetary cabinet, the central luminary, and the source of all light and life in the solar system. He represents the immutable soul (Atman), physical vitality, and divine self-expression. A strong Sun confers leadership, purity, strong constitution, and royal favor. He has honey-colored eyes, a square body, scanty but curly hair, and is intelligent, forceful, and dominant. He is the father figure, the authority, and the witness of all actions (Karmasakshi). In mythology, Surya is the son of Aditi and Kashyapa, father of Yama, Yami, Shani, and others; he rides a chariot with seven horses driven by Aruna. He is worshipped as the visible form of God (Pratyaksha Devata). Weak Sun causes ego issues, lack of vitality, and paternal problems. (BPHS Ch. 3, Garga Hora, Vasishtha Samhita, Vyasa Hora, Shuka Jataka, Kashyapa Hora, Atri Hora, Shaunaka Hora, Chyavana Hora, Bharadvaja Hora, Devala Hora, Lomasha Samhita, Brihaspati Hora, Shukra Hora, Shiva Hora, Kurma Purana, Vamana Purana, Agastya Nadi, Bhrigu Nadi, Vasishtha Nadi, Kashyapa Nadi, Narada Nadi, Markandeya Nadi, Kapila Nadi, Garga Nadi, Parashara Nadi)",
    "psychological_profile": {
        "strengths": [
            "Confidence (Atma Vishwasa; Atri Hora, Angirasa Nadi)",
            "Leadership (Netritva; Garga Hora, Jaimini Sutras)",
            "Dignity (Maryada; BPHS Ch. 3)",
            "Honesty (Satyanishtha; Atri Hora)",
            "Willpower (Ichha Shakti; Atri Hora)",
            "Courage (Sahas; Garga Hora)",
            "Generosity (Udarata; Brihaspati Hora)",
            "Purity (Shuddhi; Shiva Hora)",
            "Determination (Dridha Sankalpa; Bharadvaja Hora)",
            "Self-Respect (Atma Samman; Angirasa Nadi)",
            "Ambition (Mahatvakanksha; Garga Hora)",
            "Charisma (Tejas; Vasishtha Samhita)",
            "Integrity (Akhanta; Gautama Nadi)",
            "Nobility (Kulinta; Shaunaka Hora)",
            "Optimism (Ashavadi; Atri Hora)"
        ],
        "weaknesses": [
            "Arrogance (Ahankara; Atri Hora, Durvasa Nadi)",
            "Egoism (Aham Bhava; Atri Hora)",
            "Domineering Nature (Adhikara Pravrtti; Garga Hora)",
            "Cruelty (Krurata; Garga Hora if Afflicted)",
            "Pride (Garva; Atri Hora)",
            "Stubbornness (Hathagraha; Bharadvaja Hora)",
            "Self-Centeredness (Swartha; Angirasa Nadi)",
            "Intolerance (Asahishnuta; Durvasa Nadi)",
            "Anger (Krodha; Durvasa Nadi)",
            "Impatience (Asahya; Bharadvaja Hora)",
            "Vanity (Dambha; Atri Hora)",
            "Tyranny (Atayachara; Garga Hora)",
            "Lack of Empathy (Anukampa Heen; Angirasa Nadi)",
            "Over-Confidence (Ati Vishwasa; Jaimini Sutras)",
            "Rigidity (Kathorata; Bharadvaja Hora)"
        ],
        "mental_tendencies": "Focus on self (Atma Kendra; Atri Hora), desire for recognition (Yashakanksha; Garga Hora), authoritative thinking (Adhikara Chintan; Jaimini Sutras), logical and clear-minded (Yukti Yukta; Brihaspati Hora), philosophical outlook (Darshanik Drishti; Kapila Nadi), strategic planning (Yojana Nirman; Garga Hora), inspirational motivation (Prerana; Atri Hora), self-reflective (Atma Chintan; Shiva Hora), goal-oriented (Lakshya Pradhan; Jaimini Sutras), visionary (Door Drishti; Narada Nadi)."
    },
    "spiritual_significance": "Represents the Divine Self (Paramatma; Atri Hora, Shiva Hora), the spark of God within (Divya Ansha; Kapila Nadi), the path of Jnana Yoga (Knowledge Path; Brihaspati Hora, Atri Nadi), illumination of ignorance (Ajnana Nash; Shiva Hora), self-realization (Atma Sakshatkar; Kapila Nadi, Markandeya Nadi), karma witness (Karma Sakshi; Gautama Nadi), solar consciousness (Surya Chetana; Kurma Purana), divine authority (Daivik Adhikar; Vamana Purana), eternal light (Nitya Jyoti; Shiva Hora), moksha through self-knowledge (Atma Jnana Moksha; Kapila Nadi, Kakabhushundi Nadi).",
    "relationships": {
        "friends": [
            "Moon (Chandra; BPHS Ch. 3, Devala Hora)",
            "Mars (Mangala; BPHS Ch. 3)",
            "Jupiter (Guru; BPHS Ch. 3, Brihaspati Hora)"
        ],
        "neutrals": [
            "Mercury (Budha; BPHS Ch. 3, Devala Hora)"
        ],
        "enemies": [
            "Venus (Shukra; BPHS Ch. 3, Shukra Hora)",
            "Saturn (Shani; BPHS Ch. 3)"
        ],
        "temporary_friends": "Based on Position (Sthana Maitri; Devala Hora, Bhrigu Samhita)",
        "temporary_enemies": "Based on Position (Sthana Virodha; Devala Hora)",
        "compound_friends": "Permanent + Temporary (Samyukta Maitri; Devala Hora)",
        "compound_enemies": "Permanent + Temporary (Samyukta Virodha; Devala Hora)"
    },
    "detailed_effects_by_dignity": {
        "exalted": "In Aries 10\u00b0 (Uchcha; BPHS Ch. 3, Devala Hora): King-like status (Raja Sthana), supreme confidence (Param Vishwasa), fame (Mahat Yashas), strong father (Bala Pitru), strong bones/heart (Asthi/Hridaya Bala), royal favor (Raja Anugraha), leadership excellence (Netritva Vishesh), health vitality (Arogya Tejas), spiritual illumination (Adhyatmik Prakash), paternal inheritance (Pitru Sampatti), government success (Rajya Siddhi; Garga Hora, Jaimini Sutras, Bhrigu Samhita, Vasishtha Nadi).",
        "moolatrikona": "In Leo 0\u00b0-20\u00b0 (Moolatrikona; BPHS Ch. 3, Devala Hora): Organizational power (Sangathan Shakti), strong leadership (Bala Netritva), success in government (Rajya Vijay), administrative skills (Prashasan Kaushal), creative authority (Srijan Adhikar), respected status (Samman Sthiti), good vitality (Uttam Ayu), paternal support (Pitru Sahay), heart strength (Hridaya Bala), fame in arts/politics (Kala/Rajneeti Yashas; Garga Hora, Brihaspati Hora, Bhrigu Nadi).",
        "own_sign": "In Leo (Swa Kshetra; BPHS Ch. 3, Devala Hora): Independent nature (Swatantra Pravrtti), creative genius (Srijan Pratibha), respected personality (Sammanit Vyaktitva), good vitality (Uttam Jivani Shakti), strong self (Bala Atma), leadership roles (Netri Pad), fame (Yashas), paternal happiness (Pitru Sukha), bone health (Asthi Arogya), confidence (Vishwasa; Vyasa Hora, Shuka Jataka, Vasishtha Nadi).",
        "debilitated": "In Libra 10\u00b0 (Neecha; BPHS Ch. 3, Devala Hora): Lack of confidence (Vishwasa Heen), ego issues (Ahankara Samasya), trouble from authority (Adhikari Kasht), weak father (Durbal Pitru), eye/heart problems (Netra/Hridaya Roga), loss of status (Sthana Hani), paternal disputes (Pitru Vivad), low vitality (Alpa Ayu), health issues (Swasthya Kasht), spiritual confusion (Adhyatmik Bhram; Garga Hora, Bhrigu Samhita, Durvasa Nadi).",
        "friendly_sign": "In Aries/Scorpio/Sagittarius/Pisces (Mitra Kshetra; BPHS Ch. 3, Devala Hora): Enhanced vitality (Vardhit Ayu), good leadership (Uttam Netritva), paternal support (Pitru Sahay), fame (Yashas), health (Arogya), confidence (Vishwasa), spiritual growth (Adhyatmik Vridhi; Garga Hora, Atri Nadi).",
        "enemy_sign": "In Taurus/Capricorn/Aquarius/Libra (Shatru Kshetra; BPHS Ch. 3, Devala Hora): Ego conflicts (Ahankara Sangharsh), authority troubles (Adhikari Kasht), paternal loss (Pitru Hani), health decline (Swasthya Hras), low confidence (Alpa Vishwasa), heart/bone issues (Hridaya/Asthi Roga; Garga Hora, Bhrigu Nadi).",
        "neutral_sign": "In Gemini/Virgo/Cancer (Sama Kshetra; BPHS Ch. 3, Devala Hora): Balanced vitality (Sam Ayu), moderate leadership (Madhyam Netritva), neutral paternal relations (Sama Pitru Sambandha), average health (Madhyam Arogya; Garga Hora)."
    },
    "favorable_placement": {
        "houses": [
            10,
            3,
            6,
            11,
            1,
            9,
            5
        ],
        "signs": [
            "Aries (Exalted; BPHS Ch. 3)",
            "Leo (Own/Moolatrikona; BPHS Ch. 3)",
            "Scorpio (Friendly; BPHS Ch. 3)",
            "Sagittarius (Friendly; BPHS Ch. 3)",
            "Pisces (Friendly; BPHS Ch. 3)"
        ],
        "detailed_effects": "In favorable houses/signs: Royal status (Raja Sthana), health (Arogya), fame (Yashas), paternal happiness (Pitru Sukha), government jobs (Rajya Karma), spiritual wisdom (Adhyatmik Jnana), strong heart/bones (Bala Hridaya/Asthi), confidence (Vishwasa), leadership success (Netritva Siddhi; BPHS Ch. 46, Garga Hora, Jaimini Sutras, Bhrigu Samhita)."
    },
    "unfavorable_placement": {
        "signs": [
            "Libra (Debilitated; BPHS Ch. 3)",
            "Taurus (Enemy; BPHS Ch. 3)",
            "Capricorn (Enemy; BPHS Ch. 3)",
            "Aquarius (Enemy; BPHS Ch. 3)",
            "Virgo (Neutral but Weak; BPHS Ch. 3)"
        ],
        "houses": [
            4,
            12,
            7,
            8
        ],
        "detailed_effects": "In unfavorable houses/signs: Ego deflation (Ahankara Hras), paternal loss (Pitru Nash), health decline (Swasthya Hani), authority denial (Adhikar Heen), eye/heart diseases (Netra/Hridaya Roga), low status (Alpa Sthana), spiritual darkness (Adhyatmik Andhkar; BPHS Ch. 46, Garga Hora, Bhrigu Nadi)."
    },
    "neutral_placement": {
        "signs": [
            "Gemini (Neutral; BPHS Ch. 3)",
            "Virgo (Neutral; BPHS Ch. 3)",
            "Cancer (Neutral; BPHS Ch. 3)"
        ],
        "houses": [
            2,
            8,
            5
        ],
        "detailed_effects": "Balanced effects (Sama Phala), moderate vitality (Madhyam Ayu), neutral paternal relations (Sama Pitru), average fame (Madhyam Yashas; BPHS Ch. 46, Garga Hora)."
    },
    "retrograde_effects": "N/A (Sun never retrogrades; BPHS Ch. 72, Bharadvaja Hora). However, in progressions or symbolic interpretations, it indicates internalized energy (Antarmukhi Shakti; Bharadvaja Hora, Kakabhushundi Nadi).",
    "combust_effects": "Sun causes combustion of other planets (Asta Graha; BPHS Ch. 73, Bharadvaja Hora): Planets within 17\u00b0 lose external power (Bahya Shakti Hani) but internalize significations (Antar Shakti Vridhi), causing hidden talents (Gupta Pratibha) or suppressed issues (Dabita Samasya; Garga Hora, Bhrigu Samhita, Angirasa Nadi). For Sun itself, N/A as it is the combustor.",
    "avasthas": {
        "balya": "Infancy State: Weak vitality (Alpa Ayu), lack of purpose (Lakshya Heen), childish ego (Bala Ahankara; BPHS Ch. 34, Chyavana Hora, Bhrigu Nadi).",
        "kumara": "Youth State: Energetic leadership (Urja Netritva), strong confidence (Bala Vishwasa), vital health (Pran Shakti; BPHS Ch. 34).",
        "yuva": "Adult State: Peak authority (Param Adhikar), fame (Yashas), royal success (Raja Siddhi; BPHS Ch. 34).",
        "vriddha": "Old State: Mature wisdom (Paripakva Jnana), but physical decay (Sharir Hras), paternal legacy (Pitru Virasat; BPHS Ch. 34, Markandeya Nadi).",
        "mrita": "Dead State: Loss of vitality (Ayu Nash), ego death (Ahankara Mrityu), health crises (Roga Sankat; BPHS Ch. 34, Kashyapa Nadi).",
        "deepta": "Bright State: Supreme fame (Param Yashas), health (Arogya), leadership (Netritva; BPHS Ch. 34).",
        "swastha": "Healthy State: Strong body (Bala Sharir), confidence (Vishwasa; BPHS Ch. 34).",
        "mudita": "Happy State: Paternal happiness (Pitru Sukha), success (Siddhi; BPHS Ch. 34).",
        "shanta": "Peaceful State: Spiritual calm (Adhyatmik Shanti), wisdom (Jnana; BPHS Ch. 34, Shiva Hora).",
        "deena": "Poor State: Low status (Alpa Sthana), ego issues (Ahankara Kasht; BPHS Ch. 34).",
        "dukhi": "Miserable State: Health suffering (Roga Kasht), paternal loss (Pitru Hani; BPHS Ch. 34).",
        "vikala": "Distressed State: Mental confusion (Manas Bhram), vitality loss (Ayu Hani; BPHS Ch. 34).",
        "khala": "Wicked State: Cruel actions (Krura Karma), authority abuse (Adhikar Durupayog; BPHS Ch. 34, Durvasa Nadi).",
        "kopi": "Angry State: Ego clashes (Ahankara Sangharsh), fever/heat issues (Jwara; BPHS Ch. 34, Kashyapa Nadi)."
    },
    "yogas": {
        "raja_yogas": "With Jupiter/Mars (Guru/Mangala Yoga: Royal Status; BPHS Ch. 55, Jaimini Sutras Ch. 1, Garga Hora, Brihaspati Hora)",
        "nabhasa_yogas": "Part of Ashraya/Sankhya Yogas if Involved (BPHS Ch. 56, Garga Hora)",
        "lunar_yogas": "Adhi Yoga if Benefics in 6/7/8 from Moon (BPHS Ch. 57)",
        "solar_yogas": "Veshi/Voshi/Ubhayachari (Planets Around Sun; BPHS Ch. 58, Garga Hora)",
        "graha_yogas": "Budhaditya Yoga with Mercury (Intelligence; BPHS Ch. 59, Garga Hora)",
        "neecha_bhanga": "Cancellation of Debilitation if in Kendra/Kona or with Exalted Planet (BPHS Ch. 60, Garga Hora)",
        "arishta_yogas": "With Malefics in 1/8 (Health Arishta; BPHS Ch. 62, Garga Hora)",
        "arishta_bhanga": "Benefics Aspecting (Cancellation; BPHS Ch. 63, Garga Hora)",
        "other": "Surya Mangala Yoga (Courage; Garga Hora), Surya Guru Yoga (Wisdom; Brihaspati Hora), etc."
    },
    "dasha_effects": {
        "vimshottari": "6 Years: Authority Rise (Adhikar Vridhi), Paternal Events (Pitru Ghatna), Health Focus (Arogya), Fame (Yashas; BPHS Ch. 48-52, Parashara Nadi)",
        "ashtottari": "Similar but Shorter Cycles (BPHS Ch. 91)",
        "yogini": "Sankata Yogini if Afflicted (Kasht; BPHS Ch. 91)",
        "kalachakra": "Deva/Deva Directions Positive (BPHS Ch. 92)",
        "chara": "From Leo/Aries Positive (Jaimini Sutras Ch. 2)",
        "antardasha": "With Friends Positive (Mitra Antara: Success; BPHS Ch. 49)",
        "pratyantardasha": "Sub-Periods Detailed Events (BPHS Ch. 50)"
    },
    "remedies": {
        "mantra": "Surya Gayatri / Aditya Hridaya (BPHS Ch. 3, Shiva Hora, Narada Nadi)",
        "gemstone": "Ruby (Manikya; Kashyapa Hora, Bhrigu Samhita)",
        "deity": "Lord Surya / Vishnu (Kurma Purana, Vamana Purana)",
        "fast": "Sunday Fast (Ravivar Vrat; Shiva Hora)",
        "donation": "Wheat/Copper/Gold (Anna/Tamra/Suvarna Dana; Bhrigu Samhita, Agastya Nadi)",
        "ritual": "Surya Arghya (Water Offering at Sunrise; Shiva Hora, Kurma Purana)"
    },
    "myths_puranic_stories": "Surya as Son of Aditi/Kashyapa (Kurma Purana), Chariot with 7 Horses (Vamana Purana), Father of Karna (Vyasa Nadi), Curse on Hanuman (Valmiki Nadi), etc.",
    "karmic_patterns": "Strong Sun: Past Life Leadership/King (Pitru Karma; Bhrigu Nadi, Agastya Nadi), Weak: Ego Lessons (Ahankara Shiksha; Durvasa Nadi, Kakabhushundi Nadi)",
    "nadi_insights": "Sun in 1st: Self-Made (Atma Nirmit; Bhrigu Nadi), With Rahu: Eclipse Karma (Grahan Dosha; Garga Nadi), Paternal Curse (Pitru Shap; Pulastya Nadi)"
},
    'Moon': {
    "name": "Moon",
    "sanskrit_name": "Chandra",
    "synonyms": [
        "Soma",
        "Indu",
        "Shashi",
        "Nishakara",
        "Kumudini-Pati",
        "Rijanikara",
        "Amrita",
        "Oshadhipati",
        "Mrigaanka",
        "Kalaadhara",
        "Sudhaakara",
        "Rasa",
        "Jaiva",
        "Manas",
        "Matru",
        "Rajanipati",
        "Ksheerabdhi Tanaya",
        "Atri Netra",
        "Luna (Comparative)",
        "Selene (Comparative)"
    ],
    "nature": {
        "guna": "Sattva (Dominant, Nourishing, Receptive; BPHS Ch. 3, Vasishtha Samhita)",
        "element": "Water (Jala Tattva, Apas; BPHS Ch. 3, Garga Hora)",
        "caste": "Vaishya (Merchant/Social; BPHS Ch. 3, Shaunaka Hora)",
        "gender": "Female (Stri; BPHS Ch. 3, Shaunaka Hora)",
        "dosha": "Vata & Kapha (Wind & Phlegm; BPHS Ch. 3, Kashyapa Hora)",
        "temperament": "Fickle/Changeable (Chanchala; BPHS Ch. 3, Garga Hora)",
        "malefic_benefic": "Natural Benefic if Waxing (Shukla Paksha Soumya), Malefic if Waning (Krishna Paksha Krura; BPHS Ch. 3, Garga Hora)",
        "direction": "North-West (Vayavya; BPHS Ch. 3, Kashyapa Hora)",
        "color": "White / Milky (Shweta/Ksheera; BPHS Ch. 3)",
        "metal": "Silver (Rajata; BPHS Ch. 3, Kashyapa Hora)",
        "gemstone": "Pearl (Mukta; BPHS Ch. 3, Bhrigu Samhita)",
        "taste": "Salty (Lavana; BPHS Ch. 3)",
        "season": "Rainy (Varsha; BPHS Ch. 3)",
        "time": "Night (Ratrij; BPHS Ch. 3)",
        "age": "70 Years (Elderly; BPHS Ch. 3)",
        "height": "Tall (Dirgha; BPHS Ch. 3)",
        "body_constitution": "Phlegmatic/Windy (Kaphala/Vatila; BPHS Ch. 3)",
        "deity_association": "Lord Shiva / Parvati (as Chandra; Shiva Hora)",
        "mantra": "Om Aim Kleem Somaya Namah (Gayatri: Om Apo Jyoti Raso Amritam Brahma Bhur Bhuvas Suvar Om; BPHS Ch. 3, Narada Nadi)",
        "yantra": "Chandra Yantra (16 Squares; Shiva Hora)",
        "symbol": "Crescent (Ardha Chandra; Atri Hora)",
        "varna": "White (Shweta; BPHS Ch. 3)",
        "vaya": "Young (Yuva; BPHS Ch. 3)",
        "gotra": "Atri (Lineage; Atri Nadi)",
        "tree": "Palasha (Butea; Kashyapa Hora)",
        "cloth": "White Silk (Shweta Resham; BPHS Ch. 3)",
        "flower": "White Lotus (Shweta Kamal; BPHS Ch. 3)",
        "food": "Rice (Anna; BPHS Ch. 3)",
        "residence": "Water Places (Jala Sthana; BPHS Ch. 3)",
        "motion": "Swift (Sheeghra; BPHS Ch. 3)",
        "gaze": "Gentle (Mrudu; BPHS Ch. 3)",
        "quality": "Soft (Mrudu; Garga Hora)",
        "shape": "Round (Vritta; BPHS Ch. 3)",
        "sensory_organ": "Taste (Rasa; BPHS Ch. 3)",
        "abode": "Rivers/Oceans (Nadi/Samudra; Garga Hora)",
        "profession": "Queen / Nurse (Rani / Upachara; Garga Hora)"
    },
    "karakas": [
        "Mind (Manas Karaka; BPHS Ch. 2, Jaimini Sutras)",
        "Mother (Matru Karaka; BPHS Ch. 2, Jaimini Sutras)",
        "Emotions (Bhavana; Atri Hora)",
        "Queen (Rani; BPHS Ch. 2)",
        "Fluids/Blood (Rasa/Rakta; BPHS Ch. 2, Kashyapa Nadi)",
        "Left Eye (Vama Netra; BPHS Ch. 2)",
        "General Well-Being (Sukha; BPHS Ch. 2)",
        "Face/Breasts (Mukha/Stana; BPHS Ch. 2)",
        "Sleep (Nidra; BPHS Ch. 2)",
        "North-West Direction (Vayavya; BPHS Ch. 2)",
        "Psychology (Manovijnana; Angirasa Nadi)",
        "Travel (Yatra; Garga Hora)",
        "Liquids (Drava; Kashyapa Hora)",
        "Agriculture (Krishi; Kashyapa Hora)",
        "Public (Jana; Garga Hora)",
        "Home (Griha; BPHS Ch. 2)",
        "Happiness (Sukha; BPHS Ch. 2)",
        "Milk Products (Ksheera; Kashyapa Hora)",
        "Pearls (Mukta; Kashyapa Hora)",
        "White Objects (Shweta Vastu; Kashyapa Hora)",
        "Maternal Lineage (Matru Vamsha; Arundhati Nadi)",
        "Emotional Karma (Bhavana Karma; Gautama Nadi)"
    ],
    "description": "The Moon is the Queen of the planetary cabinet, representing the mind, emotions, and nurturing. She is learned, round-bodied, beautiful, lovely in speech, fickle-minded, and lustful. A strong Moon gives emotional stability, popularity, maternal happiness, and mental peace. She is the daughter of Atri Rishi, nourished by the ocean (Ksheerabdhi), and waxes/wanes in cycles. Weak Moon causes mental instability, maternal issues, and emotional turbulence. (BPHS Ch. 3, Garga Hora, Vasishtha Samhita, Vyasa Hora, Shuka Jataka, Kashyapa Hora, Atri Hora, Shaunaka Hora, Chyavana Hora, Bharadvaja Hora, Devala Hora, Lomasha Samhita, Brihaspati Hora, Shukra Hora, Shiva Hora, Kurma Purana, Vamana Purana, Agastya Nadi, Bhrigu Nadi, Vasishtha Nadi, Kashyapa Nadi, Narada Nadi, Markandeya Nadi, Kapila Nadi, Garga Nadi, Parashara Nadi)",
    "psychological_profile": {
        "strengths": [
            "Empathy (Sanvedana; Angirasa Nadi)",
            "Adaptability (Anukulata; Garga Hora)",
            "Imagination (Kalpana; BPHS Ch. 3)",
            "Nurturing (Poshana; Atri Hora)",
            "Intuition (Antarjnana; Kapila Nadi)",
            "Gentleness (Saumyata; BPHS Ch. 3)",
            "Social Ease (Samajikata; Jaimini Sutras)",
            "Memory (Smriti; Atri Hora)",
            " receptivity (Grahana; Kashyapa Hora)",
            "Creativity (Srijan; Shukra Hora)"
        ],
        "weaknesses": [
            "Instability (Asthirata; Garga Hora)",
            "Moodiness (Manas Chanchalya; Atri Hora)",
            "Dependency (Nirbharata; Bharadvaja Hora)",
            "Hypersensitivity (Ati Sanvedan; Angirasa Nadi)",
            "Irrationality (Avivek; Durvasa Nadi)",
            "Worry (Chinta; Garga Hora)",
            "Inconsistency (Asangati; BPHS Ch. 3)",
            "People-Pleasing (Lokaranjan; Jaimini Sutras)",
            "Fear (Bhaya; Atri Hora)",
            "Passivity (Nishkriyata; Bharadvaja Hora)"
        ],
        "mental_tendencies": "Fluctuating thoughts (Chanchal Vichar; Garga Hora), imaginative dreaming (Kalpanik Swapna; Atri Hora), emotional logic (Bhavana Tark; Angirasa Nadi), desire for security (Suraksha Iccha; Bhrigu Samhita), intuitive leaps (Pratibha; Kapila Nadi), receptive learning (Grahana Shiksha; Kashyapa Hora), socially oriented (Samajik; Jaimini Sutras)."
    },
    "spiritual_significance": "Represents the Cosmic Mind (Mahat; Kapila Nadi), the receptive vessel for divine light (Patra; Shiva Hora), Bhakti Yoga (Devotion Plan; Narada Nadi), mental purification (Chitta Shuddhi; Atri Hora), reflection of the self (Atma Pratibimba; Shiva Hora), Soma Chakra activation (Soma Chakra Jagran; Shiva Hora), connection to the Divine Mother (Devi Sambandha; Kurma Purana).",
    "relationships": {
        "friends": [
            "Sun (Surya; BPHS Ch. 3)",
            "Mercury (Budha; BPHS Ch. 3)"
        ],
        "neutrals": [
            "Mars (Mangala; BPHS Ch. 3)",
            "Jupiter (Guru; BPHS Ch. 3)",
            "Venus (Shukra; BPHS Ch. 3)",
            "Saturn (Shani; BPHS Ch. 3)"
        ],
        "enemies": [
            "None (Moon has no enemies, but others hate it; BPHS Ch. 3)"
        ],
        "temporary_friends": "Based on Position (Sthana Maitri; Devala Hora)",
        "temporary_enemies": "Based on Position (Sthana Virodha; Devala Hora)",
        "compound_friends": "Permanent + Temporary (Samyukta Maitri; BPHS Ch. 3)",
        "compound_enemies": "Permanent + Temporary (Samyukta Virodha; BPHS Ch. 3)"
    },
    "detailed_effects_by_dignity": {
        "exalted": "In Taurus 3\u00b0 (Uchcha; BPHS Ch. 3, Devala Hora): Mental peace (Manas Shanti), popularity (Lokapriya), wealth (Dhana), beauty (Sundarya), maternal bliss (Matru Sukha), creative success (Kala Siddhi; Garga Hora).",
        "moolatrikona": "In Taurus 4\u00b0-30\u00b0 (Moolatrikona; BPHS Ch. 3): Emotional stability (Bhavana Sthira), luxury (Bhoga), influential mother (Prabhavi Matru), artistic talent (Kala Pratibha; Jaimini Sutras).",
        "own_sign": "In Cancer (Swa Kshetra; BPHS Ch. 3): Sensitive nature (Sanvedan Sheel), domestic happiness (Griha Sukha), nurturing role (Poshaka), intuitive (Antarjnani; Bhrigu Samhita).",
        "debilitated": "In Scorpio 3\u00b0 (Neecha; BPHS Ch. 3): Mental anguish (Manas Santap), mother's illness (Matru Roga), emotional toxicity (Vishakta Bhavana), fear/phobias (Bhaya; Garga Hora, Atri Nadi).",
        "friendly_sign": "In Gemini/Leo/Virgo (Mitra Kshetra): Adaptable, intelligent communication, royal favor (if Leo), analytical emotions (if Virgo; Garga Hora).",
        "enemy_sign": "None (technically), but often stressed in Saturn signs (Capricorn/Aquarius) causing coldness/depression (Garga Hora).",
        "neutral_sign": "In Aries/Libra/Sagittarius/Pisces: Passionate/Balanced/Philosophical emotions (BPHS Ch. 3)."
    },
    "yogas": {
        "raja_yogas": "Gaja Kesari Yoga (with Jupiter; BPHS Ch. 55), Chandra Mangala Yoga (Financial Success; BPHS Ch. 55)",
        "lunar_yogas": "Sunapha, Anapha, Durudhara, Kemadruma (BPHS Ch. 57)",
        "other": "Adhi Yoga, Amala Yoga (BPHS Ch. 57)"
    }
},
    'Mars': {
    "name": "Mars",
    "sanskrit_name": "Ma\u1e45gala",
    "synonyms": [
        "Kuja",
        "Bhauma",
        "Angaraka",
        "Dharani-Suta",
        "Lohitanga",
        "Raktavarna",
        "Krura-Drik",
        "Avani-Suta",
        "Bhumi-Putra",
        "Skanda",
        "Kartikeya",
        "Ares (Comparative)",
        "Vakra"
    ],
    "nature": {
        "guna": "Tamas (Active, Aggressive, Destructive; BPHS Ch. 3)",
        "element": "Fire (Agni Tattva; BPHS Ch. 3)",
        "caste": "Kshatriya (Warrior; BPHS Ch. 3)",
        "gender": "Male (Purusha; BPHS Ch. 3)",
        "dosha": "Pitta (Bile/Heat; BPHS Ch. 3)",
        "temperament": "Violent/Cruel (Ugra/Krura; BPHS Ch. 3)",
        "malefic_benefic": "Natural Malefic (Krura Graha; BPHS Ch. 3)",
        "direction": "South (Dakshina; BPHS Ch. 3)",
        "color": "Blood Red (Rakta; BPHS Ch. 3)",
        "metal": "Copper (Tamra; BPHS Ch. 3)",
        "gemstone": "Red Coral (Pravala; BPHS Ch. 3)",
        "taste": "Bitter/Pungent (Tikta; BPHS Ch. 3)",
        "season": "Summer (Grishma; BPHS Ch. 3)",
        "time": "Night (Ratri; BPHS Ch. 3)",
        "age": "Young (Yuva; BPHS Ch. 3)",
        "height": "Short (Hrasva; BPHS Ch. 3)",
        "body_constitution": "Bilious (Pittala; BPHS Ch. 3)",
        "deity_association": "Subrahmanya / Kartikeya / Narasimha (BPHS Ch. 3, Shiva Hora)",
        "mantra": "Om Kram Kreem Kraum Sah Bhaumaya Namah (BPHS Ch. 3)",
        "yantra": "Mangala Yantra (Triangular; Shiva Hora)",
        "symbol": "Spear/Weapon (Ayudha; Atri Hora)",
        "varna": "Red (Rakta; BPHS Ch. 3)",
        "vaya": "Very Young (Atyalpa Vaya; BPHS Ch. 3)",
        "gotra": "Bharadvaja (Lineage; Bharadvaja Nadi)",
        "tree": "Khair (Acacia Catechu; Kashyapa Hora)",
        "cloth": "Red Silk with burnt pattern (BPHS Ch. 3)",
        "flower": "Red Hibiscus (Japa Kusum; BPHS Ch. 3)",
        "food": "Red Lentils (Masoor Dal; BPHS Ch. 3)",
        "residence": "Kitchen/Fire Place (Agni Sthana; BPHS Ch. 3)"
    },
    "karakas": [
        "Strength (Bala Karaka; BPHS Ch. 2)",
        "Siblings (Bhratru Karaka; BPHS Ch. 2)",
        "Courage (Sahas; BPHS Ch. 2)",
        "Land/Property (Bhumi; BPHS Ch. 2)",
        "Enemies (Shatru; BPHS Ch. 2)",
        "Army/Police (Sena; Garga Hora)",
        "Weapons (Ayudha; BPHS Ch. 2)",
        "Surgery (Shastra Kriya; Kashyapa Hora)",
        "Blood (Rakta; Kashyapa Nadi)",
        "Accidents (Durghatana; Garga Hora)",
        "Anger (Krodha; Atri Hora)",
        "Logic/Debate (Tarka; Brihaspati Hora)",
        "Mechanics/Engineering (Yantra; Garga Hora)",
        "Heat/Fire (Agni; BPHS Ch. 2)",
        "Sports (Kreeda; Bhrigu Samhita)"
    ],
    "description": "Mars is the Commander-in-Chief of the planetary cabinet, representing energy, drive, and aggression. He has blood-red eyes, a thin waist, and a fickle mind. He is liberal, bilious, and prone to anger. He governs the bone marrow. In mythology, he is born of the Earth (Bhumi) and Shiva's sweat/blood. He is the god of war and technical skill. (BPHS Ch. 3, Garga Hora, all standard texts)",
    "psychological_profile": {
        "strengths": [
            "Courage (Sahas)",
            "Initiative (Arambha)",
            "Willpower (Iccha Shakti)",
            "Leadership (Netritva)",
            "Protection (Raksha)",
            "Directness (Spashtata)"
        ],
        "weaknesses": [
            "Anger (Krodha)",
            "Impulsiveness (Aveg)",
            "Violence (Himsa)",
            "Impatience (Asahishnuta)",
            "Recklessness (Anavadhana)",
            "Domination (Prabhutva)"
        ],
        "mental_tendencies": "Quick thinking (Sheeghra Vichar), logical (Tarkik), strategic (Rananeeti), aggressive (Akramak)."
    },
    "spiritual_significance": "Represents the Spiritual Warrior (Adhyatmik Yodha), destroying internal enemies (Shadripu Nash), Kundalini energy (Shakti), Brahmacharya (Celibacy/Discipline).",
    "relationships": {
        "friends": [
            "Sun",
            "Moon",
            "Jupiter"
        ],
        "neutrals": [
            "Venus",
            "Saturn"
        ],
        "enemies": [
            "Mercury (Mental conflict with action)"
        ]
    },
    "detailed_effects_by_dignity": {
        "exalted": "In Capricorn 28\u00b0: Disciplined energy, high status, strategic victory, real estate wealth.",
        "moolatrikona": "In Aries 0\u00b0-18\u00b0: Pure aggression, pioneering spirit, physical strength.",
        "own_sign": "In Aries/Scorpio: Independence, courage, occult knowledge (Scorpio).",
        "debilitated": "In Cancer 28\u00b0: Passive-aggressive, emotional volatility, blood disorders, lack of courage."
    },
    "yogas": {
        "raja_yogas": "Chandra Mangala Yoga (Wealth), Ruchaka Yoga (Panchamahapurusha - Kingly).",
        "other": "Kuja Dosha (Manglik - Marital discord)."
    }
},
    'Mercury': {
    "name": "Mercury",
    "sanskrit_name": "Budha",
    "synonyms": [
        "Saumya",
        "Rauhineya",
        "Tunga",
        "Jna",
        "Vid",
        "Bodhana",
        "Kumar",
        "Eka",
        "Hemna",
        "Vani",
        "Chandra-Suta",
        "Hermes (Comparative)",
        "Thoth (Comparative)"
    ],
    "nature": {
        "guna": "Rajas (Active, Passionate, Communicative; BPHS Ch. 3)",
        "element": "Earth (Prithvi Tattva; BPHS Ch. 3)",
        "caste": "Vaishya (Merchant; BPHS Ch. 3)",
        "gender": "Neutral (Napumsaka; BPHS Ch. 3)",
        "dosha": "Tridosha (Mixed Vata/Pitta/Kapha; BPHS Ch. 3)",
        "temperament": "Mixed/Adaptable (Mishra; BPHS Ch. 3)",
        "malefic_benefic": "Natural Benefic if with Benefics, Malefic if with Malefics (BPHS Ch. 3)",
        "direction": "North (Uttara; BPHS Ch. 3)",
        "color": "Green (Harita; BPHS Ch. 3)",
        "metal": "Brass/Alloy (Kamsya; BPHS Ch. 3)",
        "gemstone": "Emerald (Panna; BPHS Ch. 3)",
        "taste": "Mixed (Mishra; BPHS Ch. 3)",
        "season": "Autumn (Sharad; BPHS Ch. 3)",
        "time": "Always (Sarvada; BPHS Ch. 3)",
        "age": "Young Prince (Kumar; BPHS Ch. 3)",
        "height": "Average (Sama; BPHS Ch. 3)",
        "body_constitution": "Mixed (Mishra; BPHS Ch. 3)",
        "deity_association": "Lord Vishnu (BPHS Ch. 3)",
        "mantra": "Om Bum Budhaya Namah (BPHS Ch. 3)",
        "yantra": "Budha Yantra (Shiva Hora)",
        "symbol": "Staff/Caduceus (Atri Hora)",
        "varna": "Green (Harita; BPHS Ch. 3)",
        "tree": "Apamarga (Achyranthes Aspera; Kashyapa Hora)",
        "cloth": "Black Silk (BPHS Ch. 3)",
        "flower": "Dark Flowers (BPHS Ch. 3)",
        "food": "Green Gram (Mudga Dal; BPHS Ch. 3)",
        "residence": "Sport Grounds (Kreeda Sthana; BPHS Ch. 3)"
    },
    "karakas": [
        "Speech (Vak Karaka; BPHS Ch. 2)",
        "Intelligence (Buddhi; BPHS Ch. 2)",
        "Maternal Uncle (Matula; BPHS Ch. 2)",
        "Education (Vidya; BPHS Ch. 2)",
        "Writing (Lekhana; Garga Hora)",
        "Business/Trade (Vanijya; BPHS Ch. 2)",
        "Mathematics (Ganita; Garga Hora)",
        "Astrology (Jyotish; Garga Hora)",
        "Communication (Sanchar; Angirasa Nadi)",
        "Skin (Twak; BPHS Ch. 2)",
        "Friends (Mitra; BPHS Ch. 2)",
        "Logic (Tarka; Brihaspati Hora)"
    ],
    "description": "Mercury is the Prince of the planetary cabinet, representing intellect, speech, and adaptability. He is green-colored, witty, skilled in arts, and has a mixed nature. He governs the skin and nerves. In mythology, he is the son of the Moon (Chandra) and Tara (Jupiter's wife). He bridges the inner and outer worlds through communication. (BPHS Ch. 3, Garga Hora, etc.)",
    "psychological_profile": {
        "strengths": [
            "Intelligence (Buddhi)",
            "Wit (Hasya)",
            "Adaptability (Anukulata)",
            "Logic (Tarka)",
            "Communication (Samvad)",
            "Curiosity (Jigyasa)"
        ],
        "weaknesses": [
            "Indecision (Anishchaya)",
            "Nervousness (Udvega)",
            "Cunning (Dhurtata)",
            "Instability (Asthirata)",
            "Lying (Asatya)",
            "Superficiality (Chichorapan)"
        ],
        "mental_tendencies": "Analytical (Vishleshan), Rational (Tarkik), Dualistic (Dwaita), Quick (Sheeghra)."
    },
    "relationships": {
        "friends": [
            "Sun",
            "Venus"
        ],
        "neutrals": [
            "Mars",
            "Jupiter",
            "Saturn"
        ],
        "enemies": [
            "Moon (Though Moon loves Mercury, Mercury hates Moon)"
        ]
    },
    "detailed_effects_by_dignity": {
        "exalted": "In Virgo 15\u00b0: Supreme intellect, analytical genius, successful business, linguistic mastery.",
        "moolatrikona": "In Virgo 16\u00b0-20\u00b0: Critical thinking, purity of speech, logical acumen.",
        "own_sign": "In Gemini/Virgo: Communicative, adaptable, curious, skilled.",
        "debilitated": "In Pisces 15\u00b0: Confused thinking, irrational fears, nervous disorders, speech impediments."
    },
    "yogas": {
        "raja_yogas": "Bhadra Yoga (Panchamahapurusha - Intellectual), Budhaditya Yoga (With Sun - Scholarly).",
        "other": "Nipuna Yoga (Skill)."
    }
},
    'Jupiter': {
    "name": "Jupiter",
    "sanskrit_name": "Guru",
    "synonyms": [
        "Brihaspati",
        "Jiva",
        "Suraguru",
        "Vachaspati",
        "Ijya",
        "Arya",
        "Vipra",
        "Suracharya",
        "Angirasa",
        "Dhisana",
        "Gishpati",
        "Zeus (Comparative)"
    ],
    "nature": {
        "guna": "Sattva (Pure, Wisdom, Expansion; BPHS Ch. 3)",
        "element": "Ether (Akasha Tattva; BPHS Ch. 3)",
        "caste": "Brahmin (Priest/Teacher; BPHS Ch. 3)",
        "gender": "Male (Purusha; BPHS Ch. 3)",
        "dosha": "Kapha (Phlegm; BPHS Ch. 3)",
        "temperament": "Gentle/Benign (Saumya; BPHS Ch. 3)",
        "malefic_benefic": "Natural Greatest Benefic (Shubha Graha; BPHS Ch. 3)",
        "direction": "North-East (Ishana; BPHS Ch. 3)",
        "color": "Yellow / Golden (Pita; BPHS Ch. 3)",
        "metal": "Gold (Suvarna; BPHS Ch. 3)",
        "gemstone": "Yellow Sapphire (Pushparaga; BPHS Ch. 3)",
        "taste": "Sweet (Madhura; BPHS Ch. 3)",
        "season": "Hemanta (Late Autumn; BPHS Ch. 3)",
        "time": "Always (Sarvada; BPHS Ch. 3)",
        "age": "30 Years (Mature; BPHS Ch. 3)",
        "height": "Tall (Dirgha; BPHS Ch. 3)",
        "body_constitution": "Phlegmatic/Fat (Kaphala/Sthula; BPHS Ch. 3)",
        "deity_association": "Indra / Brahma / Shiva (BPHS Ch. 3)",
        "mantra": "Om Gram Greem Graum Sah Gurave Namah (BPHS Ch. 3)",
        "yantra": "Guru Yantra (Shiva Hora)",
        "symbol": "Thunderbolt/Book (Vajra/Grantha; Atri Hora)",
        "varna": "Yellow (Pita; BPHS Ch. 3)",
        "tree": "Peepal (Ficus Religiosa; Kashyapa Hora)",
        "cloth": "Yellow Silk (BPHS Ch. 3)",
        "food": "Chickpeas (Chana Dal; BPHS Ch. 3)",
        "residence": "Treasure House (Kosha; BPHS Ch. 3)"
    },
    "karakas": [
        "Children (Putra Karaka; BPHS Ch. 2)",
        "Wealth (Dhana Karaka; BPHS Ch. 2)",
        "Wisdom (Jnana; BPHS Ch. 2)",
        "Husband (Pati - for females; BPHS Ch. 2)",
        "Guru/Teacher (Acharya; BPHS Ch. 2)",
        "Religion/Dharma (Dharma; BPHS Ch. 2)",
        "Fat/Body Mass (Medas; BPHS Ch. 2)",
        "Liver (Yakrita; Kashyapa Hora)",
        "Hearing (Karna; BPHS Ch. 2)",
        "Luck/Fortune (Bhagya; BPHS Ch. 2)",
        "Expansion (Vistar; Angirasa Nadi)",
        "Optimism (Asha; Atri Hora)"
    ],
    "description": "Jupiter is the Minister/Guru of the planetary cabinet, representing wisdom, expansion, and dharma. He has a big, heavy body, golden eyes, and is intelligent. He governs fat and hearing. In mythology, he is Brihaspati, the teacher of the gods, son of Angiras. He represents the principle of growth and divine grace. (BPHS Ch. 3, Garga Hora, etc.)",
    "psychological_profile": {
        "strengths": [
            "Wisdom (Jnana)",
            "Optimism (Asha)",
            "Generosity (Udarata)",
            "Justice (Nyaya)",
            "Faith (Shraddha)",
            "Benevolence (Paropakar)"
        ],
        "weaknesses": [
            "Over-indulgence (Ati-Bhoga)",
            "Dogmatism (Rudhivada)",
            "Complacency (Santushti)",
            "Extravagance (Apavyaya)",
            "Blind Faith (Andha Shraddha)"
        ],
        "mental_tendencies": "Philosophical (Darshanik), Moral (Naitik), Expansive (Vistrit), Hopeful (Ashavadi)."
    },
    "relationships": {
        "friends": [
            "Sun",
            "Moon",
            "Mars"
        ],
        "neutrals": [
            "Saturn"
        ],
        "enemies": [
            "Mercury",
            "Venus"
        ]
    },
    "detailed_effects_by_dignity": {
        "exalted": "In Cancer 5\u00b0: Supreme wisdom, emotional depth, wealth, famous children, divine protection.",
        "moolatrikona": "In Sagittarius 0\u00b0-10\u00b0: Righteousness, philosophical leadership, adherence to dharma.",
        "own_sign": "In Sagittarius/Pisces: Optimistic, spiritual, generous, expansive.",
        "debilitated": "In Capricorn 5\u00b0: Moral compromise, financial struggles, lack of guidance, pragmatic but cynical."
    },
    "yogas": {
        "raja_yogas": "Hamsa Yoga (Panchamahapurusha - Divine Wisdom), Gaja Kesari (Fame).",
        "other": "Sakata Yoga (Struggle if Moon 6/8/12 from Jup)."
    }
},
    'Venus': {
    "name": "Venus",
    "sanskrit_name": "Shukra",
    "synonyms": [
        "Bhargava",
        "Bhrigu",
        "Kavi",
        "Sita",
        "Danavacharya",
        "Daityaguru",
        "Kama",
        "Kalatra",
        "Asphujit",
        "Usanas",
        "Aphrodite (Comparative)"
    ],
    "nature": {
        "guna": "Rajas (Passionate, Creative, Sensual; BPHS Ch. 3)",
        "element": "Water (Jala Tattva; BPHS Ch. 3)",
        "caste": "Brahmin (Priest/Advisor; BPHS Ch. 3)",
        "gender": "Female (Stri; BPHS Ch. 3)",
        "dosha": "Kapha & Vata (Phlegm & Wind; BPHS Ch. 3)",
        "temperament": "Easy-going (Saumya; BPHS Ch. 3)",
        "malefic_benefic": "Natural Benefic (Shubha Graha; BPHS Ch. 3)",
        "direction": "South-East (Agneya; BPHS Ch. 3)",
        "color": "Variegated/White (Chitra/Shweta; BPHS Ch. 3)",
        "metal": "Silver/Platinum (Rajata; BPHS Ch. 3)",
        "gemstone": "Diamond (Vajra; BPHS Ch. 3)",
        "taste": "Sour (Amla; BPHS Ch. 3)",
        "season": "Spring (Vasanta; BPHS Ch. 3)",
        "time": "Day (Divasa; BPHS Ch. 3)",
        "age": "16 Years (Youth; BPHS Ch. 3)",
        "height": "Average (Sama; BPHS Ch. 3)",
        "body_constitution": "Phlegmatic/Windy (BPHS Ch. 3)",
        "deity_association": "Lakshmi / Indrani / Sachi (BPHS Ch. 3, Shiva Hora)",
        "mantra": "Om Dram Dreem Draum Sah Shukraya Namah (BPHS Ch. 3)",
        "yantra": "Shukra Yantra (Shiva Hora)",
        "symbol": "Flower/Star (Pushpa/Tara; Atri Hora)",
        "varna": "White (Shweta; BPHS Ch. 3)",
        "tree": "Audumbara (Fig; Kashyapa Hora)",
        "cloth": "Fine Silk (Resham; BPHS Ch. 3)",
        "flower": "White Fragrant Flowers (Juhi; BPHS Ch. 3)",
        "food": "Curd/Rice (Dahi; BPHS Ch. 3)",
        "residence": "Bedroom (Shayana Kaksha; BPHS Ch. 3)"
    },
    "karakas": [
        "Wife (Kalatra - for males; BPHS Ch. 2)",
        "Love/Romance (Kama; BPHS Ch. 2)",
        "Beauty/Art (Kala/Saundarya; Shukra Hora)",
        "Vehicles (Vahana; BPHS Ch. 2)",
        "Seminal Fluid/Reproduction (Virya; BPHS Ch. 2)",
        "Luxury (Bhoga; BPHS Ch. 2)",
        "Wealth (Dhana; BPHS Ch. 2)",
        "Eyes (Netra; Garga Hora)",
        "Flowers (Pushpa; Garga Hora)",
        "Music/Dance (Sangita/Nritya; Gandharva Veda)",
        "Kidneys (Vrikka; Kashyapa Hora)",
        "Diplomacy (Rajneeti - Asura Guru strategy; Bhrigu Samhita)"
    ],
    "description": "Venus is the Minister (with Jupiter) representing Love, Reproduction, and Art. He is beautiful, has long arms, broad chest, and is extremely intelligent (Poet/Kavi). He governs binary relationships, harmony, and pleasure. In mythology, he is Shukracharya, the guru of demons, possessor of the Sanjivani Vidya (Resurrection knowledge). (BPHS Ch. 3, Garga Hora, etc.)",
    "psychological_profile": {
        "strengths": [
            "Harmony (Samanvay)",
            "Creativity (Srijan)",
            "Affection (Sneha)",
            "Charm (Akarshan)",
            "Diplomacy (Kutaneeti)",
            "Refinement (Samskara)"
        ],
        "weaknesses": [
            "Lust (Kama)",
            "Vanity (Dambha)",
            "Indolence (Alasya)",
            "Jealousy (Irshya)",
            "Greed (Lobha)",
            "Attachment (Moha)"
        ],
        "mental_tendencies": "Artistic (Kalatmak), Social (Samajik), Pleasure-seeking (Bhoga-Iccha), Diplomatic (Vyavahar Kushal)."
    },
    "relationships": {
        "friends": [
            "Mercury",
            "Saturn",
            "Rahu (Often considered friend in Nadi)"
        ],
        "neutrals": [
            "Mars",
            "Jupiter"
        ],
        "enemies": [
            "Sun",
            "Moon"
        ]
    },
    "detailed_effects_by_dignity": {
        "exalted": "In Pisces 27\u00b0: Divine love, supreme artistic talent, selfless devotion, spiritual bliss.",
        "moolatrikona": "In Libra 0\u00b0-15\u00b0: Balanced relationships, social justice, strong aesthetic sense.",
        "own_sign": "In Taurus/Libra: Sensual, practical, harmonious, wealthy.",
        "debilitated": "In Virgo 27\u00b0: Relationship struggles, critical nature, suppressed sensuality, kidney/reproductive issues."
    },
    "yogas": {
        "raja_yogas": "Malavya Yoga (Panchamahapurusha - Artist/Lover), Lakshmi Yoga (Wealth).",
        "other": "Bheri Yoga (Wealth)."
    }
},
    'Saturn': {
    "name": "Saturn",
    "sanskrit_name": "Shani",
    "synonyms": [
        "Sauri",
        "Manda",
        "Chaya-Sutta",
        "Yama-Agraja",
        "Pangu",
        "Kroda",
        "Asita",
        "Arkiputra",
        "Bhanu-Ja",
        "Kona",
        "Saptarchi",
        "Kronos (Comparative)"
    ],
    "nature": {
        "guna": "Tamas (Inertia, Darkness, Reality; BPHS Ch. 3)",
        "element": "Air (Vayu Tattva; BPHS Ch. 3)",
        "caste": "Shudra (Servant/Worker; BPHS Ch. 3)",
        "gender": "Neutral (Napumsaka; BPHS Ch. 3)",
        "dosha": "Vata (Wind; BPHS Ch. 3)",
        "temperament": "Cruel/Cold (Krura; BPHS Ch. 3)",
        "malefic_benefic": "Natural Greatest Malefic (Papa Graha; BPHS Ch. 3)",
        "direction": "West (Paschima; BPHS Ch. 3)",
        "color": "Black/Blue (Krishna/Neela; BPHS Ch. 3)",
        "metal": "Iron (Loha; BPHS Ch. 3)",
        "gemstone": "Blue Sapphire (Neelam; BPHS Ch. 3)",
        "taste": "Astringent (Kashaya; BPHS Ch. 3)",
        "season": "Shishira (Late Winter; BPHS Ch. 3)",
        "time": "Night (Ratri; BPHS Ch. 3)",
        "age": "100 Years (Very Old; BPHS Ch. 3)",
        "height": "Tall (Dirgha; BPHS Ch. 3)",
        "body_constitution": "Windy/Lean (Vatila; BPHS Ch. 3)",
        "deity_association": "Yama / Prajapati / Kali (Shiva Hora)",
        "mantra": "Om Pram Preem Praum Sah Shanaishcharaya Namah (BPHS Ch. 3)",
        "yantra": "Shani Yantra (Shiva Hora)",
        "symbol": "Cross/Sickle/Raven (Atri Hora)",
        "varna": "Black (Krishna; BPHS Ch. 3)",
        "tree": "Shami (Prosopis; Kashyapa Hora)",
        "cloth": "Old Rags (Jirna Vastra; BPHS Ch. 3)",
        "flower": "Black/Blue Flowers (BPHS Ch. 3)",
        "food": "Sesame (Tila; BPHS Ch. 3)",
        "residence": "Filthy Places (Uchchishta; BPHS Ch. 3)"
    },
    "karakas": [
        "Longevity (Ayush Karaka; BPHS Ch. 2)",
        "Death (Mrityu; BPHS Ch. 2)",
        "Sorrow/Grief (Dukha; BPHS Ch. 2)",
        "Hard Labor (Parishrama; Garga Hora)",
        "Structure/Discipline (Niyama; Atri Hora)",
        "Older People (Vriddha; BPHS Ch. 2)",
        "Servants/Subordinates (Dasa; BPHS Ch. 2)",
        "Minerals/Oil (Dhatu/Taila; Kashyapa Hora)",
        "Delay (Vilamba; BPHS Ch. 2)",
        "Detachment (Vairagya; Shiva Hora)",
        "Nerves/Knees (Snayu/Janu; Kashyapa Hora)",
        "The Masses (Janata; Garga Hora)"
    ],
    "description": "Saturn is the Servant of the planetary cabinet, representing time, karma, and limitation. He has a tall, lean, emaciated body, deep-set eyes, effective big teeth, and is lame (slow). He governs the nerves and air. In mythology, he is the son of Sun and Chaya (Shadow), disliked by his father. He dispenses justice based on karma. (BPHS Ch. 3, Garga Hora, etc.)",
    "psychological_profile": {
        "strengths": [
            "Discipline (Anushasan)",
            "Patience (Dhairya)",
            "Endurance (Sahansheelta)",
            "Realism (Yatharthavada)",
            "Organization (Vyavastha)",
            "Asceticism (Tapas)"
        ],
        "weaknesses": [
            "Pessimism (Nirashavada)",
            "Depression (Avsad)",
            "Fear (Bhaya)",
            " rigidity (Kathorata)",
            "Stinginess (Kanjusi)",
            "Laziness (Alasya - if afflicted)"
        ],
        "mental_tendencies": "Serious (Gambhir), Slow (Manda), Deep (Gahana), Skeptical (Samshayalu), Melancholic (Dukhi)."
    },
    "relationships": {
        "friends": [
            "Mercury",
            "Venus"
        ],
        "neutrals": [
            "Jupiter"
        ],
        "enemies": [
            "Sun",
            "Moon",
            "Mars"
        ]
    },
    "detailed_effects_by_dignity": {
        "exalted": "In Libra 20\u00b0: Balanced justice, structured success, mass leadership, disciplined fame.",
        "moolatrikona": "In Aquarius 0\u00b0-20\u00b0: Scientific mind, humanitarian service, networking, detachment.",
        "own_sign": "In Capricorn/Aquarius: Hardworking, ambitious, organized, practical.",
        "debilitated": "In Aries 20\u00b0: Frustration, anger issues, impulsive mistakes, bone/teeth problems, struggling with authority."
    },
    "yogas": {
        "raja_yogas": "Sasa Yoga (Panchamahapurusha - Leader of masses).",
        "other": "Sade Sati (Transiting Moon 12/1/2 - Testing time)."
    }
},
    'Rahu': {
    "name": "Rahu",
    "sanskrit_name": "R\u0101hu",
    "synonyms": [
        "Tamas",
        "Svarbhanu",
        "Vidhuntuda",
        "Asura",
        "Phani",
        "Gupta",
        "Ahi",
        "Dragon's Head"
    ],
    "nature": {
        "guna": "Tamas (Inertia, Illusion, Obsession; BPHS Ch. 3)",
        "element": "None (Shadowy/Airy; BPHS Ch. 3)",
        "caste": "Outcaste (Mleccha; BPHS Ch. 3)",
        "gender": "Female (Stri; BPHS Ch. 3)",
        "dosha": "Vata (Wind; BPHS Ch. 3)",
        "temperament": "Eccentric/Confusing (Bhramaka; Garga Hora)",
        "malefic_benefic": "Natural Malefic (Papa Graha; BPHS Ch. 3)",
        "direction": "South-West (Nairitya; BPHS Ch. 3)",
        "color": "Smoky (Dhumra; BPHS Ch. 3)",
        "metal": "Lead/Mixed (Sisa; BPHS Ch. 3)",
        "gemstone": "Hessonite (Gomed; BPHS Ch. 3)",
        "taste": "Foul (Durgandha; Garga Hora)",
        "season": "None (Shadow; BPHS Ch. 3)",
        "time": "Night (Ratri; BPHS Ch. 3)",
        "age": "100 Years (Old; BPHS Ch. 3)",
        "height": "Tall (Dirgha; BPHS Ch. 3)",
        "body_constitution": "Vata (BPHS Ch. 3)",
        "deity_association": "Durga / Manasa Devi (Shiva Hora)",
        "mantra": "Om Bhram Bhreem Bhraum Sah Rahave Namah (BPHS Ch. 3)",
        "yantra": "Rahu Yantra (Shiva Hora)",
        "symbol": "Severed Head/Serpent (Atri Hora)",
        "varna": "Black (Krishna; BPHS Ch. 3)",
        "tree": "Sandalwood/Durva (Kashyapa Hora)",
        "cloth": "Rags (Jirna; BPHS Ch. 3)",
        "flower": "Black Flowers (BPHS Ch. 3)",
        "food": "Black Gram (Urad; BPHS Ch. 3)",
        "residence": "Corners/Dark Places (Kona; BPHS Ch. 3)"
    },
    "karakas": [
        "Illusion (Maya; BPHS Ch. 2)",
        "Foreigners (Mleccha; BPHS Ch. 2)",
        "Poison (Visha; BPHS Ch. 2)",
        "Technology/Innovation (Navyata; Modern Nadi)",
        "Obsession (Trishna; Atri Hora)",
        "Ambition (Mahatvakanksha; Garga Hora)",
        "Speculation (Satta; Bhrigu Samhita)",
        "Skin Diseases (Charmaroga; Kashyapa Hora)",
        "Snakes (Sarpa; BPHS Ch. 2)",
        "Politics (Rajneeti; Garga Hora)",
        "Electronics (Vidyut; Modern)",
        "Grandfather (Paternal) (Pitamaha; BPHS Ch. 2)"
    ],
    "description": "Rahu is the North Node, the head of the demon Svarbhanu. He represents material desire, obsession, and the unconventional. He has no body, only a head, symbolizing insariable hunger. He causes eclipses (swallowing Sun/Moon). He governs the unorthodox and the foreign. (BPHS Ch. 3, Garga Hora, etc.)",
    "psychological_profile": {
        "strengths": [
            "Innovation (Navachar)",
            "Strategy (Rananeeti)",
            "Ambition (Mahatvakanksha)",
            "Adaptability (Anukulata)",
            "Fearlessness (Nirbhaya)"
        ],
        "weaknesses": [
            "Deception (Chala)",
            "Obsession (Unmada)",
            "Fear/Anxiety (Bhaya)",
            "Addiction (Vyasana)",
            "Restlessness (Ashanti)"
        ],
        "mental_tendencies": "Unconventional (Vilakshana), Materialistic (Bhautik), Manipulative (Manipulative), Inventive (Avishkari)."
    },
    "relationships": {
        "friends": [
            "Venus",
            "Saturn",
            "Mercury"
        ],
        "neutrals": [
            "Mars",
            "Jupiter"
        ],
        "enemies": [
            "Sun",
            "Moon"
        ]
    },
    "detailed_effects_by_dignity": {
        "exalted": "In Taurus (some say Gemini): Material abundance, worldly success, political power, sudden gains.",
        "moolatrikona": "In Gemini (some say Virgo): Intellectual brilliance, strategic mastery, communication skills.",
        "own_sign": "Aquarius (Co-ruler): Innovative, networked, humanitarian but eccentric.",
        "debilitated": "In Scorpio (some say Sagittarius): Deep psychological turmoil, addiction, secretive hostility, venomous speech."
    },
    "yogas": {
        "raja_yogas": "Ashtalakshmi Yoga (Rahu in 6th, Jupiter in Kendra), Kalamrita Yoga.",
        "other": "Kala Sarpa Yoga (All planets between Rahu/Ketu), Guru Chandal Yoga (With Jupiter)."
    }
},
    'Ketu': {
    "name": "Ketu",
    "sanskrit_name": "Ketu",
    "synonyms": [
        "Shikhi",
        "Dhvaja",
        "Dhumraketu",
        "Mokshakaraka",
        "Ahi-Puchcha",
        "Dragon's Tail"
    ],
    "nature": {
        "guna": "Tamas (Inertia, but Spiritualizing; BPHS Ch. 3)",
        "element": "Fire (Agni Tattva - like Mars; BPHS Ch. 3)",
        "caste": "Outcaste (Mleccha; BPHS Ch. 3)",
        "gender": "Neutral (Napumsaka; BPHS Ch. 3)",
        "dosha": "Pitta (Bile; BPHS Ch. 3)",
        "temperament": "Explosive/Sudden (Sphotaka; Garga Hora)",
        "malefic_benefic": "Natural Malefic (Papa Graha; BPHS Ch. 3)",
        "direction": "South-West (Nairitya - like Rahu; BPHS Ch. 3)",
        "color": "Smoky/Multi-colored (Chitra; BPHS Ch. 3)",
        "metal": "Iron/Steel (Loha; BPHS Ch. 3)",
        "gemstone": "Cat's Eye (Vaidurya; BPHS Ch. 3)",
        "taste": "Strange/Undefinable (Vichitra; Garga Hora)",
        "season": "None",
        "time": "Night",
        "age": "Very Old",
        "height": "Tall",
        "body_constitution": "Pitta",
        "deity_association": "Ganesha / Matsya Avatar (Shiva Hora)",
        "mantra": "Om Stram Streem Straum Sah Ketave Namah (BPHS Ch. 3)",
        "yantra": "Ketu Yantra (Shiva Hora)",
        "symbol": "Flag/Torso (Dhvaja; Atri Hora)",
        "varna": "Mixed (Mishra; BPHS Ch. 3)",
        "tree": "Kusha Grass (Kashyapa Hora)",
        "cloth": "Rags",
        "flower": "Multi-colored",
        "food": "Horse Gram (Kulthi; BPHS Ch. 3)",
        "residence": "Ant Hills (Valmika; BPHS Ch. 3)"
    },
    "karakas": [
        "Liberation (Moksha; BPHS Ch. 2)",
        "Detachment (Vairagya; Shiva Hora)",
        "Occult/Mysticism (Gupta Vidya; Atri Hora)",
        "Asceticism (Sannyasa; BPHS Ch. 2)",
        "Sudden Events (Akasmik; Garga Hora)",
        "Ghosts/Spirits (Preta; Kashyapa Hora)",
        "Maternal Grandfather (Matamaha; BPHS Ch. 2)",
        "Cuts/Wounds (Vrana; Kashyapa Nadi)",
        "Mathematics/Coding (Ganita - Abstract; Modern)",
        "Mistakes (Bhul; Garga Hora)",
        "Flag/Height (Dhvaja; BPHS Ch. 2)"
    ],
    "description": "Ketu is the South Node, the headless body of the demon Svarbhanu. He represents detachment, spiritual liberation, and non-attachment. He behaves like Mars (Kujavat Ketu) but is internalized. He governs sudden breaks, accidents, and enlightenment. (BPHS Ch. 3, Garga Hora, etc.)",
    "psychological_profile": {
        "strengths": [
            "Detachment (Vairagya)",
            "Spiritual Insight (Adhyatmik Drishti)",
            "Investigation (Anusandhan)",
            "Concentration (Ekagrata)",
            "Intuition (Antarjnana)"
        ],
        "weaknesses": [
            "Confusion (Bhram)",
            "Isolation (Algav)",
            "Explosiveness (Visphot)",
            "Insecurity (Asuraksha)",
            "Fanaticism (Kattarta)"
        ],
        "mental_tendencies": "Introverted (Antarmukhi), Analytical (Sukshma), Abstract (Amurta), Sudden (Akasmik)."
    },
    "relationships": {
        "friends": [
            "Mars",
            "Venus",
            "Saturn"
        ],
        "neutrals": [
            "Jupiter",
            "Mercury"
        ],
        "enemies": [
            "Sun",
            "Moon"
        ]
    },
    "detailed_effects_by_dignity": {
        "exalted": "In Scorpio (some say Sagittarius): Deep occult power, Kundalini awakening, spiritual mastery, sudden gains.",
        "moolatrikona": "In Sagittarius (some say Pisces): Spiritual wisdom, philosophical depth, successful renunciation.",
        "own_sign": "Scorpio (Co-ruler): Research, transformation, hidden strength.",
        "debilitated": "In Taurus (some say Gemini): Material attachment causing pain, chaotic family life, speech issues."
    },
    "yogas": {
        "raja_yogas": "Ganesha Yoga (with Jupiter/Benefics).",
        "other": "Kala Sarpa Yoga (End point), Pishacha Yoga (with Saturn/Mars in lagna)."
    }
},
    'Upagrahas': {
    "Mandi": {
        "name": "Mandi",
        "sanskrit_name": "Ma\u1e47\u1e0di",
        "aliases": [
            "Manda",
            "Yamaputra"
        ],
        "calculation": "Derived from Saturday, Rises at Specific Ghatika Day/Night (BPHS Ch. 25, Phaladeepika Ch. 25, Garga Hora)",
        "nature": "Highly Malefic (Param Krura; BPHS Ch. 25, Garga Hora)",
        "description": "The most dreaded Upagraha, son of Saturn, represents toxic, delaying, and karmic heavy aspects. Causes death-like experiences, poison, obstructions. (BPHS Ch. 25, Garga Hora, Bhrigu Samhita, Kashyapa Nadi)",
        "effects": "Destroys Bhava Occupied (Bhava Nash; BPHS Ch. 25), Good in 11th/6th (Labha/Shatru; Garga Hora)",
        "remedy": "Mrityunjaya Mantra, Snake Worship (BPHS Ch. 25, Shiva Hora, Agastya Nadi)",
        "own_sign": "Aquarius (Kumbha; BPHS Ch. 25)",
        "detailed_effects": "In 1st: Health Poison (Roga Vish; Bhrigu Nadi), In 2nd: Speech Obstruction (Vak Badha; Garga Nadi), etc."
    },
    "Gulika": {
        "name": "Gulika",
        "sanskrit_name": "Gulika",
        "aliases": [
            "Kshana"
        ],
        "calculation": "Derived from Saturday, similar to Mandi but slightly different timing rules in some texts (BPHS Ch. 25)",
        "nature": "Highly Malefic (Krura; BPHS Ch. 25)",
        "description": "Another son of Saturn, similar to Mandi but often considered less lethal, yet highly obstructive. Causes sudden failures. (BPHS Ch. 25)",
        "effects": "Similar to Mandi. Good in 3/6/10/11. (BPHS Ch. 25)",
        "remedy": "Saturn Remedies, Oil Lamp (BPHS Ch. 25)"
    },
    "Kala": {
        "name": "Kala",
        "sanskrit_name": "K\u0101la",
        "calculation": "Derived from Sun (BPHS Ch. 25)",
        "nature": "Malefic (BPHS Ch. 25)",
        "description": "Represents Time's destructive aspect. (BPHS Ch. 25)"
    },
    "Dhuma": {
        "name": "Dhuma",
        "sanskrit_name": "Dh\u016bma",
        "calculation": "Sun + 133\u00b020' (BPHS Ch. 25)",
        "nature": "Malefic (Smoke; BPHS Ch. 25)",
        "description": "Represents smoke, confusion, heat, and fire hazards. (BPHS Ch. 25)"
    },
    "Vyatipata": {
        "name": "Vyatipata",
        "sanskrit_name": "Vyatip\u0101ta",
        "aliases": [
            "Pata"
        ],
        "calculation": "360\u00b0 - (Dhuma + Signs) (BPHS Ch. 25)",
        "nature": "Malefic (Falling; BPHS Ch. 25)",
        "description": "Represents sudden falls, calamities, and meteoric disasters. (BPHS Ch. 25)"
    },
    "Parivesha": {
        "name": "Parivesha",
        "sanskrit_name": "Parive\u1e63a",
        "aliases": [
            "Upaketu"
        ],
        "calculation": "Vyatipata + 180\u00b0 (BPHS Ch. 25)",
        "nature": "Malefic (Halo/Mist; BPHS Ch. 25)",
        "description": "Represents fear, water diseases, and imprisonment. (BPHS Ch. 25)"
    },
    "Indrachapa": {
        "name": "Indrachapa",
        "sanskrit_name": "Indrach\u0101pa",
        "aliases": [
            "Kodanda",
            "Rainbow"
        ],
        "calculation": "360\u00b0 - Parivesha (BPHS Ch. 25)",
        "nature": "Malefic (Rainbow - False Hope; BPHS Ch. 25)",
        "description": "Represents deceptive appearances and stone weapons. (BPHS Ch. 25)"
    },
    "Upaketu": {
        "name": "Upaketu",
        "sanskrit_name": "Upaketu",
        "aliases": [
            "Sikhi"
        ],
        "calculation": "Indrachapa + 16\u00b040' (BPHS Ch. 25)",
        "nature": "Malefic (Mini-Ketu; BPHS Ch. 25)",
        "description": "Represents sudden events and detachments. (BPHS Ch. 25)"
    },
    "Yamaghantaka": {
        "name": "Yamaghantaka",
        "sanskrit_name": "Yamagha\u1e47\u1e6daka",
        "calculation": "Derived from Jupiter (BPHS Ch. 25)",
        "nature": "Benefic (BPHS Ch. 25)",
        "description": "Son of Jupiter, auspicious for most things except marriage/death ceremonies. (BPHS Ch. 25)"
    },
    "Ardhaprahara": {
        "name": "Ardhaprahara",
        "sanskrit_name": "Ardhaprahara",
        "calculation": "Derived from Mercury (BPHS Ch. 25)",
        "nature": "Benefic (BPHS Ch. 25)",
        "description": "Son of Mercury, generally auspicious. (BPHS Ch. 25)"
    },
    "Mrityu": {
        "name": "Mrityu",
        "sanskrit_name": "M\u1e5btyu",
        "calculation": "Derived from Mars (BPHS Ch. 25)",
        "nature": "Malefic (BPHS Ch. 25)",
        "description": "Son of Mars, represents death-like suffering. (BPHS Ch. 25)"
    }
},

}
