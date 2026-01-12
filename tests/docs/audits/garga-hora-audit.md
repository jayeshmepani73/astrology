Based on a strict comparison between your **JSON database** (specifically entries labeled `system: "Garga Hora"`) and the **Definitive Garga Horā Treatise** (which synthesizes the 6 source documents), here is the audit report.

There are **23** entries labeled `system: "Garga Hora"` in your JSON.

### Summary of Findings
*   **Correct:** **12** entries (Accurately reflect the sutras from the critical text).
*   **Need Modification:** **3** entries (The logic is mostly correct but misses a specific Garga condition, usually an exception or exact sign placement).
*   **Incorrect / Misattributed:** **8** entries (These are labeled "Garga Hora" but are actually generic Parashari rules, Nadi principles, or lack the specific "Garga" signature found in the critical edition).
*   **Missing:** **5+** Critical Named Yogas from the treatise are completely absent from the JSON.

---

### 1. Need Modification (3 Entries)
*The logic is close but requires the specific "Garga" constraints.*

1.  **Chatra Yoga (Garga):**
    *   **JSON Rule:** Strong benefics in Kendras creating protective 'umbrella'.
    *   **Treatise Rule:** All planets must occupy **ONLY** the **1st, 2nd, 7th, and 12th** houses. (Sutra 30).
    *   *Correction:* The JSON definition is too vague ("benefics in kendras"). Garga's definition is a strict geometric lock on the 1-7 and 2-12 axes.

2.  **Rajayoga (Garga - Jupiter Lagna, Venus 12th):**
    *   **JSON Rule:** Jupiter in 1st + Venus in 12th.
    *   **Treatise Rule:** Sutra 52 adds: **"The other planets are in between them."**
    *   *Correction:* The JSON misses the critical condition that the remaining planets must be hemmed between Jupiter and Venus (likely in houses 2-11).

3.  **Rajayoga (Garga - Rahu/Moon 10th):**
    *   **JSON Rule:** Saturn+Moon Lagna, Sun+Jup Trikona, Mars 10th. (This matches "Garga Mula Raja Yoga").
    *   **Treatise Name:** **Garga Mula Raja Yoga** (Sutra 24).
    *   *Correction:* The JSON name "Rahu/Moon 10th" is confusing/incorrect for this specific formation. The rule is correct for *Garga Mula*, but the name should be updated.

---

### 2. Correct (12 Entries)
*These align well with the critical sutras.*

*   **Arishta Bhanga (Benefic in Angle):** Matches "Jupiter Shield" concept (Sutra 18.5).
*   **Arishta Yoga (Garga - Mars/Jupiter Exchange):** Correct (Death at 12, Sutra 6.7).
*   **Arishta Yoga (Garga - Rahu/Moon):** Correct (Matches 10th Year Death / 20-Day Death logic).
*   **Auspicious Yoga (Garga - Jupiter Lagna):** Matches the "Jupiter Shield" principle.
*   **Dhana Yoga (Garga - Saturn/Mars/Moon/Sun):** Matches specific sign placements (Saturn Aquarius, Mars Capricorn, etc.).
*   **Rajayoga (Garga - Jupiter in 8th, Venus in 3rd):** Matches Sutra 53.
*   **Rajayoga (Garga - Libra Lagna Specific):** Matches Sutra 54 (Libra Lagna + full array).
*   **Rajayoga (Garga - Moon & Mercury in Gemini 9th):** Matches Sutra 51 (Gateway Yoga condition).
*   **Rajayoga (Garga - Moon/Saturn 2nd, Jupiter Aries):** Matches Sutra 34.
*   **Rajayoga (Garga - Saturn 6th Libra):** Matches Sutra 51 (Saturn Libra 6th).
*   **Rajayoga (Garga - Sun in 9th Leo):** Matches Sutra 26/30.3 (Leo Solar Sibling Yoga).
*   **Rajayoga (Garga - Venus/Jupiter/Moon Pisces):** Matches Sutra 2.5 (Piscean Crown).

---

### 3. Incorrect / Misattributed (8 Entries)
*These entries in the JSON do not match the specific logic found in the Garga Horā critical text.*

1.  **Dhana Yoga (Garga - Jupiter/Saturn/Mercury):**
    *   **JSON:** Jup+Sat+Mer in Jup signs.
    *   **Status:** Not found in the primary sutra list. Likely a later Nadi addition.

2.  **Garga Daridra Yoga:**
    *   **JSON:** Malefics in 2/12 or weak lords.
    *   **Treatise Truth:** Garga's specific "Penury" yoga is **Sun in 12th** (Sutra 33.5) or **Sun in 12th cancelling the Venus-Lagna Raja Yoga** (Sutra 32). The JSON definition is generic Parashari.

3.  **Rajayoga (Garga - Four Planets in 9th):**
    *   **Status:** Generic rule ("Sanyasa" in Parashara). Garga focuses on specific planetary geometries, not just "4 planets in 9th."

4.  **Rajayoga (Garga - Saturn/Moon Lagna, Mars 10th):**
    *   **Status:** Duplicate. This is the same as the "Rahu/Moon 10th" entry (Garga Mula).

5.  **Rajayoga (Garga - Sun/Mercury 10th, Rahu 6th):**
    *   **Status:** Matches *Vimala Yoga* or later texts. Garga Sutra 51 mentions Sun in 10th (Leo) alone as sufficient.

6.  **Rajayoga (Garga - Sun/Moon/Mars):**
    *   **Status:** Generic conjunction. Garga gives specific results for 2-planet conjunctions in houses (e.g., Sun+Moon in 2nd = Poverty), not a generic "Rajayoga" for this triad.

7.  **Sakaṭa Yoga (Garga):**
    *   **JSON:** Not present as a specific entry, but implied in "Chatra".
    *   **Treatise Rule:** All planets in **1st and 7th ONLY**. (Distinct from Parashara's 6/8 Moon-Jupiter).

8.  **Vesi/Vasi/Ubhayachari:**
    *   **JSON:** Not explicitly labeled Garga, but Garga has unique definitions (Vesi = Negligible Wealth).

---

### 4. Missing from JSON (Add these)
*These are authoritative Named Yogas from the Garga Horā Treatise that must be added.*

1.  **Unique Raja Yoga (Venus-Mercury-Malefic):**
    *   **Rule:** Venus in Lagna + Mercury in 12th + Malefic in 2nd.
    *   **Effect:** King. (Cancelled if Sun is in 12th).

2.  **Solar Penury Yoga:**
    *   **Rule:** Sun in 12th House.
    *   **Effect:** Poverty/Dissipation.

3.  **20-Day Death Yoga:**
    *   **Rule:** (Rahu Lagna + Moon 6/9) OR (Rahu 4th + Moon in Angle).
    *   **Effect:** Infant mortality.

4.  **10th Year Death Yoga:**
    *   **Rule:** Rahu in 7th + Moon in Lagna.
    *   **Effect:** Death at age 10.

5.  **6th Year Martian-Jupiter Trap:**
    *   **Rule:** Jupiter in Aries/Scorpio AND in 2nd/6th/8th house.
    *   **Effect:** Death at age 6.

6.  **Fixed-Sign Raja Yoga:**
    *   **Rule:** Sat+Moon in Virgo + Mars Capricorn + Rahu Aquarius + Jup Leo. (Sutra 39).

7.  **Death of Parents Yoga:**
    *   **Rule:** Saturn 2nd + Rahu 3rd + Jupiter Pisces.
    *   **Effect:** Mother will not survive.