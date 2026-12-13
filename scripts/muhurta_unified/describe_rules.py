"""Plain words for supplement clauses and caller facts (UI and doc text only).

``describe(ast)`` turns a clause condition into a short sentence; the
``FIELDS`` table gives every caller-declared fact a label, a kind (``bool``,
``choice``, ``int``, ``date``) and option labels, so screens and the doc never
show raw field ids.  Nothing here changes how a clause is evaluated.
"""

from __future__ import annotations

import re
from fractions import Fraction

from compile_unified import FLAG_TEXT, PRETTY, SPLIT, _ord
from compile_unified import describe as uc_describe

NAKS = [
    "Ashvini", "Bharani", "Krittika", "Rohini", "Mrigashira", "Ardra", "Punarvasu",
    "Pushya", "Ashlesha", "Magha", "PurvaPhalguni", "UttaraPhalguni", "Hasta",
    "Chitra", "Swati", "Vishakha", "Anuradha", "Jyeshtha", "Mula", "PurvaAshadha",
    "UttaraAshadha", "Shravana", "Dhanishtha", "Shatabhisha", "PurvaBhadrapada",
    "UttaraBhadrapada", "Revati",
]  # fmt: skip
SIGNS = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra", "Scorpio",
    "Sagittarius", "Capricorn", "Aquarius", "Pisces",
]  # fmt: skip
MASAS = [
    "Chaitra", "Vaishakha", "Jyeshtha", "Ashadha", "Shravana", "Bhadrapada",
    "Ashvina", "Kartika", "Margashirsha", "Pausha", "Magha", "Phalguna",
]  # fmt: skip


def _b(label, group, q=None):
    return {"label": label, "kind": "bool", "group": group, "question": q or label}


def _c(label, group, options):
    return {"label": label, "kind": "choice", "group": group, "options": options}


def _i(label, group, lo=1, hi=30):
    return {"label": label, "kind": "int", "group": group, "min": lo, "max": hi}


def _d(label, group):
    return {"label": label, "kind": "date", "group": group}


# group order on screen
GROUPS = {
    "person": "The person",
    "family": "Family and household",
    "dates": "Dates of earlier events",
    "occasion": "The occasion",
    "day": "Facts about the day",
    "planets": "Planets (from your almanac)",
}

