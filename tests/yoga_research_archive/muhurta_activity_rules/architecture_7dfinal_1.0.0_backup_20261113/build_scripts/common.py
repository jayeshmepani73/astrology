import json,re,collections
from pathlib import Path
ROOT=Path('/workspace/research/muhurta_activity_rules/architecture')
S=ROOT/'frozen_pass7d'   # PASS7D: build ONLY from the frozen 7D state (rules, precedence_pass7, conflicts_pass7/7d, factor matrix)
S7=ROOT/'frozen_pass7'    # files PASS7D did not re-issue (precedence/conflicts pass4-6, star bindings, sources) - byte-identical to the research dir at freeze time
RAW=json.loads((S/'rules.json').read_text())
ALL={r['id']:r for a in RAW.values() for r in a['rules']}
ACT_OF={r['id']:a for a,v in RAW.items() for r in v['rules']}
NON_SELECTION={'procedure','deity','ritual_location','ritual_direction','sequence','calendar_recording'}
MODERN={'choghadiya','rahu_kala','yamaganda','gulika','hora','holashtak','varjyam','dur_muhurta','dwi_tri_pushkara','kharmas'}
NONRES={'general_entry_rule_entry_type_not_specified','general_rule_all_acts_scope_stated_by_source','general_rule_auspicious_acts_scope_stated_by_source','narrative_attestation_not_rule','cross_reference_interp','related_rite_context_not_activity_named','general_rule_no_activity_scope_stated','related_neonatal_period_not_day_named','general_grhya_paribhasha_not_activity_named','contextual_activity','contextual_activity_only'}
ALIASES={'Brahmavaivartapurana Prakrtikhanda':'Brahmavaivartapurana','Jyotirnibandha (Shivaraja)':'Jyotirnibandha','Jyotirnibandha Simantonnayana v8 quoting Kaladipika':'Jyotirnibandha','Brahmakarmasamuccaya Samskarakanda21 procedure':'Baudhayaniya Brahmakarmasamuccaya','Brahmakarmasamuccaya Samskarakanda21 quoting Samskararatnamala':'Baudhayaniya Brahmakarmasamuccaya','VrddhaVasisthaSamhita':'Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)','Naradasamhita blog witness':'Narada Samhita (Jyotisha)','Drik Shashthi-puja Hindi note':'Drik','Drik Shashthi-puja note':'Drik','Drik 2026 griha-pravesha notes':'Drik','Nirnayasindhu III purvardha':'Nirnayasindhu'}
def work_key(w):
    k=re.sub(r'[\s]*[0-9][0-9.–\-]*(\s*[0-9.–\-]+)*$','',w).strip()
    k=re.sub(r'\s+v\d+.*$','',k) if k.startswith('Jyotirnibandha Simanton') else k
    return ALIASES.get(k,ALIASES.get(w,k))
def active(r):return r['record_type']!='source_bundle' and r.get('rule_architect_exclusion') is not True
ALIASES.update({'Brhat Samhita':'Brhat Samhita (Varahamihira)','Kalaprakasika X printed61 / PDF':'Kalaprakasika','Kalaprakasika XXI printed112 / PDF':'Kalaprakasika','Muhurta Martanda':'Muhurta Martanda (Narayana)','Visnu Purana':'Vishnu Purana','VrddhaVasisthaSamhita Raina vol1 printed203/PDF':'Vasishtha Samhita (Vriddha-Vasishtha, jyotisha)','Yajnavalkyasmrti Lekhyaprakarana':'Yajnavalkya Smrti','Jyotirnibandha Go-kraya-vikraya-adi section v':'Jyotirnibandha','Drik Hora':'Drik','Drik 2026 vehicle calendar':'Drik','Drik vehicle purchase notes':'Drik'})
def layer(r):
    if r.get('commentary_layer') or 'commentary layer' in r.get('edition',''):return 'commentary'
    return 'root'
def edition_family(r,wk):
    if wk=='Muhurta Ganapati':return '1885_naval_kishore_scan' if '1885' in r['edition'] else '1910_claimed_typed'
    return 'single'
def is_mediated(r):return r.get('witness_relationship')=='mediated_quotation' and bool(r.get('attributed_authority'))
def source_key(r):
    """PASS7D J-15 (relayed by J): a mediated quotation is a different source from its host text -> its own profile,
    '<host work> quoting <attributed authority>'; never combined with the host's own rules."""
    wk=work_key(r['source_work'])
    if is_mediated(r):wk=wk+' quoting '+re.sub(r'[\s]*[0-9][0-9.–\-]*$','',r['attributed_authority']).strip()
    return wk
def profile_id(r):
    wk=source_key(r);return f"{ACT_OF[r['id']]}::{wk}::{edition_family(r,work_key(r['source_work']))}::{layer(r)}"
def support_class(r):
    s=r.get('source_activity_pair_support')
    if s is None:return 'LEGACY_ACTIVITY_FILED_UNTAGGED'
    if s=='direct_activity':return 'DIRECT_ACTIVITY'
    return 'NON_RESOLVING:'+s
