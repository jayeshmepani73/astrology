"""Pass7d J12 check (architecture/J12_DECODINGS_FOR_REVIEW.md read-only). Writes j12_verification_pass7d.json/.md. Every quote is string-checked against its local copy."""
import json,re,unicodedata,hashlib,datetime
from pathlib import Path
P=Path(__file__).resolve().parent.parent
STAMP=datetime.datetime.now().strftime('%Y-%m-%d %H:%M IST')
J12='architecture/J12_DECODINGS_FOR_REVIEW.md'
MC='sources/pass6/typed/mc_raw.txt';BS='sources/pass5/gretil_txt/sa_varAhamihira-bRhatsaMhitA.txt'
TR='sources/pass7d/transcriptions_pass7d.txt';TR7C='sources/pass7c/transcriptions_pass7c.txt'
def norm(s):return re.sub(r'\s+',' ',unicodedata.normalize('NFC',s)).strip()
def found(q,lc):
    t=(P/lc).read_text(errors='ignore')
    if lc==MC:t=re.sub(r'(?m)^:+','',t)
    if lc==BS:t=re.sub(r'(?m)^\d+\.\d+[a-d]+/ ','',t)
    T=norm(t);q=norm(q);return q in T or q.replace(' ','') in T.replace(' ','')
ERR=[]
def Q(q,lc,kind,loc):
    if not found(q,lc):ERR.append('quote not found: %s in %s'%(q[:50],lc))
    return dict(quote=q,quote_kind=kind,local_copy=lc,locator=loc)
# ---------- parse J12 file
L=(P/J12).read_text().split('\n');sec={};cur=None
for n,l in enumerate(L,1):
    m=re.match(r'## (\S+) \((\S+), (\S+)\)',l)
    if m:cur=m[1];sec[cur]=dict(term=m[2],status=m[3],lines=[]);continue
    if cur and l.startswith('  - '):sec[cur]['lines'].append((n,l[4:]))
