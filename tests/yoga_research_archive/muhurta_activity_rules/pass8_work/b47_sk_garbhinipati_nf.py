import add8
from sk import r,m,D,C,lc
Q='क्षौरं शवानुगमनं नखकृन्तनं च युद्धं च वास्तुकरणं त्वतिदूरयानम् । उद्वाहमम्बुधिजलस्पृशनोपयोगमायुःक्षयो भवति गर्भिणिकापतीनामिति'
S='Garbhiṇīpati-dharmāḥ'
def g(a,what):return r(a,'other_doshas',Q,88,None,'Kālavidhāna',C,S,'SK n88 (Kālavidhāna): for the husband of a pregnant woman, %s (with shaving, following a corpse, nail-cutting, battle, house-building, long journeys, marriage and sea-bathing) shortens life. RULE ARCHITECT: a performer-state input (wife pregnant) is needed.'%what,'avoid')
recs=[g('travel','a long journey'),g('bhoomi_pujan_shilanyas','house-building (vāstukaraṇa)'),g('vivah','his own marriage'),g('shaving','shaving')]
KWs='गृहप्रवे|ग्रहप्रवे|गहप्रवे|वास्तु|नवगृह|जीर्णगृह|प्रवासाद|प्रवासागत|प्रोष्यागत|प्रोषित'
def nf(a,note):return dict(activity=a,work=m['source_work'],core_29_text=m['core_29_text'],source_set='core_29',edition=m['edition'],local_copy='sources/pass8/sk/sk_search.txt',searched='whole archive.org OCR search text (all leaves via hOCR page index), Devanagari regex: '+KWs+'; every hit read in OCR context; page images viewed for n88, n479 and n480 only; the n142, n473 and n484 hits were read in OCR only (W); the table of contents (leaf 21) was also read',result='no timing rule stated for this activity',note=note)
nfs=[nf('griha_pravesh_new','The work is a saṃskāra nibandha. Its "gṛhapraveśanīya homa" (n473) is the bride\'s post-wedding entry rite (recorded as bride_entry in B46), not a new-house entry. vāstukaraṇa appears only in the prohibition for the husband of a pregnant woman (n88, B47). OCR quality is moderate; W: a hit may have been missed.'),
 nf('griha_pravesh_old','No jīrṇa-gṛha or old-house re-entry timing found; the only "जीर्ण" hits concern old vessels in the vadhūpraveśa preparations (n479).'),
 nf('griha_pravesh_after_travel','"Pravāsād āgata" passages (n142: the father returning from travel greets his son; n484: the Agni-holder\'s pravāsa rules) carry no timing for re-entering the house.')]
add8.add('B47_kaustubha_garbhinipati_and_griha_nf',m,recs,nf=nfs)
