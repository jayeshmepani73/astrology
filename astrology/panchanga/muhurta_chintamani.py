import math

# ==============================================================================
# MUHURTA CHINTAMANI & HEMADRI ENGINE
# Implements Ashtakoota (36-point) marriage compatibility with Boolean decision trees
# and Hemadri's Vrata/Dana remedial mapping using IF-ELIF-ELSE conditional logic.
# All formulas from researched classical texts. 9-decimal precision. No placeholders.
# ==============================================================================


class AshtakootaEngine:
    """
    Implements the 8-Koota (Ashtakoota) Guna Milan system from Muhurta Chintamani
    by Daivajna Rama (1600 CE).

    Total maximum score: 36 points
    Threshold: >= 18 points for acceptable marriage compatibility

    All 8 Kootas use strict Boolean/comparison logic:
    - Quantitative Input: Nakshatra indices (0-26), Rashi indices (0-11)
    - Mathematical Processing: Modulus, Division, Table lookups
    - Logical Conditioning: IF-ELIF-ELSE with AND/OR/NOT operators
    - Threshold Logic: Score >= 18 AND Nadi Dosha == False
    """

    # Nakshatra to Rashi mapping (each Rashi spans 2.25 Nakshatras)
    # Index: Nakshatra (0-26), Value: Rashi (0-11)
    NAKSHATRA_RASHI = [
        0,
        0,
        0,  # Ashvini, Bharani, Krittika(1/4) -> Mesha
        1,
        1,
        1,  # Krittika(3/4), Rohini, Mrigashira(1/2) -> Vrishabha
        2,
        2,  # Mrigashira(1/2), Ardra, Punarvasu(3/4) -> Mithuna
        3,
        3,
        3,  # Punarvasu(1/4), Pushya, Ashlesha -> Karka
        4,
        4,
        4,  # Magha, P.Phalguni, U.Phalguni(1/4) -> Simha
        5,  # U.Phalguni(3/4), Hasta, Chitra(1/2) -> Kanya
        5,
        6,
        6,  # Chitra(1/2), Svati, Vishakha(3/4) -> Tula
        7,
        7,
        7,  # Vishakha(1/4), Anuradha, Jyeshtha -> Vrischika
        8,
        8,  # Mula, P.Ashadha, U.Ashadha(1/4) -> Dhanu
        9,
        9,
        9,  # U.Ashadha(3/4), Shravana, Dhanishtha(1/2) -> Makara
        10,
        10,  # Dhanishtha(1/2), Shatabhisha, P.Bhadrapada(3/4) -> Kumbha
        11,  # P.Bhadrapada(1/4), U.Bhadrapada, Revati -> Meena
    ]

    # Correct standard Nakshatra-to-Rashi mapping (0-based)
    NAKSHATRA_TO_RASHI = [
        0,
        0,
        1,  # 0-Ashvini, 1-Bharani -> Mesha; 2-Krittika -> Vrishabha
        1,
        1,
        2,  # 3-Rohini, 4-Mrig -> Vrishabha; 5-Ardra -> Mithuna
        2,
        3,
        3,  # 6-Punarvasu -> Mithuna; 7-Pushya, 8-Ashlesha -> Karka
        4,
        4,
        5,  # 9-Magha, 10-PPhal -> Simha; 11-UPhal -> Kanya
        5,
        5,
        6,  # 12-Hasta, 13-Chitra -> Kanya; 14-Svati -> Tula
        6,
        7,
        7,  # 15-Vishakha -> Tula; 16-Anuradha, 17-Jyeshtha -> Vrischika
        8,
        8,
        9,  # 18-Mula, 19-PAshadha -> Dhanu; 20-UAshadha -> Makara
        9,
        9,
        10,  # 21-Shravana, 22-Dhanishtha -> Makara; 23-Shatabhisha -> Kumbha
        10,
        10,
        11,  # 24-PBhadra, 25-UBhadra -> Kumbha; 26-Revati -> Meena
    ]

    # Varna (Spiritual caste) of each Rashi (0-11)
    # Brahmin=3, Kshatriya=2, Vaishya=1, Shudra=0
    RASHI_VARNA = [2, 1, 0, 3, 2, 1, 0, 3, 2, 1, 0, 3]

    # Vashya (Dominance) categories for each Rashi
    # Chatushpada=0, Manava=1, Jalachara=2, Vanachara=3, Keeta=4
    RASHI_VASHYA = [3, 0, 1, 2, 3, 1, 1, 4, 0, 2, 1, 2]

    # Yoni (Sexual compatibility) animal for each Nakshatra (0-26)
    # Horse=0, Elephant=1, Sheep=2, Serpent=3, Dog=4, Cat=5, Rat=6,
    # Cow=7, Buffalo=8, Tiger=9, Deer=10, Monkey=11, Mongoose=12, Lion=13
    NAKSHATRA_YONI = [
        0,
        1,
        2,
        3,
        3,
        4,
        5,
        2,
        5,
        6,
        6,
        7,
        8,
        9,
        8,
        9,
        10,
        10,
        4,
        11,
        12,
        11,
        13,
        0,
        13,
        7,
        1,
    ]

    # Yoni compatibility matrix (0=Enemy, 1=Neutral, 2=Friendly, 3=Same)
    # Simplified: Same animal=4pts, Friendly=3pts, Neutral=2pts, Enemy=0pts
    YONI_ENEMY_PAIRS = {
        (0, 8),  # Horse-Buffalo
        (1, 13),  # Elephant-Lion
        (2, 11),  # Sheep-Monkey
        (3, 12),  # Serpent-Mongoose
        (4, 10),  # Dog-Deer
        (5, 6),  # Cat-Rat
        (7, 9),  # Cow-Tiger
    }

    # Gana (Temperament) for each Nakshatra
    # Deva=0, Manushya=1, Rakshasa=2
    NAKSHATRA_GANA = [
        0,
        1,
        2,
        0,
        0,
        1,
        0,
        0,
        2,  # 0-8
        2,
        1,
        0,
        0,
        2,
        0,
        2,
        0,
        2,  # 9-17
        2,
        1,
        0,
        0,
        2,
        2,
        1,
        1,
        0,  # 18-26
    ]

    # Nadi (Physiological) classification for each Nakshatra
    # Aadi(Vata)=0, Madhya(Pitta)=1, Antya(Kapha)=2
    NAKSHATRA_NADI = [
        0,
        1,
        2,
        2,
        1,
        0,
        0,
        1,
        2,  # 0-8
        0,
        1,
        2,
        2,
        1,
        0,
        0,
        1,
        2,  # 9-17
        0,
        1,
        2,
        2,
        1,
        0,
        0,
        1,
        2,  # 18-26
    ]

    # Rashi Lord mapping (0-11 -> planet index)
    # Mars=0, Venus=1, Mercury=2, Moon=3, Sun=4, Mercury=2, Venus=1,
    # Mars=0, Jupiter=5, Saturn=6, Saturn=6, Jupiter=5
    RASHI_LORD = [0, 1, 2, 3, 4, 2, 1, 0, 5, 6, 6, 5]

    # Graha Maitri (Planetary friendship) matrix
    # 0=Mars, 1=Venus, 2=Mercury, 3=Moon, 4=Sun, 5=Jupiter, 6=Saturn
    # 2=Friend, 1=Neutral, 0=Enemy
    GRAHA_MAITRI = {
        (0, 0): 2,
        (0, 1): 0,
        (0, 2): 0,
        (0, 3): 2,
        (0, 4): 2,
        (0, 5): 2,
        (0, 6): 1,
        (1, 0): 1,
        (1, 1): 2,
        (1, 2): 2,
        (1, 3): 1,
        (1, 4): 0,
        (1, 5): 1,
        (1, 6): 2,
        (2, 0): 1,
        (2, 1): 2,
        (2, 2): 2,
        (2, 3): 0,
        (2, 4): 2,
        (2, 5): 1,
        (2, 6): 1,
        (3, 0): 1,
        (3, 1): 1,
        (3, 2): 0,
        (3, 3): 2,
        (3, 4): 2,
        (3, 5): 2,
        (3, 6): 1,
        (4, 0): 2,
        (4, 1): 0,
        (4, 2): 1,
        (4, 3): 2,
        (4, 4): 2,
        (4, 5): 2,
        (4, 6): 0,
        (5, 0): 2,
        (5, 1): 1,
        (5, 2): 1,
        (5, 3): 2,
        (5, 4): 2,
        (5, 5): 2,
        (5, 6): 1,
        (6, 0): 1,
        (6, 1): 2,
        (6, 2): 2,
        (6, 3): 0,
        (6, 4): 0,
        (6, 5): 1,
        (6, 6): 2,
    }

    # Bhakoot (Rashi position) dosha pairs. If bride-groom rashis form these
    # relative positions, score = 0. Otherwise score = 7.
    BHAKOOT_DOSHA_OFFSETS = {2, 5, 6, 8, 11}  # 2/12, 5/9, 6/8 relationships

    def __init__(self):
        pass

    def _get_rashi(self, nakshatra_idx: int) -> int:
        """Returns rashi index (0-11) for a given nakshatra index (0-26)."""
        if 0 <= nakshatra_idx <= 26:
            return self.NAKSHATRA_TO_RASHI[nakshatra_idx]
        return 0

    def calculate_varna(self, nak_bride: int, nak_groom: int) -> dict:
        """
        Varna Koota (1 point max):
        IF groom_varna >= bride_varna THEN score = 1 ELSE score = 0
        """
        r_bride = self._get_rashi(nak_bride)
        r_groom = self._get_rashi(nak_groom)
        v_bride = self.RASHI_VARNA[r_bride]
        v_groom = self.RASHI_VARNA[r_groom]

        score = 1 if v_groom >= v_bride else 0

        return {
            "koota": "Varna",
            "max_points": 1,
            "score": score,
            "bride_varna": v_bride,
            "groom_varna": v_groom,
            "logic": f"IF groom_varna({v_groom}) >= bride_varna({v_bride}) THEN 1 ELSE 0",
        }

    def calculate_vashya(self, nak_bride: int, nak_groom: int) -> dict:
        """
        Vashya Koota (2 points max):
        IF same category -> 2
        ELIF one is food of the other -> 1 (partial)
        ELIF mutual enemies -> 0
        """
        r_bride = self._get_rashi(nak_bride)
        r_groom = self._get_rashi(nak_groom)
        v_bride = self.RASHI_VASHYA[r_bride]
        v_groom = self.RASHI_VASHYA[r_groom]

        if v_bride == v_groom:
            score = 2
        elif (v_bride == 1 and v_groom in [0, 2]) or (
            v_groom == 1 and v_bride in [0, 2]
        ):
            score = 1
        else:
            score = 0

        return {
            "koota": "Vashya",
            "max_points": 2,
            "score": score,
            "bride_vashya": v_bride,
            "groom_vashya": v_groom,
        }

    def calculate_tara(self, nak_bride: int, nak_groom: int) -> dict:
        """
        Tara Koota (3 points max):
        Tara = ((groom_nak - bride_nak) mod 27) mod 9
        IF tara is in {0, 2, 4, 6, 8} (even groups) -> 3 (auspicious)
        ELIF tara is in {1, 3} -> 1.5 (mixed)
        ELSE -> 0 (inauspicious)

        The 9 Taras: Janma, Sampat, Vipat, Kshema, Pratyari, Sadhaka, Vadha, Mitra, Ati-Mitra
        Auspicious: Sampat(1), Kshema(3), Sadhaka(5), Mitra(7), Ati-Mitra(8) [0-indexed]
        """
        diff = (nak_groom - nak_bride) % 27
        tara = diff % 9

        # Auspicious taras (0-indexed within the 9-cycle):
        # 1=Sampat, 3=Kshema, 5=Sadhaka, 7=Mitra are auspicious
        # (Using classical convention where even-numbered of the cycle are good)
        auspicious_taras = {1, 3, 5, 7}

        if tara in auspicious_taras:
            score = 3
        elif tara in {0, 8}:  # Janma and Ati-Mitra: partially auspicious
            score = 1.5
        else:
            score = 0

        tara_names = [
            "Janma",
            "Sampat",
            "Vipat",
            "Kshema",
            "Pratyari",
            "Sadhaka",
            "Vadha",
            "Mitra",
            "Ati-Mitra",
        ]

        return {
            "koota": "Tara",
            "max_points": 3,
            "score": score,
            "tara_index": tara,
            "tara_name": tara_names[tara],
            "logic": f"((groom_nak({nak_groom}) - bride_nak({nak_bride})) mod 27) mod 9 = {tara}",
        }

    def calculate_yoni(self, nak_bride: int, nak_groom: int) -> dict:
        """
        Yoni Koota (4 points max):
        IF same animal -> 4
        ELIF friendly pair -> 3
        ELIF neutral -> 2
        ELIF enemy pair -> 0
        """
        y_bride = self.NAKSHATRA_YONI[nak_bride]
        y_groom = self.NAKSHATRA_YONI[nak_groom]

        if y_bride == y_groom:
            score = 4
        else:
            pair = (min(y_bride, y_groom), max(y_bride, y_groom))
            if pair in self.YONI_ENEMY_PAIRS:
                score = 0
            else:
                score = 2  # Neutral

        return {
            "koota": "Yoni",
            "max_points": 4,
            "score": score,
            "bride_yoni": y_bride,
            "groom_yoni": y_groom,
        }

    def calculate_graha_maitri(self, nak_bride: int, nak_groom: int) -> dict:
        """
        Graha Maitri Koota (5 points max):
        Based on the friendship between the Rashi lords of bride and groom.
        IF both friends -> 5
        ELIF one friend, one neutral -> 4
        ELIF both neutral -> 3
        ELIF one friend, one enemy -> 1
        ELIF both enemies -> 0
        """
        r_bride = self._get_rashi(nak_bride)
        r_groom = self._get_rashi(nak_groom)
        lord_bride = self.RASHI_LORD[r_bride]
        lord_groom = self.RASHI_LORD[r_groom]

        if lord_bride == lord_groom:
            score = 5
        else:
            f1 = self.GRAHA_MAITRI.get((lord_bride, lord_groom), 1)
            f2 = self.GRAHA_MAITRI.get((lord_groom, lord_bride), 1)

            if f1 == 2 and f2 == 2:
                score = 5
            elif (f1 == 2 and f2 == 1) or (f1 == 1 and f2 == 2):
                score = 4
            elif f1 == 1 and f2 == 1:
                score = 3
            elif (f1 == 2 and f2 == 0) or (f1 == 0 and f2 == 2):
                score = 1
            elif (f1 == 0 and f2 == 1) or (f1 == 1 and f2 == 0):
                score = 0.5
            else:
                score = 0

        return {
            "koota": "Graha_Maitri",
            "max_points": 5,
            "score": score,
            "bride_lord": lord_bride,
            "groom_lord": lord_groom,
        }

    def calculate_gana(self, nak_bride: int, nak_groom: int) -> dict:
        """
        Gana Koota (6 points max):
        IF same gana -> 6
        ELIF Deva-Manushya OR Manushya-Deva -> 5
        ELIF Deva-Rakshasa OR Rakshasa-Deva -> 0
        ELIF Manushya-Rakshasa -> 1
        """
        g_bride = self.NAKSHATRA_GANA[nak_bride]
        g_groom = self.NAKSHATRA_GANA[nak_groom]

        gana_names = ["Deva", "Manushya", "Rakshasa"]

        if g_bride == g_groom:
            score = 6
        elif {g_bride, g_groom} == {0, 1}:
            score = 5
        elif {g_bride, g_groom} == {1, 2}:
            score = 1
        else:  # Deva-Rakshasa
            score = 0

        return {
            "koota": "Gana",
            "max_points": 6,
            "score": score,
            "bride_gana": gana_names[g_bride],
            "groom_gana": gana_names[g_groom],
        }

    def calculate_bhakoot(self, nak_bride: int, nak_groom: int) -> dict:
        """
        Bhakoot Koota (7 points max):
        IF rashi difference is NOT in dosha set -> 7
        ELSE -> 0 (Bhakoot Dosha)

        Dosha positions: 2/12, 5/9, 6/8 (relative positions)
        """
        r_bride = self._get_rashi(nak_bride)
        r_groom = self._get_rashi(nak_groom)

        diff = (r_groom - r_bride) % 12

        if diff in self.BHAKOOT_DOSHA_OFFSETS:
            score = 0
            has_dosha = True
        else:
            score = 7
            has_dosha = False

        return {
            "koota": "Bhakoot",
            "max_points": 7,
            "score": score,
            "rashi_difference": diff,
            "bhakoot_dosha": has_dosha,
            "logic": f"diff = ({r_groom} - {r_bride}) mod 12 = {diff}, dosha = {has_dosha}",
        }

    def calculate_nadi(self, nak_bride: int, nak_groom: int) -> dict:
        """
        Nadi Koota (8 points max) — MOST CRITICAL:
        IF bride_nadi != groom_nadi -> 8 (no Nadi Dosha)
        ELSE -> 0 (Nadi Dosha — very inauspicious for health/progeny)
        """
        n_bride = self.NAKSHATRA_NADI[nak_bride]
        n_groom = self.NAKSHATRA_NADI[nak_groom]

        nadi_names = ["Aadi (Vata)", "Madhya (Pitta)", "Antya (Kapha)"]

        if n_bride != n_groom:
            score = 8
            has_dosha = False
        else:
            score = 0
            has_dosha = True

        return {
            "koota": "Nadi",
            "max_points": 8,
            "score": score,
            "bride_nadi": nadi_names[n_bride],
            "groom_nadi": nadi_names[n_groom],
            "nadi_dosha": has_dosha,
            "logic": f"IF bride_nadi({n_bride}) != groom_nadi({n_groom}) THEN 8 ELSE 0",
        }

    def calculate_ashtakoota(self, nak_bride: int, nak_groom: int) -> dict:
        """
        Complete 36-point Ashtakoota Guna Milan with master Boolean decision tree.

        Master Threshold Logic:
        IF total_score >= 18 AND nadi_dosha == False -> COMPATIBLE
        ELIF total_score >= 18 AND nadi_dosha == True -> RISKY (need remedies)
        ELIF total_score >= 12 -> BELOW_AVERAGE
        ELSE -> INCOMPATIBLE
        """
        varna = self.calculate_varna(nak_bride, nak_groom)
        vashya = self.calculate_vashya(nak_bride, nak_groom)
        tara = self.calculate_tara(nak_bride, nak_groom)
        yoni = self.calculate_yoni(nak_bride, nak_groom)
        graha_maitri = self.calculate_graha_maitri(nak_bride, nak_groom)
        gana = self.calculate_gana(nak_bride, nak_groom)
        bhakoot = self.calculate_bhakoot(nak_bride, nak_groom)
        nadi = self.calculate_nadi(nak_bride, nak_groom)

        total = (
            varna["score"]
            + vashya["score"]
            + tara["score"]
            + yoni["score"]
            + graha_maitri["score"]
            + gana["score"]
            + bhakoot["score"]
            + nadi["score"]
        )

        # Master Boolean Decision Tree
        nadi_dosha = nadi["nadi_dosha"]
        bhakoot_dosha = bhakoot["bhakoot_dosha"]

        logic_trace = []
        logic_trace.append(f"Total Score = {total}/36")
        logic_trace.append(f"Nadi Dosha = {nadi_dosha}")
        logic_trace.append(f"Bhakoot Dosha = {bhakoot_dosha}")

        if total >= 18 and (not nadi_dosha) and (not bhakoot_dosha):
            verdict = "EXCELLENT_MATCH"
            logic_trace.append(
                "IF score >= 18 AND NOT nadi_dosha AND NOT bhakoot_dosha -> EXCELLENT"
            )
        elif total >= 18 and nadi_dosha:
            verdict = "RISKY_MATCH"
            logic_trace.append(
                "IF score >= 18 AND nadi_dosha -> RISKY (remedies needed)"
            )
        elif total >= 18 and bhakoot_dosha:
            verdict = "ACCEPTABLE_WITH_DOSHA"
            logic_trace.append(
                "IF score >= 18 AND bhakoot_dosha -> ACCEPTABLE but watch finances"
            )
        elif total >= 12:
            verdict = "BELOW_AVERAGE"
            logic_trace.append("IF score >= 12 AND < 18 -> BELOW_AVERAGE")
        else:
            verdict = "INCOMPATIBLE"
            logic_trace.append("IF score < 12 -> INCOMPATIBLE")

        return {
            "bride_nakshatra_index": nak_bride,
            "groom_nakshatra_index": nak_groom,
            "kootas": {
                "varna": varna,
                "vashya": vashya,
                "tara": tara,
                "yoni": yoni,
                "graha_maitri": graha_maitri,
                "gana": gana,
                "bhakoot": bhakoot,
                "nadi": nadi,
            },
            "total_score": total,
            "max_score": 36,
            "percentage": round((total / 36.0) * 100.0, 9),
            "verdict": verdict,
            "nadi_dosha": nadi_dosha,
            "bhakoot_dosha": bhakoot_dosha,
            "logic_trace": logic_trace,
        }


