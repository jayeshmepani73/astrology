# J12 verification — pass7d

2026-11-13 17:44 IST. Read-only check of `architecture/J12_DECODINGS_FOR_REVIEW.md` (sha256 b2e9d4d59d71476b). Nothing in architecture/ was edited.

## Counts

```json

{
 "clean_text_decodings_checked": 22,
 "clean_confirmed": 22,
 "clean_corrected": 0,
 "clean_uncertain": 0,
 "ocr_items_checked": 32,
 "ocr_confirmed": 31,
 "ocr_corrected": 1,
 "ocr_still_uncertain": 0,
 "ocr_items_by_group": {
  "NS": 23,
  "VMO": 7,
  "VM 1.17": 1,
  "VVS": 1
 },
 "j12_notes_corrected": 2,
 "deity_tables": 5,
 "text_differences": 3
}

```

The brief counts 21 OCR-damaged readings. The J12 file lists, for these four sources: Narada Samhita 1906, 23 decoded tokens in 7 definitions (20 written "token -> nakshatra" and 3 bare names: चित्रा, मूल, आर्द्रा); Viramitrodaya gloss, 7 group readings; Vidyamadhaviya 1.17, one root reading shared by 5 definitions; VVS सुरसचिव, 1. 20 arrowed NS tokens + सुरसचिव = 21, which may be the brief's count; all 32 items were checked so none is missed.

## (a) Deity-to-nakshatra tables stated in corpus texts

### T-MC-2.1 — Muhurta Chintamani 2.1 (nakshatra-prakarana opening verse)

[VQ] MC 2.1, Sanskrit Wikisource typed e-text, sources/pass6/typed/mc_raw.txt lines 200–203 (no printed page: typed e-text)

```

नासत्याऽन्तकवह्निधातृशशभृद्रुद्रादितीज्योरगा
ऋक्षेशाः पितरो भगोऽर्यमरवी त्वष्टा समीरः क्रमात्
शक्राग्नी खलु मित्र इन्द्रनिरृतिक्षीराणि विश्वे विधि
र्गोविन्दो वसुतोयपाऽजचरणाऽहिर्बुÞयपूषाभिधाः १

```

The e-text has a corrupt character in "अहिर्बुÞय" (अहिर्बुध्न्य, row 27); it does not touch any of the 22 decodings.

### T-BS-97.4-5 — Brihat Samhita 97.4–5

[VQ] BS 97.4–5, GRETIL typed e-text, sources/pass5/gretil_txt/sa_varAhamihira-bRhatsaMhitA.txt lines 12829–12835 (GRETIL verse labels such as "97.04ab/" left out) (no printed page: typed e-text)

```

aśvi^yama^dahana^kamalaja^śaśi^śūlabhṛd^aditi^jīva^phaṇi^pitaraḥ/
yony^aryama^dinakṛt^tvaṣṭṛ^pavana^śakrāgni^mitrāś ca//
śakro nirṛtis toyaṃ viśve brahmā harir vasur varuṇaḥ/
ajapādo +ahirbudhnyaḥ pūṣā cetīśvarā bhānām//

```

97.5 ends "īśvarā bhānām" (lords of the asterisms).

### T-VVS-14.1 — Vriddha Vasishtha Samhita (Raina) vol.1, 14.1, head "नक्षत्रों के अधिपति"

[TRANSCRIBED] VVS vol.1 printed p.201 (sources/pass2/vasishtha1.pdf pdf 229, page image; render sources/pass7d/vasishtha1_pdf229_p201.png)

```

नासत्यान्तकवह्निधातृनिशिपा रुद्रोऽदितिश्चाङ्गिरा।
वाताशाः पितरो भगोऽर्यमरवीत्वष्टासमीरः क्रमात्।।
इन्द्राग्नीत्युडुपाश्च मित्रसुरपौ कोणेश्वरः शम्बरं।
विश्वे विष्णुवसूदपाजचरणाहिर्बुध्न्यपूषाभिधाः।।१।।

```

Gloss [TRANSCRIBED], same page, Raina's Hindi gloss:

