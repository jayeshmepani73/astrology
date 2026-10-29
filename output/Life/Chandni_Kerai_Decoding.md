# Chandni Kerai — decoding of the computed chart

The fact file is `Chandni_Kerai_Life.md`. This file says what those numbers mean. Every placement below is the export for 19 September 2005, 17:11:11 IST, Bhuj, True Lahiri, Aquarius lagna. That clock is the configured working time inside one of two surviving Aquarius ranges. It is not a proven unique second. Kunda does not confirm it.

What is stable for both Aquarius candidates is the rashi: signs, nakshatras, padas, house lords, and the yogas that depend only on those. A higher division changes when its lagna or a planet’s sign in that division changes. D9 Libra is shared by both surviving ranges. D60 and the finer slices below are the reading of this configured second, not of 17:15:53–17:16:57.

## Which texts were used, and which were not

`astrology/tests/docs/sources/occults/occult.md` is a catalog. It is not itself a book of results. Most titles in it do not judge a nativity: the 28 Shaiva Agamas, the Yoga Upanishads, rasa, vastu, and the muhurta manuals are other subjects. They were not mined for sentences about this birth.

The texts that do judge the systems in the JSON, and that were actually opened for this decode:

| System in the export | Text used | What was opened |
| --- | --- | --- |
| Planet in a house, female chart, bhava damage, ashtakavarga bands, dasha of a house lord | Phaladeepika of Mantresvara, Sastri translation | Adhyaya 7, 8, 11, 15, 20, 23, 24, via Wisdom Library and the Sastri text mirrored at astrojyoti.com / archive.org |
| Sunapha and Vesi | Saravali of Kalyanavarma, ch. 13 and 14 | The lunar-yoga and solar-yoga chapters as printed in the public Saravali translation |
| Vargas, yogas, karakas, the required shadbala floors | Brihat Parashara Hora Shastra, as the engine implements it | The catalog’s own caution stands: the printed BPHS is a composite, reconstructed in the 19th and 20th centuries. Verse numbers are not invented here where the edition was not opened |
| Jaimini karakas, arudhas, argala, chara | Jaimini Upadesha Sutras, as computed by the Jaimini JSON | The sutra meanings are the standard ones the engine used. A full sutra-by-sutra edition was not re-translated in this pass |
| Tajika yogas and sahams | Tajika Nilakanthi of Nilakantha (1587) and the Tajika terms the export names | Ithasala, Easarpha, Muntha, and the saham names |
| KP cusps | Krishnamurti Paddhati, K. S. Krishnamurti | A 20th-century system. Its ayanamsa is KP New, not True Citra |
| Lal Kitab | The Red Book, Pt. Roop Chand Joshi, 1939–1952 | The catalog’s note stands: this is not a recovered ancient book. The decode uses the export’s own Lal Kitab sentences |
| Nadi combinations | The nadi report’s own rules (Agastya sub-lord, BNN 1-5-9 and 1-7, Kaushika 12th-from-karaka) | Commercial palm-leaf biography was not consulted. The catalog warns that the tourist Nadi trade is not the manuscript tradition |
| Nakshatra pada qualities | `astrology/astrology/knowledge/nakshatras.py` | Project compilation. Pada navamsa signs were checked against the navamsa count. Pushya is Deva and Rohini is Manushya. Those two labels now match that. |
| Sign and house phrases | `knowledge/signs.py`, `houses.py`, `planets.py` | Project compilation, used as labels under the classical rule, not as a second scripture |

Where a popular website and Mantresvara disagree, Mantresvara is the line quoted, and the website is named as a different claim.

## How one placement is read

A sentence such as “Moon in the 2nd, Pisces, Revati pada 2” is five separate statements. They are not averaged into one adjective.

1. The sign gives the planet’s environment and its dispositor. Pisces is Jupiter’s sign, water, dual.
2. The house gives the department of life. The 2nd is family, speech, food, and accumulated money, and it is a maraka house.
3. The nakshatra gives the star lord, the deity, and the star’s own power. Revati is Mercury’s star, deity Pushan, power to nourish.
4. The pada is a navamsa. Revati pada 2 is the Capricorn navamsa. That is a Saturn subdivision inside a Jupiter sign.
5. Dignity, combustion, retrogression, shadbala, and aspects say whether that planet can deliver the sentence. A planet under its required strength delivers the same sentence weakly or with strain. A combust planet delivers it inside the Sun’s fire.

The same five layers are applied below to every body. Whole-sign house and Sripati bhava are both kept. They are two house systems, not a correction of each other.

## The nine bodies

### Saturn — lagna lord in the 6th

Cancer, 6th by sign and by bhava, Pushya pada 4. Shadbala 3.85 rupas against a floor of 5.0. Dig bala is the best of the seven. Kala bala is the worst, because the birth is Monday and Krishna paksha.

Phaladeepika 8, on Saturn in the 6th: the person is a heavy eater, wealthy, subdued by enemies, stubborn, and possessed of self-respect. That is the verse. It does not say “conquers enemies.” Several modern Aquarius-lagna pages say the opposite, that this Saturn defeats enemies and builds a service career. Those pages are a different claim. What the chart adds to the verse, from the export rather than from those pages:

- He rules the 1st and the 12th, so body and loss are one planet, and that planet sits in disease, debt, service, and enemies.
- He is under the strength floor, so the 1st house cannot be read as a strong body just because its lord exists. Bhava bala of the 1st is rank 11 for the same reason: the lord’s contribution is this weak Saturn.
- Pushya is the star of nourishment, deity Brihaspati, power to create spiritual light. Pada 4 is the Scorpio navamsa: the project table calls that pada intense, secretive, and turned toward hidden subjects. The star is auspicious. The planet in it is the weakest graha.
- Vimala yoga is a separate rule and is active: the 12th lord in the 6th. Viparita yoga and the Phaladeepika “subdued by enemies” line are both in force. One is a yoga of reversal through the dusthana. The other is the planet-in-house verse. They are not edited into one mood.
- From the 6th he aspects the 8th, the 12th, and the 3rd. The Virgo cluster, the house of loss, and Mars all receive him.
- D60 of this configured slice puts him on the Cancer lagna of the karmic-root chart. That is not the rashi statement.

### Moon — strongest planet, in a maraka house, with Rahu