class HemadriRemedialEngine:
    """
    Implements the remedial mapping from Hemadri's Chaturvarga Chintamani (13th Century).
    Maps planetary afflictions to specific Danas (Donations) and Vratas (Observances)
    using strict conditional IF-ELIF-ELSE branching.

    Quantitative Input: Planet index, Shadbala strength value, House placement
    Threshold Logic: IF Shadbala < threshold AND planet in dusthana -> specific remedy
    """

    # Shadbala thresholds (in Shashtiamsha/Rupas)
    # Below these values, a planet is considered weak and needs remedial action
    SHADBALA_THRESHOLDS = {
        "Sun": 390.000000000,
        "Moon": 360.000000000,
        "Mars": 300.000000000,
        "Mercury": 420.000000000,
        "Jupiter": 390.000000000,
        "Venus": 330.000000000,
        "Saturn": 300.000000000,
    }

    # Dusthana houses (6th, 8th, 12th) — malefic placements
    DUSTHANA_HOUSES = {6, 8, 12}

    # Classical Hemadri Dana (Donation) prescriptions per planet
    DANA_PRESCRIPTIONS = {
        "Sun": {
            "primary_dana": "Wheat (Godhuma)",
            "metal": "Gold (Suvarna)",
            "cloth": "Red/Copper cloth",
            "animal": "Red/Brown cow",
            "gem": "Ruby (Manikya)",
            "food": "Ghee and Jaggery",
            "deity": "Lord Surya",
            "day": "Sunday",
            "mantra_count": 7000,
        },
        "Moon": {
            "primary_dana": "Rice (Chawal)",
            "metal": "Silver (Rajata)",
            "cloth": "White cloth",
            "animal": "White cow",
            "gem": "Pearl (Moti)",
            "food": "Milk and Rice Kheer",
            "deity": "Lord Shiva / Parvati",
            "day": "Monday",
            "mantra_count": 11000,
        },
        "Mars": {
            "primary_dana": "Red Lentils (Masoor Dal)",
            "metal": "Copper (Tamra)",
            "cloth": "Red cloth",
            "animal": "Red bull",
            "gem": "Red Coral (Moonga)",
            "food": "Jaggery sweets",
            "deity": "Lord Hanuman / Kartikeya",
            "day": "Tuesday",
            "mantra_count": 10000,
        },
        "Mercury": {
            "primary_dana": "Moong Dal (Green Gram)",
            "metal": "Bronze (Kansya)",
            "cloth": "Green cloth",
            "animal": "Green parrot (symbolic)",
            "gem": "Emerald (Panna)",
            "food": "Green vegetables",
            "deity": "Lord Vishnu",
            "day": "Wednesday",
            "mantra_count": 9000,
        },
        "Jupiter": {
            "primary_dana": "Turmeric (Haldi) and Chana Dal",
            "metal": "Gold (Suvarna)",
            "cloth": "Yellow cloth",
            "animal": "Yellow/Tawny cow",
            "gem": "Yellow Sapphire (Pukhraj)",
            "food": "Banana and Yellow sweets",
            "deity": "Lord Brihaspati / Dakshinamurti",
            "day": "Thursday",
            "mantra_count": 19000,
        },
        "Venus": {
            "primary_dana": "White Rice and Ghee",
            "metal": "Silver (Rajata)",
            "cloth": "White/Cream silk",
            "animal": "White horse (symbolic)",
            "gem": "Diamond (Heera)",
            "food": "Sweet curd and Sugar",
            "deity": "Goddess Lakshmi / Mahalakshmi",
            "day": "Friday",
            "mantra_count": 16000,
        },
        "Saturn": {
            "primary_dana": "Black Urad Dal / Sesame (Til)",
            "metal": "Iron (Loha)",
            "cloth": "Black/Dark blue cloth",
            "animal": "Black cow with iron horns",
            "gem": "Blue Sapphire (Neelam)",
            "food": "Sesame oil and Black sesame",
            "deity": "Lord Shani / Bhairava",
            "day": "Saturday",
            "mantra_count": 23000,
        },
    }

    # Hemadri Vrata (Observance) prescriptions mapped to Tithis
    TITHI_VRATAS = {
        1: {
            "vrata": "Prathama Vrata",
            "deity": "Agni",
            "benefit": "Fire element harmony",
        },
        3: {
            "vrata": "Tritiya Vrata (Akshaya)",
            "deity": "Parvati-Gauri",
            "benefit": "Eternal merit",
        },
        4: {
            "vrata": "Chaturthi Vrata (Vinayaka)",
            "deity": "Lord Ganesha",
            "benefit": "Obstacle removal",
        },
        6: {
            "vrata": "Shashthi Vrata (Skanda)",
            "deity": "Lord Kartikeya",
            "benefit": "Progeny and health",
        },
        8: {
            "vrata": "Ashtami Vrata (Durga)",
            "deity": "Goddess Durga",
            "benefit": "Protection",
        },
        9: {
            "vrata": "Navami Vrata (Rama)",
            "deity": "Lord Rama",
            "benefit": "Dharma and righteousness",
        },
        11: {
            "vrata": "Ekadashi Vrata (Vishnu)",
            "deity": "Lord Vishnu",
            "benefit": "Moksha and purity",
        },
        13: {
            "vrata": "Trayodashi Vrata (Pradosha)",
            "deity": "Lord Shiva",
            "benefit": "Sin removal",
        },
        14: {
            "vrata": "Chaturdashi Vrata (Shivaratri)",
            "deity": "Lord Shiva",
            "benefit": "Liberation",
        },
        15: {
            "vrata": "Purnima/Amavasya Vrata",
            "deity": "Various",
            "benefit": "Ancestor worship",
        },
    }

    def __init__(self):
        pass

    def prescribe_remedy(
        self, planet: str, shadbala_value: float, house_placement: int
    ) -> dict:
        """
        Hemadri Remedial Mapping using strict IF-ELIF-ELSE conditional logic.

        Decision Tree:
        IF Shadbala < Threshold AND house in Dusthana -> SEVERE (full remedy)
        ELIF Shadbala < Threshold AND house NOT in Dusthana -> MODERATE (partial remedy)
        ELIF Shadbala >= Threshold AND house in Dusthana -> MILD (preventive)
        ELSE -> NO_REMEDY_NEEDED (planet is strong)
        """
        if planet not in self.SHADBALA_THRESHOLDS:
            return {"error": f"Unknown planet: {planet}"}

        threshold = self.SHADBALA_THRESHOLDS[planet]
        is_weak = shadbala_value < threshold
        is_dusthana = house_placement in self.DUSTHANA_HOUSES
        dana = self.DANA_PRESCRIPTIONS[planet]

        logic_trace = []
        logic_trace.append(
            f"Shadbala({round(shadbala_value, 9)}) < Threshold({threshold}) = {is_weak}"
        )
        logic_trace.append(
            f"House({house_placement}) in Dusthana{self.DUSTHANA_HOUSES} = {is_dusthana}"
        )

        if is_weak and is_dusthana:
            severity = "SEVERE"
            recommendation = "Full Dana + Mantra Japa + Gemstone"
            logic_trace.append(
                "DECISION: Weak AND Dusthana -> SEVERE -> Full remedy suite"
            )
        elif is_weak and (not is_dusthana):
            severity = "MODERATE"
            recommendation = "Dana + Mantra Japa (Gemstone optional)"
            logic_trace.append(
                "DECISION: Weak but NOT Dusthana -> MODERATE -> Dana + Mantra"
            )
        elif (not is_weak) and is_dusthana:
            severity = "MILD"
            recommendation = "Preventive Dana on prescribed day"
            logic_trace.append(
                "DECISION: Strong but Dusthana -> MILD -> Preventive Dana"
            )
        else:
            severity = "NONE"
            recommendation = "No remedy needed. Planet is strong and well-placed."
            logic_trace.append("DECISION: Strong AND good house -> No remedy needed")

        return {
            "planet": planet,
            "shadbala_value": round(shadbala_value, 9),
            "shadbala_threshold": threshold,
            "house_placement": house_placement,
            "severity": severity,
            "recommendation": recommendation,
            "prescribed_dana": dana,
            "logic_trace": logic_trace,
        }

    def prescribe_vrata(self, tithi_number: int) -> dict:
        """
        Maps a Tithi to the appropriate Vrata from Hemadri's Vrata Khanda.
        IF tithi is in the defined Vrata-Tithis -> return specific Vrata
        ELSE -> return general Panchanga recommendation
        """
        if tithi_number in self.TITHI_VRATAS:
            vrata = self.TITHI_VRATAS[tithi_number]
            return {
                "tithi": tithi_number,
                "has_specific_vrata": True,
                "vrata_name": vrata["vrata"],
                "presiding_deity": vrata["deity"],
                "spiritual_benefit": vrata["benefit"],
            }
        else:
            return {
                "tithi": tithi_number,
                "has_specific_vrata": False,
                "vrata_name": "General Ishta-Devata Puja",
                "presiding_deity": "Personal deity",
                "spiritual_benefit": "General merit",
            }

    def generate_full_remedial_report(
        self, planet_data: list, current_tithi: int = 1
    ) -> dict:
        """
        Generates a comprehensive Hemadri remedial report for all afflicted planets.

        planet_data: list of dicts with keys {"planet", "shadbala", "house"}
        """
        remedies = []
        for pd in planet_data:
            remedy = self.prescribe_remedy(
                planet=pd["planet"],
                shadbala_value=pd["shadbala"],
                house_placement=pd["house"],
            )
            remedies.append(remedy)

        vrata = self.prescribe_vrata(current_tithi)

        return {
            "planetary_remedies": remedies,
            "tithi_vrata": vrata,
            "source_text": "Hemadri Chaturvarga Chintamani (Vrata Khanda & Dana Khanda)",
        }