# ---------- deity tables stated in corpus texts
MCL=['नासत्याऽन्तकवह्निधातृशशभृद्रुद्रादितीज्योरगा','ऋक्षेशाः पितरो भगोऽर्यमरवी त्वष्टा समीरः क्रमात्','शक्राग्नी खलु मित्र इन्द्रनिरृतिक्षीराणि विश्वे विधि','र्गोविन्दो वसुतोयपाऽजचरणाऽहिर्बुÞयपूषाभिधाः १']
BSL=['aśvi^yama^dahana^kamalaja^śaśi^śūlabhṛd^aditi^jīva^phaṇi^pitaraḥ/','yony^aryama^dinakṛt^tvaṣṭṛ^pavana^śakrāgni^mitrāś ca//','śakro nirṛtis toyaṃ viśve brahmā harir vasur varuṇaḥ/','ajapādo +ahirbudhnyaḥ pūṣā cetīśvarā bhānām//']
VVL=['नासत्यान्तकवह्निधातृनिशिपा रुद्रोऽदितिश्चाङ्गिरा।','वाताशाः पितरो भगोऽर्यमरवीत्वष्टासमीरः क्रमात्।।','इन्द्राग्नीत्युडुपाश्च मित्रसुरपौ कोणेश्वरः शम्बरं।','विश्वे विष्णुवसूदपाजचरणाहिर्बुध्न्यपूषाभिधाः।।१।।']
VVG=['दोनों अश्विनी कुमार (दस्र, नासत्य), अन्तक (यम), अग्नि, ब्रह्मा, चन्द्रमा,','रुद्र, अदिति, अंगिरा (बृहस्पति), सर्प, पितर, भग, अर्यमा, सूर्य, त्वष्टा, वायु,','इन्द्राग्नि, मित्र, इन्द्र, नैर्ऋत, जल, विश्वेदेव, ब्रह्मा, विष्णु, वसु, वरुण, अजपाद,','अहिर्बुध्न्य और पूषा ये क्रमशः अभिजित् सहित अश्विनी आदि २८ नक्षत्रों के स्वामी']
TABLES=[
 dict(id='T-MC-2.1',work='Muhurta Chintamani 2.1 (nakshatra-prakarana opening verse)',**Q('\n'.join(MCL),MC,'VQ','MC 2.1, Sanskrit Wikisource typed e-text, sources/pass6/typed/mc_raw.txt lines 200–203 (no printed page: typed e-text)'),
   order_word='क्रमात्',entries=28,note='The e-text has a corrupt character in "अहिर्बुÞय" (अहिर्बुध्न्य, row 27); it does not touch any of the 22 decodings.'),
 dict(id='T-BS-97.4-5',work='Brihat Samhita 97.4–5',**Q('\n'.join(BSL),BS,'VQ','BS 97.4–5, GRETIL typed e-text, sources/pass5/gretil_txt/sa_varAhamihira-bRhatsaMhitA.txt lines 12829–12835 (GRETIL verse labels such as "97.04ab/" left out) (no printed page: typed e-text)'),
   order_word=None,entries=28,note='97.5 ends "īśvarā bhānām" (lords of the asterisms).'),
 dict(id='T-VVS-14.1',work='Vriddha Vasishtha Samhita (Raina) vol.1, 14.1, head "नक्षत्रों के अधिपति"',**Q('\n'.join(VVL),TR,'TRANSCRIBED','VVS vol.1 printed p.201 (sources/pass2/vasishtha1.pdf pdf 229, page image; render sources/pass7d/vasishtha1_pdf229_p201.png)'),
   gloss=Q('\n'.join(VVG),TR,'TRANSCRIBED','same page, Raina\'s Hindi gloss'),order_word='क्रमात्',entries=27,
   note='The root verse names 27 lords (no Brahma/Abhijit between विश्वे and विष्णु). The Hindi gloss on the same page names 28 ("विश्वेदेव, ब्रह्मा, विष्णु"; "अभिजित् सहित अश्विनी आदि २८ नक्षत्रों के स्वामी").'),
 dict(id='T-VMO-246',work='Viramitrodaya, Samskara Prakasha: Shripati verse with Mitra Mishra\'s gloss (the gloss decodes the verse\'s deity/abbreviated names into nakshatra names)',
   **Q('रोहिण्युत्तरभं स्थिरं गिरिशमूलेन्द्रोरगं दारुणं\nक्षिप्रं चाश्विदिनेशपुष्यमनलेन्द्राग्नी तु साधारणम् ।\nउग्रं पूर्वमघान्तकं मृदु मृगत्वाष्ट्रान्त्यमैत्रं चरा\nविष्णुस्वातिशतोडुवस्वदितयः कुर्युः स्वसंज्ञाफलम् । इति।',TR,'TRANSCRIBED','Viramitrodaya vol.2 printed p.246 (archive.org viramitrodaya_02 leaf 126; sources/pass7d/vmo2_leaf0126_p246.jpg)'),
   gloss=Q('रोहिण्युत्तरात्रयं स्थिरम्। आर्द्रामूलज्येष्ठाश्लेषा दारुणानि।\nअश्विनीहस्तपुष्याणि क्षिप्राणि । कृत्तिकाविशाखे साधारणे ।\nपूर्वात्रयमघाभरण्यः उग्राणि । मृगचित्रारेवत्यनुराधाः मृदूनि ।\nश्रवणस्वातीशततारकाधनिष्ठापुनर्वसवश्चराणि ।',TR,'TRANSCRIBED','same page'),
   order_word=None,entries=None,note='Not a full 27-lord table: a group-by-group decoding. Verse→gloss pairs stated by the source: गिरिश→आर्द्रा, इन्द्र→ज्येष्ठा, उरग→आश्लेषा, दिनेश→हस्त, अनल→कृत्तिका, इन्द्राग्नी→विशाखा, अन्तक→भरणी, त्वाष्ट्र→चित्रा, अन्त्य→रेवती, मैत्र→अनुराधा, विष्णु→श्रवण, शतोडु→शततारका, वसु→धनिष्ठा, अदिति→पुनर्वसु (by group order; Interp.).'),
 dict(id='T-NS-74-gloss',work='Narada Samhita (Khemraj 1906) vv.33–34 with Hindi gloss (the gloss decodes the verse tokens)',
   **Q('स्थिरं रोहिण्युत्तराभं क्षिप्रं सूर्याश्विपुष्यभम् ॥\nसाधारणं द्विदैवत्यं वह्निभं चरसंज्ञितम् ॥ ३३ ॥',TR,'TRANSCRIBED','Narada Samhita 1906 printed p.74 (sources/pass3/Narada_source_pdfpage84.pdf; render sources/pass7d/narada1906_pdf84_p74.png)'),
   gloss=Q('मूल ज्येष्ठा आश्लेषा आर्द्रा ये तीक्ष्णसंज्ञक नक्षत्र',TR,'TRANSCRIBED','same page'),order_word=None,entries=None,
   note='Group decoding, not a full lord table. The gloss reads सूर्य→हस्त, द्विदैवत्य→विशाखा, वह्नि→कृत्तिका, वसु→धनिष्ठा, अम्बुप→शतभिषा, विष्णु→श्रवण, अन्त्य→रेवती, मित्र→अनुराधा, शशि→मृगशिर, इन्द्र→ज्येष्ठा, अहि→आश्लेषा.')]
