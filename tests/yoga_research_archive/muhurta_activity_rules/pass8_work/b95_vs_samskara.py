"""B95: Vasishtha Samhita (Vrddha-Vasishtha), saṃskāra chapters 26-30, ch.14 kṣaura, ch.40 pratiṣṭhā, ch.44 vastra; records from the IA djvu OCR (all W)."""
import add8
B='B95_vs_samskara';W='Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)';LC='sources/pass8/vs/vs_djvu.txt'
META=dict(source_work=W,source_class='jyotisha',text_type='jyotisha samhita (muhurta chapters)',edition='Gangavishnu Shrikrishnadas, Lakshmi Venkateshwar Steam Press, Kalyan-Bombay (year not read); IA scan zvcn-vasishtha-samhita-vasishtha, djvu OCR text',url='https://archive.org/details/zvcn-vasishtha-samhita-vasishtha',witness='djvu OCR; quotes are verbatim OCR strings',source_set='extended_list')
T=open(LC).read().split('\n')
def L(q):
    h=[i+1 for i,l in enumerate(T) if q in l];assert len(h)==1,(q,h);return h[0]
def r(a,f,q,cv,pol,interp,tag='direct_activity',basis='activity named in the verse',**k):
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=LC,source_activity_pair_support=tag,basis=basis,citation='Vasishtha Samhita %s (djvu OCR line %d)'%(cv,L(q)),cv=cv,polarity=pol,interp=interp+' OCR-level reading, not checked against the page image (W).');d.update(k);return d
R=[
 r('jatakarma','event_relative_day','यस्मिन्सुइुते जनितः कुमारस्तस्मिन्विधेयं खळु जातकम','26.1','prescribe','VS 26.1: jātakarma is done in the very muhūrta in which the boy is born.'),
 r('namkarana','event_relative_day','बिनिगतेवाऽप्यथ सूतकेऽपि तस्मिन्दिने तस्य च नामधेयम्‌','26.1','prescribe','VS 26.1: the naming is done on the day the birth impurity (sūtaka) has passed.'),
 r('jatakarma','ayana','अतीतकाय्योण्यसिलानि तानि कायाणि सोम्यायनगे दिनेशे','26.3','prescribe','VS 26.3: rites whose time has passed are done when the Sun is in uttarāyaṇa and Venus and Jupiter are visible, on a day sound in all five limbs of the pañcāṅga.'),
 r('namkarana','nakshatra','मेत्रधुवलिप्रचरेषु भेषु चारिक्तपर्वाण्यदिनेषु कार्यम्‌','26.4','prescribe','VS 26.4: jātakarma (when delayed) and the naming in the soft, fixed, light and movable stars, on days without riktā or parva tithis, on benefic days and in benefic lagnas.'),
 r('samavartana','sequence','कुयोत्समावत्तेनकर्म पश्चाद्रोदानतः पाणिनिपीडनात्प्राकू','30.1','prescribe','VS 30.1: after studying the Vedas and their sciences, with the teacher\'s leave, perform samāvartana after godāna and before marriage.'),
 r('samavartana','ayana','सोम्यायने नि्मळयोः सुरेज्यदेत्यज्ययोव्यान्नि वलक्षपक्षे','30.2','prescribe','VS 30.2: in uttarāyaṇa, with Jupiter and Venus clear (not set), in the bright fortnight, leaving out riktā, kṣaya tithis and the 8th, and the vaināśika and other bad stars.'),
 r('samavartana','nakshatra','कराद्पिंचर्वदितिद्वयाश्चिविण्णुअये व्युत्तरपातभेषु','30.3','prescribe','VS 30.3: the snātaka rite in the five from Hasta, Punarvasu-2, Aśvinī, the Śravaṇa triad, the Uttarās, Revatī and Mṛgaśiras, on benefic days.'),
 r('keshanta','sequence','कुयोत्समावत्तेनकर्म पश्चाद्रोदानतः पाणिनिपीडनात्प्राकू','30.1','prescribe','VS 30.1: godāna (keśānta) comes before samāvartana, and both before marriage. Godāna is taken as keśānta (Interp.).',tag='contextual_activity',basis='godāna named as the rite before samāvartana'),
 r('shaving','scope','महीभृता पंचमपंचमेऽहि क्षोरं च च कार्य हितमुक्तभेषु','14.66','prescribe','VS 14.66: a king shaves every fifth day, in the stars given for it; if none is available, at the rising of such a star.'),
 r('shaving','time_of_day','क्षोरं न कुयात्खलु चात्मनश्च श्रियाभिलाषी न कदाचिदेव','14.67','prohibit','VS 14.67: one who wants prosperity never shaves on a journey or in battle, after eating, at night or at twilight.'),
 r('shaving','apavada','आधानकाले निखिळाधराणां क्षोरं विधेयं खळु निन्दितक्ष','14.68','exempt','VS 14.68: at the command of a brāhmaṇa or a king, on release from bonds, in death impurity, and at the ādhāna (fire-setting), shaving is done even in a blamed star.'),
 r('shaving','yoga','चोलोपनयनं क्षोरं त्रह्मयोगे प्रकारयेत्‌','15.37','prescribe','VS 15.37: caula, upanayana and shaving in the Brahma yoga.'),
 r('bhoomi_pujan_shilanyas','other_doshas','गृहनिमोणसुदधिस्नानं चोलं सुतस्य च','28.5','prohibit','VS 28.5: the husband of a pregnant woman should not build a house, bathe in the sea, hold his son\'s caula, go on pilgrimage or shave.',tag='contextual_activity',basis='gṛha-nirmāṇa in a list',context_quote='तीर्थयात्रा न स्वइमश्च न कुर्याद्रभिणीपातेः'),
 r('idol_pratishtha','guru_shukra_asta','सोम्यायने देवगुरो च शुक्रे संहऱ्यमाने यदि वारकाणाम्‌','40.1','prescribe','VS 40.1: the pratiṣṭhā of Śiva, Viṣṇu and the other gods in uttarāyaṇa, with Jupiter and Venus visible.',context_quote='अथ प्रतिष्ठां कथयामि सम्यक्िवस्य'),
 r('idol_pratishtha','masa','मासे तपस्ये तपसि प्रतिष्ठा धनायुरारोग्यकरी च कतुः','40.2-3','prescribe','VS 40.2-3: pratiṣṭhā in Phālguna and Māgha gives wealth, life and health. Caitra brings illness and fear; Jyeṣṭha and Vaiśākha bring sons and wealth; the four from Āṣāḍha bring loss of wife and children; the later months bring death or suffering (OCR, W).'),
 r('idol_pratishtha','paksha','वलश्षपक्षः शुभदः समस्तः सदेव तत्राद्यदिनं विहाय','40.4','prescribe','VS 40.4: the whole bright fortnight is good, except its first day.'),
 r('new_clothes','nakshatra','नववस्रभृतः कमशो भवाति फळं दख्नधिष्ण्यतो नियतम्‌','44.2','prescribe','VS 44.2: the results of wearing new clothes go star by star from Aśvinī; the weekday results follow.',context_quote='अथ वस्रपारिधानाध्यायः'),
]
add8.add(B,META,R)
