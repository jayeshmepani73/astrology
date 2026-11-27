"""B108: core-29 Saṃskāra nibandhas (Saṃskāra Gaṇapati, Saṃskāra Kaustubha, Saṃskāra Ratnamālā).
Full-text sweep of the archive.org OCR search texts with pass8_work/xg.py (Devanagari patterns). Quotes are VQ against the OCR text
(OCR-level readings, not checked against the page images: each record is W). NF for the rest."""
import add8,sys,json
sys.path.insert(0,'pass8_work');import xg,lib8,nfb
SG='sources/pass8/sg/sg_search.txt';SK='sources/pass8/sk/sk_search.txt';RM1='sources/pass8/rm/p1_search.txt';RM2='sources/pass8/rm/p2_djvu.txt'
GG='Samskara Ganapati (Pandit Sri Rama Krsna 1938)';GK='Samskara Kaustubha (Anantadeva, NSP 1916)';GR='Samskara Ratnamala (Gopinatha Dikshita, ASS 39, 1899)'
OCRN=' OCR-level reading (archive.org OCR search text; not checked against the page image): W.'
def rec(lc,a,f,q,cv,tag,basis,interp,pol='prescribe',**kw):
    assert xg.found(q,lc),(a,q)
    if kw.get('context_quote'):assert xg.found(kw['context_quote'],lc),kw['context_quote']
    return dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=lc,source_activity_pair_support=tag,basis=basis,citation=cv,cv=cv.split(', ',1)[1],polarity=pol,interp=interp+OCRN,**kw)
def meta(g):
    A=json.load(open('rules_pass8_additions.json'))['records']
    r=[x for x in A if x.get('core_29_text')==g][0]
    d={k:r[k] for k in ('source_work','source_class','text_type','url','witness','source_set','core_29_text')}
    d['edition']=r['edition']+'; B108 quotes verified against the archive.org OCR search text (OCR-level, W)';return d
