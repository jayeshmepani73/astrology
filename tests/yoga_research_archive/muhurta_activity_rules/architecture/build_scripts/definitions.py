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
FROZEN7D = Path(__file__).resolve().parent.parent / 'frozen_rev7d'
import decodings as DEC
SW_GLOSS = 'include_synonym_gloss_decodings'; SW_XREAD = 'include_cross_source_readings'; SW_XSRC = 'include_cross_source_definitions'
from fractions import Fraction
# RULESPEC-1.0.1 (note 18, relayed by J): a 30-degree sign is used only because a corpus text states it (SIGN_LENGTH_BASIS, pinned by quote and sha256).
SIGN_LENGTH = {'numerator': '30', 'denominator': '1'}
SIGN_LENGTH_BASIS = {'statement': 'राशिभागास्त्रिंशत् ३० — "the bhagas (degrees) of a rashi are thirty" (Martandavallabha, Narayana\'s commentary on Muhurta Martanda, dvadashamsha explanation: 30 / 12 = 2 1/2)',
    'witnesses': ['W-MM-comm-rashi30', 'W-MM-comm-rashi30-kh1904', 'W-MM-comm-rashi30-ia2021', 'W-MM-comm-hora15-ia2021', 'W-VVS-6.95'],
    'primary_witness': 'W-MM-comm-rashi30',
    'corroboration': ['W-MM-comm-hora15-ia2021: hora = first 15 bhagas / other 15 bhagas of the sign (प्रथमपंचदशभागेषु … अपरपंचदशभागेषु)',
                      'W-VVS-6.95: Vriddha-Vasishtha Samhita shadvarga v.95 "त्रंशदभागं [OCR for त्रिंशद्भागं] लग्नमितं तदर्द्धतुलिता तु होराख्या" (lagna = 30 bhagas; hora = its half)'],
    'reading_status': 'OCR witnesses (no REV7D page check); the numeral ३० is legible in all three Martandavallabha copies; independent primary verification = 0',
    'scope': 'cross_source (the Vidyamadhaviya split states only "half"; the sign length comes from other works) -> decides only while include_cross_source_definitions=true',
    'not_used': ['Kalaprakashika translator\'s Introduction ("each sign is 30 degrees") — modern editorial prose', 'Hindi bhashatika glosses (Muhurta Prakasha, Narada Samhita, Piyushadhara "एक राशि में तीस अंश होते हैं") — modern glosses',
                 'MC 6.41 trimshamsha portions 5+5+8+7+5 — sum implied, not stated']}
_HALF = Fraction(int(SIGN_LENGTH['numerator']), int(SIGN_LENGTH['denominator'])) / 2
DUAL_SIGN_HALF = {'numerator': str(_HALF.numerator), 'denominator': str(_HALF.denominator)}   # note 18: half (अर्ध) of the stated 30-bhaga sign = 15/1 exact
DEGREE_FIELD = {'lagna.sign': 'lagna.degree_in_sign'}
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
TR7D = 'rev7d/transcriptions_rev7d.txt'
# RULESPEC-1.0.1 (note 18): corpus statements that a rashi is 30 bhagas (sign length for the Vidyamadhaviya dual-sign split)
W.update({
 'W-MM-comm-rashi30-kh1904': dict(work='Muhurta Martanda (Narayana)', same_text_works=['Muhurta Martanda (Narayana)'], author_group='Muhurta Martanda', tradition='jyotisha_muhurta', file='rev6/ia_texts/gxdx-muhurta-martanda-with-martandavallabha-and-martand__Hindi Jyotisha Mumbai 1904 - Khemraj Shrikrishnadas_djvu.txt', anchor='तयथा राशिभागाखिशत्‌ ३०', n=1, citation='Muhurta Martanda with Martandavallabha, Khemraj Shrikrishnadas, Mumbai 1904 (archive.org gxdx…, djvu OCR) — Martandavallabha on the dvadashamsha: "राशिभागास्त्रिंशत् ३०" (OCR राशिभागाखिशत्‌ ३०)'),
 'W-MM-comm-rashi30-ia2021': dict(work='Muhurta Martanda (Narayana)', same_text_works=['Muhurta Martanda (Narayana)'], author_group='Muhurta Martanda', tradition='jyotisha_muhurta', file='rev6/ia_texts/muhurta-martanda_202112__Muhurta Martanda_djvu.txt', anchor='राशिभागास्त्रिशत ३०', n=1, citation='Muhurta Martanda with Martandavallabha (archive.org muhurta-martanda_202112, edition not identified; tesseract OCR) — "राशिभागास्त्रिंशत् ३०" (OCR राशिभागास्त्रिशत ३०)'),
 'W-MM-comm-hora15-ia2021': dict(work='Muhurta Martanda (Narayana)', same_text_works=['Muhurta Martanda (Narayana)'], author_group='Muhurta Martanda', tradition='jyotisha_muhurta', file='rev6/ia_texts/muhurta-martanda_202112__Muhurta Martanda_djvu.txt', anchor='नोहेरिक्रमेणभवत: । प्रथमपंचदशभागेषु', n=3, citation='Muhurta Martanda with Martandavallabha (archive.org muhurta-martanda_202112) — hora: first 15 bhagas / other 15 bhagas of a sign'),
 'W-VVS-6.95': dict(work='Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)', same_text_works=['Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)'], author_group='Vriddha-Vasishtha', tradition='jyotisha_samhita', file='rev2/vasishtha1_djvu.txt', anchor='त्रंशदभागं लग्नमितं', n=2, citation='Vriddha-Vasishtha Samhita (Raina ed.) vol.1, shadvarga v.95 (pdf p.351; djvu OCR; Sanskrit lines only, Hindi gloss not used)'),
})
# REV7D page transcriptions (frozen_rev7d/sources): the readings REV7D confirmed on the page images
W.update({
 'W-NS-6.33-34-p7d': dict(tree='frozen_rev7d', work='Narada Samhita (Jyotisha)', same_text_works=['Narada Samhita (Jyotisha)'], author_group='Narada Samhita', tradition='jyotisha_samhita', file=TR7D, anchor='स्थिरं रोहिण्युत्तराभं क्षिप्रं सूर्याश्विपुष्यभम् ॥', n=7, citation='Narada Samhita 1906 (Khemraj) printed p.74 (pdf 84) vv.33-34 with Hindi gloss — REV7D page transcription (page image sources/rev7d/narada1906_pdf84_p74.png)'),
 'W-VMO-246-p7d': dict(tree='frozen_rev7d', work='Viramitrodaya, Samskara Prakasha (Mitra Mishra)', same_text_works=['Viramitrodaya, Samskara Prakasha (Mitra Mishra)'], author_group='Mitra Mishra', tradition='dharma_nibandha', file=TR7D, anchor='रोहिण्युत्तरात्रयं स्थिरम्।', n=4, citation='Viramitrodaya vol.2 printed p.246 (leaf 126), Mitra Mishra prose gloss — REV7D page transcription (sources/rev7d/vmo2_leaf0126_p246.jpg)'),
 'W-VVS-211-p7d': dict(tree='frozen_rev7d', work='Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)', same_text_works=['Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)'], author_group='Vriddha-Vasishtha', tradition='jyotisha_samhita', file=TR7D, anchor='सुरसचिवाश्विनिहस्तताराः', n=1, citation='Vriddha-Vasishtha Samhita (Raina) vol.1 v.32, printed p.211 (pdf 239) — REV7D page transcription'),
 'W-VM-1.17-p7d': dict(tree='frozen_rev7d', work='Vidyamadhaviya (Vidyamadhava)', same_text_works=['Vidyamadhaviya (Vidyamadhava)'], author_group='Vidyamadhava', tradition='jyotisha_muhurta', file=TR7D, anchor='धनुःप्रथमकर्कटौ', n=4, citation='Vidyamadhaviya 1.17 root, DLI 2015.325850 leaf 58 = printed 28 — REV7D page transcription (reading "चरस्थिरचरोभयाख्याः" confirmed on the page)'),
 'W-VM-1.17-comm-p7d': dict(tree='frozen_rev7d', work='Vidyamadhaviya (Vidyamadhava)', same_text_works=['Vidyamadhaviya (Vidyamadhava)'], author_group='Vidyamadhava', tradition='jyotisha_muhurta', file=TR7D, anchor='मेषादयस्सर्वे नरयोषित्संज्ञाः', n=6, citation='Vidyamadhaviya 1.17, Vishnusharma Muhurtadipika commentary, leaf 59 = printed 29 — REV7D page transcription'),
})
def _lines(p): return p.read_text(encoding='utf-8').split('\n')
def _src(w): return (FROZEN7D if w.get('tree') == 'frozen_rev7d' else FROZEN) / 'sources'
def read_witness(wid):
    w = W[wid]; p = _src(w) / w['file']; L = _lines(p)
    hits = [i for i, l in enumerate(L) if w['anchor'] in l]
    if len(hits) != 1: raise ValueError('ANCHOR_NOT_UNIQUE:%s:%d' % (wid, len(hits)))
    i = hits[0]; q = '\n'.join(L[i:i + w['n']])
    return {'line_start': i + 1, 'line_end': i + w['n'], 'quote_span': q, 'quote_sha256': hashlib.sha256(q.encode()).hexdigest(), 'file_sha256': hashlib.sha256(p.read_bytes()).hexdigest()}
