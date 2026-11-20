import add8
from sk import r,m,D,C
S='Vivāha-kāla';A='vivah'
add8.add('B45_kaustubha_vivah',m,[
 r(A,'nakshatra','त्रिषु त्रिषूत्तरादिषु स्वातौ मृगशिरसि रोहिण्यां चेति',417,'198','Kātyāyana (gṛhya)',D,S,'SK n417 (Kātyāyana): marriage in uttarāyaṇa, bright fortnight, on an auspicious day, in the three Uttarās (with the following stars per Harihara: Uttaraphalgunī–Hasta–Citrā, Uttarāṣāḍhā–Śravaṇa–Dhaniṣṭhā, Uttarabhādrapadā–Revatī–Aśvinī), Svāti, Mṛgaśiras or Rohiṇī.','prefer',context_quote='उदगयन आपूर्यमाणपक्षे पुण्याहे कुमार्याः पाणिं गृह्णीयात्'),
 r(A,'nakshatra','सौम्यपैतृकहस्ताश्वमैत्रमूलाश्विवायवः । त्रीण्युत्तराणि पौष्णं च रोहिणी च शुभप्रदाः । अन्याश्च सर्वा वर्ज्याः स्युस्तारा पाणिग्रहे सदा',418,None,'Bṛhaspati (Pārijāta)',D,S,'SK n418 (Bṛhaspati, in Pārijāta): Mṛgaśiras, Maghā, Hasta, Aśvinī(?), Anurādhā, Mūla, Aśvinī, Svāti, the three Uttarās, Revatī and Rohiṇī; all others always excluded. W: "aśva" and "aśvi" both appear in the printed text.','prefer'),
 r(A,'nakshatra','हस्तोत्तराणि वायव्यं मैत्रं मूलं च रेवती । रोहिणी सौम्यपित्र्ये च शुभं पाणिग्रहे सदा',418,None,'Hemādri',D,S,'SK n418 (Hemādri): Hasta, the Uttarās, Svāti, Anurādhā, Mūla, Revatī, Rohiṇī, Mṛgaśiras and Maghā.','prefer'),
 r(A,'vara','बुधशुक्रेन्दुजीवानां वारे तु शुभदं भवेत्',418,None,'Nṛsiṃha',D,S,'SK n418 (Nṛsiṃha): marriage on Wednesday, Friday, Monday or Thursday is auspicious, in a benefic aṃśa and varga.','prefer'),
 r(A,'chandra_bala','चन्द्रताराबलं मुख्यं दंपत्योः पाणिपीडने । मुख्यं गुरुबलं वध्वा वरस्येष्टं रवेर्बलम्',418,None,'Garga (Madanaratna)',D,S,'SK n418 (Garga, in Madanaratna): Moon and star strength for both partners is primary; Jupiter\'s strength for the bride and the Sun\'s for the groom; if lacking, worship is prescribed (Nārada).','require'),
 r(A,'other_doshas','त्रयोदशदिने पक्षे विवाहादि न कारयेत्',419,'199','Caṇḍeśvara',D,S,'SK n419 (Caṇḍeśvara): no marriage etc. in a fortnight of thirteen days (kṣaya-pakṣa).','avoid'),
 r(A,'other_doshas','उपनयनं परिणयं वेश्मारम्भादि पुण्यकर्माणि । यात्रां च क्षयपक्षे कुर्यान्न जिजीविषुः पुरुषः',419,'199','Jyotirnibandha',D,S,'SK n419 (Jyotirnibandha): one who wishes to live should not perform upanayana, marriage, house-starting and other meritorious acts, or travel, in a kṣaya-pakṣa. RULE ARCHITECT: a kṣaya-pakṣa detector (fortnight of ≤13 civil days) is needed.','avoid'),
 r('upanayana','other_doshas','उपनयनं परिणयं वेश्मारम्भादि पुण्यकर्माणि । यात्रां च क्षयपक्षे कुर्यान्न जिजीविषुः पुरुषः',419,'199','Jyotirnibandha',D,S,'SK n419: no upanayana in a kṣaya-pakṣa.','avoid'),
 r('travel','other_doshas','उपनयनं परिणयं वेश्मारम्भादि पुण्यकर्माणि । यात्रां च क्षयपक्षे कुर्यान्न जिजीविषुः पुरुषः',419,'199','Jyotirnibandha',D,S,'SK n419: no travel in a kṣaya-pakṣa.','avoid'),
 r('bhoomi_pujan_shilanyas','other_doshas','उपनयनं परिणयं वेश्मारम्भादि पुण्यकर्माणि । यात्रां च क्षयपक्षे कुर्यान्न जिजीविषुः पुरुषः',419,'199','Jyotirnibandha',D,S,'SK n419: no house-starting (veśmārambha) in a kṣaya-pakṣa.','avoid'),
])
