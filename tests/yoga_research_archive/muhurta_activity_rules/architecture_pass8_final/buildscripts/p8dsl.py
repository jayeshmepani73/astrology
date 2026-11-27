"""P8DSL compiler (pass 8 FINAL, 8-FINAL-1.0.0; superset of the 8-CORE-1.0.0 dialect).

Reconstructed in 8-FINAL after the 8-CORE build/ folder was lost in a box replacement (see CHANGELOG.md):
compiling architecture_pass8/formalization/*.dsl with this file reproduces the 8-CORE-1.0.0 clause table
of architecture_pass8/corpus_pass8.json exactly, except the seg comma fix (validated in validate_pass8_final.py).

AST nodes (JSON lists, exact rationals as {"numerator": str, "denominator": str}):
  ["and", [x..]] ["or", [x..]] ["not", x]
  ["in", field, values]          type-strict membership; field "segments" = any named segment present
  ["flag", name]                 sky flag (ama pur adhika hari sankranti day night forenoon afternoon abhijit)
  ["cmp", field, op, q] ["par", field, even|odd]
  ["dc", event, in|par|cmp|el, arg]   day ordinal from an event civil date (dual reading A/B; el = elapsed, reading-free)
  ["yr", who, birth|conception|unstated|either, in|par|cmp, arg]
  ["janma", nak|tithi|rashi|masa|day]
  ["yghat", yoga, g]             first g ghatikas of the yoga (exact)
  ["tghat", g]                   first g ghatikas of the current tithi (exact)
  ["sunoff", a, b]               (Moon nak - Sun nak) mod 27 in [a, b]
  ["undef", term]                NOT_STATED (always unknown)
  ["switch", flag, on, off]      evidence switch
  ["prescribed"]                 a same-source @window=primary clause holds
  ["dfrac", n, d]                first n/d of the daytime (sunrise..sunset), exact (8-FINAL)
  ["nfrac", nak, a, b]           Moon in nak and s in [ns+(ne-ns)*a/60, ns+(ne-ns)*b/60) (star span scaled, MC 6.51) (8-FINAL)
  ["yfrac", yoga, n, d]          yoga and s < ys+(ye-ys)*n/d (UC-1.0.0 node, writable as yfr=Yoga:n/d) (8-FINAL)
  ["dpart", day|night, a, b, d]  s in [start+(end-start)*a/d, start+(end-start)*b/d) of the daytime (sunrise..sunset) or the
                                 night (sunset..next sunrise); dm=a-b/d, nm=a-b/d (muhurta = 1/15, NP 1.56.226) (8-FINAL)
  ["moonhouse", vals]            house of the Moon's sign counted from the lagna sign (inclusive, 1..12); ml=6,11 (8-FINAL)
  ["joff", rashi|tara, vals]     house of the Moon from janma.moon_sign (inclusive, 1..12) / tara of the Moon's star from
                                 janma.nakshatra (inclusive count mod 9, 1..9); jr=.. / jt=.. (8-FINAL)
8-FINAL additions: nq=Nak:pada (Moon pada), sign-class macros @xmovable/@xfixed/@xdual (switch), star
macros @xugra/@xmishra/@xtikshna (switch), wrappers syn(EXPR) / adj(EXPR) / xs(EXPR) (evidence switches; the wrapped
expression may hold & and |), seg=a,b compiles to an OR of named segments / UC flags (8-CORE compiled 'a,b' as one
segment name), bare f:FIELD = f:FIELD=true, record ids with a -P3Cnn suffix (1.0.2 split records) for overlays.
"""
from __future__ import annotations
import json, re, sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
FORMAL = HERE.parent / "formalization"

NAK = ["Ashvini","Bharani","Krittika","Rohini","Mrigashira","Ardra","Punarvasu","Pushya","Ashlesha","Magha","PurvaPhalguni",
       "UttaraPhalguni","Hasta","Chitra","Swati","Vishakha","Anuradha","Jyeshtha","Mula","PurvaAshadha","UttaraAshadha","Shravana",
       "Dhanishtha","Shatabhisha","PurvaBhadrapada","UttaraBhadrapada","Revati"]
