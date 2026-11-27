"""B106: core-29 Kavyas (Kumarasambhava; Naishadhiyacharita). Full-text sweep with pass8_work/xg.py: no timing rule for any remaining open activity; NF for all."""
import add8,sys,glob
sys.path.insert(0,'pass8_work');import xg
KS='sources/pass5/sa_kAlidAsa-kumArasaMbhava.txt';NS=sorted(glob.glob('sources/pass8/naish/naish_c*.txt'))
NS=[x.split('muhurta_activity_rules/')[-1] for x in NS]
n1={'*':'The calendrical hits are narrative verses where the filter matched inside other words (kṛtau, smṛtau, -ayan). Kum 7.1 (athauṣadhīnām adhipasya vṛddhau tithau ca jāmitraguṇānvitāyām) times the wedding, which is not an open activity here.'}
n2={'*':'Only the mūla (Wikisource cantos 1–22) was searched; the Mallinātha / Nārāyaṇa commentaries are not in the local copy (W).'}
for b,g,f,ed,n in [('B106a_core_kumarasambhava','Kumarasambhava (Kalidasa)',[KS],'GRETIL e-text, Kumārasambhava',n1),('B106b_core_naishadhiya','Naishadhiyacharita with commentary (Mallinatha/Narayana)',NS,'Wikisource e-text of the mūla, cantos 1–22 (Devanagari)',n2)]:
    nf=xg.nf_entries(g,f,b,ed,notes=n);print(g,len(nf))
    if 'dry' not in sys.argv:add8.add(b,dict(source_work=g),[],nf=nf)
