"""7D-FINAL-1.0.2 (relayed by J): day-count origin for every record that counts days from an event.
Step 1: each record's own source text was searched in the frozen corpus for a stated counting origin
(जन्मदिनात्, सूतिकादिनात्, जन्मतः, प्रसवाद्, आरभ्य, "birth day as the first", "from birth", "including the day of birth").
Where a text names the event but not whether the event day is day 0 or day 1, the origin is NOT stated (for that part).
Step 2: no stated origin -> DUAL_READING: reading A = the event day is day 1 (ordinal = elapsed + 1);
reading B = the next day is day 1 (ordinal = elapsed); elapsed = candidate civil date - event civil date in whole days (exact integer).
Same verdict under A and B -> that verdict; different -> VARIANT 'counting origin not stated in text' with both outcomes, no default.
Never the caller's convention. Every search phrase below is pinned by sha256 of the phrase and of the frozen file (validate.py re-checks)."""
import hashlib, copy
from pathlib import Path
ARCH = Path(__file__).resolve().parent.parent
CANDIDATE = 'candidate.civil_date'
LABEL = 'counting origin not stated in text'
READINGS = {'A': {'label': 'the event day is day 1', 'ordinal': 'elapsed + 1'}, 'B': {'label': 'the next day is day 1 (the event day is day 0)', 'ordinal': 'elapsed'}}
DAY_BOUNDARY = ('NOT_STATED_IN_TEXTS: no searched text states where a civil day begins (sunrise, midnight or other) for these counts. The caller declares both civil dates '
                'under one boundary of its choice; elapsed = date(candidate) - date(event) in whole days (proleptic Gregorian day numbers, exact integers). '
                'Night-time conditions (sixth night, first watch of the night) take the civil date the caller assigns to the candidate instant (flagged).')
EVENTS = {
 'birth': {'event_date_field': 'birth.civil_date', 'ordinal_field': 'birth.day_ordinal', 'old_field': 'birth.relative_day', 'event': 'birth of the child'},
 'previous_departure': {'event_date_field': 'travel.previous_departure_civil_date', 'ordinal_field': 'travel.day_ordinal_from_previous_departure', 'old_field': 'travel.days_since_previous_departure', 'event': 'departure (निर्गम) of the previous journey'},
 'return_entry': {'event_date_field': 'travel.return_entry_civil_date', 'ordinal_field': 'travel.day_ordinal_from_return_entry', 'old_field': 'travel.days_since_return_entry', 'event': 'entry (प्रवेश) on return'},
}
RENAME = {v['old_field']: v['ordinal_field'] for v in EVENTS.values()}
F7 = 'frozen_pass7'
def P(tree, file, phrase, what): return {'tree': tree, 'file': file, 'phrase': phrase, 'what': what}
BKS = 'pass2/brahmakarma_21.txt'; T5 = 'pass5/scan_checks/transcriptions_pass5.txt'; T6 = 'pass6/scan_checks/transcriptions_pass6.txt'
SGD = 'pass5/samskara_ganapati_djvu.txt'; SKD = 'pass5/samskara_kaustubha_djvu.txt'; MC = 'pass6/typed/mc_raw.txt'; PD = 'pass2/piyushadhara_djvu.txt'
VPS = 'pass5/vishvakarma_sanskrit_1_20.txt'; VPH = 'pass5/vishvakarma10_1_20.txt'; VVS = 'pass2/vasishtha1_djvu.txt'; GUJ = 'pass5/gujarat_chhathi_lead.html'
SG_NOTE = ('Same printed page (Samskara Ganapati pdf 507 = printed 449) also quotes Nibandhasara "जातादिपञ्चके षष्ठे निशीथे बलिमाहरेत्" ("after the five [days] beginning with the birth, at the sixth midnight"), '
           'which reads as inclusive counting for Nibandhasara\'s own sixth-night rule; it is another quoted authority, and no record models that line, so it is not applied to this record (J-23).')