SIGNS = ["Aries","Taurus","Gemini","Cancer","Leo","Virgo","Libra","Scorpio","Sagittarius","Capricorn","Aquarius","Pisces"]
VARA = {"Sun":"Sunday","Mon":"Monday","Tue":"Tuesday","Wed":"Wednesday","Thu":"Thursday","Fri":"Friday","Sat":"Saturday"}
MASA = ["Chaitra","Vaishakha","Jyeshtha","Ashadha","Shravana","Bhadrapada","Ashvina","Kartika","Margashirsha","Pausha","Magha","Phalguna"]
RITU = ["Vasanta","Grishma","Varsha","Sharad","Hemanta","Shishira"]
YOGA = ["Vishkambha","Priti","Ayushman","Saubhagya","Shobhana","Atiganda","Sukarma","Dhriti","Shula","Ganda","Vriddhi",
        "Dhruva","Vyaghata","Harshana","Vajra","Siddhi","Vyatipata","Variyan","Parigha","Shiva","Siddha","Sadhya","Shubha",
        "Shukla","Brahma","Indra","Vaidhriti"]
KARANA = ["Bava","Balava","Kaulava","Taitila","Gara","Vanija","Vishti","Shakuni","Chatushpada","Naga","Kimstughna"]

XS = "include_cross_source_definitions"
# same-source macros (the source's own list)
MACROS = {
    "uttara3": ["UttaraPhalguni","UttaraAshadha","UttaraBhadrapada"],
    "purva3": ["PurvaPhalguni","PurvaAshadha","PurvaBhadrapada"],
    "deva": ["Krittika","Rohini","Mrigashira","Ardra","Punarvasu","Pushya","Ashlesha","Magha","PurvaPhalguni","UttaraPhalguni",
             "Hasta","Chitra","Swati","Vishakha"],
}
# cross-source class macros (UC-1.0.0 union of USABLE 1.0.2 definitions), behind include_cross_source_definitions
XMACROS = {
    "xdhruva": ["Rohini","UttaraPhalguni","UttaraAshadha","UttaraBhadrapada"],
    "xchara": ["Punarvasu","Swati","Shravana","Dhanishtha","Shatabhisha"],
    "xkshipra": ["Ashvini","Pushya","Hasta"],
    "xmridu": ["Mrigashira","Chitra","Anuradha","Revati"],
    "bdeva": ["Krittika","Rohini","Mrigashira","Ardra","Punarvasu","Pushya","Ashlesha","Magha","PurvaPhalguni","UttaraPhalguni",
              "Hasta","Chitra","Swati","Vishakha"],
    # 8-FINAL: further UC-1.0.0 class macros (union of USABLE 1.0.2 DEF-STAR-* definitions)
    "xugra": ["Bharani","Magha","PurvaPhalguni","PurvaAshadha","PurvaBhadrapada"],
    "xmishra": ["Krittika","Vishakha"],
    "xtikshna": ["Ardra","Ashlesha","Jyeshtha","Mula"],
}
# 8-FINAL: sign-class macros (union of USABLE 1.0.2 DEF-SIGN-* definitions, = UC-1.0.0 movable/fixed/dual)
XSIGNS = {"xmovable": ["Aries","Cancer","Libra","Capricorn"], "xfixed": ["Taurus","Leo","Scorpio","Aquarius"],
          "xdual": ["Gemini","Virgo","Sagittarius","Pisces"]}
WRAP = {"syn": "include_synonym_gloss_decodings", "adj": "include_adjacent_verse_tags", "xs": XS}
XFLAGS = {
    "xrikta": ("rikta", ["in", "tord", [4, 9, 14]]),
    "xparva": ("parva", ["or", [["flag", "ama"], ["flag", "pur"], ["in", "tord", [8, 14]], ["flag", "sankranti"]]]),
    "xnanda": ("nanda", ["in", "tord", [1, 6, 11]]),
}
UC_FLAGS = {"ama", "pur", "adhika", "abhijit", "sankranti"}
SEG_FLAGS = {"forenoon", "afternoon", "abhijit"}
FAMILY_OF_FLAG = {"ama": "tithi", "pur": "tithi", "sankranti": "tithi", "adhika": "adhika", "hari": "hari",
                  "day": "time", "night": "time", "forenoon": "time", "afternoon": "time", "abhijit": "time"}
