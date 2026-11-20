import re,nfb,lib8
"""B85: Kalaprakasika chs. II-III (jatakarma, naming), XXV (water receptacle), XXIX (travel, home-coming), XXXI (bath after illness); English-regex full-text sweep closes the rest of KP."""
import add8,kpq
B='B85_kalaprakasika_travel_rest';W='Kalaprakasika';LC=kpq.LC
META=dict(source_work=W,source_class='muhurta_nibandha',text_type='muhurta treatise, English translation',edition='Kalaprakasika, tr. N. P. Subramonia Iyer (1917), archive.org scan; local pdftotext layer (OCR errors kept verbatim)',url='https://archive.org/',witness='pdf text layer',source_set='extended_list')
def r(a,f,q,pol,interp,tag='direct_activity',basis=None,**k):
    pg,ch,ln=kpq.where(q);assert pg,q
    cv='ch. %s, printed p%d / PDF p%d'%(ch,pg,pg+30)
    d=dict(activity=a,factor=f,quote=q,quote_kind='VQ',local_copy=LC,source_activity_pair_support=tag,basis=basis or 'activity named in the chapter',citation='Kalaprakasika '+cv+' (text line %d)'%ln,cv=cv,polarity=pol,interp=interp,commentary_layer='English translation (Subramonia Iyer)');d.update(k);return d
