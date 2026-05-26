from astrology.constants import (
    CHALDEAN_CHARMAP,
    FINGER_MAPPING,
    FRIENDLY_SIGNS_MAPPING,
    GEMSTONE_MAPPING,
    GHATAK_TABLE,
    LUCKY_NUMBERS_MAPPING,
    METAL_MAPPING,
    NAKSHATRA_ATTRS,
    NAKSHATRA_SOUNDS,
    PAYA_NAKSHATRA_MAPPING,
    PYTHAGOREAN_CHARMAP,
    SIGN_LORDS,
    TATVA_MAPPING,
    VARNA_MAPPING,
    VASHYA_MAPPING,
    VEDIC_NUMEROLOGY_RELATIONSHIPS,
)
from astrology.constants import (
    FUNCTIONAL_BENEFICS_MAPPING as FB,
)
from astrology.constants import (
    PLANETS_LIST as PL,
)
from astrology.constants import (
    YOGAKARAKA_MAPPING as YK,
)
from astrology.utils import get_functional_nature

# ==============================================================================
# HELPERS
# ==============================================================================


def calculate_avkahada_chakra(moon_lon, moon_sig, nak_idx, nak_pada):
    at = NAKSHATRA_ATTRS.get(nak_idx, {})
    v = VARNA_MAPPING
    vss = VASHYA_MAPPING

    # Capricorn Split Logic (0-15 = Chatushpad, 15-30 = Jalchar)
    actual_vashya = vss.get(moon_sig, "?")
    if moon_sig == 9:  # Capricorn
        deg_in_sign = moon_lon % 30
        if deg_in_sign < 15:
            actual_vashya = "Chatushpad"
        else:
            actual_vashya = "Jalchar"

    t = TATVA_MAPPING
    y = "Parbhaag" if nak_idx >= 17 else ("Madhya" if nak_idx >= 5 else "Poorva")
    s = NAKSHATRA_SOUNDS[nak_idx][nak_pada - 1] if 1 <= nak_pada <= 4 else "?"

    # Paya Logic: Dual method (Nakshatra-based & House-based)
    paya_nak = get_paya(nak_idx, "nakshatra")
    # For now, we output the Nakshatra Paya. House Paya is supported in high-level modules.

    return {
        "Varna": v.get(moon_sig, "?"),
        "Vashya": actual_vashya,
        "Yoni": at.get("yoni", "-"),
        "Gana": at.get("gana", "-"),
        "Nadi": at.get("nadi", "-"),
        "Symbol": at.get("symbol", "-"),
        "Name_Alphabet": s,
        "Tatva": t.get(moon_sig, "?"),
        "Yunja": y,
        "Paya": paya_nak,
    }


def get_paya(idx, method="nakshatra"):
    if method == "nakshatra":
        m = PAYA_NAKSHATRA_MAPPING
        if idx in m:
            return m[idx]
        return "Copper" if 17 <= idx <= 25 else "Silver"
    return {
        1: "Gold",
        6: "Gold",
        11: "Gold",
        2: "Silver",
        5: "Silver",
        9: "Silver",
        3: "Copper",
        7: "Copper",
        10: "Copper",
    }.get(idx, "Iron")


# ==============================================================================
# GHATAK
# ==============================================================================


def get_ghatak_details(moon_sig):
    d = GHATAK_TABLE.get(moon_sig, {}).copy()
    bp = [
        p
        for p in PL
        if p not in ["Rahu", "Ketu"] and "Malefic" in get_functional_nature(p, moon_sig)
    ]
    if bp:
        d["Bad_Planets"] = ", ".join(bp) + " (Calc)"
    return d


# ==============================================================================
# FAVOURABLE
# ==============================================================================


