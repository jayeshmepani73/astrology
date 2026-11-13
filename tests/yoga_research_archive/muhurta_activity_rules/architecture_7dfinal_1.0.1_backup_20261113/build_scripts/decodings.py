"""PASS7D J-12 decoding layer (J-12 relayed by J, 2026-11-13).
Deity / ordinal / abbreviated star names are decoded ONLY through a cited corpus deity-to-nakshatra table
(the five tables PASS7D verified, frozen_pass7d/j12_verification_pass7d.json). Every table quote is re-read
from its frozen file (exact line span), compared with the PASS7D quote, and pinned by sha256.
decoding_kind:
  plain_name        the token is the nakshatra's own name (or its standard short form / name + count)
  table_word        the token is (a form of) the lord word of that row in a ROOT lord table (MC 2.1, BS 97.4-5, VVS 14.1 root)
  synonym_gloss     the token is decoded only through a gloss / synonym / ordinal (VVS 14.1 Hindi gloss, NS 1906 p.74 gloss,
                    VMO p.246 gloss); deciding only while include_synonym_gloss_decodings is ON (default ON)
  undecodable       no cited table (root or gloss) decodes the token -> NOT_STATED member (never guessed)
  reading_unconfirmed  OCR form differs from the recorded token and PASS7D did not confirm it -> NOT_STATED member
OCR readings PASS7D confirmed (31 confirmed + VM 1.17 corrected) are clean and cite the PASS7D page transcription."""
import hashlib, json, re
from pathlib import Path
A = Path(__file__).resolve().parent.parent
F7 = A / 'frozen_pass7' / 'sources'; F7D = A / 'frozen_pass7d' / 'sources'
J12V = A / 'frozen_pass7d' / 'j12_verification_pass7d.json'
TR = 'pass7d/transcriptions_pass7d.txt'
ROWS = ['Ashvini', 'Bharani', 'Krittika', 'Rohini', 'Mrigashira', 'Ardra', 'Punarvasu', 'Pushya', 'Ashlesha', 'Magha', 'PurvaPhalguni', 'UttaraPhalguni', 'Hasta', 'Chitra',
        'Swati', 'Vishakha', 'Anuradha', 'Jyeshtha', 'Mula', 'PurvaAshadha', 'UttaraAshadha', 'Abhijit', 'Shravana', 'Dhanishtha', 'Shatabhisha', 'PurvaBhadrapada', 'UttaraBhadrapada', 'Revati']
# table id -> frozen tree, file, 1-based inclusive line span, PASS7D id, role
TABLES = {
 'T-MC-2.1': dict(tree='frozen_pass7', file='pass6/typed/mc_raw.txt', lines=(200, 203), role='root_lord_table', citation='Muhurta Chintamani 2.1 (Sanskrit Wikisource typed e-text), lines 200-203; order word "क्रमात्"'),
 'T-BS-97.4-5': dict(tree='frozen_pass7', file='pass5/gretil_txt/sa_varAhamihira-bRhatsaMhitA.txt', lines=(12829, 12835), role='root_lord_table', citation='Brihat Samhita 97.4-5 (GRETIL), lines 12829-12835; "īśvarā bhānām" (lords of the asterisms); no order word, read in sequence (PASS7D Interp.)'),
 'T-VVS-14.1': dict(tree='frozen_pass7d', file=TR, lines=(18, 21), role='root_lord_table', citation='Vriddha-Vasishtha Samhita (Raina) vol.1 14.1, printed p.201 (pdf 229), PASS7D page transcription lines 18-21; order word "क्रमात्"; 27 lords (no Abhijit)'),
 'T-VVS-14.1-gloss': dict(tree='frozen_pass7d', file=TR, lines=(22, 25), role='gloss_table', citation='Hindi gloss of VVS 14.1 on the same page (p.201), PASS7D transcription lines 22-25; 28 lords "क्रमशः अभिजित् सहित"', p7d_id='T-VVS-14.1'),
 'T-NS-74-gloss': dict(tree='frozen_pass7d', file=TR, lines=(8, 14), role='gloss_table', citation='Narada Samhita 1906 (Khemraj) printed p.74 (pdf 84), vv.33-34 with Hindi gloss, PASS7D transcription lines 8-14'),
 'T-VMO-246': dict(tree='frozen_pass7d', file=TR, lines=(37, 45), role='gloss_table', citation='Viramitrodaya Samskara Prakasha vol.2 printed p.246 (leaf 126): Shripati verse with Mitra Mishra prose gloss naming the stars, PASS7D transcription lines 37-45'),
}
def _norm(line):
    line = line.strip()
    if line.startswith(':'): line = line[1:]
    line = re.sub(r'^\d+\.\d+[a-z]+/\s*', '', line)   # GRETIL verse labels such as "97.04ab/" (PASS7D omitted them)
    return line.strip()
