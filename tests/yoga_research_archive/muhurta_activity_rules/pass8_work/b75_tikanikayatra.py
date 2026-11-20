"""B75: Tikanikayatra (Varahamihira), a travel text: full-text sweep for its 58 open activities."""
import add8,nfb
W='Tikanikayatra (Varahamihira)';LC='sources/pass5/gretil_txt/sa_varAhamihira-tikanikayAtra.txt'
META=dict(source_work=W,source_class='muhurta_text',text_type='electional_treatise (royal journey)',edition='GRETIL e-text of the Tikanikayatra (labels TY_ch.v); editorial emendations in round brackets',url='https://gretil.sub.uni-goettingen.de/',witness='typed e-text',source_set='extended_list')
R=[dict(activity='business_shop_opening',factor='karana',quote='garam api kaiś cic chastaṃ vaṇijā(jāṃ) ca vaṇikkriyāsv eva',quote_kind='VQ',local_copy=LC,source_activity_pair_support='contextual_activity',basis='"vaṇik-kriyā" (trading acts) named',citation='Tikanikayatra 3.1',cv='TY_3.1',polarity='prescribe',interp='TY 3.1: (for journeys the karaṇas other than gara, vaṇij and viṣṭi are good;) some praise gara too, and vaṇij only for trading acts (vaṇik-kriyā). Trade, not shop opening as such (Interp.).',context_quote='garavaṇijā(ja)viṣṭi(pari)varjitāni karaṇāni yātur aniṣṭāni(iṣṭāni)')]
NOTES={'new_job':'TY 9.23 "nṛpadarśane gamanavat": the omens for an audience with the king are those for a journey; an omen rule, not a time. Other hit: "viraktabhṛtya" (a king\'s disaffected servants).',
 'griha_pravesh_new':'TY 9.23: omens at an entry (praveśa) are the reverse of those at a journey; an omen rule, not a time; rules.json already records TY 9.23 under griha_pravesh_after_travel (other_doshas), the entry on return.',
 'griha_pravesh_old':'TY 9.23 is the entry on return from a journey (in rules.json under griha_pravesh_after_travel); no old-house rule.',
 'griha_pravesh_after_travel':'TY 9.23 omen rule only (reverse of the journey omens at entry).',
 'boat_building':'no keyword hit; "nauyānam" (travel by boat in a watery lagna/navāṃśa) is travel, not boat building.'}
DEF='hits are journey results, omens or word noise (e.g. "phala", "yāna", "vṛddhi" inside other words); none gives a time for this activity. The text treats the royal journey only.'
acts=[a for a in nfb.open_acts(W) if a!='business_shop_opening']
NF=nfb.build(W,META['edition'],LC,acts,NOTES,DEF,'Tikanikayatra')
add8.add('B75_tikanikayatra',META,R,nf=NF)
