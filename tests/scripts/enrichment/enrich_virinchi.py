
import json

def enrich_virinchi():
    path = 'tests/data/yogas_merged_comprehensive.json'
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    target_name = "Virinchi Yoga"
    found = False
    
    for yoga in data['yogas']:
        if yoga['name'] == target_name:
            found = True
            
            # RICH BPHS CONTENT
            yoga['rule'] = "Jupiter in Kendra/Trikona AND Saturn in Kendra/Trikona AND 5th Lord in Kendra/Trikona. All three conditions must be met."
            
            yoga['description'] = (
                "Virinchi Yoga is a supreme spiritual and intellectual yoga described in BPHS (Chapter 36, Trimurti Yogas), named after 'Virinchi', an epithet of Lord Brahma the Creator. "
                "It represents the embodiment of creative intelligence, vedic wisdom, and spiritual authority. "
                "**Formation Logic**: This yoga requires the simultaneous strength of three specific factors in auspicious houses (Kendras: 1, 4, 7, 10 or Trikonas: 1, 5, 9): "
                "(1) **Jupiter**: The indicator of divine wisdom, expansion, and traditional knowledge. "
                "(2) **Saturn**: The indicator of discipline, detachment, deep philosophy, and longevity. "
                "(3) **5th Lord**: The ruler of intelligence (Buddhi), poorvapunya (past merit), and creative power. "
                "When these three forces combine in angles or trines, they create a personality capable of grasping supreme truth (Brahma Gnyana). "
                "**Effects per BPHS**: The native becomes fully absorbed in the knowledge of the Ultimate (Brahma Gnyana); possesses exceptional intelligence and scholarly wisdom; "
                "commands respect from rulers and pure-hearted people; attains control over the senses (Jitendriya); lives a long and purposeful life; "
                "often becomes a Guru or teacher with many loyal disciples; and upholds righteous principles (Dharma) with strictly ethical conduct. "
                "**Context**: As part of the Trimurti Yogas (Hari, Hara, Virinchi), this specifically connects the soul to the 'Creation' aspect—the ability to generate knowledge, understanding, and systems of thought. "
                "It differs from Hari (Preservation/Mercy) and Hara (Destruction/Transformation) by focusing on Pure Knowledge and Creation."
            )
            
            yoga['cancellation_rules'] = [
                "If any of the three key planets (Jupiter, Saturn, 5th Lord) are combust, debilitated (without cancellation), or heavily afflicted by nodes (Rahu/Ketu), the yoga's full spiritual potency is reduced.",
                "Placement in Dusthanas (6, 8, 12) for any of the three participants breaks the primary formation (since rule requires Kendra/Trikona)."
            ]
            
            yoga['strength_conditions'] = [
                "Strongest if planets are in their own, exalted, or Moolatrikona signs while being in Kendra/Trikona.",
                "Connection (conjunction/aspect) between the involved planets enhances the coherence of the effects (e.g., Jupiter conjunct 5th Lord).",
                "Participation of the Lagna Lord strengthens the personal applicability of the yoga."
            ]
            
            print(f"Enriched {target_name} successfully.")
            break
            
    if found:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    else:
        print(f"Error: {target_name} not found.")

if __name__ == "__main__":
    enrich_virinchi()
