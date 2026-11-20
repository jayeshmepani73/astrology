import add8
from sg import r,m,D,C,G,E
J='Janmacandra-vicāra (1.4)';P='Vadhūpraveśa / pratiśukra (1.8)'
LA='स्वभवनपुरप्रवेशे देशानां विप्लवे तथोद्वाहे । नववध्वा गृहगमने प्रतिशुक्रविचारणा नास्ति'
MA='नित्ययाने गृहे जीर्णे प्राशनान्तेषु सप्तसु । वधूप्रवेशमाङ्गल्ये न मौढ्यं गुरुशुक्रयोः'
SA='एकग्रामे पुरे वाऽपि दुर्भिक्षे राष्ट्रविप्लवे । विवाहे तीर्थयात्रायां प्रतिशुक्रो न दुष्यति'
VA='नगरगृहप्रवेशे जन्मचन्द्रः प्रशस्त इति वदति वराहः क्षौरयात्रां विहाय'
recs=[
 r('travel','chandra_bala','प्रयाणे प्राणसन्देहो भैषज्ये मरणं ध्रुवम् । विवाहे विधवा नारी जन्मेन्दुफलमीदृशम्',277,'210','Ratnasaṃgraha',D,J,'SG p.210 (Ratnasaṃgraha): the Moon in the birth sign (janma-candra) endangers life in travel, kills in medicine, and widows the bride in marriage.','avoid'),
 r('vivah','chandra_bala','प्रयाणे प्राणसन्देहो भैषज्ये मरणं ध्रुवम् । विवाहे विधवा नारी जन्मेन्दुफलमीदृशम्',277,'210','Ratnasaṃgraha',D,J,'SG p.210: janma-candra in marriage widows the bride. CONFLICT with Varāha (same page) who commends janma-candra for marriage.','avoid'),
 r('griha_pravesh_new','chandra_bala',VA,277,'210','Varāha',E,J,'SG p.210 (Varāha): janma-candra is commended for agriculture, house(-building), marriage, coronation, first union, ornaments, lordship and entry into a town or house, but not for tonsure or travel. Entry type not stated.','permit'),
 r('travel','chandra_bala',VA,277,'210','Varāha',D,J,'SG p.210 (Varāha): janma-candra excluded for travel.','avoid'),
 r('travel','other_doshas','पूर्वतोऽभ्युदिते शुक्रे प्रयायाद्दक्षिणेऽपरे । पश्चादभ्युदिते चैव यायात्पूर्वोत्तरे दिशौ',399,'326','Vīramitrodaya',D,P,'SG p.326 (Vīramitrodaya): when Venus rises in the east, travel south or west; when it rises in the west, travel east or north (avoid facing Venus). The author adds kapāṭa/kaṇṭaka month-direction bars for a bride going to another village.','avoid'),
 r('griha_pravesh_after_travel','exemption',LA,399,'326','Lalla',D,P,'SG p.326 (Lalla): no pratiśukra consideration on entering one\'s own house or town, in national upheaval, at marriage, or for the new bride going to the house. Same verse as SRM p.568.','exempt'),
 r('vivah','exemption',LA,399,'326','Lalla',D,P,'SG p.326 (Lalla): no pratiśukra at marriage.','exempt'),
 r('griha_pravesh_old','guru_shukra_asta',MA,399,'326','Māṇḍavya',D,P,'SG p.326 (Māṇḍavya): Jupiter/Venus combustion is no bar for daily travel, an old house, the seven rites up to annaprāśana, and bride entry. Source-scoped EXEMPTION (same verse as SRM p.569 and SK n479).','exempt'),
 r('travel','guru_shukra_asta',MA,399,'326','Māṇḍavya',D,P,'SG p.326: combustion no bar for daily (routine) travel.','exempt'),
 r('travel','exemption',SA,399,'326','Saṃgraha',D,P,'SG p.326 (Saṃgraha): pratiśukra is no defect within one village or town, in famine or national upheaval, at marriage, or on pilgrimage.','exempt'),
 r('griha_pravesh_new','other_doshas','नैकस्मिन्वत्सरे कार्यौ गृहोद्वाहौ कथञ्चन । नवीनमन्दिरे कन्यां नवोढां न प्रवेशयेत्',399,'326','Jyotirnibandha',C,P,'SG p.326 (Jyotirnibandha): a house (W: building/entry) and a marriage are never to be done in the same year; do not bring a newly married bride into a new house.','avoid'),
 r('bride_entry','other_doshas','नैकस्मिन्वत्सरे कार्यौ गृहोद्वाहौ कथञ्चन । नवीनमन्दिरे कन्यां नवोढां न प्रवेशयेत्',399,'326','Jyotirnibandha',D,P,'SG p.326: no bride entry into a new house.','avoid'),
 r('griha_pravesh_new','time_of_day','वधूप्रवेशो न दिवा प्रशस्तो राजप्रवेशो न निशि प्रशस्तः । दिवा च रात्रौ च गृहप्रवेशः प्रकीर्तितस्तु त्रिविधिः प्रवेशः',399,'326','(cited verse)',E,P,'SG p.326: bride entry is not good by day, a royal entry not by night; house entry is allowed by day and by night. Entry type not stated.','permit'),
 r('bride_entry','time_of_day','वधूप्रवेशो न दिवा प्रशस्तो राजप्रवेशो न निशि प्रशस्तः । दिवा च रात्रौ च गृहप्रवेशः प्रकीर्तितस्तु त्रिविधिः प्रवेशः',399,'326','(cited verse)',D,P,'SG p.326: the author says bride entry is to be at night, not by day. CONFLICT with SRM p.567–569 (day/night rules for vadhūpraveśa).','require'),
]
add8.add('B53_ganapati_griha_travel',m,recs)
