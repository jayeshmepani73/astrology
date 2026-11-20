import re,unicodedata,lib8
from lib8 import P
def tl(s):return lib8.translit(s)
def units(lc):
    raw=(P/lc).read_text(errors='ignore').split('\n');out=[]
    if '/titus/' in lc:
        st={};order=['Prasna','Adhyaya','Patala','Khanda','Chapter','Paragraph']
        for l in raw:
            m=re.match(r'\s*(Prasna|Adhyaya|Patala|Khanda|Chapter|Paragraph): (\d+)',l)
            if m:
                st[m[1]]=m[2]
                for k in order[order.index(m[1])+1:]:st.pop(k,None)
                continue
            m=re.match(r'\s*(Sentence|Verse): (\d+)\s+(.*)',l)
            if m:out.append(('.'.join(st[k] for k in order if k in st)+'.'+m[2],m[3].strip()))
            elif out and l.strip() and not l.startswith('==='):
                if len(l)<400 and not re.search(r'[<>{}]',l):out[-1]=(out[-1][0],out[-1][1]+' '+l.strip())
        return out
    buf=[]
    for l in raw:
        s=l.strip()
        if not s:continue
        m=re.match(r'\((\w+_[\d.,\-]+)\)$',s)
        if m:out.append((m[1],' '.join(buf)));buf=[];continue
        m=re.match(r'(ŚGS_[\w.]+):\s*(.*)',s)
        if m:out.append((m[1],m[2]));continue
        m=re.search(r'//\s*(\w+_[\d.,]+)\s*(//)?\s*$',s)
        if m:buf.append(s[:m.start()]);out.append((m[1],' '.join(buf)));buf=[];continue
        if re.match(r'JaimGS \d',s):buf=[];continue
        buf.append(s)
    return out
