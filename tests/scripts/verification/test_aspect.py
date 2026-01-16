
import sys
import os
sys.path.append(os.path.abspath("."))
sys.path.append(os.path.abspath("tests/scripts/debug"))

from astrology.yogas.utils import get_aspects_to_planet
from astrology.yogas.engine import YogaVerifier

# Mock Context
planets = {
    "Sun": 149.8, # Leo ~29 deg (Sign 4)
    "Saturn": 64.6, # Gemini ~4 deg (Sign 2)
    "Mars": 137.6, # Leo ~17 deg (Sign 4)
} 
# 0=Aries, 1=Taurus, 2=Gemini, 3=Cancer, 4=Leo.
# Saturn(2) -> 3rd aspect -> 3, 4, 5 => 2+1=3(Cancer), 2+2=4(Leo)?
# Logic: ((Target - Source) % 12) + 1
# ((4 - 2) % 12) + 1 = 3.
# Aspect Rule for Saturn: [3, 7, 10].
# So it SHOULD match.

aspects = get_aspects_to_planet("Sun", planets)
print(f"Aspects to Sun: {aspects}")

aspects_mars = get_aspects_to_planet("Mars", planets)
print(f"Aspects to Mars: {aspects_mars}")
