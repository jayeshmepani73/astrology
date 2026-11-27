"""B94: Muhurta Ganapati 1885 sweep of the 12 still-open MG activities. Tesseract san+hin OCR of all 216 leaves (sources/pass8/mg/leaves/nN.txt) was searched with the dkw regexes; candidate leaves were read as page images and hand-transcribed (TRANSCRIBED); the rest are NF (OCR-based, W)."""
import re,sys,glob
sys.path.insert(0,'pass8_work')
import add8,nfb
from dkw import DKW,TIME
B='B94_mg_sweep';W='Muhurta Ganapati';LC='sources/pass8/mg/transcriptions_mg_pass8.txt'
URL='https://archive.org/details/MuhurtaGanapati1885NavalKishorePress'
META=dict(source_work=W,source_class='muhurta_text',text_type='electional_treatise',edition='Muhurta Ganapati (Ganapati Raval), Naval Kishore Press 1885, mula only; archive.org MuhurtaGanapati1885NavalKishorePress, page images (leaf nN = printed p.N+1)',url=URL,witness='hand transcription of page images + tesseract OCR of all leaves',source_set='extended_list')
def r(a,f,q,leaf,cv,pol,interp,tag='direct_activity',basis='activity named in the section heading or verse',**k):
    d=dict(activity=a,factor=f,quote=q,quote_kind='TRANSCRIBED',local_copy=LC,source_activity_pair_support=tag,basis=basis,citation='Muhurta Ganapati 1885 p.%d (leaf n%d) %s'%(leaf+1,leaf,cv),cv=cv,polarity=pol,interp=interp+' Page image, hand-transcribed; verse numbers are this edition\'s.',scan_image=URL+' leaf n%d'%leaf);d.update(k);return d