D='direct_activity';C='contextual_activity'
ASTA='वाळे वा क वृदे शुक्रे चास्तमिते गुरौ'
def asta(a,q,what):return rec(SG,a,'guru_shukra_asta',q,'SamskGan, OCR line 3053','direct_activity','named in a list of acts to be avoided while Venus or Jupiter is "child", "old" or set','SG (section on the combustion/infancy/old age of Jupiter and Venus): %s is listed among the acts to be put off while Venus is young or old or Jupiter is set.'%what,'prohibit',context_quote=ASTA)
RG=[rec(SG,'pumsavana','nakshatra','यदहः पुला नक्षत्रेण चन्द्रमा युज्येत','SamskGan, OCR line 4914',D,'PGS 1.14 sūtra quoted as mūla','SG quoting the Pāraskara sūtra on puṃsavana: on the day the moon is joined with a male nakṣatra ("पुला" is OCR for पुंसा).'),
 rec(SG,'pumsavana','event_relative_day','मासे दितीये त- तीये वा','SamskGan, OCR line 4914',D,'PGS 1.14 sūtra quoted as mūla','SG quoting the Pāraskara sūtra: puṃsavana in the second or third month (of pregnancy), before the foetus quickens.'),
 rec(SG,'pumsavana','nakshatra','पुत्नक्षत्राणि चैतानि तिष्यो हस्त! पुनवंसुः','SamskGan, OCR line 4937',D,'verse on male nakṣatras in the puṃsavana commentary','SG (puṃsavana commentary): the male nakṣatras are Tiṣya (Puṣya), Hasta, Punarvasu, Abhijit, Proṣṭhapadā, Anurādhā and Aśvinī.'),
 rec(SG,'pumsavana','nakshatra','हस्तो मूळ! श्रवण; पुनवसुस॒गश्िरस्तथा पुष्यः पुंसज्ञषु','SamskGan, OCR line 4937',D,'Jyotirnibandha quoted in the puṃsavana commentary','SG quoting Jyotirnibandha: Hasta, Mūla, Śravaṇa, Punarvasu, Mṛgaśiras and Puṣya are the good nakṣatras for male-named rites (puṃsavana).'),
 rec(SG,'nishkramana','age','उपाविष्क्रमणं कुयाच्चतुर्थे मासि सावन','SamskGan, OCR line 6391',D,'Yama quoted in the niṣkramaṇa section','SG quoting Yama: perform the going-out (upaniṣkramaṇa) in the fourth month, counted in civil (sāvana) months.'),
 rec(SG,'nishkramana','age','अन्नप्राशनकाळे वा ङुयांन्निष्क्रपणक्रियास्‌','SamskGan, OCR line 6384',D,'Muhūrtasaṅgraha quoted in the niṣkramaṇa section','SG quoting Muhūrtasaṅgraha: or perform niṣkramaṇa at the time of annaprāśana (the sixth month, as SG explains).'),
 rec(SG,'nishkramana','paksha','मासे तृतीये गशिवृद्धिपक्षे','SamskGan, OCR line 6391',D,'Rājamārtaṇḍa quoted in the niṣkramaṇa section','SG quoting Rājamārtaṇḍa: niṣkramaṇa in the third month, in the fortnight when the moon waxes (śukla).'),
 rec(SG,'nishkramana','paksha','पूर्वपक्ष! शुभः प्रोक्तः कृष्ण चान्त्यत्रिक विना','SamskGan, OCR line 6391',D,'Muhūrtasaṅgraha quoted under "pakṣa-nirṇaya" for niṣkramaṇa','SG quoting Muhūrtasaṅgraha: the bright fortnight is good; the dark fortnight too, except its last three days.'),
 rec(SG,'garbhadhana','time_of_day','निशायां कुर्याद्यदि दिवा मैथुनं','SamskGan, OCR line 9440',D,'garbhādhāna prayoga text','SG garbhādhāna text: do it at night; (those born) if intercourse is by day are weak and short-lived, so it is avoided by day.'),
 rec(SG,'cradling','nakshatra','मृदृध॒वल्तिमभेषु माता वा कुढयोषित;','SamskGan, OCR line 6366',D,'Bhaviṣya Purāṇa quoted on putting the child in the cradle (doḷikā)','SG quoting the Bhaviṣya Purāṇa: the mother or a woman of the family should put the child in the cradle in the mṛdu, dhruva or kṣipra nakṣatras (the gloss then lists them).',context_quote='मृगचित्रा रेवती अनुराधा भृदूनि'),
 rec(SG,'cradling','chandra_bala','चन्द्रताराबळान्विते','SamskGan, OCR line 6366',D,'Bhaviṣya Purāṇa quoted on cradling','SG quoting the Bhaviṣya Purāṇa: on a holy day with the strength of the moon and the star.'),
 rec(SG,'cradling','tara_bala','चन्द्रताराबळान्विते','SamskGan, OCR line 6366',D,'Bhaviṣya Purāṇa quoted on cradling','SG quoting the Bhaviṣya Purāṇa: with tārā-bala (and candra-bala).'),
 rec(SG,'shaving','tithi','दशम्या च त्रयोदइयां कार्य क्षौरं विजानता','SamskGan, OCR line 6819',C,'Vasiṣṭha quoted in the cūḍā (caula) tithi section','SG quoting Vasiṣṭha (in the caula section): shaving on the 2nd, 3rd, 5th, 7th, 11th, 10th and 13th tithis.',context_quote='दित्रपञ्चपसप्वम्यामेकादइयान्तथेच च'),
 rec(SG,'shaving','tithi','श्रादधहे प्रतिपद्विक्तां भद्रां क्षौरे विवर्जयेत्‌','SamskGan, OCR line 6912',D,'verse quoted on shaving','SG: in shaving avoid a śrāddha day, the pratipad and the riktā tithis (and bhadrā).','prohibit'),
 rec(SG,'shaving','bhadra','श्रादधहे प्रतिपद्विक्तां भद्रां क्षौरे विवर्जयेत्‌','SamskGan, OCR line 6912',D,'verse quoted on shaving','SG: in shaving avoid bhadrā (viṣṭi karaṇa).','prohibit'),
 rec(SG,'shaving','time_of_day','रात्री पाते व्रतेऽहनि','SamskGan, OCR line 6912',D,'verse quoted on shaving (continues ... क्षौरे विवर्जयेत्)','SG: avoid shaving at night, at a (vyatī)pāta and on a vow day.','prohibit',context_quote='क्षौरे विवर्जयेत्‌'),
 rec(SG,'samavartana','muhurta','ज्योतिइशाख्नोक्ते शुभे काले आचार्यगुहे सम्रावतंनं कुयात्‌','SamskGan, OCR line 7985',D,'samāvartana prayoga','SG samāvartana prayoga: do the samāvartana in the teacher\'s house at an auspicious time stated by jyotiṣa.'),
 rec(SG,'keshanta','age','गोदानं चोळवस्कार्यं पोडशे5्ब्दे तदुच्यते','SamskGan, OCR line 7861',D,'smṛtyantara quoted in the keśānta (godāna) section','SG quoting another smṛti: godāna (keśānta) is done like the caula, in the sixteenth year.'),
 rec(SG,'upakarma','tithi','शवण्याँ पोणमास्यामापाढ्यां वोपाकृत्य','SamskGan, OCR line 9190',D,'Baudhāyana quoted in the upākarma/utsarga section','SG quoting Baudhāyana: having done the upākarma on the Śrāvaṇa or Āṣāḍha full moon (SG: for Taittirīyas).'),
 rec(SG,'upakarma','masa','शवण्याँ पोणमास्यामापाढ्यां वोपाकृत्य','SamskGan, OCR line 9190',D,'Baudhāyana quoted in the upākarma/utsarga section','SG quoting Baudhāyana: upākarma in Śrāvaṇa or Āṣāḍha.'),
 asta('vedarambha','वेदारम्भं गृहारम्भं महारुद्रं तथैव च','vedārambha'),asta('bhoomi_pujan_shilanyas','वेदारम्भं गृहारम्भं महारुद्रं तथैव च','the start of a house (gṛhārambha)'),
 asta('keshanta','देवतानां प्रतिष्ठा च गोदानं स्नातकं च यत्‌','godāna (keśānta)'),asta('samavartana','देवतानां प्रतिष्ठा च गोदानं स्नातकं च यत्‌','the snātaka rite (samāvartana)'),
 asta('vastu_shanti','वास्तुकभे महायज्ञमुपाकरणमेव च','vāstu-karma'),asta('yajna_havan','वास्तुकभे महायज्ञमुपाकरणमेव च','a great sacrifice (mahāyajña)'),asta('upakarma','वास्तुकभे महायज्ञमुपाकरणमेव च','upākaraṇa')]