Pisces 21.84°, Revati pada 2, 2nd by sign, 3rd by Sripati bhava. Shadbala 8.49 against a floor of 6. Highest ishta. Vimshopaka tied for last across sixteen vargas.

Read in layers:

- Sign: Jupiter’s water sign. The project sign note for the Moon in Pisces is spiritual, dreamy, turned toward water and seclusion. The dispositor is Jupiter, and the Moon’s compound relation treats Jupiter as an enemy. She sits in the sign of a planet she does not regard as a friend.
- House, whole sign: the 2nd. The project planet note says wealth connected with fluids, a large family, a sweet voice, education. The 2nd is also a maraka place, so the death file enlists her for that reason and not because she is weak.
- House, bhava: she leaves the 2nd and enters the 3rd. Speech and courage take her by degree. The 2nd bhava keeps Rahu alone. A judgement that needs “Moon in the 2nd” is the rashi. A judgement that needs “Moon in the 3rd” is the cusp chart.
- Star: Revati, Mercury’s star, deity Pushan, the nourisher at the end of the zodiac, power of nourishing. Pada 2 is Capricorn navamsa. The project pada line is practical completion and a grounded last step, not the dissolution pada. Pada 4 of Revati is the gandanta pada. She is not in it.
- Rahu is in the same star and the same pada, about 1.28° away. The nourishment star is occupied by the node. Guru-Chandala and Gajakesari, in the nadi file, are this axis seen from Jupiter.
- Phaladeepika’s female-nakshatra sentence that lists Krittika and Pushya among difficult birth stars does not apply. The birth star is the Moon’s star. Hers is Revati, which is not in that list. Saturn’s presence in Pushya, and Mars’s presence in Krittika, do not move her janma nakshatra.

Krishna paksha and Monday are why her kala bala is high. Strength in the rashi is real. Strength across the vargas is ordinary. Both are measurements.

### Mars — atmakaraka in his own sign

Aries 28.34°, Krittika pada 1, own sign, not moolatrikona (moolatrikona is the first 12° of Aries). 3rd by sign, 4th by bhava. Rules the 3rd and the 10th. Dig bala 1.1. Drik bala 70.6. Awake. Pushkara claim: this degree is the Sagittarius navamsa of Aries, which the common Pushkara-navamsa list treats as Pushkara. The natal file says the same. It is a subdivision, not a second own-sign.

Krittika is the Sun’s star in the Vimshottari count used here, deity Agni, power to burn and cut. Pada 1 is Sagittarius navamsa. The project line for that pada is exploratory and aimed at a code of action. The star is fire. The sign is his own. The house by sign is courage, siblings, and the arms. By cusp he enters the 4th, so home, mother, and private life take the atmakaraka even though the whole-sign 4th is an empty Taurus.

He aspects Saturn, Venus, and the empty 10th. Career lord in the 3rd, aspecting his own 10th, is why Dur yoga is active and why Dharma-Karmadhipati is also active: the 10th lord and the 9th lord see each other. The same aspect is the Nirbhagya clause, a malefic aspect on the 9th. One glance supports two yogas that do not cancel on paper.

Jaimini names him Atmakaraka, Brahma, and Maheshwara. The soul significator, the creator of the longevity reckoning, and Maheshwara are the same planet. Sarvatobhadra’s backward vedha from Krittika falls on Dhanishta, the rising star. The career lord’s hind vedha lands on the lagna’s nakshatra.

### Sun — 7th lord in the 8th

Virgo 2.71°, Uttara Phalguni pada 2, friend’s sign, not combust. Kashta 0, and still just under the shadbala floor (6.22 against 6.5). Stays in the 8th by bhava.

Phaladeepika 8, Sun in the 8th: loss of wealth and of friends, a life that the verse calls not long, and injured sight. That verse is about the Sun’s placement. It is not the ayurdaya total. Pindayu, Amsayu, Nisargayu, and the Jaimini pairs disagree with one another, and this verse does not settle them. It does say what Mantresvara assigns to a Sun in the 8th: vitality, the father, status, and the sight under strain, and a reduction of money and allies through that planet.

Uttara Phalguni is the Sun’s star, deity Bhaga, power of accumulation through partnership. Pada 2 is Capricorn navamsa: the project line is organization and material structure. The marriage file uses this star as the spouse portrait because the 7th lord owns it. Bhaga is the deity of fair share and of the household bond. The planet that carries that star sits in the 8th.

Duskrti is this fact as a yoga: the 7th lord in a dusthana. The 7th house itself is empty in the rashi and empty in the bhava. The husband-significator in a female chart, by Phaladeepika 11.1, is read from the 7th. The 7th is empty Leo. Its lord is this Sun.

### Mercury — exalted, combust, lord of the 5th and the 8th, in the 8th

Virgo 3.89°, Uttara Phalguni pada 3, 1.18° from the Sun. Sthana bala 218, the highest. Cheshta 1.4, almost none. Just under the Mercury floor of 7 rupas. Deepta, and also all four lajjitadi states at once.

Exaltation is the positional fact. Combustion is the solar fact. A direct planet that close to the Sun has almost no motional strength, which is why cheshta collapses while uchcha bala is 56.3. The skill planet is the strongest by place and the most enclosed.

He rules the 5th and the 8th and occupies the 8th. Sarala yoga is that second fact: the 8th lord in the 8th. Pamara is the first: the 5th lord in the 8th. Both are active. He is the final dispositor of the Sun, Moon, Jupiter, Saturn, and both nodes. The chart’s chains end at Mercury, Mars, or Venus, and almost everything ends at Mercury.

Uttara Phalguni pada 3 is Aquarius navamsa. The project line is group-oriented and turned outward to a network. The star is still Bhaga’s. Two bodies in one star, Sun in pada 2 and Mercury in pada 3, share the deity and not the navamsa.

Phaladeepika’s disease line for the Sun in the 8th is fever. Its line for Mercury as a death significator, in the later chapter, is anemia, bloodlessness, and giddiness. The death file’s “slow, stomach, Virgo” line is the 22nd drekkana, whose lord is this Mercury. Those are manners named by the texts. They are not a date.

### Jupiter — vargottama, and not in the same house in the two house systems

