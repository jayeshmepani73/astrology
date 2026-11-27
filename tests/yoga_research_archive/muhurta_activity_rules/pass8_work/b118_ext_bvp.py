"""B118: extended list — Brahmavaivarta Purāṇa, complete (4 khaṇḍas: 30+67+46+133 adhyāyas), Sanskrit Wikisource typed text, raw wikitext fetched pass 8 to sources/pass8/ws/ws_bvp.txt. Print edition behind the e-text U; verse numbers as in the e-text."""
import add8,sys
sys.path.insert(0,'pass8_work');import xg,ocrrec
LC='sources/pass8/ws/ws_bvp.txt';G='Brahmavaivarta Purana'
D='direct_activity';C='contextual_activity'
def r(v,a,f,q,interp,pol='prohibit',tag=D,**kw):
    d=ocrrec.mk(LC,'BVP',a,f,q,tag,'Brahmavaivarta Purāṇa, Brahma-khaṇḍa 27 (bhakṣyābhakṣya etc., Śiva to Nārada)','BVP: '+interp,pol,ocr=False,**kw)
    d['cv']=v;d['citation']='Brahmavaivarta Purāṇa %s (Sanskrit Wikisource e-text)'%v;return d
Q='कुहूपूर्णेन्दुसंक्रांतिचतुर्दश्यष्टमीषु च ।।३७।।';QC='रवौ श्राद्धे व्रताहे च दुष्टं स्त्रीतिलतैलकम् ।।'
qi='on the new moon, full moon, saṃkrānti, the 14th and the 8th, on Sunday, on a śrāddha day and a vrata day, woman (intercourse), sesame and sesame oil are bad'
R=[r('1.27.44','shaving','tithi','अमायां कृत्तिकायां च द्विजैः क्षौरं विवर्जितम्','on the new moon and under Kṛttikā twice-born men avoid shaving.'),
 r('1.27.44','shaving','nakshatra','अमायां कृत्तिकायां च द्विजैः क्षौरं विवर्जितम्','under Kṛttikā shaving is avoided.'),
 r('1.27.37–38','garbhadhana','tithi',Q,qi+'.',tag=C,context_quote=QC),
 r('1.27.37–38','garbhadhana','vara',Q,qi+' (Sunday).',tag=C,context_quote=QC),
 r('1.27.37–38','garbhadhana','other_doshas',Q,qi+' (saṃkrānti).',tag=C,context_quote=QC),
 r('1.27.39','garbhadhana','time_of_day','निषिद्धं सर्ववर्णानां दिवा स्वस्त्रीनिषेवणम्','for all varṇas, approaching one\'s own wife by day is forbidden.')]
NOTE={'*':'No time stated for this activity in the Brahmavaivarta Purāṇa (keyword sweep of all four khaṇḍas; hits read). Mentions of the activity occur in narrative or praise passages without a time rule (W).'}
if __name__=='__main__':
    acts={x['activity'] for x in R}
    nf=xg.nf_entries(G,[LC],'B118_ext_bvp','Brahmavaivarta Purāṇa, Sanskrit Wikisource typed text, all four khaṇḍas (276 adhyāyas), raw wikitext fetched 2026-11-27',done=acts,notes=NOTE,ss='extended_list')
    print(len(R),len(nf))
    if 'dry' in sys.argv:sys.exit()
    add8.add('B118_ext_bvp',dict(source_work=G,source_class='purana',text_type='purana',edition='Brahmavaivarta Purāṇa, Sanskrit Wikisource typed text (4 khaṇḍas); print edition behind the e-text U',url='https://sa.wikisource.org/wiki/ब्रह्मवैवर्तपुराणम्',witness='typed witness',source_set='extended_list',core_29_text=None),R,nf=nf)