```

दोनों अश्विनी कुमार (दस्र, नासत्य), अन्तक (यम), अग्नि, ब्रह्मा, चन्द्रमा,
रुद्र, अदिति, अंगिरा (बृहस्पति), सर्प, पितर, भग, अर्यमा, सूर्य, त्वष्टा, वायु,
इन्द्राग्नि, मित्र, इन्द्र, नैर्ऋत, जल, विश्वेदेव, ब्रह्मा, विष्णु, वसु, वरुण, अजपाद,
अहिर्बुध्न्य और पूषा ये क्रमशः अभिजित् सहित अश्विनी आदि २८ नक्षत्रों के स्वामी

```

The root verse names 27 lords (no Brahma/Abhijit between विश्वे and विष्णु). The Hindi gloss on the same page names 28 ("विश्वेदेव, ब्रह्मा, विष्णु"; "अभिजित् सहित अश्विनी आदि २८ नक्षत्रों के स्वामी").

### T-VMO-246 — Viramitrodaya, Samskara Prakasha: Shripati verse with Mitra Mishra's gloss (the gloss decodes the verse's deity/abbreviated names into nakshatra names)

[TRANSCRIBED] Viramitrodaya vol.2 printed p.246 (archive.org viramitrodaya_02 leaf 126; sources/pass7d/vmo2_leaf0126_p246.jpg)

```

रोहिण्युत्तरभं स्थिरं गिरिशमूलेन्द्रोरगं दारुणं
क्षिप्रं चाश्विदिनेशपुष्यमनलेन्द्राग्नी तु साधारणम् ।
उग्रं पूर्वमघान्तकं मृदु मृगत्वाष्ट्रान्त्यमैत्रं चरा
विष्णुस्वातिशतोडुवस्वदितयः कुर्युः स्वसंज्ञाफलम् । इति।

```

Gloss [TRANSCRIBED], same page:

```

रोहिण्युत्तरात्रयं स्थिरम्। आर्द्रामूलज्येष्ठाश्लेषा दारुणानि।
अश्विनीहस्तपुष्याणि क्षिप्राणि । कृत्तिकाविशाखे साधारणे ।
पूर्वात्रयमघाभरण्यः उग्राणि । मृगचित्रारेवत्यनुराधाः मृदूनि ।
श्रवणस्वातीशततारकाधनिष्ठापुनर्वसवश्चराणि ।

```

Not a full 27-lord table: a group-by-group decoding. Verse→gloss pairs stated by the source: गिरिश→आर्द्रा, इन्द्र→ज्येष्ठा, उरग→आश्लेषा, दिनेश→हस्त, अनल→कृत्तिका, इन्द्राग्नी→विशाखा, अन्तक→भरणी, त्वाष्ट्र→चित्रा, अन्त्य→रेवती, मैत्र→अनुराधा, विष्णु→श्रवण, शतोडु→शततारका, वसु→धनिष्ठा, अदिति→पुनर्वसु (by group order; Interp.).

### T-NS-74-gloss — Narada Samhita (Khemraj 1906) vv.33–34 with Hindi gloss (the gloss decodes the verse tokens)

[TRANSCRIBED] Narada Samhita 1906 printed p.74 (sources/pass3/Narada_source_pdfpage84.pdf; render sources/pass7d/narada1906_pdf84_p74.png)

```

स्थिरं रोहिण्युत्तराभं क्षिप्रं सूर्याश्विपुष्यभम् ॥
साधारणं द्विदैवत्यं वह्निभं चरसंज्ञितम् ॥ ३३ ॥

```

Gloss [TRANSCRIBED], same page:

```

मूल ज्येष्ठा आश्लेषा आर्द्रा ये तीक्ष्णसंज्ञक नक्षत्र

```

Group decoding, not a full lord table. The gloss reads सूर्य→हस्त, द्विदैवत्य→विशाखा, वह्नि→कृत्तिका, वसु→धनिष्ठा, अम्बुप→शतभिषा, विष्णु→श्रवण, अन्त्य→रेवती, मित्र→अनुराधा, शशि→मृगशिर, इन्द्र→ज्येष्ठा, अहि→आश्लेषा.

### Lords by nakshatra (Interp. segmentation of the verbatim lines)

