from typing import Dict, Any, List
from astrology.constants import ZODIAC_SIGNS, SIGN_LORDS, NATURAL_MALEFICS
from astrology.horoscope.divisional import d3_drekkana, d9_navamsa
from astrology.core import get_house_num_from_lagna, get_sign
from astrology.strengths.combustion import is_combust
from astrology.horoscope.aspects import get_aspects_to_planet
from astrology.yogas.utils import get_planet_dignity

PLANET_DOSHAS = {
    "Sun": "Pitta (Fire/Bile)",
    "Moon": "Kapha (Water/Phlegm)",
    "Mars": "Pitta (Fire/Bile)",
    "Mercury": "Tridosha (Mixed)",
    "Jupiter": "Kapha (Phlegm/Ether)",
    "Venus": "Kapha (Water/Phlegm)",
    "Saturn": "Vata (Air/Wind)",
    "Rahu": "Vata (Air/Wind)",
    "Ketu": "Vata (Air/Wind)",
}

# Kala Purusha (Cosmic Man) — Zodiac Sign → Body Part Mapping
# Source: BPHS, Brihat Jataka, Saravali
KALA_PURUSHA = {
    0: {"body_region": "Head, Brain, Cranium", "sign": "Aries"},
    1: {"body_region": "Face, Neck, Throat, Right Eye", "sign": "Taurus"},
    2: {"body_region": "Shoulders, Arms, Hands, Upper Chest, Lungs", "sign": "Gemini"},
    3: {"body_region": "Chest, Breast, Stomach, Ribs", "sign": "Cancer"},
    4: {"body_region": "Heart, Upper Back, Spine, Aorta", "sign": "Leo"},
    5: {
        "body_region": "Intestines, Lower Abdomen, Digestive Tract, Navel",
        "sign": "Virgo",
    },
    6: {"body_region": "Kidneys, Lumbar Region, Lower Back, Bladder", "sign": "Libra"},
    7: {
        "body_region": "Reproductive Organs, Rectum, Pelvic Region, Excretory System",
        "sign": "Scorpio",
    },
    8: {"body_region": "Hips, Thighs, Sciatic Nerve, Liver", "sign": "Sagittarius"},
    9: {"body_region": "Knees, Joints, Bones, Skeletal Structure", "sign": "Capricorn"},
    10: {
        "body_region": "Calves, Shins, Ankles, Circulation System",
        "sign": "Aquarius",
    },
    11: {"body_region": "Feet, Toes, Lymphatic System", "sign": "Pisces"},
}

# Sapta Dhatus (Seven Bodily Tissues) — Planet → Tissue Rulership
# Source: BPHS Medical Chapter, Charaka Samhita, Sushruta Samhita
# Note: Only the 7 visible Grahas have classical Dhatu mappings.
# Rahu/Ketu (shadow planets) afflict Dhatus indirectly, not rule them.
SAPTA_DHATUS = {
    "Sun": {
        "dhatu": "Asthi (Bones)",
        "tissue_function": "Structural framework, skeletal strength, calcium metabolism",
    },
    "Moon": {
        "dhatu": "Rakta (Blood)",
        "tissue_function": "Circulation, hormonal balance, emotional fluidity, menstrual health",
    },
    "Mars": {
        "dhatu": "Majja (Bone Marrow/Nerve)",
        "tissue_function": "Immunity, neural function, reflexive energy, marrow production",
    },
    "Mercury": {
        "dhatu": "Rasa (Plasma/Lymph)",
        "tissue_function": "Nutrient transport, skin sensitivity, hydration, intellectual processing",
    },
    "Jupiter": {
        "dhatu": "Meda (Fat/Adipose)",
        "tissue_function": "Energy storage, hormonal cushioning, organ protection, liver function",
    },
    "Venus": {
        "dhatu": "Shukra (Reproductive/Semen)",
        "tissue_function": "Fertility, sexual vitality, hormonal balance, creative energy",
    },
    "Saturn": {
        "dhatu": "Mamsa (Muscle Tissue)",
        "tissue_function": "Muscular strength, body stability, joint support, physical endurance",
    },
}

