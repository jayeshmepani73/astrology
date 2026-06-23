from enum import Enum, IntEnum


class CalendarType(Enum):
    Amanta = "Amanta"
    Purnimanta = "Purnimanta"


class Vara(IntEnum):
    Sunday = 0
    Monday = 1
    Tuesday = 2
    Wednesday = 3
    Thursday = 4
    Friday = 5
    Saturday = 6

    def get_name(self) -> str:
        return self.name


class Tithi(IntEnum):
    ShuklaPratipada = 1
    ShuklaDwitiya = 2
    ShuklaTritiya = 3
    ShuklaChaturthi = 4
    ShuklaPanchami = 5
    ShuklaShashthi = 6
    ShuklaSaptami = 7
    ShuklaAshtami = 8
    ShuklaNavami = 9
    ShuklaDashami = 10
    ShuklaEkadashi = 11
    ShuklaDwadashi = 12
    ShuklaTrayodashi = 13
    ShuklaChaturdashi = 14
    Purnima = 15
    KrishnaPratipada = 16
    KrishnaDwitiya = 17
    KrishnaTritiya = 18
    KrishnaChaturthi = 19
    KrishnaPanchami = 20
    KrishnaShashthi = 21
    KrishnaSaptami = 22
    KrishnaAshtami = 23
    KrishnaNavami = 24
    KrishnaDashami = 25
    KrishnaEkadashi = 26
    KrishnaDwadashi = 27
    KrishnaTrayodashi = 28
    KrishnaChaturdashi = 29
    Amavasya = 30

    def get_name(self) -> str:
        names = [
            "First Lunar Day of Bright Half",
            "Second Lunar Day of Bright Half",
            "Third Lunar Day of Bright Half",
            "Fourth Lunar Day of Bright Half",
            "Fifth Lunar Day of Bright Half",
            "Sixth Lunar Day of Bright Half",
            "Seventh Lunar Day of Bright Half",
            "Eighth Lunar Day of Bright Half",
            "Ninth Lunar Day of Bright Half",
            "Tenth Lunar Day of Bright Half",
            "Eleventh Lunar Day of Bright Half",
            "Twelfth Lunar Day of Bright Half",
            "Thirteenth Lunar Day of Bright Half",
            "Fourteenth Lunar Day of Bright Half",
            "Full Moon",
            "First Lunar Day of Dark Half",
            "Second Lunar Day of Dark Half",
            "Third Lunar Day of Dark Half",
            "Fourth Lunar Day of Dark Half",
            "Fifth Lunar Day of Dark Half",
            "Sixth Lunar Day of Dark Half",
            "Seventh Lunar Day of Dark Half",
            "Eighth Lunar Day of Dark Half",
            "Ninth Lunar Day of Dark Half",
            "Tenth Lunar Day of Dark Half",
            "Eleventh Lunar Day of Dark Half",
            "Twelfth Lunar Day of Dark Half",
            "Thirteenth Lunar Day of Dark Half",
            "Fourteenth Lunar Day of Dark Half",
            "New Moon",
        ]
        return names[self.value - 1]

    def get_paksha(self) -> "Paksha":
        return Paksha.Shukla if self.value <= 15 else Paksha.Krishna

    def get_normalized_index(self) -> int:
        return self.value if self.value <= 15 else self.value - 15

    @classmethod
    def from_angle(cls, angle: float) -> "Tithi":
        normalized = angle % 360.0
        index = int(normalized // 12.0) + 1
        return cls(index)

    @staticmethod
    def get_fraction_remaining_at_angle(angle: float) -> float:
        normalized = angle % 360.0
        return 1.0 - ((normalized % 12.0) / 12.0)


class Paksha(IntEnum):
    Shukla = 0
    Krishna = 1

    def get_name(self) -> str:
        return "Bright Half (waxing)" if self == Paksha.Shukla else "Dark Half (waning)"

    def get_description(self) -> str:
        return (
            "Waxing moon fortnight (bright half)"
            if self == Paksha.Shukla
            else "Waning moon fortnight (dark half)"
        )


class Nakshatra(IntEnum):
    Ashwini = 0
    Bharani = 1
    Krittika = 2
    Rohini = 3
    Mrigashirsha = 4
    Ardra = 5
    Punarvasu = 6
    Pushya = 7
    Ashlesha = 8
    Magha = 9
    PurvaPhalguni = 10
    UttaraPhalguni = 11
    Hasta = 12
    Chitra = 13
    Swati = 14
    Vishakha = 15
    Anuradha = 16
    Jyeshtha = 17
    Mula = 18
    PurvaAshadha = 19
    UttaraAshadha = 20
    Shravana = 21
    Dhanishta = 22
    Shatabhisha = 23
    PurvaBhadrapada = 24
    UttaraBhadrapada = 25
    Revati = 26

    def get_name(self) -> str:
        names = [
            "Ashwini",
            "Bharani",
            "Krittika",
            "Rohini",
            "Mrigashira",
            "Ardra",
            "Punarvasu",
            "Pushya",
            "Ashlesha",
            "Magha",
            "Purva Phalguni",
            "Uttara Phalguni",
            "Hasta",
            "Chitra",
            "Swati",
            "Vishakha",
            "Anuradha",
            "Jyeshtha",
            "Mula",
            "Purva Ashadha",
            "Uttara Ashadha",
            "Shravana",
            "Dhanishta",
            "Shatabhisha",
            "Purva Bhadrapada",
            "Uttara Bhadrapada",
            "Revati",
        ]
        return names[self.value]

    def get_deity(self) -> str:
        deities = [
            "Ashwini Kumars",
            "Yama",
            "Agni",
            "Brahma",
            "Soma",
            "Rudra",
            "Aditi",
            "Brihaspati",
            "Nagas",
            "Pitris",
            "Bhaga",
            "Aryaman",
            "Savitar",
            "Vishvakarma",
            "Vayu",
            "Indra-Agni",
            "Mitra",
            "Indra",
            "Nirriti",
            "Apas",
            "Vishvadevas",
            "Vishnu",
            "Vasus",
            "Varuna",
            "Aja Ekapada",
            "Ahir Budhnya",
            "Pushan",
        ]
        return deities[self.value]

    def get_symbol(self) -> str:
        symbols = [
            "Horse Head",
            "Yoni",
            "Knife",
            "Cart",
            "Deer Head",
            "Teardrop",
            "Bow",
            "Cow Udder",
            "Serpent",
            "Royal Throne",
            "Bed",
            "Bed",
            "Hand",
            "Pearl",
            "Coral",
            "Triumphal Gateway",
            "Lotus",
            "Earring",
            "Bunch of Roots",
            "Winnowing Basket",
            "Elephant Tusk",
            "Three Footprints",
            "Drum",
            "Thousand Stars",
            "Sword",
            "Back Legs of Bed",
            "Fish",
        ]
        return symbols[self.value]

    def get_ruling_planet(self) -> str:
        # Using Vimshottari order: Ketu, Venus, Sun, Moon, Mars, Rahu, Jupiter, Saturn, Mercury
        planets = [
            "Ketu",
            "Venus",
            "Sun",
            "Moon",
            "Mars",
            "Rahu",
            "Jupiter",
            "Saturn",
            "Mercury",
        ]
        return planets[self.value % 9]

    @classmethod
    def from_longitude(cls, longitude: float) -> "Nakshatra":
        index = int((longitude % 360.0) // (360.0 / 27.0))
        return cls(index)

    @staticmethod
    def get_pada(longitude: float) -> int:
        normalized = longitude % 360.0
        span = 360.0 / 27.0
        progress = normalized % span
        return int(progress // (span / 4.0)) + 1


class Yoga(IntEnum):
    Vishkumbha = 0
    Priti = 1
    Ayushman = 2
    Saubhagya = 3
    Shobhana = 4
    Atiganda = 5
    Sukarma = 6
    Dhriti = 7
    Shula = 8
    Ganda = 9
    Vriddhi = 10
    Dhruva = 11
    Vyaghata = 12
    Harshana = 13
    Vajra = 14
    Siddhi = 15
    Vyatipata = 16
    Variyana = 17
    Parigha = 18
    Shiva = 19
    Siddha = 20
    Sadhya = 21
    Shubha = 22
    Shukla = 23
    Brahma = 24
    Indra = 25
    Vaidhriti = 26

    def get_name(self) -> str:
        return self.name

    @classmethod
    def from_angle(cls, angle: float) -> "Yoga":
        index = int((angle % 360.0) // (360.0 / 27.0))
        return cls(index)


class Karana(IntEnum):
    Bava = 1
    Balava = 2
    Kaulava = 3
    Taitila = 4
    Gara = 5
    Vanija = 6
    Vishti = 7
    Shakuni = 8
    Chatushpada = 9
    Naga = 10
    Kintughna = 11

    def get_name(self) -> str:
        return self.name

    @classmethod
    def from_tithi(cls, tithi_index: int, fraction: float) -> "Karana":
        k_idx = (tithi_index - 1) * 2 + (0 if fraction < 0.5 else 1) + 1

        if k_idx == 1:
            return cls.Kintughna
        if 2 <= k_idx <= 57:
            return cls((k_idx - 2) % 7 + 1)
        if k_idx == 58:
            return cls.Shakuni
        if k_idx == 59:
            return cls.Chatushpada
        return cls.Naga


class Masa(IntEnum):
    Chaitra = 0
    Vaishakha = 1
    Jyeshtha = 2
    Ashadha = 3
    Shravana = 4
    Bhadrapada = 5
    Ashvina = 6
    Kartika = 7
    Margashirsha = 8
    Pausha = 9
    Magha = 10
    Phalguna = 11

    def get_name(self) -> str:
        return self.name


class Ritu(IntEnum):
    Vasanta = 0
    Grishma = 1
    Varsha = 2
    Sharad = 3
    Hemanta = 4
    Shishira = 5

    def get_name(self) -> str:
        return self.name


class Samvatsara(IntEnum):
    Prabhava = 0
    Vibhava = 1
    Shukla = 2
    Pramoda = 3
    Prajapati = 4
    Angirasa = 5
    Srimukha = 6
    Bhava = 7
    Yuva = 8
    Dhata = 9
    Ishvara = 10
    Bahudhanya = 11
    Pramathi = 12
    Vikrama = 13
    Vrisha = 14
    Chitrabhanu = 15
    Svabhanu = 16
    Tarana = 17
    Parthiva = 18
    Vyaya = 19
    Sarvajit = 20
    Sarvadhari = 21
    Virodhi = 22
    Vikriti = 23
    Khara = 24
    Nandana = 25
    Vijaya = 26
    Jaya = 27
    Manmatha = 28
    Durmukhi = 29
    Hevilambi = 30
    Vilambi = 31
    Vikari = 32
    Sharvari = 33
    Plava = 34
    Shubhakritu = 35
    Shobhakritu = 36
    Krodhi = 37
    Vishvavasu = 38
    Parabhava = 39
    Plavanga = 40
    Kilaka = 41
    Saumya = 42
    Sadharana = 43
    Virodhikritu = 44
    Paritapi = 45
    Pramadi = 46
    Ananda = 47
    Rakshasa = 48
    Nala = 49
    Pingala = 50
    Kalayukti = 51
    Siddharthi = 52
    Raudri = 53
    Durmati = 54
    Dundubhi = 55
    Rudhirodgari = 56
    Raktakshi = 57
    Krodhana = 58
    Akshaya = 59

    def get_name(self) -> str:
        return self.name


class Muhurta(IntEnum):
    Rudra = 0
    Ahi = 1
    Mitra = 2
    Pitri = 3
    Vasu = 4
    Udaka = 5
    Vishvedeva = 6
    Vidhatr = 7
    Brahma = 8
    Indra = 9
    Indragni = 10
    Nirriti = 11
    Toyapa = 12
    Aryaman = 13
    Bhaga = 14
    Isha = 15
    Ajapada = 16
    Ahirbudhnya = 17
    Pusha = 18
    Ashvini = 19
    Yama = 20
    Vahni = 21
    Dhatr = 22
    Chandra = 23
    Aditi = 24
    Ijya = 25
    Vishnu = 26
    Arka = 27
    Tvashtr = 28
    Vayu = 29

    def get_name(self) -> str:
        return self.name

    def get_base_quality(self) -> str:
        return self.get_muhurta_base_quality_map()[int(self)]

    def is_base_auspicious(self) -> bool:
        return self.get_base_quality() == "Auspicious"

    @staticmethod
    def get_muhurta_base_quality_map() -> dict:
        return {
            0: "Inauspicious",  # Rudra
            1: "Inauspicious",  # Ahi
            2: "Auspicious",  # Mitra
            3: "Inauspicious",  # Pitri
            4: "Auspicious",  # Vasu
            5: "Auspicious",  # Udaka
            6: "Auspicious",  # Vishvedeva
            7: "Auspicious",  # Vidhatr
            8: "Auspicious",  # Brahma
            9: "Auspicious",  # Indra
            10: "Inauspicious",  # Indragni
            11: "Inauspicious",  # Nirriti
            12: "Auspicious",  # Toyapa
            13: "Auspicious",  # Aryaman
            14: "Inauspicious",  # Bhaga
            15: "Inauspicious",  # Isha
            16: "Inauspicious",  # Ajapada
            17: "Auspicious",  # Ahirbudhnya
            18: "Auspicious",  # Pusha
            19: "Auspicious",  # Ashvini
            20: "Inauspicious",  # Yama
            21: "Inauspicious",  # Vahni
            22: "Auspicious",  # Dhatr
            23: "Auspicious",  # Chandra
            24: "Auspicious",  # Aditi
            25: "Auspicious",  # Ijya
            26: "Auspicious",  # Vishnu
            27: "Auspicious",  # Arka
            28: "Auspicious",  # Tvashtr
            29: "Auspicious",  # Vayu
        }

    @staticmethod
    def get_weekday_dur_muhurta_indexes(vara_index: int) -> list[int]:
        return {
            0: [13],
            1: [11, 8],
            2: [3, 21],
            3: [7],
            4: [11, 5],
            5: [8, 3],
            6: [1, 15],
        }.get(vara_index, [])

    @staticmethod
    def get_day_sequence() -> list["Muhurta"]:
        return [Muhurta(i) for i in range(0, 15)]

    @staticmethod
    def get_night_sequence() -> list["Muhurta"]:
        return [Muhurta(i) for i in range(15, 30)]


class Hora(IntEnum):
    Sun = 0
    Moon = 1
    Mars = 2
    Mercury = 3
    Jupiter = 4
    Venus = 5
    Saturn = 6

    def get_name(self) -> str:
        return self.name

    @staticmethod
    def get_sequence(vara: Vara) -> list["Hora"]:
        order = [
            Hora.Sun,
            Hora.Venus,
            Hora.Mercury,
            Hora.Moon,
            Hora.Saturn,
            Hora.Jupiter,
            Hora.Mars,
        ]
        vara_to_order_start = {0: 0, 1: 3, 2: 6, 3: 2, 4: 5, 5: 1, 6: 4}
        start = vara_to_order_start[int(vara)]
        return [order[(start + i) % 7] for i in range(24)]


class Choghadiya(IntEnum):
    Udveg = 0
    Chal = 1
    Labh = 2
    Amrit = 3
    Kaal = 4
    Shubh = 5
    Rog = 6

    def get_nature(self) -> str:
        nature = [
            "Inauspicious",
            "Neutral",
            "Auspicious",
            "Very Auspicious",
            "Inauspicious",
            "Auspicious",
            "Inauspicious",
        ]
        return nature[self.value]

    def is_auspicious(self) -> bool:
        return self in [Choghadiya.Labh, Choghadiya.Amrit, Choghadiya.Shubh]

    @staticmethod
    def get_day_sequence(vara: Vara) -> list["Choghadiya"]:
        patterns = {
            0: [
                Choghadiya.Udveg,
                Choghadiya.Chal,
                Choghadiya.Labh,
                Choghadiya.Amrit,
                Choghadiya.Kaal,
                Choghadiya.Shubh,
                Choghadiya.Rog,
                Choghadiya.Udveg,
            ],
            1: [
                Choghadiya.Amrit,
                Choghadiya.Kaal,
                Choghadiya.Shubh,
                Choghadiya.Rog,
                Choghadiya.Udveg,
                Choghadiya.Chal,
                Choghadiya.Labh,
                Choghadiya.Amrit,
            ],
            2: [
                Choghadiya.Rog,
                Choghadiya.Udveg,
                Choghadiya.Chal,
                Choghadiya.Labh,
                Choghadiya.Amrit,
                Choghadiya.Kaal,
                Choghadiya.Shubh,
                Choghadiya.Rog,
            ],
            3: [
                Choghadiya.Labh,
                Choghadiya.Amrit,
                Choghadiya.Kaal,
                Choghadiya.Shubh,
                Choghadiya.Rog,
                Choghadiya.Udveg,
                Choghadiya.Chal,
                Choghadiya.Labh,
            ],
            4: [
                Choghadiya.Shubh,
                Choghadiya.Rog,
                Choghadiya.Udveg,
                Choghadiya.Chal,
                Choghadiya.Labh,
                Choghadiya.Amrit,
                Choghadiya.Kaal,
                Choghadiya.Shubh,
            ],
            5: [
                Choghadiya.Chal,
                Choghadiya.Labh,
                Choghadiya.Amrit,
                Choghadiya.Kaal,
                Choghadiya.Shubh,
                Choghadiya.Rog,
                Choghadiya.Udveg,
                Choghadiya.Chal,
            ],
            6: [
                Choghadiya.Kaal,
                Choghadiya.Shubh,
                Choghadiya.Rog,
                Choghadiya.Udveg,
                Choghadiya.Chal,
                Choghadiya.Labh,
                Choghadiya.Amrit,
                Choghadiya.Kaal,
            ],
        }
        return patterns[int(vara)]

    @staticmethod
    def get_night_sequence(vara: Vara) -> list["Choghadiya"]:
        patterns = {
            0: [
                Choghadiya.Shubh,
                Choghadiya.Amrit,
                Choghadiya.Chal,
                Choghadiya.Rog,
                Choghadiya.Kaal,
                Choghadiya.Labh,
                Choghadiya.Udveg,
                Choghadiya.Shubh,
            ],
            1: [
                Choghadiya.Chal,
                Choghadiya.Rog,
                Choghadiya.Kaal,
                Choghadiya.Labh,
                Choghadiya.Udveg,
                Choghadiya.Shubh,
                Choghadiya.Amrit,
                Choghadiya.Chal,
            ],
            2: [
                Choghadiya.Kaal,
                Choghadiya.Labh,
                Choghadiya.Udveg,
                Choghadiya.Shubh,
                Choghadiya.Amrit,
                Choghadiya.Chal,
                Choghadiya.Rog,
                Choghadiya.Kaal,
            ],
            3: [
                Choghadiya.Udveg,
                Choghadiya.Shubh,
                Choghadiya.Amrit,
                Choghadiya.Chal,
                Choghadiya.Rog,
                Choghadiya.Kaal,
                Choghadiya.Labh,
                Choghadiya.Udveg,
            ],
            4: [
                Choghadiya.Amrit,
                Choghadiya.Chal,
                Choghadiya.Rog,
                Choghadiya.Kaal,
                Choghadiya.Labh,
                Choghadiya.Udveg,
                Choghadiya.Shubh,
                Choghadiya.Amrit,
            ],
            5: [
                Choghadiya.Rog,
                Choghadiya.Kaal,
                Choghadiya.Labh,
                Choghadiya.Udveg,
                Choghadiya.Shubh,
                Choghadiya.Amrit,
                Choghadiya.Chal,
                Choghadiya.Rog,
            ],
            6: [
                Choghadiya.Labh,
                Choghadiya.Udveg,
                Choghadiya.Shubh,
                Choghadiya.Amrit,
                Choghadiya.Chal,
                Choghadiya.Rog,
                Choghadiya.Kaal,
                Choghadiya.Labh,
            ],
        }
        return patterns[int(vara)]


class Rasi(IntEnum):
    Aries = 0
    Taurus = 1
    Gemini = 2
    Cancer = 3
    Leo = 4
    Virgo = 5
    Libra = 6
    Scorpio = 7
    Sagittarius = 8
    Capricorn = 9
    Aquarius = 10
    Pisces = 11

    def get_name(self) -> str:
        names = [
            "Aries",
            "Taurus",
            "Gemini",
            "Cancer",
            "Leo",
            "Virgo",
            "Libra",
            "Scorpio",
            "Sagittarius",
            "Capricorn",
            "Aquarius",
            "Pisces",
        ]
        return names[self.value]
