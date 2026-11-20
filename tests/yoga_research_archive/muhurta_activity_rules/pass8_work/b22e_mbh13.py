import add8
from b22_epic import meta,mk
m,_=meta('VIVAH-182');B='sources/pass5/gretil_zip/1_sanskr/2_epic/mbh/mbh_%02d_u.htm'
def rb(p,a,f,q,cv,tag,basis,interp,pol,**k):
    d=mk(B%p,'Mahabharata ')(a,f,q,cv,basis,interp,polarity=pol,**k);d['source_activity_pair_support']=tag;return d
C='contextual_activity';D='direct_activity'
AC='MBh 13.107 (Anuśāsana, āyuṣya-ācāra teaching of Bhīṣma: prescriptive, in narrative frame)'
X=[rb(13,'garbhadhana','time_of_day','na divā maithunaṃ gacchen na kanyāṃ na ca bandhakīm','13.107.100',C,'marital union rules — '+AC,'MBh 13.107.100: no intercourse by day (also not with a maiden, a loose woman, or an unbathed woman).','avoid'),
rb(13,'garbhadhana','tithi','amāvāsyāṃ paurṇamāsyāṃ caturdaśyāṃ ca sarvaśaḥ','13.107.54',C,'celibacy days — '+AC,'MBh 13.107.54: be celibate on new moon, full moon, the 14th and the 8th of both fortnights; cf. 13.107.81 "parvakāleṣu sarveṣu brahmacārī".','avoid',context_quote='aṣṭamyāṃ sarvapakṣāṇāṃ brahmacārī sadā bhavet'),
rb(13,'garbhadhana','event_relative_day','snātāṃ caturthe divase rātrau gacched vicakṣaṇaḥ','13.107.142',C,'union with the wife after menses — '+AC,'MBh 13.107.142: not with the wife during menses; after her bath on the 4th day, at night.','require',context_quote='patnīṃ rajasvalāṃ caiva nābhigacchen na cāhvayet'),
rb(13,'garbhadhana','event_relative_day',"pañcame divase nārī ṣaṣṭhe 'hani pumān bhavet",'13.107.143',C,'same passage','MBh 13.107.143: (union) on the 5th day yields a girl, on the 6th a boy.','other'),
rb(13,'travel','time_of_day','na caikena parivrājyaṃ na gantavyaṃ tathā niśi','13.107.136',D,'"na gantavyaṃ" — '+AC,'MBh 13.107.136: do not travel alone or at night; when evening twilight is coming, stay at home.','avoid',context_quote='anāgatāyāṃ saṃdhyāyāṃ paścimāyāṃ gṛhe vaset'),
rb(3,'jatakarma','event_relative_day','prāṅ nābhivardhanāt puṃso jātakarma vidhīyate','3.177.29',D,'"jātakarma" named (Yudhiṣṭhira to Nahuṣa)','MBh 3.177.29: the jātakarma of a male is prescribed before the navel cord is cut.','require')]
add8.add('B22e_mahabharata_acara',m,X)
