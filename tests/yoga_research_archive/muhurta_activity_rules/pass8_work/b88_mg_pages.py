"""B88: Muhurta Ganapati 1885 page images: re-read of the 4 MG gap records (B65) + one new record (bālya/vārdhaka days for the asta rule)."""
import add8
B='B88_mg_pages';W='Muhurta Ganapati';LC='sources/pass8/mg/transcriptions_mg_pass8.txt'
URL='https://archive.org/details/MuhurtaGanapati1885NavalKishorePress'
META=dict(source_work=W,source_class='muhurta_text',text_type='electional_treatise',edition='Muhurta Ganapati (Ganapati Raval), Naval Kishore Press 1885, mula only; archive.org MuhurtaGanapati1885NavalKishorePress, page images (leaf nN = printed p.N+1)',url=URL,witness='hand transcription of page images',source_set='extended_list')
def c(rid,src,q,new,cat,after,ctx=None):
    d=dict(record_id=rid,field='pass8_page_reread',old_value=None,new_value=new,evidence_quote=q,evidence_local_copy=LC,evidence_source=src,gap_category=cat,status_after=after,quote_kind='TRANSCRIBED')
    if ctx:d['context_quote']=ctx
    return d
COR=[
 c('UPANAYANA-032','Muhurta Ganapati 1885 p.86 (leaf n85) v.107 = typed ed. 14.106; p.85 (n84) v.97, v.99','कृष्णपक्षे शनौ रात्रौ प्रदोषे वागलग्रहे',
   'The page image confirms the typed reading. In the "vrate niṣiddhāni" verse, the dark fortnight is prohibited for vratabandha (v.107 in this edition = typed 14.106). On p.85, v.97 (= typed 14.96) gives the dark fortnight only as the view of others ("kecit tu kṛṣṇapakṣe\'pi", first part of the fortnight; the next word is uncertain). v.99 lists tithis "śuklapakṣe tathā kṛṣṇe". So the tension is between the text\'s own rule and a cited minority view, plus a tithi list. It is recorded as it stands, not resolved. This edition\'s verse numbers here run one ahead of the typed witness.',
   'unresolved','confirmed_on_page_image: tension stays (stated minority view)',ctx='केचित्तु कृष्णपक्षेऽपि'),
 c('GRIHA_PRAVESH_NEW-034','Muhurta Ganapati 1885 p.83 (leaf n82) v.73-77 = typed ed. 14.73-77','नवगेहप्रवेशादीन् न कुर्याद्दक्षिणायने ॥ गुरुभार्गवयोरस्ते बाल्ये वार्धकयोरपि',
   'The page image confirms the typed reading. New-house entry and the like are not done in dakṣiṇāyana, while Jupiter or Venus is set, or in their bālya or vārdhaka. The gap note "orb not stated in corpus" is not correct for this work. MG v.75-77 on the same page give the bālya and vārdhaka periods in days, not degrees. For Venus: 10 days of bālya after rising in the west, 5 days of vārdhaka; in the east, 3 days of bālya and a fortnight of vārdhaka. For Jupiter: a fortnight each. Others give 10 or 7 days, or 3 days for an urgent rite. The asta orb in degrees is still not stated. See the new B88 record.',
   'partial','corrected_gap_note: day-periods stated in MG 14.75-77; degree orb still not stated',ctx='दशाहं पश्चिमे बाल्यं पञ्चाहं वार्धकं भृगोः'),
 c('GRIHA_PRAVESH_NEW-038','Muhurta Ganapati 1885 p.168 (leaf n167) grhapravesa v.12 = typed ed. 22.12','विजनुर्भाष्टमेऽङ्गके',
   'The page image confirms the ending "vijanurbhāṣṭame\'ṅgake". The next verse (v.13) asks for a good bhakūṭa between the house and the owner\'s birth ("śubhe bhakūṭake gehe vidhāyā\'gre hi janmanaḥ"). The verse itself does not say whether "janur-bha" means the natal rāśi or the natal nakṣatra; the lagna is "aṅgaka". The referent stays unverified. The word after "pāpaiḥ" is uncertain on the image.',
   'unresolved','confirmed_on_page_image: referent still unresolved',ctx='शुभे भकूटके गेहे विधायाऽग्रे हि जन्मनः'),
 c('BOAT_BUILDING-004','Muhurta Ganapati 1885 p.52 (leaf n51) v.109 = typed ed. 11.110','नावो घट्टनं तारणं शुभम्',
   'The page image confirms "nāvo ghaṭṭanaṃ tāraṇaṃ śubham". The verse leaves out Āśleṣā and the other listed stars, and asks for Sunday, Thursday or Friday. The word before "tithau" probably reads "sal-lagne sat-tithau" (in a good lagna, on a good tithi; uncertain on the image). So the lagna class is not stated, as the gap note says. The verse number is one lower than in the typed witness.',
   'partial','confirmed_on_page_image: good-lagna class not stated',ctx='आश्लेषां च विहायान्यनक्षत्रेऽर्के गुरौ भृगौ'),
]
REC=[dict(activity='griha_pravesh_new',factor='guru_shukra_asta',quote='दशाहं पश्चिमे बाल्यं पञ्चाहं वार्धकं भृगोः',quote_kind='TRANSCRIBED',local_copy=LC,source_activity_pair_support='contextual_activity',basis='bālya/vārdhaka periods defining the asta rule of v.73-74, which names nava-geha-praveśa',citation='Muhurta Ganapati 1885 p.83 (leaf n82) v.75-77 (= typed ed. 14.75-77)',cv='14.75-77',polarity='prohibit',
  interp='MG v.75-77: the rites of v.73-74, new-house entry among them, are avoided during Venus\'s bālya (10 days after rising in the west, 3 in the east) and vārdhaka (5 days in the west, a fortnight in the east), and during Jupiter\'s bālya and vārdhaka (a fortnight each). Others give 10 or 7 days, or 3 days for an urgent rite. Page image, hand-transcribed.',
  context_quote='पक्षं बाल्यं च वार्धक्यं गुरोस्त्याज्यं शुभे सदा',scan_image=URL+' leaf n82')]
add8.add(B,META,REC,cors=COR)
