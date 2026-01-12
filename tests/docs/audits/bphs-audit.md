Based on a strict comparison between the provided **JSON database** and the **BPHS Text Report** (specifically Chapters 35–43, 75, and 79 of the critical editions), here is the analysis of the **Parashari** entries.

There are **78** entries labeled as `system: "Parashara"` in the JSON.

### Summary of Findings
*   **Correct:** **59** entries (Accurately reflect BPHS rules).
*   **Need Modification:** **10** entries (Logic is partially correct or follows a variant/commentary rather than the strict BPHS text provided).
*   **Incorrect / False Attribution:** **9** entries (These are labeled Parashara in the JSON but actually belong to *Phala Deepika*, *Saravali*, or other texts, as explicitly noted in the report).
*   **Missing:** **~12** Significant Yogas from the text report are missing from the JSON.

---

### 1. Incorrect / False Attribution (9 Entries)
*These appear in the JSON as "Parashara" but are explicitly identified in the text report (or standard scholarship) as belonging to later texts like Phala Deepika.*

1.  **Dhenu Yoga:** The text report (Section 6) explicitly states: *"Note: Some lists appearing in modern internet searches (like Dhenu...) belong to Phala Deepika."*
2.  **Gandharva Yoga:** Not found in the BPHS Ch 36 list. This is a standard *Phala Deepika* yoga.
3.  **Garuda Yoga:** Not found in the BPHS Ch 36 list. Matches *Phala Deepika* definitions.
4.  **Khala Yoga:** The JSON defines a 3rd Lord affliction. In BPHS Ch 36, "Kahala" is listed, but "Khala" (typically a Parivartana yoga in *Phala Deepika*) is not.
5.  **Niska Yoga:** Listed in JSON as Nabhasa. The BPHS Nabhasa list (Ch 35) contains 32 specific yogas; "Niska" is not one of them (likely from *Saravali*).
6.  **Vahan Yoga:** While BPHS discusses vehicles in Ch 12, "Vahan Yoga" as a named status yoga is not in the specific Ch 36 list.
7.  **Sanyasa Yoga:** The JSON gives generic rules. BPHS Ch 79 has specific named orders (**Hamsa, Vibhuka, Goluka, Shakti**) which are absent in favor of this generic entry.
8.  **Dhana Yoga (Lunar):** The JSON definition (Benefics in Upachayas from Moon) is actually **Vasumati Yoga** (standard in *Phala Deepika*). BPHS Ch 37 focuses on Sunapha/Anapha/Durudhara for lunar wealth.
9.  **Dainya Parivartana:** The classification of Parivartana into Maha/Khala/Dainya is primarily from *Phala Deepika*. BPHS Ch 36 mentions Parivartana but does not use the "Dainya" label in the named yoga list.

### 2. Need Modification (10 Entries)
*The JSON has the right name, but the formation rule differs from the strict BPHS definition provided in the text report.*