for r in RG:
    if r['factor']=='guru_shukra_asta':r['interp']=r['interp'].replace(OCRN,' Vāstu-karma is read as vāstu-śānti here (Interp).'+OCRN) if r['activity']=='vastu_shanti' else r['interp']
SAMQ='रिक्तांपवेतथाष्टमीप्रतिपदंमेषंचकीटंहरिंहित्वा'
def sk(a,f,q,interp,pol='prescribe',**kw):return rec(SK,a,f,q,'SamskKaus, OCR line 2726',D,'samāvartana muhūrta verse and its gloss (before the samāvartana prayoga)',interp,pol,**kw)
RK=[sk('samavartana','nakshatra','पुष्यपुनवेसूमगरेवतीहस्तानुराधोत्तरात्रयरोदिणीश्रवणेष्वेकादशनक्षत्रेषु','SK gloss: samāvartana in the eleven nakṣatras Puṣya, Punarvasu, Mṛga(śiras), Revatī, Hasta, Anurādhā, the three Uttarās, Rohiṇī and Śravaṇa.'),
 sk('samavartana','vara','सोमादियब्रहस्पतिष्धश्चक्रवारेषु','SK gloss: on Monday, Sunday, Thursday, (Wednesday) and Friday (OCR garbled).'),
 sk('samavartana','tithi',SAMQ,'SK verse: avoiding the riktā tithis, parvan days, the 8th and the pratipad.','prohibit'),
 sk('samavartana','lagna',SAMQ,'SK verse: avoiding Aries, Scorpio and Leo as lagna.','prohibit'),
 sk('samavartana','guru_shukra_asta','युरुश्क्रासादिदोषशन्यह','SK gloss: on a day free of the fault of Jupiter or Venus being set (OCR गुरुशुक्रास्तादिदोषशून्य).','prohibit')]
