"""Core group sweep (pass 8, B101 on). python3 csweep.py GROUPSUBSTR file1,file2 [N] [act1,act2]
Per open activity of the core-29 group: hits of the activity regex (kw59.KW, or the narrowed NARROW pattern below) per file,
and the hits that also hold a STRICT calendrical term (STIME, narrower than kw59.TIME, which also matches planet/deity names
such as soma, guru, hasta and so floods dharma texts). Shows up to N STIME hits per file."""
import re,sys,json
sys.path.insert(0,'pass8_work');import kw59,lib8,nfb
STIME=r'nakṣatr|tithi|tithau|muhūrt|parvaṇ|parvasu|parvan|amāvās|paurṇamās|pūrṇimā|aṣṭamy|aṣṭamī|caturdaś|ayan|ṛtau|ṛtuṣu|māse |māsi |pakṣe|śuklapakṣ|kṛṣṇapakṣ|vāsare|divase|grahaṇ|saṃkrānt|saṅkrānt|lagn|horā|karaṇe|kāle'
NARROW={
 'vehicle_purchase':r'(yān|vāhan|ratha|aśv|gaj|śibik)\S* \S*(kray|krīṇ|krīt)|(kray|krīṇ|krīt)\S* \S*(yān|vāhan|ratha|aśv|gaj|śibik)',
 'loans':r'kusīd|ṛṇād|ṛṇaṃ dad|ṛṇaṃ gṛh|prayukt\S* \S*dhan',
 'debt_repayment':r'ṛṇ\S* \S*(dad|dāp|śodh|mokṣ|apākar)|(dad|dāp|śodh)\S* \S*ṛṇ',
 'yajna_havan':r'yajñ|hom|havan',
 'property_purchase':r'(kṣetr|bhūmi|gṛh)\S* \S*(kray|krīṇ|krīt)|(kray|krīṇ|krīt)\S* \S*(kṣetr|bhūmi|gṛh)',
 'ploughing':r'(?<![pbk])hala[ṃmsy ]|halena|halair|halābhiyog|lāṅgal|karṣaṇ|kṛṣiṃ|kṛṣau|sītāyajñ',
 'business_shop_opening':r'āpaṇ|vipaṇ|paṇya|vāṇij|krayavikray',
 'harvest':r'lavan|lūn|śasyacched|dhānyacched',
 'gold_jewellery_purchase':r'(suvarṇ|hiraṇy|kanak|hema)\S* \S*(kray|krīṇ|krīt)',
 'jewellery_wearing':r'alaṃkār|alaṅkār|bhūṣaṇ|ābharaṇ',
 'new_clothes':r'navavastr|ahat\S* vās|vastr\S* (dhār|paridh)|vāsas\S* (dhār|paridh)',
 'tree_planting':r'ropaṇ|ropay|vṛkṣāropa|udyān|ārām',
 'new_job':r'sevā|sevak|bhṛty',
 'grain_storage':r'koṣṭhāgār|dhānya\S* \S*(saṃgrah|saṅgrah|sthāpan)',
 'surgery_medical':r'śastrakarm|śalyakarm|śalyoddhar',
 'cattle_trade':r'gokray|govikray|paśukray|paśuvikray|(paśu|go|gav)\S* \S*(kray|vikray)',
 'well_digging':r'kūp|vāpī|taḍāg|jalāśay',
 'sowing':r'bīj\S* \S*(vap|ropa)|vāpay',
 'shaving':r'kṣaur|śmaśru|vapan|keśavap|kṣur',
 'diksha':r'dīkṣ|mantragrah|mantropadeś',
 'legal_matters':r'vyavahār|vivād',
}
def pat(a):return NARROW.get(a,kw59.KW[a])
_U={}
def units(lc):
    '''sūtra/verse-level units: split on newline, // and single / (GRETIL ĀpDhS and VaikhDhS put whole sections on one line)'''
    if lc not in _U:
        T=(lib8.P/lc).read_text(errors='ignore')
        _U[lc]=[u for u in (re.sub(r'\s+',' ',x).strip() for x in re.split(r'//|\n|/',T)) if len(u)>3]
    return _U[lc]
def hits(lc,a,rx=None):
    rx=re.compile(rx or pat(a));return [u for u in units(lc) if rx.search(lib8.translit(u))]
if __name__=='__main__':
    m=json.load(open(lib8.W/'work_name_map.json'))['core29_groups']
    g=[k for k in m if sys.argv[1] in k];assert len(g)==1,g;g=g[0]
    op=nfb.open_acts(g);files=sys.argv[2].split(',');n=int(sys.argv[3]) if len(sys.argv)>3 else 3
    if len(sys.argv)>4:op=[a for a in op if a in sys.argv[4].split(',')]
    print(g,len(op))
    for a in op:
        tot=[]
        for f in files:
            h=hits(f,a);ht=[u for u in h if re.search(STIME,lib8.translit(u))];tot.append((f.split('/')[-1][3:16],len(h),ht))
        print('==',a,sum(x for _,x,_ in tot),sum(len(t) for *_,t in tot),' '.join('%s:%d/%d'%(f,x,len(t)) for f,x,t in tot if x))
        for f,x,t in tot:
            for u in t[:n]:print('    ',f,u[:160])