SK_NOTE = ('Samskara Kaustubha glosses the first-day exemption "तत्र प्रथमे नैमित्तिकश्राद्धादौ" (the first day: for the occasional shraddha etc.); it does not state whether the birth day is day 1, so the origin stays NOT_STATED (J-22).')
ORIGIN = {
 'CRADLING-001-P3C01': dict(event='birth', named=None, pins=[P(F7, MC, 'दन्तार्कभूपधृतिदिङ्मितवासरे', 'record quote: day numbers only, no event, no origin')],
     searched=[MC, PD], note='MC 5.15 and the Piyushadhara ("एतन्मितदिवसेषु") give day numbers only; the Prayogaparijata/Dharmasindhu line gives no origin in Sanskrit; the Marathi "जन्मदिवसापासून" is a modern translation; Kalaprakashika "after its birth" is another work in English and names the event only (1.0.1 search, repeated).'),
 'CHHATHI_SHASHTHI_PUJA-005': dict(event='birth', named='शिशुजननात्', pins=[P(F7, BKS, 'शिशुजननात्षष्ठे सप्तमे वाह्नि', 'event named (ablative "from the birth of the child"); day 0 / day 1 not stated')], searched=[BKS], note=None),
 'CHHATHI_SHASHTHI_PUJA-007': dict(event='birth', named=None, pins=[], searched=['frozen_pass7d/rules.json (record quote only; the Drik page is not in the frozen corpus)'], note='Modern webpage; quote "किसी विशेष मुहूर्त की आवश्यकता नहीं होती है।" states no day and no origin; the sixth day is the record interpretation.'),
 'CHHATHI_SHASHTHI_PUJA-013': dict(event='birth', named='जन्मतः', pins=[], searched=['frozen_pass7d/rules.json (record quote; Muhurta Ganapati ch.14 is not in the frozen corpus — only ch.23 and 1885 OCR pages without ch.14)'], note='Quote "जन्मतः पंचमे घस्रे" names the event ("from birth", one of J\'s example phrases) but not whether the birth day is day 0 or day 1 -> treated as NOT stated for that part.'),
 'CHHATHI_SHASHTHI_PUJA-015': dict(event='birth', named='जन्मतः (same verse, MG 14.42)', pins=[], searched=['frozen_pass7d/rules.json (record quote; MG ch.14 not frozen)'], note='"षष्ठेह्नि षष्ठिका पूज्या": day number only; the event is named in the same verse ("जन्मतः"), origin not stated.'),
 'CHHATHI_SHASHTHI_PUJA-017': dict(event='birth', named='જન્મ પછી', pins=[P(F7, GUJ, 'sixth day after a child is born', 'a different page (All About Gujarat lead, not the Vishwakosh entry): names the event, origin not stated')],
     searched=['frozen_pass7d/rules.json (record quote; the Vishwakosh entry is not frozen)', GUJ], note='Quote "જન્મ પછી છઠ્ઠીના દિવસે" ("after birth, on the day of the Chhathi") names the event; whether the birth day counts is not stated.'),
 'CHHATHI_SHASHTHI_PUJA-018': dict(event='birth', named='शिशुजननात्', pins=[P(F7, BKS, 'शिशुजननात्षष्ठे सप्तमे वाह्नि', 'same BKS sentence as -005: event named, origin not stated')], searched=[BKS], note=None),
 'CHHATHI_SHASHTHI_PUJA-021': dict(event='birth', named=None, pins=[P(F7, T5, 'पञ्चमे षष्ठे च दिने षष्ठे एव वा', 'record quote: day numbers only')], searched=[T5, SGD], note='The full DjVu text of the same book was searched for जन्मदिनात्/जन्मदिवसात्/जननादारभ्य/प्रसवात्/जातादि: the hits are other rites or other quoted authorities (Rajamartanda birth-month rule "आरभ्य जन्मदिवसात्", Paraskara naming "प्रसवाद्दशम्यां रात्र्यामतीतायाम्", Nibandhasara "जातादिपञ्चके"), none in this record\'s clause.'),
 'CHHATHI_SHASHTHI_PUJA-032': dict(event='birth', named='जननाशौच', pins=[P(F7, T5, 'जननाशौचमध्ये प्रथमपञ्चमषष्ठदशमदिनेषु', 'counts days within the birth impurity; whether the birth day is the first is not stated')], searched=[T5, SGD], note=None),
 'CHHATHI_SHASHTHI_PUJA-039': dict(event='birth', named='सूतके पुत्रजन्मनि', pins=[P(F7, T6, 'प्रथमे दिवसे षष्ठे दशमे चैव सर्वदा । त्रिष्वाशौचं न कुर्वीत सूतके पुत्रजन्मनि', 'event named (birth impurity of a son); origin not stated')], searched=[T6, SGD], note=SG_NOTE),
 'CHHATHI_SHASHTHI_PUJA-040': dict(event='birth', named=None, pins=[P(F7, T6, 'दद्यात्तु प्रथमे हेम षष्ठे वा सप्तमेऽपि वा', 'day numbers only')], searched=[T6, SGD], note=SG_NOTE),
 'CHHATHI_SHASHTHI_PUJA-044': dict(event='birth', named=None, pins=[P(F7, T6, 'रक्षणीया तथा षष्ठी निशा तत्र विशेषतः', 'night number only')], searched=[T6, SGD], note=SG_NOTE),
 'CHHATHI_SHASHTHI_PUJA-046': dict(event='birth', named='जननात्', pins=[P(F7, T6, 'जननात्सप्तमे वाऽह्नि मृत्युरायाति घातकः', 'event named ("from birth"); origin not stated')], searched=[T6, SGD, BKS], note=SG_NOTE),
 'CHHATHI_SHASHTHI_PUJA-049': dict(event='birth', named=None, pins=[P(F7, T6, 'पंचमादिदिने रात्रेः प्रथमयामे', 'day number only'), P(F7, SKD, 'तचप्रथमेनैमित्तिकश्राद्धादौ', 'SK gloss of the first day (OCR): no origin')], searched=[T6, SKD], note=SK_NOTE),
 'CHHATHI_SHASHTHI_PUJA-050': dict(event='birth', named=None, pins=[P(F7, T6, 'चकारात्पंचमाष्टमयोरपि', 'day numbers only'), P(F7, T6, 'प्रथमेहनिषष्ठेवादशमेचैवसर्वदा', 'the first/sixth/tenth line it extends: no origin')], searched=[T6, SKD], note=SK_NOTE),
 'TRAVEL-093': dict(event='previous_departure', named='निर्गमात्', pins=[P(F7, VPS, 'निर्गमान्नवमे वर्षे मासे वा दिवसेऽपि वा', 'event named ("from the departure"); origin not stated'), P(F7, VPH, 'नवम दिनमें', 'Hindi tika "यात्राके समयसे … नवम दिनमें": names the event, origin not stated (modern gloss)')], searched=[VPS, VPH], note='Only the day part is a day count. The year and month parts stay caller-declared integers (travel.years_since_previous_departure, travel.months_since_previous_departure) — not changed in 1.0.2 (J-25).'),
 'TRAVEL-094': dict(event='return_entry', named='प्रवेशात्', pins=[P(F7, VVS, 'नवमदिनं प्रवेशाद्यत्प्रयाण नवमी च नवमदिनम्', 'event named ("from the entry"); origin not stated'), P(F7, VVS, 'प्रवेश से नवमदिन प्रयाण नवमी', 'Hindi gloss: same, no origin')], searched=[VVS], note=None),
}
DAY_RECORDS = sorted(ORIGIN)
# records that count days but are NOT included (reason per record); see SPEC §0.2g
NOT_INCLUDED = {
 'CHHATHI_SHASHTHI_PUJA-001': 'counts days from birth (षष्ठाहे) but NON_RESOLVING_EVIDENCE (narrative/PASS7B tag); no model is attached',
 'CHHATHI_SHASHTHI_PUJA-002': 'counts days (एकविंशतिवासरे) but NON_RESOLVING_EVIDENCE; no model',
 'CHHATHI_SHASHTHI_PUJA-004': 'counts days (षष्ठाहे) but NON_RESOLVING_EVIDENCE; no model',
 'CHHATHI_SHASHTHI_PUJA-034': 'narrative (Brahma Purana), NON_RESOLVING_EVIDENCE',
 'CHHATHI_SHASHTHI_PUJA-035': 'narrative (Vishnu Purana), NON_RESOLVING_EVIDENCE',
 'CRADLING-002': 'counts days from birth (Muhurta Ganapati 18/12/16/10/32) but NOT_FORMALIZED (FACTOR_KIND_NOT_ENUMERABLE); formalizing it is a new modelling step (J-24)',
 'KARNAVEDHA-008': 'counts days from birth (12th/16th) but NOT_FORMALIZED; an alternative to the month option KARNAVEDHA-009 (not formalized) (J-24)',
 'KARNAVEDHA-001-P3C01': 'जन्माहात् … दिवसे names the event, but the record is NOT_FORMALIZED (unparsed month/year/weekday/star parts)',
 'NISHKRAMANA-007': 'जन्मतो द्वादशाहे वा names the event, but NOT_FORMALIZED (alternative to the fourth month)',
 'NISHKRAMANA-001-P3C01': 'NOT_FORMALIZED (fourth month or twelfth day)',
 'NAMKARANA-016': 'eleventh day, event not stated in the record; NOT_FORMALIZED (variant group P3-C04)',
 'NAMKARANA-017': 'tenth day, event not stated in the record; NOT_FORMALIZED (variant group P3-C04)',
 'NAMKARANA-001': 'NOT_FORMALIZED (varna-category day lists; historical categories)',
 'NAMKARANA-006': 'NOT_FORMALIZED (modern; "otherwise auspicious day")', 'NAMKARANA-013': 'NOT_FORMALIZED (procedure condition)', 'NAMKARANA-014': 'NOT_FORMALIZED (hedged second half)',
 'NAMKARANA-018': 'NOT_FORMALIZED (custom alternative)', 'NAMKARANA-019': 'end of sutaka, no day number', 'NAMKARANA-026': 'NOT_FORMALIZED; "dvādaśyām" may be a tithi',
 'JATAKARMA-010': 'NOT_FORMALIZED; alternative to "at birth" (JATAKARMA-009), which is not a day count',
 'GRIHA_PRAVESH_AFTER_TRAVEL-026': 'same verse as TRAVEL-093 (निर्गमान्नवमे … दिवसे) but NOT_FORMALIZED in its profile (J-24)',
 'GRIHA_PRAVESH_AFTER_TRAVEL-088': 'defines pravesha-navami (नवमदिनं निर्गमतः); the prohibited act (यात्रायाम्) is a journey, not an entry; NOT_FORMALIZED',
 'GRIHA_PRAVESH_NEW-105': '"निर्गमनादिकः" (departure etc.) leaves the event open; NOT_FORMALIZED',
 'BRIDE_ENTRY-012': 'counts days from the wedding but the quote ("…daśame saptame dine") does not carry the 6th/8th days of the interpretation; NOT_FORMALIZED',
 'BRIDE_ENTRY-003': 'NOT_FORMALIZED (inclusive/exclusive sixteenth-day endpoint not repaired)',
 'TRAVEL-052': 'NOT_FORMALIZED (verbatim conflict, unresolved)',
 'GARBHADHANA-013': 'counts menstrual days/nights from onset; NOT_FORMALIZED (night counting, menstrual epoch)', 'GARBHADHANA-017': 'as GARBHADHANA-013',
 'SIMANTONNAYANA-088': 'previous day / next day (adjacent-day order, boolean ritual.nandimukha_on_previous_day); not a count from an event',
 'SAGAI_VAGDANA-047': 'event-relative (death after vagdana) but no day count', 'VIVAH-186': 'event-relative (death after vagdana) but no day count; period not stated',
}
def pin(p):
    f = ARCH / p['tree'] / 'sources' / p['file']; b = f.read_bytes(); t = b.decode('utf-8')
    n = t.count(p['phrase'])
    if n < 1: raise ValueError('DAYCOUNT_PHRASE_NOT_FOUND:%s' % p['phrase'])
    return dict(p, occurrences=n, phrase_sha256=hashlib.sha256(p['phrase'].encode()).hexdigest(), file_sha256=hashlib.sha256(b).hexdigest())
