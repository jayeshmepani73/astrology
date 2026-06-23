import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
import os

TEMP_DIR = ROOT / "astrology" / "knowledge" / "temp_houses"
TARGET_FILE = ROOT / "astrology" / "knowledge" / "houses.py"

HEADER = """\"\"\"
Astrological Knowledge Base - Houses (Bhavas)
Sources:
A. Horā / Phalita (Predictive Astrology)
- Bṛhat Parāśara Horā Śāstra (BPHS) — Maharṣi Parāśara. Chapters 11-23 (Bhava Phala), 13 (Judgement of Bhavas).
- Jaimini Upadeśa Sūtras — Maharṣi Jaimini. Chapter 1 (Bhava Arudhas, Argala).
- Garga Horā — Maharṣi Garga. Bhava Karakas and effects.
- Bhṛgu Saṁhitā — Maharṣi Bhṛgu. Karmic implications of Bhavas.
- Vasiṣṭha Saṁhitā — Maharṣi Vasiṣṭha.
- Vyāsa Horā — Maharṣi Vyāsa.
- Śuka Jātaka — Śukadeva.
- Kāśyapa Horā — Maharṣi Kāśyapa. Medical astrology and Bhavas.
- Atri Horā — Maharṣi Atri. Psychology of Bhavas.
- Śaunaka Horā — Maharṣi Śaunaka.
- Chyavana Horā — Maharṣi Chyavana.
- Bharadvāja Horā — Maharṣi Bharadvāja.
- Devala Horā — Ṛṣi Devala.
- Lomaśa Saṁhitā — Ṛṣi Lomaśa.
- Brihaspati Horā — Bṛhaspati.
- Shukra Horā — Śukrācārya.
- Śiva Horā — Lord Śiva. Spiritual dimensions of Bhavas.
- Aśva Śāstra — Maharṣi Śālihotra.
- Śakuna Śāstra — Omens.
- Kūrma Purāṇa — Geographic correlations.
- Vāmana Purāṇa.

B. Nāḍī Literature (Palm-Leaf Traditions)
- Agastya Nāḍī — Maharṣi Agastya. Health and past life indications of Bhavas.
- Aṅgirasa Nāḍī — Maharṣi Aṅgirasa. Intellectual aspects.
- Atri Nāḍī — Maharṣi Atri. Self-realization.
- Bharadvāja Nāḍī — Maharṣi Bharadvāja. Profession.
- Bhṛgu Nāḍī — Maharṣi Bhṛgu. Timing of events via transits over Bhavas.
- Bhārgava Nāḍī — Maharṣi Bhārgava.
- Gautama Nāḍī — Maharṣi Gautama.
- Jamadagni Nāḍī — Maharṣi Jamadagni.
- Kākabhuśuṇḍi Nāḍī — Kākabhuśuṇḍi.
- Kauśika Nāḍī — Maharṣi Kauśika.
- Viśvāmitra Nāḍī — Maharṣi Viśvāmitra.
- Kratu Nāḍī — Maharṣi Kratu.
- Pulastya Nāḍī — Maharṣi Pulastya.
- Śuka Nāḍī — Maharṣi Śuka.
- Vālmīki Nāḍī — Maharṣi Vālmīki.
- Vasiṣṭha Nāḍī — Maharṣi Vasiṣṭha.
- Vyāsa Nāḍī — Maharṣi Vyāsa.
- Kāśyapa Nāḍī — Maharṣi Kāśyapa.
- Saptarṣi Nāḍī — The Seven Sages.
- Nārada Nāḍī — Devarṣi Nārada. Bhakti and arts.
- Mārkaṇḍeya Nāḍī — Maharṣi Mārkaṇḍeya.
- Kapila Nāḍī — Maharṣi Kapila.
- Garga Nāḍī — Maharṣi Garga.
- Parāśara Nāḍī — Maharṣi Parāśara.
- Arundhatī Nāḍī — Arundhatī.
- Durvāsā Nāḍī — Durvāsā Muni.

This file contains an extremely detailed knowledge base for the 12 Astrological Houses (Bhavas).
\"\"\""""


def merge_batches():
    houses_data = {}

    # Read Batch 1 (Houses 1-6)
    with open(os.path.join(TEMP_DIR, "batch_1.json")) as f:
        houses_data.update(json.load(f))

    # Read Batch 2 (Houses 7-12)
    with open(os.path.join(TEMP_DIR, "batch_2.json")) as f:
        houses_data.update(json.load(f))

    # Python dictionary should strictly be integer keys 1-12
    # The JSON keys are strings "1", "2"... convert to int.
    final_data = {int(k): v for k, v in houses_data.items()}

    # Sort just in case
    final_data = dict(sorted(final_data.items()))

    return final_data


def generate_file(data):
    # Convert back to a representation that resembles the desired python dict structure
    # We use json.dumps for pretty printing but will remove quotes around keys if needed or rely on valid python syntax.
    # Actually, integer keys in JSON dump become strings. We need to write raw python dict.

    content = f"{HEADER}\n\nHOUSES = {{\n"

    for house_num, details in data.items():
        content += f"    {house_num}: {json.dumps(details, indent=8)},\n"

    content += "}"

    # Clean up JSON true/false/null to Python True/False/None if any (though mostly strings here)
    # The current data is mostly strings and lists, so standard JSON is close to Python dict
    # except for boolean/null.

    with open(TARGET_FILE, "w") as f:
        f.write(content)


if __name__ == "__main__":
    merged = merge_batches()
    generate_file(merged)
