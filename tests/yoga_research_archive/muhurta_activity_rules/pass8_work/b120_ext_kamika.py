"""B120: extended list — Kāmika Āgama, Pūrvabhāga (75 paṭalas, ends 'पूर्वकामिकं समाप्तम्'), Sanskrit Wikisource typed text, fetched pass 8 to sources/pass8/ws/ws_kamika_purva.txt. Print edition behind the e-text U; verse labels as in the e-text (paṭala/verse, the e-text's own numbering).
The kāla-vidhi paṭala (9th) says 'शुभकर्म न कर्तव्यं जीवे चास्तं गते' (no auspicious act while Jupiter is set); applied to every open activity with tag general_rule_auspicious_acts_scope_stated_by_source, as in the B56/B103 precedent for source-stated general rules."""
import add8,sys
sys.path.insert(0,'pass8_work');import xg,ocrrec
LC='sources/pass8/ws/ws_kamika_purva.txt';G='Kamika Agama, Purva'
D='direct_activity';C='contextual_activity';GA='general_rule_auspicious_acts_scope_stated_by_source';RR='related_rite_context_not_activity_named'
def r(v,sec,a,f,q,interp,pol='prescribe',tag=C,**kw):
    d=ocrrec.mk(LC,'KāmĀ',a,f,q,tag,'Kāmika Āgama, Pūrvabhāga, '+sec,'KāmĀ: '+interp,pol,ocr=False,**kw)
    d['cv']=v;d['citation']='Kāmika Āgama, Pūrvabhāga, %s, v. %s (Sanskrit Wikisource e-text numbering)'%(sec,v);return d
KV='kāla-vidhi (paṭala 9)';GN='garbhanyāsa-vidhi'
R=[r('33/4',GN,'bhoomi_pujan_shilanyas','paksha','पुर्वोक्ते तु शिवे काले सितपक्षे विशेषतः ॥ ३३/४ ॥','the foundation deposit (garbhanyāsa) at the auspicious time stated before, especially in the bright fortnight.'),
 r('33/5',GN,'bhoomi_pujan_shilanyas','time_of_day','ग्रामादीनां तु रात्रौ स्यात्सद्मनस्तु दिवापि वा ।','the garbha of villages etc. is laid at night; of a dwelling, also by day; for men\'s (houses) by night, for gods\' (temples) also by day.',context_quote='नक्तं न्यसेन्नराणां तु देवानां तु दिवापि वा ।'),
 r('11/11',KV,'bhoomi_pujan_shilanyas','time_of_day','दिवा गर्भप्रतिष्ठा च शर्वर्यां वास्तुकर्म च ॥ ११/११ ॥','garbha-pratiṣṭhā by day and vāstu-karma at night (as the e-text reads; cf. 33/5).'),
 r('11/10',KV,'bhoomi_pujan_shilanyas','masa','झषलक्षगते भानौ वेश्मारम्भं विवर्जयेत् ।','avoid beginning a house while the sun is in Mīna (jhaṣa).','prohibit'),
 r('11/12',KV,'griha_pravesh_new','time_of_day','सर्वदोषकरं प्रोक्तं रात्रावावेशनं भवेत् ।','entering (āveśana) at night is said to cause every fault.','prohibit'),
 r('65/4–5','aṅkurārpaṇa-vidhi','sowing','time_of_day','बीजानामधिपः सोमो तस्माद्रात्रौ तु निर्वपेत् ॥ ६५/४ ॥','in the ritual sprouting (aṅkurārpaṇa) the seeds are put down at night, since the Moon rules seeds; by day it destroys the performer (ritual sowing, not field sowing).',tag=RR,context_quote='दिवाकाले न कर्तव्यं कृतं चेत्कर्तृनाशनम् ।')]
ASTQ='शुभकर्म न कर्तव्यं जीवे चास्तं गते बुधैः ॥ ११/१० ॥'
if __name__=='__main__':
    op=xg.nfb.open_acts(G,'x')
    for a in op:
        R.append(r('11/10',KV,a,'guru_shukra_asta',ASTQ,'general rule: no auspicious act (śubhakarma) is to be done while Jupiter is set (stated for all auspicious acts; scope as stated by the source, not activity-specific).','prohibit',tag=GA))
    acts={x['activity'] for x in R}
    nf=xg.nf_entries(G,[LC],'B120_ext_kamika','Kāmika Āgama, Pūrvabhāga, Sanskrit Wikisource typed text (75 paṭalas, complete), fetched 2026-11-27',done=acts,ss='extended_list')
    print(len(R),len(nf))
    if 'dry' in sys.argv:sys.exit()
    add8.add('B120_ext_kamika',dict(source_work=G,source_class='agama',text_type='agama',edition='Kāmika Āgama, Pūrvabhāga, Sanskrit Wikisource typed text (75 paṭalas); print edition behind the e-text U',url='https://sa.wikisource.org/wiki/कामिकागमः_-_पूर्वभागः',witness='typed witness',source_set='extended_list',core_29_text=None),R,nf=nf)
