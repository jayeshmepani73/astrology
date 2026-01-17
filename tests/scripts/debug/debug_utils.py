import sys
import os
sys.path.append(os.getcwd())

from astrology.yogas.utils import PARASHARA_RELATIONSHIPS, is_enemy_sign, get_planetary_relationship

print("DEBUG: PARASHARA_RELATIONSHIPS['Mars']:", PARASHARA_RELATIONSHIPS.get('Mars'))
print("DEBUG: get_planetary_relationship('Mars', 'Ketu'):", get_planetary_relationship('Mars', 'Ketu'))
print("DEBUG: is_enemy_sign('Ketu', 0):", is_enemy_sign('Ketu', 0))
