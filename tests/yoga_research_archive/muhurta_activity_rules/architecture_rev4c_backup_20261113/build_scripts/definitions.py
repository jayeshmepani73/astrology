"""REV4C definitions registry. Every class-term definition is taken from a CLASSICAL text witness that is
present in the frozen rev7 source tree (architecture/frozen_rev7/sources). Each witness is located by an
anchor string; the verbatim quote span (the anchor line plus n following lines, exactly as in the file) is
re-read from the frozen file at build time and its sha256 recorded; validate.py re-reads and re-hashes it.
Members are the architecture's reading of the verbatim span (member_decoding lists every token -> member step).
Modern / documentary sources (incl. Hindi bhashatika glosses and translator notes) never supply members.
No textual definition -> the term stays NOT_STATED for that record."""
import json, hashlib
from pathlib import Path
FROZEN = Path(__file__).resolve().parent.parent / 'frozen_rev7'
SRC = FROZEN / 'sources'
MC_FAMILY = ['Muhurta Chintamani', 'Muhurta Chintamani with Piyushadhara and Pitambara', 'Muhurta Chintamani with Pramitakshara commentary']
VARAHA = ['Brhat Samhita (Varahamihira)', 'Brhadyatra (Varahamihira)', 'Vivahapatala (Varahamihira)', 'Yogayatra (Varahamihira)', 'Tikanikayatra (Varahamihira)']
JN = 'jyotirnibandhaofshivarajaranganathashastrivaidyaanandashram85astrology_202003_740_H__nganatha Shastri Vaidya Anand Ashram 85 (Astrology)_djvu.txt'
# ---------------------------------------------------------------- witnesses (verbatim spans)
W = {
 'W-MC-1.4': dict(work='Muhurta Chintamani', same_text_works=MC_FAMILY, author_group='Rama Daivajna (MC)', tradition='jyotisha_muhurta', file='rev6/typed/mc_raw.txt', anchor=':नन्दा च भद्रा च जया च रिक्ता', n=1, citation='MC 1.4 (Sanskrit Wikisource typed witness, frozen rev6/typed/mc_raw.txt)'),
 'W-MC-2.2-8': dict(work='Muhurta Chintamani', same_text_works=MC_FAMILY, author_group='Rama Daivajna (MC)', tradition='jyotisha_muhurta', file='rev6/typed/mc_raw.txt', anchor=':उत्तरात्रयरोहिण्यो भास्करश्च', n=19, citation='MC 2.2-2.8 (Sanskrit Wikisource typed witness)'),
 'W-VVS-tithi': dict(work='Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)', same_text_works=['Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)'], author_group='Vriddha-Vasishtha', tradition='jyotisha_samhita', file='rev2/vasishtha1_djvu.txt', anchor='नन्दा च भद्रा च जया च रिक्ता पूर्णेति सर्वास्तिथयः', n=2, citation='Vriddha-Vasishtha Samhita (Raina ed.) vol.1, tithi chapter v.4 (Sanskrit line only; Hindi gloss not used)'),
 'W-VVS-parva': dict(work='Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)', same_text_works=['Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)'], author_group='Vriddha-Vasishtha', tradition='jyotisha_samhita', file='rev2/vasishtha1_djvu.txt', anchor='चतुर्दश्यष्टमी कृष्णात्वमावस्या च पूर्णिमा', n=2, citation='Vriddha-Vasishtha Samhita (Raina ed.) vol.1 v.19 (Sanskrit only)'),
 'W-VVS-stars': dict(work='Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)', same_text_works=['Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)'], author_group='Vriddha-Vasishtha', tradition='jyotisha_samhita', file='rev2/vasishtha1_djvu.txt', anchor='स्थिरसंज्ञं भयतुष्टयमम्बुजयोन्युत्तरात्रितयम्', n=59, citation='Vriddha-Vasishtha Samhita (Raina ed.) vol.1, nakshatra-svarupa adhyaya vv.29-35 (Sanskrit verse lines only; Hindi gloss and editor parallels not used as members)'),
 'W-NP-1.56.136': dict(work='Narada Purana (Purvabhaga 1.56, jyotisha)', same_text_works=['Narada Purana (Purvabhaga 1.56, jyotisha)'], author_group='Narada Purana', tradition='purana_jyotisha', file='rev5/gretil_txt/sa_nAradapurANa.txt', anchor='nandābhadrājayāriktā pūrṇāḥ syutithayaḥ punaḥ', n=2, citation='Narada Purana 1.56.136 (GRETIL)'),
 'W-NP-1.56.177-179': dict(work='Narada Purana (Purvabhaga 1.56, jyotisha)', same_text_works=['Narada Purana (Purvabhaga 1.56, jyotisha)'], author_group='Narada Purana', tradition='purana_jyotisha', file='rev5/gretil_txt/sa_nAradapurANa.txt', anchor='sthiraṃ rohiṇyuttarākhyaṃ kṣipraṃ', n=8, citation='Narada Purana 1.56.177-179 (GRETIL)'),
 'W-NS-6.33-34': dict(work='Narada Samhita (Jyotisha)', same_text_works=['Narada Samhita (Jyotisha)'], author_group='Narada Samhita', tradition='jyotisha_samhita', file='rev2/narada_djvu.txt', anchor='स्थिरं रोदिण्युत्तराभं कषिप्रं सूयाशिपुष्यभम्', n=14, citation='Narada Samhita (1906 Khemraj) nakshatra chapter vv.33-34 (OCR; Sanskrit lines only)'),
 'W-NS-6.33-34-parallel': dict(work='Narada Samhita (Jyotisha)', same_text_works=['Narada Samhita (Jyotisha)'], author_group='Narada Samhita', tradition='jyotisha_samhita', file='rev2/vasishtha1_djvu.txt', anchor='स्थिरं रोहिण्युत्तराभं क्षिप्रं सूर्याश्चिपुष्पभम्', n=6, citation='Narada Samhita 6.33-34 as quoted (ना.सं. ६, ३३-३४) in the Raina edition of Vriddha-Vasishtha Samhita (second witness; classical verse, editorial parallel placement)'),
 'W-NS-tithi': dict(work='Narada Samhita (Jyotisha)', same_text_works=['Narada Samhita (Jyotisha)'], author_group='Narada Samhita', tradition='jyotisha_samhita', file='rev2/narada_djvu.txt', anchor='तिथीनामपराः संज्ञाः कथ्यन्ते ता यथाक्रप्रात्', n=7, citation='Narada Samhita (1906 Khemraj) tithi chapter v.3 (OCR)'),
 'W-VM-tithi': dict(work='Vidyamadhaviya (Vidyamadhava)', same_text_works=['Vidyamadhaviya (Vidyamadhava)'], author_group='Vidyamadhava', tradition='jyotisha_muhurta', file='rev7/ia_texts/in.ernet.dli.2015.325850__djvu.txt', anchor='नन्दा च भद्रा विजया च रिक्ता', n=2, citation='Vidyamadhaviya 1.38 (DLI 2015.325850, with Muhurtadipika)'),
 'W-VM-1.17': dict(work='Vidyamadhaviya (Vidyamadhava)', same_text_works=['Vidyamadhaviya (Vidyamadhava)'], author_group='Vidyamadhava', tradition='jyotisha_muhurta', file='rev7/ia_texts/in.ernet.dli.2015.325850__djvu.txt', anchor='परे दिनवदखा दिधा अष उदेत्यथाजाद्रयो', n=4, citation='Vidyamadhaviya 1.17 root (DLI 2015.325850)'),
 'W-VM-1.17-comm': dict(work='Vidyamadhaviya (Vidyamadhava)', same_text_works=['Vidyamadhaviya (Vidyamadhava)'], author_group='Vidyamadhava', tradition='jyotisha_muhurta', file='rev7/ia_texts/in.ernet.dli.2015.325850__djvu.txt', anchor='त्सज्ञाः क्रमात्‌ षडावृस्या मवन्ति', n=3, citation='Vidyamadhaviya 1.17, Vishnusharma Muhurtadipika commentary (same printed edition)'),
 'W-JN-Shripati': dict(work='Jyotirnibandha', same_text_works=['Jyotirnibandha'], author_group='Jyotirnibandha (Shivaraja)', tradition='jyotisha_nibandha', file='rev6/ia_texts/' + JN, anchor='्रीपतिः-नन्दा च भद्रा च जया च रिक्ता', n=2, citation='Jyotirnibandha (Anandashrama 85), Shripati quoted (tithi chapter v.7)'),
 'W-VMO-stars': dict(work='Viramitrodaya, Samskara Prakasha (Mitra Mishra)', same_text_works=['Viramitrodaya, Samskara Prakasha (Mitra Mishra)'], author_group='Mitra Mishra', tradition='dharma_nibandha', file='rev6/ia_texts/viramitrodaya__viramitrodaya_02_djvu.txt', anchor='रोदिण्युत्तरात्रयं पस्थिरम्', n=4, citation='Viramitrodaya, Samskara Prakasha (Chowkhamba) — Mitra Mishra prose gloss following the Shripati quotation'),
 'W-BS-98.2': dict(work='Brhat Samhita (Varahamihira)', same_text_works=['Brhat Samhita (Varahamihira)'], author_group='Varahamihira', tradition='jyotisha_samhita', file='rev5/gretil_txt/sa_varAhamihira-bRhatsaMhitA.txt', anchor='98.02cd/ nandā bhadrā vijayā riktā pūrṇā', n=1, citation='Brhat Samhita 98.2cd (GRETIL)'),
 'W-BY-3': dict(work='Brhadyatra (Varahamihira)', same_text_works=['Brhadyatra (Varahamihira)'], author_group='Varahamihira', tradition='jyotisha_yatra', file='rev5/sa_varAhamihira-yogayAtrA-edpingree.txt', anchor='nandā bhadrā vijayāś cātha riktāḥ', n=2, citation='Brhadyatra ch.3 (titiguna), GRETIL Pingree e-text'),
 'W-TY-1.9': dict(work='Tikanikayatra (Varahamihira)', same_text_works=['Tikanikayatra (Varahamihira)'], author_group='Varahamihira', tradition='jyotisha_yatra', file='rev5/gretil_txt/sa_varAhamihira-tikanikayAtra.txt', anchor='nandā bhadrā vijayā riktā pūrṇā ca nāmasadṛśaphalāḥ', n=2, citation='Tikanikayatra 1.9 (GRETIL)'),
 'W-VP-3.11.118': dict(work='Vishnu Purana', same_text_works=['Vishnu Purana'], author_group='Vishnu Purana', tradition='purana', file='rev5/gretil_txt/sa_viSNupurANa.txt', anchor='caturdaśyaṣṭamī caiva tathā mācātha pūrṇimā', n=2, citation='Vishnu Purana 3.11.118 (GRETIL)'),
 'W-MP-parva': dict(work='Muhurta Prakasha (Chaturthi Lal, with Bhashatika)', same_text_works=['Muhurta Prakasha (Chaturthi Lal, with Bhashatika)'], author_group='Muhurta Prakasha', tradition='jyotisha_muhurta', file='rev5/muhurta_prakasha_djvu.txt', anchor='रिक्ता ४।९।१४ षष्ठी', n=2, citation='Muhurta Prakasha (archive.org scan) chudakarana v.44 — Sanskrit verse line with printed numerals'),
}
def _lines(p): return p.read_text(encoding='utf-8').split('\n')
def read_witness(wid):
    w = W[wid]; p = SRC / w['file']; L = _lines(p)
    hits = [i for i, l in enumerate(L) if w['anchor'] in l]
    if len(hits) != 1: raise ValueError('ANCHOR_NOT_UNIQUE:%s:%d' % (wid, len(hits)))
    i = hits[0]; q = '\n'.join(L[i:i + w['n']])
    return {'line_start': i + 1, 'line_end': i + w['n'], 'quote_span': q, 'quote_sha256': hashlib.sha256(q.encode()).hexdigest(), 'file_sha256': hashlib.sha256(p.read_bytes()).hexdigest()}
