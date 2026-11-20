import add8
from b28_rm_veda_sam import r,m,D,C
S='Vivāha-pratikūla-nirṇaya'
m=dict(m,edition='Anandasrama Sanskrit Series 39, Part 1 (1899); Vivaha-prakarana, Pratikula-nirnaya printed pp.480-482 (n483-n485), archive.org page images (n = printed page + 3)')
X=[
r('vivah','event_relative_day','वधूवरार्थे घटिते सुनिश्चिते वरस्य गेहेऽप्यथ कन्यकायाः । म्रियेत कश्चिन्मनुजोऽथ नारी तदा न कुर्युः खलु मण्डनं ते',480,'smṛtyantara',D,S,'SRM p.480: once the match is settled (by vāgdāna, gloss), if anyone dies in the groom\'s or the girl\'s house, they should not perform the festivity (maṇḍana = marriage).','avoid'),
r('vivah','event_relative_day','वाग्दानानन्तरं माता पिता भ्राता विपद्यते । विवाहो नैव कर्तव्यः स्वश्रेयः सहितमिच्छता',481,'Māṇḍavya',D,S,'SRM p.481 (Māṇḍavya): if mother, father or brother dies after vāgdāna, the marriage should not be performed (gloss: not with that bride/groom).','avoid'),
r('vivah','event_relative_day','वाग्दानानन्तरं यत्र कुलयोः कस्यचिन्मृतिः । तदा संवत्सरादूर्ध्वं विवाहः शुभदो भवेत्',481,'Medhātithi',D,S,'SRM p.481 (Medhātithi, for emergency): after a death in either family following vāgdāna, marriage after one year is auspicious; pratikūla extends to three generations; the same applies to entry, departure, tonsure and festivities. CONFLICT with Jyotiṣaprakāśa p.482 (one month with śānti) and smṛtyantara (three seasons) — kept verbatim.','require'),
r('griha_pravesh_new','event_relative_day','प्रवेशनिर्गमौ तद्वत्तथा मुण्डनमण्डने',481,'Medhātithi',C,S,'SRM p.481 (Medhātithi): entry (praveśana) is under the same one-year pratikūla restriction after a family death (type of entry not stated).','avoid'),
r('travel','event_relative_day','प्रवेशनिर्गमौ तद्वत्तथा मुण्डनमण्डने',481,'Medhātithi',C,S,'SRM p.481 (Medhātithi): departure (nirgama) likewise restricted after a family death.','avoid'),
r('mundan_chudakarana','event_relative_day','प्रवेशनिर्गमौ तद्वत्तथा मुण्डनमण्डने',481,'Medhātithi',D,S,'SRM p.481 (Medhātithi): tonsure (muṇḍana) likewise restricted after a family death.','avoid'),
r('vivah','event_relative_day','पितुरब्दमिहाऽऽशौचं तदर्धं मातुरेव च । मासत्रयं तु भार्यायास्तदर्धं भ्रातृपुत्रयोः',481,'Smṛtiratnāvalī',D,S,'SRM p.481 (Smṛtiratnāvalī): (for marriage) the impurity is a year for the father, half for the mother, three months for a wife, half that for a brother or son; one month for other sapiṇḍas; then śānti and the lagna.','avoid'),
r('vivah','exemption','प्रतिकूलेऽपि कर्तव्यो विवाहो मासमन्तरा । शान्तिं विधाय गां दत्त्वा वाग्दानादि चरेत्पुनः',482,'Jyotiṣaprakāśa',D,S,'SRM p.482 (Jyotiṣaprakāśa): even in pratikūla, marriage may be done after a month, after śānti and a cow-gift, repeating vāgdāna. CONFLICT: smṛtyantara "no lagna for three seasons" and Vasiṣṭha "no marriage in pratikūla" (same page).','permit',context_quote='प्रतिकूले न कर्तव्यं लग्नं यावदृतुत्रयम्'),
]
add8.add('B29_ratnamala_pratikula',m,X)
