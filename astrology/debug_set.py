import sys
import os
import json

sys.path.append('e:/project/astrology/vedic_astrology')

from main import main

def find_sets(obj, path="root"):
    if isinstance(obj, set):
        print(f"FOUND SET AT: {path} -> {obj}")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            find_sets(v, f"{path}['{k}']")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            find_sets(v, f"{path}[{i}]")

# We will monkey-patch json.dump to intercept dicts
original_dump = json.dump

def mock_dump(obj, fp, *args, **kwargs):
    find_sets(obj)
    original_dump(obj, fp, *args, **kwargs)

json.dump = mock_dump

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        import traceback
        traceback.print_exc()
