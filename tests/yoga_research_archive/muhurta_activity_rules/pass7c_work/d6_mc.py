"""Pass7c: remaining MC (Wikisource typed e-text) records. Quote = full cited verse(s) unless overridden."""
import json,re,sys
from lib7c import *
import mc as M
from pathlib import Path
R={r['id']:(a,r) for a,v in json.loads((Path(__file__).resolve().parent.parent/'rules.json').read_text()).items() for r in v['rules']}
def V(c,n):return ' '.join(M.raw(c,n,n))
def VS(vs):return ' '.join(V(c,n) for c,n in vs)
def LOC(vs):
    c=vs[0][0];ns=[n for _,n in vs]
    return 'MC %d.%d'%(c,ns[0]) if len(ns)==1 else 'MC %d.%d–%d'%(c,ns[0],ns[-1])
def m(i,tag,vs,ev,basis,note=None,**k):
    if R[i][1].get('source_activity_pair_support')!='unresolved':return
    q=VS(vs);dec(i,tag,q=q,lc=MC,kind='VQ',loc=LOC(vs)+' (Wikisource typed e-text, sources/pass6/typed/mc_raw.txt)',basis=basis,ev=ev,note=note,**k)
def nm(ev):return 'verse names the activity: "%s"'%ev
def adj(ev,where):return 'adjacent verse %s names the activity ("%s"); the quoted verse continues it without repeating the name'%(where,ev)
def hd(ch):return 'MC section heading names the activity: "%s"'%MCH[ch]
G6='गर्भाधानं त्र्युत्तरेन्द्वर्कमैत्रब्राह्मस्वातीविष्णुवस्वम्बुपे सत्'
for s in 'P3C01 P3C02 P3C03 P3C04'.split():m('GARBHADHANA-002-'+s,D,[(5,6)],'गर्भाधानं',nm('गर्भाधानं'))
m('GARBHADHANA-003',D,[(5,6)],'गर्भाधानं',nm('गर्भाधानं'))
for s in range(1,8):m('GARBHADHANA-004-P3C0%d'%s,D,[(5,5),(5,6)],'स्वपत्नीगमे',nm('स्वपत्नीगमे')+'; 5.6 "गर्भाधानं"')
for s in range(1,6):m('GARBHADHANA-005-P3C0%d'%s,D,[(5,7)],G6,adj(G6,'5.6'))
m('PUMSAVANA-002',D,[(5,10)],'पूर्वोदितैः पुंसवनं विधेयं',nm('पुंसवनं'),note='"पूर्वोदितैः" refers back to the 5.8 simanta factors')
for s in ('P3C01','P3C02'):m('JATAKARMA-002-'+s,D,[(5,11)],'तज्जातकर्मादि शिशोर्विधेयं',nm('जातकर्मादि'))
A='बालकाऽन्नाशनं सत्'
for i in ['ANNAPRASHANA-003','ANNAPRASHANA-002-C01','ANNAPRASHANA-002-C02','ANNAPRASHANA-002-C03','ANNAPRASHANA-005-P3C01','ANNAPRASHANA-005-P3C02']:m(i,D,[(5,17)],A,nm(A))
for i in ['ANNAPRASHANA-001-P3C01','ANNAPRASHANA-001-P3C02','ANNAPRASHANA-004-P3C01','ANNAPRASHANA-004-P3C02']:m(i,D,[(5,17),(5,18)],A,nm(A))
for s in range(1,5):m('ANNAPRASHANA-006-P3C0%d'%s,D,[(5,18)],A,adj(A,'5.17'))
for i in ['CRADLING-001-P3C01','CRADLING-001-P3C02','CRADLING-001-P3C03']:m(i,D,[(5,14),(5,15)],'दोलारोहे',nm('दोलारोहे / दोलाधिरूढिः'))
for s in range(1,6):m('UPAVESHANA-001-P3C0%d'%s,D,[(5,21)],'रुपवेशयेत्कौ',nm('उपवेशयेत्'))
K='कर्णवेधः प्रशस्तः'
for i in [x for x in R if x.startswith('KARNAVEDHA-') and R[x][1]['citation']=='MC 5.24']:m(i,D,[(5,24)],K,nm(K))
for s in range(1,5):m('KARNAVEDHA-004-C0%d'%s,D,[(5,25)],K,adj(K,'5.24'))
CH='चूडा वर्षात्तृतीयात्प्रभवति'
for i,r in R.items():
    pass
