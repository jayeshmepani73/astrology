# Old Heuristic
old_results = {
    "Aries": {
        "Sun": "Benefic",
        "Moon": "Malefic",
        "Mars": "Yogakaraka",
        "Mercury": "Malefic",
        "Jupiter": "Benefic",
        "Venus": "Malefic",
        "Saturn": "Malefic",
    },
    "Taurus": {
        "Sun": "Neutral",
        "Moon": "Malefic",
        "Mars": "Neutral",
        "Mercury": "Benefic",
        "Jupiter": "Malefic",
        "Venus": "Yogakaraka",
        "Saturn": "Yogakaraka",
    },
    "Gemini": {
        "Sun": "Malefic",
        "Moon": "Neutral",
        "Mars": "Malefic",
        "Mercury": "Yogakaraka",
        "Jupiter": "Malefic",
        "Venus": "Benefic",
        "Saturn": "Benefic",
    },
    "Cancer": {
        "Sun": "Neutral",
        "Moon": "Yogakaraka",
        "Mars": "Yogakaraka",
        "Mercury": "Malefic",
        "Jupiter": "Benefic",
        "Venus": "Malefic",
        "Saturn": "Malefic",
    },
    "Leo": {
        "Sun": "Yogakaraka",
        "Moon": "Neutral",
        "Mars": "Yogakaraka",
        "Mercury": "Malefic",
        "Jupiter": "Benefic",
        "Venus": "Malefic",
        "Saturn": "Malefic",
    },
    "Virgo": {
        "Sun": "Neutral",
        "Moon": "Malefic",
        "Mars": "Malefic",
        "Mercury": "Yogakaraka",
        "Jupiter": "Malefic",
        "Venus": "Benefic",
        "Saturn": "Benefic",
    },
    "Libra": {
        "Sun": "Malefic",
        "Moon": "Malefic",
        "Mars": "Neutral",
        "Mercury": "Benefic",
        "Jupiter": "Malefic",
        "Venus": "Yogakaraka",
        "Saturn": "Yogakaraka",
    },
    "Scorpio": {
        "Sun": "Neutral",
        "Moon": "Benefic",
        "Mars": "Yogakaraka",
        "Mercury": "Malefic",
        "Jupiter": "Benefic",
        "Venus": "Malefic",
        "Saturn": "Malefic",
    },
    "Sagittarius": {
        "Sun": "Benefic",
        "Moon": "Malefic",
        "Mars": "Benefic",
        "Mercury": "Malefic",
        "Jupiter": "Yogakaraka",
        "Venus": "Malefic",
        "Saturn": "Malefic",
    },
    "Capricorn": {
        "Sun": "Malefic",
        "Moon": "Malefic",
        "Mars": "Malefic",
        "Mercury": "Benefic",
        "Jupiter": "Malefic",
        "Venus": "Yogakaraka",
        "Saturn": "Yogakaraka",
    },
    "Aquarius": {
        "Sun": "Neutral",
        "Moon": "Malefic",
        "Mars": "Malefic",
        "Mercury": "Benefic",
        "Jupiter": "Malefic",
        "Venus": "Yogakaraka",
        "Saturn": "Yogakaraka",
    },
    "Pisces": {
        "Sun": "Malefic",
        "Moon": "Benefic",
        "Mars": "Benefic",
        "Mercury": "Malefic",
        "Jupiter": "Yogakaraka",
        "Venus": "Malefic",
        "Saturn": "Malefic",
    },
}

# Real old heuristic (from user's previous code, not the updated one)

from astrology.constants import ZODIAC_SIGNS
from astrology.utils import BPHS_FUNCTIONAL_NATURE

# Assume the asc is Libra maybe?
for i, sign in enumerate(ZODIAC_SIGNS):
    print(f"--- {sign} ---")
    bp_new = [p for p, n in BPHS_FUNCTIONAL_NATURE[i].items() if n]
    # Let's just dump the new
    good_new = [
        p
        for p, n in BPHS_FUNCTIONAL_NATURE[i].items()
        if "Benefic" in n and "Malefic" not in n
    ]
    bad_new = [p for p, n in BPHS_FUNCTIONAL_NATURE[i].items() if "Malefic" in n]

    good_old = [
        p for p, n in old_results[sign].items() if "Benefic" in n or "Yogakaraka" in n
    ]
    bad_old = [p for p, n in old_results[sign].items() if "Malefic" in n]

    print(f"Old Good: {good_old}, Old Bad: {bad_old}")
    print(f"New Good: {good_new}, New Bad: {bad_new}")
