from lib7c import *
from d1_vivah import ram
P22='But in regard to nuptials, sacrifices, first feeding, agriculture, upanayanam, coronation, buying lands, learning the alphabet, Janma Nakshatra is favourable without exception.'
for i in ['ANNAPRASHANA-020','VIDYARAMBHA-006','UPANAYANA-027','PROPERTY_PURCHASE-006','YAJNA_HAVAN-006','ROYAL_CORONATION-004']:ram(i,C,P22,27,22,'activity named in a list of acts')
R21='The remainder numbers of the panchaka (p.20) were not re-checked here'
ram('UPANAYANA-025 UPANAYANA-026',C,'In marriage and Upanayanam, Roga and Mrityu panchka should be avoided.',26,21,'activity named in a two-item list ("marriage and Upanayanam")',note=R21)
ram('BHOOMI_PUJAN_SHILANYAS-008 BHOOMI_PUJAN_SHILANYAS-009',D,'In elections bearing on house building, avoid both Raja and Agni panchaka.',26,21,'sentence names house building',note=R21)
ram('NEW_JOB-003',D,'When an election is to do with occupation, avoid Raja panchaka.',26,21,'sentence names occupation (the record\'s new-job scope)',note=R21)
PU='The ceremony of Pumsavanam should be celebrated in the 3rd month when signs of pregnancy are evident.'
BPU='Raman paragraph on Pumsavanam (printed pp.56–57) names the rite'
ram('PUMSAVANA-011',D,PU,61,56,'sentence names the activity: "Pumsavanam"')
ram('PUMSAVANA-012',D,'All lunar days except the 4th, 6th, 8th, 9th, 12th, 14th, Full Moon and New Moon days are good.',61,56,BPU,ev=PU)
ram('PUMSAVANA-007',D,'All signs except Gemini, Cancer and Virgo are auspicious.',61,56,BPU,ev=PU)
ram('PUMSAVANA-013',D,'Monday, Wednesday, Thursday and Friday are beneficial.',61,56,BPU,ev=PU)
ram('PUMSAVANA-008-C01',D,'The 8th house from the ascendant',61,56,BPU,ev=PU,note='sentence continues on p.57: "should be vacant."')
ram('PUMSAVANA-008-C02',D,'Benefics should be disposed in quadrants or trines.',62,57,BPU+' (p.57 continues the paragraph)',ev=PU)
ram('PUMSAVANA-008-C03 PUMSAVANA-008-C04',D,"The Moon's presence in lagna or the 12th and the ascendant being aspected by Venus brings on prosperity.",62,57,BPU+' (p.57 continues the paragraph)',ev=PU)
NK="Namakarana or naming the child:—The proper day for this ceremony would be the 10th, 12th or 16th day of the child's birth."
ram('NAMKARANA-006',D,NK,63,58,'section names the activity: "Namakarana"',note='continues "If this is not possible, then an auspicious day must be fixed for the purpose."')
ram('NAMKARANA-007',D,'The 4th, 6th, 8th, 9th, 12th, 14th lunar days and Full Moon and New Moon should be avoided.',63,58,'Raman "Namakarana" paragraph',ev=NK)
ram('NAMKARANA-008',D,'As far as possible, the lagna must be rendered strong and the 8th house should be unoccupied.',63,58,'Raman "Namakarana" paragraph',ev=NK)
AF='First Feeding on Rice ( Annaprasana ):—Let the first feeding on rice be done in the 6th, 8th, 9th, or 12th month'
ram('ANNAPRASHANA-010',D,AF,64,59,'section names the activity: "First Feeding on Rice ( Annaprasana )"')
ram('ANNAPRASHANA-011',D,'The 10th house must be unoccupied.',64,59,'Raman "First Feeding on Rice ( Annaprasana )" paragraph',ev=AF)
ram('ANNAPRASHANA-009',D,'The most important factor in this function is the month: hence one should not mind even if Jupiter and Venus are combust.',65,60,'continues the "First Feeding on Rice ( Annaprasana )" section begun on p.59 ("this function")',ev=AF)
ram('KARNAVEDHA-006',D,'either in the forenoon or in the afternoon but never during night.',65,60,'section names the activity: "Ear Boring ( Karnavedha )"',ev='Ear Boring ( Karnavedha ) :—')
UB='Raman upanayana section (p.64 "at the time of Upanayanam"; p.65 running head "GOOD DAYS FOR UPANAYANA")'
ram('UPANAYANA-008-P3C01',D,'The 2nd, 3rd, 5th, 7th, 10th and 13th lunar days in the bright half and the 1st, 2nd and 3rd in the dark half are held to be auspicious.',67,64,UB,ev='disposed to the ascendant at the time of Upanayanam.')
ram('UPANAYANA-008-P3C02',D,'The lunar days to be avoided are 4th, 8th, 9th, 11th, 12th, 14th and Full and New Moon days.',67,64,UB,ev='disposed to the ascendant at the time of Upanayanam.')
ram('UPANAYANA-008-P3C03',D,'Some are of opinion that the 13th is good.',67,64,UB,ev='disposed to the ascendant at the time of Upanayanam.',note='13th is also in the printed bright-half auspicious list of the same paragraph')
ram('UPANAYANA-008-P3C04',D,'Exception: Even the 14th lunar day may be treated as good if the boy is above the prescribed age.',67,64,UB,ev='disposed to the ascendant at the time of Upanayanam.')
ram('UPANAYANA-009',D,'The ceremony should take place before noon.',68,65,'running head names the activity: "GOOD DAYS FOR UPANAYANA"',ev='GOOD DAYS FOR UPANAYANA')
ram('GOLD_JEWELLERY_PURCHASE-001-C01 GOLD_JEWELLERY_PURCHASE-001-C02',D,'Buying Jewellery:—The Sun and the Moon should be well situated and aspected.',103,110,'section names the activity: "Buying Jewellery"')
LM="Lending Money :—One should not lend money on days ruled by Krittika, Makha, Moola, Satabhisha, Uttara, Punarvasu or one's Janmanakshatra day."
ram('LOANS-003-C01',D,LM,104,111,'section names the activity: "Lending Money"')
ram('LOANS-003-C02',D,'Borrowing Money :—Do not borrow money on days ruled by Krittika, Moola, Punarvasu, Dhanishta and Janma Nakshatra.',104,111,'section names the activity: "Borrowing Money"')
ram('LOANS-004-C01',D,'Tuesdays and Fridays are also inauspicious.',104,111,'Raman "Lending Money" paragraph',ev=LM)
ram('LOANS-004-C02',D,'Never lend money on a New Moon Day happening to be Saturday.',104,111,'Raman "Lending Money" paragraph',ev=LM)
ram('LOANS-004-C03',D,"The Moon's situation in Scorpio is bad for the lender.",104,111,'Raman "Lending Money" paragraph',ev=LM)
BB='Buying for Business :—Thursday, the 10th lunar day and the constellation of Pushyami are the best. Tuesday should be completely rejected.'
for i in ['BUSINESS_SHOP_OPENING-002-C01','BUSINESS_SHOP_OPENING-002-C02','BUSINESS_SHOP_OPENING-002-C03','BUSINESS_SHOP_OPENING-002-C04']:
    ram(i,D,BB,105,112,'section names buying for business (trade stock)',note='the heading is buying stock for trade, not opening a shop')