# Planetary Pathologies — Classical diseases attributed to each planet when afflicted.
# Source: BPHS (Ch. 3 & 84), Phaladeepika (Ch. 2), Brihat Jataka (Ch. 2),
#         Jataka Parijata, Charaka Samhita, Sushruta Samhita, Madhava Nidana
# All disease names use classical Ayurvedic/Sanskrit terminology.
PLANETARY_PATHOLOGIES = {
    "Sun": {
        "afflicted_diseases": [
            "Hridaya Roga (heart diseases & cardiac weakness)",
            "Netra Roga (eye diseases, especially right eye)",
            "Asthi Bhagna & Asthi Kshaya (bone fractures & bone degeneration)",
            "Raktachapa Vriddhi (high blood pressure)",
            "Shirahshula (headaches & migraines)",
            "Jwara & Ushna Vikara (fevers & heat-related disorders, Pitta imbalance)",
            "Pittaja Vikara (bile disorders & liver inflammation)",
            "Khalitya (hair thinning & baldness)",
            "Amlapitta & Parinama Shula (gastric ulcers & acid disorders)",
        ],
        "body_rulership": "Hridaya (Heart), Netra (Eyes), Shira (Head), Asthi (Bones), Udara (Stomach)",
    },
    "Moon": {
        "afflicted_diseases": [
            "Unmada & Mano Roga (mental disorders, Vishada/depression, anxiety)",
            "Nidra Vikara (sleep disorders — Anidra/insomnia, Atinidra/excess sleep)",
            "Shotha (fluid retention & edema)",
            "Kasa, Pratishyaya & Kaphaja Vikara (cold, cough & respiratory mucus)",
            "Pandu Roga (anemia & blood deficiency)",
            "Artava Vikara (menstrual irregularities & uterine disorders)",
            "Mutraghata & Vrikka Roga (kidney & bladder dysfunction)",
            "Galaganda (goitre/thyroid swelling)",
            "Urdhvanga Roga (diseases of the upper body — allergies & sensitivities)",
        ],
        "body_rulership": "Manas (Mind), Rakta (Blood), Stana (Breasts), Garbhashaya (Uterus), Udara (Stomach), Rasa (Lymph), Vama Netra (Left Eye)",
    },
    "Mars": {
        "afflicted_diseases": [
            "Aghataja Vrana (accidents, burns, cuts & surgical wounds)",
            "Rakta Pitta & Raktaja Vikara (blood disorders, hemorrhage, Raktachapa/blood pressure)",
            "Mamsa Shula & Shotha (muscular pain & inflammation)",
            "Pidika, Visarpa & Pittaja Kushtha (boils, erysipelas & Pitta skin rashes)",
            "Vishama Jwara (acute inflammatory fevers)",
            "Arsha, Bhagandara & Gudaja Roga (piles, fistula & rectal diseases)",
            "Shiro Abhighata (head injuries & concussions)",
            "Upadamsha & Mutrakricchra (genital infections & urinary disorders)",
            "Yakrit Vikara & Pittaja Roga (liver inflammation & bile excess)",
        ],
        "body_rulership": "Rakta (Blood), Mamsa (Muscles), Majja (Marrow), Shira (Head), Upastha (Genitals), Guda (Rectum)",
    },
    "Mercury": {
        "afflicted_diseases": [
            "Vataja Naadi Vikara (nervous disorders — tremors, tics, nerve pain)",
            "Vakya Dosha & Minmina (speech impediments & stammering)",
            "Kushtha Roga (skin diseases — Vicharchika/eczema, Kitibha/psoriasis, Shvitra/vitiligo)",
            "Shvasa & Tamaka Shvasa (asthma & respiratory spasms)",
            "Grahani Roga & Adhmana (intestinal disorders, flatulence & bloating)",
            "Chittodvega & Anavasthita Chitta (mental restlessness & inability to concentrate)",
            "Galaganda (goitre/thyroid swelling)",
            "Smriti Bhramsha (memory loss & cognitive impairment)",
            "Nasaroga & Pratishyaya (nasal & sinus afflictions)",
        ],
        "body_rulership": "Naadi (Nervous System), Tvak (Skin), Phupphusa (Lungs), Antra (Intestines), Jihva (Tongue), Hasta (Hands)",
    },
    "Jupiter": {
        "afflicted_diseases": [
            "Sthaulya & Medoroga (obesity & excessive fat accumulation)",
            "Prameha & Madhumeha (urinary/sugar disorders including Madhumeha/diabetes)",
            "Yakrit Vriddhi & Yakrit Roga (liver enlargement & liver diseases)",
            "Kamala & Pittashaya Roga (jaundice & gallbladder problems)",
            "Granthi & Arbuda (tumors & abnormal growths)",
            "Karna Roga & Badhirya (ear diseases & hearing impairment)",
            "Prameha Poorvarupa (early-stage sugar metabolism disorders)",
            "Pliha Roga (spleen disorders)",
            "Meda Dhatu Dushti (fat tissue vitiation & lipid disorders)",
        ],
        "body_rulership": "Yakrit (Liver), Meda (Fat), Pliha (Spleen), Karna (Ears), Uru (Thighs), Agnyashaya (Pancreas)",
    },
    "Venus": {
        "afflicted_diseases": [
            "Vandhyatva & Artava Kshaya (infertility & reproductive disorders)",
            "Upadamsha & Phiranga (venereal diseases)",
            "Ashmari & Vrikka Roga (kidney stones & renal disorders)",
            "Prameha & Ikshurasa Meha (sugar-related urinary disorders, Kapha excess)",
            "Mutrakricchra (painful/difficult urination)",
            "Dhatukshaya & Shukra Vikara (tissue depletion & reproductive fluid disorders)",
            "Kantha Roga & Tundikeri (throat diseases & tonsillar swelling)",
            "Mukha Roga & Vyanga (facial diseases & blemishes)",
            "Netra Roga — Vama Netra (eye disorders, left eye weakness)",
        ],
        "body_rulership": "Vrikka (Kidneys), Shukrashaya (Reproductive Organs), Mukha (Face), Kantha (Throat), Netra (Eyes)",
    },
    "Saturn": {
        "afflicted_diseases": [
            "Chirakari Roga (chronic & long-term degenerative conditions)",
            "Sandhigata Vata & Amavata (arthritis, rheumatism & joint pain)",
            "Pakshavadha & Kampavata (paralysis, tremors & nerve degeneration)",
            "Danta Roga & Dantavestha (dental problems & gum diseases)",
            "Vishada & Dainya (depression, melancholia & chronic fatigue/Klaibyata)",
            "Vibandha (constipation & bowel obstruction)",
            "Siraja Granthi (varicose veins & venous disorders)",
            "Asthi Kshaya & Majja Kshaya (bone & marrow depletion)",
            "Arbuda — Chirakari (chronic, slow-developing tumors/malignancies)",
            "Sheeta Vikara & Vataja Nanatmaja (cold extremities & Vata disorders)",
        ],
        "body_rulership": "Asthi (Bones), Danta (Teeth), Naadi (Nerves), Sandhi (Joints), Janu (Knees), Jangha (Legs), Kesha (Hair)",
    },
    "Rahu": {
        "afflicted_diseases": [
            "Ajnata Roga (mysterious & hard-to-diagnose ailments)",
            "Visha Vikara (poisoning — Dushi Visha/cumulative toxins, Anna Visha/food poison)",
            "Bhaya Roga & Unmada (phobias, obsessions & psychotic episodes)",
            "Apasmara (epilepsy & sudden seizures)",
            "Aupsargika Roga & Janapadodhvamsa (infectious spread & epidemics)",
            "Kotha & Agantuja Kushtha (sudden, unexplained skin eruptions)",
            "Bhrama & Moha (hallucinations & delusional states)",
            "Sarpa Damsha & Keeta Damsha (snake bites & insect bites)",
            "Krimi Roga (parasitic infections & worm infestations)",
            "Madatyaya & Pana Vikara (harmful habits — intoxication & substance excess)",
        ],
        "body_rulership": "Manas-Sharira (psychic body), Tvak (Skin), Antra-Krimi (intestinal parasites), Vyadhikshamatva (immunity)",
    },
    "Ketu": {
        "afflicted_diseases": [
            "Agantuja Roga (sudden, unexplained illnesses)",
            "Agni-Shastra Abhighata (injuries from fire or sharp instruments)",
            "Manasa-Sharira Vikara & Karma Roga (psychosomatic & karmic diseases)",
            "Mahamari (epidemics of unknown origin)",
            "Krimi Roga — Purishaja (intestinal worms & parasites)",
            "Vishama Jwara — Agantuja (sudden-onset fevers of external origin)",
            "Bhutavidya Vikara (spiritual afflictions & possession symptoms)",
            "Paada Roga & Adho-Anga Vikara (foot injuries & lower extremity diseases)",
            "Oja Kshaya (depletion of vital essence / immunity collapse)",
            "Naadi Kshata & Vata Nanatmaja (nerve damage & neuropathic conditions)",
        ],
        "body_rulership": "Paada (Feet), Kati-Pradesha (lower spine), Naadi (Nerves), Sukshma Sharira (subtle/psychic body)",
    },
}