R=[
 r('vedarambha','vara','वेदाध्ययनलेख्यादि विदध्याद्बुधवासरे',10,'v.8','prescribe','MG weekday-activity list v.8: Veda study, writing and the like are done on Wednesday.',tag='contextual_activity',basis='vedādhyayana in a weekday-activity list, not a vedārambha section'),
 r('vehicle_purchase','nakshatra','वाहनं हस्तिविद्याद्यं पुनर्वसौ विधीयते',13,'v.22','prescribe','MG nakṣatra-activity list v.22: vehicles, elephant-lore and the like are prescribed in Punarvasu (purchase not stated; vāhana generally).',tag='contextual_activity',basis='vāhana in a nakṣatra-activity list'),
 r('new_clothes','nakshatra','शुक्लं वस्त्रोक्तभे धार्यं रवौ शुक्रे गुरौ बुधे',42,'v.19','prescribe','MG v.19 (white, yellow, variegated, red cloth): white cloth is worn in the nakṣatras given for clothes, on Sunday, Friday, Thursday or Wednesday.',context_quote='अथ श्वेतपीतकर्बुररक्तवस्त्रधारणम्'),
 r('new_clothes','nakshatra','अश्विनी रेवती हस्ते रोहिण्यां श्रवणात्रये',42,'v.22','prescribe','MG v.22 (kauśeya, silk): Aśvinī, Revatī, Hasta, Rohiṇī and the three from Śravaṇa (the verse continues with further stars not transcribed).',context_quote='अथ कौशेयम्'),
 r('shaving','apavada','मृताशौचे च दीक्षायां मुण्डनं स्यात्तु सर्वदा',45,'v.48','exempt','MG v.48 (exceptions to the kṣaura prohibitions): in death-impurity and at dīkṣā, tonsure may be done at any time.'),
 r('shaving','scope','भुक्तोऽभ्यक्तो व्रती',45,'v.51','prohibit','MG v.51 (kṣaura-niṣedha): one who has eaten, has been oiled, or is under a vow should not be shaved (the rest of the list is uncertain on the image).',context_quote='अथ क्षौरनिषेधः'),
 r('legal_matters','vara','त्यक्त्वा शनैश्चरं भौमं',61,'v.205','prohibit','MG v.204-205 (divya-parīkṣā, judicial ordeal): a dual or movable lagna; leaving out Saturday and Tuesday (v.205 goes on to further tithi and nakṣatra exclusions, not all transcribed).',tag='contextual_activity',basis='judicial ordeal (divya-parīkṣā), a legal procedure',context_quote='कुर्याद्दिव्यपरीक्षणम्'),
 r('sagai_vagdana','nakshatra','विवाहोदितभे पूर्वा धनिष्ठा कृत्तिकाश्रवे',94,'v.79','prescribe','MG v.79 (vāgdāna, kumārī-varaṇa): in the marriage nakṣatras, a Pūrvā, Dhaniṣṭhā, Kṛttikā and Śravaṇa (last word uncertain on the image).',context_quote='अथ वाग्दानं कुमारीवरणं च'),
 r('bath_after_illness','sequence','रोगमुक्तो नरः स्नायाद्दानं कुर्यात्तदनन्तरम्',61,'v.198','prescribe','MG v.198: the man freed from illness bathes and then gives gifts. The first half-line names a bad Moon, viṣṭi, vyatīpāta and the like and a spoiled day; whether these are allowed or excluded for this bath depends on the previous verse (on leaf n60, not read), so that part is left uninterpreted. v.199-200 (bath after blood-letting; going out after recovery) are not transcribed.',context_quote='दुष्टचन्द्रे तथा विष्ट्यां पातादौ दूषितेऽहनि'),
 r('sagai_vagdana','general_prohibition','कुमारीवरयोः कार्यं वरणं च शुभेऽहनि',94,'v.79','prescribe','MG v.79: the choosing of bride and groom is done on an auspicious day.'),
]
LV=sorted(glob.glob('sources/pass8/mg/leaves/n*.txt'),key=lambda p:int(re.search(r'n(\d+)',p).group(1)))
T=[(p,l) for p in LV for l in open(p).read().split('\n')]
EX={'bath_after_illness':'रोग.{0,6}मुक्त|रोगिणो|स्नान','coin_minting':'टङ्क|टंक|मुद्रा|नाणक','gold_jewellery_purchase':'सुवर्ण|स्वर्ण|हेम|कनक','jewellery_manufacture':'भूषण|आभूषण|अलङ्कार|अलंकार|घटन','upakarma':'उपाकर|श्रावणी','namkarana':'नामकर|नामक|नामध'}
NOTE={'bath_after_illness':'Leaf n61 (p.62) v.198-200 has rogi-snāna lines (bath after illness, after blood-letting, on recovery) that the OCR garbled; they were seen on the image but not transcribed this batch, so this NF is W and a later page read may turn it into a record.',
 'gold_jewellery_purchase':'The gold hits are dāna items or the gold-thread cloth verse (n42 v.26), not a purchase rule.',
 'jewellery_manufacture':'The bhūṣaṇa hits are weekday or nakṣatra list items with no separate rule read.',
 'namkarana':'The saṃskāra run on leaves n77-n81 (p.78-82) was read in full on the image and has no nāmakaraṇa heading.',
 'coin_minting':'No hit names minting.','upakarma':'No hit names upākarma or śrāvaṇī.'}
def nfs(acts):
    out=[]
    for a in acts:
        rx='|'.join(x for x in (DKW.get(a,''),EX.get(a,'')) if x)
        h=[l for p,l in T if re.search(rx,l)];ht=[l for l in h if re.search(TIME,l) or 'अथ' in l]
        out.append(dict(activity=a,work=W,source_set='extended_list',edition=META['edition'],local_copy='sources/pass8/mg/leaves/',searched='tesseract san+hin OCR of all 216 leaves (%d lines). Devanagari regex /%s/ (pass8_work/dkw.py stems plus the stems in pass8_work/b94_mg_sweep.py). %d hits; the %d that hold a time term or an "atha" heading were read'%(len(T),rx,len(h),len(ht)),result='no timing rule for this activity in Muhurta Ganapati (OCR + candidate page images)',note=NOTE.get(a,'No hit names this activity in a timing rule.')+' The search is OCR-based, so a miss is W.'))
    return out
left=[a for a in nfb.open_acts(W,B) if a not in {x['activity'] for x in R}]
print('NF',left)
add8.add(B,META,R,nf=nfs(left))