# ---------------------------------------------------------------- definitions
T15 = list(range(1, 16))
def cyc(k): return [t for t in T15 if t % 5 == k % 5]
TITHI_CLASSES = {'nanda': 1, 'bhadra': 2, 'jaya': 3, 'rikta': 4, 'purna': 5}
D = []
def add(id_, term, kind, wid, members=None, names_in_quote=(), decoding=(), status='USABLE', pred=None, not_stated_members=(), calls=(), note=None, **extra):
    D.append(dict(id=id_, term=term, kind=kind, witness=wid, members=members, predicate=pred, not_stated_members=list(not_stated_members), names_in_quote=list(names_in_quote),
                  member_decoding=list(decoding), status=status, judgment_calls=list(calls), note=note, tokens=None, reading_witness=None, decoding_basis=None, layer=extra.pop('layer', 'root'), decoding_complete=True, **extra))
def add_tok(id_, term, wid, names, status='USABLE', calls=('note 12',), note=None, reading_witness=None, decoding_basis=None, extra_decoding=()):
    """Star-class definition built from its REV7D-cited token decodings (decodings.TOK)."""
    def _dec(t):
        if t['reading'] not in DEC.READING_OK: return 'NO:OCR_READING_NOT_CONFIRMED_BY_REV7D'
        if t['decoding_kind'] in DEC.DECIDING: return 'YES'
        if t['decoding_kind'] == 'synonym_gloss': return 'SWITCH:include_synonym_gloss_decodings'
        return 'NO:' + t['decoding_kind'].upper()
    toks = [dict(t, deciding=_dec(t)) for t in DEC.TOK[id_]]
    sure = [];  gloss = []; ns_generic = []; ns_specific = []
    for t in toks:
        k = t['decoding_kind']
        if t['reading'] not in DEC.READING_OK: ns_generic.append(t)   # note 12 (relayed by J): an OCR token REV7D did not confirm never decides
        elif k in DEC.DECIDING: sure += [x for x in t['members'] if x not in sure]
        elif k == 'synonym_gloss': gloss.append(t)
        elif k == 'gloss_only_member': ns_specific.append(t)
        else: ns_generic.append(t)
    dec = ['%s -> %s [%s%s]' % (t['token'], '+'.join(t['members']) or 'NOT_STATED', t['decoding_kind'], (' rows %s, tables %s' % (t['rows'], ','.join(t['tables']))) if t['rows'] else (' tables ' + ','.join(t['tables']) if t['tables'] else '')) for t in toks]
    add(id_, term, 'nak', wid, members=sure, names_in_quote=names, decoding=dec + list(extra_decoding), status=status, calls=list(calls), note=note,
        not_stated_members=['Abhijit'] if any(t['decoding_kind'] == 'not_stated_member' for t in toks) else [])
    d = D[-1]; d['tokens'] = toks; d['reading_witness'] = reading_witness; d['decoding_basis'] = decoding_basis
    d['gloss_tokens'] = gloss; d['undecoded_tokens'] = [t for t in ns_generic if t['decoding_kind'] != 'not_stated_member']; d['gloss_only_members'] = ns_specific
    d['decoding_complete'] = not gloss and not d['undecoded_tokens'] and not ns_specific and decoding_basis is None and not d['not_stated_members']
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
MC_NOTE = 'MC states the alias pair in the same pada (ध्रुवं स्थिरम्, चरं चलम्, उग्रं क्रूरं, मिश्रं साधारणं, क्षिप्रं लघु, मृदु मैत्रं, तीक्ष्णं दारुण). "maitra" is NOT used as an alias token because "Maitra" also names Anuradha. REV7D: the 22 token decodings are confirmed against MC 2.1, BS 97.4-5 and VVS 14.1 (j12_verification_rev7d.json); each cites its table rows.'
MCNAMES = {'dhruva': ['dhruva', 'sthira', 'fixed'], 'chara': ['chara', 'chala', 'cara', 'movable'], 'ugra': ['ugra', 'krura'], 'mishra': ['mishra', 'sadharana'], 'kshipra': ['kshipra', 'laghu'], 'mridu': ['mridu'], 'tikshna': ['tikshna', 'daruna']}
for term, names in MCNAMES.items():
    add_tok('DEF-STAR-%s-MC' % term.upper(), term, 'W-MC-2.2-8', names, calls=['note 12'] + (['note 13'] if term == 'kshipra' else []), note=MC_NOTE)