Virgo 28.24°, Chitra pada 2, vargottama, neutral dignity. Shadbala under the floor, kashta the highest, ishta 4.2, cheshta 0.5. Deeptadi Dina.

Whole sign: 2nd lord and 11th lord in the 8th. That is the Parashara Daridra clause, the Phaladeepika Daridra clause, and the Nissva clause. The yoga export was computed on the rashi, so those yogas stay active in the file.

Bhava: he joins Venus in the 9th. A rule that needs him in the 8th does not describe the cusp chart. A rule that needs him in the 9th with the yogakaraka does not describe the rashi. The death file uses the rashi when it calls him the maraka’s place and also when it says Jupiter in the 8th protects length of life. Both of those sentences move if the cusps are the authority.

Chitra is Mars’s star, deity Tvashtar, the maker of form. Pada 2 is Virgo navamsa, which is why he is vargottama. The project table marks this pada Pushkara and calls it technical, exact, and artisan. Vargottama is the certain part. The Pushkara label is the project table’s.

Phaladeepika’s disease line: Jupiter in the 6th or the 8th, consumption. That is the rashi. The bhava has moved him out of the 8th. Phaladeepika 7.14, the raja-yoga verse for Jupiter, Mercury, Venus, or the Moon in the 9th with bright rays and a friend’s aspect, is the bhava picture only, and even then the friend’s-aspect clause has to be tested. Venus is the one who actually occupies the 9th by both systems. Jupiter occupies it only by cusp.

Nadi names on the same geometry: trine to the Sun is Jeevatma, opposition to the Moon is Gajakesari, opposition to Rahu is Guru-Chandala. He is also Rudra in the Jaimini longevity file because he rules the 2nd and outranks Mercury.

### Venus — yogakaraka in her own 9th, and badhakesh

Libra 15.09°, Swati pada 3, 9th by sign and by bhava. Shadbala second, vimshopaka first, kala bala the highest, dig bala 5.5, uchcha bala only 6 because own sign is not the Pisces exaltation. Kashta 35.3. Awake. D60 deity in the export is Mrityu.

Phaladeepika 8.19: Venus in the 9th gives a wife, friends, and children, and prosperity through royal favor. That is the verse for this occupancy. It is the cleanest planet-in-house sentence in the chart, and it is not cancelled by the badhaka rule. It is accompanied by it.

For a fixed lagna the badhaka house is the 9th, and the badhakesh is Venus, sitting there. Prasna Marga, as the death file uses it, ranks the badhaka as more potent than a maraka for timing an end. The same file says a yogakaraka in the 9th protects and does not kill unless it occupies the 2nd or the 7th. She occupies neither. Protector by one rule, obstructor by the other, same planet, same house.

Swati is Rahu’s star, deity Vayu, power to scatter and to move. Pada 3 is Aquarius navamsa. The project line is intellectual and networked. Pada 4 of Swati is the one the project table marks Pushkara. She is in pada 3, not pada 4.

Phaladeepika 7.14 would make Venus in the 9th a raja-yoga planet if she is uneclipsed and joined or aspected by a friend. She is uneclipsed. She is not joined by anyone. Mars aspects her. In the permanent scheme Mars is neutral to Venus, not a friend. Saturn, who is her great friend by the compound table, does not aspect her by graha drishti; he squares her in the western table by 1.19°. The royal verse’s friend-aspect clause is not clearly satisfied. Dharma-Karmadhipati does not need that clause. It needs the 9th lord and the 10th lord to aspect each other, which they do.

Kendra-kona raja yoga is simpler and is active: she rules the 4th and the 9th. Adhi yoga uses her as the benefic in the 8th from the Moon. Libra is the 8th sign from Pisces.

Ashtakavarga puts 19 bindus on Libra, the lowest sign in the grid. Phaladeepika 24.37: below 25 is the band of sorrow. The yogakaraka does her yoga from the sign the bindu rule calls miserable. The planet is strong. The sign’s rekha count is not.

### Rahu — with the Moon in Revati

Pisces, Revati pada 2, retrograde, 2nd by sign and by bhava. The node does not cast graha drishti in this export. He is a maraka occupant because of the house, a sleeping planet in Lal Kitab, and the Guru-Chandala partner by opposition to Jupiter. D10 records him exalted in Taurus, the 4th of that career chart.

### Ketu — in the Virgo 8th

Hasta pada 4, retrograde. Stays in the 8th after Jupiter leaves by bhava. Maraka by the file’s node-in-the-8th rule. Tripataki vedha on the Moon is this Ketu. Hasta is the Moon’s star, deity Savitar, power to place the sought object in the hand. Pada 4 is Cancer navamsa. The project line is the hand turned toward home and healing, and also mood. D24 deity in the export is Antaka. D10 records him exalted in the 10th of the career chart.

## The houses as departments

Phaladeepika 15: a bhava is damaged when its lord is in the 6th, 8th, or 12th, or when a dusthana lord occupies it, unless a benefic aspects it. Malefics in 6, 8, and 12 increase the evil results of those houses. Benefics in 6, 8, and 12 destroy those evil results. That second sentence is why a benefic in the 8th and a malefic in the 8th are not the same statement.

Applied to this rashi:

| House | Lord | Lord placed | Occupied by | What the rule says |
| --- | --- | --- | --- | --- |
| 1 | Saturn | 6th | empty | Lord in a dusthana. The body-house is damaged by lordship. No graha drishti falls on it. Argala from the Moon and Rahu is the intervention that survives |
| 2 | Jupiter | 8th by sign, 9th by bhava | Moon, Rahu | Lord in a dusthana by sign. Occupied by the strongest planet and a node |
| 3 | Mars | in the 3rd | Mars | Lord in his own house. The 3rd is upheld by its lord |
| 4 | Venus | in the 9th, own | empty by sign; Mars by bhava | Lord is strong and elsewhere. The sign-house is empty. The cusp-house holds the atmakaraka |
| 5 | Mercury | 8th, combust | empty | Lord in a dusthana and combust. The 5th is the damaged house of this rule. Pamara says the same thing as a named yoga |
| 6 | Moon | 2nd or 3rd | Saturn | A natural malefic sits in the 6th, which by Phaladeepika 15 increases 6th-house evil. The lord of the 6th is the Moon, who is strong |
| 7 | Sun | 8th | empty | Lord in a dusthana. The 7th is empty in both house systems. Duskrti is this lordship |
| 8 | Mercury | in the 8th, combust, exalted | Sun, Mercury, Ketu, and Jupiter by sign | Malefics in the 8th increase its evil. Mercury and Jupiter, as benefics, are the planets the same verse uses to cut the evil. Combustion takes Mercury’s benefic role down. Jupiter leaves the 8th by cusp |
| 9 | Venus | in the 9th, own | Venus | Lord in his own trine. This is the house Phaladeepika 8.19 blesses through Venus. It is also the badhaka house. Bindus 19 |
| 10 | Mars | in the 3rd, aspects the 10th | empty | Lord aspects his own 10th from the 3rd. Dur yoga uses that. The house itself has no occupant |
| 11 | Jupiter | 8th by sign | empty | The gain-lord is the same planet as the 2nd lord, in the 8th by sign |
| 12 | Saturn | in the 6th | empty | 12th lord in the 6th is Vimala, a reversal yoga, and it is also the lagna lord in a dusthana |