Row tokens are our segmentation (Interp.) of the verbatim lines above; the assignment by order is stated by MC and VVS ("क्रमात्"; VVS gloss "क्रमशः … अश्विनी आदि"). BS 97.4–5 has no order word; its list is read in the same order (Interp.), and every row matches the other two tables in deity.

|#|Nakshatra|MC 2.1|BS 97.4–5|VVS 14.1 root|VVS gloss|

|---|---|---|---|---|---|

|1|Ashvini|नासत्य|aśvi|नासत्य|अश्विनी कुमार (दस्र, नासत्य)|

|2|Bharani|अन्तक|yama|अन्तक|अन्तक (यम)|

|3|Krittika|वह्नि|dahana|वह्नि|अग्नि|

|4|Rohini|धातृ|kamalaja|धातृ|ब्रह्मा|

|5|Mrigashira|शशभृत्|śaśi|निशिप|चन्द्रमा|

|6|Ardra|रुद्र|śūlabhṛt|रुद्र|रुद्र|

|7|Punarvasu|अदिति|aditi|अदिति|अदिति|

|8|Pushya|ईज्य|jīva|अङ्गिरा|अंगिरा (बृहस्पति)|

|9|Ashlesha|उरग|phaṇi|वाताशाः|सर्प|

|10|Magha|पितरः|pitaraḥ|पितरः|पितर|

|11|Purva Phalguni|भग|yoni|भग|भग|

|12|Uttara Phalguni|अर्यम|aryama|अर्यम|अर्यमा|

|13|Hasta|रवि|dinakṛt|रवि|सूर्य|

|14|Chitra|त्वष्टा|tvaṣṭṛ|त्वष्टा|त्वष्टा|

|15|Swati|समीर|pavana|समीर|वायु|

|16|Vishakha|शक्राग्नी|śakrāgni|इन्द्राग्नी|इन्द्राग्नि|

|17|Anuradha|मित्र|mitra|मित्र|मित्र|

|18|Jyeshtha|इन्द्र|śakra|सुरप|इन्द्र|

|19|Mula|निरृति|nirṛti|कोणेश्वर|नैर्ऋत|

|20|Purva Ashadha|क्षीराणि|toyaṃ|शम्बर|जल|

|21|Uttara Ashadha|विश्वे|viśve|विश्वे|विश्वेदेव|

|22|Abhijit|विधि|brahmā|—|ब्रह्मा|

|23|Shravana|गोविन्द|hari|विष्णु|विष्णु|

|24|Dhanishtha|वसु|vasu|वसु|वसु|

|25|Shatabhisha|तोयप|varuṇa|उदप|वरुण|

|26|Purva Bhadrapada|अजचरण|ajapāda|अजचरण|अजपाद|

|27|Uttara Bhadrapada|अहिर्बुÞय|ahirbudhnya|अहिर्बुध्न्य|अहिर्बुध्न्य|

|28|Revati|पूषा|pūṣā|पूषा|पूषा|

### Differences between the texts (verbatim)

- **count**: MC 2.1 names 28 lords incl. "विधि" (Brahma) for Abhijit; BS 97.5 names 28 incl. "brahmā"; VVS 14.1 root names 27 (no Brahma between "विश्वे" and "विष्णु"); the VVS Hindi gloss on the same page names 28 ("विश्वेदेव, ब्रह्मा, विष्णु" … "अभिजित् सहित अश्विनी आदि २८ नक्षत्रों के स्वामी").

- **synonym**: Same deity, different word (verbatim, MC | BS | VVS root): Bharani अन्तक | yama | अन्तक; Krittika वह्नि | dahana | वह्नि; Rohini धातृ | kamalaja | धातृ; Mrigashira शशभृत् | śaśi | निशिप; Ardra रुद्र | śūlabhṛt | रुद्र; Pushya ईज्य | jīva | अङ्गिरा; Ashlesha उरग | phaṇi | वाताशाः; P.Phalguni भग | yoni | भग; Hasta रवि | dinakṛt | रवि; Swati समीर | pavana | समीर; Vishakha शक्राग्नी | śakrāgni | इन्द्राग्नी; Jyeshtha इन्द्र | śakra | सुरप; Mula निरृति | nirṛti | कोणेश्वर; P.Ashadha क्षीराणि | toyaṃ | शम्बरं; Abhijit विधि | brahmā | —; Shravana गोविन्द | hari | विष्णु; Shatabhisha तोयप | varuṇa | उदप; P.Bhadra अजचरण | ajapāda | अजचरण.