def rename(n):
    if n is None: return None
    if isinstance(n, list): return [rename(x) for x in n]
    if not isinstance(n, dict): return n
    out = {}
    for k, v in n.items():
        if k in ('field', 'left', 'right') and v in RENAME: out[k] = RENAME[v]
        else: out[k] = rename(v)
    return out
def day_count(rid):
    o = ORIGIN[rid]; ev = EVENTS[o['event']]
    return {'event': o['event'], 'event_description': ev['event'], 'event_date_field': ev['event_date_field'], 'candidate_date_field': CANDIDATE, 'ordinal_field': ev['ordinal_field'],
            'origin_convention': 'NOT_STATED', 'evaluation': 'DUAL_READING', 'readings': READINGS, 'variant_label': LABEL, 'default_reading': None,
            'event_named_in_text': o['named'], 'origin_statement': None, 'origin_statement_pins': [],
            'search': {'files': o['searched'], 'pins': [pin(p) for p in o['pins']], 'result': 'ORIGIN_NOT_STATED' if not o['named'] else 'EVENT_NAMED_DAY0_OR_DAY1_NOT_STATED', 'note': o['note']},
            'day_boundary': DAY_BOUNDARY, 'decided_by': 'J (relayed by J, 7D-FINAL-1.0.2): no caller convention; dual reading when no text states the origin'}
