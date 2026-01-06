
import json

file_path = "tests/data/yogas_merged_comprehensive.json"

try:
    with open(file_path, 'r') as f:
        data = json.load(f)
except Exception as e:
    print(f"Error loading JSON: {e}")
    exit(1)

yogas = data.get("yogas", [])
print(f"Total Yogas: {len(yogas)}")

systems = {}
nadi_stats = {
    "total": 0,
    "attributed": 0,
    "unspecified": 0,
    "missing_sage_name": 0
}

all_categories = set()
missing_fields = []

for idx, yoga in enumerate(yogas):
    # System stats
    sys_list = yoga.get("systems", [])
    if isinstance(sys_list, list):
        for s in sys_list:
            systems[s] = systems.get(s, 0) + 1
    
    main_sys = yoga.get("system")
    if main_sys == "Nadi":
        nadi_stats["total"] += 1
        attr = yoga.get("nadi_attribution")
        if attr:
            sage = attr.get("sage")
            if sage and sage != "Unspecified":
                nadi_stats["attributed"] += 1
            else:
                nadi_stats["missing_sage_name"] += 1
                print(f"Nadi Yoga missing sage: {yoga.get('name')}")
        else:
            nadi_stats["unspecified"] += 1
            print(f"Nadi Yoga no attribution object: {yoga.get('name')}")

    # Check for empty description or rule
    if not yoga.get("description"):
        missing_fields.append(f"{yoga.get('name')} (Missing Description)")
    if not yoga.get("rule"):
        missing_fields.append(f"{yoga.get('name')} (Missing Rule)")

print("\nSystem Breakdown:")
for s, count in systems.items():
    print(f"  {s}: {count}")

print("\nNadi Analysis:")
print(f"  Total Nadi: {nadi_stats['total']}")
print(f"  Attributed (Good): {nadi_stats['attributed']}")
print(f"  Missing Sage Name: {nadi_stats['missing_sage_name']}")
print(f"  No Attribution Object: {nadi_stats['unspecified']}")

if missing_fields:
    print("\nMissing Fields (Sample):")
    for m in missing_fields[:10]:
        print(f"  {m}")
