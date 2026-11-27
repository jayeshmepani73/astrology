"""B99: Jyotirnibandha (Shivaraja), remaining open activities: nakshatra-prakarana activity lists, vivaha-prakarana (masa, tithi, ganda), kanya-varana, vadhu-pravesha, agnyadhana, vastu-nivesha and vastu-puja, rajyabhisheka, yatra, sura-pratishtha, dravyarpana (loans and debt); NF for the rest (all W)."""
import add8,sys,re
B='B99_jn_rest';W='Jyotirnibandha (Shivaraja)';LC='sources/pass8/jn/jn_djvu.txt'
META=dict(source_work=W,source_class='muhurta_text',text_type='jyotisha nibandha (compilation of quoted authorities)',edition='Jyotirnibandha of Śivarāja, ed. Raṅganātha Śāstrī Vaidya, Ānandāśrama Sanskrit Series (Pune; title page read from OCR); archive.org djvu OCR text (item id not recorded at download, W)',url='https://archive.org/ (item id not recorded)',witness='djvu OCR; quotes are verbatim OCR strings',source_set='extended_list')
T=open(LC).read().split('\n')
def L(q):
    h=[i+1 for i,l in enumerate(T) if q in l];assert len(h)==1,(q,h);return h[0]
def r(a,f,q,cv,pol,interp,tag='direct_activity',basis='activity named in the section heading or verse',**k):
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=LC,source_activity_pair_support=tag,basis=basis,citation='Jyotirnibandha %s (djvu OCR line %d)'%(cv,L(q)),cv=cv,polarity=pol,interp=interp+' OCR-level reading, not checked against the page image (W).');d.update(k);return d
sys.path.insert(0,'pass8_work')
import nfb
from dkw import DKW,TIME
C='contextual_activity'
R=[
 r('new_clothes','nakshatra','वस्रोपनयनक्षारपतिष्ायानमेषनम्','nakṣatra-prakaraṇa v.23','prescribe','JN nakṣatra-prakaraṇa v.23 (star probably Dhaniṣṭhā, OCR "वस्मे" for vasubhe, W): clothes, upanayana, shaving, pratiṣṭhā, travel and medicine.',tag=C,basis='vastra in a nakṣatra-activity list'),
 r('idol_pratishtha','ayana','वेभीवाणस्थापनं चोत्तरायणे','sura-pratiṣṭhā v.1 (Nārada)','prescribe','JN quoting Nārada: installing the gods (gīrvāṇa-sthāpana) in uttarāyaṇa, with Jupiter and Venus visible.',context_quote='तत्र सुरमरतिष्ठा'),
 r('idol_pratishtha','masa','मासे तपस्य तपति प्रतिष','sura-pratiṣṭhā v.3-4 (Vasiṣṭha)','prescribe','JN quoting Vasiṣṭha (= VS 40.2-3): pratiṣṭhā in Phālguna and Māgha gives wealth and health; Caitra brings great fear; the four months from Āṣāḍha destroy wife and offspring.'),
 r('idol_pratishtha','nakshatra','रोदिण्युत्तरपोष्णयष्णवकरादित्','sura-pratiṣṭhā v.28 (Śrīpati)','prescribe','JN quoting Śrīpati: Viṣṇu is installed in Rohiṇī, the Uttarās, Revatī, Śravaṇa, Hasta, Punarvasu, Anurādhā and others; v.28 continues with stars for other deities.'),
 r('bride_entry','day_count','मवेशः पोडशदिवसादबोर्','vadhū-praveśa v.2','prescribe','JN vadhū-praveśa v.2: the bride enters within sixteen days of the wedding, on an odd day; after that, in an odd month or year.'),
 r('bride_entry','other_doshas','यदि नारी गृहं व्रजेत्','vadhū-praveśa v.3 (Bṛhannārada)','prohibit','JN quoting Bṛhannārada: if the woman goes to the house in an even year or even month, she dies (OCR partly garbled).',context_quote='समे पर्थं समे मात्नि'),
 r('dviragamana','masa','तदूष्यं विषमे मासे संवत्सरे वा','vadhū-praveśa v.2','prescribe','JN vadhū-praveśa v.2: after the first sixteen days, the (second) entry of the bride is in an odd month or an odd year.',tag=C,basis='later entry of the bride after the wedding period, i.e. the dvirāgamana situation'),
 r('sagai_vagdana','guru_shukra_asta','कन्याया व्रणं कायं जीवे चोपययरिथते','kanyā-varaṇa v.3','prescribe','JN kanyā-varaṇa v.3: the choosing of the bride is done when Jupiter is well placed (OCR garbled).',context_quote='अथ कन्यादरणनू्'),
 r('vivah','masa','मावफालयुनवशाखन्येषटमासाः शुभप्रदाः','vivāha māsa-nirṇaya v.2 (Nārada)','prescribe','JN quoting Nārada: Māgha, Phālguna, Vaiśākha and Jyeṣṭha are good for marriage; Kārttika and Mārgaśīrṣa middling; the rest are condemned.'),
 r('vivah','masa','ज्येष्ठे न च्येष्टयो; कार्यं','vivāha māsa-nirṇaya v.6','prohibit','JN māsa-nirṇaya v.6: in Jyeṣṭha the marriage of two eldest children is not done; with only one eldest, some allow it.'),
 r('vivah','tithi','मासान्ते पश्च दिवसांस्स्यनेद्विक्तामथाष्टमीम्','vivāha tithi-śuddhi v.1 (Nārada)','prohibit','JN quoting Nārada: avoid the last five days of the month, riktā tithis, the eighth, vyatīpāta and vaidhṛti.'),
 r('vivah','ganda_moola','मधायाः भथमे पादे मूलस्य प्रथमे तथा','vivāha v.4 (Garga)','prohibit','JN quoting Garga: marriage in the first pāda of Maghā or Mūla, or the last of Revatī, destroys life.'),
 r('yajna_havan','event_relative_day','अग्याधानं दारके विधेयं','agnyādhāna-prakaraṇa v.1','prescribe','JN agnyādhāna v.1: agnyādhāna is to be done at the time of marriage; some say at the time of the partition of inheritance (OCR garbled).',context_quote='अथाग्न्याधानभकरणम्'),
 r('bhoomi_pujan_shilanyas','masa','माता: स्युगहनिमाणे पुत्रपोत्रथनप्रदाः','vāstu-niveśa v.7 (Nārada)','prescribe','JN quoting Nārada: the listed months, Śrāvaṇa (?), Phālguna, Kārttika and others, give sons, grandsons and wealth when house building is begun.',tag=C,basis='start of house building (gṛhārambha)',context_quote='नारदः-सोम्य'),
 r('bhoomi_pujan_shilanyas','masa','आपाटर्चैत्राश्वयुनोजमाघञ्येठेषु','vāstu-niveśa v.5 (Ratnamālā)','prohibit','JN quoting Ratnamālā: building in Āṣāḍha, Caitra, Āśvina, Māgha (?), Jyeṣṭha and Bhādrapada is forbidden in the view of Yogeśvarācārya.',tag=C,basis='start of house building (gṛhārambha)'),
 r('vastu_shanti','sequence','अकृत्या ास्तुपूनां यः भविक्गेलवमन्दिरम्','vāstu-pūjā v.1','prescribe','JN vāstu-pūjā v.1: whoever enters a new house without performing the vāstu-pūjā suffers many diseases and troubles, so the pūjā comes before entry.'),
 r('royal_coronation','tithi','रिक्ताकरूरोखिन्तेः शस्तं','rājyābhiṣeka v.1-2','prohibit','JN rājyābhiṣeka v.2: consecration of a king in soft and fixed stars, excluding riktā tithis and cruel days, in a fixed lagna or one of increase.',context_quote='भूपाभिपेचनं ज्ये'),
 r('royal_coronation','muhurta','पादिकवितिषु धरधिपानामभिपेकमादुः','rājyābhiṣeka v.1 (Vasiṣṭha)','prescribe','JN quoting Vasiṣṭha: consecration of rulers when the lords of conception, birth and the running daśā, and the Sun, Moon, Mercury, Jupiter and Venus are strong (OCR garbled).'),
 r('travel','nakshatra','हिता यात्रा हस्ते पुष्ये','yātrā v.22 (Garga)','prescribe','JN quoting Garga: travel in all directions is good in Puṣya, Anurādhā, Hasta and Aśvinī; travel is beneficial in Hasta, Puṣya, Mṛgaśiras and Śravaṇa.'),
 r('debt_repayment','vara','ऋणच्छेदं कुजे कुयोत्संचयं सोपनन्द्मे','dravyārpaṇa v.5','prescribe','JN dravyārpaṇa v.5: repaying a debt (ṛṇaccheda) on Tuesday; saving on Wednesday.'),
 r('debt_repayment','yoga','वरद्धियोमे तथा सेयमणच्छ्दं ठु कारयेत्','dravyārpaṇa v.6','prescribe','JN dravyārpaṇa v.6: in the vṛddhi yoga, the debt is to be repaid (OCR partly garbled).'),
 r('loans','vara','कणं भामेन कृर्माति न देयं','dravyārpaṇa v.5','prohibit','JN dravyārpaṇa v.5: a loan should not be taken on Tuesday and should not be given on Wednesday (OCR "कणं भामेन", read as ṛṇaṃ bhaume na, W).',context_quote='दुव्या्पणमू'),
 r('loans','other_doshas','संक्रान्ता यदृणं स्या्ुटेषु तद्','dravyārpaṇa v.6','prohibit','JN dravyārpaṇa v.6: a debt taken in Hasta, on Sunday or at a saṅkrānti stays in the family.'),
]
T2=T
EX={'annaprashana':'अन्नप्राश|अन्नमरादान|अन्नाशन','chhathi_shashthi_puja':'षष्ठीपूज|पष्ठीपूज|षष्ठी','coin_minting':'टङ्क|टंक|मुद्रा','gold_jewellery_purchase':'सुवर्ण|स्वर्ण|हेम|कनक','legal_matters':'विवादे|व्यवहार|दिव्य','property_purchase':'भूमिक्रय|क्षेत्रक्रय|गृहक्रय|भूमिग्रह','surgery_medical':'शस्त्र|छेद|शल्य','vedarambha':'वेदार|श्रुतिस्मृति|भुतिस्मृति','vehicle_purchase':'वाहन|यान'}
NOTE={'annaprashana':'There is no annaprāśana section in the OCR. The khaṭvā/dugdhapāna section (line 7173) refers to "the stars of annaprāśana", and the aśva-karma section (line 12601) says "as for annaprāśana"; neither states the rule. A heading may have been lost in the OCR.','vehicle_purchase':'The yāna/vāhana hits are travel, the planets\' vehicles and nakṣatra lists; no purchase rule was read.','vedarambha':'Line 12367 has a "śruti-smṛti-ārambha" heading, but its verse is about starting dharma rites, not Veda study; it was not used.','legal_matters':'The vivāda/vyavahāra hits are general nakṣatra-list items or the "vivāha" OCR; no section on legal disputes.','surgery_medical':'The cheda hits are the reaping of grain, debt clearing and cutting cloth; the auṣadha sections contain no surgery rule.'}
def nfs(acts):
    out=[]
    for a in acts:
        rx='|'.join(x for x in (DKW.get(a,''),EX.get(a,'')) if x)
        h=[l for l in T if re.search(rx,l)];ht=[l for l in h if re.search(TIME,l) or 'अथ' in l]
        out.append(dict(activity=a,work=W,source_set='extended_list',edition=META['edition'],local_copy=LC,searched='Jyotirnibandha djvu OCR, full text (%d lines; all 626 "atha" headings listed and the saṃskāra, nānā-muhūrta, vivāha, vāstu, abhiṣeka and yātrā sections read). Devanagari regex /%s/ (pass8_work/dkw.py stems plus the stems in pass8_work/b99_jn_rest.py). %d hits; the %d that hold a time term or an "atha" heading were read'%(len(T),rx,len(h),len(ht)),result='no timing rule for this activity in Jyotirnibandha (OCR)',note=(NOTE.get(a) or 'No hit names this activity in a timing rule.')+' The search is OCR-based, so a miss is W.'))
    return out
left=[a for a in nfb.open_acts(W,B) if a not in {x['activity'] for x in R}]
print('NF',left)
if 'dry' in sys.argv:sys.exit()
add8.add(B,META,R,nf=nfs(left))
