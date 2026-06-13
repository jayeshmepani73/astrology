from pathlib import Path
import math

ROOT = Path(__file__).resolve().parents[3]

# We need to load kb_nakshatras.py and nakshatras.py
# kb_nakshatras.py depends on 'math'


def load_kb_nakshatras():
    with open(
        ROOT / "astrology" / "knowledge" / "researchs" / "chatgpt" / "kb_nakshatras.py"
    ) as f:
        content = f.read()
        g_vars = {"math": math}
        exec(content, g_vars)
        return g_vars["NAKSHATRAS_BY_INDEX_1"]


def load_existing_nakshatras():
    with open(
        ROOT / "astrology" / "knowledge" / "nakshatras.py"
    ) as f:
        content = f.read()
        g_vars = {}
        exec(content, g_vars)
        return g_vars["NAKSHATRAS"]


def merge_nakshatras():
    kb = load_kb_nakshatras()
    existing = load_existing_nakshatras()

    for i in range(1, 28):
        if i not in existing:
            continue  # Should be 27
        e_nak = existing[i]
        k_nak = kb[i]

        # Merge structured data
        e_nak["span_deg"] = k_nak["span_deg"]
        e_nak["padas"] = k_nak["padas"]
        e_nak["vimshottari_lord"] = k_nak.get("vimshottari_lord")
        e_nak["vimshottari_years"] = k_nak.get("vimshottari_years")
        e_nak["bphs_source"] = k_nak.get("source")

        # Name enrichment
        e_nak["name_sa"] = k_nak.get("name_sa")

    return existing


if __name__ == "__main__":
    merged = merge_nakshatras()

    # Generate the file content
    output = '"""\nAstrological Knowledge Base - Nakshatras (Lunar Mansions)\nSources: \n- BPHS (Brihat Parashara Hora Shastra)\n- Taittiriya Brahmana (Deities & Symbols)\n- Sage-Attributed Nadi Texts (Karmic & Physical attributes)\n- Phaladeepika (Nakshatra Effects)\n\nThis file contains an extremely detailed knowledge base for the 27 Nakshatras, \nincluding their deities, planetary rulers, symbols, classifications, \nand deep psychological/karmic patterns.\n"""\n\n'

    output += "NAKSHATRAS = {\n"
    for i in range(1, 28):
        output += f"    {i}: " + repr(merged[i]) + ",\n"
    output += "}\n"

    with open(
        ROOT / "astrology" / "knowledge" / "nakshatras.py", "w"
    ) as f:
        f.write(output)
