import sys, random, copy, json
sys.path.insert(0, '/workspace/astro_733')
import astrology.yogas.engine as ye
P = ["Sun","Moon","Mars","Mercury","Jupiter","Venus","Saturn","Rahu","Ketu"]
def capture_ctx(v, *a, **kw):
    box = {}; v.yogas=[{"name":"probe"}]; o=v.check_library
    v.check_library = lambda n, c: box.setdefault("ctx", c) and False
    v.verify_chart(*a, **kw); v.check_library=o; return box["ctx"]
targets = sys.argv[1].split(',')
opts_list = json.loads(sys.argv[2]) if len(sys.argv)>2 else [{}]
rng = random.Random(int(sys.argv[3]) if len(sys.argv)>3 else 1)
VARG=["D2","D3","D7","D9","D10","D12","D16","D30","D60"]
found = {}
vs = [ye.YogaVerifier(None, o) for o in opts_list]
for it in range(int(sys.argv[4]) if len(sys.argv)>4 else 20000):
    pl = {p: float(rng.randrange(12)*30 + rng.choice([2.5,10.0,15.0,20.0,28.0])) for p in P[:7]}
    r = rng.randrange(12)*30+rng.choice([5.0,15.0,25.0]); pl["Rahu"]=r; pl["Ketu"]=(r+180)%360
    asc = float(rng.randrange(12)*30+rng.choice([3.0,15.0,27.0]))
    kw = {}
    if rng.random()<0.5:
        kw["planetary_states"] = {p: {"shadbala": float(rng.randint(300,700)), "is_combust": False} for p in P[:7]}
    try:
        ctx = capture_ctx(ye.YogaVerifier(), pl, asc, **kw)
    except Exception: continue
    extra = {}
    if rng.random()<0.5:
        extra = {"charts": {d: {p: float(rng.randrange(360)) for p in pl} for d in VARG},
                 "planetary_states": {p: {"shadbala": float(rng.randint(400,800))} for p in P[:7]},
                 "karakas": {"Atmakaraka": rng.choice(P[:7])}, "arudhas": {"AL": float(rng.randrange(360))},
                 "tithi": rng.randint(1,30), "weekday": rng.randint(0,6)}
    for t in targets:
        if t in found: continue
        for i, v in enumerate(vs):
            try: res = getattr(v, "_check_"+t)(dict(copy.deepcopy(ctx), **extra))
            except Exception: continue
            if res:
                found[t] = (pl, asc, kw, extra, i); print("FOUND", t, i, it, flush=True); break
    if len(found)==len(targets): break
json.dump({t: [f[0], f[1], f[2], f[3], f[4]] for t, f in found.items()}, open('/workspace/research/p3/found_%s.json' % (sys.argv[5] if len(sys.argv)>5 else 'x'), 'w'))
print("missing", [t for t in targets if t not in found])
