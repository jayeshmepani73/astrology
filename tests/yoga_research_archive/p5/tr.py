"""tr.py <python path> <status text> <test file> : mark a tracker row verified and recount."""
import re,sys
p='/workspace/port/nirnay/docs/PORTING_TRACKER.md'
s=open(p).read(); L=s.split('\n')
path,status,test=sys.argv[1:4]
hit=0
for i,l in enumerate(L):
    if l.startswith('| ') and l.split(' | ')[1]==f'`{path}`':
        c=l.split(' | ')
        n=sum(1 for _ in open('/workspace/astro_733/'+path))
        c[2]=f'{n:,}'
        c[5]=status; c[6]=f'`{test}` |' if test!='-' else '- |'
        L[i]=' | '.join(c); hit+=1
assert hit==1,hit
s='\n'.join(L)
files=0;lines=0
for l in L:
    m=re.match(r'\| \d+ \| `[^`]+` \| ([\d,]+) \|',l)
    if m:
        c=l.split(' | ')
        st=c[5]
        if st.startswith('parity-verified') or st.startswith('deduplicated') or st.startswith('adapter'):
            files+=1;lines+=int(m.group(1).replace(',',''))
tot=sum(int(re.match(r'\| \d+ \| `[^`]+` \| ([\d,]+) \|',l).group(1).replace(',','')) for l in L if re.match(r'\| \d+ \| `[^`]+` \| ([\d,]+) \|',l))
s=re.sub(r'Parity-verified, deduplicated onto lib/src, or adapters over lib/src: \d+ files, [\d,]+ lines\.',f'Parity-verified, deduplicated onto lib/src, or adapters over lib/src: {files} files, {lines:,} lines.',s)
s=re.sub(r'Files in scope: 143 Python files, [\d,]+ lines',f'Files in scope: 143 Python files, {tot:,} lines',s)
s=re.sub(r'Lines ported: [\d,]+ of [\d,]+ \([\d.]+%\)',f'Lines ported: {lines:,} of {tot:,} ({lines/tot*100:.2f}%)',s)
open(p,'w').write(s); print(files,lines,f'{lines/tot*100:.2f}')
