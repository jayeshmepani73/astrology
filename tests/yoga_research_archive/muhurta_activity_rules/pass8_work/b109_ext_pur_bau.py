"""B109: extended list — Viṣṇu Purāṇa, Garuḍa Purāṇa (GRETIL e-texts) and Bṛhadāraṇyaka Upaniṣad (GRETIL Kāṇva mūla).
Full-text sweep with pass8_work/xg.py; VQ records where a time is stated; Garuḍa 1.59 general rules (scope 'all acts' stated by the source) as G-tag records
for every open activity (precedent B56/B103); NF for the rest."""
import add8,sys
sys.path.insert(0,'pass8_work');import xg,nfb
VP='sources/pass5/gretil_txt/sa_viSNupurANa.txt';GP='sources/pass5/gretil_txt/sa_garuDapurANa.txt';BU='sources/pass2/brhadaranyaka.txt'
GV='Vishnu Purana';GG='Garuda Purana';GB='Brhadaranyaka Upanisad'
def rec(lc,a,f,q,cv,tag,basis,interp,pol='prescribe',**kw):
    assert xg.found(q,lc),(a,q)
    if kw.get('context_quote'):assert xg.found(kw['context_quote'],lc),kw['context_quote']
    return dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=lc,source_activity_pair_support=tag,basis=basis,citation=cv,cv=cv.split(' ',1)[1],polarity=pol,interp=interp,**kw)
def meta(g,cls,tt,ed):return dict(source_work=g,source_class=cls,text_type=tt,edition=ed,url='https://gretil.sub.uni-goettingen.de/',witness='GRETIL e-text; quotes verbatim',source_set='extended_list',core_29_text=None)
D='direct_activity';C='contextual_activity';G='general_rule_all_acts_scope_stated_by_source'
v=lambda *a,**k:rec(VP,*a,**k)
RV=[v('garbhadhana','nakshatra','punnāmarkṣe śubhe kāle jyeṣṭhāyugmāsu rātriṣu','ViP 3.11.114',D,'householder conduct (sadācāra): approaching one\'s wife','ViP 3.11.114: approaching one\'s own wife in her season is praised, under a male-named nakṣatra, at an auspicious time.',context_quote='ṛtāvupagamaḥ śastaḥsvapatnyāmavanīpate'),
 v('garbhadhana','day_count','punnāmarkṣe śubhe kāle jyeṣṭhāyugmāsu rātriṣu','ViP 3.11.114',D,'householder conduct: approaching one\'s wife','ViP 3.11.114: on the even nights (of the season), the later ones being best (reading of jyeṣṭhā-yugmāsu: Interp).'),
 v('garbhadhana','event_relative_day','ṛtāvupagamaḥ śastaḥsvapatnyāmavanīpate','ViP 3.11.114',D,'householder conduct: approaching one\'s wife','ViP 3.11.114: approaching one\'s own wife is praised in her season (ṛtu).'),
 v('garbhadhana','tithi','caturdaśyaṣṭamī caiva tathā mācātha pūrṇimā','ViP 3.11.118-120',D,'householder conduct: intercourse avoided on parvans','ViP 3.11.118-120: the 14th, the 8th, the new moon and the full moon are parvans; one who has intercourse on them goes to hell, so the self-controlled avoid it.','prohibit',context_quote='aśeṣaparvasveteṣu tasmātsaṃyamibhir budhaiḥ'),
 v('garbhadhana','other_doshas','parvāṇyetāni rājandra ravīsaṃkrāntireva ca','ViP 3.11.118-119',D,'householder conduct: intercourse avoided on parvans','ViP 3.11.118-119: the sun\'s saṃkrānti is also such a parvan; intercourse on it is condemned.','prohibit'),
 v('garbhadhana','time_of_day','parvasvabhigamonindyo divā pāpaprado nṛpa','ViP 3.11.124',D,'householder conduct','ViP 3.11.124: intercourse on parvans is condemned; by day it brings sin.','prohibit'),
 v('garbhadhana','time_of_day','proktaparvasvaśeṣeṣu naiva bhūpāla saṃdhyayoḥ','ViP 3.11.123',D,'householder conduct','ViP 3.11.123: not on any of the stated parvans, nor at the two twilights (sandhyā).','prohibit')]
