import pprint

from astrology.pranapada import compute_pranapada

from config import BIRTH

print("--- Pranapada Natal Sun ---")
out = compute_pranapada(BIRTH, sun_reference="natal", debug=True)
pprint.pprint(out)

print("\n--- Pranapada Sunrise Sun ---")
out_sr = compute_pranapada(BIRTH, sun_reference="sunrise", debug=True)
pprint.pprint(out_sr)
