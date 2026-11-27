"""B104: core-29 Rgveda and Atharvaveda Samhitas: full-text sweep with pass8_work/xg.py; no timing rule for any remaining open activity; NF for all."""
import add8,sys
sys.path.insert(0,'pass8_work');import xg
RV='sources/pass5/gretil_txt/sa_Rgveda-edAufrecht.txt';AV='sources/pass5/gretil_zip/1_sanskr/1_veda/1_sam/avs___u.htm'
N1={'*':'The calendrical hits are hymn verses where the filter matched inside other words (e.g. -ayanta verb endings, samṛtau, vṛtau, nṛtau); the Saṃhitā states no rule of time for this activity.'}
N2=dict(N1);N2['yajna_havan']='The calendrical hits are hymn verses (filter matches inside -ayanta etc.); AVŚ 7.80.4 praises the full moon as the first worthy of sacrifice (paurṇamāsī prathamā yajñiyāsīt), a eulogy rather than a timing rule.'
for b,g,f,ed,n in [('B104a_core_rgveda','Rgveda Samhita',RV,'GRETIL e-text, Ṛgveda ed. Aufrecht',N1),('B104b_core_atharvaveda','Atharvaveda Samhita (Saunaka)',AV,'GRETIL e-text, Atharvaveda Śaunaka (avs___u.htm)',N2)]:
    nf=xg.nf_entries(g,[f],b,ed,notes=n);print(g,len(nf))
    if 'dry' not in sys.argv:add8.add(b,dict(source_work=g),[],nf=nf)