VVNAMES = {'dhruva': ['sthira', 'fixed'], 'tikshna': ['daruna'], 'ugra': ['ugra'], 'kshipra': ['kshipra'], 'mridu': ['mridu'], 'mishra': ['mishra'], 'chara': ['chara']}
for term, names in VVNAMES.items():
    add_tok('DEF-STAR-%s-VVS' % term.upper(), term, 'W-VVS-stars', names, calls=['note 12', 'note 16'], reading_witness='W-VVS-211-p7d' if term == 'kshipra' else None,
            note='djvu OCR witness; Abhijit appears only in the Hindi gloss of v.32 (modern; not used). REV7D confirmed v.32 on the page (सुरसचिव) only; every other token of this OCR witness was not confirmed by REV7D and is non-deciding (note 12, relayed by J), whatever its decoding.')
NPNAMES = {'dhruva': (['sthira', 'fixed'], 'USABLE'), 'kshipra': (['kshipra'], 'USABLE'), 'mishra': (['sadharana'], 'USABLE'), 'mridu': (['mridu'], 'USABLE'), 'tikshna': (['tikshna'], 'USABLE')}
for term, (names, stt) in NPNAMES.items():
    add_tok('DEF-STAR-%s-NP' % term.upper(), term, 'W-NP-1.56.177-179', names, status=stt, calls=['note 12', 'note 16'])
add('DEF-STAR-CHARA-NP', 'chara', 'nak', 'W-NP-1.56.177-179', members=None, names_in_quote=['chara'], status='READING_UNCERTAIN', calls=['note 12'],
    decoding=['"vasvadityaṃvupuṣyāṇi" — e-text reading corrupt (puṣya would duplicate kṣipra; ambupa/svāti not legible). note 12 (relayed by J, REV7D): stays READING_UNCERTAIN, non-deciding.'])
add('DEF-STAR-UGRA-NP', 'ugra', 'nak', 'W-NP-1.56.177-179', members=None, names_in_quote=['ugra'], status='READING_UNCERTAIN', calls=['note 12'],
    decoding=['"pūrvāmaghātrikam" vs Narada Samhita "पूर्वामघान्तकम्" — Bharani (antaka) present or absent cannot be read. note 12 (relayed by J, REV7D): stays READING_UNCERTAIN, non-deciding.'])
NSNAMES = {'dhruva': (['sthira', 'fixed'], []), 'kshipra': (['kshipra'], []), 'mishra': (['sadharana'], []), 'chara': (['chara'], ['note 14']), 'mridu': (['mridu'], ['note 14']), 'ugra': (['ugra'], ['note 14']), 'tikshna': (['tikshna'], [])}
J14_BASIS = {'kind': 'cross_source_reading', 'switch': SW_XREAD, 'citations': ['W-NP-1.56.177-179 (Narada Purana 1.56.177-179: label after each list structure)', 'W-NS-6.33-34-parallel (clean parallel copy, ना.सं. ६, ३३-३४, Raina VVS vol.1 p.211)'],
             'statement': 'note 14 (relayed by J, REV7D): the NS 6.33-34 class labels (chara/mridu/ugra) are aligned to their star lists using the NP structure and the clean parallel copy; deciding only while include_cross_source_readings=true.'}
for term, (names, cl) in NSNAMES.items():
    add_tok('DEF-STAR-%s-NS' % term.upper(), term, 'W-NS-6.33-34', names, calls=['note 12'] + cl, reading_witness='W-NS-6.33-34-p7d', decoding_basis=J14_BASIS if 'note 14' in cl else None,
            extra_decoding=['REV7D page reading (W-NS-6.33-34-p7d) confirms every token (23 OCR items); second witness: W-NS-6.33-34-parallel'],
            note=('REV7D: अम्बुप is legible on the 1906 page itself ("…दित्यंबुप…", anusvara for म्) and in the VVS parallel ("वस्वादित्यम्वुपस्वाति…").' if term == 'chara' else None))
for term, names in [('dhruva', ['sthira', 'fixed']), ('tikshna', ['daruna']), ('kshipra', ['kshipra']), ('mishra', ['sadharana']), ('ugra', ['ugra']), ('mridu', ['mridu']), ('chara', ['chara'])]:
    add_tok('DEF-STAR-%s-VMO' % term.upper(), term, 'W-VMO-stars', names, calls=['note 12'], reading_witness='W-VMO-246-p7d',
            extra_decoding=['OCR-garbled prose; REV7D confirmed the group reading on the page (W-VMO-246-p7d)'])
# ---- sign classes (Vidyamadhaviya 1.17; members by "kramāt" from Aries, commentary states the 3- and 2-cycles)
SG = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
for term, mem, names in [('chara_sign', SG[0::3], ['movable', 'moveable', 'chara', 'cara']), ('sthira_sign', SG[1::3], ['fixed', 'sthira']), ('ubhaya_sign', SG[2::3], ['dual', 'common', 'ubhaya', 'dvisvabhava']),
                         ('male_sign', SG[0::2], ['male', 'odd']), ('female_sign', SG[1::2], ['female', 'even'])]:
    add('DEF-SIGN-%s-VM' % term.upper(), term, 'sign', 'W-VM-1.17', members=mem, names_in_quote=names,
        decoding=['root: "अथ अजाद् (from Aries) ... नृयोषिद्-अभिधाः चर-स्थिर-उभय-आख्याः क्रमात्"', 'commentary W-VM-1.17-comm: male/female by a 2-cycle (विषमाः पुंसंज्ञाः), chara/sthira/ubhaya by a 3-cycle from Aries (चतुरावृत्त्या)'], calls=['note 12'],
        note='REV7D (page image leaf 58 = printed 28): the root prints "चरस्थिरचरोभयाख्याः" — the second चर is in the print (metrically required), not an OCR error; the Muhurtadipika on p.29 explains it ("अत्र चरग्रहणं चरस्थिरौ द्वावेव प्रकृती इति प्रदर्शनाय") and states the 3-cycle explicitly ("मेषाद्यास्त्रयस्त्रयः क्रमात् चतुरावृत्त्या चरस्थिरोभयाख्या भवन्ति"). Reading confirmed by REV7D (corrected J12 note).')
    D[-1]['reading_witness'] = 'W-VM-1.17-p7d'
