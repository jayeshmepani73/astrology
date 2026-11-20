import add8
from sg import r,m,D,C,G
M='mundan_chudakarana';S='Cūḍākaraṇa-kāla (2.1)'
GL='चूडा व्रतं तथोद्वाहं कर्णयोरपि वेधनम् । गलग्रहे न कुर्वीत यदीच्छेत्पुत्रजीवितम्'
def gl(a):return r(a,'tithi',GL,687,'610','Vīramitrodaya',D,S,'SG p.610 (Vīramitrodaya): no cūḍā, upanayana (vrata), marriage or ear-piercing on a galagraha tithi: 13th–14th–15th–1st, 7th–8th–9th and 4th (eight tithis); per Ratnasaṃgraha these are dark-fortnight tithis only.','avoid')
recs=[
 r(M,'masa','माघादिपञ्चके चौलं हित्वा क्षीणविधुं मधुम् । क्रूरवारं निशां रिक्तां षष्ठीं सन्ध्यां च जन्मभम्',686,'609','Ratnasaṃgraha',D,S,'SG p.609 (Ratnasaṃgraha): caula in the five months from Māgha, but not Caitra (madhu), not with a waning Moon, a malefic weekday, at night, on a riktā or 6th tithi, at twilight or in the birth star.','require'),
 r(M,'guru_shukra_asta','सौम्यायने नास्तगयोरसुरासुरमन्त्रिणोः । अपर्वरिक्तातिथिषु शुक्रेज्यज्ञेन्दुवासरे',686,'609','Nārada',D,S,'SG p.609 (Nārada): in uttarāyaṇa, with Venus and Jupiter not combust, on non-parvan non-riktā tithis, on Friday, Thursday, Wednesday or Monday.','require'),
 r(M,'ayana','सौम्यायने नास्तगयोरसुरासुरमन्त्रिणोः । अपर्वरिक्तातिथिषु शुक्रेज्यज्ञेन्दुवासरे',686,'609','Nārada',D,S,'SG p.609 (Nārada): uttarāyaṇa for caula.','require'),
 r(M,'adhika_masa','कृत्तिकास्थं रविं त्यक्त्वा ज्येष्ठे ज्येष्ठस्य कारयेत् । अधिमासेऽथ यत्क्षौरं जन्ममासेऽथ जन्मभे ॥ न भवेत्तत्र कल्याणमिति शंसन्ति सूरयः',686,'609','Sārasaṃgraha',D,S,'SG p.609 (Sārasaṃgraha): for the first-born in Jyeṣṭha only when the Sun is not in Kṛttikā; tonsure in an adhika month, the birth month or the birth star is not auspicious. CONFLICT with Nārada p.582 (birth star good for caula).','avoid'),
 r(M,'paksha','शुक्लपक्षे शुभं प्रोक्तं कृष्णपक्षे शुभेतरत्',686,'609','Bṛhaspati (Vīramitrodaya)',D,S,'SG p.609–610 (Bṛhaspati): the bright fortnight is good; the dark fortnight, divided in three, is bad in its last third.','prefer'),
 r(M,'tithi','पञ्चमी सप्तमी चैव दशम्येकादशी तथा । त्रयोदशी तृतीया च चौलकर्मशुभावहाः',687,'610','Parāśara',D,S,'SG p.610 (Parāśara): tithis 5, 7, 10, 11, 13 and 3; Vasiṣṭha adds the 2nd.','prefer'),
 gl(M),gl('upanayana'),gl('vivah'),gl('karnavedha'),
 r(M,'nakshatra','हस्ताश्विविष्णुपौष्णाश्च श्रविष्ठादित्यपुष्यभम् । सौम्यचित्रे नवक्षौरे उत्तमा नवतारकाः ॥ त्रीण्युत्तराणि वायव्यं रोहिणी वारुणं तथा । क्षौरे षण्मध्यमाः प्रोक्ताः शेषा द्वादश गर्हिताः',688,'611','Bṛhaspati',D,S,'SG p.611 (Bṛhaspati): best nine: Hasta, Aśvinī, Śravaṇa, Revatī, Dhaniṣṭhā, Punarvasu, Puṣya, Mṛgaśiras and Citrā; middling six: the three Uttarās, Svāti, Rohiṇī and Śatabhiṣaj; the other twelve are censured. CONFLICT: Śrīpati (same page) forbids the Uttarās and Rohiṇī (OCR context, W).','require'),
]
add8.add('B51_ganapati_chudakarana',m,recs)
