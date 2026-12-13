from lib7c import *
from d1_vivah import ram
NH='When entry into a new house is effected under such a combination, prosperity and long life are said to be conferred on the person concerned.'
BN='Raman p.135–136 house-entry passage names the new house ("in the new house before they enter"; "When entry into a new house is effected")'
ram('GRIHA_PRAVESH_NEW-009',D,'Griha Pravesam should not be done when the wife is in advanced pregnancy (above 6 months).',129,136,BN+'; this sentence itself says only "Griha Pravesam"',ev=NH)
ram('GRIHA_PRAVESH_NEW-007-C01',D,'The lagna or the ascendant should be a fixed sign.',129,136,BN,ev=NH,note='text: fixed sign "should be"; record wording "best"')
ram('GRIHA_PRAVESH_NEW-007-C02',D,'Common signs are ordinary',129,136,BN,ev=NH)
ram('GRIHA_PRAVESH_NEW-007-C03-P4C01',D,'movable signs should be scrupulously avoided.',129,136,BN,ev=NH)
ram('GRIHA_PRAVESH_NEW-007-C03-P4C02',D,'Provided, however, the Navamsa Lagna is Taurus, a movable sign may be selected.',129,136,BN,ev=NH)
ram('GRIHA_PRAVESH_NEW-007-C04',D,'The 8th house from the lagna should be vacant.',129,136,BN,ev=NH)
for i in 'GRIHA_PRAVESH_NEW-007-C05 GRIHA_PRAVESH_NEW-007-C06 GRIHA_PRAVESH_NEW-007-C07'.split():
    ram(i,D,"Griha Pravesam done in one's own Janma Rasi, Janma Nakshatra or Janma Lagna, will produce highly beneficial results.",129,136,BN,ev=NH)
dec('GRIHA_PRAVESH_NEW-010',D,q="yajuṣāgāraṃ prapādyottarapūrvadeśe 'gārasyottarayāgniṃ pratiṣṭhāpayati",lc=APGS,kind='VQ',loc='ĀpGS 17.7 (GRETIL)',basis='ĀpGS 17.1–17.7 is one sequence: the house is laid out and built (17.1 "agarāvakāśam", 17.3 sthūṇā, 17.5 vaṃśa) and the fire is then led into that house ("agāraṃ prapādya"); the newly built house is the text\'s subject, the word "new" is not used',ev='dakṣiṇāpratyakpravaṇamagarāvakāśamuddhatya')
M1='सौम्यायने ज्येष्ठतपोऽन्त्यमाधवे'
mc('GRIHA_PRAVESH_NEW-001-P3C01',D,M1,13,'MC 13.1',named='यत्रानिवृतौ नृपतेर्नवे गृहे',note='the same verse also covers a king returning from an expedition ("यत्रानिवृतौ नृपतेः", typed e-text spelling)')
mc('GRIHA_PRAVESH_NEW-001-P3C02',D,M1,13,'MC 13.1',named='यत्रानिवृतौ नृपतेर्नवे गृहे')
EN='अग्रेऽम्बुपूर्णं कलशं द्विजांश्च कृत्वा विशेद्वेश्म भकूटशुद्धम्'
BGE='verse names house entry ("विशेद्वेश्म") in the house-entry chapter but not the entry type; the type is named only in 13.1 (new) and 13.2 (old)'
for i,q in [('GRIHA_PRAVESH_NEW-003-P3C01','शुद्धाम्बुरन्ध्रे विजनुर्भमृत्यौ'),('GRIHA_PRAVESH_NEW-003-P3C02','शुद्धाम्बुरन्ध्रे विजनुर्भमृत्यौ'),('GRIHA_PRAVESH_NEW-003-P3C03','व्यर्काररिक्ताचरदर्शचैत्रे'),('GRIHA_PRAVESH_NEW-003-P3C04','व्यर्काररिक्ताचरदर्शचैत्रे'),('GRIHA_PRAVESH_NEW-003-P3C05','व्यर्काररिक्ताचरदर्शचैत्रे'),('GRIHA_PRAVESH_NEW-003-P3C06','व्यर्काररिक्ताचरदर्शचैत्रे')]:
    mc(i,GE,q,13,'MC 13.4',basis=BGE,ev=EN)