FAMILY_OF_FIELD = {"nak":"nakshatra","nq":"nakshatra","panchaka":"nakshatra","tord":"tithi","tnum":"tithi","paksha":"paksha","vara":"vara","masa":"masa",
    "ayana":"ayana","ritu":"ritu","yoga":"yoga","karana":"karana","lagna":"lagna","nav":"navamsha","sun":"sun_sign",
    "jup":"jupiter","jupnav":"jupiter","jupnavidx":"jupiter","jupq":"jupiter","sunn":"sun_nakshatra","moon":"moon_sign",
    "segments":"time","paksha_days":"kshaya_paksha",
    "pm":"pregnancy","pms":"pregnancy","pmo":"pregnancy","pmc":"pregnancy","first":"pregnancy",
    "am":"age","amo":"age","ams":"age","dir":"direction"}
EVENT_FAMILY = {"birth": "birth_day", "departure": "journey_day", "return": "journey_day"}
PERSONAL_FAMILIES = {"age", "birth_day", "condition", "direction", "event_day", "janma", "journey_day", "kshaya_paksha",
                     "planet_state", "pregnancy"}

def q(fr):
    fr = Fraction(fr); return {"numerator": str(fr.numerator), "denominator": str(fr.denominator)}

def _num(s):
    if "/" in s:
        a, b = s.split("/"); return Fraction(int(a), int(b))
    return Fraction(int(s))

def _expand_nak(v):
    out = []
    for x in v.split(","):
        if x.startswith("@"):
            name = x[1:]
            if name in MACROS: out.extend(MACROS[name])
            elif name in XMACROS: out.append(("X", name))
            else: raise ValueError("unknown macro " + x)
        else:
            assert x in NAK, x; out.append(x)
    return out

def _nak_node(v):
    vals = _expand_nak(v); plain = []; xs = []
    for x in vals:
        if isinstance(x, tuple): xs.append(x[1])
        elif x not in plain: plain.append(x)
    nodes = [["in","nak",plain]] if plain else []
    for name in xs:
        nodes.append(["switch", XS, ["in","nak",list(XMACROS[name])], ["undef","cross-source definition @"+name+" (switch off)"]])
    return nodes[0] if len(nodes) == 1 else ["or", nodes]

CMP_RE = re.compile(r'^([a-z]+(?::[a-z_]+)?|f:[a-z_.]+|fx:[a-z_.]+)(<=|>=|<|>|%|=)(.*)$')

def _cmp_or_in(field, op, val, ints=True):
    if op == "=":
        vals = [int(x) for x in val.split(",")] if ints else val.split(",")
        return ["in", field, vals]
    if op == "%": return ["par", field, val]
    return ["cmp", field, op, q(_num(val))]

def atom(tok):
    neg = tok.startswith("!")
    if neg: tok = tok[1:]
    node = _atom(tok)
    return ["not", node] if neg else node