# ---- REV7D: Muhurtadipika split of the dual signs (same printed work, commentary layer): first half fixed, the rest movable
SPLIT_QUOTE = 'तथाहि—उभयस्तूभयात्मकः । तस्य पूर्वमर्धं स्थिरमन्यच्चरम् ।'
for term, base, half in [('sthira_sign', SG[1::3], 'FIRST'), ('chara_sign', SG[0::3], 'SECOND')]:
    add('DEF-SIGN-%s-VM-SPLIT' % term.upper(), term, 'sign', 'W-VM-1.17-comm-p7d', members=base, names_in_quote=(['fixed', 'sthira'] if term == 'sthira_sign' else ['movable', 'moveable', 'chara', 'cara']),
        decoding=['Muhurtadipika on VM 1.17: "अत्र चरग्रहणं चरस्थिरौ द्वावेव प्रकृती इति प्रदर्शनाय। तथाहि—उभयस्तूभयात्मकः । तस्य पूर्वमर्धं स्थिरमन्यच्चरम् । तथा च–स्थिरवत्प्रथमेऽर्धे स्यात् न परे चरराशिवत् सर्वम् ॥"',
                  'members: the %s signs %s (3-cycle, same commentary) plus the %s half of each dual sign (Gemini, Virgo, Sagittarius, Pisces)' % ('fixed' if half == 'FIRST' else 'movable', base, 'first' if half == 'FIRST' else 'second'),
                  'boundary: half of the sign = degree_in_sign 15 (exact 30/2 = 15/1, note 18); sign length 30 bhagas from the Martandavallabha (W-MM-comm-rashi30 etc., cross_source, behind include_cross_source_definitions; RULESPEC-1.0.1); the point 15 itself is NOT_STATED (the text gives no endpoint convention)'],
        calls=['note 12', 'note 18'], layer='commentary', split=dict(dual_signs=SG[2::3], half=half, boundary=DUAL_SIGN_HALF, boundary_point='NOT_STATED', quote=SPLIT_QUOTE, sign_length=SIGN_LENGTH, sign_length_basis=list(SIGN_LENGTH_BASIS['witnesses']), sign_length_scope='cross_source', sign_length_switch=SW_XSRC),
        note='REV7D item: same-source definition (Vidyamadhaviya printed edition, Muhurtadipika layer) kept as a selectable DEFINITION_VARIANT against the root 3-cycle; ubhaya_sign is unchanged (the dual sign stays "उभयात्मक").')
    D[-1]['reading_witness'] = 'W-VM-1.17-comm-p7d'
# ---- RULESPEC-1.0.2 (relayed by J, 18:50 IST): sign-to-category table built from the corpus only (see SIGN_CATEGORY_TABLE)
PD_FILE = 'rev2/piyushadhara_djvu.txt'; PD_WORK = 'Muhurta Chintamani with Piyushadhara and Pitambara'
def _pdw(anchor, n, cit): return dict(work=PD_WORK, same_text_works=MC_FAMILY, author_group='Rama Daivajna (MC)', tradition='jyotisha_muhurta', file=PD_FILE, anchor=anchor, n=n, citation='Muhurta Chintamani with Piyushadhara (Govinda) and Pitambara, archive.org djvu OCR (frozen rev2/piyushadhara_djvu.txt) — ' + cit)
W.update({
 'W-JN-signclass': dict(work='Jyotirnibandha', same_text_works=['Jyotirnibandha'], author_group='Jyotirnibandha (Shivaraja)', tradition='jyotisha_nibandha', file='rev6/ia_texts/' + JN, anchor='योतिष्यकाशे-चरस्थिरद्विस्वभावा मेषाद्या', n=1,
                        citation='Jyotirnibandha (Anandashram 85), lagna section v.26, quoting Jyotishprakasha: "चरस्थिरद्विस्वभावा मेषाद्या राशयः क्रमात्" (OCR "योतिष्यकाशे-चरस्थिरद्विस्वभावा मेषाद्या रायः क्रमात्‌")'),
 'W-PD-chara-lagna': _pdw('चरलग्नानि मेषककतुरामकराः', 1, 'commentary on MC 13 (griha pravesha): "चरलग्नानि मेषकर्कतुलामकराः उपलक्षणत्वात्तदंशा अपि" (OCR "मेषककतुरामकराः")'),
 'W-PD-others': _pdw('इति । अन्यानि स्थिराणि द्विस्वभावानि च', 1, 'same passage, a few lines on: "अन्यानि स्थिराणि द्विस्वभावानि च" (the others are fixed and dual) — members of each not named'),
 'W-PD-chara-rashi-a': _pdw('तथा चरराशयः मेषकर्फतुलामकरा', 1, 'another passage: "चरराशयः मेषकर्कतुलामकराः" (OCR "मेषकर्फतुलामकरा")'),
 'W-PD-chara-rashi-b': _pdw('चरराशिमिः मेषकर्कतुलामकर', 1, 'another passage: "चरराशिभिः मेषकर्कतुलामकर…"'),
 'W-PD-dual-ref': _pdw("'मीनचाप' इत्यादिना द्विस्वभावराशयो निषिद्धाः", 1, 'commentary: "\'मीनचाप\' इत्यादिना द्विस्वभावराशयो निषिद्धाः" (by "मीनचाप…" the dual signs are prohibited)'),
 'W-PD-dual-verse': _pdw('मीनचापमिथुना ङ्गनागते', 1, 'the verse referred to: "मीनचापमिथुनाङ्गनागते" (Pisces, Sagittarius, Gemini, Virgo)'),
 'W-PD-shripati-amsha': _pdw('मेषः कुलीरो मकरस्तुला च त्याज्याः प्रवेशे हि तथा तदंशाः', 1, 'Shripati quoted on house entry: "मेषः कुलीरो मकरस्तुला च त्याज्याः प्रवेशे हि तथा तदंशाः"'),
 'W-MP-tithi-10-11': dict(work='Muhurta Prakasha (Chaturthi Lal, with Bhashatika)', same_text_works=['Muhurta Prakasha (Chaturthi Lal, with Bhashatika)'], author_group='Muhurta Prakasha', tradition='jyotisha_muhurta', file='rev5/muhurta_prakasha_djvu.txt', anchor='अथ तिथिसज्ञा ॥ तिप दितीया च तृतीथा', n=8,
                          citation='Muhurta Prakasha (archive.org scan, OCR) vv.10-11 tithi names: प्रतिपद् … चतुर्दशी, "पूर्णिमा शुक्लपक्षेऽन्त्या कृष्णपक्षे त्वमा स्मृता" (OCR "पूर्णिमा शुहृप्षऽन्त्था कून्णपल्ञ त्वा स्ता")'),
 'W-MP-tithi-gloss': dict(work='Muhurta Prakasha (Chaturthi Lal, with Bhashatika)', same_text_works=['Muhurta Prakasha (Chaturthi Lal, with Bhashatika)'], author_group='Muhurta Prakasha', tradition='jyotisha_muhurta', file='rev5/muhurta_prakasha_djvu.txt', anchor='श॒क्लपक्षके अतदे पर्णिमा', n=2,
                          citation='Muhurta Prakasha Bhashatika (modern Hindi gloss) on vv.10-11: "शुक्लपक्षके अन्तमें पूर्णिमा १५ और कृष्णपक्षके अन्तमें अमावास्या ३० होती है"'),
})
add('DEF-SIGN-CHARA_SIGN-JN', 'chara_sign', 'sign', 'W-JN-signclass', members=SG[0::3], names_in_quote=['movable', 'moveable', 'chara', 'cara'],
    decoding=['"चरस्थिरद्विस्वभावा मेषाद्या राशयः क्रमात्" — the three classes in order over the signs from Aries; members by the cyclic reading of क्रमात् (note 31)'], calls=['note 31'], note='OCR witness; class words legible; same mapping as the Vidyamadhaviya 3-cycle.')
