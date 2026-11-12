"""Pass5 batch6: page-image-checked (status T) readings from four archive.org scans whose OCR was searched in pass5.
Quotes are TRANSCRIBED by the researcher from the page images (sources/pass5/scan_checks/*.jpg); the short transcriptions
are kept in sources/pass5/scan_checks/transcriptions_pass5.txt (used as local_copy for quote validation).
Printed page numbers marked 'inferred' are computed from an adjacent verified running head.
Quoted authorities (Kasyapa Samhita, Jyotirnibandha, smrtyantara, Chandesvara) are AS QUOTED by the nibandha; originals not seen."""
TX='sources/pass5/scan_checks/transcriptions_pass5.txt'
IA='https://archive.org/details/'
def _s(work,cls,tt,ed,ident,wit):
    return dict(source_work=work,source_class=cls,text_type=tt,edition=ed,url=IA+ident,witness=wit,local_copy=TX,status='T')
SRC={
 'SGN':_s('Samskara Ganapati (Sasutra Samskara Ganapati, Paraskara-based prayoga)','nibandha','samskara_prayoga_paddhati',
   'Pandit Sri Rama Krsna, 1938 (DLI 2015.485512 catalogue data; imprint not title-page collated). Prathama kanda, sodasi kandika (Shashthi-puja), printed pp.454-460 = pdf 512-518','in.ernet.dli.2015.485512','samskara_ganapati_scan'),
 'RM':_s('Samskara Ratnamala (Bhatta Gopinatha Dikshita)','nibandha','samskara_nibandha',
   'Anandasrama Sanskrit Series 39, Part 1 (1899), ed. Kasinath Shastri Agase / Baba Shastri Phadke, per archive.org title; vivaha section, Vagdanavidhi, pdf 537-538 (printed 529-530 inferred)','samskararatnamalabhattagopinathadikshitakasinathshastriagasebabashastriphadkepart1anandasram391_658_u','samskara_ratnamala_scan'),
 'MP':_s('Muhurta Prakasha (Chaturthi Lal, with Bhashatika)','jyotisha','electional_treatise_with_hindi_commentary',
   'archive.org scan "Muhurta Prakasha or Chaturthi Lal Prakash"; imprint/date U (not title-page collated); Prakarana 5, vv.144-152, pdf 92-93 (printed 78 inferred / 79)','muhurta-prakasha-or-chaturthi-lal-prakash-chaturthi-lal','muhurta_prakasha_scan'),
 'SB':_s('Shighrabodha (with Hindi commentary)','jyotisha','electional_treatise_with_hindi_commentary',
   'archive.org scan id "shighrabodha"; author attribution, commentator and imprint U (not title-page collated); pdf 57 and 65 (printed 45 / 53 inferred)','shighrabodha','shighrabodha_scan'),
}
S='sagai_vagdana';SI='simantonnayana';CH='chhathi_shashthi_puja';GN='griha_pravesh_new';GO='griha_pravesh_old';V='vivah';TR='travel'
def sc(img,pages):return {'scan_image':'sources/pass5/scan_checks/'+img,'scan_pages':pages}
SG512=sc('ganapati_pdf512.jpg',[512]);SG514=sc('ganapati_pdf514.jpg',[514]);SG515=sc('ganapati_pdf515.jpg',[515]);SG518=sc('ganapati_pdf518.jpg',[518])
RM537=sc('rm_pdf537.jpg',[537]);RM538=sc('rm_pdf538.jpg',[538]);MP92=sc('mp_pdf92.jpg',[92]);MP93=sc('mp_pdf93.jpg',[93])
SB57=sc('sb_pdf57.jpg',[57]);SB65=sc('sb_pdf65.jpg',[65])
KQ={'quoted_authority':'Kasyapa Samhita as quoted by Samskara Ratnamala; original not seen'}
SAG=' Scope: kanya-varana/vagdana (formal betrothal) as the nibandha uses the term; equivalence to a modern ring sagai is Interp.'
X={'source_activity_pair_support':'cross_reference_interp'}
def m(*ds):
    o={}
    for d in ds:o.update(d)
    return o