NAK=['Ashvini','Bharani','Krittika','Rohini','Mrigashira','Ardra','Punarvasu','Pushya','Ashlesha','Magha','Purva Phalguni','Uttara Phalguni','Hasta','Chitra','Swati','Vishakha','Anuradha','Jyeshtha','Mula','Purva Ashadha','Uttara Ashadha','Abhijit','Shravana','Dhanishtha','Shatabhisha','Purva Bhadrapada','Uttara Bhadrapada','Revati']
MCt='नासत्य अन्तक वह्नि धातृ शशभृत् रुद्र अदिति ईज्य उरग पितरः भग अर्यम रवि त्वष्टा समीर शक्राग्नी मित्र इन्द्र निरृति क्षीराणि विश्वे विधि गोविन्द वसु तोयप अजचरण अहिर्बुÞय पूषा'.split()
BSt='aśvi yama dahana kamalaja śaśi śūlabhṛt aditi jīva phaṇi pitaraḥ yoni aryama dinakṛt tvaṣṭṛ pavana śakrāgni mitra śakra nirṛti toyaṃ viśve brahmā hari vasu varuṇa ajapāda ahirbudhnya pūṣā'.split()
VVt='नासत्य अन्तक वह्नि धातृ निशिप रुद्र अदिति अङ्गिरा वाताशाः पितरः भग अर्यम रवि त्वष्टा समीर इन्द्राग्नी मित्र सुरप कोणेश्वर शम्बर विश्वे — विष्णु वसु उदप अजचरण अहिर्बुध्न्य पूषा'.split()
VGt=['अश्विनी कुमार (दस्र, नासत्य)','अन्तक (यम)','अग्नि','ब्रह्मा','चन्द्रमा','रुद्र','अदिति','अंगिरा (बृहस्पति)','सर्प','पितर','भग','अर्यमा','सूर्य','त्वष्टा','वायु','इन्द्राग्नि','मित्र','इन्द्र','नैर्ऋत','जल','विश्वेदेव','ब्रह्मा','विष्णु','वसु','वरुण','अजपाद','अहिर्बुध्न्य','पूषा']
ROWS=[dict(row=k+1,nakshatra=NAK[k],MC=MCt[k],BS=BSt[k],VVS_root=VVt[k],VVS_gloss=VGt[k]) for k in range(28)]
for r in ROWS:
    vals={x for x in [r['MC'],r['BS'],r['VVS_root']] if x!='—'};r['same_word_in_all_three_roots']=False
TABLE_SEGMENTATION_NOTE='Row tokens are our segmentation (Interp.) of the verbatim lines above; the assignment by order is stated by MC and VVS ("क्रमात्"; VVS gloss "क्रमशः … अश्विनी आदि"). BS 97.4–5 has no order word; its list is read in the same order (Interp.), and every row matches the other two tables in deity.'
DIFFS=[
 dict(kind='count',detail='MC 2.1 names 28 lords incl. "विधि" (Brahma) for Abhijit; BS 97.5 names 28 incl. "brahmā"; VVS 14.1 root names 27 (no Brahma between "विश्वे" and "विष्णु"); the VVS Hindi gloss on the same page names 28 ("विश्वेदेव, ब्रह्मा, विष्णु" … "अभिजित् सहित अश्विनी आदि २८ नक्षत्रों के स्वामी").'),
 dict(kind='synonym',detail='Same deity, different word (verbatim, MC | BS | VVS root): Bharani अन्तक | yama | अन्तक; Krittika वह्नि | dahana | वह्नि; Rohini धातृ | kamalaja | धातृ; Mrigashira शशभृत् | śaśi | निशिप; Ardra रुद्र | śūlabhṛt | रुद्र; Pushya ईज्य | jīva | अङ्गिरा; Ashlesha उरग | phaṇi | वाताशाः; P.Phalguni भग | yoni | भग; Hasta रवि | dinakṛt | रवि; Swati समीर | pavana | समीर; Vishakha शक्राग्नी | śakrāgni | इन्द्राग्नी; Jyeshtha इन्द्र | śakra | सुरप; Mula निरृति | nirṛti | कोणेश्वर; P.Ashadha क्षीराणि | toyaṃ | शम्बरं; Abhijit विधि | brahmā | —; Shravana गोविन्द | hari | विष्णु; Shatabhisha तोयप | varuṇa | उदप; P.Bhadra अजचरण | ajapāda | अजचरण.'),
 dict(kind='no_member_difference',detail='No two texts assign a different deity to the same nakshatra; the differences are wording and the Abhijit entry only.')]
