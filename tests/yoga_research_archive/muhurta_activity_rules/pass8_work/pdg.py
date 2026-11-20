import json,re,sys
d={p['pdf_page']:re.sub(r'\s+',' ',p['text']) for p in json.load(open('/workspace/research/muhurta_activity_rules/sources/pass2/piyushadhara_pages_ocr.json'))}
pages=[int(x) for x in sys.argv[1].split(',')];pat=sys.argv[2];w=int(sys.argv[3]) if len(sys.argv)>3 else 200
for p in pages:
    for m in re.finditer(pat,d[p]):print(p,'…',d[p][max(0,m.start()-w):m.end()+w],'\n')