Phaladeepika 11.1, for a woman: appearance from the lagna, husband and her influence on him from the 7th, chastity and association from the 4th, children from the 9th, her own prosperity from the 8th counted from the lagna or from the Moon, whichever is stronger. The Moon is far stronger than the lagna lord. Counted from the Moon, the 8th is Venus’s Libra. Counted from the lagna, the 8th is the Virgo cluster. The chapter asks for the stronger of the two starting points. The strength figures pick the Moon, so the prosperity-house in that test is the 8th from the Moon, which is the 9th of the rashi, Venus’s own sign. The lagna’s 8th remains the illness and longevity house of the other chapters. The two 8ths are not the same house.

The same chapter’s favourable sentence, in the two translations that were opened, is not the same sentence. Sastri’s Wisdom Library text requires the lagna lord, the 9th lord, and the lord of the Moon’s sign to be with benefics, in good houses, and not eclipsed. The astrojyoti mirror of Sastri requires the Moon and the lords of the 1st, the 7th, and the 9th. On either wording the condition is only partly met. Venus, the 9th lord, is in her own 9th and is not eclipsed. Saturn, the lagna lord, is in the 6th and is not with a benefic. The Sun, the 7th lord, is in the 8th. Jupiter, lord of the Moon’s sign, is in the 8th by sign with the Sun. The verse’s full picture is not formed. The part that is formed is Venus.

Children, by that chapter, are read from the 9th. The 9th holds Venus in her own sign. It has 19 bindus. No count of children is stored anywhere in the export, and none is inferred here. D7 remains the varga for the lineage of the 5th, and it does not contain a number.

## Nakshatra and pada, only the ones occupied

| Body | Star | Lord | Deity | Pada | Pada navamsa | What the pada adds |
| --- | --- | --- | --- | --- | --- | --- |
| Lagna | Dhanishta | Mars | the Vasus | 3 | Libra | The rising star is Mars’s. Pada 3 is Venus’s navamsa. The project line is social, musical, diplomatic |
| Moon, Rahu | Revati | Mercury | Pushan | 2 | Capricorn | Nourishment at the end of the zodiac, in a Saturn navamsa. Not the gandanta pada |
| Mars | Krittika | Sun | Agni | 1 | Sagittarius | Fire star, Jupiter’s navamsa, the Pushkara subdivision of Aries |
| Sun | Uttara Phalguni | Sun | Bhaga | 2 | Capricorn | Patronage and the household bond, in a Saturn navamsa |
| Mercury | Uttara Phalguni | Sun | Bhaga | 3 | Aquarius | Same deity as the Sun, next pada, Saturn’s other sign as navamsa |
| Jupiter | Chitra | Mars | Tvashtar | 2 | Virgo | The maker’s star, and the navamsa that makes him vargottama |
| Venus | Swati | Rahu | Vayu | 3 | Aquarius | The scattering wind, in Saturn’s navamsa. Not the Pushkara pada of this star |
| Saturn | Pushya | Saturn | Brihaspati | 4 | Scorpio | Nourishment star, Saturn’s own Vimshottari star, Mars’s navamsa. Gana is Deva |
| Ketu | Hasta | Moon | Savitar | 4 | Cancer | The hand that manifests, in the Moon’s navamsa |

Dhanishta pada 3 is also why the lagna navamsa calculation and the D9 lagna must not be confused with the lagna’s nakshatra pada. The ascendant degree’s navamsa is a different division from Dhanishta’s pada table only in wording: Aquarius 1°33′ is inside Dhanishta 3, and Dhanishta 3 is the Libra navamsa. D9 lagna is Libra. Those two statements agree.

## Vargas, as topics, not as a second personality

Parashara’s use of the vargas, as the engine and the standard hora assign them:

| Varga | Topic | What this chart puts there |
| --- | --- | --- |
| D2 | Wealth | Leo lagna. Moon, Jupiter, Rahu, Ketu in the 1st. Everyone else, including Saturn, Venus, and Mars, in the 12th. The wealth-half and the body-half are split. The body-half of this hora is the 12th |
| D3 | Siblings, courage | Venus rises. Mars, who owns the rashi 3rd, is in the 11th of this chart, not on its lagna |
| D4 | Property, the deeper 4th | Empty Aquarius. Saturn exalted in the 9th. Mars exalted in the 12th. Venus, the rashi 4th lord, is in the 3rd |
| D7 | Children | Moon rises. Jupiter in the 8th. Mars in the 9th. Venus and Rahu in the 12th. No count is written |
| D9 | Spouse and dharma | Empty Libra. Venus and Mercury in the 5th. Sun, Moon, Rahu in the 4th, Moon combust here. Jupiter still in Virgo in the 12th. Karakamsha is not this lagna. Karakamsha is Sagittarius, Mars’s navamsa |
| D10 | Work | Vargottama Jupiter rises. Venus exalted in the 2nd. Ketu exalted in the 10th. Mars exalted in the 12th. Saturn again in the 6th. The 10th of the career chart belongs to an exalted node |
| D12 | Parents | Empty Aquarius. Ketu in the 4th. Mars in the 2nd. Moon and Rahu in the 10th |
| D16 | Comforts, vehicles | Moon and Saturn together in the 4th. Venus in the 5th. Mars in the 12th |
| D20 | Worship | Saturn’s own lagna. The 9th of this chart is the nodal Virgo cluster. Natal Venus in the rashi 9th is a different 9th from this one |
| D24 | Learning | Sun rises. Mercury in the 2nd. Moon in the 4th. Jupiter in the 9th. Mars and Saturn on the 10th. Venus in the 12th. Study is pointed at work. The yogakaraka is in the learning-chart’s 12th |
| D27 | Strength and stamina | Venus rises. The 8th is clear of the major malefics. The death file reads that empty 8th as the capacity to endure disease |
| D30 | Misfortune | Rashi lagna lord Saturn is in the 12th of this D30. That is the medical file’s trigger. Jupiter in the D30 8th is its growth-and-Kapha line. The lagna degree is stored as 0° of Aries |
| D60 | Root of the effects, this slice only | Cancer, Saturn rising, Venus in her own 4th, Mars and vargottama Jupiter in the 6th. Lagna deity Kubera. Eighth-lord deity in the death file, Kulaghna. Venus’s own D60 deity, Mrityu. Mars’s, Amrita |