for i in [x for x in R if x.startswith('MUNDAN_CHUDAKARANA-') and R[x][1]['citation'] in('MC 5.29','MC 5.29–30')]:
    m(i,D,[(5,29)] if R[i][1]['citation']=='MC 5.29' else [(5,29),(5,30)],CH,nm('चूडा'))
m('MUNDAN_CHUDAKARANA-006-P3C01',D,[(5,31)],'चौलं शिशोर्न सत्',nm('चौलं'))
m('MUNDAN_CHUDAKARANA-006-P3C02',D,[(5,31)],'चौलं शिशोर्न सत्',nm('चौलं'))
m('MUNDAN_CHUDAKARANA-006-P3C03',D,[(5,33)],'सूनोश्चौलादि नाऽऽचरेत्',nm('चौलादि'))
m('MUNDAN_CHUDAKARANA-006-P3C04',D,[(5,32)],'क्षौरं सत्स्यात्',nm('क्षौरं')+' (tonsure within the chaula block 5.29–33)',note='5.32 also extends the rule to "क्षौरयात्रादिकृत्ये"')
m('SHAVING-001',D,[(5,34)],'दन्तक्षौरनखक्रियाऽत्र विहिता चौलोदिते वारभे',nm('दन्तक्षौरनखक्रिया'),note='5.35–36 continue (क्षुरकर्म, श्मश्रुकर्म)')
m('VIDYARAMBHA-'+'X',D,[(5,37)],'शिशोर्लिपिग्रहः',nm('लिपिग्रहः')) if 'VIDYARAMBHA-X' in R else None
for i in [x for x in R if x.startswith('VIDYARAMBHA-') and R[x][1]['citation']=='MC 5.37']:m(i,D,[(5,37)],'शिशोर्लिपिग्रहः',nm('लिपिग्रहः'))
m('VEDARAMBHA-001',D,[(5,57)],'वेदक्रमाच्छशिशिवाहिकरत्रिमूलपूर्वासु',nm('वेदक्रमात्'),note='5.38 ("अधीतिः") is the general study verse also cited')
for i in [x for x in R if x.startswith('UPANAYANA-')]:
    c=R[i][1]['citation']
    if c=='MC 5.39':m(i,D,[(5,39)],'व्रतबन्धनं',nm('व्रतबन्धनं'))
    elif c=='MC 5.40':m(i,D,[(5,40)],'व्रतं सत्',nm('व्रतं'))
    elif c=='MC 5.40,48':m(i,D,[(5,40),(5,48)] if False else [(5,40)],'व्रतं सत्',nm('व्रतं'),note='5.48 also cited')
    elif c=='MC 5.45':m(i,D,[(5,45)],'व्रते विद्याधिको व्रती',nm('व्रते'))
    elif c=='MC 5.56':m(i,D,[(5,56)],'व्रतबन्धानन्तरं',nm('व्रतबन्ध'))
m('UPANAYANA-005-P3C01',D,[(5,42)],'व्रतबन्धेऽष्टषड्रिष्फवर्जिताः शोभनाः शुभाः',nm('व्रतबन्धे'))
m('UPANAYANA-005-P3C02',D,[(5,42)],'व्रतबन्धेऽष्टषड्रिष्फवर्जिताः शोभनाः शुभाः',nm('व्रतबन्धे'))
m('UPANAYANA-005-P3C05',D,[(5,42)],'व्रतबन्धेऽष्टषड्रिष्फवर्जिताः शोभनाः शुभाः',nm('व्रतबन्धे'))
m('UPANAYANA-005-P3C03',D,[(5,41)],'व्रतेऽधमाः',nm('व्रते'))
m('UPANAYANA-005-P3C04',D,[(5,41)],'व्रतेऽधमाः',nm('व्रते'))
m('UPANAYANA-005-P3C06',D,[(5,47)],'बटुकन्याजन्मराशेस्त्रिकोणायद्विसप्तगः',adj('बटु','5.46 (बटु = upanayana boy; the verse also covers the bride, कन्या)'))
m('KESHANTA-'+'X',D,[(5,60)],'',nm('')) if 'KESHANTA-X' in R else None
for i in [x for x in R if x.split('-')[0] in('KESHANTA','SAMAVARTANA') and R[x][1]['citation']=='MC 5.60']:
    w='केशान्तं षोडशे वर्षे' if i.startswith('KESH') else 'समावर्तनमिष्यते';m(i,D,[(5,60)],w,nm(w))