# ---------------------------------------------------------------- definitions
T15 = list(range(1, 16))
def cyc(k): return [t for t in T15 if t % 5 == k % 5]
TITHI_CLASSES = {'nanda': 1, 'bhadra': 2, 'jaya': 3, 'rikta': 4, 'purna': 5}
D = []
def add(id_, term, kind, wid, members=None, names_in_quote=(), decoding=(), status='USABLE', pred=None, not_stated_members=(), calls=(), note=None):
    D.append(dict(id=id_, term=term, kind=kind, witness=wid, members=members, predicate=pred, not_stated_members=list(not_stated_members), names_in_quote=list(names_in_quote),
                  member_decoding=list(decoding), status=status, judgment_calls=list(calls), note=note))
TITHI_WITS = [('MC', 'W-MC-1.4', 'listed in sequence; no explicit krama word in 1.4 (note 11)'), ('VVS', 'W-VVS-tithi', '"sarvās tithayaḥ kramāt" — all tithis, in order'),
              ('NP', 'W-NP-1.56.136', '"trirāvṛttyā kramāj jñeyā" — in order, three repetitions (explicit cycle)'), ('VM', 'W-VM-tithi', '"saṃjñāḥ kramaśas tithīnām" — names of the tithis in order (vijayā for jayā)'),
              ('JN', 'W-JN-Shripati', 'Shripati quoted: "sarvās tithayaḥ kramāt" (OCR सवोस्तिथयः कमत्सयुः)'), ('BS', 'W-BS-98.2', 'names listed (vijayā); no explicit krama word (note 11)'),
              ('BY', 'W-BY-3', 'names listed (vijayā); no explicit krama word (note 11)'), ('TY', 'W-TY-1.9', 'names listed (vijayā); no explicit krama word (note 11)')]