# ---------- (a) the 22 MC clean-text decodings
def row(n):return ROWS[NAK.index(n)]
A=[]
def a(tok,dec,naks,typ,status,evidence,note=None):
    A.append(dict(token=tok,decoding_in_J12=dec,nakshatra_rows=[row(n)['row'] for n in naks],nakshatra=naks,token_type=typ,status=status,evidence=evidence,note=note))
TBL='T-MC-2.1, T-BS-97.4-5, T-VVS-14.1'
mcsec=[k for k in sec if k.endswith('-MC')]
a('उत्तरात्रय','three Uttaras',['Uttara Phalguni','Uttara Ashadha','Uttara Bhadrapada'],'name + count','confirmed','plain name; rows 12/21/27 in '+TBL+' (अर्यम, विश्वे, अहिर्बुध्न्य)')
a('रोहिण्यो','Rohini',['Rohini'],'name','confirmed','plain name; row 4 (धातृ | kamalaja | धातृ)')
a('स्वाती','Swati',['Swati'],'name','confirmed','plain name; row 15 (समीर | pavana | समीर)')
a('आदित्ये','Punarvasu (Aditi)',['Punarvasu'],'deity','confirmed','row 7: MC "अदिती" (in "रुद्रादितीज्योरगा"), BS "aditi", VVS "अदिति" — same word in all three; VMO gloss and NS 1906 gloss also decode अदिति/आदित्य as पुनर्वसु')
a('श्रुतेस्त्रीणि','Shravana and the next two (Dhanishtha, Shatabhisha)',['Shravana','Dhanishtha','Shatabhisha'],'name + count','confirmed','rows 23–25 follow one another in every table (गोविन्द वसु तोयप | hari vasur varuṇaḥ | विष्णु वसु उदप); Abhijit (row 22) comes before Shravana, so "the next two" is unaffected')
a('पूर्वात्रयं','three Purvas',['Purva Phalguni','Purva Ashadha','Purva Bhadrapada'],'name + count','confirmed','plain name; rows 11/20/26')
a('याम्य','Bharani (Yama)',['Bharani'],'deity','confirmed','row 2: BS "yama" (same deity word); MC and VVS root say "अन्तक"; VVS gloss "अन्तक (यम)"')
a('मघे','Magha',['Magha'],'name','confirmed','plain name; row 10 (पितरः)')
a('विशाखा','Vishakha',['Vishakha'],'name','confirmed','plain name; row 16 (शक्राग्नी | śakrāgni | इन्द्राग्नी)')
a('आग्नेयभे','Krittika (Agni)',['Krittika'],'deity (adjective of Agni)','confirmed','row 3: MC "वह्नि", BS "dahana", VVS root "वह्नि", VVS gloss "अग्नि" — Agni by synonym; VVS vol.1 p.203 (Kashyapa quotation, pass7c transcription) uses "अग्निभे" under the head "कृत्तिका नक्षत्र में विहित कृत्य"',note='"Agni" also appears in row 16 (शक्राग्नी / इन्द्राग्नी, Vishakha), but only as part of the Indra–Agni pair')
a('हस्त','Hasta',['Hasta'],'name','confirmed','plain name; row 13 (रवि | dinakṛt | रवि)')
a('अश्वि','Ashvini',['Ashvini'],'name abbreviation / deity','confirmed','row 1: BS "aśvi" (same word); MC/VVS "नासत्य"')
a('पुष्य','Pushya',['Pushya'],'name','confirmed','plain name; row 8 (ईज्य | jīva | अङ्गिरा)')
a('अभिजितः','Abhijit (NOT_STATED member)',['Abhijit'],'name','confirmed','row 22: MC 2.1 itself lists a 28th lord "विधि" between "विश्वे" and "गोविन्द", so MC counts Abhijit among the asterisms; none of the tables gives its span',note='J12 keeps Abhijit out of nakshatra.name; the tables do not decide that; it stays a J-13 question')
a('मृग','Mrigashira',['Mrigashira'],'name abbreviation','confirmed','row 5 (शशभृत् | śaśi | निशिप); NS 1906 gloss "मृगशिर"')
a('अन्त्य','Revati (last)',['Revati'],'ordinal','confirmed','row 28 is last in every table (पूषा | pūṣā | पूषा); VMO gloss and NS 1906 gloss decode अन्त्य/अंत्य as रेवती')
a('चित्रा','Chitra',['Chitra'],'name','confirmed','plain name; row 14 (त्वष्टा)')
a('मित्रर्क्षं','Anuradha (Mitra)',['Anuradha'],'deity','confirmed','row 17: "मित्र" | "mitra" | "मित्र" — same word in all three; NS 1906 gloss decodes मित्र as अनुराधा')
a('मूल','Mula',['Mula'],'name','confirmed','plain name; row 19')
a('इन्द्र','Jyeshtha (Indra)',['Jyeshtha'],'deity','confirmed','row 18: MC "इन्द्र" (same word), BS "śakra", VVS root "सुरप", VVS gloss "इन्द्र"; VMO gloss decodes Shripati\'s "इन्द्र" as ज्येष्ठा; NS 1906 gloss decodes "इंद्र" as ज्येष्ठा',note='do not confuse with row 16 Vishakha (Indra–Agni pair)')
a('आर्द्रा','Ardra',['Ardra'],'name','confirmed','plain name; row 6 (रुद्र)')
a('अहिभं','Ashlesha (Ahi)',['Ashlesha'],'deity (serpent)','confirmed','row 9: MC "उरग", BS "phaṇi", VVS root "वाताशाः", VVS gloss "सर्प" — serpent words, none of them "अहि"; the token itself is decoded in the NS 1906 gloss ("मूलेंद्राह्यार्द्रभं" → "मूल ज्येष्ठा आश्लेषा आर्द्रा")',note='"अहि" must not be read as row 27 अहिर्बुध्न्य (Uttara Bhadrapada); MC 2.8 groups it with मूल/इन्द्र/आर्द्रा')
mc_dec=[(k,t) for k in mcsec for n,t in sec[k]['lines']]
if len(A)!=22 or len(mc_dec)!=22:ERR.append('MC decoding count %d/%d'%(len(A),len(mc_dec)))
for x,(k,t) in zip(A,mc_dec):
    if not t.startswith(x['token']):ERR.append('MC decoding order '+t)
    x['j12_definition']=k;x['j12_line_text']=t