for i in ['BUSINESS_SHOP_OPENING-002-C05','BUSINESS_SHOP_OPENING-002-C06','BUSINESS_SHOP_OPENING-002-C07']:
    ram(i,D,'Mercury, the 2nd lord and the 2nd house should all be fortified.',105,112,'Raman "Buying for Business" paragraph',ev=BB,note='the heading is buying stock for trade, not opening a shop')
ram('BUSINESS_SHOP_OPENING-002-C08',D,'Avoid buying for trade when Mercury is afflicted by Mars',105,112,'sentence names buying for trade',note='the heading is buying stock for trade, not opening a shop')
unres('CONTRACTS-011 CONTRACTS-017 CONTRACTS-018 CONTRACTS-019','activity_not_named: Raman p.112 (pdf 105, page image re-read) heads the passage "Selling for Profit" ("Tuesday should be avoided. Monday, Wednesday and Thursday are the best. While Friday is unpropitious, Saturday is middling."); contracts/agreements are not named')
BL='Buying Lands for Buildings:—The best asterisms for buying a land are Aswini, Rohini, Mrigasira, Punarvasu, Pushyami, Uttara, Hasta, Swati, Anooradha, Uttarashadha, Sravana, Dhanishta, Satabhisha and Uttarabhadra.'
BLB='Raman "Buying Lands for Buildings" section (printed p.137)'
ram('PROPERTY_PURCHASE-003-C01',D,BL,130,137,'section names the activity: "Buying Lands for Buildings"')
ram('PROPERTY_PURCHASE-003-C02',D,'*Riktha Thithies must be scrupulously avoided.',130,137,BLB,ev=BL)
ram('PROPERTY_PURCHASE-002-P3C01',D,'Monday, Wednesday, Thursday and Saturday are good.',130,137,BLB,ev=BL)
ram('PROPERTY_PURCHASE-002-P3C02',D,'Some ancient astrological works recommend Tuesday also as suitable. But in our humble view, Tuesday should be rejected.',130,137,BLB,ev=BL)
FN='At the time of making the final negotiations, let preferably a fixed sign rise and let Jupiter occupy a kendra or thrikona.'
ram('PROPERTY_PURCHASE-004-C01 PROPERTY_PURCHASE-004-C02',D,FN,130,137,BLB,ev=BL)
ram('PROPERTY_PURCHASE-004-C03 PROPERTY_PURCHASE-004-C04',D,'Mars should be placed in the 11th house and he should not be in lagna.',130,137,BLB,ev=BL)
ram('PROPERTY_PURCHASE-004-C05',D,'The lords of lagna and the 7th should be harmoniously disposed.',130,137,BLB,ev=BL)
ram('PROPERTY_PURCHASE-004-C06',D,'Avoid the 11th lord in the 12th.',130,137,BLB,ev=BL)
SO='Surgical Operations :—When possible, operate in the period of the increase of the Moon.'
SB='Raman "Surgical Operations" section (running head "SURGICAL OPERATIONS")'
ram('SURGERY_MEDICAL-002-C01',D,SO,155,167,'section names the activity: "Surgical Operations"')
ram('SURGERY_MEDICAL-002-C02',D,'Never operate at the exact time of the full Moon',155,167,SB,ev=SO)
ram('SURGERY_MEDICAL-002-C03',D,'Let not the Moon at the time of the operation, be in the same sign as at birth.',155,167,SB,ev=SO)
ram('SURGERY_MEDICAL-002-C04',D,'No operation should be done upon the part of the body ruled by the sign through which the Moon is transitting at the time',155,167,SB,ev=SO)
AS='All surgical operations should be commenced on Tuesday or Saturday when Mars is powerful, when the 8th house is unoccupied and when the ruling constellation is Aridra, Jyeshta, Aslesha or Moola coinciding with the 4th, 9th or 14th lunar day.'
for i in ['SURGERY_MEDICAL-004','SURGERY_MEDICAL-006','SURGERY_MEDICAL-003-C01','SURGERY_MEDICAL-003-C02']:ram(i,D,AS,155,167,'sentence names the activity: "surgical operations"')
ram('SURGERY_MEDICAL-005',D,AS,155,167,'sentence names the activity: "surgical operations"',note='polarity: Raman PRESCRIBES the 4th/9th/14th (coinciding with the named stars) for commencing surgery; the record interpretation ("rikta 4/9/14") does not state whether they are required or avoided')
ram('SURGERY_MEDICAL-003-C03',D,'It is very necessary to strengthen the house ruling the part of the body to be operated upon.',155,167,SB,ev=SO)
ram('SURGERY_MEDICAL-003-C04',D,'Mutual aspects between Mars and Saturn should be avoided.',156,168,'end of the Raman "Surgical Operations" paragraph carried over to p.168',ev=SO)
PM='To Prepare Medicines :—Preparation of medicines should be commenced when the lagna is Chara or Dwiswabhava. Common signs should be invariably rejected.'
PMB='Raman "To Prepare Medicines" section (printed p.168)'
ram('MEDICINE_PREPARATION-002-C01 MEDICINE_PREPARATION-002-C02',D,PM,156,168,'section names the activity: "To Prepare Medicines"',note='as printed: "Dwiswabhava" (dual) is allowed and "Common signs" (= dual) rejected in consecutive sentences')
ram('MEDICINE_PREPARATION-003',D,'The 6th, 7th and 8th houses should be unoccupied.',156,168,PMB,ev=PM)
ram('MEDICINE_PREPARATION-004',D,'Sunday, Monday, Wednesday, Thursday and Friday are good.',156,168,PMB,ev=PM)
ram('MEDICINE_PREPARATION-005',D,'Auspicious lunar days are the 1st, 6th, 8th, 4th, 9th, 14th and 11th.',156,168,PMB,ev=PM)
FL='Filing Lawsuits :—Avoid the usual unfavourable lunar days. Aswini, Rohini, Mrigasira, Pushya, Uttara, Hastha, Chitta, Anuradha, Dhanistha and Revati are good.'
FB='Raman "Filing Lawsuits" section (printed p.176)'
ram('LEGAL_MATTERS-001-C01',D,FL,164,176,'section names the activity: "Filing Lawsuits"')
ram('LEGAL_MATTERS-001-C02',D,'Tuesday and Saturday should be avoided.',164,176,FB,ev=FL)
ram('LEGAL_MATTERS-002-C01',D,'Strengthen the lagna by placing Jupiter in a Trikona.',164,176,FB,ev=FL)
ram('LEGAL_MATTERS-002-C02',D,'Let there be no malefic in the 6th house.',164,176,FB,ev=FL)
ram('LEGAL_MATTERS-002-C03',D,'The lords of lagna and the 6th should be as far apart as possible.',164,176,FB,ev=FL)
ram('LEGAL_MATTERS-002-C04',D,'The lagna or at least the Navamsa must be Aries in order to assure success to the litigation.',164,176,FB,ev=FL)
ram('LEGAL_MATTERS-002-C05',D,'If benefics occupy kendras or occupying the male signs, have beneficial aspects, there will be peace between the parties.',164,176,FB,ev=FL)