add('DEF-SIGN-STHIRA_SIGN-JN', 'sthira_sign', 'sign', 'W-JN-signclass', members=SG[1::3], names_in_quote=['fixed', 'sthira'], decoding=['as DEF-SIGN-CHARA_SIGN-JN (note 31)'], calls=['note 31'], note='OCR witness.')
add('DEF-SIGN-UBHAYA_SIGN-JN', 'ubhaya_sign', 'sign', 'W-JN-signclass', members=SG[2::3], names_in_quote=['dual', 'common', 'ubhaya', 'dvisvabhava'], decoding=['as DEF-SIGN-CHARA_SIGN-JN (note 31)'], calls=['note 31'], note='OCR witness.')
add('DEF-SIGN-CHARA_SIGN-PD', 'chara_sign', 'sign', 'W-PD-chara-lagna', members=['Aries', 'Cancer', 'Libra', 'Capricorn'], names_in_quote=['movable', 'moveable', 'chara', 'cara'],
    decoding=['members named: मेष (Aries), कर्क (Cancer), तुला (Libra), मकर (Capricorn); the same four in W-PD-chara-rashi-a and W-PD-chara-rashi-b'], layer='commentary', calls=['note 27'],
    corroborating_witnesses=['W-PD-chara-rashi-a', 'W-PD-chara-rashi-b'], note='Piyushadhara commentary layer of the Muhurta Chintamani: same_text for the commentary layer, same_tradition for MC root records.')
add('DEF-SIGN-UBHAYA_SIGN-PD', 'ubhaya_sign', 'sign', 'W-PD-dual-ref', members=['Gemini', 'Virgo', 'Sagittarius', 'Pisces'], names_in_quote=['dual', 'common', 'ubhaya', 'dvisvabhava'],
    decoding=['"\'मीनचाप\' इत्यादिना द्विस्वभावराशयो निषिद्धाः" refers to the verse W-PD-dual-verse "मीनचापमिथुनाङ्गनागते": मीन (Pisces), चाप (Sagittarius), मिथुन (Gemini), अङ्गना (Virgo)'], layer='commentary', calls=['note 27'],
    note='Members come from the verse the commentary names; listed as the dual signs by the commentary itself.')
D[-1]['reading_witness'] = 'W-PD-dual-verse'
# ---- parva (conflicting classical definitions -> selectable variants)
def m(f, v): return {'op': 'MEMBER', 'field': f, 'values': v}
SANK = m('day.is_surya_sankranti', [True])
add('DEF-PARVA-VVS', 'parva', 'tithi', 'W-VVS-parva', names_in_quote=['parva', 'parvan'], pred={'op': 'ANY', 'args': [{'op': 'ALL', 'args': [m('paksha', ['Krishna']), m('tithi.ordinal', [8, 14])]}, m('tithi.is_amavasya', [True]), m('tithi.is_purnima', [True]), SANK]},
    decoding=['चतुर्दशी अष्टमी कृष्णा -> Krishna 14 and Krishna 8', 'अमावस्या', 'पूर्णिमा', 'सङ्क्रान्तिर्दिनपस्य -> day of the Sun\'s sankranti'], calls=['note 12'])
add('DEF-PARVA-VP', 'parva', 'tithi', 'W-VP-3.11.118', names_in_quote=['parva', 'parvan'], pred={'op': 'ANY', 'args': [m('tithi.ordinal', [8, 14]), m('tithi.is_amavasya', [True]), m('tithi.is_purnima', [True]), SANK]},
    decoding=['caturdaśī aṣṭamī (no paksha restriction) -> 8 and 14 of both pakshas', 'amā(vāsyā)', 'pūrṇimā', 'ravi-saṃkrānti'], calls=['note 12'])
add('DEF-PARVA-MP', 'parva', 'tithi', 'W-MP-parva', names_in_quote=['parva', 'parvan'], pred={'op': 'ANY', 'args': [m('tithi.is_amavasya', [True]), m('tithi.is_purnima', [True])]},
    decoding=['पर्वाणि १५।३० -> 15th (purnima) and 30th (amavasya)'], calls=['note 12'], note='numerals printed inside the verse line; whether they are authorial or editorial is not determinable from the scan text')