ENDPOINT = 'DAY_ORDINAL derived from two caller-declared civil dates under reading A (elapsed+1) and reading B (elapsed); counting origin NOT_STATED_IN_TEXTS; day boundary NOT_STATED_IN_TEXTS'
def apply(rid, model):
    """Rename the old caller-convention day field to the derived ordinal and attach the day_count block (in place)."""
    if model is None or rid not in ORIGIN: return model
    for k in ('predicate', 'applicability'): model[k] = rename(model[k])
    if model.get('alternatives'): model['alternatives'] = {a: rename(p) for a, p in model['alternatives'].items()}
    model['day_count'] = day_count(rid); model['endpoints'] = ENDPOINT
    return model
def derived_fields():
    return {ev['ordinal_field']: {'type': 'integer', 'derived': True, 'minimum': 0, 'event': k, 'event_date_field': ev['event_date_field'], 'candidate_date_field': CANDIDATE,
            'readings': READINGS, 'not_a_caller_input': 'computed by the evaluator from the two civil dates under each reading; a caller-supplied value is ignored (unregistered key)'} for k, ev in sorted(EVENTS.items())}
def date_fields():
    d = {CANDIDATE: {'type': 'civil_date', 'note': 'civil date (proleptic Gregorian, "YYYY-MM-DD") the caller assigns to the candidate instant; day boundary NOT_STATED_IN_TEXTS (caller-declared, same boundary for both dates)'}}
    for k, ev in sorted(EVENTS.items()):
        d[ev['event_date_field']] = {'type': 'civil_date', 'note': 'civil date ("YYYY-MM-DD") of the %s; must not be later than candidate.civil_date (else INVALID_FACTS)' % ev['event']}
    return d
