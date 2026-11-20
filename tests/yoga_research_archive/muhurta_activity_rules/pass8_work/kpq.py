"""Kalaprakasika helpers: printed page of a quote (the bare page number at the top of its page), chapter and text line.
Matches the whole quote whitespace-insensitively; asserts a single occurrence."""
import re
LC='sources/kalaprakashika_pdf_text.txt'
L=open(LC).read().split('\n')
S='';IDX=[]
for i,l in enumerate(L):
    for c in l:
        if not c.isspace():S+=c;IDX.append(i)
def where(q):
    k=re.sub(r'\s+','',q);p=S.find(k)
    assert p>=0,q
    assert S.find(k,p+1)<0,('not unique',q)
    i=IDX[p];pg=None;ch=None
    for j in range(i,0,-1):
        if pg is None and re.fullmatch(r'\s*\d{1,3}\.?\s*',L[j]):pg=int(re.sub(r'\D','',L[j]))
        m=re.search(r'CHAPTER[ ,.]*([IVXLtl]+[ IVXLtl]*)',L[j])
        if ch is None and m:ch=re.sub(r'\s','',m.group(1)).replace('t','I').replace('l','I')
        if pg and ch:break
    return pg,ch,i+1