- **no_member_difference**: No two texts assign a different deity to the same nakshatra; the differences are wording and the Abhijit entry only.

### The 22 MC clean-text decodings

|Token|J12 decoding|Type|Status|Evidence|

|---|---|---|---|---|

|उत्तरात्रय|three Uttaras|name + count|confirmed|plain name; rows 12/21/27 in T-MC-2.1, T-BS-97.4-5, T-VVS-14.1 (अर्यम, विश्वे, अहिर्बुध्न्य)|

|रोहिण्यो|Rohini|name|confirmed|plain name; row 4 (धातृ | kamalaja | धातृ)|

|स्वाती|Swati|name|confirmed|plain name; row 15 (समीर | pavana | समीर)|

|आदित्ये|Punarvasu (Aditi)|deity|confirmed|row 7: MC "अदिती" (in "रुद्रादितीज्योरगा"), BS "aditi", VVS "अदिति" — same word in all three; VMO gloss and NS 1906 gloss also decode अदिति/आदित्य as पुनर्वसु|

|श्रुतेस्त्रीणि|Shravana and the next two (Dhanishtha, Shatabhisha)|name + count|confirmed|rows 23–25 follow one another in every table (गोविन्द वसु तोयप | hari vasur varuṇaḥ | विष्णु वसु उदप); Abhijit (row 22) comes before Shravana, so "the next two" is unaffected|

|पूर्वात्रयं|three Purvas|name + count|confirmed|plain name; rows 11/20/26|

|याम्य|Bharani (Yama)|deity|confirmed|row 2: BS "yama" (same deity word); MC and VVS root say "अन्तक"; VVS gloss "अन्तक (यम)"|

|मघे|Magha|name|confirmed|plain name; row 10 (पितरः)|

|विशाखा|Vishakha|name|confirmed|plain name; row 16 (शक्राग्नी | śakrāgni | इन्द्राग्नी)|

|आग्नेयभे|Krittika (Agni)|deity (adjective of Agni)|confirmed|row 3: MC "वह्नि", BS "dahana", VVS root "वह्नि", VVS gloss "अग्नि" — Agni by synonym; VVS vol.1 p.203 (Kashyapa quotation, pass7c transcription) uses "अग्निभे" under the head "कृत्तिका नक्षत्र में विहित कृत्य" — "Agni" also appears in row 16 (शक्राग्नी / इन्द्राग्नी, Vishakha), but only as part of the Indra–Agni pair|

|हस्त|Hasta|name|confirmed|plain name; row 13 (रवि | dinakṛt | रवि)|

|अश्वि|Ashvini|name abbreviation / deity|confirmed|row 1: BS "aśvi" (same word); MC/VVS "नासत्य"|

|पुष्य|Pushya|name|confirmed|plain name; row 8 (ईज्य | jīva | अङ्गिरा)|

|अभिजितः|Abhijit (NOT_STATED member)|name|confirmed|row 22: MC 2.1 itself lists a 28th lord "विधि" between "विश्वे" and "गोविन्द", so MC counts Abhijit among the asterisms; none of the tables gives its span — J12 keeps Abhijit out of nakshatra.name; the tables do not decide that; it stays a J-13 question|

|मृग|Mrigashira|name abbreviation|confirmed|row 5 (शशभृत् | śaśi | निशिप); NS 1906 gloss "मृगशिर"|

|अन्त्य|Revati (last)|ordinal|confirmed|row 28 is last in every table (पूषा | pūṣā | पूषा); VMO gloss and NS 1906 gloss decode अन्त्य/अंत्य as रेवती|

|चित्रा|Chitra|name|confirmed|plain name; row 14 (त्वष्टा)|

