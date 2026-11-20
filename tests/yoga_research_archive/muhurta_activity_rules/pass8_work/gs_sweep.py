import json,re,sys,gs_units,lib8
from lib8 import P
R=lib8.load('rules.json');core=json.load(open(P/'pass8_work/core29.json'))
GS={'Asvalayana Grhyasutra':'sources/pass5/sa_AzvalAyanagRhyasUtra.txt','Sankhayana Grhyasutra':'sources/pass5/sa_zAGkhAyanagRhyasUtra.txt','Kausitaki Grhyasutra':'sources/pass5/titus/kausitaki_gs.txt','Gobhila Grhyasutra':'sources/pass5/titus/gobhila_gs.txt','Khadira Grhyasutra':'sources/pass5/titus/khadira_gs.txt','Jaiminiya Grhyasutra':'sources/pass5/sa_jaiminIyagRhyasUtra.txt','Paraskara Grhyasutra (with Parisista)':'sources/pass5/titus/paraskara_gs.txt','Apastamba Grhyasutra':'sources/pass5/titus/apastamba_gs.txt','Baudhayana Grhyasutra':'sources/pass5/titus/baudhayana_gs.txt','Bharadvaja Grhyasutra':'sources/pass5/titus/bharadvaja_gs.txt','Hiranyakesi Grhyasutra':'sources/pass5/titus/hiranyakesi_gs.txt','Manava Grhyasutra':'sources/pass5/sa_mAnavagRhyasUtra-maitrAyaNIyamAnavagRhyasUtra.txt','Varaha Grhyasutra':'sources/pass5/sa_vArAhagRhyasUtra.txt','Vaikhanasa Grhyasutra':'sources/pass5/titus/vaikhanasa_gs.txt','Agnivesya Grhyasutra':'sources/pass5/titus/agnivesya_gs.txt','Kathaka Grhyasutra (Laugaksi)':'sources/pass5/titus/kathaka_gs.txt'}
KW={'namkarana':r'nāma(dheya|karaṇa|kara)|nāma kuryu|nāma dadhyā|nāma karoti','annaprashana':r'annaprāśan','mundan_chudakarana':r'caul|cūḍā|cūḍākar|cauḍa','karnavedha':r'karṇavedh|karṇau vidh|karṇavedha','upanayana':r'upanay|upanāy|mauñjī','vidyarambha':r'akṣar|lipi|vidyārambh','sagai_vagdana':r'varān prahi|varaka|vārak|vāgdān','chhathi_shashthi_puja':r'ṣaṣṭhī|ṣaṣṭhyāṃ|daśarātr','griha_pravesh_new':r'gṛhapraveś|praveśan|prapadyate|śālāṃ|vāstoṣpat|agārapraveś','griha_pravesh_old':r'gṛhapraveś|praveśan|prapadyate|punaḥ|jīrṇ','griha_pravesh_after_travel':r'pravāsād|proṣyetya|viproṣya|pravāsāt','travel':r'pravās|proṣya|yātr|prasthā','jatakarma':r'jātakarm|jāte kumāre|jātasya','nishkramana':r'niṣkram|ādityadarśan|sūryam udīkṣ','pumsavana':r'puṃsavan','garbhadhana':r'garbhādhān|caturthīkarm|ṛtau|niṣek','keshanta':r'keśānt|godān','samavartana':r'samāvart|snāsyan|snāna','upakarma':r'upākaraṇ|upākarm|adhyāyopākarm|upākur|upākṛ','vedarambha':r'anadhyāy|vedārambh|vratādeś','simantonnayana':r'sīmant','vivah':r'vivāh|pāṇigrahaṇ|dārān|upayam|udvāh'}
TIME=r'nakṣatr|māsi|māse|varṣe|abde|saṃvatsar|pakṣ|āpūryamāṇ|śukl|kṛṣṇ|tithi|parva|rohiṇ|puṣy|tiṣy|hast|uttar|phalgun|śravaṇ|revat|aśvin|mṛgaśir|svāt|anurādh|jyeṣṭh|maghā|mūl|divas|rātr|ahan|ahn|daśam|dvādaś|ekādaś|tṛtīy|pañcam|ṣaṣṭh|saptam|aṣṭam|navam|udagayan|dakṣiṇāyan|ṛtu|vasant|śarad|grīṣm|hemant|śiśir|varṣā|prātar|sāyam|pūrvāhṇ|aparāhṇ|puṇy|kāl|daiv'
def N(s):return lib8.translit(s).replace('.',' ')
def existing(w,a):
    return sorted({r['citation'] for r in R[a]['rules'] if r.get('source_work')==w or (r.get('citation') or '').startswith(w.split(' (')[0])})
acts=sys.argv[2].split(',') if len(sys.argv)>2 else list(KW)
for w,lc in GS.items():
    if sys.argv[1]!='all' and sys.argv[1] not in w:continue
    U=gs_units.units(lc);print('#####',w,len(U))
    for a in acts:
        hits=[i for i,(c,t) in enumerate(U) if re.search(KW[a],N(t))]
        if not hits:print('  --',a,'NO KEYWORD HIT');continue
        show=set()
        for i in hits:
            for j in range(i,min(i+4,len(U))):
                if re.search(TIME,N(U[j][1])):show.add(j)
        print('  ==',a,'kw hits',len(hits),'| existing:',existing(w,a)[:6])
        for j in sorted(show):print('     ',U[j][0],'|',N(U[j][1])[:230])