def read_table(tid):
    t = TABLES[tid]; p = A / t['tree'] / 'sources' / t['file']; ls = p.read_text(encoding='utf-8').split('\n')
    a, b = t['lines']; span = '\n'.join(ls[a - 1:b])
    return {'table_id': tid, 'file': '%s/sources/%s' % (t['tree'], t['file']), 'line_start': a, 'line_end': b, 'quote_span': span,
            'quote_sha256': hashlib.sha256(span.encode()).hexdigest(), 'file_sha256': hashlib.sha256(p.read_bytes()).hexdigest(), 'role': t['role'], 'citation': t['citation']}
def pass7d_tables():
    return {t['id']: t for t in json.loads(J12V.read_text())['deity_tables']}
def verify_table(tid):
    """PASS7D quote (lines) must equal the frozen span after removing the e-text line prefix ':' / GRETIL labels and blank lines."""
    r = read_table(tid); p7 = pass7d_tables()[TABLES[tid].get('p7d_id', tid)]
    span = [_norm(x) for x in r['quote_span'].split('\n') if _norm(x)]
    q = [x.strip() for x in p7['quote'].split('\n') if x.strip()]
    if TABLES[tid].get('p7d_id'):   # gloss part of T-VVS-14.1: PASS7D quote holds the root lines only; the gloss is quoted in text_differences
        return {'table_id': tid, 'pass7d_quote_equal': None, 'note': 'gloss lines of PASS7D table %s; PASS7D quotes the gloss words in deity_table_rows.VVS_gloss' % p7['id']}
    contiguous = any(span[i:i + len(q)] == q for i in range(len(span) - len(q) + 1))   # PASS7D may quote a sub-span (NS: first two lines; VMO: the verse)
    return {'table_id': tid, 'pass7d_quote_equal': contiguous}
# rows: PASS7D deity_table_rows (MC | BS | VVS root | VVS gloss words per row)
def rows():
    return {r['row']: r for r in json.loads(J12V.read_text())['deity_table_rows']}
# ------------------------------------------------------------------ token decodings per definition
def T(token, kind, rows_=None, tables=(), form=None, reading='clean_text', note=None):
    return {'token': token, 'decoding_kind': kind, 'rows': list(rows_ or []), 'members': [ROWS[i - 1] for i in (rows_ or [])] if kind in ('plain_name', 'table_word', 'synonym_gloss') else [],
            'tables': list(tables), 'witness_form': form or token, 'reading': reading, 'note': note}