for tag, wid, how in TITHI_WITS:
    for term, k in TITHI_CLASSES.items():
        nm = [term] if not (term == 'jaya' and tag in ('VM', 'BS', 'BY', 'TY')) else ['vijaya', 'jaya']
        add('DEF-TITHI-%s-%s' % (term.upper(), tag), term, 'tithi', wid, members=cyc(k), names_in_quote=nm + (['riktas'] if term == 'rikta' else []),
            decoding=['position %d in the five-name list -> tithi ordinals %s within each paksha (ordinal 15 = purnima or amavasya by paksha)' % (k, cyc(k)), how],
            calls=['note 11'])
# Narada Samhita tithi: the Sanskrit name line is not legible in the OCR (names survive only in the Hindi tika) -> not usable
for term in TITHI_CLASSES:
    add('DEF-TITHI-%s-NS' % term.upper(), term, 'tithi', 'W-NS-tithi', status='OCR_LACUNA_NAMES_ONLY_IN_MODERN_GLOSS', names_in_quote=[term],
        note='Sanskrit "तिथीनामपराः संज्ञाः ... यथाक्रमात्" and "पर्यायत्वेन विज्ञेया" are legible but the five names are legible only in the Hindi bhashatika (modern gloss: never a definer).')
# Martanda commentary: rikta = 4, 9, 14 stated in words (json page witness handled separately below)
# ---- star classes
MCN = {'dhruva': (['UttaraPhalguni', 'UttaraAshadha', 'UttaraBhadrapada', 'Rohini'], ['उत्तरात्रय -> three Uttaras', 'रोहिण्यो -> Rohini'], ['dhruva', 'sthira', 'fixed']),
       'chara': (['Swati', 'Punarvasu', 'Shravana', 'Dhanishtha', 'Shatabhisha'], ['स्वाती -> Swati', 'आदित्ये -> Punarvasu (Aditi)', 'श्रुतेस्त्रीणि -> Shravana and the next two (Dhanishtha, Shatabhisha)'], ['chara', 'chala', 'cara', 'movable']),
       'ugra': (['PurvaPhalguni', 'PurvaAshadha', 'PurvaBhadrapada', 'Bharani', 'Magha'], ['पूर्वात्रयं -> three Purvas', 'याम्य -> Bharani (Yama)', 'मघे -> Magha'], ['ugra', 'krura']),
       'mishra': (['Vishakha', 'Krittika'], ['विशाखा -> Vishakha', 'आग्नेयभे -> Krittika (Agni)'], ['mishra', 'sadharana']),
       'kshipra': (['Hasta', 'Ashvini', 'Pushya'], ['हस्त -> Hasta', 'अश्वि -> Ashvini', 'पुष्य -> Pushya', 'अभिजितः -> Abhijit (28th star; span not defined in MC; not a nakshatra.name value) -> NOT_STATED member'], ['kshipra', 'laghu']),
       'mridu': (['Mrigashira', 'Revati', 'Chitra', 'Anuradha'], ['मृग -> Mrigashira', 'अन्त्य -> Revati (last)', 'चित्रा -> Chitra', 'मित्रर्क्षं -> Anuradha (Mitra)'], ['mridu']),
       'tikshna': (['Mula', 'Jyeshtha', 'Ardra', 'Ashlesha'], ['मूल -> Mula', 'इन्द्र -> Jyeshtha (Indra)', 'आर्द्रा -> Ardra', 'अहिभं -> Ashlesha (Ahi)'], ['tikshna', 'daruna'])}