FIELDS = {
    # the person
    "performer.varna": _c(
        "Varna of the person performing the rite",
        "person",
        {
            "brahmana": "Brahmana",
            "kshatriya": "Kshatriya",
            "vaishya": "Vaishya",
            "shudra": "Shudra",
            "rathakara": "Rathakara",
        },
    ),
    "performer.veda": _c(
        "Veda (shakha) of the family",
        "person",
        {
            "rig": "Rigveda",
            "yajur": "Yajurveda",
            "sama": "Samaveda",
            "atharva": "Atharvaveda",
        },
    ),
    "subject.sex": _c("The child is", "person", {"male": "a boy", "female": "a girl"}),
    "subject.is_first_born": _b("The person is the first-born child", "person"),
    "subject.year_ordinal_from_birth": _i(
        "Year of life of the person, from birth", "person", 1, 30
    ),
    "subject.year_ordinal_from_conception": _i(
        "Year of life of the person, from conception", "person", 1, 30
    ),
    "girl.year_ordinal_from_birth": _i(
        "Year of life of the bride, from birth", "person", 1, 30
    ),
    "groom.year_ordinal_from_birth": _i(
        "Year of life of the groom, from birth", "person", 1, 40
    ),
    "bride.is_eldest": _b("The bride is the eldest child", "person"),
    "groom.is_eldest": _b("The groom is the eldest child", "person"),
    "girl.pre_puberty": _b("The bride has not reached puberty", "person"),
    "girl.near_puberty": _b("The bride is close to puberty", "person"),
    "girl.post_puberty": _b("The bride has reached puberty", "person"),
    "student.veda_study_finished": _b("The student has finished Veda study", "person"),
    "child.teeth_appeared": _b("The child's teeth have appeared", "person"),
    "am": _i("Age of the child in months", "person", 1, 36),
    "amo": _i("Age of the child in months (odd count)", "person", 1, 36),
    "ams": _i("Age of the child in months (solar)", "person", 1, 36),
    "child.day_of_month_ordinal": _i("Day of the child's month", "person", 1, 30),
    "child.fortnight_ordinal": _i("Fortnight of the child's life", "person", 1, 30),
    "janma.nakshatra": _c(
        "Birth nakshatra", "person", {n: SPLIT.get(n, n) for n in NAKS}
    ),
    "janma.moon_sign": _c("Birth Moon sign (rashi)", "person", {s: s for s in SIGNS}),
    "janma.tithi_number": _c(
        "Birth tithi",
        "person",
        {
            str(i): ("Shukla " if i <= 15 else "Krishna ") + str((i - 1) % 15 + 1)
            for i in range(1, 31)
        },
    ),
    "janma.masa": _c("Birth month (lunar)", "person", {m: m for m in MASAS}),
    "janma.is_birthday": _b("The day is the person's birthday", "person"),
    # pregnancy and the family
    "pm": _i("Month of pregnancy", "family", 1, 10),
    "pmc": _i("Month of pregnancy (from conception)", "family", 1, 10),
    "pmo": _i("Month of pregnancy (odd count)", "family", 1, 10),
    "pms": _i("Month of pregnancy (solar)", "family", 1, 10),
    "first": _b("This is the first pregnancy", "family"),
    "pregnancy.is_first": _b("This is the first pregnancy", "family"),
    "pregnancy.known": _b("The pregnancy is known", "family"),
    "pregnancy.quickened": _b("The child has quickened (moved)", "family"),
    "pregnancy.quickening_occurred": _b("The child has quickened (moved)", "family"),
    "pregnancy.delivered": _b("The child has been born", "family"),
    "mother.is_pregnant": _b("The mother is pregnant", "family"),
    "mother.pregnancy_month": _i("The mother's month of pregnancy", "family", 1, 10),
    "mother.is_menstruating": _b("The mother is menstruating", "family"),
    "performer.wife_is_pregnant": _b("The performer's wife is pregnant", "family"),
    "wife.is_menstruating": _b("The wife is menstruating", "family"),
    "wife.rtumati_flow_stopped": _b("The wife's monthly flow has stopped", "family"),
    "wife.bathed_after_menses": _b("The wife has bathed after her period", "family"),
    "wish.son": _b("A son is wished for", "family"),
    "wish.daughter": _b("A daughter is wished for", "family"),
    "wish.daughter_dear_to_husband": _b(
        "Wish: the daughter dear to her husband", "family"
    ),
    "wish.kamya": _b("The rite is done for a particular wish", "family"),
    "household.in_asaucha": _b(
        "The household is in ritual impurity (ashaucha)", "family"
    ),
    "household.marriage_in_same_year": _b(
        "A marriage took place in the family this year", "family"
    ),
    "pratikula.active": _b(
        "A recent death in the family (pratikula) applies", "family"
    ),
    "pratikula.relation": _c(
        "Who died",
        "family",
        {
            "father": "Father",
            "mother": "Mother",
            "brother": "Brother",
            "son": "Son",
            "wife": "Wife",
            "other_sapinda": "Another close relative",
        },
    ),
    "pratikula.months_since_death": _i("Months since the death", "family", 0, 36),
    "pratikula.years_since_death": _i("Years since the death", "family", 0, 5),
    "pratikula.ritus_since_death": _i(
        "Seasons (ritus) since the death", "family", 0, 12
    ),
    "circumstance.death_in_either_family_after_vagdana": _b(
        "A death in either family after the betrothal", "family"
    ),
    "circumstance.parent_or_brother_death_after_vagdana": _b(
        "A parent or brother died after the betrothal", "family"
    ),
    "circumstance.shanti_performed": _b(
        "A pacification rite (shanti) was performed", "family"
    ),
    "circumstance.cow_gift_performed": _b("A cow was given (godana)", "family"),
    "circumstance.vagdana_redone": _b("The betrothal was done again", "family"),
    # dates
    "events.birth": _d("Date of the child's birth", "dates"),
    "events.marriage": _d("Date of the marriage", "dates"),
    "events.upanayana": _d("Date of the thread ceremony", "dates"),
    "events.departure": _d("Date of leaving (journey or bride's departure)", "dates"),
    "events.return": _d("Date of returning home", "dates"),
    "events.menses": _d("First day of the wife's period", "dates"),
    "events.eclipse": _d("Date of a recent eclipse", "dates"),
    "events.portent": _d("Date of a recent portent (earthquake, meteor)", "dates"),
    "birth.navel_cord_uncut": _b("The navel cord is not yet cut", "dates"),
    "birth.not_yet_suckled": _b("The baby has not yet been fed", "dates"),
    "birth.one_month_elapsed": _b("A month has passed since the birth", "dates"),
    "birth.one_year_elapsed": _b("A year has passed since the birth", "dates"),
    "marriage.within_first_year": _b(
        "Within the first year after the marriage", "dates"
    ),
    "marriage.year_ordinal": _i("Year since the marriage", "dates", 1, 10),
    "marriage.month_ordinal": _i("Month since the marriage", "dates", 1, 24),
    "marriage.months_elapsed_ordinal": _i("Months since the marriage", "dates", 1, 24),
    "departure.month_ordinal": _i("Month since leaving", "dates", 1, 24),
    "upanayana.is_overdue": _b("The thread ceremony is overdue", "dates"),
    "upanayana.one_year_elapsed": _b(
        "A year has passed since the thread ceremony", "dates"
    ),
    "upanayana.six_months_elapsed": _b(
        "Six months have passed since the thread ceremony", "dates"
    ),
    # the occasion
    "entry.type": _c(
        "Kind of house entry",
        "occasion",
        {
            "new": "A new house",
            "old_repaired": "An old or repaired house",
            "after_travel": "Coming home after a journey",
        },
    ),
    "entry.house_is_new": _b("The house is new", "occasion"),
    "house.not_yet_occupied": _b("The house is not yet lived in", "occasion"),
    "dir": _c(
        "Direction of the journey",
        "occasion",
        {"east": "East", "south": "South", "west": "West", "north": "North"},
    ),
    "travel.kind": _c(
        "Kind of journey",
        "occasion",
        {
            "pilgrimage": "Pilgrimage",
            "marriage": "For a marriage",
            "return_home": "Returning home",
            "daily_routine": "Daily routine",
            "same_village_or_town": "Within the same town",
            "famine": "Because of famine",
            "national_upheaval": "Because of upheaval",
        },
    ),
    "travel.is_long_journey": _b("It is a long journey", "occasion"),
    "travel.over_one_gavyuti": _b(
        "The journey is longer than one gavyuti (about 3 km)", "occasion"
    ),
    "scope.actor": _c("Who travels", "occasion", {"king": "A king (royal expedition)"}),
    "marriage.form": _c(
        "Form of marriage",
        "occasion",
        {
            "asura": "Asura",
            "gandharva": "Gandharva",
            "rakshasa": "Rakshasa",
            "paishacha": "Paishacha",
        },
    ),
    "marriage.preparations_made": _b(
        "The marriage preparations are already made", "occasion"
    ),
    "marriage.shraddha_or_amavasya_within_first_four_days": _b(
        "A shraddha or amavasya falls in the first four days of the marriage",
        "occasion",
    ),
    "installation.preparations_made": _b(
        "The installation preparations are made", "occasion"
    ),
    "rite.with_simanta": _b("Done together with simantonnayana", "occasion"),
    "rite.with_upanayana": _b("Done together with the thread ceremony", "occasion"),
    "event.festival_within_ten_days": _b(
        "A festival falls within ten days", "occasion"
    ),
    "primary_window_impossible": _b(
        "The time the text prefers is impossible for you", "occasion"
    ),
    "region.name": _c(
        "Region",
        "occasion",
        {
            "gujarat": "Gujarat",
            "sindhu": "Sindh",
            "gauda": "Gauda (Bengal)",
            "magadha": "Magadha",
            "kalinga": "Kalinga",
            "konkana": "Konkan",
            "vipasha_iravati_shutudri_tripushkara": "Punjab rivers / Pushkara",
        },
    ),
    "region.ganga_godavari_band": _b(
        "The place lies between the Ganga and Godavari", "occasion"
    ),
    "region.godavari_bhagirathi_band": _b(
        "The place lies between the Godavari and Bhagirathi", "occasion"
    ),
    "region.north_bhagirathi_or_south_godavari": _b(
        "The place lies north of the Bhagirathi or south of the Godavari", "occasion"
    ),
    # facts about the day
    "paksha_days": _i("Days in this fortnight (13 = kshaya paksha)", "day", 13, 16),
    "masa.is_kshaya": _b("The month is a kshaya (lost) month", "day"),
    "tithi.is_kshaya": _b("The tithi is a kshaya (lost) tithi", "day"),
    "day.has_eclipse": _b("There is an eclipse on the day", "day"),
    "day.is_ashtaka": _b("The day is an ashtaka", "day"),
    "day.is_shraddha_day": _b("The day is a shraddha day", "day"),
    "day.is_surya_sankranti": _b("The Sun changes sign on the day", "day"),
    "period.holashtaka": _b("It is holashtaka (eight days before Holi)", "day"),
    "sankranti.nadis_distance": _i("Nadis from the Sun's sign change", "day", 0, 60),
    "season.herbs_appeared": _b("The herbs have appeared (start of the rains)", "day"),
    "season.start_of_rains": _b("It is the start of the rains", "day"),
    "sun.has_risen": _b("The Sun has risen", "day"),
    "weather.windy": _b("It is windy", "day"),
    "portent.fire_earthquake": _b("A fire or earthquake has occurred", "day"),
    "portent.meteor_earthquake_fire": _b(
        "A meteor, earthquake or fire has occurred", "day"
    ),
    "lagna.joined_by_benefic": _b("The lagna is joined by a benefic", "day"),
    # planets
    "planet.jupiter_or_venus_asta": _b("Jupiter or Venus is set (asta)", "planets"),
    "planet.jupiter_or_venus_asta_bala_vrddha": _b(
        "Jupiter or Venus is set, newly risen or about to set", "planets"
    ),
    "planet.jupiter_or_venus_bala_vrddha": _b(
        "Jupiter or Venus is newly risen or about to set", "planets"
    ),
    "planet.jupiter_vakra_or_aticara": _b(
        "Jupiter is retrograde or in fast motion", "planets"
    ),
    "planet.mercury_asta": _b("Mercury is set (asta)", "planets"),
    "planet.moon_or_venus_asta": _b("The Moon or Venus is set (asta)", "planets"),
    "venus.relative_position": _c(
        "Where Venus stands for the journey",
        "planets",
        {"front": "In front", "left": "To the left"},
    ),
    "venus.visible_side": _c(
        "Side where Venus is seen",
        "planets",
        {"east": "East (morning)", "west": "West (evening)"},
    ),
}

