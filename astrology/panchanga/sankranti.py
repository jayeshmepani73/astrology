import datetime
from astronomy.ephemeris import get_planets
from astronomy import swisseph_ffi_compat as swe

from astrology.panchanga.panchanga import (
    get_karana,
    calculate_tithi,
    get_nakshatra_info,
    calculate_vara,
)
from astrology.constants import (
    SANKRANTI_NAMES_VARA,
    SANKRANTI_VEHICLE_KARANA,
    SANKRANTI_VASTRA_VARA,
    SANKRANTI_AYUDHA_VARA,
    SANKRANTI_BHAKSHANA_NAK_CATEGORY,
    SANKRANTI_BHUSHANA_VARA,
    SANKRANTI_LEPANA_VARA,
    SANKRANTI_PUSHPA_VARA,
    SANKRANTI_AVASTHA_TITHI,
    SANKRANTI_PATRA_VARA,
    SANKRANTI_CASTE_NAVAMSHA,
    SANKRANTI_GAMAN_VARA,
    SANKRANTI_PAANA_VARA,
    SANKRANTI_CHATRA_VARA,
    SANKRANTI_DRISHTI_VARA,
)
from astrology.core import normalize


def get_tithi_category(tithi_num: int) -> str:
    """Returns Nanda, Bhadra, Jaya, Rikta, or Purna"""
    remainder = tithi_num % 5
    if remainder == 1:
        return "Nanda"
    elif remainder == 2:
        return "Bhadra"
    elif remainder == 3:
        return "Jaya"
    elif remainder == 4:
        return "Rikta"
    else:
        return "Purna"


def find_makar_sankranti_ingress(
    year: int, timezone: str, lat: float, lon: float
) -> dict:
    """
    Finds the exact datetime (down to the minute) when the Sun enters Capricorn (270.0 degrees Sidereal).
    Uses a binary-search-like approach around Jan 14th.
    """
    # Start search around Jan 14th 00:00:00 UTC
    dt_current = datetime.datetime(year, 1, 14, 0, 0, 0)

    # We need to find when Sidereal Sun crosses precisely 270.000...
    # We will step by days, then hours, then minutes.

    def get_sun_lon(dt):
        p = get_planets(
            {
                "year": dt.year,
                "month": dt.month,
                "day": dt.day,
                "hour": dt.hour,
                "minute": dt.minute,
                "second": dt.second,
                "timezone": "UTC",
                "latitude": lat,
                "longitude": lon,
            }
        )
        return p["Sun"]

    # Step 1: Find the day
    step_days = 1
    safety = 0
    while safety < 10:
        sun = get_sun_lon(dt_current)
        if sun >= 270.0 and sun < 271.0:
            break
        if sun < 270.0:
            dt_current += datetime.timedelta(days=step_days)
        elif sun >= 271.0:
            dt_current -= datetime.timedelta(days=step_days)
        safety += 1

    # Step 2: Retreat to previous day and step by hours
    dt_current -= datetime.timedelta(days=1)
    safety = 0
    while safety < 48:
        sun = get_sun_lon(dt_current)
        if sun >= 270.0:
            break
        dt_current += datetime.timedelta(hours=1)
        safety += 1

    # Step 3: Retreat 1 hour and step by minutes
    dt_current -= datetime.timedelta(hours=1)
    safety = 0
    while safety < 120:
        sun = get_sun_lon(dt_current)
        if sun >= 270.0:
            break
        dt_current += datetime.timedelta(minutes=1)
        safety += 1

    # dt_current is now the UTC minute of ingress
    # Convert back to local time
    import pytz

    utc_zone = pytz.UTC
    local_zone = pytz.timezone(timezone)
    utc_dt = utc_zone.localize(dt_current)
    local_dt = utc_dt.astimezone(local_zone)

    return {
        "ingress_utc": dt_current,
        "ingress_local": local_dt,
        "sun_lon": get_sun_lon(dt_current),
    }