D5='पूर्णे तिथौ प्राग्वदने गृहे शुभो'
for i,q in [('GRIHA_PRAVESH_NEW-004-P3C01',D5),('GRIHA_PRAVESH_NEW-004-P3C02','नन्दादिके याम्यजलोत्तरानने'),('GRIHA_PRAVESH_NEW-004-P3C03','नन्दादिके याम्यजलोत्तरानने'),('GRIHA_PRAVESH_NEW-004-P3C04','नन्दादिके याम्यजलोत्तरानने')]:
    mc(i,GE,q,13,'MC 13.5',basis='verse names house-door facing for entry in the house-entry chapter but not the entry type',ev='गृहप्रवेशप्रकरणम् १३')
NS='sources/z130731000521_body.txt'
def nsd(ids,tag,q,loc,basis,ev=None,**k):dec(ids,tag,q=q,lc=NS,kind='VQ',loc=loc+' (TransLiteral typed Nirnayasindhu with Marathi, '+NS+')',basis=basis,ev=ev,**k)
BNS='Nirnayasindhu section "अथगृहप्रवेशः" names house entry; the quoted verse does not name the entry type'
nsd('GRIHA_PRAVESH_NEW-005-P3C01',GE,'पुष्येधनिष्ठामृगवारुणेषुस्वायंभुवर्क्षेत्रिषुचोत्तरासु','Nirnayasindhu III purvardha, Grihapravesha, Ratnakosha quoted',BNS,ev='अक्षीणचंद्रेशुभदोनृपस्यतिथावरिक्तेचगृहप्रवेशः')
nsd('GRIHA_PRAVESH_NEW-005-P3C02',GE,'रिक्तातिथिश्चापिमृदुध्रुवर्क्षेसौम्य','Nirnayasindhu III purvardha, Grihapravesha, Vrddha Gargya quoted',BNS+' ("प्रविशेद्गृहाणि")',ev='प्रविशेद्गृहाणि',note='typed e-text has a split "सौम्य यनेचप्रविशेद्गृहाणि"; the text names Vṛddha-Gārgya ("वृद्धगार्ग्यः")')
nsd('GRIHA_PRAVESH_NEW-006-P3C01',GE,'चंद्रजार्यसितवासरेषुचश्रीकरंसुतमहार्थलाभदं','Nirnayasindhu III purvardha, Grihapravesha, Vasishtha quoted',BNS,ev='अथगृहप्रवेशः')
nsd('GRIHA_PRAVESH_NEW-006-P3C02',GE,'सूर्यसूनुदिवसेस्थिरप्रदंकिंतुचौरभयमत्रनिर्दिशेत्','Nirnayasindhu III purvardha, Grihapravesha, Vasishtha quoted',BNS,ev='अथगृहप्रवेशः')
M2='जीर्णे गृहेऽग्न्यादिभयान्नवेऽपि मार्गोर्जयोः श्रावणिकेऽपि सन् स्यात्'
mc('GRIHA_PRAVESH_OLD-001',D,M2,13,'MC 13.2',named='जीर्णे गृहे')
mc('GRIHA_PRAVESH_OLD-002',D,'वेशोऽम्बुपेज्यानिलवासवेषु नावश्यमस्तादिविचारणाऽत्र',13,'MC 13.2',named='जीर्णे गृहेऽग्न्यादिभयान्नवेऽपि')
mc('GRIHA_PRAVESH_OLD-003',D,'वेशोऽम्बुपेज्यानिलवासवेषु नावश्यमस्तादिविचारणाऽत्र',13,'MC 13.2',named='जीर्णे गृहेऽग्न्यादिभयान्नवेऽपि')
mc('GRIHA_PRAVESH_AFTER_TRAVEL-002',RR,'यद्येकस्मिन् दिवसे महीपतेर्निर्गमप्रवेशौ स्तः',11,'MC 11.81',basis='MC 11.80–81 (travel chapter) concern a king\'s same-day departure from and entry into a CITY ("महीपतेरेकदिने पुरात् पुरे यदा भवेतां गमनप्रवेशकौ"); entry into a house after travel is not named',ev='महीपतेरेकदिने पुरात् पुरे यदा भवेतां गमनप्रवेशकौ',
    conflict='FILING: record is filed under house entry after travel; the verses speak of entering a city (पुरे), not a house')
