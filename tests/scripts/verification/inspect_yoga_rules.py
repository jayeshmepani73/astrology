import inspect
import json
import os
import sys

# Add project root to path
# CWD is project root when running from project root
sys.path.insert(0, os.getcwd())
# Add debug config path (required for engine imports)
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../debug")))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

from astrology.yogas.engine import YogaVerifier


def inspect_yogas(batch_start, batch_size):
    # Load JSON
    json_path = "tests/data/yogas_merged_comprehensive.json"
    with open(json_path) as f:
        data = json.load(f)

    yogas = data["yogas"]
    verifier = YogaVerifier(json_path)

    start_idx = batch_start - 1
    end_idx = start_idx + batch_size
    batch = yogas[start_idx:end_idx]

    print(f"--- INSPECTING BATCH {batch_start} to {batch_start + batch_size - 1} ---")

    for yoga in batch:
        name = yoga["name"]
        print(f"\n{'=' * 50}")
        print(f"YOGA: {name}")
        print(f"RULE: {yoga.get('rule', 'N/A')}")
        print(f"DESC: {yoga.get('description', 'N/A')[:200]}...")
        if yoga.get("cancellation_rules"):
            print(f"CANCEL: {yoga.get('cancellation_rules')}")
        if yoga.get("strength_conditions"):
            print(f"STRENGTH: {yoga.get('strength_conditions')}")

        # Heuristic to find function name
        # 1. Lowercase, replace spaces/dashes with underscore
        clean_name = (
            name.lower()
            .replace(" ", "_")
            .replace("-", "_")
            .replace("(", "")
            .replace(")", "")
        )
        # Remove trailing "_yoga" if present for cleaner matching (e.g. _check_chamara_yoga -> _check_chamara)
        # But some might be _check_chamara_yoga.

        candidates = [
            f"_check_{clean_name}",
            f"_check_{clean_name}_yoga",
            f"_check_{clean_name.replace('yoga', '').strip('_')}",
            f"_check_{clean_name.split('_')[0]}",  # Try first word
        ]

        func = None
        for c in candidates:
            if hasattr(verifier, c):
                func = getattr(verifier, c)
                break

        if not func:
            print(f"!!! FUNCTION NOT FOUND for {name} (Tried: {candidates}) !!!")
            continue

        print(f"FUNCTION: {func.__name__}")

        try:
            source = inspect.getsource(func)
            print("-" * 20)
            print(source)
            print("-" * 20)
        except Exception as e:
            print(f"Could not get source: {e}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python inspect_yoga_rules.py <start_index> <batch_size>")
    else:
        inspect_yogas(int(sys.argv[1]), int(sys.argv[2]))