JSON_W = {'W-MM-comm-rashi30': dict(work='Muhurta Martanda (Narayana)', same_text_works=['Muhurta Martanda (Narayana)'], author_group='Muhurta Martanda', tradition='jyotisha_muhurta', file='rev2/martanda_pages_ocr.json', page=64, substring='तद्यथा राशिभागास्त्रि्ात्\u200c ३०', citation='Muhurta Martanda, Martandavallabha commentary (archive.org martanda pdf p.64 OCR; same scan as W-MM-comm-rikta) — "राशिभागास्त्रिंशत् ३०" (OCR राशिभागास्त्रि्ात्‌ ३०)'),
          'W-MM-comm-rikta': dict(work='Muhurta Martanda (Narayana)', same_text_works=['Muhurta Martanda (Narayana)'], author_group='Muhurta Martanda', tradition='jyotisha_muhurta', file='rev2/martanda_pages_ocr.json', page=11, substring='रित्ताचतुर्थीन वसी चतुद्रयः', citation='Muhurta Martanda, Martandavallabha commentary (archive.org martanda pdf p.11 OCR)')}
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
def NS_(term, reason): return {'op': 'NOT_STATED', 'term': term, 'reason': reason}
def SWITCH(flag, on, off): return {'op': 'SWITCH', 'flag': flag, 'if_on': on, 'if_off': off}
def _split_frag(d, field):
    sp = d['split']; base = {'op': 'MEMBER', 'field': field, 'values': list(d['members'])}; dual = {'op': 'MEMBER', 'field': field, 'values': list(sp['dual_signs'])}
    deg = DEGREE_FIELD.get(field)
    if deg is None:
        return {'op': 'ANY', 'args': [base, {'op': 'ALL', 'args': [dual, NS_('dual-sign half', 'DUAL_SIGN_HALF_NOT_EVALUABLE:%s: the split needs the degree within the sign; no degree input is defined for %s' % (d['id'], field))]}]}
    rel = 'LT' if sp['half'] == 'FIRST' else 'GT'
    on = {'op': 'ANY', 'args': [
        {'op': 'ALL', 'args': [dual, {'op': 'CMP', 'field': deg, 'rel': rel, 'value': dict(sp['boundary'])}]},
        {'op': 'ALL', 'args': [dual, {'op': 'CMP', 'field': deg, 'rel': 'EQ', 'value': dict(sp['boundary'])}, NS_('dual-sign half boundary', 'BOUNDARY_POINT_NOT_STATED:%s: whether degree 15 of a dual sign belongs to the first or the second half is not stated' % d['id'])]}]}
    off = {'op': 'ALL', 'args': [dual, NS_('dual-sign half', 'SIGN_LENGTH_CROSS_SOURCE_SWITCHED_OFF:%s: the 30-bhaga sign length is stated only in other works (%s); include_cross_source_definitions=false' % (d['id'], ', '.join(sp['sign_length_basis'])))]}
    return {'op': 'ANY', 'args': [base, SWITCH(SW_XSRC, on, off)]}
def frag(d, field):
    if d['predicate']: return d['predicate']
    if d.get('split'): return _split_frag(d, field)
    args = [{'op': 'MEMBER', 'field': field, 'values': list(d['members'])}] if d['members'] else []
    for t in d.get('gloss_tokens') or []:
        args.append(SWITCH(SW_GLOSS, {'op': 'MEMBER', 'field': field, 'values': list(t['members'])},
                           NS_(t['token'], 'SYNONYM_GLOSS_DECODING_SWITCHED_OFF:%s: token %s decodes only via %s' % (d['id'], t['token'], ','.join(t['tables'])))))
    for t in d.get('undecoded_tokens') or []:
        if t['reading'] not in DEC.READING_OK and t['decoding_kind'] not in ('undecodable', 'reading_unconfirmed'):
            args.append(NS_(t['token'], 'OCR_READING_NOT_CONFIRMED_BY_REV7D:%s: token %s (%s -> %s) comes from an OCR witness REV7D did not confirm (note 12)' % (d['id'], t['token'], t['decoding_kind'], '+'.join(t['members']))))
        else:
            args.append(NS_(t['token'], 'DEFINITION_TOKEN_NOT_DECODED:%s: token %s is %s (%s)' % (d['id'], t['token'], t['decoding_kind'], t['note'] or t['reading'])))
    for x in d['not_stated_members']:
        args.append(NS_(x, 'DEFINITION_MEMBER_SPAN_NOT_STATED:%s lists %s; its span is not defined and it is not a nakshatra.name value' % (d['id'], x)))
    for t in d.get('gloss_only_members') or []:
        for v in t['members']:
            args.append({'op': 'ALL', 'args': [{'op': 'MEMBER', 'field': field, 'values': [v]}, NS_(v, 'GLOSS_ONLY_MEMBER_NOT_STATED:%s: %s is named only in the Hindi gloss, not in the Sanskrit (note 12)' % (d['id'], v))]})
    out = args[0] if len(args) == 1 else {'op': 'ANY', 'args': args}
    if d.get('decoding_basis') and d['decoding_basis']['kind'] == 'cross_source_reading':
        out = SWITCH(SW_XREAD, out, NS_(d['term'], 'CROSS_SOURCE_READING_SWITCHED_OFF:%s: label alignment rests on another witness (note 14)' % d['id']))
    return out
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
        if sc == 'cross_source':   # every cross-source resolution (incl. alias-based) sits behind include_cross_source_definitions
            off = lambda: NS_(term, 'CROSS_SOURCE_DEFINITION_SWITCHED_OFF: no same-text definition used; cross-source definitions disabled by include_cross_source_definitions=false')
            if r.get('predicate') is not None: r['predicate'] = SWITCH(SW_XSRC, r['predicate'], off())
            if r.get('variants'): r['variants'] = {k: SWITCH(SW_XSRC, v, off()) for k, v in r['variants'].items()}
            r['switch'] = SW_XSRC
        return r
    if same_ok:
        lay = [d for d in same_ok if DEF_LAYER.get(d['id'], d.get('layer', 'root')) == layer or DEF_LAYER.get(d['id'], d.get('layer', 'root')) == 'root']
        if lay: return pack(lay, 'same_text', 'definition stated in the record\'s own work')
        return pack(same_ok, 'same_tradition', 'definition stated in the commentary layer of the same printed work')
    if same:
        return dict(out, status='NOT_STATED', reason='SAME_TEXT_DEFINITION_NOT_LEGIBLE:' + ','.join(d['id'] + '(' + d['status'] + ')' for d in same), scope=None, definition_ids=[d['id'] for d in same])
    if author_group:
        trad = [d for d in cands if d['status'] == USABLE and WORK_OF[d['id']]['author_group'] == author_group]
        if trad: return pack(trad, 'same_tradition', 'definition stated in another work of the same author (%s)' % author_group)
    cross = [d for d in cands if d['status'] == USABLE]
    if cross:
        full = [d for d in cross if d['decoding_complete']]   # note 17: fully decoded witnesses first; undecoded ones are silent on those members
        return pack(full or cross, 'cross_source', 'no same-text or same-author definition; cited classical definitions from other works' + ('' if not full or len(full) == len(cross) else '; note 17: only fully decoded definitions used (%s not fully decoded)' % ','.join(d['id'] for d in cross if not d['decoding_complete'])))
    return dict(out, status='NOT_STATED', reason='NO_CLASSICAL_DEFINITION_IN_CORPUS', scope=None, definition_ids=[])