# House-based Disease Significations (Medical Astrology)
# Source: BPHS, Phaladeepika, Saravali
HOUSE_HEALTH_SIGNIFICATIONS = {
    1: "Overall constitution, head, brain, vitality, physical appearance",
    2: "Face, right eye, teeth, mouth, speech disorders, food poisoning",
    3: "Shoulders, arms, ears, throat, upper respiratory system, courage",
    4: "Chest, lungs, heart, breast, emotional health, stomach lining",
    5: "Stomach, upper abdomen, mind/intellect, heart (secondary), spleen",
    6: "Diseases, immunity, intestines, digestive disorders, enemies of health, wounds, debts",
    7: "Kidneys, lower abdomen, bladder, reproductive tract, sexual health",
    8: "Chronic diseases, death, longevity crisis, genitals, rectum, pelvic region, hidden illnesses",
    9: "Hips, thighs, arterial system, sciatic nerve, vitality reserve",
    10: "Knees, joints, back, spine, skeletal framework, career-related stress ailments",
    11: "Calves, shins, left ear, circulatory system, income (financial health)",
    12: "Feet, left eye, hospitalization, confinement, sleep disorders, spiritual problems, bed pleasures",
}

BPHS_DREKKANA_MATRIX = [
    ["Head", "Neck", "Pelvis"],  # 1st House
    ["Right Eye", "Right Shoulder", "Organ of Generation"],  # 2nd House
    ["Right Ear", "Right Arm", "Right Testicle/Ovary"],  # 3rd House
    ["Right Nostril", "Right Side of Body", "Right Thigh"],  # 4th House
    ["Right Cheek", "Right Heart", "Right Knee"],  # 5th House
    ["Right Jaw", "Right Lung/Breast", "Left Calf"],  # 6th House
    ["Mouth", "Navel", "Legs/Feet"],  # 7th House
    ["Left Jaw", "Left Lung/Breast", "Left Calf"],  # 8th House
    ["Left Cheek", "Left Heart", "Left Knee"],  # 9th House
    ["Left Nostril", "Left Side of Body", "Left Thigh"],  # 10th House
    ["Left Ear", "Left Arm", "Left Testicle/Ovary"],  # 11th House
    ["Left Eye", "Left Shoulder", "Anus"],  # 12th House
]


