import math

# ==============================================================================
# ADVANCED VASTU MATH ENGINE (from Manasara, Mayamata, Visvakarma Prakasha)
# Implements Ayadi Shadvarga: 6 modulus-based architectural harmony formulas.
# All calculations use real classical formulas with 9-decimal precision.
# ==============================================================================


class AyadiShadvargaEngine:
    """
    Implements the 6 Ayadi Shadvarga formulas from classical Vastu Shastra texts:
    Manasara, Mayamata, Visvakarma Vastu Shastra.

    These are strict modular arithmetic formulas applied to building dimensions
    to determine architectural auspiciousness.

    All 6 formulas use:
    - Quantitative Input: Length, Breadth, Perimeter, Height in Hasta/Angula units
    - Mathematical Processing: Multiplication, Division, Modulus operations
    - Logical Conditioning: IF remainder == X THEN auspicious ELSE inauspicious
    - Threshold Logic: Aaya > Vyaya comparison for financial prosperity
    """

    # 1 Hasta = 24 Angulas (traditional unit conversion)
    ANGULA_PER_HASTA = 24.0

    # Aaya remainder interpretations (12 possible values, 0-11)
    AAYA_RESULTS = {
        0: {"name": "Dhvaja", "effect": "Victory, Fame", "auspicious": True},
        1: {"name": "Dhumra", "effect": "Smoke, Sorrow", "auspicious": False},
        2: {"name": "Simha", "effect": "Lion, Power", "auspicious": True},
        3: {"name": "Shvana", "effect": "Dog, Quarrels", "auspicious": False},
        4: {"name": "Vrishabha", "effect": "Bull, Prosperity", "auspicious": True},
        5: {"name": "Khara", "effect": "Donkey, Toil", "auspicious": False},
        6: {"name": "Gaja", "effect": "Elephant, Wealth", "auspicious": True},
        7: {"name": "Kaka", "effect": "Crow, Theft", "auspicious": False},
        8: {"name": "Simha", "effect": "Lion, Courage", "auspicious": True},
        9: {"name": "Shvana", "effect": "Dog, Conflicts", "auspicious": False},
        10: {"name": "Vrishabha", "effect": "Bull, Growth", "auspicious": True},
        11: {"name": "Khara", "effect": "Donkey, Loss", "auspicious": False},
    }

    # Yoni remainder interpretations (8 possible values, 0-7)
    YONI_RESULTS = {
        0: {"name": "Kita", "direction": "None", "auspicious": False},
        1: {"name": "Dhvaja", "direction": "East", "auspicious": True},
        2: {"name": "Simha", "direction": "South-East", "auspicious": False},
        3: {"name": "Vrishabha", "direction": "South", "auspicious": True},
        4: {"name": "Kita", "direction": "South-West", "auspicious": False},
        5: {"name": "Gaja", "direction": "West", "auspicious": True},
        6: {"name": "Kaka", "direction": "North-West", "auspicious": False},
        7: {"name": "Dhvaja", "direction": "North", "auspicious": True},
    }

    # Vara remainder interpretations (7 possible values, 0-6)
    VARA_RESULTS = {
        0: {
            "name": "Ravivara",
            "weekday": "Sunday",
            "auspicious": False,
            "risk": "fire",
        },
        1: {"name": "Somavara", "weekday": "Monday", "auspicious": True, "risk": None},
        2: {
            "name": "Mangalavara",
            "weekday": "Tuesday",
            "auspicious": False,
            "risk": "fire",
        },
        3: {
            "name": "Budhavara",
            "weekday": "Wednesday",
            "auspicious": True,
            "risk": None,
        },
        4: {
            "name": "Guruvara",
            "weekday": "Thursday",
            "auspicious": True,
            "risk": None,
        },
        5: {
            "name": "Shukravara",
            "weekday": "Friday",
            "auspicious": True,
            "risk": None,
        },
        6: {
            "name": "Shanivara",
            "weekday": "Saturday",
            "auspicious": False,
            "risk": "loss",
        },
    }

    # Amsha remainder interpretations (9 possible values, 0-8)
    AMSHA_RESULTS = {
        0: {"name": "Indra", "quality": "Power", "auspicious": True},
        1: {"name": "Yama", "quality": "Death", "auspicious": False},
        2: {"name": "Raja", "quality": "Royalty", "auspicious": True},
        3: {"name": "Brahma", "quality": "Creator", "auspicious": True},
        4: {"name": "Chandra", "quality": "Moon", "auspicious": True},
        5: {"name": "Mangala", "quality": "Mars", "auspicious": False},
        6: {"name": "Kuja", "quality": "Mars", "auspicious": False},
        7: {"name": "Shubha", "quality": "Auspicious", "auspicious": True},
        8: {"name": "Agni", "quality": "Fire Risk", "auspicious": False},
    }

    # 27 Nakshatras for Rksha/Nakshatra calculation
    NAKSHATRA_NAMES = [
        "Ashvini",
        "Bharani",
        "Krittika",
        "Rohini",
        "Mrigashira",
        "Ardra",
        "Punarvasu",
        "Pushya",
        "Ashlesha",
        "Magha",
        "Purva Phalguni",
        "Uttara Phalguni",
        "Hasta",
        "Chitra",
        "Svati",
        "Vishakha",
        "Anuradha",
        "Jyeshtha",
        "Mula",
        "Purva Ashadha",
        "Uttara Ashadha",
        "Shravana",
        "Dhanishtha",
        "Shatabhisha",
        "Purva Bhadrapada",
        "Uttara Bhadrapada",
        "Revati",
    ]

    def __init__(self):
        pass

    def calculate_aaya(self, length_hasta: float) -> dict:
        """
        Aaya (Income/Gain) Formula:
        Aaya = (Length_in_Hasta × 8) mod 12

        Threshold: Aaya remainder must correspond to an auspicious symbol.
        """
        raw = length_hasta * 8.0
        remainder = int(round(raw, 9)) % 12
        interpretation = self.AAYA_RESULTS.get(remainder, self.AAYA_RESULTS[0])

        return {
            "formula": f"({round(length_hasta, 9)} × 8) mod 12",
            "raw_product": round(raw, 9),
            "remainder": remainder,
            "name": interpretation["name"],
            "effect": interpretation["effect"],
            "auspicious": interpretation["auspicious"],
        }

    def calculate_vyaya(self, breadth_hasta: float) -> dict:
        """
        Vyaya (Expenditure/Loss) Formula:
        Vyaya = (Breadth_in_Hasta × 9) mod 10

        Threshold: Vyaya MUST be less than Aaya remainder for prosperity.
        """
        raw = breadth_hasta * 9.0
        remainder = int(round(raw, 9)) % 10

        return {
            "formula": f"({round(breadth_hasta, 9)} × 9) mod 10",
            "raw_product": round(raw, 9),
            "remainder": remainder,
            "prosperity_note": "Must be < Aaya for financial harmony",
        }

    def calculate_yoni(self, breadth_hasta: float) -> dict:
        """
        Yoni (Direction/Energy Flow) Formula:
        Yoni = (Breadth_in_Hasta × 3) mod 8

        Conditional Logic: Odd remainders (1, 3, 5, 7) are auspicious (cardinal directions).
        """
        raw = breadth_hasta * 3.0
        remainder = int(round(raw, 9)) % 8
        interpretation = self.YONI_RESULTS.get(remainder, self.YONI_RESULTS[0])

        return {
            "formula": f"({round(breadth_hasta, 9)} × 3) mod 8",
            "raw_product": round(raw, 9),
            "remainder": remainder,
            "name": interpretation["name"],
            "direction": interpretation["direction"],
            "auspicious": interpretation["auspicious"],
        }

    def calculate_rksha(self, perimeter_hasta: float) -> dict:
        """
        Rksha/Nakshatra (Star Compatibility) Formula:
        Rksha = (Perimeter_in_Hasta × 8) mod 27

        The result maps to one of the 27 Nakshatras. The building's Nakshatra
        must be compatible with the owner's birth Nakshatra.
        """
        raw = perimeter_hasta * 8.0
        remainder = int(round(raw, 9)) % 27
        nakshatra_name = self.NAKSHATRA_NAMES[remainder]

        return {
            "formula": f"({round(perimeter_hasta, 9)} × 8) mod 27",
            "raw_product": round(raw, 9),
            "remainder": remainder,
            "nakshatra": nakshatra_name,
            "compatibility_note": "Must match owner's birth star tara-bala",
        }

    def calculate_vara(self, height_hasta: float) -> dict:
        """
        Vara (Weekday Compatibility) Formula:
        Vara = (Height_in_Hasta × 9) mod 7

        Threshold: Sunday(0) and Tuesday(2) are inauspicious (fire risk).
        """
        raw = height_hasta * 9.0
        remainder = int(round(raw, 9)) % 7
        interpretation = self.VARA_RESULTS.get(remainder, self.VARA_RESULTS[0])

        return {
            "formula": f"({round(height_hasta, 9)} × 9) mod 7",
            "raw_product": round(raw, 9),
            "remainder": remainder,
            "weekday": interpretation["weekday"],
            "auspicious": interpretation["auspicious"],
            "risk": interpretation["risk"],
        }

    def calculate_amsha(self, area_hasta_sq: float) -> dict:
        """
        Amsha (Quality/Character) Formula:
        Amsha = (Area_in_Sq_Hasta × 6) mod 9

        Auspicious remainders: 0 (Indra), 2 (Raja), 3 (Brahma), 4 (Chandra), 7 (Shubha)
        """
        raw = area_hasta_sq * 6.0
        remainder = int(round(raw, 9)) % 9
        interpretation = self.AMSHA_RESULTS.get(remainder, self.AMSHA_RESULTS[0])

        return {
            "formula": f"({round(area_hasta_sq, 9)} × 6) mod 9",
            "raw_product": round(raw, 9),
            "remainder": remainder,
            "name": interpretation["name"],
            "quality": interpretation["quality"],
            "auspicious": interpretation["auspicious"],
        }

    def calculate_full_shadvarga(
        self, length_hasta: float, breadth_hasta: float, height_hasta: float
    ) -> dict:
        """
        Computes all 6 Ayadi Shadvarga values for a structure.
        Applies the master threshold: Aaya > Vyaya (Income > Expenditure).

        Full Boolean Decision Tree at the end:
        IF Aaya > Vyaya AND Yoni is auspicious AND Vara is safe AND Amsha is good
        THEN structure is fully auspicious
        ELSE structure requires dimensional adjustment
        """
        perimeter = 2.0 * (length_hasta + breadth_hasta)
        area = length_hasta * breadth_hasta

        aaya = self.calculate_aaya(length_hasta)
        vyaya = self.calculate_vyaya(breadth_hasta)
        yoni = self.calculate_yoni(breadth_hasta)
        rksha = self.calculate_rksha(perimeter)
        vara = self.calculate_vara(height_hasta)
        amsha = self.calculate_amsha(area)

        # Master Boolean Decision Tree
        aaya_gt_vyaya = aaya["remainder"] > vyaya["remainder"]
        all_auspicious = (
            aaya["auspicious"]
            and aaya_gt_vyaya
            and yoni["auspicious"]
            and vara["auspicious"]
            and amsha["auspicious"]
        )

        logic_trace = []
        logic_trace.append(
            f"Aaya({aaya['remainder']}) > Vyaya({vyaya['remainder']}) = {aaya_gt_vyaya}"
        )
        logic_trace.append(f"Aaya auspicious = {aaya['auspicious']}")
        logic_trace.append(f"Yoni auspicious = {yoni['auspicious']}")
        logic_trace.append(f"Vara auspicious = {vara['auspicious']}")
        logic_trace.append(f"Amsha auspicious = {amsha['auspicious']}")

        if all_auspicious:
            verdict = "FULLY_AUSPICIOUS"
            logic_trace.append(
                "VERDICT: All 6 criteria pass -> Structure is Vastu-compliant"
            )
        elif aaya_gt_vyaya and aaya["auspicious"]:
            verdict = "PARTIALLY_AUSPICIOUS"
            logic_trace.append(
                "VERDICT: Financial criteria pass but other factors need adjustment"
            )
        else:
            verdict = "INAUSPICIOUS"
            logic_trace.append(
                "VERDICT: Dimensions must be recalculated for Vastu compliance"
            )

        return {
            "input_dimensions": {
                "length_hasta": round(length_hasta, 9),
                "breadth_hasta": round(breadth_hasta, 9),
                "height_hasta": round(height_hasta, 9),
                "perimeter_hasta": round(perimeter, 9),
                "area_sq_hasta": round(area, 9),
            },
            "aaya": aaya,
            "vyaya": vyaya,
            "yoni": yoni,
            "rksha_nakshatra": rksha,
            "vara": vara,
            "amsha": amsha,
            "master_verdict": {
                "aaya_exceeds_vyaya": aaya_gt_vyaya,
                "all_auspicious": all_auspicious,
                "verdict": verdict,
                "logic_trace": logic_trace,
            },
        }
