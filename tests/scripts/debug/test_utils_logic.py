import os
import sys

# Ensure project root is in path
sys.path.append(os.getcwd())

from astrology.utils import get_node_sign_quality_bphs, is_enemy_sign


def test_utils():
    print("Testing BPHS Utils...")

    # 1. Test Asymmetric Enmity: Sun in Capricorn
    # Sun's view of the host Saturn: PARASHARA_RELATIONSHIPS['Sun']['enemies']
    # includes Saturn, so is_enemy_sign('Sun', 9) is True.
    res = is_enemy_sign("Sun", 9)
    print(
        f"Sun in Capricorn (Sun counts Saturn as enemy): is_enemy_sign? {res} (Expected: True)"
    )
    assert res, "Sun in Capricorn should be Enemy Sign"

    # 2. Planet-centric (BPHS): the planet's own view of the sign lord decides.
    # Moon has no enemies (PARASHARA_RELATIONSHIPS['Moon']['enemies'] lists
    # only the nodes), so Moon in Capricorn is not an enemy sign even though
    # Saturn counts the Moon as an enemy.
    res = is_enemy_sign("Moon", 9)
    print(f"Moon in Capricorn: is_enemy_sign? {res} (Expected: False)")
    assert not res, "Moon in Capricorn is not an enemy sign for the Moon"

    # Saturn in Cancer: Saturn counts the Moon (host) as an enemy.
    res = is_enemy_sign("Saturn", 3)
    print(f"Saturn in Cancer: is_enemy_sign? {res} (Expected: True)")
    assert res, "Saturn in Cancer is an enemy sign for Saturn"

    # 3. Nodes have no BPHS Ch. 3 relationships; their dignity is checked with
    # get_node_sign_quality_bphs, so is_enemy_sign is False for them.
    res = is_enemy_sign("Ketu", 0)
    print(f"Ketu in Aries (node): is_enemy_sign? {res} (Expected: False)")
    assert not res, "Nodes are never reported as in an enemy sign"

    # 4. Test Node Dignities (BPHS)
    # Rahu in Taurus (1) -> Exalted
    qual = get_node_sign_quality_bphs("Rahu", 1)
    print(f"Rahu in Taurus: {qual} (Expected: Exalted)")
    assert qual == "Exalted"

    # Ketu in Scorpio (7) -> Exalted
    qual = get_node_sign_quality_bphs("Ketu", 7)
    print(
        f"Ketu in Scorpio: {qual} (Expected: Exalted)"
    )  # or Own/Exalted, logic returns Exalted first
    assert qual == "Exalted"

    # Rahu in Scorpio (7) -> Debilitated
    qual = get_node_sign_quality_bphs("Rahu", 7)
    print(f"Rahu in Scorpio: {qual} (Expected: Debilitated)")
    assert qual == "Debilitated"

    print("\n✅ All logic checks passed!")


if __name__ == "__main__":
    test_utils()