for term, (mem, dec, names) in MCN.items():
    add('DEF-STAR-%s-MC' % term.upper(), term, 'nak', 'W-MC-2.2-8', members=mem, names_in_quote=names, decoding=dec, not_stated_members=['Abhijit'] if term == 'kshipra' else [], calls=['note 12'] + (['note 13'] if term == 'kshipra' else []),
        note='MC states the alias pair in the same pada (ध्रुवं स्थिरम्, चरं चलम्, उग्रं क्रूरं, मिश्रं साधारणं, क्षिप्रं लघु, मृदु मैत्रं, तीक्ष्णं दारुण). "maitra" is NOT used as an alias token because "Maitra" also names Anuradha.')
VV = {'dhruva': (MCN['dhruva'][0], ['भचतुष्टयम् अम्बुजयोनि -> Rohini (Brahma)', 'उत्तरात्रितयम् -> three Uttaras'], ['sthira', 'fixed']),
      'tikshna': (MCN['tikshna'][0], ['पुरन्दर -> Jyeshtha', 'कोणप -> Mula (Nirriti)', 'शिव -> Ardra (Rudra)', 'सर्प -> Ashlesha'], ['daruna']),
      'ugra': (MCN['ugra'][0], ['पूर्वत्रितयं -> three Purvas', 'पैतृभ -> Magha (Pitris)', 'याम्यम् -> Bharani'], ['ugra']),
      'kshipra': (MCN['kshipra'][0], ['सुरसचिव (OCR सुरसयिव) -> Pushya (Brihaspati)', 'अश्विनि -> Ashvini', 'हस्त -> Hasta', 'Abhijit appears only in the Hindi gloss (modern; not used)'], ['kshipra']),
      'mridu': (MCN['mridu'][0], ['अन्त्य -> Revati', 'त्वाष्ट्र -> Chitra (Tvashtri)', 'सौम्य -> Mrigashira (Soma)', 'मित्रर्क्ष -> Anuradha'], ['mridu']),
      'mishra': (MCN['mishra'][0], ['श्वसनसखं -> Krittika (Agni, friend of the wind)', 'इन्द्राग्निभं -> Vishakha'], ['mishra']),
      'chara': (MCN['chara'][0], ['अदिति -> Punarvasu', 'श्रुतिभात्रितयं -> Shravana, Dhanishtha, Shatabhisha', 'पञ्चम मरुद्भं -> Swati (Vayu)'], ['chara'])}
