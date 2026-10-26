import pathlib
import re
import subprocess
import sys

REPO = pathlib.Path("/workspace/audit_C/repo")
ENG = REPO / "astrology/yogas/engine.py"
OUT = pathlib.Path("/workspace/research/yogas/audit_C/patches")


def method_span(src, name, occ=-1):
    starts = [
        m.start() for m in re.finditer(rf"^    def {re.escape(name)}\(", src, re.M)
    ]
    assert starts, name
    s = starts[occ]
    m = re.compile(r"^    (def |@)", re.M).search(src, s + 5)
    e = m.start() if m else len(src)
    return s, e


def replace_method(src, name, new, occ=-1):
    s, e = method_span(src, name, occ)
    return src[:s] + new.rstrip("\n") + "\n\n" + src[e:]


def sub1(src, old, new):
    assert src.count(old) == 1, (old[:80], src.count(old))
    return src.replace(old, new)


def save(tag):
    d = subprocess.run(
        ["git", "diff", "--", "astrology/yogas/engine.py"],
        cwd=REPO,
        capture_output=True,
        text=True,
    ).stdout
    assert d, tag
    (OUT / f"{tag}.patch").write_text(d)
    subprocess.run(["git", "add", "astrology/yogas/engine.py"], cwd=REPO, check=True)
    print("wrote", tag, len(d.splitlines()), "lines")


import importlib.util

spec = importlib.util.spec_from_file_location(
    "fixes", "/workspace/audit_C/edits/fixes.py"
)
fx = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fx)
for tag, fn in fx.FIXES:
    src = ENG.read_text()
    src = fn(src, replace_method, sub1)
    ENG.write_text(src)
    save(tag)