def _atom(tok):
    m = re.match(r'^(syn|adj|xs)\((.*)\)$', tok)
    if m:
        return ["switch", WRAP[m.group(1)], parse_expr(m.group(2)), ["undef", "%s(%s) (switch off)" % (m.group(1), m.group(2))]]
    m = re.match(r'^dfrac<(\d+)/(\d+)$', tok)
    if m: return ["dfrac", int(m.group(1)), int(m.group(2))]
    # bare words
    if tok in UC_FLAGS: return ["flag", tok]
    if tok == "vsleep": return ["flag", "hari"]
    if tok == "kshaya": return ["in", "paksha_days", [13]]
    if tok in XFLAGS: return ["switch", XS, XFLAGS[tok][1], ["undef", "cross-source definition " + tok + " (switch off)"]]
    if tok == "fb": return ["in", "subject.is_first_born", [True]]
    if tok == "wp": return ["in", "performer.wife_is_pregnant", [True]]
    if tok == "first": return ["in", "first", [True]]
    if tok == "prescribed": return ["prescribed"]
    if tok.startswith("janma:"): return ["janma", tok[6:]]
    if tok.startswith("ns:"): return ["undef", tok[3:]]
    if re.fullmatch(r'f:[a-z_.]+', tok): return ["in", tok[2:], [True]]
    m = re.match(r'^sunn\+(\d+)\.\.(\d+)$', tok)
    if m: return ["sunoff", int(m.group(1)), int(m.group(2))]
    m = re.match(r'^nfr=(.+)$', tok)
    if m:
        parts = []
        for item in m.group(1).split(","):
            nk, rng = item.split(":"); a_, b_ = rng.split("-"); assert nk in NAK and 0 <= int(a_) < int(b_) <= 60, tok
            parts.append(["nfrac", nk, int(a_), int(b_)])
        return parts[0] if len(parts) == 1 else ["or", parts]
    m = re.match(r'^yfr=([A-Za-z]+):(\d+)/(\d+)$', tok)
    if m:
        assert m.group(1) in YOGA, tok; return ["yfrac", m.group(1), int(m.group(2)), int(m.group(3))]
    m = re.match(r'^(dm|nm)=(\d+)-(\d+)/(\d+)$', tok)
    if m:
        a_, b_, d_ = int(m.group(2)), int(m.group(3)), int(m.group(4)); assert 0 <= a_ < b_ <= d_, tok
        return ["dpart", "day" if m.group(1) == "dm" else "night", a_, b_, d_]
    m = re.match(r'^ml=([\d,]+)$', tok)
    if m:
        vals = [int(x) for x in m.group(1).split(",")]; assert all(1 <= x <= 12 for x in vals), tok
        return ["moonhouse", vals]
    m = re.match(r'^j(r|t)=([\d,]+)$', tok)
    if m:
        vals = [int(x) for x in m.group(2).split(",")]; lim = 12 if m.group(1) == "r" else 9
        assert all(1 <= x <= lim for x in vals), tok
        return ["joff", "rashi" if m.group(1) == "r" else "tara", vals]
    m = re.match(r'^tg<(\d+)$', tok)
    if m: return ["tghat", int(m.group(1))]
    m = CMP_RE.match(tok)
    if not m: raise ValueError("bad atom " + tok)
    k, op, v = m.groups()
    if k == "n": assert op == "="; return _nak_node(v)
    if k in ("t", "ts", "tk"):
        if op == "%": return ["par", "tord", v]
        nums = [int(x) for x in v.split(",")]
        assert op == "=" and all(1 <= x <= 15 for x in nums), tok
        if k == "t": return ["in", "tord", nums]
        if k == "ts": return ["in", "tnum", nums]
        return ["in", "tnum", [15 + x for x in nums]]
    if k == "p": return ["in", "paksha", ["Shukla" if x == "S" else "Krishna" for x in v.split(",")]]
    if k == "v": return ["in", "vara", [VARA[x] for x in v.split(",")]]
    if k == "m":
        vals = v.split(","); assert all(x in MASA for x in vals), tok; return ["in", "masa", vals]
    if k == "ay": return ["in", "ayana", ["Uttarayana" if x == "U" else "Dakshinayana" for x in v.split(",")]]
    if k == "r":
        vals = v.split(","); assert all(x in RITU for x in vals), tok; return ["in", "ritu", vals]
    if k == "y":
        vals = v.split(","); assert all(x in YOGA for x in vals), tok; return ["in", "yoga", vals]
    if k == "yghat":
        parts = []
        for item in v.split(","):
            name, g = item.split(":"); assert name in YOGA; parts.append(["yghat", name, int(g)])
        return parts[0] if len(parts) == 1 else ["or", parts]
    if k == "k":
        vals = v.split(","); assert all(x in KARANA for x in vals), tok; return ["in", "karana", vals]
    if k in ("l", "nav", "sun", "jup", "jupnav", "moon"):
        fld = {"l": "lagna"}.get(k, k)
        vals = v.split(","); plain = [x for x in vals if not x.startswith("@")]; mac = [x[1:] for x in vals if x.startswith("@")]
        assert all(x in SIGNS for x in plain) and all(x in XSIGNS for x in mac), tok
        nodes = ([["in", fld, plain]] if plain else []) + [["switch", XS, ["in", fld, list(XSIGNS[x])], ["undef", "cross-source definition @" + x + " (switch off)"]] for x in mac]
        return nodes[0] if len(nodes) == 1 else ["or", nodes]
    if k == "nq":
        for x in v.split(","):
            s_, i = x.split(":"); assert s_ in NAK and 1 <= int(i) <= 4, tok
        return ["in", "nq", v.split(",")]
    if k == "jupnavidx":
        for x in v.split(","):
            s, i = x.split(":"); assert s in SIGNS and 1 <= int(i) <= 9
        return ["in", "jupnavidx", v.split(",")]
    if k == "jupq":
        for x in v.split(","):
            s, i = x.split(":"); assert s in NAK and 1 <= int(i) <= 4
        return ["in", "jupq", v.split(",")]
    if k == "sunn":
        vals = v.split(","); assert all(x in NAK for x in vals), tok; return ["in", "sunn", vals]
    if k == "seg":
        parts = [["flag", x] if x in SEG_FLAGS else ["in", "segments", [x]] for x in v.split(",")]
        return parts[0] if len(parts) == 1 else ["or", parts]
    if k == "dn":
        assert v in ("day", "night"); return ["flag", v]
    if k in ("pm", "pms", "pmo", "pmc", "am", "amo", "ams"): return _cmp_or_in(k, op, v)
    if k in ("yb", "yc", "yr", "yrc", "gyr", "gyb", "myb", "myr"):
        who = {"g": "girl", "m": "groom"}.get(k[0], "subject")
        kk = k[1:] if who != "subject" else k
        basis = {"yb": "birth", "yc": "conception", "yr": "unstated", "yrc": "either"}[kk]
        if op == "=": return ["yr", who, basis, "in", [int(x) for x in v.split(",")]]
        if op == "%": return ["yr", who, basis, "par", v]
        return ["yr", who, basis, "cmp", [op, q(_num(v))]]
    if k.startswith(("d:", "nt:", "an:", "el:")):
        kind, ev = k.split(":")
        if kind == "el":
            assert op == "=" and v == "0"; return ["dc", ev, "el", [0]]
        off = 1 if kind == "an" else 0      # an:E=N  -> the day after the N-th night = day N+1 (both readings)
        if op == "=": return ["dc", ev, "in", [int(x) + off for x in v.split(",")]]
        if op == "%": return ["dc", ev, "par", v]
        return ["dc", ev, "cmp", [op, q(_num(v) + off)]]
    if k in ("varna", "veda", "sex"):
        return ["in", {"varna": "performer.varna", "veda": "performer.veda", "sex": "subject.sex"}[k], v.split(",")]
    if k == "ent": return ["in", "entry.type", v.split(",")]
    if k == "dir": return ["in", "dir", v.split(",")]
    if k == "ven": return ["in", "venus.visible_side", v.split(",")]
    if k == "f":
        raise ValueError(tok)
    if k.startswith("f:") or tok.startswith("f:"):
        field = k[2:]
        vals = []
        for x in v.split(","):
            vals.append(True if x == "true" else False if x == "false" else int(x) if re.fullmatch(r"-?\d+", x) else x)
        if op == "%": return ["par", field, v]
        if op != "=": return ["cmp", field, op, q(_num(v))]
        return ["in", field, vals]
    if k.startswith("fx:"):
        return ["cmp", k[3:], op, q(_num(v))]
    raise ValueError("unknown atom key " + k)

