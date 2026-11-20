import add8
from sk import r,m,D,C
B='bride_entry';V='Vadhūpraveśa';Dv='dviragamana';DS='Dvirāgamana'
add8.add('B46_kaustubha_vagdana_vadhu_dviragamana',m,[
 r('sagai_vagdana','nakshatra','विवाहनक्षत्रयुते सुदिने',443,'211','Anantadeva (prayoga)',D,'Vāgdāna-prayoga','SK n443: betrothal on an auspicious day joined with a marriage nakṣatra, so it uses the vivāha nakṣatra list (see B45).','require',context_quote='अथ वाग्दानादिप्रयोगः ॥ विवाहनक्षत्रयुते सुदिने वरस्य पित्रादिः सुहृद्भिः सह कन्यागृहं गत्वा'),
 r(B,'masa','मार्गशीर्षे तथा माघे माधवे ज्येष्ठसंज्ञके',479,'229','Jayanta',D,V,'SK n479 (Jayanta): the new bride\'s entry is very auspicious in Mārgaśīrṣa, Māgha, Vaiśākha (Mādhava) and Jyeṣṭha.','prefer'),
 r(B,'event_relative_day','आरभ्योद्वाहदिवसात् षष्ठे वाप्यष्टमे दिने । वधूप्रवेशः संपत्त्यै दशमेऽथ समे दिने',479,'229','Nārada',D,V,'SK n479 (Nārada): counting from the wedding day, entry on the 6th, 8th or 10th, or another even day, brings prosperity.','prefer'),
 r(B,'event_relative_day','विवाहमारभ्य वधूप्रवेशो युग्मे तिथौ षोडशवासरान्तात्',479,'229','Saṃgraha',D,V,'SK n479 (Saṃgraha): entry on an even tithi within 16 days of the wedding; after that, in odd months/years (per the following line, W, not transcribed).','prefer'),
 r(B,'day_count','वधूप्रवेशः प्रथमे तृतीये शुभप्रदः पंचमके तथाब्दे',479,'229','Prayogaratna',D,V,'SK n479 (Prayogaratna): bride entry in the 1st, 3rd or 5th year is auspicious; 2nd and 4th bring separation/sorrow.','prefer'),
 r(B,'guru_shukra_asta','वधूप्रवेशमांगल्ये न मौढ्यं गुरुशुक्रयोः',479,'229','Māṇḍavya',D,V,'SK n479 (Māṇḍavya): for the bride-entry rite, Jupiter/Venus combustion is not a defect. Source-scoped EXEMPTION.','exempt'),
 r(B,'nakshatra','पुष्ये च मैत्रे च वधूप्रवेशो रिक्तेतरे व्यर्ककुजे च शस्तः',480,None,'Vyavahāratattva',D,V,'SK n480 (Vyavahāratattva): bride entry is commended in Puṣya and Anurādhā (among the listed stars), on a non-riktā tithi, and not on Sunday or Tuesday.','prefer'),
 r(B,'exemption','विवाहमारभ्य वधूप्रवेशो युग्मे तिथौ षोडशवासरांतान् । नवात्र ऋक्षं न तिथिर्न योगो न वारशुद्ध्यादि विचारणीयम्',480,None,'(cited verse)',D,V,'SK n480: within 16 days of the wedding, on an even tithi, there is no need to check nakṣatra, tithi, yoga or weekday. RULE ARCHITECT: an event_relative window that suppresses other checks.','exempt'),
 r(Dv,'masa','माघफाल्गुनवैशाखे शुक्लपक्षे शुभे दिने । गुर्वादित्यविशुद्धौ स्यान्नित्यं पत्नीद्विरागमः',480,None,'Ṛkṣoccaya',D,DS,'SK n480 (Ṛkṣoccaya): dvirāgamana in Māgha, Phālguna or Vaiśākha, bright fortnight, on an auspicious day, with Jupiter and Sun strength.','prefer'),
 r(Dv,'paksha','माघफाल्गुनवैशाखे शुक्लपक्षे शुभे दिने । गुर्वादित्यविशुद्धौ स्यान्नित्यं पत्नीद्विरागमः',480,None,'Ṛkṣoccaya',D,DS,'SK n480: bright fortnight for dvirāgamana.','prefer'),
 r(Dv,'other_doshas','नवोढायास्तु वैधव्यं यदुक्तं संमुखे भृगौ । तदेवं विबुधैर्ज्ञेयं केवलं तु द्विरागमे',480,None,'(cited verse)',D,DS,'SK n480: the widowhood danger from Venus in front (pratiśukra) applies only to dvirāgamana, not to the first entry.','avoid'),
 r(Dv,'exemption','द्विरागमनकाले च प्रतिशुक्रो न विद्यते',480,None,'(cited verse)',D,DS,'SK n480: in the stated cases (lines on Venus in Revatī-Kṛttikā etc.; W) pratiśukra does not apply at dvirāgamana. CONFLICT with the preceding line, resolved in the source by special conditions not transcribed.','exempt'),
])