def calculate_sankranti_phala(year: int, timezone: str, lat: float, lon: float) -> dict:
    """
    Calculates the 15 characteristics of Sankranti Purusha (Phala) based on Muhurta Chintamani.
    """
    ingress = find_makar_sankranti_ingress(year, timezone, lat, lon)
    loc_dt = ingress["ingress_local"]

    b_data = {
        "year": loc_dt.year,
        "month": loc_dt.month,
        "day": loc_dt.day,
        "hour": loc_dt.hour,
        "minute": loc_dt.minute,
        "second": loc_dt.second,
        "timezone": timezone,
        "latitude": lat,
        "longitude": lon,
    }

    planets = get_planets(b_data)
    sun_lon = planets["Sun"]
    moon_lon = planets["Moon"]

    # 1. Get Panchanga Elements at Ingress
    vara = calculate_vara(b_data)
    vara_idx = vara["index"]  # 0=Sun, 1=Mon, 2=Tue, 3=Wed, 4=Thu, 5=Fri, 6=Sat

    karana_name, karana_idx = get_karana(sun_lon, moon_lon)

    tithi = calculate_tithi(sun_lon, moon_lon)
    tithi_num = tithi["index"]
    tithi_cat = get_tithi_category(tithi_num)

    nakshatra, pada, lord = get_nakshatra_info(moon_lon)

    # 2. Map Muhurta Chintamani Rules
    # -------------------------------------------------------------
    # Name, Clothes, Weapon, Directions, etc. remain based on Vara
    # -------------------------------------------------------------
    phala_name_data = SANKRANTI_NAMES_VARA[vara_idx]
    vastra_data = SANKRANTI_VASTRA_VARA[vara_idx]
    ayudha_data = SANKRANTI_AYUDHA_VARA[vara_idx]

    bhushana = SANKRANTI_BHUSHANA_VARA[vara_idx]
    lepana = SANKRANTI_LEPANA_VARA[vara_idx]
    pushpa = SANKRANTI_PUSHPA_VARA[vara_idx]
    patra = SANKRANTI_PATRA_VARA[vara_idx]
    gaman = SANKRANTI_GAMAN_VARA[vara_idx]
    paana = SANKRANTI_PAANA_VARA[vara_idx]
    chatra = SANKRANTI_CHATRA_VARA[vara_idx]
    drishti = SANKRANTI_DRISHTI_VARA[vara_idx]

    # -------------------------------------------------------------
    # Posture (Avastha) based on Tithi Category
    # -------------------------------------------------------------
    avastha_data = SANKRANTI_AVASTHA_TITHI.get(
        tithi_cat,
        {
            "name": "Unknown",
            "prediction": "Prediction unavailable due to boundary condition.",
        },
    )

    # -------------------------------------------------------------
    # Caste (Varna/Jati) based on Navamsha Sign of the Moon
    # -------------------------------------------------------------
    navamsha_sign = int(((moon_lon * 9) % 360) / 30)
    sign_elements = ["Fire", "Earth", "Air", "Water"]
    caste_element = sign_elements[navamsha_sign % 4]
    varna_data = SANKRANTI_CASTE_NAVAMSHA.get(
        caste_element, {"name": "Unknown", "prediction": "Prediction unavailable."}
    )

    # -------------------------------------------------------------
    # Food (Bhakshana) based on Nakshatra Category (Gana)
    # -------------------------------------------------------------
    # 1=Dhruva (Fixed): Rohini, U.Phalguni, U.Ashadha, U.Bhadrapada
    # 2=Mridu (Soft): Chitra, Anuradha, Mrigashira, Revati
    # 3=Kshipra (Swift): Ashwini, Pushya, Hasta
    # 4=Ugra (Cruel): Bharani, Magha, P.Phalguni, P.Ashadha, P.Bhadrapada
    # 5=Chara (Movable): Punarvasu, Swati, Shravana, Dhanishta, Shatabhisha
    # 6=Tikshna (Sharp): Ardra, Ashlesha, Jyeshtha, Mula
    # 7=Mishra (Mixed): Krittika, Vishakha
    nak_category_map = {
        "Rohini": 1,
        "Uttara Phalguni": 1,
        "Uttara Ashadha": 1,
        "Uttara Bhadrapada": 1,
        "Chitra": 2,
        "Anuradha": 2,
        "Mrigashira": 2,
        "Revati": 2,
        "Ashwini": 3,
        "Pushya": 3,
        "Hasta": 3,
        "Bharani": 4,
        "Magha": 4,
        "Purva Phalguni": 4,
        "Purva Ashadha": 4,
        "Purva Bhadrapada": 4,
        "Punarvasu": 5,
        "Swati": 5,
        "Shravana": 5,
        "Dhanishta": 5,
        "Shatabhisha": 5,
        "Ardra": 6,
        "Ashlesha": 6,
        "Jyeshtha": 6,
        "Mula": 6,
        "Krittika": 7,
        "Vishakha": 7,
    }
    nak_cat = nak_category_map.get(nakshatra, 5)  # Default to Movable if missing
    bhakshana_data = SANKRANTI_BHAKSHANA_NAK_CATEGORY[nak_cat]

    # -------------------------------------------------------------
    # Vehicle and Sub-Vehicle based on Karana sequence
    # -------------------------------------------------------------
    karana_name_clean = karana_name.replace(" (Bhadra)", "")  # Handle Vishti (Bhadra)
    vehicle_data = SANKRANTI_VEHICLE_KARANA.get(
        karana_name_clean, {"name": "Unknown", "prediction": "Prediction unavailable."}
    )

    # Sequence of 11 Karanas to find the next one for Sub-Vehicle
    karana_seq = [
        "Bava",
        "Balava",
        "Kaulava",
        "Taitila",
        "Gara",
        "Vanija",
        "Vishti",
        "Shakuni",
        "Chatushpada",
        "Naga",
        "Kintughna",
    ]
    if karana_name_clean in karana_seq:
        current_idx = karana_seq.index(karana_name_clean)
        # Next Karana if it is a moving one (0 to 6 cycle normally, but in absolute sequence 6 goes back to 0 within a half-lunar month, but structurally next in standard array is enough for sub-vehicle approximation)
        next_karana = karana_seq[0] if current_idx == 6 else karana_seq[current_idx + 1]

        # Fixed karanas (7 to 10) sequence linearly at month end
        if current_idx >= 7:
            if current_idx == 10:
                next_karana = "Bava"  # wraps around
            else:
                next_karana = karana_seq[current_idx + 1]
    else:
        next_karana = "Bava"

    sub_vehicle_data = SANKRANTI_VEHICLE_KARANA.get(
        next_karana, {"name": "Unknown", "prediction": "Prediction unavailable."}
    )

    return {
        "year": year,
        "ingress_moment": loc_dt.strftime("%d %B %Y, %I:%M %p"),
        "panchanga_at_ingress": {
            "vara": vara["name"],
            "tithi": tithi["name"],
            "tithi_category": tithi_cat,
            "nakshatra": f"{nakshatra} (Pada {pada})",
            "karana": karana_name,
            "navamsha_element": caste_element,
        },
        "sankranti_phala_comprehensive_forecast": {
            "general_name": {
                "name": phala_name_data["name"],
                "prediction": phala_name_data["prediction"],
            },
            "main_vehicle_vahana": {
                "name": vehicle_data["name"],
                "prediction": vehicle_data["prediction"],
            },
            "sub_vehicle_upavahana": {
                "name": sub_vehicle_data["name"],
                "prediction": sub_vehicle_data["prediction"],
            },
            "clothes_vastra": {
                "name": vastra_data["name"],
                "prediction": vastra_data["prediction"],
            },
            "weapon_ayudha": {
                "name": ayudha_data["name"],
                "prediction": ayudha_data["prediction"],
            },
            "food_bhakshana": {
                "name": bhakshana_data["name"],
                "prediction": bhakshana_data["prediction"],
            },
            "drink_paana": {
                "name": paana["name"],
                "prediction": paana["prediction"],
            },
            "caste_varna": {
                "name": varna_data["name"],
                "prediction": varna_data["prediction"],
            },
            "posture_avastha": {
                "name": avastha_data["name"],
                "prediction": avastha_data["prediction"],
            },
            "umbrella_chatra": {
                "name": chatra["name"],
                "prediction": chatra["prediction"],
            },
            "gaze_drishti": {
                "name": drishti["name"],
                "prediction": drishti["prediction"],
            },
            "direction_gaman": {
                "name": gaman["name"],
                "prediction": gaman["prediction"],
            },
            "minor_attributes": {
                "ornaments_bhushana": bhushana["name"],
                "scent_lepana": lepana["name"],
                "flowers_pushpa": pushpa["name"],
                "vessel_patra": patra["name"],
            },
        },
    }