for term, (mem, dec, names) in VV.items():
    add('DEF-STAR-%s-VVS' % term.upper(), term, 'nak', 'W-VVS-stars', members=mem, names_in_quote=names, decoding=dec, calls=['note 12'])
NPN = {'dhruva': (MCN['dhruva'][0], ['rohiṇī -> Rohini', 'uttarākhyaṃ -> the stars named Uttara (three)'], ['sthira', 'fixed'], 'USABLE'),
       'kshipra': (MCN['kshipra'][0], ['sūra(ya) -> Hasta (Savitri/Surya)', 'aśvi -> Ashvini', 'puṣya -> Pushya'], ['kshipra'], 'USABLE'),
       'mishra': (MCN['mishra'][0], ['dvidaivatyaṃ -> Vishakha', 'vahnibhaṃ -> Krittika'], ['sadharana'], 'USABLE'),
       'mridu': (MCN['mridu'][0], ['indu -> Mrigashira', 'mitra -> Anuradha', 'citrā -> Chitra', 'antya -> Revati'], ['mridu'], 'USABLE'),
       'tikshna': (MCN['tikshna'][0], ['mūla -> Mula', 'ārdrā -> Ardra', 'ahi -> Ashlesha', 'indra -> Jyeshtha'], ['tikshna'], 'USABLE'),
       'chara': (None, ['"vasvadityaṃvupuṣyāṇi" — e-text reading corrupt (puṣya would duplicate kṣipra; ambupa/svāti not legible)'], ['chara'], 'READING_UNCERTAIN'),
       'ugra': (None, ['"pūrvāmaghātrikam" vs Narada Samhita "पूर्वामघान्तकम्" — Bharani (antaka) present or absent cannot be read'], ['ugra'], 'READING_UNCERTAIN')}
for term, (mem, dec, names, stt) in NPN.items():
    add('DEF-STAR-%s-NP' % term.upper(), term, 'nak', 'W-NP-1.56.177-179', members=mem, names_in_quote=names, decoding=dec, status=stt, calls=['note 12'])