|मित्रर्क्षं|Anuradha (Mitra)|deity|confirmed|row 17: "मित्र" | "mitra" | "मित्र" — same word in all three; NS 1906 gloss decodes मित्र as अनुराधा|

|मूल|Mula|name|confirmed|plain name; row 19|

|इन्द्र|Jyeshtha (Indra)|deity|confirmed|row 18: MC "इन्द्र" (same word), BS "śakra", VVS root "सुरप", VVS gloss "इन्द्र"; VMO gloss decodes Shripati's "इन्द्र" as ज्येष्ठा; NS 1906 gloss decodes "इंद्र" as ज्येष्ठा — do not confuse with row 16 Vishakha (Indra–Agni pair)|

|आर्द्रा|Ardra|name|confirmed|plain name; row 6 (रुद्र)|

|अहिभं|Ashlesha (Ahi)|deity (serpent)|confirmed|row 9: MC "उरग", BS "phaṇi", VVS root "वाताशाः", VVS gloss "सर्प" — serpent words, none of them "अहि"; the token itself is decoded in the NS 1906 gloss ("मूलेंद्राह्यार्द्रभं" → "मूल ज्येष्ठा आश्लेषा आर्द्रा") — "अहि" must not be read as row 27 अहिर्बुध्न्य (Uttara Bhadrapada); MC 2.8 groups it with मूल/इन्द्र/आर्द्रा|

## (b) OCR-damaged readings against page images

|Definition|Token|OCR in J12 quote|Page reading|Status|Note|

|---|---|---|---|---|---|

|DEF-STAR-DHRUVA-NS|रोहिणी|रोदिण्युत्तराभं|स्थिरं रोहिण्युत्तराभं|confirmed|gloss: "रोहिणी तीनों उत्तरा ये स्थिर संज्ञक"|

|DEF-STAR-DHRUVA-NS|उत्तराभं|रोदिण्युत्तराभं|रोहिण्युत्तराभं|confirmed|gloss "तीनों उत्तरा"|

|DEF-STAR-KSHIPRA-NS|सूर्य|सूयाशिपुष्यभम्‌|सूर्याश्विपुष्यभम्|confirmed|gloss: "हस्त, अश्विनी, पुष्य ये क्षिप्रसंज्ञक"|

|DEF-STAR-KSHIPRA-NS|अश्वि|सूयाशिपुष्यभम्‌|सूर्याश्विपुष्यभम्|confirmed||

|DEF-STAR-KSHIPRA-NS|पुष्य|सूयाशिपुष्यभम्‌|सूर्याश्विपुष्यभम्|confirmed||

|DEF-STAR-MISHRA-NS|द्विदैवत्यं|द्रदवत्य|साधारणं द्विदैवत्यं वह्निभं|confirmed|DIFFERENCE recorded: the Hindi gloss on the same page reads "विशाखा, भरणी, कृत्तिका ये साधारण-संज्ञक नक्षत्र हैं" — it adds भरणी, which the Sanskrit does not name here (the Sanskrit puts अन्तक/Bharani in ugra)|

|DEF-STAR-MISHRA-NS|वह्निभं|वह्विमं|वह्निभं चरसंज्ञितम्|confirmed||

|DEF-STAR-CHARA-NS|वसु|वसादित्य…|वस्वादित्यंबुपस्वातिविष्णुभं|confirmed|gloss: "धनिष्ठा, पुनर्वसु,शतभिषा, स्वाती, श्रवण ये नक्षत्र चरसंज्ञक"; the gloss confirms that "चरसंज्ञितम्" (end of v.33) heads this list|

|DEF-STAR-CHARA-NS|आदित्य|वसादित्य…|वस्वादित्यंबुपस्वातिविष्णुभं|confirmed||

|DEF-STAR-CHARA-NS|अम्बुप|…षुपस्वाति…|वस्वादित्यंबुपस्वातिविष्णुभं|confirmed — J12 note corrected|J12 says "legible in the parallel witness"; it is also legible on the 1906 page itself, printed "…दित्यंबुप…" (anusvara for म्); the VVS parallel prints "वस्वादित्यम्वुपस्वाति…"|

|DEF-STAR-CHARA-NS|स्वाति|…पस्वाति…|वस्वादित्यंबुपस्वातिविष्णुभं|confirmed||

