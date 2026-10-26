import re


def span(src, name):
    s = [m.start() for m in re.finditer(rf"^    def {re.escape(name)}\(", src, re.M)][
        -1
    ]
    m = re.compile(r"^    (def |@|# ---)", re.M).search(src, s + 5)
    return s, (m.start() if m else len(src))