for i in [x for x in R if x.startswith('BRIDE_ENTRY-') and R[x][1]['citation'] in('MC 7.1','MC 7.2')]:
    c=R[i][1]['citation'];n=int(c[-1]);w='वधूप्रवेशोऽष्टिदिनान्तराले' if n==1 else 'वधप्रवेशः सन्नेष्टो'
    m(i,D,[(7,n)],w,nm(w),note=None if n==1 else 'typed e-text spells "वधप्रवेशः" (for वधूप्रवेशः)')
for s in range(1,7):m('DVIRAGAMANA-001-P3C0%d'%s,D,[(8,1)],'द्विरागमं',nm('द्विरागमं'))
m('DVIRAGAMANA-002',D,[(8,2),(8,3)],MCH[8],hd(8)+'; 8.3 lists exemptions ("नववधूप्रवेशने")')
m('ROYAL_CORONATION-001-P3C0'+'1',D,[(10,1)],'राजाभिषेकः शुभ',nm('राजाभिषेकः'))
for s in range(2,9):m('ROYAL_CORONATION-001-P3C0%d'%s,D,[(10,1)],'राजाभिषेकः शुभ',nm('राजाभिषेकः'))
for s in range(1,5):m('ROYAL_CORONATION-002-P3C0%d'%s,D,[(10,2)],MCH[10],hd(10))
GH='गेहाद्यारम्भेऽर्कभाद्वत्सशीर्षे'
m('BHOOMI_PUJAN_SHILANYAS-001',D,[(12,15)],'प्रागपरमुखगृहं',nm('प्रागपरमुखगृहं')+' in the vāstu chapter',note='same verse: "सूतीगेहं … तत्र शस्तः प्रवेशः"')
m('BHOOMI_PUJAN_SHILANYAS-002',D,[(12,18)],'गेहारम्भ',nm('गेहारम्भः'))
m('BHOOMI_PUJAN_SHILANYAS-003',D,[(12,15)],'प्रागपरमुखगृहं',nm('प्रागपरमुखगृहं'),note='12.16 (alternative authors, "गेहं") and 12.17 (lunar-fortnight facing) continue')
m('BHOOMI_PUJAN_SHILANYAS-004',D,[(12,19)],'गेहविधौ',nm('गेहविधौ … खाते'),note='12.13–14 ("गेहाद्यारम्भे") also cited')
for i in [x for x in R if x.startswith('BHOOMI_PUJAN_SHILANYAS-') and R[x][1]['citation'].startswith('MC 12.13') and x!='BHOOMI_PUJAN_SHILANYAS-004']:m(i,D,[(12,19)],'खाते',nm('खाते'))
m('VASTU_SHANTI-002-P3C01',D,[(13,3)],'वास्त्वर्चनं भूतबलिं च कारयेत्',nm('वास्त्वर्चनं'),note='the lagna half of the verse may also govern the entry of 13.4')
m('VASTU_SHANTI-002-P3C02',D,[(13,3)],'वास्त्वर्चनं भूतबलिं च कारयेत्',nm('वास्त्वर्चनं'),note='the lagna half of the verse may also govern the entry of 13.4')
m('YAJNA_HAVAN-003-P3C01',D,[(9,1)],'स्यादग्निहोत्रविधिरुत्तरगे दिनेशे',nm('अग्निहोत्रविधिः'))
for s in range(2,5):m('YAJNA_HAVAN-003-P3C0%d'%s,D,[(9,1)],'स्यादग्निहोत्रविधिरुत्तरगे दिनेशे',nm('अग्निहोत्रविधिः'))
m('YAJNA_HAVAN-002',D,[(2,34)],'स्याच्छान्तिकं च सह मङ्गलपौष्टिकाभ्याम्',nm('शान्तिकं … पौष्टिक'),note='śānti/pauṣṭika rites; homa itself is named in 2.35–36')
for i in [x for x in R if x.startswith('YAJNA_HAVAN-') and R[x][1]['citation'] in('MC 2.35–36','MC 2.34–36') and x!='YAJNA_HAVAN-002']:m(i,D,[(2,35),(2,36)],'होमाहुतिः',nm('होमाहुतिः / होमे'))
U=[]
def cit(p):return [x for x,(a,r) in R.items() if r['citation']==p and r.get('source_activity_pair_support')=='unresolved']
for i in cit('MC 2.26'):m(i,D,[(2,26)],'सेवा कार्या स्वामिनः सेवकेन',nm('सेवा कार्या'))
for i in cit('MC 2.27'):m(i,D,[(2,27)],'द्रव्यप्रयोगः शुभः',nm('द्रव्यप्रयोगः'))
for i in cit('MC 2.13'):m(i,D,[(2,13)],'लतापादपा',nm('लतापादपा … रोपः'))
for i in cit('MC 2.10'):
    m(i,D,[(2,10)],'धार्यं',nm('… सुवर्णवस्त्रम् / धार्यं'))
