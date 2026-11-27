#!/usr/bin/env python3
"""Concrete date-and-time windows from the pass-8 FINAL unified classifier (8-FINAL-1.0.0).

Reuses the astro_muhurta UC-1.0.0 sky timelines (sky.Sky, windows.facts_at) read-only, adds the
pass-8 sky fields (Sun's nakshatra, Moon sign, Jupiter navamsha / nakshatra quarter, tithi start; 8-FINAL: sunrise,
sunset, next sunrise, Moon-nakshatra start/end),
cuts the range at every transition, evaluates evaluator_pass8_final.unified_verdict per segment and merges
equal neighbours.  Run with the astro venv:
  PYTHONDONTWRITEBYTECODE=1 /workspace/astro_muhurta/venv/bin/python scan_pass8_final.py [--days N] [--start YYYY-MM-DD]
Writes example_windows_pass8_final.json (not part of the byte-identical build: depends on the ephemeris).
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
import evaluator_pass8_final as E  # noqa: E402

SIGNS = uw.SIGNS; NAK = uw.NAK
ALL_KINDS = {"karana", "tithi", "pada", "yoga", "yoga_parts", "lagna", "navamsha", "sun", "jup", "month", "sun_events", "day_parts"}
_C360 = Fraction(360)

def _idx108(body):
    return lambda j: int(Fraction(usky._lon(j, body)) % _C360 * 108 / _C360)
def _idx27(body):
    return lambda j: int(Fraction(usky._lon(j, body)) % _C360 * 27 / _C360)

FRAC_NODES = set()   # 8-FINAL: ("dfrac", n, d) / ("dpart", side, a, b, d) / ("nfrac", nak, a, b) cut points
def ghatika_values():
    ys, ts = set(), set()
    def walk(a):
        if not isinstance(a, list) or not a: return
        if a[0] == "yghat": ys.add(a[2])
        if a[0] == "tghat": ts.add(a[1])
        if a[0] in ("dfrac", "dpart", "nfrac"): FRAC_NODES.add(tuple(a))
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
        # 8-FINAL: fractional day / night / nakshatra cut points (positions as floats; every evaluation is exact)
        for ev in s.events:
            if ev[1] != "rise": continue
            r, st, nx, _ = self.sky.day_of(ev[0])
            if st is None: continue
            for nd in FRAC_NODES:
                if nd[0] == "dfrac": pts.add(r + (st - r) * nd[1] / nd[2])
                if nd[0] == "dpart":
                    a0, b0 = (r, st) if nd[1] == "day" else (st, nx)
                    if b0 is None: continue
                    pts.add(a0 + (b0 - a0) * nd[2] / nd[4]); pts.add(a0 + (b0 - a0) * nd[3] / nd[4])
        naks = self._nak_bounds()
        for (ns, ne, nk) in naks:
            for nd in FRAC_NODES:
                if nd[0] == "nfrac" and nd[1] == nk:
                    pts.add(ns + (ne - ns) * nd[2] / 60.0); pts.add(ns + (ne - ns) * nd[3] / 60.0)
        return [s.start_jd] + sorted(p for p in pts if s.start_jd < p < s.end_jd) + [s.end_jd]
    def _nak_bounds(self):
        pd = self.sky.pada; out = []
        starts = [k for k in range(len(pd)) if k == 0 or pd[k][1] // 4 != pd[k - 1][1] // 4]
        for j, k in enumerate(starts):
            end = pd[starts[j + 1]][0] if j + 1 < len(starts) else self.sky.pad[1]
            out.append((pd[k][0], end, NAK[pd[k][1] // 4]))
        return out
    def facts(self, t):
        f = uw.facts_at(self.sky, t, "amanta")
        r, st, nx, _ = self.sky.day_of(t)
        f["day_start"], f["day_end"], f["next_day_start"] = r, st, nx
        for (ns, ne, nk) in getattr(self, "_nb", None) or self.__dict__.setdefault("_nb", self._nak_bounds()):
            if ns <= t < ne: f["nak_start"], f["nak_end"] = ns, ne; break
        f["sunn"] = NAK[usky.Sky.at(self.sun_nak, t)]
        f["moon"] = SIGNS[usky.Sky.at(self.sky.pada, t) // 9]
        jp = usky.Sky.at(self.jup_pada, t)
        f["jupnav"] = SIGNS[jp % 12]; f["jupnavidx"] = "%s:%d" % (SIGNS[jp // 9], jp % 9 + 1); f["jupq"] = "%s:%d" % (NAK[jp // 4], jp % 4 + 1)
        ti = uw._idx(self.sky.tithi, t); f["tithi_start"] = self.sky.tithi[ti][0]
        f["civil"] = tuple(f["civil"])
        return f

def memo_key(f, yg, tg):
    skip = {"s", "yoga_start", "yoga_end", "tithi_start", "day_start", "day_end", "next_day_start", "nak_start", "nak_end"}
    k = tuple(sorted((x, v) for x, v in f.items() if x not in skip))
    s = Fraction(f["s"]); ys = Fraction(f["yoga_start"]); ye = Fraction(f["yoga_end"]); ts = Fraction(f["tithi_start"])
    base = k + tuple(s < ys + Fraction(g, 60) for g in yg) + (s < ys + (ye - ys) / 2,) + tuple(s < ts + Fraction(g, 60) for g in tg)
    # 8-FINAL: the fractional nodes' truth values at s (exact)
    fr = []
    for nd in sorted(FRAC_NODES, key=repr):
        fr.append(E.ev(list(nd), f, E.Env({}, None, None, {x: True for x in E.SWITCH_FLAGS})))
    return base + tuple(fr)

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
                key = (v["status"], v["grade"], bool(v.get("conditions")), tuple(v.get("variant_statuses") or ()))
                if ws and ws[-1]["_k"] == key: ws[-1]["end_jd"] = b; continue
                ws.append({"_k": key, "start_jd": a, "end_jd": b, "rite": rite, "status": v["status"], "grade": v["grade"],
                           "has_conditions": bool(v.get("conditions")), "conditions": (v.get("conditions") or [])[:8],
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
    ap.add_argument("--core29", action="store_true", help="include_extended_list_texts=False (core-29 texts only)")
    a = ap.parse_args()
    cfg = dict(E.DEFAULT_CFG, include_extended_list_texts=not a.core29)
    place = {"latitude": 23.2472446, "longitude": 69.668339, "timezone": "Asia/Kolkata", "name": "Bhuj (UC test place)"}
    st = datetime.date.fromisoformat(a.start)
    w = scan(place, st, a.days, a.acts.split(","), None, cfg)
    doc = {"kind": "example_windows_pass8_final", "version": "8-FINAL-1.0.0", "place": place, "start": a.start, "days": a.days,
           "caller_facts": {}, "include_extended_list_texts": cfg["include_extended_list_texts"], "note": "No personal facts supplied: personal factors appear as conditions; unselected variant groups are enumerated (status 'variant' when they disagree). Times are Asia/Kolkata (IST).",
           "activities": w}
    (HERE / ("example_windows_pass8_final%s.json" % ("_core29" if a.core29 else ""))).write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for act, ws in w.items():
        print(act, len(ws), [(x["rite"], x["start"][5:16], x["end"][5:16], x["status"], x["grade"]) for x in ws if x["status"] == "doable"][:6])