NSN = {'dhruva': (MCN['dhruva'][0], ['रोहिणी -> Rohini', 'उत्तराभं -> Uttara stars (three)'], ['sthira', 'fixed'], []),
       'kshipra': (MCN['kshipra'][0], ['सूर्य -> Hasta', 'अश्वि -> Ashvini', 'पुष्य -> Pushya'], ['kshipra'], []),
       'mishra': (MCN['mishra'][0], ['द्विदैवत्यं -> Vishakha', 'वह्निभं -> Krittika'], ['sadharana'], []),
       'chara': (MCN['chara'][0], ['वसु -> Dhanishtha', 'आदित्य -> Punarvasu', 'अम्बुप -> Shatabhisha (Varuna; legible in the parallel witness)', 'स्वाति -> Swati', 'विष्णुभं -> Shravana'], ['chara'], ['note 14']),
       'mridu': (MCN['mridu'][0], ['चित्रा', 'अन्त्य -> Revati', 'मित्र -> Anuradha', 'शशिभ -> Mrigashira'], ['mridu'], ['note 14']),
       'ugra': (MCN['ugra'][0], ['पूर्वा -> three Purvas', 'मघा -> Magha', 'अन्तक -> Bharani (Yama)'], ['ugra'], ['note 14']),
       'tikshna': (MCN['tikshna'][0], ['मूल', 'इन्द्र -> Jyeshtha', 'अहि -> Ashlesha', 'आर्द्रा'], ['tikshna'], [])}
for term, (mem, dec, names, cl) in NSN.items():
    add('DEF-STAR-%s-NS' % term.upper(), term, 'nak', 'W-NS-6.33-34', members=mem, names_in_quote=names, decoding=dec + ['second witness: W-NS-6.33-34-parallel'], calls=['note 12'] + cl)
VMO = {'dhruva': ['रोदिण्युत्तरात्रयं -> Rohini + three Uttaras'], 'tikshna': ['आर्द्रा मूल ज्येष्ठा (आ)श्लेषा -> दारुणानि'], 'kshipra': ['अश्विनी हस्त पुष्य -> क्षिप्राणि'], 'mishra': ['कृत्तिका विशाखे -> साधारणे'],
       'ugra': ['पूर्वात्रय मघा भरण्यः -> उग्राणि'], 'mridu': ['मृग चित्रा रेवती अनुराधाः -> मृदूनि'], 'chara': ['श्रवण स्वाती शततारका धनिष्ठा पुनर्वसवः -> चराणि']}
VMON = {'dhruva': ['sthira', 'fixed'], 'tikshna': ['daruna'], 'kshipra': ['kshipra'], 'mishra': ['sadharana'], 'ugra': ['ugra'], 'mridu': ['mridu'], 'chara': ['chara']}
for term, dec in VMO.items():
    add('DEF-STAR-%s-VMO' % term.upper(), term, 'nak', 'W-VMO-stars', members=MCN[term][0], names_in_quote=VMON[term], decoding=dec + ['OCR-garbled prose read token by token'], calls=['note 12'])
# ---- sign classes (Vidyamadhaviya 1.17; members by "kramāt" from Aries, commentary states the 3- and 2-cycles)
SG = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
for term, mem, names in [('chara_sign', SG[0::3], ['movable', 'moveable', 'chara', 'cara']), ('sthira_sign', SG[1::3], ['fixed', 'sthira']), ('ubhaya_sign', SG[2::3], ['dual', 'common', 'ubhaya', 'dvisvabhava']),
                         ('male_sign', SG[0::2], ['male', 'odd']), ('female_sign', SG[1::2], ['female', 'even'])]:
    add('DEF-SIGN-%s-VM' % term.upper(), term, 'sign', 'W-VM-1.17', members=mem, names_in_quote=names,
        decoding=['root: "अथ अजाद् (from Aries) ... नृयोषिद्-अभिधाः चर-स्थिर-उभय-आख्याः क्रमात्"', 'commentary W-VM-1.17-comm: male/female by a 2-cycle (विषमाः पुंसंज्ञाः), chara/sthira/ubhaya by a 3-cycle from Aries (चतुरावृत्त्या)'], calls=['note 12'],
        note='Root OCR reads चरस्थिरचरोभया (extra चर); the commentary on the same page states the 3-cycle explicitly.')
# ---- parva (conflicting classical definitions -> selectable variants)
def m(f, v): return {'op': 'MEMBER', 'field': f, 'values': v}
SANK = m('day.is_surya_sankranti', [True])
add('DEF-PARVA-VVS', 'parva', 'tithi', 'W-VVS-parva', names_in_quote=['parva', 'parvan'], pred={'op': 'ANY', 'args': [{'op': 'ALL', 'args': [m('paksha', ['Krishna']), m('tithi.ordinal', [8, 14])]}, m('tithi.is_amavasya', [True]), m('tithi.is_purnima', [True]), SANK]},
    decoding=['चतुर्दशी अष्टमी कृष्णा -> Krishna 14 and Krishna 8', 'अमावस्या', 'पूर्णिमा', 'सङ्क्रान्तिर्दिनपस्य -> day of the Sun\'s sankranti'], calls=['note 12'])