def _split(expr, sep):
    """Split on sep outside parentheses (8-FINAL: wrappers may hold & and |)."""
    out, depth, cur = [], 0, ""
    for ch in expr:
        if ch == "(": depth += 1
        elif ch == ")": depth -= 1
        if ch == sep and depth == 0: out.append(cur); cur = ""
        else: cur += ch
    out.append(cur); return out

def parse_expr(expr):
    ors = []
    for conj in _split(expr, "|"):
        ands = [atom(a) for a in _split(conj, "&")]
        ors.append(ands[0] if len(ands) == 1 else ["and", ands])
    return ors[0] if len(ors) == 1 else ["or", ors]

# ------------------------------------------------------------------ families / tags
def fields_of(ast, acc=None):
    acc = set() if acc is None else acc
    t = ast[0]
    if t in ("and", "or"):
        for a in ast[1]: fields_of(a, acc)
    elif t == "not": fields_of(ast[1], acc)
    elif t == "switch":
        fields_of(ast[2], acc)
        if ast[3][0] != "undef": fields_of(ast[3], acc)   # off branch 'undef' is the switch's own NOT_STATED, not a family
    elif t in ("in", "cmp", "par"): acc.add(("field", ast[1]))
    elif t == "flag": acc.add(("flag", ast[1]))
    elif t == "dc": acc.add(("event", ast[1]))
    elif t == "yr": acc.add(("year", ast[1]))
    elif t == "janma": acc.add(("janma", ast[1]))
    elif t == "undef": acc.add(("undef", ast[1]))
    elif t == "yghat": acc.add(("field", "yoga"))
    elif t == "tghat": acc.add(("field", "tord"))
    elif t == "sunoff": acc.add(("field", "nak"))
    elif t == "dfrac": acc.add(("flag", "day"))
    elif t == "nfrac": acc.add(("field", "nak"))
    elif t == "dpart": acc.add(("flag", ast[1]))
    elif t == "moonhouse": acc.add(("field", "moon")); acc.add(("field", "lagna"))
    elif t == "yfrac": acc.add(("field", "yoga"))
    elif t == "joff": acc.add(("janma", ast[1]))
    elif t == "prescribed": acc.add(("prescribed", ""))
    return acc

