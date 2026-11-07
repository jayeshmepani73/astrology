"""Reproducible pass3 delta over frozen pass2; never imports destructive older builders."""
from pathlib import Path
import json,re,copy,collections
from pass3_atomicity import SPLITS,UNRESOLVED,REFERENCES
from pass3_evidence import SRC,emit,emit_scan_supplement
P=Path(__file__).resolve().parent
D=json.loads((P/'revisions/pass2_snapshot/rules.json').read_text())
BASE={r['id']:copy.deepcopy(r) for a in D.values() for r in a['rules']}
R={r['id']:r for a in D.values() for r in a['rules']}
ID_ACTIVITY={r['id']:aid for aid,a in D.items() for r in a['rules']}
REASONS=collections.defaultdict(list)
def changed(r,why):
 r['revision']='pass3';r['change_status']='changed_pass3';r['supersedes']=r['id']+'@pass2';REASONS[r['id']].append(why)
# Nine old unchecked OCR records. These are all KP, not nine still-unchecked Raman records.
CHECKS={'PROPERTY_PURCHASE-001':[142],'SURGERY_MEDICAL-001':[192],'STARTING_MEDICINE-003':[190,191,192],'DIKSHA-001':[91,92],'DIKSHA-002':[91,92],'DIKSHA-003':[91,92,93,94],'DEBT_REPAYMENT-002':[195],'MEDICINE_PREPARATION-001':[193],'UPAKARMA-001':[87,88,89,90]}
for rid,pages in CHECKS.items():
 r=R[rid];r['status']='T';r['scan_pages']=pages;r['scan_verification']='Visually read physical scan page(s), not merely OCR comparison';r['source_witness_id']='kalaprakashika_iyer_scan';changed(r,'Original O assertion visually checked against KP scan; quotation remains Interp. unless explicitly transcribed.')
r=R['UPAKARMA-001'];r.update(record_type='source_index',atomicity='source_index_not_a_condition',interpretation='Chapter IX printed57–60/PDF87–90 visually read in pass3. This retained ID is a SOURCE INDEX, not an election condition; extracted individual prescriptions are new pass3 records.')
# Review every one of the192 old not_reviewed records; do not claim ambiguous compounds solved.
AUDIT=[]
for rid,old in BASE.items():
 if old.get('atomicity')!='not_reviewed':continue
 r=R[rid];aid=ID_ACTIVITY[rid]
 if rid in SPLITS:
  children=[]
  for i,(factor,interp) in enumerate(SPLITS[rid],1):
   cid=f'{rid}-P3C{i:02d}';ch=copy.deepcopy(r)
   for k in ['split_children','supersedes','change_kinds']:ch.pop(k,None)
   ch.update(id=cid,factor=factor,interpretation=interp,record_type='atomic_condition_evidence',atomicity='single_condition_with_inherited_context',revision='pass3',change_status='new_split_child_pass3',split_from=rid,split_from_revision='pass2',condition_context='Retains source, authority, ritual stage, antecedents and limiting context of '+rid+'. Sibling alternatives/authority differences are NOT automatically conjuncts.',execution_status='research_only_scope_compilation_required',quote_scope='Inherited short quotation from retained parent, not independent verification of a new textual witness.')
   if factor=='hora':ch['factor_semantics']='Time-of-day predicate unless interpretation explicitly says planetary hora; future schema should normalize without changing this stable ID.'
   D[aid]['rules'].append(ch);R[cid]=ch;children.append(cid);REASONS[cid].append('Hand-reviewed single condition extracted; retained parent remains authoritative for context.')
  r.update(record_type='source_bundle',atomicity='split_parent_not_executable',split_children=children);changed(r,'Manually split into '+str(len(children))+' conditions; no automatic punctuation splitting.')
  resolution='split_parent'
 elif rid=='UPAKARMA-001':resolution='source_index'
 elif rid in UNRESOLVED:
  r['atomicity']='reviewed_unresolved';r['atomicity_review_note']=UNRESOLVED[rid];changed(r,'Reviewed, but safe complete atomicization unresolved: '+UNRESOLVED[rid]);resolution='reviewed_unresolved'
 elif rid in REFERENCES:
  r['atomicity']='scope_or_crossreference_not_executable';r['atomicity_review_note']='A scope/reference/attribution assertion rather than an independent executable condition; retain original wording.';changed(r,'Reviewed scope or cross-reference, not silently promoted to an executable predicate.');resolution='scope_reference'
 else:
  r['atomicity']='reviewed_single_predicate_or_scoped_table';r['atomicity_review_note']='One factor predicate or alternative-value table after manual review. Lists remain one predicate; qualifications remain in source scope.';changed(r,'Reviewed as one predicate/one scoped alternative-value table; no split needed.');resolution='single_predicate'
 AUDIT.append(dict(id=rid,activity=aid,resolution=resolution,split_children=r.get('split_children',[]),note=r.get('atomicity_review_note','Retained parent and explicitly linked child clauses.')))
