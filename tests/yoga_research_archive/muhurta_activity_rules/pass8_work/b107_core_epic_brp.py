"""B107: core-29 Ramayana, Mahabharata, Brahma Purana. Full-text sweep with pass8_work/xg.py (GRETIL e-texts); VQ records where a time is stated for an open activity; NF for the rest."""
import add8,sys
sys.path.insert(0,'pass8_work');import xg,lib8,nfb
RAM='sources/pass5/gretil_txt/sa_rAmAyaNa.txt';BRP='sources/pass5/gretil_txt/sa_brahmapurANa-1-246.txt'
MB=['sources/pass5/gretil_zip/1_sanskr/2_epic/mbh/mbh_%02d_u.htm'%i for i in range(1,19)]
def rec(lc,a,f,q,cv,tag,basis,interp,pol='prescribe',**kw):
    assert lib8.found(q,lc),q
    for k in ('context_quote',):
        if kw.get(k):assert lib8.found(kw[k],lc),kw[k]
    return dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=lc,source_activity_pair_support=tag,basis=basis,citation=cv,cv=cv.split(' ',1)[1],polarity=pol,interp=interp,**kw)
def meta(g,ed,url):return dict(source_work=g,source_class='itihasa_purana',text_type='epic' if g!='Brahma Purana' else 'purana',edition=ed,url=url,witness='GRETIL e-text; quotes verbatim',source_set='core_29',core_29_text=g)
GR='Ramayana (Valmiki)';GM='Mahabharata';GB='Brahma Purana'
R1=[rec(RAM,'new_grain_eating','ritu','kṛtāgrayaṇakāḥ kāle santo vigatakalmaṣāḥ','Rām 3.15.6','contextual_activity','narrative description of the season: people have done the āgrayaṇa (first-fruits rite) at its time','Rām 3.15.1–6 (description of Hemanta, the early-winter season): the good, having worshipped ancestors and gods with offerings of the new first-fruits, have done the āgrayaṇa at its proper time. Narrative, not a rule; the season is Hemanta.',context_quote='śaradvyapāye hemanta ṛtur iṣṭaḥ pravartate')]
M1=[rec(MB[13],'diksha','tithi','caitryāṃ hi paurṇamāsyāṃ ca tava dīkṣā bhaviṣyati','MBh 14.71.4','contextual_activity','Vedic dīkṣā for the aśvamedha, not a mantra initiation','MBh 14.71.4: (Vyāsa to Yudhiṣṭhira) your consecration (dīkṣā) for the horse sacrifice will take place on the Caitra full moon.'),
    rec(MB[13],'diksha','masa','caitryāṃ hi paurṇamāsyāṃ ca tava dīkṣā bhaviṣyati','MBh 14.71.4','contextual_activity','Vedic dīkṣā for the aśvamedha','MBh 14.71.4: the aśvamedha dīkṣā is in the month of Caitra.')]
M2=[rec(MB[2],'pumsavana','event_relative_day','ṛtau tvaṃ caiva mātā ca snāte puṃsavanāya vai','MBh 3.115.23','contextual_activity','a caru for a son (puṃsavana purpose) eaten after the season bath','MBh 3.115.23: (Ṛcīka) you and your mother, having bathed in your season (ṛtu), (eat the caru) for begetting a son.')]
nfB={'*':'Calendrical hits are narrative or hymn verses (filter matches inside -ayan- etc.); none states a time for this activity.'}
nfR={'keshanta':'Rām 1.72.1 (yasmiṃs tu divase rājā cakre godānam uttamam) is narrative: on the day the king performed the godāna (before the weddings), Yudhājit arrived; no timing rule.','yajna_havan':'Calendrical hits are narrative (e.g. Rām 3.9.11: rākṣasas attack at the time of homa and on parva days; Sagara\'s horse taken on a parvan); no rule.','*':'Calendrical hits are narrative verses (filter matches inside -ayan-, kṛtau, vṛtau etc.); none states a time for this activity.'}
nfM={'business_shop_opening':'MBh 13.87.12 (aṣṭamyāṃ tu prakurvāṇo vāṇijye lābham āpnuyāt) is a fruit of śrāddha on the eighth (as ViS 78.43), not a time for trade.','shaving':'Calendrical hits with vap- are śrāddha offerings (nivapana, MBh 13.87.17, 13.92.19) or narrative; no shaving rule.','well_digging':'MBh 13.99.11–15 praise a tank whose water lasts into autumn, winter, etc.; merit, not a time for digging.','tree_planting':'MBh 13.99.26* (ropayitvā tu yo vṛkṣān kāle śuśrūṣate nagān) praises tending planted trees in season; no time for planting.','vastu_shanti':'MBh 13.135.26@ (vāstumadhye tu paṭhataḥ kulasvastyayanaṃ bhavet) is a recitation merit; no time.','new_grain_eating':'MBh 7.49.21@ mentions offerings "at the times" with the āgrayaṇa; no time stated.','*':'Calendrical hits are narrative verses (filter matches inside -ayan-, kṛtau etc.); none states a time for this activity.'}
RM={'yajna_havan':'they were screened for rule wording (optative verbs) and those were read; the narrative remainder was skimmed, not all read (W)','ploughing':None}
if __name__=='__main__':
    nr=xg.nf_entries(GR,[RAM],'B107a_core_ramayana','GRETIL e-text, Vālmīki Rāmāyaṇa (crit. ed.)',done={'new_grain_eating'},notes=nfR)
    nm=xg.nf_entries(GM,MB,'B107b_core_mahabharata','GRETIL e-texts, Mahābhārata (BORI crit. ed. with appendix passages), 18 parvans',done={'diksha','pumsavana'},notes=nfM,readmsg={'yajna_havan':RM['yajna_havan']})
    nb=xg.nf_entries(GB,[BRP],'B107d_core_brahmapurana','GRETIL e-text, Brahma Purāṇa 1–246',notes=nfB)
    print(len(nr),len(nm),len(nb))
    if 'dry' in sys.argv:sys.exit()
    add8.add('B107a_core_ramayana',meta(GR,'GRETIL e-text, Vālmīki Rāmāyaṇa','https://gretil.sub.uni-goettingen.de/'),R1,nf=nr)
    add8.add('B107b_core_mahabharata',meta(GM,'GRETIL e-text, Mahābhārata 14 (mbh_14_u.htm)','https://gretil.sub.uni-goettingen.de/'),M1,nf=nm)
    add8.add('B107c_core_mahabharata',meta(GM,'GRETIL e-text, Mahābhārata 3 (mbh_03_u.htm)','https://gretil.sub.uni-goettingen.de/'),M2)
    add8.add('B107d_core_brahmapurana',dict(source_work=GB),[],nf=nb)