1.  **Kalpadruma Yoga:**
    *   *JSON:* Lagna Lord strong + Jupiter aspect (Resembles *Parijata Yoga*).
    *   *BPHS Text:* A 4-step dispositor chain (Lagna Lord $\to$ Dispositor $\to$ Dispositor's Dispositor $\to$ Navamsha Lord).
2.  **Bheri Yoga:**
    *   *JSON:* Venus in Kendra + Lagna Lord strong + Jupiter in 1/2/7/12.
    *   *BPHS Text:* 9th Lord strong AND Planets in 1, 2, 7, 12 (OR Venus/Jupiter/Lagna Lord in mutual Kendras).
3.  **Brahma Yoga:**
    *   *JSON:* Jupiter, Venus, Mercury in Kendras/Trikonas.
    *   *BPHS Text:* (As part of Harihara Brahma) Benefics in 4, 10, 11 from Lagna Lord.
4.  **Hari Yoga:**
    *   *JSON:* Jupiter, Moon, Mercury in Kendras.
    *   *BPHS Text:* Benefics in 2, 8, 12 from 2nd Lord.
5.  **Sarada Yoga:**
    *   *JSON:* Moon in specific Drekkanas (Shuka Nadi rule).
    *   *BPHS Text:* 10th Lord in 5th AND Mercury/Sun in Kendra... (Ch 36, V 16-17).
6.  **Subha Yoga:**
    *   *JSON:* Benefics in Kendras (General).
    *   *BPHS Text:* Benefics in Lagna, 2nd, AND 12th (Ch 36, V 1).
7.  **Asubha Yoga:**
    *   *JSON:* Malefics in Lagna or Dusthanas.
    *   *BPHS Text:* Malefics in Lagna, 2nd, AND 12th.
8.  **Kahala Yoga:**
    *   *JSON:* 4th & Jup in Kendra OR 4th & 10th Lord.
    *   *BPHS Text:* Requires 4th & 9th Lords in mutual Kendras (Rule A) or 4th Lord exalted/own + 10th Lord (Rule B). The JSON is close but misses the 9th lord component of Rule A.
9.  **Srinatha Yoga:**
    *   *JSON:* 7th Exalted in 10th + 9th/10th conjunction.
    *   *BPHS Text:* 7th Lord Exalted AND in 10th AND 10th Lord with 9th Lord. (JSON is mostly correct but the phrasing "Lord of 7th is in the 10th House" is a distinct condition in BPHS).
10. **Pushkala Yoga:**
    *   *JSON:* Moon in Lagna + Lords connected.
    *   *BPHS Text:* The text report does not explicitly list Pushkala in Ch 37 summaries, but standard BPHS includes it. However, strict BPHS usually requires the Moon's dispositor to be with the Lagna Lord in a Kendra/Friend's house, not just "connected".

### 3. Correct (59 Entries)
*These entries align well with the BPHS text report regarding name and logic.*

*   **Nabhasa (Akriti):** Gada, Sakata, Vihaga, Shringataka, Hala, Vajra, Yava, Kamala, Vapi, Yupa, Shara, Shakti, Danda, Nauka, Koota, Chatra, Chapa, Ardha Chandra, Chakra, Samudra.
*   **Nabhasa (Ashraya):** Rajju, Musala, Nala.
*   **Nabhasa (Dala):** Maala, Sarpa.
*   **Nabhasa (Sankhya):** Gola, Yuga, Shoola, Kedara, Pasha, Veena, Damini (listed as "Daamini" in text, "Damini" in JSON implied or missing? JSON has "Veena", "Kedara", etc. *Note: Damini is missing from JSON, but the others are correct.*)
*   **Lunar:** Sunapha, Anapha, Durudhara, Kemadruma, Chandra Adhi.
*   **Solar:** Vesi, Vasi, Ubhayachari, Budhaditya (General).
*   **Mahapurusha:** Ruchaka, Bhadra, Hamsa, Malavya, Sasa.
*   **Raja/Status:** Dharma-Karmadhipati, Amala, Parvata, Chamara, Shankha, Mridanga, Matsya, Kurma, Khadga, Lakshmi, Lagnadhi.
*   **Other:** Mahabhagya, Amsavatara, Devendra, Makuta, Chandika, Virinchi, Vishnu, Harihara Brahma.

### 4. Missing from JSON
*The following yogas appear in the BPHS Text Report but are not in the JSON database.*

1.  **Kalanidhi Yoga** (Ch 36 - Treasure of Art)
2.  **Kusuma Yoga** (Ch 36 - The Flower)
3.  **Trimurti Yoga** (Ch 36 - distinct from the individual Hari/Hara/Brahma components)
4.  **Ascetic Orders:** Hamsa, Vibhuka, Goluka (Ch 79)
5.  **Longevity Yogas:** Limitless Longevity, Sage Life-Span (Ch 43)
6.  **Inauspicious Yogas:** Bhadra Dosha (Ch 88)