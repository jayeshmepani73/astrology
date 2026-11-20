import json,re,sys
d={p['pdf_page']:re.sub(r'\s+',' ',p['text']) for p in json.load(open('/workspace/research/muhurta_activity_rules/sources/pass2/narada_pages_ocr.json'))}
if __name__=='__main__':
    pat=sys.argv[1];w=int(sys.argv[2]) if len(sys.argv)>2 else 80;pages=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else sorted(d)
    for p in pages:
        for m in re.finditer(pat,d[p]):print(p,'…',d[p][max(0,m.start()-w):m.end()+w])
