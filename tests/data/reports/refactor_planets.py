import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
import os

# Encyclopedia-grade content for Sun (kept inline as it was the first one)
SUN_DATA = {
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
        "Heli (Greek Influence in Texts)",
        "Helios (Comparative)",
        "Ra (Egyptian Comparative in Puranas)",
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
        "profession": "King / Government Official (Raja / Rajakiya; Garga Hora, Bhrigu Samhita)",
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
        "Karmic Authority (Karma Adhipati; Gautama Nadi, Jamadagni Nadi)",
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
            "Optimism (Ashavadi; Atri Hora)",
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
            "Rigidity (Kathorata; Bharadvaja Hora)",
        ],
        "mental_tendencies": "Focus on self (Atma Kendra; Atri Hora), desire for recognition (Yashakanksha; Garga Hora), authoritative thinking (Adhikara Chintan; Jaimini Sutras), logical and clear-minded (Yukti Yukta; Brihaspati Hora), philosophical outlook (Darshanik Drishti; Kapila Nadi), strategic planning (Yojana Nirman; Garga Hora), inspirational motivation (Prerana; Atri Hora), self-reflective (Atma Chintan; Shiva Hora), goal-oriented (Lakshya Pradhan; Jaimini Sutras), visionary (Door Drishti; Narada Nadi).",
    },
    "spiritual_significance": "Represents the Divine Self (Paramatma; Atri Hora, Shiva Hora), the spark of God within (Divya Ansha; Kapila Nadi), the path of Jnana Yoga (Knowledge Path; Brihaspati Hora, Atri Nadi), illumination of ignorance (Ajnana Nash; Shiva Hora), self-realization (Atma Sakshatkar; Kapila Nadi, Markandeya Nadi), karma witness (Karma Sakshi; Gautama Nadi), solar consciousness (Surya Chetana; Kurma Purana), divine authority (Daivik Adhikar; Vamana Purana), eternal light (Nitya Jyoti; Shiva Hora), moksha through self-knowledge (Atma Jnana Moksha; Kapila Nadi, Kakabhushundi Nadi).",
    "relationships": {
        "friends": [
            "Moon (Chandra; BPHS Ch. 3, Devala Hora)",
            "Mars (Mangala; BPHS Ch. 3)",
            "Jupiter (Guru; BPHS Ch. 3, Brihaspati Hora)",
        ],
        "neutrals": ["Mercury (Budha; BPHS Ch. 3, Devala Hora)"],
        "enemies": [
            "Venus (Shukra; BPHS Ch. 3, Shukra Hora)",
            "Saturn (Shani; BPHS Ch. 3)",
        ],
        "temporary_friends": "Based on Position (Sthana Maitri; Devala Hora, Bhrigu Samhita)",
        "temporary_enemies": "Based on Position (Sthana Virodha; Devala Hora)",
        "compound_friends": "Permanent + Temporary (Samyukta Maitri; Devala Hora)",
        "compound_enemies": "Permanent + Temporary (Samyukta Virodha; Devala Hora)",
    },
    "detailed_effects_by_dignity": {
        "exalted": "In Aries 10° (Uchcha; BPHS Ch. 3, Devala Hora): King-like status (Raja Sthana), supreme confidence (Param Vishwasa), fame (Mahat Yashas), strong father (Bala Pitru), strong bones/heart (Asthi/Hridaya Bala), royal favor (Raja Anugraha), leadership excellence (Netritva Vishesh), health vitality (Arogya Tejas), spiritual illumination (Adhyatmik Prakash), paternal inheritance (Pitru Sampatti), government success (Rajya Siddhi; Garga Hora, Jaimini Sutras, Bhrigu Samhita, Vasishtha Nadi).",
        "moolatrikona": "In Leo 0°-20° (Moolatrikona; BPHS Ch. 3, Devala Hora): Organizational power (Sangathan Shakti), strong leadership (Bala Netritva), success in government (Rajya Vijay), administrative skills (Prashasan Kaushal), creative authority (Srijan Adhikar), respected status (Samman Sthiti), good vitality (Uttam Ayu), paternal support (Pitru Sahay), heart strength (Hridaya Bala), fame in arts/politics (Kala/Rajneeti Yashas; Garga Hora, Brihaspati Hora, Bhrigu Nadi).",
        "own_sign": "In Leo (Swa Kshetra; BPHS Ch. 3, Devala Hora): Independent nature (Swatantra Pravrtti), creative genius (Srijan Pratibha), respected personality (Sammanit Vyaktitva), good vitality (Uttam Jivani Shakti), strong self (Bala Atma), leadership roles (Netri Pad), fame (Yashas), paternal happiness (Pitru Sukha), bone health (Asthi Arogya), confidence (Vishwasa; Vyasa Hora, Shuka Jataka, Vasishtha Nadi).",
        "debilitated": "In Libra 10° (Neecha; BPHS Ch. 3, Devala Hora): Lack of confidence (Vishwasa Heen), ego issues (Ahankara Samasya), trouble from authority (Adhikari Kasht), weak father (Durbal Pitru), eye/heart problems (Netra/Hridaya Roga), loss of status (Sthana Hani), paternal disputes (Pitru Vivad), low vitality (Alpa Ayu), health issues (Swasthya Kasht), spiritual confusion (Adhyatmik Bhram; Garga Hora, Bhrigu Samhita, Durvasa Nadi).",
        "friendly_sign": "In Aries/Scorpio/Sagittarius/Pisces (Mitra Kshetra; BPHS Ch. 3, Devala Hora): Enhanced vitality (Vardhit Ayu), good leadership (Uttam Netritva), paternal support (Pitru Sahay), fame (Yashas), health (Arogya), confidence (Vishwasa), spiritual growth (Adhyatmik Vridhi; Garga Hora, Atri Nadi).",
        "enemy_sign": "In Taurus/Capricorn/Aquarius/Libra (Shatru Kshetra; BPHS Ch. 3, Devala Hora): Ego conflicts (Ahankara Sangharsh), authority troubles (Adhikari Kasht), paternal loss (Pitru Hani), health decline (Swasthya Hras), low confidence (Alpa Vishwasa), heart/bone issues (Hridaya/Asthi Roga; Garga Hora, Bhrigu Nadi).",
        "neutral_sign": "In Gemini/Virgo/Cancer (Sama Kshetra; BPHS Ch. 3, Devala Hora): Balanced vitality (Sam Ayu), moderate leadership (Madhyam Netritva), neutral paternal relations (Sama Pitru Sambandha), average health (Madhyam Arogya; Garga Hora).",
    },
    "favorable_placement": {
        "houses": [
            "10 (Karma, Digbala; BPHS Ch. 35, Chyavana Hora)",
            "3 (Parakrama; BPHS Ch. 46)",
            "6 (Shatru; BPHS Ch. 46)",
            "11 (Labha; BPHS Ch. 46)",
            "1 (Tanu; BPHS Ch. 46)",
            "9 (Dharma; BPHS Ch. 46)",
            "5 (Putra; BPHS Ch. 46)",
        ],
        "signs": [
            "Aries (Exalted; BPHS Ch. 3)",
            "Leo (Own/Moolatrikona; BPHS Ch. 3)",
            "Scorpio (Friendly; BPHS Ch. 3)",
            "Sagittarius (Friendly; BPHS Ch. 3)",
            "Pisces (Friendly; BPHS Ch. 3)",
        ],
        "detailed_effects": "In favorable houses/signs: Royal status (Raja Sthana), health (Arogya), fame (Yashas), paternal happiness (Pitru Sukha), government jobs (Rajya Karma), spiritual wisdom (Adhyatmik Jnana), strong heart/bones (Bala Hridaya/Asthi), confidence (Vishwasa), leadership success (Netritva Siddhi; BPHS Ch. 46, Garga Hora, Jaimini Sutras, Bhrigu Samhita).",
    },
    "unfavorable_placement": {
        "signs": [
            "Libra (Debilitated; BPHS Ch. 3)",
            "Taurus (Enemy; BPHS Ch. 3)",
            "Capricorn (Enemy; BPHS Ch. 3)",
            "Aquarius (Enemy; BPHS Ch. 3)",
            "Virgo (Neutral but Weak; BPHS Ch. 3)",
        ],
        "houses": [
            "4 (Sukha, Loss of Direction; BPHS Ch. 46)",
            "12 (Vyaya, Loss of Ego/Vitality; BPHS Ch. 46)",
            "7 (Kalatra, Partnership Conflicts; BPHS Ch. 46)",
            "8 (Randhra, Transformative Crises; BPHS Ch. 46)",
        ],
        "detailed_effects": "In unfavorable houses/signs: Ego deflation (Ahankara Hras), paternal loss (Pitru Nash), health decline (Swasthya Hani), authority denial (Adhikar Heen), eye/heart diseases (Netra/Hridaya Roga), low status (Alpa Sthana), spiritual darkness (Adhyatmik Andhkar; BPHS Ch. 46, Garga Hora, Bhrigu Nadi).",
    },
    "neutral_placement": {
        "signs": [
            "Gemini (Neutral; BPHS Ch. 3)",
            "Virgo (Neutral; BPHS Ch. 3)",
            "Cancer (Neutral; BPHS Ch. 3)",
        ],
        "houses": [
            "2 (Dhana, Accumulation; BPHS Ch. 46)",
            "8 (Randhra, Transformation if Balanced; BPHS Ch. 46)",
            "5 (Putra, Creative if Not Afflicted; BPHS Ch. 46)",
        ],
        "detailed_effects": "Balanced effects (Sama Phala), moderate vitality (Madhyam Ayu), neutral paternal relations (Sama Pitru), average fame (Madhyam Yashas; BPHS Ch. 46, Garga Hora).",
    },
    "retrograde_effects": "N/A (Sun never retrogrades; BPHS Ch. 72, Bharadvaja Hora). However, in progressions or symbolic interpretations, it indicates internalized energy (Antarmukhi Shakti; Bharadvaja Hora, Kakabhushundi Nadi).",
    "combust_effects": "Sun causes combustion of other planets (Asta Graha; BPHS Ch. 73, Bharadvaja Hora): Planets within 17° lose external power (Bahya Shakti Hani) but internalize significations (Antar Shakti Vridhi), causing hidden talents (Gupta Pratibha) or suppressed issues (Dabita Samasya; Garga Hora, Bhrigu Samhita, Angirasa Nadi). For Sun itself, N/A as it is the combustor.",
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
        "kopi": "Angry State: Ego clashes (Ahankara Sangharsh), fever/heat issues (Jwara; BPHS Ch. 34, Kashyapa Nadi).",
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
        "other": "Surya Mangala Yoga (Courage; Garga Hora), Surya Guru Yoga (Wisdom; Brihaspati Hora), etc.",
    },
    "dasha_effects": {
        "vimshottari": "6 Years: Authority Rise (Adhikar Vridhi), Paternal Events (Pitru Ghatna), Health Focus (Arogya), Fame (Yashas; BPHS Ch. 48-52, Parashara Nadi)",
        "ashtottari": "Similar but Shorter Cycles (BPHS Ch. 91)",
        "yogini": "Sankata Yogini if Afflicted (Kasht; BPHS Ch. 91)",
        "kalachakra": "Deva/Deva Directions Positive (BPHS Ch. 92)",
        "chara": "From Leo/Aries Positive (Jaimini Sutras Ch. 2)",
        "antardasha": "With Friends Positive (Mitra Antara: Success; BPHS Ch. 49)",
        "pratyantardasha": "Sub-Periods Detailed Events (BPHS Ch. 50)",
    },
    "remedies": {
        "mantra": "Surya Gayatri / Aditya Hridaya (BPHS Ch. 3, Shiva Hora, Narada Nadi)",
        "gemstone": "Ruby (Manikya; Kashyapa Hora, Bhrigu Samhita)",
        "deity": "Lord Surya / Vishnu (Kurma Purana, Vamana Purana)",
        "fast": "Sunday Fast (Ravivar Vrat; Shiva Hora)",
        "donation": "Wheat/Copper/Gold (Anna/Tamra/Suvarna Dana; Bhrigu Samhita, Agastya Nadi)",
        "ritual": "Surya Arghya (Water Offering at Sunrise; Shiva Hora, Kurma Purana)",
    },
    "myths_puranic_stories": "Surya as Son of Aditi/Kashyapa (Kurma Purana), Chariot with 7 Horses (Vamana Purana), Father of Karna (Vyasa Nadi), Curse on Hanuman (Valmiki Nadi), etc.",
    "karmic_patterns": "Strong Sun: Past Life Leadership/King (Pitru Karma; Bhrigu Nadi, Agastya Nadi), Weak: Ego Lessons (Ahankara Shiksha; Durvasa Nadi, Kakabhushundi Nadi)",
    "nadi_insights": "Sun in 1st: Self-Made (Atma Nirmit; Bhrigu Nadi), With Rahu: Eclipse Karma (Grahan Dosha; Garga Nadi), Paternal Curse (Pitru Shap; Pulastya Nadi)",
}