def author_group_of(work):
    for w in list(W.values()) + list(JSON_W.values()):
        if work in w['same_text_works'] and w['author_group'] == 'Varahamihira': return 'Varahamihira'
    return 'Varahamihira' if work in VARAHA else None

# ---------------- RULESPEC-1.0.2 (relayed by J, 18:50 IST): sign-to-category table, navamsha application, caller-category wiring
CAT_TERM = {'movable': 'chara_sign', 'fixed': 'sthira_sign', 'dual': 'ubhaya_sign'}
NAVAMSHA_CLASS = {'chara_sign': {'definition_ids': ['DEF-SIGN-CHARA_SIGN-PD'], 'witnesses': ['W-PD-chara-lagna', 'W-PD-shripati-amsha'], 'same_text_works': MC_FAMILY,
                                 'statement': '"चरलग्नानि मेषकर्कतुलामकराः उपलक्षणत्वात्तदंशा अपि" (Piyushadhara on MC 13): the movable lagnas are Aries, Cancer, Libra, Capricorn — by implication (उपलक्षण) their amshas too; Shripati quoted there: "मेषः कुलीरो मकरस्तुला च त्याज्याः प्रवेशे हि तथा तदंशाः"',
                                 'reading': 'a navamsha whose sign is Aries/Cancer/Libra/Capricorn is a movable navamsha (note 28)'},
                  'sthira_sign': None, 'ubhaya_sign': None}
NAVAMSHA_NOT_STATED = 'NAVAMSHA_CLASS_NOT_STATED: no text in the frozen corpus maps navamsha signs to this class (only the movable class is stated, Piyushadhara on MC 13; note 28)'
def resolve_navamsha(category, work, layer):
    term = CAT_TERM[category]; st = NAVAMSHA_CLASS[term]; out = {'token': category, 'term': term, 'kind': 'sign', 'field': 'navamsha.sign', 'navamsha_application': True}
    if not st: return dict(out, status='NOT_STATED', reason=NAVAMSHA_NOT_STATED, scope=None, definition_ids=[], predicate=NS_(term + ' navamsha', NAVAMSHA_NOT_STATED), variants=None)
    d = [x for x in D if x['id'] in st['definition_ids']]
    pred = frag(d[0], 'navamsha.sign')
    out.update(citations=sorted({WORK_OF[x['id']]['citation'] for x in d} | {W[w]['citation'] for w in st['witnesses']}), traditions=sorted({WORK_OF[x['id']]['tradition'] for x in d}), statement=st['statement'], reading=st['reading'])
    if work in st['same_text_works']:
        sc = 'same_text' if DEF_LAYER.get(d[0]['id'], d[0]['layer']) == layer else 'same_tradition'
        return dict(out, status='RESOLVED', scope=sc, definition_ids=st['definition_ids'], statement_witnesses=st['witnesses'], predicate=pred, variants=None)
    off = NS_(term + ' navamsha', 'CROSS_SOURCE_DEFINITION_SWITCHED_OFF: the navamsha application is stated only in the Muhurta Chintamani commentary; include_cross_source_definitions=false')
    return dict(out, status='RESOLVED', scope='cross_source', definition_ids=st['definition_ids'], statement_witnesses=st['witnesses'], predicate=SWITCH(SW_XSRC, pred, off), variants=None, switch=SW_XSRC)
def wire_category(pred, work, layer, author_group=None):
    """Replace MEMBER lagna.category / navamsha.category [<one category>] by the cited sign table. Returns (predicate or None, alternatives or None, resolutions)."""
    res = []
    def sub(n, key):
        if not isinstance(n, dict): return n
        if n.get('op') == 'MEMBER' and n.get('field') in ('lagna.category', 'navamsha.category'):
            assert len(n['values']) == 1, n
            c = n['values'][0]
            if n['field'] == 'lagna.category':
                r = resolve(c, 'sign', work, layer, author_group, False, 'lagna.sign'); r['field'] = 'lagna.sign'
            else: r = resolve_navamsha(c, work, layer)
            res.append(r)
            if r['status'] != 'RESOLVED': return NS_(r['term'], r['reason'])
            if r.get('variants'): return r['variants'][key] if key else ('VARIANTS', r)
            return r['predicate']
        o = dict(n)
        if 'args' in n: o['args'] = [sub(a, key) for a in n['args']]
        if 'arg' in n: o['arg'] = sub(n['arg'], key)
        return o
    base = sub(pred, None); keys = sorted({k for r in res if r.get('variants') for k in r['variants']})
    if not keys: return base, None, res
    assert len([r for r in res if r.get('variants')]) == 1, 'one variant term per record'
    first = list(res); alts = {k: sub(pred, k) for k in keys}
    return None, alts, first