def analyze_vitality_planet(
    planet_name: str,
    lon: float,
    asc_sign_idx: int,
    sun_lon: float,
    planets: Dict[str, float],
) -> List[str]:
    """Analyzes a planet (like Lagna Lord or Moon) for strict classical afflictions."""
    afflictions = []

    # 1. Dusthana
    p_sign_idx = get_sign(lon)
    house_num = get_house_num_from_lagna(p_sign_idx, asc_sign_idx)
    if house_num in [6, 8, 12]:
        afflictions.append(f"Placed in Dusthana ({house_num}th house)")

    # 2. Combustion
    combust, _, _ = is_combust(planet_name, lon, sun_lon)
    if combust:
        afflictions.append(f"Combust (Burned by Sun)")

    # 3. Debilitation
    dignity = get_planet_dignity(planet_name, lon)
    if dignity == "Debilitated":
        afflictions.append("Debilitated (Neecha)")

    # 4. Malefic Aspects
    aspecting_planets = get_aspects_to_planet(planet_name, planets)
    malefics_aspecting = [p for p in aspecting_planets if p in NATURAL_MALEFICS]
    if malefics_aspecting:
        afflictions.append(f"Aspected by Malefics ({', '.join(malefics_aspecting)})")

    return afflictions


def calculate_ayurvedic_profile(
    planets: Dict[str, float], asc_deg: float, shadbala: Dict[str, float] = None
) -> Dict[str, Any]:
    """
    Calculates a comprehensive Ayurvedic and Medical Astrology profile based on the D1 chart.
    Implements classical BPHS Medical Astrology with:
    - Tridosha Constitutional Analysis
    - Core Vitality (Lagna Lord & Moon afflictions)
    - 22nd Drekkana (Khara Drekkana) for physical crisis
    - 64th Navamsa from Moon for traumatic crisis
    - Kala Purusha (Cosmic Anatomy) vulnerability mapping
    - Sapta Dhatu (Seven Tissues) analysis
    - Planetary Pathologies for all planets in Dusthana houses
    - House-based health significations for the 6th, 8th, and 12th houses
    """
    asc_deg = round(float(asc_deg), 9)
    asc_sign_idx = int(asc_deg / 30)

    # 1. Tridosha Calculation
    lagna_lord = SIGN_LORDS[asc_sign_idx]
    moon_lon = round(float(planets.get("Moon", 0.0)), 9)
    moon_sign_idx = int(moon_lon / 30)
    moon_lord = SIGN_LORDS[moon_sign_idx]

    strongest_planet = None
    if shadbala:
        classical = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        valid_bals = {p: shadbala[p] for p in classical if p in shadbala}
        if valid_bals:
            strongest_planet = max(valid_bals, key=valid_bals.get)

    if strongest_planet:
        dominant_dosha = f"Primary: {PLANET_DOSHAS[strongest_planet]} (Strongest Planet), Secondary: {PLANET_DOSHAS[lagna_lord]} (Lagna Lord)"
    else:
        dominant_dosha = f"{PLANET_DOSHAS[lagna_lord]} & {PLANET_DOSHAS[moon_lord]}"

    # --- DEEP CLASSICAL HEALTH CHECKS ---
    sun_lon = planets.get("Sun", 0.0)

    # 2. Core Vitality Analysis (Lagna Lord and Moon)
    lagna_lord_lon = planets.get(lagna_lord, 0.0)
    ll_afflictions = analyze_vitality_planet(
        lagna_lord, lagna_lord_lon, asc_sign_idx, sun_lon, planets
    )
    moon_afflictions = analyze_vitality_planet(
        "Moon", moon_lon, asc_sign_idx, sun_lon, planets
    )

    vitality_report = "Strong baseline immunity."
    if ll_afflictions or moon_afflictions:
        vitality_report = "Compromised immunity detected."

    # 3. Khara Drekkana (22nd Drekkana from Lagna)
    khara_deg = (asc_deg + 210.0) % 360.0
    khara_sign_idx, _ = d3_drekkana(khara_deg)
    kharesh = SIGN_LORDS[khara_sign_idx]

    asc_drekkana_idx = int((asc_deg % 30) / 10)
    if asc_drekkana_idx > 2:
        asc_drekkana_idx = 2
    khara_body_part = BPHS_DREKKANA_MATRIX[7][asc_drekkana_idx]

    # 4. 64th Navamsa from Moon
    nav64_deg = (moon_lon + 210.0) % 360.0
    nav64_sign_idx, _ = d9_navamsa(nav64_deg)
    nav64_lord = SIGN_LORDS[nav64_sign_idx]

    # --- COMPREHENSIVE MEDICAL ANALYSIS ---

    # 5. Kala Purusha Vulnerability Map — Which body regions are under stress?
    kala_purusha_vulnerabilities = []
    for planet_name in [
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
        p_lon = planets.get(planet_name, 0.0)
        p_sign_idx = get_sign(p_lon)
        p_house = get_house_num_from_lagna(p_sign_idx, asc_sign_idx)

        if p_house in [6, 8, 12]:
            body_info = KALA_PURUSHA.get(p_sign_idx, {})
            kala_purusha_vulnerabilities.append(
                {
                    "planet": planet_name,
                    "sign_placement": ZODIAC_SIGNS[p_sign_idx],
                    "house": p_house,
                    "vulnerable_body_region": body_info.get("body_region", "Unknown"),
                    "interpretation": f"{planet_name} in {ZODIAC_SIGNS[p_sign_idx]} ({p_house}th house) creates vulnerability in the {body_info.get('body_region', 'Unknown')} region.",
                }
            )

    # 6. Sapta Dhatu Analysis — Which tissues are weakened?
    dhatu_vulnerabilities = []
    for planet_name in [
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
        p_lon = planets.get(planet_name, 0.0)
        p_sign_idx = get_sign(p_lon)
        p_house = get_house_num_from_lagna(p_sign_idx, asc_sign_idx)

        dignity = get_planet_dignity(planet_name, p_lon)
        combust, _, _ = is_combust(planet_name, p_lon, sun_lon)
        aspecting = get_aspects_to_planet(planet_name, planets)
        mal_aspects = [p for p in aspecting if p in NATURAL_MALEFICS]
        is_afflicted = (
            (p_house in [6, 8, 12])
            or (dignity == "Debilitated")
            or combust
            or len(mal_aspects) >= 2
        )

        if is_afflicted and planet_name in SAPTA_DHATUS:
            dhatu_info = SAPTA_DHATUS[planet_name]
            reasons = []
            if p_house in [6, 8, 12]:
                reasons.append(f"placed in Dusthana ({p_house}th house)")
            if dignity == "Debilitated":
                reasons.append("debilitated")
            if combust:
                reasons.append("combust")
            if len(mal_aspects) >= 2:
                reasons.append(
                    f"heavily aspected by malefics ({', '.join(mal_aspects)})"
                )
            dhatu_vulnerabilities.append(
                {
                    "planet": planet_name,
                    "dhatu": dhatu_info["dhatu"],
                    "tissue_function": dhatu_info["tissue_function"],
                    "affliction_reasons": reasons,
                    "interpretation": f"{planet_name} is afflicted ({', '.join(reasons)}), weakening the {dhatu_info['dhatu']} tissue. This may cause issues related to: {dhatu_info['tissue_function']}.",
                }
            )

    # 7. Planetary Pathology Scanner — Which specific diseases are indicated?
    pathological_susceptibilities = []
    for planet_name in [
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
        p_lon = planets.get(planet_name, 0.0)
        p_sign_idx = get_sign(p_lon)
        p_house = get_house_num_from_lagna(p_sign_idx, asc_sign_idx)

        dignity = get_planet_dignity(planet_name, p_lon)
        combust, _, _ = is_combust(planet_name, p_lon, sun_lon)
        aspecting = get_aspects_to_planet(planet_name, planets)
        mal_aspects = [p for p in aspecting if p in NATURAL_MALEFICS]

        # A planet is pathologically active if it's in 6, 8, or 12, or debilitated, or combust
        is_pathologically_active = (
            (p_house in [6, 8, 12]) or (dignity == "Debilitated") or combust
        )

        if is_pathologically_active and planet_name in PLANETARY_PATHOLOGIES:
            patho = PLANETARY_PATHOLOGIES[planet_name]
            pathological_susceptibilities.append(
                {
                    "planet": planet_name,
                    "placement": f"{ZODIAC_SIGNS[p_sign_idx]} ({p_house}th house)",
                    "dignity": dignity if dignity else "Normal",
                    "is_combust": combust,
                    "body_rulership": patho["body_rulership"],
                    "susceptible_diseases": patho["afflicted_diseases"],
                    "malefic_aspects": mal_aspects if mal_aspects else ["None"],
                }
            )

    # 8. House-based Health Analysis for Dusthana Houses (6, 8, 12)
    dusthana_health = {}
    for dh in [6, 8, 12]:
        dh_sign_idx = (asc_sign_idx + dh - 1) % 12
        dh_lord = SIGN_LORDS[dh_sign_idx]
        dh_lord_lon = planets.get(dh_lord, 0.0)
        dh_lord_sign = get_sign(dh_lord_lon)
        dh_lord_house = get_house_num_from_lagna(dh_lord_sign, asc_sign_idx)
        dh_lord_dignity = get_planet_dignity(dh_lord, dh_lord_lon)

        # Planets occupying this Dusthana
        occupants = []
        for pname in [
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
            pl = planets.get(pname, 0.0)
            ps = get_sign(pl)
            ph = get_house_num_from_lagna(ps, asc_sign_idx)
            if ph == dh:
                occupants.append(pname)

        dusthana_health[f"{dh}th_house"] = {
            "sign": ZODIAC_SIGNS[dh_sign_idx],
            "signification": HOUSE_HEALTH_SIGNIFICATIONS.get(dh, ""),
            "lord": dh_lord,
            "lord_placement": f"{ZODIAC_SIGNS[dh_lord_sign]} ({dh_lord_house}th house)",
            "lord_dignity": dh_lord_dignity if dh_lord_dignity else "Normal",
            "occupying_planets": occupants if occupants else ["Empty"],
        }

    # 9. Complete Dosha Breakdown per Planet
    dosha_breakdown = {}
    for planet_name in [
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
        dosha_breakdown[planet_name] = PLANET_DOSHAS.get(planet_name, "Unknown")

    return {
        "constitutional_dosha": {
            "lagna_lord": lagna_lord,
            "moon_lord": moon_lord,
            "strongest_planet": strongest_planet,
            "primary_dosha_makeup": dominant_dosha,
            "dosha_breakdown_by_planet": dosha_breakdown,
        },
        "vitality_and_immunity": {
            "status": vitality_report,
            "lagna_lord_afflictions": ll_afflictions if ll_afflictions else ["None"],
            "moon_afflictions": moon_afflictions if moon_afflictions else ["None"],
        },
        "bphs_critical_health_points": {
            "khara_drekkana_22nd": {
                "kharesh_lord": kharesh,
                "highly_susceptible_body_part": khara_body_part,
                "description": "The 22nd Drekkana from Lagna. Its lord (Kharesh) and the body part it signifies are highly vulnerable to disease, surgery, or crisis during its periods.",
            },
            "64th_navamsa_from_moon": {
                "lord": nav64_lord,
                "description": "The 64th Navamsa lord indicates sudden health crises, psychological trauma, or severe illness when activated by malefic transits or dashas.",
            },
        },
        "kala_purusha_anatomy": {
            "description": "Planets placed in Dusthana houses (6th, 8th, 12th) activate disease in the body region ruled by their sign in the Kala Purusha (Cosmic Man) framework.",
            "vulnerable_regions": (
                kala_purusha_vulnerabilities
                if kala_purusha_vulnerabilities
                else [
                    {
                        "status": "No planets in Dusthana signs — strong anatomical resilience."
                    }
                ]
            ),
        },
        "sapta_dhatu_tissue_analysis": {
            "description": "Each planet governs a specific bodily tissue (Dhatu). When a planet is severely afflicted (Dusthana, Debilitation, Combustion, or heavy malefic aspects), its corresponding tissue weakens.",
            "weakened_tissues": (
                dhatu_vulnerabilities
                if dhatu_vulnerabilities
                else [{"status": "All planetary Dhatus are adequately supported."}]
            ),
        },
        "pathological_susceptibilities": {
            "description": "Based on classical texts (BPHS, Phaladeepika, Saravali), planets placed in Dusthana houses or suffering from debilitation/combustion indicate susceptibility to specific diseases.",
            "active_pathologies": (
                pathological_susceptibilities
                if pathological_susceptibilities
                else [
                    {
                        "status": "No major pathological indicators detected in this chart."
                    }
                ]
            ),
        },
        "dusthana_house_health_analysis": {
            "description": "Detailed analysis of the 6th (Disease), 8th (Chronic/Death), and 12th (Hospitalization) houses — their lords, occupants, and health implications.",
            "houses": dusthana_health,
        },
        "ayurvedic_advice": "Focus on pacifying the dominant Dosha through diet and lifestyle. Extra caution is advised during the planetary periods of the Kharesh, 64th Navamsa Lord, and any planet triggering active pathologies. Consult an Ayurvedic practitioner for personalized Dosha management.",
    }
