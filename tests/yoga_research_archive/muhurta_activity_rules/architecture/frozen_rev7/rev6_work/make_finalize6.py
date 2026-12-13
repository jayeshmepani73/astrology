"""Generates finalize_rev6.py from finalize_rev5.py (successor script) with rev6 lists."""
import re
from pathlib import Path
P=Path(__file__).resolve().parent.parent
s=(P/'finalize_rev5.py').read_text()
s=s.replace('sources/rev4/','@@SP4@@').replace('sources/rev5/','@@SP5@@')
k="if r.get('rev4_scope'):lines+=['- Scope contract (rev4):\\n```json\\n'+json.dumps(r['rev4_scope'],ensure_ascii=False,indent=2)+'\\n```']"
assert k in s;s=s.replace(k,'@@P4SCOPE@@')
s=s.replace('import rev5_update as U','import rev6_update as U').replace("'ev_batch'+batch","'ev6_batch'+batch")
s=s.replace('rev5','rev6').replace('Rev5','Rev6').replace('REV5','REV6').replace('rev4','rev5').replace('Rev4','Rev5').replace('p4→p5','p5→p6').replace('P5-C','P6-C')
s=s.replace('@@P4SCOPE@@',k+"\n        if r.get('rev5_scope'):lines+=['- Scope contract (rev5):\\n```json\\n'+json.dumps(r['rev5_scope'],ensure_ascii=False,indent=2)+'\\n```']")
s=s.replace('@@SP4@@','sources/rev4/').replace('@@SP5@@','sources/rev5/')
old="for mf in ['sources/rev4/architecture_read_only_manifest.json','sources/rev5/architecture_read_only_manifest.json']:"
assert old in s;s=s.replace(old,old[:-2]+",'sources/rev6/architecture_read_only_manifest.json']:")
def block(s,start,end,new):
    a=s.index(start);b=s.index(end);return s[:a]+new+s[b:]
s=block(s,'STATED=[','stated=[',(P/'rev6_work/f6_stated.py').read_text())
s=block(s,'CF=[','cf=[',(P/'rev6_work/f6_cf.py').read_text())
s=block(s,"rep=['# Rev6 report'","text('REV6_REPORT.md'",(P/'rev6_work/f6_rep.py').read_text())
s=re.sub(r"'## Rev6 sources','[^']*'","'## Rev6 sources','Vishvakarma Prakasha ch.10, Muhurta Chintamani ch.13 (Wikisource) + Pramitakshara on 13.2 (scan), Yogayatra, Brhatsamhita, Tikanikayatra, AV Parisista, Kauthuma GS, Yajnavalkya, Visnu Smrti, Manu, Gautama, Kausika-paddhati, Brahma/Visnu/Markandeya Puranas, Grhya simanta/return passages, and page-image-checked Samskara Ganapati, Samskara Kaustubha, Jyotirnibandha, Viramitrodaya Samskara Prakasha, Vriddha-Vasishtha Samhita. See source_editions_rev6.md and text_checklist_rev6.md.'",s)
(P/'finalize_rev6.py').write_text(s)
s=(P/'finalize_rev6.py').read_text()
R_=[("previous_status=old,new_status=st,status=st,","previous_status=old,new_status=st,status=st,rev5_status=old,rev6_status=st,"),
("['blocker_id','activity','level','factor','classification','previous_status','new_status',","['blocker_id','activity','level','factor','classification','rev5_status','rev6_status',"),
("'Previous: '+x['previous_status']+' → New: **'","'Rev5: '+x['previous_status']+' → Rev6: **'"),
("'|Text|Group|Status|Rev6 records|","'|Text|Group|Rev5 status|Rev6 status|Rev6 records|"),
("cm.append('|'+t['text']+'|'+t['group']+'|'+t['status']+'|'+str(n)+'|'+t['note'].replace('|','/')+'|'","cm.append('|'+t['text']+'|'+t['group']+'|'+t.get('rev5_status','new')+'|'+t['status']+'|'+str(n)+'|'+(t.get('rev6_note') or t['note']).replace('|','/')+'|'"),
]
for a,b in R_:
    assert a in s,a
    s=s.replace(a,b)
s=s.replace("'|---|---|---|---:|---|---|']","'|---|---|---|---|---:|---|---|']",1)
(P/'finalize_rev6.py').write_text(s)
