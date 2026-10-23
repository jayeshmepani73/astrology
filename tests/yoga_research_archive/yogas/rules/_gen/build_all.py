import render, batch_a, batch_b, batch_c, re
rows=[]
for mod in (batch_a,batch_b,batch_c):
    for y in mod.Y:
        render.write(y)
        st=y['status']
        short=('NO SOURCE' if 'NO SOURCE' in st else 'BLOCKED' if 'BLOCKED' in st else 'ALIAS' if st.startswith('ALIAS') else 'DEFINED')
        tier=re.findall(r'T[0-4]',st); 
        g=[x for x in y['gaps'] if not x.startswith(('No retrograde','Qualifier sweep'))]
        rows.append((y['name'],y['batch'],f"[{y['file']}]({y['file']})",short+(' ('+'/'.join(dict.fromkeys(tier))+')' if tier else ''),'; '.join(g) or '—'))
hdr='''# Yoga rule architectures — index

- Scope: batches A–C (104 rule files: 29 + 38 + 37), plus shared [primitives.md](primitives.md). Batch B includes Damini, which the engine DB lacks.
- Every file contains: inputs, configuration options, an evidence table (rule | tier | citation), pseudocode, a decision table of every path, edge-case tests with hand traces, and gaps.
- Every file is evaluated in both modes (WITH and WITHOUT cancellations) per primitives P0.
- Status values:
  - DEFINED: at least one cited formation rule exists.
  - ALIAS: routes to another file's logic.
  - NO SOURCE: no verse found in the input set; the rule is evaluated only when `allow_unsourced_rules = TRUE` (T3).
  - BLOCKED: a required definition is missing from the inputs.
- Pending: batches D–G are not yet written. Note that `/workspace/research/yogas/audit_D.md` does not exist.

'''
open('../index.md','w').write(hdr+render.table(['Yoga','Batch','File','Status','Open gaps'],rows))
from collections import Counter
print(len(rows),Counter(r[3].split(' ')[0] for r in rows))