D72 through D300 are in the fact file. They describe this second’s slice. They are not a second biography, and they are not candidate 2.

## Yogas, as the sentences they actually are

Support that is formed:

- Sunapha, Saravali 13. Mars, other than the Sun, is in the 2nd from the Moon. The general Sunapha result in that chapter is self-made capacity, learning, and a peaceful strength. The Mars-specific result in the same chapter is valour, wealth, harsh speech, a martial role, fierceness, pride, and enmity. Rahu beside the Moon is not Sunapha. Mars is.
- Vesi, Saravali 14. Venus is in the 2nd from the Sun. The Moon is excluded from causing it. The yoga is Venus, not the Virgo cluster.
- Budhaditya. Sun and Mercury share Virgo, 1.18° apart. The conjunction is real and the planet is burnt. The learning yoga and the combustion are the same pair.
- Dharma-Karmadhipati. Venus rules the 9th, Mars rules the 10th, and they aspect each other.
- Kendra-kona. Venus rules both the 4th and the 9th.
- Adhi. Venus is the benefic in the 8th from the Moon. Mercury is excluded because it shares the Sun’s sign.
- Sarala. Eighth lord in the 8th.
- Vimala. Twelfth lord in the 6th.
- Satkalatra and the Upapada yoga. The marriage file and the Jaimini file both mark a promised union. Upapada is Libra, and Venus sits there.

Strain that is also formed, on the rashi:

- Daridra, Nissva, and the Phaladeepika 11th-lord form. All three are Jupiter, 2nd and 11th lord, in the 8th by sign. The cusp chart moves him. The yoga file does not.
- Nirbhagya. Mars aspects the 9th.
- Dur. Tenth lord in the 3rd, aspecting his own 10th.
- Pamara. Fifth lord in the 8th.
- Duskrti. Seventh lord in the 8th.
- Jaimini Daridra, by the atmakaraka-navamsa clause. Jupiter and Mercury rule angles from Sagittarius and sit in the rashi 8th. The other clause, malefics in the 12th from the arudha lagna, is not the one that fired. Scorpio is empty of them.
- Garga arishta-bhanga is active in the yoga export and absent in the death file’s own test. Both lines stay.

Phaladeepika 7.6, the king-yoga that needs the lagna lord in a kendra or the 9th in vargottama and the 9th lord in own or exaltation also in vargottama, is not formed. Saturn is not in a kendra or the 9th, and he is not vargottama. Venus is in her own sign, but her D9 is not Libra. The verse’s picture is a king. This chart does not draw that picture. It draws the smaller picture of 8.19, Venus in the 9th, and the raja yoga of the 9th and 10th lords seeing each other.

## Jaimini

Seven karakas, nodes excluded. The planet with the highest degree in its sign is the soul significator. Mars at 28.34° is Atmakaraka. Jupiter is Amatyakaraka, the career karaka, and he is the weak vargottama planet. The Moon is Bhratrikaraka. Venus is Matrikaraka. Saturn is Putrakaraka, so the child karaka in this scheme is the lagna lord in the 6th. Mercury is Gnatikaraka. The Sun, lowest among the seven, is Darakaraka. The spouse karaka of the chara scheme is the 7th lord in the 8th.

Sthira karakas are a different list. Spouse, father, and mother are Venus. Children are Jupiter. Longevity is Saturn. Younger sibling is Mars. For this chart the two spouse significators are the Sun and Venus. They are not interchangeable. The Sun is the 7th lord in the 8th. Venus is the yogakaraka in her own 9th, and she occupies Upapada.

Karakamsha and Swamsha are Sagittarius, Mars’s navamsa. The navamsha lagna is Libra. Reading “D9 Libra” as the soul’s sign is the wrong Jaimini object. The soul’s sign is Sagittarius.

Arudha is the sign the world sees. Arudha lagna and A2 are both Sagittarius, so the public self and the public family-image fall on the karakamsha sign. A7 and Upapada are Libra, with Venus in them. That is why the Jaimini marriage block can say the union is supported while Duskrti, from the Sun, says the 7th lord is in a dusthana. A10 and A5 are Virgo. The visible career and the visible 5th are the sign of the Sun-Mercury-Jupiter-Ketu cluster, not the empty Scorpio 10th. A4 is Pisces, the Moon’s sign. The public face of the home is the Moon-Rahu sign. By cusp, Mars occupies the 4th, so the private house and its public image are not the same planet.

Argala is intervention. On Aquarius, Moon and Rahu in the 2nd intervene. Mars and Venus are the obstructing argala and do not erase that pair. The body is intervened on by the 2nd-house pair. On Libra, the yogakaraka’s sign, primary argala is empty and the whole Virgo cluster sits in the obstructing position. Her sign is not fed. It is opposed by the 8th-house group. On Virgo itself, argala is also empty. The crowded 8th does not receive a surviving intervention. Venus and Saturn stand in the obstructing slots.

Chara dasha now is Aries, 19 September 2022 to 19 September 2034, the atmakaraka’s sign. The antardasha from 19 September 2026 to 20 September 2027 is Virgo, the 8th-cluster sign and the A5/A10 sign. The year she is 21 runs the soul-sign period with the 8th-sign sub. Shoola of the same years is also Aries. Shoola is the harder, nine-year sign clock. It is not a second birth time.

