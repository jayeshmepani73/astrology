import re
from collections import Counter

import batch_a
import batch_b
import batch_c
import batch_d
import batch_e
import batch_f
import batch_g
import recheck
import reconcile
import render

recheck.apply_ac(batch_a.Y, batch_b.Y, batch_c.Y)
reconcile.apply(
    batch_a.Y, batch_b.Y, batch_c.Y, batch_d.Y, batch_e.Y, batch_f.Y, batch_g.Y
)
reconcile.apply_q30(
    batch_a.Y, batch_b.Y, batch_c.Y, batch_d.Y, batch_e.Y, batch_f.Y, batch_g.Y
)
rows = []
seen = set()
for mod in (batch_a, batch_b, batch_c, batch_d, batch_e, batch_f, batch_g):
    for y in mod.Y:
        recheck.resolve_gaps(y)
        render.write(y)
        assert y["file"] not in seen, y["file"]
        seen.add(y["file"])
        st = y["status"].upper()
        short = next(
            (
                k
                for k in (
                    "NO SOURCE",
                    "BLOCKED",
                    "ALIAS",
                    "CONDITIONAL",
                    "NOT APPLICABLE",
                )
                if k in st.replace("_", " ")
            ),
            "DEFINED",
        )
        tier = re.findall(r"T[0-4]", y["status"])
        g = [
            x
            for x in y["gaps"]
            if not x.startswith(("No retrograde", "Qualifier sweep"))
        ]
        rows.append(
            (
                y["name"],
                y["batch"],
                f"[{y['file']}]({y['file']})",
                short + (" (" + "/".join(dict.fromkeys(tier)) + ")" if tier else ""),
                "; ".join(g) or "—",
            )
        )
hdr = open("index_header.md").read()
chg = (
    "\n## Reconcile changes (mismatches.md, q12b, q18, q20, q29)\n\n"
    + render.table(["Yoga", "Batch", "Change"], reconcile.CHANGES)
    + "\n"
    + "\n## A–C changes log (citation recheck)\n\n"
    + render.table(["Yoga", "Batch", "Change"], recheck.CHANGES)
    + "\n"
)
c = Counter(r[3].split(" (")[0] for r in rows)
b = Counter(r[1] for r in rows)
cnt = (
    f"\n## Counts\n\n- Files: {len(rows)} — "
    + ", ".join(f"{k} {v}" for k, v in sorted(b.items()))
    + "\n- Status: "
    + ", ".join(f"{k} {v}" for k, v in c.items())
    + "\n\n## Index\n\n"
)
open("../index.md", "w").write(
    hdr
    + cnt
    + render.table(["Yoga", "Batch", "File", "Status", "Open gaps"], rows)
    + chg
)
print(len(rows), dict(b), dict(c), len(recheck.CHANGES))
