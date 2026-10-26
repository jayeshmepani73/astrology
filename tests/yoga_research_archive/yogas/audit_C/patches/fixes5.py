def f24(src, rm, s1):
    src = s1(
        src,
        "        if not sat or not mon or not mar or not rah or not jup:\n            return False",
        "        # Garga Hora 'General Principles' 41-42 (library OCR). Guard: 0.0 is a valid longitude.\n"
        "        if any(x is None for x in (sat, mon, mar, rah, jup)):\n            return False",
    )
    src = s1(
        src,
        """        saturn = ctx["planets"].get("Saturn")
        if not mars or not saturn:
            return False

        # Check if Mars and Saturn are in the same sign (conjunction)""",
        """        saturn = ctx["planets"].get("Saturn")
        if mars is None or saturn is None:  # 0.0 is a valid longitude
            return False

        # Unconfirmed (no source in library); dead method.""",
    )
    return src


FIXES = [("C24_sthira_agni_zero_longitude_guards", f24)]