def get_favourable_points(lagna_sig, moon_sig, name_str="User", birth_date=None):
    ll, _rl = SIGN_LORDS[lagna_sig], SIGN_LORDS[moon_sig]
    yk_raw = YK.get(lagna_sig, FB.get(lagna_sig, ll))
    yk_raw if isinstance(yk_raw, str) else yk_raw[0]
    gs = {
        k: {
            "Type": t,
            "Stone": GEMSTONE_MAPPING.get(pl, "?"),
            "Planet": pl,
            "Metal": METAL_MAPPING.get(pl, "?"),
            "Finger": FINGER_MAPPING.get(pl, "Ring"),
            "Mantra": f"Om {pl[:3]} Namah",
        }
        for k, pl, t in [
            ("Life_Stone", ll, "Life Stone"),
            ("Lucky_Stone", SIGN_LORDS[(lagna_sig + 8) % 12], "Lucky Stone"),
            ("Benefic_Stone", SIGN_LORDS[(lagna_sig + 4) % 12], "Benefic Stone"),
        ]
    }
    ln = LUCKY_NUMBERS_MAPPING.get(lagna_sig, "")
    FRIENDLY_SIGNS_MAPPING.get(lagna_sig, "")
    gp = ", ".join(
        [
            p
            for p in PL
            if p not in ["Rahu", "Ketu"]
            and (
                "Benefic" in get_functional_nature(p, lagna_sig)
                or "Yogakaraka" in get_functional_nature(p, lagna_sig)
            )
        ]
    )

    num = {}
    if birth_date:
        d, m, y = birth_date

        def red(n):
            return n if n <= 9 else red(sum(int(x) for x in str(n)))

        rd, dst, nmv = (
            red(d),
            red(d + m + y),
            sum(
                {
                    "A": 1,
                    "I": 1,
                    "J": 1,
                    "Q": 1,
                    "Y": 1,
                    "B": 2,
                    "K": 2,
                    "R": 2,
                    "C": 3,
                    "G": 3,
                    "L": 3,
                    "S": 3,
                    "D": 4,
                    "M": 4,
                    "T": 4,
                    "E": 5,
                    "H": 5,
                    "N": 5,
                    "X": 5,
                    "U": 6,
                    "V": 6,
                    "W": 6,
                    "O": 7,
                    "Z": 7,
                    "F": 8,
                    "P": 8,
                }.get(c, 0)
                for c in name_str.upper().replace(" ", "")
            ),
        )

        # Authentic Vedic Numerology (Sankhya Sastra) based on Planetary Relationships
        # 1:Sun, 2:Moon, 3:Jup, 4:Rahu, 5:Mer, 6:Ven, 7:Ketu, 8:Sat, 9:Mars

        # Name Number Calculation (Chaldean & Pythagorean)
        def get_name_num(method="chaldean"):
            name = name_str.upper().replace(" ", "")
            if method == "chaldean":
                # Chaldean: A=1, B=2, C=3, D=4, E=5, F=8, G=3, H=5, I=1, J=1, K=2, L=3, M=4, N=5, O=7, P=8, Q=1, R=2, S=3, T=4, U=6, V=6, W=6, X=5, Y=1, Z=7
                charmap = CHALDEAN_CHARMAP
            else:
                # Pythagorean: A=1..9
                charmap = PYTHAGOREAN_CHARMAP
            return red(sum(charmap.get(c, 0) for c in name))

        # Vedic Friendly/Enemy Table (Sankhya Sastra)
        # Source: Authoritative Vedic texts (same as Planetary Friendship)
        # Vedic Friendly/Enemy Table (Sankhya Sastra)
        # Source: Authoritative Vedic texts (same as Planetary Friendship)
        vedic_rels = VEDIC_NUMEROLOGY_RELATIONSHIPS

        # Override for specific radical 7 context to align with AstroSage North Indian variant if needed
        # But keeping STRICT Vedic table primarily.

        rels = vedic_rels.get(rd, {"Friends": "", "Neutral": "", "Enemy": ""})

        num = {
            "Name_Number": red(nmv),  # Default (Method used in previous code)
            "Name_Number_Chaldean": get_name_num("chaldean"),
            "Name_Number_Pythagorean": get_name_num("pythagorean"),
            "Radical_Number": rd,
            "Radical_Ruler": {
                1: "Sun",
                2: "Moon",
                3: "Jupiter",
                4: "Rahu",
                5: "Mercury",
                6: "Venus",
                7: "Ketu",
                8: "Saturn",
                9: "Mars",
            }.get(rd, "?"),
            "Destiny_Number": dst,
            "Friendly_Numbers": rels["Friends"],
            "Evil_Numbers": rels["Enemy"],
            "Neutral_Numbers": rels["Neutral"],
        }

    return {
        "Numerology": num,
        "Gemstones": {
            k: {**v, "Mantra": f"Om {v['Planet'][:3]} Namah"} for k, v in gs.items()
        },
        "Astrological_Points": {
            "Yogakaraka": str(yk_raw),
            "Lucky_Numbers": ln,
            # Correct Lucky Days based on lagna_sig (astrology.constants uses 0-index)
            # Taurus = index 1, correct days = Wed, Fri (Venus rulership)
            "Lucky_Days": {
                0: "Tue, Sun, Mon",  # Aries: Mars, Sun
                1: "Wed, Fri, Sat",  # Taurus: Mercury, Venus, Saturn (Saturn is Yogakaraka)
                2: "Wed, Fri, Mon",  # Gemini: Mercury, Venus, Moon
                3: "Tue, Mon",  # Cancer: Mars, Moon
                4: "Sun, Tue, Mon",  # Leo: Sun, Mars, Moon
                5: "Wed, Fri, Sat",  # Virgo: Mercury, Venus, Saturn
                6: "Fri, Wed, Sat",  # Libra: Venus, Mercury, Saturn
                7: "Tue, Thu, Mon",  # Scorpio: Mars, Jupiter, Moon
                8: "Sun, Tue, Thu",  # Sagittarius: Sun, Mars, Jupiter
                9: "Wed, Fri, Sat",  # Capricorn: Mercury, Venus, Saturn
                10: "Sat, Fri, Wed",  # Aquarius: Saturn, Venus, Mercury
                11: "Thu, Mon, Tue",  # Pisces: Jupiter, Moon, Mars
            }.get(lagna_sig, ""),
            "Lucky_Stone": gs["Lucky_Stone"]["Stone"],
            "Lucky_Metal": gs["Lucky_Stone"]["Metal"],
            "Friendly_Signs": {
                0: "Aries, Scorpio, Leo, Sagittarius, Pisces, Capricorn, Aquarius",
                1: "Capricorn, Aquarius, Taurus, Libra, Gemini, Virgo, Cancer, Leo",
                2: "Gemini, Virgo, Taurus, Libra, Sagittarius, Pisces, Capricorn, Aquarius",
                3: "Aries, Scorpio, Sagittarius, Pisces",
                4: "Aries, Scorpio, Leo, Sagittarius, Pisces",
                5: "Gemini, Virgo, Taurus, Libra",
                6: "Capricorn, Aquarius, Taurus, Libra, Gemini, Virgo",
                7: "Sagittarius, Pisces, Leo, Cancer",
                8: "Aries, Scorpio, Leo, Gemini, Virgo",
                9: "Taurus, Libra, Capricorn, Aquarius, Gemini, Virgo",
                10: "Taurus, Libra, Capricorn, Aquarius, Sagittarius, Pisces, Cancer",
                11: "Sagittarius, Pisces, Aries, Scorpio, Cancer",
            }.get(lagna_sig, ""),
            "Good_Planets": gp,
        },
    }


