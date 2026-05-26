import re


def analyze_diff(diff_file):
    with open(diff_file, encoding="utf-8") as f:
        lines = f.readlines()

    current_yoga_name = None
    changes = {"updated": set(), "added": set(), "removed": set()}

    # Regex to find "name": "Yoga Name"
    name_pattern = re.compile(r'^\s*([+\- ])\s*"name":\s*"([^"]+)"')

    # We scan chunks.
    # Warning: heuristic approach.
    # If we see ' "name": "Foo"', we set current context.
    # If we then see + or - lines in that block, we mark Foo as updated.
    # If we see '+ "name": "Foo"', we mark Added.
    # If we see '- "name": "Foo"', we mark Removed.

    # But chunks can be mixed.

    # Let's iterate.
    block_has_change = False

    for line in lines:
        if line.startswith("@@"):
            # New hunk, reset context?
            # Actually context might persist if -U20?
            # But usually a hunk resets local context.
            pass

        m = name_pattern.search(line)
        if m:
            sign = m.group(1)
            name = m.group(2)

            if sign == " ":
                current_yoga_name = name
                block_has_change = False  # Reset for this yoga
            elif sign == "+":
                changes["added"].add(name)
                current_yoga_name = name  # Focus
                block_has_change = True
            elif sign == "-":
                changes["removed"].add(name)
                current_yoga_name = name
                block_has_change = True
        else:
            # Check for other changes (+/- lines)
            if current_yoga_name:
                strip_line = line.strip()
                if strip_line.startswith("+") or strip_line.startswith("-"):
                    # Skip the '--- a/...' and '+++ b/...' headers
                    if not (
                        strip_line.startswith("---") or strip_line.startswith("+++")
                    ):
                        if (
                            current_yoga_name not in changes["added"]
                            and current_yoga_name not in changes["removed"]
                        ):
                            changes["updated"].add(current_yoga_name)

    # Filter: If a name is in Added and Removed (renamed?), or just Updated?
    # If added and removed -> Renamed or Modified line?
    # Usually git diff shows - "name": "Old" \n + "name": "New" -> Removed Old, Added New.
    # If - "name": "Same" \n + "name": "Same" -> Updated (odd formatting change?)

    # Let's verify overlap
    for name in list(changes["added"]):
        if name in changes["removed"]:
            # It was removed and added -> Updated?
            changes["updated"].add(name)
            changes["added"].remove(name)
            changes["removed"].remove(name)

    return changes


results = analyze_diff("yoga_changes.diff")

print(f"Total Updated: {len(results['updated'])}")
print(f"Total Added: {len(results['added'])}")
print(f"Total Removed: {len(results['removed'])}")

if results["updated"]:
    print("\n[UPDATED YOGAS]:")
    for y in sorted(results["updated"]):
        print(f" - {y}")

if results["added"]:
    print("\n[ADDED YOGAS]:")
    for y in sorted(results["added"]):
        print(f" - {y}")

if results["removed"]:
    print("\n[REMOVED YOGAS]:")
    for y in sorted(results["removed"]):
        print(f" - {y}")
