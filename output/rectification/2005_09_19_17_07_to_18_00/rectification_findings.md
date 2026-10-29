# Birth-time rectification, 19 September 2005, Bhuj

Computed with this repository's True Citra ayanamsa (`TRUE_LAHIRI`, Spica at 180° on the true equinox of date) and the JPL Moshier ephemeris. Longitudes in the snapshots are unrounded. `config.py` was not modified. No earlier rectification case was read.

Place used: 23.25° N, 69.67° E, `Asia/Kolkata`. Altitude 110 m is the repository's Bhuj station height; the brief did not give one. The repository's stored Bhuj longitude is 69.666667°. The 0.003333° difference is about 0.8 seconds of ascendant time, smaller than the neighborhoods below.

Sampling: every whole minute from 17:00:00 through 18:00:00 IST, then every second inside each minute whose chart state changed. 61 minute rows, 96 second-level transitions, 23 of them in D1, D9, D10, D24, the karakas, or the arudhas. Snapshots are in `full_chart_snapshots/`.

## What does not move

From 17:00 to 18:00 no planet changes sign, nakshatra, pada, dignity, conjunction, or graha drishti. Both chara-karaka schemes stay fixed. Karakamsha stays Sagittarius. These facts cannot choose a minute.

Positions near 17:07 IST:

| Body | Longitude | Sign | Dignity | Nakshatra | Pada |
|---|---:|---|---|---|---|
| Sun | 152.709° | Virgo 2.71° | Friend | Uttara Phalguni | 2 |
| Moon | 351.795° | Pisces 21.80° | Friend | Revati | 2 |
| Mars | 28.341° | Aries 28.34° | Own | Krittika | 1 |
| Mercury | 153.886° | Virgo 3.89° | Exalted | Uttara Phalguni | 3 |
| Jupiter | 178.242° | Virgo 28.24° | Neutral | Chitra | 2 |
| Venus | 195.091° | Libra 15.09° | Own | Swati | 3 |
| Saturn | 103.909° | Cancer 13.91° | Neutral | Pushya | 4 |
| Rahu | 350.557° | Pisces 20.56° | Neutral, retrograde | Revati | 2 |
| Ketu | 170.557° | Virgo 20.56° | Neutral, retrograde | Hasta | 4 |

Same-sign groups: Moon with Rahu in Pisces; Sun, exalted Mercury, Jupiter, and Ketu in Virgo. Venus is alone in Libra. Mars is alone in Aries. Saturn is alone in Cancer.

Graha drishti of the seven planets, nodes not aspecting: Jupiter and the Moon exchange a full aspect between Virgo and Pisces, so the Moon also aspects the Sun and Mercury. Mars and Venus exchange a full aspect between Aries and Libra. Saturn aspects the Virgo group by his third-house aspect and Mars by his tenth. Mercury aspects the Moon.

Seven karakas: Atmakaraka Mars, Amatyakaraka Jupiter, Bhratrikaraka Moon, Matrikaraka Venus, Putrakaraka Saturn, Gnatikaraka Mercury, Darakaraka Sun. Eight karakas keep that order, name Saturn as Pitrikaraka, and name Rahu as Putrakaraka. Karakamsha and Swamsha are both the navamsha sign of Mars, Sagittarius. Navamsha lagna is recorded separately and is not called Swamsha. From Sagittarius, Jupiter falls in the 10th, the Moon with the Sun and Rahu in the 2nd, Venus with Mercury in the 3rd, and Saturn in the 12th. That soul chart fits trained work, conditional sweet speech, and private duty, and it is true for the whole hour.

Arudha uses the repository's single sign lord. Saturn is the lord of Aquarius; Rahu is not the co-lord in this run. Scorpio uses Mars, not Ketu.

## The one rashi boundary

The ascendant enters Aquarius at 17:06:09 IST, at 0.0049° Aquarius, Dhanishta pada 3. The previous second is still Capricorn. Ayanamsa at the start of the hour is 23.919966°.

17:00:00 is Capricorn 28.1324°, Dhanishta pada 2. The stated primary window, 17:07–18:00, is entirely Aquarius. At 17:07:00 the ascendant is Aquarius 0.2651°. At 18:00:00 it is Aquarius 17.0757°, Shatabhisha pada 4.

Houses before 17:06:09, Capricorn lagna:

- 4th Aries holds Mars in his own sign. The 4th lord is in the 4th.
- 7th Cancer holds Saturn, the lagna lord.
- 9th Virgo holds the Sun, exalted Mercury, Jupiter, and Ketu. Mercury is the 6th and 9th lord.
- 10th Libra holds Venus in her own sign. Venus is the 5th and 10th lord.
- 3rd Pisces holds the Moon and Rahu.
- The 2nd and the 6th are empty.

Houses from 17:06:09 onward, Aquarius lagna. These houses do not change again before 18:00:

