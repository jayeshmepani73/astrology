import io,requests,json,traceback
from concurrent.futures import ThreadPoolExecutor
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from urllib.parse import quote
from pathlib import Path
from pypdf import PdfReader,PdfWriter,PageObject
P=Path('/workspace/research/muhurta_activity_rules/sources/pass3')
URL='https://archive.org/download/NaradSamhitaJyotish1906KhemrajPress/'+quote('Narad Samhita Jyotish 1906 - Khemraj Press.pdf')
class RemotePDF(io.RawIOBase):
 def __init__(self):
  self.pos=0;self.size=385048239;self.block=262144;self.cache={};self.calls=0;self.total=0;self.session=requests.Session();self.url=URL
 def seekable(self):return True
 def readable(self):return True
 def tell(self):return self.pos
 def seek(self,off,whence=0):self.pos=off if whence==0 else self.pos+off if whence==1 else self.size+off;return self.pos
 def fetch(self,k):
  cache=P/f'http_block_{k}.bin'
  if k in self.cache:return
  if cache.exists():self.cache[k]=cache.read_bytes();return
  start=k*self.block;end=min(start+self.block,self.size)-1
  session=requests.Session();session.mount('https://',HTTPAdapter(max_retries=Retry(total=3,backoff_factor=.5,status_forcelist=[429,500,502,503,504])))
  z=session.get(self.url,headers={'Range':f'bytes={start}-{end}'},timeout=90);z.raise_for_status();assert z.status_code==206;assert z.headers['Content-Range'].startswith(f'bytes {start}-')
  self.cache[k]=z.content;cache.write_bytes(z.content);self.calls+=1;self.total+=len(z.content)
  print('range',self.calls,'block',k,flush=True)
 def read(self,n=-1):
  if n<0:n=self.size-self.pos
  n=min(n,self.size-self.pos)
  if n>16000000:raise RuntimeError('Unexpected full-volume read declined: '+str(n))
  if n>self.block:
   with ThreadPoolExecutor(max_workers=6) as pool:list(pool.map(self.fetch,range(self.pos//self.block,(self.pos+n-1)//self.block+1)))
  out=bytearray()
  while n>0:
   k=self.pos//self.block;off=self.pos%self.block
   if k not in self.cache and (P/f'http_block_{k}.bin').exists():self.cache[k]=(P/f'http_block_{k}.bin').read_bytes()
   if k not in self.cache:
    start=k*self.block;end=min(start+self.block,self.size)-1
    z=self.session.get(self.url,headers={'Range':f'bytes={start}-{end}'},timeout=90);z.raise_for_status();assert z.status_code==206,(z.status_code,z.headers);assert z.headers['Content-Range'].startswith(f'bytes {start}-'),z.headers
    self.url=z.url;self.cache[k]=z.content;self.calls+=1;self.total+=len(z.content)
    print('range',self.calls,'bytes',self.total,'block',k,flush=True)
    if self.calls==5:traceback.print_stack(limit=12)
    (P/f'http_block_{k}.bin').write_bytes(z.content)
   take=min(n,len(self.cache[k])-off)
   if take<=0:break
   out.extend(self.cache[k][off:off+take]);self.pos+=take;n-=take
  return bytes(out)
f=RemotePDF();r=PdfReader(f,strict=True);print('reader_initialized',flush=True);print('pageCount',r.trailer['/Root']['/Pages']['/Count'],flush=True)
# Selected primary pages, not a downloaded full volume.
import sys
for page in [int(x) for x in sys.argv[1].split(',')]:
 if (P/f'Narada_source_pdfpage{page}.pdf').exists():continue
 def getpage(node,index):
  obj=node.get_object();kids=obj.get('/Kids')
  if kids is None:return obj
  if len(kids)==obj.get('/Count'):return kids[index].get_object()
  for kid in kids:
   ch=kid.get_object();cnt=ch.get('/Count',1)
   if index<cnt:return getpage(kid,index)
   index-=cnt
  raise IndexError(index)
 pageobj=getpage(r.trailer['/Root']['/Pages'],page-1)
 po=PageObject(r);po.update(pageobj)
 w=PdfWriter();w.add_page(po);path=P/f'Narada_source_pdfpage{page}.pdf';w.write(path);print('saved',page,path.stat().st_size,flush=True)
