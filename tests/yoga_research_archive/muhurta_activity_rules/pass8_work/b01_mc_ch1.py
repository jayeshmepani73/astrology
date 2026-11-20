import add8,lib8
MC=lib8.MC
META=dict(source_work='Muhurta Chintamani',source_class='jyotisha',text_type='electional_treatise',edition='Sanskrit Wikisource typed witness (raw wikitext fetched 2026-11-12); print edition/imprint U; verse numbers as in the e-text',url='https://sa.wikisource.org/wiki/मुहूर्त्तचिन्तामणिः',witness='mc_wikisource')
C47='वृद्धत्वास्तशिशुत्व इज्यसितयोर्न्यूनाधिमासे तथा'
assert lib8.found(C47,MC)
L46={'well_digging':('वाप्यारामतडागकूपभवनारम्भप्रतिष्ठे','direct_activity','wells/step-wells/tanks named: "वापी … तडाग … कूप"','1.46'),
 'tree_planting':('वाप्यारामतडागकूपभवनारम्भप्रतिष्ठे','contextual_activity','"आराम" (garden/grove) named, not tree planting as such','1.46'),
 'bhoomi_pujan_shilanyas':('वाप्यारामतडागकूपभवनारम्भप्रतिष्ठे','direct_activity','"भवनारम्भ" (beginning a house) named','1.46'),
 'idol_pratishtha':('नीलोद्वाहमथातिपन्नशिशुसंस्कारान् सुरस्थापनम्','direct_activity','"सुरस्थापनम्" (installing a deity) named; 1.46 also has "प्रतिष्ठे"','1.46'),
 'bride_entry':('ऽऽरम्भोत्सर्गवधूप्रवेशनमहादानानि सोमाष्टके','direct_activity','"वधूप्रवेशन" named','1.46'),
 'new_grain_eating':('गोदानाग्रयणप्रपाप्रथमकोपाकर्म वेदव्रतं','contextual_activity','"आग्रयण" (first-fruits offering of the new grain) named, not eating new grain as such','1.46'),
 'upakarma':('गोदानाग्रयणप्रपाप्रथमकोपाकर्म वेदव्रतं','direct_activity','"प्रथमकोपाकर्म" (the first upakarma) named','1.46'),
 'vedarambha':('गोदानाग्रयणप्रपाप्रथमकोपाकर्म वेदव्रतं','contextual_activity','"वेदव्रतं" (Vedic vows) named','1.46'),
 'diksha':('दीक्षामौञ्जिविवाहमुण्डनमपूर्वं देवतीर्थेक्षणं','direct_activity','"दीक्षा" named','1.47'),
 'upanayana':('दीक्षामौञ्जिविवाहमुण्डनमपूर्वं देवतीर्थेक्षणं','direct_activity','"मौञ्जि" named','1.47'),
 'vivah':('दीक्षामौञ्जिविवाहमुण्डनमपूर्वं देवतीर्थेक्षणं','direct_activity','"विवाह" named','1.47'),
 'mundan_chudakarana':('दीक्षामौञ्जिविवाहमुण्डनमपूर्वं देवतीर्थेक्षणं','direct_activity','"मुण्डनम्" named','1.47'),
 'travel':('संन्यासाग्निपरिग्रहौ नृपतिसन्दर्शाऽभिषेकौ गमम्','direct_activity','"गमम्" (journey) named; the same line-pair also has "अपूर्वं देवतीर्थेक्षणं" (a first pilgrimage visit)','1.47'),
 'royal_coronation':('संन्यासाग्निपरिग्रहौ नृपतिसन्दर्शाऽभिषेकौ गमम्','direct_activity','"अभिषेकौ" (royal consecration) named','1.47'),
 'yajna_havan':('संन्यासाग्निपरिग्रहौ नृपतिसन्दर्शाऽभिषेकौ गमम्','contextual_activity','"अग्निपरिग्रह" (taking up the sacred fires) and "चातुर्मास्य" named, not havan in general','1.47'),
 'samavartana':('चातुर्मास्यसमावृती श्रवणयोर्वेधं परीक्षां त्यजेद्','direct_activity','"समावृती" named','1.47'),
 'karnavedha':('चातुर्मास्यसमावृती श्रवणयोर्वेधं परीक्षां त्यजेद्','direct_activity','"श्रवणयोर्वेधं" (piercing the ears) named','1.47')}
