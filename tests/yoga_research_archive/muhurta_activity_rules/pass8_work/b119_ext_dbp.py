"""B119: extended list — Devībhāgavata Purāṇa, complete (12 skandhas, 318 adhyāyas, plus Māhātmya), Sanskrit Wikisource typed text, raw wikitext fetched pass 8 to sources/pass8/ws/ws_dbp.txt. Print edition behind the e-text U; verse numbers as in the e-text.
All records here come from narrative passages and are tagged narrative_attestation_not_rule."""
import add8,sys
sys.path.insert(0,'pass8_work');import xg,ocrrec
LC='sources/pass8/ws/ws_dbp.txt';G='Devibhagavata Purana'
C='narrative_attestation_not_rule'
def r(v,sec,a,f,q,interp,pol='prescribe',**kw):
    d=ocrrec.mk(LC,'DBhP',a,f,q,C,'Devībhāgavata Purāṇa '+sec,'DBhP: '+interp,pol,ocr=False,**kw)
    d['cv']=v;d['citation']='Devībhāgavata Purāṇa %s (Sanskrit Wikisource e-text)'%v;return d
R=[r('6.21.3','6.21 (narrative)','annaprashana','age','षष्ठेऽन्नप्राशनं तस्य कृत्वा मासि यथाविधि ।','narrative: the king performed the child\'s annaprāśana in the 6th month according to rule.'),
 r('6.21.3','6.21 (narrative)','mundan_chudakarana','age','तृतीयेऽथ तथा वर्षे चूडाकरणमुत्तमम् ॥ ३ ॥','narrative: and the cūḍākaraṇa in the 3rd year.'),
 r('3.10.54','3.10 (narrative)','jatakarma','lagna','दिने लग्ने शुभेऽत्यर्थं जातकर्म चकार सः ॥ ५४ ॥','narrative: the son born on an auspicious day under Rohiṇī; the jātakarma was performed on a very auspicious day and lagna.',context_quote='शुभेऽह्नि सुषुवे पुत्रं रोहिणी रोहिणीयुते ।'),
 r('Māhātmya 4.67','Māhātmya 4 (narrative)','vivah','nakshatra','रेवतीनाम्नि नक्षत्रे विवाहविधिना मुनिः ।','narrative: the sage gave Revatī in marriage to King Durdama under the nakṣatra Revatī, by the marriage rite.'),
 r('9.41.40','9.41 (Lakṣmī on the houses she leaves)','garbhadhana','time_of_day','दिवा मैथुनकारी च यस्तस्माद्याति मत्प्रिया ॥ ४० ॥','Lakṣmī leaves the house of one who has intercourse by day (among other faults).','prohibit')]
NOTE={'*':'No time stated for this activity in the Devībhāgavata Purāṇa (keyword sweep of all 12 skandhas and the Māhātmya; hits read). Mentions occur in narrative or ritual passages without a time rule (W).'}
if __name__=='__main__':
    acts={x['activity'] for x in R}
    nf=xg.nf_entries(G,[LC],'B119_ext_dbp','Devībhāgavata Purāṇa, Sanskrit Wikisource typed text, skandhas 1–12 (318 adhyāyas) and Māhātmya, raw wikitext fetched 2026-11-27',done=acts,notes=NOTE,ss='extended_list')
    print(len(R),len(nf))
    if 'dry' in sys.argv:sys.exit()
    add8.add('B119_ext_dbp',dict(source_work=G,source_class='purana',text_type='purana',edition='Devībhāgavata Purāṇa, Sanskrit Wikisource typed text (skandhas 1–12, Māhātmya); print edition behind the e-text U',url='https://sa.wikisource.org/wiki/देवीभागवतपुराणम्',witness='typed witness',source_set='extended_list',core_29_text=None),R,nf=nf)
