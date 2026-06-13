from pathlib import Path
import datetime

ROOT = Path(__file__).resolve().parents[3]
import json


def remediate_metadata_enrichment_phase22():
    filepath = ROOT / "tests" / "data" / "yogas_merged_comprehensive.json"

    with open(filepath) as f:
        data = json.load(f)

    # Define the new Metadata Block
    text_metadata = {
        "Bhrigu Nandi Nadi": {
            "author": "Sage Bhrigu (Trans. R.G. Rao)",
            "structure": [
                {"part": "1", "title": "Karakatwas (Significations of Planets/Signs)"},
                {
                    "part": "2",
                    "title": "Combination of Two Planets (Two Planet Combinations)",
                },
                {
                    "part": "3",
                    "title": "Combination of Three Planets (Three Planet Combinations)",
                },
                {
                    "part": "4",
                    "title": "Combination of Four Planets (Four Planet Combinations)",
                },
                {"part": "5", "title": "Timing of Events (Transit & Gochara)"},
            ],
            "note": "Citations like 'Part II' refer to the 'Combination of Two Planets' section.",
        },
        "Brihat Parashara Hora Shastra": {
            "author": "Sage Parashara",
            "version_note": "Based on standard translations (R. Santhanam/G.C. Sharma)",
            "key_chapters": [
                {"chapter": "3", "title": "Planetary Characters"},
                {"chapter": "13", "title": "Effects of First House (Tanubhava Phala)"},
                {"chapter": "34", "title": "Yoga Karakadhyaya (Functional Nature)"},
                {"chapter": "35", "title": "Nabhasa Yogas"},
                {"chapter": "36", "title": "Many Other Yogas (Named/Special Yogas)"},
                {"chapter": "37", "title": "Chandra Yogas (Lunar Combinations)"},
                {"chapter": "38", "title": "Surya Yogas (Solar Combinations)"},
                {"chapter": "41", "title": "Raja Yogas"},
                {"chapter": "42", "title": "Rajaambandha Yogas"},
                {
                    "chapter": "75",
                    "title": "Dasha Phala (Source for Panchamahapurusha in context)",
                },
            ],
        },
        "Jaimini Sutras": {
            "author": "Sage Jaimini",
            "structure_overview": "4 Adhyayas (Chapters), each divided into 4 Padas (Quarters).",
            "key_sections": [
                {
                    "section": "Adhyaya 1, Pada 1",
                    "topics": "Aspects (Drishti), Argalas, Chara Karakas",
                },
                {
                    "section": "Adhyaya 1, Pada 2",
                    "topics": "Karakamsa Lagnas, Arudha Lagna",
                },
                {
                    "section": "Adhyaya 1, Pada 3",
                    "topics": "Rajayogas (AK-AmK connection), Upapada",
                },
                {"section": "Adhyaya 1, Pada 4", "topics": "Upapada Results, Children"},
            ],
        },
        "Phaladeepika": {
            "author": "Mantreswara",
            "key_chapters": [
                {
                    "chapter": "6",
                    "title": "Yogas and their Effects (Source for Vipareeta, Garuda, Saraswati)",
                },
                {"chapter": "7", "title": "Maharaja Yogas (Neechabhanga, etc.)"},
            ],
        },
        "Garga Hora": {
            "author": "Sage Garga",
            "structure": "Collection of Sutras/Principles",
            "reference": "75 Key Principles from Garga Hora Shastra / Garga Sutras",
        },
    }

    # Insert keys at top level
    # We want it to be near the top if possible, but dict usually unordered or end.
    # Python 3.7+ preserves insertion order. We can reconstruct dict.

    new_data = {
        "metadata_version": "1.0",
        "last_updated": datetime.datetime.now().isoformat(),
        "description": "Comprehensive Vedic Yoga Database with Structural Text Metadata",
        "text_metadata": text_metadata,
        "yogas": data["yogas"],
    }

    with open(filepath, "w") as f:
        json.dump(new_data, f, indent=2)

    print("\nPhase 22: Metadata Enrichment Complete.")
    print(f"Added structural metadata for: {list(text_metadata.keys())}")


if __name__ == "__main__":
    remediate_metadata_enrichment_phase22()
