"""Map MC ch.verse -> Piyushadhara (Joshi ed.) PDF page by n-gram overlap of the e-text verse with page OCR."""
import json,re,sys,lib8
D=json.load(open(lib8.P/'sources/pass2/piyushadhara_pages_ocr.json'))
V={(c,n):t for c,n,t in lib8.mc_verses()}
def grams(s,k=4):
    s=re.sub(r'[^\u0900-\u097F]','',s);s=re.sub(r'[\u093c\u094d\u0901\u0902\u0903\u093e-\u094c]','',s)
    return {s[i:i+k] for i in range(len(s)-k+1)}
PG=[(p['pdf_page'],grams(p['text'])) for p in D]
def find(c,n,top=3):
    g=grams(V[(c,n)]);sc=sorted(((len(g&pg)/max(1,len(g)),pp) for pp,pg in PG),reverse=True)[:top]
    return sc
if __name__=='__main__':
    for a in sys.argv[1:]:
        c,n=map(int,a.split('.'));print(a,[(round(s,2),p) for s,p in find(c,n)])
