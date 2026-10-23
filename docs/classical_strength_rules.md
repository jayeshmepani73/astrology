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
