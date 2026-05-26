import os
import sys

print(f"CWD: {os.getcwd()}")
print(f"Path: {sys.path}")

try:
    import astrology.upagraha

    print("Imported astrology.upagraha")
    print(dir(astrology.upagraha))
    print("Imported function")
except Exception as e:
    print(f"Error: {e}")