ROOT3 = ('T-MC-2.1', 'T-BS-97.4-5', 'T-VVS-14.1')
P7 = 'confirmed_pass7d'
TOK = {
 # ---- Muhurta Chintamani 2.2-8 (typed e-text; the 22 decodings PASS7D confirmed against MC 2.1, BS 97.4-5, VVS 14.1)
 'DEF-STAR-DHRUVA-MC': [T('उत्तरात्रय', 'plain_name', [12, 21, 27], ROOT3), T('रोहिण्यो', 'plain_name', [4], ROOT3)],
 'DEF-STAR-CHARA-MC': [T('स्वाती', 'plain_name', [15], ROOT3), T('आदित्ये', 'table_word', [7], ROOT3, note='row 7 MC "अदिती" / BS "aditi" / VVS "अदिति"'), T('श्रुतेस्त्रीणि', 'plain_name', [23, 24, 25], ROOT3, note='Shravana and the next two (rows 23-25 consecutive in every table)')],
 'DEF-STAR-UGRA-MC': [T('पूर्वात्रयं', 'plain_name', [11, 20, 26], ROOT3), T('याम्य', 'table_word', [2], ('T-BS-97.4-5',), note='row 2 BS "yama"'), T('मघे', 'plain_name', [10], ROOT3)],
 'DEF-STAR-MISHRA-MC': [T('विशाखा', 'plain_name', [16], ROOT3), T('आग्नेयभे', 'synonym_gloss', [3], ('T-VVS-14.1-gloss',), note='Agni by synonym: root tables say वह्नि / dahana; VVS gloss "अग्नि" (PASS7D)')],
 'DEF-STAR-KSHIPRA-MC': [T('हस्त', 'plain_name', [13], ROOT3), T('अश्वि', 'table_word', [1], ('T-BS-97.4-5',), note='row 1 BS "aśvi"'), T('पुष्य', 'plain_name', [8], ROOT3),
                         dict(T('अभिजितः', 'not_stated_member', None, ('T-MC-2.1', 'T-BS-97.4-5')), note='row 22 (MC "विधि", BS "brahmā"): MC counts Abhijit; no table gives its span; J-13 (relayed by J): member, span NOT_STATED')],
 'DEF-STAR-MRIDU-MC': [T('मृग', 'plain_name', [5], ROOT3, note='short form of Mrigashira'), T('अन्त्य', 'synonym_gloss', [28], ('T-VMO-246', 'T-NS-74-gloss'), note='ordinal "last" = row 28; decoded as रेवती in the VMO and NS 1906 glosses'),
                       T('चित्रा', 'plain_name', [14], ROOT3), T('मित्रर्क्षं', 'table_word', [17], ROOT3, note='row 17 "मित्र" | "mitra" | "मित्र"')],
 'DEF-STAR-TIKSHNA-MC': [T('मूल', 'plain_name', [19], ROOT3), T('इन्द्र', 'table_word', [18], ('T-MC-2.1',), note='row 18 MC "इन्द्र"'), T('आर्द्रा', 'plain_name', [6], ROOT3),
                         T('अहिभं', 'synonym_gloss', [9], ('T-NS-74-gloss',), note='serpent word not in any root table (उरग | phaṇi | वाताशाः); NS 1906 gloss decodes "अहि" as आश्लेषा')],
 # ---- Narada Samhita 1906 vv.33-34: 23 OCR readings confirmed on the page by PASS7D (clean, PASS7D page transcription)
 'DEF-STAR-DHRUVA-NS': [T('रोहिणी', 'plain_name', [4], ROOT3, reading=P7), T('उत्तराभं', 'plain_name', [12, 21, 27], ROOT3, reading=P7)],
 'DEF-STAR-KSHIPRA-NS': [T('सूर्य', 'synonym_gloss', [13], ('T-VVS-14.1-gloss', 'T-NS-74-gloss'), reading=P7, note='root tables: रवि | dinakṛt | रवि; VVS gloss "सूर्य"; NS gloss हस्त'),
                         T('अश्वि', 'table_word', [1], ('T-BS-97.4-5',), reading=P7), T('पुष्य', 'plain_name', [8], ROOT3, reading=P7)],
 'DEF-STAR-MISHRA-NS': [T('द्विदैवत्यं', 'synonym_gloss', [16], ('T-NS-74-gloss',), reading=P7, note='"having two deities" (row 16 Indra-Agni); NS gloss विशाखा'),
                        T('वह्निभं', 'table_word', [3], ('T-MC-2.1', 'T-VVS-14.1'), reading=P7),
                        dict(T('भरणी (Hindi gloss only)', 'gloss_only_member', None, ('T-NS-74-gloss',), reading=P7), members=['Bharani'], note='J-12 (relayed by J): the Hindi gloss adds भरणी; the Sanskrit does not name it here -> not_stated member, does not decide')],
 'DEF-STAR-CHARA-NS': [T('वसु', 'table_word', [24], ROOT3, reading=P7), T('आदित्य', 'table_word', [7], ROOT3, reading=P7),
                       T('अम्बुप', 'synonym_gloss', [25], ('T-NS-74-gloss',), form='अंबुप', reading=P7, note='"water-lord" (root tables तोयप | varuṇa | उदप); NS gloss शतभिषा; legible on the 1906 page itself ("…दित्यंबुप…") and in the VVS parallel'),
                       T('स्वाति', 'plain_name', [15], ROOT3, reading=P7), T('विष्णुभं', 'table_word', [23], ('T-VVS-14.1',), reading=P7)],
 'DEF-STAR-MRIDU-NS': [T('चित्रा', 'plain_name', [14], ROOT3, form='चित्रां', reading=P7), T('अन्त्य', 'synonym_gloss', [28], ('T-NS-74-gloss', 'T-VMO-246'), form='त्य', reading=P7),
                       T('मित्र', 'table_word', [17], ROOT3, reading=P7), T('शशिभ', 'table_word', [5], ('T-BS-97.4-5',), reading=P7, note='row 5 BS "śaśi"')],
 'DEF-STAR-UGRA-NS': [T('पूर्वा', 'plain_name', [11, 20, 26], ROOT3, reading=P7), T('मघा', 'plain_name', [10], ROOT3, reading=P7), T('अन्तक', 'table_word', [2], ('T-MC-2.1', 'T-VVS-14.1'), form='अंतक', reading=P7)],
 'DEF-STAR-TIKSHNA-NS': [T('मूल', 'plain_name', [19], ROOT3, reading=P7), T('इन्द्र', 'table_word', [18], ('T-MC-2.1',), form='इंद्र', reading=P7),
                         T('अहि', 'synonym_gloss', [9], ('T-NS-74-gloss',), form='ह्या', reading=P7), T('आर्द्रा', 'plain_name', [6], ROOT3, form='र्द्र', reading=P7)],
 # ---- Viramitrodaya p.246: Mitra Mishra's prose gloss names every star (7 group readings confirmed by PASS7D)
 'DEF-STAR-DHRUVA-VMO': [T('रोहिण्युत्तरात्रयं', 'plain_name', [4, 12, 21, 27], ('T-VMO-246',), reading=P7)],
 'DEF-STAR-TIKSHNA-VMO': [T('आर्द्रामूलज्येष्ठाश्लेषा', 'plain_name', [6, 19, 18, 9], ('T-VMO-246',), reading=P7)],
 'DEF-STAR-KSHIPRA-VMO': [T('अश्विनीहस्तपुष्याणि', 'plain_name', [1, 13, 8], ('T-VMO-246',), reading=P7)],
 'DEF-STAR-MISHRA-VMO': [T('कृत्तिकाविशाखे', 'plain_name', [3, 16], ('T-VMO-246',), reading=P7)],
 'DEF-STAR-UGRA-VMO': [T('पूर्वात्रयमघाभरण्यः', 'plain_name', [11, 20, 26, 10, 2], ('T-VMO-246',), reading=P7)],
 'DEF-STAR-MRIDU-VMO': [T('मृगचित्रारेवत्यनुराधाः', 'plain_name', [5, 14, 28, 17], ('T-VMO-246',), reading=P7)],
 'DEF-STAR-CHARA-VMO': [T('श्रवणस्वातीशततारकाधनिष्ठापुनर्वसवश्चराणि', 'plain_name', [23, 15, 25, 24, 7], ('T-VMO-246',), reading=P7)],
 # ---- Vriddha-Vasishtha Samhita vv.29-35 (djvu OCR). PASS7D confirmed v.32 (p.211); other OCR-damaged forms were not confirmed.
 'DEF-STAR-DHRUVA-VVS': [T('अम्बुजयोनि', 'undecodable', None, (), form='म्बुजयोन्यु', reading='ocr_not_confirmed_by_pass7d', note='"lotus-born" (Brahma); root tables धातृ | kamalaja | धातृ, gloss ब्रह्मा: no table has this word'),
                         T('उत्तरात्रितयम्', 'plain_name', [12, 21, 27], ROOT3, reading='ocr_not_confirmed_by_pass7d')],
 'DEF-STAR-TIKSHNA-VVS': [T('पुरन्दर', 'undecodable', None, (), reading='ocr_not_confirmed_by_pass7d', note='Indra epithet; not a word of any cited table (row 18: इन्द्र | śakra | सुरप | इन्द्र)'),
                          T('कोणप', 'undecodable', None, (), reading='ocr_not_confirmed_by_pass7d', note='VVS table has कोणेश्वर (row 19), a different word'),
                          T('शिव', 'undecodable', None, (), reading='ocr_not_confirmed_by_pass7d', note='row 6 has रुद्र | śūlabhṛt | रुद्र'), T('सर्प', 'synonym_gloss', [9], ('T-VVS-14.1-gloss',), reading='ocr_not_confirmed_by_pass7d', note='VVS gloss row 9 "सर्प"')],
 'DEF-STAR-UGRA-VVS': [T('पूर्वत्रितयं', 'reading_unconfirmed', None, (), form='पूवत्रितयं', reading='ocr_damaged_unconfirmed'),
                       T('पैतृभ', 'table_word', [10], ROOT3, reading='ocr_not_confirmed_by_pass7d', note='derivative of पितृ (row 10 पितरः | pitaraḥ | पितरः)'), T('याम्यम्', 'table_word', [2], ('T-BS-97.4-5',), form='याम्यम', reading='ocr_not_confirmed_by_pass7d')],
 'DEF-STAR-KSHIPRA-VVS': [T('सुरसचिव', 'synonym_gloss', [8], ('T-VVS-14.1-gloss',), form='सुरसचिवाश्विनिहस्तताराः', reading=P7, note='OCR सुरसयिव; PASS7D p.211 reading; "minister of the gods" = Brihaspati, VVS table अङ्गिरा glossed "अंगिरा (बृहस्पति)"'),
                          T('अश्विनि', 'plain_name', [1], ROOT3, form='सुरसचिवाश्विनिहस्तताराः', reading=P7), T('हस्त', 'plain_name', [13], ROOT3, form='सुरसचिवाश्विनिहस्तताराः', reading=P7)],
 'DEF-STAR-MRIDU-VVS': [T('अन्त्य', 'synonym_gloss', [28], ('T-VMO-246', 'T-NS-74-gloss'), form='मन्त्य', reading='ocr_not_confirmed_by_pass7d'), T('त्वाष्ट्र', 'table_word', [14], ROOT3, form='त्वाष्टाख्य', reading='ocr_not_confirmed_by_pass7d', note='derivative of त्वष्टृ (row 14)'),
                        T('सौम्य', 'undecodable', None, (), reading='ocr_not_confirmed_by_pass7d', note='"of Soma"; row 5 has शशभृत् | śaśi | निशिप | चन्द्रमा'), T('मित्रर्क्ष', 'reading_unconfirmed', None, (), form='मित्रक्षम्', reading='ocr_damaged_unconfirmed')],
 'DEF-STAR-MISHRA-VVS': [T('श्वसनसखं', 'undecodable', None, (), reading='ocr_not_confirmed_by_pass7d', note='"friend of the wind" (Agni kenning); not a word of any cited table'), T('इन्द्राग्निभं', 'table_word', [16], ('T-VVS-14.1',), reading='ocr_not_confirmed_by_pass7d')],
 'DEF-STAR-CHARA-VVS': [T('अदिति', 'table_word', [7], ROOT3, form='अदितिश्रुति', reading='ocr_not_confirmed_by_pass7d'), T('श्रुतिभात्रितयं', 'reading_unconfirmed', None, (), form='श्रुतिभात्तितयं', reading='ocr_damaged_unconfirmed'),
                        T('पञ्चम मरुद्भं', 'reading_unconfirmed', None, (), form='पञ्चमस्द्भं', reading='ocr_damaged_unconfirmed', note='also not a table word (समीर | pavana | समीर | वायु)')],
 # ---- Narada Purana 1.56.177-179 (GRETIL typed e-text; not OCR)
 'DEF-STAR-DHRUVA-NP': [T('rohiṇī', 'plain_name', [4], ROOT3, form='rohiṇy'), T('uttarākhyaṃ', 'plain_name', [12, 21, 27], ROOT3)],
 'DEF-STAR-KSHIPRA-NP': [T('sūrayā', 'undecodable', None, (), note='e-text "sūrayāśvi": no table word; reading itself doubtful'), T('aśvi', 'table_word', [1], ('T-BS-97.4-5',)), T('puṣya', 'plain_name', [8], ROOT3)],
 'DEF-STAR-MISHRA-NP': [T('dvidaivatyaṃ', 'synonym_gloss', [16], ('T-NS-74-gloss',), note='same word as Narada Samhita द्विदैवत्यं, decoded by the NS 1906 gloss'), T('vahnibhaṃ', 'table_word', [3], ('T-MC-2.1', 'T-VVS-14.1'), note='वह्नि (transliterated)')],
 'DEF-STAR-MRIDU-NP': [T('indu', 'undecodable', None, (), form='mṛdvindu', note='moon word; row 5 has शशभृत् | śaśi | निशिप | चन्द्रमा'), T('mitra', 'table_word', [17], ROOT3), T('citrā', 'plain_name', [14], ROOT3), T('antya', 'synonym_gloss', [28], ('T-VMO-246', 'T-NS-74-gloss'), form='āntya')],
 'DEF-STAR-TIKSHNA-NP': [T('mūla', 'plain_name', [19], ROOT3), T('ārdrā', 'plain_name', [6], ROOT3, form='ārdrā'), T('ahi', 'synonym_gloss', [9], ('T-NS-74-gloss',), form='āhī'), T('indra', 'table_word', [18], ('T-MC-2.1',), form='ndra')],
}
J_SYNONYM_3 = {('DEF-STAR-MISHRA-MC', 'आग्नेयभे'), ('DEF-STAR-TIKSHNA-MC', 'अहिभं'), ('DEF-STAR-MRIDU-MC', 'अन्त्य')}   # named by J
DECIDING = ('plain_name', 'table_word')
READING_OK = ('clean_text', 'confirmed_pass7d')  # J-12 (relayed by J): typed/clean text, or an OCR reading PASS7D confirmed on the page
def summary():
    import collections
    c = collections.Counter(t['decoding_kind'] for v in TOK.values() for t in v)
    return dict(sorted(c.items()))

COLS = {'T-MC-2.1': 'MC', 'T-BS-97.4-5': 'BS', 'T-VVS-14.1': 'VVS_root', 'T-VVS-14.1-gloss': 'VVS_gloss'}
def row_word_present(tid, row):
    """PASS7D row word (sandhi-tolerant: stem without its last letter) occurs in the frozen table span."""
    if tid not in COLS: return None
    w = rows()[row][COLS[tid]]
    if w in ('—', None): return False
    span = read_table(tid)['quote_span'].replace('^', '')
    alts = [x.strip() for x in re.split(r'[(),]', w) if x.strip()]
    def core(a):   # sandhi-tolerant core: drop an initial independent vowel and the final letter
        if a[0] in 'अआइईउऊएऐओऔ': a = a[1:]
        if a.endswith('्'): a = a[:-1]
        return a[:-1] if len(a) > 2 else a
    return any(core(a) in span for a in alts)
