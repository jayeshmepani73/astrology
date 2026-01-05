import sys
import os

print(f"CWD: {os.getcwd()}")
print(f"Path: {sys.path}")

try:
    import astrology.upagraha
    print("Imported astrology.upagraha")
    print(dir(astrology.upagraha))
    from astrology.upagraha import compute_all_upagrahas
    print("Imported function")
except Exception as e:
    print(f"Error: {e}")
