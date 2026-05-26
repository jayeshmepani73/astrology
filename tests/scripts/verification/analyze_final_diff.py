import re


def analyze_diff(diff_file):
    with open(diff_file, encoding="utf-8") as f:
        lines = f.readlines()

    changes = {"updated": set(), "added": set(), "removed": set()}

    # Regex to capture "name": "Value" at the start of the line (ignoring whitespace and diff marker)
    # Group 1: Marker (+, -, or space)
    # Group 2: Name
    name_line_pattern = re.compile(r'^([+\- ])\s*"name":\s*"([^"]+)"')

    # We track the "current context yoga".
    # If we are inside a yoga block (indicated by a context "name" line), we watch for changes.
    current_yoga = None

    for line in lines:
        if line.startswith("@@"):
            current_yoga = None  # Reset context on new hunk
            continue

        m = name_line_pattern.search(line)
        if m:
            marker = m.group(1)
            name = m.group(2)

            if marker == " ":
                current_yoga = name
            elif marker == "+":
                changes["added"].add(name)
                # If a name is added, it might be a rename target, or a new yoga.
                # We don't set current_yoga to this immediately for "modification" detection
                # because the whole block is likely added.
            elif marker == "-":
                changes["removed"].add(name)

        else:
            # Not a name line. Check if it's a modification line (+ or -)
            # and we have a current context yoga.
            clean_line = line.strip()
            if current_yoga and (
                clean_line.startswith("+") or clean_line.startswith("-")
            ):
                # Check it's not a file header
                if not (clean_line.startswith("---") or clean_line.startswith("+++")):
                    # Check it's not a property of an added/removed yoga (which would be covered by name add/remove)
                    # If current_yoga matches something in added/removed, we ignore "update"
                    if (
                        current_yoga not in changes["added"]
                        and current_yoga not in changes["removed"]
                    ):
                        changes["updated"].add(current_yoga)

    # Post-processing to clean up "Renames"
    # If X is in Removed and X is in Added -> Update (Replaced/Refreshed)

    # Actually, if a name is in Removed and NOT in Added, it's Removed.
    # If a name is in Added and NOT in Removed, it's Added.
    # If a name is in Modified, it stays Modified.

    # But names are unique keys.
    # If we renamed "Shoola Yoga" to "Sankhya Shoola Yoga":
    # - "name": "Shoola Yoga"
    # + "name": "Sankhya Shoola Yoga"
    # Result: Removed "Shoola Yoga", Added "Sankhya Shoola Yoga". Correct.

    # If we modified "Amala Yoga":
    #   "name": "Amala Yoga"
    # - "description": "old..."
    # + "description": "new..."
    # Result: Updated "Amala Yoga". Correct.

    # Filter out weird cases
    final_added = sorted(list(changes["added"]))
    final_removed = sorted(list(changes["removed"]))
    final_updated = sorted(list(changes["updated"]))

    return final_added, final_removed, final_updated


added, removed, updated = analyze_diff("final_changes.diff")

print(f"MODIFIED Yogas ({len(updated)}):")
for y in updated:
    print(f" ~ {y}")

print(f"\nNEW/ADDED Yogas ({len(added)}):")
for y in added:
    print(f" + {y}")

print(f"\nREMOVED Yogas ({len(removed)}):")
for y in removed:
    print(f" - {y}")
