import os
import sys

sys.path.append(os.getcwd())

from astrology.utils import (
    PARASHARA_RELATIONSHIPS,
    get_planetary_relationship,
    is_enemy_sign,
)

print("DEBUG: PARASHARA_RELATIONSHIPS['Mars']:", PARASHARA_RELATIONSHIPS.get("Mars"))
print(
    "DEBUG: get_planetary_relationship('Mars', 'Ketu'):",
    get_planetary_relationship("Mars", "Ketu"),
)
print("DEBUG: is_enemy_sign('Ketu', 0):", is_enemy_sign("Ketu", 0))