m('CATTLE_TRADE-001',D,[(2,13)],'गवां शस्तः क्रयो विक्रयः',nm('गवां … क्रयो विक्रयः'),note='2.14 ("रक्षा पशूनां") and 2.16 also cited')
for i in cit('MC 2.20'):m(i,D,[(2,20)],'मुद्राणां पातनं',nm('मुद्राणां पातनं'))
for i in cit('MC 2.19'):m(i,D,[(2,19)],'भूषाघटनं',nm('भूषाघटनं'))
for i in cit('MC 2.38'):m(i,D,[(2,38)],'नौकाघटनं',nm('नौकाघटनं'))
for i in cit('MC 2.37'):m(i,D,[(2,37)],'नवान्नं',nm('नवान्नं'))
for i in cit('MC 2.25'):m(i,D,[(2,25)],'सर्वजलाशयस्य खननं',nm('जलाशयस्य खननं'))
for i in cit('MC 2.33'):m(i,D,[(2,33)],'धान्यस्थितिः',nm('धान्यस्थितिः'))
for i in cit('MC 2.31')+cit('MC 2.31–33'):m(i,D,[(2,31)],'धान्यच्छिदा',nm('धान्यच्छिदा'))
for i in cit('MC 2.28'):m(i,D,[(2,28)],'हलप्रवहणं',nm('हलप्रवहणं'))
for i in cit('MC 2.29')+cit('MC 2.28–29'):m(i,D,[(2,29)],'बीजोप्तिर्गदिता',nm('बीजोप्तिः'))
for i in cit('MC 2.42')+[x for x,(a,r) in R.items() if r['citation'].startswith('MC Nakshatraprakarana2.42')]:
    if i in DEC:continue
    m(i,D,[(2,42)],'सन्धानमिष्यते',nm('सन्धानम्')+' (alliance/agreement)',note='सन्धान = making an alliance or agreement; filing it under contracts is the record\'s mapping')
SP='जलाशयारामसुरप्रतिष्ठा'
for i in cit('MC 2.62'):m(i,C,[(2,62)],SP,'adjacent verse 2.61 names deity installation in a list ("%s": reservoirs, gardens, deities); 2.62 continues it'%SP)
for i in cit('MC 2.62–63'):m(i,D,[(2,63)],'शिवो नृयुग्मे द्वितनौ च देव्यः',nm('शिवो … देव्यः')+' (lagna by deity installed); the act is named in 2.61 "सुरप्रतिष्ठा"')
for i in cit('MC 2.61'):m(i,C,[(2,61)],SP,'verse names deity installation in a list: "%s"'%SP)
unres('GOLD_JEWELLERY_PURCHASE-002','activity_not_named: MC 2.16 names buying in general ("क्रये शुभाः"); gold/jewellery not named')
for i in ['CONTRACTS-008','CONTRACTS-009','CONTRACTS-021']:
    if R[i][1].get('source_activity_pair_support')=='unresolved':unres(i,'activity_not_named: MC 2.16 names buying and selling ("क्रयर्क्षे विक्रयो नेष्टो"), not contracts/agreements; the commentary pages (PDF 138–139) were not re-read because the root verse already fixes the pair')
if 'CRADLING-001-P3C01' in DEC:
    DEC['CRADLING-001-P3C01']['conflict']='RULE: MC 5.15 reads "दन्तार्कभूपधृतिदिङ्मितवासरे" = days 32 (दन्त), 12 (अर्क), 16 (भूप), 18 (धृति), 10 (दिक्); the record gives 12/16/6/10 "against Ganapati\'s differing 18/12/16/10/32" — the typed MC verse itself matches the 32/12/16/18/10 list and has no 6'