Three-pair longevity returns Short. Ayurdaya returns Purnayu with three different year totals. The Short label is not withdrawn.

## Tajika

Tajika is the Persian-Indian system of aspects and solar returns. Nilakantha’s Tajika Nilakanthi is the authority the catalog names. The export’s natal Tajika yogas are five:

- Ithasala, Moon applying to Jupiter. An applying link completes a matter. The Moon is moving toward her dispositor and toward the 2nd lord.
- Ithasala, Sun applying to Saturn. The 7th lord is moving toward the lagna lord.
- Easarpha, Moon separating from Saturn. A separating link is a matter already past or declining. She is leaving the lagna lord.
- Easarpha, Mercury separating from the Sun. The combust pair is opening, not closing. Combustion is still 1.18°.
- Easarpha, Venus separating from Saturn. The yogakaraka is leaving the lagna lord. The western square of 1.19° is the aspect this yoga is describing.

Isharafa and Durpaha are the named pair of Saturn, lagnesha, with Mars, the 10th lord. They are in the D1 yoga list as well. They are Tajika names for that reception, not a third fact.

Pancha-vargiya, all seven Extraordinary: Mercury 77.52, Mars 54.96, Venus 54.51, Moon 42.93, Saturn 39.32, Jupiter 38.25, Sun 21.64. Venus ties Mars because her own-sign kshetra score is 30, while her exaltation score is 2.01. Saturn’s kshetra score is 7.5. On this Tajika axis the lagna lord is mid-pack. On shadbala he is last.

Harsha: Mars 3, Mercury 2, Venus 1 from own varga only, and the others 1 from a single condition. Muntha at birth is the 10th house. In a later year the muntha has moved. It is not still the 10th in 2026.

Sahams are lots, daytime formulae as stored.

- Artha and paradesha fall on the ascendant degree. Livelihood and a stay away from home are on the lagna itself.
- Karma falls in Virgo, on the 8th cluster.
- Vivaha and mrityu both fall in Taurus, the 4th sign. The marriage lot and the death lot share a sign. They do not share a degree. Vivaha is 2.73°. Mrityu is 23.62°.
- Vidya, matri, and kali fall in Cancer, Saturn’s sign.
- Putra, punya, and vanik fall in Leo, the empty 7th.
- Jivana falls in Scorpio, the empty 10th.
- Yashas falls in Pisces, the Moon-Rahu sign.
- Pitri and roga fall in Sagittarius, the arudha-lagna sign.

The 2026 varsha pravesha is 20 September 2026, 02:10 IST. Year lord Mars, because he is muntha lord and tri-rashi lord. That is one annual chart. It is not a rewrite of the birth.

## Krishnamurti

KP does not read a house by its rashi lord alone. The cusp’s star lord, sub lord, and sub-sub lord decide, and the sub lord is the last practical decider. The ayanamsa is KP New, 23.846662°. These cusps are not the True Lahiri cusps.

- 1st cusp: Dhanishta, star Mars, sub Mercury, sub-sub Saturn. The lagna’s decision planet is Mercury, who is exalted, combust, and in the 8th. Under him, Saturn is the sub-sub, the weak lagna lord.
- 7th cusp: Magha, star Ketu, sub Venus, sub-sub Rahu. The marriage cusp is decided by Venus under Ketu’s star. The relationship file marks the promise true on that basis. Significators at the first level are Mars, Mercury, Moon, Rahu, and the Sun. The promise and Duskrti are again the same chart: Venus decides the cusp, the Sun is a significator and sits in the 8th.
- 4th cusp: Rohini, sub Mars. The sub agrees with Mars entering the 4th bhava. Home, in KP, is decided by the atmakaraka.
- 10th cusp: Anuradha, star Saturn, sub Moon. No occupant-level significator. The third level is Jupiter. The fourth is Mars. Career is the Moon’s sub under Saturn’s star, with Jupiter and Mars behind it, and an empty 10th.
- 8th cusp: Hasta, sub Moon, sub-sub Jupiter. The longevity cusp is decided by the Moon, who is strong, with Rahu, and a maraka occupant in the rashi.

The ten horary-seed files are question charts. They are not this birth.

## Lal Kitab

Houses in this system match the rashi, not the bhava. The chart is not blind. Dharmi-teva is false.

Sleeping planets are the Moon and Rahu. Sleeping houses are the empty ones: 1, 4, 5, 7, 10, 11. The book’s rule, as the export states it, is that a sleeping planet gives no result until it is awakened, and a sleeping house holds no destiny until it is activated. The kendras other than the 10th’s opposite, and the 5th and the 11th, are asleep because nobody sits there. The houses that are awake are the occupied ones: 2, 3, 6, 8, 9.

Two artificial planets are manufactured in the 8th. Sun with Jupiter produces an artificial Moon. Sun with Mercury produces an artificial Mars. The Virgo conjunction, in this book, creates a second Moon and a second Mars. The real Moon is asleep with Rahu. An artificial Moon is awake in the 8th because Sun and Jupiter share that house by rashi. By bhava, Jupiter has left, so the artificial Moon is a rashi statement.

Debts on whole-sign houses: Pitra Rin remains, because Rahu is in the 2nd and Venus is in the 9th. Stri Rin is added, because the Moon and Rahu are in the 2nd. Ajanma Rin was the sign counted from Aries, which treated Pisces as house 12, and it drops. The stored debt file still lists Pitra Rin and Ajanma Rin. The natal Pitra Dosha flag is clear. A dosha test and a Lal Kitab debt are different instruments.

The 35-year cycle now running is Saturn, ages 20 to 26. The cycle lord is the lagna lord in the 6th. About 4.89 years of that block remained at the export.

## Nadi

The nadi report treats 1-5-9 and 1-7 as if they were conjunctions. Under that rule the named combinations are:

- Mars opposite Venus: passion and the intensity of a bond. This is the mutual graha drishti already measured.
- Sun trine Jupiter: Jeevatma. They also share Virgo, so the trine label and the conjunction are one fact.
- Moon opposite Jupiter: Gajakesari, the report’s wealth-and-wisdom name.
- Rahu opposite Jupiter: Guru-Chandala, the report’s name for a wisdom that does not stay orthodox. Rahu is with the Moon, so Gajakesari and Guru-Chandala are one axis.

