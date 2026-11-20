import add8
from b28_rm_veda_sam import m as m1,D,C
lc='sources/pass8/rm/transcriptions_pass8_rm.txt'
m=dict(m1,url='https://archive.org/details/samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart2anandasram391_625_j',edition='Anandasrama Sanskrit Series 39, Part 2 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke; archive.org item samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart2anandasram391_625_j, page images n = printed page - 784')
def r(a,f,q,p,auth,tag,sec,interp,pol,**kw):
    n=p-784
    d=dict(activity=a,factor=f,quote=q,quote_kind='TRANSCRIBED',local_copy=lc,source_activity_pair_support=tag,basis=sec+(' — '+auth+' quoted' if auth else ''),citation='Samskara Ratnamala (Bhatta Gopinatha Dikshita) Part 2, %s, printed p.%d'%(sec,p),cv='p.%d (n%d)'%(p,n),polarity=pol,interp=interp,scan_image='sources/pass8/rm/rm2_n%d.jpg'%n)
    if auth:d['quoted_authority']=auth
    d.update(kw);return d