# RULES-1.0.0 caller facts (labels in words; "Something else" lets a
# choice with one named value be answered "no").
_ELSE = {"other": "Something else"}
FIELDS.update(
    {
        # the person
        "child.sex": _c(
            "The child is", "person", {"female": "a girl", "male": "a boy"}
        ),
        "child.over_five_years": _b("The child is over five years old", "person"),
        "subject.is_eldest_child": _b("The person is the eldest child", "person"),
        "wearer.is_child": _b("The one who wears it is a child", "person"),
        "wearer.sex": _c(
            "The one who wears it is", "person", {"female": "a woman", "male": "a man"}
        ),
        "performer.is_dvija": _b("The performer is twice-born (dvija)", "person"),
        "performer.is_king": _b("The performer is a king", "person"),
        "performer.in_royal_service": _b("The performer is in royal service", "person"),
        "performer.has_son": _b("The performer already has a son", "person"),
        "performer.under_vow": _b("The performer is under a vow", "person"),
        "performer.after_eating": _b("The performer has just eaten", "person"),
        "performer.after_oil_bath": _b(
            "The performer has just had an oil bath", "person"
        ),
        "performer.ornamented": _b("The performer is wearing ornaments", "person"),
        "performer.on_journey": _b("The performer is on a journey", "person"),
        "performer.shakha": _c(
            "Branch (shakha) of the Veda",
            "person",
            {"taittiriya": "Taittiriya", **_ELSE},
        ),
        "performer.sutra": _c(
            "Grihya-sutra the family follows",
            "person",
            {"baudhayana": "Baudhayana", "kaushitaki": "Kaushitaki", **_ELSE},
        ),
        "janma.chandrashtama": _b(
            "The Moon is 8th from the birth Moon sign (chandrashtama)", "person"
        ),
        "janma.lagna_is_upacaya_from_birth": _b(
            "The lagna is 3rd, 6th, 10th or 11th from the birth lagna", "person"
        ),
        "janma.moon_gocara_weak": _b(
            "The Moon's transit from the birth sign is weak", "person"
        ),
        "janma.star_count_from_birth_star": _i(
            "Nakshatra count from the birth nakshatra (birth star = 1)", "person", 1, 27
        ),
        "couple.moon_sign_distance": _c(
            "Distance between the couple's Moon signs",
            "person",
            {"2_12": "2nd / 12th", "5_9": "5th / 9th", "6_8": "6th / 8th", **_ELSE},
        ),
        "upanayana.done": _b("The thread ceremony has been done", "person"),
        "pregnancy.evident": _b("The pregnancy is evident", "family"),
        "wife.in_rtukala": _b("The wife is in her fertile season (ritukala)", "family"),
        "owner.wife_pregnant": _b("The owner's wife is pregnant", "family"),
        "wish.avoid_daughter": _b("Wish: to avoid a daughter", "family"),
        "wish.learning": _b("Wish: learning (Vedic study)", "family"),
        "marriage.in_same_year": _b("A marriage in the family this year", "family"),
        "marriage.month_ordinal_is_odd": _b(
            "An odd month since the marriage", "family"
        ),
        "marriage.year_ordinal_is_odd": _b("An odd year since the marriage", "family"),
        "marriage.more_than_a_month_ago": _b(
            "The marriage was more than a month ago", "family"
        ),
        "journey.led_by_husband": _b("The bride travels with her husband", "family"),
        "birth.sutaka_ended": _b("The birth impurity (sutaka) has ended", "family"),
        "day.is_parent_death_anniversary": _b(
            "The day is a parent's death anniversary", "family"
        ),
        # dates
        "events.death": _d("Date of the death in the family", "dates"),
        "events.eclipse_partial": _d("Date of a recent partial eclipse", "dates"),
        "events.eclipse_total": _d("Date of a recent total eclipse", "dates"),
        "events.previous_shave": _d("Date of the previous shave", "dates"),
        "events.tonsure": _d("Date of the tonsure (chudakarana)", "dates"),
        # the occasion
        "rite": _c(
            "Which part of the rite",
            "occasion",
            {
                "garbha_pratishtha": "Laying the foundation (garbha)",
                "vastu_karma": "Vastu rite",
                **_ELSE,
            },
        ),
        "occasion": _c(
            "Occasion for wearing it",
            "occasion",
            {
                "brahmana_word": "At a brahmana's word",
                "festival": "A festival",
                "given_by_king": "Given by a king",
                "wedding": "A wedding",
                **_ELSE,
            },
        ),
        "occasion.is_wedding": _b("The occasion is a wedding", "occasion"),
        "shaving.occasion": _c(
            "Reason for the shave",
            "occasion",
            {
                "adhana": "Setting up the fires (adhana)",
                "agnyadhana": "Agnyadhana",
                "bhaskara_kshetra": "At Bhaskara-kshetra",
                "brahmana_or_king_command": "Ordered by a brahmana or king",
                "brahmana_or_king_word": "At a brahmana's or king's word",
                "death": "A death",
                "death_impurity": "Death impurity",
                "diksha": "Initiation (diksha)",
                "ganga": "At the Ganga",
                "marriage": "A marriage",
                "parent_death": "A parent's death",
                "release_from_bonds": "Release from prison",
                "royal_or_brahmana_order": "A royal or brahmana's order",
                "sacrifice": "A sacrifice",
                "soma": "A soma rite",
                **_ELSE,
            },
        ),
        "trade.side": _c("You are", "occasion", {"buy": "buying", "sell": "selling"}),
        "loan.side": _c(
            "You are", "occasion", {"borrow": "borrowing", "lend": "lending"}
        ),
        "loan.of_gold": _b("The loan is of gold", "occasion"),
        "animal.kind": _c(
            "Animal",
            "occasion",
            {
                "buffalo": "Buffalo",
                "camel": "Camel",
                "cow": "Cow",
                "elephant": "Elephant",
                "goat": "Goat",
                "horse": "Horse",
                **_ELSE,
            },
        ),  # fmt: skip
        "animal.purpose": _c(
            "Purpose", "occasion", {"taming": "Taming or breaking in", **_ELSE}
        ),
        "boat.action": _c("Boat work", "occasion", {"launching": "Launching", **_ELSE}),
        "building.kind": _c(
            "What is built", "occasion", {"village": "A village or town", **_ELSE}
        ),
        "building.type": _c(
            "Kind of building",
            "occasion",
            {
                "cowshed": "Cowshed",
                "kitchen": "Kitchen",
                "rice_mill": "Rice mill",
                **_ELSE,
            },
        ),
        "cloth.colour": _c(
            "Colour of the cloth", "occasion", {"white": "White", **_ELSE}
        ),
        "cloth.material": _c("Cloth", "occasion", {"silk": "Silk", **_ELSE}),
        "clothes.first_washing": _b(
            "Washing new clothes for the first time", "occasion"
        ),
        "deity.name": _c("Deity", "occasion", {"vishnu": "Vishnu", **_ELSE}),
        "deity.is_female": _b("The deity is a goddess", "occasion"),
        "deity.is_dakshinayana_exempt_goddess": _b(
            "The goddess may be installed in dakshinayana", "occasion"
        ),
        "pratishtha.is_reinstallation": _b("It is a re-installation", "occasion"),
        "grain.action": _c(
            "Grain work", "occasion", {"taking_out": "Taking grain out", **_ELSE}
        ),
        "sowing.kind": _c(
            "Sowing",
            "occasion",
            {"ritual_ankurarpana": "Ritual sprouting (ankurarpana)", **_ELSE},
        ),
        "tree.kind": _c(
            "Kind of tree",
            "occasion",
            {
                "flower": "Flowering",
                "long_lived_fruit": "Long-lived fruit tree",
                "palm": "Palm",
                **_ELSE,
            },
        ),
        "well.location": _c(
            "Where the well is",
            "occasion",
            {"centre_of_house_site": "In the centre of the house site", **_ELSE},
        ),
        "yajna.type": _c(
            "Kind of sacrifice",
            "occasion",
            {
                "agnyadhana": "Agnyadhana",
                "mahayajna": "A great sacrifice",
                "mantha": "Mantha",
                **_ELSE,
            },
        ),
        "upakarma.is_first": _b("It is the first upakarma", "occasion"),
        "travel.same_day_return": _b("Returning home the same day", "occasion"),
        "return.is_royal_victory": _b("A king returning in victory", "occasion"),
        "event.before_battle": _b("Just before a battle", "occasion"),
        "event.in_battle": _b("During a battle", "occasion"),
        "clean_time.impossible": _b("No clean time can be found", "occasion"),
        "direction.faces_vatsa": _b("The door faces Vatsa", "occasion"),
        "direction.struck_by_mercury_thunderbolt_or_rain": _b(
            "The direction is struck by Mercury, a thunderbolt or rain", "occasion"
        ),
        "omens.favourable": _b("The omens are favourable", "occasion"),
        "omens.favourable_at_entry": _b(
            "The omens are favourable at the entry", "occasion"
        ),
        "portents.present": _b("There are portents", "occasion"),
        # facts about the day
        "day.anadhyaya_after_nandi_shraddha": _b(
            "A no-study day after the nandi shraddha", "day"
        ),
        "day.has_halo": _b("There is a halo round the Sun or Moon", "day"),
        "day.has_solar_eclipse": _b("There is a solar eclipse on the day", "day"),
        "day.is_galagraha": _b("The day is a galagraha tithi", "day"),
        "day.is_vrata_day": _b("The day is a vow day (vrata)", "day"),
        "day.pradosha": _b("It is pradosha", "day"),
        "day.spoiled_by_portent": _b("The day is spoiled by a portent", "day"),
        "day.sun_not_seen": _b("The Sun is not seen", "day"),
        "day.tithi_kshaya": _b("A tithi is lost on the day (tithi kshaya)", "day"),
        "day.touched_by_two_nakshatras": _b(
            "The day is touched by two nakshatras", "day"
        ),
        "day.touched_by_two_tithis": _b("The day is touched by two tithis", "day"),
        "tithi.touches_three_days": _b("The tithi touches three days", "day"),
        "earth.sated_with_rain": _b("The earth is sated with rain", "day"),
        "herbs.appeared": _b("The herbs have appeared", "day"),
        "moon.high": _b("The Moon is high", "day"),
        "moon.risen_after_sunset": _b("The Moon has risen after sunset", "day"),
        "sky.stars_fading": _b("The stars are fading (dawn)", "day"),
        "sun.shines_on_great_tree_tops": _b(
            "The Sun shines on the tops of great trees", "day"
        ),
        "lagna.occupied_by_benefic": _b("A benefic occupies the lagna", "day"),
        # planets
        "planet.jupiter_asta": _b("Jupiter is set (asta)", "planets"),
        "planet.jupiter_vrddha": _b("Jupiter is about to set", "planets"),
        "planet.mars_asta": _b("Mars is set (asta)", "planets"),
        "planet.mars_venus_or_mercury_vakra_or_asta": _b(
            "Mars, Venus or Mercury is retrograde or set", "planets"
        ),
        "planet.vara_lord_in_lagna": _b(
            "The weekday's lord is in the lagna", "planets"
        ),
        "planet.venus_asta": _b("Venus is set (asta)", "planets"),
        "planet.venus_bala_vrddha": _b(
            "Venus is newly risen or about to set", "planets"
        ),
        "planet.venus_bala_vrddha_or_asta": _b(
            "Venus is set, newly risen or about to set", "planets"
        ),
        "planet.venus_rises_this_day": _b("Venus rises on this day", "planets"),
        "venus.in_own_friend_or_exaltation_sign": _b(
            "Venus is in its own, a friend's or its exaltation sign", "planets"
        ),
    }
)


