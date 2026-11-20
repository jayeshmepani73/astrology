import sys,re,lib8,ep_units,glob
from lib8 import P
ACT={'vivah':r'vivāh|pāṇigrahaṇ|pāṇiṃ (grah|gṛh)|udvāh','royal_coronation':r'abhiṣek|abhiṣic|yauvarājy','travel':r'prayāṇ|prasthān|yātrā|prayāsy|niryā','upanayana':r'upanay|upanīt','jatakarma':r'jātakarm','namkarana':r'nāmakaraṇ|nāmadheya|nāma cakr','mundan_chudakarana':r'caul|cūḍākarm','griha_pravesh_new':r'praveś(a|ay)|praviveś|gṛhapraveś','simantonnayana':r'sīmant','annaprashana':r'annaprāśan','yajna_havan':r'dīkṣ'}
NAK=r'puṣy|tiṣy|rohiṇ|mṛgaśir|ārdr|punarvas|āśleṣ|magh|phalgun|hast[aeāo]|citr[aāe]|svāt|viśākh|anurādh|jyeṣṭh|mūl[ae]|āṣāḍh|śravaṇ|dhaniṣṭh|śraviṣṭh|śatabhiṣ|proṣṭhapad|bhādrapad|revat|aśvin|bharaṇ|kṛttik|abhijit|nakṣatr|muhūrt|tithi|pañcam|daśam|pūrṇimā|paurṇamās|amāvās|śuklapakṣ|kṛṣṇapakṣ|uttarāyaṇ|dakṣiṇāyan|lagn|maitr[eaā] muhūrt|vijay[eao] muhūrt|horā'
def N(s):return lib8.translit(s)
files={'Mahabharata':sorted(glob.glob(str(P/'sources/pass5/gretil_zip/1_sanskr/2_epic/mbh/mbh_*_u.htm'))),'Valmiki Ramayana':[str(P/'sources/pass5/gretil_zip/1_sanskr/2_epic/ramayana/ram_1-7u.htm')],'Brahma Purana':[str(P/'sources/pass5/gretil_zip/1_sanskr/3_purana/brahmap/brahmpau.htm')]}
w=sys.argv[1]
tot=0
for f in files[w]:
    lc=f.replace(str(P)+'/','');U=ep_units.units(lc)
    for i,(c,t) in enumerate(U):
        tt=N(t)
        for a,p in ACT.items():
            if re.search(p,tt):
                win=' '.join(N(U[j][1]) for j in range(max(0,i-1),min(len(U),i+2)))
                m=re.search(NAK,win)
                if m:tot+=1;print(a,'|',lc.split('/')[-1],c,'|',tt[:170],'|| T:',m.group(0))
print('TOTAL',tot)