EV=[
 # ---- chhathi (Samskara Ganapati Shashthi-puja) ----
 ('S1',CH,'event_relative_day','Shashthi-puja after birth is done on the 5th and 6th days, or on the 6th day only (two stated alternatives).','SGN','Prathama kanda 16 (Shashthi-puja), printed p.454','पञ्चमे षष्ठे च दिने षष्ठे एव वा',SG512),
 ('S2',CH,'time_of_day','The puja is done in the first part of the night (pūrvarātra); the sankalpa says "this night". The extent of pūrvarātra is not defined here.','SGN','Prathama kanda 16, printed p.454','षष्ठे एव वा पूर्वरात्रे',SG512),
 ('S3',CH,'sequence','Sequence opens with Ganapati puja and kalasha-sthapana as subsidiary steps, then Kshetrapala and other deities with bali.','SGN','Prathama kanda 16, printed p.454','तदङ्गतया निर्विघ्नार्थं गणपतिपूजनं कलशस्थापनं च करिष्ये',SG512),
 ('S4',CH,'ritual_location','After washing hands and feet, Ganapati is worshipped at the house door.','SGN','Prathama kanda 16, printed p.456','गृहद्वारमागत्य गणपतिं पूजयेत्',SG514),
 ('S5',CH,'ritual_direction','Kshetrapala is worshipped on the right side of the door and Durga on the left side (relative to the door, not a compass direction).','SGN','Prathama kanda 16, printed p.456','ततो द्वारदक्षिणप्रदेशे क्षेत्रपालं पूजयेत्',SG514),
 ('S6',CH,'ritual_direction','Durga on the left side of the door (pairs with S5).','SGN','Prathama kanda 16, printed p.456','ततो वामद्वारप्रदेशे दुर्गां पूजयेत्',SG514),
 ('S7',CH,'sequence','Then the seven mothers beginning with Nandini at the door; afterwards the worshipper enters the house to worship Shashthi.','SGN','Prathama kanda 16, printed pp.456-457','ततो द्वारे नन्दिन्यादिसप्तमातृपूजनम्',SG514),
 ('S8',CH,'ritual_location','Shashthi Devi is worshipped inside the house (gṛhamadhya); the new lying-in room is to be decorated.','SGN','Prathama kanda 16, printed p.457','ततो गृहमध्ये प्रविश्य षष्ठीं देवीं पूजयेत्',SG515),
 ('S9',CH,'ritual_location','The new lying-in room (sūtikāgṛha) is to be adorned.','SGN','Prathama kanda 16, printed p.457','नवसूतिकागृहं भूषितं कार्यम्',SG515),
 ('S10',CH,'regional','The source itself says that the worship of these (preceding door deities etc.) is a certain local custom (deśācāra); no region named.','SGN','Prathama kanda 16, printed p.457','एतेषां पूजनादि कश्चिद्देशाचारः',SG515),
 ('S11',CH,'deity','The deities of the main sankalpa are Shashthi Devi and Jivantika.','SGN','Prathama kanda 16, printed p.457','षष्ठीदेव्याः जीवन्तिकायाश्च',SG515),
 ('S12',CH,'apavada','During birth impurity, giving and receiving gifts is not faulty on the 1st, 5th, 6th and 10th days; food is excluded.','SGN','Prathama kanda 16, printed p.460','जननाशौचमध्ये प्रथमपञ्चमषष्ठदशमदिनेषु दाने प्रतिग्रहे च न दोषः',SG518),
 ('S13',CH,'sequence','After Shashthi puja, dakshina to Brahmins "for completeness of the Shashthi-puja done this night".','SGN','Prathama kanda 16, printed p.460','अस्यां रात्रौ कृतषष्ठीपूजनसाङ्गतासिद्ध्यर्थं',SG518),
 # ---- sagai: Samskara Ratnamala Vagdanavidhi ----
 ('S14',S,'tithi','Vagdana avoids the first day of the month (māsādya), rikta tithis, ashtami and navami.'+SAG,'RM','Vivaha: Vagdanavidhi (Kasyapa Samhita quoted), printed p.529','मासाद्यदिवसं रिक्तामष्टमीं नवमीं तथा',m(RM537,KQ)),
 ('S15',S,'tara_bala','Requires a day with Moon and tara strength.'+SAG,'RM','Vagdanavidhi (Kasyapa quoted), printed p.529','चन्द्रताराबलान्विते',m(RM537,KQ)),
 ('S16',S,'chandra_bala','Requires Moon strength (same clause as S15).'+SAG,'RM','Vagdanavidhi (Kasyapa quoted), printed p.529','चन्द्रताराबलान्विते',m(RM537,KQ)),
 ('S17',S,'yoga','Requires a day pure in the five limbs (pañcāṅgaśuddhi); which yogas are impure is NOT listed here (cross-reference).'+SAG,'RM','Vagdanavidhi (Kasyapa quoted), printed p.529','पञ्चाङ्गशुद्धिदिवसे',m(RM537,KQ,X)),
 ('S18',S,'karana','Same pañcāṅgaśuddhi clause; karana purity criteria are NOT listed here (cross-reference).'+SAG,'RM','Vagdanavidhi (Kasyapa quoted), printed p.529','पञ्चाङ्गशुद्धिदिवसे',m(RM537,KQ,X)),
 ('S19',S,'nakshatra','Under the stars prescribed for marriage (cross-reference to marriage stars).'+SAG,'RM','Vagdanavidhi (Kasyapa quoted), printed p.529','विवाहोक्तेषु ऋक्षेषु',m(RM537,KQ,X)),
 ('S20',S,'vara','On a weekday other than Tuesday.'+SAG,'RM','Vagdanavidhi (Kasyapa quoted), printed p.529','कुजवर्जितवासरे',m(RM537,KQ)),
 ('S21',S,'procedure','The girl is chosen (varayet) together with a group of elderly Brahmins, with fragrances, garlands, rice and fruit.'+SAG,'RM','Vagdanavidhi (Kasyapa quoted), printed p.529','सहवृद्धद्विजगणो वरयेत्कन्यकां सतीम्',m(RM537,KQ)),
 ('S22',S,'deity','Shachi (Indrani) is worshipped first.'+SAG,'RM','Vagdanavidhi (Kasyapa quoted), printed p.529','आदौ कृत्वा शचीपूजां पश्चात्सर्वं समाचरेत्',m(RM537,KQ)),
 ('S23',S,'sequence','Shachi puja comes first, then everything else.'+SAG,'RM','Vagdanavidhi (Kasyapa quoted), printed p.529','आदौ कृत्वा शचीपूजां पश्चात्सर्वं समाचरेत्',m(RM537,KQ)),
 ('S24',S,'nakshatra','Jyotirnibandha (as quoted): Uttarashadha, the three Purvas, Shravana, Dhanishtha, Ashvini, Krittika, Anuradha, or the marriage stars (decoding given by the nibandha itself).'+SAG,'RM','Vagdanavidhi (Jyotirnibandha quoted), printed p.530','विश्वर्क्षपूर्वात्रयकर्णयुग्माश्विन्यग्निमैत्रैश्च विवाहभैर्वा',m(RM538,{'quoted_authority':'Jyotirnibandha as quoted by Samskara Ratnamala; original not seen'})),
 ('S25',S,'ritual_direction','The chooser faces west and chooses the girl, who faces east, with fruit etc.'+SAG,'RM','Vagdanavidhi (Jyotirnibandha quoted), printed p.530','प्रत्यङ्मुखस्तां वरयेत्कुमारीं फलादिभिः प्राग्वदनां सुवेषाम्',m(RM538,{'quoted_authority':'Jyotirnibandha as quoted by Samskara Ratnamala; original not seen'})),
 ('S26',S,'masa','Another smriti (as quoted): vagdana in a month fit for marriage.'+SAG,'RM','Vagdanavidhi (smrtyantara quoted), printed p.530','कुर्याद्वैवाहिके मासि वाग्दानं द्विजसत्तमः',m(RM538,X,{'quoted_authority':'unnamed smrtyantara as quoted by Samskara Ratnamala'})),
 ('S27',S,'time_of_day','Prayoga: at an auspicious muhurta indicated by an astrologer; no clock-time stated.'+SAG,'RM','Vagdanaprayoga, printed p.530','ज्योतिर्विदादिष्टे शुभे मुहूर्ते',m(RM538,X)),
 ('S28',S,'ritual_location','Prayoga: the groom\'s father and party go to the girl\'s house after seeing omens and sit in the courtyard.'+SAG,'RM','Vagdanaprayoga, printed p.530','कन्यागृहमेत्य प्राङ्गण उपविशेत्',RM538),
 ('S29',S,'other_doshas','Prayoga: omens are observed before setting out (śakuna-darśana); which omens count is not stated here.'+SAG,'RM','Vagdanaprayoga, printed p.530','शकुनदर्शनपूर्वकं',m(RM538,X)),
 # ---- sagai: Muhurta Prakasha ----
 ('S30',S,'age','Kumari-varana (and gift, mekhala-bandha) is auspicious after the 5th year from birth or conception. HISTORICAL source statement only; must not be operationalised (modern legal marriage-age law governs).','MP','5.146, printed p.78 (inferred)','जन्मतो गर्भाधानाद्वा पंचमाब्दात्परं शुभम्',m(MP92,{'safety_scope':'historical_child_age_rule_do_not_implement'})),
 ('S31',S,'tithi','Parallel of S14 (same verse, attributed to no authority here): avoid māsādya day, rikta, ashtami, navami. The Hindi tika reads māsādya as Shukla pratipada (commentator layer, Interp.).','MP','5.148 with Bhashatika, printed p.79','मासाद्यदिवसं १ रिक्ता ४ । १४ अष्टमीं ८ नवमीं ९ तिथिम्',MP93),
 ('S32',S,'vara','Parallel of S20: weekday other than Tuesday.','MP','5.147, printed p.79','कुजवर्जितवासरे',MP93),
 ('S33',S,'tara_bala','Parallel of S15: Moon and tara strength.','MP','5.147, printed p.79','चन्द्रताराबलान्विते',MP93),
 ('S34',S,'chandra_bala','Parallel of S16: Moon strength.','MP','5.147, printed p.79','चन्द्रताराबलान्विते',MP93),
 ('S35',S,'nakshatra','Hindi tika to v.144 ("sagai ka muhurta"): three Purvas, Krittika, three Uttaras and Rohini are best for choosing the groom (vara-varana subtype).','MP','5.144 Bhashatika, printed p.78 (inferred)','पू. ३, कृ. उ. ३ रो यह नक्षत्र वरके वरनेमें श्रेष्ठ हैं',m(MP92,{'commentary_layer':'Hindi Bhashatika'})),
 # ---- janma vs nama rashi (MP 5.150-152) ----
 ('S36',GN,'chandra_bala','For house (gṛhe), village, country, war, service and dealings the name-rashi is primary, not the birth rashi. Applying "gṛhe" to griha pravesh is Interp. CONFLICTS with 5.152 ("sarvamāṅgalye" -> birth rashi) — unresolved.','MP','5.150, printed p.79','देशे ग्रामे गृहे युद्धे सेवायां व्यवहारके । नामराशेः प्रधानत्वं',m(MP93,X)),
 ('S37',GO,'chandra_bala','Same as S36 for an old/re-entered house (gṛhe is not sub-typed by the source; Interp.). Conflict with 5.152 kept.','MP','5.150, printed p.79','देशे ग्रामे गृहे युद्धे सेवायां व्यवहारके । नामराशेः प्रधानत्वं',m(MP93,X)),
 ('S38',V,'chandra_bala','For marriage, all auspicious rites, travel and planetary transits the birth rashi is primary, not the name rashi.','MP','5.152, printed p.79','विवाहे सर्वमांगल्ये यात्रादौ ग्रहगोचरे । जन्मराशेः प्रधानत्वं',MP93),
 ('S39',TR,'chandra_bala','For travel (yātrādau) the birth rashi is primary for Moon/transit evaluation.','MP','5.152, printed p.79','विवाहे सर्वमांगल्ये यात्रादौ ग्रहगोचरे । जन्मराशेः प्रधानत्वं',MP93),
 # ---- simanta: Shighrabodha ----
 ('S40',SI,'masa','Simanta is held in the 8th month only (pumsavana: first three months). CONFLICTS with Grhya 4/6/8 and others — unresolved.','SB','Pumsavana-simanta muhurta v.5, printed p.45 (inferred)','सीमन्ते त्वष्टमो मतः',SB57),
 ('S41',SI,'nakshatra','Stars: Ardra-triad, two Bhadrapadas, Mrigashira, Revati, Shravana, Hasta, Mula-triad (all pumsavana rules apply to simanta per v.5).','SB','v.4, printed p.45 (inferred)','आर्द्रात्रयं भाद्रयुग्मं मृगः पूषा श्रुतिः करः',SB57),
 ('S42',SI,'vara','Weekdays Mars, Sun, Jupiter.','SB','v.4, printed p.45 (inferred)','कुजार्केज्या वारा',SB57),
 ('S43',SI,'tithi','Any tithi except rikta.','SB','v.4, printed p.45 (inferred)','रिक्तां विना तिथिः',SB57),
 ('S44',SI,'lagna','Lagna other than movable (cara).','SB','v.5, printed p.45 (inferred)','चरवर्जितलग्नकम्',SB57),
 # ---- griha pravesh: Shighrabodha (generic gṛhapraveśa; new entry by default) ----
 ('S45',GN,'nakshatra','Avoid Vishakha, Bharani, Ashlesha and Mrigashira for house entry.','SB','Grihapravesha v.41, printed p.53 (inferred)','विशाखा भरणी हेयाऽऽश्लेषाख्या च मृगस्तथा',SB65),
 ('S46',GN,'tithi','Avoid amavasya and rikta tithis.','SB','v.41, printed p.53 (inferred)','अमावास्या च रिक्ता च',SB65),
 ('S47',GN,'vara','Avoid Tuesday and Sunday.','SB','v.41, printed p.53 (inferred)','वारौ भौमरवी तथा',SB65),
 ('S48',GN,'masa','Months Vaishakha, Shravana, Phalguna and Ashvina. Shravana and Ashvina differ from NP 1.56 and other witnesses — kept unresolved.','SB','v.42, printed p.53 (inferred)','गृहप्रवेशो वैशाखे श्रावणे फाल्गुने तथा',SB65),
 ('S49',GN,'lagna','Fixed lagna.','SB','v.42, printed p.53 (inferred)','स्थिरे लग्ने',SB65),
 ('S50',GN,'paksha','In the bright fortnight (sita dala; Hindi tika: shukla paksha).','SB','v.42, printed p.53 (inferred)','सिते दले',SB65),
 ('S51',GN,'chandra_bala','With an auspicious Moon (śubhe candre); criteria not defined here.','SB','v.42, printed p.53 (inferred)','शुभे चन्द्रे',m(SB65,X)),
]
EDGES=[]