C='contextual_activity'
R=[
 r('jatakarma','sequence','say that the appropriate time for the function is. befnrt> com-','prescribe','KP II: jātakarma right after birth, before the child is suckled or the cord cut; if that is missed, on a later auspicious day.',context_quote='This Samskara, known as .Jatha- Kanna. should be'),
 r('jatakarma','lagna','see the child when the rising sign is a fixed one, and the','prescribe','KP II: the father should first look at the child under a fixed rising sign, with the Moon well placed.'),
 r('namkarana','event_relative_day','anam. The appropriate day for this function is the 1oth,','prescribe','KP III: naming on the 10th, 12th or 16th day; failing these, on an auspicious day after the 16th.'),
 r('namkarana','nakshatra','The following asterisms are g0od:.,-Aswini, Rohini,','prescribe','KP III: Aśvinī, Rohiṇī, Mṛgaśiras, Ārdrā, Punarvasu, Puṣya, Uttaraphalgunī, Hasta, Svāti, Anurādhā, Śravaṇa, Dhaniṣṭhā, Śatabhiṣaj and Revatī.'),
 r('namkarana','tithi',"The Thithis to he-avoided are :-Tht''4th, 6th, 8th, 9th,",'prohibit','KP III: avoid the 4th, 6th, 8th, 9th, 12th and 14th of both halves, the full moon and the new moon.'),
 r('namkarana','karana','Sakunam and Vishti Karanas should be avoided.','prohibit','KP III: avoid Śakuni and Viṣṭi.'),
 r('namkarana','time_of_day','The ceremony should be performed during the fore-','prescribe','KP III: naming only in the forenoon.'),
 r('namkarana','lagna','Fixed signs (Taurus, Leo, Scorpio and Aquarius) are considered the best','prescribe','KP III: fixed signs are best; common signs are approved when a benefic occupies them; the 8th house should be empty.'),
 r('upaveshana','sequence','Outside the house, in the open air, the child should be','prescribe','KP III: within the niṣkramaṇa rite (4th month) the child is seated on a prepared floor outside the house; the seating has no time of its own (Interp.).',tag=C,basis='seating the child on a floor (inside niṣkramaṇa)'),
 r('well_digging','nakshatra','Water Troughs-To construct a water trough or to','prescribe','KP XXV: Anurādhā, Mūla and Revatī to build a water trough or any water receptacle; a well is not named (Interp., W).',tag=C,basis='water receptacle construction'),
 r('travel','masa','when the Sun is in Pisces, Cancer or Scorpio. The Sun','prohibit','KP XXIX: do not set out with the Sun in Pisces, Cancer or Scorpio, nor with Mars, Venus or Mercury retrograde or combust.'),
 r('travel','paksha','Pakshas Choose the bright fortnight (Sukla Paksha)','prescribe','KP XXIX: the bright fortnight; avoid the dark.'),
 r('travel','nakshatra','The best asterisms are:--Mrigasirsha, Pushya, Hastha,','prescribe','KP XXIX: best are Mṛgaśiras, Puṣya, Hasta, Anurādhā, Dhaniṣṭhā, Śravaṇa, Revatī and Aśvinī; some others are middling.'),
 r('travel','apavada','for journey beyond the Ghathikas (of their total duration)','exempt','KP XXIX: some forbidden stars become usable after a set number of ghaṭikās (Kṛttikā 13, Bharaṇī 7, Maghā 14, the Pūrvas 16, others 14).',context_quote='Put off the journey if the ruling asterism, at the time,'),
 r('travel','tithi','Dwadhasi, Chathurdhasi as also the Full-Moon and the','prohibit','KP XXIX: avoid the 1st, 4th, 6th, 8th, 9th, 12th and 14th tithis, the full moon and the new moon.'),
 r('travel','vara','The Days -Wednesday, Thursday or Friday and the','prescribe','KP XXIX: Wednesday, Thursday or Friday.'),
 r('travel','disha_shool','Sulam for the Days of the Week. Monday and Saturday','prohibit','KP XXIX: weekday śūla by direction, lifted after given ghaṭikās (Monday and Saturday after 8, Thursday after 22, Sunday and Friday after 15, Tuesday and Wednesday after 12); star śūla and tithi śūla are listed too.'),
 r('travel','panchaka','Add 1 5 to the total obtained by the addition of the','prohibit','KP XXIX: the pañcaka test: add tithi, weekday, star and lagna, add 15/12/10/8/4 and divide by 9; a remainder of 5 is bad.'),
 r('travel','yoga','To start on a journey during Vyathipatham impairs','prohibit','KP XXIX: not in Vyatīpāta, nor on an eclipse day.'),
 r('griha_pravesh_after_travel','day_count','picious to come back home, after a journey, on the 8th day,','prohibit','KP XXIX: do not come home on the 8th day, or in the 9th month, after setting out; results are given for each rising sign on entering the house.'),
 r('griha_pravesh_after_travel','lagna','at the time of coming back into yaur house, shows','prescribe','KP XXIX: lagna results for coming back into the house (Aries means more travel, Taurus comfort, Cancer loss, etc.).'),
 r('bath_after_illness','nakshatra','Having completely recovered, the patient must have','prescribe','KP XXXI: the bath after recovery in Aśvinī, Bharaṇī, Kṛttikā, Mṛgaśiras, Ārdrā, Puṣya, Pūrvaphalgunī, Hasta, Citrā, Viśākhā, Mūla, Pūrvāṣāḍhā or Pūrvabhādrapadā.'),
 r('bath_after_illness','tara_bala','the 3rd, 5th, 7th, 1oth, 1 ith, 14th, 1.6th and 22nd asts,','prohibit','KP XXXI: avoid Chandrāṣṭama, the birth star and the 3rd, 5th, 7th, 10th, 11th(?), 14th, 16th and 22nd from it (OCR unclear, W).'),
 r('bath_after_illness','vara','Tl esday, Wednesday and Thursday and the Virgas','prescribe','KP XXXI: Tuesday, Wednesday and Thursday; repeat the bath on a Sunday; Saturday neutral.'),
 r('bath_after_illness','tithi','and Virgas of Saturn are neutral, Avoiq, Ch.athll.r,thi, Ash-','prohibit','KP XXXI: avoid the 4th, 8th, 9th and 14th tithis and the new moon.'),
]
EN={'boat_building':r'\bboats?\b|\bships?\b|steamer','bride_entry':r"\bbride\b.{0,40}(enter|house)|husband's house|father-in-law",'chhathi_shashthi_puja':r'\b(6th|sixth|7th|seventh) day\b|shasti puja|shashti puja','coin_minting':r'\bcoins?\b|\bmint','contracts':r'contract|agreement|treaty|alliance|partnership','dviragamana':r'second (visit|coming|time)|dwiragam|dviragam|punar ?agam','gold_jewellery_purchase':r'(buy|purchas)\w*.{0,40}gold|gold.{0,40}(buy|purchas)','keshanta':r'godhan|kesant|keshant|beard','sagai_vagdana':r'betroth|engagement|vagdan|nischay|nichay','vastu_shanti':r'vasthu|vastu','yajna_havan':r'sacrific|\bhom(am|a)\b|\byag|yajn|agnihot'}
NOTES={'boat_building':'the one hit on travel says boat or steamer journeys follow the travel rules; nothing on building boats.',
 'bride_entry':'the hits are marriage-time predictions for the bride; no time for her entry into the husband\'s house.',
 'chhathi_shashthi_puja':'KP III describes a protective rite against Yama on the 7th day after birth (evening worship); it is not called ṣaṣṭhī-pūjā and is not on the 6th day; not recorded (W). The other hits are day counts in ṛtu and naming rules.',
 'coin_minting':'the hits are "coincide/coinciding"; nothing on coins.',
 'contracts':'the hits are marriage "agreement" (poruttham) and "contract disease"; no contracts.',
 'dviragamana':'no keyword hit for a second coming of the bride.',
 'gold_jewellery_purchase':'KP XXI covers storing gold and lending or giving it (recorded under loans); nothing on buying gold.',
 'keshanta':'no keyword hit.',
 'sagai_vagdana':'the hits are "engaged" in horoscope readings; ch. XIII covers match suitability (recorded under vivah), not a betrothal time.',
 'vastu_shanti':'KP XXV gives the orientation of the Vāstu-puruṣa by month (where to build), not a time for a vāstu-śānti.',
 'yajna_havan':'the hits are about sacrifice in general or homa as part of other rites (naming, coronation); no time for a homa in its own right.'}
acts=[a for a in nfb.open_acts(W,B) if a not in {x['activity'] for x in R}]
U=nfb.units(LC);NF=[]
for a in acts:
    rx=EN[a];h=[u for u in U if re.search(rx,u,re.I)]
    NF.append(dict(activity=a,work=W,source_set='extended_list',edition=META['edition'],local_copy=LC,searched='Kalaprakasika (English tr.), full text (%d lines), case-insensitive English regex /%s/ (pass8_work/b85_kalaprakasika_travel_rest.py); %d hits, all read'%(len(U),rx,len(h)),result='no timing rule for this activity in Kalaprakasika',note=NOTES[a]))
add8.add(B,META,R,nf=NF)
