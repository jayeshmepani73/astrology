"""Download all sa.wikisource pages with a given prefix (raw wikitext) into one file, pages in title order."""
import json,sys,urllib.parse,urllib.request,time
API='https://sa.wikisource.org/w/api.php'
def get(params):
    body=urllib.parse.urlencode(params).encode()
    for k in range(5):
        try:return json.load(urllib.request.urlopen(urllib.request.Request(API,data=body,headers={'User-Agent':'research-bot/1.0 (muhurta research)'}),timeout=90))
        except Exception as e:err=e;time.sleep(5)
    raise SystemExit('fail %s %s'%(err,params.get('titles','')[:80]))
def titles(prefix):
    out=[];c={}
    while True:
        d=get(dict(action='query',list='allpages',apprefix=prefix,aplimit=500,format='json',**c))
        out+= [x['title'] for x in d['query']['allpages']]
        if 'continue' in d:c={'apcontinue':d['continue']['apcontinue']}
        else:break
    return out
def dl(prefix,outf):
    T=titles(prefix);texts={}
    for i in range(0,len(T),20):
        d=get(dict(action='query',prop='revisions',rvprop='content',rvslots='main',titles='|'.join(T[i:i+20]),format='json',formatversion=2))
        for p in d['query']['pages']:
            if 'revisions' in p:texts[p['title']]=p['revisions'][0]['slots']['main']['content']
    with open(outf,'w') as f:
        for t in T:
            if t in texts:f.write('\n==== PAGE: %s ====\n'%t+texts[t]+'\n')
    print(outf,len(T),len(texts))
if __name__=='__main__':dl(sys.argv[1],sys.argv[2])