# ---------- (b) OCR-damaged readings
NSQ=dict(page='Narada Samhita 1906 printed p.74 (sources/pass3/Narada_source_pdfpage84.pdf; render sources/pass7d/narada1906_pdf84_p74.png)',parallel='VVS vol.1 printed p.211 Narada quotation (ना.सं. ६, ३३-३४) (vasishtha1.pdf pdf 239)')
B=[]
def b(defid,tok,ocr,printed,status,note=None,lc=TR):
    Q_=Q(printed,lc,'TRANSCRIBED',NSQ['page'] if '-NS' in defid else '')
    B.append(dict(definition=defid,group=defid.split('-')[-1],token=tok,ocr_in_J12_quote=ocr,page_reading=printed,status=status,note=note,local_copy=lc))
b('DEF-STAR-DHRUVA-NS','रोहिणी','रोदिण्युत्तराभं','स्थिरं रोहिण्युत्तराभं','confirmed','gloss: "रोहिणी तीनों उत्तरा ये स्थिर संज्ञक"')
b('DEF-STAR-DHRUVA-NS','उत्तराभं','रोदिण्युत्तराभं','रोहिण्युत्तराभं','confirmed','gloss "तीनों उत्तरा"')
b('DEF-STAR-KSHIPRA-NS','सूर्य','सूयाशिपुष्यभम्‌','सूर्याश्विपुष्यभम्','confirmed','gloss: "हस्त, अश्विनी, पुष्य ये क्षिप्रसंज्ञक"')
b('DEF-STAR-KSHIPRA-NS','अश्वि','सूयाशिपुष्यभम्‌','सूर्याश्विपुष्यभम्','confirmed')
b('DEF-STAR-KSHIPRA-NS','पुष्य','सूयाशिपुष्यभम्‌','सूर्याश्विपुष्यभम्','confirmed')
b('DEF-STAR-MISHRA-NS','द्विदैवत्यं','द्रदवत्य','साधारणं द्विदैवत्यं वह्निभं','confirmed','DIFFERENCE recorded: the Hindi gloss on the same page reads "विशाखा, भरणी, कृत्तिका ये साधारण-संज्ञक नक्षत्र हैं" — it adds भरणी, which the Sanskrit does not name here (the Sanskrit puts अन्तक/Bharani in ugra)')
b('DEF-STAR-MISHRA-NS','वह्निभं','वह्विमं','वह्निभं चरसंज्ञितम्','confirmed')
b('DEF-STAR-CHARA-NS','वसु','वसादित्य…','वस्वादित्यंबुपस्वातिविष्णुभं','confirmed','gloss: "धनिष्ठा, पुनर्वसु,शतभिषा, स्वाती, श्रवण ये नक्षत्र चरसंज्ञक"; the gloss confirms that "चरसंज्ञितम्" (end of v.33) heads this list')
b('DEF-STAR-CHARA-NS','आदित्य','वसादित्य…','वस्वादित्यंबुपस्वातिविष्णुभं','confirmed')
b('DEF-STAR-CHARA-NS','अम्बुप','…षुपस्वाति…','वस्वादित्यंबुपस्वातिविष्णुभं','confirmed — J12 note corrected','J12 says "legible in the parallel witness"; it is also legible on the 1906 page itself, printed "…दित्यंबुप…" (anusvara for म्); the VVS parallel prints "वस्वादित्यम्वुपस्वाति…"')
b('DEF-STAR-CHARA-NS','स्वाति','…पस्वाति…','वस्वादित्यंबुपस्वातिविष्णुभं','confirmed')
b('DEF-STAR-CHARA-NS','विष्णुभं','षिष्णुभं','वस्वादित्यंबुपस्वातिविष्णुभं','confirmed')
b('DEF-STAR-MRIDU-NS','चित्रा','पि्रात्य…','चित्रांत्यमित्रशशिभमुग्रं','confirmed','gloss: "चित्रा रेवती, अनुराधा मृगशिर ये मृदुसंज्ञक"')
b('DEF-STAR-MRIDU-NS','अन्त्य','पि्रात्य…','चित्रांत्यमित्रशशिभमुग्रं','confirmed')
b('DEF-STAR-MRIDU-NS','मित्र','मिव्र…','चित्रांत्यमित्रशशिभमुग्रं','confirmed')
b('DEF-STAR-MRIDU-NS','शशिभ','…शशिभशुप्रं','चित्रांत्यमित्रशशिभमुग्रं','confirmed','the OCR "शशिभशुप्रं" is "शशिभमुग्रं" (शशिभम् + उग्रं): the next word is the group name उग्रं')
b('DEF-STAR-UGRA-NS','पूर्वा','पवोमघांतकम्‌','पूर्वामघांतकम्','confirmed','the Hindi gloss on p.74 does not list the ugra stars (it goes from मृदु straight to तीक्ष्ण); the Sanskrit is clear')
b('DEF-STAR-UGRA-NS','मघा','पवोमघांतकम्‌','पूर्वामघांतकम्','confirmed')
b('DEF-STAR-UGRA-NS','अन्तक','पवोमघांतकम्‌','पूर्वामघांतकम्','confirmed','printed "अंतक"; VVS parallel "पूर्वामघान्तकम्"')
b('DEF-STAR-TIKSHNA-NS','मूल','मरलेदह्याद्रेभं','मूलेंद्राह्यार्द्रभं तीक्ष्णं','confirmed','gloss: "मूल ज्येष्ठा आश्लेषा आर्द्रा ये तीक्ष्णसंज्ञक"; verse number printed "३४" (OCR "३")')
b('DEF-STAR-TIKSHNA-NS','इन्द्र','मरलेदह्याद्रेभं','मूलेंद्राह्यार्द्रभं','confirmed')
b('DEF-STAR-TIKSHNA-NS','अहि','मरलेदह्याद्रेभं','मूलेंद्राह्यार्द्रभं','confirmed','gloss decodes it as आश्लेषा')
b('DEF-STAR-TIKSHNA-NS','आर्द्रा','मरलेदह्याद्रेभं','मूलेंद्राह्यार्द्रभं','confirmed')
VQ={'DHRUVA':('रोदिण्युत्तरात्रयं पस्थिरम्‌','रोहिण्युत्तरात्रयं स्थिरम्।'),'TIKSHNA':('आदरश्ूखन्येष्ठा छेषा दारुणानि!','आर्द्रामूलज्येष्ठाश्लेषा दारुणानि।'),'KSHIPRA':('अभ्विनीरस्तपुष्याणि क्षिभाणि','अश्विनीहस्तपुष्याणि क्षिप्राणि'),
    'MISHRA':('छृत्तिक्राविशासे साधारणे','कृत्तिकाविशाखे साधारणे'),'UGRA':('पूर्वात्रयपघामरण्यः उग्राणि','पूर्वात्रयमघाभरण्यः उग्राणि'),'MRIDU':('मगचित्ररेवयरुराषाः मृदूनि','मृगचित्रारेवत्यनुराधाः मृदूनि'),
    'CHARA':('श्रवरणस््रातीक्षततारकापनिषएायुनव्सवश्वराणि','श्रवणस्वातीशततारकाधनिष्ठापुनर्वसवश्चराणि')}
