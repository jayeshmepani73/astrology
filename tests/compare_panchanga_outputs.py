import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any

VOLATILE_PATHS = {
    "meta.generated_at",
    "today.input_now",
}


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def path_join(base: str, key: str) -> str:
    return key if not base else f"{base}.{key}"


def is_volatile(path: str) -> bool:
    return path in VOLATILE_PATHS


def compare(
    expected: Any, actual: Any, path: str, diffs: list[tuple[str, str, Any, Any]]
) -> None:
    if is_volatile(path):
        return

    if type(expected) is not type(actual):
        diffs.append((path, "type", type(expected).__name__, type(actual).__name__))
        return

    if isinstance(expected, dict):
        expected_keys = set(expected)
        actual_keys = set(actual)
        for key in sorted(expected_keys - actual_keys):
            child = path_join(path, str(key))
            if not is_volatile(child):
                diffs.append((child, "missing", expected[key], None))
        for key in sorted(actual_keys - expected_keys):
            child = path_join(path, str(key))
            if not is_volatile(child):
                diffs.append((child, "extra", None, actual[key]))
        for key in sorted(expected_keys & actual_keys):
            compare(expected[key], actual[key], path_join(path, str(key)), diffs)
        return

    if isinstance(expected, list):
        common = min(len(expected), len(actual))
        if len(expected) != len(actual):
            diffs.append((path, "length", len(expected), len(actual)))
        for idx in range(common):
            compare(expected[idx], actual[idx], f"{path}[{idx}]", diffs)
        return

    if expected != actual:
        diffs.append((path, "value", expected, actual))


def compact(value: Any, limit: int = 180) -> str:
    text = (
        json.dumps(value, ensure_ascii=False, sort_keys=True)
        if isinstance(value, (dict, list))
        else repr(value)
    )
    return text if len(text) <= limit else text[: limit - 3] + "..."


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--php-dir", required=True, type=Path)
    parser.add_argument("--py-dir", required=True, type=Path)
    parser.add_argument("--limit", type=int, default=80)
    args = parser.parse_args()

    files = [
        "today.json",
        "month_2026_06.json",
        "festivals_2026.json",
        "festivals_only_2026.json",
        "vrats_2026.json",
        "eclipses_2026_2032.json",
    ]

    exit_code = 0
    for filename in files:
        expected = load_json(args.php_dir / filename)
        actual = load_json(args.py_dir / filename)
        diffs: list[tuple[str, str, Any, Any]] = []
        compare(expected, actual, "", diffs)

        counts = Counter(kind for _, kind, _, _ in diffs)
        print(f"\n{filename}: {len(diffs)} diff(s) {dict(counts)}")
        for path, kind, exp, act in diffs[: args.limit]:
            print(f"- {kind}: {path}")
            print(f"  php: {compact(exp)}")
            print(f"  py : {compact(act)}")
        if len(diffs) > args.limit:
            print(f"... {len(diffs) - args.limit} more")
        if diffs:
            exit_code = 1

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