def _day_conds(n, f, acc, path='predicate'):
    if not isinstance(n, dict): return acc
    if n.get('op') == 'MEMBER' and n.get('field') == f: acc.append({'where': path, 'op': 'MEMBER', 'ordinals': sorted(n['values'])})
    elif n.get('op') == 'GE' and n.get('field') == f: acc.append({'where': path, 'op': 'GE', 'minimum_ordinal': n['threshold']})
    elif n.get('op') == 'EQ_FIELDS' and f in (n.get('left'), n.get('right')): acc.append({'where': path, 'op': 'EQ_FIELDS', 'other_field': n['right'] if n['left'] == f else n['left']})
    for i, a in enumerate(n.get('args') or []): _day_conds(a, f, acc, path + '.args[%d]' % i)
    if n.get('arg'): _day_conds(n['arg'], f, acc, path + '.arg')
    return acc
def divergence(model):
    """Exact integers: elapsed e = candidate - event (days). Reading A ordinal = e+1, reading B ordinal = e. A condition on the ordinal diverges at e iff it holds for one ordinal and not the other."""
    f = model['day_count']['ordinal_field']; conds = []
    _day_conds(model['predicate'], f, conds)
    for k, a in sorted((model.get('alternatives') or {}).items()): _day_conds(a, f, conds, 'alternatives.' + k)
    out = []
    for c in conds:
        if c['op'] == 'MEMBER':
            S = set(c['ordinals']); top = max(S) + 1
            a_true = sorted(e for e in range(0, top + 1) if e + 1 in S); b_true = sorted(e for e in range(0, top + 1) if e in S)
            div = sorted(set(a_true) ^ set(b_true))
            out.append(dict(c, elapsed_true_under_A=a_true, elapsed_true_under_B=b_true, diverging_elapsed=div, can_diverge=bool(div)))
        elif c['op'] == 'GE':
            k = c['minimum_ordinal']
            out.append(dict(c, elapsed_true_under_A='elapsed >= %d' % (k - 1), elapsed_true_under_B='elapsed >= %d' % k, diverging_elapsed=[k - 1], can_diverge=True))
        else:
            out.append(dict(c, note='compares the ordinal with a caller-declared text day number (%s); diverges wherever the ordinal differs between readings, i.e. at every elapsed value where exactly one of e+1, e equals it' % c['other_field'], can_diverge=True))
    return out
_apply0 = apply
def apply(rid, model):
    m = _apply0(rid, model)
    if m is not None and rid in ORIGIN:
        dv = divergence(m); m['day_count']['divergence'] = dv; m['day_count']['readings_can_diverge'] = any(d['can_diverge'] for d in dv)
    return m
