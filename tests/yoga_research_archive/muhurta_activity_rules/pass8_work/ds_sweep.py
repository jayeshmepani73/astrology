import sys,re,lib8,ds_units
from gs_sweep_kw import KW
TIME=r'nakṣatr|māsi|māse|varṣe|abde|saṃvatsar|pakṣ|āpūryamāṇ|śukl|kṛṣṇ|tithi|parva|rohiṇ|puṣy|tiṣy|hast|uttar|phalgun|śravaṇ|revat|aśvin|mṛgaśir|svāt|anurādh|vasant|grīṣm|śarad|varṣāsu|hemant|śiśir|ayan|rātr|ahan|ahni|divā|daśam|dvādaś|ṣaṣṭh|aṣṭam|caturth|saptam|amāvās|paurṇamās|udag|dakṣiṇāyan|grahaṇ|sandhy|saṃdhy'
def N(s):return lib8.translit(ds_units.plain(s))
for w,lc in ds_units.DS.items():
    if sys.argv[1]!='all' and sys.argv[1] not in w:continue
    U=ds_units.units(lc);print('#####',w,len(U))
    for a,kw in KW.items():
        hits=[i for i,(c,t) in enumerate(U) if re.search(kw,N(t))]
        if not hits:print('  --',a,'NO KEYWORD HIT');continue
        show=set()
        for i in hits:
            for j in range(max(0,i-1),min(i+3,len(U))):
                if re.search(TIME,N(U[j][1])):show.add(j)
        print('  ==',a,'kw hits',len(hits))
        for j in sorted(show):print('     ',U[j][0],'|',N(U[j][1])[:200])
