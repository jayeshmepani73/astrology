# Classical rules used for Shadbala and Avastha calculations

Sources:

- BPHS: Brihat Parasara Hora Sastra, vol. 1, tr. R. Santhanam (Ranjan
  Publications), https://archive.org/details/BPHSEnglish
- GBB: B.V. Raman, *Graha and Bhava Balas* (1996),
  https://archive.org/download/1050-jyotish-books-with-siderial-zodiac/Bhava%20and%20Graha%20Balas_B.V.Raman%201996.pdf

## Saptavargaja Bala (`ShadbalaCalculator.saptavargaja_bala`)

BPHS ch.27 v.2-4: "If a planet is in its Moolatrikona Rasi, it gets 45
Virupas, in own Rasi 30 Virupas, extreme friend's Rasi 20 Virupas, friend's
Rasi 15 Virupas, neutral's Rasi 10 Virupas, enemy's Rasi 4 Virupas and in
extreme enemy's Rasi 2 Virupas. Similarly these values occur for the other 6
divisional occupations, viz. Hora, Decanate, Saptamamsa, Navamsa, Dvadasamsa
and Trimsamsa."

These values are the default (`saptavargaja_scheme="BPHS"`).

GBB Art.30 (following Sripati) gives 45 / 30 / 22.5 / 15 / 7.5 / 3.75 /
1.875. These are available with `saptavargaja_scheme="Sripati"`.

- Moolatrikona (45) is given only in the Rasi. GBB Art.30: "45
  Shashtiamsas have to be allotted for a planet only when it is in its
  Moolatrikona Rasi, and not when it occupies any other of the 6 vargas".
  In the other vargas a planet in its Moolatrikona sign is scored as own
  sign, or by its relationship with the sign lord (the Moon in Taurus).
- The compound (Panchadha) relationship with each varga lord is taken from
  the Rasi chart only. BPHS notes to v.2-4: "be seen in the Rasi chart only
  and not in the concerned divisional chart".
- A planet in its debilitation sign in any varga keeps the existing score of
  0 under both scales.

## Drik Bala and Bhava Drishti Bala

`astrology/horoscope/bhava_chalit.py`: `drishti_kendra`, `drishti_value`,
`visesha_drishti_bonus`, `total_drishti`. All arithmetic is exact
(`fractions.Fraction`); values become floats only in the returned results.

- Drishti Kendra (GBB Art.114): "Subtract the longitude of the aspecting
  planet from that of the aspected planet", reduced to 0..360. The angle is
  directional, so the 4th (90) and 10th (270) are different.
- Drishti value (GBB Art.114, BPHS ch.26):

  | DK (deg) | Virupas |
  |---|---|
  | 30-60 | (DK - 30) / 2 |
  | 60-90 | DK - 60 + 15 |
  | 90-120 | (120 - DK) / 2 + 30 |
  | 120-150 | 150 - DK |
  | 150-180 | (DK - 150) x 2 |
  | 180-300 | (300 - DK) / 2 |
  | other | 0 |

- Special aspects (GBB Art.115) are flat additions over the whole range:
  Mars +15 for DK 90-120 and 210-240, Jupiter +30 for 120-150 and 240-270,
  Saturn +45 for 60-90 and 270-300. Each range includes its lower bound and
  excludes its upper bound.
- Planetary Drik Bala, default `drik_bala_method="BPHS"`, BPHS ch.27 v.19:
  "Reduce one fourth of the Drishti, if a planet is aspected by a malefic
  and add a fourth if aspected by a benefic. Super add the entire aspect of
  Mercury and Jupiter". The aspects of Mercury and Jupiter are therefore
  added in full and are not also counted in the quarter sums.
- `drik_bala_method="Raman"`, GBB Art.120: the Drishti Pinda (benefic aspects
  minus malefic aspects, all planets) divided by 4.
- Mercury counts as a benefic when it shares a sign with Jupiter or Venus.
- Bhava Drishti Bala uses the same Drishti Kendra (Bhava Madhya minus the
  planet), curve and special additions, weighted as before (Jupiter and
  Mercury full, others one fourth).
- `calculate_aspect_virupas` keeps its existing limit of 60 Virupas.

## Sayanaadi Avastha (`astrology/strengths/avasthas.py`)

BPHS ch.45 v.30-32 (Santhanam): the planet's Nakshatra number is multiplied
by the planet's number and by the Navamsa it occupies; to this are added the
Moon's Nakshatra number, the Ghatis elapsed at birth and the Lagna sign
number. The sum is divided by 12 and the remainder gives the Avastha,
counted from Sayana.

| Term | Value |
|---|---|
| S | Nakshatra number of the planet, 1-27 (not the pada) |
| P | Planet number, Sun 1 ... Saturn 7 |
| N | Navamsa within the sign, 1-9 |
| A | Moon's Nakshatra number, 1-27 |
| G | Ghatis since sunrise, a part-Ghati counted whole |
| R | Lagna sign number, 1-12 |

- Worked example (Santhanam, notes to v.30-37): Sun in Krittika (3),
  planet number 1, 3rd Navamsa, Moon in Krittika (3), 30 Ghatis 33 Vighatis
  taken as 31, Scorpio Lagna (8). 3 x 1 x 3 + 3 + 31 + 8 = 51, remainder 3:
  Netrapani. This is checked in `tests/test_sayanaadi_classical.py`.
- A remainder of 0 is taken as the 12th state, Nidra. This is an
  interpretation; the text does not address an exact multiple of 12.
- A birth before sunrise is counted from the previous sunrise.
- Rahu and Ketu are not computed.
- The Drishti / Cheshta / Vicheshta sub-state depends on the name-syllable
  (Anka) table, which is not legible in the available copies. That step is
  unchanged.