EVENT_TEXT = {
    "birth": "the birth",
    "marriage": "the marriage",
    "upanayana": "the thread ceremony",
    "departure": "leaving",
    "return": "returning home",
    "menses": "the period",
    "eclipse": "the eclipse",
    "portent": "the portent",
}
WHO = {"subject": "the person", "girl": "the bride", "groom": "the groom"}
JANMA = {
    "nak": "the birth nakshatra",
    "tithi": "the birth tithi",
    "rashi": "the birth Moon sign",
    "masa": "the birth month",
    "day": "the birthday",
}
OPS = {"<": "less than", "<=": "at most", ">": "more than", ">=": "at least"}


def _num(q):
    if isinstance(q, dict):
        f = Fraction(int(q["numerator"]), int(q["denominator"]))
        return (
            str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"
        )
    return str(q)


def words(field: str) -> str:
    """A field id as plain words (fallback only)."""
    return field.replace(".", " ").replace("_", " ")


def field_label(field: str) -> str:
    f = FIELDS.get(field)
    return f["label"] if f else words(field).capitalize()


def _value(field, v):
    f = FIELDS.get(field) or {}
    return str(f.get("options", {}).get(str(v), words(str(v))))


PHRASE = {
    "performer.varna": "the performer is {v}",
    "performer.veda": "a {v} family",
    "subject.sex": "the child is {v}",
    "entry.type": "{v}",
    "dir": "travelling {v}",
    "travel.kind": "the journey is: {v}",
    "venus.visible_side": "Venus seen in the {v}",
    "venus.relative_position": "Venus {v}",
    "marriage.form": "a {v} marriage",
    "pratikula.relation": "the one who died: {v}",
    "region.name": "in {v}",
    "scope.actor": "the traveller is {v}",
}
PROPER = ("Jupiter", "Venus", "Mercury", "Moon", "Sun", "Ganga", "Godavari", "Veda")


