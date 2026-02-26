import re


def katapayadi_encode(text: str) -> list:
    """
    Implements Katapayadi with simplified but robust splitting.
    """
    vyanjana_map = {
        "k": 1,
        "ṭ": 1,
        "t": 1,
        "p": 1,
        "y": 1,
        "kh": 2,
        "ṭh": 2,
        "th": 2,
        "ph": 2,
        "r": 2,
        "g": 3,
        "ḍ": 3,
        "d": 3,
        "b": 3,
        "l": 3,
        "gh": 4,
        "ḍh": 4,
        "dh": 4,
        "bh": 4,
        "v": 4,
        "ṅ": 5,
        "ṇ": 5,
        "n": 5,
        "m": 5,
        "ś": 5,
        "sh": 5,
        "c": 6,
        "ṣ": 6,
        "ss": 6,
        "ch": 7,
        "s": 7,
        "j": 8,
        "h": 8,
        "jh": 9,
        "ñ": 0,
        "ny": 0,
        "ksh": 0,
    }

    # Pre-processing: map dental/retroflex to simple chars if needed,
    # but here we'll just handle lowercase and common clusters.
    text = text.lower().replace("v", "v").replace("d", "d")

    # Split by vowels
    vowels = r"[aeiouyāīūṛ]+"
    parts = re.split(vowels, text)

    # parts[0] is consonants before 1st vowel, parts[1] is consonants before 2nd vowel, etc.
    # Rule: Only consonants followed by a vowel count.
    # So parts[:-1] contains clusters followed by vowels.

    pattern = (
        r"(ksh|kh|gh|ng|ch|jh|ny|th|dh|ph|bh|sh|ss|th|dh|kh|gh|[kṭtpTḍDbyrlvshjdmngcn])"
    )

    syllables = []
    for cluster in parts[:-1]:
        if not cluster:
            continue
        # Find all consonant units in the cluster
        matches = re.findall(pattern, cluster)
        if matches:
            # Only the last one counts
            last = matches[-1]
            # Standardize dental/retro to the keys we have
            key = last
            if key == "t" or key == "ṭ" or key == "T":
                key = "t"
            if key == "d" or key == "ḍ" or key == "D":
                key = "d"
            if key == "n" or key == "ṇ" or key == "N":
                key = "n"

            val = vyanjana_map.get(key, 0)
            # Standard Katapayadi overrides for T-groups:
            # retro (ṭ,ḍ) -> 1,3. dental (t,d) -> 6,8.
            # Let's fix map to be explicit.
            if last in ["ṭ", "T"]:
                val = 1
            if last in ["ḍ", "D"]:
                val = 3
            if last in ["t"]:
                val = 6
            if last in ["d"]:
                val = 8

            syllables.append(val)

    return syllables


def get_katapayadi_number(text: str) -> dict:
    digits = katapayadi_encode(text)
    if not digits:
        return {"input": text, "syllable_values": [], "final_number": 0}

    num_str = "".join(map(str, digits[::-1]))
    return {
        "input": text,
        "syllable_values": digits,
        "reversed_digits": digits[::-1],
        "final_number": int(num_str),
        "rule": "Ankaanam Vaamato Gatih",
    }
