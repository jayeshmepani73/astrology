"""B76: Yogayatra (Varahamihira, ed. Jha), travel text: travel and shaving records; full-text sweep (keyword + time term) for the other open activities."""
import add8,nfb
W='Yogayatra (Varahamihira)';LC='sources/pass5/gretil_txt/sa_varAhamihira-yogayAtrA-edjha.txt'
META=dict(source_work=W,source_class='muhurta_text',text_type='electional_treatise (royal journey)',edition='GRETIL e-text of the Yogayatra, ed. Jha (labels YY_ch.v; variants of the K. edition in [k.])',url='https://gretil.sub.uni-goettingen.de/',witness='typed e-text',source_set='extended_list')
def r(a,f,q,cv,pol,interp,tag='direct_activity',basis=None,**k):
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=LC,source_activity_pair_support=tag,basis=basis or 'activity named in the verse',citation='Yogayatra '+cv,cv='YY_'+cv,polarity=pol,interp=interp);d.update(k);return d
R=[
 r('travel','nakshatra','vivarjayet tvāṣṭrayamoragāṇām ardham dvitīyaṃ gamane jayepsuḥ','5.3','avoid','YY 5.3: one seeking victory avoids, for the march, the second half of Citrā, Bharaṇī and Āśleṣā, the first half of Kṛttikā, Maghā and Svātī (as printed), and Svātī and Maghā entirely for Venus(?) ("co \'śanasaḥ", W).',context_quote="pūrvārdham āgneyamaghānilānāṃ svātīm[k.svātim] maghāṃ co 'śanasaḥ samastām"),
 r('travel','yoga',"ṛkṣe[k.rikte] tithau vā vyatipātaduṣṭe yo yāti mohāt khalu vaidhṛte vā",'5.9','avoid','YY 5.9: one who marches on a (riktā, K. reading) tithi or a day spoiled by vyatīpāta or vaidhṛti perishes soon.'),
 r('travel','guru_shukra_asta',"śukre praṇaṣṭe dhanadarpitasya vivāhayātreva jarārdditasya",'5.11 (label missing in the e-text; between 5.10 and 5.12)','avoid','YY 5.11: a king\'s march when Venus has vanished (set) does not shine, like the wedding journey of an old man.'),
 r('travel','other_doshas','pratiśukrabudhāśanivṛṣṭihatā dig adhaḥ kurute nṛpatiṃ gamane','5.12','avoid','YY 5.12: a direction struck by Venus in front (pratiśukra), Mercury, thunderbolt or rain brings the marching king down.'),
 r('travel','vara',"bhaumodaye 'ṃśe 'hani vā 'sya yātrā karoti bandhaṃ vadham arthanāśam",'5.29','avoid','YY 5.27-5.33: a march in the lagna, aṃśa or day of the Sun (5.27) brings distress, of Mars (5.29) bondage, death and loss, of Saturn (5.33) harm; of Mercury (5.30) and Jupiter (5.31) good. Weekday plus lagna/aṃśa lords (Interp.).',context_quote='budhasya lagnāṃśakavāsareṣu yātrā naraṃ prīṇayati prakāmam'),
 r('travel','lagna',"lagnena hīnā 'nyaguṇānvitāpi prītiṃ na yātrā manasaḥ karoti",'5.34','prescribe','YY 5.34: a march without (a good) lagna gives no joy even if it has the other qualities.'),
 r('shaving','day_count',"rājñā kāryaṃ pañcame pañcame 'hni kṣaurarkṣe vā śmaśru bhasyodaye[k.tasyodaye] vā",'2.35','prescribe','YY 2.35: the king has his beard shaved every fifth day, or in a shaving star, or at its rising (variant "tasyodaye").'),
 r('shaving','nakshatra',"rājñā kāryaṃ pañcame pañcame 'hni kṣaurarkṣe vā śmaśru bhasyodaye[k.tasyodaye] vā",'2.35','prescribe','YY 2.35: or in a star fit for shaving (kṣaura-ṛkṣa; list not given here).'),
]
NOTES={'ploughing':'YY 9.5 assigns stars to farmers (kṛṣīvala) in a list of star-lordships over classes of people; not a time for ploughing.',
 'new_job':'YY 9.7 assigns stars to servants (sevājana) in the same star-lordship list; not a time for taking service.',
 'business_shop_opening':'YY 9.5-9.6 assigns stars to merchants (vaṇig-jana) in the star-lordship list; not a time.',
 'griha_pravesh_new':'YY 16.12-13 "gṛhapraveśaḥ" is the king\'s entry on return from the march, already in rules.json under griha_pravesh_after_travel; no separate new-house rule.',
 'griha_pravesh_old':'YY 16.12-13 is the return entry (see griha_pravesh_new); no old-house rule.',
 'sowing':'YY 7.2 is the rohiṇī-snāna (bath with seed-water) for the king, not sowing.',
 'samavartana':'"samāvartya" is repeating a mantra.',
 'jewellery_wearing':'ornament hits describe planet images, offerings and armies; no time for wearing.',
 'vivah':'only a simile (the wedding journey of an old man, YY 5.11).'}
DEF='the hits that hold a time term are journey rules, omens, star-lordship lists, planet-worship offerings or word noise; none gives a time for this activity.'
acts=[a for a in nfb.open_acts(W) if a not in('travel','shaving')]
NF=nfb.build(W,META['edition'],LC,acts,NOTES,DEF,'Yogayatra',time=True)
add8.add('B76_yogayatra',META,R,nf=NF)