|DEF-STAR-CHARA-NS|विष्णुभं|षिष्णुभं|वस्वादित्यंबुपस्वातिविष्णुभं|confirmed||

|DEF-STAR-MRIDU-NS|चित्रा|पि्रात्य…|चित्रांत्यमित्रशशिभमुग्रं|confirmed|gloss: "चित्रा रेवती, अनुराधा मृगशिर ये मृदुसंज्ञक"|

|DEF-STAR-MRIDU-NS|अन्त्य|पि्रात्य…|चित्रांत्यमित्रशशिभमुग्रं|confirmed||

|DEF-STAR-MRIDU-NS|मित्र|मिव्र…|चित्रांत्यमित्रशशिभमुग्रं|confirmed||

|DEF-STAR-MRIDU-NS|शशिभ|…शशिभशुप्रं|चित्रांत्यमित्रशशिभमुग्रं|confirmed|the OCR "शशिभशुप्रं" is "शशिभमुग्रं" (शशिभम् + उग्रं): the next word is the group name उग्रं|

|DEF-STAR-UGRA-NS|पूर्वा|पवोमघांतकम्‌|पूर्वामघांतकम्|confirmed|the Hindi gloss on p.74 does not list the ugra stars (it goes from मृदु straight to तीक्ष्ण); the Sanskrit is clear|

|DEF-STAR-UGRA-NS|मघा|पवोमघांतकम्‌|पूर्वामघांतकम्|confirmed||

|DEF-STAR-UGRA-NS|अन्तक|पवोमघांतकम्‌|पूर्वामघांतकम्|confirmed|printed "अंतक"; VVS parallel "पूर्वामघान्तकम्"|

|DEF-STAR-TIKSHNA-NS|मूल|मरलेदह्याद्रेभं|मूलेंद्राह्यार्द्रभं तीक्ष्णं|confirmed|gloss: "मूल ज्येष्ठा आश्लेषा आर्द्रा ये तीक्ष्णसंज्ञक"; verse number printed "३४" (OCR "३")|

|DEF-STAR-TIKSHNA-NS|इन्द्र|मरलेदह्याद्रेभं|मूलेंद्राह्यार्द्रभं|confirmed||

|DEF-STAR-TIKSHNA-NS|अहि|मरलेदह्याद्रेभं|मूलेंद्राह्यार्द्रभं|confirmed|gloss decodes it as आश्लेषा|

|DEF-STAR-TIKSHNA-NS|आर्द्रा|मरलेदह्याद्रेभं|मूलेंद्राह्यार्द्रभं|confirmed||

|DEF-STAR-DHRUVA-VMO|रोदिण्युत्तरात्रयं -> Rohini + three Uttaras|रोदिण्युत्तरात्रयं पस्थिरम्‌|रोहिण्युत्तरात्रयं स्थिरम्।|confirmed|page image leaf 126 = printed 246 (sources/pass7d/vmo2_leaf0126_p246.jpg; low resolution, names legible)|

|DEF-STAR-TIKSHNA-VMO|आर्द्रा मूल ज्येष्ठा (आ)श्लेषा -> दारुणानि|आदरश्ूखन्येष्ठा छेषा दारुणानि!|आर्द्रामूलज्येष्ठाश्लेषा दारुणानि।|confirmed|page image leaf 126 = printed 246 (sources/pass7d/vmo2_leaf0126_p246.jpg; low resolution, names legible)|

|DEF-STAR-KSHIPRA-VMO|अश्विनी हस्त पुष्य -> क्षिप्राणि|अभ्विनीरस्तपुष्याणि क्षिभाणि|अश्विनीहस्तपुष्याणि क्षिप्राणि|confirmed|page image leaf 126 = printed 246 (sources/pass7d/vmo2_leaf0126_p246.jpg; low resolution, names legible)|

|DEF-STAR-MISHRA-VMO|कृत्तिका विशाखे -> साधारणे|छृत्तिक्राविशासे साधारणे|कृत्तिकाविशाखे साधारणे|confirmed|page image leaf 126 = printed 246 (sources/pass7d/vmo2_leaf0126_p246.jpg; low resolution, names legible)|

