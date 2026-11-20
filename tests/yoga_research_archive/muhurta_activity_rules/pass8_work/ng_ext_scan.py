import json,sys,re,lib8
sys.path.insert(0,'pass8_work')
G=json.load(open('extraction_gaps_pass8.json'));R=json.load(open('rules.json'))
idx={r['id']:(a,r) for a,v in R.items() for r in v['rules']}
core=[t['text'] for t in G['primary_text_matrix']]
cw=lambda w: w in core or any(w in c for c in core) or w in ('Baudhayana Grhyasutra','Visnu Smrti','Samskara Ratnamala (Bhatta Gopinatha Dikshita)')
rs=[g for g in G['records'] if g['category']=='non_gating' and not cw(g['work'])]
print(len(rs))
T=re.compile(r'नक्षत्र|तिथ|मुहूर्त|पक्ष|अयन|ऋतौ|मास|वार|लग्न|प्रातः|सायं|मध्याह्न|रात्र|दिवा|nakṣatr|tith|muhūrt|pakṣ|ayan|māsa|vāra|lagna|prāta|sāya|rātr|divā|aparāhṇ|pūrvāhṇ|star|lunar|month|day|night|moon|sun|hour|time|Thithi|asterism',re.I)
out=[]
for g in rs:
    a,r=idx[g['record']];lc=r.get('local_copy');q=r['quote']
    ok=bool(lc) and lib8.found(q,lc)
    m=T.findall(q or '')
    out.append(dict(id=g['record'],work=g['work'],role=g['role'],factor=g['factor'],lc=lc,ok=ok,hits=sorted(set(m)),q=q[:160]))
json.dump(out,open('pass8_work/ng_ext_scan.json','w'),ensure_ascii=False,indent=0)
import collections
print(collections.Counter(o['ok'] for o in out),collections.Counter(bool(o['hits']) for o in out),collections.Counter(o['role'] for o in out))
