import add8
CT='Brahmanas'
MAIN=['sagai_vagdana','simantonnayana','chhathi_shashthi_puja','griha_pravesh_new','griha_pravesh_old','griha_pravesh_after_travel','vivah','travel','namkarana','annaprashana','mundan_chudakarana','karnavedha','upanayana','vidyarambha']
D,C,E,G='direct_activity','contextual_activity','general_entry_rule_entry_type_not_specified','general_rule_all_acts_scope_stated_by_source'
def mk(lc,label):
    def r(a,f,q,cv,tag,basis,interp,pol,**kw):
        return dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=lc,citation=label+' '+cv,cv=cv,basis=basis,interp=interp,polarity=pol,source_activity_pair_support=tag,**kw)
    return r
# --- Taittiriya Brahmana (TITUS) ---
TB='sources/pass5/titus/taittiriya_br.txt'
mTB=dict(source_work='Taittiriya Brahmana',source_class='shruti',text_type='vedic_brahmana',edition='TITUS e-text, ed. Makoto Fushimi, corr. M. Ahlborn, TITUS version J. Gippert (1997–2012); refs book.chapter.paragraph.verse (= TB kāṇḍa.prapāṭhaka.anuvāka.section)',url='https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvs/tb/tb.htm',witness='taittiriya_br_titus',source_set='core_29',core_29_text=CT)
r=mk(TB,'Taittirīya Brāhmaṇa')
recs=[
 r('vivah','nakshatra','tā́ṃ níṣṭyāyāṃ dadyāt /','1.5.2.3',D,'giving a daughter (duhitaraṃ … dadyāt)','TB 1.5.2.3: one who wishes his daughter to be dear (to her husband) should give her (in marriage) under Niṣṭyā (= Svāti); she becomes dear, but does not come back (to her father\'s house). A wish-bound (kāmya) nakṣatra choice with a stated side-effect.','require',context_quote='yā́ṃ kāmáyeta duhitáraṃ praiyā́ syād íti /'),
 r('travel','nakshatra','tám etásmin nákṣatre yātayet /','1.5.2.4',C,'military expedition: making one go out to fight (yātayet) under Abhijit','TB 1.5.2.4: whom one wishes to win unconquerably, one should send out (to fight) under Abhijit (between the Aṣāḍhās and Śroṇā). W: "yātayet" read as "cause to march/fight"; this is a conquest expedition, not travel in general.','require',context_quote='yáṃ kāmayeta_anapajayyáṃ jayed íti /'),
 r('griha_pravesh_new','ritual_location','ná_āvasyen ná yajeta /','1.5.2.6',E,'settling / taking up residence (āvasyet)','TB 1.5.2.6: since the bright things (citrāṇi) of the earth are the nakṣatras, one should not settle (āvasyet) nor sacrifice at an ill-named "citra" — it is like acting on an unlucky day (pāpāhe). W: "āvasyet" read as settling/taking up residence; the rule concerns the place (its name), not the time. New vs old house not stated.','avoid',context_quote='tásmād aślīlánāmam̐ś citré /'),
]
for a in MAIN:
    recs.append(r(a,'nakshatra','téṣu kurvīta yatkārī́ syā́t /','1.5.2.9',G,'"yatkārī syāt" — whatever one is about to do','TB 1.5.2.7–9: the deva-nakṣatras are Kṛttikā (first) to Viśākhā (last); the yama-nakṣatras Anurādhā to Apabharaṇī. Whatever one is about to do, one should do it under the deva-nakṣatras; one then acts on a puṇyāha. General scope stated by the source; this activity is not named.','require',context_quote='kŕ̥ttikāḥ pratʰamám /'))
    recs.append(r(a,'time_of_day','tád báṭ kurvīta_upavyuṣám /','1.5.2.1',G,'"yatkārī syāt" — whatever one is about to do','TB 1.5.2.1: (the act timed to) a puṇya nakṣatra should be done at early dawn, while that nakṣatra is still seen before sunrise; so one acts on a puṇyāha. General scope stated by the source; this activity is not named.','require',context_quote='tā́vati kurvīta yatkārī́ syāt /'))
add8.add('B56a_taittiriya_brahmana',mTB,recs)
# --- Satapatha Brahmana (TITUS) ---
SB='sources/pass8/vedic/satapatha_br.txt'
mSB=dict(source_work='Satapatha Brahmana (Madhyandina)',source_class='shruti',text_type='vedic_brahmana',edition='TITUS e-text, Śatapatha-Brāhmaṇa (Mādhyandina), TITUS 2013; refs book.chapter.paragraph.verse (= ŚB kāṇḍa.adhyāya.brāhmaṇa.kaṇḍikā)',url='https://titus.uni-frankfurt.de/texte/etcs/ind/aind/ved/yvw/sbm/sbm.htm',witness='satapatha_br_titus',source_set='core_29',core_29_text=CT)
r=mk(SB,'Śatapatha Brāhmaṇa')
add8.add('B56b_satapatha_brahmana',mSB,[
 r('namkarana','event_relative_day','tásmātputrásya jātásya nā́ma kuryāt','6.1.3.9',D,'naming a son ("putrasya jātasya nāma kuryāt")','ŚB 6.1.3.9: therefore one should give a name to a son who has been born (it removes his evil); even a second and a third name. Naming follows birth; no day count stated.','require'),
 r('namkarana','sequence',"trirátʰāsya nāmadʰéyaṃ karoti védo'sī́ti",'14.9.4.25',D,'birth rite (BĀU 6.4.25 Mādhyandina): secret name','ŚB 14.9.4.25: in the birth rite, after the āyuṣya (saying "vāk" thrice into the right ear), the father gives the child the (secret) name "vedo \'si", before feeding curd-honey-ghee. Sequence inside jātakarma; no day count.','other'),
 r('upanayana','event_relative_day','tásmātsadyá evá brāhmaṇāyā́nubrūyāt','11.5.4.6–12',D,'upanayana ("upanayate", 11.5.4.1) and the Sāvitrī teaching','ŚB 11.5.4.6–12: formerly the Sāvitrī was taught a year after initiation; others say after six months, 24 days, 12 days, 6 days or 3 days; but to a brāhmaṇa it should be taught at once (sadyaḥ). Interval rule after upanayana.','require',context_quote="tā́ṃ ha smaitā́m purā́ saṃvatsaré'nvāhuḥ"),
])
# --- Kausitaki Brahmana (GRETIL) ---
KB='sources/pass5/gretil_txt/sa_kauSItakibrAhmaNa.txt'
mKB=dict(source_work='Kausitaki Brahmana',source_class='shruti',text_type='vedic_brahmana',edition='GRETIL e-text (data entry Muneo Tokunaga), source E. R. Sreekrishna Sarma, Wiesbaden 1968; labels KB_adhyāya,khaṇḍa.sentence',url='https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_kauSItakibrAhmaNa.htm',witness='kausitaki_br_gretil',source_set='core_29',core_29_text=CT)
r=mk(KB,'Kauṣītaki Brāhmaṇa')
add8.add('B56c_kausitaki_brahmana',mKB,[
 r('namkarana','event_relative_day','na.vā.ajātasya.garbhasya.nāma.kurvanti','KB 7.3.7',C,'analogy in the dīkṣaṇīyeṣṭi: the consecrated man is an embryo of the gods','KB 7.3.6–8: "one does not name an unborn embryo", so the dīkṣita\'s name is not spoken. Names are given only after birth. Stated as common practice inside a ritual analogy.','avoid',context_quote='deva.garbho.vā.eṣa.yad.dīkṣitaḥ'),
])