Kaushika: planets in the 12th from a karaka show the area that needs a pacification. The 12th from Venus is the entire Virgo cluster. From the yogakaraka, the place that needs shanti is the 7th lord, the combust exalted 8th lord, the 2nd lord, and Ketu.

Agastya, as this export uses him, ranks the sub-lord above the star lord. The Moon’s star lord is Mercury and her sub-lord is the Sun, so the order is Sun, then Mercury, then the Moon. That matches the KP Moon sub.

Dhruva stores no fixed-star conjunctions. The file `Bhrigu_Nandi_Nadi.json` is a transit snapshot at generation time. It is not a birth yoga.

D150 of this slice is the amsha Sangara, Aquarius. D300 is Sagittarius. Those names belong to this second.

## Dashas, as the lords’ own sentences in time

Vimshottari from Revati. Balance at birth, Mercury 10 years 4 months 26 days.

A dasha gives the results of that planet’s houses, its occupancy, and its strength. Phaladeepika 20: the dasha of the 9th lord, when the planet can work, brings prosperity, deeds, and the company of one’s people. The dasha of a weak 9th lord brings trouble to the elders and a loss of standing. The dasha of the 8th lord, when weak, is the chapter’s misery-and-ending period. Venus is the 9th lord and she is strong, so the first sentence is hers. She is also badhakesh, so the obstruction rule runs in the same twenty years. Mercury is the 8th lord, exalted and combust and just under his floor, so his childhood dasha is the Sarala planet and the burnt planet together.

| Mahadasha | Ages | The sentence that lord carries |
| --- | --- | --- |
| Mercury, to 16 Feb 2016 | birth to 10 | Exalted combust 5th-and-8th lord in the 8th. Dispositor of the chart. Cheshta almost nil |
| Ketu, to 16 Feb 2023 | 10 to 17 | Node in the 8th cluster. Exalted in the D10 10th |
| Venus, to 16 Feb 2043 | 17 to 37 | Own 9th, yogakaraka, badhakesh, vimshopaka leader, high kashta, separating from Saturn |
| Sun, to 16 Feb 2049 | 37 to 43 | 7th lord in the 8th. Darakaraka. Kashta 0. Just under the floor |
| Moon, to 16 Feb 2059 | 43 to 53 | Strongest graha, maraka occupant, with Rahu |
| Mars, to 16 Feb 2066 | 53 to 60 | Atmakaraka, own 3rd, 10th lord, Brahma |
| Rahu, to 16 Feb 2084 | 60 to 78 | With the Moon in the 2nd |
| Jupiter, to 16 Feb 2100 | 78 to 94 | 2nd and 11th lord, Rudra, vargottama, weakest ishta. The death file’s scored windows sit inside this dasha |
| Saturn, to 16 Feb 2119 | 94 to 113 | Lagna lord, weakest shadbala, in the 6th, enlisted maraka |

On 29 October 2026 the stack is Venus–Sun–Jupiter–Saturn. Sun antardasha is 15 June 2026 to 15 June 2027. Jupiter pratyantar is 18 October 2026 to 6 December 2026. The Saturn sookshma ends 1 November 2026.

Read as lords, not as a mood: the mahadasha is the 9th-lord yogakaraka who is also the obstructor. The antardasha is the 7th lord in the 8th, the darakaraka. The pratyantar is Rudra, the 2nd lord. The sookshma is the weak lagna lord. The same months are chara Aries with Virgo sub, and shoola Aries, and Lal Kitab’s Saturn cycle, and Yogini Pingala through 23 May 2027.

The longevity figures are not reconciled by picking the dasha. The strength rule selects Nisargayu, 77.55 years, a span to 8 April 2083 and not a death date. Pindayu 85.81 and Amsayu 119.16 stay unselected. Jaimini’s class is Short and is not averaged with that span. The stored death file’s average 94.18 and its October 2096 window were computed before the selector was corrected. Satyacharya’s 652.51 is gross years before reduction, not an age. Phaladeepika’s “Sun in the 8th is not long-lived” is one verse. It does not erase Amsayu, and Amsayu does not erase the verse.

## Ashtakavarga

Phaladeepika 24.37, quoting the Horasara rule: 30 or more benefic dots, the sign gives good. From 25 up to 30, middling. Below 25, sorrow. Phaladeepika 23.20 uses 28 as the line above which a transit over that sign is auspicious. Both lines are in Mantresvara. They are not the same cut.

| House | Sign | Bindus | 24.37 band | 23.20 transit line |
| --- | --- | --- | --- | --- |
| 1 | Aquarius | 34 | benefic | above 28 |
| 2 | Pisces | 22 | sorrow | below |
| 3 | Aries | 29 | middling | above |
| 4 | Taurus | 34 | benefic | above |
| 5 | Gemini | 27 | middling | below |
| 6 | Cancer | 39 | benefic | above |
| 7 | Leo | 27 | middling | below |
| 8 | Virgo | 22 | sorrow | below |
| 9 | Libra | 19 | sorrow | below |
| 10 | Scorpio | 28 | middling | on the line |
| 11 | Sagittarius | 27 | middling | below |
| 12 | Capricorn | 31 | benefic | above |

The 6th is the fullest sign and holds the weakest graha. The 9th is the emptiest sign and holds the yogakaraka. The 8th, with four bodies by sign, has 22. High bindus and crowded grahas are not the same houses.

Sloka 38 of that chapter is a wealth test: 11th more than 10th, 12th less than 11th, and lagna more than 12th. Here the 11th has 27 and the 10th has 28. The 12th has 31 and the 11th has 27. The lagna has 34 and the 12th has 31. Only the third comparison passes. The wealth yoga of that sloka is not formed.

The total is 339 against the classical 337. The figures are used as stored.

Bhinnashtakavarga lows that change a reading: the Moon has 0 in Libra, so her own ashtakavarga gives nothing to Venus’s sign. Mars has 1 in Virgo. Saturn has 1 in Libra. Venus has 3 in Virgo. Jupiter’s shodhya pinda is 163, the highest. Venus’s is 65, the lowest. She leads vimshopaka and she is last in the reduction-pinda.