# Stable numeric new IDs; skip suffix children and all previous IDs.
NEXT={}
for aid,a in D.items():
 nums=[int(m.group(1)) for r in a['rules'] if (m:=re.fullmatch(re.escape(aid.upper())+r'-(\d+)',r['id']))]
 NEXT[aid]=max(nums,default=0)+1
NEW=[]
def A(aid,factor,text,source,locator,quote='',status='P',**kw):
 n=NEXT[aid];NEXT[aid]+=1;rid=f'{aid.upper()}-{n:03d}';meta=copy.deepcopy(SRC[source]);url=meta['url']
 if source=='GT':
  ch=locator.split('.')[0];url+=ch
  # public chapter pagination, six dozen verses per page
  m=re.search(r'\.(\d+)',locator)
  if m and int(m.group(1))>60:url+='?page='+str((int(m.group(1))-1)//60+1)
 elif source=='AG':url+=str(int(locator.split('.')[0])).translate(str.maketrans('0123456789','०१२३४५६७८९'))
 meta['url']=url
 if source=='NR':
  # Only unambiguously read strings quoted; the remaining visually checked evidence is Interp.
  allowed={'कुजजीवार्कवासरे','पितृपूजनपूर्वकम्','चंद्रताराबलोपेते','दृश्यमाने गुरौ शुक्रे','शान्त्या जीवो बलप्रदः'}
  if quote=='शुभदं जन्मनक्षत्रम्':quote='शुभदं जन्मनक्षत्र'
  elif quote not in allowed:quote=''
 r=dict(id=rid,factor=factor,interpretation=text,interpretation_kind='Interp.',citation=meta['source_work']+' '+locator,chapter_verse=locator,quote=quote,quote_kind=('TRANSCRIBED' if status=='T' else 'VQ') if quote else 'Interp.',status=status,record_type='atomic_condition_evidence',atomicity='single_condition_with_context',revision='pass3',change_status='new_evidence_pass3',execution_status='research_only_scope_compilation_required',source_activity_pair_support='direct_activity',**meta)
 r.update(kw)
 if aid in ['surgery_medical','starting_medicine','medicine_preparation','bath_after_illness','garbhadhana','pumsavana','simantonnayana','annaprashana','jatakarma']:
  r['safety_scope']='Historical ritual/election evidence, not clinically validated medicine, sex selection, prognosis or a reason to delay necessary healthcare. Harmful historical practices are not instructions.'
 if source=='GT':r['verification_scope']='Typed Sanskrit primary-work witness directly read; claimed1910 print ancestry unverified. Do not relabel as1885 scan verification.'
 if source=='NR':
  r['verification_scope']='Direct1906 scan visually read; OCR/XML used only as finding aid.'
  if 'UNVERIFIED' in text:
   r['atomicity']='reviewed_unresolved';r['execution_status']='unverified_textual_reading'
 D[aid]['rules'].append(r);R[rid]=r;NEW.append(rid);REASONS[rid].append('New directly read witness evidence; source scope and uncertainties retained.');return r
emit(A);emit_scan_supplement(A)
# Independent new scan/algorithm addenda, prepared only after viewing.
try:
 from pass3_narada_extra import emit as emit_extra
 emit_extra(A)
except ModuleNotFoundError:pass
# Resolve old source-index links without replacing original ID.
R['UPAKARMA-001']['extracted_record_ids']=[r['id'] for r in D['upakarma']['rules'] if r['id'] in NEW and r['source_work']=='Kalaprakasika']
# Two source-dependent interpretations corrected below only if an explicit edit is needed.
# This file deliberately retains all prior source assertions and unresolved conflicts.