g=lambda *a,**k:rec(GP,*a,**k)
RG=[g('well_digging','nakshatra','eṣu vāpītaḍāgādikūpabhūmitṛṇāni ca','GarP 1.59.17-19',D,'jyotiṣa chapter: downward-facing (adhomukha) nakṣatras','GarP 1.59.17-19: in Kṛttikā, Bharaṇī, Āśleṣā, Maghā, Mūla, Viśākhā and the three Pūrvās (the downward-facing nakṣatras), step-wells, tanks, wells and other digging are done.',context_quote='kṛttikā bharaṇyaśleṣā maghā mūlaviśākhayoḥ'),
 g('new_clothes','nakshatra','vastraprāvaraṇe śreṣṭho nakṣatrāṇāṃ gaṇaḥ smṛtaḥ','GarP 1.59.16-17',D,'jyotiṣa chapter','GarP 1.59.16-17: the five from Hasta, the three Uttarās, Aśvinī, Rohiṇī, Puṣya, Dhaniṣṭhā and Punarvasu are the best group for putting on clothes and wraps.',context_quote='hastādipañcaṛkṣāṇi uttarātrayameva ca'),
 g('sowing','nakshatra','bījānāṃ vapanaṃ kuryādgamanāgamanādikam','GarP 1.59.20-22',D,'jyotiṣa chapter: sideways-facing (pārśvamukha) nakṣatras','GarP 1.59.20-22: in Revatī, Aśvinī, Citrā, Svātī, Hasta, Punarvasu, Anurādhā, Mṛgaśiras and Jyeṣṭhā (sideways-facing) sow seeds.',context_quote='anurādhā mṛgo jyeṣṭhā ete pārśvamukhāḥ smṛtāḥ'),
 g('boat_building','nakshatra','cakrayantrarathānāṃ ca nāvādīnāṃ pravāhaṇam','GarP 1.59.20-22',C,'jyotiṣa chapter: launching (pravāhaṇa) boats, not building them','GarP 1.59.20-22: in the sideways-facing nakṣatras, wheels, machines, chariots and boats are set going (launched).'),
 g('royal_coronation','nakshatra','eṣu rājyābhiṣekaṃ ca paṭṭabandhaṃ ca kārayet','GarP 1.59.23-24',D,'jyotiṣa chapter: upward-facing (ūrdhvamukha) nakṣatras','GarP 1.59.23-24: in Rohiṇī, Ārdrā, Puṣya, Dhaniṣṭhā, the three Uttarās, Śatabhiṣaj and Śravaṇa (upward-facing) royal consecration and tying the fillet are done.',context_quote='rohiṇyārdrāṃ tathā puṣyā dhaniṣṭhā cottarātrayam'),
 g('royal_coronation','adhika_masa','māṅgalyamabhiṣekaṃ ca malamāse vivarjayat','GarP 1.128.13-14',D,'vrata chapter: acts avoided in an intercalary month','GarP 1.128.14: auspicious rites and consecration (abhiṣeka) are avoided in the mala-māsa.','prohibit'),
 g('idol_pratishtha','adhika_masa','agnyādhānaṃ pratiṣṭhāṃ tu yajñadānavratāni ca','GarP 1.128.13-14',D,'vrata chapter: acts avoided in an intercalary month','GarP 1.128.13-14: installation (pratiṣṭhā) is avoided in the mala-māsa.','prohibit',context_quote='māṅgalyamabhiṣekaṃ ca malamāse vivarjayat'),
 g('yajna_havan','adhika_masa','agnyādhānaṃ pratiṣṭhāṃ tu yajñadānavratāni ca','GarP 1.128.13-14',D,'vrata chapter: acts avoided in an intercalary month','GarP 1.128.13-14: setting up the fires and sacrifices (yajña) are avoided in the mala-māsa.','prohibit',context_quote='māṅgalyamabhiṣekaṃ ca malamāse vivarjayat'),
 g('upanayana','adhika_masa','vedavratavṛṣotsargacūḍākaraṇamekhalāḥ','GarP 1.128.13-14',D,'vrata chapter: acts avoided in an intercalary month','GarP 1.128.13-14: the girdle rite (mekhalā = upanayana) is avoided in the mala-māsa.','prohibit',context_quote='māṅgalyamabhiṣekaṃ ca malamāse vivarjayat'),
 g('keshanta','age','grahaṇāntikamityeke keśāntaścaiva ṣoḍaśe','GarP 1.94.22',D,'ācāra chapter (Yājñavalkya-like)','GarP 1.94.22: keśānta in the sixteenth (year).')]