for g,(o,p) in VQ.items():
    tok=[t for n,t in sec['DEF-STAR-%s-VMO'%g]['lines']][0]
    B.append(dict(definition='DEF-STAR-%s-VMO'%g,group='VMO',token=tok,ocr_in_J12_quote=o,page_reading=p,status='confirmed',
      note='page image leaf 126 = printed 246 (sources/pass7d/vmo2_leaf0126_p246.jpg; low resolution, names legible)',local_copy=TR));Q(p,TR,'TRANSCRIBED','VMO p.246')
VMR='नृयोषिदभिधाश्चरस्थिरचरोभयाख्याः क्रमात्।।१७';VMC1='अपि च मेषाद्यास्त्रयस्त्रयः क्रमात् चतुरावृत्त्या चरस्थिरो-';VMC2='अत्र चरग्रहणं चरस्थिरौ द्वावेव प्रकृती इति प्रदर्शनाय।';VMC3='तथाहि—उभयस्तूभयात्मकः । तस्य पूर्वमर्धं स्थिरमन्यच्चरम् ।'
for q in [VMR,VMC1,VMC2,VMC3,'मेषादयस्सर्वे नरयोषित्संज्ञाः क्रमात् षडावृत्त्या भवन्ति । विषमाः पुंसंज्ञाः ।']:Q(q,TR,'TRANSCRIBED','VM')
VMdefs=[k for k in sec if k.endswith('-VM')]
B.append(dict(definition=', '.join(VMdefs),group='VM 1.17',token='root reading "चरस्थिरचरोभया" (J12 note: "extra चर")',ocr_in_J12_quote='नृयोषिदभिधाश्चरस्थिरचरोभयाख्या : कमात्‌ ।॥१७',page_reading=VMR,
  status='corrected (the reading is confirmed; the J12 note that the second चर is an OCR error is wrong)',
  note='The page image (leaf 58 = printed 28) prints "चरस्थिरचरोभयाख्याः". The line is metrically complete pṛthvī only with these syllables, and the Muhurtadipika on p.29 explains the second चर: "'+VMC2+' '+VMC3+'" The decoding itself (male/female alternate; chara/sthira/ubhaya in a 3-cycle from Aries) is confirmed by the same commentary: "मेषादयस्सर्वे नरयोषित्संज्ञाः क्रमात् षडावृत्त्या भवन्ति । विषमाः पुंसंज्ञाः ।" and "'+VMC1+'भयाख्या भवन्ति". New point for the Rule Architect: the commentary says an ubhaya sign is sthira in its first half and chara in the second.',
  local_copy=TR,applies_to_definitions=VMdefs))