def families(ast):
    fam = set()
    for kind, name in fields_of(ast):
        if kind == "flag": fam.add(FAMILY_OF_FLAG[name])
        elif kind == "field":
            if name in FAMILY_OF_FIELD: fam.add(FAMILY_OF_FIELD[name])
            elif name.startswith("planet.") or name.startswith("venus.") or name.startswith("sun.") or name.startswith("lagna."):
                fam.add("planet_state")
            elif name.startswith("janma."): fam.add("janma")  # 8-FINAL: caller-declared personal birth facts
            else: fam.add("condition")
        elif kind == "event": fam.add(EVENT_FAMILY.get(name, "event_day"))
        elif kind == "year": fam.add("age")
        elif kind == "janma": fam.add("janma")
        elif kind == "undef": fam.add("undefined")
        elif kind == "prescribed": fam.add("event_day")
    return sorted(fam)

def tags(ast, note):
    tg = set()
    for kind, name in fields_of(ast):
        if kind == "field":
            if name.startswith("planet.") and ("asta" in name or "vrddha" in name): tg.add("guru_shukra_asta")
            if name.startswith("planet.") and "vakra" in name: tg.add("guru_vakra")
            if name.startswith(("pratikula.", "circumstance.death", "circumstance.parent")): tg.add("pratikula")
            if name == "venus.relative_position": tg.add("pratishukra")
            if name == "household.in_asaucha": tg.add("asaucha")
        if kind == "janma": tg.add("janma")
    s = json.dumps(ast)
    if '"jup", ["Leo' in s or '"jupnav", ["Leo' in s or '"jupq"' in s or ('"jup"' in s and '"Leo"' in s): tg.add("jupiter_leo")
    low = note.lower()
    for w in ("galagraha", "sopapada"):
        if w in low: tg.add(w)
    return sorted(tg)

def has(ast, t):
    if ast[0] == t: return True
    if ast[0] in ("and", "or"): return any(has(a, t) for a in ast[1])
    if ast[0] == "not": return has(ast[1], t)
    if ast[0] == "switch": return has(ast[2], t) or has(ast[3], t)
    return False