def get_panchanga_predictions(panchanga_data):
    """
    Generates predictions based on Panchanga elements (Jataka Bharanam / Phaladeepika).
    """
    preds = {}

    # 1. Tithi
    tithi = panchanga_data.get("Tithi", {})
    t_name = tithi.get("name", "")
    tithi.get("index", 1)

    if t_name in ["Nanda", "Pratipada", "Shashti", "Ekadashi"]:
        preds["Tithi"] = (
            "Born in Nanda Tithi: Joyful, seeks pleasures, generally happy."
        )
    elif t_name in ["Bhadra", "Dwitiya", "Saptami", "Dwadashi"]:
        preds["Tithi"] = (
            "Born in Bhadra Tithi: Good for growth, health, and general well-being."
        )
    elif t_name in ["Jaya", "Tritiya", "Ashtami", "Trayodashi"]:
        preds["Tithi"] = (
            "Born in Jaya Tithi: Victorious, successful in undertakings, skilled."
        )
    elif t_name in ["Rikta", "Chaturthi", "Navami", "Chaturdashi"]:
        preds["Tithi"] = (
            "Born in Rikta Tithi: Strong-willed, may face struggles but capable of hard work."
        )
    elif t_name in ["Purna", "Panchami", "Dashami", "Purnima"]:
        preds["Tithi"] = (
            "Born in Purna Tithi: Complete, wealthy, fond of food and comforts."
        )
    elif t_name == "Amavasya":
        preds["Tithi"] = (
            "Born in Amavasya: Deep thinker, secretive, connection to ancestors."
        )
    else:
        preds["Tithi"] = f"Born in {t_name}: Generally auspicious."

    # 2. Vara (Day)
    vara = panchanga_data.get("Vara", {}).get("name", "")
    vara_preds = {
        "Ravivara": "Sunday: Energetic, leadership qualities, enthusiastic, slightly hot-tempered.",
        "Somavara": "Monday: Gentle, emotional, fond of liquids/milk, adaptable, peace-loving.",
        "Mangalvara": "Tuesday: Courageous, adventurous, technical skills, prone to anger.",
        "Budhavara": "Wednesday: Intelligent, communicative, business-minded, witty.",
        "Guruvara": "Thursday: Wise, religious, respectful to elders, philosophical.",
        "Shukravara": "Friday: Artistic, fond of luxury, pleasures, and beautiful things.",
        "Shanivara": "Saturday: Hardworking, disciplined, serious, may face delays but perseveres.",
    }
    preds["Vara"] = vara_preds.get(vara, "Unknown Day")

    # 3. Nakshatra
    nak = panchanga_data.get("Nakshatra", {})
    n_name = nak.get("name", "")
    # Simple keyword mapping (could be expanded)
    preds["Nakshatra"] = (
        f"Born in {n_name}: Influence of {nak.get('lord', 'Unknown')} planet. See specific Nakshatra traits."
    )

    # 4. Yoga
    yoga = panchanga_data.get("Yoga", {}).get("name", "")
    # Sample check for Malefic Yogas
    if yoga in [
        "Vishkumbha",
        "Atiganda",
        "Shula",
        "Ganda",
        "Vyaghata",
        "Vajra",
        "Vyatipata",
        "Parigha",
        "Vaidhriti",
    ]:
        preds["Yoga"] = (
            f"Born in {yoga} Yoga: May face some obstacles or health challenges; resilience required."
        )
    else:
        preds["Yoga"] = (
            f"Born in {yoga} Yoga: Generally auspicious, supportive of success and harmony."
        )

    # 5. Karana
    karana = panchanga_data.get("Karana", {}).get("name", "")
    if karana in ["Shakuni", "Chatushpada", "Naga", "Kimstughna"]:
        preds["Karana"] = (
            f"Born in {karana} (Sthira Karana): Steady, fixed in purpose, may be slow but stable."
        )
    elif karana == "Vishti":
        preds["Karana"] = (
            "Born in Vishti (Bhadra): Strong, aggressive, capable of destroying enemies, but life may have struggle."
        )
    else:
        preds["Karana"] = f"Born in {karana}: Active, variable, success through effort."

    return preds


