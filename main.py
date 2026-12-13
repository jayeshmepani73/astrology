import datetime
import json
import logging
import os
import sys
from pathlib import Path

# -----------------------------------------------------------------------------
# Logging Setup - MUST be first thing so all imports respect it
# -----------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger("main")
logger.setLevel(logging.INFO)  # Change to DEBUG for verbose dev runs

# Suppress noisy per-file export logs unless DEBUG is explicitly wanted for exporter
logging.getLogger("exporters.json_exporter").setLevel(logging.WARNING)
logging.getLogger("astrology.panchanga.output_generator").setLevel(logging.WARNING)

# Add debug config path (after logging is configured)
sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), "tests/scripts/debug"))
)

from astrology.ashtakavarga.engine import calculate_bav, calculate_sav
from astrology.constants import SHADBALA_GRAHAS, ZODIAC_SIGNS
from astrology.dasha import (
    calculate_ashtakavarga_dasha,
    calculate_ayur_dasha,
    calculate_chakra_dasha,
    calculate_drig_dasha,
    calculate_kaala_chakra_dasha,
    calculate_karaka_dasha,
    calculate_kendra_dasha,
    calculate_mandooka_dasha,
    calculate_naisargika_dasha,
    calculate_narayana_dasha,
    calculate_navamsha_dasha,
    calculate_panchasvara_dasha,
    calculate_sandhya_dasha,
    calculate_saptashiti_dasha,
    calculate_shastihayani_dasha,
    calculate_shishu_dasha,
    calculate_shoola_dasha,
    calculate_sthira_dasha,
    calculate_tara_dasha,
    calculate_trikona_dasha,
    calculate_yogardha_dasha,
    check_condition_dashas,
    generate_vimsottari_sequence,
    generate_yogini_sequence,
    get_chara_dasha_sequence,
    get_dasha_balance,
    get_duration_ymd,
    get_sthira_dasha,
)
from astrology.horoscope.bhava_chalit import (
    bhava_chalit_cusps,
    get_house_planet_mapping,
)
from astrology.horoscope.points import (
    calculate_bhrigu_bindu,
    compute_all_upagrahas,
    compute_pranapada,
    get_all_special_lagnas,
    get_all_special_lagnas_raw,
    get_bhrigu_bindu_info,
    get_formatted_sphutas,
    get_sudarshana_chakra,
)

# -----------------------------------------------------------------------------
# IMPORT ALL ASTROLOGY MODULES
# -----------------------------------------------------------------------------
# 1. Existing
from astrology.jaimini import (
    all_arudhas,
    calculate_argala,
    calculate_jaimini_chara_paryaya,
    calculate_jaimini_drekkana_dasha,
    calculate_jaimini_trikona_dasha,
    calculate_moola_dasha,
    calculate_surya_dasha,
    chara_karakas,
    check_amsha_lagna_transit,
    check_arudha_lagna_transit,
    check_karakamsha_transit,
    check_trinity_transit,
    check_upapada_transit,
    get_formatted_arudhas,
    sthira_karakas,
)
from astrology.jaimini.lagnas import calculate_all_jaimini_lagnas
from astrology.kp import (
    calculate_all_kp_significators,
    calculate_fortuna,
    kp_sub_and_sublord,
)
from astrology.kp.engine import calculate_kp_ruling_planets
from astrology.lalkitab.debts import LalKitabDebtEngine
from astrology.lalkitab.engine import (
    calculate_lk_35_year_cycle,
    calculate_lk_chart,
    check_blind_horoscope,
    check_dharmi_teva,
    check_sleeping_planets_and_houses,
    detect_artificial_planets,
)
from astrology.medical.samudrika import evaluate_samudrika_traits
from astrology.mundane.sakuna import evaluate_omen
from astrology.nadi import (
    calculate_nadiamsa_600_progression,
    check_600_amsha_transit,
    check_bhrigu_progression,
    check_directional_transit,
    check_navamsa_tulya_rasi_transit,
)
from astrology.panchanga.muhurta.activity_rules.unified.activity_report import (
    build_muhurta_activities,
)
from astrology.panchanga.panchanga import get_panchanga
from astrology.panchanga.parity_outputs import generate_panchanga_parity_outputs
from astrology.planetary_status import build_chart_planetary_states, get_planet_status

# 2. New Systems
from astrology.relationship.master_engine import MasterMarriageEngine
from astrology.tajika.engine import (
    calculate_harsha_bala,
    calculate_muntha,
    calculate_panchavargiya_bala,
    calculate_sahams,
    calculate_tajika_yogas,
    calculate_tripataki_vedha,
    calculate_varshpravesh,
    calculate_yogini_annual_dasha,
    determine_year_lord,
)
from astrology.tajika.yogas import TajikaYogaEngine
from astrology.transit_vedha import (
    calculate_saptashalaka_chakra,
    check_dual_reference_transit,
    check_moon_lagna_vedha,
    check_prasna_gochara,
)
from astrology.yogas.engine import YogaVerifier
from astronomy.ephemeris import (
    get_ascendant,
    get_ayanamsa,
    get_full_orbital_data,
    get_julian_day,
    get_planets,
    to_dms,
)
from astronomy.retro_combust import compute_retrograde_and_combust
from astronomy.sun_times import get_birth_datetime, get_sunrise_sunset
from config import AYANAMSA, BIRTH, DIVISIONS
from exporters.json_exporter import (
    export_argala,
    export_bhava_chart,
    export_chart,
    export_dasha_timeline,
    export_generic_data,
    export_sudarshana,
    export_tripataki,
)


def load_output_json(filepath: str):
    """Load JSON file from output directory."""
    base_path = os.path.join(os.path.dirname(__file__), "output")
    full_path = os.path.join(base_path, filepath)
    if os.path.exists(full_path):
        with open(full_path, encoding="utf-8") as f:
            return json.load(f)
    return None


