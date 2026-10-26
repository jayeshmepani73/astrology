"""Name numbers for the configured native (config.NAME)."""

from astrology.horoscope.horoscope import get_favourable_points


def _nums(name):
    r = get_favourable_points(0, 0, name_str=name, birth_date=(16, 9, 2002))
    out = {}

    def walk(d):
        if isinstance(d, dict):
            for k, v in d.items():
                if k.startswith("Name_Number"):
                    out[k] = v
                walk(v)

    walk(r)
    return out


def test_jayesh_mepani():
    n = _nums("Jayesh Mepani")
    # Pythagorean: 1+1+7+5+1+8 + 4+5+7+1+5+9 = 54 -> 9
    assert n["Name_Number_Pythagorean"] == 9
    # Chaldean: 1+1+1+5+3+5 + 4+5+8+1+5+1 = 40 -> 4
    assert n["Name_Number_Chaldean"] == 4


def test_main_uses_config_name():
    src = open("main.py", encoding="utf-8").read()
    assert "from config import NAME" in src
    assert "name = NAME" in src
