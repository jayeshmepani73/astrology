VEDIC MATCHMAKING: PRIMARY-SOURCE RESEARCH (compiled 2026-10-20, Grok Bot Researcher)
Labels: VQ = verbatim from a saved source (file/URL/page given). TRANSCRIBED = copied by eye from a scan image.
Interp = my derivation or generation. No Swiss Ephemeris and no GPL/AGPL code was consulted.

=== SAVED FILES ===
MC_Piyushadhara_vivaha_pp238-285_jainqq.txt  Muhurta Chintamani (MC) Vivaha-prakarana with Govinda's Piyushadhara, clean Sanskrit text,
     book pp.222-269. Source: https://jainqq.org/pagetext/Muhurt_Chintamani/002342/<page>, pages 238-285. Raw per-page files: sources/piyushadhara_jainqq/
MC_vivaha_kuta_excerpt_ocr.txt  MC with Kapileshwar Shastri's Maniprabha Hindi tika (Chowkhamba 1948), OCR, book pp.172-191, verses 6.17-6.37.
     https://archive.org/details/fclt-muhurta-chintamani-maniprabha-by-ramadaivagya-edit  (full PDF: sources/mc_maniprabha.pdf; kuta pages = PDF pp.188-210)
Kalaprakasika_NPSIyer_ch13_match.txt  Kalaprakasika, tr. N.P. Subramania Iyer, ch. XIII (10 South-Indian poruthams), pp.68-77. https://archive.org/details/in.ernet.dli.2015.45999
PrasnaMarga_Raman_ch21_marriage_compat.txt  Prasna Marga Part 2 (tr. B.V. Raman), ch. XXI, stanzas 1-69 (23 anukulyas). https://archive.org/details/prasna-marga-part-2-by-bv-raman
Raman_Muhurtha_marriage_ch_ocr.txt  B.V. Raman, Muhurtha (DLI scan), marriage chapter pp.77-100. https://archive.org/details/in.ernet.dli.2015.128092
     PDF: sources/raman_muhurtha.pdf. NOTE: the scan itself has no book pp.78-81 or pp.94-97.
tables/  CSVs and scan crops (see below)
sources/  other downloaded full texts: Narada Samhita (Hindi), Jyotirnibandha (1919), Muhurta Martanda (1904 Khemraj), Prasna Marga pt1, Kalaprakasika 1982,
     Hindu Predictive Astrology, BPHS (Santhanam vol 1), BPHS Subodhini (1923). The Devanagari OCR in these is poor and I did NOT mine them for rules.