- Lagna lord Saturn occupies the 6th in Cancer.
- The 2nd, Pisces, holds the Moon and Rahu. Jupiter, the 2nd lord, is in the 8th.
- The 3rd, Aries, holds Mars in his own sign. Mars is the 3rd and 10th lord.
- The 4th is Taurus and is empty. Venus, the 4th and 9th lord, occupies the 9th in her own sign.
- The 5th is Gemini and is empty. Mercury, the 5th and 8th lord, is exalted in the 8th.
- The 8th, Virgo, holds the Sun, exalted Mercury, Jupiter, and Ketu.
- The 9th, Libra, holds Venus in her own sign.
- The 10th, Scorpio, is empty.
- The 12th lord Saturn occupies the 6th.

## Claim traces

Rules used are ordinary Parashari house meanings and the usual varga assignments already implemented here: D9 for the inner chart, D10 for the profession, D24 for learning, D3 for initiative and speech, D4 and D16 for home and comfort, D12 for family, D20 for worship, D27 and D30 for the finer temperament. Nursing is not a verse. It is read as service (6th), institutions and beds (12th), care (Moon), and trained skill (Mercury). Commerce schooling is read as Mercury and the 2nd. These mappings are interpretive. D60 is computed and is not allowed to outvote D1, D9, D10, and D24.

### Capricorn, 17:00:00–17:06:08, is the worse life

Verified placement: Mars in his own sign in the 4th. Rule: the 4th is home, comfort, and the places a person wants around her. Expected theme: a heated, restless, martial home. Biography: she wants a lake, a garden, mountains, moonlight, and quiet. Correspondence: poor. Own-sign Mars strengthens the house and also fills it with heat.

Verified placement: the Moon and Rahu in the 3rd, the 2nd empty, its lord Saturn in the 7th. Rule: the 2nd is the mouth and family speech. Expected theme: slower, drier speech, with the lunar contact spent on courage and siblings rather than the voice. Biography: sweet speech, and talkative once she is comfortable. Correspondence: weak.

Verified placement: Venus in her own sign in the 10th, and the 6th lord Mercury exalted in the 9th. Rule: the 10th is the profession and the 6th is service. Expected theme: a Venus profession, with service lifted into dharma or teaching rather than kept at the bedside. Biography: commerce schooling, then a nursing diploma. Correspondence: Venus in the 10th is a real care-profession argument, and it is the best point in favor of Capricorn. The empty 6th and the lagna lord in the 7th do not describe institutional service as directly.

Verified placement: Ketu with Jupiter in the 9th. Rule: the 9th is dharma. Expected theme: a strong and partly renunciate faith. Biography: spiritual, and not extreme. Correspondence: too sharp. Jupiter and exalted Mercury keep it learned, but Ketu in the 9th is the ascetic edge the biography does not claim.

Physical traits do not save this lagna. Both Saturn lagnas can be slender. Venus in her own sign and the Moon in Pisces, which do not depend on the lagna sign, already explain long dark hair, a soft oval face, full lips, and large dark eyes. No measured height was available, so a "petite" reading cannot outweigh the house contradictions.

### Aquarius from 17:06:09 is the working lagna

Verified placement: Saturn, lord of the lagna, in the 6th, and the 12th lord also Saturn in the 6th. Rule: the 6th is employment and illness; the 12th is hospitals, beds, and seclusion. Expected theme: work under an institution, and a body that meets illness. Biography: GNM nursing, and she gets cold and ill quickly. Correspondence: good, and stable until 18:00.

Verified placement: the Moon and Rahu in the 2nd, Mars in his own sign in the 3rd, Venus in her own sign in the 9th. Rule: the 2nd is speech, the 3rd is reaction, the 9th is dharma. Expected theme: soft speech that is not plain, a quick flare, and a pleasant rather than severe faith. Biography: sweet speech, talkative only when the company feels right, quick anger, then chill again, and a noticeable but not ascetic dharma. Correspondence: good. Rahu with the Moon is the condition on the sweetness. Mars in the 3rd is the flare. Venus in the 9th keeps the faith relational. Jupiter in the 8th is the private, clinical side of belief, not a pulpit.

Verified placement: empty Taurus 4th, its lord Venus strong in the 9th; exalted Mercury in the 8th with Jupiter. Rule: the 4th is the desired surroundings; the 8th is crisis, other people's bodies, and hidden skill. Expected theme: peace and fertile ground as an ideal, and trained skill used in clinical situations. Biography: commerce study, then nursing, and a love of gardens, water, and quiet. Correspondence: good for the vocation and for the wish. It does not prove that she lives in that landscape.

Counter-evidence that stays: the 10th is empty Scorpio, so the profession is not a planet sitting in the 10th. It is Mars, lord of the 10th, in the 3rd, plus the 6th and 8th. That is hands-on and clinical, not a soft Venus career. Capricorn's Venus-in-the-10th is the stronger single "pleasant profession" placement. Aquarius is preferred because the rest of the life, service, speech, home, and the degree of her dharma, agrees with it, and because 17:07 is already on this side of the boundary.

Even teeth and a clean dental arch were weighed against Rahu in the 2nd. The Moon in the 2nd supports a pleasant mouth. Rahu there can mark speech or the mouth, and the photographs do not show an irregular tooth line. That is a counter, not a rejection: Rahu does not by itself spoil the teeth, and the 2nd lord Jupiter sits with exalted Mercury. Tattoos, the nostril ring, bindi, mehndi, glasses, the earbud, and the clothes are adornment or styling. They were not used. Hair length, darkness, and the soft wave are stable and come from Venus and the Moon, which do not change in this hour.

