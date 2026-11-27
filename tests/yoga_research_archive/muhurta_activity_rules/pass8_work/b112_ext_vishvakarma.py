"""B112: extended list — Vishvakarma Prakasha ch.10 (gṛhapraveśa), TransLiteral typed text, śl. 1–105 (61–105 fetched in pass 8 to sources/pass8/vkp/)."""
import add8,sys
sys.path.insert(0,'pass8_work');import xg,ocrrec
G='Vishvakarma Prakasha (ch.10 Grihapravesha)'
P5='sources/pass5/';F=[P5+'vishvakarma_sanskrit_1_20.txt',P5+'vishvakarma_sanskrit_21_40.txt',P5+'vishvakarma_sanskrit_41_60.txt','sources/pass8/vkp/vk_61_80.txt','sources/pass8/vkp/vk_81_105.txt']
def r(lc,v,a,f,q,interp,pol='prescribe',tag='direct_activity',**kw):
    d=ocrrec.mk(lc,'VKP',a,f,q,tag,'Vishvakarma Prakasha ch.10 (gṛhapraveśa-vidhi)','VKP: '+interp,pol,ocr=False,**kw)
    d['cv']='10.%s'%v;d['citation']='Vishvakarma Prakasha 10.%s (TransLiteral typed text)'%v;return d
X='नित्ययाने गृहे जीर्णे प्राशने परिधानके';XC='वधूप्रवेशे मांगल्ये न मौढ्यं गुरुशुक्रयोः'
R=[r(F[0],'4','vastu_shanti','event_relative_day','दद्याद्दीपं पूर्वदिने वास्तुपूजां ततश्चरेत','on the day before the house-entry give the lamp and then do the vāstu-pūjā (with bali, 10.2–7).'),
 r(F[1],'27','vastu_shanti','nakshatra','वास्तुपूजनमेतेषु नक्षत्रेषु करोति यः','whoever does the vāstu-pūjana under Citrā, Śatabhiṣaj, Svāti, Hasta, Puṣya, Punarvasu, Rohiṇī, Revatī, Mūla, Śravaṇa, Uttaraphalgunī, Dhaniṣṭhā, Uttarāṣāḍhā, Uttarabhādrapadā, Aśvinī, Mṛgaśiras and Anurādhā gains prosperity.',context_quote='चित्रा शतभिषा स्वाती हस्तः पुष्यः पुनर्वसुः'),
 r(F[1],'28','annaprashana','guru_shukra_asta',X,'for prāśana (feeding), among others, the combustion of Jupiter and Venus is not a fault.','exempt',context_quote=XC),
 r(F[1],'28','new_clothes','guru_shukra_asta',X,'for putting on (new) garments the combustion of Jupiter and Venus is not a fault.','exempt',context_quote=XC),
 r(F[1],'28','bride_entry','guru_shukra_asta',XC,'for the bride\'s entry the combustion of Jupiter and Venus is not a fault.','exempt')]
NOTE={'*':'Ch.10 (105 ślokas) treats only house entry (gṛhapraveśa) and its vāstu-pūjā; no time stated for this activity (read in full).'}
if __name__=='__main__':
    acts={x['activity'] for x in R}
    nf=xg.nf_entries(G,F,'B112_ext_vishvakarma','Vishvakarma Prakasha ch.10, TransLiteral Foundation typed text, śl. 1–105 (complete chapter)',done=acts,notes=NOTE,ss='extended_list',readmsg={a:'chapter 10 śl. 1–105 read in full (1–60 pass 5, 61–105 fetched pass 8)' for a in xg.nfb.open_acts(G,'x')})
    print(len(R),len(nf))
    if 'dry' in sys.argv:sys.exit()
    add8.add('B112_ext_vishvakarma',dict(source_work=G,source_class='vastu',text_type='typed e-text',edition='Vishvakarma Prakasha ch.10, TransLiteral Foundation typed text (śl. 1–105)',url='https://www.transliteral.org/pages/i100409052818/view',witness='typed witness',source_set='extended_list',core_29_text=None),R,nf=nf)