add('DEF-PARVA-VP', 'parva', 'tithi', 'W-VP-3.11.118', names_in_quote=['parva', 'parvan'], pred={'op': 'ANY', 'args': [m('tithi.ordinal', [8, 14]), m('tithi.is_amavasya', [True]), m('tithi.is_purnima', [True]), SANK]},
    decoding=['caturdaśī aṣṭamī (no paksha restriction) -> 8 and 14 of both pakshas', 'amā(vāsyā)', 'pūrṇimā', 'ravi-saṃkrānti'], calls=['note 12'])
add('DEF-PARVA-MP', 'parva', 'tithi', 'W-MP-parva', names_in_quote=['parva', 'parvan'], pred={'op': 'ANY', 'args': [m('tithi.is_amavasya', [True]), m('tithi.is_purnima', [True])]},
    decoding=['पर्वाणि १५।३० -> 15th (purnima) and 30th (amavasya)'], calls=['note 12'], note='numerals printed inside the verse line; whether they are authorial or editorial is not determinable from the scan text')
JSON_W = {'W-MM-comm-rikta': dict(work='Muhurta Martanda (Narayana)', same_text_works=['Muhurta Martanda (Narayana)'], author_group='Muhurta Martanda', tradition='jyotisha_muhurta', file='rev2/martanda_pages_ocr.json', page=11, substring='रित्ताचतुर्थीन वसी चतुद्रयः', citation='Muhurta Martanda, Martandavallabha commentary (archive.org martanda pdf p.11 OCR)')}
add('DEF-TITHI-RIKTA-MM', 'rikta', 'tithi', 'W-MM-comm-rikta', members=[4, 9, 14], names_in_quote=['rikta'], decoding=['रिक्ता चतुर्थी नवमी चतुर्दश्यः (OCR रित्ताचतुर्थीन वसी चतुद्रयः) -> 4, 9, 14'], calls=[],
    note='definition is in the Martandavallabha commentary layer of the same printed edition -> scope same_tradition for root records')
def read_json_witness(wid):
    w = JSON_W[wid]; p = SRC / w['file']; pages = json.loads(p.read_text())
    pg = next(x for x in pages if x['pdf_page'] == w['page']); t = pg['text']
    if t.count(w['substring']) < 1: raise ValueError('SUBSTRING_NOT_FOUND:' + wid)
    return {'pdf_page': w['page'], 'quote_span': w['substring'], 'quote_sha256': hashlib.sha256(w['substring'].encode()).hexdigest(), 'file_sha256': hashlib.sha256(p.read_bytes()).hexdigest()}
def witness_info(wid):
    if wid in W: return dict(W[wid], **read_witness(wid), witness_id=wid)
    return dict(JSON_W[wid], **read_json_witness(wid), witness_id=wid)
ALL_W = sorted(W) + sorted(JSON_W)

# ---------------------------------------------------------------- resolution
TOKENS = {'tithi': {'nanda': 'nanda', 'jaya': 'jaya', 'vijaya': 'jaya', 'rikta': 'rikta', 'riktas': 'rikta', 'purna': 'purna', 'parva': 'parva', 'parvan': 'parva', 'parvas': 'parva', 'parvans': 'parva'},
          'nak': {'dhruva': 'dhruva', 'sthira': 'dhruva', 'fixed': 'dhruva', 'chara': 'chara', 'chala': 'chara', 'cara': 'chara', 'movable': 'chara', 'ugra': 'ugra', 'krura': 'ugra',
                  'mishra': 'mishra', 'sadharana': 'mishra', 'kshipra': 'kshipra', 'laghu': 'kshipra', 'mridu': 'mridu', 'tikshna': 'tikshna', 'daruna': 'tikshna'},
          'sign': {'movable': 'chara_sign', 'moveable': 'chara_sign', 'chara': 'chara_sign', 'cara': 'chara_sign', 'fixed': 'sthira_sign', 'sthira': 'sthira_sign', 'dual': 'ubhaya_sign',
                   'common': 'ubhaya_sign', 'ubhaya': 'ubhaya_sign', 'dvisvabhava': 'ubhaya_sign', 'male': 'male_sign', 'female': 'female_sign'}}