def _dual_day(ast):
    if ast[0] == "dc": return True       # 8-CORE convention: any day-count node (el included) marks the clause
    if ast[0] in ("and", "or"): return any(_dual_day(a) for a in ast[1])
    if ast[0] == "not": return _dual_day(ast[1])
    if ast[0] == "switch": return _dual_day(ast[2]) or _dual_day(ast[3])
    return False

def _dual_year(ast):
    if ast[0] == "yr": return ast[2] == "unstated"
    if ast[0] in ("and", "or"): return any(_dual_year(a) for a in ast[1])
    if ast[0] == "not": return _dual_year(ast[1])
    if ast[0] == "switch": return _dual_year(ast[2]) or _dual_year(ast[3])
    return False

# ------------------------------------------------------------------ parser
LINE_RE = re.compile(r'^([A-Z_]+-(?:P8-)?\d{3}(?:-P3C\d{2})?)(X?)([a-z]?)$')
EFFECTS = {"A", "R", "F", "E", "W", "O", "D", "N", "X"}

def parse_file(path):
    out = []
    for ln, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"): continue
        body, _, note = line.partition(" # ")
        if body.endswith(" #"): body = body[:-2]
        parts = body.split()
        m = LINE_RE.match(parts[0])
        if not m: raise ValueError(f"{path.name}:{ln}: bad id {parts[0]}")
        rid, xmark, suffix = m.group(1), m.group(2), m.group(3)
        eff = parts[1]; assert eff in EFFECTS, raw
        c = {"clause_id": rid + suffix, "record_id": rid, "extended_marker": bool(xmark), "effect": eff,
             "file": path.name, "line": ln, "note": note.strip(), "dsl": body.strip()}
        rest = parts[2:]
        if eff in ("N", "X"):
            c["code"] = rest[0]
            for p in rest[1:]:
                assert p.startswith("@"), raw
                k, v = p[1:].split("=", 1)
                if k == "var": g, o = v.split(":"); c["variant"] = {"group": g, "option": o}
            out.append(c); continue
        expr = None; attrs = {}
        for p in rest:
            if p.startswith("@"):
                k, v = p[1:].split("=", 1); attrs[k] = v
            else:
                assert expr is None, raw; expr = p
        c["ast"] = parse_expr(expr) if expr else None
        if "if" in attrs: c["applicability"] = parse_expr(attrs["if"])
        if "when" in attrs: c["when"] = parse_expr(attrs["when"])
        if "stage" in attrs: c["stage"] = attrs["stage"]
        if "window" in attrs: c["window"] = attrs["window"]; assert attrs["window"] in ("primary", "fallback")
        if "fams" in attrs: c["fams"] = sorted(attrs["fams"].split(","))
        if "suspends" in attrs: c["suspends"] = sorted(attrs["suspends"].split(","))
        if "var" in attrs:
            g, o = attrs["var"].split(":"); c["variant"] = {"group": g, "option": o}
        asts = [c[k] for k in ("ast", "when", "applicability") if c.get(k) is not None]
        if asts:
            comb = asts[0] if len(asts) == 1 else ["and", asts]
            c["families"] = families(comb); c["tags"] = tags(comb, c["note"])
            s = json.dumps(asts)
            c["has_undef"] = '"undef"' in s
            c["uses_switch"] = any(has(a, "switch") for a in asts)
            c["dual_day"] = any(_dual_day(a) for a in asts)
            c["dual_year"] = any(_dual_year(a) for a in asts)
        out.append(c)
    return out

def parse_all(folder=None):
    folder = Path(folder) if folder else FORMAL
    clauses = []
    for f in sorted(folder.glob("*.dsl")):
        clauses.extend(parse_file(f))
    ids = [c["clause_id"] for c in clauses]
    dup = sorted({x for x in ids if ids.count(x) > 1})
    assert not dup, dup
    return clauses

if __name__ == "__main__":
    cs = parse_all(sys.argv[1] if len(sys.argv) > 1 else None)
    print(len(cs), "clauses")
