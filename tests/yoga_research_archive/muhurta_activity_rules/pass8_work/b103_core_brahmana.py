"""B103: core-29 Brahmanas group, remaining open activities. Full-text sweep (pass8_work/xg.py) of 9 local Brahmana e-texts showed no activity-specific timing rule for these activities beyond the agnyadhana nakshatra rule; TB 1.5.2.1 and 1.5.2.7-9 state a general rule for "whatever one is about to do" (yatkari syat), applied here exactly as in B56 (tag general_rule_all_acts_scope_stated_by_source)."""
import add8,sys
sys.path.insert(0,'pass8_work')
import nfb,lib8
G='general_rule_all_acts_scope_stated_by_source'
TB='sources/pass5/titus/taittiriya_br.txt'
mTB=dict(source_work='Taittiriya Brahmana',source_class='shruti',text_type='vedic_brahmana',edition='TITUS e-text, ed. Makoto Fushimi, corr. M. Ahlborn, TITUS version J. Gippert (1997–2012); refs book.chapter.paragraph.verse (= TB kāṇḍa.prapāṭhaka.anuvāka.section)',url='https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/tb/tb.htm',witness='taittiriya_br_titus',source_set='core_29',core_29_text='Brahmanas')
def r(a,f,q,cv,tag,basis,interp,pol,**kw):
    assert lib8.found(q,TB),q
    for k in ('context_quote',):
        if kw.get(k):assert lib8.found(kw[k],TB),kw[k]
    return dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=TB,citation='Taittirīya Brāhmaṇa '+cv,cv=cv,basis=basis,interp=interp,polarity=pol,source_activity_pair_support=tag,**kw)
op=nfb.open_acts('Brahmanas','B103_core_brahmana');recs=[]
if 'yajna_havan' in op:
    recs.append(r('yajna_havan','nakshatra','kŕ̥ttikāsv agním ā́dadʰīta /','1.1.2.6','direct_activity','agnyādhāna (setting up the sacred fires)','TB 1.1.2.6: one should set up the sacred fires (agnyādhāna) under Kṛttikā; this is Agni\'s nakṣatra.','prescribe',context_quote='etád vā́ agnér nákṣatram /'))
for a in op:
    recs.append(r(a,'nakshatra','téṣu kurvīta yatkārī́ syā́t /','1.5.2.9',G,'"yatkārī syāt": whatever one is about to do','TB 1.5.2.7–9: the deva-nakṣatras are Kṛttikā (first) to Viśākhā (last); the yama-nakṣatras Anurādhā to Apabharaṇī. Whatever one is about to do, one should do it under the deva-nakṣatras; one then acts on a puṇyāha. General scope stated by the source; this activity is not named.','prescribe',context_quote='kŕ̥ttikāḥ pratʰamám /'))
    recs.append(r(a,'time_of_day','tád báṭ kurvīta_upavyuṣám /','1.5.2.1',G,'"yatkārī syāt": whatever one is about to do','TB 1.5.2.1: (the act timed to) a puṇya nakṣatra should be done at early dawn, while that nakṣatra is still seen before sunrise; so one acts on a puṇyāha. General scope stated by the source; this activity is not named.','prescribe',context_quote='tā́vati kurvīta yatkārī́ syāt /'))
print(len(op),len(recs))
if 'dry' not in sys.argv:add8.add('B103_core_brahmana',mTB,recs)