def _lc(s: str) -> str:
    """Lower-case a label's first letter inside a sentence (not a name)."""
    if not s or s.startswith(PROPER) or (len(s) > 1 and s[1].isupper()):
        return s
    return s[0].lower() + s[1:]


def sentence(ast) -> str:
    """describe() with a capital first letter."""
    s = describe(ast)
    return s[:1].upper() + s[1:]


def _paren(a):
    s = describe(a)
    return f"({s})" if isinstance(a, list) and a[0] in ("and", "or") else s


SKY = {
    "nak", "nq", "panchaka", "tord", "tnum", "paksha", "karana", "yoga", "masa", "sun",
    "ayana", "ritu", "jup", "vara", "lagna", "nav", "bday", "bel", "tdep", "tret", "pm",
}  # fmt: skip
RULE_SKY = {
    "sunn": "Sun's nakshatra",
    "moon": "Moon sign",
    "jupnav": "Jupiter's navamsha",
    "jupnavidx": "Jupiter's navamsha",
    "jupq": "Jupiter's nakshatra quarter",
}


def describe(ast) -> str:
    if ast is None:
        return "always"
    if isinstance(ast, str):
        ast = [ast]
    t = ast[0]
    if t == "and":
        return " and ".join(_paren(a) for a in ast[1])
    if t == "or":
        return " or ".join(_paren(a) for a in ast[1])
    if t == "not":
        return "not " + _paren(ast[1])
    if t == "switch":
        return describe(ast[2])
    if t == "flag":
        if ast[1] == "first":
            return "the first pregnancy"
        return FLAG_TEXT.get(ast[1], words(ast[1]))
    if t == "tghat":
        return f"first {ast[1]} ghatikas of the tithi"
    if t == "sunoff":
        return f"the Moon {ast[1]} to {ast[2]} nakshatras on from the Sun's"
    if t == "prescribed":
        return "the time this text prescribes"
    if t == "janma":
        return f"same as {JANMA[ast[1]]}" if ast[1] != "day" else "the birthday"
    if t == "dc":
        ev, kind, arg = ast[1], ast[2], ast[3]
        e = EVENT_TEXT.get(ev, words(ev))
        if kind == "el":
            return " or ".join(f"{n} days after {e}" for n in arg)
        if kind == "in":
            return "the " + " or ".join(_ord(n) for n in arg) + f" day from {e}"
        if kind == "par":
            return f"an {arg} day from {e}"
        return f"{OPS[arg[0]]} {_num(arg[1])} days from {e}"
    if t == "yr":
        who, basis, kind, arg = ast[1:]
        w = WHO.get(who, words(who))
        b = {"birth": " from birth", "conception": " from conception"}.get(basis, "")
        if kind == "in":
            return f"{w}'s " + " or ".join(_ord(n) for n in arg) + f" year{b}"
        if kind == "par":
            return f"an {arg} year of {w}{b}"
        return f"{w}'s year{b} {OPS[arg[0]]} {_num(arg[1])}"
    if t in ("cmp", "par") and ast[1] not in SKY:
        lab = _lc(field_label(ast[1]))
        if t == "par":
            return f"{lab}: {ast[2]}"
        return f"{lab} {OPS[ast[2]]} {_num(ast[3])}"
    if t == "par":
        return f"{PRETTY.get(ast[1], words(ast[1]))} {ast[2]}"
    if t == "cmp":
        return f"{PRETTY.get(ast[1], words(ast[1]))} {OPS[ast[2]]} {_num(ast[3])}"
    if t == "in" and ast[1] in RULE_SKY:
        vals = ast[2]
        if ast[1] in ("jupnavidx", "jupq"):
            txt = ", ".join(
                f"{SPLIT.get(v.split(':')[0], v.split(':')[0])} part {v.split(':')[1]}"
                for v in vals
            )
        else:
            txt = ", ".join(SPLIT.get(str(v), str(v)) for v in vals)
        return f"{RULE_SKY[ast[1]]} {txt}"
    if t == "in" and ast[1] == "segments":
        return "the named time " + ", ".join(words(str(v)) for v in ast[2])
    if t == "in" and ast[1] not in SKY:
        f, vals = ast[1], ast[2]
        info = FIELDS.get(f, {})
        if info.get("kind") == "bool" or all(isinstance(v, bool) for v in vals):
            if vals == [True]:
                return _lc(field_label(f))
            if vals == [False]:
                return "not: " + _lc(field_label(f))
        vs = " or ".join(_value(f, v) for v in vals)
        if f in PHRASE:
            low = f in ("entry.type", "travel.kind", "venus.relative_position")
            return PHRASE[f].format(v=vs.lower() if low else vs)
        return f"{_lc(field_label(f))}: {vs}"
    if t == "dfrac":
        part = (
            "first half" if (ast[1], ast[2]) == (1, 2) else f"first {ast[1]}/{ast[2]}"
        )
        return f"the {part} of the day (sunrise to sunset)"
    if t == "dpart":
        side = "day" if ast[1] == "day" else "night"
        if ast[4] == 15 and ast[3] == ast[2] + 1:
            m = f"the {_ord(ast[3])} of the 15 {side} muhurtas"
            return m + (" (Abhijit)" if (side, ast[3]) == ("day", 8) else "")
        return f"part {ast[2]}/{ast[4]} to {ast[3]}/{ast[4]} of the {side}"
    if t == "nfrac":
        return (
            f"ghatikas {ast[2]} to {ast[3]} of {SPLIT.get(ast[1], ast[1])} "
            "(of 60, over the nakshatra's span)"
        )
    if t == "moonhouse":
        return (
            "the Moon in the "
            + " or ".join(_ord(n) for n in ast[1])
            + " house from the lagna"
        )
    if t == "joff":
        if ast[1] == "rashi":
            return (
                "the Moon in the "
                + " or ".join(_ord(n) for n in ast[2])
                + " sign from the birth Moon sign"
            )
        return (
            "tara " + " or ".join(str(n) for n in ast[2]) + " from the birth nakshatra"
        )
    if t == "undef":
        return f"a detail the texts do not define ({_human(ast[1])})"
    if t == "cond":
        return _human(ast[1])
    return uc_describe(ast)