GQ1,GC1='etai mṛtyuyutā hyeṣu sarvakarmāṇi varjayet','vyatīpāte ca parighe vaidhṛte ca dinedine'
GQ2,GC2='etai cāmṛtayogāḥ syuḥ sarvakāryaprasādhakāḥ','mūler\'kaḥ śravaṇe candraḥ proṣṭhapadyuttare kujaḥ'
def gen():
    out=[]
    for a in nfb.open_acts(GG,'B109c_ext_garuda_general'):
        out.append(g(a,'yoga',GQ1,'GarP 1.59.42-43',G,'general rule of the jyotiṣa chapter: "all acts" (sarvakarmāṇi) avoided in the first ghaṭikās of the bad yogas','GarP 1.59.42-43: the first 5 ghaṭikās of Viṣkambha, 7 of Śūla, 6 of Gaṇḍa and Atigaṇḍa, 9 of Vyāghāta and Vajra, and Vyatīpāta, Parigha and Vaidhṛti carry death: all acts are avoided in them. Applied to %s because the source says all acts.'%a,'prohibit',context_quote=GC1))
        out.append(g(a,'vara_nakshatra_yoga',GQ2,'GarP 1.59.38-39',G,'general rule of the jyotiṣa chapter: amṛta-yogas accomplish "all works" (sarvakārya)','GarP 1.59.38-39: Sun-Mūla, Moon-Śravaṇa, Mars-Uttarabhādrapadā, Mercury-Kṛttikā, Jupiter-Punarvasu, Venus-Pūrvaphalgunī and Saturn-Svāti are amṛta-yogas that accomplish all works. Applied to %s because the source says all works.'%a,context_quote=GC2))
    return out
b=lambda *a,**k:rec(BU,*a,**k)
MB='mantha rite (a homa: juhoti) for one who wishes to attain greatness'
RB=[b('yajna_havan','ayana','udagayana āpūryamāṇapakṣasya puṇyāhe','BĀU 6.3.1',D,MB,'BĀU 6.3.1: the mantha offering is made in the northern course of the sun (uttarāyaṇa).'),
 b('yajna_havan','paksha','udagayana āpūryamāṇapakṣasya puṇyāhe','BĀU 6.3.1',D,MB,'BĀU 6.3.1: in the waxing fortnight, on an auspicious day.'),
 b('yajna_havan','nakshatra','puṃsā nakṣatreṇa manthaṃ saṃnīya juhoti','BĀU 6.3.1',D,MB,'BĀU 6.3.1: he prepares the mantha under a male nakṣatra and offers it.'),
 b('yajna_havan','day_count','dvādaśāham upasadvratī bhūtvaudumbare','BĀU 6.3.1',D,MB,'BĀU 6.3.1: after keeping the upasad vow for twelve days.')]
nV={'simantonnayana':'ViP 3.13 (sīmantonnayane caiva putrādimukhadarśane) lists occasions for the ābhyudayika śrāddha; no time for sīmantonnayana.','travel':'Calendrical hits are genealogy prose or ViP 3.8.35 (season, about wives); no time for travel.','*':'Calendrical hits are narrative, genealogy prose or cosmology (filter matches inside kṛtau, vṛtau, prakṛtau etc.); none states a time for this activity.'}
nB={'medicine_preparation':'BĀU 6.3.1 collects all herbs (sarvauṣadham) for the mantha homa; recorded under yajna_havan; not a medicine.','starting_medicine':'BĀU 6.3.1: see yajna_havan (mantha homa); no medicine.','new_job':'BĀU 6.3.1 (mahat prāpnuyām "may I attain greatness"): see yajna_havan; not a new job.','*':'Calendrical hits are cosmology or doctrine; no time for this activity.'}
if __name__=='__main__':
    RGG=gen()
    nv=xg.nf_entries(GV,[VP],'B109a_ext_vishnu','GRETIL e-text, Viṣṇu Purāṇa (verse labels vip_)',done={'garbhadhana'},notes=nV,ss='extended_list')
    nb=xg.nf_entries(GB,[BU],'B109d_ext_brhadaranyaka','GRETIL e-text, Bṛhadāraṇyaka Upaniṣad, Kāṇva mūla',done={'yajna_havan'},notes=nB,ss='extended_list')
    print(len(RV),len(nv),len(RG),len(RGG),len(RB),len(nb))
    if 'dry' in sys.argv:sys.exit()
    add8.add('B109a_ext_vishnu',meta(GV,'purana','purana','GRETIL e-text of the Viṣṇu Purāṇa (verse labels vip_N,N.N)'),RV,nf=nv)
    add8.add('B109b_ext_garuda',meta(GG,'purana','purana','GRETIL e-text of the Garuḍa Purāṇa (verse labels garp_N,N.N); e-text has input errors'),RG)
    add8.add('B109c_ext_garuda_general',meta(GG,'purana','purana','GRETIL e-text of the Garuḍa Purāṇa (verse labels garp_N,N.N); e-text has input errors'),RGG)
    add8.add('B109d_ext_brhadaranyaka',meta(GB,'upanishad','upanishad','GRETIL e-text, Bṛhadāraṇyaka Upaniṣad (Kāṇva), mūla extracted from the Śaṅkara-commented version; checked by GRETIL against Limaye–Vadekar 1958'),RB,nf=nb)