=== 1. ASHTAKOOTA (MC 6.21-6.36) ===
1.0 Kootas and points. VQ MC 6.21: "वर्णो वश्यं तथा तारा योनिश्च ग्रहमैत्रकम् । गणमैत्रं भकूटं च नाडी चैते गुणाधिकाः ॥"
   The Piyushadhara gives the points 1..8 (Varna 1, Vashya 2, Tara 3, Yoni 4, Graha 5, Gana 6, Bhakoot 7, Nadi 8) and quotes Daivajnamanohara: "नाडीभेदे गुणा अष्टौ सप्त सद्राशिकूटके ..." [jainqq p261]. Total 36.
   It also notes (p260-261) that Narada lists 12 kootas, Garga 18 ("माहेंद्रं गणकूटं च दिनकूटं च योनिजम् । स्त्रीदीर्घ रज्जुकूटं च वश्यं वर्णाख्यकूटकम् ॥ राशिराश्यधिपाख्ये च वेधो नाड्याख्यकूटकम् । भूतलिंगाख्यकूटं च जात्याख्यं पक्षिकूट[कम्]... योगिनीगोत्रकूटं च कूटान्यष्टादशैव तु"), and that MC keeps only the 8 that are known in every region.
   Thresholds. VQ Maniprabha p174 (verse quoted under 6.21): "गुणैः षोडशभिर्निन्द्यं मध्यमा विंशतिस्तथा । ...त्रिंशद् गुणं यावत्, परतस्तूत्तमोत्तमम्"; "सद्भकूट इति ज्ञेयं, दुष्टकूटे तु चान्यथा । निन्द्यं गुणैर्विंशतिभिर्मध्यं बाणाधिकैर्मतम्". Hindi gloss: with good bhakoot, <16 censured, 16-20 middling, 20-30 good, 30-36 best. With bad bhakoot, up to 20 censured, 20-25 middling, 25-30 good, 30+ best. Also under 6.36: "गुणाः षोडशभिरल्पा निन्द्या". Maniprabha p174 adds that marriage needs more than half (>18) [Interp: the 18 threshold is the commentator's own statement].
1.1 Varna. VQ MC 6.22: "द्विजा झषालिकर्कटास्ततो नृपा विशोऽङ्घ्रिजाः। वरस्य वर्णतोऽधिका वधूर्न शस्यते बुधैः". Piyushadhara: Mina, Vrischika, Karka = Brahmana; Mesha, Simha, Dhanu = Kshatriya; Vrisha, Kanya, Makara = Vaishya; Mithuna, Tula, Kumbha = Shudra.
   Score (Maniprabha): 1 if the boy's varna is equal to or higher than the girl's, otherwise 0.
   VARIANT, VQ: Raman Muhurtha p90 and Kalaprakasika p77 put Libra, Leo, Sag = Kshatriya; Aries, Gemini, Aquarius = Vaishya; Taurus, Virgo, Capricorn = Shudra. Both versions are in tables/rashi_attributes.csv.
   VARIANT, VQ: Prasna Marga XXI.27 assigns varna by nakshatra instead, cyclically in sixes (Brahmin, Kshatriya, Vaishya, Shudra, anuloma, pratiloma).
   Exception (Maniprabha p175): if the boy's rashi-lord has a higher varna than the girl's, ignore the rashi varna ("हीनवर्णो यदा राशी राशीशो वर्ण उत्तमः").
1.2 Vashya. VQ MC 6.23: "हित्वा मृगेन्द्रं नरराशिवश्याः सर्वे तथैषां जलजास्तु भक्ष्याः । सर्वेऽपि सिंहस्य वशे विनाऽलिं ज्ञेयं नराणां व्यवहारतोऽन्यत्". Piyushadhara: jalaja = Karka, Makara, Kumbha, Mina.
   Points (Daivajnamanohara, VQ p262): "वैरे भक्ष्ये गुणाभावो द्वयोः सख्ये गुणद्वयम् ॥ वश्यवैरे गुणस्त्वेको वश्यभक्ष्ये गुणोऽधिकः". Maniprabha reads the last as 1/2.
   Classes (Maniprabha p177, given as the author's view): chatushpada = Mesha, Vrisha, Simha, Dhanu; dvipada = Mithuna, Kanya, Tula; jalachara = Karka, Makara, Kumbha, Mina; keeta = Vrischika.
   TRANSCRIBED 4x4 table (Maniprabha p176, scan tables/MC_Maniprabha_p176_vashya_scan.png; rows = kanya, cols = vara; order Nara, Chatush, Jala, Keeta):
     Nara 2,1,1/2,1 | Chatush 1,2,1,0 | Jala 1/2,1,2,1 | Keeta 1,0,1,2.
   NOTE: the split-rashi scheme common in modern software (Dhanu 2nd half quadruped, Makara 1st half quadruped, a "vanachara" class for Simha) is NOT in MC or the Maniprabha. I found no primary source for it, so flag it as unsourced.
   South Indian vasya (sign lists), VQ Raman Muhurtha p88, Kalaprakasika p75, Prasna Marga XXI.17. The three lists differ in a few signs; the Raman list is in rashi_attributes.csv.
1.3 Tara. VQ MC 6.24: "कन्यर्क्षाद्वरभं यावत्कन्याभं वरभादपि । गणयेन्नवहृच्छेषे त्रीष्वद्रिभमसत्स्मृतम्". Count inclusively both ways and divide by 9. A remainder of 3, 5 or 7 is bad.
   Points, VQ (Daivajnamanohara, p262): "एकतो लभ्यते तारा शुभा चैवाशुभान्यतः। तदा सार्धगुणश्चैव ताराशुद्ध्या मिथस्त्रयः। उभयोर्न शुभा तारा तदा शून्यं" = 1.5 / 3 / 0.
1.4 Yoni. VQ MC 6.25-26 (assignments in nakshatra_attributes.csv). Abhijit is Nakula together with U.Ashadha. Each verse-pada pairs two mutually hostile yonis (mahavaira): Ashva-Mahisha, Simha-Gaja, Mesha-Vanara, Nakula-Sarpa, Mriga-Shvana, Marjara-Mushaka, Vyaghra-Go.
   Points, VQ (Daivajnamanohara p264): "महावैरे च वैरे च स्वभावे च यथाक्रमं । मैत्रे चैवातिमैत्रे च खेन्दुद्वित्रिचतुर्गुणाः" = 0/1/2/3/4. Which pairs count as vaira or maitri "is to be known from usage" (Maniprabha p179 footnote).
   TRANSCRIBED 14x14: tables/yoni_14x14_Maniprabha_TRANSCRIBED.csv (scans yoni_L.png and yoni_R.png). CAUTION: 4 cells are asymmetric (Ashva/Simha 2 vs 1, Ashva/Mesha 3 vs 2, Ashva/Sarpa 2 vs 1, Mahisha/Gaja 1 vs 2). These are probably my misreadings of १ vs २, so check them against the scan.
   Exception, VQ Piyushadhara p264: "राशिर्वश्यं च यद्यस्ति कारयेन्नतु दोषभाक्".
   Male/female stars: Raman Muhurtha p82-83 (VQ). Variants: Kalaprakasika p77 and Prasna Marga XXI.30-31 give different sex lists, including eunuch stars.
   Other variants: Kalaprakasika's hostile list includes Monkey-Sheep, Deer-Elephant (? as OCR'd), Serpent-Rat and Dog-Deer. Raman's adds Dog-Hare, Monkey-Cat and Cat-Rat. Prasna Marga XXI.38 has a completely different 27-animal list (Madhaviya/Brihaspati), and XXI.42 records that Chitra is Tiger per Brihaspati but Lion per Muhurta Ratna.
1.5 Graha Maitri. VQ MC 6.27-28 (natural friendships: Sun's friends Ma, Ju, Mo, enemies Ve, Sa; Moon has no enemy; etc.).
   Points, VQ Daivajnamanohara p265: "एकाधिपतित्वे च मित्रत्वे गुणपंचकम् ॥ चत्वारः सममित्रत्वे द्वयोः साम्ये त्रयो गुणाः । मित्रवैरे गुणश्चैको समवैरे गुणार्धकम् ॥ परस्परं खेटवैरे गुणशून्यं" = 5/4/3/1/0.5/0. Generated: tables/grahamaitri_7x7_DaivajnaManohara_rule.csv and ashtakoota_grahamaitri_12x12.csv.
   CONFLICT: the printed Maniprabha table (TRANSCRIBED, grahamaitri_7x7_Maniprabha_TRANSCRIBED.csv, scan maitri.png) seems to give friend-enemy = 2 and neutral-enemy = 1.
   Exception, VQ Vasishtha (Maniprabha p182 and Piyushadhara p270): "राशिनाथे विरुद्धेऽपि सबलावंशकाधिपौ । तन्मैत्रेऽपि च कर्तव्यं". If the navamsha lords of the two Moons are friends, the match can proceed. Raman p87 says the same.
   South variant: Kalaprakasika p74-75 and Prasna Marga XXI.19-20 (Vidyamadhaviya) use DIFFERENT friendships (Mars's friends Me and Ve; Sun's only Jupiter; etc.).
1.6 Gana. VQ MC 6.29-30 (assignments in nakshatra_attributes.csv). Points, VQ verse in Piyushadhara p266 / Maniprabha p183: "षड्गुणा गुणसाम्ये पञ्च स्युः सुरमानुषे । नार्यां देवो नरः पुंसश्चत्वारो ... देवराक्षसयोः शून्यं तथैव नररक्षसोः । पुंसो रक्षोगणो यत्र नार्यां देवोऽथवा नरः । गुणौ द्वौ क्रमतश्चैको".
   TRANSCRIBED printed table (Maniprabha p183), cells as (kanya,vara): (kanya,vara) DD6 DN4 DR2 ND5 NN6 NR1 RD0 RN0 RR6. Scan: MC_Maniprabha_p183_gana_scan.png.
   Exceptions, VQ: Garga "ग्रहमैत्री च राशिश्च विद्यते नियतं यदि । न गणाभावजनितं दूषणं"; Atri "राशीशयोः सुहृद्भावे मित्रत्वे वांशनाथयोः । गणादिदौष्ट्येऽप्युद्वाहः"; MC 6.33 "मैत्र्यां राशिस्वामिनोरंशनाथद्वन्द्वस्यापि स्याद्गणानां न दोषः"; MC 6.36 (see 1.9).
   South, VQ Kalaprakasika p72: the Rakshasa evil diminishes "if the asterism of the bride at birth be beyond the 14th from the asterism of the bridegroom". Prasna Marga XXI.34 gives other ways to ignore Nara-boy/Rakshasa-girl: lagna nakshatras, Chandra-navamsha-lord nakshatras, or stree-deergha.
1.7 Bhakoot (rashi koota). VQ MC 6.31: "मृत्युः षडष्टके ज्ञेयोऽपत्यहानिर्नवात्मजे । द्विर्द्वादशे निर्धनत्वं द्वयोरन्यत्र सौख्यकृत्". Score 7 for good, 0 for 6/8, 5/9, 2/12 [table generated, Interp].
   Sub-variants, VQ: the Jyotihprakasha verse (girl 5th from boy is bad but 9th is good; 2nd is bad but 12th is good). Inimical 1/7 pairs (Makara-Karka, Simha-Kumbha) and inimical 4/10 pairs (Tula-Makara, Simha-Vrisha, Karka-Mesha, Mina-Mithuna, Kanya-Dhanu, Vrischika-Kumbha) are in Piyushadhara p267. Mitra-shadashtaka per Jaganmohana (p268): Karka-Mesha, Vrisha-Tula, Karka-Dhanu (OCR: "कर्किचापभयोः"), Mina-Simha, Makara-Mithuna, Kanya-Kumbha.
   Parihara, VQ MC 6.32 lists 5 remedies, and nadi must be clean in every case: same lord; friendly lords; navamsha lords strong and friendly; tara clean; rashi vashya. Piyushadhara p272 quotes Garga: "ग्रहमैत्रं शुभा तारा राशिवश्यं त्रिभिः शुभम् ॥ षडष्टकं ... द्वाभ्यां ... त्रिकोणकम्". MC 6.33: a good bhakoot cancels lord-enmity, and lord-friendship cancels a bad bhakoot.
   South (Rasi porutham, VQ Kalaprakasika p73-74): boy 2nd from girl is fatal but girl 2nd from boy is good. Exceptions: 2/12 is good if the boy's rashi is an even sign; 6/8 is good for the pairs Aries-Virgo, Sag-Taurus, Libra-Pisces, Aquarius-Cancer, Leo-Capricorn, Gemini-Scorpio. Prasna Marga XXI.4-16 gives Sarvasiddhi, Madhava, Brihaspati and Muhurta Sangraha variants, all of which differ.
1.8 Nadi. VQ MC 6.34: "ज्येष्ठारौद्रार्यमाम्भःपतिभयुगयुगं दास्रभं चैकनाडी ... दम्पत्योरेकनाड्यां परिणयनमसन्मध्यनाड्यां हि मृत्युः". Score 8 if different, 0 if same.
   4- and 5-nadi schemes, VQ Garga p275: a girl whose nakshatra has 4 padas in her rashi counts 3 nadis from Ashvini; 3 padas, 4 nadis from Krittika (Abhijit included); 2 padas, 5 nadis from Mrigashira. Narada: "चतुर्नाडी त्वहल्यायां पांचाले पंचनाडिका । त्रिनाडी सर्वदेशेषु वर्जनीया". REGIONAL: south of the Godavari, and for Kshatriyas etc., the side nadis are not blamed (p276, VQ: "करग्रहे पृष्ठनाड्यौ न निंद्ये ... तत्क्षत्रियादिविषयं गौतम्या याम्यतस्तथा").
   Pada-wise nadi as a fallback: Raman Muhurtha p92 (VQ).
   Remedy, VQ Maniprabha p189 (Guru): mrityunjaya japa and a gift of gold.
1.9 Same rashi / same nakshatra. VQ MC 6.36 (numbered 6.35 in the Maniprabha): "राश्यैक्ये चेद्भिन्नमृक्षं द्वयोः स्यान्नक्षत्रैक्ये राशियुग्मं तथैव । नाडीदोषो नो गणानां च दोषो नक्षत्रैक्ये पादभेदे शुभं स्यात्". Piyushadhara adds that tara-dosha is also void here. Garga: with the same rashi, the boy's star should come first.
   Stars allowed even when the nakshatra is shared, VQ Jyotirnibandha via p278: "रोहिण्यार्द्रा मघेन्द्राग्नी तिष्यश्रवणपौष्णभम् । उत्तरा प्रोष्ठपाश्चैव". Kalaprakasika p71 and Prasna Marga XXI.15 give different lists.
1.10 Varga koota (eastern, VQ MC 6.37 + Piyushadhara p276-277): the letter groups a, ka, cha, Ta, ta, pa, ya, sha belong to Garuda, Marjara, Simha, Shvana, Sarpa, Mushaka, Mriga, Mesha. Each group's 5th is its enemy.

=== 2. DASHAKOOTA / 10 PORUTHAMS (VQ Kalaprakasika ch.XIII, pp.69-76) ===
All counts go from the BRIDE's star to the groom's, inclusive.
Dina: the count gives Janma, Sampat, Vipat, Kshema, Pratyak, Sadhaka, Vadha, Maitra, Parama-maitra. The groom must be 2, 4, 6 or 8. Bad taras: 3, 5, 7. In the 2nd cycle (paryaya), avoid only the 1st pada of the 3rd, 4th pada of the 5th and 3rd pada of the 7th. The 3rd cycle has no evil. Avoid the 27th unless both stars are in the same sign. Avoid the 22nd (Vainasika). Specific good and bad star pairs and same-star rules are given (p70-72).
Gana: same = excellent; Deva-Manushya = middling; Deva-Rakshasa = very bad; Manushya-Rakshasa = fatal. Exception: the bride's star beyond the 14th from the groom's.
Mahendra: the groom's star is 4, 7, 10, 13, 16, 19, 22 or 25 from the bride's.
Stree-Deergha: the groom's star beyond the 13th (some say beyond the 7th). VARIANT Prasna Marga XXI.26: beyond 15.
Yoni: the same assignments as MC, with the Kalaprakasika's own hostile list.
Rasi: see 1.7 South. Rasyadhipati: the Kalaprakasika's friendships (p74-75).
Vasya: the Kalaprakasika's list (p75).
Rajju (5 groups, VQ p75): Pada = Ashvini, Ashlesha, Magha, Jyeshtha, Mula, Revati; Ooru/Kati = Bharani, Pushya, P.Phal, Anuradha, P.Ash, U.Bha; Nabhi = Krittika, Punarvasu, U.Phal, Vishakha, U.Ash, P.Bha; Kantha = Rohini, Ardra, Hasta, Swati, Shravana, Shatabhisha; Shiro = Mrigashira, Chitra, Dhanishtha. The two stars must not share a rajju. Results: Pada travel, Ooru loss of property, Nabhi loss of children, Kantha death of the woman, Shiro death of the man.
   Raman p89 instead gives Kati = poverty and Udara = children. Prasna Marga XXI.50 gives a different 3-group "Rajju" that equals the nadi grouping.
Vedha (VQ p76): Ashvini-Jyeshtha, Bharani-Anuradha, Krittika-Vishakha, Rohini-Swati, Ardra-Shravana, Punarvasu-U.Ash, Pushya-P.Ash, Ashlesha-Mula, Magha-Revati, P.Phal-U.Bha, U.Phal-P.Bha, Hasta-Shatabhisha, and the triple Mrigashira-Chitra-Dhanishtha.
Exception (VQ p76): rajju, vedha, gana and rasi doshas are ignored if the rashi lords are the same or friendly, or the rashis are 1/7.
Passing threshold (VQ p76): "must agree in respect of at least five". Dina and Rajju matter most. Dina, Gana, Rasi and Yoni are named as most important for Brahmin, Kshatriya, Vaishya and Shudra respectively.
Raman's antidotes (VQ Muhurtha p93): stree-deergha absence is ignored if rasi and graha maitri hold; graha maitri is not needed if the rashis are 1/7; rajju is not needed if graha maitri, rasi, dina and mahendra hold; nadi is ignored if rasi and rajju hold and the same planet rules both rashis (the text breaks off at the missing p94-97).

=== 3. OTHER SYSTEMS ===
3.1 Prasna Marga XXI (VQ, Raman tr.) lists 23 anukulyas: Rasi, Rasyadhipa, Vasya, Dina, Mahendra/Upendra, Streedeergha, Varna (by star), Yoni (2 sex schemes), Gana, Gotra (stars mapped to Marichi, Vasishtha, Angirasa, Atri, Pulaha, Kratu; same gotra = disaster), Pakshi (Bharandha, Pingala, Crow, Cock, Peacock in blocks of stars), Mriga (animal yoni), Vedha (rajju-like 5 groups + vedha pairs), Bhuta (5 elements by star; water-fire bad), Rajju (3x9), Vayas (age), Ashtakavarga (bindus, kaksha lord), Chitta/Sakti (mutual love overrides everything, XXI.54), Aya-vyaya (×5 mod 7), Rina, and the Chola-country rule.
   Sarvarthasiddhi gives 20 items, Madhava 15, and Muhurtabharana a core 5 (XXI.63-69).
3.2 Nakshatra Gotra (VQ Kalaprakasika p77): the 28 stars, Abhijit included, are split into 7 sets of 4 (Marichi, Vasishtha, Angiras, Atri, Pulastya, Pulaha, Kratu). The same set is evil. Prasna Marga XXI.35 uses a scattered mapping instead.
3.3 Garga's 18 and Narada's 12 kootas: named only (see 1.0). Bhuta, Linga, Jati, Pakshi, Yogini and Gotra kootas are named; their full rules are in Prasna Marga only for Bhuta, Pakshi and Gotra.
3.4 Kuja dosha.
   VQ Piyushadhara under MC 6.7 (p242, quoted only as "अन्यमपि श्लोकं पठंति"): "लग्ने व्यये च पाताले जामित्रे चाष्टमे कुजे। कन्या भर्तुर्विनाशाय भर्ता कन्याविनाशदः॥" = houses 1, 12, 4, 7, 8.
   VQ Raman Muhurtha p98 ("Kerala sastra"): "dhane vyaye cha patale jamitre chashtame kuja ..." = houses 2, 12, 4, 7, 8. Reckon from Lagna, Moon and Venus; strength increases in that order. Cancelled if both partners have it.
   Sign exceptions (VQ p99-100): no dosha for Mars in the 2nd in Gemini/Virgo; 12th in Taurus/Libra; 4th in Aries/Scorpio; 7th in Capricorn/Cancer; 8th in Sag/Pisces; none at all in Aquarius or Leo. It is also cancelled by Mars conjoined with Jupiter or the Moon.
   BPHS Stri-jataka verses 47-49 (Mars in 1, 12, 4, 7, 8 without benefic aspect; both partners having it cancels it): I have this only from a SECONDARY Hindi article (futuresamachar.com), which also cites Agastya Samhita (dhana version) and Bhavadeepika (lagna version). I could not see the primary text.
3.5 Papasamya: NOT FOUND in any primary text I could get. MC, Kalaprakasika and Prasna Marga XXI have no scoring for it.

=== 4. KEY DISAGREEMENTS (all cited above) ===
Varna by rashi: MC vs Raman/Kalaprakasika; Prasna Marga uses nakshatras. Vashya classes and points. Graha-maitri points (Daivajnamanohara vs the printed Maniprabha table) and the friendships themselves (Parashari-type in MC vs the South Indian lists). Yoni hostile pairs and the sex of stars (Raman, Kalaprakasika, Prasna Marga x2). Stree-deergha: >7, >13 or >15. Rajju fruits. 3, 4 or 5-nadi schemes and the Godavari rule. Lagna vs dhana in the Kuja verse. Bhakoot exception lists.

=== NOT ACCESSED / GAPS ===
Brihat Jyotisasara, Vasishtha Samhita, Muhurta Darpana and Vidyamadhaviya (direct text): not found. Vidyamadhaviya is seen only through Prasna Marga's notes.
Phaladeepika and Jataka Parijata kuja verses: not checked.
BPHS Stri-jataka in the original: not obtained (Santhanam vol 2 not found on archive).
Muhurta Martanda, Jyotirnibandha and Narada Samhita: downloaded, but the OCR is too poor to mine. The relevant verses are cited here only as Piyushadhara quotes them.
Raman Muhurtha pp.78-81 (Dina, Gana, Mahendra, Stree-deergha in his scheme) and 94-97: missing from the scan.
Tamil, Telugu and Malayalam vernacular texts: not consulted. Academic papers: none consulted.