# Display words for undef / cond reason codes (the AST keeps the code).
UNDEF_WORDS = {
    "other_named_muhurtas_table_not_stated": (
        "the other named muhurtas in this verse, whose hours the text does not give"
    ),
}


def _human(text) -> str:
    text = str(text)
    if text in UNDEF_WORDS:
        return UNDEF_WORDS[text]
    m = re.match(r"^([a-z_.]+)(?: in (.*))?$", text)
    if m and m.group(1) in FIELDS:
        return _lc(field_label(m.group(1)))
    return words(text)


def fields_of(ast, out: set) -> None:
    """Caller fields (and event dates) a condition reads."""
    if ast is None or isinstance(ast, str):
        return
    t = ast[0]
    if t in ("and", "or"):
        for a in ast[1]:
            fields_of(a, out)
    elif t == "not":
        fields_of(ast[1], out)
    elif t == "switch":
        fields_of(ast[2], out)
        fields_of(ast[3], out)
    elif t in ("in", "cmp", "par") and ast[1] not in SKY and ast[1] not in RULE_SKY:
        if ast[1] != "segments":
            out.add(ast[1])
    elif t in ("in", "cmp", "par") and ast[1] in ("bday", "bel"):
        out.add("events.birth")
    elif t in ("in", "cmp", "par") and ast[1] == "tdep":
        out.add("events.departure")
    elif t in ("in", "cmp", "par") and ast[1] == "tret":
        out.add("events.return")
    elif t in ("in", "cmp", "par") and ast[1] == "pm":
        out.add("pm")
    elif t == "dc":
        out.add(f"events.{ast[1]}")
    elif t == "yr":
        who, basis = ast[1], ast[2]
        if basis in ("birth", "either", "unstated"):
            out.add(f"{who}.year_ordinal_from_birth")
        if basis in ("conception", "either", "unstated") and who == "subject":
            out.add(f"{who}.year_ordinal_from_conception")
    elif t == "janma":
        out.add(
            {
                "nak": "janma.nakshatra",
                "tithi": "janma.tithi_number",
                "rashi": "janma.moon_sign",
                "masa": "janma.masa",
                "day": "janma.is_birthday",
            }[ast[1]]
        )
    elif t == "joff":
        out.add("janma.moon_sign" if ast[1] == "rashi" else "janma.nakshatra")
    elif t == "flag" and ast[1] == "first":
        out.add("first")