Q('सुरसचिवाश्विनिहस्तताराः स्युः क्षिप्रसांज्ञितास्ताश्च।',TR,'TRANSCRIBED','VVS p.211')
B.append(dict(definition='DEF-STAR-KSHIPRA-VVS',group='VVS',token='सुरसचिव (OCR सुरसयिव)',ocr_in_J12_quote='सुरसयिवाश्चिनिहस्तताराः',page_reading='सुरसचिवाश्विनिहस्तताराः स्युः क्षिप्रसांज्ञितास्ताश्च।',status='confirmed',
  note='VVS vol.1 printed p.211 (pdf 239). सुरसचिव (minister of the gods) = Brihaspati; the VVS lord table (14.1, p.201) has "अङ्गिरा" for Pushya, glossed "अंगिरा (बृहस्पति)"; the Hindi gloss on p.211 reads "पुष्य, अश्विनी, हस्त और अभिजित्" (Abhijit only in the gloss, as J12 says)',local_copy=TR))
# NP side note (not in scope)
NPN='Not in scope, for the Rule Architect: DEF-STAR-CHARA-NP / UGRA-NP stay READING_UNCERTAIN (Narada Purana is a different text). The Narada Samhita page has "वस्वादित्यंबुपस्वाति" and "पूर्वामघांतकम्", which suggests GRETIL "vasvadityaṃvupuṣyāṇi" is a corruption of an ambupa-svāti compound; this does not settle the Purana reading.'
grp={};[grp.setdefault(x['group'],[]).append(x['status'].split(' ')[0]) for x in B]
counts=dict(clean_text_decodings_checked=len(A),clean_confirmed=sum(x['status']=='confirmed' for x in A),clean_corrected=sum(x['status']=='corrected' for x in A),clean_uncertain=sum(x['status']=='still_uncertain' for x in A),
  ocr_items_checked=len(B),ocr_confirmed=sum(x['status'].startswith('confirmed') for x in B),ocr_corrected=sum(x['status'].startswith('corrected') for x in B),ocr_still_uncertain=sum(x['status'].startswith('still') for x in B),
  ocr_items_by_group={g:len(v) for g,v in grp.items()},j12_notes_corrected=sum('corrected' in x['status'] for x in B),deity_tables=len(TABLES),text_differences=len(DIFFS))