FIELD = {'tithi': 'tithi.ordinal', 'nak': 'nakshatra.name', 'sign': 'lagna.sign'}
USABLE = 'USABLE'
WORK_OF = {d['id']: (W.get(d['witness']) or JSON_W[d['witness']]) for d in D}
DEF_LAYER = {'DEF-TITHI-RIKTA-MM': 'commentary'}
def frag(d, field):
    if d['predicate']: return d['predicate']
    base = {'op': 'MEMBER', 'field': field, 'values': list(d['members'])}
    if d['not_stated_members']:
        return {'op': 'ANY', 'args': [base] + [{'op': 'NOT_STATED', 'term': x, 'reason': 'DEFINITION_MEMBER_SPAN_NOT_STATED:%s lists %s; its span is not defined and it is not a nakshatra.name value' % (d['id'], x)} for x in d['not_stated_members']]}
    return base
def sig(d, field): return json.dumps(frag(d, field), sort_keys=True)
def resolve(token, kind, work, layer, author_group=None, modern=False, field=None):
    """Return a resolution dict for one class token in one record. Never invents members."""
    field = field or FIELD[kind]; term = TOKENS[kind][token]
    out = {'token': token, 'term': term, 'kind': kind}
    if modern:
        return dict(out, status='NOT_STATED', reason='MODERN_RECORD_TERMS_NOT_RESOLVED', scope=None, definition_ids=[])
    cands = [d for d in D if d['term'] == term and d['kind'] == kind]
    same = [d for d in cands if work in WORK_OF[d['id']]['same_text_works']]
    same_ok = [d for d in same if d['status'] == USABLE]
    def pack(ds, scope, why):
        groups = {}
        for d in ds: groups.setdefault(sig(d, field), []).append(d)
        # alias check: token must be a name the defining quote itself uses; otherwise the alias equation comes from another text
        alias = [d['id'] for d in ds if token not in d['names_in_quote']]
        alias_basis = sorted(x['id'] for x in D if x['term'] == term and x['kind'] == kind and x['status'] == USABLE and token in x['names_in_quote']) if alias else []
        sc = scope
        if alias and len(alias) == len(ds): sc = 'cross_source'
        r = dict(out, status='RESOLVED', scope=sc, scope_before_alias=scope, scope_basis=why, definition_ids=sorted(d['id'] for d in ds), alias_basis=alias_basis if alias else [],
                 traditions=sorted({WORK_OF[d['id']]['tradition'] for d in ds}), citations=sorted({WORK_OF[d['id']]['citation'] for d in ds}))
        if alias and not alias_basis: return dict(out, status='NOT_STATED', reason='ALIAS_NOT_STATED_IN_ANY_CLASSICAL_DEFINITION', scope=None, definition_ids=[d['id'] for d in ds])
        if len(groups) == 1: r['predicate'] = frag(ds[0], field); r['variants'] = None
        else:
            r['predicate'] = None
            r['variants'] = {'%s=%s' % (term, '+'.join(sorted(x['id'].split('-')[-1] for x in g))): frag(g[0], field) for g in groups.values()}
            r['conflict'] = True
        return r
    if same_ok:
        lay = [d for d in same_ok if DEF_LAYER.get(d['id'], 'root') == layer or DEF_LAYER.get(d['id'], 'root') == 'root']
        if lay: return pack(lay, 'same_text', 'definition stated in the record\'s own work')
        return pack(same_ok, 'same_tradition', 'definition stated in the commentary layer of the same printed work')
    if same:
        return dict(out, status='NOT_STATED', reason='SAME_TEXT_DEFINITION_NOT_LEGIBLE:' + ','.join(d['id'] + '(' + d['status'] + ')' for d in same), scope=None, definition_ids=[d['id'] for d in same])
    if author_group:
        trad = [d for d in cands if d['status'] == USABLE and WORK_OF[d['id']]['author_group'] == author_group]
        if trad: return pack(trad, 'same_tradition', 'definition stated in another work of the same author (%s)' % author_group)
    cross = [d for d in cands if d['status'] == USABLE]
    if cross: return pack(cross, 'cross_source', 'no same-text or same-author definition; cited classical definitions from other works')
    return dict(out, status='NOT_STATED', reason='NO_CLASSICAL_DEFINITION_IN_CORPUS', scope=None, definition_ids=[])
def author_group_of(work):
    for w in list(W.values()) + list(JSON_W.values()):
        if work in w['same_text_works'] and w['author_group'] == 'Varahamihira': return 'Varahamihira'
    return 'Varahamihira' if work in VARAHA else None