# ==============================================================================
# PRASNA MATHEMATICS
# ==============================================================================


def generate_ashtamangala_number(pile1: int, pile2: int, pile3: int) -> dict:
    """
    Calculates the 3-digit Ashtamangala Prasna number from 108 cowries.
    Rule: 108 cowries divided into 3 piles randomly.
    Count each pile and take remainder mod 8. If remainder is 0, use 8.
    Resulting 3 digits represent Past, Present, and Future.
    Odd numbers = Auspicious. Even numbers = Inauspicious (Dosha).
    """
    total = pile1 + pile2 + pile3
    if total != 108:
        raise ValueError(f"Ashtamangala requires exactly 108 cowries, got {total}.")

    def get_rem(count):
        r = count % 8
        return 8 if r == 0 else r

    p1_rem = get_rem(pile1)
    p2_rem = get_rem(pile2)
    p3_rem = get_rem(pile3)

    number_str = f"{p1_rem}{p2_rem}{p3_rem}"

    def analyze_digit(d, timeline):
        is_odd = d % 2 != 0
        return {
            "digit": d,
            "timeline": timeline,
            "is_auspicious": is_odd,
            "nature": "Good/Auspicious" if is_odd else "Bad/Inauspicious",
        }

    return {
        "ashtamangala_number": int(number_str),
        "breakdown": [
            analyze_digit(p1_rem, "Past"),
            analyze_digit(p2_rem, "Present"),
            analyze_digit(p3_rem, "Future"),
        ],
        "overall_auspiciousness": (
            "Favorable"
            if (p1_rem % 2 != 0 and p2_rem % 2 != 0 and p3_rem % 2 != 0)
            else "Mixed/Check Doshas"
        ),
    }


def calculate_navamsa_prasna_degree(number: int) -> float:
    """
    Translates a chosen number (1 to 108) into a specific Navamsa degree.
    This degree serves as the Prasna Lagna (seed) for horary astrology.
    Each of the 108 Navamsas spans exactly 3 degrees and 20 minutes (3.333333°).

    Example: Number 1 -> 0°00' Aries (Start of 1st Navamsa)
    Example: Number 108 -> 26°40' Pisces (Start of 108th Navamsa)

    Returns:
        float: Exact starting longitude of the chosen Navamsa.
    """
    if not (1 <= number <= 108):
        raise ValueError("Navamsa Prasna number must be between 1 and 108.")

    navamsa_span = 30 / 9.0  # 3.333333333...

    # 0-based index for multiplication
    idx = number - 1

    starting_longitude = idx * navamsa_span
    return round(starting_longitude, 9)