UNITS=('The brief counts 21 OCR-damaged readings. The J12 file lists, for these four sources: Narada Samhita 1906, 23 decoded tokens in 7 definitions (20 written "token -> nakshatra" and 3 bare names: चित्रा, मूल, आर्द्रा); Viramitrodaya gloss, 7 group readings; Vidyamadhaviya 1.17, one root reading shared by 5 definitions; VVS सुरसचिव, 1. '
  '20 arrowed NS tokens + सुरसचिव = 21, which may be the brief\'s count; all 32 items were checked so none is missed.')
out=dict(revision='pass7d',timestamp=STAMP,j12_file=J12,j12_file_sha256=hashlib.sha256((P/J12).read_bytes()).hexdigest(),architecture_edited=False,
  counts=counts,count_units_note=UNITS,deity_tables=TABLES,deity_table_rows=ROWS,table_segmentation_note=TABLE_SEGMENTATION_NOTE,text_differences=DIFFS,
  clean_text_decodings=A,ocr_damaged_readings=B,narada_purana_side_note=NPN,errors=ERR)
(P/'j12_verification_pass7d.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
# ---------- md
M=['# J12 verification — pass7d','%s. Read-only check of `%s` (sha256 %s). Nothing in architecture/ was edited.'%(STAMP,J12,out['j12_file_sha256'][:16]),'## Counts','```json',json.dumps(counts,ensure_ascii=False,indent=1),'```',UNITS,
   '## (a) Deity-to-nakshatra tables stated in corpus texts']
for t in TABLES:
    M+=['### %s — %s'%(t['id'],t['work']),'['+t['quote_kind']+'] '+t['locator'],'```',t['quote'],'```']
    if t.get('gloss'):M+=['Gloss ['+t['gloss']['quote_kind']+'], '+t['gloss']['locator']+':','```',t['gloss']['quote'],'```']
    if t.get('note'):M+=[t['note']]
M+=['### Lords by nakshatra (Interp. segmentation of the verbatim lines)',TABLE_SEGMENTATION_NOTE,'|#|Nakshatra|MC 2.1|BS 97.4–5|VVS 14.1 root|VVS gloss|','|---|---|---|---|---|---|']+['|%d|%s|%s|%s|%s|%s|'%(r['row'],r['nakshatra'],r['MC'],r['BS'],r['VVS_root'],r['VVS_gloss']) for r in ROWS]
M+=['### Differences between the texts (verbatim)']+['- **'+d['kind']+'**: '+d['detail'] for d in DIFFS]
M+=['### The 22 MC clean-text decodings','|Token|J12 decoding|Type|Status|Evidence|','|---|---|---|---|---|']+['|%s|%s|%s|%s|%s%s|'%(x['token'],x['decoding_in_J12'],x['token_type'],x['status'],x['evidence'],(' — '+x['note']) if x['note'] else '') for x in A]
M+=['## (b) OCR-damaged readings against page images','|Definition|Token|OCR in J12 quote|Page reading|Status|Note|','|---|---|---|---|---|---|']+['|%s|%s|%s|%s|%s|%s|'%(x['definition'],x['token'],x['ocr_in_J12_quote'],x['page_reading'],x['status'],x['note'] or '') for x in B]
M+=['## Side note',NPN,'## Errors',json.dumps(ERR,ensure_ascii=False)]
(P/'j12_verification_pass7d.md').write_text('\n\n'.join(M)+'\n')
print(json.dumps(dict(counts=counts,errors=ERR),ensure_ascii=False,indent=1))
