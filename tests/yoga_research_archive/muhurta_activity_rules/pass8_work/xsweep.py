"""Full-text sweep: python3 xsweep.py LOCAL_COPY WORK_CANONICAL [maxshow] -> per open activity: hit count and hits."""
import re,sys,json
sys.path.insert(0,'pass8_work');import kw59,lib8
lc=sys.argv[1];w=sys.argv[2];n=int(sys.argv[3]) if len(sys.argv)>3 else 6
T=(lib8.P/lc).read_text(errors='ignore')
U=[re.sub(r'\s+',' ',u).strip() for u in re.split(r'//|\n',T)];U=[u for u in U if u]
op=json.load(open(lib8.W/'work_name_map.json'))['extended_primary_works'][w]['open_activities']
for a in op:
    rx=re.compile(kw59.KW[a]);h=[u for u in U if rx.search(lib8.translit(u))]
    if '--time' in sys.argv:h=[u for u in h if re.search(kw59.TIME,lib8.translit(u))]
    print('==',a,len(h))
    for u in h[:n]:print('    ',u[:200])
