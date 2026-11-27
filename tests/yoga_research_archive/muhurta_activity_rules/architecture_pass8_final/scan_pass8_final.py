#!/usr/bin/env python3
"""Concrete date-and-time windows from the pass-8 unified classifier.

Reuses the astro_muhurta UC-1.0.0 sky timelines (sky.Sky, windows.facts_at) read-only, adds the
pass-8 sky fields (Sun's nakshatra, Moon sign, Jupiter navamsha / nakshatra quarter, tithi start),
cuts the range at every transition, evaluates evaluator_pass8.unified_verdict per segment and merges
equal neighbours.  Run with the astro venv:
  PYTHONDONTWRITEBYTECODE=1 /workspace/astro_muhurta/venv/bin/python scan_pass8.py [--days N] [--start YYYY-MM-DD]
Writes example_windows_pass8.json (not part of the byte-identical build: depends on the ephemeris).
"""
from __future__ import annotations
import argparse, datetime, json, sys
from fractions import Fraction
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ASTRO = Path("/workspace/astro_muhurta")
sys.path.insert(0, str(ASTRO)); sys.path.insert(0, str(HERE))
from astronomy import jme_compat as jme  # noqa: E402
from astrology.panchanga.muhurta.activity_rules.unified import sky as usky, windows as uw  # noqa: E402
import evaluator_pass8 as E  # noqa: E402

SIGNS = uw.SIGNS; NAK = uw.NAK
ALL_KINDS = {"karana", "tithi", "pada", "yoga", "yoga_parts", "lagna", "navamsha", "sun", "jup", "month", "sun_events", "day_parts"}
_C360 = Fraction(360)

def _idx108(body):
    return lambda j: int(Fraction(usky._lon(j, body)) % _C360 * 108 / _C360)
def _idx27(body):
    return lambda j: int(Fraction(usky._lon(j, body)) % _C360 * 27 / _C360)

def ghatika_values():
    ys, ts = set(), set()
    def walk(a):
        if not isinstance(a, list) or not a: return
        if a[0] == "yghat": ys.add(a[2])
        if a[0] == "tghat": ts.add(a[1])
        for x in a[1:]:
            if isinstance(x, list): walk(x)
    for act in E.UNI["activities"].values():
        for c in act["clauses"]:
            for k in ("ast", "when", "applicability"): walk(c.get(k))
    return sorted(ys), sorted(ts)

class P8Sky:
    def __init__(self, place, start, days):
        self.sky = usky.Sky(place, start, days)
        a, b = self.sky.pad
        self.sun_nak = usky._timeline(_idx27(jme.SUN), a, b, 1.0)
        self.jup_pada = usky._timeline(_idx108(jme.JUPITER), a, b, 1.0)
        self.yg, self.tg = ghatika_values()
    def cuts(self):
        s = self.sky; pts = set(s.boundaries(ALL_KINDS))
        for tl in (self.sun_nak, self.jup_pada): pts |= {jd for jd, _ in tl[1:]}
        for jd, _ in s.tithi:
            for g in self.tg: pts.add(jd + g / 60.0)
        for jd, _ in s.yoga:
            for g in self.yg: pts.add(jd + g / 60.0)
        return [s.start_jd] + sorted(p for p in pts if s.start_jd < p < s.end_jd) + [s.end_jd]
    def facts(self, t):
        f = uw.facts_at(self.sky, t, "amanta")
        f["sunn"] = NAK[usky.Sky.at(self.sun_nak, t)]
        f["moon"] = SIGNS[usky.Sky.at(self.sky.pada, t) // 9]
        jp = usky.Sky.at(self.jup_pada, t)
        f["jupnav"] = SIGNS[jp % 12]; f["jupnavidx"] = "%s:%d" % (SIGNS[jp // 9], jp % 9 + 1); f["jupq"] = "%s:%d" % (NAK[jp // 4], jp % 4 + 1)
        ti = uw._idx(self.sky.tithi, t); f["tithi_start"] = self.sky.tithi[ti][0]
        f["civil"] = tuple(f["civil"])
        return f

def memo_key(f, yg, tg):
    skip = {"s", "yoga_start", "yoga_end", "tithi_start"}
    k = tuple(sorted((x, v) for x, v in f.items() if x not in skip))
    s = Fraction(f["s"]); ys = Fraction(f["yoga_start"]); ye = Fraction(f["yoga_end"]); ts = Fraction(f["tithi_start"])
    return k + tuple(s < ys + Fraction(g, 60) for g in yg) + (s < ys + (ye - ys) / 2,) + tuple(s < ts + Fraction(g, 60) for g in tg)

def scan(place, start, days, acts, ctx=None, cfg=None):
    P = P8Sky(place, start, days); cuts = P.cuts(); out = {}
    for act in acts:
        res = []
        for rite in E.UNI["activities"][act]["rites"]:
            memo = {}; ws = []
            for i in range(len(cuts) - 1):
                a, b = cuts[i], cuts[i + 1]
                f = P.facts(a); k = memo_key(f, P.yg, P.tg)
                if k not in memo: memo[k] = E.unified_verdict(act, rite, f, ctx or {}, cfg)
                v = memo[k]
                key = (v["status"], v["grade"], bool(v["conditions"]), tuple(v.get("variant_statuses") or ()))
                if ws and ws[-1]["_k"] == key: ws[-1]["end_jd"] = b; continue
                ws.append({"_k": key, "start_jd": a, "end_jd": b, "rite": rite, "status": v["status"], "grade": v["grade"],
                           "has_conditions": bool(v["conditions"]), "conditions": v["conditions"][:8],
                           "variant_statuses": v.get("variant_statuses"), "deciding_dimensions": v.get("deciding_dimensions"),
                           "fail_factors": v.get("fail_factors"), "combinations": v.get("combinations")})
            for w in ws:
                w.pop("_k"); w["start"] = uw.fmt_local(P.sky, w["start_jd"]); w["end"] = uw.fmt_local(P.sky, w["end_jd"])
                w["start_jd"] = repr(w["start_jd"]); w["end_jd"] = repr(w["end_jd"])
            res.extend(ws)
        out[act] = res
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--days", type=int, default=2); ap.add_argument("--start", default="2026-11-21")
    ap.add_argument("--acts", default=",".join(["sagai_vagdana", "simantonnayana", "chhathi_shashthi_puja", "griha_pravesh_new", "griha_pravesh_after_travel", "griha_pravesh_old", "vivah", "travel"]))
    a = ap.parse_args()
    place = {"latitude": 23.2472446, "longitude": 69.668339, "timezone": "Asia/Kolkata", "name": "Bhuj (UC test place)"}
    st = datetime.date.fromisoformat(a.start)
    w = scan(place, st, a.days, a.acts.split(","))
    doc = {"kind": "example_windows_pass8", "version": "8-CORE-1.0.0", "place": place, "start": a.start, "days": a.days,
           "caller_facts": {}, "note": "No personal facts supplied: personal factors appear as conditions; unselected variant groups are enumerated (status 'variant' when they disagree). Times are Asia/Kolkata (IST).",
           "activities": w}
    (HERE / "example_windows_pass8.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for act, ws in w.items():
        print(act, len(ws), [(x["rite"], x["start"][5:16], x["end"][5:16], x["status"], x["grade"]) for x in ws if x["status"] == "doable"][:6])
