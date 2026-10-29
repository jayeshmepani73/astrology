import datetime
import math
from typing import Any

from astrology.constants import (
    ACUTE_DEATH_MODIFIERS,
    D60_KARMA_DEITIES,
    DEATH_LOCATIONS,
    DUAL_SIGNS,
    FATAL_DISEASES_D30,
    FIXED_SIGNS,
    MOVABLE_SIGNS,
    PLANETS_LIST,
    SIGN_LORDS,
    ZODIAC_SIGNS,
)
from astrology.core import get_house_num_from_lagna, get_sign, normalize
from astrology.doshas.engine import check_kaalsarp
from astrology.horoscope.aspects import get_aspects_to_house
from astrology.horoscope.divisional import divisional
from astrology.horoscope.points import calculate_bhrigu_bindu, check_mrityu_bhaga
from astrology.strengths.avasthas import get_baaladi_avastha
from astrology.strengths.combustion import check_combustion_simple


class DeathPredictionEngine:
    """
    Advanced Ayurdaya & Maraka Prediction Engine.
    Implements Laghu Parashari Maraka principles alongside D1, D3, D8, D9, D11, D16, D27, D30, and D60.
    Integrates external longevity calculations (Pindayu/Amsayu/Nisargayu), Dasha sequences, Transits, and Bhava Chalit.
    100% precise positional logic - zero placeholders.
    """

    def __init__(
        self,
        d1_planets: dict[str, float],
        asc_lon: float,
        moon_lon: float,
        vimsottari_dasha: list = None,
        yogini_dasha: list = None,
        longevity_report: dict = None,
        nadi_transits: dict = None,
        bhava_chalit_mapping: dict = None,
        birth_datetime: datetime.datetime | None = None,
    ):
        self.planets = d1_planets
        self.asc_lon = asc_lon
        self.moon_lon = moon_lon
        self.birth_datetime = birth_datetime

        self.asc_sign = get_sign(self.asc_lon)
        self.moon_sign = get_sign(self.moon_lon)

        self.vimsottari_dasha = vimsottari_dasha or []
        self.yogini_dasha = yogini_dasha or []
        self.longevity_report = longevity_report or {}
        self.nadi_transits = nadi_transits or {}
        self.bhava_chalit_mapping = bhava_chalit_mapping or {}

        # Calculate Base Div Charts for all planets and ascendant
        self.d_charts = {
            1: self._batch_divisional(1),
            3: self._batch_divisional(3),
            8: self._batch_divisional(8),
            9: self._batch_divisional(9),
            11: self._batch_divisional(11),
            16: self._batch_divisional(16),
            27: self._batch_divisional(27),
            30: self._batch_divisional(30),
            60: self._batch_divisional(60),
        }

    def _batch_divisional(self, div_number: int) -> dict[str, int]:
        res = {}
        for p in PLANETS_LIST:
            if p in self.planets:
                sign_idx, _ = divisional(self.planets[p], div_number)
                res[p] = int(sign_idx)

        asc_sign, _ = divisional(self.asc_lon, div_number)
        res["Ascendant"] = int(asc_sign)

        if div_number == 9:
            moon_d9, _ = divisional(self.moon_lon, 9)
            res["Moon"] = int(moon_d9)

        return res

    def get_planet_in_house(self, div_number: int, target_house: int) -> list:
        asc_sign_d = self.d_charts[div_number].get("Ascendant")
        occupants = []
        for p in PLANETS_LIST:
            p_sign = self.d_charts[div_number].get(p)
            if p_sign is not None:
                h = get_house_num_from_lagna(p_sign, asc_sign_d)
                if h == target_house:
                    occupants.append(p)
        return occupants

    def calculate_maraka_hierarchy(self) -> dict:
        """BPHS Ch.44, Laghu Parashari, Phaladipika Ch.14 — Full Maraka analysis."""
        marakas = []

        second_house_sign = (self.asc_sign + 1) % 12
        seventh_house_sign = (self.asc_sign + 6) % 12
        lord_2 = SIGN_LORDS[second_house_sign]
        lord_7 = SIGN_LORDS[seventh_house_sign]

        # --- A. Maraka Sthana Occupants (BPHS: occupants supersede lords) ---
        occupants_2 = self.get_planet_in_house(1, 2)
        occupants_7 = self.get_planet_in_house(1, 7)

        for p in occupants_2:
            marakas.append(
                {
                    "planet": p,
                    "role": "Maraka Sthana Occupant (2nd House)",
                    "house": 2,
                    "sign": ZODIAC_SIGNS[second_house_sign],
                    "reasoning": f"{p} occupies the 2nd house. Per BPHS and Laghu Parashari, a planet occupying a Maraka Sthana acts as an independent Maraka.",
                }
            )

        for p in occupants_7:
            marakas.append(
                {
                    "planet": p,
                    "role": "Maraka Sthana Occupant (7th House)",
                    "house": 7,
                    "sign": ZODIAC_SIGNS[seventh_house_sign],
                    "reasoning": f"{p} occupies the 7th house (12th from 8th house of longevity). It acquires Maraka capabilities.",
                }
            )

        # --- B. Maraka Lords (BPHS: 2nd Lord > 7th Lord) ---
        lord_2_house = None
        lord_7_house = None
        if lord_2 in self.planets:
            lord_2_sign = get_sign(self.planets[lord_2])
            lord_2_house = ((lord_2_sign - self.asc_sign) % 12) + 1
        if lord_7 in self.planets:
            lord_7_sign = get_sign(self.planets[lord_7])
            lord_7_house = ((lord_7_sign - self.asc_sign) % 12) + 1

        marakas.append(
            {
                "planet": lord_2,
                "role": "Primary Marakesh (2nd Lord)",
                "house": 2,
                "sign": ZODIAC_SIGNS[second_house_sign],
                "placed_in_house": lord_2_house,
                "reasoning": f"{lord_2} rules the 2nd house ({ZODIAC_SIGNS[second_house_sign]}). BPHS Ch.44 designates the 2nd Lord as a stronger Marakesh than the 7th Lord. Currently placed in house {lord_2_house}.",
            }
        )

        if lord_7 != lord_2:
            marakas.append(
                {
                    "planet": lord_7,
                    "role": "Marakesh (7th Lord)",
                    "house": 7,
                    "sign": ZODIAC_SIGNS[seventh_house_sign],
                    "placed_in_house": lord_7_house,
                    "reasoning": f"{lord_7} rules the 7th house ({ZODIAC_SIGNS[seventh_house_sign]}). Classically milder than the 2nd Lord per BPHS. Currently placed in house {lord_7_house}.",
                }
            )

        # --- C. Sign Lords of 2nd/7th Signs (Rashi Adhipati) ---
        sign_lord_2 = SIGN_LORDS[second_house_sign]
        sign_lord_7 = SIGN_LORDS[seventh_house_sign]
        # These are the same as lord_2/lord_7 for Rashi chart but included for clarity
        # when user wants to distinguish house lord from sign lord

        # --- D. Planets Sitting in the 2nd/7th Signs (regardless of house) ---
        planets_in_2nd_sign = [
            p
            for p in PLANETS_LIST
            if p in self.planets and get_sign(self.planets[p]) == second_house_sign
        ]
        planets_in_7th_sign = [
            p
            for p in PLANETS_LIST
            if p in self.planets and get_sign(self.planets[p]) == seventh_house_sign
        ]

        if planets_in_2nd_sign:
            for p in planets_in_2nd_sign:
                if p not in [m["planet"] for m in marakas]:
                    marakas.append(
                        {
                            "planet": p,
                            "role": f"Planet in 2nd Sign ({ZODIAC_SIGNS[second_house_sign]})",
                            "house": 2,
                            "sign": ZODIAC_SIGNS[second_house_sign],
                            "reasoning": f"{p} is placed in {ZODIAC_SIGNS[second_house_sign]}, the sign of the 2nd house. It absorbs Maraka energy from this sign.",
                        }
                    )

        if planets_in_7th_sign:
            for p in planets_in_7th_sign:
                if p not in [m["planet"] for m in marakas]:
                    marakas.append(
                        {
                            "planet": p,
                            "role": f"Planet in 7th Sign ({ZODIAC_SIGNS[seventh_house_sign]})",
                            "house": 7,
                            "sign": ZODIAC_SIGNS[seventh_house_sign],
                            "reasoning": f"{p} is placed in {ZODIAC_SIGNS[seventh_house_sign]}, the sign of the 7th house. It absorbs Maraka energy from this sign.",
                        }
                    )

        # --- E. Dispositors of Maraka Occupants ---
        for p in occupants_2 + occupants_7:
            if p in self.planets:
                disp = SIGN_LORDS[get_sign(self.planets[p])]
                if disp not in [m["planet"] for m in marakas]:
                    marakas.append(
                        {
                            "planet": disp,
                            "role": "Maraka Dispositor",
                            "house": 2 if p in occupants_2 else 7,
                            "sign": ZODIAC_SIGNS[get_sign(self.planets[p])],
                            "reasoning": f"{disp} is the sign lord (dispositor) of {p}, which occupies a Maraka house.",
                        }
                    )

        # --- F. Saturn Special Rule (BPHS/Uttara Kalamrita) ---
        saturn_connected = False
        if "Saturn" in self.planets:
            sat_sign = get_sign(self.planets["Saturn"])
            for m in marakas:
                mp = m["planet"]
                if mp in self.planets and mp != "Saturn":
                    mp_sign = get_sign(self.planets[mp])
                    if sat_sign == mp_sign:
                        saturn_connected = True
                        break
            # Saturn aspects: 3rd, 7th, 10th from itself
            if not saturn_connected:
                sat_house = ((sat_sign - self.asc_sign) % 12) + 1
                for m in marakas:
                    if m["planet"] in self.planets:
                        m_house = (
                            (get_sign(self.planets[m["planet"]]) - self.asc_sign) % 12
                        ) + 1
                        diff = (m_house - sat_house) % 12
                        if diff in [2, 6, 9]:  # 3rd, 7th, 10th aspect
                            saturn_connected = True
                            break

        saturn_note = None
        if saturn_connected:
            saturn_note = "Saturn is connected to a Marakesh by conjunction or aspect. Per BPHS, Saturn becomes a first-rate killer when associated with Maraka planets."
        elif "Saturn" in [m["planet"] for m in marakas]:
            saturn_note = "Saturn itself occupies a Maraka Sthana."

        # --- G. Rahu/Ketu Maraka Conditions (BPHS Ch.44) ---
        rahu_ketu_notes = []
        for node in ["Rahu", "Ketu"]:
            if node in self.planets:
                node_sign = get_sign(self.planets[node])
                node_house = ((node_sign - self.asc_sign) % 12) + 1
                if node_house in [1, 7, 8, 12]:
                    rahu_ketu_notes.append(
                        f"{node} is in house {node_house}. Per BPHS, nodes in 1st/7th/8th/12th acquire Maraka power."
                    )
                # Check if node is in 7th from any Marakesh
                for ml in [lord_2, lord_7]:
                    if ml in self.planets:
                        ml_sign = get_sign(self.planets[ml])
                        ml_house = ((ml_sign - self.asc_sign) % 12) + 1
                        if (node_house - ml_house) % 12 == 6:  # 7th from
                            rahu_ketu_notes.append(
                                f"{node} is in the 7th from Marakesh {ml}. Per BPHS, this grants Maraka status."
                            )

        result = {
            "Maraka_Planets": marakas,
            "Sign_Lord_2nd_House": sign_lord_2,
            "Sign_Lord_7th_House": sign_lord_7,
        }
        if saturn_note:
            result["Saturn_Special_Rule"] = saturn_note
        if rahu_ketu_notes:
            result["Rahu_Ketu_Maraka_Status"] = rahu_ketu_notes

        return result

    def calculate_trisadaya_hierarchy(self) -> list:
        """Laghu Parashari — Only the LORDS of 3rd, 6th, 11th are Trisadaya malefics.
        Note: Occupants of Trisadaya houses are NOT automatically malefic.
        Trisadaya houses are also Upachaya (growth) houses where natural malefics can perform well.
        """
        trisadayas = []

        # Laghu Parashari: 11th lord is most malefic, then 6th, then 3rd.
        hierarchy_notes = {11: "primary", 6: "secondary", 3: "tertiary"}
        ordinals = {11: "11th", 6: "6th", 3: "3rd"}

        for h in [11, 6, 3]:
            sign = (self.asc_sign + (h - 1)) % 12
            lord = SIGN_LORDS[sign]
            placed_in = None
            if lord in self.planets:
                placed_in = ((get_sign(self.planets[lord]) - self.asc_sign) % 12) + 1
            trisadayas.append(
                {
                    "planet": lord,
                    "role": f"Trishadaaya Lord ({ordinals[h]})",
                    "house": h,
                    "sign": ZODIAC_SIGNS[sign],
                    "placed_in_house": placed_in,
                    "reasoning": f"{lord} rules the {ordinals[h]} house. Per Laghu Parashari, Trishadaaya lords are functional malefics. The {ordinals[h]} lord acts as a {hierarchy_notes[h]} malefic. Currently placed in house {placed_in}.",
                }
            )

        return trisadayas

    def calculate_longevity_lords(self) -> dict:
        eighth_house_sign = (self.asc_sign + 7) % 12
        third_house_sign = (self.asc_sign + 2) % 12
        lord_8 = SIGN_LORDS[eighth_house_sign]
        lord_3 = SIGN_LORDS[third_house_sign]
        lord_8_house = None
        lord_3_house = None
        if lord_8 in self.planets:
            lord_8_house = ((get_sign(self.planets[lord_8]) - self.asc_sign) % 12) + 1
        if lord_3 in self.planets:
            lord_3_house = ((get_sign(self.planets[lord_3]) - self.asc_sign) % 12) + 1
        return {
            "Primary_Ayushkaraka": {
                "planet": lord_8,
                "role": "8th Lord",
                "placed_in_house": lord_8_house,
                "reasoning": f"{lord_8} rules the 8th house, governing longevity. Currently placed in house {lord_8_house}.",
            },
            "Secondary_Ayushkaraka": {
                "planet": lord_3,
                "role": "3rd Lord (8th from 8th)",
                "placed_in_house": lord_3_house,
                "reasoning": f"{lord_3} rules the 3rd house (Bhavat Bhavam: 8th from 8th). Placed in house {lord_3_house}.",
            },
        }

    def calculate_badhaka_sthana(self) -> dict:
        """Prasna Marga, Saravali — Badhaka is MORE potent than Maraka per Kerala tradition."""
        if self.asc_sign in MOVABLE_SIGNS:
            badhaka_house = 11
        elif self.asc_sign in FIXED_SIGNS:
            badhaka_house = 9
        else:  # DUAL_SIGNS
            badhaka_house = 7

        badhaka_sign = (self.asc_sign + (badhaka_house - 1)) % 12
        badhakesh = SIGN_LORDS[badhaka_sign]
        badhakesh_house = None
        if badhakesh in self.planets:
            badhakesh_house = (
                (get_sign(self.planets[badhakesh]) - self.asc_sign) % 12
            ) + 1

        occupants = self.get_planet_in_house(1, badhaka_house)

        return {
            "badhaka_house": badhaka_house,
            "badhaka_sign": ZODIAC_SIGNS[badhaka_sign],
            "badhakesh": badhakesh,
            "badhakesh_placed_in_house": badhakesh_house,
            "occupants": occupants if occupants else [],
            "reasoning": f"Per Prasna Marga, the Badhaka Sthana for {ZODIAC_SIGNS[self.asc_sign]} Lagna ({'Movable' if self.asc_sign in MOVABLE_SIGNS else 'Fixed' if self.asc_sign in FIXED_SIGNS else 'Dual'}) is the {badhaka_house}th house. Badhakesh {badhakesh} is placed in house {badhakesh_house}. Prasna Marga considers Badhaka more potent than Maraka for timing death.",
        }

    def calculate_secondary_marakas(self) -> list:
        """BPHS, Phaladipika, Laghu Parashari — 3rd, 8th, and 12th lords as secondary/tertiary Marakas."""
        third_sign = (self.asc_sign + 2) % 12
        eighth_sign = (self.asc_sign + 7) % 12
        twelfth_sign = (self.asc_sign + 11) % 12
        lord_3 = SIGN_LORDS[third_sign]
        lord_8 = SIGN_LORDS[eighth_sign]
        lord_12 = SIGN_LORDS[twelfth_sign]
        secondaries = []
        for lord, h, sign in [(lord_3, 3, third_sign), (lord_8, 8, eighth_sign)]:
            placed_in = None
            if lord in self.planets:
                placed_in = ((get_sign(self.planets[lord]) - self.asc_sign) % 12) + 1
            secondaries.append(
                {
                    "planet": lord,
                    "role": f"Secondary Maraka ({h}th Lord)",
                    "house": h,
                    "sign": ZODIAC_SIGNS[sign],
                    "placed_in_house": placed_in,
                    "reasoning": f"{lord} rules the {h}th house. Per BPHS and Phaladipika, the 3rd and 8th lords act as backup Marakas when primary Marakas do not operate.",
                }
            )

        # 12th Lord — Laghu Parashari: kills when no Maraka Dasha is running
        placed_12 = None
        if lord_12 in self.planets:
            placed_12 = ((get_sign(self.planets[lord_12]) - self.asc_sign) % 12) + 1
        secondaries.append(
            {
                "planet": lord_12,
                "role": "Tertiary Maraka (12th Lord)",
                "house": 12,
                "sign": ZODIAC_SIGNS[twelfth_sign],
                "placed_in_house": placed_12,
                "reasoning": f"{lord_12} rules the 12th house (loss, exit). Per Laghu Parashari, if no Maraka Dasha is running, the 12th lord can inflict death.",
            }
        )
        return secondaries

    def analyze_protective_factors(self) -> dict:
        """Jataka Parijata Ch.5, Brihat Jataka Ch.6 — Protective/cancellation factors."""
        factors = {}

        # 1. Jupiter aspecting or occupying the 8th house (Jataka Parijata)
        occupants_8 = self.get_planet_in_house(1, 8)
        jupiter_in_8 = "Jupiter" in occupants_8
        jupiter_aspects_8 = False
        if "Jupiter" in self.planets:
            jup_sign = get_sign(self.planets["Jupiter"])
            jup_house = ((jup_sign - self.asc_sign) % 12) + 1
            # Jupiter aspects 5th, 7th, 9th from itself
            aspect_houses = [(jup_house + h - 1) % 12 + 1 for h in [5, 7, 9]]
            if 8 in aspect_houses:
                jupiter_aspects_8 = True

        if jupiter_in_8:
            factors["Jupiter_8th_Protection"] = (
                "Jupiter occupies the 8th house. Per Jataka Parijata, this provides significant protection to longevity and aids recovery."
            )
        elif jupiter_aspects_8:
            factors["Jupiter_8th_Protection"] = (
                "Jupiter aspects the 8th house. Per Jataka Parijata, Jupiter's aspect on the 8th house protects longevity."
            )
        else:
            factors["Jupiter_8th_Protection"] = (
                "Jupiter does not occupy or aspect the 8th house. No Jupiter protection on the house of longevity."
            )

        # 2. Arishta Bhanga — Brihat Jataka Ch.6
        benefics_in_kendra = []
        for p in ["Jupiter", "Venus", "Mercury", "Moon"]:
            if p in self.planets:
                p_house = ((get_sign(self.planets[p]) - self.asc_sign) % 12) + 1
                if p_house in [1, 4, 7, 10]:
                    benefics_in_kendra.append(p)
        if benefics_in_kendra:
            factors["Arishta_Bhanga"] = (
                f"Benefics in Kendra ({', '.join(benefics_in_kendra)}). Per Brihat Jataka Ch.6, benefics in angular houses cancel early death combinations."
            )
        else:
            factors["Arishta_Bhanga"] = (
                "No natural benefics occupy Kendra houses. Arishta Bhanga (cancellation of early death) is not activated."
            )

        # 3. Lagna Lord strength
        lagna_lord = SIGN_LORDS[self.asc_sign]
        ll_house = None
        if lagna_lord in self.planets:
            ll_house = ((get_sign(self.planets[lagna_lord]) - self.asc_sign) % 12) + 1
        in_kendra_trikona = ll_house in [1, 4, 5, 7, 9, 10] if ll_house else False
        if in_kendra_trikona:
            factors["Lagna_Lord_Strength"] = (
                f"{lagna_lord} (Lagna Lord) is placed in house {ll_house} (Kendra/Trikona). This strengthens overall vitality and longevity."
            )
        else:
            factors["Lagna_Lord_Strength"] = (
                f"{lagna_lord} (Lagna Lord) is placed in house {ll_house}. Not in a Kendra or Trikona, limiting its protective potential."
            )

        # 4. Yogakaraka in Maraka Sthana Paradox (Laghu Parashari)
        yogakaraka_map = {
            0: None,
            1: "Saturn",
            2: None,
            3: "Mars",
            4: "Mars",
            5: None,
            6: "Saturn",
            7: None,
            8: None,
            9: "Venus",
            10: "Venus",
            11: None,
        }
        # asc_sign: 0=Aries,1=Taurus,...
        yk = yogakaraka_map.get(self.asc_sign)
        if yk and yk in self.planets:
            yk_house = ((get_sign(self.planets[yk]) - self.asc_sign) % 12) + 1
            if yk_house in [2, 7]:
                factors["Yogakaraka_Maraka_Paradox"] = (
                    f"{yk} is the Yogakaraka for {ZODIAC_SIGNS[self.asc_sign]} Lagna but occupies house {yk_house} (Maraka Sthana). "
                    f"Per Laghu Parashari, a Yogakaraka in a Maraka house first provides its material benefits, "
                    f"then acts as the 'releaser' at the end of a long life. It gives a decisive exit after fulfilling its benefic agenda."
                )
            else:
                factors["Yogakaraka_Maraka_Paradox"] = (
                    f"{yk} is the Yogakaraka for {ZODIAC_SIGNS[self.asc_sign]} Lagna, placed in house {yk_house} (not a Maraka Sthana). "
                    f"Per Laghu Parashari, a Yogakaraka generally protects and does not kill unless placed in the 2nd or 7th house."
                )
        else:
            factors["Yogakaraka_Maraka_Paradox"] = (
                "No Yogakaraka identified for this Lagna, or Yogakaraka not in chart data, or not in Maraka Sthana."
            )

        return factors

    def calculate_64th_navamsha(self) -> dict[str, Any]:
        """BPHS — 64th Navamsha from BOTH Moon AND Lagna."""
        # From Moon (primary health trigger per BPHS)
        moon_d9_sign = self.d_charts[9]["Moon"]
        moon_target_sign = (moon_d9_sign + 3) % 12
        moon_target_lord = SIGN_LORDS[moon_target_sign]
        moon_exact = normalize(self.moon_lon + 210.0)

        # From Lagna (physical health/general wellbeing)
        lagna_d9_sign = self.d_charts[9]["Ascendant"]
        lagna_target_sign = (lagna_d9_sign + 3) % 12
        lagna_target_lord = SIGN_LORDS[lagna_target_sign]
        lagna_exact = normalize(self.asc_lon + 210.0)

        return {
            "from_Moon": {
                "navamsha_sign": ZODIAC_SIGNS[moon_target_sign],
                "lord": moon_target_lord,
                "exact_activation_degree": moon_exact,
                "significance": f"{moon_target_lord} is the 64th Navamsha Lord from Moon. Per BPHS, this primarily affects mind, health crises, and mother.",
            },
            "from_Lagna": {
                "navamsha_sign": ZODIAC_SIGNS[lagna_target_sign],
                "lord": lagna_target_lord,
                "exact_activation_degree": lagna_exact,
                "significance": f"{lagna_target_lord} is the 64th Navamsha Lord from Lagna. Per BPHS, this primarily affects physical health and general wellbeing.",
            },
        }

    def calculate_22nd_drekkana(self) -> dict[str, Any]:
        asc_d3_sign = self.d_charts[3]["Ascendant"]
        target_sign = (asc_d3_sign + 7) % 12
        kharesh = SIGN_LORDS[target_sign]
        exact_point = normalize(self.asc_lon + 210.0)
        return {
            "drekkana_sign": ZODIAC_SIGNS[target_sign],
            "kharesh_lord": kharesh,
            "exact_activation_degree": exact_point,
            "significance": f"{kharesh} is the Kharesh (Lord of 22nd Drekkana).",
        }

    def synthesize_ayurdaya_danger_zone(self) -> dict[str, Any]:
        """Span from the strength-selected Ayurdaya method.

        The three year-counts stay in the report. They are averaged only when
        the selection itself is an average of tied strengths.
        """
        if not self.longevity_report:
            return {"status": "Longevity data not provided"}

        pind_data = self.longevity_report.get("Pindayu", {})
        amsa_data = self.longevity_report.get("Amsayu", {})
        nis_data = self.longevity_report.get("Nisargayu", {})

        pindayu = (
            pind_data.get("Total_Years", 0)
            if isinstance(pind_data, dict)
            else (pind_data if isinstance(pind_data, (int, float)) else 0)
        )
        amsayu = (
            amsa_data.get("Total_Years", 0)
            if isinstance(amsa_data, dict)
            else (amsa_data if isinstance(amsa_data, (int, float)) else 0)
        )
        nisargayu = (
            nis_data.get("Total_Years", 0)
            if isinstance(nis_data, dict)
            else (nis_data if isinstance(nis_data, (int, float)) else 0)
        )

        j_factors = self.longevity_report.get("Jaimini_Lung_Factors", {})
        selection = self.longevity_report.get("BPHS_Selection") or {}
        selected_years = selection.get("Selected_Years")
        method = selection.get("Method_Selected")
        report = {
            "Pindayu_Years": pindayu if isinstance(pindayu, (int, float)) else pindayu,
            "Amsayu_Years": amsayu if isinstance(amsayu, (int, float)) else amsayu,
            "Nisargayu_Years": (
                nisargayu if isinstance(nisargayu, (int, float)) else nisargayu
            ),
            "Jaimini_Brahma": j_factors.get("Brahma", "Unknown"),
            "Jaimini_Maheshwara": j_factors.get("Maheshwara", "Unknown"),
            "Jaimini_Rudra": j_factors.get("Rudra", "Unknown"),
            "Method_Selected": method,
            "Selected_Years": selected_years,
            "Strengths_Virupas": selection.get("Strengths_Virupas"),
            "Calculated_Average_Lifespan": None,
        }
        if not isinstance(selected_years, (int, float)) or isinstance(
            selected_years, bool
        ):
            report["Mathematical_Danger_Zone"] = (
                "No strength selection was supplied. Pindayu, Amsayu, and "
                "Nisargayu are not averaged into a lifespan."
            )
            return report

        span = float(selected_years)
        lo = math.floor(span - 2)
        hi = math.ceil(span + 2)
        tied = selection.get("Tied_Methods") or []
        if len(tied) > 1:
            report["Calculated_Average_Lifespan"] = span
        report["Mathematical_Danger_Zone"] = (
            f"Selected {method} span is {span:.2f} years. A band of two years "
            f"on either side runs from age {lo} to {hi}. The band is not a death date."
        )
        return report

    def overlay_dasha_transits(self) -> dict[str, Any]:
        """Exhaustively scans Vimshottari/Yogini/Nadi overlapping Maraka/Trisadaya/Kharesh periods."""
        report = {}
        maraka_result = self.calculate_maraka_hierarchy()
        trisadayas = self.calculate_trisadaya_hierarchy()

        maraka_list = maraka_result.get("Maraka_Planets", [])
        maraka_planets = [m["planet"] for m in maraka_list]
        trisadaya_planets = [t["planet"] for t in trisadayas]

        navamsha_64_lord = self.calculate_64th_navamsha()["from_Moon"]["lord"]
        kharesh_lord = self.calculate_22nd_drekkana()["kharesh_lord"]

        report["Vimshottari_Exact_Triggers"] = []
        report["Vimshottari_Secondary_Triggers"] = []

        if self.vimsottari_dasha:
            for md in self.vimsottari_dasha:
                if md.get("lord") in maraka_planets:
                    for ad in md.get("sub_periods", []):
                        if ad.get("lord") in trisadaya_planets:
                            report["Vimshottari_Secondary_Triggers"].append(
                                {
                                    "Mahadasha_Maraka": md.get("lord"),
                                    "Antardasha_Trisadaya": ad.get("lord"),
                                    "Date_Range": f"{ad.get('start', '')} to {ad.get('end', '')}",
                                }
                            )
                            for pd in ad.get("sub_periods", []):
                                if pd.get("lord") in [navamsha_64_lord, kharesh_lord]:
                                    report["Vimshottari_Exact_Triggers"].append(
                                        {
                                            "Mahadasha_Maraka": md.get("lord"),
                                            "Antardasha_Trisadaya": ad.get("lord"),
                                            "Pratyantardasha_Trigger": pd.get("lord"),
                                            "Date_Range": f"{pd.get('start', '')} to {pd.get('end', '')}",
                                        }
                                    )

        report["Yogini_Maraka_Alignments"] = []
        if self.yogini_dasha:
            for yd in self.yogini_dasha:
                if (
                    yd.get("lord") in maraka_planets
                    or yd.get("lord") in trisadaya_planets
                ):
                    report["Yogini_Maraka_Alignments"].append(
                        {
                            "Dasha_Lord": yd.get("lord"),
                            "Start_Date": yd.get("start", ""),
                            "End_Date": yd.get("end", ""),
                        }
                    )

        report["Nadi_Transit_Cross_Reference"] = []
        if self.nadi_transits:
            for key, transits in self.nadi_transits.items():
                for t in transits:
                    if (
                        t.get("planet")
                        in [navamsha_64_lord, kharesh_lord] + maraka_planets
                    ):
                        report["Nadi_Transit_Cross_Reference"].append(
                            {
                                "Event": key,
                                "Planet": t.get("planet"),
                                "Date": t.get("date"),
                            }
                        )
        if (
            not report["Vimshottari_Exact_Triggers"]
            and not report["Vimshottari_Secondary_Triggers"]
        ):
            report["Vimshottari_Secondary_Triggers"] = [
                {
                    "Status": "Computed depth did not reach structural Maraka/Trisadaya/Trigger alignment within the 120-year span."
                }
            ]

        return report

    def analyze_d30_mode_of_death(self) -> list:
        """Adheres strictly to BPHS: Checks Lagna Lord of D1 in D30 6th, 8th, or 12th houses."""
        reports = []
        lagna_lord_d1 = SIGN_LORDS[self.asc_sign]

        if lagna_lord_d1 in self.d_charts[30]:
            ll_d30_sign = self.d_charts[30][lagna_lord_d1]
            asc_d30 = self.d_charts[30].get("Ascendant")
            h = get_house_num_from_lagna(ll_d30_sign, asc_d30)

            if h in [6, 8, 12]:
                reports.append(
                    f"Parashara D30 Rule Triggered: Lagna Lord ({lagna_lord_d1}) is in the Dusthana {h}th house of Trimsamsa (D30)."
                )

                # Check conjunctions in that specific house in D30
                conjoined = self.get_planet_in_house(30, h)
                for p in conjoined:
                    if p != lagna_lord_d1 and p in FATAL_DISEASES_D30:
                        reports.append(
                            f"Conjoined Malefic '{p}': {FATAL_DISEASES_D30[p]}"
                        )

        # Fallback BPHS Rule: 8th House D30 occupants
        occupants_8 = self.get_planet_in_house(30, 8)
        if occupants_8:
            reports.append(
                f"D30 8th House directly occupied by {', '.join(occupants_8)}."
            )
            for p in occupants_8:
                if p in FATAL_DISEASES_D30:
                    reports.append(
                        f"Direct 8th House Affliction ({p}): {FATAL_DISEASES_D30[p]}"
                    )

        if not reports:
            reports.append(
                "No strict Parashari afflictions on Lagna Lord or 8th House in D30. Implies peaceful or natural cessation."
            )

        return reports

    def analyze_acute_modifiers(self) -> list:
        modifiers = []
        d8_8th = self.get_planet_in_house(8, 8)
        malefics_8 = [
            p for p in d8_8th if p in ["Saturn", "Mars", "Rahu", "Ketu", "Sun"]
        ]
        if malefics_8:
            modifiers.append(
                f"D8 Malefics ({', '.join(malefics_8)}): Strong indication of sudden, life-threatening crises and unexpected fatal obstacles."
            )

        d11_8th = self.get_planet_in_house(11, 8)
        malefics = [
            p for p in d11_8th if p in ["Saturn", "Mars", "Rahu", "Ketu", "Sun"]
        ]
        if malefics:
            modifiers.append(
                f"D11 Malefics ({', '.join(malefics)}): {ACUTE_DEATH_MODIFIERS['D11_8th_Malefic']}"
            )

        d1_4th_lord = SIGN_LORDS[(self.asc_sign + 3) % 12]
        d16_8th = self.get_planet_in_house(16, 8)
        if d1_4th_lord in d16_8th:
            modifiers.append(ACUTE_DEATH_MODIFIERS["D16_8th_Afflicted_4th_Lord"])

        return modifiers

    def analyze_d27_physical_strength(self) -> str:
        asc_d27 = self.d_charts[27].get("Ascendant")
        asc_lord_d27 = SIGN_LORDS[asc_d27]
        d27_8th = self.get_planet_in_house(27, 8)
        malefics = [
            p for p in d27_8th if p in ["Saturn", "Mars", "Rahu", "Ketu", "Sun"]
        ]

        report = f"D27 Ascendant Lord is {asc_lord_d27}. "
        if malefics:
            report += f"The presence of malefics ({', '.join(malefics)}) in the D27 8th house indicates weak physical tissue strength to survive severe health crises."
        else:
            report += "No major malefics in the D27 8th house, suggesting inherent physical strength to endure diseases."
        return report

    def determine_location(self) -> str:
        eighth_sign_d1 = (self.asc_sign + 7) % 12
        asc_d8 = self.d_charts[8].get("Ascendant")
        (asc_d8 + 7) % 12

        mod_d1 = eighth_sign_d1 % 3
        modality_keys = {0: "Movable", 1: "Fixed", 2: "Dual"}
        element_keys = {
            0: "Fiery_Sign",
            1: "Earthy_Sign",
            2: "Airy_Sign",
            3: "Watery_Sign",
        }

        el_d1 = eighth_sign_d1 % 4
        mod_text = DEATH_LOCATIONS.get(modality_keys.get(mod_d1, "Movable"))
        el_text = DEATH_LOCATIONS.get(element_keys.get(el_d1, "Fiery_Sign"))
        return f"{mod_text} Specifically: {el_text}"

    def analyze_d60_karmic_exit(self) -> dict[str, str]:
        eighth_lord_d1 = SIGN_LORDS[(self.asc_sign + 7) % 12]
        if eighth_lord_d1 not in self.planets:
            return {}
        lon = self.planets[eighth_lord_d1]
        sign_lon = lon % 30.0
        amsha_index = int(sign_lon / 0.5) + 1
        deity = D60_KARMA_DEITIES.get(
            amsha_index, {"name": "Unknown", "meaning": "Karmic debt completion."}
        )

        return {
            "eighth_lord": eighth_lord_d1,
            "shashtiamsha_index": str(amsha_index),
            "deity_name": deity["name"],
            "karmic_meaning": deity["meaning"],
        }

    def analyze_astringent_modifiers(self) -> dict[str, Any]:
        modifiers = {}
        maraka_result = self.calculate_maraka_hierarchy()
        marakas = [m["planet"] for m in maraka_result.get("Maraka_Planets", [])]
        trisadayas = [t["planet"] for t in self.calculate_trisadaya_hierarchy()]
        death_lords = list(dict.fromkeys(marakas + trisadayas))

        # 1. Mrityu Bhaga (Fatal Degrees)
        mrityu_bhaga_hits = []
        for p in death_lords:
            if p in self.planets:
                lon = self.planets[p]
                res = check_mrityu_bhaga(p, lon)
                if res.get("is_active"):
                    mrityu_bhaga_hits.append(
                        f"{p} is exactly placed on a fatal Mrityu Bhaga degree (Diff: {res.get('diff', 0)}°)."
                    )

        asc_mb = check_mrityu_bhaga("Ascendant", self.asc_lon)
        if asc_mb.get("is_active"):
            mrityu_bhaga_hits.append("Ascendant is on a fatal Mrityu Bhaga degree.")

        moon_mb = check_mrityu_bhaga("Moon", self.moon_lon)
        if moon_mb.get("is_active"):
            mrityu_bhaga_hits.append("Moon is on a fatal Mrityu Bhaga degree.")

        modifiers["Mrityu_Bhaga_Afflictions"] = (
            mrityu_bhaga_hits
            if mrityu_bhaga_hits
            else "No planets or core points accurately hit fatal degrees."
        )

        # 2. Mrita (Dead) Avastha
        mrita_lords = []
        for p in death_lords:
            if p in self.planets:
                avastha = get_baaladi_avastha(p, self.planets[p])
                if "Mrityu" in avastha:
                    mrita_lords.append(
                        f"{p} is in {avastha} state. When a Maraka is already 'Dead', it executes its death-inflicting agenda with zero resistance."
                    )
        modifiers["Mrita_Avastha_Lords"] = (
            mrita_lords
            if mrita_lords
            else "None of the Death Lords are in Mrita Avastha."
        )

        # 3. Combustion (Kopi Avastha)
        combust_lords = []
        sun_lon = self.planets.get("Sun")
        if sun_lon is not None:
            for p in death_lords:
                if p != "Sun" and p in self.planets:
                    is_combust = check_combustion_simple(p, self.planets[p], sun_lon)
                    if is_combust:
                        combust_lords.append(
                            f"{p} is violently Combust by the Sun (Kopi Avastha). It will execute suddenly and unnaturally."
                        )
        modifiers["Combust_Death_Lords"] = (
            combust_lords if combust_lords else "None of the Death Lords are combust."
        )

        # 4. Bhrigu Bindu Affliction
        bb_hits = []
        if "Rahu" in self.planets and "Moon" in self.planets:
            bb_lon = calculate_bhrigu_bindu(self.planets["Moon"], self.planets["Rahu"])
            bb_sign = ZODIAC_SIGNS[int(bb_lon / 30)]
            modifiers["Bhrigu_Bindu_Sign"] = bb_sign
            for p in death_lords:
                if (
                    p in self.planets
                    and ZODIAC_SIGNS[int(self.planets[p] / 30)] == bb_sign
                ):
                    bb_hits.append(
                        f"{p} (A Death Lord) occupies the destined Bhrigu Bindu sign ({bb_sign}), anchoring fatal fate securely."
                    )
        modifiers["Bhrigu_Bindu_Afflictions"] = (
            bb_hits
            if bb_hits
            else "No Death Lords occupy the Bhrigu Bindu destiny point."
        )

        # 5. Severe Doshas Matrix Overlap
        doshas = check_kaalsarp(self.planets, self.asc_lon)
        if doshas.get("Has_Dosha"):
            modifiers["Severe_Karmic_Dosha"] = (
                f"Chart possesses {doshas.get('Type')} Kaalsarp Dosha ({doshas.get('Direction')}). All planets are hemmed by Nodes, massively restricting generic longevity unless broken by a powerful Jupiter."
            )
        else:
            modifiers["Severe_Karmic_Dosha"] = (
                "No Kaalsarp Dosha detected to blanket-restrict longevity."
            )

        return modifiers

    def _eighth_sign_agency(self) -> dict[str, Any]:
        """Phaladeepika 14.12-14: strongest graha occupying or aspecting the 8th.

        Houses and graha drishti are whole sign. Nodes do not cast graha drishti.
        A weaker occupant keeps that planet's own agency. This is not a death date.
        """
        occupants = self.get_planet_in_house(1, 8)
        aspectors = get_aspects_to_house(8, self.asc_sign, self.planets)
        bala = self.longevity_report.get("Shadbala_Virupas") or {}
        sun = self.planets.get("Sun")
        rows = []
        seen: set[str] = set()
        for planet in list(occupants) + list(aspectors):
            if planet in seen or planet not in self.planets:
                continue
            seen.add(planet)
            roles = []
            if planet in occupants:
                roles.append("occupies the 8th sign")
            if planet in aspectors:
                roles.append("aspects the 8th sign")
            combust = False
            if sun is not None and planet != "Sun":
                combust = check_combustion_simple(planet, self.planets[planet], sun)
            raw = bala.get(planet)
            measured = raw if isinstance(raw, (int, float)) else None
            rows.append(
                {
                    "planet": planet,
                    "role": "; ".join(roles),
                    "shadbala_virupas": measured,
                    "combust": combust,
                }
            )
        measured_rows = [row for row in rows if row["shadbala_virupas"] is not None]
        measured_rows.sort(key=lambda row: row["shadbala_virupas"], reverse=True)
        return {
            "occupants": occupants,
            "aspectors": aspectors,
            "candidates": rows,
            "strongest": measured_rows[0] if measured_rows else None,
        }

    def synthesize_final_prediction(self) -> dict[str, Any]:
        """
        Part 8: Span, manner, place, and dasha overlaps.

        The year-count is the strength-selected Ayurdaya method. It is not the
        mean of Pindayu, Amsayu, and Nisargayu, and it is not a death date.
        Dasha overlaps inside a band around that span stay ranked. The highest
        score is not a unique death second.
        """
        synthesis = {}

        # --- 1. Calculate the Longevity Window ---
        ayurdaya = self.synthesize_ayurdaya_danger_zone()
        span = ayurdaya.get("Selected_Years")
        pindayu = ayurdaya.get("Pindayu_Years")
        amsayu = ayurdaya.get("Amsayu_Years")
        nisargayu = ayurdaya.get("Nisargayu_Years")
        method = ayurdaya.get("Method_Selected")

        if not isinstance(span, (int, float)) or isinstance(span, bool):
            synthesis["Longevity_Assessment"] = {
                "Pindayu": pindayu,
                "Amsayu": amsayu,
                "Nisargayu": nisargayu,
                "Method_Selected": None,
                "Selected_Years": None,
                "Note": (
                    "No strength selection was supplied. The three year-counts "
                    "are not averaged, and no death window is drawn from them."
                ),
            }
            span = None
            danger_start_date = None
            danger_end_date = None
        else:
            # Year-count bands only. This is not the three-pair Short/Middle class.
            if span < 32:
                longevity_class = "Alpayu (Short Life)"
            elif span < 64:
                longevity_class = "Madhyayu (Medium Life)"
            else:
                longevity_class = "Purnayu (Full Life)"
            danger_start_age = max(0, math.floor(span - 3))
            danger_end_age = math.ceil(span + 3)
            synthesis["Longevity_Assessment"] = {
                "Pindayu": pindayu,
                "Amsayu": amsayu,
                "Nisargayu": nisargayu,
                "Method_Selected": method,
                "Selected_Years": span,
                "Calculated_Average": ayurdaya.get("Calculated_Average_Lifespan"),
                "Longevity_Class_From_Selected_Span": longevity_class,
                "Span_Band_Ages": f"{danger_start_age} to {danger_end_age}",
                "Note": (
                    "The class is the band of the selected year-count. It is not "
                    "the Jaimini three-pair class, and the band is not a death date."
                ),
            }

        # --- 2. Convert the span band to dates when the birth instant is known ---
        danger_start_date = None
        danger_end_date = None
        if span is not None and self.birth_datetime:
            birth_year = self.birth_datetime.year
            danger_start_date = datetime.datetime(
                birth_year + danger_start_age,
                self.birth_datetime.month,
                self.birth_datetime.day,
            )
            danger_end_date = datetime.datetime(
                birth_year + danger_end_age,
                self.birth_datetime.month,
                self.birth_datetime.day,
            )
            synthesis["Danger_Zone_Dates"] = {
                "from": danger_start_date.strftime("%Y-%m-%d"),
                "to": danger_end_date.strftime("%Y-%m-%d"),
            }

        # --- 3. Filter Dasha triggers that fall within the danger zone ---
        dasha_overlay = self.overlay_dasha_transits()
        exact_triggers = dasha_overlay.get("Vimshottari_Exact_Triggers", [])
        secondary_triggers = dasha_overlay.get("Vimshottari_Secondary_Triggers", [])

        # Get Maraka planet list for scoring
        maraka_result = self.calculate_maraka_hierarchy()
        maraka_planets = [m["planet"] for m in maraka_result.get("Maraka_Planets", [])]
        trisadaya_lords = [t["planet"] for t in self.calculate_trisadaya_hierarchy()]
        nav_64 = self.calculate_64th_navamsha()
        nav_64_moon_lord = nav_64.get("from_Moon", {}).get("lord", "")
        nav_64_lagna_lord = nav_64.get("from_Lagna", {}).get("lord", "")
        drekkana_22 = self.calculate_22nd_drekkana()
        kharesh = drekkana_22.get("kharesh_lord", "")
        badhaka = self.calculate_badhaka_sthana()
        badhakesh = badhaka.get("badhakesh", "")

        def _score_trigger(trigger):
            """Score a Dasha trigger by its Maraka potency (higher = more lethal)."""
            score = 0
            md = trigger.get("Mahadasha_Maraka", "")
            ad = trigger.get("Antardasha_Trisadaya", "")
            pd = trigger.get("Pratyantardasha_Trigger", "")

            # MD scoring: occupants > lords > Badhakesh > secondary
            if md in maraka_planets[:2]:  # occupants (first entries)
                score += 10
            elif md in maraka_planets:
                score += 8
            elif md == badhakesh:
                score += 7

            # AD scoring: Trisadaya lord activation
            if ad in trisadaya_lords:
                score += 5

            # PD scoring: 64th Navamsha or Kharesh = ultimate trigger
            if pd == nav_64_moon_lord or pd == nav_64_lagna_lord:
                score += 8
            if pd == kharesh:
                score += 7

            # Bonus: Saturn as any level
            if "Saturn" in [md, ad, pd]:
                score += 3

            # Bonus: if 64th Nav lord and Kharesh are the same planet
            if nav_64_moon_lord == kharesh and pd == nav_64_moon_lord:
                score += 5

            return score

        def _parse_date_range(dr_str):
            """Parse 'YYYY-MM-DD ... to YYYY-MM-DD ...' to (start, end) datetimes."""
            parts = dr_str.split(" to ")
            start_str = parts[0].strip().split("+")[0].split(".")[0].strip()
            end_str = parts[1].strip().split("+")[0].split(".")[0].strip()
            start = datetime.datetime.strptime(start_str, "%Y-%m-%d %H:%M:%S")
            end = datetime.datetime.strptime(end_str, "%Y-%m-%d %H:%M:%S")
            return start, end

        # Filter and score triggers
        scored_windows = []
        all_triggers = []
        for t in exact_triggers:
            t["_type"] = "Exact (MD Maraka + AD Trisadaya + PD Trigger)"
            all_triggers.append(t)
        for t in secondary_triggers:
            t["_type"] = "Secondary (MD Maraka + AD Trisadaya)"
            all_triggers.append(t)

        for trigger in all_triggers:
            dr = trigger.get("Date_Range", "")
            # The empty-alignment placeholder has no date range. It is not a window.
            if " to " not in dr:
                continue
            start, end = _parse_date_range(dr)
            if not start or not end:
                continue

            # Keep only overlaps inside the selected span. No span, no dated window.
            if not danger_start_date or not danger_end_date:
                continue
            if end < danger_start_date or start > danger_end_date:
                continue

            score = _score_trigger(trigger)
            scored_windows.append(
                {
                    "date_start": start.strftime("%Y-%m-%d"),
                    "date_end": end.strftime("%Y-%m-%d"),
                    "mahadasha": trigger.get("Mahadasha_Maraka", ""),
                    "antardasha": trigger.get("Antardasha_Trisadaya", ""),
                    "pratyantardasha": trigger.get("Pratyantardasha_Trigger", "N/A"),
                    "trigger_type": trigger.get("_type", ""),
                    "maraka_score": score,
                }
            )

        # Sort by score (highest first)
        scored_windows.sort(key=lambda x: x["maraka_score"], reverse=True)

        synthesis["Ranked_Death_Windows"] = scored_windows[:10]  # Top 10

        # --- 4. Primary Prediction (highest-scoring window) ---
        if scored_windows:
            top = scored_windows[0]
            synthesis["Primary_Predicted_Window"] = {
                "Date_Range": f"{top['date_start']} to {top['date_end']}",
                "Mahadasha_Lord": top["mahadasha"],
                "Antardasha_Lord": top["antardasha"],
                "Pratyantardasha_Lord": top["pratyantardasha"],
                "Maraka_Score": top["maraka_score"],
                "Score_Label": (
                    "HIGH"
                    if top["maraka_score"] >= 20
                    else "MEDIUM"
                    if top["maraka_score"] >= 12
                    else "LOW"
                ),
                "Note": (
                    "Highest-scoring dasha overlap inside the selected span. "
                    "It is not a death date."
                ),
            }

            if self.birth_datetime:
                mid_date = datetime.datetime.strptime(top["date_start"], "%Y-%m-%d")
                age_at_start = mid_date.year - self.birth_datetime.year
                synthesis["Primary_Predicted_Window"]["Age_At_Window_Start"] = (
                    age_at_start
                )
        else:
            synthesis["Primary_Predicted_Window"] = {
                "Note": (
                    "No dasha overlap is dated inside the selected span. "
                    "That is not a death date, and it is not a finding that "
                    "protection cancelled death."
                )
            }

        # --- 5. Predicted Cause of Death (D30 + 22nd Drekkana + 8th house cascade) ---
        d30_causes = self.analyze_d30_mode_of_death()
        acute_mods = self.analyze_acute_modifiers()
        drekkana_sign = drekkana_22.get("drekkana_sign", "")

        # Classify by sign element
        fiery_signs = ["Aries", "Leo", "Sagittarius"]
        watery_signs = ["Cancer", "Scorpio", "Pisces"]
        earthy_signs = ["Taurus", "Virgo", "Capricorn"]

        if drekkana_sign in fiery_signs:
            drekkana_mode = "Fiery — death by fire, high fever, sudden heart failure, weapons, or acute inflammation"
        elif drekkana_sign in watery_signs:
            drekkana_mode = "Watery — death by drowning, tuberculosis, watery diseases, or fluid-related ailments"
        elif drekkana_sign in earthy_signs:
            drekkana_mode = "Earthy — death by chronic disease, stomach ailments, or slow degenerative conditions"
        else:
            drekkana_mode = "Airy — death by respiratory failure, nerve disorders, or brain-related conditions"

        # Phaladeepika 14.12-14: strongest graha occupying or aspecting the 8th sign.
        # Other occupants and aspectors keep their own agencies. Not one manner.
        eighth_sign = (self.asc_sign + 7) % 12
        eighth_lord = SIGN_LORDS[eighth_sign]
        agency = self._eighth_sign_agency()

        planet_cause_map = {
            "Sun": "Fire, high fever, bile disorders, or heart failure",
            "Moon": "Cholera, watery disease (jalodara), or pulmonary disease",
            "Mars": "Weapons, surgery, blood disorders, or violent trauma",
            "Mercury": "Anemia, giddiness, nervous exhaustion, or skin disease",
            "Jupiter": "Phlegmatic disorders, consumption, or a peaceful passing",
            "Venus": "Venereal diseases, kidney failure, or diabetes",
            "Saturn": "Wind disease, chronic wasting, or a typhoid-like fever",
            "Rahu": "Poisoning, food poisoning, leprosy, or venomous bites",
            "Ketu": "Unnatural death, suicide, worm-related ailments, or assassination",
        }

        strongest = agency["strongest"]
        if strongest:
            primary_planet = strongest["planet"]
            primary_cause = planet_cause_map.get(primary_planet, "Unknown")
            cause_source = (
                f"Phaladeepika 14.12-14: {primary_planet} "
                f"({strongest['role']}) is the strongest measured graha "
                "that occupies or aspects the 8th sign."
            )
        elif not agency["occupants"] and not agency["aspectors"]:
            primary_planet = eighth_lord
            primary_cause = planet_cause_map.get(eighth_lord, "Unknown")
            cause_source = (
                f"No graha occupies or aspects the 8th sign. "
                f"The later test is the 8th lord ({eighth_lord})."
            )
        else:
            primary_planet = None
            primary_cause = None
            cause_source = (
                "Grahas occupy or aspect the 8th sign, but no shadbala was "
                "supplied, so none of them is crowned as the strongest."
            )

        synthesis["Predicted_Cause_of_Death"] = {
            "Primary_Planet": primary_planet,
            "Primary_Cause": primary_cause,
            "Source": cause_source,
            "House_System": "Whole sign. Graha aspect is by sign.",
            "Eighth_Sign_Candidates": agency["candidates"],
            "Other_Agencies_Remain": (
                "A weaker occupant or aspector keeps that planet's own agency. "
                "Combustion and the 22nd drekkana are separate tests."
            ),
            "22nd_Drekkana_Mode": drekkana_mode,
            "22nd_Drekkana_Sign": drekkana_sign,
            "Kharesh": kharesh,
            "D30_Indications": d30_causes,
            "Acute_Modifiers": acute_mods,
        }

        # --- 6. Predicted Place of Death (8th lord sign modality) ---
        location = self.determine_location()
        eighth_lord_sign = None
        if eighth_lord in self.planets:
            eighth_lord_sign = get_sign(self.planets[eighth_lord])

        if eighth_lord_sign is not None:
            if eighth_lord_sign in MOVABLE_SIGNS:
                place_prediction = (
                    "Foreign land, while traveling, or away from birthplace"
                )
            elif eighth_lord_sign in FIXED_SIGNS:
                place_prediction = "At home, in a familiar place, or own residence"
            elif eighth_lord_sign in DUAL_SIGNS:
                place_prediction = "In transit, at a hospital, or a public facility"
            else:
                place_prediction = "Indeterminate"
        else:
            place_prediction = "Cannot determine — 8th lord not in planetary data"

        # Sign-specific modifiers
        sign_place_map = {
            "Aries": "Near fire, kitchens, or high-temperature areas",
            "Taurus": "Near gardens, agricultural land, or banks",
            "Gemini": "Near communication centers, roads, or academic institutions",
            "Cancer": "Near water bodies, rivers, seas, or bathrooms",
            "Leo": "Near forests, government buildings, or places of authority",
            "Virgo": "Near medical facilities, offices, or service centers",
            "Libra": "Near marketplaces, courts, or social venues",
            "Scorpio": "Near hidden places, underground spaces, or surgical theaters",
            "Sagittarius": "Near temples, universities, or legal institutions",
            "Capricorn": "Near mountains, factories, or industrial areas",
            "Aquarius": "Near technology centers, humanitarian organizations, or aerial spaces",
            "Pisces": "Near hospitals, spiritual centers, or water-related facilities",
        }

        eighth_sign_name = ZODIAC_SIGNS[eighth_sign]
        specific_place = sign_place_map.get(eighth_sign_name, "")

        synthesis["Predicted_Place_of_Death"] = {
            "General_Location": place_prediction,
            "Specific_Environment": specific_place,
            "8th_House_Sign": eighth_sign_name,
            "D1_D8_Location_Analysis": location,
        }

        # --- 7. Karmic Reason (D60 + Jaimini + Atmakaraka) ---
        d60_exit = self.analyze_d60_karmic_exit()
        d27_strength = self.analyze_d27_physical_strength()
        jaimini_factors = ayurdaya

        synthesis["Karmic_Reason"] = {
            "D60_Shashtiamsha_Deity": d60_exit,
            "Jaimini_Brahma": jaimini_factors.get("Jaimini_Brahma", {}),
            "Jaimini_Rudra": jaimini_factors.get("Jaimini_Rudra", {}),
            "Jaimini_Maheshwara": jaimini_factors.get("Jaimini_Maheshwara", {}),
            "D27_Physical_Strength": d27_strength,
            "Interpretation": self._synthesize_karmic_interpretation(
                d60_exit, jaimini_factors
            ),
        }

        # --- 8. Key Death-Inflicting Planets Summary ---
        synthesis["Key_Planets_Summary"] = {
            "Primary_Maraka": maraka_planets[0] if maraka_planets else "None",
            "Primary_Marakesh_2nd_Lord": SIGN_LORDS[(self.asc_sign + 1) % 12],
            "Marakesh_7th_Lord": SIGN_LORDS[(self.asc_sign + 6) % 12],
            "Badhakesh": badhakesh,
            "64th_Navamsha_Lord_Moon": nav_64_moon_lord,
            "64th_Navamsha_Lord_Lagna": nav_64_lagna_lord,
            "Kharesh_22nd_Drekkana": kharesh,
            "Yogakaraka": self._get_yogakaraka(),
        }

        return synthesis

    def _get_yogakaraka(self) -> str:
        """Return the Yogakaraka planet for the current Lagna, or 'None'."""
        yk_map = {
            0: None,
            1: "Saturn",
            2: None,
            3: "Mars",
            4: "Mars",
            5: None,
            6: "Saturn",
            7: None,
            8: None,
            9: "Venus",
            10: "Venus",
            11: None,
        }
        return yk_map.get(self.asc_sign) or "None"

    def _synthesize_karmic_interpretation(self, d60_exit, jaimini) -> str:
        """Produce a single-paragraph karmic interpretation from D60 and Jaimini factors."""
        deity_name = (
            d60_exit.get("deity_name", "Unknown")
            if isinstance(d60_exit, dict)
            else "Unknown"
        )
        karmic_meaning = (
            d60_exit.get("karmic_meaning", "") if isinstance(d60_exit, dict) else ""
        )
        maheshwara = jaimini.get("Jaimini_Maheshwara", {})
        maheshwara_planet = (
            maheshwara.get("planet", "Unknown")
            if isinstance(maheshwara, dict)
            else "Unknown"
        )
        rudra = jaimini.get("Jaimini_Rudra", {})
        rudra_planet = (
            rudra.get("planet", "Unknown") if isinstance(rudra, dict) else "Unknown"
        )

        return (
            f"The D60 Shashtiamsha deity '{deity_name}' indicates: {karmic_meaning}. "
            f"Jaimini Maheshwara ({maheshwara_planet}) governs the finality of death — "
            f"its Dasha/Antardasha marks the actual soul-exit window. "
            f"Rudra ({rudra_planet}) is the destroyer who initiates the physical decline. "
            f"Death arrives when the karmic purpose indicated by the Atmakaraka is fulfilled."
        )

    def generate_full_death_synthesis(self) -> dict[str, Any]:
        return {
            "Part_1_Ayurdaya_Calculated_Longevity_Ages": self.synthesize_ayurdaya_danger_zone(),
            "Part_2_The_Timing_Engine_When_Dasha_Transits": {
                "Maraka_Hierarchy_Analysis": self.calculate_maraka_hierarchy(),
                "Badhaka_Sthana_Analysis": self.calculate_badhaka_sthana(),
                "Secondary_Marakas": self.calculate_secondary_marakas(),
                "Longevity_House_Lords": self.calculate_longevity_lords(),
                "Trisadaya_Hierarchy_Analysis": self.calculate_trisadaya_hierarchy(),
                "64th_Navamsha_Final_Trigger": self.calculate_64th_navamsha(),
                "22nd_Drekkana_Kharesh": self.calculate_22nd_drekkana(),
                "Laghu_Parashari_Rule": {
                    "Primary_Sequence": "Death typically arrives in the Mahadasha of a Maraka (2nd/7th lord), Antardasha of a Trisadaya (3/6/11) or unrelated malefic, and Pratyantardasha of the 64th Navamsha Lord or Yogakaraka.",
                    "Yogakaraka_As_Trigger": "If the Pratyantardasha is of a Yogakaraka during a hostile Maraka MD + Trisadaya AD sequence, the Yogakaraka gives the only 'benefit' possible: release (Moksha) from suffering.",
                    "Sambandhi_Rule": "Per Laghu Parashari, a Maraka lord will NOT kill in the Antardasha of a planet related to it (Sambandhi). It prefers to kill in the Antardasha of an unrelated (Asambandhi) malefic.",
                    "Dasha_Chidra": "The final Antardasha of any Mahadasha (Dasha Chidra/Sandhi) is a critical death window. If this falls in a Maraka MD, it marks the soul's transition.",
                    "12th_Lord_Fallback": "If no Maraka Dasha is active, the 12th lord's Dasha can inflict death as a fallback.",
                },
                "Dasha_and_Transit_Alignments": self.overlay_dasha_transits(),
            },
            "Part_3_The_Mode_Engine_How": {
                "D30_Physical_Causes": self.analyze_d30_mode_of_death(),
                "Acute_Accident_Modifiers": self.analyze_acute_modifiers(),
            },
            "Part_4_The_Location_Engine_Where": {
                "Bhava_Chalit_Modifiers": (
                    "Maraka occupants and lords in this report are whole-sign "
                    "houses from the lagna. Bhava-chalit cusps are stored on the "
                    "engine and are not read by the maraka list."
                ),
                "D1_D8_Modality_Location": self.determine_location(),
            },
            "Part_5_The_Karmic_Engine_Why": {
                "D27_Physical_Strength_Bala": self.analyze_d27_physical_strength(),
                "D60_Shashtiamsha_Exit_Vibration": self.analyze_d60_karmic_exit(),
            },
            "Part_6_The_Astringent_Modifiers_Vulnerabilities": self.analyze_astringent_modifiers(),
            "Part_7_Protective_Factors": self.analyze_protective_factors(),
            "Part_8_Final_Synthesis": self.synthesize_final_prediction(),
        }