## Shadbala, in one paragraph of meaning

The required floors are the Parashari minima the export uses: Sun 6.5, Moon 6, Mars 5, Mercury 7, Jupiter 6.5, Venus 5.5, Saturn 5, in rupas. A planet under its floor does not fully carry the houses it rules. Saturn under 5 fails the lagna and the 12th. Jupiter under 6.5 fails the 2nd and the 11th. The Sun just under 6.5 fails the 7th only narrowly. Mercury just under 7 fails the 5th and the 8th only narrowly, while his sthana bala is the largest in the chart. The Moon, Venus, and Mars clear their floors. Venus’s failure is directional, not total: dig bala 5.5, because Venus wants the 4th and sits in the 9th. Mars’s failure is the same kind: dig bala 1.1, because Mars wants the 10th and sits in the 3rd, or the 4th by cusp.

Ishta and kashta are not shadbala. The Moon’s ishta is 49.8. Jupiter’s kashta is 40.6 and his ishta is 4.2. Venus’s kashta is 35.3 with a high total. A strong planet can still be a kashta planet. That is Venus.

## Satyacharya and Bhrigu

The birth-star method compares the Moon’s shadbala with the lagna lord’s. The Moon wins, 509 against 231. The seed is Revati pada 2, lord Mercury. The Satyacharya seed and the Vimshottari seed are the same star.

Gross years are longitude in minutes, divided by 200, then multiplied. Mercury ×3 because exalted, Venus ×2 because own, Jupiter ×2 because vargottama, Mars ×2 because own. Mars is still the smallest gross figure because Aries 28° is a small minute-count from 0° Aries. The sum 652.51 includes the ascendant and is taken before harana. It is not an age at death. Pindayu ranks the planets in the opposite order: the Moon contributes the most years there, and Mercury the fewest.

Bhrigu bindu is 351.20°, inside the Moon-Rahu conjunction in Pisces. The sensitive midpoint the file stores is on the Moon’s sign, not on the lagna. The annual house at age 21 is Scorpio, house 10, cycle 2. The year-house is the empty 10th, whose lord is Mars and whose arudha is Virgo.

## Chakras

Sudarshana repeats the rashi from the lagna, the Moon chart from Pisces, and the Sun chart from Virgo. From the Moon, the Virgo cluster is in the 7th. From the Sun, it is on the lagna. From the rashi lagna, it is in the 8th. Three starting points, one cluster.

Tripataki vedha on the lagna is the Sun, Mercury, and Jupiter. The 8th-house group strikes the ascendant in this chakra. Parashari graha drishti from those planets does not. Vedha on the Moon is Ketu.

Sarvatobhadra: Mars’s backward vedha from Krittika is Dhanishta, the rising star. Jupiter in Chitra and the Moon in Revati exchange across-vedha.

## What must not be read as a birth result

The samudrika file scores harmony at 90 percent from exact classical body-ideals, with an empty correlation list. Lion gait, golden complexion, and a deep voice are that ideal sheet. They were not measured.

Svara and panchapakshi in the biological-rhythm file are the breath and the bird of a query minute.

Katapayadi in the export encodes the string “Veda,” final number 84. It is not the name Chandni Kerai. Her name numbers are the natal file’s: Chaldean 8, Pythagorean 7, radical 1, destiny 8. The same file lists 8 among difficult numbers and lists 8 among the lagna’s lucky numbers. Both are printed. Destiny 8 is not erased by the difficult-number list.

Blue sapphire is the life stone in the favourable-points block and is refused by the gemology file, because Saturn is in the 6th and aspected by Mars. The decode of that refusal is the 6th-house Saturn already given. The substitutes the gem file allows are amethyst, iolite, blue tourmaline, and lapis. The one stone it calls auspicious is diamond or white sapphire, for Venus. Emerald is favourable for Mercury in one block and destructive in the gemology file, because Mercury is exalted, combust, and in the 8th. Hemadri’s house numbers do not match this chart. Its shadbala thresholds do.

Prashna, the KP horary seeds, sakuna, mundane samhita, the 2026 festival files, and vastu plot mathematics are not this nativity.

## The sentences that survive the decode

The lagna is an empty Aquarius whose lord is a weak Saturn in the 6th. Phaladeepika’s Saturn-in-the-6th verse is wealth together with being subdued by enemies, stubbornness, and self-respect. Vimala says the 12th lord in the 6th reverses loss. The 1st house is damaged by its lord’s placement and is rank 11 in bhava bala. Moon and Rahu are the argala that survives on it. Mars’s hind vedha falls on its star.

The Moon is the rashi power, in the maraka 2nd by sign and the 3rd by cusp, in Revati with Rahu, in compound enmity with the dispositor of her sign. She is ordinary across the sixteen vargas.

Venus in her own 9th is the verse that promises wife, friends, children, and favor, and she is the badhakesh of a fixed lagna, sitting in a sign of 19 bindus, with almost no dig bala and a high kashta. Her D60 deity in the export is Mrityu. Her stone is the one the gem file allows.

Mercury is the dispositor, the burnt exaltation, the 5th-and-8th lord in the 8th, the leader of Tajika pancha-vargiya and of the Parashara rays, and the smallest Pindayu contributor.

Jupiter is vargottama and Rudra. By sign he makes the Daridra yogas. By cusp he joins Venus. The nadi names on that geometry are Jeevatma, Gajakesari, and Guru-Chandala.

Mars is the soul significator, the 10th lord, and the planet in the 4th by cusp. The royal yoga of Phaladeepika 7.6 is not formed. The mutual aspect of the 9th and 10th lords is formed.

The 8th sign holds the 7th lord, the exalted 8th lord, Ketu, and Jupiter by sign, and it is the 12th from Venus. A10 and A5 are that sign. Karma saham is that sign. The chara antardasha of this year is that sign.

The marriage texts agree that a union is promised, that the 7th cusp sub is Venus under Ketu’s star, and that the 7th lord is in the 8th. They do not give a date, a name, or a count of children.

The longevity texts do not agree. The Sun-in-the-8th verse, Pindayu 85.81, Amsayu 119.16, the selected span Nisargayu 77.55, and Jaimini’s Short all remain. The autumn 2096 window is the old averaged file, not the selected span. None of them is a single age or a death date.