Jaimini does not split the Aquarius hour. From 17:06:09 the arudha lagna is Sagittarius, darapada is Libra, and the upapada is Libra. No marriage or public-image event was supplied, so darapada and upapada are recorded and not scored.

## Where D9, D10, and D24 still agree

Inside Aquarius, planet signs in D9, D10, and D24 never change. Only the varga lagna, and therefore the whole-sign houses, change. D24 moves about every four minutes, D10 about every ten, D9 about every eleven. The neighborhoods below are the stretches where all three tell the same life at once. Shorter than about two minutes is noted and not treated as a rectified time.

### 17:10:13–17:14:16 IST

Ascendant about 1.25° to 2.50° Aquarius, Dhanishta pada 3.

- D9 Libra. Inner chart is Venusian. The Moon, Sun, and Rahu occupy the 4th: home and peace matter, and Rahu keeps that peace from being simple. Mars is in the 3rd: the quick flare. Jupiter is in the 12th: faith and care stay private, with a hospital shade, and Ketu is not in the 9th.
- D10 Aquarius. Jupiter rises in the career chart. Saturn is in the 6th, Mars in the 12th, the Moon and Mercury in the 5th, Ketu in the 10th. Service, institutions, and a non-glamorous profession.
- D24 Virgo. Mercury is in the 2nd of the learning chart, the Moon in the 4th, Mars and Saturn in the 10th, Jupiter in the 9th. Commerce as a subject, care in the base of learning, and the study turning into hard practical work.

Supporting charts at 17:10:13: D3 Aquarius with Venus rising, which is the sweet-speech chart; D16 Leo with the Moon and Saturn together in the 4th, which joins the wish for lunar comfort to cold. D4 is Aquarius and is not a soft home chart. D12 is Aquarius, workable and not the most nurturing family chart. D20 Sagittarius puts Jupiter in the 3rd, so the worship chart is active rather than renunciate.

A 97-second piece, 17:14:16–17:15:53, keeps D9 Libra and D10 Aquarius while D24 becomes Libra and Mercury rises in the learning chart. Then, until 17:16:57, D10 becomes Pisces and Venus rises in the career chart. Those minutes are vocationally sharper and too short to stand as the birth time.

### 17:49:47–17:53:38 IST

Ascendant about 13.75° to 15.00° Aquarius, Shatabhisha pada 3.

- D9 Aquarius. Venus and Mercury rise together: sweet, skilled, youthful, talkative once engaged. The Moon, Sun, and Rahu are in the 12th: the mind goes toward night, quiet, and withdrawal. Saturn is in the 10th and Ketu in the 6th: duty and service. Jupiter is in the 8th, so the faith is private and clinical rather than displayed.
- D10 Gemini. The Moon and Mercury rise in the career chart and Venus occupies the 10th. This is the clearest "skilled, caring profession" dashamsha in the hour. Mars is in the 8th and Ketu in the 6th.
- D24 Cancer. The Moon is in the 6th of the learning chart, Mercury in the 4th, Mars and Saturn in the 12th. School-level commerce, then training aimed at service and institutions.

Supporting charts at 17:49:47: D12 Cancer, with the Moon in the 5th, Mercury in the 4th, and Jupiter in the 2nd, is the better family chart. D4 Taurus matches gardens, ground, and comfort better than the earlier Aquarius D4. D20 Virgo puts Jupiter and Venus in the 6th: dharma as service, not as asceticism. D3 is Gemini, so speech is mercurial rather than Venus-rising. D16 does not put the Moon in the 4th.

### The stretch that was not chosen

17:22:18–17:25:29 has the best vocational sentence if D9 is ignored: D24 Sagittarius with the Moon rising and Jupiter in the 6th, and D10 Pisces with Venus rising and Jupiter in the 12th. D9 in that stretch is Scorpio, with Saturn rising, Mars in the 2nd, and Ketu in the 9th. That inner chart is harsher and more ascetic than the biography. It is real counter-evidence, so that stretch is not a rectified time.

17:57:29–18:00:00 again has a strong D24 Virgo, but D10 is Cancer with Saturn rising, and the interval sits on the edge of the sampled hour. It is not preferred over the two neighborhoods above.

## Stopping rule

No single second, and no single minute, is justified.

The reported time near 17:00 is still Capricorn and fits the service, the speech, the peaceful surroundings, and the moderate dharma worse than Aquarius. The working range is Aquarius, 17:06:09–18:00:00 IST. Inside it, two neighborhoods survive D9, D10, and D24 together:

- 17:10:13–17:14:16 IST
- 17:49:47–17:53:38 IST

The earlier one is sweeter in D3 and joins the Moon to cold in D16. The later one is stronger for family, for a garden-like D4, for dharma practiced as service, and for the career chart. Photographs, pets, and D60 do not separate them. A dated school start, diploma start, first posting, move, or illness would be the next test. Until then both neighborhoods stay open.
