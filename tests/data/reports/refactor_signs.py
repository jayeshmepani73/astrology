import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
import os

TEMP_DIR = ROOT / "astrology" / "knowledge" / "temp_signs"
TARGET_FILE = ROOT / "astrology" / "knowledge" / "signs.py"

HEADER = """\"\"\"
Astrological Knowledge Base - Zodiac Signs (Rashis)
Sources:
A. Horā / Phalita (Predictive Astrology)
- Bṛhat Parāśara Horā Śāstra (BPHS) — Maharṣi Parāśara. Chapters 4 (Rashi Svarupa), 8 (Rashi Drishti), 46-52 (Dashas).
- Jaimini Upadeśa Sūtras — Maharṣi Jaimini. Chapter 1 (Rashi Aspects, Argalas, Chara Dasha).
- Garga Horā — Maharṣi Garga. Rashi attributes, professions, and planetary interactions.
- Bhṛgu Saṁhitā — Maharṣi Bhṛgu. Rashi permutations and nature.
- Vasiṣṭha Saṁhitā — Maharṣi Vasiṣṭha. Rashi descriptions and military/leadership significations.
- Vyāsa Horā — Maharṣi Vyāsa. Rashi effects on destiny.
- Śuka Jātaka — Śukadeva. Artistic and sensory attributes of signs.
- Kāśyapa Horā — Maharṣi Kāśyapa. Ayurvedic doshas and physical forms of signs.
- Atri Horā — Maharṣi Atri. Psychological and spiritual profiles of signs.
- Śaunaka Horā — Maharṣi Śaunaka. Social structures and caste mappings of signs.
- Chyavana Horā — Maharṣi Chyavana.
- Bharadvāja Horā — Maharṣi Bharadvāja.
- Devala Horā — Ṛṣi Devala.
- Lomaśa Saṁhitā — Ṛṣi Lomaśa. Longevity and health aspects of signs.
- Brihaspati Horā — Bṛhaspati. Wisdom and expansion related to signs.
- Shukra Horā — Śukrācārya. Beauty, passion, and relationships in signs.
- Śiva Horā — Lord Śiva. Spiritual liberation paths through signs.
- Aśva Śāstra — Maharṣi Śālihotra. Physical build and animal associations.
- Śakuna Śāstra — Omens related to directions and signs.
- Kūrma Purāṇa — Geographic and spiritual correlations.
- Vāmana Purāṇa — Avatars associated with signs.

B. Nāḍī Literature (Palm-Leaf Traditions)
- Agastya Nāḍī — Maharṣi Agastya. Past life karma and medical indicators.
- Aṅgirasa Nāḍī — Maharṣi Aṅgirasa. Intellectual patterns.
- Atri Nāḍī — Maharṣi Atri. Soul lessons.
- Bharadvāja Nāḍī — Maharṣi Bharadvāja. Professional destiny.
- Bhṛgu Nāḍī — Maharṣi Bhṛgu. Detailed life events and timing.
- Bhārgava Nāḍī — Maharṣi Bhārgava. Family karma.
- Gautama Nāḍī — Maharṣi Gautama. Dharmic paths.
- Jamadagni Nāḍī — Maharṣi Jamadagni. Transformations and crises.
- Kākabhuśuṇḍi Nāḍī — Kākabhuśuṇḍi. Reincarnation cycles.
- Kauśika Nāḍī — Maharṣi Kauśika.
- Viśvāmitra Nāḍī — Maharṣi Viśvāmitra.
- Kratu Nāḍī — Maharṣi Kratu.
- Pulastya Nāḍī — Maharṣi Pulastya.
- Śuka Nāḍī — Maharṣi Śuka.
- Vālmīki Nāḍī — Maharṣi Vālmīki.
- Vasiṣṭha Nāḍī — Maharṣi Vasiṣṭha.
- Vyāsa Nāḍī — Maharṣi Vyāsa.
- Kāśyapa Nāḍī — Maharṣi Kāśyapa. Health and diseases.
- Saptarṣi Nāḍī — The Seven Sages.
- Nārada Nāḍī — Devarṣi Nārada. Devotion and arts.
- Mārkaṇḍeya Nāḍī — Maharṣi Mārkaṇḍeya. Longevity.
- Kapila Nāḍī — Maharṣi Kapila. Philosophy.
- Garga Nāḍī — Maharṣi Garga. Leaf traditions and thumb impressions.
- Parāśara Nāḍī — Maharṣi Parāśara.
- Arundhatī Nāḍī — Arundhatī. Female horoscopy and relationships.
- Durvāsā Nāḍī — Durvāsā Muni. Anger, curses, and blessings.

This file contains an extremely detailed knowledge base for the 12 Zodiac Signs.
\"\"\""""


def merge_batches():
    signs_data = {}

    # Read Batch 1 (Aries - Cancer)
    with open(os.path.join(TEMP_DIR, "batch_1.json")) as f:
        signs_data.update(json.load(f))

    # Read Batch 2 (Leo - Scorpio)
    with open(os.path.join(TEMP_DIR, "batch_2.json")) as f:
        signs_data.update(json.load(f))

    # Read Batch 3 (Sagittarius - Pisces)
    with open(os.path.join(TEMP_DIR, "batch_3.json")) as f:
        signs_data.update(json.load(f))

    # Sort keys to ensure 0-11 order (keys in JSON are str, convert to int for sorting then back to check)
    sorted_signs = {k: signs_data[k] for k in sorted(signs_data, key=lambda x: int(x))}

    # Convert string keys back to integers for Python dictionary if needed,
    # but JSON keys are always strings. The template provided by user had integer keys.
    # In Python code, we want integer keys: 0: {...}, 1: {...}
    final_data = {int(k): v for k, v in sorted_signs.items()}

    return final_data


def generate_file(data):
    content = f"{HEADER}\n\nZODIAC_SIGNS = {json.dumps(data, indent=4)}"
    with open(TARGET_FILE, "w") as f:
        f.write(content)


if __name__ == "__main__":
    merged = merge_batches()
    generate_file(merged)
