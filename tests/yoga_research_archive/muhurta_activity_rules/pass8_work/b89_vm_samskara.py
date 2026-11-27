"""B89: Vidyamadhaviya vol. II ch.6 (samskaras) and the upanayana/vidyarambha sections; records from the DLI djvu OCR (all W)."""
import add8
B='B89_vm_samskara';W='Vidyamadhaviya (Vidyamadhava)';LC='sources/pass7/ia_texts/in.ernet.dli.2015.485552__djvu.txt'
META=dict(source_work=W,source_class='jyotisha',text_type='electional_treatise',edition='DLI scan 2015.485552, vol. II (ch.6-10), IA date 1925, with Muhurtadipika; djvu OCR text',url='https://archive.org/details/in.ernet.dli.2015.485552',witness='djvu OCR; quotes are verbatim OCR strings',source_set='extended_list')
T=open(LC).read().split('\n')
def L(q):
    h=[i+1 for i,l in enumerate(T) if q in l];assert len(h)==1,(q,h);return h[0]
def r(a,f,q,cv,pol,interp,tag='direct_activity',basis=None,layer='Muhurtadipika (Vishnusarman)',**k):
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=LC,source_activity_pair_support=tag,basis=basis or 'activity named in the root verse or commentary',citation='Vidyamadhaviya vol.II %s (djvu OCR line %d)'%(cv,L(q)),cv=cv,polarity=pol,interp=interp+' OCR-level reading, not checked against the page image (W).',commentary_layer=layer);d.update(k);return d
C='contextual_activity'
R=[
 r('garbhadhana','day_count','न स्युः । पराः पञ्चम्याद्याः अआषोडशाद्राद्श','ch.6 niṣeka comm.','prescribe','VM comm. (niṣeka): the first four nights of the ṛtu are not for niṣeka. The nights from the 5th to the 16th are approved, and the even nights (6th, 8th, 10th, ...) are best.',context_quote='रात्रयः स्रीणां'),
 r('pumsavana','nakshatra','कुयत्पुंसवने रमारमणभे पुष्येऽपि वा सद्रहे','ch.6 puṃsavana verse','prescribe','VM (puṃsavana): perform puṃsavana in Śravaṇa (the star of Ramāramaṇa, Viṣṇu) or in Puṣya, with benefics strong.',layer=None,context_quote='अथ पुंसवनम्‌.'),
 r('jatakarma','event_relative_day','जातकमं तु कर्ैम्यं पितृपूजनपूर्वकम्‌','ch.6 jātakarma comm.','prescribe','VM comm., quoting Nārada: jātakarma at the moment of birth, or after the birth impurity (sūtaka), preceded by worship of the ancestors.',context_quote='तस्मिन्‌ जन्ममुहूतं वा सूतकान्तेऽपि वा रिशो'),
 r('namkarana','nakshatra','श्रवणादित्यमे्े च स्वातीमगक्षिरास्तया','ch.6 nāmakaraṇa comm.','prescribe','VM (nāmakaraṇa): naming in the Uttarās, Revatī, Hasta, Mūla, Puṣya, Śravaṇa, Punarvasu (āditya), Svāti and Mṛgaśiras (the star list is OCR-damaged).',context_quote='अशथ नामकरणम्‌,'),
 r('nishkramana','event_relative_day','इति । चतुर्थे मासि ब।लस्योपनिष्क्रमणो','ch.6 niṣkramaṇa comm.','prescribe','VM comm.: the first outing (upaniṣkramaṇa) of the child in the 4th month.'),
 r('nishkramana','nakshatra','अन्नप्राराननक्षत्रदिवसेदयराशचिषु','ch.6 niṣkramaṇa comm. (quoted verse)','prescribe','VM comm., quoting a verse: niṣkramaṇa in the stars, weekdays and rising signs given for annaprāśana.'),
 r('annaprashana','event_relative_day','मासस्त्नननादितो ऽकंगतिजः प्ष्ठोऽ्टमो वा','ch.6 annaprāśana verse','prescribe','VM (annaprāśana): the 6th or 8th solar month from birth; some take civil (sāvana) months, and the two agree.',layer=None,context_quote='अथ अन्नप्राशनम्‌'),
 r('karnavedha','nakshatra','वस्वकेन्दुचतुष्कपोष्णमुराभिित्राः','ch.6 v.18','prescribe','VM v.18 (karṇavedha): in Dhaniṣṭhā (vasu), Śravaṇa (?), Mṛgaśiras (indu) and the three after it, Revatī (pauṣṇa), Anurādhā (mitra) and others (the list is OCR-damaged).',layer=None,context_quote='अन्नपाशनमुक्ा कणैवेषस्य काटमाह'),
 r('mundan_chudakarana','age','तृतीये पञ्चमेऽव्दै वा स्वकुटाचरपोऽपि वा','ch.6 cūḍākarma (quoted verse)','prescribe','VM, quoting a verse: cūḍā in the 3rd or 5th year from birth, or by family custom.'),
 r('mundan_chudakarana','other_doshas','जन्मत्रये न माङ्गल्यं यावदामौज्जिवन्धनम्‌','ch.6 cūḍākarma comm. (quoted verse)','prohibit','VM comm., quoting a verse: up to the muñja-tying (upanayana), no auspicious rite falls in the birth month, on the birth day or in the birth star (janma-traya). Others allow caula together with upanayana.'),
 r('upanayana','age','सप्तमे बाऽषएटमे वरे बह्यणस्योपनायनम्‌','upanayana-prakaraṇa comm. (Laugākṣi quoted)','prescribe','VM comm., quoting Laugākṣi: upanayana for a brāhmaṇa in the 7th or 8th year; "garbhāṣṭama" is discussed.'),
 r('vidyarambha','sequence','द्वितीयजन्मनः पुवमक्षरान्‌ प्रारभेत सुधीः।','vidyārambha section comm. (Guru quoted)','prescribe','VM comm., quoting Guru (Bṛhaspati): the letters are begun before the second birth (upanayana); the great sciences come after upanayana.',context_quote='अथ विद्यारम्भः.'),
 r('vedarambha','sequence','प्रारभेत तदन्यासत्वनुपततोऽपि','vidyārambha section comm.','prescribe','VM comm.: Veda study is remembered as coming after upanayana, so only an initiated boy begins the Veda; the other sciences may be begun even before initiation.',context_quote='तस्मादुपनीत एव'),
 r('upakarma','masa','मास्यं वा श्रावणमाषतस्य पञ्चाद्या वा श्रवणन','upākarma comm. (gṛhya quoted)','prescribe','VM comm., quoting the gṛhya rule: after the vratas comes upākarma, in Śrāvaṇa (on the full moon or in Śravaṇa), or on the 5th or in Hasta; Bhādrapada is also given.',context_quote='उपनयनव्रनानन्तरं सावित्र्रत उपाकर्म'),
]
add8.add(B,META,R)