R=[]
for a,(q,tag,basis,cv) in L46.items():
    R.append(dict(activity=a,factor='guru_shukra_asta',quote=q,quote_kind='VQ',local_copy=MC,source_activity_pair_support=tag,basis=basis,citation='MC 1.46–47',cv=cv+' (condition 1.47)',polarity='avoid',
      interp='MC 1.46–47 lists this act among those to be given up ("त्यजेत्") while Jupiter or Venus (इज्य, सित) is combust, "old" or "infant" ("वृद्धत्वास्तशिशुत्व इज्यसितयोः").',condition_context='condition line: "'+C47+'"'))
    R.append(dict(activity=a,factor='adhika_masa',quote=q,quote_kind='VQ',local_copy=MC,source_activity_pair_support=tag,basis=basis,citation='MC 1.46–47',cv=cv+' (condition 1.47)',polarity='avoid',
      interp='MC 1.46–47: the same list is also to be given up in a deficient or intercalary month ("न्यूनाधिमासे तथा").',condition_context='condition line: "'+C47+'"'))
R+=[dict(activity='jewellery_wearing',factor='guru_shukra_asta',quote='प्रोचुस्तद्वद्दन्तरत्नादिभूषाम्',quote_kind='VQ',local_copy=MC,source_activity_pair_support='direct_activity',basis='"दन्तरत्नादिभूषाम्" (ornaments of ivory, gems etc.) named',citation='MC 1.48',polarity='avoid',
     interp='MC 1.48: likewise (तद्वत्) ornaments of ivory, gems etc. are declared to be avoided like the 1.46–47 acts: in combustion ("अस्ते वर्ज्यं") and when Jupiter is in Leo or Capricorn.',condition_context='"अस्ते वर्ज्यं सिंहनक्रस्थजीवे"'),
   dict(activity='jewellery_wearing',factor='other_doshas',quote='अस्ते वर्ज्यं सिंहनक्रस्थजीवे वर्ज्यं केचिद्वक्रगे चातिचारे',quote_kind='VQ',local_copy=MC,source_activity_pair_support='contextual_activity',basis='the act is named in the same verse ("तद्वद्दन्तरत्नादिभूषाम्")',citation='MC 1.48',polarity='avoid',
     interp='MC 1.48: avoid with Jupiter in Leo or Capricorn; some also avoid Jupiter retrograde or in atichara; others (प्रोचुः) also in gurvaditya and in a fortnight of 13 days ("गुर्वादित्ये विश्वघस्रेऽपि पक्षे"); the verse applies this "likewise" to ivory/gem ornaments.'),
   dict(activity='vivah',factor='regional',quote='सिंहे गुरौ सिंहलवे विवाहो नेष्टोऽथ गोदोत्तरतश्च यावत्',quote_kind='VQ',local_copy=MC,source_activity_pair_support='direct_activity',basis='"विवाहो" named',citation='MC 1.49',polarity='avoid',
     interp='MC 1.49: marriage is not desired with Jupiter in Leo (or in the Leo navamsha) from north of the Godavari up to the south bank of the Bhagirathi; the fault does not apply in other regions, nor when the Sun is in Aries ("नान्यत्र देशे तपनेऽपि मेषे").'),
   dict(activity='vivah',factor='regional',quote='मघादिपञ्चपादेषु गुरुः सर्वत्र निन्दितः',quote_kind='VQ',local_copy=MC,source_activity_pair_support='contextual_activity',basis='continues the 1.49 marriage verse; 1.50 itself does not name the act',citation='MC 1.50',polarity='avoid',
     interp='MC 1.50: Jupiter in the first five padas from Magha is censured everywhere; in the other padas of Leo there is no fault except between the Ganga and the Godavari.'),
   dict(activity='vivah',factor='apavada',quote='मेषेऽर्के सन् व्रतोद्वाहो गङ्गागोदान्तरेऽपि च',quote_kind='VQ',local_copy=MC,source_activity_pair_support='direct_activity',basis='"उद्वाहो" named',citation='MC 1.51',polarity='permit',
     interp='MC 1.51: with the Sun in Aries, vrata (upanayana) and marriage are good even between the Ganga and Godavari during Simha-guru.'),
   dict(activity='upanayana',factor='apavada',quote='मेषेऽर्के सन् व्रतोद्वाहो गङ्गागोदान्तरेऽपि च',quote_kind='VQ',local_copy=MC,source_activity_pair_support='direct_activity',basis='"व्रत" (vratabandha) named',citation='MC 1.51',polarity='permit',
     interp='MC 1.51: with the Sun in Aries, vrata (upanayana) is good even between the Ganga and Godavari during Simha-guru.'),
   dict(activity='vivah',factor='regional',quote='सर्वः सिंहगुरुर्वर्ज्यः कलिङ्गे गौडगुर्जरे',quote_kind='VQ',local_copy=MC,source_activity_pair_support='contextual_activity',basis='same verse as the marriage exemption; the line itself does not name the act',citation='MC 1.51',polarity='avoid',
     interp='MC 1.51: in Kalinga, Gauda and Gujarat the whole Simha-guru period is to be avoided.'),
   dict(activity='vivah',factor='holashtak',quote='विवाहादिशुभे नेष्टं होलिकाप्राग्दिनाष्टकम्',quote_kind='VQ',local_copy=MC,source_activity_pair_support='direct_activity',basis='"विवाहादि" named',citation='MC 1.40',polarity='avoid',
     interp='MC 1.40: the eight days before Holika are not desired for marriage and other auspicious acts — stated for the banks of the Vipasha, Iravati and Shutudri and Tripushkara ("विपाशेरावतीतीरे शुतुद्रवाश्च त्रिपुष्करे").',condition_context='regional: "विपाशेरावतीतीरे शुतुद्रवाश्च त्रिपुष्करे"'),
   dict(activity='griha_pravesh_new',factor='vara',quote='गृहप्रवेशे यात्रायां विवाहे च यथाक्रमम्',quote_kind='VQ',local_copy=MC,source_activity_pair_support='general_entry_rule_entry_type_not_specified',basis='"गृहप्रवेशे" named; entry type not stated',citation='MC 1.22',polarity='avoid',
     interp='MC 1.22: in house entry avoid Ashvini on Tuesday ("भौमेऽश्विनीं"); travel and marriage get Saturday-Rohini and Thursday-Pushya respectively ("यथाक्रमम्").',condition_context='"भौमेऽश्विनीं शनौ ब्राह्मं गुरौ पुष्यं विवर्ज्जयेत्"'),
   dict(activity='travel',factor='vara',quote='भौमेऽश्विनीं शनौ ब्राह्मं गुरौ पुष्यं विवर्ज्जयेत्',quote_kind='VQ',local_copy=MC,source_activity_pair_support='direct_activity',basis='"यात्रायां" named in the first half (1.22)',citation='MC 1.22',polarity='avoid',
     interp='MC 1.22: in travel avoid Rohini (ब्राह्म) on Saturday (order "यथाक्रमम्": house entry–Tuesday Ashvini, travel–Saturday Rohini, marriage–Thursday Pushya).',condition_context='"गृहप्रवेशे यात्रायां विवाहे च यथाक्रमम्"'),
   dict(activity='vivah',factor='vara',quote='भौमेऽश्विनीं शनौ ब्राह्मं गुरौ पुष्यं विवर्ज्जयेत्',quote_kind='VQ',local_copy=MC,source_activity_pair_support='direct_activity',basis='"विवाहे" named in the first half (1.22)',citation='MC 1.22',polarity='avoid',
     interp='MC 1.22: in marriage avoid Pushya on Thursday (third member of "यथाक्रमम्").',condition_context='"गृहप्रवेशे यात्रायां विवाहे च यथाक्रमम्"'),
   dict(activity='travel',factor='other_doshas',quote='करोऽर्काद्यमघण्टकाश्च शुभे विवर्ज्या गमने त्ववश्यम्',quote_kind='VQ',local_copy=MC,source_activity_pair_support='direct_activity',basis='"गमने" named',citation='MC 1.9',polarity='avoid',
     interp='MC 1.8–9: the dagdha/visha/hutashana tithis by weekday and the yamaghantaka nakshatras from Sunday (Magha, Vishakha, Ardra, Mula, Krittika, Rohini, Hasta) are to be avoided in auspicious acts, and necessarily ("अवश्यम्") in travel.'),
   dict(activity='travel',factor='other_doshas',quote='केचिद्यामोत्तरञ्चान्ये यात्रायामेव निन्दितान्',quote_kind='VQ',local_copy=MC,source_activity_pair_support='direct_activity',basis='"यात्रायाम्" named',citation='MC 1.41',polarity='avoid',
     interp='MC 1.41: mrityu, krakacha, dagdha etc. are called good when the Moon is favourable; some allow them after the first yama, others say they are censured only in travel ("यात्रायामेव निन्दितान्").'),
   dict(activity='shaving',factor='tithi',quote='षष्ठ्यष्टमी भूतविधुक्षयेषु नो सेवेत ना तैलपले क्षुरं रतम्',quote_kind='VQ',local_copy=MC,source_activity_pair_support='direct_activity',basis='"क्षुरं" (razor) named',citation='MC 1.7',polarity='avoid',
     interp='MC 1.7: a man should not use oil, meat, the razor or sex on the 6th, 8th, "भूत" (14th) and "विधुक्षय" days (read as the full/new-moon days; the compound is not split in the e-text and no commentary was checked here).',pass8_note='reading of "भूतविधुक्षयेषु" not settled from a commentary')]
for x in R:
    if x.get('condition_context'):
        import re
        for q in re.findall(r'"([^"]+)"',x['condition_context']):assert lib8.found(q,MC),q
add8.add('B01_mc_ch1',META,R,pairs={})
