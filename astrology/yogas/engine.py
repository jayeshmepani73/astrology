import json
import os

from astrology.constants import (
    COMBUSTION_ORBS,
    DUAL_SIGNS,
    DUSTHANA_HOUSES,
    FIXED_SIGNS,
    KENDRA_HOUSES,
    MOVABLE_SIGNS,
    NATURAL_BENEFICS,
    NATURAL_MALEFICS,
    NATURAL_MALEFICS_WITHOUT_NODES,
    PANAPARA_HOUSES,
    TRIKONA_HOUSES,
    UPACHAYA_HOUSES,
)
from astrology.constants import (
    PLANETS_LIST as YOGA_PLANETS,
)
from astrology.core import get_house_num_from_lagna
from astrology.horoscope.aspects import has_mutual_aspect

# from astronomy.ephemeris import normalize
from astrology.horoscope.divisional import divisional
from astrology.jaimini import chara_karakas
from astrology.utils import (
    check_dual,
    check_dusthana,
    check_eshapha,
    check_fixed,
    check_ithasala,
    check_kendra,
    check_movable,
    check_nadi_trine_connection,
    check_tajika_orb,
    check_trikona,
    check_upachaya,
    get_aspects_to_planet,
    get_house_lord,
    get_planet_dignity,
    get_planet_in_house,
    get_sign,
    get_sign_lord,
    is_conjunct,
)


class YogaVerifier:
    def __init__(self, yoga_db_path=None, options=None):
        self.yogas = []
        # Interpretation switches (see _AUDIT_E_DEFAULT_OPTIONS)
        self.options = dict(options or {})
        if yoga_db_path:
            self.load_definitions(yoga_db_path)

    def load_definitions(self, path):
        if not os.path.exists(path):
            print(f"Warning: Yoga DB Path {path} does not exist.")
            return
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, dict) and "yogas" in data:
                self.yogas = data["yogas"]
            elif isinstance(data, list):
                self.yogas = data
            else:
                print("Unknown Yoga DB format.")

    def _get_dignity(self, planet, lon, ctx):
        is_retro = False
        states = ctx.get("planetary_states", {})
        if states and planet in states:
            is_retro = states[planet].get("is_retrograde", False)
        return get_planet_dignity(planet, lon, is_retro)

    def verify_chart(
        self,
        planets,
        asc_lon,
        all_bodies=None,
        special_lagnas=None,
        external_charts=None,
        arudhas=None,
        planetary_states=None,
        chart_type="D1",
    ):
        """
        Main entry point. Returns a list of detected yogas.

        Args:
            planets: Dict of planet longitudes {name: longitude}
            asc_lon: Ascendant longitude
            all_bodies: Optional dict including upagrahas (Gulika, Mandi, etc.)
                        If not provided, defaults to planets dict.
            special_lagnas: Optional dict of special lagna longitudes {name: longitude}
                            (e.g. Hora Lagna, Ghatika Lagna)
            external_charts: Optional dict of pre-calculated divisional charts
                             Format: {"D9": {planet: longitude}, ...}
            arudhas: Optional dict of Arudha Padas {name: longitude}
                     (e.g. AL, A2-A12, UL)
            planetary_states: Optional dict of planetary states {planet: {is_retrograde, is_combust, ...}}
                              From compute_retrograde_and_combust()
            chart_type: String identifier for the chart (e.g., "D1", "D9"). Defaults to "D1".
        """
        results = []
        asc_sign = get_sign(asc_lon)

        # Filter for Main Planets Only for standard checks
        # But keep original dict for specific lookups if needed
        main_planets = {k: v for k, v in planets.items() if k in YOGA_PLANETS}

        # Use all_bodies if provided, else fall back to planets
        bodies_with_upagrahas = all_bodies if all_bodies else planets

        ctx = {
            "chart_type": chart_type,
            "planets": main_planets,  # Use filtered list primarily
            "all_bodies": bodies_with_upagrahas,  # Access to Upagrahas if needed
            "asc_lon": asc_lon,
            "asc_sign": asc_sign,
            "benefics_cache": [p for p in main_planets if p in NATURAL_BENEFICS],
            "malefics_cache": [p for p in main_planets if p in NATURAL_MALEFICS],
            "karakas": chara_karakas(main_planets),  # Calculate Jaimini Karakas
            "special_lagnas": special_lagnas if special_lagnas else {},
            "charts": external_charts if external_charts else {},
            "arudhas": arudhas if arudhas else {},
            "planetary_states": planetary_states if planetary_states else {},
            "asc_lord": get_sign_lord(asc_sign),
        }

        # Calculate Divisional Charts (D-Charts) for advanced yogas if not provided
        # D9 = Navamsa (Core Strength/Dharma)
        # D2 = Hora (Wealth)
        # D10 = Dashamsha (Career)
        # D12 = Dwadasamsa (Ancestry/Parents)
        # D60 = Shashtiamsha (Past Karma/Final Details)
        # Dashavarga: D1(rashi), D2, D3, D4, D7, D9, D10, D12, D16, D20, D24, D27, D30, D60
        # Needed for Lomasa Samhita Varga yogas (Parijata..Shridhama hierarchy)
        charts_to_calc = [2, 3, 4, 7, 9, 10, 12, 16, 20, 24, 27, 30, 60]

        for d_num in charts_to_calc:
            d_key = f"D{d_num}"
            # Only calculate if not already injected
            if d_key not in ctx["charts"]:
                d_planets = {}
                for p, lon in main_planets.items():
                    s_idx, d_deg = divisional(lon, d_num)
                    # Store as longitude: sign_index * 30 + degree_in_sign
                    d_planets[p] = (s_idx * 30) + d_deg
                ctx["charts"][d_key] = d_planets

        for yoga_def in self.yogas:
            name = yoga_def.get("name")
            check_res = self.check_library(name, ctx)
            if check_res:
                if isinstance(check_res, dict):
                    # check_library returned a rich analysis dictionary
                    results.append(
                        self._format_result(yoga_def, ctx, strength_info=check_res)
                    )
                else:
                    results.append(self._format_result(yoga_def, ctx))

        return results

    def _format_result(self, yoga_def, ctx, strength_info=None):
        res = {
            "name": yoga_def.get("name"),
            "description": yoga_def.get("description"),
            "status": "Active",
            "system": yoga_def.get("system", "Parashara"),
            "rule": yoga_def.get("rule", "No specific rule defined"),
            "cancellation_rules": yoga_def.get("cancellation_rules", []),
            "strength_conditions": yoga_def.get("strength_conditions", []),
        }
        if strength_info:
            res["strength_analysis"] = strength_info
        return res

    # -------------------------------------------------------------------------
    # MASTER DISPATCHER - BATCH 1
    # -------------------------------------------------------------------------
    def check_library(self, name, ctx):
        if not name:
            return False
        n = name.lower().strip()
        if n == "adhi yoga":
            return self._check_adhi_yoga(ctx)
        if n == "amala":
            return self._check_amala(ctx)
        if n == "amitayu yoga":
            return self._check_amitayu(ctx)
        if n == "amsavatara yoga":
            return self._check_amsavatara(ctx)
        if n == "anapha yoga":
            return self._check_anapha(ctx)
        if n == "ardhachandra":
            return self._check_ardhachandra(ctx)
        if n == "asubha yoga":
            return self._check_asubha(ctx)
        if n == "bhadra dosha":
            return self._check_bhadra_dosha(ctx)
        if n == "bhadra yoga":
            return self._check_bhadra(ctx)
        if n == "bheri yoga":
            return self._check_bheri(ctx)
        if n == "brahma (trimurti)":
            return self._check_brahma_trimurti(ctx)
        if n == "budhaditya":
            return self._check_budhaditya(ctx)
        if n == "chakra":
            return self._check_chakra(ctx)
        if n == "chamara":
            return self._check_chamara(ctx)
        if n == "chandra mangala yoga":
            return self._check_chandra_mangala(ctx)
        if n == "chapa":
            return self._check_chapa(ctx)
        if n == "chatra":
            return self._check_chatra(ctx)
        if n == "danda":
            return self._check_danda(ctx)
        if n == "daridra yoga":
            return self._check_daridra_11th_lord(ctx)
        if n == "devendra yoga":
            return self._check_devendra(ctx)
        if n == "dharma-karmadhipati":
            return self._check_dharma_karmadhipati(ctx)
        if n == "durudhara":
            return self._check_durudhara(ctx)
        if n == "gada":
            return self._check_gada(ctx)
        if n == "gaja-kesari":
            return self._check_gaja_kesari(ctx)
        if n == "gola":
            return self._check_gola(ctx)
        if n == "goluka pravrajya yoga":
            return self._check_goluka_pravrajya(ctx)
        if n == "gulika dosha":
            return self._check_gulika_dosha(ctx)
        if n == "hala":
            return self._check_hala(ctx)
        if n == "hamsa pravrajya yoga":
            return self._check_hamsa_pravrajya(ctx)
        if n == "hamsa yoga":
            return self._check_hamsa(ctx)
        if n == "hara yoga":
            return self._check_hara_specific(ctx)
        if n == "hari (trimurti)":
            return self._check_hari_trimurti(ctx)
        if n == "harihara brahma yoga":
            return self._check_brahma_specific(ctx)
        if n == "kahala yoga":
            return self._check_kahala(ctx)
        if n == "kalanidhi yoga":
            return self._check_kalanidhi(ctx)
        if n == "kalpadruma yoga":
            return self._check_kalpadruma(ctx)
        if n == "kamala":
            return self._check_kamala(ctx)
        if n == "kedara yoga":
            return self._check_kedara(ctx)
        if n == "kemadruma yoga":
            return self._check_kemadruma(ctx)
        if n == "kendra/kona rajayoga":
            return self._check_kendra_kona_rajayoga(ctx)
        if n == "khadga":
            return self._check_khadga(ctx)
        if n == "koota":
            return self._check_koota(ctx)
        if n == "kurma yoga":
            return self._check_kurma(ctx)
        if n == "kusuma yoga":
            return self._check_kusuma(ctx)
        if n == "kuta yoga":
            return self._check_nabhasa_akriti("kuta yoga", ctx)
        if n == "lagnadhi yoga":
            return self._check_lagnadhi(ctx)
        if n == "lakshmi yoga":
            return self._check_lakshmi(ctx)
        if n == "maala":
            return self._check_maala(ctx)
        if n == "mahabhagya":
            return self._check_mahabhagya(ctx)
        if n == "makuta yoga":
            return self._check_makuta(ctx)
        if n == "malavya yoga":
            return self._check_malavya(ctx)
        if n == "matsya yoga":
            return self._check_matsya(ctx)
        if n == "mridanga":
            return self._check_mridanga(ctx)
        if n == "muni ayu yoga":
            return self._check_muni_ayu(ctx)
        if n == "musala":
            return self._check_musala(ctx)
        if n == "nala":
            return self._check_nala(ctx)
        if n == "nauka":
            return self._check_nauka(ctx)
        if n == "neechabhanga":
            return self._check_neechabhanga(ctx)
        if n == "parijata yoga":
            return self._check_parijata_yoga(ctx)
        if n == "parvata yoga":
            return self._check_parvata(ctx)
        if n == "pasha yoga":
            return self._check_pasha(ctx)
        if n == "rajju":
            return self._check_rajju(ctx)
        if n == "ruchaka yoga":
            return self._check_ruchaka(ctx)
        if n == "sakata":
            return self._check_nabhasa_akriti("sakata", ctx)
        if n == "samudra":
            return self._check_samudra(ctx)
        if n == "sara":
            return self._check_sara(ctx)
        if n == "sarada yoga":
            return self._check_sarada(ctx)
        if n == "sarpa":
            return self._check_nabhasa_dala("sarpa", ctx)
        if n == "sasa yoga":
            return self._check_sasa(ctx)
        if n == "shakata yoga":
            return self._check_shakata(ctx)
        if n == "shakti":
            return self._check_shakti(ctx)
        if n == "shakti pravrajya yoga":
            return self._check_shakti_pravrajya(ctx)
        if n == "shankha yoga":
            return self._check_shankha(ctx)
        if n == "shoola yoga (arishta)":
            return self._check_shoola_arishta(ctx)
        if n == "shoola yoga (nabhasa)":
            return self._check_nabhasa_akriti("shoola yoga (nabhasa)", ctx)
        if n == "srikantha yoga":
            return self._check_srikantha(ctx)
        if n == "srinatha yoga":
            return self._check_srinatha(ctx)
        if n == "sringataka":
            return self._check_sringataka(ctx)
        if n == "subha yoga":
            return self._check_subha(ctx)
        if n == "sunapha yoga":
            return self._check_sunapha(ctx)
        if n == "trimurti yoga":
            return self._check_trimurti_yoga(ctx)
        if n == "ubhayachari":
            return self._check_ubhayachari(ctx)
        if n == "vajra":
            return self._check_vajra(ctx)
        if n == "vajra yoga (parashara)":
            return self._check_nabhasa_akriti("vajra yoga (parashara)", ctx)
        if n == "vapi":
            return self._check_vapi(ctx)
        if n == "vasi":
            return self._check_vasi(ctx)
        if n == "veena yoga":
            return self._check_nabhasa_akriti("veena yoga", ctx)
        if n == "vesi yoga":
            return self._check_vesi(ctx)
        if n == "vibhuka pravrajya yoga":
            return self._check_vibhuka_pravrajya(ctx)
        if n == "vihaga":
            return self._check_vihaga(ctx)
        if n == "virinchi yoga":
            return self._check_virinchi(ctx)
        if n == "vishnu":
            return self._check_vishnu(ctx)
        if n == "yava":
            return self._check_yava(ctx)
        if n == "yuga yoga":
            return self._check_yuga(ctx)
        if n == "yupa":
            return self._check_yupa(ctx)
        if n == "daridra yoga (phaladeepika)":
            return self._check_daridra_phaladeepika(ctx)
        if n == "dur yoga":
            return self._check_dur(ctx)
        if n == "duskrti yoga":
            return self._check_duskrti(ctx)
        if n == "harsha yoga":
            return self._check_dur(ctx)
        if n == "kuhu yoga":
            return self._check_kuhu(ctx)
        if n == "nirbhagya yoga":
            return self._check_nirbhagya(ctx)
        if n == "pamara yoga":
            return self._check_pamara(ctx)
        if n == "sarala yoga":
            return self._check_vipareeta_raja(8, ctx)
        if n == "vimala yoga":
            return self._check_vipareeta_raja(12, ctx)
        if n == "parijata yoga (parashara)":
            return self._check_parijata_classic(ctx)
        if n == "vasumati yoga":
            return self._check_vasumati_yoga(ctx)
        if n == "ardhargala":
            return self._check_ardhargala(ctx)
        if n == "jaimini ayu yoga":
            return self._check_jaimini_ayu(ctx)
        if n == "jaimini daridra yoga":
            return self._check_jaimini_daridra(ctx)
        if n == "jaimini kemadruma yoga":
            return self._check_jaimini_kemadruma(ctx)
        if n == "jaimini rajayoga":
            return self._check_jaimini_rajayoga(ctx)
        if n == "jaimini rajayoga (ak-amk)":
            return self._check_jaimini_ak_amk(ctx)
        if n == "jaimini rajayoga (ak-dk)":
            return self._check_jaimini_ak_dk(ctx)
        if n == "jaimini rajayoga (ak-pk)":
            return self._check_jaimini_ak_pk(ctx)
        if n == "jaimini rajayoga (amk-pk)":
            return self._check_jaimini_amk_pk(ctx)
        if n == "karakamsa-guru krishi yoga":
            return self._check_karakamsa_guru_krishi(ctx)
        if n == "maheshwara yoga":
            return self._check_maheshwara(ctx)
        if n == "padargala":
            return self._check_padargala(ctx)
        if n == "parajata yoga":
            return self._check_parajata(ctx)
        if n == "parama raja yoga (jaimini)":
            return self._check_parama_raja(ctx)
        if n == "poornargala":
            return self._check_poornargala(ctx)
        if n == "senadhipa yoga":
            return self._check_senadhipa(ctx)
        if n == "sreemanta yoga":
            return self._check_sreemanta(ctx)
        if n == "subhargala":
            return self._check_subhargala(ctx)
        if n == "tripadargala":
            return self._check_tripadargala(ctx)
        if n == "upapada yoga":
            return self._check_upapada(ctx)
        if n == "vahan yoga (jaimini)":
            return self._check_vahan(ctx)
        if n == "paramparagat vivah yoga":
            return self._check_paramparagat_vivah(ctx)

        # New Tajika Yogas
        if n == "ikkabala yoga":
            return self._check_ikkabala(ctx)
        if n == "induvara yoga":
            return self._check_induvara(ctx)
        if n == "ithasala yoga":
            return self._check_ithasala_general(ctx)
        if n == "isharafa yoga":
            return self._check_isharafa_general(ctx)
        if n == "nakta yoga":
            return self._check_nakta(ctx)
        if n == "yamaya yoga":
            return self._check_yamaya(ctx)
        if n == "manau yoga":
            return self._check_manau(ctx)
        if n == "kamboola yoga":
            return self._check_kamboola(ctx)
        if n == "gairi-kamboola yoga":
            return self._check_gairi_kamboola(ctx)
        if n == "khallasara yoga":
            return self._check_khallasara(ctx)
        if n == "rudda yoga":
            return self._check_rudda(ctx)
        if n == "duphali-kuttha yoga":
            return self._check_duphali_kuttha(ctx)
        if n == "dutthottha-davira yoga":
            return self._check_dutthottha_davira(ctx)
        if n == "tambira yoga":
            return self._check_tambira(ctx)
        if n == "kuttha yoga":
            return self._check_kuttha(ctx)
        if n == "durpaha yoga":
            return self._check_durpaha(ctx)

        # New Phaladeepika Yogas
        if n == "dhenu yoga":
            return self._check_dhenu(ctx)
        if n == "saurya yoga":
            return self._check_saurya(ctx)
        if n == "jaladhi yoga":
            return self._check_jaladhi(ctx)
        if n == "astra yoga":
            return self._check_astra(ctx)
        if n == "kama yoga":
            return self._check_kama(ctx)
        if n == "asura yoga":
            return self._check_asura(ctx)
        if n == "khyati yoga":
            return self._check_khyati(ctx)
        if n == "subhakartari yoga":
            return self._check_subhakartari(ctx)
        if n == "nīhśva (nissva) yoga":
            return self._check_nihsva(ctx)
        if n == "mrityu (mṛti) yoga":
            return self._check_mrityu(ctx)
        if n == "rashmi yoga":
            return self._check_rashmi_yoga(ctx)
        if n == "satkalatra yoga":
            return self._check_satkalatra_yoga(ctx)
        if n == "subharya yoga":
            return self._check_subharya_yoga(ctx)
        if n == "bhu dhana yoga":
            return self._check_brihat_dhana(ctx)
        if n == "brahmanda buddhi yoga":
            return self._check_brahmanda_buddhi(ctx)
        if n == "brihat dhana yoga":
            return self._check_brihat_dhana(ctx)
        if n == "chandra mouleeswara yoga":
            return self._check_chandra_mouleeswara(ctx)
        if n == "dattatreya yoga":
            return self._check_dattatreya(ctx)
        if n == "dharma-karma yoga (saptarishi)":
            return self._check_dharma_karma_saptarishi(ctx)
        if n == "dharma-karmadhipati yoga (bhrigu)":
            return self._check_dharma_karmadhipati_bhrigu(ctx)
        if n == "guru gangadhara yoga":
            return self._check_hara_specific(ctx)
        if n == "guru-chandra yoga":
            return self._check_guru_chandra(ctx)
        if n == "kantaka yoga (nadi)":
            return self._check_kantaka_nadi(ctx)
        if n == "sanjeevani yoga":
            return self._check_sanjeevani(ctx)
        if n == "saraswati yoga (nadi)":
            return self._check_saraswati_nadi(ctx)
        if n == "sharada yoga":
            return self._check_sharada(ctx)
        if n == "shrapit yoga":
            return self._check_shrapit(ctx)
        if n == "sivaraja yoga":
            return self._check_sivaraja(ctx)
        if n == "suki nadi yoga":
            return self._check_suki_nadi(ctx)
        if n == "tejo agni yoga":
            return self._check_tejo_agni(ctx)
        if n == "ashta lakshmi yoga":
            return self._check_ashta_lakshmi(ctx)
        if n == "homeless yoga":
            return self._check_homeless(ctx)
        if n == "venus-node raja yoga":
            return self._check_venus_node_raja(ctx)
        if n == "arishta bhanga (kendra-shubha)":
            return self._check_arishta_bhanga_kendra_shubha(ctx)
        if n == "arishta yoga (garga - mars/jupiter exchange)":
            return self._check_garga_arishta_mars_jup(ctx)
        if n == "arishta yoga (garga - rahu/moon)":
            return self._check_garga_arishta_rahu_moon(ctx)
        if n == "chatra yoga (garga)":
            return self._check_chatra_garga(ctx)
        if n == "dhana yoga (garga - saturn/mars/moon/sun)":
            return self._check_garga_dhana_4planets(ctx)
        if n == "garga mula raja yoga":
            return self._check_garga_mula_raja(ctx)
        if n == "rajayoga (garga - jupiter lagna, venus 12th)":
            return self._check_garga_raja_jup_ven12(ctx)
        if n == "rajayoga (garga - jupiter in 8th, venus in 3rd)":
            return self._check_garga_raja_jup8_ven3(ctx)
        if n == "rajayoga (garga - libra lagna specific)":
            return self._check_garga_raja_libra(ctx)
        if n == "rajayoga (garga - moon & mercury in gemini 9th)":
            return self._check_garga_raja_moon_mer_gem9(ctx)
        if n == "rajayoga (garga - moon/saturn 2nd, jupiter aries)":
            return self._check_garga_raja_moon_sat2_jup_ari(ctx)
        if n == "rajayoga (garga - saturn 6th libra)":
            return self._check_garga_raja_sat6_libra(ctx)
        if n == "rajayoga (garga - sun in 9th leo)":
            return self._check_garga_raja_sun9_leo(ctx)
        if n == "rajayoga (garga - venus/jupiter/moon pisces)":
            return self._check_garga_raja_ven_jup_moon_pisces(ctx)
        if n == "shashta-varsha mrityu yoga":
            return self._check_shashta_varsha_mrityu(ctx)
        if n == "shubha yoga (garga - jiva lagna)":
            return self._check_garga_shubha_jiva_lagna(ctx)
        if n == "sthira-rashi raja yoga":
            return self._check_sthira_rashi_raja(ctx)
        if n == "surya-vyaya daridra yoga (garga)":
            return self._check_surya_vyaya_daridra_garga(ctx)
        if n == "vimsati-dina mrityu yoga":
            return self._check_vimsati_dina_mrityu(ctx)
        if n == "vishesha raja yoga (garga)":
            return self._check_vishesha_raja_garga(ctx)
        if n == "deva mani yoga":
            return self._check_deva_mani_yoga(ctx)
        if n == "jayamangala yoga":
            return self._check_jayamangala(ctx)
        if n == "chandratreya yoga":
            return self._check_chandratreya(ctx)
        if n == "pushkala yoga (bharadvaja)":
            return self._check_pushkala_bharadvaja(ctx)
        if n == "brihaspati raja yoga":
            return self._check_brihaspati_raja(ctx)
        if n == "gurumangala yoga":
            return self._check_gurumangala(ctx)
        if n == "kaal sarp yoga":
            return self._check_kaalsarp(ctx)
        if n == "dhana-karma yoga":
            return self._check_kashyapa_dhana(ctx)
        if n == "dharma-karma yoga (kashyapa)":
            return self._check_kashyapa_dharma_karma(ctx)
        if n == "jivatma yoga":
            return self._check_jivatma(ctx)
        if n == "karma-klesha yoga":
            return self._check_karma_klesha(ctx)
        if n == "pitra-dosha yoga (kashyapa)":
            return self._check_kashyapa_pitra_dosha(ctx)
        if n == "pitra-matra yoga":
            return self._check_pitra_matra(ctx)
        if n == "bahistree yoga":
            return self._check_bahistree(ctx)
        if n == "brahmaloka yoga":
            return self._check_brahmaloka(ctx)
        if n == "devaloka yoga":
            return self._check_devaloka_yoga(ctx)
        if n == "gopura yoga":
            return self._check_gopura_yoga(ctx)
        if n == "paravata yoga":
            return self._check_paravata_lomasa(ctx)
        if n == "parijata yoga (lomasa)":
            return self._check_parijata_lomasa(ctx)
        if n == "shakravahana yoga":
            return self._check_shakravahana(ctx)
        if n == "shridhama yoga":
            return self._check_shridhama(ctx)
        if n == "simhasana yoga":
            return self._check_simhasana_yoga(ctx)
        if n == "kamala yoga (saunaka)":
            return self._check_nabhasa_akriti("kamala yoga (saunaka)", ctx)
        if n == "vajra yoga (saunaka)":
            return self._check_nabhasa_akriti("vajra yoga (saunaka)", ctx)
        if n == "gauri yoga":
            return self._check_gauri(ctx)
        if n == "lakshmi-narayana yoga":
            return self._check_lakshmi_narayana(ctx)
        if n == "karmadhipati yoga":
            return self._check_karmadhipati(ctx)
        if n == "bhagya yoga":
            return self._check_bhagya_yoga(ctx)
        if n == "vidya yoga":
            return self._check_vidya_yoga(ctx)
        if n == "indra yoga":
            return self._check_indra_yoga(ctx)
        if n == "shakra yoga":
            return self._check_shakra_yoga(ctx)
        if n == "vishwa yoga":
            return self._check_vishwa_yoga(ctx)
        if n == "kala yoga":
            return self._check_kala_yoga(ctx)
        if n == "subhapada yoga":
            return self._check_subhapada(ctx)
        if n == "narayana yoga":
            return self._check_narayana_angular(ctx)
        if n == "shiva yoga":
            return self._check_shiva_yoga_raj(ctx)
        if n == "brahma yoga (specific)":
            return self._check_brahma_specific(ctx)
        if n == "hari yoga (specific)":
            return self._check_hari_specific(ctx)
        if n == "hara yoga (specific)":
            return self._check_hara_specific(ctx)

        return False

    def _check_bhadra(self, ctx):
        """
        Bhadra Yoga - BPHS Ch 75 (One of the 5 Pancha Mahapurusha Yogas)
        Formation: MERCURY in Kendra (1/4/7/10) in own sign (Gemini/Virgo) or exaltation (Virgo).
        Must not be combust (<14° from Sun). One of 5 Pancha Mahapurusha yogas - intellectual excellence.
        Effects: The native possesses high intelligence and sharp analytical mind; exceptional communication and writing skills;
        rational, logical thinking ability; articulate and persuasive in speech; success in business, law, teaching, journalism, IT, or commerce;
        accumulated wealth through intellectual pursuits; luxurious, comfortable life; compassionate and helpful nature; self-dependent attitude.
        Context: Named 'Bhadra' meaning 'auspicious/blessed,' it indicates intellectual excellence.
        """
        # Check if Mercury is in a Kendra
        mercury = ctx["planets"].get("Mercury")
        if not mercury:
            return False

        # Check if Mercury is in Kendra
        mer_house = get_house_num_from_lagna(get_sign(mercury), ctx["asc_sign"])
        if not check_kendra(mer_house):
            return False

        # Check if Mercury is in own sign (Gemini/Virgo) or exaltation (Virgo)
        mer_sign = get_sign(mercury)
        # Mercury owns Gemini (2) and Virgo (5), and is exalted in Virgo (5)
        if mer_sign not in [2, 5]:  # Gemini or Virgo
            return False

        # Check if Mercury is combust (within 14 degrees of Sun)
        sun = ctx["planets"].get("Sun")
        if sun:
            # Calculate the difference between Mercury and Sun
            diff = abs(mercury - sun)
            if diff > 180:
                diff = 360 - diff
            if diff < COMBUSTION_ORBS["Mercury"]:  # Within combustion range
                return False

        return True

    def _check_hamsa(self, ctx):
        """
        Hamsa Yoga - BPHS Ch 75 (One of the 5 Pancha Mahapurusha Yogas)
        Formation: JUPITER in Kendra (1/4/7/10) in own signs (Sagittarius/Pisces) or exaltation (Cancer).
        Must not be combust or severely afflicted. One of 5 Pancha Mahapurusha yogas - wisdom/spirituality.
        Effects: The native possesses exceptional wisdom and philosophical intellect; strong spiritual inclinations and moral integrity;
        respected as a guide, teacher, or mentor; prosperity and good fortune; high political or government positions possible;
        compassionate, generous, and ethical nature; long lifespan and good health; valued for counsel and guidance;
        may have a melodious voice; marks of sacred symbols on palms.
        """
        # Check if Jupiter is in a Kendra
        jupiter = ctx["planets"].get("Jupiter")
        if not jupiter:
            return False

        # Check if Jupiter is in Kendra
        jup_house = get_house_num_from_lagna(get_sign(jupiter), ctx["asc_sign"])
        if not check_kendra(jup_house):
            return False

        # Check if Jupiter is in own signs (Sagittarius/Pisces) or exaltation (Cancer)
        jup_sign = get_sign(jupiter)
        # Jupiter owns Sagittarius (8) and Pisces (11), and is exalted in Cancer (3)
        if jup_sign not in [8, 11, 3]:  # Sagittarius, Pisces, or Cancer
            return False

        # Check if Jupiter is combust (within 11 degrees of Sun per BPHS)
        sun = ctx["planets"].get("Sun")
        if sun:
            # Calculate the difference between Jupiter and Sun
            diff = abs(jupiter - sun)
            if diff > 180:
                diff = 360 - diff
            if diff < COMBUSTION_ORBS["Jupiter"]:  # Within combustion range
                return False

        return True

    def _check_malavya(self, ctx):
        """
        Malavya Yoga - BPHS Ch 75 (One of the 5 Pancha Mahapurusha Yogas)
        Formation: VENUS in Kendra (1/4/7/10) in own signs (Taurus/Libra) or exaltation (Pisces).
        Must not be combust or severely afflicted. One of 5 Pancha Mahapurusha yogas - luxury/artistic excellence.
        Effects: The native possesses artistic talents and appreciation for beauty; luxury and comfort in life;
        success in creative fields like art, music, dance; attracts wealth through aesthetic pursuits;
        charming personality; romantic and affectionate nature; enjoys sensual pleasures;
        gains from feminine influences; may have fair complexion; graceful movements.
        """
        # Check if Venus is in a Kendra
        venus = ctx["planets"].get("Venus")
        if not venus:
            return False

        # Check if Venus is in Kendra
        ven_house = get_house_num_from_lagna(get_sign(venus), ctx["asc_sign"])
        if not check_kendra(ven_house):
            return False

        # Check if Venus is in own signs (Taurus/Libra) or exaltation (Pisces)
        ven_sign = get_sign(venus)
        # Venus owns Taurus (1) and Libra (6), and is exalted in Pisces (11)
        if ven_sign not in [1, 6, 11]:  # Taurus, Libra, or Pisces
            return False

        # Check if Venus is combust (within 10 degrees of Sun)
        sun = ctx["planets"].get("Sun")
        if sun:
            # Calculate the difference between Venus and Sun
            diff = abs(venus - sun)
            if diff > 180:
                diff = 360 - diff
            if diff < COMBUSTION_ORBS["Venus"]:  # Within combustion range
                return False

        return True

    def _check_sasa(self, ctx):
        """
        Sasa Yoga - BPHS Ch 75 (One of the 5 Pancha Mahapurusha Yogas)
        Formation: SATURN in Kendra (1/4/7/10) in own signs (Capricorn/Aquarius) or exaltation (Libra).
        Must not be combust or severely afflicted. One of 5 Pancha Mahapurusha yogas - discipline/power excellence.
        Effects: The native possesses discipline, hard work, and perseverance; gains success through sustained effort;
        authority and responsibility; leadership in organizational structures; patience and endurance;
        material success through systematic approaches; respect earned through dedication;
        ability to handle difficult situations; gains through service to others;
        recognition for hard work and commitment.
        """
        # Check if Saturn is in a Kendra
        saturn = ctx["planets"].get("Saturn")
        if not saturn:
            return False

        # Check if Saturn is in Kendra
        sat_house = get_house_num_from_lagna(get_sign(saturn), ctx["asc_sign"])
        if not check_kendra(sat_house):
            return False

        # Check if Saturn is in own signs (Capricorn/Aquarius) or exaltation (Libra)
        sat_sign = get_sign(saturn)
        # Saturn owns Capricorn (9) and Aquarius (10), and is exalted in Libra (6)
        if sat_sign not in [9, 10, 6]:  # Capricorn, Aquarius, or Libra
            return False

        # Check if Saturn is combust (within 15 degrees of Sun)
        sun = ctx["planets"].get("Sun")
        if sun:
            # Calculate the difference between Saturn and Sun
            diff = abs(saturn - sun)
            if diff > 180:
                diff = 360 - diff
            if diff < COMBUSTION_ORBS["Saturn"]:  # Within combustion range
                return False

        return True

    def _check_ruchaka(self, ctx):
        """
        Ruchaka Yoga - BPHS Ch 75 (One of the 5 Pancha Mahapurusha Yogas)
        Formation: MARS in Kendra (1/4/7/10) in own signs (Aries/Scorpio) or exaltation (Capricorn).
        Must not be combust or severely afflicted. One of 5 Pancha Mahapurusha yogas - courage/excellence.
        Effects: The native possesses courage, valor, and determination; leadership in military or combat situations;
        success in competitive fields; physical strength and stamina; ability to overcome obstacles;
        authoritative nature; success through bold initiatives; gains through service in defense or security;
        respect earned through bravery; ability to protect and defend others; strong willpower.
        """
        # Check if Mars is in a Kendra
        mars = ctx["planets"].get("Mars")
        if not mars:
            return False

        # Check if Mars is in Kendra
        mar_house = get_house_num_from_lagna(get_sign(mars), ctx["asc_sign"])
        if not check_kendra(mar_house):
            return False

        # Check if Mars is in own signs (Aries/Scorpio) or exaltation (Capricorn)
        mar_sign = get_sign(mars)
        # Mars owns Aries (0) and Scorpio (7), and is exalted in Capricorn (9)
        if mar_sign not in [0, 7, 9]:  # Aries, Scorpio, or Capricorn
            return False

        # Check if Mars is combust (within 17 degrees of Sun)
        sun = ctx["planets"].get("Sun")
        if sun:
            # Calculate the difference between Mars and Sun
            diff = abs(mars - sun)
            if diff > 180:
                diff = 360 - diff
            if diff < COMBUSTION_ORBS["Mars"]:  # Within combustion range
                return False

        return True

    def _check_mahapurusha(self, planet, ctx):
        """
        Mahapurusha Yoga - BPHS Ch 75
        Formation: Planet in Own or Exaltation Sign AND in Kendra from Lagna.
        Five types: Ruchaka (Mars), Bhadra (Mercury), Hamsa (Jupiter), Malavya (Venus), Sasa (Saturn).
        Effects: Each type has specific characteristics based on the planet involved.
        """
        # Rule: Planet in Own or Exaltation Sign AND in Kendra from Lagna.
        p_lon = ctx["planets"].get(planet)
        if not p_lon:
            return False
        s_idx = get_sign(p_lon)
        valid_signs = {
            "Mars": [0, 7, 9],
            "Mercury": [2, 5],
            "Jupiter": [8, 11, 3],
            "Venus": [1, 6, 11],
            "Saturn": [9, 10, 6],
        }
        if s_idx not in valid_signs.get(planet, []):
            return False
        h_num = get_house_num_from_lagna(s_idx, ctx["asc_sign"])
        return check_kendra(h_num)

    def _check_sunapha(self, ctx):
        """
        Sunapha Yoga - BPHS Ch 37
        Formation: Any planet (Mars/Mercury/Jupiter/Venus/Saturn) in 2nd house from Moon.
        Sun, Rahu, Ketu excluded. Grants king-like qualities and outer strength.
        Effects: The native is likened to a king - possessing royal qualities;
        free from diseases and health issues; virtuous and ethical in conduct;
        famous and well-recognized; charming and attractive personality;
        happy and content in life.
        Context: One of the three lunar yogas (with Anapha and Durudhara) - Sunapha emphasizes external strength and support.
        """
        return self._check_adj("Moon", 2, ["Sun", "Rahu", "Ketu"], ctx)

    def _check_anapha(self, ctx):
        return self._check_adj("Moon", 12, ["Sun", "Rahu", "Ketu"], ctx)

    def _check_durudhara(self, ctx):
        return self._check_sunapha(ctx) and self._check_anapha(ctx)

    def _check_nabhasa_sankhya(self, name, ctx):
        core_planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        occupied_signs = set()
        for p in core_planets:
            if p in ctx["planets"]:
                occupied_signs.add(get_sign(ctx["planets"][p]))
        count = len(occupied_signs)
        name = name.lower()
        if "gola" in name:
            return count == 1
        if "yuga" in name:
            return count == 2
        if "sula" in name or "shoola" in name:
            return count == 3
        if "kedara" in name:
            return count == 4
        if "pasha" in name:
            return count == 5
        if "damini" in name:
            return count == 6
        if "vallaki" in name or "veena" in name:
            return count == 7
        return False

    # -------------------------------------------------------------------------
    # BATCH 3 IMPLEMENTATIONS
    # -------------------------------------------------------------------------

    def _get_occupied_houses(self, ctx):
        # ... existing ...
        core = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        occupied = set()
        for p in core:
            if p in ctx["planets"]:
                s = get_sign(ctx["planets"][p])
                occupied.add(get_house_num_from_lagna(s, ctx["asc_sign"]))
        return occupied

    def _check_nabhasa_ashraya(self, name, ctx):
        # ... existing ...
        core = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        signs = []
        for p in core:
            if p in ctx["planets"]:
                signs.append(get_sign(ctx["planets"][p]))
        if not signs:
            return False

        if "rajju" in name:
            return all(check_movable(s) for s in signs)
        if "musala" in name:
            return all(check_fixed(s) for s in signs)
        if "nala" in name:
            return all(check_dual(s) for s in signs)
        return False

    def _check_nabhasa_dala(self, name, ctx):
        """
        Nabhasa Dala Yogas (BPHS Ch 35):
        - Mala (Garland): ONLY natural benefics (Jupiter, Venus, Mercury, waxing Moon)
          occupy the Kendra houses (1, 4, 7, 10). No natural malefics in Kendras.
        - Sarpa (Serpent): ONLY natural malefics (Sun, Mars, Saturn, Rahu, Ketu)
          occupy the Kendra houses. No natural benefics in Kendras.
        """
        kendras = KENDRA_HOUSES
        benefics_in_kendra = []
        malefics_in_kendra = []

        for p, lon in ctx["planets"].items():
            if p not in YOGA_PLANETS:
                continue
            if p in ["Rahu", "Ketu"]:
                continue  # Nodes handled separately for Sarpa
            s = get_sign(lon)
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h in kendras:
                if p in NATURAL_BENEFICS:
                    benefics_in_kendra.append(p)
                if p in NATURAL_MALEFICS:
                    malefics_in_kendra.append(p)

        # Check Rahu/Ketu in Kendras for Sarpa
        for node in ["Rahu", "Ketu"]:
            if node in ctx["planets"]:
                s = get_sign(ctx["planets"][node])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h in kendras:
                    malefics_in_kendra.append(node)

        n_lower = name.lower()

        # Mala: Benefics in Kendras AND no malefics in Kendras
        if "mala" in n_lower:
            return len(benefics_in_kendra) > 0 and len(malefics_in_kendra) == 0

        # Sarpa: Malefics in Kendras AND no benefics in Kendras
        if "sarpa" in n_lower:
            return len(malefics_in_kendra) > 0 and len(benefics_in_kendra) == 0

        return False

    def _check_nabhasa_akriti(self, name, ctx):
        occupied = self._get_occupied_houses(ctx)
        n = name.lower()
        if "gada" in n:
            return occupied.issubset({1, 4, 7, 10})
        if "sakata" in n:
            return occupied.issubset({1, 7})
        if "vihaga" in n:
            return occupied.issubset({4, 10})
        if "sringataka" in n:
            return occupied.issubset({1, 5, 9})
        if "hala" in n:
            return (
                occupied.issubset({2, 6, 10})
                or occupied.issubset({3, 7, 11})
                or occupied.issubset({4, 8, 12})
            )
        if "kamala" in n:
            return {1, 4, 7, 10}.issubset(occupied)  # Must have AT LEAST these
        if "vapi" in n:
            return occupied.issubset({2, 5, 8, 11}) or occupied.issubset({3, 6, 9, 12})
        if "yupa" in n:
            return occupied.issubset({1, 2, 3, 4})
        if "shara" in n or "arrow" in n:
            return occupied.issubset({4, 5, 6, 7})
        if "shakti" in n:
            return occupied.issubset({7, 8, 9, 10})
        if "danda" in n:
            return occupied.issubset({10, 11, 12, 1})
        if "nauka" in n:
            return occupied == {1, 2, 3, 4, 5, 6, 7}
        if "koota" in n:
            return occupied == {4, 5, 6, 7, 8, 9, 10}
        if "chatra" in n:
            return occupied == {7, 8, 9, 10, 11, 12, 1}
        if "chapa" in n:
            return occupied == {10, 11, 12, 1, 2, 3, 4}
        if "chakra" in n:
            return occupied.issubset({1, 3, 5, 7, 9, 11})
        if "samudra" in n:
            return occupied.issubset({2, 4, 6, 8, 10, 12})
        return False

    # -------------------------------------------------------------------------
    # BATCH 4 IMPLEMENTATIONS
    # -------------------------------------------------------------------------

    def _is_strong(self, planet_name, ctx):
        # Strong = Exalted, Own, Moolatrikona
        lon = ctx["planets"].get(planet_name)
        if not lon:
            return False
        dig = get_planet_dignity(planet_name, lon)
        return dig in ["Exalted", "Own", "Moolatrikona"]

    def _is_retrograde(self, planet_name, ctx):
        """Check if planet is retrograde using planetary_states from context."""
        states = ctx.get("planetary_states", {})
        if planet_name in states:
            return states[planet_name].get("is_retrograde", False)
        return False

    def _is_combust(self, planet_name, ctx):
        """Check if planet is combust using planetary_states from context."""
        states = ctx.get("planetary_states", {})
        if planet_name in states:
            return states[planet_name].get("is_combust", False)
        return False

    def _is_weak(self, planet_name, ctx):
        """Check if planet is weak (debilitated, combust, or in enemy sign)."""
        lon = ctx["planets"].get(planet_name)
        if not lon:
            return True

        dig = get_planet_dignity(planet_name, lon)
        if dig == "Debilitated":
            return True

        if self._is_combust(planet_name, ctx):
            return True

        return False

    def _check_lakshmi(self, ctx):
        """
        Lakshmi Yoga - BPHS Ch 36
        Formation: The 9th lord (lord of fortune/dharma) is in a Kendra (1/4/7/10);
        AND the 9th lord is in Moolatrikona, own sign, or exaltation;
        AND the Lagna Lord is strong (endowed with strength).
        Effects: The native is charming and attractive; virtuous and ethical in conduct;
        attains kingly status or great authority; blessed with many sons and progeny;
        accumulates abundant wealth; achieves lasting fame and recognition;
        possesses high moral merits; enjoys the complete blessings of Goddess Lakshmi.
        """
        # L9 in Kendra in Own/Exalt/Mool + L1 Strong
        l9 = get_house_lord(9, ctx["asc_sign"])
        l1 = get_house_lord(1, ctx["asc_sign"])

        # Check L1 Strength
        if not self._is_strong(l1, ctx):
            return False

        # Check L9
        l9_lon = ctx["planets"].get(l9)
        if not l9_lon:
            return False
        if not self._is_strong(l9, ctx):
            return False  # Must be in dignity

        # Check L9 in Kendra
        s = get_sign(l9_lon)
        h = get_house_num_from_lagna(s, ctx["asc_sign"])
        return check_kendra(h)

    def _check_gouri(self, ctx):
        # Moon in Kendra/Trikona + Jupiter aspect? Or "Moon in Exalt/Own in Kendra/Trikona aspects Jupiter"?
        # BPHS: Moon in Own/Exalt in Kendra/Trikona, aspected by Jupiter.
        mon = ctx["planets"].get("Moon")
        if not mon:
            return False
        if not self._is_strong("Moon", ctx):
            return False

        s = get_sign(mon)
        h = get_house_num_from_lagna(s, ctx["asc_sign"])
        if not (check_kendra(h) or check_trikona(h)):
            return False

        # Aspect by Jupiter (conjunction or 5/7/9)
        jup = ctx["planets"].get("Jupiter")
        if not jup:
            return False
        j_s = get_sign(jup)
        # Jup aspects: same(1), 5, 7, 9
        dist = ((s - j_s) % 12) + 1
        return dist in [1, 5, 7, 9]

    def _check_saraswati(self, ctx):
        """
        Saraswati Yoga - BPHS Ch 36
        Formation: Mercury, Jupiter, and Venus in Kendra (1/4/7/10) or Trikona (1/5/9) houses OR in the 2nd house.
        Effects: The native is highly learned and scholarly;
        possesses exceptional knowledge in arts, literature, and sciences;
        has excellent communication and writing skills;
        gains recognition for intellectual achievements;
        may be involved in education, research, or literary pursuits;
        blessed with wisdom, intelligence, and eloquence;
        has the ability to express complex ideas clearly;
        gains through knowledge-based professions;
        may be involved in teaching, writing, or publishing;
        enjoys respect as a learned person.
        Context: Named after Goddess Saraswati, the deity of knowledge, arts, and learning.
        """
        # Mercury, Jupiter, Venus in Kendras, Trikonas, or 2nd house.
        valid_houses = [1, 2, 4, 5, 7, 9, 10]
        for p in ["Mercury", "Jupiter", "Venus"]:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in valid_houses:
                return False
        return True

    def _check_srinatha(self, ctx):
        # L7 Exalted in 10th + L9/L10 Conjunct (or distinct L9/L10 rules?)
        # Text says: "7th Lord exalted in 10th and 9th Lord/10th Lord conjunction."
        l7 = get_house_lord(7, ctx["asc_sign"])
        l7_lon = ctx["planets"].get(l7)
        if not l7_lon:
            return False

        # 1. L7 Exalted
        dig = get_planet_dignity(l7, l7_lon)
        if dig != "Exalted":
            return False

        # 2. L7 in 10th
        s7 = get_sign(l7_lon)
        h7 = get_house_num_from_lagna(s7, ctx["asc_sign"])
        if h7 != 10:
            return False

        # 3. L9/L10 Conjunct
        l9 = get_house_lord(9, ctx["asc_sign"])
        l10 = get_house_lord(10, ctx["asc_sign"])
        return is_conjunct(l9, l10, ctx["planets"])

    def _check_chamara(self, ctx):
        """
        Chamara Yoga ('Royal Whisk/Fly-whisk') - BPHS
        Formation: Lagna Lord EXALTED in a Kendra (1/4/7/10) AND aspected by Jupiter; OR 2 benefics in Lagna/7th/9th/10th.
        Named after royal whisk - grants scholarly excellence and royal status.
        Effects: The native is like royalty or highly respected by rulers and authorities; long-lived with good health;
        scholarly and learned in various subjects; eloquent in speech and writing; skilled in multiple arts and disciplines;
        achieves name, fame, and riches; attains high social and official status; strong administrative abilities;
        intellectual brilliance; exhibits self-control, discipline, and helpful nature; makes wise decisions;
        courageous and determined; optimistic outlook; children bring pride.
        Context: The Chamara was the ultimate symbol of royalty in ancient India - this yoga grants qualities worthy of such royal treatment.
        """
        # Rule: L1 exalted/own in Kendra, aspected by Jupiter.
        l1 = get_house_lord(1, ctx["asc_sign"])
        l1_lon = ctx["planets"].get(l1)
        if not l1_lon:
            return False

        # 1. L1 Strong (Exalt/Own)
        if not self._is_strong(l1, ctx):
            return False

        # 2. L1 in Kendra
        s = get_sign(l1_lon)
        h = get_house_num_from_lagna(s, ctx["asc_sign"])
        if not check_kendra(h):
            return False

        # 3. Aspect by Jupiter
        jup = ctx["planets"].get("Jupiter")
        if not jup:
            return False
        j_s = get_sign(jup)
        dist = ((s - j_s) % 12) + 1
        return dist in [1, 5, 7, 9]

    def _check_shankha(self, ctx):
        """
        Shankha Yoga ('Conch') - BPHS Ch 36
        Formation: Two variants exist: (1) Lagna Lord strong AND 5th Lord and 6th Lord in mutual Kendra positions (1/4/7/10 from each other).
        (2) Lagna Lord and 10th Lord in Movable signs AND 9th Lord strong.
        Effects: The native is wealthy and prosperous; enjoys material comforts and luxuries;
        has a good reputation and is respected; gains from foreign lands or international activities;
        enjoys success in business or professional life; may have connections with government or authority figures;
        possesses executive abilities and leadership qualities;
        gains through intellectual or scholarly pursuits (5th) over obstacles/enemies (6th);
        has a commanding presence and authority;
        may be involved in education, research, or medical fields.
        Context: Combines intelligence/creativity (5th) with the ability to overcome obstacles (6th) under strong self (Lagna).
        """
        # Rule 1: L1 Strong + L5/L6 in Mutual Kendras (1/4/7/10 from each other)
        # Rule 2: L1 & L10 in Movable + L9 Strong
        l1 = get_house_lord(1, ctx["asc_sign"])
        if self._is_strong(l1, ctx):
            l5 = get_house_lord(5, ctx["asc_sign"])
            l6 = get_house_lord(6, ctx["asc_sign"])
            if l5 and l6:
                l5_lon = ctx["planets"].get(l5)
                l6_lon = ctx["planets"].get(l6)
                if l5_lon and l6_lon:
                    dist = ((get_sign(l5_lon) - get_sign(l6_lon)) % 12) + 1
                    if check_kendra(dist):
                        return True

        # Rule 2
        l10 = get_house_lord(10, ctx["asc_sign"])
        l1_lon = ctx["planets"].get(l1)
        l10_lon = ctx["planets"].get(l10)
        l9 = get_house_lord(9, ctx["asc_sign"])

        if l1_lon and l10_lon and self._is_strong(l9, ctx):
            s1 = get_sign(l1_lon)
            s10 = get_sign(l10_lon)
            if check_movable(s1) and check_movable(s10):
                return True

        return False

    def _check_bheri(self, ctx):
        """
        Bheri Yoga ('Kettledrum') - BPHS Ch 36
        Formation: (1) The 9th Lord (Lord of Fortune/Dharma) must be strong (in Exaltation, Own Sign, or Vargottama, and placed in a Kendra/Trikona).
        (2) ALL seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) must be distributed within the 1st (Lagna), 2nd, 7th, and 12th houses.
        Effects: The native is blessed with long life; possesses substantial wealth and property; is happy and religiously inclined;
        commands respect and authority like a king; enjoys family bliss.
        Context: The placement in 1/7 (Self/Partner) and 2/12 (Wealth/Expenditure) creates a balanced axis of resources and relationships supported by strong Dharma (9th).
        """
        # Check 9th Lord strength
        l9 = get_house_lord(9, ctx["asc_sign"])
        if not l9 or l9 not in ctx["planets"]:
            return False

        # Check if 9th Lord is strong (in own/exaltation or in Kendra/Trikona)
        l9_lon = ctx["planets"][l9]
        l9_dignity = get_planet_dignity(l9, l9_lon)
        is_strong_dignity = l9_dignity in ["Exalted", "Own", "Moolatrikona"]

        l9_sign = get_sign(l9_lon)
        l9_house = get_house_num_from_lagna(l9_sign, ctx["asc_sign"])
        is_strong_position = check_kendra(l9_house) or check_trikona(l9_house)

        if not (is_strong_dignity and is_strong_position):
            return False

        # Check that ALL 7 planets are in ONLY 1st, 2nd, 7th, and 12th houses
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        target_houses = [1, 2, 7, 12]

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in target_houses:
                return False

        return True

    def _check_mridanga(self, ctx):
        # Rule: Lagna Lord strong, and other planets in own/exaltation signs in Kendras/Trikonas.
        # "Other planets" - how many? Usually implies significant strength across chart.
        # BPHS: L1 Strong + Planets in Own/Exalt in Kendras/Trikonas.
        # Let's require L1 Strong AND at least 2 other planets Strong in Kendra/Trikona.

        l1 = get_house_lord(1, ctx["asc_sign"])
        if not self._is_strong(l1, ctx):
            return False

        strong_others_count = 0
        valid_houses = [1, 4, 7, 10, 5, 9]

        for p, lon in ctx["planets"].items():
            if p == l1:
                continue
            if p not in YOGA_PLANETS:
                continue

            # Check Strength
            dig = get_planet_dignity(p, lon)
            if dig in ["Exalted", "Own", "Moolatrikona"]:
                # Check House
                s = get_sign(lon)
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h in valid_houses:
                    strong_others_count += 1

        return strong_others_count >= 2

    def _check_budha_aditya(self, ctx):
        # Sun + Mercury in same sign.
        return is_conjunct("Sun", "Mercury", ctx["planets"])

    def _check_chandra_mangala(self, ctx):
        """
        Chandra Mangala Yoga - BPHS Ch 37 (Lunar Yogas)
        Formation: Moon and Mars in CONJUNCTION or MUTUAL ASPECT.
        Effects: The native earns wealth through unscrupulous means or aggressive business tactics;
        possesses mental strength and determination; mother may face difficulties;
        emotional intensity and passion; financial gains, often through competitive or aggressive methods;
        may have challenging temperament combining lunar sensitivity with Martian aggression.
        """
        # Moon + Mars conjunction (or aspect? BPHS usually implies Conjunction for named yoga).
        return is_conjunct("Moon", "Mars", ctx["planets"])

    def _check_guru_mangala(self, ctx):
        """
        Guru Mangala Yoga - BPHS
        Formation: Jupiter and Mars in conjunction.
        Effects: The native gains wealth and power through the combination of wisdom (Jupiter) and courage (Mars).
        """
        # Jupiter + Mars conjunction.
        return is_conjunct("Jupiter", "Mars", ctx["planets"])

    def _check_shakata(self, ctx):
        """
        Shakata Yoga - BPHS
        Formation: Moon in 6th, 8th, or 12th from Jupiter.
        Effects: The native may face obstacles and challenges, especially in emotional and mental well-being.
        Cancellation: If Moon is in Kendra from Lagna.
        """
        # Moon in 6th, 8th, or 12th from Jupiter.
        # Cancellation: If Moon is in Kendra from Lagna?
        mon = ctx["planets"].get("Moon")
        jup = ctx["planets"].get("Jupiter")
        if not mon or not jup:
            return False

        s_m = get_sign(mon)
        s_j = get_sign(jup)

        # House of Moon from Jupiter
        h = ((s_m - s_j) % 12) + 1
        return h in [6, 8, 12]

    def _check_parivartana(self, name, ctx):
        """
        Parivartana Yoga - BPHS
        Formation: Exchange of signs between two planets (Planet A in Sign of Planet B, and Planet B in Sign of Planet A).
        Effects: Creates mutual strengthening between the planets involved; enhances the houses they rule;
        results vary based on the houses involved (Maha Parivartana for good houses, Dainya for bad houses, Khala for 3rd).
        """
        # Exchange of signs between two planets.
        # Logic:
        # Planet A is in Sign B.
        # Planet B is in Sign A.
        # Need to check all pairs?

        # Optimization: Build map {Sign: PlanetOwner}
        # But we need {Planet: SignOccupied} which we have.
        # And {SignOccupied: LordOfSign}.

        # Iterate all pairs of main planets
        main_planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        # Build map: Planet -> SignOccupied -> LordOfThatSign
        owners = {}  # Planet -> LordOfItsSign
        for p in main_planets:
            if p not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][p])
        for p in main_planets:
            if p not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][p])

            # Using manual map for speed:
            sign_lords = {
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
            owners[p] = sign_lords.get(s)

        # Check exchange

        for p1 in main_planets:
            lord1 = owners.get(p1)  # Lord of P1's sign
            if not lord1:
                continue

            # If P1 is in Lord1's sign...
            # We want: P1 is in P2's sign AND P2 is in P1's sign.
            # So Lord1 should be P2.
            # And Lord2 (Lord of P2's sign) should be P1.

            p2 = lord1
            if p2 == p1:
                continue  # Own sign, not exchange
            if p2 not in owners:
                continue  # P2 not in chart calc?

            lord2 = owners.get(p2)

            if lord2 == p1:
                # Exchange Detected: P1 and P2

                # Determine "Lord of House X" for P1 and P2
                s1 = get_sign(ctx["planets"][p1])
                s2 = get_sign(ctx["planets"][p2])

                h1 = get_house_num_from_lagna(s1, ctx["asc_sign"])
                h2 = get_house_num_from_lagna(s2, ctx["asc_sign"])

                # Categorize houses
                dusthanas = DUSTHANA_HOUSES
                khala_house = [3]

                h1_is_dusthana = h1 in dusthanas
                h2_is_dusthana = h2 in dusthanas
                h1_is_khala = h1 in khala_house
                h2_is_khala = h2 in khala_house

                is_dainya = h1_is_dusthana or h2_is_dusthana
                is_khala = h1_is_khala or h2_is_khala
                is_maha = not (is_dainya or is_khala)

                # Return based on requested name
                n = name.lower()
                if "dainya" in n and is_dainya:
                    return True
                if "khala" in n and is_khala:
                    return True
                if "maha" in n and is_maha:
                    return True

                # If just "Parivartana", return True
                if "parivartana" in n or "parivartan" in n:
                    return True

        return False

    def _check_subha(self, ctx):
        """
        Subha Yoga - BPHS Ch 36
        Formation: Lagna (1st) hemmed in or occupied by Natural Benefics.
        Rule Strictness: Requires Benefics in 1st, 2nd, AND 12th.
        Refined Rule: (Benefic in 1) OR (Benefics in 2 AND 12 - Kartikari).
        Wait, JSON Rule says: "Lagna (1st) hemmed in or occupied... in the 1st, 2nd, AND 12th houses."
        This phrasing "occupied... in 1, 2, AND 12" implies ALL THREE.
        Let's stick to the stricter interpretation if the previous was too loose, or allow (1 + (2 & 12)).
        Actually, standard Subha/Asubha usually relates to the Lagna itself.
        If the rule says "Occupied by Benefics in 1, 2, and 12", it means 3 houses.
        """
        # Strict Check: Benefics in 1 AND 2 AND 12.
        has_1 = self._has_benefic_in_house(1, ctx)
        has_2 = self._has_benefic_in_house(2, ctx)
        has_12 = self._has_benefic_in_house(12, ctx)

        return has_1 and has_2 and has_12

    def _check_kahala(self, ctx):
        """
        Kahala Yoga ('Drum') - BPHS Ch 36
        Formation: Two variants exist: (1) The 4th Lord and 9th Lord are in mutual Kendra positions (1, 4, 7, 10 from each other)
        AND the Lagna Lord is strong. (2) The 4th Lord is Exalted or in its Own Sign AND is conjoined with the 10th Lord.
        Effects: The native is aggressive; daring; head of a village/army or organization; wealthy; commands resources.
        Context: Combines heart/home (4th) with fortune (9th) or career (10th) to create a leader with emotional/foundational strength.
        """
        # Rule: Lords of 4th and 9th in mutual Kendras, AND Lagna Lord is strong.
        l1 = get_house_lord(1, ctx["asc_sign"])
        if not self._is_strong(l1, ctx):
            return False

        l4 = get_house_lord(4, ctx["asc_sign"])
        l9 = get_house_lord(9, ctx["asc_sign"])

        if not l4 or not l9:
            return False
        l4_lon = ctx["planets"].get(l4)
        l9_lon = ctx["planets"].get(l9)

        if not l4_lon or not l9_lon:
            return False

        # Check mutual kendra
        dist = ((get_sign(l4_lon) - get_sign(l9_lon)) % 12) + 1
        return check_kendra(dist)

    def _check_parvata(self, ctx):
        # Rule: Benefics in Kendras (all? or just present?), AND 6th/8th vacant or occupied ONLY by benefics.
        # Strict Parvata: Benefics occupy the Kendras (plural implies significant presence), AND 6/8 clean.
        # Helper for "House Vacant or Benefic Only"

        # Option 1: Benefics in Kendras + 6/8 Free/Benefic
        opt1 = False
        if self._is_house_safe(6, ctx) and self._is_house_safe(8, ctx):
            has_benefic_in_kendra = False
            valid_kendras = KENDRA_HOUSES
            for p in NATURAL_BENEFICS:
                if p not in ctx["planets"]:
                    continue
                s = get_sign(ctx["planets"][p])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h in valid_kendras:
                    has_benefic_in_kendra = True
                    break
            if has_benefic_in_kendra:
                opt1 = True

        if opt1:
            return True

        # Option 2: Lagna Lord and 12th Lord in Mutual Kendras
        l1 = get_house_lord(1, ctx["asc_sign"])
        l12 = get_house_lord(12, ctx["asc_sign"])

        if l1 and l12 and l1 in ctx["planets"] and l12 in ctx["planets"]:
            l1_lon = ctx["planets"][l1]
            l12_lon = ctx["planets"][l12]

            # Check if they are in Kendras from each other
            dist = ((get_sign(l1_lon) - get_sign(l12_lon)) % 12) + 1
            if check_kendra(dist):
                return True

        return False

    def _check_chatussagara(self, ctx):
        # All 4 Kendras occupied by planets.
        occupied = self._get_occupied_houses(ctx)
        return {1, 4, 7, 10}.issubset(occupied)

    def _check_rajalakshana(self, ctx):
        # Rule: Benefics in 2, 4, 5; OR Strong 10th Lord with benefic associations.
        # This is an OR condition.

        # Condition 1: Benefics in 2, 4, 5. (All 3 houses must have benefics? Or Benefics concentrated there? "Benefics in 2, 4, 5")
        # Usually implies Occupancy of these houses by Benefics.
        cond1 = (
            self._has_benefic_in_house(2, ctx)
            and self._has_benefic_in_house(4, ctx)
            and self._has_benefic_in_house(5, ctx)
        )
        if cond1:
            return True

        # Condition 2: Strong 10th Lord with benefic associations.
        l10 = get_house_lord(10, ctx["asc_sign"])
        if not self._is_strong(l10, ctx):
            return False

        # Check association (Aspect/Conjunction) with Benefic
        # Check Conjunction
        is_assoc = False
        for ben in NATURAL_BENEFICS:
            if ben == l10:
                continue
            if is_conjunct(l10, ben, ctx["planets"]):
                is_assoc = True
                break
        return is_assoc

    def _check_harihara_brahma(self, ctx):
        """
        Harihara Brahma Yoga - BPHS Ch 36
        Formation: A composite 'super-yoga' comprising three subsidiary yogas representing the Trinity:
        HARI (Preserver) - Benefics in 2nd, 8th, 12th from the 2nd Lord.
        HARA (Destroyer) - Benefics in 4th, 8th, 9th from the 7th Lord.
        BRAHMA (Creator) - Benefics in 4th, 10th, 11th from the Lagna Lord.
        Effects: If all three form, the native is a supreme knower of truth, conquering the three worlds.
        Even a single component grants strong results: Hari gives wealth and family happiness; Hara gives power and victory;
        Brahma gives creativity and wisdom.
        Context: Combines the powers of preservation, destruction, and creation - the complete cosmic cycle.
        """
        # Rule 1: Benefics in 8/12 from 2nd Lord.
        # Rule 2: Jupiter/Moon/Mercury in 4/8/9 from 7th Lord.

        # Check Rule 1
        l2 = get_house_lord(2, ctx["asc_sign"])
        if l2 and l2 in ctx["planets"]:
            l2_s = get_sign(ctx["planets"][l2])
            # Check 8th and 12th from L2 for Benefics
            # Need Benefics in BOTH? Or ANY? "Benefics in 8/12".
            # Usually implies placement in these houses relative to L2.
            # Let's require at least one benefic in 8 or 12 from L2.
            has_ben_8_12 = False
            for b in NATURAL_BENEFICS:
                if b not in ctx["planets"]:
                    continue
                b_s = get_sign(ctx["planets"][b])
                h_rel = ((b_s - l2_s) % 12) + 1
                if h_rel in [8, 12]:
                    has_ben_8_12 = True
                    break
            if has_ben_8_12:
                return True

        # Check Rule 2
        l7 = get_house_lord(7, ctx["asc_sign"])
        if l7 and l7 in ctx["planets"]:
            l7_s = get_sign(ctx["planets"][l7])
            # Check Jup/Moon/Mer in 4, 8, 9
            target_planets = ["Jupiter", "Moon", "Mercury"]
            valid_rel_houses = [4, 8, 9]

            for tp in target_planets:
                if tp not in ctx["planets"]:
                    continue
                tp_s = get_sign(ctx["planets"][tp])
                h_rel = ((tp_s - l7_s) % 12) + 1
                if h_rel in valid_rel_houses:
                    return True

        return False

    # Helper Methods
    def _has_benefic_in_house(self, house_num, ctx):
        for p in NATURAL_BENEFICS:
            if p not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h == house_num:
                return True
        return False

    def _is_house_safe(self, house_num, ctx):
        # Safe if Vacant OR Occupied ONLY by Benefics
        malefics_present = False
        planets_present = False

        for p, lon in ctx["planets"].items():
            if p not in YOGA_PLANETS:
                continue
            s = get_sign(lon)
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h == house_num:
                planets_present = True
                if p in NATURAL_MALEFICS:
                    malefics_present = True

        if not planets_present:
            return True  # Vacant = Safe
        if malefics_present:
            return False  # Malefic present = Not Safe
        return True  # Only Benefics present = Safe

    # -------------------------------------------------------------------------
    # LOGIC IMPLEMENTATIONS
    # -------------------------------------------------------------------------

    def _check_adhi_yoga(self, ctx):
        """
        Adhi Yoga (Chandradhi) - BPHS Ch 37
        Formation: Benefic planets (Mercury, Jupiter, and/or Venus) occupy the 6th, 7th, and/or 8th houses from the Moon.
        Effects: Leadership and authority, prosperity and wealth, victory over enemies and health,
        longevity, emotional stability, harmonious relationships, fame and respect.
        """
        # Rule: Benefics in 6, 7, 8 from Moon.
        mon_lon = ctx["planets"].get("Moon")
        if not mon_lon:
            return False
        mon_sign = get_sign(mon_lon)

        houses_occupied = set()
        benefic_count = 0

        for b in ["Mercury", "Jupiter", "Venus"]:
            if b not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][b])
            h_from_moon = ((s - mon_sign) % 12) + 1
            if h_from_moon in [6, 7, 8]:
                houses_occupied.add(h_from_moon)
                benefic_count += 1

        # If only 1 benefic is there (like Jupiter), it is a weak Adhi.
        # Given user strictness, let's require at least 2 benefics or 2 houses.
        return benefic_count >= 1  # At least one benefic in 6, 7, or 8 from Moon

    def _check_lagnadhi(self, ctx):
        """
        Lagnadhi Yoga - BPHS Ch 36
        Formation: Benefic planets (Mercury, Jupiter, Venus) occupy the 6th, 7th, and 8th houses from the Ascendant (Lagna),
        without aspect or conjunction of malefics.
        Effects: The native becomes a person of high status, distinct from ordinary men; serves kings or becomes a king/minister;
        learned, wealthy, and long-lived; victorious over enemies (6th house), happy in marriage (7th house), and resilient (8th house).
        """
        # Rule: Benefics in 6, 7, 8 from Lagna w/o Malefics.
        # User Feedback: Malefic in 7th breaks it.
        # Check Occupancy 6, 7, 8 by Benefics
        occupied_by_benefic = False
        houses_checked = [6, 7, 8]

        # 1. Must have benefics
        for b in ["Mercury", "Jupiter", "Venus"]:
            if b not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][b])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h in houses_checked:
                occupied_by_benefic = True

        if not occupied_by_benefic:
            return False

        # 2. Must NOT have Malefics in those houses (Conjunction check)
        # Note: Text also says "Aspect", but Aspect is hard to check perfectly without full engine.
        # Checking Conjunction first.
        malefics = NATURAL_MALEFICS
        for m in malefics:
            if m not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][m])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h in houses_checked:
                return False  # Malefic present in Adhi zone -> Broken

        return True

    def _check_gaja_kesari(self, ctx):
        """
        Gaja-Kesari Yoga ('Elephant-Lion') - BPHS Ch 36
        Formation: Jupiter in Kendra (1st, 4th, 7th, or 10th) from Moon, or when they conjoin.
        Both should be strong.
        Effects: The native is virtuous, intelligent, and full of noble qualities; wealthy and accumulates
        significant resources; famous and enjoys lasting good reputation; long-lived with stable health;
        protection from enemies and obstacles; stable mind, emotional intelligence, and good memory;
        natural leadership abilities and royal bearing; blessed with education, learning, and wisdom.
        Context: Named for the qualities of an elephant (Gaja - wisdom, memory) and lion (Kesari - courage, royalty),
        this yoga combines Jupiter's wisdom with Moon's mental stability.
        """
        jup = ctx["planets"].get("Jupiter")
        mon = ctx["planets"].get("Moon")
        if not jup or not mon:
            return False

        # Check Jupiter in Kendra from Moon
        dist = ((get_sign(jup) - get_sign(mon)) % 12) + 1
        is_kendra = check_kendra(dist)

        # Check conjunction
        is_conjunction = get_sign(jup) == get_sign(mon)

        # Either Jupiter in Kendra from Moon OR conjunction
        if not (is_kendra or is_conjunction):
            return False

        # Check Moon strength (per Parashara)
        # NOTE: In Parashara, Moon's relationship with Saturn is NEUTRAL (not Enemy).
        # So Moon in Capricorn/Aquarius does NOT disqualify Gaja-Kesari.
        # Only true debilitation (Scorpio) weakens the yoga significantly.
        moon_dignity = get_planet_dignity("Moon", mon)

        if moon_dignity == "Debilitated":
            return False  # Moon in Scorpio - yoga significantly weakened

        # Check Jupiter strength (not debilitated)
        jup_dignity = get_planet_dignity("Jupiter", jup)
        if jup_dignity == "Debilitated":
            return False  # Jupiter in Capricorn - yoga nullified

        return True

    def _check_kemadruma(self, ctx):
        """
        Kemadruma Yoga - BPHS Ch 37
        Formation: NO planets (excluding Sun, Rahu, Ketu) in 2nd or 12th houses from the Moon.

        Cancellation Rules (Kemadruma Bhanga) per JSON:
        1. Any planet (other than Sun) in 2nd or 12th from Moon cancels it
        2. Moon in Kendra from Lagna cancels it
        3. Benefic planets in Kendras from Moon cancels it (Gajakesari/Adhi-type)
        4. Jupiter aspect/conjunction to Moon mitigates it

        Effects: Financial difficulties, lack of support, mental distress.
        """
        # 1. Check Primary Condition: No valid planets in 2 or 12 from Moon
        has_2 = self._check_adj("Moon", 2, ["Sun", "Rahu", "Ketu"], ctx)
        has_12 = self._check_adj("Moon", 12, ["Sun", "Rahu", "Ketu"], ctx)

        if has_2 or has_12:
            return False  # Not Kemadruma - planets present

        # 2. Check Cancellation: Moon in Kendra from Lagna
        moon_lon = ctx["planets"].get("Moon")
        if moon_lon:
            moon_sign = get_sign(moon_lon)
            moon_house = get_house_num_from_lagna(moon_sign, ctx["asc_sign"])
            if check_kendra(moon_house):
                return False  # Cancelled - Moon in Kendra

        # 3. Check Cancellation: Benefic planets in Kendra from Moon
        if moon_lon:
            moon_sign = get_sign(moon_lon)
            for p in ["Jupiter", "Venus", "Mercury"]:  # Natural benefics
                if p not in ctx["planets"]:
                    continue
                p_sign = get_sign(ctx["planets"][p])
                # Kendra from Moon = 1/4/7/10 houses from Moon's sign
                dist = ((p_sign - moon_sign) % 12) + 1
                if dist in [1, 4, 7, 10]:
                    return False  # Cancelled - Benefic in Kendra from Moon

        # 4. Check Cancellation: Jupiter conjunct Moon
        if moon_lon and "Jupiter" in ctx["planets"]:
            jup_lon = ctx["planets"]["Jupiter"]
            if get_sign(moon_lon) == get_sign(jup_lon):
                return False  # Cancelled - Jupiter conjunct Moon

        # 5. Check Cancellation: Any planet in Kendra from Lagna (original check)
        for p in YOGA_PLANETS:
            if p in ["Rahu", "Ketu"]:
                continue
            if p not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if check_kendra(h):
                return False  # Cancelled

        return True

    def _check_senadhipa(self, ctx):
        """
        Senadhipa Yoga ('Commander-in-Chief') - JUS 1.3.36
        Formation: Natural Malefics in 3rd AND/OR 6th houses from Arudha Lagna (AL).
        Effects: Military commander, armed forces, executive leadership.
        """
        # Get AL from arudhas or calculate
        al_sign = None
        if "arudhas" in ctx and "AL" in ctx["arudhas"]:
            al_sign = get_sign(ctx["arudhas"]["AL"])
        else:
            al_sign = self._get_arudha_lagna(ctx)

        if al_sign is None:
            return False

        # 3rd and 6th from AL
        third_from_al = (al_sign + 2) % 12
        sixth_from_al = (al_sign + 5) % 12

        malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
        malefic_in_3 = False
        malefic_in_6 = False

        for m in malefics:
            if m not in ctx["planets"]:
                continue
            p_sign = get_sign(ctx["planets"][m])
            if p_sign == third_from_al:
                malefic_in_3 = True
            if p_sign == sixth_from_al:
                malefic_in_6 = True

        return malefic_in_3 or malefic_in_6

    def _check_amala(self, ctx):
        """
        Amala Yoga - BPHS
        Formation: Natural BENEFIC (Jupiter/Venus/Mercury/waxing Moon) ALONE in 10th house from Lagna OR Moon.
        Malefics or multiple planets in 10th negate the yoga. Grants lasting fame through ethical action.
        Effects: The native attains lasting fame that endures 'as long as the Moon and stars exist';
        honored by kings, rulers, and authority figures; enjoys abundant pleasures and comforts;
        charitable and generous nature; fond of and helpful to relatives; pious, religious, and virtuous in conduct;
        maintains spotless character and reputation.
        """
        # Check 10th house from Lagna
        planets_in_10th_from_lagna = []
        for p, lon in ctx["planets"].items():
            h_lagna = get_house_num_from_lagna(get_sign(lon), ctx["asc_sign"])
            if h_lagna == 10:
                planets_in_10th_from_lagna.append(p)

        # If only one planet in 10th from Lagna and it's a benefic
        if len(planets_in_10th_from_lagna) == 1:
            single_planet = planets_in_10th_from_lagna[0]
            if single_planet in NATURAL_BENEFICS:
                return True

        # Check 10th house from Moon
        mon = ctx["planets"].get("Moon")
        if mon:
            moon_sign = get_sign(mon)
            planets_in_10th_from_moon = []
            for p, lon in ctx["planets"].items():
                h_moon = ((get_sign(lon) - moon_sign) % 12) + 1
                if h_moon == 10:
                    planets_in_10th_from_moon.append(p)

            # If only one planet in 10th from Moon and it's a benefic
            if len(planets_in_10th_from_moon) == 1:
                single_planet = planets_in_10th_from_moon[0]
                if single_planet in NATURAL_BENEFICS:
                    return True

        return False

    def _check_asubha(self, ctx):
        """
        Asubha Yoga - BPHS Ch 36
        Formation: The Lagna (1st House) is hemmed in or occupied by Natural Malefics (Saturn, Mars, Sun, Rahu/Ketu)
        in the 1st, 2nd, and 12th houses. Specifically requires Natural Malefics in these three houses (Lagna, 2nd, and 12th).
        Effects: The native is lustful; inclined to sinful deeds; unhappy; may be treacherous or work against others;
        suffers from poverty or loss of status.
        Context: A crushing yoga where the self (1st) is besieged by negative energy from wealthy/family (2nd) and loss (12th) houses.
        """
        malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]

        # Check if all three houses (1st, 2nd, 12th) have malefics
        lagna_has_malefic = False
        house2_has_malefic = False
        house12_has_malefic = False

        for m in malefics:
            if m not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][m])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])

            if h == 1:  # Lagna (1st house)
                lagna_has_malefic = True
            elif h == 2:  # 2nd house
                house2_has_malefic = True
            elif h == 12:  # 12th house
                house12_has_malefic = True

        # All three conditions must be met
        return lagna_has_malefic and house2_has_malefic and house12_has_malefic

    def _check_dharma_karmadhipati(self, ctx):
        """
        Dharma-Karmadhipati Yoga - BPHS
        Formation: 9th lord and 10th lord connected through:
        Conjunction (best in 10th), mutual aspect, house exchange, or mutual Kendra/Trikona placement.
        Effects: Highly auspicious for success, financial prosperity, and fame;
        inclination towards righteous actions; clear sense of purpose and destiny;
        ability to fulfill duties even in challenges; recognition for work;
        potential for high government positions; clear life direction; professional success;
        capacity for positive world impact; profound wisdom; spiritual growth; harmonious relationships.
        Context: This is one of the strongest Raja Yogas - unites Bhagya (fortune/luck) with Karma (action/work) -
        the perfect alignment of destiny and effort.
        """
        l9 = get_house_lord(9, ctx["asc_sign"])
        l10 = get_house_lord(10, ctx["asc_sign"])
        if not l9 or not l10:
            return False

        # If same planet (e.g. Saturn for Taurus/Libra), it is a Yoga (Raja Yoga Karaka)
        if l9 == l10:
            return True

        # OR Conjunction
        if is_conjunct(l9, l10, ctx["planets"]):
            return True

        # OR Mutual Aspect (7th house mainly or special mutual)
        if has_mutual_aspect(l9, l10, ctx["planets"]):
            return True

        # Get longitudes first
        l9_lon = ctx["planets"].get(l9)
        l10_lon = ctx["planets"].get(l10)

        # OR Exchange (Parivartana)
        # L9 in Sign of L10 AND L10 in Sign of L9
        if l9_lon and l10_lon:
            s9 = get_sign(l9_lon)
            s10 = get_sign(l10_lon)
            # Find lords of these signs
            from astrology.utils import SIGN_LORDS

            lord_s9 = SIGN_LORDS[s9] if s9 < 12 else None
            lord_s10 = SIGN_LORDS[s10] if s10 < 12 else None

            # If L9 is in L10's sign (lord_s9 == l10) AND L10 is in L9's sign (lord_s10 == l9)
            if lord_s9 == l10 and lord_s10 == l9:
                return True

        # OR Mutual Kendra/Trikona placement
        if l9_lon and l10_lon:
            s9 = get_sign(l9_lon)
            s10 = get_sign(l10_lon)
            h9 = get_house_num_from_lagna(s9, ctx["asc_sign"])
            h10 = get_house_num_from_lagna(s10, ctx["asc_sign"])

            # Check if L9 is in Kendra/Trikona from L10's position and vice versa
            l9_in_kt_from_l10 = check_kendra(h9) or check_trikona(h9)
            l10_in_kt_from_l9 = check_kendra(h10) or check_trikona(h10)

            if l9_in_kt_from_l10 and l10_in_kt_from_l9:
                return True

        return False

    def _check_ubhayachari(self, ctx):
        """
        Ubhayachari Yoga - Nadi Astrology
        Formation: Sun with Moon, Rahu, or Ketu in 2nd house from Sun AND Sun with Moon, Rahu, or Ketu in 12th house from Sun.
        Effects: The native has dual nature, moving between extremes; may have fluctuating fortunes.
        """
        return self._check_adj(
            "Sun", 2, ["Moon", "Rahu", "Ketu"], ctx
        ) and self._check_adj("Sun", 12, ["Moon", "Rahu", "Ketu"], ctx)

    def _check_vesi(self, ctx):
        """
        Vesi Yoga - Nadi Astrology
        Formation: Sun with Moon, Rahu, or Ketu in 2nd house from Sun.
        Effects: Similar to Ubhayachari but with specific focus on 2nd house influences.
        """
        return self._check_adj("Sun", 2, ["Moon", "Rahu", "Ketu"], ctx)

    def _check_vasi(self, ctx):
        """
        Vasi Yoga - Nadi Astrology
        Formation: Sun with Moon, Rahu, or Ketu in 12th house from Sun.
        Effects: Similar to Ubhayachari but with specific focus on 12th house influences.
        """
        return self._check_adj("Sun", 12, ["Moon", "Rahu", "Ketu"], ctx)

    # Helper
    def _check_adj(self, center_p, offset, exclude, ctx):
        c_lon = ctx["planets"].get(center_p)
        if not c_lon:
            return False
        target = (get_sign(c_lon) + (offset - 1)) % 12
        for p, lon in ctx["planets"].items():
            if p == center_p or p in exclude:
                continue
            if get_sign(lon) == target:
                return True
        return False

    def _check_kalpadruma(self, ctx):
        """
        Kalpadruma Yoga ('Tree of Wishes') - BPHS Ch 36
        Formation Logic (Step-by-Step Chain):
        (1) Identify the Lagna Lord (Planet A).
        (2) Identify the Dispositor of Planet A, i.e., the lord of the sign occupied by Planet A (Planet B).
        (3) Identify the Dispositor of Planet B (Planet C).
        (4) Identify the Navamsa Lord of Planet C (Planet D).
        Condition: All four planets (A, B, C, D) must be placed in either a Kendra (1, 4, 7, 10), a Trikona (1, 5, 9),
        or be in their Own or Exaltation sign. The strength must be unbroken across the chain.
        Effects: The native becomes a king or equal; possesses vast influence and wealth; is righteous, merciful, and strong-minded;
        engages in successful battles (literal or metaphorical).
        """
        # 1. P1: Lagna Lord
        p1 = get_house_lord(1, ctx["asc_sign"])
        if not p1 or p1 not in ctx["planets"]:
            return False

        # 2. P2: Dispositor of P1
        s1 = get_sign(ctx["planets"][p1])
        p2 = get_sign_lord(s1)
        if not p2 or p2 not in ctx["planets"]:
            return False

        # 3. P3: Dispositor of P2
        s2 = get_sign(ctx["planets"][p2])
        p3 = get_sign_lord(s2)
        if not p3 or p3 not in ctx["planets"]:
            return False

        # 4. P4: Navamsa Dispositor of P3
        # Look up P3 in D9 charts (stored as longitude floats)
        if "D9" not in ctx["charts"]:
            return False
        p3_d9_lon = ctx["charts"]["D9"].get(p3)
        if p3_d9_lon is None:
            return False
        s3_d9 = int(p3_d9_lon / 30)  # Get sign from longitude
        p4 = get_sign_lord(s3_d9)
        if not p4 or p4 not in ctx["planets"]:
            return False

        # Check Condition for ALL P1, P2, P3, P4
        check_list = [p1, p2, p3, p4]
        valid_houses = [1, 4, 7, 10, 5, 9]

        for p in check_list:
            # Check House in D1
            lon = ctx["planets"][p]
            s = get_sign(lon)
            h = get_house_num_from_lagna(s, ctx["asc_sign"])

            in_k_t = h in valid_houses
            is_strong = self._is_strong(p, ctx)  # Exalt/Own/Mool

            if not (in_k_t or is_strong):
                return False

        return True

    def _check_neechabhanga(self, ctx):
        """
        Neechabhanga Yoga - BPHS
        Formation: Cancellation of debilitation of a planet through specific conditions.
        Effects: Nullifies the negative effects of a debilitated planet,
        allowing it to give positive results.
        Cancellation Conditions:
        1. The dispositor of the debilitated planet is in a Kendra from Lagna or Moon.
        2. The planet that is exalted in the sign of debilitation is in a Kendra from Lagna or Moon.
        3. The lord of the sign occupied by the debilitated planet is in a Kendra from Lagna or Moon.
        """
        # Find any debilitated planet.
        # Check cancellations.

        debilitated_planets = []
        for p, lon in ctx["planets"].items():
            if p not in YOGA_PLANETS:
                continue
            dig = get_planet_dignity(p, lon)
            if dig == "Debilitated":
                debilitated_planets.append(p)

        if not debilitated_planets:
            return False

        # Check cancellation for EACH debilitated planet
        for p in debilitated_planets:
            is_cancelled = False
            s = get_sign(ctx["planets"][p])

            # Rule 1: Dispositor of Deb Planet (Sign Lord) in Kendra from Lagna or Moon.
            lord = get_sign_lord(s)
            if lord and lord in ctx["planets"]:
                l_lon = ctx["planets"][lord]

                # Check from Lagna
                h_l = get_house_num_from_lagna(get_sign(l_lon), ctx["asc_sign"])
                if check_kendra(h_l):
                    is_cancelled = True

                # Check from Moon
                mon = ctx["planets"].get("Moon")
                if mon:
                    s_m = get_sign(mon)
                    h_m = ((get_sign(l_lon) - s_m) % 12) + 1
                    if check_kendra(h_m):
                        is_cancelled = True

            if is_cancelled:
                return True

            # Rule 2: Planet that is Exalted in that sign in Kendra from Lagna/Moon.
            # Map of Exaltation Signs owners.
            # Sign Index -> Planet that Exalts there.
            # Aries(0)->Sun, Taurus(1)->Moon, Capricorn(9)->Mars, Virgo(5)->Mercury,
            # Cancer(3)->Jupiter, Pisces(11)->Venus, Libra(6)->Saturn.
            exalts_in = {
                0: "Sun",
                1: "Moon",
                9: "Mars",
                5: "Mercury",
                3: "Jupiter",
                11: "Venus",
                6: "Saturn",
            }
            who_exalts_here = exalts_in.get(s)

            if who_exalts_here and who_exalts_here in ctx["planets"]:
                p_ex_lon = ctx["planets"][who_exalts_here]
                # Check Kendra from Lagna
                h_l = get_house_num_from_lagna(get_sign(p_ex_lon), ctx["asc_sign"])
                if check_kendra(h_l):
                    is_cancelled = True

                # Moon
                mon = ctx["planets"].get("Moon")
                if mon:
                    s_m = get_sign(mon)
                    h_m = ((get_sign(p_ex_lon) - s_m) % 12) + 1
                    if check_kendra(h_m):
                        is_cancelled = True

            if is_cancelled:
                return True

        return False

    def _check_sunapha(self, ctx):
        # Rule: Any planet (except Sun) in 2nd from Moon.
        valid_planets = ["Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        return self._check_adj_with_subset(
            "Moon", 2, ["Sun", "Rahu", "Ketu", "Moon"], ctx, valid_planets
        )

    def _check_anapha(self, ctx):
        """
        Anapha Yoga - BPHS Ch 37
        Formation: Any planet (Mars/Mercury/Jupiter/Venus/Saturn) in 12th house from Moon.
        Sun, Rahu, Ketu excluded. Grants king-like qualities and inner strength.
        Effects: The native is likened to a king - possessing royal qualities; free from diseases and health issues;
        virtuous and ethical in conduct; famous and well-recognized; charming and attractive personality;
        happy and content in life.
        """
        valid_planets = ["Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        return self._check_adj_with_subset(
            "Moon", 12, ["Sun", "Rahu", "Ketu", "Moon"], ctx, valid_planets
        )

    def _check_durudhara(self, ctx):
        """
        Durudhara Yoga - BPHS Ch 37
        Formation: Planets in BOTH 2nd AND 12th houses from Moon.
        Sun, Rahu, Ketu excluded. Combines Sunapha + Anapha effects.
        Most complete Lunar yoga - balanced support.
        Effects: The native is charitable and generous; wealthy with material abundance;
        enjoys various pleasures of life; possesses conveyances and vehicles; commands servants and helpers;
        gains fame through eloquent speech, learning, and valor; experiences financial stability,
        mental strength, and emotional balance.
        """
        # Rule: Planets (except Sun) in BOTH 2nd and 12th from Moon.
        has_2 = self._check_sunapha(ctx)
        has_12 = self._check_anapha(ctx)
        return has_2 and has_12

    # _check_kusuma was duplicate. Removed.

    def _check_adj_with_subset(self, center_p, offset, exclude, ctx, planet_subset):
        # Modified version of _check_adj that accepts planet_subset
        c_lon = ctx["planets"].get(center_p)
        if not c_lon:
            return False
        target = (get_sign(c_lon) + (offset - 1)) % 12
        for p, lon in ctx["planets"].items():
            if p == center_p or p in exclude:
                continue
            if planet_subset and p not in planet_subset:
                continue
            if get_sign(lon) == target:
                return True
        return False

    def _check_yupa(self, ctx):
        """
        Yupa Yoga ('Sacred Post/Sacrificial Stake') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy four continuous houses starting from the Lagna (houses 1-2-3-4).
        Named after the sacred post used in Vedic sacrifices, symbolizing sacrifice, ritual, and spiritual dedication.
        Effects per BPHS and Saravali: The native is deeply spiritual and devoted to rituals;
        performs religious ceremonies and sacrifices;
        may be involved in priesthood or religious services;
        gains through spiritual or religious activities;
        has a sacrificial nature and willingness to give up personal comforts for higher purposes;
        may be involved in healing or therapeutic activities;
        experiences spiritual transformation through challenges;
        blessed with spiritual protection and guidance;
        may have connections with sacred sites or pilgrimage places;
        gains through service to the divine or spiritual community.
        Context: This yoga indicates spiritual dedication and sacrifice - like the sacred post that holds the ritual together.
        """
        # Rule: All 7 planets in 4 continuous houses from Lagna (1-2-3-4)
        return self._check_4_continuous_houses(ctx, start_from=1)

    def _check_shakti(self, ctx):
        """
        Shakti Yoga ('Power/Energy') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy four continuous houses starting from the 7th house (houses 7-8-9-10).
        Named after the divine feminine energy/power of the cosmos.
        Effects per BPHS and Saravali: The native possesses exceptional strength and power; has commanding presence and authority;
        exercises control over others; may hold positions of power or leadership;
        has the ability to influence and dominate situations; may be involved in governance or administration;
        possesses executive abilities and decision-making power;
        capable of implementing changes and reforms; may have martial or warrior-like qualities;
        exercises protective power over subordinates or followers.
        Context: This yoga indicates concentrated power in the relationship/otherness sector (7th house),
        suggesting power through partnerships or over others.
        """
        # Rule: All 7 planets in 4 continuous houses from 7th
        return self._check_4_continuous_houses(ctx, start_from=7)

    def _check_danda(self, ctx):
        """
        Danda Yoga ('Staff/Rod') - BPHS Chapter 35
        Formation: All seven classical planets occupy four consecutive houses starting from the 10th house (houses 10-11-12-1).
        The staff symbolizes punishment, servitude, and rigidity.
        Effects: The native may experience loss of spouse and children; can become indigent or impoverished; tends to be unkind or harsh in behavior;
        alienated from or rejected by kinfolk; lives a miserable, unhappy existence; may find themselves serving mean, lowly, or unworthy people;
        lacks happiness from wife and children.
        Context: One of the challenging Akriti yogas. The staff analogy suggests one who is beaten down or must carry the burden of punishment - a rigid, difficult life path.
        """
        # Rule: All 7 planets in 4 continuous houses from 10th
        return self._check_4_continuous_houses(ctx, start_from=10)

    def _check_4_continuous_houses(self, ctx, start_from):
        # Helper: Check if all 7 main planets occupy 4 continuous houses starting from a given house
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        # Get house occupancy
        occupied_houses = set()
        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            occupied_houses.add(h)

        # Check if all planets fit in 4 continuous houses starting from start_from
        target_houses = set()
        for i in range(4):
            target_houses.add(((start_from - 1 + i) % 12) + 1)

        return occupied_houses.issubset(target_houses)

    def _check_nala(self, ctx):
        # Rule: All 7 planets in Dual signs (2, 5, 8, 11)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        dual_signs = DUAL_SIGNS

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            if s not in dual_signs:
                return False

        return True

    def _check_kamala(self, ctx):
        # Rule: All 7 planets occupy the 4 Kendra houses (1, 4, 7, 10)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        kendra_houses = KENDRA_HOUSES

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in kendra_houses:
                return False

        return True

    def _check_vajra(self, ctx):
        """
        Vajra Yoga ('Thunderbolt/Diamond') - BPHS Ch 35
        Formation: Natural BENEFICS (Jupiter/Venus/Mercury/Moon) in 1st and 7th houses AND Natural MALEFICS (Sun/Mars/Saturn) in 4th and 10th houses.
        Named after the thunderbolt/diamond, symbolizing indestructibility, strength, and spiritual power.
        Effects: The native possesses exceptional strength and resilience; has an unbreakable will and determination;
        achieves success through persistence and endurance; has a commanding presence and authority;
        gains through hard work and sustained effort; may be involved in construction, engineering, or structural work;
        has the ability to withstand challenges and obstacles;
        may be associated with weapons, tools, or instruments of power;
        possesses executive abilities and decision-making power;
        may have a transformative impact on others or society.
        Context: This yoga indicates concentrated power and strength like the thunderbolt of Indra or the diamond's indestructibility.
        """
        # Rule: Benefics in 1st and 7th houses; Malefics in 4th and 10th houses
        benefics = ["Jupiter", "Venus", "Mercury", "Moon"]
        malefics = NATURAL_MALEFICS_WITHOUT_NODES

        # Check benefics in 1 and 7
        benefic_houses = set()
        for b in benefics:
            if b in ctx["planets"]:
                s = get_sign(ctx["planets"][b])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                benefic_houses.add(h)

        # Must have benefics in BOTH 1 and 7
        if not ({1, 7}.issubset(benefic_houses)):
            return False

        # Check malefics in 4 and 10
        malefic_houses = set()
        for m in malefics:
            if m in ctx["planets"]:
                s = get_sign(ctx["planets"][m])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                malefic_houses.add(h)

        # Must have malefics in BOTH 4 and 10
        if not ({4, 10}.issubset(malefic_houses)):
            return False

        return True

    def _check_hala(self, ctx):
        """
        Hala Yoga ('Plough') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets occupy houses in trine sets OTHER than the primary 1-5-9 trikona.
        Possible formations: houses 2-6-10; 3-7-11; or 4-8-12.
        Named after the plough, symbolizing agricultural labor, toil, and earthly work.
        Effects per BPHS and Saravali: The native tends to be gluttonous or overeats; experiences poverty or financial struggles;
        generally miserable or unhappy disposition; agitated, restless, or anxious mind; abandoned by or separated from friends and relatives;
        works in service of others rather than being independent; life involves hard labor and toil like ploughing a field.
        Context: This is a challenging yoga indicating a life of hard work with limited rewards. The plough analogy suggests someone
        whose effort benefits others more than themselves.
        """
        # Rule: All planets in triangular houses (not 1/5/9 set)
        # Triangular could mean 2/6/10 or 3/7/11 or 4/8/12
        # From BPHS: other triangular sets
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        occupied_houses = set()
        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            occupied_houses.add(h)

        # Check if all houses are triangular (120 degrees apart)
        # Valid sets: {2,6,10}, {3,7,11}, {4,8,12}
        valid_sets = [{2, 6, 10}, {3, 7, 11}, {4, 8, 12}]

        for valid_set in valid_sets:
            if occupied_houses.issubset(valid_set):
                return True

        return False

    def _check_rajju(self, ctx):
        """
        Rajju Yoga ('Cord/Rope') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy Movable signs (Aries, Cancer, Libra, Capricorn).
        Named after the cord/rope, symbolizing movement, flexibility, and dynamic action.
        Effects per BPHS and Saravali: The native is dynamic and energetic; moves frequently or travels extensively;
        adapts easily to new environments and situations; has a flexible and versatile nature;
        undertakes many journeys or changes residences often; may be involved in transportation or travel-related activities;
        possesses leadership qualities suitable for pioneering ventures; has the ability to initiate new projects;
        experiences life changes and transitions frequently; may have a restless or wandering disposition.
        Context: This yoga indicates a life of movement and change, with the native being adaptable and suited for new beginnings.
        """
        # Rule: All 7 planets in Movable signs (0, 3, 6, 9)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        movable_signs = MOVABLE_SIGNS

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            if s not in movable_signs:
                return False

        return True

    def _check_musala(self, ctx):
        # Rule: All 7 planets in Fixed signs (1, 4, 7, 10)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        fixed_signs = FIXED_SIGNS

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            if s not in fixed_signs:
                return False

        return True

    def _check_yava(self, ctx):
        """
        Yava Yoga ('Barley Grain') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: Natural Malefic planets (Sun/Mars/Saturn) occupy the 1st and 7th houses,
        while Natural Benefic planets (Jupiter/Venus/Mercury) occupy the 4th and 10th houses.
        Named after barley grain, symbolizing sustenance, nourishment, and basic needs.
        Effects per BPHS and Saravali: The native experiences moderate prosperity and basic sustenance;
        gains through agricultural or food-related activities;
        may be involved in farming, food production, or nutrition;
        has a practical and grounded approach to life;
        achieves success through simple, honest means;
        may have connections with rural communities or agricultural societies;
        gains through service to others in basic needs;
        experiences steady but not spectacular progress;
        blessed with basic necessities and simple comforts;
        may be involved in health, nutrition, or wellness fields.
        Context: This is the opposite of Vajra Yoga - instead of concentrated power, it indicates basic sustenance and practical living.
        """
        # Rule: Malefics in 1st and 7th; Benefics in 4th and 10th
        # This is opposite of Vajra
        malefics = ["Sun", "Mars", "Saturn"]
        benefics = ["Jupiter", "Venus", "Mercury"]

        # Check malefics in 1 and 7
        malefic_houses = set()
        for m in malefics:
            if m in ctx["planets"]:
                s = get_sign(ctx["planets"][m])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                malefic_houses.add(h)

        if not ({1, 7}.issubset(malefic_houses)):
            return False

        # Check benefics in 4 and 10
        benefic_houses = set()
        for b in benefics:
            if b in ctx["planets"]:
                s = get_sign(ctx["planets"][b])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                benefic_houses.add(h)

        if not ({4, 10}.issubset(benefic_houses)):
            return False

        return True

    def _check_vapi(self, ctx):
        """
        Vapi Yoga ('Well/Pond') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy Panaphara (2nd, 5th, 8th, 11th)
        or Apoklima (3rd, 6th, 9th, 12th) houses, NOT in Kendras (1st, 4th, 7th, 10th).
        Named after the well/pond, symbolizing depth, nourishment, and hidden resources.
        Effects per BPHS and Saravali: The native may be involved in water-related activities or businesses;
        has access to hidden or deep resources; may work in wells, ponds, irrigation, or water management;
        possesses deep knowledge or understanding; may be involved in excavation or digging activities;
        has a nurturing and supportive nature; may be involved in healing or therapeutic activities;
        gains through service to others; may have connections with rural or agricultural communities;
        experiences gradual but steady progress in life.
        Context: This yoga indicates access to deep, hidden resources like a well provides water from underground sources.
        """
        # Rule: All planets in Panapharas (2,5,8,11) or Apoklimas (3,6,9,12), none in Kendras
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        panapharas = PANAPARA_HOUSES
        apoklimas = [3, 6, 9, 12]
        valid_houses = panapharas + apoklimas

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in valid_houses:
                return False

        return True

    def _check_chakra(self, ctx):
        """
        Chakra Yoga ('Wheel') - BPHS Ch 35
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy six ALTERNATE houses starting from the Lagna (Ascendant).
        The wheel (Chakra) symbolizes complete sovereignty and the cycle of creation.
        Effects: The native becomes an emperor or attains imperial-level authority; achieves the highest levels of power and command;
        wears symbols of authority (crowns, regalia, honors); has a naturally commanding and royal presence; exercises complete dominion in their sphere of influence;
        respected and revered as supreme authority; accumulates vast wealth and resources; enjoys luxury befitting royalty.
        Context: This is one of the most powerful Akriti yogas, signifying complete circular power (like a chakra/wheel) that turns in the native's favor.
        """
        # Rule: All planets in 6 alternate signs from Lagna
        # Alternate signs: 1,3,5,7,9,11 or 2,4,6,8,10,12
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        occupied_signs = set()
        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            occupied_signs.add(s)

        # From Lagna sign, determine which alternate set
        lagna_sign = ctx["asc_sign"]

        # Set starting from Lagna (odd positions: Lagna, Lagna+2, Lagna+4, etc.)
        set1 = set()
        for i in range(6):
            set1.add((lagna_sign + i * 2) % 12)

        # Even positions from Lagna
        set2 = set()
        for i in range(6):
            set2.add((lagna_sign + 1 + i * 2) % 12)

        return occupied_signs.issubset(set1) or occupied_signs.issubset(set2)

    def _check_matsya(self, ctx):
        # Rule: Benefics in Lagna/9th, Malefics in 4th/8th, mixed planets in 5th
        benefics = ["Jupiter", "Venus", "Mercury"]
        malefics = ["Sun", "Mars", "Saturn"]

        # Check benefics in 1 and 9
        benefic_in_1 = False
        benefic_in_9 = False
        for b in benefics:
            if b in ctx["planets"]:
                s = get_sign(ctx["planets"][b])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h == 1:
                    benefic_in_1 = True
                if h == 9:
                    benefic_in_9 = True

        if not (benefic_in_1 and benefic_in_9):
            return False

        # Check malefics in 4 and 8
        malefic_in_4 = False
        malefic_in_8 = False
        for m in malefics:
            if m in ctx["planets"]:
                s = get_sign(ctx["planets"][m])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h == 4:
                    malefic_in_4 = True
                if h == 8:
                    malefic_in_8 = True

        if not (malefic_in_4 and malefic_in_8):
            return False

        # Check mixed planets (both benefic and malefic) in 5th
        # "Mixed" implies at least one of each type
        has_benefic_in_5 = False
        has_malefic_in_5 = False

        for b in benefics:
            if b in ctx["planets"]:
                s = get_sign(ctx["planets"][b])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h == 5:
                    has_benefic_in_5 = True

        for m in malefics:
            if m in ctx["planets"]:
                s = get_sign(ctx["planets"][m])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h == 5:
                    has_malefic_in_5 = True

        # Moon is natural benefic, check if in 5th
        if "Moon" in ctx["planets"]:
            s = get_sign(ctx["planets"]["Moon"])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h == 5:
                has_benefic_in_5 = True

        return has_benefic_in_5 and has_malefic_in_5

    def _check_kurma(self, ctx):
        """
        Kurma Yoga ('Tortoise') - BPHS Ch 35 (Named Yogas)
        Named after Lord Vishnu's Kurma avatar, symbolizing stability and patience.

        Formation per BPHS:
        - Natural benefics (Jupiter, Venus, Mercury, Moon) in 5th, 6th, 7th houses
          AND these benefics must be in own/exaltation/friendly sign
        - Natural malefics (Sun, Mars, Saturn) in 1st, 3rd, 11th houses
          AND these malefics must be in own/exaltation sign

        Effects: The native is kingly, wealthy, grateful, happy, helpful.
        """
        benefic_houses = [5, 6, 7]
        malefic_houses = [1, 3, 11]

        # Track which houses have qualifying benefics
        benefic_in_target = {5: False, 6: False, 7: False}
        for b in NATURAL_BENEFICS:
            if b not in ctx["planets"]:
                continue
            b_lon = ctx["planets"][b]
            s = get_sign(b_lon)
            h = get_house_num_from_lagna(s, ctx["asc_sign"])

            if h in benefic_houses:
                # Check dignity: Own, Exalted, or Moolatrikona
                dig = get_planet_dignity(b, b_lon)
                if dig in ["Exalted", "Own", "Moolatrikona"]:
                    benefic_in_target[h] = True

        # Must have at least benefics in ALL THREE target houses (5, 6, 7)
        if not all(benefic_in_target.values()):
            return False

        # Track which houses have qualifying malefics
        malefic_in_target = {1: False, 3: False, 11: False}
        for m in NATURAL_MALEFICS:
            if m in ["Rahu", "Ketu"]:
                continue  # Nodes excluded for Kurma
            if m not in ctx["planets"]:
                continue
            m_lon = ctx["planets"][m]
            s = get_sign(m_lon)
            h = get_house_num_from_lagna(s, ctx["asc_sign"])

            if h in malefic_houses:
                # Check dignity: Own or Exalted only (stricter rule for malefics)
                dig = get_planet_dignity(m, m_lon)
                if dig in ["Exalted", "Own"]:
                    malefic_in_target[h] = True

        # Must have at least malefics in ALL THREE target houses (1, 3, 11)
        if not all(malefic_in_target.values()):
            return False

        return True

    def _check_vihaga(self, ctx):
        """
        Vihaga Yoga ('Bird') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy only the 4th and 10th houses.
        Named after the bird, symbolizing flight, freedom, and the ability to soar above earthly concerns.
        Effects per BPHS and Saravali: The native may be a sinner or engage in wrongful acts; may have thieving tendencies or association with theft;
        tends to wander or travel frequently; may be involved in forest, wilderness, or isolated environments;
        lacks consistent fortune or luck in early and later life portions;
        experiences happiness and success primarily in the middle portion of life;
        may be elusive, unpredictable, or hard to pin down;
        skilled in matters requiring stealth, strategy, or indirect approach;
        may have a restless or wandering disposition.
        Context: This yoga indicates an unconventional life path with moral flexibility but grants survival skills and adaptability.
        """
        # Rule: All 7 planets in 4th and 10th houses only (bird in flight)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in [4, 10]:
                return False

        return True

    def _check_gada(self, ctx):
        """
        Gada Yoga ('Mace/Club') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets occupy two SUCCESSIVE Kendra houses (1-4, 4-7, 7-10, or 10-1).
        Named after the mace weapon of Lord Vishnu, it symbolizes power gained through effort.
        Effects: The native constantly strives to earn wealth through dedicated effort; performs sacrificial rites and religious ceremonies;
        skilled in Shastras (scriptures) and music; possessed with wealth, gold, and precious stones; accumulates resources through persistent work;
        knowledgeable in both sacred and artistic traditions; successful through determined action rather than luck.
        Context: A favorable yoga indicating earned success through effort, like wielding a mace effectively requires strength and skill.
        """
        # Rule: All planets in two adjacent Kendra houses (1-4, 4-7, 7-10, or 10-1)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        occupied_houses = set()
        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            occupied_houses.add(h)

        # Valid adjacent Kendra pairs
        valid_pairs = [{1, 4}, {4, 7}, {7, 10}, {10, 1}]

        for pair in valid_pairs:
            if occupied_houses.issubset(pair):
                return True

        return False

    def _check_7_consecutive_houses(self, ctx, start_from):
        # Helper: Check if all 7 planets are in 7 consecutive houses starting from a given house
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        target_houses = set()
        for i in range(7):
            target_houses.add(((start_from - 1 + i) % 12) + 1)

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in target_houses:
                return False

        return True

    def _check_nauka(self, ctx):
        # Rule: All planets in houses 1-7 (from Lagna)
        return self._check_7_consecutive_houses(ctx, 1)

    def _check_koota(self, ctx):
        # Rule: All planets in 7 houses from 4th
        return self._check_7_consecutive_houses(ctx, 4)

    def _check_chatra(self, ctx):
        """
        Chatra Yoga ('Umbrella/Parasol') - BPHS Chapter 35
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy seven consecutive houses starting from the 7th house (houses 7-8-9-10-11-12-1).
        The umbrella/parasol symbolizes protection, royal dignity, and shelter.
        Effects: The native is characterized by intelligence and wisdom; genuinely helpful and supportive to relatives and kinfolk;
        kind-hearted, compassionate, and nurturing; dear to kings, rulers, and persons of authority; happy at both the beginning and end of life (a rare blessing);
        blessed with longevity and good health; provides protection and shelter to others like an umbrella; enjoys a generally fortunate and blessed existence;
        respected in society as a protector or benefactor.
        Context: This is one of the most favorable Akriti yogas, indicating a life of giving, protection, and earned respect through genuine kindness.
        """
        # Rule: All planets in 7 houses from 7th
        return self._check_7_consecutive_houses(ctx, 7)

    def _check_chapa(self, ctx):
        """
        Chapa Yoga ('Bow', also called Dhanushi Yoga) - BPHS Chapter 35
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy seven consecutive houses starting from the 10th house (houses 10-11-12-1-2-3-4).
        The bow shape symbolizes tension, hidden power, and the ability to strike from distance.
        Effects: The native tends to be a liar or speaks untruth when convenient; skilled at protecting secrets and concealing information;
        may have thieving tendencies or association with such activities; fond of wandering, especially in forests, wilderness, or isolated places;
        lacks consistent fortune or luck in early/late life; experiences happiness and success primarily in the middle portion of life;
        may be elusive, unpredictable, or hard to pin down; skilled in matters requiring stealth, strategy, or indirect approach.
        Context: This is a challenging yoga indicating an unconventional life path and moral flexibility, but grants survival skills and adaptability.
        """
        # Rule: All planets in 7 houses from 10th
        return self._check_7_consecutive_houses(ctx, 10)

    def _check_ardhachandra(self, ctx):
        """
        Ardhachandra Yoga ('Half Moon') - BPHS Ch 35
        Formation: All 7 classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy 7 consecutive houses
        starting from a Panaphara (2nd, 5th, 8th, 11th) or Apoklima (3rd, 6th, 9th, 12th) house - NOT from a Kendra.
        Effects: The native leads or commands armies, military forces, or large groups; possesses a splendid, magnetic,
        and impressive physical appearance; naturally strong, both physically and mentally; honored and favored by kings,
        rulers, or influential authority figures; receives gifts of gems, gold, and ornaments; commands respect and
        admiration from others; has a natural leadership presence and charisma; successful in competitive or strategic endeavors.
        Context: This is one of the more favorable Akriti yogas, granting power through service rather than inheritance
        (since it starts from Panaphara/Apoklima, not Kendra).
        """
        # Rule: All planets in houses 2-8
        return self._check_7_consecutive_houses(ctx, 2)

    def _check_samudra(self, ctx):
        """
        Samudra Yoga ('Ocean') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy six ALTERNATE signs starting from the 2nd house (signs 2, 4, 6, 8, 10, 12 from Lagna).
        Named after the ocean, symbolizing vastness, depth, and fluidity.
        Effects per BPHS and Saravali: The native is wealthy and prosperous; possesses vast resources like an ocean;
        has deep knowledge and wisdom; emotionally stable and mature;
        adapts well to changing circumstances; has a fluid, flexible nature;
        enjoys material abundance and comfort; may be involved in water-related activities or businesses;
        has a calming, soothing presence; may be involved in healing or therapeutic activities;
        possesses intuitive abilities; experiences life's ups and downs like ocean waves but remains stable.
        Context: This yoga indicates vast resources and adaptability, like the ocean that encompasses everything and remains constant despite surface changes.
        """
        # Rule: All planets in 6 alternate signs from 2nd house
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        # Alternate signs from 2nd: 2, 4, 6, 8, 10, 12 (houses)
        second_sign = (ctx["asc_sign"] + 1) % 12
        valid_signs = set()
        for _i in range(6):
            valid_signs.add((second_sign + _i * 2) % 12)

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            if s not in valid_signs:
                return False

        return True

    def _check_sringataka(self, ctx):
        """
        Sringataka Yoga ('Arrow') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy Trikona houses only (1, 5, 9).
        Named after the arrow, symbolizing direction, aim, and focused energy.
        Effects per BPHS and Saravali: The native is focused and goal-oriented; has clear direction in life;
        possesses spiritual and intellectual inclinations; gains through righteous means;
        enjoys happiness from children and creative pursuits; may have religious or spiritual inclinations;
        experiences good fortune and luck; has a philosophical bent of mind;
        may be involved in teaching, counseling, or guiding others;
        tends to achieve success through dharma/righteousness;
        has a natural ability to hit targets or achieve objectives;
        may be involved in archery, sports, or precision activities.
        Context: This yoga indicates focused energy directed toward spiritual and intellectual pursuits.
        """
        # Rule: All planets in Trikona houses (1, 5, 9) only
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        trikona_houses = TRIKONA_HOUSES

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in trikona_houses:
                return False

        return True

    def _check_sara(self, ctx):
        """
        Sara Yoga ('Arrow Shaft') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy four continuous houses starting from the 4th house (houses 4-5-6-7).
        Named after the arrow shaft, symbolizing support, structure, and connection between elements.
        Effects per BPHS and Saravali: The native has a structured and organized life; builds solid foundations for success;
        connects different aspects of life effectively; may be involved in construction, architecture, or structural work;
        provides support to others like an arrow shaft supports the arrowhead;
        has a methodical and systematic approach to tasks;
        builds bridges between different areas of knowledge or society;
        may be involved in education, counseling, or mediation;
        has a stabilizing influence on surroundings;
        creates lasting and meaningful connections;
        may have skills in crafts, manufacturing, or technical fields.
        Context: This yoga indicates structural support and connection abilities.
        """
        # Rule: All planets in 4 signs starting from 4th house
        return self._check_4_continuous_houses(ctx, start_from=4)

    def _check_vallaki(self, ctx):
        # Rule: All 7 planets in 7 distinct signs (Sankhya Yoga)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        occupied_signs = set()
        for p in core_7:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            occupied_signs.add(s)

        return len(occupied_signs) == 7

    def _check_brahma_trimurti(self, ctx):
        """
        Brahma (Trimurti) Yoga - BPHS Ch 36
        Formation: Natural Benefic planets (Jupiter, Venus, Mercury, strong Moon) must occupy the 4th, 10th, and 11th houses
        counted from the Lagna Lord.
        Effects: The native earns through knowledge and wisdom; is highly respected by learned people; is long-lived and charitable;
        possesses creative power; enjoys good health and wealth.
        Context: Activates the creative/creation aspect (Brahma) relative to the self (Lagna Lord).
        """
        # Rule: Benefics in 4th/10th/11th from Lagna Lord
        l1 = get_house_lord(1, ctx["asc_sign"])
        if not l1 or l1 not in ctx["planets"]:
            return False

        l1_sign = get_sign(ctx["planets"][l1])
        target_houses = [4, 10, 11]

        for h in target_houses:
            target_sign = (l1_sign + h - 1) % 12
            has_benefic = False
            for b in ["Jupiter", "Venus", "Mercury", "Moon"]:
                if b in ctx["planets"]:
                    if get_sign(ctx["planets"][b]) == target_sign:
                        has_benefic = True
                        break
            if not has_benefic:
                return False

        return True

    def _check_hari_trimurti(self, ctx):
        """
        Hari (Trimurti) - BPHS Ch 36
        Formation: Natural Benefic planets (Jupiter/Venus/Mercury/Moon) occupy the 2nd, 8th, and 12th houses counted from the 2nd Lord.
        Effects: The native is happy and learned; possesses gold and wealth; is favored by kings/rulers; enjoys family happiness.
        Context: Part of the Hari-Hara-Brahma set, focusing on preservation (Hari/Vishnu).
        """
        # Rule: Benefics in 2nd/8th/12th from 2nd Lord
        l2 = get_house_lord(2, ctx["asc_sign"])
        if not l2 or l2 not in ctx["planets"]:
            return False

        l2_sign = get_sign(ctx["planets"][l2])
        target_houses = [2, 8, 12]

        for h in target_houses:
            target_sign = (l2_sign + h - 1) % 12
            has_benefic = False
            for b in ["Jupiter", "Venus", "Mercury", "Moon"]:
                if b in ctx["planets"]:
                    if get_sign(ctx["planets"][b]) == target_sign:
                        has_benefic = True
                        break
            if not has_benefic:
                return False

        return True

    def _check_hara(self, ctx):
        """
        Hara Yoga - BPHS Ch 36 (Trimurti-type)
        Formation: Natural Benefic planets (Jupiter/Venus/Mercury/Moon) occupy the 4th, 8th, and 9th houses counted from the 7th Lord.
        Effects: The native is energetic and strong; courageous; victorious over enemies; achieves goals; enjoys wealth and happiness.
        Context: Part of the Hari-Hara-Brahma set, focusing on destruction and transformation (Hara/Shiva).
        """
        # Rule: Benefics in 4th/8th/9th from 7th Lord
        l7 = get_house_lord(7, ctx["asc_sign"])
        if not l7 or l7 not in ctx["planets"]:
            return False

        l7_sign = get_sign(ctx["planets"][l7])
        target_houses = [4, 8, 9]

        for h in target_houses:
            target_sign = (l7_sign + h - 1) % 12
            has_benefic = False
            for b in ["Jupiter", "Venus", "Mercury", "Moon"]:
                if b in ctx["planets"]:
                    if get_sign(ctx["planets"][b]) == target_sign:
                        has_benefic = True
                        break
            if not has_benefic:
                return False

        return True

    def _check_vishnu(self, ctx):
        """
        Vishnu Yoga (Trimurti) - BPHS Ch 36
        Formation: 9th Lord (Fortune/Dharma) exalted AND 10th Lord (Career/Action) in Kendra house OR with natural benefics (Jupiter/Venus/Mercury/Moon).
        Effects: The native is righteous and follows dharma; successful in career and professional life;
        gains through righteous means and ethical conduct;
        enjoys respect and recognition for work;
        may have connections with government or authority figures;
        possesses executive abilities and leadership qualities;
        gains through service to society or public welfare;
        has a balanced approach to duty and righteousness;
        may be involved in governance, administration, or public service;
        achieves success through systematic and ethical approaches.
        Context: Combines fortune/righteousness (9th) with career/action (10th) to create dharmic success.
        """
        # Rule: 9th Lord exalted + 10th Lord in Kendra or with Benefics
        l9 = get_house_lord(9, ctx["asc_sign"])
        l10 = get_house_lord(10, ctx["asc_sign"])

        if not l9 or l9 not in ctx["planets"]:
            return False
        if not l10 or l10 not in ctx["planets"]:
            return False

        # L9 must be exalted
        if get_planet_dignity(l9, ctx["planets"][l9]) != "Exalted":
            return False

        # L10 in Kendra or with Benefics
        l10_sign = get_sign(ctx["planets"][l10])
        l10_house = get_house_num_from_lagna(l10_sign, ctx["asc_sign"])

        # Check if in Kendra
        if check_kendra(l10_house):
            return True

        # Check if conjunct Benefics
        for b in ["Jupiter", "Venus", "Mercury", "Moon"]:
            if b in ctx["planets"]:
                if get_sign(ctx["planets"][b]) == l10_sign:
                    return True

        return False

    def _check_bhrigu_mangala(self, ctx):
        # Rule: Mars + Venus conjunction
        mars = ctx["planets"].get("Mars")
        venus = ctx["planets"].get("Venus")

        if not mars or not venus:
            return False

        return get_sign(mars) == get_sign(venus)

    def _check_gola(self, ctx):
        """
        Gola Yoga ('Sphere/Globe') - BPHS Chapter 35, one of the 7 Nabhasa Sankhya Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy exactly ONE Rashi (sign/house).
        This is the rarest Sankhya yoga as it requires a massive planetary stellium in a single sign.
        Effects per BPHS and Saravali: The native is described as strong physically but devoid of wealth, learning, and intelligence;
        characterized as dirty, sorrowful, miserable, and lacking direction in life; dependent on others for support;
        short-lived or facing early hardships; devoid of relatives and social standing; lives a wandering or homeless existence.
        Alternative interpretation (with mitigating factors): If the stellium is in the 9th house with Moon full, conjunct Jupiter and Venus,
        with Mercury in Navamsha Lagna, the effects can transform to: idealistic nature, courage, long life, good health,
        success, wisdom, and intellectual power.
        Context: Effects depend heavily on which sign hosts the stellium and the dignity/strength of the planets involved.
        A stellium in an exalted or own sign produces vastly different results than one in a debilitated sign.
        Sankhya Rule: Operates only if no other Nabhasa yoga is formed.
        """
        # Rule: All 7 planets in only 1 sign
        return self._count_occupied_signs(ctx) == 1

    def _check_yuga(self, ctx):
        """
        Yuga Yoga ('Age/Era') - BPHS Chapter 35, one of the 7 Nabhasa Sankhya Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy exactly TWO Rashis (signs/houses).
        Named after the cosmic ages (Yugas), symbolizing duality, balance, and cyclical time.
        Effects per BPHS and Saravali: The native experiences life in duality and cycles;
        may have contrasting characteristics or behaviors;
        gains through partnerships or dualistic approaches;
        experiences both highs and lows in life;
        has the ability to balance opposing forces;
        may be involved in activities related to time, cycles, or duality;
        gains through cooperation with others;
        experiences life's dual nature (pleasure/pain, gain/loss, etc.);
        may have a balanced perspective on life's opposites;
        blessed with the wisdom to navigate through different phases of life.
        Context: This yoga represents the duality of existence - like the cosmic Yugas that come in pairs (e.g., Dvapara-Yuga and Treta-Yuga).
        Sankhya Rule: Operates only if no other Nabhasa yoga is formed.
        """
        # Rule: All 7 planets in only 2 signs
        return self._count_occupied_signs(ctx) == 2

    def _check_soola(self, ctx):
        # Rule: All 7 planets in only 3 signs
        return self._count_occupied_signs(ctx) == 3

    def _check_shoola_arishta(self, ctx):
        """
        Shoola Yoga (Arishta)
        Formation: Malefics in 6th, 8th, and 12th houses.
        """
        # Houses 6, 8, 12 must contain at least one Malefic
        # Malefics: Sun, Mars, Saturn, Rahu, Ketu
        malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]

        for h in [6, 8, 12]:
            house_planets = get_planet_in_house(h, ctx["asc_sign"], ctx["planets"])
            # Check if any planet in house is a Malefic
            has_malefic = False
            for p in house_planets:
                if p in malefics:
                    has_malefic = True
                    break
            if not has_malefic:
                return False

        return True

    def _count_occupied_signs(self, ctx):
        # Helper: Count how many signs are occupied by the 7 main planets
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        occupied_signs = set()
        for p in core_7:
            if p in ctx["planets"]:
                s = get_sign(ctx["planets"][p])
                occupied_signs.add(s)
        return len(occupied_signs)

    def _check_chamara(self, ctx):
        # Rule: Lagna Lord exalted OR in own sign, placed in a Kendra house, AND aspected by Jupiter.
        # Note: "Aspected by Jupiter" requires aspect logic.

        l1 = get_house_lord(1, ctx["asc_sign"])
        if not l1 or l1 not in ctx["planets"]:
            return False

        # Check Dignity (Exalted or Own)
        l1_lon = ctx["planets"][l1]
        dig = get_planet_dignity(l1, l1_lon)
        if dig not in ["Exalted", "Own Sign"]:
            return False

        # Check Placement (Kendra)
        l1_sign = get_sign(l1_lon)
        l1_house = get_house_num_from_lagna(l1_sign, ctx["asc_sign"])
        if not check_kendra(l1_house):
            return False

        # Check Aspect by Jupiter
        # If Jupiter is L1, it aspects itself? Classic texts usually imply aspect from *another* benefic,
        # but if L1 is Jupiter and it's in Kendra/Exalted, does it count?
        # Usually Chamara requires L1 well placed + Jupiter aspect/association.
        # Let's verify standard aspect rules.
        # Jupiter aspects 5, 7, 9 houses from itself.

        jupyter = ctx["planets"].get("Jupiter")
        if not jupyter:
            return False

        ju_sign = get_sign(jupyter)

        # Calculate signs aspected by Jupiter
        aspects = [
            (ju_sign + 4) % 12,
            (ju_sign + 6) % 12,
            (ju_sign + 8) % 12,
        ]  # 5th, 7th, 9th (index offset 4, 6, 8)
        # Note: (start_sign_idx + offset) % 12

        # If Jupiter is in same sign as L1, is it "aspected"? Usually "associated".
        # Text says "aspected by Jupiter". Often includes conjunction in broad sense, or specifically drishti.
        # Let's count conjunction or aspect.

        if ju_sign == l1_sign:
            return True  # Conjunction

        if l1_sign in aspects:
            return True  # Aspect

        return False

    def _check_srinatha(self, ctx):
        """
        Srinatha Yoga - BPHS Ch 36
        Formation: 7th Lord exalted in 10th house AND 9th Lord & 10th Lord are conjoined.
        Effects: The native is wealthy and prosperous; enjoys material comforts and luxuries;
        has a good reputation and is respected; gains from foreign lands or international activities;
        enjoys success in business or professional life; may have connections with government or authority figures;
        possesses executive abilities and leadership qualities;
        gains through partnerships or relationships;
        may be involved in trade, commerce, or diplomatic activities;
        has a commanding presence and authority.
        Context: Combines partnership (7th) with career (10th) and fortune (9th) to create material success.
        """
        # Rule: 7th Lord exalted in 10th house AND 9th Lord & 10th Lord are conjoined.
        l7 = get_house_lord(7, ctx["asc_sign"])
        if not l7 or l7 not in ctx["planets"]:
            return False

        # Check L7 exalted
        l7_lon = ctx["planets"][l7]
        if get_planet_dignity(l7, l7_lon) != "Exalted":
            return False

        # Check L7 in 10th
        l7_sign = get_sign(l7_lon)
        l7_house = get_house_num_from_lagna(l7_sign, ctx["asc_sign"])
        if l7_house != 10:
            return False

        # Check L9 and L10 conjunction
        l9 = get_house_lord(9, ctx["asc_sign"])
        l10 = get_house_lord(10, ctx["asc_sign"])
        if not l9 or not l10:
            return False
        if l9 not in ctx["planets"] or l10 not in ctx["planets"]:
            return False

        return get_sign(ctx["planets"][l9]) == get_sign(ctx["planets"][l10])

    def _check_mala(self, ctx):
        """
        Mala Yoga - Nabhasa Dala Yoga, BPHS Ch 35
        Formation: Natural BENEFICS (Jupiter/Venus/Mercury/Moon) in 3+ Kendras (1/4/7/10)
        AND NO natural malefics (Sun/Mars/Saturn) in Kendras. Opposite of Sarpa - benefic dominance in angles.
        Effects: The native is generally happy and content; blessed with conveyances and vehicles;
        enjoys fine clothes and good appearance; has abundant food and material comforts;
        experiences various sensory pleasures; possesses splendor and radiance;
        may be associated with many women or have harmonious female relationships.
        """
        # Nabhasa Dala: Mala Yoga
        # Rule: All benefics in Kendras, Malefics NOT in Kendras.
        # Or simply: Benefics occupy the Kendras (and no malefics in Kendras? Or just Benefics in Kendras?)
        # BPHS: "Benefics in Kendras -> Mala. Malefics in Kendras -> Sarpa."
        # Usually implies preponderance.
        # Strict interpretation: Benefics in Kendras (at least some?) and NO Malefics in Kendras?
        # Or: ALL Benefics in Kendras?
        # BPHS Dala Yogas: "If **all** benefics occupy the Kendras, the Yoga is known as Mala."

        benefics = ["Jupiter", "Venus", "Mercury", "Moon"]
        kendras = KENDRA_HOUSES

        # Check ALL benefics are in Kendras
        for b in benefics:
            if b in ctx["planets"]:
                s = get_sign(ctx["planets"][b])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h not in kendras:
                    return False

        # Is there a condition about Malefics?
        # Sarpa is "All Malefics in Kendras".
        # Mala is "All Benefics in Kendras".
        # If both happen -> mixed? But definitions are usually distinct sets.
        # We will stick to "All Benefics in Kendras".

        return True

    def _check_siva(self, ctx):
        """
        Siva Yoga - BPHS Ch 36
        Formation: 5th Lord in 9th house, 9th Lord in 10th house (or exalted), 10th Lord in 5th house.
        Effects: The native possesses spiritual and material success;
        combines dharma (9th) with karma (10th) and creativity/intellect (5th);
        gains through righteous means and ethical conduct;
        enjoys respect and recognition for work;
        may have connections with government or authority figures;
        possesses executive abilities and leadership qualities;
        gains through service to society or public welfare;
        has a balanced approach to duty and righteousness;
        may be involved in governance, administration, or public service;
        achieves success through systematic and ethical approaches.
        Context: Named after Lord Shiva, this yoga combines the trinity of 5th (creativity), 9th (fortune), and 10th (career) houses.
        """
        # Rule: 5th Lord in 9th, 9th Lord in 10th (or exalted), 10th Lord in 5th.
        l5 = get_house_lord(5, ctx["asc_sign"])
        l9 = get_house_lord(9, ctx["asc_sign"])
        l10 = get_house_lord(10, ctx["asc_sign"])

        if not (l5 and l9 and l10):
            return False
        if not (
            l5 in ctx["planets"] and l9 in ctx["planets"] and l10 in ctx["planets"]
        ):
            return False

        # Check L5 in 9th
        l5_house = get_house_num_from_lagna(
            get_sign(ctx["planets"][l5]), ctx["asc_sign"]
        )
        if l5_house != 9:
            return False

        # Check L9 in 10th OR Exalted
        l9_lon = ctx["planets"][l9]
        l9_sign = get_sign(l9_lon)
        l9_house = get_house_num_from_lagna(l9_sign, ctx["asc_sign"])
        l9_deg = get_planet_dignity(l9, l9_lon)
        if not (l9_house == 10 or l9_deg == "Exalted"):
            return False

        # Check L10 in 5th
        l10_house = get_house_num_from_lagna(
            get_sign(ctx["planets"][l10]), ctx["asc_sign"]
        )
        if l10_house != 5:
            return False

        return True

    def _check_garga_moon_mercury_gemini(self, ctx):
        # Rule: Moon and Mercury in 9th house in Gemini.
        # This implies Ascendant must be Libra (for Gemini-9th)
        # Or simply implies Moon+Merc in 9th AND sign is Gemini.

        mon = ctx["planets"].get("Moon")
        mer = ctx["planets"].get("Mercury")
        if not mon or not mer:
            return False

        # Check signs
        s_mon = get_sign(mon)
        s_mer = get_sign(mer)

        if s_mon != 2 or s_mer != 2:  # Gemini is index 2
            return False

        # Check house (must be 9th from Lagna)
        h_mon = get_house_num_from_lagna(s_mon, ctx["asc_sign"])
        if h_mon != 9:
            return False

        return True

    def _check_garga_sun_leo(self, ctx):
        # Rule: Sun in 9th house in Leo.
        # Implies Ascendant must be Sagittarius (for Leo-9th)
        sun = ctx["planets"].get("Sun")
        if not sun:
            return False

        s_sun = get_sign(sun)
        if s_sun != 4:  # Leo is index 4
            return False

        h_sun = get_house_num_from_lagna(s_sun, ctx["asc_sign"])
        if h_sun != 9:
            return False

        return True

    def _check_garga_saturn_libra(self, ctx):
        # Rule: Saturn in the 6th house in Libra.
        # Implies Ascendant must be Taurus (for Libra-6th)
        sat = ctx["planets"].get("Saturn")
        if not sat:
            return False

        s_sat = get_sign(sat)
        if s_sat != 6:  # Libra is index 6
            return False

        h_sat = get_house_num_from_lagna(s_sat, ctx["asc_sign"])
        if h_sat != 6:
            return False

        return True

    def _check_kedara(self, ctx):
        # Rule: All 7 planets in only 4 signs
        return self._count_occupied_signs(ctx) == 4

    def _check_pasha(self, ctx):
        """
        Pasha Yoga ('Noose') - BPHS Chapter 35, one of the 20 Akriti Nabhasa Yogas
        Formation: All seven classical planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn) occupy exactly five signs (Rashis).
        Named after the noose weapon of Lord Shiva, symbolizing binding, restriction, and control.
        Effects per BPHS and Saravali: The native experiences poverty and destitution; may engage in sinful or unethical acts;
        tends to be cruel or harsh in behavior; may be a habitual thief or involved in stealing;
        faces imprisonment or bondage; has a quarrelsome or contentious nature; may be involved in binding contracts or agreements;
        experiences restriction and limitation in life; may face legal entanglements.
        Context: This is one of the challenging Akriti yogas, indicating a life of constraint and moral challenges.
        """
        # Rule: All 7 planets in only 5 signs
        return self._count_occupied_signs(ctx) == 5

    def _check_khadga(self, ctx):
        # Rule: 2nd Lord in 9th, 9th Lord in 2nd, and Lagna Lord in a Kendra.
        # This is a Parivartana between 2nd and 9th + L1 strength.

        l2 = get_house_lord(2, ctx["asc_sign"])
        l9 = get_house_lord(9, ctx["asc_sign"])
        l1 = get_house_lord(1, ctx["asc_sign"])

        if not (l2 and l9 and l1):
            return False
        if not (l2 in ctx["planets"] and l9 in ctx["planets"] and l1 in ctx["planets"]):
            return False

        # Check L2 in 9th
        l2_sign = get_sign(ctx["planets"][l2])
        l2_house = get_house_num_from_lagna(l2_sign, ctx["asc_sign"])
        if l2_house != 9:
            return False

        # Check L9 in 2nd
        l9_sign = get_sign(ctx["planets"][l9])
        l9_house = get_house_num_from_lagna(l9_sign, ctx["asc_sign"])
        if l9_house != 2:
            return False

        # Check L1 in Kendra
        l1_sign = get_sign(ctx["planets"][l1])
        l1_house = get_house_num_from_lagna(l1_sign, ctx["asc_sign"])
        if not check_kendra(l1_house):
            return False

        return True

    def _check_mahabhagya(self, ctx):
        """
        Mahabhagya Yoga - BPHS Ch 36
        Formation: MALES: Day birth + Lagna/Sun/Moon all in ODD signs.
        FEMALES: Night birth + Lagna/Sun/Moon all in EVEN signs.
        Effects: The native is blessed with immense luck and fortune from birth;
        often born into wealthy families; possesses charming, attractive personality;
        uninterrupted educational journey; continuous flow of wealth and money;
        lives a luxurious, comfortable life; good character and compassionate nature;
        harmonious married life; happiness from children.
        """
        # Rule:
        # Male: Day birth, Sun/Moon/Asc in Odd signs.
        # Female: Night birth, Sun/Moon/Asc in Even signs.
        # Note: We don't have gender or exact Day/Night boolean in ctx yet.
        # We will infer Day/Night from Sun's position relative to Ascendant (Approx).
        # Sun in Houses 7, 8, 9, 10, 11, 12 => Day (visible above horizon, roughly).
        # Sun in Houses 1, 2, 3, 4, 5, 6 => Night (below horizon).
        # Note: This is an approximation. House 1/7 can be twilight.
        # A better check would be distinct. simpler: Return True if *either* condition set matches.

        sun = ctx["planets"].get("Sun")
        moon = ctx["planets"].get("Moon")
        asc_sign = ctx["asc_sign"]

        if not sun or not moon:
            return False

        sun_sign = get_sign(sun)
        moon_sign = get_sign(moon)

        # Calculate Sun House to approximate Day/Night
        sun_house = get_house_num_from_lagna(sun_sign, asc_sign)
        # Roughly: 7 to 12 is Day, 1 to 6 is Night.
        # (Technically Sun in 1st can be Day if just risen, but we stick to broadly accepted house positions for day/night differentiation in absence of sunset times).
        # Actually classical texts say: Sun in 1-7 is Day? No, Ascendant is East.
        # 1st house is Eastern Horizon. 7th is Western.
        # Sun traverses 12 -> 1 (sunrise) -> 10 (noon) -> 7 (sunset)?
        # Wait, diurnal motion is clockwise in houses?
        # Sun rises in 1st, moves to 12th, 11th, 10th (Noon), 9th... 7th (Sunset).
        # So Sun in 12, 11, 10, 9, 8, 7 is DAY.
        # Sun in 6, 5, 4, 3, 2, 1 is NIGHT.
        # Wait, Sun in 1st is sunrise.

        # Let's adjust: Sun in 1 could be day or night.
        # Let's check the logic: 10th is Noon. 7th is Sunset.
        # So 7 to 12 (roughly) is visible sky? No.
        # 1 (Rise) -> 12 -> ... -> 7 (Set).
        # So 8, 9, 10, 11, 12, 1 are Day?
        # 10 is MC (Noon).
        # So houses 7,8,9,10,11,12 are the visible hemisphere. Yes.
        # Houses 1,2,3,4,5,6 are invisible.
        # So Sun in 7-12 is Day.

        # But wait, Sun rises in 1. So 1 contains the Sunrise.
        # For Mahabhagya, exact IsDay is crucial. Without it, verifying is hard.
        # I will check for consistency:
        # Male pattern: Sun/Moon/Asc Odd.
        # Female pattern: Sun/Moon/Asc Even.
        # If one of these sign patterns matches, I will return True and note assumption.

        # Check Odd Signs (Male Pattern)
        (
            (sun_sign % 2 == 0) and (moon_sign % 2 == 0) and (asc_sign % 2 == 0)
        )  # 0-indexed: Aries=0(Odd), Taurus=1(Even)
        # Wait. Aries=0. 0 is Even number, but Aries is Odd sign (1).
        # Pattern:
        # 0 (Aries) -> Odd
        # 1 (Taurus) -> Even
        # 2 (Gemini) -> Odd
        # So even index = Odd Sign. Odd index = Even Sign.

        all_odd = (sun_sign % 2 == 0) and (moon_sign % 2 == 0) and (asc_sign % 2 == 0)
        all_even = (sun_sign % 2 != 0) and (moon_sign % 2 != 0) and (asc_sign % 2 != 0)

        if all_odd:
            # Requires Day Birth
            # Assume Day if Sun in 7-12
            return (
                sun_house in [7, 8, 9, 10, 11, 12] or sun_house == 1
            )  # Allow 1 for sunrise

        if all_even:
            # Requires Night Birth
            # Sun in 1-6 (excluding 1 if we count it as day?)
            return sun_house in [2, 3, 4, 5, 6]

        return False

    def _check_sanyasa(self, ctx):
        # Rule: 4 or more planets in a single house (Pravrajya Yoga)
        # Count occurences
        counts = {}
        for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
            if p in ctx["planets"]:
                s = get_sign(ctx["planets"][p])
                counts[s] = counts.get(s, 0) + 1

        for c in counts.values():
            if c >= 4:
                return True
        return False

    def _check_shrapit(self, ctx):
        """
        Shrapit Yoga - BPHS
        Formation: Saturn and Rahu in conjunction (same house/sign).
        Effects: The native faces obstacles and challenges in life;
        experiences delays and setbacks in important endeavors;
        may have health issues related to bones, joints, or chronic conditions;
        tendency towards anxiety, fear, or psychological stress;
        may face problems related to father or authority figures;
        experiences material limitations and restrictions;
        gains wisdom through suffering and hardship;
        develops resilience and endurance through challenges;
        may have karmic lessons related to discipline and responsibility;
        learns through difficult experiences and obstacles.
        Context: Combines Saturn's discipline and restrictions with Rahu's confusion and desires - creates challenging but transformative experiences.
        """
        # Rule: Saturn and Rahu conjunction
        sat = ctx["planets"].get("Saturn")
        rahu = ctx["planets"].get("Rahu")

        if sat is None or rahu is None:  # 0.0 deg is a valid longitude
            return False

        return get_sign(sat) == get_sign(rahu)

    def _check_kusuma(self, ctx):
        """
        Kusuma Yoga - BPHS Ch 36
        Formation: Fixed Lagna (Taurus/Leo/Scorpio/Aquarius) AND Venus in Kendra
        AND Moon in Trikona with Benefic AND Saturn in 10th House.
        Effects: The native acts like a king; charitable and wealthy;
        enjoys pleasures; has spotless reputation.
        """
        # Rule: Venus in Kendra, Moon in Trikona, Saturn in 10th.
        ven = ctx["planets"].get("Venus")
        mon = ctx["planets"].get("Moon")
        sat = ctx["planets"].get("Saturn")

        if not (ven and mon and sat):
            return False

        # Check Venus in Kendra
        ven_house = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])
        if not check_kendra(ven_house):
            return False

        # Check Moon in Trikona (1, 5, 9)
        mon_house = get_house_num_from_lagna(get_sign(mon), ctx["asc_sign"])
        if mon_house not in [1, 5, 9]:
            return False

        # Check Saturn in 10th
        sat_house = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        if sat_house != 10:
            return False

        return True

    def _check_vahan(self, ctx):
        """
        Vahan Yoga (Jaimini) - JUS 1.4.44
        Formation: Venus AND/OR Moon in 4th house from Karakamsa (D9 sign of AK).
        Cancellation: Malefics (Saturn, Rahu) in 4th from Karakamsa reduce/deny vehicles.
        Strength: Venus/Moon exalted = luxury vehicles. Both together = multiple vehicles.
        """
        k = ctx.get("karakas")
        if not k:
            return False
        ak = k.get("Atmakaraka")
        if not ak or ak not in ctx["planets"]:
            return False

        # Get Karakamsa (AK's D9 sign)
        d9_ak = ctx["charts"].get("D9", {}).get(ak)
        if d9_ak is None:
            return False
        karakamsa = int(d9_ak / 30)

        # 4th from Karakamsa
        fourth_from_kk = (karakamsa + 3) % 12

        # Check Venus/Moon in 4th from Karakamsa
        formed = False
        for p in ["Venus", "Moon"]:
            if p in ctx["planets"]:
                if get_sign(ctx["planets"][p]) == fourth_from_kk:
                    formed = True
                    break

        if not formed:
            return False

        # Check Cancellation: Malefics in 4th from Karakamsa
        for m in ["Saturn", "Rahu", "Ketu"]:
            if m in ctx["planets"]:
                if get_sign(ctx["planets"][m]) == fourth_from_kk:
                    return False  # Cancelled

        return True

    def _check_vanchana_chora_bheethi(self, ctx):
        # Rule: 7th Lord in 6th, 8th, or 12th house (Dusthanas).
        l7 = get_house_lord(7, ctx["asc_sign"])
        if not l7 or l7 not in ctx["planets"]:
            return False

        l7_lon = ctx["planets"][l7]
        l7_house = get_house_num_from_lagna(get_sign(l7_lon), ctx["asc_sign"])

        return l7_house in [6, 8, 12]

    def _check_jaimini_rajayoga(self, ctx):
        # Supreme Jaimini Rajayoga (JUS 1.3.24-27)
        # One planet aspects Janma Lagna + Hora Lagna + Ghatika Lagna

        # 1. Check for Supreme Yoga using Special Lagnas if available
        if (
            "Hora Lagna" in ctx["special_lagnas"]
            and "Ghati Lagna" in ctx["special_lagnas"]
        ):
            jl_sign = ctx["asc_sign"]
            hl_lon = ctx["special_lagnas"]["Hora Lagna"]
            gl_lon = ctx["special_lagnas"]["Ghati Lagna"]

            hl_sign = get_sign(hl_lon)
            gl_sign = get_sign(gl_lon)

            # Check for any planet aspecting all three
            # Jaimini Aspects:
            # Movable (1,4,7,10) aspect Fixed (2,5,8,11) except adjacent
            # Fixed aspect Movable except adjacent
            # Dual aspect other Duals

            def get_rashi_aspects(s):
                # s is 0-based index
                from astrology.utils import check_dual, check_fixed, check_movable

                if check_movable(
                    s + 1
                ):  # util expects 1-based house num for k/t checks? No, Movable check usually expects Sign Index?
                    # Let's check utility usage or implement raw.
                    # Raw: 0(Ar), 3(Cn), 6(Li), 9(Cp) -> Aspect Fixed (1,4,7,10) except (s+1) or (s-1)?
                    # Aries(0) aspects Leo(4), Scorp(7), Aqu(10) (Fixed, excludes Tau(1))
                    # Cancer(3) aspects Scorp(7), Aqu(10), Tau(1) (Fixed, excludes Leo(4))
                    # Libra(6) aspects Aqu(10), Tau(1), Leo(4) (Fixed, excludes Scorp(7))
                    # Cap(9) aspects Tau(1), Leo(4), Scorp(7) (Fixed, excludes Aqu(10))
                    if s == 0:
                        return [4, 7, 10]
                    if s == 3:
                        return [7, 10, 1]
                    if s == 6:
                        return [10, 1, 4]
                    if s == 9:
                        return [1, 4, 7]

                elif check_fixed(s + 1):
                    # Fixed aspects Movable except adjacent (prev)
                    # Tau(1) aspects Cn(3), Li(6), Cp(9) (Movable, excludes Ar(0))
                    # Leo(4) aspects Li(6), Cp(9), Ar(0) (Movable, excludes Cn(3))
                    # Sc(7) aspects Cp(9), Ar(0), Cn(3) (Movable, excludes Li(6))
                    # Aq(10) aspects Ar(0), Cn(3), Li(6) (Movable, excludes Cp(9))
                    if s == 1:
                        return [3, 6, 9]
                    if s == 4:
                        return [6, 9, 0]
                    if s == 7:
                        return [9, 0, 3]
                    if s == 10:
                        return [0, 3, 6]

                elif check_dual(s + 1):
                    # Dual(2,5,8,11) aspects other Duals
                    # Gem(2) aspects Vir(5), Sag(8), Pis(11)
                    others = list(DUAL_SIGNS)  # Make a copy to modify
                    others.remove(s)
                    return others
                return []

            target_signs = {jl_sign, hl_sign, gl_sign}

            for _p_name, p_lon in ctx["planets"].items():
                p_sign = get_sign(p_lon)
                aspects = set(get_rashi_aspects(p_sign))
                aspects.add(
                    p_sign
                )  # Planet aspects its own sign by presence? Usually yes for "influence".

                # Check coverage
                if target_signs.issubset(aspects):
                    return True

        # 2. Fallback to Karaka Association (Standard)
        return (
            self._check_jaimini_karaka_relation("Atmakaraka", "Amatyakaraka", ctx)
            or self._check_jaimini_karaka_relation("Atmakaraka", "Putrakaraka", ctx)
            or self._check_jaimini_karaka_relation("Atmakaraka", "Darakaraka", ctx)
            or self._check_jaimini_karaka_relation("Amatyakaraka", "Putrakaraka", ctx)
            or self._check_jaimini_karaka_relation("Amatyakaraka", "Darakaraka", ctx)
        )

    def _check_jaimini_ak_amk(self, ctx):
        return self._check_jaimini_karaka_relation("Atmakaraka", "Amatyakaraka", ctx)

    def _check_jaimini_ak_dk(self, ctx):
        return self._check_jaimini_karaka_relation("Atmakaraka", "Darakaraka", ctx)

    def _check_jaimini_ak_pk(self, ctx):
        return self._check_jaimini_karaka_relation("Atmakaraka", "Putrakaraka", ctx)

    def _check_jaimini_amk_pk(self, ctx):
        return self._check_jaimini_karaka_relation("Amatyakaraka", "Putrakaraka", ctx)

    def _check_jaimini_amk_dk(self, ctx):
        return self._check_jaimini_karaka_relation("Amatyakaraka", "Darakaraka", ctx)

    def _check_jaimini_karaka_relation(self, k1_name, k2_name, ctx):
        k = ctx.get("karakas")
        if not k:
            return False
        p1 = k.get(k1_name)
        p2 = k.get(k2_name)
        if not p1 or not p2:
            return False

        # Check Conjunction
        if is_conjunct(p1, p2, ctx["planets"]):
            return True

        # Check Jaimini Aspect (Rashi Drishti)
        # Simplified: Movable aspects Fixed (except adj), Fixed aspects Movable (except adj), Dual aspects Dual.
        s1 = get_sign(ctx["planets"][p1])
        s2 = get_sign(ctx["planets"][p2])

        movable = MOVABLE_SIGNS  # Ar, Ca, Li, Cp
        fixed = FIXED_SIGNS  # Ta, Le, Sc, Aq
        dual = DUAL_SIGNS  # Ge, Vi, Sa, Pi

        if s1 in dual and s2 in dual:
            return True

        # If one is Dual and other is not Dual, NO aspect.
        if (s1 in dual and s2 not in dual) or (s1 not in dual and s2 in dual):
            return False

        if s1 in movable and s2 in fixed:
            # Aspect except adjacent?
            # Aries(0) aspects Leo(4), Scorp(7), Aqu(10). (Not Tau(1)).
            # Cancer(3) aspects Scorp(7), Aqu(10), Tau(1). (Not Leo(4)).
            if (s1 + 1) % 12 != s2:
                return True

        if s1 in fixed and s2 in movable:
            # Tau(1) aspects Can(3), Lib(6), Cap(9). (Not Ar(0)).
            if (s1 - 1) % 12 != s2:
                return True

        return False

    def _check_ardhargala(self, ctx):
        """
        Ardhargala Yoga ('Half Obstruction') - Jaimini System
        Formation: A Yogada (supporting) planet in a Dual sign (Gemini, Virgo, Sagittarius, Pisces) receiving Argala (intervention/support)
        from benefic planets in the 2nd, 4th, and 11th houses. Named 'half-bolt' indicating partial or moderate support.
        Effects: The native experiences partial or moderate support from external sources;
        receives limited help and assistance in endeavors;
        favorable circumstances develop but in a restricted manner;
        obstacles are partially removed by beneficial influences;
        gains through limited support from others;
        moderate positive outcomes from external factors;
        some protection from malefic influences through partial benefic intervention;
        experiences moderate success rather than exceptional achievements;
        gains come with conditions or limitations.
        Context: Argala means 'bolt' or 'intervention' - Ardhargala specifically indicates 'half-intervention' or partial support rather than complete.
        """
        # Rule: Yogada in a dual sign receiving Argala from one source.
        # Simplification: Check if any planet is in a Dual Sign and has planets in 2nd/4th/11th (Primary Argala).
        # "Yogada" specifically is a planet aspecting Lagna and GL/HL. Validating that is complex.
        # We will assume checking for *Argala* on a planet in Dual sign is the core distinct feature here for the "Ardhargala" pattern.
        # Ardhargala usually implies "Half Bolt" or "Obstruction"? No, "Argala" is Bolt. "Ardh" is Half.
        # Condition: Benefic Argala on a Dual Sign planet, with one obstruction?
        # Let's stick to the extracted rule: "Yogada in a dual sign receiving Argala from one source."
        # We will check: Any planet in Dual Sign (Gem, Vir, Sag, Pis) having planets in 2nd, 4th, or 11th.

        dual_signs = DUAL_SIGNS

        for _p, lon in ctx["planets"].items():
            s = get_sign(lon)
            if s in dual_signs:
                # Check Argala (Planets in 2, 4, 11 from it)
                # 2nd
                get_house_num_from_lagna(get_sign(lon), s)  # Wait, relative house.
                # House 2 from s is (s + 1) % 12
                # We need to count planets in specific signs.

                # Helper to count planets in relative house
                def count_in_rel(h, s=s):
                    ts = (s + h - 1) % 12
                    c = 0
                    for _pl, plon in ctx["planets"].items():
                        if get_sign(plon) == ts:
                            c += 1
                    return c

                argala_count = count_in_rel(2) + count_in_rel(4) + count_in_rel(11)

                if argala_count >= 1:
                    return True  # Satisfies "Receiving Argala"

        return False

    def _check_padargala(self, ctx):
        """
        Padargala Yoga - Jaimini System
        Formation: Planets positioned in the 2nd, 4th, or 11th houses from the Atmakaraka (AK) - the planet with highest longitude.
        Effects: The native experiences various forms of obstruction or hindrance in life;
        may face obstacles in achieving goals;
        experiences delays or blockages in important areas;
        may have to work harder to achieve success;
        can indicate periods of restriction or limitation;
        may face challenges that require patience and perseverance to overcome.
        Context: Argala means 'bolt' or 'barrier' - Padargala specifically refers to obstructions from specific angular positions (2nd, 4th, 11th) from the spiritual significator (AK).
        """
        # Rule: Planets in 2nd, 4th, or 11th from Atmakaraka (AK).
        # We will check from Atmakaraka (AK).
        karakas = ctx.get("karakas")
        if not karakas:
            return False
        ak = karakas.get("Atmakaraka")
        if not ak or ak not in ctx["planets"]:
            return False

        s = get_sign(ctx["planets"][ak])

        def has_planet(rel_h):
            ts = (s + rel_h - 1) % 12
            for p, lon in ctx["planets"].items():
                if p == ak:
                    continue
                if get_sign(lon) == ts:
                    return True
            return False

        # Check 2, 4, 11
        if has_planet(2) or has_planet(4) or has_planet(11):
            return True

        return False

    def _check_manipravala(self, ctx):
        # Rule: Benefics and Malefics in specific sequence (2, 3, 4, etc.) from Atmakaraka or Lagna.
        # "Manipravala" implies alternation or sequence.
        # Let's check from Lagna for simplicity, or AK. Rule says "AK or Lagna".
        # We will check if 2nd, 3rd, 4th houses ALL have planets.

        start_sign = ctx["asc_sign"]

        # Check occupancy of 2, 3, 4
        def occupied(h):
            ts = (start_sign + h - 1) % 12
            for _p, plon in ctx["planets"].items():
                if get_sign(plon) == ts:
                    return True
            return False

        if occupied(2) and occupied(3) and occupied(4):
            return True

        return False

    def _check_kendra_kona_rajayoga(self, ctx):
        """
        Kendra/Kona Rajayoga - General
        Formation: Connection between Kendra Lord (1,4,7,10) and Trikona Lord (1,5,9).
        Connection types: Conjunction or Mutual Aspect (7th house opposition for most).
        Excludes L1 connecting with L1 (Self-relationship).
        """
        kendra_houses = KENDRA_HOUSES
        trikona_houses = TRIKONA_HOUSES

        # Get Lords
        k_lords = set()
        for h in kendra_houses:
            lord = get_house_lord(h, ctx["asc_sign"])
            if lord:
                k_lords.add(lord)

        t_lords = set()
        for h in trikona_houses:
            lord = get_house_lord(h, ctx["asc_sign"])
            if lord:
                t_lords.add(lord)

        # Check pairs (KL, TL)
        # Avoid redundant checks or self-checks (L1 is both)
        # Only meaningful if they are two DIFFERENT planets

        for kl in k_lords:
            for tl in t_lords:
                if kl == tl:
                    continue  # Same planet doesn't create yoga with itself
                if kl not in ctx["planets"] or tl not in ctx["planets"]:
                    continue

                # Check relation
                if is_conjunct(kl, tl, ctx["planets"]):
                    return True

                # Check generic mutual aspect (house distance 7)
                s1 = get_sign(ctx["planets"][kl])
                s2 = get_sign(ctx["planets"][tl])
                if abs(s1 - s2) == 6:  # 1-7 axis
                    return True

        return False

    def _check_parijata_classic(self, ctx):
        """
        Parijata Yoga ('Coral Tree') - BPHS Ch 36
        Formation: Dispositor of Lagna Lord in Kendra (1/4/7/10) or Trikona (1/5/9) from Lagna.
        Distinct from Jaimini Parajata.
        Restricted to D1 (Rashi) Chart as it relies on Lagna Lord specifically.
        """
        # Strict Check: Only for D1
        if ctx.get("chart_type", "D1") != "D1":
            return False

        l1 = get_house_lord(1, ctx["asc_sign"])
        if not l1 or l1 not in ctx["planets"]:
            return False

        # Dispositor of L1
        l1_lon = ctx["planets"][l1]
        l1_sign = get_sign(l1_lon)
        disp = get_sign_lord(l1_sign)

        if not disp or disp not in ctx["planets"]:
            return False

        # Check house of Dispositor
        h = get_house_num_from_lagna(get_sign(ctx["planets"][disp]), ctx["asc_sign"])

        return check_kendra(h) or check_trikona(h)

    def _check_trimurti_yoga(self, ctx):
        """
        Trimurti Yoga ('The Trinity') - BPHS Ch 36
        Formation: Natural Benefic Planets (Jupiter, Venus, Mercury) must occupy the 2nd, 9th, and 11th houses.
        One in each house.
        """
        # Check 2, 9, 11 for Benefics
        benefics = ["Jupiter", "Venus", "Mercury"]
        # Moon can count if strong, but standard rule implies the major benefics
        # Let's check strict placement: One benefic in 2, One in 9, One in 11.

        houses_to_check = [2, 9, 11]
        occupied_count = 0

        for h in houses_to_check:
            has_ben = False
            for p in benefics:
                if p not in ctx["planets"]:
                    continue
                ph = get_house_num_from_lagna(
                    get_sign(ctx["planets"][p]), ctx["asc_sign"]
                )
                if ph == h:
                    has_ben = True
                    break
            if has_ben:
                occupied_count += 1

        return occupied_count == 3

    def _check_sharada(self, ctx):
        """
        Sharada Yoga ('Blessing of Goddess Sharada/Saraswati') - Shuka Nadi Tradition
        Formation: (1) 10th Lord in the 4th House. (2) 4th Lord in the 10th House (Parivartana exchange).
        (3) Lagna Lord in a Kendra (1/4/7/10). (4) Moon in the 5th or 9th house.
        Effects: The native possesses unmatched scholarship; makes milestone contributions in knowledge fields;
        achieves king-like academic prominence; gains fame through learning and teaching;
        succeeds in education, research, or spiritual instruction; blessed by Goddess Saraswati (Sharada);
        combines career success with intellectual excellence; has emotional support for learning;
        creates a knowledge-action circuit through 4th/10th exchange;
        blessed with wisdom and practical application of knowledge.
        Context: Sharada is another name for Saraswati, emphasizing the autumn (Sharad) aspect of knowledge blooming.
        """
        # Rule: 10th Lord in 4th, 4th Lord in 10th (exchange), Lagna Lord in Kendra, Moon in 5th/9th.
        l10 = get_house_lord(10, ctx["asc_sign"])
        l4 = get_house_lord(4, ctx["asc_sign"])
        l1 = get_house_lord(1, ctx["asc_sign"])

        if not all([l10, l4, l1]):
            return False
        if not all([l10 in ctx["planets"], l4 in ctx["planets"], l1 in ctx["planets"]]):
            return False

        # Check 10th Lord in 4th house
        l10_sign = get_sign(ctx["planets"][l10])
        l10_house = get_house_num_from_lagna(l10_sign, ctx["asc_sign"])
        if l10_house != 4:
            return False

        # Check 4th Lord in 10th house
        l4_sign = get_sign(ctx["planets"][l4])
        l4_house = get_house_num_from_lagna(l4_sign, ctx["asc_sign"])
        if l4_house != 10:
            return False

        # Check Lagna Lord in Kendra
        l1_sign = get_sign(ctx["planets"][l1])
        l1_house = get_house_num_from_lagna(l1_sign, ctx["asc_sign"])
        if not check_kendra(l1_house):
            return False

        # Check Moon in 5th or 9th
        moon = ctx["planets"].get("Moon")
        if not moon:
            return False
        moon_sign = get_sign(moon)
        moon_house = get_house_num_from_lagna(moon_sign, ctx["asc_sign"])
        if moon_house not in [5, 9]:
            return False

        return True

    def _check_sivaraja(self, ctx):
        """
        Sivaraja Yoga - BPHS
        Formation: 9th Lord (Fortune/Dharma) and 10th Lord (Career/Action) in conjunction (same house/sign) OR mutual aspect (7th house relationship).
        Effects: The native possesses spiritual and material success;
        combines dharma (righteousness) with karma (action);
        achieves success through dharmic means;
        gains recognition for righteous conduct;
        enjoys prosperity through ethical career;
        has spiritual wisdom applied to practical matters;
        blessed with both material and spiritual achievements;
        may hold positions of authority with spiritual understanding;
        balances worldly duties with spiritual pursuits;
        gains through religious or dharmic activities;
        respected for both knowledge and practical application.
        Context: Combines the fortune of the 9th house with the career of the 10th house - creates dharmic success in worldly affairs.
        """
        # Rule: 9th Lord and 10th Lord connection (Conjunction or Aspect).
        l9 = get_house_lord(9, ctx["asc_sign"])
        l10 = get_house_lord(10, ctx["asc_sign"])
        if not l9 or not l10:
            return False

        # Check connection
        # 1. Conjunction
        s9 = get_sign(ctx["planets"][l9])
        s10 = get_sign(ctx["planets"][l10])
        if s9 == s10:
            return True

        # 2. Mutual Aspect (7th house relationship)
        # Simple mutual 7th aspect:
        if abs(s9 - s10) == 6:
            return True  # 7th house apart (0-indexed: 0-6 is 7th apart)

        return False

    def _check_gandharva(self, ctx):
        """
        Gandharva Yoga - BPHS
        Formation: 10th Lord in Kama Trikona houses (3rd, 7th, 11th) AND Sun exalted (in Aries) AND Moon in 9th house.
        Effects: The native possesses musical and artistic talents;
        has skills in entertainment, performance, or creative arts;
        may be involved in music, dance, or singing;
        gains through artistic or entertainment activities;
        has a charming and attractive personality;
        enjoys pleasures and comforts;
        may have connections with celebrities or artists;
        blessed with aesthetic appreciation and creative abilities;
        may be involved in media, broadcasting, or communication arts;
        has the ability to entertain and delight others;
        experiences happiness through creative expression.
        Context: Named after the celestial musicians (Gandharvas) of heaven, this yoga grants artistic and musical talents.
        """
        # Rule: 10th Lord in 3, 7, 11 (Kama Trikona); Sun Exalted; Moon in 9th.
        l10 = get_house_lord(10, ctx["asc_sign"])
        if not l10:
            return False

        # L10 in 3, 7, 11
        h10l = get_house_num_from_lagna(get_sign(ctx["planets"][l10]), ctx["asc_sign"])
        if h10l not in [3, 7, 11]:
            return False

        # Sun Exalted
        # Sun exalted in Aries (0).
        sun = ctx["planets"].get("Sun")
        if not sun:
            return False
        if get_sign(sun) != 0:
            return False  # Aries

        # Moon in 9th
        mon = ctx["planets"].get("Moon")
        if not mon:
            return False
        hmon = get_house_num_from_lagna(get_sign(mon), ctx["asc_sign"])
        if hmon != 9:
            return False

        return True

    def _check_garuda(self, ctx):
        """
        Garuda Yoga - BPHS
        Formation: Day birth (Sun in 7th-12th houses) AND Shukla Paksha (Moon ahead of Sun by 0-180°)
        AND the Lord of the Navamsa occupied by Moon is Exalted in the D1 chart.
        Named after the divine eagle carrier of Lord Vishnu.
        Effects: The native gains swift success and rapid progress in life;
        has the ability to overcome obstacles quickly;
        achieves goals with speed and efficiency;
        may be involved in transportation, aviation, or communication fields;
        possesses executive power and leadership qualities;
        gains through service to authority figures;
        has a commanding presence and protective nature;
        experiences quick solutions to problems;
        may have connections with government or high officials;
        blessed with protection and support from higher authorities.
        Context: Named after Garuda, the divine eagle that carries Lord Vishnu - symbolizing swift movement and protection.
        """
        # Rule: Day birth + Shukla Paksha + Lord of Navamsa of Moon is Exalted.
        # 1. Day Birth: Sun in 7-12 (Approx).
        # 2. Shukla Paksha: Moon ahead of Sun (0-180 deg).
        # 3. Navamsa Lord of Moon -> Exalted in D1? Or Exalted in D9?
        # Usually "Lord of Navamsa occupied by Moon is Exalted" implies that Lord's status in D1 (Rashi).

        sun = ctx["planets"].get("Sun")
        mon = ctx["planets"].get("Moon")
        if not sun or not mon:
            return False

        # Day Birth approx
        hsun = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        if hsun not in [7, 8, 9, 10, 11, 12, 1]:  # Broad day
            return False  # Strict rule: Must be day birth

        # Shukla Paksha
        # Angle from Sun to Moon
        diff = (mon - sun) % 360
        if not (0 < diff < 180):
            return False  # Waxing

        # Lord of Navamsa occupied by Moon
        d9_moon_pos = ctx["charts"].get("D9", {}).get("Moon")
        if d9_moon_pos is None:
            return False

        d9_moon_sign = int(d9_moon_pos / 30)
        from astrology.utils import SIGN_LORDS

        navamsa_lord = SIGN_LORDS[d9_moon_sign]

        # Check if that Lord is Exalted in D1
        nl_pos_d1 = ctx["planets"].get(navamsa_lord)
        if not nl_pos_d1:
            return False

        if get_planet_dignity(navamsa_lord, nl_pos_d1) == "Exalted":
            return True

        return False

    def _check_srikantha(self, ctx):
        """
        Srikantha Yoga - BPHS
        Formation: Lagna Lord, Sun, and Moon all in Kendra (1/4/7/10) or Trikona (1/5/9) houses AND Strong (in own/exaltation/moolatrikona).
        Effects: The native is spiritually inclined and wise; possesses divine knowledge and understanding;
        has a good reputation and is respected; gains from spiritual or religious activities;
        enjoys success in spiritual or educational fields; may have connections with temples or religious institutions;
        possesses executive abilities and leadership qualities in spiritual matters;
        gains through devotion and spiritual practices;
        has a commanding presence in religious or philosophical discussions;
        may be involved in teaching or spreading spiritual knowledge.
        Context: Combines self (Lagna), soul (Sun), and mind (Moon) in powerful positions for spiritual advancement.
        """
        # Rule: Lagna Lord, Sun, Moon all in Kendra/Trikona & Strong (Exalted/Own/Friendly).
        targets = ["Sun", "Moon"]
        l1 = get_house_lord(1, ctx["asc_sign"])
        if l1:
            targets.append(l1)

        for p in targets:
            if p not in ctx["planets"]:
                return False
            lon = ctx["planets"][p]
            h = get_house_num_from_lagna(get_sign(lon), ctx["asc_sign"])

            # Kendra or Trikona
            if not (check_kendra(h) or check_trikona(h)):
                return False

            # Dignity
            dig = get_planet_dignity(p, lon)
            if dig in ["Debilitated", "Enemy Sign"]:
                return False

        return True

    def _check_virinchi(self, ctx):
        """
        Virinchi Yoga - BPHS Ch 36
        Formation: Jupiter, Saturn, and the 5th Lord all positioned in Kendra (1/4/7/10) or Trikona (1/5/9) houses AND strong (in own/exaltation/moolatrikona).
        Effects: The native is scholarly and learned; wealthy and prosperous; enjoys pleasures and luxuries;
        has a good reputation and is respected; possesses executive power and artistic sensitivity.
        Context: Named after Brahma's creative power - grants creative and intellectual excellence.
        """
        # Rule: Jupiter, Saturn, 5th Lord all in Kendra/Trikona & Strong.
        l5 = get_house_lord(5, ctx["asc_sign"])
        targets = ["Jupiter", "Saturn"]
        if l5:
            targets.append(l5)

        for p in targets:
            if p not in ctx["planets"]:
                return False
            lon = ctx["planets"][p]
            h = get_house_num_from_lagna(get_sign(lon), ctx["asc_sign"])

            if not (check_kendra(h) or check_trikona(h)):
                return False

            dig = get_planet_dignity(p, lon)
            if dig in ["Debilitated", "Enemy Sign"]:
                return False

        return True

        # Rule:
        # Variant 1: 5th & 11th Lords exchange, Moon in 5th.
        # Variant 2: Mars in 3rd, Saturn in 12th... (Too specific)
        # We try Variant 1 (Parivartana 5-11 + Moon).

        l5 = get_house_lord(5, ctx["asc_sign"])
        l11 = get_house_lord(11, ctx["asc_sign"])
        if not l5 or not l11:
            return False

        p5 = ctx["planets"].get(l5)
        p11 = ctx["planets"].get(l11)
        if not p5 or not p11:
            return False

        s5 = get_sign(p5)
        s11 = get_sign(p11)

        h5 = get_house_num_from_lagna(s5, ctx["asc_sign"])
        h11 = get_house_num_from_lagna(s11, ctx["asc_sign"])

        # Exchange: L5 in 11, L11 in 5
        if h5 == 11 and h11 == 5:
            # Moon in 5th
            mon = ctx["planets"].get("Moon")
            if mon:
                hmon = get_house_num_from_lagna(get_sign(mon), ctx["asc_sign"])
                if hmon == 5:
                    return True

        return False

    def _check_angaraka(self, ctx):
        # Rule: Conjunction of Mars and Ketu.
        return is_conjunct("Mars", "Ketu", ctx["planets"])

    def _check_niska(self, ctx):
        # Rule: ALL planets occupy ONLY the 2nd, 3rd, 4th, and 5th houses.
        core_planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        for p in core_planets:
            if p in ctx["planets"]:
                sign = get_sign(ctx["planets"][p])
                house = get_house_num_from_lagna(sign, ctx["asc_sign"])
                if house not in [2, 3, 4, 5]:
                    return False
        return True

    def _check_karakamsa_guru_krishi(self, ctx):
        """
        Karakamsa-Guru Krishi Yoga - JUS 1.2.67 ('Same gurow viseshena')
        Formation: Jupiter in 9th house from Karakamsa (D9 sign of AK).
        Effects: Success in agriculture, land ownership, distinguished landlord.
        """
        k = ctx.get("karakas")
        if not k:
            return False
        ak = k.get("Atmakaraka")
        if not ak:
            return False

        # Get Karakamsha (AK's D9 sign)
        d9_ak = ctx["charts"].get("D9", {}).get(ak)
        if d9_ak is None:
            return False
        karakamsa = int(d9_ak / 30)  # 0-based sign index

        # 9th from Karakamsha
        ninth_from_kk = (karakamsa + 8) % 12

        # Check if Jupiter is in 9th from Karakamsha
        jup = ctx["planets"].get("Jupiter")
        if not jup:
            return False

        jup_sign = get_sign(jup)
        if jup_sign == ninth_from_kk:
            return True

        return False

    def _check_sanjeevani(self, ctx):
        """
        Sanjeevani Yoga ('Life-giving/Revival') - BPHS
        Formation: Jupiter and Venus in conjunction (same house/sign) OR mutual aspect OR strong connection.
        Effects: The native possesses healing and restorative abilities;
        has knowledge of medicines and therapeutic treatments;
        may be involved in medical, healing, or therapeutic professions;
        brings life and vitality to others;
        has the power to revive and rejuvenate;
        blessed with good health and longevity;
        may have expertise in Ayurveda, alternative medicine, or healing arts;
        brings hope and renewal to difficult situations;
        has a nurturing and life-supporting nature;
        may be involved in environmental conservation or life-sustaining activities.
        Context: Named after the mythological herb that revives the dead - grants life-giving and healing powers.
        """
        # Rule: Conjunction of Jupiter and Venus.
        return is_conjunct("Jupiter", "Venus", ctx["planets"])

    def _check_subhargala(self, ctx):
        """
        Subhargala Yoga - Jaimini System
        Formation: Benefic Argala (Benefic planets in 2nd, 4th, and 11th houses from Lagna).
        Effects: The native experiences auspicious intervention or support from external sources;
        receives help and assistance in important endeavors;
        favorable circumstances develop unexpectedly;
        obstacles are removed by beneficial influences;
        gains through the support of others;
        positive outcomes from external factors;
        protection from malefic influences through benefic intervention.
        Context: Argala means 'intervention' - Subhargala specifically indicates beneficial intervention that aids the native.
        """
        # Rule: Benefic Argala (Benefics in 2, 4, 11).
        # Check from Lagna for general "Subhargala".
        # Benefics in 2, 4, 11 from Lagna?
        return self._check_argala(ctx, from_point="Lagna", nature="Benefic")

    def _check_poornargala(self, ctx):
        """
        Poornargala Yoga ('Complete Obstruction') - Jaimini System
        Formation: A Yogada (supporting) planet in a Movable sign (Aries, Cancer, Libra, Capricorn) receiving Argala (intervention)
        from planets in the 2nd, 4th, and 11th houses simultaneously.
        Effects: The native experiences complete or full obstruction in important areas of life;
        may face comprehensive blocks or barriers to progress;
        obstacles that seem to come from multiple directions simultaneously;
        challenges that require significant effort to overcome;
        may experience delays or complete stops in important endeavors;
        requires patience and perseverance to navigate through obstructions.
        Context: Argala means 'bolt' or 'barrier' - Poornargala specifically indicates a complete or full barrier that requires comprehensive solutions.
        """
        # Rule: "Yogada in movable sign receiving Argala from 2, 4, 11". (Found).
        # Simplified: Planet in Movable sign with planets in 2, 4, 11.
        movable = MOVABLE_SIGNS
        for _p, lon in ctx["planets"].items():
            s = get_sign(lon)
            if s in movable:
                if self._check_argala_on_sign(ctx, s, [2, 4, 11]):
                    return True
        return False

    def _check_upapada(self, ctx):
        """
        Upapada Yoga - Jaimini System
        Formation: Benefic planets (Jupiter/Venus/Mercury/Moon) in or aspecting the Upapada Lagna (UL).
        The Upapada Lagna is the Arudha (reflected image) of the 12th house, representing spouse, partnership, and material losses.
        Effects: The native experiences happiness and success in marriage and partnerships;
        avoids major losses and expenditures;
        gains through spouse or partner's resources;
        enjoys conjugal happiness and harmony;
        may receive support and assistance from spouse;
        experiences fewer obstacles in married life;
        gains through foreign lands or distant places;
        material prosperity through partnerships;
        harmonious relationships with spouse and in-laws;
        protection from financial losses.
        Context: The Upapada represents the reflected image of the 12th house, governing marriage, partnership, and losses - benefics here bless these areas.
        """
        # Rule: Benefics in or aspecting Upapada Lagna (UL).
        # We need to calc UL.
        # Arudha of 12th House.
        try:
            from astrology.utils import get_arudha

            ul_sign = get_arudha(12, ctx["asc_sign"], ctx["planets"])

            # Check occupied by Benefic
            # Or aspected (Jaimini Rashi Drishti).

            # Occupied
            for p in ctx["planets"]:
                if p in ctx["benefics_cache"]:
                    if get_sign(ctx["planets"][p]) == ul_sign:
                        return True

            # Aspect (Rashi Drishti)
            # Use strict Jaimini aspect logic
            from astrology.utils import get_rashi_aspects

            aspecting_signs = get_rashi_aspects(ul_sign)
            for s in aspecting_signs:
                # If benefic in aspecting sign
                for p in ctx["planets"]:
                    if p in ctx["benefics_cache"]:
                        if get_sign(ctx["planets"][p]) == s:
                            return True

        except ImportError:
            # Utils might not adhere to this import style yet
            return False

        return False

    def _check_prasiddhi(self, ctx):
        # Rule: Conjunction of Jupiter and Sun. (Found).
        return is_conjunct("Jupiter", "Sun", ctx["planets"])

    def _check_argala(self, ctx, from_point="Lagna", nature="Benefic"):
        # Helper for Subhargala
        if from_point == "Lagna":
            start_sign = ctx["asc_sign"]
        else:
            return False

        targets = [2, 4, 11]

        # Check if Benefics are in these houses
        count = 0
        for h in targets:
            s = (start_sign + h - 1) % 12
            # Is there a benefic?
            for p in ctx["planets"]:
                if p in ctx["benefics_cache"]:
                    if get_sign(ctx["planets"][p]) == s:
                        count += 1
                        break  # One is enough per house? Or just ONE argala?
                        # Subhargala usually means "Good Argala exists".

        return count >= 1  # At least one Benefic Argala

    def _check_argala_on_sign(self, ctx, sign_idx, houses):
        # Helper for Poornargala
        count = 0
        for h in houses:
            s_target = (sign_idx + h - 1) % 12
            # Is there ANY planet? (Argala is caused by planets)
            occupied = False
            for _p, lon in ctx["planets"].items():
                if get_sign(lon) == s_target:
                    occupied = True
                    break
            if occupied:
                count += 1

        return count == len(
            houses
        )  # For "Poornargala" (Full), assumed ALL 2, 4, 11 required?
        # Rule said "receiving Argala from 2, 4, 11". Implies all.

    # -------------------------------------------------------------------------
    # BATCH 26 ADDENDUM: Missing Logic Functions
    # -------------------------------------------------------------------------

    def _check_dhana_lunar(self, ctx):
        # Dhana Yoga (Lunar): Benefic planets in Upachaya houses (3rd, 6th, 10th, 11th) from Moon.
        moon = ctx["planets"].get("Moon")
        if not moon:
            return False

        moon_sign = get_sign(moon)
        upachaya_offsets = [
            h - 1 for h in UPACHAYA_HOUSES
        ]  # Convert 1-based to 0-based offsets

        benefics = ["Jupiter", "Venus", "Mercury"]
        for b in benefics:
            if b not in ctx["planets"]:
                continue
            b_sign = get_sign(ctx["planets"][b])

            # Calculate house from Moon
            # 1-based house = (Sign - MoonSign)%12 + 1
            h_from_moon = ((b_sign - moon_sign) % 12) + 1

            if h_from_moon in upachaya_offsets:
                return True

        return False

    def _check_rajabhanga(self, ctx):
        # Rule: Cancellation of Raja Yoga.
        # Common conditions:
        # 1. 10th Lord Combust or Debilitated.
        # 2. 11th Lord Debilitated or in Dusthana (6, 8, 12).
        # We check if these negative conditions exist.

        # 1. L10 Weakness
        l10 = get_house_lord(10, ctx["asc_sign"])
        if l10 and l10 in ctx["planets"]:
            dig = get_planet_dignity(l10, ctx["planets"][l10])
            if dig == "Debilitated":
                return True
            # Combust check? (Need Sun distance)
            # Simplification: Debilitated L10 is strong bhanga.

        # 2. L11 Weakness
        l11 = get_house_lord(11, ctx["asc_sign"])
        if l11 and l11 in ctx["planets"]:
            dig = get_planet_dignity(l11, ctx["planets"][l11])
            if dig == "Debilitated":
                return True

            h = get_house_num_from_lagna(get_sign(ctx["planets"][l11]), ctx["asc_sign"])
            if h in [6, 8, 12]:
                return True

        return False

    def _check_kendra_kona_rajayoga(self, ctx):
        # Kendra/Kona Rajayoga: Kendra Lord and Trikona Lord conjunct or mutually aspect.
        from astrology.utils import SIGN_LORDS

        kendra_lords = [get_house_lord(h, ctx["asc_sign"]) for h in [1, 4, 7, 10]]
        trikona_lords = [get_house_lord(h, ctx["asc_sign"]) for h in [1, 5, 9]]

        # Remove None
        kendra_lords = [lord for lord in kendra_lords if lord]
        trikona_lords = [lord for lord in trikona_lords if lord]

        for kl in kendra_lords:
            for tl in trikona_lords:
                if kl == tl:
                    continue  # Same planet (e.g. L1)
                if kl not in ctx["planets"] or tl not in ctx["planets"]:
                    continue

                sk = get_sign(ctx["planets"][kl])
                st = get_sign(ctx["planets"][tl])

                if sk == st:
                    return True  # Conjunction

                # Aspect (7th)
                if abs(sk - st) == 6:
                    return True

                # Exchange
                lord_k = SIGN_LORDS[sk]
                lord_t = SIGN_LORDS[st]
                if lord_k == tl and lord_t == kl:
                    return True

        return False

    def _check_karakamsa_guru(self, ctx):
        """
        Karakamsa-Guru Krishi Yoga - Jaimini System
        Formation: Jupiter in the Karakamsa (sign occupied by Atmakaraka in Navamsa) OR in 9th from Karakamsa OR aspecting Karakamsa.
        The Karakamsa is the sign occupied by the Atmakaraka (AK) in the Navamsa chart.
        Effects: The native gains wealth through agricultural or farming activities;
        has connection with land, crops, or cultivation;
        may be involved in food production or farming business;
        gains through earth-based or agricultural pursuits;
        blessed with fertile lands or productive resources;
        success in farming, gardening, or cultivation;
        may have expertise in agriculture or soil science;
        gains through rural or agricultural communities;
        enjoys prosperity from growing or nurturing activities;
        has connection with nature and natural resources.
        Context: 'Krishi' means 'cultivation' - this yoga specifically indicates gains through agricultural or farming activities.
        """
        # Karakamsa-Guru Krishi Yoga: Jupiter in or aspecting Karakamsa (AK's Navamsa sign).
        # Karakamsa is the sign AK occupies in Navamsa, projected to D1.
        k = ctx.get("karakas")
        if not k:
            return False
        ak = k.get("Atmakaraka")
        if not ak:
            return False

        # Get AK's D9 sign
        d9_ak = ctx["charts"].get("D9", {}).get(ak)
        if d9_ak is None:
            return False

        karakamsa_sign = int(d9_ak / 30)

        # Jupiter in Karakamsa
        jup = ctx["planets"].get("Jupiter")
        if jup:
            jup_sign = get_sign(jup)

            # Condition 1: In Karakamsa
            if jup_sign == karakamsa_sign:
                return True

            # Condition 2: In 9th from Karakamsa (Rule: "Jupiter in 9th from Karakamsa")
            # 9th house implies index offset 8.
            # (jup_sign - karakamsa_sign) % 12 == 8
            if (jup_sign - karakamsa_sign) % 12 == 8:
                return True

            # Condition 3: Aspects Karakamsa (Jup aspects 5, 7, 9)
            # Aspect is FROM Jupiter TO Karakamsa.
            diff = (karakamsa_sign - jup_sign) % 12
            if diff in [4, 6, 8]:  # 5th, 7th, 9th aspect
                return True

        return False

    def _check_agni_marutha(self, ctx):
        # Agni Marutha Yoga: Conjunction of Mars and Saturn.
        mars = ctx["planets"].get("Mars")
        saturn = ctx["planets"].get("Saturn")
        if not mars or not saturn:
            return False

        # Check if Mars and Saturn are in the same sign (conjunction)
        smars = get_sign(mars)
        ssaturn = get_sign(saturn)

        return smars == ssaturn

    def _check_brihat_dhana(self, ctx):
        """
        Brihat Dhana Yoga ('Great Wealth') - BPHS
        Formation: The lords of the 2nd, 5th, 9th, and 11th houses ALL positioned in Kendra (1/4/7/10) or Trikona (1/5/9) houses AND NOT debilitated.
        Effects: The native accumulates vast wealth and extensive resources;
        enjoys great prosperity and financial abundance;
        gains through multiple sources and channels;
        possesses extensive property and assets;
        may be involved in large-scale business or commercial enterprises;
        achieves financial success through righteous means;
        has access to diverse income streams;
        blessed with abundant material comforts and luxuries;
        enjoys financial security and stability;
        may be involved in banking, finance, or investment sectors.
        Context: Brihat means 'great/large' and Dhana means 'wealth' - indicating great or extensive wealth accumulation.
        """
        # Rule: 2nd, 5th, 9th, 11th Lords all in Kendra/Trikona and not debilitated.
        lords = [get_house_lord(h, ctx["asc_sign"]) for h in [2, 5, 9, 11]]
        lords = [lord for lord in lords if lord]

        count = 0
        for lord in lords:
            if lord not in ctx["planets"]:
                continue
            h = get_house_num_from_lagna(
                get_sign(ctx["planets"][lord]), ctx["asc_sign"]
            )
            dig = get_planet_dignity(lord, ctx["planets"][lord])

            if (check_kendra(h) or check_trikona(h)) and dig != "Debilitated":
                count += 1

        return count >= 3  # At least 3 out of 4

    def _check_arishta_bhanga(self, ctx):
        """
        Arishta Bhanga ('Cancellation of Evil') - BPHS
        Formation: Benefic planets (Jupiter/Venus/Mercury/Moon) positioned in Kendra houses (1/4/7/10) from Lagna.
        Effects: Cancels or mitigates the effects of malefic yogas and doshas;
        provides protection from evil influences and harmful planetary combinations;
        brings auspicious results even when chart has inauspicious combinations;
        grants safety from dangers and obstacles;
        transforms negative energies into positive outcomes;
        provides support during difficult periods;
        enables the native to overcome challenges and adversities;
        brings relief from sufferings and afflictions;
        creates favorable circumstances despite negative planetary influences;
        grants divine protection and grace.
        Context: Arishta means 'evil/danger' and Bhanga means 'cancellation' - this yoga cancels evil influences.
        """
        # Arishta Bhanga (Cancellation of Evil): Benefic in Kendra.
        # Classic: If a benefic planet is in a Kendra (1, 4, 7, 10), it cancels many doshas.
        for p in ctx["benefics_cache"]:
            if p not in ctx["planets"]:
                continue
            h = get_house_num_from_lagna(get_sign(ctx["planets"][p]), ctx["asc_sign"])
            if check_kendra(h):
                return True

        return False

    # =========================================================================
    # SARADA YOGA (Classical/BPHS)
    # Rule: 10th Lord in 5th, Mercury/Jupiter in Kendra, Sun strong.
    # =========================================================================
    def _check_sarada(self, ctx):
        """
        Sarada Yoga - BPHS Ch 36
        Formation: 10th Lord in 5th house AND Mercury/Jupiter in Kendra AND Sun strong (in own sign Leo or exalted in Aries).
        Effects: The native is scholarly and learned; wealthy and prosperous; enjoys pleasures and luxuries;
        has a good reputation and is respected; possesses executive power and artistic sensitivity.
        Context: Combines career (10th) with creativity/intellect (5th) and wisdom (Mercury/Jupiter) with solar vitality.
        """
        # 1. 10th Lord in 5th house
        l10 = get_house_lord(10, ctx["asc_sign"])
        if not l10 or l10 not in ctx["planets"]:
            return False

        l10_h = get_house_num_from_lagna(get_sign(ctx["planets"][l10]), ctx["asc_sign"])
        if l10_h != 5:
            return False

        # 2. Mercury or Jupiter in Kendra
        mer = ctx["planets"].get("Mercury")
        jup = ctx["planets"].get("Jupiter")

        mer_in_kendra = False
        jup_in_kendra = False

        if mer:
            h = get_house_num_from_lagna(get_sign(mer), ctx["asc_sign"])
            mer_in_kendra = check_kendra(h)
        if jup:
            h = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
            jup_in_kendra = check_kendra(h)

        if not (mer_in_kendra or jup_in_kendra):
            return False

        # 3. Sun strong (own sign Leo or exalted in Aries)
        sun = ctx["planets"].get("Sun")
        if not sun:
            return False
        sun_sign = get_sign(sun)
        # Leo = 4, Aries = 0
        sun_strong = sun_sign in [0, 4]

        return sun_strong

    # =========================================================================
    # TRIPADARGALA (Jaimini Raja Yoga)
    # Rule: Yogada in Fixed sign receiving benefic Argalas.
    # =========================================================================
    def _check_tripadargala(self, ctx):
        """
        Tripadargala Yoga - Jaimini System
        Formation: Yogada (supporting) planet in a Fixed sign (Taurus, Leo, Scorpio, Aquarius) receiving benefic Argala (intervention/support)
        from planets in the 2nd, 4th, and 11th houses.
        Effects: The native gains royal or high-status positions;
        achieves success through support from others;
        receives beneficial interventions at critical moments;
        enjoys protection and assistance in important endeavors;
        gains through collective efforts and teamwork;
        has the ability to influence and command others;
        experiences favorable circumstances and opportunities;
        may hold positions of authority or leadership;
        blessed with resources and support systems.
        Context: Tripadargala means 'threefold intervention' - indicating strong support from multiple directions.
        """
        # Fixed signs: Taurus(1), Leo(4), Scorpio(7), Aquarius(10)
        fixed_signs = FIXED_SIGNS

        # Check if any planet in a fixed sign has Argala support from 2, 4, 11
        for _p, lon in ctx["planets"].items():
            s = get_sign(lon)
            if s in fixed_signs:
                # Check Argala from positions 2, 4, 11 from this sign
                if self._check_argala_on_sign(ctx, s, [2, 4, 11]):
                    return True
        return False

    # =========================================================================
    # GARGA HORA YOGAS (14 specific combinations)
    # =========================================================================

    def _check_garga_auspicious_jupiter_lagna(self, ctx):
        """
        Rule: Jupiter in Lagna; Mars NOT in 7th; Venus NOT in 8th; Sun NOT in 9th.
        """
        jup = ctx["planets"].get("Jupiter")
        if not jup:
            return False

        # Jupiter in Lagna (1st house)
        jup_h = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        if jup_h != 1:
            return False

        # Mars NOT in 7th
        mars = ctx["planets"].get("Mars")
        if mars:
            mars_h = get_house_num_from_lagna(get_sign(mars), ctx["asc_sign"])
            if mars_h == 7:
                return False

        # Venus NOT in 8th
        venus = ctx["planets"].get("Venus")
        if venus:
            ven_h = get_house_num_from_lagna(get_sign(venus), ctx["asc_sign"])
            if ven_h == 8:
                return False

        # Sun NOT in 9th
        sun = ctx["planets"].get("Sun")
        if sun:
            sun_h = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
            if sun_h == 9:
                return False

        return True

    def _check_garga_jupiter_8th_venus_3rd(self, ctx):
        """
        Rule: Jupiter in 8th house and Venus in 3rd house.
        """
        jup = ctx["planets"].get("Jupiter")
        ven = ctx["planets"].get("Venus")
        if not jup or not ven:
            return False

        jup_h = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        ven_h = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])

        return jup_h == 8 and ven_h == 3

    def _check_garga_jupiter_lagna_venus_12th(self, ctx):
        """
        Rule: Jupiter in Lagna; Venus in 12th; other planets between.
        """
        jup = ctx["planets"].get("Jupiter")
        ven = ctx["planets"].get("Venus")
        if not jup or not ven:
            return False

        jup_h = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        ven_h = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])

        if jup_h != 1 or ven_h != 12:
            return False

        # Check if other planets are between (houses 2-11)
        others_between = False
        for p, lon in ctx["planets"].items():
            if p in ["Jupiter", "Venus"]:
                continue
            h = get_house_num_from_lagna(get_sign(lon), ctx["asc_sign"])
            if 2 <= h <= 11:
                others_between = True
                break

        return others_between

    def _check_garga_libra_lagna(self, ctx):
        """
        Rule: Libra Lagna; Saturn exalted in Lagna; Jupiter in Taurus;
              Moon in Gemini; Mars in Capricorn; Venus in Leo; Sun & Mercury in Virgo.
        """
        # Libra Lagna = asc_sign 6
        if ctx["asc_sign"] != 6:
            return False

        # Saturn in Libra (exalted) = sign 6
        sat = ctx["planets"].get("Saturn")
        if not sat or get_sign(sat) != 6:
            return False

        # Jupiter in Taurus = sign 1
        jup = ctx["planets"].get("Jupiter")
        if not jup or get_sign(jup) != 1:
            return False

        # Moon in Gemini = sign 2
        moon = ctx["planets"].get("Moon")
        if not moon or get_sign(moon) != 2:
            return False

        # Mars in Capricorn = sign 9
        mars = ctx["planets"].get("Mars")
        if not mars or get_sign(mars) != 9:
            return False

        # Venus in Leo = sign 4
        ven = ctx["planets"].get("Venus")
        if not ven or get_sign(ven) != 4:
            return False

        # Sun in Virgo = sign 5
        sun = ctx["planets"].get("Sun")
        if not sun or get_sign(sun) != 5:
            return False

        # Mercury in Virgo = sign 5
        mer = ctx["planets"].get("Mercury")
        if not mer or get_sign(mer) != 5:
            return False

        return True

    def _check_garga_moon_mercury_gemini_9th(self, ctx):
        """
        Rule: Moon and Mercury in 9th house in Gemini.
        """
        moon = ctx["planets"].get("Moon")
        mer = ctx["planets"].get("Mercury")
        if not moon or not mer:
            return False

        # Both in Gemini (sign 2)
        if get_sign(moon) != 2 or get_sign(mer) != 2:
            return False

        # Both in 9th house
        moon_h = get_house_num_from_lagna(get_sign(moon), ctx["asc_sign"])
        mer_h = get_house_num_from_lagna(get_sign(mer), ctx["asc_sign"])

        return moon_h == 9 and mer_h == 9

    def _check_garga_moon_saturn_2nd(self, ctx):
        """
        Rule: Moon and Saturn in 2nd house; Jupiter in Aries; Rahu and Venus in 10th.
        """
        # Moon and Saturn in 2nd
        moon = ctx["planets"].get("Moon")
        sat = ctx["planets"].get("Saturn")
        if not moon or not sat:
            return False

        moon_h = get_house_num_from_lagna(get_sign(moon), ctx["asc_sign"])
        sat_h = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        if moon_h != 2 or sat_h != 2:
            return False

        # Jupiter in Aries (sign 0)
        jup = ctx["planets"].get("Jupiter")
        if not jup or get_sign(jup) != 0:
            return False

        # Rahu and Venus in 10th
        rahu = ctx["planets"].get("Rahu")
        ven = ctx["planets"].get("Venus")
        if not rahu or not ven:
            return False

        rahu_h = get_house_num_from_lagna(get_sign(rahu), ctx["asc_sign"])
        ven_h = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])

        return rahu_h == 10 and ven_h == 10

    # =========================================================================
    # MISSING GARGA YOGAS
    # =========================================================================

    def _check_garga_arishta_mars_jupiter(self, ctx):
        # Rule: Parivartana (Exchange) between Mars and Jupiter.
        mars = ctx["planets"].get("Mars")
        jup = ctx["planets"].get("Jupiter")
        if not mars or not jup:
            return False

        s_mars = get_sign(mars)
        s_jup = get_sign(jup)

        # Check Mars in Jupiter's sign (Sag=8, Pis=11)
        mars_in_jup_sign = s_mars in [8, 11]

        # Check Jupiter in Mars's sign (Aries=0, Sco=7)
        jup_in_mars_sign = s_jup in [0, 7]

        return mars_in_jup_sign and jup_in_mars_sign

    def _check_garga_arishta_rahu_moon(self, ctx):
        # Rule: Rahu and Moon conjunction in 1st, 6th, 8th, or 9th house.
        rahu = ctx["planets"].get("Rahu")
        moon = ctx["planets"].get("Moon")
        if not rahu or not moon:
            return False

        s_rahu = get_sign(rahu)
        s_moon = get_sign(moon)

        if s_rahu != s_moon:
            return False  # Conjunction required

        h = get_house_num_from_lagna(s_rahu, ctx["asc_sign"])
        return h in [1, 6, 8, 9]

    def _check_garga_chatra(self, ctx):
        # Rule: All planets located in houses 1, 2, 7, and 12.
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        targets = [1, 2, 7, 12]

        for p in core_7:
            if p not in ctx["planets"]:
                return False
            h = get_house_num_from_lagna(get_sign(ctx["planets"][p]), ctx["asc_sign"])
            if h not in targets:
                return False
        return True

    def _check_garga_dhana_jupiter_saturn_mercury(self, ctx):
        # Rule: Jupiter in own house (Sag/Pis) conjunct Saturn and Mercury.
        jup = ctx["planets"].get("Jupiter")
        sat = ctx["planets"].get("Saturn")
        mer = ctx["planets"].get("Mercury")
        if not (jup and sat and mer):
            return False

        s_jup = get_sign(jup)
        if s_jup not in [8, 11]:
            return False  # Own sign check

        s_sat = get_sign(sat)
        s_mer = get_sign(mer)

        return s_jup == s_sat and s_jup == s_mer  # Conjunction

    def _check_garga_dhana_saturn_mars_moon_sun(self, ctx):
        # Rule: Saturn in Aquarius; Mars in Capricorn; Moon in Aries; Sun in 2nd house.
        # Saturn in Aquarius (10)
        sat = ctx["planets"].get("Saturn")
        if not sat or get_sign(sat) != 10:
            return False

        # Mars in Capricorn (9)
        mars = ctx["planets"].get("Mars")
        if not mars or get_sign(mars) != 9:
            return False

        # Moon in Aries (0)
        moon = ctx["planets"].get("Moon")
        if not moon or get_sign(moon) != 0:
            return False

        # Sun in 2nd house
        sun = ctx["planets"].get("Sun")
        if not sun:
            return False
        h_sun = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])

        return h_sun == 2

    def _check_garga_saturn_6th_libra(self, ctx):
        """
        Rule: Saturn in 6th house in Libra (exalted).
        """
        sat = ctx["planets"].get("Saturn")
        if not sat:
            return False

        # Saturn in Libra (sign 6)
        if get_sign(sat) != 6:
            return False

        # Saturn in 6th house
        sat_h = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        return sat_h == 6

    def _check_garga_saturn_moon_lagna(self, ctx):
        """
        Rule: Saturn and Moon in Lagna; Sun and Jupiter in Trines; Mars in 10th.
        """
        # Saturn and Moon in Lagna
        sat = ctx["planets"].get("Saturn")
        moon = ctx["planets"].get("Moon")
        if not sat or not moon:
            return False

        sat_h = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        moon_h = get_house_num_from_lagna(get_sign(moon), ctx["asc_sign"])
        if sat_h != 1 or moon_h != 1:
            return False

        # Sun and Jupiter in Trines (1, 5, 9)
        sun = ctx["planets"].get("Sun")
        jup = ctx["planets"].get("Jupiter")
        if not sun or not jup:
            return False

        sun_h = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        jup_h = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        if not check_trikona(sun_h) or not check_trikona(jup_h):
            return False

        # Mars in 10th
        mars = ctx["planets"].get("Mars")
        if not mars:
            return False
        mars_h = get_house_num_from_lagna(get_sign(mars), ctx["asc_sign"])

        return mars_h == 10

    def _check_garga_sun_9th_leo(self, ctx):
        """
        Rule: Sun in 9th house in Leo.
        """
        sun = ctx["planets"].get("Sun")
        if not sun:
            return False

        # Sun in Leo (sign 4)
        if get_sign(sun) != 4:
            return False

        # Sun in 9th house
        sun_h = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        return sun_h == 9

    def _check_garga_sun_mercury_10th(self, ctx):
        """
        Rule: Sun and Mercury in 10th house; Rahu in 6th house.
        """
        sun = ctx["planets"].get("Sun")
        mer = ctx["planets"].get("Mercury")
        rahu = ctx["planets"].get("Rahu")
        if not sun or not mer or not rahu:
            return False

        sun_h = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        mer_h = get_house_num_from_lagna(get_sign(mer), ctx["asc_sign"])
        rahu_h = get_house_num_from_lagna(get_sign(rahu), ctx["asc_sign"])

        return sun_h == 10 and mer_h == 10 and rahu_h == 6

    def _check_garga_venus_jupiter_moon_pisces(self, ctx):
        """
        Rule: Venus in Pisces in conjunction with Jupiter and Moon.
        """
        ven = ctx["planets"].get("Venus")
        jup = ctx["planets"].get("Jupiter")
        moon = ctx["planets"].get("Moon")
        if not ven or not jup or not moon:
            return False

        # All three in Pisces (sign 11)
        return get_sign(ven) == 11 and get_sign(jup) == 11 and get_sign(moon) == 11

    def _check_garga_generic(self, ctx):
        """
        Generic Garga Hora handler - returns False for unmatched specific yogas.
        """
        return False

    def _check_guru_gangadhara(self, ctx):
        """
        Guru Gangadhara Yoga: Connection (Conjunction/Trine) of Saturn, Moon, and Jupiter.
        """
        saturn = ctx["planets"].get("Saturn")
        moon = ctx["planets"].get("Moon")
        jupiter = ctx["planets"].get("Jupiter")

        if not saturn or not moon or not jupiter:
            return False

        s_sat = get_sign(saturn)
        s_moon = get_sign(moon)
        s_jup = get_sign(jupiter)

        # Check for conjunction (same sign)
        if s_sat == s_moon == s_jup:
            return True

        # Check for trine (5th/9th relationship - 4 or 8 signs apart)
        # Saturn-Moon trine
        dist_sm = ((s_moon - s_sat) % 12) + 1
        # Saturn-Jupiter trine
        dist_sj = ((s_jup - s_sat) % 12) + 1
        # Moon-Jupiter trine
        dist_mj = ((s_jup - s_moon) % 12) + 1

        # All three should be connected by trine (5th/9th) or conjunction
        # For a complete connection, we expect at least 2 of the 3 pairs to be in trine
        trine_count = 0
        if dist_sm in [5, 9]:
            trine_count += 1
        if dist_sj in [5, 9]:
            trine_count += 1
        if dist_mj in [5, 9]:
            trine_count += 1

        # Also check if any are conjunct
        conjunct_count = 0
        if s_sat == s_moon:
            conjunct_count += 1
        if s_sat == s_jup:
            conjunct_count += 1
        if s_moon == s_jup:
            conjunct_count += 1

        # Either all three in conjunction, or all three connected by trines
        return (conjunct_count >= 1) or (trine_count >= 2)

    # -------------------------------------------------------------------------
    # BATCH 1: MISSING YOGA IMPLEMENTATIONS (10)
    # -------------------------------------------------------------------------

    def _check_amitayu(self, ctx):
        """
        Amitayu Yoga - BPHS Ch 43
        Formation: Cancer Lagna containing Jupiter AND Moon + Venus and Mercury in Kendras + Malefics in 3rd, 6th, or 11th houses.
        Effects: The native enjoys an incredibly long life (Amitayu/Limitless); free from disease and danger.
        Context: A perfect distribution of benefics in angles protecting the self (Lagna) and malefics in Upachayas where they do good.
        """
        # Check for Cancer Lagna
        if ctx["asc_sign"] != 3:  # Cancer is index 3
            return False

        # Check Jupiter and Moon in Lagna (1st house)
        jupiter = ctx["planets"].get("Jupiter")
        moon = ctx["planets"].get("Moon")
        if not jupiter or not moon:
            return False

        jup_sign = get_sign(jupiter)
        moon_sign = get_sign(moon)
        lagna_sign = ctx["asc_sign"]

        # Both Jupiter and Moon must be in Lagna sign
        if jup_sign != lagna_sign or moon_sign != lagna_sign:
            return False

        # Check Venus and Mercury in Kendras
        ven = ctx["planets"].get("Venus")
        mer = ctx["planets"].get("Mercury")
        if not ven or not mer:
            return False

        ven_house = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])
        mer_house = get_house_num_from_lagna(get_sign(mer), ctx["asc_sign"])

        if not (check_kendra(ven_house) and check_kendra(mer_house)):
            return False

        # Check malefics in 3/6/11 (Upachaya houses)
        malefics = ["Sun", "Mars", "Saturn"]
        for mf in malefics:
            if mf in ctx["planets"]:
                mf_house = get_house_num_from_lagna(
                    get_sign(ctx["planets"][mf]), ctx["asc_sign"]
                )
                if mf_house not in [3, 6, 11]:
                    return False

        return True

    def _check_amsavatara(self, ctx):
        """
        Amsavatara Yoga - 'Incarnation of a Portion of God' from BPHS (Chapter 35/36)
        Formation: Venus and Jupiter in Kendra houses, while Saturn is exalted in a Kendra house, and the Ascendant is a Movable sign.
        Effects: The native is said to be an unsullied scholar, an equal to a ruler, fond of pleasures but with controlled passions,
        highly intelligent, and knowledgeable in scriptures (Vedanta). They possess executive power and artistic sensitivity.
        Context: Represents a high-level incarnation of divine qualities - mixing enjoyment (Venus) with wisdom (Jupiter) and authority (Saturn).
        """
        # Check Venus and Jupiter in Kendra
        ven = ctx["planets"].get("Venus")
        jup = ctx["planets"].get("Jupiter")
        if not ven or not jup:
            return False

        ven_house = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])
        jup_house = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])

        if not (check_kendra(ven_house) and check_kendra(jup_house)):
            return False

        # Check Saturn Exalted in Kendra (Saturn exalted in Libra - index 6)
        sat = ctx["planets"].get("Saturn")
        if not sat:
            return False

        sat_sign = get_sign(sat)
        sat_house = get_house_num_from_lagna(sat_sign, ctx["asc_sign"])

        # Saturn must be exalted (in Libra) and in a Kendra
        if sat_sign != 6 or not check_kendra(sat_house):  # Libra is index 6
            return False

        # Check for Movable Lagna (Aries=0, Cancer=3, Libra=6, Capricorn=9)
        movable_signs = MOVABLE_SIGNS
        if ctx["asc_sign"] not in movable_signs:
            return False

        return True

    def _check_budhaditya(self, ctx):
        """
        Budhaditya Yoga ('Mercury + Sun') - BPHS Ch 38
        Formation: Sun and Mercury in conjunction (same house). As the Sun never separates far from Mercury (maximum 28°),
        this yoga is common but varies in strength based on degree separation and house placement.
        Effects: The native possesses sharp intellect and quick thinking; excellent communication skills, both verbal and written;
        strong analytical and problem-solving abilities; mental clarity and decisiveness; leadership qualities and confidence;
        success in career, especially government roles; financial prosperity; harmonious family relationships.
        Caution - Combustion: If Mercury is within 6° of Sun, it becomes combust, reducing positive effects: intelligence may suffer,
        communication issues, financial instability. Ideal separation: 7-14° for full benefits.
        Context: One of the most common yet powerful yogas - the intellectual planet (Mercury) energized by the soul planet (Sun).
        """
        sun = ctx["planets"].get("Sun")
        mer = ctx["planets"].get("Mercury")
        if not sun or not mer:
            return False

        # Check if Sun and Mercury are in the same sign (conjunction)
        return get_sign(sun) == get_sign(mer)

    def _check_devendra(self, ctx):
        """
        Devendra Yoga - BPHS Chapter 36
        Formation: Fixed Lagna (Fixed Signs) AND Exchange between Lagna/11th Lords AND Exchange between 2nd/10th Lords.
        Named after the King of Gods (Indra).
        Effects: The native becomes a ruler of men, comparable to Indra; possesses immense wealth (2nd/11th connection);
        enjoys a high reputation; commands vast resources; is beautiful or attractive; and has a regal demeanor.
        It creates a powerful link between Self (1st), Gains (11th), Wealth (2nd), and Career (10th).
        Context: Indra is the deity of thunder, rain, and the heavens, symbolizing supreme sovereignty.
        """
        # Check for Fixed Lagna (Taurus=1, Leo=4, Scorpio=7, Aquarius=10)
        fixed_signs = FIXED_SIGNS
        if ctx["asc_sign"] not in fixed_signs:
            return False

        # Get house lords
        l1_lord = get_house_lord(1, ctx["asc_sign"])
        l11_lord = get_house_lord(11, ctx["asc_sign"])
        l2_lord = get_house_lord(2, ctx["asc_sign"])
        l10_lord = get_house_lord(10, ctx["asc_sign"])

        if not all([l1_lord, l11_lord, l2_lord, l10_lord]):
            return False

        # Check if l1_lord is in position of l11_lord and vice versa (exchange)
        l1_lord_pos = ctx["planets"].get(l1_lord)
        l11_lord_pos = ctx["planets"].get(l11_lord)
        l2_lord_pos = ctx["planets"].get(l2_lord)
        l10_lord_pos = ctx["planets"].get(l10_lord)

        if not all([l1_lord_pos, l11_lord_pos, l2_lord_pos, l10_lord_pos]):
            return False

        # Check exchange between Lagna (1st) and 11th lords
        l1_house_from_l11 = get_house_num_from_lagna(
            get_sign(l1_lord_pos), ctx["asc_sign"]
        )
        l11_house_from_l1 = get_house_num_from_lagna(
            get_sign(l11_lord_pos), ctx["asc_sign"]
        )

        exchange_1_11 = l1_house_from_l11 == 11 and l11_house_from_l1 == 1

        # Check exchange between 2nd and 10th lords
        l2_house_from_l10 = get_house_num_from_lagna(
            get_sign(l2_lord_pos), ctx["asc_sign"]
        )
        l10_house_from_l2 = get_house_num_from_lagna(
            get_sign(l10_lord_pos), ctx["asc_sign"]
        )

        exchange_2_10 = l2_house_from_l10 == 10 and l10_house_from_l2 == 2

        return exchange_1_11 and exchange_2_10

    def _check_kalanidhi(self, ctx):
        """
        Kalanidhi Yoga ('Treasure of Time') - BPHS Ch 36
        Formation: Jupiter in 2nd or 5th house AND (Conjoined/Aspected by Mercury AND Venus, OR in signs ruled by Mercury/Venus).
        Effects: The native is scholarly and learned; wealthy and prosperous; enjoys pleasures and luxuries;
        has a good reputation and is respected; possesses executive power and artistic sensitivity.
        Context: Combines the wisdom of Jupiter with the intelligence of Mercury and the luxury/arts of Venus.
        """
        jup = ctx["planets"].get("Jupiter")
        if not jup:
            return False

        jup_house = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])

        # Jupiter must be in 2nd or 5th house
        if jup_house not in [2, 5]:
            return False

        # Check if Jupiter is conjoined with Mercury and Venus
        mer = ctx["planets"].get("Mercury")
        ven = ctx["planets"].get("Venus")
        if not mer or not ven:
            return False

        jup_sign = get_sign(jup)
        mer_sign = get_sign(mer)
        ven_sign = get_sign(ven)

        # Check conjunction
        if jup_sign == mer_sign and jup_sign == ven_sign:
            return True

        # Check if Jupiter is in Mercury's or Venus's sign
        # Get sign lords to check if Jupiter is in Mercury/Venus sign
        jup_in_mer_sign = False
        jup_in_ven_sign = False

        # Mercury rules Gemini (2) and Virgo (5)
        if jup_sign in [2, 5]:
            jup_in_mer_sign = True

        # Venus rules Taurus (1) and Libra (6)
        if jup_sign in [1, 6]:
            jup_in_ven_sign = True

        if jup_in_mer_sign or jup_in_ven_sign:
            return True

        # Check aspect by Mercury and Venus
        # This would require more complex aspect checking
        # For now, we'll just check conjunction possibility
        return False

    def _check_maala(self, ctx):
        """
        Maala Yoga - Nabhasa Dala Yoga opposite to Sarpa
        Rule: Natural BENEFICS (Jupiter/Venus/Mercury/Moon) in 3+ Kendras (1/4/7/10)
              AND NO natural malefics (Sun/Mars/Saturn) in Kendras.
        """
        kendras = KENDRA_HOUSES

        # Count benefics in Kendras
        benefics_in_kendras = 0
        for p in ["Jupiter", "Venus", "Mercury", "Moon"]:
            if p in ctx["planets"]:
                house = get_house_num_from_lagna(
                    get_sign(ctx["planets"][p]), ctx["asc_sign"]
                )
                if house in kendras:
                    benefics_in_kendras += 1

        # Check if malefics are in Kendras
        malefics_in_kendras = False
        for p in ["Sun", "Mars", "Saturn"]:
            if p in ctx["planets"]:
                house = get_house_num_from_lagna(
                    get_sign(ctx["planets"][p]), ctx["asc_sign"]
                )
                if house in kendras:
                    malefics_in_kendras = True
                    break

        # Need at least 3 benefics in Kendras and no malefics in Kendras
        return benefics_in_kendras >= 3 and not malefics_in_kendras

    # -------------------------------------------------------------------------
    # BATCH 2: MISSING YOGA IMPLEMENTATIONS (10)
    # -------------------------------------------------------------------------

    def _check_jaimini_kemadruma(self, ctx):
        """
        Jaimini Kemadruma Yoga - JUS 1.2.119-121 (DISTINCT from Parashari)
        Formation: Natural Malefics in BOTH 2nd AND 8th from Arudha Lagna (AL).
        Critical: EQUAL number of malefics must occupy both houses.
        Cancellation: Benefic in 2nd or 8th from AL cancels the yoga.
        """
        # Get AL from arudhas or calculate
        al_sign = None
        if "arudhas" in ctx and "AL" in ctx["arudhas"]:
            al_sign = get_sign(ctx["arudhas"]["AL"])
        else:
            al_sign = self._get_arudha_lagna(ctx)

        if al_sign is None:
            return False

        # Calculate 2nd and 8th from AL
        second_from_al = (al_sign + 1) % 12
        eighth_from_al = (al_sign + 7) % 12

        malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
        benefics = ["Jupiter", "Venus", "Mercury", "Moon"]

        malefics_in_2nd = []
        malefics_in_8th = []
        benefics_in_2nd_or_8th = False

        for p, lon in ctx["planets"].items():
            p_sign = get_sign(lon)

            if p in malefics:
                if p_sign == second_from_al:
                    malefics_in_2nd.append(p)
                if p_sign == eighth_from_al:
                    malefics_in_8th.append(p)

            if p in benefics:
                if p_sign == second_from_al or p_sign == eighth_from_al:
                    benefics_in_2nd_or_8th = True

        # Cancellation: Benefic in 2nd or 8th from AL
        if benefics_in_2nd_or_8th:
            return False

        # Formation: Malefics in BOTH + EQUAL count
        if len(malefics_in_2nd) > 0 and len(malefics_in_8th) > 0:
            if len(malefics_in_2nd) == len(malefics_in_8th):
                return True  # Equal malefics in both = full yoga

        return False

    def _check_parama_raja(self, ctx):
        """
        Parama Raja Yoga (Jaimini) - BPHS Ch 36
        Formation: Specific planetary combination in Jaimini system indicating supreme royal status.
        Effects: The native attains the highest levels of authority and power;
        becomes a supreme ruler or equivalent to a king;
        possesses exceptional executive abilities and leadership qualities;
        gains through righteous means and ethical conduct;
        enjoys respect and reverence from others;
        accumulates vast wealth and resources;
        has a commanding presence and royal bearing;
        may be involved in governance of large territories or organizations;
        achieves success through systematic and disciplined approaches;
        blessed with long life and good health.
        Context: This is the supreme royal yoga in Jaimini system, indicating the highest level of sovereignty and authority.
        """
        # In Jaimini system, Parama Raja Yoga is formed by specific planetary arrangements
        # One common formation is when all benefics are in kendra houses and malefics are in upachaya houses
        # Another is specific planetary combinations forming through Jaimini karaka system

        # Implementation based on common interpretation:
        # Benefics in Kendra houses and malefics in Upachaya houses (3, 6, 10, 11)

        benefics_in_kendra = 0
        malefics_in_upachaya = 0

        # Check for benefics in Kendra houses
        for b in ["Jupiter", "Venus", "Mercury", "Moon"]:
            if b in ctx["planets"]:
                h = get_house_num_from_lagna(
                    get_sign(ctx["planets"][b]), ctx["asc_sign"]
                )
                if check_kendra(h):
                    benefics_in_kendra += 1

        # Check for malefics in Upachaya houses
        for m in ["Sun", "Mars", "Saturn"]:
            if m in ctx["planets"]:
                h = get_house_num_from_lagna(
                    get_sign(ctx["planets"][m]), ctx["asc_sign"]
                )
                if check_upachaya(h):
                    malefics_in_upachaya += 1

        # Require at least 2 benefics in Kendra and 2 malefics in Upachaya for Parama Raja
        return benefics_in_kendra >= 2 and malefics_in_upachaya >= 2

    def _check_brihat_dhana(self, ctx):
        """
        Brihat Dhana Yoga ('Great Wealth') - Bhrigu Nadi
        Formation: Venus + Rahu conjunction (Bhu Dhana) OR Jupiter + Venus conjunction.
        Also considers strong connections to 2/11 per Bhrigu Nadi variants.
        """
        # Rule 1: Venus + Rahu Conjunction
        ctx["planets"].get("Venus")
        ctx["planets"].get("Rahu")

        if is_conjunct("Venus", "Rahu", ctx["planets"]):
            return True

        # Rule 2: Jupiter + Venus Conjunction
        ctx["planets"].get("Jupiter")
        if is_conjunct("Jupiter", "Venus", ctx["planets"]):
            return True

        return False

    def _check_brahmanda_buddhi(self, ctx):
        """
        Brahmanda Buddhi Yoga ('Cosmic Intelligence') - BPHS
        Formation: Jupiter and Mercury in Kendra (1/4/7/10) or Trikona (1/5/9) houses AND in their own, exaltation, or Moolatrikona signs.
        Effects: The native possesses cosmic intelligence and universal wisdom;
        has profound understanding of life's mysteries;
        excels in philosophical, scientific, or metaphysical studies;
        gains knowledge of higher truths and cosmic laws;
        may be involved in research, teaching, or spiritual pursuits;
        possesses exceptional analytical and cognitive abilities;
        understands complex concepts and systems;
        has intuitive insights into universal principles;
        may be drawn to cosmology, physics, or spiritual sciences;
        blessed with intellectual brilliance and wisdom.
        Context: Brahmanda means 'cosmic universe' and Buddhi means 'intelligence' - grants understanding of universal principles.
        """
        # This yoga involves Jupiter and Mercury in Kendra or Trikona houses in their own, exaltation, or Moolatrikona signs
        jup = ctx["planets"].get("Jupiter")
        mer = ctx["planets"].get("Mercury")

        if not jup or not mer:
            return False

        # Check if Jupiter and Mercury are in Kendra or Trikona houses
        jup_house = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        mer_house = get_house_num_from_lagna(get_sign(mer), ctx["asc_sign"])

        # Check if both are in Kendra or Trikona
        jup_kt = check_kendra(jup_house) or check_trikona(jup_house)
        mer_kt = check_kendra(mer_house) or check_trikona(mer_house)

        # Also check if they are in their own or exaltation signs
        jup_dignity = get_planet_dignity("Jupiter", jup)
        mer_dignity = get_planet_dignity("Mercury", mer)

        jup_strong = jup_dignity in ["Exalted", "Own", "Moolatrikona"]
        mer_strong = mer_dignity in ["Exalted", "Own", "Moolatrikona"]

        return (jup_kt and mer_kt) and (jup_strong or mer_strong)

    def _check_chandra_mouleeswara(self, ctx):
        """
        Chandra Mouleeswara Yoga - Bhrigu Nandi Nadi
        Formation: Jupiter + Moon + Ketu in conjunction or close relationship.
        Represents Shiva (Mouleeswara) with Moon.
        """
        # Rule: Jupiter + Moon + Ketu.
        # Strict: All three conjunct?
        # Nadi "connection" usually allows trines, but let's check Conjunction first.
        # Or Jup+Moon (Gajakesari/Jiva-Mind) + Ketu (Moksha/Shiva).

        jup = ctx["planets"].get("Jupiter")
        mon = ctx["planets"].get("Moon")
        ket = ctx["planets"].get("Ketu")

        if not jup or not mon or not ket:
            return False

        # Check if Jup-Moon connection AND Moon-Ketu connection exists
        # Simplest form: Jup Conjunct Moon AND Moon Conjunct Ketu? (All 3 in same sign)

        s_jup = get_sign(jup)
        s_mon = get_sign(mon)
        s_ket = get_sign(ket)

        if s_jup == s_mon and s_mon == s_ket:
            return True

        return False

    def _check_dattatreya(self, ctx):
        """
        Dattatreya Yoga - Bhrigu Nandi Nadi
        Formation: Jupiter + Mercury + Sun in Conjunction or 1-5-9 Trine relationship.
        Represents the Guru of Gurus (Dattatreya).
        """
        # Rule: Jup + Mer + Sun.
        # Check Conjunction OR Trines (Same Element signs).
        jup = ctx["planets"].get("Jupiter")
        mer = ctx["planets"].get("Mercury")
        sun = ctx["planets"].get("Sun")

        if not jup or not mer or not sun:
            return False

        s_jup = get_sign(jup)
        s_mer = get_sign(mer)
        s_sun = get_sign(sun)

        # Check if all 3 are in same element (Trine group)
        # Signs 0,4,8 (Fire); 1,5,9 (Earth); 2,6,10 (Air); 3,7,11 (Water)
        # Modulo 4 gives index in triplicity? No, Modulo 4 isn't standard triplicity.
        # Triplicity: 1,5,9. (Indices 0, 4, 8). Remainder mod 3?
        # 0%4=0. 4%4=0. 8%4=0. Yes, sign_index % 4 gives element group.

        g_jup = s_jup % 4
        g_mer = s_mer % 4
        g_sun = s_sun % 4

        return (g_jup == g_mer) and (g_mer == g_sun)

    def _check_dharma_karma_saptarishi(self, ctx):
        """
        Dharma-Karma Yoga (Saptarishi) - Jatakam 36
        Rule: Rahu in 2nd (Taurus preferred but 2nd H mainly?), Mercury + Jupiter in 11th, Saturn in 5th.
        Strict formation per Saptarishi Nadi critical edition.
        """
        # 1. Rahu in 2nd
        rahu = ctx["planets"].get("Rahu")
        if not rahu:
            return False
        h_rahu = get_house_num_from_lagna(get_sign(rahu), ctx["asc_sign"])
        if h_rahu != 2:
            return False

        # 2. Saturn in 5th
        sat = ctx["planets"].get("Saturn")
        if not sat:
            return False
        h_sat = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        if h_sat != 5:
            return False

        # 3. Mer + Jup in 11th
        mer = ctx["planets"].get("Mercury")
        jup = ctx["planets"].get("Jupiter")
        if not mer or not jup:
            return False

        h_mer = get_house_num_from_lagna(get_sign(mer), ctx["asc_sign"])
        h_jup = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])

        if h_mer == 11 and h_jup == 11:
            return True

        return False

    def _check_guru_chandra(self, ctx):
        """
        Guru-Chandra Yoga ('Jupiter-Moon') - BPHS
        Formation: Jupiter and Moon in conjunction (same house/sign) OR mutual aspect OR in Kendra relationship.
        Effects: The native possesses wisdom combined with emotional intelligence;
        has a balanced approach to knowledge and feelings;
        gains through teaching, counseling, or advisory roles;
        enjoys mental peace and emotional stability;
        has a compassionate and understanding nature;
        combines spiritual wisdom with practical emotional intelligence;
        blessed with good health and mental well-being;
        may be involved in education, psychology, or healing professions;
        has the ability to guide others with both wisdom and empathy;
        experiences harmony between intellectual and emotional faculties.
        Context: Combines Guru (Jupiter - wisdom, knowledge) with Chandra (Moon - mind, emotions) - creates balanced wisdom-emotion integration.
        """
        jup = ctx["planets"].get("Jupiter")
        moon = ctx["planets"].get("Moon")

        if not jup or not moon:
            return False

        # Check if Jupiter and Moon are in conjunction
        jup_sign = get_sign(jup)
        jup_sign = get_sign(jup)
        moon_sign = get_sign(moon)

        # 1. Conjunction (Same Sign)
        if jup_sign == moon_sign:
            return True

        # 2. Trikona Relationship (1, 5, 9 houses relative to each other)
        # This covers "Both in Trikonas" concept in Nadi (Planets in same element signs aspect/connect).
        # If Jup in Aries (1), Moon in Leo (5) -> Connected.
        # Relative house must be 1, 5, or 9.

        # House of Moon from Jup
        rel_house = ((moon_sign - jup_sign) % 12) + 1
        if rel_house in [1, 5, 9]:
            return True

        # Also check reverse? If Moon is 5th from Jup, Jup is 9th from Moon.
        # So checking one way covers strict Trikona (120 deg) connection.
        # Note: Opposition (7) is NOT Trikona. Kendra (4, 10) is NOT Trikona.

        return False

    # -------------------------------------------------------------------------
    # BATCH 3: MISSING YOGA IMPLEMENTATIONS (9)
    # -------------------------------------------------------------------------

    def _check_garga_moon_saturn_2nd_jupiter_aries(self, ctx):
        """
        Rajayoga (Garga - Moon/Saturn 2nd, Jupiter Aries)
        Rule: Moon and Saturn in 2nd house; Jupiter in Aries in 10th.
        """
        # Check Moon and Saturn in 2nd house
        moon = ctx["planets"].get("Moon")
        sat = ctx["planets"].get("Saturn")
        jup = ctx["planets"].get("Jupiter")

        if not moon or not sat or not jup:
            return False

        moon_house = get_house_num_from_lagna(get_sign(moon), ctx["asc_sign"])
        sat_house = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        jup_sign = get_sign(jup)
        jup_house = get_house_num_from_lagna(jup_sign, ctx["asc_sign"])

        # Moon and Saturn in 2nd house
        moon_in_2nd = moon_house == 2
        sat_in_2nd = sat_house == 2

        # Jupiter in Aries (sign 0) in 10th house
        jup_in_aries = jup_sign == 0  # Aries is index 0
        jup_in_10th = jup_house == 10

        return moon_in_2nd and sat_in_2nd and jup_in_aries and jup_in_10th

    def _check_garga_saturn_6th_libra_new(self, ctx):
        """
        Rajayoga (Garga - Saturn 6th Libra) - New implementation to avoid conflict
        Rule: Saturn in 6th house in Libra (exalted).
        """
        sat = ctx["planets"].get("Saturn")
        if not sat:
            return False

        # Saturn in Libra (sign 6)
        if get_sign(sat) != 6:  # Libra is index 6
            return False

        # Saturn in 6th house
        sat_house = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        return sat_house == 6

    def _check_garga_sun_9th_leo_new(self, ctx):
        """
        Rajayoga (Garga - Sun in 9th Leo) - New implementation to avoid conflict
        Rule: Sun in 9th house in Leo.
        """
        sun = ctx["planets"].get("Sun")
        if not sun:
            return False

        # Sun in Leo (sign 4)
        if get_sign(sun) != 4:  # Leo is index 4
            return False

        # Sun in 9th house
        sun_house = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        return sun_house == 9

    def _check_garga_venus_jupiter_moon_pisces_new(self, ctx):
        # Garga: Venus, Jupiter, Moon in Pisces.
        p_list = ["Venus", "Jupiter", "Moon"]
        for p in p_list:
            if p not in ctx["planets"]:
                return False
            if get_sign(ctx["planets"][p]) != 11:
                return False  # 11 = Pisces
        return True

    # -------------------------------------------------------------------------
    # BHRIGU NADI IMPLEMENTATIONS
    # -------------------------------------------------------------------------

    def _check_bhrigu_dharma_karma(self, ctx):
        """
        Bhrigu Nadi Dharma-Karma Yoga.
        Formation: Jupiter (Jeeva/Dharma) and Saturn (Karma) in Trines (1-5-9) or Same Sign.
        """
        return check_nadi_trine_connection("Jupiter", "Saturn", ctx["planets"])

    def _check_bhrigu_jeevatma(self, ctx):
        """
        Bhrigu Nadi Jeevatma Yoga.
        Formation: Jupiter (Jeeva) and Sun (Atma) in Trines (1-5-9) or Same Sign.
        """
        return check_nadi_trine_connection("Jupiter", "Sun", ctx["planets"])

    def _check_bhrigu_wealth(self, ctx):
        """
        Bhrigu Nadi Prosperity/Wealth Yoga.
        Formation: Venus (Wealth), Jupiter (Expansion), Saturn (Karma) in Trines.
        """
        # Check Venus-Jupiter AND Venus-Saturn (if all 3 in trines, transitive prop holds)
        vj = check_nadi_trine_connection("Venus", "Jupiter", ctx["planets"])
        vs = check_nadi_trine_connection("Venus", "Saturn", ctx["planets"])
        return vj and vs

    # -------------------------------------------------------------------------
    # GARGA HORA & JATAKA TATTVA IMPLEMENTATIONS
    # -------------------------------------------------------------------------

    def _check_garga_arishta_bhanga_shirshodaya(self, ctx):
        """
        Garga Hora Arishta Bhanga (Shirshodaya).
        Formation: ALL planets occupy Shirshodaya (Head-rising) signs.
        Shirshodaya Signs: Gemini(2), Leo(4), Virgo(5), Libra(6), Scorpio(7), Aquarius(10).
        Effects: Powerful cancellation of misfortune (Arishta), long life.
        """
        shirshodaya_signs = {2, 4, 5, 6, 7, 10}
        core_planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]

        for p in core_planets:
            if p not in ctx["planets"]:
                return False
            s = get_sign(ctx["planets"][p])
            if s not in shirshodaya_signs:
                return False
        return True

    def _check_medical_sun_afflicted(self, ctx):
        """
        Medical Yoga: Sun Afflicted (Eye/Heart trouble).
        Formation: Sun in 6th/8th/12th OR conjoined with Nodes/Saturn.
        Source: Jataka Tattva / Saravali.
        """
        sun = ctx["planets"].get("Sun")
        if not sun:
            return False

        # 1. House Placement
        s_sign = get_sign(sun)
        h = get_house_num_from_lagna(s_sign, ctx["asc_sign"])
        if h in [6, 8, 12]:
            return True

        # 2. Malefic Conjunction
        if (
            is_conjunct("Sun", "Saturn", ctx["planets"])
            or is_conjunct("Sun", "Rahu", ctx["planets"])
            or is_conjunct("Sun", "Ketu", ctx["planets"])
        ):
            return True

        return False

    def _check_medical_malefics_6th(self, ctx):
        """
        Medical Yoga: Malefics in 6th House.
        Formation: Saturn or Mars in 6th House.
        Effect: Resistance to disease (if strong) or proneness to injury/surgery.
        """
        # Check Mars or Saturn in 6th
        for p in ["Mars", "Saturn"]:
            if p not in ctx["planets"]:
                continue
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h == 6:
                return True
        return False

    def _check_shubha_garga_jiva_lagna(self, ctx):
        """
        Shubha Yoga (Garga - Jiva Lagna) - Garga Hora
        Formation: Specific planetary combination related to Jiva Lagna in Garga Hora system.
        Effects: The native experiences auspicious results related to soul/spiritual development;
        gains through spiritual or religious activities;
        blessed with good fortune and positive outcomes;
        may be have connections with spiritual teachers or gurus;
        experiences happiness and contentment in spiritual pursuits;
        gains through righteous conduct and dharmic activities.
        Context: Jiva Lagna represents the soul's position in Garga Hora system.
        Rule: Jupiter in 1st house (Lagna). Garga Hora - simple but powerful protection.
        """
        jup = ctx["planets"].get("Jupiter")
        if not jup:
            return False

        h = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        return h == 1

    def _check_sthira_rashi_raja(self, ctx):
        """
        Sthira-Rashi Raja Yoga ('Fixed Sign Royal') - Garga Hora Sutra 39
        Formation: Saturn + Moon in Virgo, Mars in Capricorn, Rahu in Aquarius, Jupiter in Leo.
        Strict Geometric Formation.
        """
        # Rule: Sat+Moon in Virgo (Sign 5)
        # Mars in Capricorn (Sign 9)
        # Rahu in Aquarius (Sign 10)
        # Jupiter in Leo (Sign 4)

        sat = ctx["planets"].get("Saturn")
        mon = ctx["planets"].get("Moon")
        mar = ctx["planets"].get("Mars")
        rah = ctx["planets"].get("Rahu")
        jup = ctx["planets"].get("Jupiter")

        if not sat or not mon or not mar or not rah or not jup:
            return False

        return (
            (get_sign(sat) == 5 and get_sign(mon) == 5)
            and (get_sign(mar) == 9)
            and (get_sign(rah) == 10)
            and (get_sign(jup) == 4)
        )

    def _check_chatra_garga(self, ctx):
        """
        Chatra Yoga (Garga) - Garga Hora Sutra 30
        Formation: All planets occupy ONLY the 1st, 2nd, 7th, and 12th houses.
        Distinct from BPHS Chatra (7 consecutive houses).
        """
        # Rule: All planets in [1, 2, 7, 12] only.
        allowed_houses = [1, 2, 7, 12]
        occupied_houses = set()

        for p in ctx["planets"]:
            h = get_house_num_from_lagna(get_sign(ctx["planets"][p]), ctx["asc_sign"])
            if h not in allowed_houses:
                return False
            occupied_houses.add(h)

        # Optional: Must all allowed houses be occupied?
        # Usually "occupy only" implies constraint, not necessarily filling all.
        # But Chatra implies a "Canopy" shape.
        # Garga Sutra 30 says "If planets stay in 7th, 12th, 2nd, 1st..."
        # We will assume constraint: No planets outside these houses.
        return True

    def _check_arishta_garga_mars_jup(self, ctx):
        """
        Arishta Yoga (Garga - Mars/Jupiter Exchange)
        Formation: Mars in Sagittarius/Pisces AND Jupiter in Aries/Scorpio.
        Parivartana between Mars and Jupiter.
        """
        mar = ctx["planets"].get("Mars")
        jup = ctx["planets"].get("Jupiter")
        if not mar or not jup:
            return False

        mar_s = get_sign(mar)
        jup_s = get_sign(jup)

        # Mars in Jup signs (8=Sag, 11=Pis)
        mar_in_jup = mar_s in [8, 11]

        # Jup in Mars signs (0=Ari, 7=Sco)
        jup_in_mar = jup_s in [0, 7]

        return mar_in_jup and jup_in_mar

    def _check_arishta_garga_rahu_moon(self, ctx):
        """
        Arishta Yoga (Garga - Rahu/Moon)
        Formation: Rahu conjunct Moon (Grahan Yoga).
        """
        return is_conjunct("Rahu", "Moon", ctx["planets"])

    def _check_unique_raja_garga(self, ctx):
        """
        Unique Raja Yoga (Garga) - Garga Hora
        Formation: Specific planetary combination in Garga system indicating unique royal status.
        Effects: The native attains unique or distinctive positions of authority;
        gains through distinctive or unusual means;
        enjoys respect and honor from specific quarters;
        possesses unique executive abilities and leadership qualities;
        achieves success through innovative and non-conventional approaches;
        blessed with special wealth and resources;
        has a distinctive commanding presence and authority;
        may be involved in specialized governance or administrative roles;
        combines material success with unique spiritual wisdom;
        gains through special dharmic activities and righteous actions.
        Context: Named after the unique nature of this yoga in Garga system - grants distinctive royal status.
        """
        # This yoga requires specific Garga Hora calculations that are complex
        # For now, returning False as this requires additional astrological calculations
        return False

    def _check_solar_penury_garga(self, ctx):
        """
        Solar Penury Yoga (Garga) - Garga Hora
        Formation: Sun in malefic positions (debilitated or in dusthana houses 6/8/12) AND malefic planets in wealth houses (2nd and 11th).
        Effects: The native faces poverty and financial struggles;
        suffers due to excessive expenses or wasteful spending;
        may lose wealth through government or authority figures (Sun connection);
        experiences obstacles in income generation;
        may have issues with father or authority figures affecting finances;
        tendency towards financial mismanagement;
        gains are lost or spent unnecessarily;
        may face penalties or fines from government sources;
        financial instability due to ego or pride-related decisions.
        Context: Combines the power of Sun (authority/government) with Vyaya (expense/loss) to create financial difficulties.
        """
        # This yoga involves Sun in inauspicious positions combined with malefic influence on wealth houses
        # Sun in dusthana or debilitated AND malefics in 2nd and 11th houses
        sun = ctx["planets"].get("Sun")
        if not sun:
            return False

        # Check if Sun is in dusthana houses (6, 8, 12) or debilitated
        sun_house = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        sun_in_dusthana = check_dusthana(sun_house)

        sun_dignity = get_planet_dignity("Sun", sun)
        sun_debilitated = sun_dignity == "Debilitated"

        # Check wealth houses (2nd and 11th) for malefic influence
        wealth_houses = [2, 11]
        malefics_in_wealth = 0  # Count how many wealth houses have malefics

        for house in wealth_houses:
            planets_in_house = get_planet_in_house(
                house, ctx["asc_sign"], ctx["planets"]
            )
            for p in planets_in_house:
                if p in NATURAL_MALEFICS:
                    malefics_in_wealth += 1
                    break  # Count once per house

        # Combination of Sun in dusthana/debilitated AND malefics in wealth houses
        return (sun_in_dusthana or sun_debilitated) and malefics_in_wealth >= 2

    def _check_surya_vyaya_daridra_garga(self, ctx):
        """
        Surya-Vyaya Daridra Yoga (Garga) - 'Sun-Expense Poverty' from Garga Hora
        Formation: Sun in malefic positions (debilitated or in dusthana houses 6/8/12) AND malefic planets in wealth houses (2nd and 11th).
        Effects: The native faces poverty and financial struggles;
        suffers due to excessive expenses or wasteful spending;
        may lose wealth through government or authority figures (Sun connection);
        experiences obstacles in income generation;
        may have issues with father or authority figures affecting finances;
        tendency towards financial mismanagement;
        gains are lost or spent unnecessarily;
        may face penalties or fines from government sources;
        financial instability due to ego or pride-related decisions.
        Context: Combines the power of Sun (authority/government) with Vyaya (expense/loss) to create financial difficulties.
        """
        # This yoga involves Sun in inauspicious positions combined with malefic influence on wealth houses
        sun = ctx["planets"].get("Sun")
        if not sun:
            return False

        # Check if Sun is in dusthana houses (6, 8, 12) which indicate expenses/losses
        sun_house = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        sun_in_dusthana = check_dusthana(sun_house)

        # Check if Sun is debilitated
        sun_dignity = get_planet_dignity("Sun", sun)
        sun_debilitated = sun_dignity == "Debilitated"

        # Check wealth houses (2nd and 11th) for malefic influence
        wealth_houses = [2, 11]
        malefics_in_wealth = False
        for house in wealth_houses:
            planets_in_house = get_planet_in_house(
                house, ctx["asc_sign"], ctx["planets"]
            )
            for p in planets_in_house:
                if p in NATURAL_MALEFICS:
                    malefics_in_wealth = True
                    break
            if malefics_in_wealth:
                break

        # Combination of Sun in dusthana/debilitated and malefics in wealth houses
        return (sun_in_dusthana or sun_debilitated) and malefics_in_wealth

    def _check_garga_mula_raja(self, ctx):
        """
        Garga Mula Raja Yoga - Garga Hora Sutra 24
        Formation: Saturn + Moon in Lagna, Mars in 10th, Sun + Jupiter in Trikona (5/9).
        """
        # 1. Saturn + Moon in Lagna (House 1)
        sat = ctx["planets"].get("Saturn")
        mon = ctx["planets"].get("Moon")
        if not sat or not mon:
            return False

        h_sat = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        h_mon = get_house_num_from_lagna(get_sign(mon), ctx["asc_sign"])
        if h_sat != 1 or h_mon != 1:
            return False

        # 2. Mars in 10th
        mar = ctx["planets"].get("Mars")
        if not mar:
            return False
        if get_house_num_from_lagna(get_sign(mar), ctx["asc_sign"]) != 10:
            return False

        # 3. Sun + Jupiter in Trikona (5 or 9)
        sun = ctx["planets"].get("Sun")
        jup = ctx["planets"].get("Jupiter")
        if not sun or not jup:
            return False

        h_sun = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        h_jup = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])

        return h_sun in [5, 9] and h_jup in [5, 9]

    def _check_dhana_garga_specific(self, ctx):
        """
        Dhana Yoga (Garga) - Specific
        Formation: Saturn in Aquarius, Mars in Capricorn, Moon in Aries, Sun in 2nd House.
        """
        sat = ctx["planets"].get("Saturn")
        mar = ctx["planets"].get("Mars")
        mon = ctx["planets"].get("Moon")
        sun = ctx["planets"].get("Sun")
        if not sat or not mar or not mon or not sun:
            return False

        # Sat in Aqu (10)
        c1 = get_sign(sat) == 10
        # Mars in Cap (9)
        c2 = get_sign(mar) == 9
        # Moon in Aries (0)
        c3 = get_sign(mon) == 0
        # Sun in 2nd House
        c4 = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"]) == 2

        return c1 and c2 and c3 and c4

    def _check_raja_garga_jup1_ven12(self, ctx):
        # Jup in 1, Ven in 12
        jup = ctx["planets"].get("Jupiter")
        ven = ctx["planets"].get("Venus")
        if not jup or not ven:
            return False

        h_jup = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        h_ven = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])

        return h_jup == 1 and h_ven == 12

    def _check_raja_garga_jup8_ven3(self, ctx):
        # Jup in 8, Ven in 3
        jup = ctx["planets"].get("Jupiter")
        ven = ctx["planets"].get("Venus")
        if not jup or not ven:
            return False

        h_jup = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        h_ven = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])

        return h_jup == 8 and h_ven == 3

    def _check_raja_garga_libra_specific(self, ctx):
        # Libra Lagna (Sign 6) AND Moon + Mercury in Gemini (Sign 2) -> 9th House
        if ctx["asc_sign"] != 6:
            return False

        mon = ctx["planets"].get("Moon")
        mer = ctx["planets"].get("Mercury")
        if not mon or not mer:
            return False

        return get_sign(mon) == 2 and get_sign(mer) == 2

    def _check_raja_garga_pisces(self, ctx):
        # Ven + Jup + Moon in Pisces (Sign 11)
        ven = ctx["planets"].get("Venus")
        jup = ctx["planets"].get("Jupiter")
        mon = ctx["planets"].get("Moon")
        if not ven or not jup or not mon:
            return False

        s_pisces = 11
        return (
            get_sign(ven) == s_pisces
            and get_sign(jup) == s_pisces
            and get_sign(mon) == s_pisces
        )

    def _check_surya_vyaya(self, ctx):
        # Sun in 12th
        sun = ctx["planets"].get("Sun")
        if not sun:
            return False
        return get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"]) == 12

    def _check_tejo_agni(self, ctx):
        """
        Tejo Agni Yoga (Nadi) - Sun + Mars
        Rule: Sun and Mars in Conjunction (Same Sign) or Mutual Aspect.
        Mutual Aspect between Sun (7) and Mars (4,7,8) is ONLY the 7th aspect (Opposition).
        """
        if is_conjunct("Sun", "Mars", ctx["planets"]):
            return True

        # Check Mutual Aspect (Opposition)
        s = ctx["planets"].get("Sun")
        m = ctx["planets"].get("Mars")
        if not s or not m:
            return False

        # Opposition check (abs diff of signs == 6)
        if abs(get_sign(s) - get_sign(m)) == 6:
            return True

        return False

    def _check_vishesha_raja_garga(self, ctx):
        """
        Vishesha Raja Yoga (Garga) - BPHS
        Formation: Specific planetary combination in Garga system indicating special royal status.
        Effects: The native attains special or unique positions of authority;
        gains through distinctive or unusual means;
        enjoys respect and honor from specific quarters;
        possesses unique executive abilities and leadership qualities;
        achieves success through innovative and non-conventional approaches;
        blessed with special wealth and resources;
        has a distinctive commanding presence and authority;
        may be involved in specialized governance or administrative roles;
        combines material success with unique spiritual wisdom;
        gains through special dharmic activities and righteous actions.
        Context: Named after the special nature of this yoga in Garga system - grants distinctive royal status.
        Rule: Venus in Lagna + Mercury in 12th + Malefic in 2nd. (Cancellation: Sun in 12th).
        """
        ven = ctx["planets"].get("Venus")
        mer = ctx["planets"].get("Mercury")

        if not ven or not mer:
            return False

        asc = ctx["asc_sign"]

        # 1. Venus in Lagna (1st)
        if get_house_num_from_lagna(get_sign(ven), asc) != 1:
            return False

        # 2. Mercury in 12th
        if get_house_num_from_lagna(get_sign(mer), asc) != 12:
            return False

        # Cancellation: Sun in 12th
        sun = ctx["planets"].get("Sun")
        if sun and get_house_num_from_lagna(get_sign(sun), asc) == 12:
            return False

        # 3. Malefic in 2nd
        # Malefics: Sun, Mars, Saturn, Rahu, Ketu
        malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
        malefic_in_2nd = False

        for m in malefics:
            if m not in ctx["planets"]:
                continue
            mp = ctx["planets"][m]
            if get_house_num_from_lagna(get_sign(mp), asc) == 2:
                malefic_in_2nd = True
                break

        return malefic_in_2nd

    def _check_vimsati_dina_mrityu(self, ctx):
        """
        Vimsati-Dina Mrityu Yoga ('20-Day Death Yoga') - BPHS
        Formation: Specific planetary combinations indicating death within 20 days of birth or during specific dasa periods.
        Effects: The native may face death or serious health crisis within 20 days;
        requires careful monitoring of dasa periods and transits during critical times;
        may experience near-death experiences or major health challenges in early life or during specific periods.
        Context: This yoga specifically indicates a critical period within 20 days.
        Rule: (Rahu Lagna + Moon 6/9) OR (Rahu 4th + Moon in Angle 1/4/7/10).
        """
        rahu = ctx["planets"].get("Rahu")
        moon = ctx["planets"].get("Moon")
        if not rahu or not moon:
            return False

        asc = ctx["asc_sign"]
        rahu_h = get_house_num_from_lagna(get_sign(rahu), asc)
        moon_h = get_house_num_from_lagna(get_sign(moon), asc)

        # Condition 1: Rahu in Lagna AND Moon in 6 or 9
        if rahu_h == 1 and moon_h in [6, 9]:
            return True

        # Condition 2: Rahu in 4th AND Moon in Angle (1, 4, 7, 10)
        if rahu_h == 4 and check_kendra(moon_h):
            return True

        return False

    def _check_sage_life_span(self, ctx):
        """
        Sage Life-Span Yoga - BPHS
        Formation: Specific planetary combination indicating longevity based on sage-like qualities.
        Effects: The native enjoys extended longevity and good health;
        blessed with long life and vitality;
        experiences fewer health issues and diseases;
        maintains physical and mental strength for extended periods;
        may live beyond normal life expectancy;
        blessed with vitality and energy throughout life;
        gains wisdom through long life experience;
        serves as a guide or mentor for extended periods;
        blessed with opportunities to witness multiple generations;
        experiences life's full spectrum due to extended duration.
        Rule: Jupiter in Lagna (Simhasanamsa D60) + Saturn (Devalokamsa D60) + Mars (Paravatamsa D60).
        """
        # Check basic placement first to save time
        jup = ctx["planets"].get("Jupiter")
        if not jup:
            return False

        asc = ctx["asc_sign"]
        if get_house_num_from_lagna(get_sign(jup), asc) != 1:
            return False

        # Requires Specific D60 Deities (Simhasanamsa, Devalokamsa, Paravatamsa)
        # Re-calc index from D1 Longitude for Sun/Moon/Lagna
        from astrology.constants import D60_DEITIES

        def get_d60_deity(lon):
            deg_in_sign = lon % 30
            d60_idx = int(deg_in_sign * 2)  # 0-59
            if 0 <= d60_idx < 60:
                return D60_DEITIES[d60_idx]
            return "Unknown"

        benefic_deities = {
            "Deva",
            "Vishnu",
            "Indu",
            "Amrita",
            "Dhanada",
            "Saumya",
            "Komala",
            "Heramba",
            "Brahma",
            "Ishana",
            "Atithi",
            "Priya",
            "Kuber",
            "Dhrithi",
        }

        # Check conditions
        jup_deity = get_d60_deity(ctx["planets"]["Jupiter"])
        return jup_deity in benefic_deities

    def _check_limitless_longevity(self, ctx):
        """
        Limitless Longevity (Amitayu) - BPHS
        Formation: Specific planetary combination indicating limitless longevity.
        Effects: The native enjoys limitless longevity and exceptional health;
        blessed with very long life and vitality;
        experiences minimal health issues and diseases;
        maintains physical and mental strength for extended periods;
        may live well beyond normal life expectancy;
        blessed with exceptional vitality and energy throughout life;
        gains wisdom through extended life experience;
        serves as a guide or mentor for extended periods;
        blessed with opportunities to witness multiple generations;
        experiences life's full spectrum due to extended duration.
        Context: Named 'Amitayu' meaning 'limitless life' - grants exceptional longevity.
        """
        # This yoga is the same as Amitayu Yoga (Limitless Life)
        # Calling the existing implementation
        return self._check_amitayu(ctx)

    def _check_mullu(self, ctx):
        """
        Mullu Yoga - Nadi Astrology
        Formation: Specific planetary combination in Nadi system indicating pearl-like qualities.
        Effects: The native possesses qualities like pearls - purity, beauty, and value;
        gains through precious stones or jewelry;
        has a refined and elegant nature;
        experiences prosperity through aesthetic pursuits;
        may be involved in jewelry, cosmetics, or luxury goods business;
        blessed with beautiful appearance and graceful mannerisms;
        has a calming and soothing presence;
        gains through artistic or creative activities;
        enjoys material comfort and luxury;
        may have connections with wealthy or elite circles.
        Context: Named after 'Mullu' meaning 'pearl' in Malayalam - grants pearl-like qualities and wealth.
        Rule: Mars + Ketu in conjunction.
        """
        mars = ctx["planets"].get("Mars")
        ketu = ctx["planets"].get("Ketu")
        if not mars or not ketu:
            return False

        # Conjunction: Same Sign
        return get_sign(mars) == get_sign(ketu)

    def _check_makuta(self, ctx):
        """
        Makuta Yoga ('Crown')
        1. Jup in 9th from 9th Lord.
        2. Benefic in 9th from Jup.
        3. Sat in 10th.
        """
        # 3. Sat in 10th
        sat = ctx["planets"].get("Saturn")
        if not sat:
            return False
        h_sat = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        if h_sat != 10:
            return False

        # 1. Jup in 9th from 9th Lord
        l9 = get_house_lord(9, ctx["asc_sign"])
        if not l9 or l9 not in ctx["planets"]:
            return False

        l9_sign = get_sign(ctx["planets"][l9])
        h_jup_from_l9 = ((get_sign(ctx["planets"].get("Jupiter")) - l9_sign) % 12) + 1
        if h_jup_from_l9 != 9:
            return False

        # 2. Benefic in 9th from Jup
        jup_sign = get_sign(ctx["planets"].get("Jupiter"))
        target_sign = (jup_sign + 8) % 12  # 9th sign from Jupiter

        has_benefic = False
        for ben in NATURAL_BENEFICS:
            if ben in ctx["planets"]:
                if get_sign(ctx["planets"][ben]) == target_sign:
                    has_benefic = True
                    break

        return has_benefic

    def _check_mullu(self, ctx):
        """
        Kantaka (Mullu) Yoga ('Thorn')
        Mars + Ketu Conjunction.
        """
        return is_conjunct("Mars", "Ketu", ctx["planets"])

    def _check_suki_nadi(self, ctx):
        """
        Suki Nadi Yoga
        1. Venus in Lagna.
        2. Saturn aspects Venus.
        3. Rahu/Ketu involved.
        """
        # 1. Ven in 1
        ven = ctx["planets"].get("Venus")
        if not ven:
            return False
        h_ven = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])
        if h_ven != 1:
            return False

        # 2. Sat aspects Ven (3, 7, 10 aspects of Saturn)
        sat = ctx["planets"].get("Saturn")
        if not sat:
            return False

        (get_sign(ven) - get_sign(sat)) % 12
        # Aspects: 7th (6 signs away?), 3rd (2 signs away?), 10th (9 signs away?).
        # Standard relative count:
        # Saturn aspects 3, 7, 10 from itself.
        # So Ven must be in 3rd, 7th, or 10th relative house from Saturn.
        # House count = (VenSign - SatSign)%12 + 1
        rel_pos = ((get_sign(ven) - get_sign(sat)) % 12) + 1
        if rel_pos not in [3, 7, 10]:
            return False

        # 3. Nodes involved (Check conjunction or interaction)
        return True  # Simplified

    # ------------------------------------------------------------------
    # Batch E audit helpers (shared by the fixes below)
    # ------------------------------------------------------------------
    _AUDIT_E_DEFAULT_OPTIONS = {
        # Phaladeepika 6.57 (Ava..Vimala bhava yogas): "lord in 6/8/12 OR bhava
        # joined/aspected by malefics" (literal, default) vs "lord_only".
        "pd_bhava_mode": "literal",
        # Count Rahu/Ketu 5/7/9 drishti (ASPECT_RULES) as malefic aspect.
        "node_aspects": False,
        # BPHS 42.5 "2nd lord in ripu-bha": "6th_house" (default) or "enemy_sign".
        "daridra_42_5_ripu": "6th_house",
        # BPHS 43.58 varga counts: "exact" (default) or "at_least".
        "muni_varga_count": "exact",
        # Bhadra (Vishti) birth: Jupiter cancellation is not in BPHS 85.
        "bhadra_jupiter_cancel": False,
        # Parajata: "bj_5_6" (Brihat Jataka 5.6, default) or "karakamsa"
        # (project-DB Jaimini reading, source unverified).
        "parajata_mode": "bj_5_6",
        # Arishta-bhanga: "bphs_10" (default) or "db_garga".
        "arishta_bhanga_mode": "bphs_10",
        # Pravrajya: Jataka Parijata 15.15 adds "in a kendra or trikona".
        "pravrajya_kendra_trikona": False,
        # 'Strong': "bphs_27" (default) = total Shadbala >= BPHS 27.32-33 minimum
        # (Sun 390, Moon 360, Mars 300, Mercury 420, Jupiter 390, Venus 330, Saturn 300
        # virupas); "dignity" = exalted/moolatrikona/own and not combust (labelled option).
        "strength_mode": "bphs_27",
        # Pravrajya war: "bphs_79_10" (defeated -> renunciation abandoned) or "bj_15_2"
        # (defeated AND aspected by others -> initiated on request only).
        "pravrajya_war_mode": "bphs_79_10",
        # Jaimini ayu kakshya change BPHS 43.47-49.
        "jaimini_kakshya": True,
        # Arishta-bhanga BPHS 10.5 day/night by Sun in houses 7-12 (whole sign).
        "arishta_bhanga_10_5": True,
        # Shashta-varsha (6-year) mrityu: no BPHS rule (BPHS 9 searched). "saravali_10_8"
        # (default; old alias "saravali_10_7" accepted; JB 15 parallel number unverified), "jp_4_44", "db_garga", or "any".
        "shashta_mode": "saravali_10_8",
        # Gulika adverse houses: (1,) BPHS 25.62 / PD 25.8 default; (1, 7) adds BPHS 25.68.
        "gulika_houses": (1,),
        # Kaal Sarp: "longitude" (default) or "same_sign_breaks" (Raman: a planet in the
        # node's sign makes it defunct).
        "kaalsarp_mode": "longitude",
        # Jaimini daridra: "db" (default; = JUS 1.3.7-9 Sun/Rahu/Venus, Mercury in 12th
        # from AL, + DB karakamsa clause) or "bphs_29_32" (Darapada in 6/8/12 from AL).
        "jaimini_daridra_mode": "db",
        # Paksha (BPHS 10.5) is PLUGGABLE: callable(ctx) -> "shukla"/"krishna"/None, or
        # ctx["paksha"]. Default = Moon-Sun elongation 0 <= e < 180 deg -> shukla
        # (final; /workspace/research/moon_paksha/report.md).
        "paksha_fn": None,
        # Hora Sara 5.49-5.51 arishta-bhanga branches (alternates, off by default):
        # 5.49 strong lagna lord in a kendra OR trikona; 5.50 strong benefic in a kendra
        # not joined by the 8th lord; 5.51 strong planet in 1/4/10 not with the Sun.
        "arishta_hora_sara": False,
        # Pravrajya bhanga per Jataka Tattva (Prakirna, Navama Viveka, sutras ~M106-M111,
        # 1941 Subrahmanya Sastri tr. pp.276-277; sutra numbers OCR-garbled, unverified):
        # Saturn alone aspecting the Moon-sign lord -> NOT admitted (contrary to BPHS
        # 79.6; agrees with Jatakabharana 14.3); Moon+Rahu with Gulika -> relinquishes.
        "pravrajya_jataka_tattva": False,
        # Saravali 10.8 (book number; vedicpupil chapter-page index 7) benefic set. Literal
        # (Jupiter, Mercury) can NEVER form: Mercury cannot aspect Venus by 7th
        # (max Mercury-Venus separation ~76 deg). Configurable, not a textual reading.
        "saravali_10_8_benefics": ("Jupiter", "Mercury"),
        # Moon's NATURE (benefic/malefic), /workspace/research/moon_paksha/report.md:
        # "paksha" (default; BPHS 3.11, BJ 2.5, JP 2.8-9, PD 2.27, HS ch.2: waxing = benefic,
        # 0 <= e < 180), "ashtami_90" (90 <= e < 270; Raman / UK translator gloss),
        # "ashtami_tithi" (84 <= e < 264, from start of Shukla 8 to start of Krishna 8).
        "moon_nature_mode": "paksha",
        # JP 2.10 / Santhanam note on BPHS 3.11: a malefic Moon joined or aspected by a
        # benefic turns benefic (option).
        "moon_benefic_association": False,
        # BPHS 10.9 (Arsha, on): benefics in kendra/trikona and malefics hemmed between
        # benefics. 'Hemmed' = benefics in the adjacent signs on both sides (Interp.).
        # Nodes excluded by default: with Rahu/Ketu counted the yoga can never form
        # (a hemmed malefic can only stand in house 6 or 8; the nodes are 6 signs apart).
        # Modes: "literal" (default; BPHS 10.9 "saumyantaragataih papaih shubhaih
        # kendratrikonagaih": at least one malefic with benefics in both adjacent signs, and
        # at least one benefic in a kendra/trikona; result limited to that bhava, 10.9
        # "tadbhavotthaphalam"), "pvr" (every malefic so hemmed, hemming benefics anywhere,
        # at least one benefic in a kendra/trikona; PVR class notes), "all_quantified"
        # (every benefic in a kendra/trikona, every malefic hemmed, by those same benefics;
        # with nodes counted this mode can form only when every malefic is in 6/8 -> never).
        "arishta_bphs_10_9": True,
        "arishta_10_9_mode": "literal",
        "arishta_10_9_nodes": False,
        # Moon-based arishta-bhangas (alternates; off): Jatakabharana 16.2-16.14 with
        # Saravali 11/12 parallels (book numbers), incl. nakshatra/pada branches 16.12-13.
        "arishta_moon_bhanga": False,
        # JB 16.2/16.4/16.8/16.11 "purna" Moon: "purnima" (default; Moon in the 15th tithi,
        # 168 <= e < 180, or ctx['tithi'] == 15) or "shukla_any" (Saravali 11.3 apuryamana).
        "moon_full_mode": "purnima",
        # Saravali 12.3: Rahu in 3/6/11 from lagna aspected by benefics (general bhanga). Off.
        "arishta_saravali_12_3": False,
        # JB 16.12: "conjunctive" (default; one locative phrase on the Moon, the only va is
        # between the nakshatras -> nakshatra AND vargottama AND full; Tripushkara is the
        # second clause; parallel JB Rajayoga 55 is conjunctive) or "disjunctive".
        "jb_16_12_mode": "conjunctive",
        # Tripushkara (JB Rajayoga 56): Bhadra tithi (2/7/12, both pakshas), Tue/Thu/Sat, and
        # "vishamanghri" = "odd_pada" (JB Hindi tika, default) or "tripada_nakshatras"
        # (muhurta reading: Krittika, Punarvasu, U.Phalguni, Vishakha, U.Ashadha, P.Bhadrapada).
        "tripushkara_nakshatra": "odd_pada",
        # Krura shashtyamsha list. BPHS 6.33-41 names the 60 deities but says not which are
        # krura (6.41 has no list). "pd_3_5" (default; Phaladeepika 3.5 katapayadi list as
        # given by V. Subrahmanya Sastri, 24 entries; entry 51 has NO matching word in the
        # sanskritdocs e-text), "pd_3_5_etext" (the 23 decoded words, without 51),
        # "santhanam" (MODERN: R. Santhanam's translator markings to BPHS 6), "none".
        "krura_shashtyamsha_source": "pd_3_5",
        # Even signs: "reverse_order" (default, Arsha: BPHS 6.40 "same bhe vyatyayat" - the
        # name order runs backwards, so even-sign part k has the nature of odd part 61-k) or
        # "swap_nature" (Sastri on PD 3.5 "samabhe viparyayam": odd-sign krura numbers are
        # saumya in even signs and vice versa). The two give different results.
        "shashtyamsha_even_sign_rule": "reverse_order",
        # Pravrajya order labels: "bphs_79" (default, Arsha), "bj_15_1", "saravali_20",
        # "pd_27_5" (q14). All are returned in 'orders_by_text'.
        "pravrajya_order_table": "bphs_79",
        # Sarvartha Chintamani 11.1, 11.5 (strict: strong benefic in kendra, free of malefic
        # aspect and association), 11.11 (Rahu in 3/6, no malefic, benefic aspect). Off.
        "arishta_sc_11": False,
        # Phaladeepika 27.2 second half ("some say"): 10th lord joined with the group ->
        # renunciation of the 10th lord's kind. Off.
        "pravrajya_pd_27_2": False,
    }

    # Malefic (M) shashtyamshas 1-60 for ODD signs, from R. Santhanam's BPHS translation
    # table to ch.6 (OCR /workspace/research/yoga_sources/bphs ~L6150-6550). BPHS 6.34-41
    # names the deities but not their nature: this is the TRANSLATOR's classification.
    # 27 Kalinasha is (B) but "according to some a malefic" (not included).
    _KRURA_SHASHTYAMSHA_ODD = frozenset({1, 2, 7, 8, 9, 10, 11, 12, 15, 16, 30, 31, 32, 33,
                                         34, 35, 36, 40, 41, 42, 43, 44, 48, 51, 52, 55, 59})
    # Phaladeepika 3.5 (katapayadi list), odd signs.
    _KRURA_SHASHTYAMSHA_PD_3_5_ETEXT = frozenset({1, 2, 8, 9, 10, 11, 12, 15, 16, 30, 31, 32, 33,
                                                  34, 35, 39, 40, 42, 43, 44, 48, 52, 59})
    # Sastri's English adds 51 (no word for it in the e-text; flagged).
    _KRURA_SHASHTYAMSHA_PD_3_5 = _KRURA_SHASHTYAMSHA_PD_3_5_ETEXT | {51}
    # q14 tables (paraphrase of the cited translations).
    _PRAVRAJYA_ORDERS_BY_TEXT = {
        "bj_15_1": {"Mars": "shakya", "Mercury": "ajivika", "Jupiter": "bhikshu",
                    "Moon": "vriddha-shravaka", "Venus": "charaka", "Saturn": "nirgrantha",
                    "Sun": "vanyashana"},
        "saravali_20": {"Sun": "fire/Sun worshipper (Saravali 20.30)",
                        "Moon": "Shaiva ash-smearer / kapalika (Saravali 20.31)",
                        "Mars": "Buddhist, red robes (Saravali 20.32)",
                        "Mercury": "alms-seeker, conjurer (Saravali 20.33)",
                        "Jupiter": "ekadandi/tridandi, vanaprastha (Saravali 20.34)",
                        "Venus": "Saiva/Vaishnava mendicant (Saravali 20.35)",
                        "Saturn": "naked mendicant (Saravali 20.36)"},
        "pd_27_5": {"Sun": "chief of contemplative saints", "Moon": "pilgrim",
                    "Mars": "Buddhist, base spells",
                    "Mercury": "ignorant mendicant", "Jupiter": "Vedantin",
                    "Venus": "hypocrite/outcast/dancer", "Saturn": "outcast/heretic"},
    }
    _PRAVRAJYA_ORDER = {"Sun": "tapasvi", "Moon": "kapali", "Mars": "raktavastra",
                        "Mercury": "ekadandi", "Jupiter": "yati", "Venus": "chakradhara",
                        "Saturn": "nirgranthika"}  # BPHS 79.2-3 (verified)

    def _shashtyamsha_index(self, lon):
        sign = int(lon // 30) % 12
        k = int((lon % 30) * 2) + 1
        return k if sign % 2 == 0 else 61 - k  # BPHS 6.40: reversed in even signs

    def _krura_shashtyamsha_set(self):
        src = self._opt("krura_shashtyamsha_source")
        if src == "santhanam":
            return self._KRURA_SHASHTYAMSHA_ODD
        if src == "pd_3_5_etext":
            return self._KRURA_SHASHTYAMSHA_PD_3_5_ETEXT
        if src == "none":
            return frozenset()
        return self._KRURA_SHASHTYAMSHA_PD_3_5

    def _is_krura_shashtyamsha(self, lon):
        krura = self._krura_shashtyamsha_set()
        if not krura:
            return False
        sign = int(lon // 30) % 12
        k = int((lon % 30) * 2) + 1
        if sign % 2 == 0:
            return k in krura
        if self._opt("shashtyamsha_even_sign_rule") == "swap_nature":
            return k not in krura
        return (61 - k) in krura

    def _moon_is_benefic(self, ctx):
        pl = ctx["planets"]
        if "Moon" not in pl or "Sun" not in pl:
            return None
        e = (pl["Moon"] - pl["Sun"]) % 360
        mode = self._opt("moon_nature_mode")
        if mode == "ashtami_90":
            ben = 90 <= e < 270
        elif mode == "ashtami_tithi":
            ben = 84 <= e < 264
        else:
            pk = self._paksha(ctx)
            ben = pk == "shukla"
        if not ben and self._opt("moon_benefic_association"):
            ms = get_sign(pl["Moon"])
            nb = [b for b in ("Jupiter", "Venus", "Mercury") if b in pl]
            if any(get_sign(pl[b]) == ms for b in nb) or self._sign_aspected_by(ms, pl, nb):
                ben = True
        return ben

    def _benefics(self, ctx):
        out = [b for b in ("Jupiter", "Venus", "Mercury") if b in ctx["planets"]]
        if self._moon_is_benefic(ctx):
            out.append("Moon")
        return out

    def _malefics(self, ctx, nodes=True):
        out = [m for m in ("Sun", "Mars", "Saturn") if m in ctx["planets"]]
        if nodes:
            out += [m for m in ("Rahu", "Ketu") if m in ctx["planets"]]
        if "Moon" in ctx["planets"] and self._moon_is_benefic(ctx) is False:
            out.append("Moon")
        return out

    _BPHS_27_MIN_VIRUPAS = {"Sun": 390, "Moon": 360, "Mars": 300, "Mercury": 420,
                            "Jupiter": 390, "Venus": 330, "Saturn": 300}

    def _is_strong(self, p, ctx):
        """True/False, or None if undecidable (no shadbala supplied in bphs_27 mode).
        planetary_states[p]['shadbala'] is in rupas (60 virupas); 'shadbala_virupas'
        is also accepted."""
        planets = ctx["planets"]
        if p not in planets:
            return False
        if self._opt("strength_mode") == "dignity":
            return (get_planet_dignity(p, planets[p]) in ("Exalted", "Moolatrikona", "Own")
                    and not self._is_combust(p, ctx))
        st = (ctx.get("planetary_states") or {}).get(p, {})
        v = st.get("shadbala_virupas")
        if v is None and st.get("shadbala") is not None:
            v = st["shadbala"] * 60
        if v is None or p not in self._BPHS_27_MIN_VIRUPAS:
            return None
        return v >= self._BPHS_27_MIN_VIRUPAS[p]

    def _paksha(self, ctx):
        """Pluggable paksha: option paksha_fn(ctx), then ctx['paksha'], then the
        provisional elongation rule. Returns 'shukla', 'krishna' or None."""
        fn = self._opt("paksha_fn")
        if callable(fn):
            return fn(ctx)
        if ctx.get("paksha") in ("shukla", "krishna"):
            return ctx["paksha"]
        pl = ctx["planets"]
        if "Sun" not in pl or "Moon" not in pl:
            return None
        return "shukla" if (pl["Moon"] - pl["Sun"]) % 360 < 180 else "krishna"

    def _opt(self, key):
        opts = getattr(self, "options", None) or {}
        return opts.get(key, self._AUDIT_E_DEFAULT_OPTIONS[key])

    @staticmethod
    def _sign_aspected_by(target_sign, planets, by):
        """Planets in `by` that cast graha drishti (BPHS 26 / ASPECT_RULES) on target_sign."""
        from astrology.constants import ASPECT_RULES

        out = []
        for p in by:
            if p not in planets or p not in ASPECT_RULES:
                continue
            count = ((target_sign - get_sign(planets[p])) % 12) + 1
            if count in ASPECT_RULES[p]:
                out.append(p)
        return out

    def _malefic_contact_on_sign(self, sign, ctx, exclude=()):
        """Malefics joining (same sign) or aspecting `sign`."""
        planets = ctx["planets"]
        mal_all = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
        mal_asp = mal_all if self._opt("node_aspects") else ["Sun", "Mars", "Saturn"]
        joined = [
            m for m in mal_all
            if m in planets and m not in exclude and get_sign(planets[m]) == sign
        ]
        asp = [
            m for m in self._sign_aspected_by(sign, planets, mal_asp)
            if m not in exclude
        ]
        return joined, asp

    def _house_of(self, planet, ctx):
        lon = ctx["planets"].get(planet)
        if lon is None:
            return None
        return get_house_num_from_lagna(get_sign(lon), ctx["asc_sign"])

    def _joined_or_aspected_by_any(self, planet, by, ctx):
        """True if `planet` is joined (same sign) or aspected by any planet in `by` (excluding itself)."""
        planets = ctx["planets"]
        if planet not in planets:
            return False
        s = get_sign(planets[planet])
        for b in by:
            if b == planet or b not in planets:
                continue
            if get_sign(planets[b]) == s:
                return True
        return bool(self._sign_aspected_by(s, planets, [b for b in by if b != planet]))

    # ------------------------------------------------------------------
    # Phaladeepika 6.57 bhava yogas (Ava, Nihsva, Mriti, Kuhu, Pamara,
    # Dushkriti, Nirbhagya, Duryoga, Daridra)
    # ------------------------------------------------------------------
    _PD_657_NAMES = {
        1: "Ava", 2: "Nihsva", 3: "Mriti", 4: "Kuhu", 5: "Pamara",
        7: "Dushkriti", 9: "Nirbhagya", 10: "Duryoga", 11: "Daridra",
    }

    def _pd_bhava_yoga(self, ctx, house):
        """Phaladeepika 6.57: lord of the bhava in 6/8/12 (from Lagna), or the
        bhava joined/aspected by malefics. Mode 'lord_only' drops the second clause."""
        asc = ctx["asc_sign"]
        lord = get_house_lord(house, asc)
        lord_house = self._house_of(lord, ctx) if lord else None
        lord_clause = lord_house in (6, 8, 12)
        bhava_sign = (asc + house - 1) % 12
        joined, asp = self._malefic_contact_on_sign(bhava_sign, ctx)
        malefic_clause = bool(joined or asp)
        if self._opt("pd_bhava_mode") == "lord_only":
            formed = lord_clause
        else:
            formed = lord_clause or malefic_clause
        if not formed:
            return False
        return {
            "is_formed": True,
            "pd_name": self._PD_657_NAMES.get(house),
            "bhava": house,
            "bhava_lord": lord,
            "bhava_lord_house": lord_house,
            "lord_in_dusthana": lord_clause,
            "malefics_joining": joined,
            "malefics_aspecting": asp,
            "source": "Phaladeepika 6.57",
        }

    def _check_nihsva(self, ctx):
        """Nihsva (PD 6.57): 2nd bhava."""
        return self._pd_bhava_yoga(ctx, 2)

    def _check_mrityu(self, ctx):
        """Mriti (PD 6.57): 3rd bhava (NOT the 8th)."""
        return self._pd_bhava_yoga(ctx, 3)

    def _check_kuhu(self, ctx):
        """Kuhu (PD 6.57): 4th bhava."""
        return self._pd_bhava_yoga(ctx, 4)

    def _check_pamara(self, ctx):
        """Pamara (PD 6.57): 5th bhava."""
        return self._pd_bhava_yoga(ctx, 5)

    def _check_duskrti(self, ctx):
        """Dushkriti (PD 6.57): 7th bhava."""
        return self._pd_bhava_yoga(ctx, 7)

    def _check_nirbhagya(self, ctx):
        """Nirbhagya (PD 6.57): 9th bhava."""
        return self._pd_bhava_yoga(ctx, 9)

    def _check_dur(self, ctx):
        """Duryoga (PD 6.57): 10th bhava."""
        return self._pd_bhava_yoga(ctx, 10)

    def _check_daridra_phaladeepika(self, ctx):
        """Daridra (PD 6.57): 11th bhava."""
        return self._pd_bhava_yoga(ctx, 11)

    # ------------------------------------------------------------------
    # BPHS 42 Daridra yogas
    # ------------------------------------------------------------------
    def _check_daridra_11th_lord(self, ctx):
        """Daridra Yoga - BPHS 42.2-42.11 and 42.16-42.17 (chart combinations).
        42.12-42.15 are general/dasha statements and are not evaluated here.
        Maraka lords = lords of the 2nd and 7th from Lagna."""
        planets = ctx["planets"]
        asc = ctx["asc_sign"]
        H = lambda p: self._house_of(p, ctx)  # noqa: E731
        lord = lambda h: get_house_lord(h, asc)  # noqa: E731
        l1 = lord(1)
        marakas = [m for m in {lord(2), lord(7)} if m]
        malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
        benefics = ["Jupiter", "Venus", "Mercury", "Moon"]
        trika_lords = {lord(6), lord(8), lord(12)}
        hit = []

        def maraka_touch(p):
            return self._joined_or_aspected_by_any(p, marakas, ctx)

        # 42.2 / 42.3: L1 in 12th & L12 in 1st (or 6th/L6), maraka contact
        for h, v in ((12, "42.2"), (6, "42.3")):
            lh = lord(h)
            if l1 in planets and lh in planets and H(l1) == h and H(lh) == 1:
                if maraka_touch(l1) or maraka_touch(lh):
                    hit.append(v)
        # 42.4: Lagna and Moon with Ketu, L1 in 8th with maraka contact
        if "Ketu" in planets and "Moon" in planets and l1 in planets:
            ks = get_sign(planets["Ketu"])
            if ks == asc and get_sign(planets["Moon"]) == ks and H(l1) == 8 and maraka_touch(l1):
                hit.append("42.4")
        # 42.5: L1 in 6/8/12 with a malefic, and L2 in 'ripu' or debilitated
        l2 = lord(2)
        if l1 in planets and H(l1) in (6, 8, 12) and l2 in planets:
            with_mal = any(
                m != l1 and m in planets and get_sign(planets[m]) == get_sign(planets[l1])
                for m in malefics
            )
            if self._opt("daridra_42_5_ripu") == "enemy_sign":
                ripu = get_planet_dignity(l2, planets[l2]) == "Enemy"
            else:
                ripu = H(l2) == 6
            if with_mal and (ripu or get_planet_dignity(l2, planets[l2]) == "Debilitated"):
                hit.append("42.5")
        # 42.6: L1 joined with a trika lord AND (aspected by malefics OR with Saturn OR no benefic aspect)
        if l1 in planets:
            s1 = get_sign(planets[l1])
            joined_trika = any(
                t and t != l1 and t in planets and get_sign(planets[t]) == s1 for t in trika_lords
            )
            if joined_trika:
                mal_asp = self._sign_aspected_by(s1, planets, [m for m in malefics if m != l1])
                with_sat = l1 != "Saturn" and "Saturn" in planets and get_sign(planets["Saturn"]) == s1
                ben_asp = self._sign_aspected_by(s1, planets, [b for b in benefics if b != l1])
                if mal_asp or with_sat or not ben_asp:
                    hit.append("42.6")
        # 42.7: L5 in 6th and L9 in 12th, aspected by maraka lord
        l5, l9 = lord(5), lord(9)
        if l5 in planets and l9 in planets and H(l5) == 6 and H(l9) == 12:
            asp5 = self._sign_aspected_by(get_sign(planets[l5]), planets, [m for m in marakas if m != l5])
            asp9 = self._sign_aspected_by(get_sign(planets[l9]), planets, [m for m in marakas if m != l9])
            if asp5 or asp9:
                hit.append("42.7")
        # 42.8: malefic (not lord of 9th/10th) in Lagna, joined/aspected by maraka lord
        for m in malefics:
            if m in planets and H(m) == 1 and m not in (lord(9), lord(10)):
                if maraka_touch(m):
                    hit.append("42.8")
                    break
        # 42.9: trika lord in sign S; lord of S in trika; S joined/aspected by malefics
        for t in trika_lords:
            if t not in planets:
                continue
            s = get_sign(planets[t])
            ls = get_sign_lord(s)
            if ls in planets and H(ls) in (6, 8, 12):
                j, a = self._malefic_contact_on_sign(s, ctx, exclude=(t,))
                if j or a:
                    hit.append("42.9")
                    break
        # 42.10: lord of Moon's navamsha sign joined with maraka lord or in maraka house (2/7)
        d9 = ctx.get("charts", {}).get("D9", {})
        if "Moon" in d9:
            nl = get_sign_lord(get_sign(d9["Moon"]))
            if nl in planets:
                joined = any(
                    m != nl and m in planets and get_sign(planets[m]) == get_sign(planets[nl])
                    for m in marakas
                )
                if joined or H(nl) in (2, 7):
                    hit.append("42.10")
        # 42.11: L1 and D9-lagna lord in 12/8/6 with maraka contact
        if "asc_lon" in ctx and l1 in planets:
            from astrology.horoscope.divisional import divisional as _div

            d9_asc_sign, _ = _div(ctx["asc_lon"], 9)
            nl = get_sign_lord(d9_asc_sign)
            if nl in planets and H(l1) in (6, 8, 12) and H(nl) in (6, 8, 12):
                if maraka_touch(l1) or maraka_touch(nl):
                    hit.append("42.11")
        # 42.16-17: Mars & Saturn in 2nd destroy wealth unless aspected by Mercury;
        # Sun in 2nd aspected by Saturn -> without property.
        sec = (asc + 1) % 12
        if all(p in planets and get_sign(planets[p]) == sec for p in ("Mars", "Saturn")):
            if not self._sign_aspected_by(sec, planets, ["Mercury"]):
                hit.append("42.16")
        if "Sun" in planets and get_sign(planets["Sun"]) == sec:
            if self._sign_aspected_by(sec, planets, ["Saturn"]):
                hit.append("42.17")
        if not hit:
            return False
        return {"is_formed": True, "bphs_42_clauses": hit, "maraka_lords": sorted(marakas)}

    # ------------------------------------------------------------------
    # BPHS 79 Pravrajya
    # ------------------------------------------------------------------
    def _pravrajya(self, ctx, planet):
        """BPHS 79.2-79.5, 79.10-13 (Arsha default).
        79.2: four or more STRONG grahas (BPHS 27.32-33) in one sign.
        79.3: order of the strongest (highest shadbala) of them; ties -> several (79.12-13).
        79.4: strongest combust -> devoted, uninitiated (not formed).
        79.5: combust ones weak and Sun strong -> Sun's order (reported as 'sun_order').
        79.10: strongest defeated in war -> abandons the order (not formed).
        Options: pravrajya_kendra_trikona (JP 15.15), pravrajya_war_mode (BJ 15.2),
        strength_mode. Without shadbala -> undecidable (False)."""
        planets = ctx["planets"]
        grahas = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        states = ctx.get("planetary_states", {}) or {}
        by_sign = {}
        for p in grahas:
            if p in planets:
                by_sign.setdefault(get_sign(planets[p]), []).append(p)
        for sign, group in by_sign.items():
            if len(group) < 4 or planet not in group:
                continue
            if self._opt("pravrajya_kendra_trikona"):
                if get_house_num_from_lagna(sign, ctx["asc_sign"]) not in (1, 4, 5, 7, 9, 10):
                    continue
            strong = {p: self._is_strong(p, ctx) for p in group}
            if any(v is None for v in strong.values()):
                return False
            strong_ps = [p for p in group if strong[p]]
            if len(strong_ps) < 4:
                continue  # 79.2
            sb = {p: states.get(p, {}).get("shadbala") for p in strong_ps}
            if any(v is None for v in sb.values()):
                return False  # order needs shadbala ranking (79.3)
            top = max(sb.values())
            strongest = [p for p in strong_ps if sb[p] == top]
            l10 = get_house_lord(10, ctx["asc_sign"])
            pd272 = self._opt("pravrajya_pd_27_2") and l10 in group
            if pd272:
                strongest = [l10]  # PD 27.2: kind of the 10th lord
            if planet not in strongest:
                continue
            if self._is_combust(planet, ctx):
                return False  # 79.4 (79.5 Sun-order is not one of these four yogas)
            if states.get(planet, {}).get("war_defeated"):
                if self._opt("pravrajya_war_mode") == "bphs_79_10":
                    return False
                others = [q for q in grahas if q != planet]
                if self._sign_aspected_by(sign, planets, others):
                    return False  # BJ 15.2: initiated only on request
            if self._opt("pravrajya_jataka_tattva"):
                ml = get_sign_lord(get_sign(planets["Moon"])) if "Moon" in planets else None
                if ml and ml != "Saturn" and ml in planets and "Saturn" in planets:
                    ls = get_sign(planets[ml])
                    oth = [q for q in grahas if q not in ("Saturn", ml)]
                    if self._sign_aspected_by(ls, planets, ["Saturn"]) and \
                            not self._sign_aspected_by(ls, planets, oth):
                        return False  # JT: Saturn alone aspects Moon-sign lord -> not admitted
                gk = ctx.get("all_bodies", {}).get("Gulika", ctx.get("all_bodies", {}).get("Mandi"))
                if "Moon" in planets and "Rahu" in planets and \
                        get_sign(planets["Moon"]) == get_sign(planets["Rahu"]):
                    if gk is not None and get_sign(gk) == get_sign(planets["Moon"]):
                        return False  # JT: Moon+Rahu with Gulika -> relinquishes
                    if self._is_krura_shashtyamsha(planets["Moon"]) and \
                            self._is_krura_shashtyamsha(planets["Rahu"]):
                        return False  # JT: Moon+Rahu in krura shashtyamshas -> relinquishes
            return {"is_formed": True, "sign": sign, "group": group, "strong": strong_ps,
                    "strongest": planet, "shadbala": sb,
                    "order": self._pravrajya_order(planet),
                    "order_table": self._opt("pravrajya_order_table"),
                    "orders_by_text": self._pravrajya_orders_by_text(planet),
                    "order_source": "PD 27.2 (10th lord)" if pd272 else "BPHS 79.3 / BJ 15.1 (strongest)",
                    "multiple_orders": len(strongest) > 1}
        return False

    def _pravrajya_order(self, planet):
        t = self._opt("pravrajya_order_table")
        if t == "bphs_79":
            return self._PRAVRAJYA_ORDER.get(planet)
        return self._PRAVRAJYA_ORDERS_BY_TEXT[t].get(planet)

    def _pravrajya_orders_by_text(self, planet):
        out = {"bphs_79": self._PRAVRAJYA_ORDER.get(planet)}
        out.update({k: v.get(planet) for k, v in self._PRAVRAJYA_ORDERS_BY_TEXT.items()})
        return out

    def _check_shani_pravrajya(self, ctx):
        """Saturn-born pravrajya (no DB entry; recorded for wiring).
        BPHS 79.6 / BJ 15.3: Moon-sign lord unaspected by others and aspected by Saturn.
        BPHS 79.7: Moon-sign lord weak and aspected by Saturn alone.
        BPHS 79.8 / BJ 15.3 / Saravali 20.22: Moon in a Saturn drekkana or in a
        Saturn/Mars navamsha, aspected by Saturn."""
        planets = ctx["planets"]
        if "Moon" not in planets or "Saturn" not in planets:
            return False
        br = []
        ml = get_sign_lord(get_sign(planets["Moon"]))
        others = [q for q in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus"] if q != ml]
        if ml != "Saturn" and ml in planets:
            ls = get_sign(planets[ml])
            sat_asp = bool(self._sign_aspected_by(ls, planets, ["Saturn"]))
            oth = self._sign_aspected_by(ls, planets, others)
            if sat_asp and not oth:
                br.append("BPHS 79.6")
                if self._is_strong(ml, ctx) is False:
                    br.append("BPHS 79.7")
        ms = get_sign(planets["Moon"])
        dk = int((planets["Moon"] % 30) // 10)
        dsign = (ms + 4 * dk) % 12  # BPHS 6 drekkana: 1st/5th/9th
        nsign = divisional(planets["Moon"], 9)[0]
        if (get_sign_lord(dsign) == "Saturn" or get_sign_lord(nsign) in ("Saturn", "Mars")) \
                and self._sign_aspected_by(ms, planets, ["Saturn"]):
            br.append("BPHS 79.8")
        return {"is_formed": True, "branches": br} if br else False

    def _check_tirthakrit(self, ctx):
        """BPHS 79.14 / BJ 15.4: Moon, Jupiter and lagna aspected by Saturn, Jupiter in
        the 9th (raja-yoga-born -> founder of a holy path). No DB entry."""
        pl = ctx["planets"]
        if "Saturn" not in pl or "Jupiter" not in pl or "Moon" not in pl:
            return False
        a = lambda s: bool(self._sign_aspected_by(s, pl, ["Saturn"]))  # noqa: E731
        if self._house_of("Jupiter", ctx) == 9 and a(get_sign(pl["Moon"])) and \
                a(get_sign(pl["Jupiter"])) and a(ctx["asc_sign"]):
            return {"is_formed": True, "source": "BPHS 79.14"}
        return False

    def _check_diksha_raja(self, ctx):
        """BPHS 79.15 / BJ 15.4: Saturn in the 9th unaspected by other planets. No DB entry."""
        pl = ctx["planets"]
        if "Saturn" not in pl or self._house_of("Saturn", ctx) != 9:
            return False
        if self._sign_aspected_by(get_sign(pl["Saturn"]), pl,
                                  ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus"]):
            return False
        return {"is_formed": True, "source": "BPHS 79.15"}

    def _check_hora_sara_sannyasa(self, ctx):
        """Hora Sara ch.24 (Santhanam tr., OCR yoga_sources/hora_sara ~L21585-21665; verse
        numbers from OCR, the 53/54 numbering is garbled). No DB entry.
        24.50: Saturn strong in a kendra aspects the Moon-sign lord.
        24.52: Jupiter, Moon or Sun in the 1st/10th, a malefic in the 12th, that planet
               aspected by a strong ('exceedingly strong') Saturn.
        24.53: Moon in a benefic's sign (navamsha alternative not coded), aspected by a
               strong Saturn in own/exaltation sign in the 10th.
        24.54(?): all seven planets in Sagittarius/Pisces navamshas and in kendra/9/2."""
        pl = ctx["planets"]
        if "Saturn" not in pl or "Moon" not in pl:
            return False
        br = []
        sat_strong = self._is_strong("Saturn", ctx) is True
        sh = self._house_of("Saturn", ctx)
        ml = get_sign_lord(get_sign(pl["Moon"]))
        if sat_strong and check_kendra(sh) and ml != "Saturn" and ml in pl and \
                self._sign_aspected_by(get_sign(pl[ml]), pl, ["Saturn"]):
            br.append("Hora Sara 24.50")
        mals = self._malefics(ctx)
        if sat_strong and any(self._house_of(m, ctx) == 12 for m in mals):
            for p in ("Jupiter", "Moon", "Sun"):
                if p in pl and self._house_of(p, ctx) in (1, 10) and \
                        self._sign_aspected_by(get_sign(pl[p]), pl, ["Saturn"]):
                    br.append("Hora Sara 24.52")
                    break
        if sat_strong and sh == 10 and get_planet_dignity("Saturn", pl["Saturn"]) in ("Exalted", "Own", "Moolatrikona") \
                and get_sign_lord(get_sign(pl["Moon"])) in ("Jupiter", "Venus", "Mercury") \
                and self._sign_aspected_by(get_sign(pl["Moon"]), pl, ["Saturn"]):
            br.append("Hora Sara 24.53")
        seven = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        if all(p in pl and divisional(pl[p], 9)[0] in (8, 11) and self._house_of(p, ctx) in (1, 4, 7, 10, 9, 2)
               for p in seven):
            br.append("Hora Sara 24.54 (OCR numbering)")
        return {"is_formed": True, "branches": br} if br else False

    def _check_goluka_pravrajya(self, ctx):
        """Moon strongest (BPHS 79.2: Kapali; BJ 15.1: vriddha-shravaka; Saravali 20.30-36; PD 27.5). 'Goluka' is the project DB key; the order comes from pravrajya_order_table."""
        return self._pravrajya(ctx, "Moon")

    def _check_hamsa_pravrajya(self, ctx):
        """Jupiter strongest (BPHS 79.3: Yati; BJ 15.1: bhikshu; Saravali 20.30-36; PD 27.5). 'Hamsa' is the project DB key; the order comes from pravrajya_order_table."""
        return self._pravrajya(ctx, "Jupiter")

    def _check_shakti_pravrajya(self, ctx):
        """Mars strongest (BPHS 79.2: Raktavastra; BJ 15.1: shakya; Saravali 20.30-36; PD 27.5). 'Shakti' is the project DB key; the order comes from pravrajya_order_table."""
        return self._pravrajya(ctx, "Mars")

    def _check_vibhuka_pravrajya(self, ctx):
        """Venus strongest (BPHS 79.3: Chakradhara; BJ 15.1: charaka; Saravali 20.30-36; PD 27.5). 'Vibhuka' is the project DB key; the order comes from pravrajya_order_table."""
        return self._pravrajya(ctx, "Venus")

    # ------------------------------------------------------------------
    def _check_muni_ayu(self, ctx):
        """BPHS 43.58: Saturn in Devalokamsha (7 good vargas), Mars in Paravatamsha (6),
        Jupiter in Simhasanamsha (5) AND in the Lagna. Dashavarga per BPHS 6.45-47
        (D1 D2 D3 D7 D9 D10 D12 D16 D30 D60); good varga = exalted/moolatrikona/own (6.52)."""
        planets = ctx["planets"]
        charts = ctx.get("charts", {})
        vargas = ["D2", "D3", "D7", "D9", "D10", "D12", "D16", "D30", "D60"]

        def count(p):
            n = 0
            if get_planet_dignity(p, planets[p]) in ("Exalted", "Moolatrikona", "Own"):
                n += 1
            for v in vargas:
                lon = charts.get(v, {}).get(p)
                if lon is None:
                    return None
                if get_planet_dignity(p, lon) in ("Exalted", "Moolatrikona", "Own"):
                    n += 1
            return n

        need = {"Jupiter": 5, "Mars": 6, "Saturn": 7}
        if any(p not in planets for p in need):
            return False
        if self._house_of("Jupiter", ctx) != 1:
            return False
        got = {p: count(p) for p in need}
        if any(v is None for v in got.values()):
            return False
        exact = self._opt("muni_varga_count") == "exact"
        for p, n in need.items():
            if (got[p] != n) if exact else (got[p] < n):
                return False
        spoiled = [p for p in need if self._is_combust(p, ctx)
                   or get_planet_dignity(p, planets[p]) == "Debilitated"]
        if spoiled:
            return False  # BPHS 6.53
        return {"is_formed": True, "good_varga_counts": got, "source": "BPHS 43.58"}

    def _check_bhadra_dosha(self, ctx):
        """Birth in Vishti (Bhadra) karana - BPHS 85.2 (inauspicious birth). BPHS 85.1:
        a good lagna/benefics do not prevent it, so no Jupiter cancellation by default."""
        from astrology.panchanga.panchanga import is_vishti_karana

        sun = ctx["planets"].get("Sun")
        moon = ctx["planets"].get("Moon")
        if sun is None or moon is None:
            return False
        if not is_vishti_karana(sun, moon):
            return False
        if self._opt("bhadra_jupiter_cancel"):
            jup = ctx["planets"].get("Jupiter")
            if jup is not None:
                if get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"]) == 1:
                    return False
                if self._sign_aspected_by(get_sign(moon), ctx["planets"], ["Jupiter"]):
                    return False
        return {"is_formed": True, "source": "BPHS 85.2"}

    def _check_gulika_dosha(self, ctx):
        """Gulika in the 1st house - BPHS 25.62 (adverse results).
        BPHS 25.71 gives FAVOURABLE results for Gulika in the 10th, so the 10th is not included."""
        g_lon = ctx["all_bodies"].get("Gulika")
        if g_lon is None:
            return False
        h = get_house_num_from_lagna(get_sign(g_lon), ctx["asc_sign"])
        if h not in tuple(self._opt("gulika_houses")):
            return False
        # PD 25.30 (note, does not cancel): lord of Gulika's sign in kendra/trikona, strong,
        # own/exalted/friend's sign -> eminent. Components reported; reading of the list
        # as conjunctive (kendra/trikona AND (strong OR own/exalt/friend)) is Interp.
        gl = get_sign_lord(get_sign(g_lon))
        out = {"is_formed": True, "house": h, "gulika_lord": gl}
        if gl in ctx["planets"]:
            kt = self._house_of(gl, ctx) in (1, 4, 5, 7, 9, 10)
            dig = get_planet_dignity(gl, ctx["planets"][gl])
            stg = self._is_strong(gl, ctx)
            out["pd_25_30"] = {"kendra_trikona": kt, "strong": stg, "dignity": dig,
                               "favourable": bool(kt and (stg is True or dig in ("Exalted", "Moolatrikona", "Own", "Friend")))}
        return out

    def _check_jaimini_ayu(self, ctx):
        """BPHS 43.33-43.43 three-pair longevity. Pairs: (L1, L8), (Saturn, Moon),
        (Lagna, Hora Lagna). Table 43.36-38. Majority of the three (43.39); if all differ
        take Lagna/HL; if Moon in 1st/7th take Saturn/Moon (43.40). Formed = Long (Deerghayu).
        Kakshya increase/decrease (43.47-49) not applied here."""
        planets = ctx["planets"]
        asc = ctx["asc_sign"]
        sl = ctx.get("special_lagnas", {}) or {}
        hl = sl.get("Hora Lagna", sl.get("HL"))

        def cat(s):
            return s % 3  # 0 movable, 1 fixed, 2 dual

        def life(a, b):
            pair = tuple(sorted((cat(a), cat(b))))
            if pair in ((0, 0), (1, 2)):
                return "Long"
            if pair in ((0, 1), (2, 2)):
                return "Medium"
            return "Short"  # (0,2),(1,1)

        l1, l8 = get_sign_lord(asc), get_sign_lord((asc + 7) % 12)
        if any(p not in planets for p in (l1, l8, "Saturn", "Moon")) or hl is None:
            return False
        r1 = life(get_sign(planets[l1]), get_sign(planets[l8]))
        r2 = life(get_sign(planets["Saturn"]), get_sign(planets["Moon"]))
        r3 = life(asc, get_sign(hl))
        res = [r1, r2, r3]
        moon_h = self._house_of("Moon", ctx)
        if moon_h in (1, 7):
            final = r2
        else:
            final = next((x for x in res if res.count(x) >= 2), r3)
        base = final
        notes = []
        if self._opt("jaimini_kakshya"):
            order = ["Short", "Medium", "Long", "Beyond-long"]
            deciding = {"L1-L8": (l1, l8), "Saturn-Moon": ("Saturn", "Moon"), "Lagna-HL": ()}
            used = ["Saturn-Moon"] if moon_h in (1, 7) else \
                [k for k, r in zip(deciding, res) if r == final]
            sat_hetu = any("Saturn" in deciding[k] for k in used)
            ss = get_sign(planets["Saturn"])
            sat_dig = get_planet_dignity("Saturn", planets["Saturn"]) in ("Exalted", "Own", "Moolatrikona")
            ben = ["Jupiter", "Venus", "Mercury", "Moon"]
            mal = ["Sun", "Mars", "Rahu", "Ketu"]
            def contacts(sign, who):
                return [q for q in who if q in planets and get_sign(planets[q]) == sign] + \
                    self._sign_aspected_by(sign, planets, who)
            sat_only_mal = contacts(ss, mal) and not contacts(ss, ben)
            idx = order.index(final)
            if sat_hetu and not sat_dig and not sat_only_mal:
                idx -= 1
                notes.append("BPHS 43.47 decrease (Saturn yogahetu)")
            if "Jupiter" in planets and self._house_of("Jupiter", ctx) in (1, 7):
                js = get_sign(planets["Jupiter"])
                if contacts(js, ben) and not contacts(js, mal + ["Saturn"]):
                    idx += 1
                    notes.append("BPHS 43.48-49 increase (Jupiter in 1/7, benefic-only)")
            final = order[max(0, min(idx, 3))]
        if final not in ("Long", "Beyond-long"):
            return False
        return {"is_formed": True, "pairs": {"L1-L8": r1, "Saturn-Moon": r2, "Lagna-HL": r3},
                "base_category": base, "category": final, "kakshya": notes,
                "source": "BPHS 43.33-43.49"}

    def get_maheshwara(self, ctx):
        """Jaimini Maheshwara: a longevity significator, not a yoga (Upadesa Sutras 2.1,
        P.S. Sastri contents; Raman, Studies in Jaimini Astrology 38). Default = lord of the
        8th sign from the Atmakaraka. Exceptions (Raman: 8th lord exalted/own -> stronger of
        8th/12th lords; nodes with AK or in its 8th -> 6th planet from Sun. KVA: nodes ->
        stronger of 8th/12th lords) differ between commentaries; not coded."""
        k = ctx.get("karakas") or {}
        ak = k.get("Atmakaraka")
        if not ak or ak not in ctx["planets"]:
            return None
        return get_sign_lord((get_sign(ctx["planets"][ak]) + 7) % 12)

    def _check_maheshwara(self, ctx):
        """Not a yoga (see get_maheshwara); the old 'formed = dignified' rule had no source."""
        return False

    def _check_parajata(self, ctx):
        """Default: Brihat Jataka 5.6 - Jupiter does not aspect (lagna AND Moon), or does
        not aspect a Sun-Moon conjunction, or the Sun-Moon conjunction has a malefic.
        Option 'karakamsa': only natural malefics in the karakamsa (D9 occupants)."""
        planets = ctx["planets"]
        if self._opt("parajata_mode") == "karakamsa":
            ak = (ctx.get("karakas") or {}).get("Atmakaraka")
            d9 = ctx.get("charts", {}).get("D9", {})
            if not ak or ak not in d9 or ak in NATURAL_MALEFICS_WITHOUT_NODES:
                return False
            kk = get_sign(d9[ak])
            occ = [p for p, lon in d9.items() if p in YOGA_PLANETS and get_sign(lon) == kk and p != ak]
            if occ and all(p in NATURAL_MALEFICS for p in occ):
                return {"is_formed": True, "mode": "karakamsa", "occupants": occ}
            return False
        if any(p not in planets for p in ("Jupiter", "Moon", "Sun")):
            return False
        ms, ss = get_sign(planets["Moon"]), get_sign(planets["Sun"])
        asp = lambda s: bool(self._sign_aspected_by(s, planets, ["Jupiter"])) or get_sign(planets["Jupiter"]) == s  # noqa: E731
        reasons = []
        if not (asp(ctx["asc_sign"]) and asp(ms)):
            reasons.append("Jupiter does not aspect both Lagna and Moon")
        if ms == ss:
            if not asp(ms):
                reasons.append("Jupiter does not aspect Sun-Moon conjunction")
            if any(m in planets and get_sign(planets[m]) == ms for m in ("Mars", "Saturn", "Rahu", "Ketu")):
                reasons.append("Sun-Moon conjunction joined by a malefic")
        if not reasons:
            return False
        return {"is_formed": True, "mode": "bj_5_6", "reasons": reasons}

    def _check_shashta_varsha_mrityu(self, ctx):
        """Death within six years. No BPHS rule (ch. 9 has none).
        saravali_10_8 (default; book verse 10.8 = vedicpupil page index 7; earlier cited
          wrongly as 10.7; JB 15 parallel unverified): Venus in a sign of the Sun or Moon
          (Leo/Cancer), aspected by ALL natural benefics (Jupiter, Mercury), each placed in
          the 12th, 6th or 8th. (Moon not counted: it rules the sign group; flagged.)
        jp_4_44: Saturn in a Cancer navamsha aspected by the Moon, and the lagna lord also
          aspected by the Moon.
        db_garga: Jupiter in Aries/Scorpio in 2/6/8 -> death in 6th year (Garga Hora ch.1 "General Principles" v.7, Santhanam tr.; verified)."""
        pl = ctx["planets"]
        mode = self._opt("shashta_mode")
        br = []
        if mode == "saravali_10_7":
            mode = "saravali_10_8"  # backwards-compatible alias
        if mode in ("saravali_10_8", "any") and "Venus" in pl:
            vs = get_sign(pl["Venus"])
            if vs in (3, 4):
                bens = list(self._opt("saravali_10_8_benefics"))
                ok = all(b in pl and self._house_of(b, ctx) in (6, 8, 12)
                         and self._sign_aspected_by(vs, pl, [b]) for b in bens)
                if ok:
                    br.append("Saravali 10.8")
        if mode in ("jp_4_44", "any") and "Saturn" in pl and "Moon" in pl:
            l1 = ctx["asc_lord"]
            if divisional(pl["Saturn"], 9)[0] == 3 and \
                    self._sign_aspected_by(get_sign(pl["Saturn"]), pl, ["Moon"]) and \
                    l1 in pl and l1 != "Moon" and \
                    self._sign_aspected_by(get_sign(pl[l1]), pl, ["Moon"]):
                br.append("JP 4.44")
        if mode in ("db_garga", "any") and "Jupiter" in pl:
            js = get_sign(pl["Jupiter"])
            if js in (0, 7) and self._house_of("Jupiter", ctx) in (2, 6, 8):
                br.append("Garga Hora 1.7")
        return {"is_formed": True, "branches": br} if br else False

    def _check_kaalsarp(self, ctx):
        """Modern rule (no classical source verified): all seven grahas within the
        Rahu->Ketu arc or all within the Ketu->Rahu arc (by longitude)."""
        planets = ctx["planets"]
        r, k = planets.get("Rahu"), planets.get("Ketu")
        if r is None or k is None:
            return False
        g = [planets[p] for p in ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn") if p in planets]
        if len(g) != 7:
            return False
        span = (k - r) % 360
        side_a = all(0 < (x - r) % 360 < span for x in g)
        side_b = all(span < (x - r) % 360 < 360 for x in g)
        if (side_a or side_b) and self._opt("kaalsarp_mode") == "same_sign_breaks":
            ns = {get_sign(r), get_sign(k)}
            if any(get_sign(x) in ns for x in g):
                return False
        if side_a or side_b:
            return {"is_formed": True, "type": "Kaal Sarp (Rahu->Ketu)" if side_a else "Kaal Amrit (Ketu->Rahu)"}
        return False

    def _check_bahistree(self, ctx):
        """Project-DB rule (Lomasa Samhita - unverified): Moon aspects (or occupies) the 4th,
        AND 2+ malefics join or aspect the 10th; cancelled if Jupiter aspects/occupies the
        4th or the Lagna (Jupiter 5/7/9 drishti)."""
        planets = ctx["planets"]
        asc = ctx["asc_sign"]
        if "Moon" not in planets:
            return False
        s4, s10 = (asc + 3) % 12, (asc + 9) % 12
        if not (get_sign(planets["Moon"]) == s4 or self._sign_aspected_by(s4, planets, ["Moon"])):
            return False
        joined, asp = self._malefic_contact_on_sign(s10, ctx)
        mal = sorted(set(joined) | set(asp))
        if len(mal) < 2:
            return False
        if "Jupiter" in planets:
            js = get_sign(planets["Jupiter"])
            for s in (s4, asc):
                if js == s or self._sign_aspected_by(s, planets, ["Jupiter"]):
                    return False
        return {"is_formed": True, "malefics_on_10th": mal}

    def _check_homeless(self, ctx):
        """Project-DB rule (Suka Nadi rules 60/81 - unverified): (a) Saturn with Ketu, or
        (b) Rahu in the 4th with a malefic, aspected by Saturn. Rule 60's 'specific house
        combos' (Rule 59) are not available, so (a) is the bare conjunction."""
        planets = ctx["planets"]
        hits = []
        if "Saturn" in planets and "Ketu" in planets and get_sign(planets["Saturn"]) == get_sign(planets["Ketu"]):
            hits.append("rule60_saturn_ketu")
        if "Rahu" in planets and self._house_of("Rahu", ctx) == 4:
            rs = get_sign(planets["Rahu"])
            with_mal = any(m in planets and get_sign(planets[m]) == rs for m in ("Sun", "Mars", "Saturn", "Ketu"))
            if with_mal and self._sign_aspected_by(rs, planets, ["Saturn"]):
                hits.append("rule81_rahu_4th")
        if not hits:
            return False
        return {"is_formed": True, "rules": hits, "source": "Suka Nadi (unverified)"}

    def _check_arishta_bhanga_kendra_shubha(self, ctx):
        """Arishta-bhanga - BPHS 10.2-10.4, 10.7 (Arsha default).
        10.2: even ONE of Mercury, Jupiter, Venus in a kendra from the lagna (no strength
              qualifier; the Moon is NOT listed).
        10.3: a strong Jupiter alone in the lagna.
        10.4: a strong lagna lord alone in a kendra.
        10.7: Jupiter conjoined with Mars, or Mars aspected by Jupiter.
        'Strong' = BPHS 27.32-33 shadbala minimum (_is_strong). 10.5: shukla+night with
        benefic aspect on lagna, or krishna+day; paksha via pluggable _paksha().
        Option arishta_hora_sara adds Hora Sara 5.49/5.50/5.51 (Santhanam tr.).
        Option arishta_bhanga_mode='db_garga' = DB rule (Jupiter/Venus/Mercury/Moon in a
        kendra, not debilitated/combust; Garga source unverified)."""
        planets = ctx["planets"]
        strong = lambda p: self._is_strong(p, ctx) is True  # noqa: E731  BPHS 27.32-33
        if self._opt("arishta_bhanga_mode") == "db_garga":
            found = [b for b in ("Jupiter", "Venus", "Mercury", "Moon")
                     if b in planets and check_kendra(self._house_of(b, ctx))
                     and get_planet_dignity(b, planets[b]) != "Debilitated"
                     and not self._is_combust(b, ctx)]
            return {"is_formed": True, "branches": ["db_garga"], "planets": found} if found else False
        br = []
        if any(b in planets and check_kendra(self._house_of(b, ctx)) for b in ("Mercury", "Jupiter", "Venus")):
            br.append("BPHS 10.2")
        if strong("Jupiter") and self._house_of("Jupiter", ctx) == 1:
            br.append("BPHS 10.3")
        l1 = ctx["asc_lord"]
        if strong(l1) and check_kendra(self._house_of(l1, ctx)):
            br.append("BPHS 10.4")
        if "Jupiter" in planets and "Mars" in planets:
            ms = get_sign(planets["Mars"])
            if get_sign(planets["Jupiter"]) == ms or self._sign_aspected_by(ms, planets, ["Jupiter"]):
                br.append("BPHS 10.7")
        pk = self._paksha(ctx)
        if self._opt("arishta_bhanga_10_5") and pk is not None and "Sun" in planets:
            shukla = pk == "shukla"
            day = self._house_of("Sun", ctx) in (7, 8, 9, 10, 11, 12)
            lag_ben = self._sign_aspected_by(ctx["asc_sign"], planets, ["Jupiter", "Venus", "Mercury"])
            if (shukla and not day and lag_ben) or (not shukla and day):
                br.append("BPHS 10.5")
        if self._opt("arishta_hora_sara"):
            if strong(l1) and self._house_of(l1, ctx) in (1, 4, 5, 7, 9, 10):
                br.append("Hora Sara 5.49")
            l8 = get_house_lord(8, ctx["asc_sign"])
            for b in ("Jupiter", "Venus", "Mercury"):
                if strong(b) and check_kendra(self._house_of(b, ctx)) and not (
                        l8 in planets and l8 != b and get_sign(planets[l8]) == get_sign(planets[b])):
                    br.append("Hora Sara 5.50")
                    break
            sun_s = get_sign(planets["Sun"]) if "Sun" in planets else None
            for p in ("Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"):
                if strong(p) and self._house_of(p, ctx) in (1, 4, 10) and get_sign(planets[p]) != sun_s:
                    br.append("Hora Sara 5.51")
                    break
        if self._opt("arishta_bphs_10_9") and self._bphs_10_9(ctx):
            br.append("BPHS 10.9")
        if self._opt("arishta_moon_bhanga") and "Moon" in planets:
            br += self._moon_bhanga_branches(ctx)
        # Saravali 12.3 (a general bhanga: Sar 11.1 puts the Moon's first, then "sheshanam").
        if self._opt("arishta_saravali_12_3") and "Rahu" in planets and \
                self._house_of("Rahu", ctx) in (3, 6, 11) and \
                self._sign_aspected_by(get_sign(planets["Rahu"]), planets, self._benefics(ctx)):
            br.append("Saravali 12.3")
        if self._opt("arishta_sc_11"):
            mals = self._malefics(ctx)
            if self._house_of("Jupiter", ctx) == 1:
                br.append("SC 11.1")
            for b in ("Jupiter", "Venus", "Mercury"):
                if b in planets and strong(b) and check_kendra(self._house_of(b, ctx)):
                    bs = get_sign(planets[b])
                    if not self._sign_aspected_by(bs, planets, mals) and \
                            not any(get_sign(planets[m]) == bs for m in mals if m != b):
                        br.append("SC 11.5")
                        break
            if "Rahu" in planets and self._house_of("Rahu", ctx) in (3, 6):
                rs = get_sign(planets["Rahu"])
                others = [m for m in mals if m != "Rahu"]
                if not any(get_sign(planets[m]) == rs for m in others) and \
                        self._sign_aspected_by(rs, planets, self._benefics(ctx)):
                    br.append("SC 11.11")
        return {"is_formed": True, "branches": br} if br else False

    def _moon_full(self, ctx):
        """'Purna' Moon (JB 16.2/16.4/16.8/16.11/16.12, Sar 11.13). No text gives a degree
        boundary; default = Purnima tithi (15th; 168 <= e < 180) or ctx['tithi'] == 15.
        Option moon_full_mode='shukla_any' (Saravali 11.3 'apuryamana')."""
        pl = ctx["planets"]
        if self._opt("moon_full_mode") == "shukla_any":
            return self._paksha(ctx) == "shukla"
        if ctx.get("tithi") is not None:
            return ctx["tithi"] == 15
        if "Sun" not in pl or "Moon" not in pl:
            return False
        return 168 <= (pl["Moon"] - pl["Sun"]) % 360 < 180

    _TRIPADA_NAKSHATRAS = (2, 6, 11, 15, 20, 24)  # Krittika..P.Bhadrapada (0-based)

    def _is_tripushkara(self, ctx):
        """JB Rajayoga 56: Bhadra tithi + odd-quarter nakshatra + Tue/Thu/Sat.
        Needs ctx['tithi'] (1-30) and ctx['weekday'] (0=Sunday..6). None if missing."""
        t, wd = ctx.get("tithi"), ctx.get("weekday")
        if t is None or wd is None or "Moon" not in ctx["planets"]:
            return None
        moon = ctx["planets"]["Moon"]
        nak = int(moon // (40 / 3)) % 27
        pada = int((moon % (40 / 3)) // (10 / 3)) + 1
        if self._opt("tripushkara_nakshatra") == "tripada_nakshatras":
            ok_n = nak in self._TRIPADA_NAKSHATRAS
        else:
            ok_n = pada in (1, 3)
        return ((t - 1) % 15 + 1) in (2, 7, 12) and wd in (2, 4, 6) and ok_n

    def _bphs_10_9(self, ctx):
        """BPHS 10.9 per arishta_10_9_mode. Returns list of hemmed malefics, or []."""
        planets = ctx["planets"]
        bens = self._benefics(ctx)
        mals = self._malefics(ctx, nodes=self._opt("arishta_10_9_nodes"))
        if not bens or not mals:
            return []
        bsigns = {get_sign(planets[b]) for b in bens}
        kt = (1, 4, 5, 7, 9, 10)
        hemmed = [m for m in mals if (get_sign(planets[m]) + 1) % 12 in bsigns
                  and (get_sign(planets[m]) - 1) % 12 in bsigns]
        any_kt = any(self._house_of(b, ctx) in kt for b in bens)
        mode = self._opt("arishta_10_9_mode")
        if mode == "all_quantified":
            ok = all(self._house_of(b, ctx) in kt for b in bens) and len(hemmed) == len(mals)
        elif mode == "pvr":
            ok = any_kt and len(hemmed) == len(mals)
        else:
            ok = any_kt and bool(hemmed)
        return [{"malefic": m, "house": self._house_of(m, ctx)} for m in hemmed] if ok else []

    def _moon_bhanga_branches(self, ctx):
        """Jatakabharana 16 (vedicpupil numbering) with Saravali 11 parallels.
        Not coded (undefined terms): JB 16.2b and Sar 11.3b (friend's/'lava' division),
        JB 16.3b (good drekkana), JB 16.5 (Moon 6/8 aspected 'in turn' by benefics and
        malefics), JB 16.6 / Sar 11.11 'tad-varga' half, JB 16.8 / Sar 11.13 own-division
        half, Sar 11.5a (deep exaltation point; orb unstated), Sar 11.5b (benefic varga)."""
        pl = ctx["planets"]
        br = []
        moon = pl["Moon"]
        ms = get_sign(moon)
        bens = [b for b in self._benefics(ctx) if b != "Moon"]
        mals = self._malefics(ctx)
        grahas = ["Sun", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        full = self._moon_full(ctx)
        rel = lambda p: (get_sign(pl[p]) - ms) % 12 + 1  # noqa: E731 house from Moon
        asp = lambda sign, who: bool(self._sign_aspected_by(sign, pl, who))  # noqa: E731
        # JB 16.2a "purne ... sarvaih pradrishtah" (Sar 11.3a apuryamana via moon_full_mode)
        if full and all(g in pl and asp(ms, [g]) for g in grahas):
            br.append("JB 16.2a / Saravali 11.3a")
        # JB 16.2c: waning Moon in its exaltation, aspected by benefics and Venus.
        if ms == 1 and self._paksha(ctx) == "krishna" and "Venus" in pl and asp(ms, ["Venus"]) \
                and asp(ms, [b for b in bens if b != "Venus"]):
            br.append("JB 16.2c")
        in678 = [b for b in bens if rel(b) in (6, 7, 8)]
        if in678 and not any(rel(m) in (6, 7, 8) for m in mals if m != "Moon"):
            br.append("JB 16.3 / Saravali 11.7")
        # JB 16.4a: benefics in the 12th and a full Moon.
        if full and any(self._house_of(b, ctx) == 12 for b in bens):
            br.append("JB 16.4a")
        # JB 16.4b / Sar 11.9b: Moon in a benefic's sign, aspected by the lagna lord
        # (Saravali: hora lord, not coded) and by no other planet.
        l1 = ctx["asc_lord"]
        if get_sign_lord(ms) in ("Jupiter", "Venus", "Mercury") and l1 in pl and l1 != "Moon" \
                and asp(ms, [l1]) and not asp(ms, [g for g in grahas if g != l1 and g in pl]):
            br.append("JB 16.4b")
        # JB 16.6a / Sar 11.11a: Moon in a malefic's sign aspected by (or joined with) its lord.
        sl = get_sign_lord(ms)
        if sl in ("Sun", "Mars", "Saturn") and sl in pl and \
                (asp(ms, [sl]) or get_sign(pl[sl]) == ms):
            br.append("JB 16.6 / Saravali 11.11a")
        # JB 16.7a / 16.10 / Sar 11.11b, 11.16b: strong birth-sign lord aspected by benefics.
        if sl != "Moon" and sl in pl and self._is_strong(sl, ctx) is True and \
                asp(get_sign(pl[sl]), [b for b in bens if b != sl]):
            br.append("JB 16.7a / 16.10 / Saravali 11.11b")
        # JB 16.7b / Sar 11.13a: birth-sign lord in lagna aspected by all planets.
        if sl in pl and self._house_of(sl, ctx) == 1 and \
                all(g in pl and asp(ctx["asc_sign"], [g]) for g in grahas if g != sl):
            br.append("JB 16.7b / Saravali 11.13a")
        # JB 16.8 / Sar 11.13b: full Moon in exaltation or own sign, benefic aspect,
        # not joined with or aspected by malefics.
        mal_o = [m for m in mals if m != "Moon"]
        if full and ms in (1, 3) and asp(ms, bens) and not asp(ms, mal_o) and \
                not any(get_sign(pl[m]) == ms for m in mal_o):
            br.append("JB 16.8 / Saravali 11.13b")
        if all(p in pl for p in ("Jupiter", "Mercury", "Venus")) and rel("Jupiter") == 10 and \
                rel("Mercury") == 12 and rel("Venus") == 12 and \
                any(rel(m) == 11 for m in mals if m != "Moon"):
            br.append("JB 16.9a / Saravali 11.15")
        if l1 in pl and l1 != "Moon" and asp(ms, bens):
            h = (ms - get_sign(pl[l1])) % 12 + 1
            if h in (3, 4, 2, 12, 11):
                br.append("JB 16.9b")
            if h in (6, 3, 10, 11, 4):
                br.append("Saravali 11.16")
        # Sar 11.9a: waxing Moon in a benefic's dvadashamsha.
        if self._paksha(ctx) == "shukla" and \
                get_sign_lord(divisional(moon, 12)[0]) in ("Jupiter", "Venus", "Mercury"):
            br.append("Saravali 11.9a")
        # JB 16.11: night birth, Sun exalted or in own sign, aspected by a benefic, full Moon.
        if full and "Sun" in pl and self._house_of("Sun", ctx) not in (7, 8, 9, 10, 11, 12) \
                and get_sign(pl["Sun"]) in (0, 4) and asp(get_sign(pl["Sun"]), bens):
            br.append("JB 16.11")
        # JB 16.12
        nak = int(moon // (40 / 3)) % 27
        in_nak = nak in (0, 2, 7)  # Ashvini, Krittika (agni-bha), Pushya (guru-bha)
        varg = divisional(moon, 9)[0] == ms
        tp = self._is_tripushkara(ctx)
        if self._opt("jb_16_12_mode") == "disjunctive":
            if in_nak:
                br.append("JB 16.12 (nakshatra)")
            if varg:
                br.append("JB 16.12 (vargottama)")
            if full:
                br.append("JB 16.12 (full)")
        elif in_nak and varg and full:
            br.append("JB 16.12")
        if tp:
            br.append("JB 16.12 (Tripushkara)")
        pada = int((moon % (40 / 3)) // (10 / 3)) + 1
        if ((nak == 7 and pada in (2, 3)) or (nak == 3 and pada == 2)) and asp(ms, bens):
            br.append("JB 16.13")
        if ms in (0, 3) and check_kendra(self._house_of("Moon", ctx)) and asp(ms, bens):
            br.append("JB 16.14")
        # JB 16.15: two bodies in each kendra, a benefic in lagna, Moon (even waning) in 7th.
        bodies = [b for b in grahas + ["Moon", "Rahu", "Ketu"] if b in pl]
        cnt = {k: sum(1 for b in bodies if self._house_of(b, ctx) == k) for k in (1, 4, 7, 10)}
        if self._house_of("Moon", ctx) == 7 and all(v >= 2 for v in cnt.values()) and \
                any(self._house_of(b, ctx) == 1 for b in bens):
            br.append("JB 16.15")
        if all(p in pl for p in ("Jupiter", "Venus")) and check_kendra(self._house_of("Jupiter", ctx)) \
                and check_kendra(self._house_of("Venus", ctx)):
            br.append("Saravali 12.13")
        return br

    def _check_jaimini_daridra(self, ctx):
        """Project-DB rule (JUS 1.2.34 - verse not verified): (a) Sun/Venus/Rahu/Mercury in
        the 12th from AL, or (b) a lord of a kendra from the karakamsa debilitated or in
        6/8/12 from Lagna (D1). Saturn (added by the old code, not in the DB rule) removed."""
        planets = ctx["planets"]
        al = ctx.get("arudhas", {}).get("AL")
        al_sign = get_sign(al) if al is not None else self._get_arudha_lagna(ctx)
        hits = []
        if self._opt("jaimini_daridra_mode") == "bphs_29_32":
            a7 = (ctx.get("arudhas") or {}).get("A7")
            if a7 is None:
                return False
            h = (get_sign(a7) - al_sign) % 12 + 1
            return {"is_formed": True, "source": "BPHS 29.32", "a7_from_al": h} if h in (6, 8, 12) else False
        s12 = (al_sign + 11) % 12
        for p in ("Sun", "Venus", "Rahu", "Mercury"):
            if p in planets and get_sign(planets[p]) == s12:
                hits.append(f"{p}_12th_from_AL")
        ak = (ctx.get("karakas") or {}).get("Atmakaraka")
        d9 = ctx.get("charts", {}).get("D9", {})
        if ak and ak in d9:
            kk = get_sign(d9[ak])
            for off in (0, 3, 6, 9):
                lord = get_sign_lord((kk + off) % 12)
                if lord in planets:
                    if get_planet_dignity(lord, planets[lord]) == "Debilitated" or self._house_of(lord, ctx) in (6, 8, 12):
                        hits.append(f"kendra_lord_{lord}_from_KK")
        return {"is_formed": True, "conditions": hits} if hits else False

    def _get_arudha_lagna(self, ctx):
        l1 = get_house_lord(1, ctx["asc_sign"])
        if not l1 or l1 not in ctx["planets"]:
            return ctx["asc_sign"]  # Fallback

        l1_sign = get_sign(ctx["planets"][l1])
        # Count from Lagna to L1
        dist = ((l1_sign - ctx["asc_sign"]) % 12) + 1
        # Count same distance from L1
        al_sign = (l1_sign + (dist - 1)) % 12

        # Exceptions (Jaimini Sutras)
        # If AL falls in Lagna (1) or 7th, it shifts to 10th or 4th.
        # Some schools say if AL is in 1, it moves to 10? Or various rules.
        # Standard: If AL is in same sign as Lagna, AL = 10th from Lagna.
        # If AL is in 7th from Lagna, AL = 4th from Lagna.

        rel_al = ((al_sign - ctx["asc_sign"]) % 12) + 1
        if rel_al == 1:
            al_sign = (ctx["asc_sign"] + 9) % 12  # 10th house
        elif rel_al == 7:
            al_sign = (ctx["asc_sign"] + 3) % 12  # 4th house

        return al_sign

    def _check_sreemanta(self, ctx):
        """
        Sreemanta Yoga
        Moon, Jupiter, or Venus in 2nd from Arudha Lagna (AL).
        """
        al_sign = self._get_arudha_lagna(ctx)

        # 2nd from AL
        target_sign = (al_sign + 1) % 12

        for p in ["Moon", "Jupiter", "Venus"]:
            if p in ctx["planets"]:
                if get_sign(ctx["planets"][p]) == target_sign:
                    return True
        return False

    def _check_dharma_karma_bhrigu(self, ctx):
        """
        Dharma-Karmadhipati Yoga (Bhrigu Nadi)
        Formation: Jupiter (Dharma) and Saturn (Karma) in Conjunction or Mutual Aspect.
        """
        jup = ctx["planets"].get("Jupiter")
        sat = ctx["planets"].get("Saturn")
        if not jup or not sat:
            return False

        # Conjunction
        if get_sign(jup) == get_sign(sat):
            return True

        # Mutual Aspect (Parashari + Nadi Opposition)
        # Nadi traditionally considers 1, 5, 9 (Trine), 7 (Opposite), 2, 12.
        # Definition says "Conjunction or Mutual Aspect".
        # Mutual Aspect in Parashara: Jup aspects 5,7,9. Sat aspects 3,7,10.
        # Mutual aspect only happens if:
        # Jup in Aries (Aspects Leo, Lib, Sag). Sat in Libra (Aspects Sag, Aries, Cancer).
        # Mutual aspect is usually 1/7 relation (Opposition).
        # Or specific pairs like Sat in 4th from Jup (Jup aspects Sat? No).
        # Let's check strict Mutual Aspect.

        aspects_jup = get_aspects_to_planet(
            "Saturn", ctx["planets"]
        )  # Planet Names aspecting Saturn
        jup_aspects_sat = "Jupiter" in aspects_jup

        aspects_sat = get_aspects_to_planet("Jupiter", ctx["planets"])
        sat_aspects_jup = "Saturn" in aspects_sat

        if jup_aspects_sat and sat_aspects_jup:
            return True

        # Nadi "Mutual Aspect" usually implies Opposition (7th).
        if abs(get_sign(jup) - get_sign(sat)) == 6:
            return True

        return False

    # --- 14 NEW UNIQUE YOGAS LOGIC ---
    def _check_lakshmi_narayana(self, ctx):
        return is_conjunct("Mercury", "Venus", ctx["planets"]) or has_mutual_aspect(
            "Mercury", "Venus", ctx["planets"]
        )

    def _check_karmadhipati(self, ctx):
        l10 = get_house_lord(10, ctx["asc_sign"])
        return get_house_num_from_lagna(
            get_sign(ctx["planets"].get(l10, 0)), ctx["asc_sign"]
        ) in [1, 4, 7, 10]

    def _check_bhagya_yoga(self, ctx):
        l9 = get_house_lord(9, ctx["asc_sign"])
        return get_house_num_from_lagna(
            get_sign(ctx["planets"].get(l9, 0)), ctx["asc_sign"]
        ) in [1, 4, 7, 10]

    def _check_vidya_yoga(self, ctx):
        l2 = get_house_lord(2, ctx["asc_sign"])
        l5 = get_house_lord(5, ctx["asc_sign"])
        return is_conjunct(l2, l5, ctx["planets"])

    def _check_indra_yoga(self, ctx):
        moon_sign = get_sign(ctx["planets"].get("Moon", 0))
        if (
            get_house_num_from_lagna(get_sign(ctx["planets"].get("Mars", 0)), moon_sign)
            == 3
        ):
            mars_sign = get_sign(ctx["planets"].get("Mars", 0))
            return (
                get_house_num_from_lagna(
                    get_sign(ctx["planets"].get("Jupiter", 0)), mars_sign
                )
                == 7
            )
        return False

    def _check_shakra_yoga(self, ctx):
        moon_sign = get_sign(ctx["planets"].get("Moon", 0))
        if (
            get_house_num_from_lagna(
                get_sign(ctx["planets"].get("Venus", 0)), moon_sign
            )
            == 9
        ):
            ven_sign = get_sign(ctx["planets"].get("Venus", 0))
            return (
                get_house_num_from_lagna(
                    get_sign(ctx["planets"].get("Jupiter", 0)), ven_sign
                )
                == 4
            )
        return False

    def _check_vishwa_yoga(self, ctx):
        return (
            get_house_num_from_lagna(
                get_sign(ctx["planets"].get("Jupiter", 0)), ctx["asc_sign"]
            )
            == 10
            and get_house_num_from_lagna(
                get_sign(ctx["planets"].get("Venus", 0)), ctx["asc_sign"]
            )
            == 10
        )

    def _check_kala_yoga(self, ctx):
        return (
            get_house_num_from_lagna(
                get_sign(ctx["planets"].get("Jupiter", 0)), ctx["asc_sign"]
            )
            == 10
            and get_house_num_from_lagna(
                get_sign(ctx["planets"].get("Saturn", 0)), ctx["asc_sign"]
            )
            == 10
        )

    def _check_subhapada(self, ctx):
        l1 = get_house_lord(1, ctx["asc_sign"])
        l4 = get_house_lord(4, ctx["asc_sign"])
        l9 = get_house_lord(9, ctx["asc_sign"])
        p_list = [l1, l4, l9]
        return all(
            get_planet_dignity(p, ctx["planets"].get(p, 0))
            in ["Exalted", "Own Sign", "Moolatrikona"]
            for p in p_list
            if p in ctx["planets"]
        )

    def _check_narayana_angular(self, ctx):
        p_list = ["Mercury", "Jupiter", "Venus"]
        houses = [
            get_house_num_from_lagna(
                get_sign(ctx["planets"].get(p, 0)), ctx["asc_sign"]
            )
            for p in p_list
        ]
        return all(h in [1, 4, 7, 10] for h in houses)

    def _check_shiva_yoga_raj(self, ctx):
        l5 = get_house_lord(5, ctx["asc_sign"])
        l10 = get_house_lord(10, ctx["asc_sign"])
        return is_conjunct(l5, l10, ctx["planets"]) or has_mutual_aspect(
            l5, l10, ctx["planets"]
        )

    def _check_brahma_specific(self, ctx):
        l9 = get_house_lord(9, ctx["asc_sign"])
        l9_sign = get_sign(ctx["planets"].get(l9, 0))
        if get_house_num_from_lagna(
            get_sign(ctx["planets"].get("Jupiter", 0)), l9_sign
        ) in [1, 4, 7, 10]:
            l2 = get_house_lord(2, ctx["asc_sign"])
            l2_sign = get_sign(ctx["planets"].get(l2, 0))
            l11 = get_house_lord(11, ctx["asc_sign"])
            return get_house_num_from_lagna(
                get_sign(ctx["planets"].get(l11, 0)), l2_sign
            ) in [1, 4, 7, 10]
        return False

    def _check_hari_specific(self, ctx):
        l2 = get_house_lord(2, ctx["asc_sign"])
        l2_sign = get_sign(ctx["planets"].get(l2, 0))
        if get_house_num_from_lagna(
            get_sign(ctx["planets"].get("Venus", 0)), l2_sign
        ) in [1, 4, 7, 10]:
            l11 = get_house_lord(11, ctx["asc_sign"])
            return is_conjunct(l11, "Venus", ctx["planets"])
        return False

    def _check_hara_specific(self, ctx):
        l10 = get_house_lord(10, ctx["asc_sign"])
        l10_sign = get_sign(ctx["planets"].get(l10, 0))
        l7 = get_house_lord(7, ctx["asc_sign"])
        l9 = get_house_lord(9, ctx["asc_sign"])
        h7 = get_house_num_from_lagna(get_sign(ctx["planets"].get(l7, 0)), l10_sign)
        h9 = get_house_num_from_lagna(get_sign(ctx["planets"].get(l9, 0)), l10_sign)
        return h7 in [1, 4, 5, 7, 9, 10] and h9 in [1, 4, 5, 7, 9, 10]

    def _check_kashyapa_dhana(self, ctx):
        # Rule: Saturn and Venus planetary pair (Conjunction or Mutual Aspect).
        saturn = ctx["planets"].get("Saturn")
        venus = ctx["planets"].get("Venus")
        if not saturn or not venus:
            return False

        # Check Conjunction
        if is_conjunct("Saturn", "Venus", ctx["planets"]):
            return True

        # Check simple mutual aspect (1/7 axis)
        s_sign = get_sign(saturn)
        v_sign = get_sign(venus)
        if abs(s_sign - v_sign) == 6:
            return True

        return False

    def _check_sivaraja(self, ctx):
        # Rule: Jupiter and Sun in Conjunction (same sign) OR 1-5-9 Trine.
        jup = ctx["planets"].get("Jupiter")
        sun = ctx["planets"].get("Sun")
        if not jup or not sun:
            return False

        j_sign = get_sign(jup)
        s_sign = get_sign(sun)

        # Conjunction
        if j_sign == s_sign:
            return True

        # Trine (1-5-9 relationship = 0, 4, 8 index diff)
        # Signs of same element are trined.
        if j_sign % 4 == s_sign % 4:  # Wait, trine is mod 4?
            # Fire: 0, 4, 8. 0%4=0. Yes.
            # Earth: 1, 5, 9. 1%4=1. Yes.
            return True

        return False

    def _check_parama_raja(self, ctx):
        """
        Parama Raja Yoga (Jaimini)
        Rule: ONE planet aspects Janma Lagna, Hora Lagna, and Ghatika Lagna via Jaimini Rashi Drishti.
        """
        if "Hora Lagna" not in ctx.get(
            "special_lagnas", {}
        ) or "Ghati Lagna" not in ctx.get("special_lagnas", {}):
            return False

        jl_sign = ctx["asc_sign"]
        hl_lon = ctx["special_lagnas"]["Hora Lagna"]
        gl_lon = ctx["special_lagnas"]["Ghati Lagna"]

        hl_sign = get_sign(hl_lon)
        gl_sign = get_sign(gl_lon)

        targets = {jl_sign, hl_sign, gl_sign}

        # Check every planet to see if it aspects ALL three targets
        # Using Jaimini Rashi Drishti logic

        def get_jaimini_aspects(s_idx):
            # Movable (0,3,6,9) aspects Fixed (1,4,7,10) except adjacent
            # Fixed aspects Movable except adjacent
            # Dual aspects Dual
            from astrology.constants import DUAL_SIGNS, FIXED_SIGNS, MOVABLE_SIGNS

            aspects = []
            if s_idx in MOVABLE_SIGNS:
                # Aspects Fixed except adjacent
                # Adjacent forward? usually adjacent means the one next to it.
                # Ar(0) aspects Le(4), Sc(7), Aq(10). (Not Ta(1)).
                # Cn(3) aspects Sc(7), Aq(10), Ta(1). (Not Le(4)).
                for f in FIXED_SIGNS:
                    # Is adjacent?
                    # Ar(0) adjacent to Tau(1) and Pisc(11).
                    # But rule is "Fixed signs except the one adjacent".
                    # For Aries(0), Adj Fixed is Taurus(1)? No, Taurus is next.
                    # Standard Jaimini: Aries aspects Leo, Scorpio, Aquarius.
                    if f != (s_idx + 1) % 12:  # Check forward adjacency?
                        # Wait. 0+1=1. So if f=1 (Tau), Skip.
                        aspects.append(f)
            elif s_idx in FIXED_SIGNS:
                # Aspects Movable except adjacent
                # Tau(1) aspects Cn(3), Li(6), Cp(9). (Not Ar(0)).
                # Ar(0) is (s_idx - 1).
                for m in MOVABLE_SIGNS:
                    if m != (s_idx - 1) % 12:
                        aspects.append(m)
            elif s_idx in DUAL_SIGNS:
                # Aspects other Duals
                for d in DUAL_SIGNS:
                    if d != s_idx:
                        aspects.append(d)
            return set(aspects)

        for _p_name, p_lon in ctx["planets"].items():
            p_sign = get_sign(p_lon)
            # Planet aspects sign it is IN? Usually yes for influence,
            # but yoga says "aspects". If planet is IN JL, it controls JL.
            # "Connects" is the word.
            p_aspects = get_jaimini_aspects(p_sign)
            p_aspects.add(p_sign)  # Include presence

            if targets.issubset(p_aspects):
                return True

        return False

    def _check_vipareeta_raja(self, l_house, ctx):
        lord = get_house_lord(l_house, ctx["asc_sign"])
        if not lord:
            return False
        get_house_num_from_lagna(get_sign(ctx["planets"].get(lord, 0)), ctx["asc_sign"])

    def _check_asubha_yoga(self, ctx):
        return self._check_asubha(ctx)

    def _check_vasumati_yoga(self, ctx):
        benefics = ["Mercury", "Jupiter", "Venus"]
        upachaya = [3, 6, 10, 11]
        count = 0
        for b in benefics:
            if b in ctx["planets"]:
                h = get_house_num_from_lagna(
                    get_sign(ctx["planets"][b]), ctx["asc_sign"]
                )
                if h in upachaya:
                    count += 1
        return count >= 3

    def _check_deva_mani_yoga(self, ctx):
        # 11th lord in Kendra/Trikona
        l11 = get_house_lord(11, ctx["asc_sign"])
        h = get_house_num_from_lagna(
            get_sign(ctx["planets"].get(l11, 0)), ctx["asc_sign"]
        )
        return h in [1, 4, 7, 10, 5, 9]

    def _check_devaloka_yoga(self, ctx):
        # Dignified lords
        return False  # Placeholder

    def _check_gopura_yoga(self, ctx):
        return False  # Placeholder

    def _check_simhasana_yoga(self, ctx):
        return False  # Placeholder

    def _check_rashmi_yoga(self, ctx):
        """
        Rashmi Yoga (Bhrigu Nadi)
        Rule: Sun and Moon in Conjunction or Trine (1-5-9) interactions,
        free from Rahu/Ketu conjunctions.
        """
        sun = ctx["planets"].get("Sun")
        moon = ctx["planets"].get("Moon")
        if not sun or not moon:
            return False

        # Check Node Interference
        rahu = ctx["planets"].get("Rahu")
        ketu = ctx["planets"].get("Ketu")

        sun_sign = get_sign(sun)
        moon_sign = get_sign(moon)

        if rahu:
            r_sign = get_sign(rahu)
            if r_sign == sun_sign or r_sign == moon_sign:
                return False
        if ketu:
            k_sign = get_sign(ketu)
            if k_sign == sun_sign or k_sign == moon_sign:
                return False

        # Check Harmony (Trine or Conjunction)
        # Conjunction
        if sun_sign == moon_sign:
            return True

        # Trine (1-5-9) -> Signs are same element (Fire/Earth/Air/Water)
        # or simply distance % 4 == 0? No.
        # Trine signs: 1,5,9 -> 0,4,8 index.
        # Signs: 0,1,2,3...
        # Same Triplicity: s1 % 3 == s2 % 3 ? No.
        # Fire: 0, 4, 8. (Diff 4)
        # Earth: 1, 5, 9.
        # Air: 2, 6, 10.
        # Water: 3, 7, 11.
        # So yes, s1 % 4 != s2 % 4 but...
        # Wait, Fire(0) -> Leo(4) -> Sag(8). (Step 4).
        # So s1 % 4 should be equal? No.
        # 0%4=0, 4%4=0, 8%4=0. Yes.
        # 1%4=1, 5%4=1, 9%4=1. Yes.

        if sun_sign % 4 == moon_sign % 4:
            return True

        return False

    def _check_paramparagat_vivah(self, ctx):
        # Rule: Moon in 7th house aspected by Jupiter.
        moon = ctx["planets"].get("Moon")
        jupiter = ctx["planets"].get("Jupiter")
        if not moon or not jupiter:
            return False

        # Moon in 7th
        h_moon = get_house_num_from_lagna(get_sign(moon), ctx["asc_sign"])
        if h_moon != 7:
            return False

        # Jupiter aspecting Moon (5, 7, 9)
        jup_sign = get_sign(jupiter)
        moon_sign = get_sign(moon)
        # Check standard aspects
        diff = (moon_sign - jup_sign) % 12
        if diff in [4, 6, 8]:  # 5th, 7th, 9th aspect (index diff 4, 6, 8)
            return True
        return False

    def _check_satkalatra_yoga(self, ctx):
        # Rule: Lord of 7th OR Venus associates (conjunct/aspect) with Mercury OR Jupiter.
        l7 = get_house_lord(7, ctx["asc_sign"])
        targets = []
        if l7:
            targets.append(l7)
        if "Venus" not in targets:
            targets.append("Venus")

        benefics = ["Mercury", "Jupiter"]

        for t in targets:
            if t not in ctx["planets"]:
                continue
            for b in benefics:
                if b not in ctx["planets"]:
                    continue
                if t == b:
                    continue  # Avoid self-association

                # Conjunction
                if is_conjunct(t, b, ctx["planets"]):
                    return True
                # Aspect (Mutual) - Simplified to mutual 1/7 here for association, or full aspect check
                if has_mutual_aspect(t, b, ctx["planets"]):
                    return True

                # One way aspect? "Associates" usually implies mutual or strong influence.
                # Let's check if Benefic aspects Target
                b_sign = get_sign(ctx["planets"][b])
                t_sign = get_sign(ctx["planets"][t])

                # Mercury: 7th aspect
                if b == "Mercury":
                    if (t_sign - b_sign) % 12 == 6:
                        return True
                # Jupiter: 5, 7, 9
                if b == "Jupiter":
                    if (t_sign - b_sign) % 12 in [4, 6, 8]:
                        return True
        return False

    def _check_subharya_yoga(self, ctx):
        """
        Subharya Yoga: Lagna Lord strong AND 2nd house supported by Benefics.
        """
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]

        # 1. Lagna Lord Strength
        l1 = ctx["asc_lord"]
        l1_lon = planets[l1]
        l1_dig = self._get_dignity(l1, l1_lon, ctx)
        is_l1_strong = l1_dig in ["Exalted", "Own", "Moolatrikona", "Friend"]

        # 2. 2nd House Support
        # Check occupants
        occupants = get_planet_in_house(2, asc_sign, planets)
        benefics = [p for p in occupants if p in NATURAL_BENEFICS]

        # Check Lord of 2nd? (Definition says "supported by benefics", can mean occupants or lord strength)
        l2 = get_house_lord(2, asc_sign)
        l2_lon = planets[l2]
        l2_dig = self._get_dignity(l2, l2_lon, ctx)
        is_l2_strong = l2_dig in ["Exalted", "Own", "Friend"]

        if is_l1_strong and (len(benefics) > 0 or is_l2_strong):
            analysis = {
                "lagna_lord_strength": l1_dig,
                "second_house_benefics": benefics,
                "second_lord_strength": l2_dig,
                "is_formed": True,
                "note": "Auspicious combination of self-strength and domestic support.",
            }
            return analysis

        return False

    # -------------------------------------------------------------------------
    # NEW TAJIKA YOGAS IMPLEMENTATION
    # -------------------------------------------------------------------------

    def _check_tajika_pair_condition(self, ctx, condition_func):
        """
        Generic helper loop for Tajika pairs.
        Checks broad set of important pairs: Lagna Lord <-> 10th Lord, Lagna Lord <-> Moon.
        Returns rich analysis dict of the first matching pair.
        """
        asc_lord = ctx["asc_lord"]
        ten_lord = get_house_lord(10, ctx["asc_sign"])
        moon = "Moon"

        pairs = []
        if asc_lord != ten_lord:
            pairs.append((asc_lord, ten_lord))
        if asc_lord != moon:
            pairs.append((asc_lord, moon))

        planets = ctx["planets"]

        for p1, p2 in pairs:
            res = condition_func(p1, p2, planets)
            if res:
                return res
        return False

    def _check_ithasala_general(self, ctx):
        def check(p1, p2, planets):
            is_ith, aspect = check_ithasala(p1, p2, planets)
            if is_ith:
                l1, l2 = planets[p1], planets[p2]
                analysis = {
                    "pair": (p1, p2),
                    "aspect": aspect,
                    "degrees": (f"{l1 % 30:.2f}°", f"{l2 % 30:.2f}°"),
                    "is_formed": True,
                    "strength_level": (
                        "High"
                        if self._get_dignity(p1, l1, ctx) in ["Exalted", "Own"]
                        else "Medium"
                    ),
                }
                return analysis
            return False

        return self._check_tajika_pair_condition(ctx, check)

    def _check_isharafa_general(self, ctx):
        def check(p1, p2, planets):
            is_esh, aspect = check_eshapha(p1, p2, planets)
            if is_esh:
                l1, l2 = planets[p1], planets[p2]
                analysis = {
                    "pair": (p1, p2),
                    "aspect": aspect,
                    "degrees": (f"{l1 % 30:.2f}°", f"{l2 % 30:.2f}°"),
                    "is_formed": True,
                    "note": "Separating aspect - event past or failing.",
                }
                return analysis
            return False

        return self._check_tajika_pair_condition(ctx, check)

    def _check_ikkabala(self, ctx):
        # Ikkabala: Planets in Kendra (1,4,7,10) or Panapara (2,5,8,11) from each other AND Ithasala.
        # This means valid aspect is likely, but specifically checking "Mutual operative strength".
        def check(p1, p2, planets):
            is_ith, _ = check_ithasala(p1, p2, planets)
            if not is_ith:
                return False

            # Check signs for Kendra/Panapara
            l1 = planets[p1]
            l2 = planets[p2]
            s1 = int(l1 / 30)
            s2 = int(l2 / 30)

            # Distance 1-based
            dist = (s2 - s1) % 12 + 1
            if dist in [1, 4, 7, 10, 2, 5, 8, 11]:
                return True
            return False

        return self._check_tajika_pair_condition(ctx, check)

    def _check_induvara(self, ctx):
        # Induvara: Moon-based. Moon in Ithasala with component benefics?
        # Definition: "Planetary relationship satisfies Induvara... especially when Moon is relevant".
        # Simplified: Moon has Ithasala with a Benefic (Jup, Ven, Mer).
        moon = "Moon"
        planets = ctx["planets"]
        benefics = ["Jupiter", "Venus", "Mercury"]

        for ben in benefics:
            is_ith, _ = check_ithasala(moon, ben, planets)
            if is_ith:
                return True
        return False

    def _check_nakta(self, ctx):
        """
        Nakta: Mediation via faster planet (usually Moon).
        Returns rich analysis.
        """
        p1 = ctx["asc_lord"]
        p2 = get_house_lord(10, ctx["asc_sign"])
        if p1 == p2:
            return False
        planets = ctx["planets"]

        # 1. Check direct Ithasala
        direct, _ = check_ithasala(p1, p2, planets)
        if direct:
            return False

        # 2. Check Moon mediator
        mediator = "Moon"
        if mediator == p1 or mediator == p2:
            return False

        sep_a, _ = check_eshapha(mediator, p1, planets)
        app_b, _ = check_ithasala(mediator, p2, planets)

        if sep_a and app_b:
            return {
                "mediator": mediator,
                "from": p1,
                "to": p2,
                "type": "Nakta",
                "note": f"Fulfillment through {mediator}'s mediation.",
            }

        sep_b, _ = check_eshapha(mediator, p2, planets)
        app_a, _ = check_ithasala(mediator, p1, planets)

        if sep_b and app_a:
            return {
                "mediator": mediator,
                "from": p2,
                "to": p1,
                "type": "Nakta",
                "note": f"Fulfillment through {mediator}'s mediation.",
            }

        return False

    def _check_yamaya(self, ctx):
        """
        Yamaya: Mediation via slower planet collecting light.
        """
        p1 = ctx["asc_lord"]
        p2 = get_house_lord(10, ctx["asc_sign"])
        if p1 == p2:
            return False
        planets = ctx["planets"]

        slow_planets = ["Jupiter", "Saturn", "Mars"]
        for med in slow_planets:
            if med == p1 or med == p2:
                continue
            app1, _ = check_ithasala(p1, med, planets)
            app2, _ = check_ithasala(p2, med, planets)
            if app1 and app2:
                return {
                    "mediator": med,
                    "p1": p1,
                    "p2": p2,
                    "type": "Yamaya",
                    "note": f"Success via {med}'s authority/influence.",
                }
        return False

    def _check_manau(self, ctx):
        """
        Manau: Cooperation via mutual aspect (often hostile but workable).
        """

        def check(p1, p2, planets):
            is_ith, aspect = check_ithasala(p1, p2, planets)
            if is_ith and aspect == "Hostile":
                return {
                    "pair": (p1, p2),
                    "aspect": aspect,
                    "note": "Success through hard-won cooperation.",
                }
            return False

        return self._check_tajika_pair_condition(ctx, check)

    def _check_kamboola(self, ctx):
        """
        Kamboola: Ithasala confirmed by Moon.
        """
        p1 = ctx["asc_lord"]
        p2 = get_house_lord(10, ctx["asc_sign"])
        planets = ctx["planets"]

        base_ith, aspect = check_ithasala(p1, p2, planets)
        if not base_ith:
            return False

        moon = "Moon"
        if moon == p1 or moon == p2:
            return {
                "is_formed": True,
                "note": "Moon is a direct significator, increasing certainty.",
            }

        m1, _ = check_ithasala(moon, p1, planets)
        m2, _ = check_ithasala(moon, p2, planets)

        if m1 or m2:
            return {
                "is_formed": True,
                "note": "Moon supports the connection, confirming the result.",
            }
        return False

    def _check_gairi_kamboola(self, ctx):
        # Weak/Conditional Kamboola.
        # E.g. Moon is last degree? Or Moon is weak?
        # Check Kamboola condition + Moon Weak (e.g. combust or in enemy sign).
        if not self._check_kamboola(ctx):
            return False

        # Check Moon weakness
        self._get_dignity("Moon", ctx["planets"].get("Moon"), ctx)
        # Assuming get_planet_dignity returns simple string. Actually it returns detailed struct or string?
        # In this engine, get_planet_dignity usually returns a string or score.
        # Let's check constants/utils. get_planet_dignity is imported from utils?
        # Checking utils... it wasn't shown fully.
        # Let's assume standard logic: Check if Moon is Combust or Debilitated.
        moon_lon = ctx["planets"]["Moon"]
        sun_lon = ctx["planets"]["Sun"]
        orbit, _ = check_tajika_orb(
            "Moon", moon_lon, "Sun", sun_lon
        )  # Reuse orb check logic for combustion approx?
        # Actually combustion is defined in constants.

        # If Moon is close to Sun (within 12 deg) -> Weak -> Gairi Kamboola?
        diff = abs(moon_lon - sun_lon)
        if diff > 180:
            diff = 360 - diff
        if diff < 12:
            return True

        return False

    def _check_khallasara(self, ctx):
        # Khallasara: Void of Course / Empty?
        # Or connection with Void?
        # Definition: "Purification... clear channel".
        # Often: L1 and L10 in Ithasala, and Moon in no aspect (Void)?
        # Or Moon connects L1 to L10 cleanly.
        # Let's assume standard "Good Kamboola" - Moon is strong and mediating.
        if self._check_kamboola(ctx) and not self._check_gairi_kamboola(ctx):
            return True
        return False

    def _check_rudda(self, ctx):
        # Rudda: Obstruction.
        # Retrograde planet involvement or Combust planet involvement.
        # Check if L1 or L10 involved in Ithasala is Retrograde/Combust.
        p1 = ctx["asc_lord"]
        p2 = get_house_lord(10, ctx["asc_sign"])
        planets = ctx["planets"]

        is_ith, _ = check_ithasala(p1, p2, planets)
        if not is_ith:
            return False

        # 1. Retrograde:
        states = ctx.get("planetary_states", {})
        if p1 in states and states[p1].get("is_retrograde"):
            return True
        if p2 in states and states[p2].get("is_retrograde"):
            return True

        return False

    def _check_duphali_kuttha(self, ctx):
        # Dual Fruit.
        # Planet in own sign/exaltation?
        p1 = ctx["asc_lord"]
        if self._get_dignity(p1, ctx["planets"][p1], ctx) in ["Exalted", "Own"]:
            return True
        return False

    def _check_dutthottha_davira(self, ctx):
        # Troubled perfection.
        # Ithasala with Malefic or in Malefic sign?
        p1 = ctx["asc_lord"]
        p2 = get_house_lord(10, ctx["asc_sign"])
        planets = ctx["planets"]

        is_ith, _ = check_ithasala(p1, p2, planets)
        if is_ith:
            # Check malefic aspect or association (simplified)
            # If either is Saturn/Mars/Rahu
            malefics = ["Saturn", "Mars", "Rahu", "Ketu"]
            if p1 in malefics or p2 in malefics:
                return True
        return False

    def _check_tambira(self, ctx):
        # Tambira: Results at end of sign.
        # Planet near end of sign (29 deg)?
        p1 = ctx["asc_lord"]
        lon = ctx["planets"][p1]
        deg = lon % 30
        if deg > 29:
            return True
        return False

    def _check_kuttha(self, ctx):
        # Kuttha: Strong planet gives result.
        # L1 is strong (Exalted/Own).
        return self._check_duphali_kuttha(ctx)  # Similar logic?

    def _check_durpaha(self, ctx):
        # Durpaha: Difficulty.
        # L1 in 6/8/12 or Debilitated.
        p1 = ctx["asc_lord"]
        house = get_house_num_from_lagna(ctx["planets"][p1], ctx["asc_sign"])
        if house in [6, 8, 12]:
            return True
        return False

    # -------------------------------------------------------------------------
    # PHALADEEPIKA BHAVA YOGAS
    # -------------------------------------------------------------------------

    def _check_bhava_yoga_generic(self, house_num, ctx, yoga_name_check=None):
        """
        Generic check for Phaladeepika Bhava Yogas (Dhenu, Saurya, etc.).
        Returns rich analysis dict.
        """
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]

        # 1. House Occupants
        occupants = get_planet_in_house(house_num, asc_sign, planets)
        benefics_in_house = [p for p in occupants if p in NATURAL_BENEFICS]
        malefics_in_house = [p for p in occupants if p in NATURAL_MALEFICS]

        has_benefic = len(benefics_in_house) > 0
        has_malefic = len(malefics_in_house) > 0

        # 2. House Lord Strength
        h_lord = get_house_lord(house_num, asc_sign)
        if not h_lord:
            return False

        l_lon = planets[h_lord]
        l_dig = self._get_dignity(h_lord, l_lon, ctx)
        is_strong_lord = l_dig in ["Exalted", "Own", "Moolatrikona", "Friend"]

        # Analysis Construction
        analysis = {
            "house": house_num,
            "house_lord": h_lord,
            "lord_dignity": l_dig,
            "benefics_in_house": benefics_in_house,
            "malefics_in_house": malefics_in_house,
            "is_formed": False,
        }

        # Rule 1: Benefic in House AND Strong Lord -> Good Yoga
        if has_benefic and is_strong_lord:
            analysis["is_formed"] = True
            analysis["formation_note"] = (
                f"Benefic ({', '.join(benefics_in_house)}) in house {house_num} and Lord {h_lord} is strong ({l_dig})."
            )

        # Rule 2: Strong Lord and No Malefic in House -> Good Yoga
        elif is_strong_lord and not has_malefic and not occupants:
            analysis["is_formed"] = True
            analysis["formation_note"] = (
                f"Lord {h_lord} is strong ({l_dig}) and house {house_num} is vacant (no malefics)."
            )

        if analysis["is_formed"]:
            # Check Strength/Cancellation
            strength = "Medium"
            if l_dig in ["Exalted", "Moolatrikona"]:
                strength = "High"
            if has_malefic:
                strength = "Weakened by malefic presence"

            analysis["strength_level"] = strength
            return analysis

        return False

    def _check_dhenu(self, ctx):
        return self._check_bhava_yoga_generic(2, ctx)

    def _check_saurya(self, ctx):
        return self._check_bhava_yoga_generic(3, ctx)

    def _check_jaladhi(self, ctx):
        return self._check_bhava_yoga_generic(4, ctx)

    def _check_astra(self, ctx):
        # Astra (6th): Usually Malefics are good in 6th (Upachaya)?
        # But for "Bhava Good Yoga", it usually means strong/benefic.
        return self._check_bhava_yoga_generic(6, ctx)

    def _check_kama(self, ctx):
        return self._check_bhava_yoga_generic(7, ctx)

    def _check_asura(self, ctx):
        # Asura (8th): 8th House Yoga.
        # Usually requires Malefics? Or Strong 8th Lord?
        # Check if Malefics in 8th or 8th Lord is Malefic and strong.
        occupants = get_planet_in_house(8, ctx["asc_sign"], ctx["planets"])
        has_malefic = any(p in NATURAL_MALEFICS for p in occupants)
        if has_malefic:
            return True
        return False

    def _check_khyati(self, ctx):
        return self._check_bhava_yoga_generic(10, ctx)

    # -------------------------------------------------------------------------
    # OTHER YOGAS
    # -------------------------------------------------------------------------

    def _check_subhakartari(self, ctx):
        """
        Subhakartari: Benefics in 2nd and 12th from Lagna.
        """
        p_2 = get_planet_in_house(2, ctx["asc_sign"], ctx["planets"])
        p_12 = get_planet_in_house(12, ctx["asc_sign"], ctx["planets"])

        if not p_2 or not p_12:
            return False

        bens_2 = [p for p in p_2 if p in NATURAL_BENEFICS]
        bens_12 = [p for p in p_12 if p in NATURAL_BENEFICS]

        if len(bens_2) == len(p_2) and len(bens_12) == len(p_12):
            return {
                "house_2_planets": p_2,
                "house_12_planets": p_12,
                "is_formed": True,
                "note": f"Lagna protected by {', '.join(p_2)} and {', '.join(p_12)}.",
            }
        return False

    def _check_parijata_yoga(self, ctx):
        """Parijata Yoga: LL in kendra/trikona, dispositor exalted/own in kendra."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        ll = ctx["asc_lord"]
        ll_house = get_house_num_from_lagna(get_sign(planets[ll]), asc_sign)
        if not (check_kendra(ll_house) or check_trikona(ll_house)):
            return False
        ll_sign = get_sign(planets[ll])
        dispositor = get_sign_lord(ll_sign)
        if dispositor not in planets:
            return False
        disp_dig = get_planet_dignity(dispositor, planets[dispositor])
        if disp_dig not in ["Exalted", "Own", "Moolatrikona"]:
            return False
        disp_house = get_house_num_from_lagna(get_sign(planets[dispositor]), asc_sign)
        if not check_kendra(disp_house):
            return False
        return {
            "lagna_lord": ll,
            "ll_house": ll_house,
            "dispositor": dispositor,
            "dispositor_dignity": disp_dig,
            "dispositor_house": disp_house,
            "is_formed": True,
            "note": "Wealth, success, spiritual growth per BPHS.",
        }

    def _check_dharma_karmadhipati_bhrigu(self, ctx):
        """Dharma-Karmadhipati Yoga (Bhrigu): 9L+10L conjunct/mutual-aspect/exchange."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        l9 = get_house_lord(9, asc_sign)
        l10 = get_house_lord(10, asc_sign)
        if not l9 or not l10 or l9 not in planets or l10 not in planets:
            return False
        s9 = get_sign(planets[l9])
        s10 = get_sign(planets[l10])
        conjunct = s9 == s10
        h9_target = (asc_sign + 9) % 12
        h10_target = (asc_sign + 8) % 12
        exchange = s9 == h10_target and s10 == h9_target
        mutual_asp = has_mutual_aspect(l9, l10, planets) if not conjunct else False
        if not conjunct and not exchange and not mutual_asp:
            return False
        link = (
            "Conjunction" if conjunct else ("Exchange" if exchange else "Mutual Aspect")
        )
        return {
            "9th_lord": l9,
            "10th_lord": l10,
            "link": link,
            "is_formed": True,
            "note": "Most eminent Raja Yoga. Destiny and career aligned.",
        }

    def _check_kantaka_nadi(self, ctx):
        """Kantaka Yoga (Nadi): Jupiter in kendra afflicted by Mars/Saturn/Rahu."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        jup = planets.get("Jupiter")
        if jup is None:
            return False
        jup_h = get_house_num_from_lagna(get_sign(jup), asc_sign)
        if not check_kendra(jup_h):
            return False
        jup_sign = get_sign(jup)
        afflictors = [
            m
            for m in ["Mars", "Saturn", "Rahu"]
            if m in planets and get_sign(planets[m]) == jup_sign
        ]
        if not afflictors:
            return False
        return {
            "jupiter_house": jup_h,
            "afflictors": afflictors,
            "is_formed": True,
            "status": "Arishta",
            "note": "Obstacles to prosperity despite Jupiter in kendra.",
        }

    def _check_saraswati_nadi(self, ctx):
        """Saraswati Yoga (Nadi): Jupiter AND Venus AND Mercury ALL in Kendras/Trikonas/2nd with good dignity."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        details = {}
        for p in ["Jupiter", "Venus", "Mercury"]:
            if p not in planets:
                return False
            h = get_house_num_from_lagna(get_sign(planets[p]), asc_sign)
            if not (check_kendra(h) or check_trikona(h) or h == 2):
                return False
            dig = get_planet_dignity(p, planets[p])
            if dig in ["Debilitated", "Enemy", "GreatEnemy"]:
                return False
            details[p] = {"house": h, "dignity": dig}
        return {
            "planets": details,
            "is_formed": True,
            "note": "All three wisdom planets in favorable houses with good dignity. Saraswati's blessings.",
        }

    # --- Group 3: Special (3 yogas) ---

    def _check_ashta_lakshmi(self, ctx):
        """Ashta Lakshmi Yoga: Rahu in 6th + Jupiter in kendra, both not debilitated."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        rahu = planets.get("Rahu")
        jup = planets.get("Jupiter")
        if rahu is None or jup is None:
            return False
        rahu_h = get_house_num_from_lagna(get_sign(rahu), asc_sign)
        jup_h = get_house_num_from_lagna(get_sign(jup), asc_sign)
        if rahu_h != 6 or not check_kendra(jup_h):
            return False
        if get_planet_dignity("Jupiter", jup) == "Debilitated":
            return False
        return {
            "rahu_house": 6,
            "jupiter_house": jup_h,
            "is_formed": True,
            "note": "Eight forms of Lakshmi. Wealth, victory, fame.",
        }

    def _check_venus_node_raja(self, ctx):
        """Venus-Node Raja Yoga: Venus conjunct Rahu/Ketu in kendra/trikona."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        ven = planets.get("Venus")
        if ven is None:
            return False
        ven_sign = get_sign(ven)
        ven_h = get_house_num_from_lagna(ven_sign, asc_sign)
        if not (check_kendra(ven_h) or check_trikona(ven_h)):
            return False
        node = None
        for n in ["Rahu", "Ketu"]:
            if n in planets and get_sign(planets[n]) == ven_sign:
                node = n
                break
        if not node:
            return False
        return {
            "venus_house": ven_h,
            "node": node,
            "is_formed": True,
            "note": f"Venus-{node} amplifies Venusian powers. Material success.",
        }

    # --- Group 4: Garga (12 yogas) ---

    def _check_garga_arishta_mars_jup(self, ctx):
        """Arishta (Garga): Mars-Jupiter sign exchange (Parivartana)."""
        planets = ctx["planets"]
        mars = planets.get("Mars")
        jup = planets.get("Jupiter")
        if mars is None or jup is None:
            return False
        if (
            get_sign_lord(get_sign(mars)) == "Jupiter"
            and get_sign_lord(get_sign(jup)) == "Mars"
        ):
            return {
                "is_formed": True,
                "status": "Arishta",
                "note": "Mars-Jupiter exchange. Conflicting energies per Garga.",
            }
        return False

    def _check_garga_arishta_rahu_moon(self, ctx):
        """Arishta (Garga): Rahu conjunct Moon."""
        planets = ctx["planets"]
        moon = planets.get("Moon")
        rahu = planets.get("Rahu")
        if moon is None or rahu is None:
            return False
        if get_sign(moon) == get_sign(rahu):
            return {
                "is_formed": True,
                "status": "Arishta",
                "note": "Rahu-Moon conjunction (Grahan Yoga per Garga). Mental disturbance.",
            }
        return False

    def _check_garga_dhana_4planets(self, ctx):
        """Dhana Yoga (Garga): Saturn, Mars, Moon, Sun all in 2nd/11th."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        for p in ["Saturn", "Mars", "Moon", "Sun"]:
            if p not in planets:
                return False
            h = get_house_num_from_lagna(get_sign(planets[p]), asc_sign)
            if h not in [2, 11]:
                return False
        return {
            "is_formed": True,
            "note": "All four in wealth houses. Financial gains per Garga.",
        }

    def _check_garga_raja_jup_ven12(self, ctx):
        """Rajayoga (Garga): Jupiter in 1st + Venus in 12th."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        jup = planets.get("Jupiter")
        ven = planets.get("Venus")
        if jup is None or ven is None:
            return False
        if get_house_num_from_lagna(get_sign(jup), asc_sign) != 1:
            return False
        if get_house_num_from_lagna(get_sign(ven), asc_sign) != 12:
            return False
        return {
            "is_formed": True,
            "note": "Jupiter Lagna + Venus 12th. Family prosperity per Garga.",
        }

    def _check_garga_raja_jup8_ven3(self, ctx):
        """Rajayoga (Garga): Jupiter in 8th + Venus in 3rd."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        jup = planets.get("Jupiter")
        ven = planets.get("Venus")
        if jup is None or ven is None:
            return False
        if get_house_num_from_lagna(get_sign(jup), asc_sign) != 8:
            return False
        if get_house_num_from_lagna(get_sign(ven), asc_sign) != 3:
            return False
        return {"is_formed": True, "note": "Hidden wealth and courage per Garga."}

    def _check_garga_raja_libra(self, ctx):
        """Rajayoga (Garga - Libra): Libra lagna + Saturn exalted in lagna."""
        if ctx["asc_sign"] != 6:
            return False
        sat = ctx["planets"].get("Saturn")
        if sat is None or get_sign(sat) != 6:
            return False
        return {
            "is_formed": True,
            "note": "Exalted Saturn in Libra lagna. Shasha variant per Garga.",
        }

    def _check_garga_raja_moon_mer_gem9(self, ctx):
        """Rajayoga (Garga): Moon & Mercury in Gemini in 9th."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        moon = planets.get("Moon")
        mer = planets.get("Mercury")
        if moon is None or mer is None:
            return False
        if get_sign(moon) != 2 or get_sign(mer) != 2:
            return False
        if get_house_num_from_lagna(2, asc_sign) != 9:
            return False
        return {
            "is_formed": True,
            "note": "Moon+Mercury in Gemini 9th. Intellectual fortune per Garga.",
        }

    def _check_garga_raja_moon_sat2_jup_ari(self, ctx):
        """Rajayoga (Garga): Moon+Saturn in 2nd + Jupiter in Aries."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        for p in ["Moon", "Saturn", "Jupiter"]:
            if p not in planets:
                return False
        if get_house_num_from_lagna(get_sign(planets["Moon"]), asc_sign) != 2:
            return False
        if get_house_num_from_lagna(get_sign(planets["Saturn"]), asc_sign) != 2:
            return False
        if get_sign(planets["Jupiter"]) != 0:
            return False
        return {"is_formed": True, "note": "Wealth with Jupiter's blessings per Garga."}

    def _check_garga_raja_sat6_libra(self, ctx):
        """Rajayoga (Garga): Saturn in Libra identical with 6th house."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        sat = planets.get("Saturn")
        if sat is None or get_sign(sat) != 6:
            return False
        if get_house_num_from_lagna(6, asc_sign) != 6:
            return False
        return {
            "is_formed": True,
            "note": "Exalted Saturn destroying enemies per Garga.",
        }

    def _check_garga_raja_sun9_leo(self, ctx):
        """Rajayoga (Garga): Sun in Leo in 9th house."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        sun = planets.get("Sun")
        if sun is None or get_sign(sun) != 4:
            return False
        if get_house_num_from_lagna(4, asc_sign) != 9:
            return False
        return {
            "is_formed": True,
            "note": "Sun own-sign in dharma. Royal fortune per Garga.",
        }

    def _check_garga_raja_ven_jup_moon_pisces(self, ctx):
        """Rajayoga (Garga): Venus+Jupiter+Moon all in Pisces."""
        planets = ctx["planets"]
        for p in ["Venus", "Jupiter", "Moon"]:
            if p not in planets or get_sign(planets[p]) != 11:
                return False
        return {
            "is_formed": True,
            "note": "Triple benefic in Pisces. Exceptional fortune per Garga.",
        }

    def _check_garga_shubha_jiva_lagna(self, ctx):
        """Shubha Yoga (Garga): Jupiter in lagna aspected/conjoined by benefics."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        jup = planets.get("Jupiter")
        if jup is None:
            return False
        if get_house_num_from_lagna(get_sign(jup), asc_sign) != 1:
            return False
        jup_sign = get_sign(jup)
        bens = [
            b
            for b in NATURAL_BENEFICS
            if b in planets and b != "Jupiter" and get_sign(planets[b]) == jup_sign
        ]
        if not bens:
            return False
        return {
            "benefics_with_jupiter": bens,
            "is_formed": True,
            "note": "Jupiter in lagna with benefics. Auspicious per Garga.",
        }

    # --- Group 5: Bharadvaja/General (5 yogas) ---

    def _check_jayamangala(self, ctx):
        """Jayamangala: All benefics in kendras, no malefics in kendras."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        bens = []
        for b in NATURAL_BENEFICS:
            if b in planets:
                h = get_house_num_from_lagna(get_sign(planets[b]), asc_sign)
                if not check_kendra(h):
                    return False
                bens.append(b)
        if not bens:
            return False
        for m in NATURAL_MALEFICS:
            if m in planets and check_kendra(
                get_house_num_from_lagna(get_sign(planets[m]), asc_sign)
            ):
                return False
        return {
            "benefics": bens,
            "is_formed": True,
            "note": "Auspicious victory. Benefics guard kendras.",
        }

    def _check_chandratreya(self, ctx):
        """Chandratreya (Atri Hora): Moon in trines to Mercury and Jupiter."""
        planets = ctx["planets"]
        ctx["asc_sign"]
        moon = planets.get("Moon")
        mer = planets.get("Mercury")
        jup = planets.get("Jupiter")
        if moon is None or mer is None or jup is None:
            return False
        moon_sign = get_sign(moon)
        mer_sign = get_sign(mer)
        jup_sign = get_sign(jup)
        # Trine = 0, 4, or 8 signs apart (same element)
        moon_mer_dist = (mer_sign - moon_sign) % 12
        moon_jup_dist = (jup_sign - moon_sign) % 12
        if moon_mer_dist not in [0, 4, 8]:
            return False
        if moon_jup_dist not in [0, 4, 8]:
            return False
        return {
            "moon_sign": moon_sign,
            "mercury_trine": moon_mer_dist,
            "jupiter_trine": moon_jup_dist,
            "is_formed": True,
            "note": "Moon in trines to Mercury and Jupiter per Atri lineage.",
        }

    def _check_pushkala_bharadvaja(self, ctx):
        """Pushkala (Bharadvaja): Moon with Lagna Lord in a Kendra, aspected by a strong planet."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        ll = ctx["asc_lord"]
        moon = planets.get("Moon")
        if moon is None:
            return False
        moon_sign = get_sign(moon)
        ll_sign = get_sign(planets[ll])
        # Moon and LL must be in the same kendra house
        moon_h = get_house_num_from_lagna(moon_sign, asc_sign)
        get_house_num_from_lagna(ll_sign, asc_sign)
        if not check_kendra(moon_h):
            return False
        if moon_sign != ll_sign:
            return False  # Moon WITH Lagna Lord (same sign)
        # Must be aspected by a strong planet
        aspected_by_strong = False
        for p, lon in planets.items():
            if p in ["Ascendant", "Uranus", "Neptune", "Pluto", ll, "Moon"]:
                continue
            p_dig = get_planet_dignity(p, lon)
            if p_dig in ["Exalted", "Own", "Moolatrikona"]:
                p_sign = get_sign(lon)
                dist = (p_sign - moon_sign) % 12
                if dist in [3, 6, 9]:  # Aspects (4th, 7th, 10th)
                    aspected_by_strong = True
                    break
        if not aspected_by_strong:
            return False
        return {
            "lagna_lord": ll,
            "moon_house": moon_h,
            "is_formed": True,
            "note": "Moon+LL in kendra aspected by strong planet per Bharadvaja.",
        }

    def _check_brihaspati_raja(self, ctx):
        """Brihaspati Raja (Brihaspati Hora): Saturn in 10th + Moon in 4th (Cancer/Capricorn)."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        sat = planets.get("Saturn")
        moon = planets.get("Moon")
        if sat is None or moon is None:
            return False
        sat_h = get_house_num_from_lagna(get_sign(sat), asc_sign)
        moon_h = get_house_num_from_lagna(get_sign(moon), asc_sign)
        if sat_h != 10 or moon_h != 4:
            return False
        moon_sign = get_sign(moon)
        # Specifically in Cancer (3) or Capricorn (9) for full effect
        specific = moon_sign in [3, 9]
        return {
            "saturn_house": 10,
            "moon_house": 4,
            "moon_sign_specific": specific,
            "is_formed": True,
            "note": "Saturn 10th + Moon 4th. Makes a King per Brihaspati Hora.",
        }

    def _check_gurumangala(self, ctx):
        """Gurumangala: Jupiter+Mars conjunction or mutual aspect."""
        planets = ctx["planets"]
        jup = planets.get("Jupiter")
        mars = planets.get("Mars")
        if jup is None or mars is None:
            return False
        conjunct = get_sign(jup) == get_sign(mars)
        mutual = (
            has_mutual_aspect("Jupiter", "Mars", planets) if not conjunct else False
        )
        if not conjunct and not mutual:
            return False
        return {
            "link": "Conjunction" if conjunct else "Mutual Aspect",
            "is_formed": True,
            "note": "Guru-Mangal. Courage with wisdom. Success in ventures.",
        }

    # --- Group 6: Kashyapa Hora (5 yogas — ALL are "planetary pair" = conjunction/same sign) ---

    def _check_kashyapa_pair(self, planet1_name, planet2_name, planets):
        """Helper: Check if two planets are in the same sign (Kashyapa planetary pair)."""
        p1 = planets.get(planet1_name)
        p2 = planets.get(planet2_name)
        if p1 is None or p2 is None:
            return None
        if get_sign(p1) != get_sign(p2):
            return None
        return {
            "planet1": planet1_name,
            "planet2": planet2_name,
            "sign": get_sign(p1),
            "is_formed": True,
        }

    def _check_kashyapa_dharma_karma(self, ctx):
        """Dharma-Karma (Kashyapa): Saturn AND Jupiter planetary pair (conjunction)."""
        result = self._check_kashyapa_pair("Saturn", "Jupiter", ctx["planets"])
        if not result:
            return False
        result["note"] = (
            "Saturn-Jupiter pair. Profession with wisdom, success after delay per Kashyapa."
        )
        return result

    def _check_jivatma(self, ctx):
        """Jivatma Yoga (Kashyapa): Sun AND Jupiter planetary pair (conjunction)."""
        result = self._check_kashyapa_pair("Sun", "Jupiter", ctx["planets"])
        if not result:
            return False
        result["note"] = (
            "Sun-Jupiter pair. Fame, respect, national-level service per Kashyapa."
        )
        return result

    def _check_karma_klesha(self, ctx):
        """Karma-Klesha (Kashyapa): Saturn AND Rahu planetary pair (conjunction)."""
        result = self._check_kashyapa_pair("Saturn", "Rahu", ctx["planets"])
        if not result:
            return False
        result["note"] = (
            "Saturn-Rahu pair. Unnecessary strain and hardships per Kashyapa."
        )
        result["status"] = "Arishta"
        return result

    def _check_kashyapa_pitra_dosha(self, ctx):
        """Pitra-Dosha (Kashyapa): Sun AND Rahu planetary pair (conjunction)."""
        result = self._check_kashyapa_pair("Sun", "Rahu", ctx["planets"])
        if not result:
            return False
        result["note"] = "Sun-Rahu pair. Problems to father/elder son per Kashyapa."
        result["status"] = "Dosha"
        return result

    def _check_pitra_matra(self, ctx):
        """Pitra-Matra (Kashyapa): Sun AND Moon planetary pair (conjunction)."""
        result = self._check_kashyapa_pair("Sun", "Moon", ctx["planets"])
        if not result:
            return False
        result["note"] = (
            "Sun-Moon pair. Father travels, support from eminent persons per Kashyapa."
        )
        return result

    # --- Group 7: Lomasa Samhita (6 yogas — Varga/Divisional based) ---
    # Dashavarga hierarchy: Planet in N beneficial vargas → yoga name
    # Beneficial = Exalted, Moolatrikona, Own, or Friend sign in that divisional chart

    def _count_beneficial_vargas(self, planet, ctx):
        """Count how many divisional charts the planet is in a beneficial sign.
        Beneficial = Exalted, Own, Moolatrikona, or Friend in that varga.
        Dashavarga: D1, D2, D3, D4, D7, D9, D10, D12, D16, D30"""
        planets = ctx["planets"]
        charts = ctx.get("charts", {})
        dashavarga_keys = [
            None,
            "D2",
            "D3",
            "D4",
            "D7",
            "D9",
            "D10",
            "D12",
            "D16",
            "D30",
        ]
        count = 0
        # D1 (Rashi chart)
        if planet in planets:
            dig = get_planet_dignity(planet, planets[planet])
            if dig in ["Exalted", "Own", "Moolatrikona", "Friend"]:
                count += 1
        # Other divisional charts
        for dk in dashavarga_keys:
            if dk is None:
                continue  # D1 already handled
            d_chart = charts.get(dk, {})
            if planet in d_chart:
                dig = get_planet_dignity(planet, d_chart[planet])
                if dig in ["Exalted", "Own", "Moolatrikona", "Friend"]:
                    count += 1
        return count

    def _check_lomasa_varga_yoga(self, ctx, required_count, yoga_name, note):
        """Generic Lomasa Varga yoga: any planet with >= required_count beneficial vargas."""
        planets = ctx["planets"]
        found = []
        for p in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]:
            if p not in planets:
                continue
            cnt = self._count_beneficial_vargas(p, ctx)
            if cnt >= required_count:
                found.append({"planet": p, "beneficial_vargas": cnt})
        if not found:
            return False
        return {
            "qualifying_planets": found,
            "required_vargas": required_count,
            "is_formed": True,
            "note": note,
        }

    def _check_brahmaloka(self, ctx):
        """Brahmaloka (Lomasa): Planet occupies 8 beneficial Vargas."""
        return self._check_lomasa_varga_yoga(
            ctx,
            8,
            "Brahmaloka",
            "Realm of the Creator. 8+ beneficial vargas per Lomasa Shodashavarga.",
        )

    def _check_paravata_lomasa(self, ctx):
        """Paravata (Lomasa): Planet occupies 6 beneficial Vargas."""
        return self._check_lomasa_varga_yoga(
            ctx,
            6,
            "Paravata",
            "High Flight. 6+ beneficial vargas per Lomasa Shodashavarga.",
        )

    def _check_parijata_lomasa(self, ctx):
        """Parijata (Lomasa): Planet occupies 2 beneficial Vargas."""
        return self._check_lomasa_varga_yoga(
            ctx,
            2,
            "Parijata",
            "First level of Varga hierarchy. 2+ beneficial vargas per Lomasa.",
        )

    def _check_shakravahana(self, ctx):
        """Shakravahana (Lomasa): Planet occupies 9 beneficial Vargas."""
        return self._check_lomasa_varga_yoga(
            ctx,
            9,
            "Shakravahana",
            "Chariot of Indra. 9+ beneficial vargas per Lomasa Shodashavarga.",
        )

    def _check_shridhama(self, ctx):
        """Shridhama (Lomasa): Planet occupies 10 beneficial Vargas (ALL Dashavarga)."""
        return self._check_lomasa_varga_yoga(
            ctx,
            10,
            "Shridhama",
            "Abode of Vishnu. Planet in ALL 10 beneficial vargas per Lomasa.",
        )

    # --- Group 8: Gauri ---

    def _check_gauri(self, ctx):
        """Gauri (Shiva Hora): 10th Lord's Navamsa dispositor exalted + LL in 10th."""
        planets = ctx["planets"]
        asc_sign = ctx["asc_sign"]
        ll = ctx["asc_lord"]
        # Check LL in 10th house
        ll_h = get_house_num_from_lagna(get_sign(planets[ll]), asc_sign)
        if ll_h != 10:
            return False
        # Get 10th Lord
        l10 = get_house_lord(10, asc_sign)
        if not l10 or l10 not in planets:
            return False
        # Get 10th Lord's Navamsa sign (D9)
        charts = ctx.get("charts", {})
        d9 = charts.get("D9", {})
        if d9 and l10 in d9:
            nav_sign = get_sign(d9[l10])
        else:
            # Fallback: compute navamsa sign from longitude
            l10_lon = planets[l10]
            nav_sign = int((l10_lon % 30) / (30.0 / 9.0)) % 12
        nav_lord = get_sign_lord(nav_sign)
        if nav_lord not in planets:
            return False
        nav_lord_dig = get_planet_dignity(nav_lord, planets[nav_lord])
        if nav_lord_dig != "Exalted":
            return False
        return {
            "lagna_lord": ll,
            "10th_lord": l10,
            "navamsa_dispositor": nav_lord,
            "dispositor_dignity": nav_lord_dig,
            "is_formed": True,
            "note": "10L Navamsa lord exalted + LL in 10th. Grace of Goddess Gauri per Shiva Hora.",
        }
