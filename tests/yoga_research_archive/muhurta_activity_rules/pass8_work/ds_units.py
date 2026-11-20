import re,html
from lib8 import P
B='sources/pass5/gretil_zip/1_sanskr/6_sastra/4_dharma/'
DS={'Apastamba Dharmasutra':B+'sutra/apastd_u.htm','Baudhayana Dharmasutra':B+'sutra/baudhd_u.htm','Vasistha Dharmasutra':B+'sutra/vasist_u.htm','Vaikhanasa Dharmasutra':B+'sutra/vaikhd_u.htm','Narada Smrti':B+'smrti/narads_u.htm','Parasara Smrti':B+'smrti/pars1__u.htm','Angirasa Smrti':B+'smrti/angirsau.htm','Katyayana Smrti':B+'smrti/katy1__u.htm','Brhaspati Smrti':B+'smrti/brhasp_u.htm'}
LAB=re.compile(r'^((?:Ap|Baudh|Va\.|Vaikh ?|N|Par|K\.|BP)[\d.,()\-]+[a-z]*)/?[\s.]+(.*)$')
LAB2=re.compile(r'^(.*?)//\s*(Ang_[\d.]+)\s*//\s*$')
def lines(lc):
    t=open(P/lc,encoding='utf-8',errors='replace').read();t=html.unescape(re.sub(r'<[^>]+>','\n',t))
    return [l.strip() for l in t.splitlines() if l.strip()]
def units(lc):
    out=[];buf=[]
    for l in lines(lc):
        m=LAB.match(l)
        if m:out.append((m.group(1),m.group(2)));continue
        m=LAB2.match(l)
        if m:out.append((m.group(2),' '.join(buf+[m.group(1)])));buf=[];continue
        if 'Ang' in lc or 'angir' in lc:buf.append(l)
    return out
def plain(s):return re.sub(r'\s+',' ',re.sub(r'[\[\]\\^()%$&]|(?<=\w)[.\-](?=\w)',lambda m:' ' if m.group(0) in '.-' else '',s))