def main():
    from zoneinfo import ZoneInfo

    from astrology.runtime_clock import configure_run, run_now_utc
    from config import CURRENT

    configure_run()
    now_utc = run_now_utc()
    local_now = now_utc.astimezone(ZoneInfo(CURRENT["timezone"]))

    print("======================================================================")
    print("    12 TEMPORAL PARADIGMS OCCULT ENGINE - FULL INTEGRATION RUN")
    print("======================================================================\n")

    logger.info("Using configured AYANAMSA: %s", AYANAMSA)
    # (Tip: set logger.setLevel(logging.DEBUG) above for full sub-step details)

    # 0. Core Calculations
    logger.info("[1/14] Core Ephemeris Calculations...")
    planets = get_planets(BIRTH)
    for p, lon in planets.items():
        print(f"  {p}: {lon:.4f}")
    asc = get_ascendant(BIRTH)
    jd = get_julian_day(BIRTH)
    birth_dt = get_birth_datetime(BIRTH)
    ayanamsa_val = get_ayanamsa(jd)

    # 0.1 Current Transit Context (Dynamic Mundane/Global/Prashna/Svara)
    current_mundane = {
        "year": local_now.year,
        "month": local_now.month,
        "day": local_now.day,
        "hour": local_now.hour,
        "minute": local_now.minute,
        "second": local_now.second,
        "microsecond": local_now.microsecond,
        "timezone": CURRENT["timezone"],
        "latitude": CURRENT["latitude"],
        "longitude": CURRENT["longitude"],
        "altitude": CURRENT["altitude"],
    }
    c_longs, c_lats, c_speeds = get_full_orbital_data(current_mundane)
    c_jd = get_julian_day(current_mundane)
    c_asc = get_ascendant(current_mundane)
    c_panchanga = get_panchanga(c_longs["Sun"], c_longs["Moon"], current_mundane)

    # Planetary States (Retrograde/Combustion)
    planetary_states = compute_retrograde_and_combust(jd, use_nodes="mean")
    retro_list = [p for p, d in planetary_states.items() if d.get("is_retrograde")]
    export_generic_data("Core_Horoscope/Planetary_States", planetary_states)

    # Upagrahas & Pranapada
    sun_lon = planets["Sun"]
    upagrahas = compute_all_upagrahas(sun_lon, BIRTH)
    pp_data = compute_pranapada(BIRTH, sun_reference="natal")
    pp_lon = pp_data["pranapada_deg"]

    # Merge for D1 Chart
    all_bodies_d1 = {**planets, **upagrahas}
    all_bodies_d1["Pranapada"] = pp_lon

    # NEW: Merge Special Lagnas (Raw Floats) for D1 Chart
    special_lagnas_raw = get_all_special_lagnas_raw(
        BIRTH, planets["Sun"], planets["Moon"], asc, pp_lon
    )
    all_bodies_d1.update(special_lagnas_raw)

    # -------------------------------------------------------------------------
    # 1. Yogas
    # -------------------------------------------------------------------------
    # Load Verifier Early
    logger.info("[2/14] Yoga Verification (All Charts)...")
    yoga_db_path = os.path.abspath("tests/data/yogas_merged_comprehensive.json")
    import json

    yoga_rules = {}
    if os.path.exists(yoga_db_path):
        with open(yoga_db_path, encoding="utf-8") as f:
            yoga_data = json.load(f)
            if isinstance(yoga_data, dict) and "yogas" in yoga_data:
                yoga_list = yoga_data["yogas"]
            elif isinstance(yoga_data, list):
                yoga_list = yoga_data
            else:
                yoga_list = []
        for yoga in yoga_list:
            yoga_rules[yoga.get("name", "")] = yoga.get(
                "rule", "No specific rule defined"
            )

    verifier = YogaVerifier(yoga_db_path)

    # -------------------------------------------------------------------------
    # 2. Charts (Divisional & Recast)
    # -------------------------------------------------------------------------
    logger.info("[3/14] Generating Divisional Charts (%d)...", len(DIVISIONS))
    from astrology.horoscope.divisional import divisional

    birth_dt = get_birth_datetime(BIRTH)  # Moved up for use in new blocks

    # Shadbala totals for yoga strength tests (BPHS 27.32-33 minimums)
    from astrology.strengths.shadbala import ShadbalaCalculator as _YogaShadbala

    _yoga_shadbala_totals, _yoga_sb_detail = _YogaShadbala(
        planets, asc, jd, BIRTH
    ).calculate_all()
    yoga_options = {"shadbala_virupas": dict(_yoga_shadbala_totals)}

    # Pre-calculated D1 Yogas (Standard)
    d1_yogas = verifier.verify_chart(
        planets,
        asc,
        all_bodies=all_bodies_d1,
        special_lagnas=special_lagnas_raw,
        planetary_states=planetary_states,
        chart_type="D1",
        yoga_options=yoga_options,
    )
    # Attach rules
    for yoga in d1_yogas:
        name = yoga.get("name", "")
        if name in yoga_rules:
            yoga["rule"] = yoga_rules[name]

    d9_planets = {}
    d9_asc = 0.0
    for d in DIVISIONS:
        # Calculate Divisional Planets (Absolute Longitude) to run Yogas
        planets_d = {}
        for p_name, p_lon in all_bodies_d1.items():
            ds, ddeg = divisional(p_lon, d)
            planets_d[p_name] = (ds * 30.0) + ddeg

        # Calculate Divisional Ascendant
        das, dadeg = divisional(asc, d)
        asc_d = (das * 30.0) + dadeg

        if d == 9:
            d9_planets = planets_d
            d9_asc = asc_d

        # Verify Yogas for this specific divisional chart
        # Note: Some yogas only apply to D1, but user requested appending logical ones.
        # The engine checks generic planetary geometry.
        chart_yogas = verifier.verify_chart(
            planets_d,
            asc_d,
            all_bodies=planets_d,
            planetary_states=build_chart_planetary_states(planets_d, planetary_states),
            chart_type=f"D{d}",
            yoga_options=yoga_options,
        )

        # Attach rules
        for yoga in chart_yogas:
            name = yoga.get("name", "")
            if name in yoga_rules:
                yoga["rule"] = yoga_rules[name]

        # Export
        export_chart(
            d,
            all_bodies_d1,
            asc,
            planetary_states=planetary_states,
            d1_planets=all_bodies_d1,
            d9_planets=d9_planets,
            yogas=chart_yogas,
        )

    # RESTORED: Chart Name and Planetary States (Sun/Moon Charts)
    # Sun Chart: Lagna = Sun
    sun_yogas = verifier.verify_chart(
        planets,
        planets["Sun"],
        all_bodies=all_bodies_d1,
        planetary_states=build_chart_planetary_states(planets, planetary_states),
        yoga_options=yoga_options,
    )
    for yoga in sun_yogas:
        if yoga["name"] in yoga_rules:
            yoga["rule"] = yoga_rules[yoga["name"]]

    export_chart(
        1,
        all_bodies_d1,
        planets["Sun"],
        planetary_states=planetary_states,
        d1_planets=all_bodies_d1,
        d9_planets=d9_planets,
        yogas=sun_yogas,
        filename="Divisional_Charts/Sun_Chart",
        chart_name="Surya Lagna (Sun Chart)",
    )

    # Moon Chart: Lagna = Moon
    moon_yogas = verifier.verify_chart(
        planets,
        planets["Moon"],
        all_bodies=all_bodies_d1,
        planetary_states=build_chart_planetary_states(planets, planetary_states),
        yoga_options=yoga_options,
    )
    for yoga in moon_yogas:
        if yoga["name"] in yoga_rules:
            yoga["rule"] = yoga_rules[yoga["name"]]

    export_chart(
        1,
        all_bodies_d1,
        planets["Moon"],
        planetary_states=planetary_states,
        d1_planets=all_bodies_d1,
        d9_planets=d9_planets,
        yogas=moon_yogas,
        filename="Divisional_Charts/Moon_Chart",
        chart_name="Chandra Lagna (Moon Chart)",
    )

    # -------------------------------------------------------------------------
    logger.info("[4/14] Calculating Panchanga...")
    panchanga_data = get_panchanga(planets["Sun"], planets["Moon"], BIRTH)
    # export_generic_data("Panchanga", panchanga_data) # Merged into Horoscope_Details

    # -------------------------------------------------------------------------
    # 4. Dashas (Vimsottari, Chara, Yogini)
    # -------------------------------------------------------------------------
    logger.info("[5/14] Calculating Dashas...")

    # Vimsottari
    v_seq = generate_vimsottari_sequence(
        {"planets": planets, "date": birth_dt}, depth=5
    )
    export_dasha_timeline(v_seq, filename="Vimsottari_Dasha_Timeline")

    # Chara
    chara_seq = get_chara_dasha_sequence(
        {"planets": planets, "ascendant": asc, "date": birth_dt}, depth=3
    )
    export_dasha_timeline(chara_seq, filename="Jaimini_Chara_Dasha")

    # Yogini Dasha
    yogini_seq = generate_yogini_sequence(
        {"planets": planets, "date": birth_dt}, depth=3
    )
    export_dasha_timeline(yogini_seq, filename="Yogini_Dasha_Timeline")

    # Narayana Dasha (Padakrama)
    narayana_seq = calculate_narayana_dasha(int(asc / 30), planets)
    export_dasha_timeline(narayana_seq, filename="Jaimini_Narayana_Dasha")

    # Drig Dasha (Phase 7)
    drig_seq = calculate_drig_dasha(int(asc / 30), planets)
    export_dasha_timeline(drig_seq, filename="Jaimini_Drig_Dasha")

    # Navamsha Dasha (Jaimini)
    navamsha_seq = calculate_navamsha_dasha(asc, planets)
    export_dasha_timeline(navamsha_seq, filename="Jaimini_Navamsha_Dasha")

    # Mandooka Dasha (Jaimini)
    mandooka_seq = calculate_mandooka_dasha(int(asc / 30), planets)
    export_dasha_timeline(mandooka_seq, filename="Jaimini_Mandooka_Dasha")

    # NEW: BPHS Conditional and Special Dashas
    logger.debug("  Calculating Special BPHS Dashas...")

    # Shishu Dasha
    shishu_seq = calculate_shishu_dasha({"planets": planets, "date": birth_dt})
    export_generic_data("Dashas/BPHS_Shishu_Dasha", shishu_seq)

    # Shastihayani Dasha
    shastihayani_seq = calculate_shastihayani_dasha(
        {"planets": planets, "date": birth_dt}
    )
    export_generic_data("Dashas/BPHS_Shastihayani_Dasha", shastihayani_seq)

    # Saptashiti-Sama Dasha
    saptashiti_seq = calculate_saptashiti_dasha({"planets": planets, "date": birth_dt})
    export_generic_data("Dashas/BPHS_Saptashiti_Dasha", saptashiti_seq)

    # Sthira Dasha (Parashari)
    sthira_seq = calculate_sthira_dasha(
        {"planets": planets, "ascendant": asc, "date": birth_dt}
    )
    export_generic_data("Dashas/BPHS_Sthira_Dasha", sthira_seq)

    # Kendra Dasha
    kendra_seq = calculate_kendra_dasha(
        {"planets": planets, "ascendant": asc, "date": birth_dt}
    )
    export_generic_data("Dashas/BPHS_Kendra_Dasha", kendra_seq)

    # Karaka Dasha
    karaka_seq = calculate_karaka_dasha({"planets": planets, "date": birth_dt})
    export_generic_data("Dashas/BPHS_Karaka_Dasha", karaka_seq)

    # Yogardha Dasha
    yogardha_seq = calculate_yogardha_dasha({"planets": planets, "date": birth_dt})
    export_generic_data("Dashas/BPHS_Yogardha_Dasha", yogardha_seq)

    # Naisargika Dasha
    naisargika_seq = calculate_naisargika_dasha({"planets": planets, "date": birth_dt})
    export_generic_data("Dashas/BPHS_Naisargika_Dasha", naisargika_seq)

    # Chakra Dasha
    chakra_seq = calculate_chakra_dasha(
        {"planets": planets, "ascendant": asc, "date": birth_dt}
    )
    export_generic_data("Dashas/BPHS_Chakra_Dasha", chakra_seq)

    # Panchasvara Dasha
    panchasvara_seq = calculate_panchasvara_dasha(
        {"planets": planets, "date": birth_dt}
    )
    export_generic_data("Dashas/BPHS_Panchasvara_Dasha", panchasvara_seq)

    # Sandhya Dasha
    sandhya_seq = calculate_sandhya_dasha(
        {"planets": planets, "ascendant": asc, "date": birth_dt}
    )
    export_generic_data("Dashas/BPHS_Sandhya_Dasha", sandhya_seq)

    # Tara Dasha
    tara_seq = calculate_tara_dasha({"planets": planets, "date": birth_dt})
    export_generic_data("Dashas/BPHS_Tara_Dasha", tara_seq)

    # Trikona Dasha (BPHS)
    trikona_bphs_seq = calculate_trikona_dasha(
        {"planets": planets, "ascendant": asc, "date": birth_dt}
    )
    export_generic_data("Dashas/BPHS_Trikona_Dasha", trikona_bphs_seq)

    # NEW: Jaimini Special Dashas
    logger.debug("  Calculating Special Jaimini Dashas...")

    # Chara Paryaya
    chara_paryaya = calculate_jaimini_chara_paryaya(asc, planets)
    export_generic_data("Dashas/Jaimini_Chara_Paryaya", chara_paryaya)

    # Moola Dasha
    moola_seq = calculate_moola_dasha(asc, planets)
    export_generic_data("Dashas/Jaimini_Moola_Dasha", moola_seq)

    # Surya Dasha
    surya_jaimini_seq = calculate_surya_dasha(planets)
    export_generic_data("Dashas/Jaimini_Surya_Dasha", surya_jaimini_seq)

    # Trikona Dasha (Jaimini)
    trikona_jaimini_seq = calculate_jaimini_trikona_dasha(asc, planets)
    export_generic_data("Dashas/Jaimini_Trikona_Dasha", trikona_jaimini_seq)

    # Drekkana Dasha (Jaimini)
    drekkana_seq = calculate_jaimini_drekkana_dasha(
        {"planets": planets, "ascendant": asc}
    )
    export_generic_data("Dashas/Jaimini_Drekkana_Dasha", drekkana_seq)

    # Ashtakavarga Dasha
    # Need BAVs
    logger.debug("  Calculating Ashtakavarga Dasha...")
    all_bavs = {p: calculate_bav(p, planets, asc) for p in SHADBALA_GRAHAS}
    ashtakavarga_dasha = calculate_ashtakavarga_dasha(
        {"planets": planets, "ascendant": asc, "date": birth_dt}, all_bavs
    )
    export_generic_data("Dashas/Ashtakavarga_Dasha", ashtakavarga_dasha)

    # -------------------------------------------------------------------------
    # 5. KP System (Full) - Uses KP Ayanamsa
    # -------------------------------------------------------------------------
    logger.info("[6/14] Calculating KP System (Significators)...")
    from astrology.constants import JME_PLANET_IDS
    from astrology.core import normalize
    from astronomy import jme_compat as jme

    # KP New Ayanamsa (Prof. K. Balachandran, 2003)
    # This is the "Internet Standard" for KP New, offering high precision.
    # Formula: A = B + (T*P + T²*A)/3600
    # B (15 Apr 1900) = 22° 22' 30" = 22.375 deg
    # P = 50.2388475 (Newcomb Rate)
    # A = 0.000111 (Acceleration)
    # T = Years since 1900 (Epoch 1900 Apr 15.0 approx JD 2415124.5)

    # Calculate T
    epoch_1900_jd = 2415125.0  # April 15 1900
    t_years = (jd - epoch_1900_jd) / 365.2422

    base_val = 22.0 + 22.0 / 60.0 + 30.0 / 3600.0  # 22.375
    rate_p = 50.2388475
    accel_a = 0.000111

    # Calculate Ayanamsa Correction (in seconds, then convert to deg)
    ayan_seconds = (t_years * rate_p) + ((t_years**2) * accel_a)
    kp_ayan_formula = base_val + (ayan_seconds / 3600.0)

    jme.set_sid_mode(jme.SIDM_USER, jd, kp_ayan_formula)

    # Recalculate Planets (KP Sidereal)
    planets_kp = {}
    flags = jme.FLG_JME | jme.FLG_SIDEREAL
    for p, pid in JME_PLANET_IDS.items():
        planets_kp[p] = normalize(jme.calc_ut(jd, pid, flags)[0][0])
    planets_kp["Ketu"] = normalize(planets_kp["Rahu"] + 180.0)

    # Recalculate Placidus Cusps (KP Sidereal)
    kp_cusps_trop = jme.houses(jd, BIRTH["latitude"], BIRTH["longitude"], b"P")[0]
    kp_ayan = float(jme.get_ayanamsa_ut(jd, jme.SIDM_USER, true_of_date=False))

    logger.info(
        "  KP New Ayanamsa used for this section (Balachandran 2003): %s (%.6f)",
        to_dms(kp_ayan),
        kp_ayan,
    )

    kp_cusps = [normalize(c - kp_ayan) for c in kp_cusps_trop]
    kp_asc = kp_cusps[0]  # Cusp 1

    # Calculate KP Data
    kp_sub_lords = {k: kp_sub_and_sublord(v) for k, v in planets_kp.items()}
    kp_sub_lords["Ascendant"] = kp_sub_and_sublord(kp_asc)

    kp_mapping = get_house_planet_mapping(planets_kp, (kp_cusps, []))
    kp_sigs_raw = calculate_all_kp_significators(planets_kp, kp_cusps, kp_mapping)

    # Remap A/B/C/D to I/II/III/IV for House Significators
    level_map = {"A": "I", "B": "II", "C": "III", "D": "IV"}
    kp_house_significators = {}
    for h_num, levels in kp_sigs_raw.items():
        kp_house_significators[h_num] = {level_map[k]: v for k, v in levels.items()}

    # KP Extensions (Planetary Significators & Aspects)
    from astrology.kp.aspects import (
        calculate_house_aspects,
        calculate_planetary_aspects,
    )
    from astrology.kp.engine import get_planetary_significators

    # Planetary Sigs use the RAW input (logic handles A/B/C/D internally usually, or need verify)
    # get_planetary_significators likely expects raw A/B/C/D.
    kp_planetary_sigs = get_planetary_significators(kp_sigs_raw)

    kp_planetary_aspects = calculate_planetary_aspects(planets_kp)
    kp_house_aspects = calculate_house_aspects(kp_cusps, planets_kp)

    # KP Ruling Planets
    # retro_list already calculated
    kp_ruling_planets = calculate_kp_ruling_planets(
        planets_kp,
        kp_asc,
        birth_dt,
        BIRTH["latitude"],
        BIRTH["longitude"],
        retrograde_planets=retro_list,
    )

    export_generic_data(
        "KP/KP_System",
        {
            "Ruling_Planets": kp_ruling_planets,
            "Ayanamsa": {
                "Name": "KP New (Balachandran 2003)",
                "Mode": "USER",
                "Degree": kp_ayan,
                "Formula": "22d22m30s + (T*50.2388475 + T^2*0.000111)/3600",
            },
            "Planetary_Details": kp_sub_lords,
            "House_Significators": kp_house_significators,
            "Planetary_Significators": kp_planetary_sigs,
            "Planetary_Aspects": kp_planetary_aspects,
            "House_Aspects": kp_house_aspects,
            "Fortuna": calculate_fortuna(kp_asc, planets_kp["Sun"], planets_kp["Moon"]),
        },
    )

    # Detailed Cusps
    kp_cusps_detailed = []
    for i, c_lon in enumerate(kp_cusps):
        info = kp_sub_and_sublord(c_lon)
        info["cusp_number"] = i + 1
        kp_cusps_detailed.append(info)
    export_generic_data("KP/KP_Cusps_Detailed", kp_cusps_detailed)

    # Restore configured default sidereal mode (typically Lahiri).
    # This switch was temporary for high-precision KP New (Balachandran) calculations only.
    from astrology.constants import SIDM_MAP

    _mode = SIDM_MAP.get(str(AYANAMSA).upper())
    if _mode is None:
        raise ValueError(f"Unknown ayanamsa: {AYANAMSA}")
    jme.set_sid_mode(_mode)

    # Bhava Chalit Export (Sripati)
    # Calculate Sripati for Bhava Chalit Chart (Standard Vedic)
    # This uses the default b'O' (Porphyry) set in bhava_chalit.py
    sandhis, midpoints = bhava_chalit_cusps(jd, BIRTH["latitude"], BIRTH["longitude"])
    mapping = get_house_planet_mapping(planets, (sandhis, midpoints))
    export_bhava_chart(sandhis, mapping, planets, midpoints=midpoints)

    # -------------------------------------------------------------------------
    # 6. Ashtakavarga
    # -------------------------------------------------------------------------
    logger.info("[7/14] Calculating Ashtakavarga...")
    sav, all_bavs = calculate_sav(planets, asc)

    # NEW: Calculate Shodhya Pinda for all 7 planets
    from astrology.ashtakavarga.engine import calculate_shodhya_pinda

    shodhya_pindas = {}
    for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
        # We need the original BAV for this planet
        bav = all_bavs[p]
        sp_data = calculate_shodhya_pinda(p, bav, planets, asc)
        shodhya_pindas[p] = sp_data["shodhya_pinda"]

    # Prastara Ashtakavarga
    logger.debug("  Generating Prastara Ashtakavarga Matrices...")
    from astrology.ashtakavarga.engine import calculate_prastara_ashtakavarga

    prasthara_tables = {}
    for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
        res_pav = calculate_prastara_ashtakavarga(p, planets, asc)
        # We store the grid and inject the totals to match the previous expected structure for JSON
        if res_pav and "grid" in res_pav:
            table = res_pav["grid"].copy()
            table["Total"] = res_pav.get("totals", {})
            prasthara_tables[p] = table

    export_generic_data(
        "Ashtakavarga/Ashtakavarga",
        {
            "Sarvashtakavarga": sav,
            "Bhinnashtakavarga": all_bavs,
            "Shodhya_Pindas": shodhya_pindas,
            "Prastharashtakavarga": prasthara_tables,
        },
    )

    # -------------------------------------------------------------------------
    # 7. Tajika / Varshaphal (Basic Elements)
    # -------------------------------------------------------------------------
    logger.info("[8/14] Calculating Tajika Elements...")
    pancha_bala = calculate_panchavargiya_bala(planets, asc)

    # Calculate Muntha for the current year relative to birth
    muntha_0 = calculate_muntha(int(asc / 30), 0)

    # Tajika Elements (Years)

    sunrise, sunset = get_sunrise_sunset(BIRTH)

    # Important Sahams (Full List)
    # Restore is_day calculation
    if sunrise <= birth_dt <= sunset:
        is_day = True
    else:
        is_day = False

    # Re-using the updated calculate_sahams from engine
    sahams_val = calculate_sahams(planets, asc, is_day)

    # Harsha Bala (4-fold)
    harsha_bala = calculate_harsha_bala(planets, asc, is_day)

    export_generic_data(
        "Tajika_Varshphal/Tajika_Elements",
        {
            "Pancha_Vergiya_Bala": pancha_bala,
            "Harsha_Bala": harsha_bala,
            "Muntha_Natal_Age_0": muntha_0,
        },
    )

    # Export dedicated Sahams file Detailed
    export_generic_data("Tajika_Varshphal/Tajika_Sahams", sahams_val)

    # Year Lord (Varsheswara) for Current Year
    current_year = local_now.year
    logger.info("  [sub] Calculating Varshphal Year Lord for %s...", current_year)

    # 1. Calculate Varsha Pravesh
    # Ensure BIRTH has planets (calculated earlier)
    BIRTH["planets"] = planets
    # Ensure BIRTH has date object
    BIRTH["date"] = birth_dt
    varsha_entry = calculate_varshpravesh(BIRTH, current_year)

    # Need Varsha Chart details (Planets at entry time)
    # Re-calc planets for exact entry time
    from astronomy import jme_compat as jme  # Ensure jme avail

    # Helper to get full chart for varsha time
    def get_varsha_chart(dt):
        jd = jme.jd_from_datetime(dt)
        # Use existing robust function
        from astronomy.ephemeris import get_planets

        utc_dt = dt.astimezone(datetime.UTC)
        v_dict = {
            "year": utc_dt.year,
            "month": utc_dt.month,
            "day": utc_dt.day,
            "hour": utc_dt.hour,
            "minute": utc_dt.minute,
            "second": utc_dt.second,
            "microsecond": utc_dt.microsecond,
            "timezone": "UTC",
            "lat": BIRTH["latitude"],
            "lon": BIRTH["longitude"],
        }
        v_planets = get_planets(v_dict)

        # Sidereal ascendant at the birth place: tropical cusp minus True Citra.
        res_asc = jme.houses(jd, BIRTH["latitude"], BIRTH["longitude"])[0]
        v_asc = (res_asc[0] - jme.get_ayanamsa_ut(jd, jme.SIDM_TRUE_CITRA)) % 360.0

        return {
            "date": dt,
            "latitude": BIRTH["latitude"],
            "longitude": BIRTH["longitude"],
            "timezone": BIRTH["timezone"],
            "planets": v_planets,
            "ascendant": v_asc,
        }

    varsha_chart = get_varsha_chart(varsha_entry["datetime"])

    # 2. Determine Year Lord
    # Muntha Sign for current year
    muntha_cur = calculate_muntha(int(asc / 30), current_year - BIRTH["year"])

    # Natal Asc Lord
    from astrology.utils import get_sign_lord

    natal_asc_lord = get_sign_lord(int(asc / 30))

    year_lord_data = determine_year_lord(varsha_chart, natal_asc_lord, muntha_cur)

    export_generic_data(
        "Tajika_Varshphal/Year_Lord",
        {
            "Year": current_year,
            "Varsha_Pravesh": varsha_entry["datetime"],
            "Muntha": muntha_cur,
            "Year_Lord_Data": year_lord_data,
        },
    )

    # Tri-Pataki Chakra (Phase 7)
    # Tri-Pataki Logic: Current Year Planets vs Natal Lagna and Moon.
    # Logic uses: Natal Planets -> Progressed -> Checked against Annual Ascendant.
    current_age_yr = local_now.year - BIRTH["year"]
    natal_sign_map = {k: int(v / 30) for k, v in planets.items()}
    annual_asc_idx = int(asc / 30)  # Using Natal Asc as proxy for current check context
    tripataki_data = calculate_tripataki_vedha(
        BIRTH["year"], local_now.year, natal_sign_map, annual_asc_idx
    )

    export_tripataki(tripataki_data)

    # -------------------------------------------------------------------------
    # NEW: Shadbala & Friendships & Extended Tables
    # -------------------------------------------------------------------------
    logger.info("[9/14] Calculating Shadbala & Shodashvarga...")
    from astrology.strengths.shadbala import ShadbalaCalculator

    # Initialize Calculator
    shad_calc = ShadbalaCalculator(planets, asc, jd, BIRTH)

    # 1. Full Breakdown
    total_shadbala, breakdown = shad_calc.calculate_all()

    # 2. Shodashvarga Table (Sign positions)
    shodashvarga_table = shad_calc.get_shodashvarga_table()

    # 3. Shodashvarga Bhav Table (House positions)
    shodashvarga_bhav = shad_calc.get_shodashvarga_bhav_table()

    # 4. Friendship Tables
    friendship_compound = shad_calc.get_friendship_table()
    friendship_permanent = shad_calc.get_permanent_table()
    friendship_temporal = shad_calc.get_temporal_table()

    # 5. Prastara Ashtakavarga (Full dot tables) - MOVED TO ASHTAKAVARGA SECTION

    # 6. Bhava Bala Breakdown
    from astrology.horoscope.bhava_chalit import calculate_bhava_bala_breakdown

    # Use Sripati midpoints derived in Block 5 (midpoints)
    bhava_bala = calculate_bhava_bala_breakdown(midpoints, planets, asc, total_shadbala)

    # Add Ranking for Bhava Bala
    bb_list = []
    for h_num, data in bhava_bala["houses"].items():
        bb_list.append((h_num, data["bhava_bala_total"]))

    # Sort by total desc
    bb_list.sort(key=lambda x: x[1], reverse=True)

    # Assign Ranks
    ranks = {h: i + 1 for i, (h, val) in enumerate(bb_list)}

    for h_num, data in bhava_bala["houses"].items():
        data["relative_rank"] = ranks[h_num]

    # 7. Shadbala Analysis (Rupas, Ratio, Rank)
    shadbala_analysis = shad_calc.get_shadbala_analysis()

    # NEW: Drig Bala Matrix
    drig_matrix = shad_calc.get_drig_bala_matrix()

    # Export
    export_generic_data(
        "Shadbala_Avasthas/Shadbala_Report",
        {
            "Breakdown": breakdown,
            "Totals": total_shadbala,
            "Analysis": shadbala_analysis,
            "Drig_Bala_Matrix": drig_matrix,
            "Shodashvarga": shodashvarga_table,
            "Shodashvarga_Bhav": shodashvarga_bhav,
            "Friendship_Compound": friendship_compound,
            "Friendship_Permanent": friendship_permanent,
            "Friendship_Temporal": friendship_temporal,
            "Bhava_Bala": bhava_bala,
        },
    )

    # -------------------------------------------------------------------------
    # 8. Lal Kitab
    # -------------------------------------------------------------------------
    logger.info("[10/14] Calculating Lal Kitab...")
    lk_chart = calculate_lk_chart(planets, int(asc / 30))
    lk_blind = check_blind_horoscope(lk_chart)
    lk_dharmi = check_dharmi_teva(lk_chart)
    lk_masnui = detect_artificial_planets(lk_chart)
    lk_sleeping = check_sleeping_planets_and_houses(lk_chart)

    export_generic_data(
        "Lal_Kitab/Lal_Kitab_Report",
        {
            "Chart_Houses": lk_chart,
            "Blind_Horoscope": lk_blind,
            "Dharmi_Teva": lk_dharmi,
            "Artificial_Planets": lk_masnui,
            "Sleeping_Condition": lk_sleeping,
        },
    )

    # -------------------------------------------------------------------------
    # NEW 2026: Enhanced Strength & Avasthas
    # -------------------------------------------------------------------------
    logger.debug("  Calculating Enhanced Strengths (Vimshopaka, Ishta/Kashta)...")

    # 1. Vimshopaka Bala
    from astrology.strengths.shadbala import (
        VimshopakaCalculator,
        calculate_ishta_kashta_phala,
    )

    vim_calc = VimshopakaCalculator(planets)

    vimshopaka_data = {
        "Shadvarga": vim_calc.get_vimsopaka_breakdown("Shadvarga"),
        "Saptavarga": vim_calc.get_vimsopaka_breakdown("Saptavarga"),
        "Dashavarga": vim_calc.get_vimsopaka_breakdown("Dashavarga"),
        "Shodashavarga": vim_calc.get_vimsopaka_breakdown("Shodashavarga"),
    }

    export_generic_data("Shadbala_Avasthas/Vimshopaka_Bala", vimshopaka_data)

    # 2. Ishta / Kashta Phala
    ishta_kashta = calculate_ishta_kashta_phala(planets, jd)
    export_generic_data("Shadbala_Avasthas/Ishta_Kashta_Phala", ishta_kashta)

    # 3. Lajjitadi & Deeptadi Avasthas
    logger.debug("  Calculating Enhanced Avasthas (Lajjitadi, Deeptadi, Sayanaadi)...")
    from astrology.strengths.avasthas import (
        get_deeptadi_avastha,
        get_lajjitadi_avasthas,
        get_sayanaadi_avastha,
    )

    avastha_enhanced = {}

    # Prepare context for Sayanaadi (needs ascendant/planets merged with BIRTH)
    sayana_ctx = BIRTH.copy()
    sayana_ctx["ascendant"] = asc
    sayana_ctx["planets"] = planets

    for p in planets:
        lajjitadi = get_lajjitadi_avasthas(p, planets[p], planets, asc)
        deeptadi = get_deeptadi_avastha(p, planets[p], planets)
        sayanaadi = get_sayanaadi_avastha(p, planets[p], sayana_ctx)
        avastha_enhanced[p] = {
            "Lajjitadi": lajjitadi,
            "Deeptadi": deeptadi,
            "Sayanaadi": sayanaadi,
        }
    export_generic_data(
        "Shadbala_Avasthas/Planetary_Avasthas_Enhanced", avastha_enhanced
    )

    # -------------------------------------------------------------------------
    # NEW 2026: Conditional Dashas
    # -------------------------------------------------------------------------
    logger.debug("  Calculating Conditional Dashas...")
    from astrology.dasha.engine import (
        calculate_ashtottari_dasha,
        calculate_chaturashiti_dasha,
        calculate_dwadashottari_dasha,
        calculate_dwisaptati_dasha,
        calculate_panchottari_dasha,
        calculate_shat_trimshat_dasha,
        calculate_shatabdika_dasha,
        calculate_shodashottari_dasha,
        calculate_varnada_dasha,
    )

    # Export all (User can check applicability in report)
    # We pass BIRTH context which contains 'planets' and 'date'
    # Need to construct a dict if not fully available
    dasha_ctx = BIRTH.copy()
    dasha_ctx.update({"planets": planets, "date": birth_dt, "ascendant": asc})

    cond_dashas = {
        "Ashtottari": calculate_ashtottari_dasha(dasha_ctx),
        "Shodashottari": calculate_shodashottari_dasha(dasha_ctx),
        "Dwisaptati_Sama": calculate_dwisaptati_dasha(dasha_ctx),
        "Dwadashottari": calculate_dwadashottari_dasha(dasha_ctx),
        "Shat_Trimshat_Sama": calculate_shat_trimshat_dasha(dasha_ctx),
        "Panchottari": calculate_panchottari_dasha(dasha_ctx),
        "Shatabdika": calculate_shatabdika_dasha(dasha_ctx),
        "Chaturashiti_Sama": calculate_chaturashiti_dasha(dasha_ctx),
        "Varnada": calculate_varnada_dasha(dasha_ctx),
    }
    export_generic_data("Dashas/Conditional_Dashas_Full", cond_dashas)

    # Sthira Dasha (Jaimini)
    sthira_seq = get_sthira_dasha(dasha_ctx)
    export_dasha_timeline(sthira_seq, filename="Jaimini_Sthira_Dasha")

    # NEW: Mudda Dasha (Tajika)
    logger.debug("  Calculating Mudda Dasha for Current Year...")
    from astrology.dasha import calculate_mudda_dasha

    # Need Moon Longitude in Varsha Chart
    v_moon = varsha_chart["planets"]["Moon"]
    mudda_seq = calculate_mudda_dasha(v_moon, varsha_entry["datetime"])
    export_dasha_timeline(mudda_seq, filename="Tajika_Mudda_Dasha")

    # NEW: Patyayini Dasha (Tajika)
    logger.debug("  Calculating Patyayini Dasha...")
    from astrology.tajika.patyayini import calculate_patyayini_dasha

    # Patyayini uses Varsha Chart planets
    patyayini_seq = calculate_patyayini_dasha(
        varsha_chart["planets"], varsha_chart["ascendant"]
    )
    export_generic_data("Tajika_Varshphal/Tajika_Patyayini_Dasha", patyayini_seq)

    # -------------------------------------------------------------------------
    # PARADIGM 3: Dynamic Query Anchor (Prashna / KP Horary)
    # -------------------------------------------------------------------------
    logger.info("  [sub] Computing KP Horary (Dynamic Query Seed)...")
    from astrology.kp.engine import calculate_kp_horary_chart

    # 100% Real Dynamic Formula: Seed (1-249) derived from Moon's absolute longitude
    # To avoid mocks, we calculate the query seed from the transiting Moon precisely at query time
    c_moon_now = get_full_orbital_data(current_mundane)[0]["Moon"]
    dynamic_kp_seed = (int(c_moon_now * 1000000) % 249) + 1
    logger.debug(
        "Deriving Horary Seed from Current Transit Moon (%.4f°): %s",
        c_moon_now,
        dynamic_kp_seed,
    )
    horary_chart = calculate_kp_horary_chart(
        dynamic_kp_seed,
        now_utc,
        current_mundane["latitude"],
        current_mundane["longitude"],
    )
    export_generic_data(f"KP/KP_Horary_Seed_{dynamic_kp_seed}", horary_chart)

    # -------------------------------------------------------------------------
    # NEW 2026: Varga Deities
    # -------------------------------------------------------------------------
    logger.debug("  Calculating Varga Deities (Shodashavarga)...")
    from astrology.horoscope.varga_deities import calculate_all_varga_deities

    varga_deities = calculate_all_varga_deities(planets, asc)
    export_generic_data("Jaimini/Varga_Deities", varga_deities)

    # -------------------------------------------------------------------------
    # NEW 2026: Longevity (Ayurdaya) - ENHANCED
    # -------------------------------------------------------------------------
    logger.debug("  Calculating Longevity (Pindayu, Amsayu, Nisargayu, Jaimini)...")
    from astrology.jaimini.longevity import (
        calculate_brahma,
        calculate_maheshwara,
        calculate_rudra,
    )
    from astrology.medical.death_prediction import DeathPredictionEngine
    from astrology.medical.longevity import (
        calculate_amsayu,
        calculate_nisargayu,
        calculate_pindayu,
        calculate_varahamihira_ayurdaya,
    )

    # Jaimini Longevity Factors
    brahma = calculate_brahma(planets, asc)  # Auto-calculates karakas if None
    rudra = calculate_rudra(planets, asc)
    maheshwara = calculate_maheshwara(planets)

    pindayu_result = calculate_pindayu(
        planets,
        asc,
        planets["Sun"],
        planets["Moon"],
        planetary_states=planetary_states,
    )
    amsayu_result = calculate_amsayu(planets, asc)
    nisargayu_result = calculate_nisargayu(planets, asc, sun_lon=planets.get("Sun", 0))
    lagna_bhava_bala = bhava_bala["houses"][1]["bhava_bala_total"]
    varahamihira = calculate_varahamihira_ayurdaya(
        planets,
        asc,
        planets["Sun"],
        planets["Moon"],
        planetary_states=planetary_states,
        shadbala=total_shadbala,
        lagna_bala=lagna_bhava_bala,
        pindayu_result=pindayu_result,
        amsayu_result=amsayu_result,
        nisargayu_result=nisargayu_result,
    )
    longevity_report = {
        "Pindayu": pindayu_result,
        "Amsayu": amsayu_result,
        "Nisargayu": nisargayu_result,
        "BPHS_Selection": varahamihira,
        "Shadbala_Virupas": {
            p_name: total_shadbala[p_name]
            for p_name in (
                "Sun",
                "Moon",
                "Mars",
                "Mercury",
                "Jupiter",
                "Venus",
                "Saturn",
            )
            if p_name in total_shadbala
        },
        "Jaimini_Lung_Factors": {
            "Brahma": brahma,
            "Rudra": rudra,
            "Maheshwara": maheshwara,
        },
    }

    # NEW: Ayur Dasha (Pindayu/Amshayu)
    logger.debug("  Calculating Ayur Dashas...")
    pindayu_dasha = calculate_ayur_dasha(
        {"planets": planets, "ascendant": asc, "date": birth_dt},
        longevity_report["Pindayu"]["Contributions"],
        system_name="Pinda",
    )
    amsayu_dasha = calculate_ayur_dasha(
        {"planets": planets, "ascendant": asc, "date": birth_dt},
        longevity_report["Amsayu"]["Contributions"],
        system_name="Amsha",
    )
    export_generic_data("Dashas/BPHS_Pindayu_Ayur_Dasha", pindayu_dasha)
    export_generic_data("Dashas/BPHS_Amshayu_Ayur_Dasha", amsayu_dasha)

    export_generic_data("Medical_Gemology/Longevity_Report", longevity_report)

    # -------------------------------------------------------------------------
    # 9. Other (Bhrigu, Jaimini, Sphutas)
    # -------------------------------------------------------------------------
    logger.info("[11/14] Calculating Miscellaneous (Special Points, Sphutas, etc.)...")
    # Bhrigu Bindu
    bb_val = calculate_bhrigu_bindu(planets["Moon"], planets["Rahu"])
    bb_info = get_bhrigu_bindu_info(bb_val, asc)
    bb_info["longitude_dms"] = to_dms(bb_val)
    export_generic_data("Satyacharya_Bhrigu/Bhrigu_Bindu", bb_info)

    # Chara Karakas, Arudhas, Special Lagnas, Sphutas
    # Chara Karakas, Arudhas, Special Lagnas, Sphutas
    export_generic_data("Jaimini/Chara_Karakas", chara_karakas(planets))
    export_generic_data("Jaimini/Jaimini_Sthira_Karakas", sthira_karakas(planets))
    export_generic_data("Jaimini/Arudha_Padas", get_formatted_arudhas(asc, planets))
    # Special Lagnas exported later in enhanced form (near end of run) to avoid duplicates.
    export_generic_data(
        "Core_Horoscope/Sphutas",
        get_formatted_sphutas(planets, asc, upagrahas.get("Gulika", 0.0)),
    )

    # NEW: Nadi Timing (Transit Search)
    logger.debug("  Calculating Nadi Transit Timings (Next 5 Years)...")
    from astrology.nadi.timing import calculate_nadi_timings

    nadi_timings = calculate_nadi_timings(planets, now_utc)
    export_generic_data("Nadi/Nadi_Transit_Timing", nadi_timings)

    # -------------------------------------------------------------------------
    # 15. Advanced Death & Longevity Prediction Engine (Synthesized)
    # -------------------------------------------------------------------------
    logger.debug("  Synthesizing Death Prediction Matrix...")
    death_engine = DeathPredictionEngine(
        d1_planets=planets,
        asc_lon=asc,
        moon_lon=planets.get("Moon", 0),
        vimsottari_dasha=v_seq,
        yogini_dasha=yogini_seq,
        longevity_report=longevity_report,
        nadi_transits=nadi_timings,
        bhava_chalit_mapping=mapping,
        birth_datetime=birth_dt,
    )
    death_report = death_engine.generate_full_death_synthesis()
    export_generic_data("Medical_Gemology/Death_and_Longevity_Prediction", death_report)

    # --- 10b. Dispositor Chains ---
    logger.debug("  Calculating Dispositor Chains...")
    from astrology.utils import get_dispositor

    dispositor_chains = {}
    final_dispositors = set()
    std_planets = [
        "Sun",
        "Moon",
        "Mars",
        "Mercury",
        "Jupiter",
        "Venus",
        "Saturn",
        "Rahu",
        "Ketu",
    ]
    for p in std_planets:
        if p in planets:
            chain = [p]
            visited = {p}
            curr = p
            for _ in range(12):
                disp = get_dispositor(curr, planets)
                if not disp:
                    break
                if disp == curr:
                    # Planet is in its own sign - Final Dispositor
                    final_dispositors.add(disp)
                    break
                if disp in visited:
                    # Loop detected (e.g., Mercury <-> Venus)
                    chain.append(disp)
                    # Both are effectively final dispositors in a loop
                    final_dispositors.add(disp)
                    final_dispositors.add(curr)
                    break
                chain.append(disp)
                visited.add(disp)
                curr = disp
            dispositor_chains[p] = chain

    export_generic_data(
        "Core_Horoscope/Dispositors",
        {
            "chains": dispositor_chains,
            "final_dispositors": sorted(list(final_dispositors)),
        },
    )

    # Phase 7: Sudarshana & Argala
    sudarshana_data = get_sudarshana_chakra(asc, planets)
    export_sudarshana(sudarshana_data)

    # Detailed Argala (Check All Signs)
    argala_report = {}
    h_map = {}
    for p, lon in planets.items():
        s = int(lon / 30)
        if s not in h_map:
            h_map[s] = []
        h_map[s].append(p)

    for i in range(12):
        sign_name = ZODIAC_SIGNS[i]
        argala_report[sign_name] = calculate_argala(h_map, i)

    export_argala(argala_report)

    # -------------------------------------------------------------------------
    # 10. Enhanced Horoscope Details (Avkahada, Ghatak, Favourable)
    # -------------------------------------------------------------------------
    logger.info("[12/14] Calculating Horoscope Details...")
    from astrology.horoscope.horoscope import (
        calculate_avkahada_chakra,
        get_favourable_points,
        get_ghatak_details,
        get_paya,
    )
    from astrology.panchanga.panchanga import (
        get_ayana,
        get_hindu_month,
        get_nakshatra_info,
        get_ritu,
    )

    # Need Nakshatra Index/Pada
    moon_lon = planets["Moon"]
    nak_info = get_nakshatra_info(moon_lon)  # (Name, Pada, Lord)
    # Convert name to index for Avkahada
    from astrology.constants import NAKSHATRA_NAMES, SIGN_LORDS

    nak_idx = NAKSHATRA_NAMES.index(nak_info[0])
    nak_pada = nak_info[1]

    moon_sign_idx = int(moon_lon / 30)
    lagna_sign_idx = int(asc / 30)

    # 1. Avkahada
    avkahada = calculate_avkahada_chakra(moon_lon, moon_sign_idx, nak_idx, nak_pada)

    # 2. Paya
    # Dual Paya (Nakshatra & House based) as requested by user
    paya_nak = get_paya(nak_idx, method="nakshatra")

    # Calculate Moon House (1-based)
    moon_house = (moon_sign_idx - lagna_sign_idx) % 12 + 1
    paya_house = get_paya(moon_house, method="house")

    avkahada["Paya"] = f"{paya_nak} (Nakshatra) / {paya_house} (House)"

    # 3. Ghatak
    ghatak = get_ghatak_details(moon_sign_idx)

    # 4. Favourable Points
    # The native's name comes from config.NAME. (The previous import of a
    # non-existent `name` always failed and silently used a leaked loop
    # variable - the last yoga name - for the name numbers.)
    from config import NAME

    name = NAME

    b_date = (BIRTH["day"], BIRTH["month"], BIRTH["year"])
    favourable = get_favourable_points(
        lagna_sign_idx, moon_sign_idx, name_str=name, birth_date=b_date
    )

    # 5. Hindu Calendar
    sun_lon = planets["Sun"]
    ayana = get_ayana(sun_lon)
    ritu = get_ritu(sun_lon)

    paksha_val = panchanga_data["Tithi"]["paksha"]  # "Shukla" or "Krishna"
    months = get_hindu_month(sun_lon, moon_lon, paksha=paksha_val)

    from datetime import date as date_cls

    from astrology.doshas import check_kaalsarp, check_mangal_dosha, check_pitra_dosha
    from astrology.panchanga.panchanga import (
        build_samvatsara_calendar_fields,
        get_gujarati_samvat,
        get_kali_samvat,
        resolve_era_years_from_amanta_context,
    )

    # Prefer Amānta/Chaitradi rule (not civil April static). Birth civil date is a
    # proxy when true Amānta month-start JD is unavailable in this demo path.
    civil_date = date_cls(BIRTH["year"], BIRTH["month"], BIRTH["day"])
    samvats = resolve_era_years_from_amanta_context(civil_date, months["Amanta_Index"])
    guj_samvat = samvats["Gujarati_Samvat"]
    kali = samvats["Kali_Samvat"]
    samvatsara_fields = build_samvatsara_calendar_fields(
        samvats["Vikram_Samvat"],
        samvats["Saka_Samvat"],
        guj_samvat,
        civil_date,
    )

    hindu_calendar = {
        "Ayana": ayana,
        "Ritu": ritu,
        "Vikram_Samvat": samvats["Vikram_Samvat"],
        "Gujarati_Samvat": guj_samvat,
        "Saka_Samvat": samvats["Saka_Samvat"],
        "Kali_Samvat": kali,
        **samvatsara_fields,
        "Month_Amanta": months["Amanta"],
        "Month_Purnimanta": months["Purnimanta"],
        "Calendar_Type": "Purnimanta / Amavasyant (Calculated)",
    }

    # 6. Chart Aux & Dosha Analysis
    mangal = check_mangal_dosha(planets, asc)
    pitra = check_pitra_dosha(planets, asc, mandi=upagrahas.get("Mandi"))
    kaalsarp = check_kaalsarp(planets, asc)

    # Dasha Balance from Vimsottari Sequence
    # v_seq[0] is the starting dasha.
    # Format: "Lord Y Y M M D D"
    if v_seq:
        start_dasha = v_seq[0]
        # Calculate balance duration
        # We need the *remaining* duration of the first dasha.
        # v_seq already has exact start/end dates.
        # But we want the text "Sun 1 Y 11 M 6 D".
        # We can approximate from the fraction left.
        # We can extract it from the first entry of v_seq if accessible.
        # For now, let's use the fraction from nakshatra info if available or calc.
        pass  # We will rely on Vimsottari module or formatted string in v_seq metadata if added

    # Standard Balance Calculation

    # get_dasha_balance returns dict with 'balance_years' float
    bal_data = get_dasha_balance(moon_lon, birth_dt)
    if bal_data:
        # Convert float years to YMD
        rem_y, rem_m, rem_d = get_duration_ymd(bal_data["balance_years"], 1.0)
        dasha_balance_str = f"{bal_data['lord']} {rem_y} Y {rem_m} M {int(rem_d)} D"
    else:
        dasha_balance_str = "Unknown"

    chart_aux = {
        "Dasha_Balance": dasha_balance_str,
        "Sun_Sign": ZODIAC_SIGNS[int(sun_lon / 30)],
        "Moon_Sign": ZODIAC_SIGNS[moon_sign_idx],
    }

    export_generic_data(
        "Core_Horoscope/Natal_Horoscope_Analysis",
        {
            "Basic_Details": {
                "Ascendant": ZODIAC_SIGNS[lagna_sign_idx],
                "Ascendant_Lord": SIGN_LORDS[lagna_sign_idx],
                "Rasi": ZODIAC_SIGNS[moon_sign_idx],
                "Rasi_Lord": SIGN_LORDS[moon_sign_idx],
                "Nakshatra": nak_info[0],
                "Nakshatra_Lord": nak_info[2],
                "Charan": nak_pada,
                "Julian_Day": f"{jd:.2f}",
            },
            "Hindu_Calendar": hindu_calendar,
            "Chart_Auxiliary": chart_aux,
            "Dosha_Analysis": {
                "Mangal_Dosha": mangal,
                "Pitra_Dosha": pitra,
                "Kaalsarp_Dosha": kaalsarp,
            },
            "Panchanga": panchanga_data,
            "Avkahada_Chakra": avkahada,
            "Ghatak_Chakra": ghatak,
            "Favourable_Points": favourable,
            "Birth_Details": {
                "Date": f"{BIRTH['day']:02d}-{BIRTH['month']:02d}-{BIRTH['year']}",
                "Time": f"{BIRTH['hour']:02d}:{BIRTH['minute']:02d}:{BIRTH['second']:02d}",
                "Place": BIRTH.get("place", "Configured birth location"),
                "Latitude": BIRTH["latitude"],
                "Longitude": BIRTH["longitude"],
                "Timezone": BIRTH.get("time_system", BIRTH["timezone"]),
            },
            "Configuration": {
                "Ayanamsa": AYANAMSA,
                "Ayanamsa_Degree": f"{ayanamsa_val:.6f}",
                "Calculation_Engine": "JPL Moshier Ephemeris (jpl-moshier-ephemeris-python)",
            },
        },
    )

    # --- 8. Kaala Chakra Dasha (Phase 8) ---

    kcd_data = calculate_kaala_chakra_dasha(planets["Moon"])
    export_generic_data("Dashas/Kaala_Chakra_Dasha", kcd_data)

    # --- 9. Bhrigu Nandi Nadi Transits (Phase 8.2) ---
    # Calculate Current Transits (for NOW)
    now = now_utc.astimezone(ZoneInfo(BIRTH["timezone"]))
    t_dict = {
        "year": now.year,
        "month": now.month,
        "day": now.day,
        "hour": now.hour,
        "minute": now.minute,
        "second": now.second,
        "microsecond": now.microsecond,
        "timezone": BIRTH["timezone"],
        "lat": BIRTH["latitude"],
        "lon": BIRTH["longitude"],
    }
    current_transits = get_planets(t_dict)

    from astrology.nadi import calculate_bnn_transits

    bnn_data = calculate_bnn_transits(planets, current_transits)
    export_generic_data("Nadi/Bhrigu_Nandi_Nadi", bnn_data)

    # NEW: Advanced Nadi Transit & Progression
    logger.debug("  Calculating Advanced Nadi Systems...")
    nadi_directional = check_directional_transit(current_transits, planets)

    # Safety fallback if D9 not in DIVISIONS
    if not d9_planets:
        from astrology.horoscope.divisional import divisional

        d9_planets = {}
        for p_name, p_lon in all_bodies_d1.items():
            ds, ddeg = divisional(p_lon, 9)
            d9_planets[p_name] = (ds * 30.0) + ddeg
        das, dadeg = divisional(asc, 9)
        d9_asc = (das * 30.0) + dadeg

    nadi_navamsa_tulya = check_navamsa_tulya_rasi_transit(
        current_transits, planets, d9_planets, asc
    )
    nadi_600_micro = check_600_amsha_transit(current_transits, planets)

    # Bhrigu Annual Progression (Sample ages)
    bhrigu_prog = {}
    for age in [0, 1, 12, 24, 36, 48, 60, 72, 84, 96]:
        bhrigu_prog[f"Age_{age}"] = check_bhrigu_progression(planets, age)

    export_generic_data("Nadi/Nadi_Directional_Transits", nadi_directional)
    export_generic_data("Nadi/Nadi_Navamsa_Tulya_Rasi", nadi_navamsa_tulya)
    export_generic_data("Nadi/Nadi_600_Amsha_Micro_Transits", nadi_600_micro)
    export_generic_data("Nadi/Bhrigu_Annual_Progression", bhrigu_prog)

    # current age for precision Nadiamsa
    current_age_float = (now_utc - birth_dt).days / 365.25
    nadi_600_prog = calculate_nadiamsa_600_progression(
        {"planets": planets, "ascendant": asc}, current_age_float
    )
    export_generic_data("Nadi/Nadi_600_Amsha_Progression", nadi_600_prog)

    # NEW: Jaimini Transits
    logger.debug("  Calculating Jaimini Transits...")
    jaimini_al_transit = check_arudha_lagna_transit(current_transits, planets, asc)
    jaimini_kl_transit = check_karakamsha_transit(current_transits, planets, d9_planets)
    jaimini_ul_transit = check_upapada_transit(current_transits, planets, asc)

    # Need D9 Asc for Amsha Lagna
    from astrology.horoscope.divisional import divisional

    d9_asc_sign, _ = divisional(asc, 9)
    d9_asc_lon = d9_asc_sign * 30.0  # Approximation or needs precise D9 Asc
    jaimini_amsha_transit = check_amsha_lagna_transit(current_transits, d9_asc_lon)
    jaimini_trinity_transit = check_trinity_transit(current_transits, planets, asc)

    export_generic_data("Jaimini/Jaimini_AL_Transits", jaimini_al_transit)
    export_generic_data("Jaimini/Jaimini_Karakamsha_Transits", jaimini_kl_transit)
    export_generic_data("Jaimini/Jaimini_Upapada_Transits", jaimini_ul_transit)
    export_generic_data("Jaimini/Jaimini_Amsha_Lagna_Transits", jaimini_amsha_transit)
    export_generic_data("Jaimini/Jaimini_Trinity_Transits", jaimini_trinity_transit)

    # NEW: Transit Vedha & Advanced Gochara
    logger.debug("  Calculating Advanced Transit Vedha...")
    moon_sign_idx = int(planets["Moon"] / 30)
    transit_vedha_report = {}
    for p, lon in current_transits.items():
        t_sign = int(lon / 30)
        h_from_moon = (t_sign - moon_sign_idx + 12) % 12 + 1
        transit_vedha_report[p] = check_moon_lagna_vedha(
            h_from_moon, planets, moon_sign_idx
        )

    dual_ref = {
        p: check_dual_reference_transit(p, lon, planets["Moon"], asc)
        for p, lon in current_transits.items()
    }
    saptashalaka = calculate_saptashalaka_chakra(planets["Moon"], current_transits)
    prasna_gochara = check_prasna_gochara(c_asc, current_transits)

    export_generic_data(
        "Dynamic_Anchors/Transit_Vedha_Full_Report", transit_vedha_report
    )
    export_generic_data("Dynamic_Anchors/Dual_Reference_Transits", dual_ref)
    export_generic_data("Dynamic_Anchors/Saptashalaka_Chakra", saptashalaka)
    export_generic_data("Dynamic_Anchors/Prasna_Gochara_Transits", prasna_gochara)

    # NEW: Annual Yogini Dasha (Tajika)
    logger.debug("  Calculating Annual Yogini Dasha...")
    annual_yogini = calculate_yogini_annual_dasha(planets["Moon"])
    export_generic_data("Tajika_Varshphal/Tajika_Annual_Yogini_Dasha", annual_yogini)

    # --- 8b. Tajika Extensions (Phase 6/8) ---
    # ... (existing varshphal code if any) ...
    # New: Sahams and Yogas

    # Sahams (Need is_day_birth logic)
    # Re-use sunrise/sunset logic from main context if available, or approx
    # main doesn't have explicit is_day_birth variable exposed easily, let's calc:
    # We have birth_dt. We need lat/lon.
    # main.py defines 'lat', 'lon' early on.

    sro, sso = get_sunrise_sunset(
        {
            "year": birth_dt.year,
            "month": birth_dt.month,
            "day": birth_dt.day,
            "latitude": BIRTH["latitude"],
            "longitude": BIRTH["longitude"],
            "timezone": "UTC",
        }
    )
    is_day = sro <= birth_dt <= sso

    tajika_yogas_list = calculate_tajika_yogas(planets)
    export_generic_data("Tajika_Varshphal/Tajika_Yogas", tajika_yogas_list)

    # --- 10. Conditional Dashas (Phase 8.3) & KP Updates ---

    # Need asc_deg_in_sign for accurate Hora calculation
    asc_deg_val = asc % 30
    birth_ctx = {"ascendant_degree": asc_deg_val}

    cond_dasha_report = check_condition_dashas(
        birth_ctx, planets, int(asc / 30), planets["Sun"], planets["Moon"]
    )
    export_generic_data("Dashas/Conditional_Dasha_Status", cond_dasha_report)

    # NEW 2026: Deep BPHS Features
    logger.debug("  Calculating Deep BPHS Features (Mrityu Bhaga, Pushkara, Samaya)...")
    from astrology.constants import DASHA_YEARS
    from astrology.horoscope.points import check_mrityu_bhaga, check_pushkara_status
    from astrology.strengths.avasthas import calculate_graha_samaya

    deep_features = {}
    for p, lon in planets.items():
        s_idx = int(lon / 30)
        h_num = ((s_idx - int(asc / 30)) % 12) + 1

        # Samaya needs dasha years
        d_yrs = DASHA_YEARS.get(p, 10)  # default 10

        deep_features[p] = {
            "Mrityu_Bhaga": check_mrityu_bhaga(p, lon, s_idx),
            "Pushkara_Status": check_pushkara_status(lon),
            "Graha_Samaya": calculate_graha_samaya(p, lon, s_idx, h_num, d_yrs),
        }

    # Add Lagna to deep features
    deep_features["Lagna"] = {
        "Mrityu_Bhaga": check_mrityu_bhaga("Lagna", asc, int(asc / 30)),
        "Pushkara_Status": check_pushkara_status(asc),
    }

    export_generic_data("Core_Horoscope/BPHS_Deep_Features", deep_features)

    # -------------------------------------------------------------------------
    # NEW: Planetary Analysis (Dignity, House Classification, Functional Nature, Vargottama)
    # -------------------------------------------------------------------------
    logger.debug("  Exporting Planetary Analysis...")
    from astrology.utils import (
        check_apoklima,
        check_badhaka,
        check_dusthana,
        check_kendra,
        check_maraka,
        check_panapara,
        check_purushartha,
        check_trikona,
        check_trishadaya,
        check_upachaya,
        get_functional_nature,
        get_navamsa_sign,
    )

    asc_sign_idx = int(asc / 30)
    std_planets = [
        "Sun",
        "Moon",
        "Mars",
        "Mercury",
        "Jupiter",
        "Venus",
        "Saturn",
        "Rahu",
        "Ketu",
    ]

    # Build D9 planets for Vargottama check
    d9_planets_for_varg = {}
    for p_name, p_lon in planets.items():
        d9s, d9d = divisional(p_lon, 9)
        d9_planets_for_varg[p_name] = (d9s * 30.0) + d9d

    planetary_analysis = {}
    for p in std_planets:
        if p not in planets:
            continue
        p_lon = planets[p]
        p_sign = int(p_lon / 30)
        p_house = ((p_sign - asc_sign_idx) % 12) + 1

        status = get_planet_status(
            p,
            p_lon,
            planetary_states=planetary_states,
            d1_planets=planets,
            d9_planets=d9_planets_for_varg,
        )

        # Functional nature
        func_nature = get_functional_nature(p, asc_sign_idx)

        # Navamsa sign
        nav_sign = get_navamsa_sign(p_lon)

        # House classifications
        classifications = []
        if check_kendra(p_house):
            classifications.append("Kendra")
        if check_trikona(p_house):
            classifications.append("Trikona")
        if check_panapara(p_house):
            classifications.append("Panapara")
        if check_apoklima(p_house):
            classifications.append("Apoklima")
        if check_dusthana(p_house):
            classifications.append("Dusthana")
        if check_upachaya(p_house):
            classifications.append("Upachaya")
        if check_trishadaya(p_house):
            classifications.append("Trishadaya")
        if check_maraka(p_house):
            classifications.append("Maraka")
        if check_badhaka(p_house, asc_sign_idx):
            classifications.append("Badhaka")

        purushartha = check_purushartha(p_house)

        planetary_analysis[p] = {
            "sign": ZODIAC_SIGNS[p_sign],
            "house": p_house,
            "dignity": status["dignity"],
            "strength_dignity": status["strength_dignity"],
            "sign_relationship": status["sign_relationship"],
            "is_moolatrikona": status["is_moolatrikona"],
            "is_vargottama": status["is_vargottama"],
            "is_exalted": status["is_exalted"],
            "is_debilitated": status["is_debilitated"],
            "is_own_sign": status["is_own_sign"],
            "navamsa_sign": ZODIAC_SIGNS[nav_sign],
            "functional_nature": func_nature,
            "house_classifications": classifications,
            "purushartha": purushartha,
            "is_retrograde": status["is_retrograde"],
            "is_combust": status["is_combust"],
        }

    export_generic_data("Core_Horoscope/Planetary_Analysis", planetary_analysis)

    # -------------------------------------------------------------------------
    # NEW: House Lords Table
    # -------------------------------------------------------------------------
    logger.debug("  Exporting House Lords Table...")
    from astrology.utils import get_house_lord

    house_lords_table = {}
    for h in range(1, 13):
        lord = get_house_lord(h, asc_sign_idx)
        h_sign_idx = (asc_sign_idx + h - 1) % 12

        # Where is this lord placed?
        lord_lon = planets.get(lord, 0)
        lord_sign = int(lord_lon / 30)
        lord_house = ((lord_sign - asc_sign_idx) % 12) + 1

        house_lords_table[f"House_{h}"] = {
            "house_number": h,
            "sign": ZODIAC_SIGNS[h_sign_idx],
            "lord": lord,
            "lord_placed_in_sign": ZODIAC_SIGNS[lord_sign],
            "lord_placed_in_house": lord_house,
        }

    export_generic_data("Core_Horoscope/House_Lords", house_lords_table)

    # -------------------------------------------------------------------------
    # NEW: Aspect Tables (Graha Drishti, Rashi Drishti, Western)
    # -------------------------------------------------------------------------
    logger.debug("  Exporting Aspect Tables...")
    from astrology.horoscope.aspects import (
        calculate_western_aspects,
        get_aspects_to_house,
        get_aspects_to_planet,
        get_graha_drishti_houses,
        get_rashi_aspects,
        has_mutual_aspect,
    )

    # 1. Graha Drishti (Parashari Planetary Aspects)
    graha_drishti = {}
    for p in std_planets:
        if p not in planets:
            continue
        p_lon = planets[p]
        p_sign = int(p_lon / 30)
        p_house = ((p_sign - asc_sign_idx) % 12) + 1

        # Houses this planet aspects
        aspect_houses = get_graha_drishti_houses(p)
        aspected_house_nums = [
            ((p_house - 1 + ah - 1) % 12) + 1 for ah in aspect_houses
        ]

        # Planets aspecting this planet
        aspected_by = get_aspects_to_planet(p, planets)

        graha_drishti[p] = {
            "from_house": p_house,
            "aspects_houses": aspected_house_nums,
            "aspected_by": aspected_by,
        }

    # Mutual aspects
    mutual_aspects = []
    for i, p1 in enumerate(std_planets):
        for p2 in std_planets[i + 1 :]:
            if p1 in planets and p2 in planets:
                if has_mutual_aspect(p1, p2, planets):
                    mutual_aspects.append(f"{p1} <-> {p2}")

    # Aspects to each house
    houses_aspected_by = {}
    for h in range(1, 13):
        asp_planets = get_aspects_to_house(h, asc_sign_idx, planets)
        houses_aspected_by[f"House_{h}"] = asp_planets

    export_generic_data(
        "Core_Horoscope/Graha_Drishti_Aspects",
        {
            "Planet_Aspects": graha_drishti,
            "Mutual_Aspects": mutual_aspects,
            "Houses_Aspected_By": houses_aspected_by,
        },
    )

    # 2. Rashi Drishti (Jaimini Sign-based Aspects)
    rashi_drishti = {}
    for i in range(12):
        aspected_signs = get_rashi_aspects(i)
        rashi_drishti[ZODIAC_SIGNS[i]] = [ZODIAC_SIGNS[s] for s in aspected_signs]

    export_generic_data("Core_Horoscope/Rashi_Drishti_Aspects", rashi_drishti)

    # 3. Western/KP Aspects
    western_aspects = calculate_western_aspects(planets)
    export_generic_data("Core_Horoscope/Western_Aspects", western_aspects)

    # -------------------------------------------------------------------------
    # NEW: Classic Avasthas (Baaladi & Jagradadi)
    # -------------------------------------------------------------------------
    logger.debug("  Exporting Classic Avasthas...")
    from astrology.strengths.avasthas import get_baaladi_avastha, get_jagradadi_avastha

    classic_avasthas = {}
    for p in std_planets:
        if p not in planets:
            continue
        p_lon = planets[p]

        baaladi = get_baaladi_avastha(p, p_lon)
        jagradadi = get_jagradadi_avastha(p, p_lon, planets)

        classic_avasthas[p] = {"Baaladi": baaladi, "Jagradadi": jagradadi}

    export_generic_data("Shadbala_Avasthas/Avasthas_Classic", classic_avasthas)

    # -------------------------------------------------------------------------
    # NEW: Combustion Details
    # -------------------------------------------------------------------------
    logger.debug("  Exporting Combustion Details...")
    from astrology.strengths.combustion import get_all_combust_planets

    retro_states = {}
    if planetary_states:
        retro_states = {
            p: d.get("is_retrograde", False) for p, d in planetary_states.items()
        }

    combustion_details = get_all_combust_planets(
        planets, retrograde_states=retro_states
    )
    export_generic_data("Core_Horoscope/Combustion_Details", combustion_details)

    # -------------------------------------------------------------------------
    # NEW: Panchanga Predictions & Vishti Karana
    # -------------------------------------------------------------------------
    logger.debug("  Exporting Panchanga Predictions...")
    from astrology.horoscope.horoscope import get_panchanga_predictions
    from astrology.panchanga.panchanga import is_vishti_karana

    panchanga_preds = get_panchanga_predictions(panchanga_data)
    vishti = is_vishti_karana(planets["Sun"], planets["Moon"])

    export_generic_data(
        "Panchanga_Muhurta/Panchanga_Predictions",
        {"predictions": panchanga_preds, "is_vishti_karana": vishti},
    )

    # -------------------------------------------------------------------------
    # NEW: Varahamihira Ayurdaya (Longevity Selector)
    # -------------------------------------------------------------------------
    logger.debug("  Exporting Varahamihira Longevity...")
    export_generic_data("Medical_Gemology/Varahamihira_Longevity", varahamihira)

    # -------------------------------------------------------------------------
    # NEW: Nadi Connections (Trine & Opposition Pairs)
    # -------------------------------------------------------------------------
    logger.debug("  Exporting Nadi Connections...")
    from astrology.utils import check_nadi_opposition, check_nadi_trine_connection

    nadi_trines = []
    nadi_oppositions = []
    for i, p1 in enumerate(std_planets):
        for p2 in std_planets[i + 1 :]:
            if p1 in planets and p2 in planets:
                if check_nadi_trine_connection(p1, p2, planets):
                    nadi_trines.append(f"{p1} - {p2}")
                if check_nadi_opposition(p1, p2, planets):
                    nadi_oppositions.append(f"{p1} - {p2}")

    export_generic_data(
        "Nadi/Nadi_Connections",
        {
            "Trine_Connections_1_5_9": nadi_trines,
            "Opposition_Pairs_1_7": nadi_oppositions,
        },
    )

    # -------------------------------------------------------------------------
    # NEW: Tajika Aspect Pairs (Ithasala & Eshapha)
    # -------------------------------------------------------------------------
    logger.debug("  Exporting Tajika Aspect Pairs...")
    from astrology.utils import check_eshapha, check_ithasala, get_tajika_aspect

    tajika_pairs = {}
    tajika_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
    for i, p1 in enumerate(tajika_7):
        for p2 in tajika_7[i + 1 :]:
            if p1 in planets and p2 in planets:
                aspect_type = get_tajika_aspect(planets[p1], planets[p2])
                ith_result, ith_aspect = check_ithasala(p1, p2, planets)
                esh_result, esh_aspect = check_eshapha(p1, p2, planets)

                pair_key = f"{p1}-{p2}"
                tajika_pairs[pair_key] = {
                    "aspect_type": aspect_type,
                    "ithasala": ith_result,
                    "ithasala_aspect": ith_aspect,
                    "eshapha": esh_result,
                    "eshapha_aspect": esh_aspect,
                }

    export_generic_data("Tajika_Varshphal/Tajika_Aspect_Pairs", tajika_pairs)

    # -------------------------------------------------------------------------
    # NEW: Nakshatra Attributes (Gana, Yoni, Nadi, Symbol per planet)
    # -------------------------------------------------------------------------
    logger.debug("  Exporting Nakshatra Attributes...")
    from astrology.constants import NAKSHATRA_ATTRS, NAKSHATRA_NAMES

    nakshatra_report = {}
    for p in std_planets + ["Ascendant"]:
        p_lon = planets.get(p, asc if p == "Ascendant" else None)
        if p_lon is None:
            continue
        nak_idx = int((p_lon * 60) // 800) % 27
        nak_pada = int(((p_lon * 60) % 800) // 200) + 1
        attrs = NAKSHATRA_ATTRS.get(nak_idx, {})

        nakshatra_report[p] = {
            "nakshatra": NAKSHATRA_NAMES[nak_idx],
            "pada": nak_pada,
            "gana": attrs.get("gana", "Unknown"),
            "yoni": attrs.get("yoni", "Unknown"),
            "nadi": attrs.get("nadi", "Unknown"),
            "symbol": attrs.get("symbol", "Unknown"),
        }

    export_generic_data("Core_Horoscope/Nakshatra_Attributes", nakshatra_report)

    # -------------------------------------------------------------------------
    # NEW: Sign Attributes (Element, Modality, Polarity, Lord per planet)
    # -------------------------------------------------------------------------
    logger.debug("  Exporting Sign Attributes...")
    from astrology.constants import (
        DUAL_SIGNS,
        FIXED_SIGNS,
        MOVABLE_SIGNS,
        TATVA_MAPPING,
    )

    sign_report = {}
    for p in std_planets + ["Ascendant"]:
        p_lon = planets.get(p, asc if p == "Ascendant" else None)
        if p_lon is None:
            continue
        s_idx = int(p_lon / 30)

        element = TATVA_MAPPING.get(s_idx, "Unknown")
        if s_idx in MOVABLE_SIGNS:
            modality = "Movable (Chara)"
        elif s_idx in FIXED_SIGNS:
            modality = "Fixed (Sthira)"
        elif s_idx in DUAL_SIGNS:
            modality = "Dual (Dwiswabhava)"
        else:
            modality = "Unknown"
        polarity = "Odd (Masculine)" if s_idx % 2 == 0 else "Even (Feminine)"
        lord = SIGN_LORDS.get(s_idx, "Unknown")

        sign_report[p] = {
            "sign": ZODIAC_SIGNS[s_idx],
            "element": element,
            "modality": modality,
            "polarity": polarity,
            "lord": lord,
        }

    export_generic_data("Core_Horoscope/Sign_Attributes", sign_report)

    # KP Cusp Sub Lord Explicit Export

    detailed_kp_cusps = []
    # KP cusps must remain based on KP New (Balachandran), never on the global
    # Vedic ayanamsa or general bhava midpoints.
    for i, c_lon in enumerate(kp_cusps):
        details = kp_sub_and_sublord(c_lon)
        details["cusp_number"] = i + 1
        detailed_kp_cusps.append(details)
    # KP cusps already exported earlier in the KP section (using the KP-specific ayanamsa).
    # Removed duplicate export here.

    # A. Jaimini Special Lagnas

    special_lagnas = calculate_all_jaimini_lagnas(
        lagna_lon=asc,
        sun_sunrise_lon=panchanga_data["sun_sunrise_lon"],
        moon_natal_lon=planets["Moon"],
        birth_dt=birth_dt,
        sunrise_dt=panchanga_data["sunrise_dt"],
    )
    # Overwrite the old "Deep_Research_Features" slot specifically for Lagnas
    # And actually, let's export it as "Special_Lagnas.json" to supersede point.py output
    export_generic_data("Core_Horoscope/Special_Lagnas", special_lagnas)

    # B. Tajika Yogas (Natal Analysis)
    tajika_engine = TajikaYogaEngine()
    # Check Lagnesh vs 10th Lord
    lord_mapping = {
        0: "Mars",
        1: "Venus",
        2: "Mercury",
        3: "Moon",
        4: "Sun",
        5: "Mercury",
        6: "Venus",
        7: "Mars",
        8: "Jupiter",
        9: "Saturn",
        10: "Saturn",
        11: "Jupiter",
    }
    lagna_sign_id = int(asc / 30)
    lagna_lord = lord_mapping[lagna_sign_id]
    tenth_house_sign = (lagna_sign_id + 9) % 12
    tenth_lord = lord_mapping[tenth_house_sign]

    # Whole-sign houses from the lagna. int(lon/30)+1 is the sign counted
    # from Aries, not a house, and must not feed Hemadri, Tajika, or debts.
    from astrology.core import get_house_num_from_lagna, get_sign

    asc_sign_idx = get_sign(asc)
    planets_houses = {
        p: get_house_num_from_lagna(get_sign(lon), asc_sign_idx)
        for p, lon in planets.items()
    }

    t_ctx = {
        "planets": planets,
        "asc_lon": asc,  # houses are counted from the lagna, not from Aries
        "planetary_states": planetary_states,  # true speeds, retrograde, combust
        "houses": planets_houses,
        "retrograde_list": retro_list,
    }

    tajika_analysis = tajika_engine.calculate_all_yogas(lagna_lord, tenth_lord, t_ctx)

    # C. Lal Kitab Debts
    # Need house mapping (1-based)
    lk_engine = LalKitabDebtEngine()
    lk_debts = lk_engine.get_debts(planets_houses)

    # Export these cleanly
    export_generic_data(
        "Tajika_Varshphal/Tajika_Natal_Yogas",
        {
            "Pair": f"{lagna_lord} (Lagnesh) - {tenth_lord} (10th Lord)",
            "Yogas": tajika_analysis,
        },
    )
    export_generic_data("Lal_Kitab/Lal_Kitab_Debts", lk_debts)

    # Jaimini Arudhas (All 12)
    # Jaimini Arudhas (All 12)
    from astrology.jaimini import get_arudha_padas_report

    arudhas = get_arudha_padas_report(asc, planets)
    export_generic_data("Jaimini/Jaimini_Arudha_Padas", arudhas)

    # Jaimini Shoola Dasha

    shoola_data = calculate_shoola_dasha(int(asc / 30), planets)
    export_generic_data("Jaimini/Jaimini_Shoola_Dasha", shoola_data)

    # --- 12. Lal Kitab 35-Year Cycle (Final Gap) ---
    logger.info("[13/14] Calculating Lal Kitab 35-Year Cycle...")

    # Calculate for current age (approx)
    # Calculate for current age (approx)
    age_days = (now_utc - birth_dt.astimezone(datetime.UTC)).days
    age_years = age_days / 365.25
    lk_dasha_now = calculate_lk_35_year_cycle(age_years)

    export_generic_data("Lal_Kitab/Lal_Kitab_35Y_Dasha", lk_dasha_now)

    # -------------------------------------------------------------------------
    # NEW 2026: Jaimini Advanced (Brahma, Rudra, Maheshwara, Yogada)
    # -------------------------------------------------------------------------
    logger.debug(
        "  Calculating Jaimini Advanced (Brahma, Rudra, Maheshwara, Longevity)..."
    )
    from astrology.jaimini.engine import get_karakamsha_info
    from astrology.jaimini.longevity import (
        calculate_brahma,
        calculate_jaimini_3pair_longevity,
        calculate_maheshwara,
        calculate_rudra,
    )
    from astrology.jaimini.yogas import calculate_yogada

    # Need HL for Longevity
    hl_val = dasha_ctx.get(
        "Hora Lagna"
    )  # In main.py, calculate_all_jaimini_lagnas was called earlier?
    # Wait, HL DMS was in Special_Lagnas report. Raw hl_lon?
    # calculate_all_jaimini_lagnas returned hl_lon.
    # Let's re-run or get from dasha_ctx if I updated it.

    # Re-calc lagnas to get raw floats for longevity
    # from astrology.jaimini.lagnas import calculate_all_jaimini_lagnas (Already imported globally)

    # get_panchanga returns sun_sunrise_lon, sunrise_dt
    lagnas_raw = calculate_all_jaimini_lagnas(
        lagna_lon=asc,
        sun_sunrise_lon=panchanga_data["sun_sunrise_lon"],
        moon_natal_lon=planets["Moon"],
        birth_dt=birth_dt,
        sunrise_dt=panchanga_data["sunrise_dt"],
    )
    hl_lon = lagnas_raw["Hora Lagna"]

    # Get D9 for Karakamsha/Yogada
    from astrology.horoscope.divisional import divisional

    d9_planets = {
        p: (divisional(lon, 9)[0] * 30 + divisional(lon, 9)[1])
        for p, lon in planets.items()
    }
    d9_planets["Ascendant"] = divisional(asc, 9)[0] * 30 + divisional(asc, 9)[1]

    # D3 for Yogada
    d3_planets = {
        p: (divisional(lon, 3)[0] * 30 + divisional(lon, 3)[1])
        for p, lon in planets.items()
    }
    d3_planets["Ascendant"] = divisional(asc, 3)[0] * 30 + divisional(asc, 3)[1]

    jaimini_advanced = {
        "Brahma": calculate_brahma(planets, asc),
        "Rudra": calculate_rudra(planets, asc),
        "Maheshwara": calculate_maheshwara(planets),
        "Longevity_3Pairs": calculate_jaimini_3pair_longevity(planets, asc, hl_lon),
        "Karakamsha_Info": get_karakamsha_info(planets, d9_planets),
        "Yogada": calculate_yogada(
            planets,
            asc,
            charts={"D9": d9_planets, "D3": d3_planets},
            special_lagnas=lagnas_raw,
        ),
    }
    export_generic_data("Jaimini/Jaimini_Advanced_Report", jaimini_advanced)

    # -------------------------------------------------------------------------
    # NEW 2026: Satyacharya & Bhrigu
    # -------------------------------------------------------------------------
    logger.debug("  Calculating Satyacharya & Bhrigu Systems...")
    from astrology.bhrigu.engine import get_bhrigu_permutation_keys
    from astrology.satyacharya.engine import (
        calculate_rashmi,
        determine_satyacharya_birth_star,
    )

    # Satyacharya
    # shad_calc is available from Block 8a
    satya_star = determine_satyacharya_birth_star(planets, asc, shad_calc)
    satya_rashmi = calculate_rashmi(planets, asc, planetary_states)

    # Satyacharya Longevity (Ayurdaya)
    from astrology.satyacharya.engine import calculate_satyacharya_longevity

    satya_ayu = calculate_satyacharya_longevity(planets, asc, planetary_states)

    # Generate Satyacharya Dasha Timeline
    # Satyacharya uses Vimsottari sequence but starts from the "Seed Star" (satya_star['seed_longitude'])
    # Re-use generate_vimsottari_sequence but override moon position
    satya_dasha_input = {
        "planets": {
            **planets,
            "Moon": satya_star["seed_longitude"],
        },  # Override Moon for Dasha calc
        "date": birth_dt,
    }
    satya_timeline = generate_vimsottari_sequence(satya_dasha_input, depth=3)
    export_dasha_timeline(satya_timeline, filename="Satyacharya_Dasha_Timeline")

    export_generic_data(
        "Satyacharya_Bhrigu/Satyacharya_Report",
        {
            "Birth_Star_Determination": satya_star,
            "Planetary_Rays": satya_rashmi,
            "Satyacharya_Longevity_Gross": satya_ayu,
        },
    )

    # Bhrigu
    bhrigu_keys = get_bhrigu_permutation_keys(planets, asc)

    # Calculate Bhrigu Chakra Paddhati (BCP) - Cycle of 12 Years
    # Moves Lagna to next house every year.
    from astrology.bhrigu.engine import calculate_bhrigu_chakra_paddhati

    current_age_yr_float = (
        now_utc - birth_dt.astimezone(datetime.UTC)
    ).total_seconds() / (365.25 * 24 * 3600)
    bcp_data = calculate_bhrigu_chakra_paddhati(int(asc / 30), current_age_yr_float)

    export_generic_data(
        "Satyacharya_Bhrigu/Bhrigu_Keys",
        {"Permutation_Keys": bhrigu_keys, "Bhrigu_Chakra_Paddhati": bcp_data},
    )

    # Comprehensive Nadi Systems (Sage & Non-Sage)
    logger.debug("  Calculating Comprehensive Nadi Systems...")
    from astrology.nadi_systems import calculate_all_nadi_systems

    nadi_report = calculate_all_nadi_systems(
        {
            "planets": planets,
            "ascendant": asc,
            "ayanamsa_value": ayanamsa_val,
        }
    )
    export_generic_data("Nadi/Nadi_Report", nadi_report)

    # -------------------------------------------------------------------------
    # 13. Occult Mathematical Systems (Final Refinements)
    # -------------------------------------------------------------------------
    logger.info(
        "[14/14] Calculating Occult Mathematical Systems + Final Panchanga Parity..."
    )
    from astrology.astronomy.surya_siddhanta import generate_ancient_ephemeris
    from astrology.divination.anka_yantra import AnkaYantraEngine
    from astrology.divination.numerology import get_katapayadi_number
    from astrology.divination.prashna import calculate_prashna_analysis
    from astrology.horoscope.divisional import d150_nadi_amsha, d300_ardha_nadi_amsha
    from astrology.horoscope.horoscope import (
        calculate_navamsa_prasna_degree,
        generate_ashtamangala_number,
    )
    from astrology.horoscope.points import (
        calculate_kota_chakra,
        calculate_sarvatobhadra_chakra,
        generate_navagraha_yantra,
    )
    from astrology.horoscope.vastu_math import AyadiShadvargaEngine
    from astrology.medical.svara import calculate_svara_shastra
    from astrology.mundane.samhita import (
        calculate_global_world_status,
    )
    from astrology.mundane.vastu import (
        calculate_ayadi_vargas,
        calculate_vastu_purusha_analysis,
    )
    from astrology.nadi.panchapakshi import calculate_panchapakshi
    from astrology.nadi_systems.core import NadiSystem
    from astrology.panchanga.dharma_sindhu import KalaNirnayaEngine
    from astrology.panchanga.muhurta import (
        calculate_abhijit_muhurta,
        calculate_bad_times,
        calculate_chandrabala,
        calculate_chogadiya,
        calculate_hora,
        calculate_tarabala,
    )
    from astrology.panchanga.muhurta_chintamani import (
        AshtakootaEngine,
        HemadriRemedialEngine,
    )
    from astrology.panchanga.panchanga import (
        calculate_kunda_lagna,
        calculate_panchaka_rahita,
        check_21_mahadoshas,
    )
    from astrology.panchanga.sankranti import calculate_sankranti_phala

    # A. Sarvatobhadra Chakra
    sbc = calculate_sarvatobhadra_chakra(planets)

    # B. Kota Chakra (Hybrid Overlap)
    # The Fort (Base) is constructed on the NATAL Moon Nakshatra.
    # The evaluating planets are the CURRENT transiting planets (c_longs).
    kota = calculate_kota_chakra(planets.get("Moon", 0.0), c_longs)

    # C. Anka Yantras (Magic Squares for all 9 planets)
    yantras = {
        p: generate_navagraha_yantra(p)
        for p in [
            "Sun",
            "Moon",
            "Mars",
            "Mercury",
            "Jupiter",
            "Venus",
            "Saturn",
            "Rahu",
            "Ketu",
        ]
    }

    # D. Traditional Prasna (Sample 108 Cowrie Pile and Selected Number Mapping)
    # We use a theoretical pile sum 108: 33, 33, 42
    prasna_seeds = {
        "Sample_Ashtamangala_108_Pile": generate_ashtamangala_number(33, 33, 42),
        "Navamsa_Number_Mapping": {
            "1": calculate_navamsa_prasna_degree(1),
            "54": calculate_navamsa_prasna_degree(54),
            "108": calculate_navamsa_prasna_degree(108),
        },
    }

    # E. Muhurta Engine (Current Moment Checks)
    # Using current_mundane context for all time-sensitive global muhurta
    t_now = now_utc.astimezone(ZoneInfo(CURRENT["timezone"]))
    tithi_idx = c_panchanga["Tithi"]["index"]
    vara_idx = c_panchanga["Vara"]["index"] + 1  # 1-base
    nak_idx = (int((c_longs["Moon"] * 60) // 800) % 27) + 1  # 1-base
    lagna_idx = (int(c_asc / 30) % 12) + 1  # 1-base

    panchaka = calculate_panchaka_rahita(tithi_idx, vara_idx, nak_idx, lagna_idx)
    # 21 Mahadoshas check against current Lagna and current planets
    mahadoshas = check_21_mahadoshas(c_longs, c_asc, int(c_asc / 30))

    # F. Ayadi Vastu Math (Geometric Occultism - Sthapatya Veda)
    # Testing for a standard house plot of 45ft x 30ft
    ayadi = calculate_ayadi_vargas(45.0, 30.0)

    # G. Katapayadi cipher on the Sanskrit word Veda. Not the native's name.
    katapayadi_val = get_katapayadi_number("Veda")
    katapayadi_val["applies_to"] = (
        "The Sanskrit word Veda. This is not the native's name and is not a name number."
    )

    # -------------------------------------------------------------------------
    # PARADIGM 5: Ultra-Present Physiological Anchor (Svara Shastra)
    # -------------------------------------------------------------------------
    # Rule: Svara relies on the Tithi active at the exact moment of Sunrise for the entire day.
    # We must calculate the Panchanga AT sunrise, not the current moment.
    sr_dt_utc = c_panchanga["sunrise_dt"].astimezone(datetime.UTC)
    sr_dict = {
        "year": sr_dt_utc.year,
        "month": sr_dt_utc.month,
        "day": sr_dt_utc.day,
        "hour": sr_dt_utc.hour,
        "minute": sr_dt_utc.minute,
        "second": sr_dt_utc.second,
        "timezone": "UTC",
        "latitude": current_mundane["latitude"],
        "longitude": current_mundane["longitude"],
    }
    sr_longs = get_planets(sr_dict)
    sunrise_panchanga = get_panchanga(sr_longs["Sun"], sr_longs["Moon"], sr_dict)

    svara = calculate_svara_shastra(
        c_panchanga["sunrise_dt"],
        t_now,
        sunrise_panchanga["Tithi"]["index"],
        sunrise_panchanga["Tithi"]["paksha"],
    )

    # I. Chogadiya, Hora, and Rahu Kaal (Unequal Hours)
    # Strictly depends on CURRENT moment
    sunset_dt = c_panchanga["sunset_dt"]
    next_sr = c_panchanga["next_sunrise_dt"]

    hora = calculate_hora(
        c_panchanga["sunrise_dt"],
        sunset_dt,
        next_sr,
        t_now,
        c_panchanga["Vara"]["index"],
    )
    chogadiya = calculate_chogadiya(
        c_panchanga["sunrise_dt"],
        sunset_dt,
        next_sr,
        t_now,
        c_panchanga["Vara"]["index"],
    )
    bad_times = calculate_bad_times(
        c_panchanga["sunrise_dt"], sunset_dt, c_panchanga["Vara"]["index"]
    )

    # I-b. Tarabala (Transit Moon vs Birth Moon)
    transit_nak_idx = nak_idx  # Uses current Moon Nakshatra (calculated above)
    natal_nak_idx = (int((planets["Moon"] * 60) // 800) % 27) + 1
    tarabala = calculate_tarabala(natal_nak_idx, transit_nak_idx)

    # I-c. Chandrabala (Transit Moon Sign vs Natal Moon Sign)
    natal_moon_sign = int(planets["Moon"] / 30) % 12
    transit_moon_sign = int(c_longs["Moon"] / 30) % 12
    chandrabala = calculate_chandrabala(natal_moon_sign, transit_moon_sign)

    # I-d. Abhijit Muhurta (Current Window)
    abhijit = calculate_abhijit_muhurta(c_panchanga["sunrise_dt"], sunset_dt)

    # I-e. Vastu Purusha Mandala (9×9 Grid Analysis - sample 45x30 plot)
    vastu_purusha = calculate_vastu_purusha_analysis(45.0, 30.0, "E")

    # I-f. Prashna (Horary) Analysis
    # Uses CURRENT chart as the horary basis
    prashna_asc_sign = int(c_asc / 30) % 12
    prashna_moon_sign = int(c_longs["Moon"] / 30) % 12
    # Determine benefics in Kendra/Trikona from CURRENT transit
    benefic_planets = ["Jupiter", "Venus", "Mercury", "Moon"]
    kendra_houses = [1, 4, 7, 10]
    trikona_houses = [1, 5, 9]
    dusthana_houses = [6, 8, 12]
    malefic_list = ["Saturn", "Mars", "Rahu", "Ketu"]

    benefics_kendra = []
    benefics_trikona = []
    malefics_dusthana = []
    for p_name in benefic_planets:
        if p_name in c_longs:
            p_sign = int(c_longs[p_name] / 30) % 12
            house_from_lagna = ((p_sign - prashna_asc_sign) % 12) + 1
            if house_from_lagna in kendra_houses:
                benefics_kendra.append(p_name)
            if house_from_lagna in trikona_houses:
                benefics_trikona.append(p_name)
    for p_name in malefic_list:
        if p_name in c_longs:
            p_sign = int(c_longs[p_name] / 30) % 12
            house_from_lagna = ((p_sign - prashna_asc_sign) % 12) + 1
            if house_from_lagna in dusthana_houses:
                malefics_dusthana.append(p_name)

    # Get active Nadi from Svara calculation (Current Transit)
    active_nadi = svara.get("system_1_nadi_dominance", {}).get(
        "current_dominance", None
    )

    prashna = calculate_prashna_analysis(
        asc_sign_idx=prashna_asc_sign,
        moon_sign_idx=prashna_moon_sign,
        question_number=None,
        question_direction=None,
        active_nadi=active_nadi,
        planets_in_kendra=benefics_kendra,
        planets_in_trikona=benefics_trikona,
        malefics_in_dusthana=malefics_dusthana,
        lagna_lord_sign_idx=None,
    )

    # -------------------------------------------------------------------------
    # PARADIGM 12: Hybrid Overlap Anchor (Panchapakshi)
    # -------------------------------------------------------------------------
    # J. Panchapakshi (Current State vs Natal Janma Pakshi)
    # Uses current Nakshatra from c_panchanga
    from astrology.constants import NAKSHATRA_NAMES

    c_nak_name = c_panchanga["Nakshatra"]["name"]
    c_nak_idx = NAKSHATRA_NAMES.index(c_nak_name) + 1

    panchapakshi = calculate_panchapakshi(
        t_now,
        c_panchanga["sunrise_dt"],
        sunset_dt,
        next_sr,
        natal_nak_idx,
        panchanga_data["Tithi"]["paksha"] == "Shukla",
        c_panchanga["Vara"]["index"],
        c_panchanga["Tithi"]["paksha"] == "Shukla",
    )

    # -------------------------------------------------------------------------
    # PARADIGM 2: Static Natal Anchor Base
    # -------------------------------------------------------------------------
    # K. Kunda Lagna (Birth Time Rectification Math)
    kunda = calculate_kunda_lagna(asc)

    # L. Nadi Amsa (D150) & Ardha Nadi Amsa (D300) Detailed
    nadi_core = NadiSystem()
    s_idx_asc = int(asc / 30)
    s_type_asc = (
        "Movable"
        if s_idx_asc in [0, 3, 6, 9]
        else ("Fixed" if s_idx_asc in [1, 4, 7, 10] else "Dual")
    )
    nadi_amsa_data = nadi_core.calculate_nadi_amsa(asc, s_type_asc)

    d150_s, d150_deg = d150_nadi_amsha(asc)
    d300_s, d300_deg = d300_ardha_nadi_amsha(asc)

    export_generic_data("Esoteric_Mystic/Sarvatobhadra_Chakra", sbc)
    export_generic_data("Esoteric_Mystic/Navagraha_Magic_Squares", yantras)
    export_generic_data("Dynamic_Anchors/Prasna_Mathematics", prasna_seeds)
    export_generic_data("Panchanga_Muhurta/Kunda_Lagna_Rectification", kunda)
    export_generic_data(
        "Nadi/Nadi_Amsa_Projections",
        {
            "Nadi_Amsa_D150_Chart_Projection": {
                "nadi_name": nadi_amsa_data["nadi_name"],
                "nadi_index": nadi_amsa_data["nadi_index"],
                "d150_varga_sign": ZODIAC_SIGNS[d150_s],
                "d150_varga_degree": d150_deg,
            },
            "Ardha_Nadi_Amsa_D300_Chart_Projection": {
                "d300_varga_sign": ZODIAC_SIGNS[d300_s],
                "d300_varga_degree": d300_deg,
            },
        },
    )

    # -------------------------------------------------------------------------
    # 14. Final Individual Natalia (Ayurveda & Gemology)
    # -------------------------------------------------------------------------
    logger.debug("  Calculating Medical Astrology & Gemology (Ratna Shastra)...")
    from astrology.medical.ayurveda import calculate_ayurvedic_profile
    from astrology.medical.gemology import calculate_comprehensive_gemstones

    ayurvedic_profile = calculate_ayurvedic_profile(planets, asc, total_shadbala)

    # Map house_lords_table to {int: str} format for gemology
    mapped_lords = {}
    for h in range(1, 13):
        h_key = f"House_{h}"
        if h_key in house_lords_table:
            mapped_lords[h] = house_lords_table[h_key].get("lord", "")

    ratna_data = calculate_comprehensive_gemstones(planets, asc, mapped_lords)

    # -------------------------------------------------------------------------
    # 15. The 12 Paradigm Consolidated Reports
    # -------------------------------------------------------------------------
    export_generic_data("Medical_Gemology/Medical_Astrology_Report", ayurvedic_profile)
    export_generic_data("Medical_Gemology/Gemology_Ratna_Report", ratna_data)
    export_generic_data("Dynamic_Anchors/Svara_Shastra_Report", svara)

    # NEW PARADIGM EXPORTS
    export_generic_data(
        "Dynamic_Anchors/Biological_Rhythm_Report",
        {
            "Ayurvedic_Profile": ayurvedic_profile,
            "Svara_Shastra": svara,
            "Panchapakshi_Biorhythms": panchapakshi,
            "Hindu_Calendar_Ritu": hindu_calendar["Ritu"],
        },
    )

    export_generic_data(
        "Dynamic_Anchors/Individual_Transit_Report",
        {
            "Bhrigu_Nandi_Nadi_Transits": bnn_data,
            "Kota_Chakra_Analysis": kota,
            "Tarabala": tarabala,
            "Chandrabala": chandrabala,
        },
    )

    muhurta = {
        "Hora": hora,
        "Chogadiya": chogadiya,
        "Rahu_Kaal_Gulika_Yamaganda": bad_times,
        "Panchaka_Rahita": panchaka,
        "Mahadoshas": mahadoshas,
        "Tarabala": tarabala,
        "Chandrabala": chandrabala,
        "Abhijit_Muhurta": abhijit,
    }
    vastu = {
        "Ayadi_Shadvarga": ayadi,
        "Vastu_Purusha_Mandala": vastu_purusha,
    }

    # Samhita (Mundane/Global Astrology) — Brihat Samhita
    # DYNAMIC World Status strictly uses CURRENT real-time orbital data
    world_status = calculate_global_world_status(c_longs, c_lats, c_speeds)

    # 13. System Reports
    export_generic_data("Panchanga_Muhurta/Muhurta_Report", muhurta)
    # Every activity: doable now or not, the next good windows and the reasons.
    # The birth chart is read only for activities whose rules need it.
    from config import PANCHANGA_CALENDAR_TYPE

    export_generic_data(
        "Panchanga_Muhurta/Muhurta_Activities",
        build_muhurta_activities(
            current_mundane,
            BIRTH,
            masa_system=PANCHANGA_CALENDAR_TYPE.lower(),
        ),
    )
    export_generic_data("Panchanga_Muhurta/Vastu_Ayadi_Report", vastu)
    export_generic_data("Dynamic_Anchors/Prashna_Horary_Report", prashna)
    export_generic_data("Dynamic_Anchors/Samhita_Mundane_Report", world_status)

    # Sankranti Phala (Makar Sankranti Characteristics)
    sankranti_report = calculate_sankranti_phala(
        current_mundane["year"],
        current_mundane["timezone"],
        current_mundane["latitude"],
        current_mundane["longitude"],
    )
    export_generic_data("Panchanga_Muhurta/Sankranti_Phala_Report", sankranti_report)

    export_generic_data("Dynamic_Anchors/Katapayadi_Numerology_Report", katapayadi_val)

    # 16. FINAL PARADIGMS (9 & 10)
    logger.debug("  Generating Sakuna (Omens) and Samudrika (Physiognomy) Reports...")

    # Sakuna (Paradigm 10 - Spontaneous) - Uses Current Mundane context dynamically
    # Example scenario: Client sees a Black Cat passing on the Right Side at this exact moment
    sakuna_report = evaluate_omen("cat", "Right", current_mundane)
    export_generic_data("Dynamic_Anchors/Sakuna_Omen_Report", sakuna_report)

    # Samudrika (Paradigm 9 - Embodied Timeless) - Uses physical traits based on client input
    # (Simulated ideal inputs for standard generation test)
    sample_physical = {
        "face_length_angulas": 12.0,
        "forehead_height_angulas": 4.5,
        "nose_length_angulas": 4.0,
        "eye_length_angulas": 2.2,
    }
    sample_traits = {"gait": "lion", "complexion": "golden", "voice": "deep"}
    samudrika_report = evaluate_samudrika_traits(sample_physical, sample_traits)
    export_generic_data(
        "Dynamic_Anchors/Samudrika_Physiognomy_Report", samudrika_report
    )

    logger.debug("\nGenerating Classical Text Calculative Reports...")

    # Phase 5.1: Surya Siddhanta & Vedanga Jyotisha Ephemeris
    ancient_ephemeris = generate_ancient_ephemeris(now_utc)
    export_generic_data("Classical_Texts/Surya_Siddhanta_Ephemeris", ancient_ephemeris)

    # Phase 5.2: Kala Nirnaya (Dharma Sindhu) - Viddha Tithi Analysis
    # Using current panchanga data for a real analysis
    kn_engine = KalaNirnayaEngine(
        latitude=current_mundane["latitude"], longitude=current_mundane["longitude"]
    )
    # Generate a sample Kala Nirnaya report for Ekadashi determination
    kala_report = {
        "Ekadashi_Smarta": kn_engine.determine_ekadashi(
            ekadashi_start_jd=2461098.3,
            ekadashi_end_jd=2461099.4,
            dashami_end_jd=2461098.2,
            dvadashi_start_jd=2461099.4,
            sunrise_jd=2461098.75,
            next_sunrise_jd=2461099.75,
            tradition="Smarta",
        ),
        "Ekadashi_Vaishnava": kn_engine.determine_ekadashi(
            ekadashi_start_jd=2461098.3,
            ekadashi_end_jd=2461099.4,
            dashami_end_jd=2461098.2,
            dvadashi_start_jd=2461099.4,
            sunrise_jd=2461098.75,
            next_sunrise_jd=2461099.75,
            tradition="Vaishnava",
        ),
        "Punya_Kaal_Makara": kn_engine.calculate_punya_kaal(
            "Makara", 2461098.5, 2461098.75, 2461099.0
        ),
    }
    export_generic_data("Classical_Texts/Kala_Nirnaya_Report", kala_report)

    # Phase 5.3: Advanced Vastu Math (Ayadi Shadvarga)
    vastu_engine = AyadiShadvargaEngine()
    vastu_shadvarga = vastu_engine.calculate_full_shadvarga(
        length_hasta=15.0, breadth_hasta=12.0, height_hasta=10.0
    )
    export_generic_data("Classical_Texts/Vastu_Ayadi_Shadvarga_Report", vastu_shadvarga)

    # Phase 5.4: Anka Yantra (Magic Squares & Katapayadi)
    yantra_engine = AnkaYantraEngine()
    yantra_report = {
        "Navagraha_Yantras": {},
    }
    for graha in [
        "Sun",
        "Moon",
        "Mars",
        "Mercury",
        "Jupiter",
        "Venus",
        "Saturn",
        "Rahu",
        "Ketu",
    ]:
        yantra_report["Navagraha_Yantras"][graha] = (
            yantra_engine.generate_planetary_yantra(graha)
        )
    export_generic_data("Classical_Texts/Anka_Yantra_Report", yantra_report)

    # Phase 5.5: Ashtakoota & Hemadri Remedial
    ashtakoota_engine = AshtakootaEngine()
    hemadri_engine = HemadriRemedialEngine()

    # Generate Hemadri remedial prescriptions for all planets
    planet_affliction_data = []
    for p_name in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
        if p_name in planets:
            house = planets_houses.get(p_name, 1)
            shadbala = total_shadbala.get(p_name, 400.0)
            planet_affliction_data.append(
                {"planet": p_name, "shadbala": shadbala, "house": house}
            )

    hemadri_report = hemadri_engine.generate_full_remedial_report(
        planet_affliction_data
    )
    export_generic_data("Classical_Texts/Hemadri_Remedial_Report", hemadri_report)

    # -------------------------------------------------------------------------
    # 17. MASTER MARRIAGE PREDICTION ENGINE (100% master.md coverage)
    # -------------------------------------------------------------------------
    logger.info("  Calculating Master Marriage Prediction...")

    # D9 calculations computed instantly as var 'div_charts' may not persist in memory from Phase 3 loop
    from astrology.horoscope.divisional import divisional

    d9_planets_lon = {}
    for p_name, p_lon in planets.items():
        ds, ddeg = divisional(p_lon, 9)
        d9_planets_lon[p_name] = (ds * 30.0) + ddeg

    asc_s, asc_d = divisional(asc, 9)
    d9_asc_lon = (asc_s * 30.0) + asc_d

    # Calculate exact chronological age based on current dt
    # now_utc and birth_dt are already guaranteed to be offset-aware by this point in main.py
    age_seconds = (now_utc - birth_dt).total_seconds()
    current_year_age = int(age_seconds / (365.25 * 24 * 3600))

    # Initialize and run Master Marriage Engine
    marriage_engine = MasterMarriageEngine(
        birth_data=BIRTH,
        planets=planets,
        asc_lon=asc,
        moon_lon=planets.get("Moon", 0.0),
        d9_planets=d9_planets_lon,
        d9_asc_lon=d9_asc_lon,
        dasha_data=v_seq,
        planetary_states=planetary_states,
        kp_data={
            "Ruling_Planets": kp_ruling_planets,
            "House_Significators": kp_house_significators,
            "Planetary_Significators": kp_planetary_sigs,
            "significators": kp_sigs_raw,
            "Cusps": kp_cusps,
            "Cusps_Detailed": kp_cusps_detailed,
            "Planetary_Details": kp_sub_lords,
        },
        tajika_data=sahams_val,
        jaimini_data={
            "Chara_Karakas": chara_karakas(planets),
            "Arudha_Lagnas": all_arudhas(asc, planets),
            "Chara_Dasha": chara_seq,
        },
        current_mundane_planets=current_mundane,
        current_year_age=current_year_age,
        additional_dashas={
            "Kaala_Chakra_Dasha": kcd_data if "kcd_data" in locals() else None,
            "Yogini_Dasha": yogini_seq if "yogini_seq" in locals() else None,
            "Narayana_Dasha": narayana_seq if "narayana_seq" in locals() else None,
            "Jaimini_Sthira_Dasha": sthira_seq if "sthira_seq" in locals() else None,
            "Ashtakavarga_Dasha": ashtakavarga_dasha
            if "ashtakavarga_dasha" in locals()
            else None,
        },
        system_context={
            "master_md_path": "tests/docs/vivah_researches/master.md",
            "panchanga_data": panchanga_data if "panchanga_data" in locals() else None,
            "prashna_report": prashna if "prashna" in locals() else None,
            "kp_horary_chart": horary_chart if "horary_chart" in locals() else None,
            "tajika_yogas": tajika_yogas_list
            if "tajika_yogas_list" in locals()
            else None,
            "tajika_annual_yogini": annual_yogini
            if "annual_yogini" in locals()
            else None,
            "tajika_patyayini": patyayini_seq if "patyayini_seq" in locals() else None,
            "lal_kitab_debts": lk_debts if "lk_debts" in locals() else None,
            "lal_kitab_35y": lk_dasha_now if "lk_dasha_now" in locals() else None,
            "jaimini_advanced": jaimini_advanced
            if "jaimini_advanced" in locals()
            else None,
            "nadi_report": nadi_report if "nadi_report" in locals() else None,
            "nadi_timings": nadi_timings if "nadi_timings" in locals() else None,
            "nadi_bnn": bnn_data if "bnn_data" in locals() else None,
            "nadi_directional_transits": nadi_directional
            if "nadi_directional" in locals()
            else None,
            "nadi_600_micro_transits": nadi_600_micro
            if "nadi_600_micro" in locals()
            else None,
            "nadi_600_progression": nadi_600_prog
            if "nadi_600_prog" in locals()
            else None,
            "bhrigu_annual_progression": bhrigu_prog
            if "bhrigu_prog" in locals()
            else None,
            "jaimini_al_transit": jaimini_al_transit
            if "jaimini_al_transit" in locals()
            else None,
            "jaimini_karakamsha_transit": jaimini_kl_transit
            if "jaimini_kl_transit" in locals()
            else None,
            "jaimini_upapada_transit": jaimini_ul_transit
            if "jaimini_ul_transit" in locals()
            else None,
            "jaimini_amsha_transit": jaimini_amsha_transit
            if "jaimini_amsha_transit" in locals()
            else None,
            "jaimini_trinity_transit": jaimini_trinity_transit
            if "jaimini_trinity_transit" in locals()
            else None,
            "transit_vedha_report": transit_vedha_report
            if "transit_vedha_report" in locals()
            else None,
            "dual_reference_transits": dual_ref if "dual_ref" in locals() else None,
            "saptashalaka_chakra": saptashalaka if "saptashalaka" in locals() else None,
            "prasna_gochara_transits": prasna_gochara
            if "prasna_gochara" in locals()
            else None,
            "medical_report": ayurvedic_profile
            if "ayurvedic_profile" in locals()
            else None,
            "gemology_report": ratna_data if "ratna_data" in locals() else None,
            "longevity_report": longevity_report
            if "longevity_report" in locals()
            else None,
            "samudrika_report": samudrika_report
            if "samudrika_report" in locals()
            else None,
            "svara_report": svara if "svara" in locals() else None,
            "muhurta_report": muhurta if "muhurta" in locals() else None,
            "vastu_report": vastu if "vastu" in locals() else None,
            "world_status": world_status if "world_status" in locals() else None,
            "sankranti_report": sankranti_report
            if "sankranti_report" in locals()
            else None,
            "sakuna_report": sakuna_report if "sakuna_report" in locals() else None,
            "classical_texts": {
                "surya_siddhanta_ephemeris": ancient_ephemeris
                if "ancient_ephemeris" in locals()
                else None,
                "kala_nirnaya": kala_report if "kala_report" in locals() else None,
                "vastu_ayadi_shadvarga": vastu_shadvarga
                if "vastu_shadvarga" in locals()
                else None,
                "anka_yantra": yantra_report if "yantra_report" in locals() else None,
                "hemadri_remedial": hemadri_report
                if "hemadri_report" in locals()
                else None,
            },
        },
    )

    marriage_analysis = marriage_engine.generate_complete_analysis()

    # Export logic with Pathlib
    output_dir = Path("output") / "Relationship"
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "Master_Marriage_Analysis.json"

    with output_file.open("w", encoding="utf-8") as f:
        json.dump(marriage_analysis, f, indent=4, default=str)

    logger.info(
        "\n[SUCCESS] All astrological systems computed and exported to 'output/' directory."
    )

    # Final 1:1 Panchanga Output Parity (Matching PHP panchang-core) - already counted in [14/14]
    from astrology.panchanga.output_generator import OutputGeneratorService
    from astrology.panchanga.panchang_service import PanchangService
    from astronomy.eclipse_service import EclipseService
    from config import PANCHANGA_CALENDAR_TYPE

    CALENDAR_TYPE = PANCHANGA_CALENDAR_TYPE

    ps = PanchangService(jme)
    es = EclipseService(jme)
    og = OutputGeneratorService(ps, es)

    altitude = BIRTH.get("altitude", 0.0)
    parity_outputs = generate_panchanga_parity_outputs(
        og,
        Path(__file__).resolve().parent / "output" / "panchanga",
        root=Path(__file__).resolve().parent,
        calendar_type=CALENDAR_TYPE.lower(),
        latitude=BIRTH["latitude"],
        longitude=BIRTH["longitude"],
        timezone=BIRTH["timezone"],
        elevation=altitude,
    )
    logger.info(
        "Generated Panchanga parity outputs: %s",
        ", ".join(path.name for path in parity_outputs),
    )


if __name__ == "__main__":
    main()