def sign_category_table():
    """Per source: the full 12-sign mapping it states, pinned; signs/classes a source does not state are NOT_STATED."""
    srcs = [('Vidyamadhaviya 1.17 (root, Vidyamadhava; REV7D page reading)', {'chara_sign': 'DEF-SIGN-CHARA_SIGN-VM', 'sthira_sign': 'DEF-SIGN-STHIRA_SIGN-VM', 'ubhaya_sign': 'DEF-SIGN-UBHAYA_SIGN-VM'}, None),
            ('Vidyamadhaviya 1.17, Muhurtadipika (commentary: dual signs split by half)', {'chara_sign': 'DEF-SIGN-CHARA_SIGN-VM-SPLIT', 'sthira_sign': 'DEF-SIGN-STHIRA_SIGN-VM-SPLIT', 'ubhaya_sign': 'DEF-SIGN-UBHAYA_SIGN-VM'}, 'SPLIT'),
            ('Jyotirnibandha (quoting Jyotishprakasha)', {'chara_sign': 'DEF-SIGN-CHARA_SIGN-JN', 'sthira_sign': 'DEF-SIGN-STHIRA_SIGN-JN', 'ubhaya_sign': 'DEF-SIGN-UBHAYA_SIGN-JN'}, None),
            ('Muhurta Chintamani, Piyushadhara commentary', {'chara_sign': 'DEF-SIGN-CHARA_SIGN-PD', 'sthira_sign': None, 'ubhaya_sign': 'DEF-SIGN-UBHAYA_SIGN-PD'}, None)]
    byid = {d['id']: d for d in D}; rows = []
    for name, ids, kind in srcs:
        m = {}
        for s in SG:
            cl = [t for t, i in ids.items() if i and s in byid[i]['members']]
            if kind == 'SPLIT' and s in SG[2::3]: m[s] = 'DUAL_SPLIT: first half sthira, second half chara (boundary degree_in_sign 15/1, cross-source sign length; point 15 NOT_STATED)'
            elif len(cl) == 1: m[s] = cl[0]
            elif not cl: m[s] = 'NOT_STATED'
            else: raise ValueError((name, s, cl))
        wits = sorted({byid[i]['witness'] for i in ids.values() if i} | {byid[i].get('reading_witness') for i in ids.values() if i and byid[i].get('reading_witness')})
        rows.append({'source': name, 'definition_ids': {k: v for k, v in ids.items()}, 'witnesses': wits, 'mapping': m,
                     'not_stated_classes': sorted(k for k, v in ids.items() if not v),
                     'navamsha_application': 'STATED for chara_sign (W-PD-chara-lagna, W-PD-shripati-amsha)' if name.startswith('Muhurta Chintamani') else 'NOT_STATED in this source'})
    return {'rows': rows, 'agreement': 'Every source that states a sign agrees with the 3-cycle from Aries (chara, sthira, dvisvabhava); the only conflict is the Muhurtadipika half-split of the dual signs, kept as the existing definition variant (DEF-SIGN-*-VM-SPLIT; note 18).',
            'others_statement': 'W-PD-others "अन्यानि स्थिराणि द्विस्वभावानि च" (the rest are fixed and dual) — members of the fixed class not named in the Piyushadhara; NOT_STATED (note 27)',
            'navamsha': NAVAMSHA_CLASS, 'dual_sign_half_split': 'consistent: the split operates on the same dual signs (Gemini, Virgo, Sagittarius, Pisces) that every source lists as dual; its base members equal the 3-cycle chara/sthira members'}
def tithi_input():
    """RULESPEC-1.0.2 (relayed by J, item B): which tithi inputs the port may use and how a 1..30 panchang number maps (exact integers)."""
    return {'evaluator_fields': ['paksha', 'tithi.ordinal', 'tithi.is_purnima', 'tithi.is_amavasya'],
            'evaluator_rule': 'The evaluator reads only these four caller fields. It never derives tithi.is_purnima / tithi.is_amavasya from tithi.ordinal (or the reverse) and never checks them against each other.',
            'port_may_use': 'A panchang tithi number n (JSON integer 1..30, counted from Shukla pratipad) for the tithi in force at the candidate instant. The port converts it BEFORE evaluation; n itself is not an evaluator field.',
            'mapping': [{'n': '1..14', 'paksha': 'Shukla', 'tithi.ordinal': 'n', 'tithi.is_purnima': False, 'tithi.is_amavasya': False},
                        {'n': '15', 'paksha': 'Shukla', 'tithi.ordinal': 15, 'tithi.is_purnima': True, 'tithi.is_amavasya': False},
                        {'n': '16..29', 'paksha': 'Krishna', 'tithi.ordinal': 'n - 15', 'tithi.is_purnima': False, 'tithi.is_amavasya': False},
                        {'n': '30', 'paksha': 'Krishna', 'tithi.ordinal': 15, 'tithi.is_purnima': False, 'tithi.is_amavasya': True}],
            'basis': [{'witness': 'W-MP-tithi-10-11', 'status': 'classical verse (OCR)', 'states': 'the fourteen tithis प्रतिपद् … चतुर्दशी, then "पूर्णिमा शुक्लपक्षेऽन्त्या कृष्णपक्षे त्वमा स्मृता": purnima is the last (15th) tithi of the Shukla paksha, amā(vasya) the last (15th) of the Krishna paksha'},
                      {'witness': 'W-MP-tithi-gloss', 'status': 'modern Hindi gloss (never supplies members; cited for the numerals only)', 'states': '"शुक्लपक्षके अन्तमें पूर्णिमा १५ और कृष्णपक्षके अन्तमें अमावास्या ३० होती है"'},
                      {'witness': 'W-MP-parva', 'status': 'numerals printed in the Muhurta Prakasha line; authorial or editorial not determinable', 'states': '"पर्वाणि १५।३०"'}],
            'flags': ['FLAG: the continuous 1..30 numbering (Krishna tithis 16..30, amavasya = 30) is stated only in the modern gloss and in numerals of uncertain status; the classical verse gives only "last of Shukla = purnima, last of Krishna = amavasya". The mapping is the panchang convention, consistent with that verse; flagged, not text-derived.',
                      'FLAG: when a tithi begins or ends (and whether the tithi at sunrise or at the instant governs) is NOT_STATED_IN_TEXTS; the caller declares the tithi in force at the candidate instant.',
                      'FLAG: purnimanta vs amanta month naming does not affect this mapping (n counts tithis within the paksha pair from Shukla pratipad).'],
            'note_scope': 'The rev3 note "do not silently infer … a Krishna ordinal15→amavasya mapping" (VIVAH-011-C01; similar TRAVEL-002) governs formalization only: a text that says "amavasya" is encoded as tithi.is_amavasya, not rewritten as Krishna ∧ tithi.ordinal 15, and a text that says "Krishna 15th" would be encoded as such, not as amavasya. It does not forbid the port from setting the booleans from n = 15 / n = 30; the note wording was corrected in RULESPEC-1.0.2.',
            'witness_pins': {w: read_witness(w) for w in ('W-MP-tithi-10-11', 'W-MP-tithi-gloss', 'W-MP-parva')}}