def rm(a,f,q,ln,tag,basis,interp,pol='prescribe',**kw):return rec(RM1,a,f,q,'SamskRatn, OCR line %d'%ln,tag,basis,interp,pol,**kw)
RR=[rm('keshanta','nakshatra','ग्रहनक्षत्रवारांरवर्गोदयनिरीक्षणम्‌',2495,D,'godāna-saṃskāra section, Śrīdhara quoted','RM (godāna = keśānta): its time is settled as for caula; Śrīdhara: the planets, nakṣatra, weekday, aṃśa, varga and rising sign are examined as stated for caula.',context_quote='वक््यमाणचौलक्ालनि्णेयवत्काटनिर्णयो दरषव्यः'),
 rm('keshanta','vara','ग्रहनक्षत्रवारांरवर्गोदयनिरीक्षणम्‌',2495,D,'godāna-saṃskāra section, Śrīdhara quoted','RM: the weekday for godāna (keśānta) is chosen as for caula.',context_quote='वक््यमाणचौलक्ालनि्णेयवत्काटनिर्णयो दरषव्यः'),
 rm('shaving','masa','मर्गे मापि तथा पये क्षीरं परिणयो व्रतम्‌',3247,C,'Caṇḍeśvara quoted in the vivāha month section','RM quoting Caṇḍeśvara: in Mārgaśīrṣa, Māgha and Pauṣa, shaving (kṣaura), marriage and the vow are carefully avoided for an eldest son or daughter ("क्षीरं" is OCR for क्षौरं). Scope: eldest child only.','prohibit',context_quote='उयेषठपतरहुहिष्रो्तु'),
 rm('dviragamana','other_doshas','खामिना नीयमानायाः प्रतिशुक्रो न विद्ये',3896,C,'vadhū-praveśa section, Bhīmaparākrama quoted','RM (bride\'s entry): for a woman led by her husband there is no pratiśukra fault (Venus in front). Read here for the bride\'s later journey with her husband (Interp).','exempt'),
 rm('upakarma','tithi','तत्र श्रावण्यां पौर्णमास्यां प्रथममध्यायोपाकमे कृत्वा',2119,D,'kāṇḍa-vrata section','RM: having done the first upākarma of the Veda on the Śrāvaṇa full moon.'),
 rm('upakarma','masa','तत्र श्रावण्यां पौर्णमास्यां प्रथममध्यायोपाकमे कृत्वा',2119,D,'kāṇḍa-vrata section','RM: upākarma in Śrāvaṇa.')]
def rmsg(g,files,acts,n):
    out={}
    for a in nfb.open_acts(g,'x'):
        T=sum(len(xg.hits(f,a)[1]) for f in files)
        out[a]=('all %d were read (OCR)'%T if T<=n else 'the first %d of %d were read in OCR (the rest not read, W)'%(n,T)) if a in acts else ('not read individually in this pass (W)' if T else 'none')
    return out
OCRS=' Searched on noisy OCR (Devanagari, run-together words in SK), so OCR misreadings can hide hits.'
nG={'upaveshana':'The two calendrical hits (OCR line 4007 etc.) are mantra text with śarad "autumn" (śataṃ jīvema śaradaḥ); no time for upaveśana.','jatakarma':'Hits are the jātakarma prayoga and gaṇḍānta/śānti passages; none gives a time for jātakarma itself beyond its being done at birth.','*':'No time stated for this activity in the calendrical hits read.'}
nK={'upakarma':'SK OCR line 2639 says the time of upākarma is set out in the (Saṃvatsara) Kaustubha and is not treated here.','vedarambha':'SK OCR line 2639 refers the time of vedārambha back to the vidyārambha time given earlier; no separate time stated here (W).','*':'No time stated for this activity in the calendrical hits read.'}
nR={'*':'No time stated for this activity in the calendrical hits read.'}
if __name__=='__main__':
    VG=['cradling','dviragamana','garbhadhana','jatakarma','keshanta','nishkramana','pumsavana','samavartana','shaving','upakarma','upaveshana','vedarambha']
    VK=['garbhadhana','jatakarma','keshanta','nishkramana','upakarma','vedarambha','samavartana','upaveshana','idol_pratishtha','well_digging','tree_planting']
    VR=['business_shop_opening','dviragamana','keshanta','shaving','tree_planting','upakarma','well_digging','cradling']
    ng=xg.nf_entries(GG,[SG],'B108a_core_sg','Sasūtra Saṃskāra Gaṇapati (Chowkhamba 1938), archive.org OCR search text',done={r['activity'] for r in RG},notes=nG,readmsg=rmsg(GG,[SG],VG,12),extra=OCRS)
    nk=xg.nf_entries(GK,[SK],'B108b_core_sk','Saṃskāra Kaustubha (NSP 1916), archive.org OCR search text',done={r['activity'] for r in RK},notes=nK,readmsg=rmsg(GK,[SK],VK,10),extra=OCRS)
    nr=xg.nf_entries(GR,[RM1,RM2],'B108c_core_rm','Saṃskāra Ratnamālā (ĀnSS 39, 1899) parts 1–2, archive.org OCR search texts',done={r['activity'] for r in RR},notes=nR,readmsg=rmsg(GR,[RM1,RM2],VR,10),extra=OCRS)
    print(len(RG),len(ng),len(RK),len(nk),len(RR),len(nr))
    if 'dry' in sys.argv:sys.exit()
    add8.add('B108a_core_sg',meta(GG),RG,nf=ng)
    add8.add('B108b_core_sk',meta(GK),RK,nf=nk)
    add8.add('B108c_core_rm',meta(GR),RR,nf=nr)
