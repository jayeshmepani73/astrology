"""B117: extended list — Mārkaṇḍeya Purāṇa, Sanskrit Wikisource typed text, adhyāyas 1–134 (as divided on Wikisource), raw wikitext fetched pass 8 to sources/pass8/ws/ws_markandeya.txt. Print edition behind the e-text U; verse numbers as in the e-text."""
import add8,sys
sys.path.insert(0,'pass8_work');import xg,ocrrec
LC='sources/pass8/ws/ws_markandeya.txt';G='Markandeya Purana'
D='direct_activity';C='contextual_activity'
def r(v,a,f,q,interp,pol='prescribe',tag=D,**kw):
    d=ocrrec.mk(LC,'MkP',a,f,q,tag,'Mārkaṇḍeya Purāṇa 34 (gṛhastha-ācāra, Madālasā to Alarka)','MkP: '+interp,pol,ocr=False,**kw)
    d['cv']=v;d['citation']='Mārkaṇḍeya Purāṇa %s (Sanskrit Wikisource e-text)'%v;return d
R=[r('34.43–44','garbhadhana','tithi','चतुर्दश्यान्तथाष्टम्यां पञ्चदश्याञ्च पर्वसु॥३४.४३॥','on the 14th, the 8th, the 15th and the parvans, avoid oil-anointing and intercourse with women.','prohibit',context_quote='तैलाभ्यङ्गं तथा भोगं योषितश्च विवर्जयेत् ।'),
 r('34.79–80','garbhadhana','day_count','उदक्या सर्ववर्णानां वर्ज्या रात्रिचतुष्टयम्॥३४.७९॥','a menstruating woman is avoided for four nights; to avoid a daughter, also the 5th; then approach on the 6th night; the even nights are best.',context_quote='ततः षष्ठ्यां व्रजेद्रात्र्यां श्रेष्ठा युगमासु पुत्रक॥३४.८०॥'),
 r('34.81','garbhadhana','day_count','युग्मासु पुत्रा जायन्ते स्त्रियोऽयुग्मासु रात्रिषु ।','sons are born from the even nights, daughters from the odd; so one wishing for a son approaches on the even nights.'),
 r('34.73','garbhadhana','time_of_day','सन्ध्यायां मैथुनञ्चापि तथा प्रस्थानमेव च॥३४.७३॥','avoid intercourse (and setting out) at twilight.','prohibit'),
 r('34.78','garbhadhana','time_of_day','रक्षेद्दारान् त्यजेदीर्ष्यां दिवा च स्वप्नमैथुने॥३४.७८॥','avoid sleep and intercourse by day.','prohibit'),
 r('34.82','garbhadhana','time_of_day','विधर्मिणोऽह्नि पूर्वाख्ये सन्ध्याकाले च षण्डकाः ।','(offspring conceived) in the forenoon are irreligious, at twilight eunuchs.','prohibit'),
 r('34.73','travel','time_of_day','सन्ध्यायां मैथुनञ्चापि तथा प्रस्थानमेव च॥३४.७३॥','avoid setting out on a journey at twilight.','prohibit')]
NOTE={'*':'No time stated for this activity in the Mārkaṇḍeya Purāṇa (keyword sweep of all chapters; ch. 34 (gṛhastha-ācāra) read around the hits). Ch. 71 and 75 mention marriage times only inside narrative (W).'}
if __name__=='__main__':
    acts={x['activity'] for x in R}
    nf=xg.nf_entries(G,[LC],'B117_ext_markandeya','Mārkaṇḍeya Purāṇa, Sanskrit Wikisource typed text, adhy. 1–134 (complete as on Wikisource), raw wikitext fetched 2026-11-27',done=acts,notes=NOTE,ss='extended_list')
    print(len(R),len(nf))
    if 'dry' in sys.argv:sys.exit()
    add8.add('B117_ext_markandeya',dict(source_work=G,source_class='purana',text_type='purana',edition='Mārkaṇḍeya Purāṇa, Sanskrit Wikisource typed text (adhy. 1–134); print edition behind the e-text U',url='https://sa.wikisource.org/wiki/मार्कण्डेयपुराणम्',witness='typed witness',source_set='extended_list',core_29_text=None),R,nf=nf)
