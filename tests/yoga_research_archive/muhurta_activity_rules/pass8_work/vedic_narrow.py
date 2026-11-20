import re,sys,lib8,unicodedata
def tr(x):
    x=lib8.translit(x);d=unicodedata.normalize('NFD',x)
    return unicodedata.normalize('NFC',re.sub('[\u0300\u0301\u0302\u030d\u0331]','',d))
sys.path.insert(0,'pass8_work')
from vedic_sweep import units,TIM
NK={'sagai_vagdana':r'vāgdān|kanyāvaraṇ|varaprāptā|varān prahiṇ',
 'simantonnayana':r'sīmant',
 'chhathi_shashthi_puja':r'ṣaṣṭhīpūj|jātakarm|jātasya kumār|kumārasya jātasya|jāte putr|putre jāte',
 'griha_pravesh_new':r'gṛhapraveś|gṛhān praviś|gṛhān prapad|śālāṃ praviś|śālāṃ prapad|vāstoṣpat|navaṃ gṛh|gṛhaṃ kar',
 'griha_pravesh_old':r'gṛhapraveś|gṛhān praviś|gṛhān prapad|śālāṃ praviś',
 'griha_pravesh_after_travel':r'pravāsād|proṣyāgat|proṣyetya|proṣya [āe]t|pravasyāgat|viproṣy|pravasann? āgat|pravāsāt',
 'vivah':r'vivāh|pāṇigrah|udvāh|vahatu|jāyāṃ vind|bhāryāṃ vind|kanyāṃ prayacch|kanyām upayac|dārān kur',
 'travel':r'pravatsyan|pravasiṣyan|prayāsyan|yātrā|prasthāsyan|pravāsaṃ|deśāntar',
 'namkarana':r'nāmadhey|nāmakaraṇ|nāma kur|nāma dadhā|nāma karo',
 'annaprashana':r'annaprāśan|annaṃ prāśay',
 'mundan_chudakarana':r'caul|cūḍākar|cauḍ|śikhāṃ kar',
 'karnavedha':r'karṇavedh|karṇau vidh',
 'upanayana':r'upanayan|upaneṣyan|upanīy|upanīt|brahmacāriṇam upa|upāyan|mauñj',
 'vidyarambha':r'akṣarārambh|lipi|vidyārambh|akṣarasvīkar'}
def run(lc,ctx=False):
    U=units(lc);T=[tr(u[1]) for u in U];out={}
    for a,k in NK.items():
        hits=[i for i,x in enumerate(T) if re.search(k,x)]
        tim=[i for i in hits if re.search(TIM,' '.join(T[max(0,i-2):i+3]))]
        out[a]=(hits,tim)
    return U,T,out
if __name__=='__main__':
    for lc in sys.argv[1:]:
        U,T,out=run(lc);print('##',lc,len(U))
        for a,(h,tm) in out.items():
            print('#',a,len(h),len(tm))
            for i in h[:40]:print('   ',U[i][0],'T' if i in tm else ' ','|',T[i][:200])
