import json
import os
import sys
import urllib.parse
import urllib.request

out = open("downloads.tsv", "a")
for line in open("map.tsv"):
    slug, ident = line.split()
    os.makedirs(slug, exist_ok=True)
    try:
        m = json.load(
            urllib.request.urlopen(f"https://archive.org/metadata/{ident}", timeout=60)
        )
        md = m.get("metadata", {})
        files = m.get("files", [])
        json.dump(md, open(f"{slug}/{ident}.meta.json", "w"), indent=1)
        got = []
        txts = [f for f in files if f["name"].endswith("_djvu.txt")]
        pdfs = [f for f in files if f["name"].lower().endswith(".pdf")]
        for f in txts[:3] + [p for p in pdfs if int(p.get("size", 0)) < 80e6][:2]:
            u = f"https://archive.org/download/{ident}/{urllib.parse.quote(f['name'])}"
            dst = f"{slug}/{ident}__{os.path.basename(f['name'])}"
            try:
                urllib.request.urlretrieve(u, dst)
                got.append(dst)
            except Exception as e:
                got.append("FAIL " + f["name"] + " " + str(e))
        out.write(
            "\t".join(
                [
                    slug,
                    ident,
                    str(md.get("title")),
                    str(md.get("creator")),
                    str(md.get("date")),
                    f"https://archive.org/details/{ident}",
                    ";".join(got),
                ]
            )
            + "\n"
        )
        out.flush()
        print(slug, ident, len(got), flush=True)
    except Exception as e:
        out.write(f"{slug}\t{ident}\tERROR {e}\n")
        print("ERR", ident, e, flush=True)