HEADER = """\"\"\"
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
\"\"\""""

TEMP_DIR = ROOT / "astrology" / "knowledge" / "temp_planets"
TARGET_FILE = ROOT / "astrology" / "knowledge" / "planets.py"


def merge_batches():
    planets_data = {"Sun": SUN_DATA}

    # Read Batch 1 (Moon, Mars)
    with open(os.path.join(TEMP_DIR, "batch_1.json")) as f:
        planets_data.update(json.load(f))

    # Read Batch 2 (Mercury, Jupiter, Venus)
    with open(os.path.join(TEMP_DIR, "batch_2.json")) as f:
        planets_data.update(json.load(f))

    # Read Batch 3 (Saturn, Rahu, Ketu)
    with open(os.path.join(TEMP_DIR, "batch_3.json")) as f:
        planets_data.update(json.load(f))

    # Read Batch 4 (Upagrahas - needs to be under "Upagrahas" key)
    with open(os.path.join(TEMP_DIR, "batch_4.json")) as f:
        # Check if "Upagrahas" key exists in batch, if not, assume the whole file is upagrahas
        # Our batch_4.json was written as { "Upagrahas": { ... } }
        planets_data.update(json.load(f))

    return planets_data


def generate_file(data):
    # Use json.dumps formatting but we need to prepend the header
    content = f"{HEADER}\n\nPLANETS = {json.dumps(data, indent=4)}"
    with open(TARGET_FILE, "w") as f:
        f.write(content)


if __name__ == "__main__":
    merged = merge_batches()
    generate_file(merged)
