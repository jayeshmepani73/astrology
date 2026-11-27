import re,sys
sys.path.insert(0,'pass8_work')
import nfb
from dkw import DKW,TIME
"""B93: Muhurta Prakasha, remaining records + Devanagari-regex NF closing MP; records from the IA djvu OCR (all W)."""
import add8
B='B93_mp_rest';W='Muhurta Prakasha (Chaturthi Lal, with Bhashatika)';LC='sources/pass8/mp/mp_djvu.txt'
META=dict(source_work=W,source_class='muhurta_text',text_type='muhurta treatise with Hindi bhāṣāṭīkā',edition='archive.org scan "Muhurta Prakasha or Chaturthi Lal Prakash" (imprint/date not read from title page); IA djvu OCR text',url='https://archive.org/details/muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal',witness='djvu OCR; quotes are verbatim OCR strings',source_set='extended_list')
T=open(LC).read().split('\n')
def L(q):
    h=[i+1 for i,l in enumerate(T) if q in l];assert len(h)==1,(q,h);return h[0]
def r(a,f,q,cv,pol,interp,tag='direct_activity',basis='activity named in the section heading or verse',**k):
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=LC,source_activity_pair_support=tag,basis=basis,citation='Muhurta Prakasha %s (djvu OCR line %d)'%(cv,L(q)),cv=cv,polarity=pol,interp=interp+' OCR-level reading, not checked against the page image (W).');d.update(k);return d
R=[
 r('garbhadhana','tithi','शेषाः शुभाः स्युस्विथयो निषेके','saṃskāra-prakaraṇa v.5','prescribe','MP v.5 (niṣeka): leaving out the listed tithis, the rest are good, and the weekdays of the Moon, Jupiter, Venus and Mercury.',context_quote='मृप्पुभयन्न हित्वा'),
 r('jatakarma','event_relative_day','जन्मसे ग्य।रहवं ११ या वार्य १२ दिन यथाविधि करना चाहिय','saṃskāra-prakaraṇa v.10 Hindi gloss','prescribe','MP Hindi gloss on v.10: the father performs jātakarma right after the birth, or on the 11th or 12th day from birth, as prescribed.',context_quote='( जातकमेमु. >)'),
 r('bride_entry','nakshatra','पुष्य उत्तरा ३, रे. अधि. इन नक्षत्रोमे सोम, कर, अरु, दानि वारोमें वधूप','vivāha-prakaraṇa v.200-201 Hindi gloss','prescribe','MP Hindi gloss on v.200-201 (vadhū-praveśa): within the even days of the first period it is good; after five years at will. The stars are Śravaṇa, Dhaniṣṭhā, Mūla, Anurādhā, Rohiṇī, Mṛgaśiras, Hasta, Citrā, Svāti, Maghā, Puṣya, the Uttarās, Revatī and Aśvinī, on the listed weekdays (OCR, W).'),
 r('bath_after_illness','nakshatra','लानयु. ) म. पुन. स्वा. गो. ड. ३ आके. र , इन नक्ष्रोमे ओ) र्‌ शुक्र सोम्‌ वारामि','roga section v.101 Hindi gloss','prohibit','MP Hindi gloss (roga-mukta snāna): do not take the bath in Maghā, Punarvasu, Svāti, Rohiṇī (?), the Uttarās, Āśleṣā or Revatī; nor on Friday or Monday, nor with a bad Moon; nor on riktā tithis, at night, and so on. This agrees with the NS 6.45 avoid list; no new conflict.',context_quote='तथा शषठचद्रमाम स्नान नही करे'),
 r('griha_pravesh_after_travel','apavada','प्रवेशश्च । पभरतिशुक्रवास्थरं न 1चैतयेयोगिनीपूवेम्‌','yātrā-prakaraṇa v.88','exempt','MP v.88: when departure and re-entry fall on the same day, pratiśukra, vāra-śūla, yoginī and the like are not considered for the entry; the Hindi gloss says to take the entry muhūrta for such a trip.',context_quote='कृस्मिन्दिने यातराप्रवेशयोविं चारः'),
]
EX={'cradling':'दोला|डोला|पालने|झूला','keshanta':'केशान्त|केशांत|गोदान','samavartana':'समावर्त|समावतं|स्नातक','upaveshana':'उपवेश|भूम्युप','upakarma':'उपाकर्म|उपाकम|श्रावणी','vedarambha':'वेदारंभ|वेदारम्भ|वेदारं','coin_minting':'मुद्रा|टंक|सिक्क','gold_jewellery_purchase':'सुवर्ण|सोना|स्वर्ण|सुवणं','property_purchase':'क्रय|ऋय|खरीद|भूमि','harvest':'लवन|छेदन|काटन|धान्य','sowing':'बीज|बोन','surgery_medical':'शस्त्र|शल्य|फस्त|रक्तस्राव|व्रण','legal_matters':'विवाद|व्यवहार|मुकदम|दिव्य','new_grain_eating':'नवान्न|नवान|नया अन्न','chhathi_shashthi_puja':'षष्ठी|छठी|षष्टी','boat_building':'नौका|नाव','jewellery_manufacture':'आभूषण|भूषण|गहना|घटन','contracts':'संधि|सन्धि|मैत्री'}
NOTE={'legal_matters':'The vivāda hits sit inside the vivāha-prakaraṇa (kulika and vedha "in vivāda"), so they are probably OCR for vivāha and were not used; the rest are index lines and general mentions.','contracts':'The sandhi hits are season or tithi junctions; one yātrā verse (v.102) names sandhi among works, but the line is OCR-damaged and was not used.','gold_jewellery_purchase':'The gold hits are gifts (dāna) to remove a dosha; nothing on buying gold.','harvest':'The dhānya hits are grain storage (recorded), gifts and results; no reaping time.','sowing':'Only one bīja hit, and it is not a sowing rule.','surgery_medical':'The śalya hits are the mṛtyu-yoga (OCR "śalyu-yoga") and the vāstu-śalya diagram; no surgery time.','property_purchase':'The kraya hits are cows, animals and goods (recorded), and bhūmi-śayana; nothing on buying land or a house.','keshanta':'The godāna hits are gifts of cows; no keśānta rite.','chhathi_shashthi_puja':'The ṣaṣṭhī hits are the 6th tithi in avoid lists; no ṣaṣṭhī-pūjā.','new_grain_eating':'The navān hits are new house or new vessels; no navānna rite.','boat_building':'The nau hits are the number nine and the boat-shaped (naukā) count in the bāṇa method; no boat building.','jewellery_manufacture':'The bhūṣaṇa hits are wearing (recorded under jewellery_wearing) and a list of works for a good day; nothing on making jewellery.'}
def nfs(acts):
    out=[]
    for a in acts:
        rx=(DKW[a]+'|' if DKW.get(a) else '')+EX.get(a,'')
        rx=rx.strip('|');h=[l for l in T if re.search(rx,l)];ht=[l for l in h if re.search(TIME,l) or 'अथ' in l]
        out.append(dict(activity=a,work=W,source_set='extended_list',edition=META['edition'],local_copy=LC,searched='Muhurta Prakasha djvu OCR, full text (%d lines; mūla with Hindi bhāṣāṭīkā). Devanagari regex /%s/ (pass8_work/dkw.py stems plus the OCR and Hindi stems in pass8_work/b93_mp_rest.py). %d hits; the %d that hold a time term or an "atha" heading were read'%(len(T),rx,len(h),len(ht)),result='no timing rule for this activity in Muhurta Prakasha (OCR)',note=NOTE.get(a,'No hit names this activity in a timing rule.')+' The search is OCR-based, so a miss is W.'))
    return out
left=[a for a in nfb.open_acts(W,B) if a not in {x['activity'] for x in R}]
add8.add(B,META,R,nf=nfs(left))
