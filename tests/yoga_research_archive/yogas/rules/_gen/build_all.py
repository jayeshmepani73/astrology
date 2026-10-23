import render, batch_a, batch_b, batch_c, batch_d, batch_e, batch_f, batch_g, recheck, re
from collections import Counter
recheck.apply_AC(batch_a.Y, batch_b.Y, batch_c.Y)
rows=[]; seen=set()
for mod in (batch_a,batch_b,batch_c,batch_d,batch_e,batch_f,batch_g):
    for y in mod.Y:
        recheck.resolve_gaps(y)
        render.write(y)
        assert y['file'] not in seen, y['file']; seen.add(y['file'])
        st=y['status'].upper()
        short=next((k for k in ('NO SOURCE','BLOCKED','ALIAS','CONDITIONAL','NOT APPLICABLE') if k in st.replace('_',' ')),'DEFINED')
        tier=re.findall(r'T[0-4]',y['status'])
        g=[x for x in y['gaps'] if not x.startswith(('No retrograde','Qualifier sweep'))]
        rows.append((y['name'],y['batch'],f"[{y['file']}]({y['file']})",short+(' ('+'/'.join(dict.fromkeys(tier))+')' if tier else ''),'; '.join(g) or '—'))
hdr=open('index_header.md').read()
chg='\n## A–C changes log (citation recheck)\n\n'+render.table(['Yoga','Batch','Change'],recheck.CHANGES)+'\n'
c=Counter(r[3].split(' (')[0] for r in rows); b=Counter(r[1] for r in rows)
cnt=f"\n## Counts\n\n- Files: {len(rows)} — "+', '.join(f'{k} {v}' for k,v in sorted(b.items()))+'\n- Status: '+', '.join(f'{k} {v}' for k,v in c.items())+'\n\n## Index\n\n'
open('../index.md','w').write(hdr+cnt+render.table(['Yoga','Batch','File','Status','Open gaps'],rows)+chg)
print(len(rows),dict(b),dict(c),len(recheck.CHANGES))