|DEF-STAR-UGRA-VMO|पूर्वात्रय मघा भरण्यः -> उग्राणि|पूर्वात्रयपघामरण्यः उग्राणि|पूर्वात्रयमघाभरण्यः उग्राणि|confirmed|page image leaf 126 = printed 246 (sources/pass7d/vmo2_leaf0126_p246.jpg; low resolution, names legible)|

|DEF-STAR-MRIDU-VMO|मृग चित्रा रेवती अनुराधाः -> मृदूनि|मगचित्ररेवयरुराषाः मृदूनि|मृगचित्रारेवत्यनुराधाः मृदूनि|confirmed|page image leaf 126 = printed 246 (sources/pass7d/vmo2_leaf0126_p246.jpg; low resolution, names legible)|

|DEF-STAR-CHARA-VMO|श्रवण स्वाती शततारका धनिष्ठा पुनर्वसवः -> चराणि|श्रवरणस््रातीक्षततारकापनिषएायुनव्सवश्वराणि|श्रवणस्वातीशततारकाधनिष्ठापुनर्वसवश्चराणि|confirmed|page image leaf 126 = printed 246 (sources/pass7d/vmo2_leaf0126_p246.jpg; low resolution, names legible)|

|DEF-SIGN-CHARA_SIGN-VM, DEF-SIGN-STHIRA_SIGN-VM, DEF-SIGN-UBHAYA_SIGN-VM, DEF-SIGN-MALE_SIGN-VM, DEF-SIGN-FEMALE_SIGN-VM|root reading "चरस्थिरचरोभया" (J12 note: "extra चर")|नृयोषिदभिधाश्चरस्थिरचरोभयाख्या : कमात्‌ ।॥१७|नृयोषिदभिधाश्चरस्थिरचरोभयाख्याः क्रमात्।।१७|corrected (the reading is confirmed; the J12 note that the second चर is an OCR error is wrong)|The page image (leaf 58 = printed 28) prints "चरस्थिरचरोभयाख्याः". The line is metrically complete pṛthvī only with these syllables, and the Muhurtadipika on p.29 explains the second चर: "अत्र चरग्रहणं चरस्थिरौ द्वावेव प्रकृती इति प्रदर्शनाय। तथाहि—उभयस्तूभयात्मकः । तस्य पूर्वमर्धं स्थिरमन्यच्चरम् ।" The decoding itself (male/female alternate; chara/sthira/ubhaya in a 3-cycle from Aries) is confirmed by the same commentary: "मेषादयस्सर्वे नरयोषित्संज्ञाः क्रमात् षडावृत्त्या भवन्ति । विषमाः पुंसंज्ञाः ।" and "अपि च मेषाद्यास्त्रयस्त्रयः क्रमात् चतुरावृत्त्या चरस्थिरो-भयाख्या भवन्ति". New point for the Rule Architect: the commentary says an ubhaya sign is sthira in its first half and chara in the second.|

|DEF-STAR-KSHIPRA-VVS|सुरसचिव (OCR सुरसयिव)|सुरसयिवाश्चिनिहस्तताराः|सुरसचिवाश्विनिहस्तताराः स्युः क्षिप्रसांज्ञितास्ताश्च।|confirmed|VVS vol.1 printed p.211 (pdf 239). सुरसचिव (minister of the gods) = Brihaspati; the VVS lord table (14.1, p.201) has "अङ्गिरा" for Pushya, glossed "अंगिरा (बृहस्पति)"; the Hindi gloss on p.211 reads "पुष्य, अश्विनी, हस्त और अभिजित्" (Abhijit only in the gloss, as J12 says)|

## Side note

Not in scope, for the Rule Architect: DEF-STAR-CHARA-NP / UGRA-NP stay READING_UNCERTAIN (Narada Purana is a different text). The Narada Samhita page has "वस्वादित्यंबुपस्वाति" and "पूर्वामघांतकम्", which suggests GRETIL "vasvadityaṃvupuṣyāṇi" is a corruption of an ambupa-svāti compound; this does not settle the Purana reading.

## Errors

[]
