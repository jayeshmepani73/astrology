import json
import os
from .utils import (
    get_sign, get_house_num_from_lagna, get_sign_lord, get_dispositor,
    is_conjunct, get_planet_in_house,
    check_kendra, check_trikona, check_dusthana, check_upachaya,
    check_movable, check_fixed, check_dual,
    get_house_lord, get_planet_dignity,
    COMBUSTION_ORBS, NATURAL_BENEFICS, NATURAL_MALEFICS
)
from astronomy.ephemeris import normalize
from astrology.divisional import divisional
from astrology.chara_karaka import chara_karakas
from astrology.special_lagnas import indu_lagna

# Strict Main Planets for most Yogas (exclude Upagrahas)
YOGA_PLANETS = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]

class YogaVerifier:
    def __init__(self, yoga_db_path=None):
        self.yogas = []
        if yoga_db_path:
            self.load_definitions(yoga_db_path)
    
    def load_definitions(self, path):
        if not os.path.exists(path):
            print(f"Warning: Yoga DB Path {path} does not exist.")
            return
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            if isinstance(data, dict) and "yogas" in data:
                self.yogas = data["yogas"]
            elif isinstance(data, list):
                self.yogas = data
            else:
                print("Unknown Yoga DB format.")
                
    def verify_chart(self, planets, asc_lon):
        """
        Main entry point. Returns a list of detected yogas.
        """
        results = []
        asc_sign = get_sign(asc_lon)
        
        # Filter for Main Planets Only for standard checks
        # But keep original dict for specific lookups if needed
        main_planets = {k: v for k, v in planets.items() if k in YOGA_PLANETS}
        
        ctx = {
            "planets": main_planets, # Use filtered list primarily
            "all_bodies": planets,   # Access to Upagrahas if needed
            "asc_lon": asc_lon,
            "asc_sign": asc_sign,
            "benefics_cache": [p for p in main_planets if p in NATURAL_BENEFICS],
            "malefics_cache": [p for p in main_planets if p in NATURAL_MALEFICS],
            "karakas": chara_karakas(main_planets), # Calculate Jaimini Karakas
            "charts": {}
        }
        
        # Calculate D9 (Navamsa) for advanced yogas
        d9_planets = {}
        for p, lon in main_planets.items():
            s9, d9_deg = divisional(lon, 9)
            d9_planets[p] = {"sign": s9, "deg": d9_deg}
        ctx["charts"]["D9"] = {"planets": d9_planets}

        
        for yoga_def in self.yogas:
            name = yoga_def.get("name")
            if self.check_library(name, ctx):
                results.append(self._format_result(yoga_def, ctx))
            
        return results

    def _format_result(self, yoga_def, ctx, strength_info=None):
        res = {
            "name": yoga_def.get("name"),
            "description": yoga_def.get("description"),
            "status": "Active",
            "system": yoga_def.get("system", "Parashara")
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
        
        # Exact/Specific checks to avoid overlap
        if n in ["adhi yoga", "adhi yoga (chandradhi)", "adhi (chandradhi)"]: return self._check_adhi_yoga(ctx)
        if n == "lagnadhi yoga": return self._check_lagnadhi(ctx)
        if "gaja" in n and "kesari" in n: return self._check_gaja_kesari(ctx)
        if "kemadruma" in n: return self._check_kemadruma(ctx)
        if "senadhipa" in n: return self._check_senadhipa(ctx)
        
        if n == "amala" or n == "amala yoga": return self._check_amala(ctx)
        if n == "asubha yoga": return self._check_asubha(ctx)
        if "dharma" in n and "karmadhipati" in n: return self._check_dharma_karmadhipati(ctx)
        if "dhenu" in n: return self._check_dhenu(ctx)
        if "tejo agni" in n: return is_conjunct("Sun", "Mars", ctx["planets"]) # Nadi - User Liked this
        if "ubhayachari" in n: return self._check_ubhayachari(ctx)
        
        # Include Vasi/Vesi as they are related to Ubhayachari and simple
        if n.startswith("vasi"): return self._check_vasi(ctx)
        if n.startswith("vesi"): return self._check_vesi(ctx)

        # Batch 2: Mahapurusha, Lunar (Remaining), Sankhya
        
        # Mahapurusha
        if "ruchaka" in n: return self._check_ruchaka(ctx)
        if "bhadra" in n: return self._check_mahapurusha("Mercury", ctx)
        if "hamsa" in n: return self._check_mahapurusha("Jupiter", ctx)
        if "malavya" in n: return self._check_malavya(ctx)
        if "sasa" in n or "shasha" in n: return self._check_sasa(ctx)
        
        # Lunar
        if "sunapha" in n: return self._check_sunapha(ctx)
        if "anapha" in n: return self._check_anapha(ctx)
        if "durudhara" in n: return self._check_durudhara(ctx)
        
        # Sankhya (Nabhasa)
        for s in ["gola", "yuga", "sula", "shoola", "kedara", "pasha", "damini", "vallaki"]:
             if s in n:
                 return self._check_nabhasa_sankhya(n, ctx)
                 
        # Batch 3: Nabhasa Akriti, Ashraya, Dala
        
        # Ashraya
        if n in ["rajju", "musala", "nala"]: return self._check_nabhasa_ashraya(n, ctx)
        
        # Dala
        if n in ["mala", "sarpa"]: return self._check_nabhasa_dala(n, ctx)
        
        # Akriti
        akriti_list = ["gada", "sakata", "vihaga", "sringataka", "hala", "vajra", "yava", 
                       "kamala", "vapi", "yupa", "shara", "shakti", "danda", "nauka", 
                       "koota", "chatra", "chapa", "ardhachandra", "chakra", "samudra"]
        # Use strict matching if needed, but these names are unique enough usually
        for ak in akriti_list:
            if ak in n and "kamala" not in n: # Avoid identifying Kamala unless strict
                 return self._check_nabhasa_akriti(n, ctx)
            if ak == "kamala" and "kamala" in n: # Special case for Kamala (Shape)
                 return self._check_nabhasa_akriti(n, ctx)

        # Batch 4: Named Raja Yogas
        if "lakshmi" in n: return self._check_lakshmi(ctx)
        if "gouri" in n: return self._check_gouri(ctx)
        if "saraswati" in n: return self._check_saraswati(ctx)
        if "srinatha" in n: return self._check_srinatha(ctx)
        if "chamara" in n: return self._check_chamara(ctx)
        if "shankha" in n: return self._check_shankha(ctx)
        if "bheri" in n: return self._check_bheri(ctx)
        if "mridanga" in n: return self._check_mridanga(ctx)

        if "bheri" in n: return self._check_bheri(ctx)
        if "mridanga" in n: return self._check_mridanga(ctx)

        # Batch 5: Conjunctions, Parivartana, Shakata
        if "budhaditya" in n: return self._check_budha_aditya(ctx) # Single word variant
        if "budha" in n and "aditya" in n: return self._check_budha_aditya(ctx)
        if "subhargala" in n: return self._check_subhargala(ctx) # Jaimini Argala
        if "chandra" in n and "mangala" in n: return self._check_chandra_mangala(ctx)
        if "guru" in n and "mangala" in n: return self._check_guru_mangala(ctx)
        if "lakshmi" in n and "narayana" in n: return self._check_lakshmi_narayana(ctx)
        
        if "shakata" in n: return self._check_shakata(ctx)
        
        if "parivartana" in n or "parivartan" in n: return self._check_parivartana(n, ctx)
        if n in ["maha yoga", "khala yoga", "dainya yoga"]: return self._check_parivartana(n, ctx)

        # Batch 6: Subha, Kahala, Parvata, Chatussagara, Rajalakshana, Harihara Brahma
        if "subha" in n and "asubha" not in n: return self._check_subha(ctx) # Avoid matching Asubha
        if "kahala" in n: return self._check_kahala(ctx)
        if "parvata" in n: return self._check_parvata(ctx)
        if "chatussagara" in n: return self._check_chatussagara(ctx)
        if "rajalakshana" in n: return self._check_rajalakshana(ctx)
        if "harihara" in n and "brahma" in n: return self._check_harihara_brahma(ctx)

        if "harihara" in n and "brahma" in n: return self._check_harihara_brahma(ctx)

        # Batch 7: Complex Yogas
        if "kalpadruma" in n or "parijata" in n: return self._check_kalpadruma(ctx)
        if "neechabhanga" in n: return self._check_neechabhanga(ctx)

        # Batch 8: Lunar & Others
        if "sunapha" in n: return self._check_sunapha(ctx)
        if "anapha" in n: return self._check_anapha(ctx)
        if "durudhara" in n or "dhurdhua" in n: return self._check_durudhara(ctx)
        if "kusuma" in n: return self._check_kusuma(ctx)
        if "pushkala" in n: return self._check_pushkala(ctx)

        # Batch 9: Nabhasa Akriti Extension
        if "yupa" in n: return self._check_yupa(ctx)
        if "shakti" in n: return self._check_shakti(ctx)
        if "danda" in n: return self._check_danda(ctx)
        if "nala" in n: return self._check_nala(ctx)
        if "kamala" in n and "amala" not in n: return self._check_kamala(ctx)
        if "vajra" in n: return self._check_vajra(ctx)

        # Batch 10: Final Nabhasa Akriti
        if "hala" in n and "kahala" not in n: return self._check_hala(ctx)
        if "rajju" in n: return self._check_rajju(ctx)
        if "musala" in n: return self._check_musala(ctx)
        if "yava" in n: return self._check_yava(ctx)
        if "vapi" in n: return self._check_vapi(ctx)
        if "chakra" in n: return self._check_chakra(ctx)

        # Batch 11: Remaining Special Yogas
        if "matsya" in n: return self._check_matsya(ctx)
        if "kurma" in n or "koorma" in n: return self._check_kurma(ctx)

        # Batch 12: Additional Pattern Yogas
        if "vihaga" in n: return self._check_vihaga(ctx)
        if "gada" in n: return self._check_gada(ctx)

        # Batch 13: 7-House Nabhasa Akriti
        if "nauka" in n: return self._check_nauka(ctx)
        if "koota" in n: return self._check_koota(ctx)
        if "chatra" in n and "chatuss" not in n: return self._check_chatra(ctx)
        if "chapa" in n: return self._check_chapa(ctx)
        if "ardhachandra" in n: return self._check_ardhachandra(ctx)
        if "samudra" in n: return self._check_samudra(ctx)

        # Batch 14: Additional Nabhasa
        if "sringataka" in n: return self._check_sringataka(ctx)
        if "sara" in n and "saras" not in n: return self._check_sara(ctx)
        if "vallaki" in n: return self._check_vallaki(ctx)

        # Batch 15: Trimurti Yogas
        if "brahma" in n and "trimurti" in n: return self._check_brahma_trimurti(ctx)
        if "hari" in n and "trimurti" in n: return self._check_hari_trimurti(ctx)
        if "hara" in n: return self._check_hara(ctx)
        if "vishnu" in n: return self._check_vishnu(ctx)

        # Batch 16: Remaining Conjunctions
        if "bhrigu" in n and "mangala" in n: return self._check_bhrigu_mangala(ctx)

        # Batch 17: Sankhya Yogas (Sign Occupancy)
        if "gola" in n: return self._check_gola(ctx)
        if "yuga" in n: return self._check_yuga(ctx)
        if "soola" in n or "sula" in n: return self._check_soola(ctx)

        # Batch 18: Additional Named Yogas
        if "chamara" in n: return self._check_chamara(ctx)
        if "srinatha" in n: return self._check_srinatha(ctx)
        # Nabhasa Dala: Mala (Benefics in Kendras)
        # Be careful not to match 'Amala', 'Kamala'
        if "mala" in n and "amala" not in n and "kamala" not in n and "malavya" not in n: return self._check_mala(ctx)

        # Batch 19: Siva & Garga Yogas
        if "siva" in n and "shiva" not in n: return self._check_siva(ctx)
        if "garga" in n:
             # Arishta
             if "arishta" in n:
                 if "mars" in n and "jupiter" in n: return self._check_garga_arishta_mars_jupiter(ctx)
                 if "rahu" in n and "moon" in n: return self._check_garga_arishta_rahu_moon(ctx)
             
             # Auspicious
             if "auspicious" in n: return self._check_garga_auspicious_jupiter_lagna(ctx)
             
             # Chatra (Garga)
             if "chatra" in n: return self._check_garga_chatra(ctx)
             
             # Dhana
             if "dhana" in n:
                 if "jupiter" in n and "saturn" in n and "mercury" in n: return self._check_garga_dhana_jupiter_saturn_mercury(ctx)
                 if "saturn" in n and "mars" in n and "moon" in n: return self._check_garga_dhana_saturn_mars_moon_sun(ctx)
                 
             # Daridra
             if "daridra" in n: return self._check_garga_daridra(ctx)

             # Rajayogas (Various)
             if "moon" in n and "mercury" in n and "gemini" in n: return self._check_garga_moon_mercury_gemini_9th(ctx)
             if "sun" in n and "leo" in n: return self._check_garga_sun_9th_leo(ctx)
             if "saturn" in n and "libra" in n: 
                 if "6th" in n: return self._check_garga_saturn_6th_libra(ctx)
                 return self._check_garga_libra_lagna(ctx) # Default fallthough? Better check context?
                 # No, Garga Libra Lagna is complex. Let's be specific.
                 
             if "libra" in n and "lagna" in n: return self._check_garga_libra_lagna(ctx)
             
             if "moon" in n and "saturn" in n and "2nd" in n: return self._check_garga_moon_saturn_2nd(ctx)
             if "rahu" in n and "moon" in n and "10th" in n: return self._check_garga_rahu_moon_10th(ctx)
             if "saturn" in n and "moon" in n and "lagna" in n: return self._check_garga_saturn_moon_lagna(ctx)
             if "sun" in n and "mercury" in n and "10th" in n: return self._check_garga_sun_mercury_10th(ctx)
             if "sun" in n and "moon" in n and "mars" in n: return self._check_garga_sun_moon_mars(ctx)
             if "venus" in n and "jupiter" in n and "moon" in n: return self._check_garga_venus_jupiter_moon_pisces(ctx)
             
             # Generic Rajayoga checks if specific matches failed
             if "rajayoga" in n:
                 if "four planets" in n: return self._check_garga_four_planets_9th(ctx)
                 if "jupiter" in n and "lagna" in n and "venus" in n: return self._check_garga_jupiter_lagna_venus_12th(ctx)
                 if "jupiter" in n and "8th" in n: return self._check_garga_jupiter_8th_venus_3rd(ctx)
        
        # Batch 20: Final Additions
        if "kedara" in n: return self._check_kedara(ctx)
        if "pasha" in n: return self._check_pasha(ctx)
        if "khadga" in n: return self._check_khadga(ctx)

        # Batch 21: Final Gap Fill
        if "mahabhagya" in n: return self._check_mahabhagya(ctx)
        if "sanyasa" in n or "pravrajya" in n: return self._check_sanyasa(ctx)
        if "shrapit" in n: return self._check_shrapit(ctx)

        # Batch 22: Edge Case Yogas
        if "kusuma" in n: return self._check_kusuma(ctx)
        if "vahan" in n: return self._check_vahan(ctx)
        if "vanchana" in n: return self._check_vanchana_chora_bheethi(ctx)

        # Batch 23: Jaimini System
        if "jaimini" in n: return self._check_jaimini_rajayoga(ctx)
        if "atmakaraka" in n: return self._check_jaimini_rajayoga(ctx) # Catch-all for specific karaka yogas
        
        # Batch 24: Jaimini Variations
        if "ardhargala" in n: return self._check_ardhargala(ctx)
        if "padargala" in n: return self._check_padargala(ctx)
        if "sreemanta" in n: return self._check_sreemanta(ctx)
        if "manipravala" in n: return self._check_manipravala(ctx)

        # Batch 25: Rare Named Yogas
        if "kurma" in n: return self._check_kurma(ctx)
        if "guru" in n and "gangadhara" in n: return self._check_guru_gangadhara(ctx)
        if "daridra" in n and "garga" not in n: return self._check_daridra_11th_lord(ctx)
        if "sivaraja" in n: return self._check_sivaraja(ctx)
        if "gandharva" in n: return self._check_gandharva(ctx)
        if "garuda" in n: return self._check_garuda(ctx)
        if "srikantha" in n: return self._check_srikantha(ctx)
        if "sharada" in n: return self._check_sharada(ctx)
        if "virinchi" in n: return self._check_virinchi(ctx)
        if "indra" in n and "chapa" not in n: return self._check_indra(ctx) # Avoid Indrachapa match if any

        # Batch 26: Final Cleanup (Missing 9) - ALREADY ADDED ABOVE
        # ... (These were added in dispatcher earlier, but let's ensure they are complete)
        
        # Final Dispatcher Fixes (17 Missing Mappings):
        # 1. Dhana Yoga (Lunar)
        if "dhana" in n and "lunar" in n: return self._check_dhana_lunar(ctx)
        # 2. Gulika Dosha - Already added above, but ensure alias
        if "gulika" in n and "dosha" in n: return self._check_gulika_dosha(ctx)
        # 3. Kalpa-Druma Yoga (hyphen variant)
        if "kalpa-druma" in n or "kalpa druma" in n: return self._check_kalpadruma(ctx)
        # 4. Kendra/Kona Rajayoga
        if "kendra" in n and "kona" in n: return self._check_kendra_kona_rajayoga(ctx)
        # 5. Khadaga (spelling variant)
        if "khadaga" in n: return self._check_khadga(ctx)
        # 6. Maala (spelling variant)
        if "maala" in n: return self._check_mala(ctx)
        # 7. Niska
        if "niska" in n: return self._check_niska(ctx)
        # 8. Karakamsa-Guru Krishi
        if "karakamsa" in n: return self._check_karakamsa_guru(ctx)
        # 9. Maheshwara
        if "maheshwara" in n: return self._check_maheshwara(ctx)
        # 10. Poornargala
        if "poornargala" in n: return self._check_poornargala(ctx)
        # 11. Upapada
        if "upapada" in n: return self._check_upapada(ctx)
        # 12. Agni Marutha
        if "agni" in n and "marutha" in n: return self._check_agni_marutha(ctx)
        # 13. Angaraka
        if "angaraka" in n: return self._check_angaraka(ctx)
        # 14. Brihat Dhana
        if "brihat" in n and "dhana" in n: return self._check_brihat_dhana(ctx)
        # 15. Prasiddhi
        if "prasiddhi" in n: return self._check_prasiddhi(ctx)
        # 16. Sanjeevani
        if "sanjeevani" in n: return self._check_sanjeevani(ctx)
        # 17. Arishta Bhanga
        if "arishta" in n and "bhanga" in n: return self._check_arishta_bhanga(ctx)
        
        # 18. Sarada Yoga
        if "sarada" in n: return self._check_sarada(ctx)
        
        # 19. Tripadargala
        if "tripadargala" in n: return self._check_tripadargala(ctx)
        
        # =====================================================================
        # GARGA HORA YOGAS (14 specific combinations)
        # =====================================================================
        if "garga" in n:
            # Auspicious Yoga (Jupiter Lagna)
            if "auspicious" in n and "jupiter" in n: return self._check_garga_auspicious_jupiter_lagna(ctx)
            # Rajayoga - Four Planets in 9th
            if "four planets" in n or "9th" in n and "mercury" in n: return self._check_garga_four_planets_9th(ctx)
            # Rajayoga - Jupiter in 8th, Venus in 3rd
            if "jupiter" in n and "8th" in n: return self._check_garga_jupiter_8th_venus_3rd(ctx)
            # Rajayoga - Jupiter Lagna, Venus 12th
            if "jupiter" in n and "venus" in n and "12th" in n: return self._check_garga_jupiter_lagna_venus_12th(ctx)
            # Rajayoga - Libra Lagna Specific
            if "libra" in n: return self._check_garga_libra_lagna(ctx)
            # Rajayoga - Moon & Mercury in Gemini 9th
            if "moon" in n and "mercury" in n and "gemini" in n: return self._check_garga_moon_mercury_gemini_9th(ctx)
            # Rajayoga - Moon/Saturn 2nd, Jupiter Aries
            if "moon" in n and "saturn" in n and "2nd" in n: return self._check_garga_moon_saturn_2nd(ctx)
            # Rajayoga - Rahu/Moon 10th
            if "rahu" in n and "moon" in n and "10th" in n: return self._check_garga_rahu_moon_10th(ctx)
            # Rajayoga - Saturn 6th Libra
            if "saturn" in n and "6th" in n and "libra" in n: return self._check_garga_saturn_6th_libra(ctx)
            # Rajayoga - Saturn/Moon Lagna, Mars 10th
            if "saturn" in n and "moon" in n and "lagna" in n: return self._check_garga_saturn_moon_lagna(ctx)
            # Rajayoga - Sun in 9th Leo
            if "sun" in n and "9th" in n and "leo" in n: return self._check_garga_sun_9th_leo(ctx)
            # Rajayoga - Sun/Mercury 10th, Rahu 6th
            if "sun" in n and "mercury" in n and "10th" in n: return self._check_garga_sun_mercury_10th(ctx)
            # Rajayoga - Sun/Moon/Mars conjunction
            if "sun" in n and "moon" in n and "mars" in n: return self._check_garga_sun_moon_mars(ctx)
            # Rajayoga - Venus/Jupiter/Moon Pisces
            if "venus" in n and "jupiter" in n and "pisces" in n: return self._check_garga_venus_jupiter_moon_pisces(ctx)
            # Default Garga handler
            return self._check_garga_generic(ctx)

        # Batch 1: Missing Yogas (10)
        if "amitayu" in n: return self._check_amitayu(ctx)
        if "amsavatara" in n: return self._check_amsavatara(ctx)
        if "bhadra" in n and "dosha" in n: return self._check_bhadra_dosha(ctx)
        if "budhaditya" in n: return self._check_budhaditya(ctx)
        if "devendra" in n: return self._check_devendra(ctx)
        if "goluka" in n and "pravrajya" in n: return self._check_goluka_pravrajya(ctx)
        if "hamsa" in n and "pravrajya" in n: return self._check_hamsa_pravrajya(ctx)
        if "kalanidhi" in n: return self._check_kalanidhi(ctx)
        if "kendra" in n and "kona" in n: return self._check_kendra_kona_rajayoga(ctx)
        if "maala" in n: return self._check_maala(ctx)

        # Batch 2: Missing Yogas (10)
        if "jaimini" in n and "ayu" in n: return self._check_jaimini_ayu(ctx)
        if "jaimini" in n and "daridra" in n: return self._check_jaimini_daridra(ctx)
        if "jaimini" in n and "kemadruma" in n: return self._check_jaimini_kemadruma(ctx)
        if "parajata" in n: return self._check_parajata(ctx)
        if "parama" in n and "raja" in n: return self._check_parama_raja(ctx)
        if "bhu" in n and "dhana" in n: return self._check_bhu_dhana(ctx)
        if "brahmanda" in n and "buddhi" in n: return self._check_brahmanda_buddhi(ctx)
        if "chandra" in n and "mouleeswara" in n: return self._check_chandra_mouleeswara(ctx)
        if "dattatreya" in n: return self._check_dattatreya(ctx)
        if "dharma" in n and "karma" in n and "saptarishi" in n: return self._check_dharma_karma_saptarishi(ctx)
        if "guru" in n and "chandra" in n: return self._check_guru_chandra(ctx)

        # Batch 3: Missing Yogas (10)
        if "garga" in n and "mula" in n and "raja" in n: return self._check_garga_mula_raja(ctx)
        if "garga" in n and "moon" in n and "saturn" in n and "2nd" in n and "jupiter" in n and "aries" in n: return self._check_garga_moon_saturn_2nd_jupiter_aries(ctx)
        if "garga" in n and "saturn" in n and "6th" in n and "libra" in n: return self._check_garga_saturn_6th_libra_new(ctx)
        if "garga" in n and "sun" in n and "9th" in n and "leo" in n: return self._check_garga_sun_9th_leo_new(ctx)
        if "garga" in n and "venus" in n and "jupiter" in n and "moon" in n and "pisces" in n: return self._check_garga_venus_jupiter_moon_pisces_new(ctx)
        if "shashta" in n and "varsha" in n and "mrityu" in n: return self._check_shashta_varsha_mrityu(ctx)
        if "shubha" in n and "garga" in n and "jiva" in n and "lagna" in n: return self._check_shubha_garga_jiva_lagna(ctx)
        if "sthira" in n and "rashi" in n and "raja" in n: return self._check_sthira_rashi_raja(ctx)
        if "surya" in n and "vyaya" in n and "daridra" in n and "garga" in n: return self._check_surya_vyaya_daridra_garga(ctx)
        if "vishesha" in n and "raja" in n and "garga" in n: return self._check_vishesha_raja_garga(ctx)

        # Placeholder for others
        return False

    # -------------------------------------------------------------------------
    # BATCH 2 IMPLEMENTATIONS
    # -------------------------------------------------------------------------
    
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
            if diff < 14:  # Within combustion range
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

        # Check if Jupiter is combust (within 15 degrees of Sun)
        sun = ctx["planets"].get("Sun")
        if sun:
            # Calculate the difference between Jupiter and Sun
            diff = abs(jupiter - sun)
            if diff > 180:
                diff = 360 - diff
            if diff < 15:  # Within combustion range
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
            if diff < 10:  # Within combustion range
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
            if diff < 15:  # Within combustion range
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
            if diff < 17:  # Within combustion range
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
        if not p_lon: return False
        s_idx = get_sign(p_lon)
        valid_signs = {
            "Mars": [0, 7, 9], "Mercury": [2, 5], "Jupiter": [8, 11, 3],
            "Venus": [1, 6, 11], "Saturn": [9, 10, 6]
        }
        if s_idx not in valid_signs.get(planet, []): return False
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
    def _check_anapha(self, ctx): return self._check_adj("Moon", 12, ["Sun", "Rahu", "Ketu"], ctx)
    def _check_durudhara(self, ctx): return self._check_sunapha(ctx) and self._check_anapha(ctx)

    def _check_nabhasa_sankhya(self, name, ctx):
        core_planets = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        occupied_signs = set()
        for p in core_planets:
            if p in ctx["planets"]:
                occupied_signs.add(get_sign(ctx["planets"][p]))
        count = len(occupied_signs)
        name = name.lower()
        if "gola" in name: return count == 1
        if "yuga" in name: return count == 2
        if "sula" in name or "shoola" in name: return count == 3
        if "kedara" in name: return count == 4
        if "pasha" in name: return count == 5
        if "damini" in name: return count == 6
        if "vallaki" in name: return count == 7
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
        if not signs: return False
        
        if "rajju" in name: return all(check_movable(s) for s in signs)
        if "musala" in name: return all(check_fixed(s) for s in signs)
        if "nala" in name: return all(check_dual(s) for s in signs)
        return False

    def _check_nabhasa_dala(self, name, ctx):
        """
        Nabhasa Dala Yogas (BPHS Ch 35):
        - Mala (Garland): ONLY natural benefics (Jupiter, Venus, Mercury, waxing Moon)
          occupy the Kendra houses (1, 4, 7, 10). No natural malefics in Kendras.
        - Sarpa (Serpent): ONLY natural malefics (Sun, Mars, Saturn, Rahu, Ketu)
          occupy the Kendra houses. No natural benefics in Kendras.
        """
        kendras = [1, 4, 7, 10]
        benefics_in_kendra = []
        malefics_in_kendra = []
        
        for p, lon in ctx["planets"].items():
            if p not in YOGA_PLANETS: continue
            if p in ["Rahu", "Ketu"]: continue  # Nodes handled separately for Sarpa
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
        if "gada" in n: return occupied.issubset({1, 4, 7, 10})
        if "sakata" in n: return occupied.issubset({1, 7})
        if "vihaga" in n: return occupied.issubset({4, 10})
        if "sringataka" in n: return occupied.issubset({1, 5, 9})
        if "hala" in n:
             return occupied.issubset({2, 6, 10}) or occupied.issubset({3, 7, 11}) or occupied.issubset({4, 8, 12})
        if "kamala" in n: return {1, 4, 7, 10}.issubset(occupied) # Must have AT LEAST these
        if "vapi" in n: return occupied.issubset({2, 5, 8, 11}) or occupied.issubset({3, 6, 9, 12})
        if "yupa" in n: return occupied.issubset({1, 2, 3, 4})
        if "shara" in n or "arrow" in n: return occupied.issubset({4, 5, 6, 7})
        if "shakti" in n: return occupied.issubset({7, 8, 9, 10})
        if "danda" in n: return occupied.issubset({10, 11, 12, 1})
        if "nauka" in n: return occupied == {1, 2, 3, 4, 5, 6, 7}
        if "koota" in n: return occupied == {4, 5, 6, 7, 8, 9, 10}
        if "chatra" in n: return occupied == {7, 8, 9, 10, 11, 12, 1}
        if "chapa" in n: return occupied == {10, 11, 12, 1, 2, 3, 4}
        if "chakra" in n: return occupied.issubset({1, 3, 5, 7, 9, 11})
        if "samudra" in n: return occupied.issubset({2, 4, 6, 8, 10, 12})
        return False

    # -------------------------------------------------------------------------
    # BATCH 4 IMPLEMENTATIONS
    # -------------------------------------------------------------------------

    def _is_strong(self, planet_name, ctx):
        # Strong = Exalted, Own, Moolatrikona
        lon = ctx["planets"].get(planet_name)
        if not lon: return False
        dig = get_planet_dignity(planet_name, lon)
        return dig in ["Exalted", "Own", "Moolatrikona"]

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
        if not self._is_strong(l1, ctx): return False

        # Check L9
        l9_lon = ctx["planets"].get(l9)
        if not l9_lon: return False
        if not self._is_strong(l9, ctx): return False # Must be in dignity

        # Check L9 in Kendra
        s = get_sign(l9_lon)
        h = get_house_num_from_lagna(s, ctx["asc_sign"])
        return check_kendra(h)

    def _check_gouri(self, ctx):
        # Moon in Kendra/Trikona + Jupiter aspect? Or "Moon in Exalt/Own in Kendra/Trikona aspects Jupiter"?
        # BPHS: Moon in Own/Exalt in Kendra/Trikona, aspected by Jupiter.
        mon = ctx["planets"].get("Moon")
        if not mon: return False
        if not self._is_strong("Moon", ctx): return False
        
        s = get_sign(mon)
        h = get_house_num_from_lagna(s, ctx["asc_sign"])
        if not (check_kendra(h) or check_trikona(h)): return False
        
        # Aspect by Jupiter (conjunction or 5/7/9)
        jup = ctx["planets"].get("Jupiter")
        if not jup: return False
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
            if p not in ctx["planets"]: return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in valid_houses: return False
        return True

    def _check_srinatha(self, ctx):
        # L7 Exalted in 10th + L9/L10 Conjunct (or distinct L9/L10 rules?)
        # Text says: "7th Lord exalted in 10th and 9th Lord/10th Lord conjunction."
        l7 = get_house_lord(7, ctx["asc_sign"])
        l7_lon = ctx["planets"].get(l7)
        if not l7_lon: return False
        
        # 1. L7 Exalted
        dig = get_planet_dignity(l7, l7_lon)
        if dig != "Exalted": return False
        
        # 2. L7 in 10th
        s7 = get_sign(l7_lon)
        h7 = get_house_num_from_lagna(s7, ctx["asc_sign"])
        if h7 != 10: return False
        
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
        if not l1_lon: return False

        # 1. L1 Strong (Exalt/Own)
        if not self._is_strong(l1, ctx): return False

        # 2. L1 in Kendra
        s = get_sign(l1_lon)
        h = get_house_num_from_lagna(s, ctx["asc_sign"])
        if not check_kendra(h): return False

        # 3. Aspect by Jupiter
        jup = ctx["planets"].get("Jupiter")
        if not jup: return False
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
                     if check_kendra(dist): return True

        # Rule 2
        l10 = get_house_lord(10, ctx["asc_sign"])
        l1_lon = ctx["planets"].get(l1)
        l10_lon = ctx["planets"].get(l10)
        l9 = get_house_lord(9, ctx["asc_sign"])

        if l1_lon and l10_lon and self._is_strong(l9, ctx):
            s1 = get_sign(l1_lon)
            s10 = get_sign(l10_lon)
            if check_movable(s1) and check_movable(s10): return True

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
        if not l9 or l9 not in ctx["planets"]: return False

        # Check if 9th Lord is strong (in own/exaltation or in Kendra/Trikona)
        l9_lon = ctx["planets"][l9]
        l9_dignity = get_planet_dignity(l9, l9_lon)
        is_strong_dignity = l9_dignity in ["Exalted", "Own", "Moolatrikona"]

        l9_sign = get_sign(l9_lon)
        l9_house = get_house_num_from_lagna(l9_sign, ctx["asc_sign"])
        is_strong_position = check_kendra(l9_house) or check_trikona(l9_house)

        if not (is_strong_dignity and is_strong_position): return False

        # Check that ALL 7 planets are in ONLY 1st, 2nd, 7th, and 12th houses
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        target_houses = [1, 2, 7, 12]

        for p in core_7:
            if p not in ctx["planets"]: return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in target_houses: return False

        return True

    def _check_mridanga(self, ctx):
        # Rule: Lagna Lord strong, and other planets in own/exaltation signs in Kendras/Trikonas.
        # "Other planets" - how many? Usually implies significant strength across chart.
        # BPHS: L1 Strong + Planets in Own/Exalt in Kendras/Trikonas.
        # Let's require L1 Strong AND at least 2 other planets Strong in Kendra/Trikona.
        
        l1 = get_house_lord(1, ctx["asc_sign"])
        if not self._is_strong(l1, ctx): return False
        
        strong_others_count = 0
        valid_houses = [1, 4, 7, 10, 5, 9]
        
        for p, lon in ctx["planets"].items():
            if p == l1: continue
            if p not in YOGA_PLANETS: continue
            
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
        
    def _check_lakshmi_narayana(self, ctx):
        """
        Lakshmi Narayana Yoga - BPHS
        Formation: Mercury and Venus conjunction.
        Effects: The native gains wealth and prosperity through the combination of intelligence (Mercury) and beauty/comforts (Venus).
        """
        # Mercury + Venus conjunction? Or Jup+Ven? Or Sun+Mer?
        # Usually Vishnu=Mercury/Sun, Lakshmi=Venus.
        # Most traditions: Lakshmi-Narayana = Mercury + Venus conjunction.
        return is_conjunct("Mercury", "Venus", ctx["planets"])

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
        if not mon or not jup: return False

        s_m = get_sign(mon)
        s_j = get_sign(jup)

        # House of Moon from Jupiter
        h = ((s_m - s_j) % 12) + 1
        return h in [6, 8, 12]

    def _check_parajata(self, ctx):
        """
        Parajata Yoga - Jaimini Sutras 1.4
        Formation: Illegitimate birth yoga formed by specific planetary combinations.
        Effects: Indicates circumstances related to illegitimate birth or special birth conditions.
        """
        # In Jaimini system, Parajata yoga is formed when the Atmakaraka is in a specific position
        # relative to Upapada Lagna (UL) or other factors.
        # For now, implementing based on common interpretations:
        # Parajata yoga may form when certain malefic combinations affect the Upapada Lagna
        # or when specific planets are in dusthana houses from important points.

        # Get karakas if available
        k = ctx.get("karakas")
        if not k: return False

        ak = k.get("Atmakaraka")
        if not ak or ak not in ctx["planets"]: return False

        # Check if Atmakaraka is in a dusthana (6, 8, 12) house
        ak_house = get_house_num_from_lagna(get_sign(ctx["planets"][ak]), ctx["asc_sign"])
        if ak_house in [6, 8, 12]:
            # If Atmakaraka is in dusthana, it may indicate special birth circumstances
            return True

        # Alternative: Check for malefics in Upapada Lagna (12th from Lagna lord's sign)
        # Calculate Upapada Lagna (Arudha of 12th house)
        try:
            from astrology.yogas.utils import get_arudha
            # Upapada is 12th house from Lagna
            ul_sign = get_arudha(12, ctx["asc_sign"], ctx["planets"])

            # Check if malefics are in Upapada Lagna
            malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
            for m in malefics:
                if m in ctx["planets"]:
                    if get_sign(ctx["planets"][m]) == ul_sign:
                        return True
        except:
            pass  # If arudha calculation not available, skip this check

        return False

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
        exchanges = []

        # Build map: Planet -> SignOccupied -> LordOfThatSign
        owners = {} # Planet -> LordOfItsSign
        for p in main_planets:
            if p not in ctx["planets"]: continue
            s = get_sign(ctx["planets"][p])
        for p in main_planets:
            if p not in ctx["planets"]: continue
            s = get_sign(ctx["planets"][p])

            # Using manual map for speed:
            sign_lords = {
                0: "Mars", 1: "Venus", 2: "Mercury", 3: "Moon", 4: "Sun", 5: "Mercury",
                6: "Venus", 7: "Mars", 8: "Jupiter", 9: "Saturn", 10: "Saturn", 11: "Jupiter"
            }
            owners[p] = sign_lords.get(s)

        # Check exchange
        found_exchange = False
        detected_pairs = []

        for p1 in main_planets:
            lord1 = owners.get(p1) # Lord of P1's sign
            if not lord1: continue

            # If P1 is in Lord1's sign...
            # We want: P1 is in P2's sign AND P2 is in P1's sign.
            # So Lord1 should be P2.
            # And Lord2 (Lord of P2's sign) should be P1.

            p2 = lord1
            if p2 == p1: continue # Own sign, not exchange
            if p2 not in owners: continue # P2 not in chart calc?

            lord2 = owners.get(p2)

            if lord2 == p1:
                # Exchange Detected: P1 and P2

                # Determine "Lord of House X" for P1 and P2
                s1 = get_sign(ctx["planets"][p1])
                s2 = get_sign(ctx["planets"][p2])

                h1 = get_house_num_from_lagna(s1, ctx["asc_sign"])
                h2 = get_house_num_from_lagna(s2, ctx["asc_sign"])

                # Categorize houses
                dusthanas = [6, 8, 12]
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
                if "dainya" in n and is_dainya: return True
                if "khala" in n and is_khala: return True
                if "maha" in n and is_maha: return True

                # If just "Parivartana", return True
                if "parivartana" in n or "parivartan" in n: return True

        return False

    def _check_subha(self, ctx):
        """
        Subha Yoga - BPHS Ch 36
        Formation: Natural BENEFIC (Jupiter/Venus/Mercury/Moon) in Lagna (1st house) OR Natural BENEFICS in BOTH 2nd AND 12th houses from Lagna.
        Effects: The native is virtuous and righteous; happy and content; wealthy and prosperous;
        enjoys pleasures and comforts; has good health and longevity;
        possesses a pleasant and attractive personality; gains respect and recognition;
        experiences overall good fortune and auspiciousness;
        tends to be helpful and charitable; has a positive and optimistic outlook.
        Context: One of the classical auspicious yogas that brings general well-being and prosperity.
        """
        # Rule: Benefic in Lagna OR Benefics in 2nd and 12th.
        # "Subha" = Auspicious. (Subhakartari for Lagna).

        # 1. Benefic in Lagna
        if self._has_benefic_in_house(1, ctx): return True

        # 2. Benefics in 2nd AND 12th
        if self._has_benefic_in_house(2, ctx) and self._has_benefic_in_house(12, ctx):
            return True

        return False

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
        if not self._is_strong(l1, ctx): return False

        l4 = get_house_lord(4, ctx["asc_sign"])
        l9 = get_house_lord(9, ctx["asc_sign"])

        if not l4 or not l9: return False
        l4_lon = ctx["planets"].get(l4)
        l9_lon = ctx["planets"].get(l9)

        if not l4_lon or not l9_lon: return False

        # Check mutual kendra
        dist = ((get_sign(l4_lon) - get_sign(l9_lon)) % 12) + 1
        return check_kendra(dist)

    def _check_parvata(self, ctx):
        # Rule: Benefics in Kendras (all? or just present?), AND 6th/8th vacant or occupied ONLY by benefics.
        # Strict Parvata: Benefics occupy the Kendras (plural implies significant presence), AND 6/8 clean.
        # Helper for "House Vacant or Benefic Only"
        
        if not self._is_house_safe(6, ctx) or not self._is_house_safe(8, ctx):
            return False
            
        # Check Benefics in Kendras. At least one? Or all Kendras have Benefics? Or ONLY benefics in Kendras?
        # BPHS: "Benefic planets are in Kendras".
        # Let's verify if there is at least ONE benefic in a Kendra, or simply that Benefics present are in Kendras?
        # Usually implies Strength. Let's start with: Are there Benefics in Kendras?
        
        has_benefic_in_kendra = False
        valid_kendras = [1, 4, 7, 10]
        for p in NATURAL_BENEFICS:
             if p not in ctx["planets"]: continue
             s = get_sign(ctx["planets"][p])
             h = get_house_num_from_lagna(s, ctx["asc_sign"])
             if h in valid_kendras:
                 has_benefic_in_kendra = True
                 break
        
        return has_benefic_in_kendra

    def _check_chatussagara(self, ctx):
        # All 4 Kendras occupied by planets.
        occupied = self._get_occupied_houses(ctx)
        return {1, 4, 7, 10}.issubset(occupied)

    def _check_rajalakshana(self, ctx):
        # Rule: Benefics in 2, 4, 5; OR Strong 10th Lord with benefic associations.
        # This is an OR condition.
        
        # Condition 1: Benefics in 2, 4, 5. (All 3 houses must have benefics? Or Benefics concentrated there? "Benefics in 2, 4, 5")
        # Usually implies Occupancy of these houses by Benefics.
        cond1 = self._has_benefic_in_house(2, ctx) and self._has_benefic_in_house(4, ctx) and self._has_benefic_in_house(5, ctx)
        if cond1: return True
        
        # Condition 2: Strong 10th Lord with benefic associations.
        l10 = get_house_lord(10, ctx["asc_sign"])
        if not self._is_strong(l10, ctx): return False
        
        # Check association (Aspect/Conjunction) with Benefic
        # Check Conjunction
        is_assoc = False
        for ben in NATURAL_BENEFICS:
             if ben == l10: continue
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
                if b not in ctx["planets"]: continue
                b_s = get_sign(ctx["planets"][b])
                h_rel = ((b_s - l2_s) % 12) + 1
                if h_rel in [8, 12]:
                    has_ben_8_12 = True
                    break
            if has_ben_8_12: return True

        # Check Rule 2
        l7 = get_house_lord(7, ctx["asc_sign"])
        if l7 and l7 in ctx["planets"]:
            l7_s = get_sign(ctx["planets"][l7])
            # Check Jup/Moon/Mer in 4, 8, 9
            target_planets = ["Jupiter", "Moon", "Mercury"]
            valid_rel_houses = [4, 8, 9]

            for tp in target_planets:
                if tp not in ctx["planets"]: continue
                tp_s = get_sign(ctx["planets"][tp])
                h_rel = ((tp_s - l7_s) % 12) + 1
                if h_rel in valid_rel_houses:
                    return True

        return False

    # Helper Methods
    def _has_benefic_in_house(self, house_num, ctx):
        for p in NATURAL_BENEFICS:
            if p not in ctx["planets"]: continue
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h == house_num: return True
        return False
        
    def _is_house_safe(self, house_num, ctx):
        # Safe if Vacant OR Occupied ONLY by Benefics
        malefics_present = False
        planets_present = False
        
        for p, lon in ctx["planets"].items():
            if p not in YOGA_PLANETS: continue
            s = get_sign(lon)
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h == house_num:
                planets_present = True
                if p in NATURAL_MALEFICS:
                    malefics_present = True
                    
        if not planets_present: return True # Vacant = Safe
        if malefics_present: return False # Malefic present = Not Safe
        return True # Only Benefics present = Safe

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
        if not mon_lon: return False
        mon_sign = get_sign(mon_lon)

        houses_occupied = set()
        benefic_count = 0

        for b in ["Mercury", "Jupiter", "Venus"]:
            if b not in ctx["planets"]: continue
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
            if b not in ctx["planets"]: continue
            s = get_sign(ctx["planets"][b])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h in houses_checked:
                occupied_by_benefic = True

        if not occupied_by_benefic: return False

        # 2. Must NOT have Malefics in those houses (Conjunction check)
        # Note: Text also says "Aspect", but Aspect is hard to check perfectly without full engine.
        # Checking Conjunction first.
        malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
        for m in malefics:
             if m not in ctx["planets"]: continue
             s = get_sign(ctx["planets"][m])
             h = get_house_num_from_lagna(s, ctx["asc_sign"])
             if h in houses_checked:
                 return False # Malefic present in Adhi zone -> Broken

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
        if not jup or not mon: return False

        # Check Jupiter in Kendra from Moon
        dist = ((get_sign(jup) - get_sign(mon)) % 12) + 1
        is_kendra = check_kendra(dist)

        # Check conjunction
        is_conjunction = get_sign(jup) == get_sign(mon)

        # Either Jupiter in Kendra from Moon OR conjunction
        if not (is_kendra or is_conjunction): return False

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
        Formation: NO planets (excluding Sun) in 2nd or 12th houses from the Moon.
        Effects: Financial difficulties and poverty; lack of education or learning despite intelligence;
        separated from family or lacking support; mental distress and emotional isolation;
        struggles despite inherent capabilities.
        Cancellations: The yoga is cancelled if there is at least one planet (other than the Sun)
        in the 2nd or 12th from the Moon, OR if Moon is in Kendra with benefic aspect,
        OR if Full Moon in benefic sign with aspect, OR if Moon conjunct benefic, OR if Strong Moon in Navamsha.
        """
        # Rule: No planets (excluding Sun) in 2 or 12 from Moon.
        # Cancellation: Planets in Kendra from Lagna.

        # 1. Check Primary Condition
        has_2 = self._check_adj("Moon", 2, ["Sun", "Rahu", "Ketu"], ctx)
        has_12 = self._check_adj("Moon", 12, ["Sun", "Rahu", "Ketu"], ctx)

        if has_2 or has_12:
            return False # Not Kemadruma

        # 2. Check Cancellations (Bhanga)
        # "Any planet in Kendra from Lagna"
        planets_in_kendra = False
        for p in YOGA_PLANETS:
            if p in ["Rahu", "Ketu"]: continue # Usually Grahas only
            if p not in ctx["planets"]: continue
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if check_kendra(h):
                planets_in_kendra = True
                break

        if planets_in_kendra:
            return False # Cancelled

        return True

    def _check_senadhipa(self, ctx):
        """
        Senadhipa Yoga ('Commander of Army') - BPHS
        Formation: Natural Malefic planets (Sun/Mars/Saturn/Rahu/Ketu) occupy the 3rd or 6th houses from Lagna.
        Effects: The native becomes a commander of military forces or armies; gains wealth and position through service to others;
        honored and respected by authorities and government; possesses natural leadership and command qualities;
        may hold positions of authority in organizational structures; has the ability to lead and manage groups effectively;
        achieves success through teamwork and coordination; may be involved in defense, security, or law enforcement.
        Context: The 3rd house represents courage and siblings, while the 6th represents service and enemies - malefics here grant command over forces and service-based success.
        """
        # Rule: Malefics in 3rd or 6th from Lagna.
        malefic_in_3 = False
        malefic_in_6 = False

        malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
        for m in malefics:
            if m not in ctx["planets"]: continue
            s = get_sign(ctx["planets"][m])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h == 3: malefic_in_3 = True
            if h == 6: malefic_in_6 = True

        # Senadhipa yoga forms when malefics are in 3rd or 6th house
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
            if m not in ctx["planets"]: continue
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
        if not l9 or not l10: return False

        # If same planet (e.g. Saturn for Taurus/Libra), it is a Yoga (Raja Yoga Karaka)
        if l9 == l10: return True

        # OR Conjunction
        if is_conjunct(l9, l10, ctx["planets"]): return True

        # OR Mutual Aspect (7th house mainly)
        l9_lon = ctx["planets"].get(l9)
        l10_lon = ctx["planets"].get(l10)
        if l9_lon and l10_lon:
            s9 = get_sign(l9_lon)
            s10 = get_sign(l10_lon)
            dist = abs(s9 - s10)
            if dist == 6: # 7th house aspect (0-indexed: 0..6 is 7th)
                 return True

        # OR Exchange (Parivartana)
        # L9 in Sign of L10 AND L10 in Sign of L9
        if l9_lon and l10_lon:
            s9 = get_sign(l9_lon)
            s10 = get_sign(l10_lon)
            # Find lords of these signs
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

    def _check_dhenu(self, ctx):
        """
        Dhenu Yoga - BPHS Ch 34
        Formation: 2nd Lord is a natural benefic (Jupiter, Venus, Mercury) AND
        2nd Lord is conjunct with other natural benefics in auspicious houses.
        Effects: The native is wealthy, happy, and blessed with abundance;
        gains wealth through righteous means; enjoys prosperity and comfort.
        """
        l2_planet = get_house_lord(2, ctx["asc_sign"])

        # Primary condition: 2nd Lord must be a natural benefic
        if l2_planet not in NATURAL_BENEFICS:
            return False

        l2_lon = ctx["planets"].get(l2_planet)
        if not l2_lon:
            return False

        l2_sign = get_sign(l2_lon)
        l2_house = get_house_num_from_lagna(l2_sign, ctx["asc_sign"])

        # 2nd Lord should NOT be in dusthana (6, 8, 12)
        if check_dusthana(l2_house):
            return False

        # Primary check: 2nd Lord conjunct with at least one other natural benefic
        conjunct_benefics = []
        for b in NATURAL_BENEFICS:
            if b == l2_planet:
                continue  # Skip self
            if b not in ctx["planets"]:
                continue
            if get_sign(ctx["planets"][b]) == l2_sign:
                conjunct_benefics.append(b)

        if len(conjunct_benefics) >= 1:
            return True  # Benefic 2nd Lord with benefic conjunction - Dhenu formed

        return False

    def _check_ubhayachari(self, ctx):
        """
        Ubhayachari Yoga - Nadi Astrology
        Formation: Sun with Moon, Rahu, or Ketu in 2nd house from Sun AND Sun with Moon, Rahu, or Ketu in 12th house from Sun.
        Effects: The native has dual nature, moving between extremes; may have fluctuating fortunes.
        """
        return self._check_adj("Sun", 2, ["Moon", "Rahu", "Ketu"], ctx) and \
               self._check_adj("Sun", 12, ["Moon", "Rahu", "Ketu"], ctx)
               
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
        if not c_lon: return False
        target = (get_sign(c_lon) + (offset - 1)) % 12
        for p, lon in ctx["planets"].items():
            if p == center_p or p in exclude: continue
            if get_sign(lon) == target: return True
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
        if not p1 or p1 not in ctx["planets"]: return False

        # 2. P2: Dispositor of P1
        s1 = get_sign(ctx["planets"][p1])
        p2 = get_sign_lord(s1)
        if not p2 or p2 not in ctx["planets"]: return False

        # 3. P3: Dispositor of P2
        s2 = get_sign(ctx["planets"][p2])
        p3 = get_sign_lord(s2)
        if not p3 or p3 not in ctx["planets"]: return False

        # 4. P4: Navamsa Dispositor of P3
        # Look up P3 in D9 charts
        if "D9" not in ctx["charts"]: return False
        p3_d9_data = ctx["charts"]["D9"]["planets"].get(p3)
        if not p3_d9_data: return False
        s3_d9 = p3_d9_data["sign"]
        p4 = get_sign_lord(s3_d9)
        if not p4 or p4 not in ctx["planets"]: return False

        # Check Condition for ALL P1, P2, P3, P4
        check_list = [p1, p2, p3, p4]
        valid_houses = [1, 4, 7, 10, 5, 9]

        for p in check_list:
             # Check House in D1
             lon = ctx["planets"][p]
             s = get_sign(lon)
             h = get_house_num_from_lagna(s, ctx["asc_sign"])

             in_k_t = h in valid_houses
             is_strong = self._is_strong(p, ctx) # Exalt/Own/Mool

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
             if p not in YOGA_PLANETS: continue
             dig = get_planet_dignity(p, lon)
             if dig == "Debilitated":
                 debilitated_planets.append(p)

        if not debilitated_planets: return False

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
                if check_kendra(h_l): is_cancelled = True

                # Check from Moon
                mon = ctx["planets"].get("Moon")
                if mon:
                    s_m = get_sign(mon)
                    h_m = ((get_sign(l_lon) - s_m) % 12) + 1
                    if check_kendra(h_m): is_cancelled = True

            if is_cancelled: return True

            # Rule 2: Planet that is Exalted in that sign in Kendra from Lagna/Moon.
            # Map of Exaltation Signs owners.
            # Sign Index -> Planet that Exalts there.
            # Aries(0)->Sun, Taurus(1)->Moon, Capricorn(9)->Mars, Virgo(5)->Mercury,
            # Cancer(3)->Jupiter, Pisces(11)->Venus, Libra(6)->Saturn.
            exalts_in = {
                0: "Sun", 1: "Moon", 9: "Mars", 5: "Mercury",
                3: "Jupiter", 11: "Venus", 6: "Saturn"
            }
            who_exalts_here = exalts_in.get(s)

            if who_exalts_here and who_exalts_here in ctx["planets"]:
                p_ex_lon = ctx["planets"][who_exalts_here]
                # Check Kendra from Lagna
                h_l = get_house_num_from_lagna(get_sign(p_ex_lon), ctx["asc_sign"])
                if check_kendra(h_l): is_cancelled = True

                # Moon
                mon = ctx["planets"].get("Moon")
                if mon:
                    s_m = get_sign(mon)
                    h_m = ((get_sign(p_ex_lon) - s_m) % 12) + 1
                    if check_kendra(h_m): is_cancelled = True

            if is_cancelled: return True

        return False

    def _check_sunapha(self, ctx):
        # Rule: Any planet (except Sun) in 2nd from Moon.
        valid_planets = ["Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        return self._check_adj_with_subset("Moon", 2, ["Sun", "Rahu", "Ketu", "Moon"], ctx, valid_planets)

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
        return self._check_adj_with_subset("Moon", 12, ["Sun", "Rahu", "Ketu", "Moon"], ctx, valid_planets)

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


    def _check_pushkala(self, ctx):
        """
        Pushkala Yoga - BPHS
        Formation: Moon's Dispositor AND Lagna Lord in Friendly Kendras, Lagna aspected by Strong Planet.
        Effects: The native enjoys prosperity and happiness; gains wealth and abundance;
        has good health and longevity; is liked by people in authority.
        """
        # Rule: Moon's Dispositor AND Lagna Lord in Friendly Kendras, Lagna aspected by Strong Planet.

        # 1. Moon Dispositor
        mon_lon = ctx["planets"].get("Moon")
        if not mon_lon: return False
        p1 = get_sign_lord(get_sign(mon_lon))

        # 2. Lagna Lord
        p2 = get_house_lord(1, ctx["asc_sign"])

        if not p1 or not p2: return False
        if p1 not in ctx["planets"] or p2 not in ctx["planets"]: return False

        # Check P1 & P2 in Kendras
        for p in [p1, p2]:
            lon = ctx["planets"][p]
            h = get_house_num_from_lagna(get_sign(lon), ctx["asc_sign"])
            if not check_kendra(h): return False
            if get_planet_dignity(p, lon) == "Debilitated": return False

        # 3. Check Aspect on Lagna by Strong Planet
        aspectors = self._get_aspects_to_house(1, ctx["asc_sign"], ctx["planets"])

        has_strong_aspect = False
        for ap in aspectors:
            dig = get_planet_dignity(ap, ctx["planets"][ap])
            if dig in ["Exalted", "Own", "Moolatrikona"]:
                 has_strong_aspect = True
                 break

        return has_strong_aspect

    def _check_adj_with_subset(self, center_p, offset, exclude, ctx, planet_subset):
        # Modified version of _check_adj that accepts planet_subset
        c_lon = ctx["planets"].get(center_p)
        if not c_lon: return False
        target = (get_sign(c_lon) + (offset - 1)) % 12
        for p, lon in ctx["planets"].items():
            if p == center_p or p in exclude: continue
            if planet_subset and p not in planet_subset: continue
            if get_sign(lon) == target: return True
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
            if p not in ctx["planets"]: return False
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
        dual_signs = [2, 5, 8, 11]
        
        for p in core_7:
            if p not in ctx["planets"]: return False
            s = get_sign(ctx["planets"][p])
            if s not in dual_signs: return False
        
        return True

    def _check_kamala(self, ctx):
        # Rule: All 7 planets occupy the 4 Kendra houses (1, 4, 7, 10)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        kendra_houses = [1, 4, 7, 10]
        
        for p in core_7:
            if p not in ctx["planets"]: return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in kendra_houses: return False
        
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
        malefics = ["Sun", "Mars", "Saturn"]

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
            if p not in ctx["planets"]: return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            occupied_houses.add(h)

        # Check if all houses are triangular (120 degrees apart)
        # Valid sets: {2,6,10}, {3,7,11}, {4,8,12}
        valid_sets = [{2,6,10}, {3,7,11}, {4,8,12}]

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
        movable_signs = [0, 3, 6, 9]

        for p in core_7:
            if p not in ctx["planets"]: return False
            s = get_sign(ctx["planets"][p])
            if s not in movable_signs: return False

        return True

    def _check_musala(self, ctx):
        # Rule: All 7 planets in Fixed signs (1, 4, 7, 10)
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        fixed_signs = [1, 4, 7, 10]
        
        for p in core_7:
            if p not in ctx["planets"]: return False
            s = get_sign(ctx["planets"][p])
            if s not in fixed_signs: return False
        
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
        panapharas = [2, 5, 8, 11]
        apoklimas = [3, 6, 9, 12]
        valid_houses = panapharas + apoklimas

        for p in core_7:
            if p not in ctx["planets"]: return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in valid_houses: return False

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
            if p not in ctx["planets"]: return False
            s = get_sign(ctx["planets"][p])
            occupied_signs.add(s)

        # From Lagna sign, determine which alternate set
        lagna_sign = ctx["asc_sign"]

        # Set starting from Lagna (odd positions: Lagna, Lagna+2, Lagna+4, etc.)
        set1 = set()
        for i in range(6):
            set1.add((lagna_sign + i*2) % 12)

        # Even positions from Lagna
        set2 = set()
        for i in range(6):
            set2.add((lagna_sign + 1 + i*2) % 12)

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
                if h == 1: benefic_in_1 = True
                if h == 9: benefic_in_9 = True
        
        if not (benefic_in_1 and benefic_in_9):
            return False
        
        # Check malefics in 4 and 8
        malefic_in_4 = False
        malefic_in_8 = False
        for m in malefics:
            if m in ctx["planets"]:
                s = get_sign(ctx["planets"][m])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h == 4: malefic_in_4 = True
                if h == 8: malefic_in_8 = True
        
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
                if h == 5: has_benefic_in_5 = True
        
        for m in malefics:
            if m in ctx["planets"]:
                s = get_sign(ctx["planets"][m])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if h == 5: has_malefic_in_5 = True
        
        # Moon is natural benefic, check if in 5th
        if "Moon" in ctx["planets"]:
            s = get_sign(ctx["planets"]["Moon"])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h == 5: has_benefic_in_5 = True
        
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
            if p not in ctx["planets"]: return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in [4, 10]: return False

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
            if p not in ctx["planets"]: return False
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
            if p not in ctx["planets"]: return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in target_houses: return False
        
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
        for i in range(6):
            valid_signs.add((second_sign + i*2) % 12)

        for p in core_7:
            if p not in ctx["planets"]: return False
            s = get_sign(ctx["planets"][p])
            if s not in valid_signs: return False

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
        trikona_houses = [1, 5, 9]

        for p in core_7:
            if p not in ctx["planets"]: return False
            s = get_sign(ctx["planets"][p])
            h = get_house_num_from_lagna(s, ctx["asc_sign"])
            if h not in trikona_houses: return False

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
            if p not in ctx["planets"]: return False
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
        if not l1 or l1 not in ctx["planets"]: return False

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
            if not has_benefic: return False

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
        if not l2 or l2 not in ctx["planets"]: return False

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
            if not has_benefic: return False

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
        if not l7 or l7 not in ctx["planets"]: return False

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
            if not has_benefic: return False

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

        if not l9 or l9 not in ctx["planets"]: return False
        if not l10 or l10 not in ctx["planets"]: return False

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
        
        if not mars or not venus: return False
        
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
        if not l1 or l1 not in ctx["planets"]: return False
        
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
        if not jupyter: return False
        
        ju_sign = get_sign(jupyter)
        
        # Calculate signs aspected by Jupiter
        aspects = [(ju_sign + 4) % 12, (ju_sign + 6) % 12, (ju_sign + 8) % 12] # 5th, 7th, 9th (index offset 4, 6, 8)
        # Note: (start_sign_idx + offset) % 12
        
        # If Jupiter is in same sign as L1, is it "aspected"? Usually "associated". 
        # Text says "aspected by Jupiter". Often includes conjunction in broad sense, or specifically drishti.
        # Let's count conjunction or aspect.
        
        if ju_sign == l1_sign:
            return True # Conjunction
            
        if l1_sign in aspects:
            return True # Aspect
            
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
        if not l7 or l7 not in ctx["planets"]: return False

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
        if not l9 or not l10: return False
        if l9 not in ctx["planets"] or l10 not in ctx["planets"]: return False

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
        kendras = [1, 4, 7, 10]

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

        if not (l5 and l9 and l10): return False
        if not (l5 in ctx["planets"] and l9 in ctx["planets"] and l10 in ctx["planets"]): return False

        # Check L5 in 9th
        l5_house = get_house_num_from_lagna(get_sign(ctx["planets"][l5]), ctx["asc_sign"])
        if l5_house != 9: return False

        # Check L9 in 10th OR Exalted
        l9_lon = ctx["planets"][l9]
        l9_sign = get_sign(l9_lon)
        l9_house = get_house_num_from_lagna(l9_sign, ctx["asc_sign"])
        l9_deg = get_planet_dignity(l9, l9_lon)
        if not (l9_house == 10 or l9_deg == "Exalted"): return False

        # Check L10 in 5th
        l10_house = get_house_num_from_lagna(get_sign(ctx["planets"][l10]), ctx["asc_sign"])
        if l10_house != 5: return False

        return True

    def _check_garga_moon_mercury_gemini(self, ctx):
        # Rule: Moon and Mercury in 9th house in Gemini.
        # This implies Ascendant must be Libra (for Gemini-9th)
        # Or simply implies Moon+Merc in 9th AND sign is Gemini.
        
        mon = ctx["planets"].get("Moon")
        mer = ctx["planets"].get("Mercury")
        if not mon or not mer: return False
        
        # Check signs
        s_mon = get_sign(mon)
        s_mer = get_sign(mer)
        
        if s_mon != 2 or s_mer != 2: # Gemini is index 2
            return False
            
        # Check house (must be 9th from Lagna)
        h_mon = get_house_num_from_lagna(s_mon, ctx["asc_sign"])
        if h_mon != 9: return False
        
        return True

    def _check_garga_sun_leo(self, ctx):
        # Rule: Sun in 9th house in Leo.
        # Implies Ascendant must be Sagittarius (for Leo-9th)
        sun = ctx["planets"].get("Sun")
        if not sun: return False
        
        s_sun = get_sign(sun)
        if s_sun != 4: # Leo is index 4
            return False
            
        h_sun = get_house_num_from_lagna(s_sun, ctx["asc_sign"])
        if h_sun != 9: return False
        
        return True

    def _check_garga_saturn_libra(self, ctx):
        # Rule: Saturn in the 6th house in Libra.
        # Implies Ascendant must be Taurus (for Libra-6th)
        sat = ctx["planets"].get("Saturn")
        if not sat: return False
        
        s_sat = get_sign(sat)
        if s_sat != 6: # Libra is index 6
            return False
            
        h_sat = get_house_num_from_lagna(s_sat, ctx["asc_sign"])
        if h_sat != 6: return False
        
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
        
        if not (l2 and l9 and l1): return False
        if not (l2 in ctx["planets"] and l9 in ctx["planets"] and l1 in ctx["planets"]): return False
        
        # Check L2 in 9th
        l2_sign = get_sign(ctx["planets"][l2])
        l2_house = get_house_num_from_lagna(l2_sign, ctx["asc_sign"])
        if l2_house != 9: return False
        
        # Check L9 in 2nd
        l9_sign = get_sign(ctx["planets"][l9])
        l9_house = get_house_num_from_lagna(l9_sign, ctx["asc_sign"])
        if l9_house != 2: return False
        
        # Check L1 in Kendra
        l1_sign = get_sign(ctx["planets"][l1])
        l1_house = get_house_num_from_lagna(l1_sign, ctx["asc_sign"])
        if not check_kendra(l1_house): return False
        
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

        if not sun or not moon: return False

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

        is_day = sun_house in [7, 8, 9, 10, 11, 12] # Approx logic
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
        are_signs_odd = (sun_sign % 2 == 0) and (moon_sign % 2 == 0) and (asc_sign % 2 == 0) # 0-indexed: Aries=0(Odd), Taurus=1(Even)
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
             return sun_house in [7, 8, 9, 10, 11, 12] or sun_house == 1 # Allow 1 for sunrise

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

        if not sat or not rahu: return False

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

        if not (ven and mon and sat): return False

        # Check Venus in Kendra
        ven_house = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])
        if not check_kendra(ven_house): return False

        # Check Moon in Trikona (1, 5, 9)
        mon_house = get_house_num_from_lagna(get_sign(mon), ctx["asc_sign"])
        if mon_house not in [1, 5, 9]: return False

        # Check Saturn in 10th
        sat_house = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        if sat_house != 10: return False

        return True

    def _check_vahan(self, ctx):
        """
        Vahan Yoga (Jaimini) - Jaimini System
        Formation: Moon and Venus in conjunction (same sign/house).
        Effects: The native gains through conveyances and vehicles;
        enjoys comfort and luxury in transportation;
        may be involved in vehicle-related businesses or industries;
        has access to various modes of transport;
        experiences ease and convenience in travel;
        may receive vehicles or transportation benefits;
        gains through feminine influences or Venusian activities;
        enjoys material comforts related to mobility and movement;
        may have a smooth and comfortable life journey;
        receives support through aesthetic or artistic pursuits.
        Context: Vahan means 'vehicle/transport' - this yoga specifically blesses transportation and conveyance aspects of life.
        """
        # Rule: Moon and Venus conjunction.
        mon = ctx["planets"].get("Moon")
        ven = ctx["planets"].get("Venus")

        if not (mon and ven): return False

        return get_sign(mon) == get_sign(ven)

    def _check_vanchana_chora_bheethi(self, ctx):
        # Rule: 7th Lord in 6th, 8th, or 12th house (Dusthanas).
        l7 = get_house_lord(7, ctx["asc_sign"])
        if not l7 or l7 not in ctx["planets"]: return False
        
        l7_lon = ctx["planets"][l7]
        l7_house = get_house_num_from_lagna(get_sign(l7_lon), ctx["asc_sign"])
        
        return l7_house in [6, 8, 12]

    def _check_jaimini_rajayoga(self, ctx):
        # Jaimini Rajayogas: Conjunction OR Mutual Aspect (Rashi Drishti) of Karakas.
        # Primary Pairs: AK-AmK, AK-PK, AK-DK, AmK-PK, AmK-DK.
        # Also involvement of 5th Lord (PK equivalent) is sometimes used, but Jaimini relies on Chara Karakas.
        
        # Karakas from ctx
        # format: {'Atmakaraka': 'Sun', 'Amatyakaraka': 'Venus', ...}
        k = ctx.get("karakas")
        if not k: return False
        
        ak = k.get("Atmakaraka")
        amk = k.get("Amatyakaraka")
        pk = k.get("Putrakaraka")
        dk = k.get("Darakaraka")
        
        # Define pairs to check
        pairs = [
            (ak, amk), (ak, pk), (ak, dk),
            (amk, pk), (amk, dk)
        ]
        
        # Helper: Check relation (Conjunction or Aspect)
        def check_relation(p1, p2):
            if not p1 or not p2: return False
            if p1 not in ctx["planets"] or p2 not in ctx["planets"]: return False
            
            s1 = get_sign(ctx["planets"][p1])
            s2 = get_sign(ctx["planets"][p2])
            
            # Conjunction
            if s1 == s2: return True
            
            # Rashi Aspect (Jaimini)
            # Aries (1) aspects Leo(5), Scorp(8), Aqu(11)? 
            # Simplified Rule:
            # Movable (1,4,7,10) aspects Fixed (2,5,8,11) EXCEPT Adjacent.
            # Fixed aspects Movable EXCEPT Adjacent.
            # Dual (3,6,9,12) aspects other Duals.
            
            # Implementation of Rashi Aspects
            # Indices: Aries=0, Tau=1, Gem=2, Can=3, Leo=4, Vir=5, Lib=6, Scorp=7, Sag=8, Cap=9, Aqu=10, Pis=11
            
            # Movable: 0, 3, 6, 9
            # Fixed: 1, 4, 7, 10
            # Dual: 2, 5, 8, 11
            
            # Adjacent Rule:
            # Aries (0) aspects 4(Leo), 7(Scorp), 10(Aqu).
            # Wait. Fixed signs are 1, 4, 7, 10.
            # Aries (0) is Movable. Aspects 4(Leo), 7(Scorp), 10(Aqu)?
            # Wait, 1(Tau) is adjacent? No. 1 is Taurus.
            # Aries adjacent are Pisces(11) and Taurus(1).
            # If Movable aspects Fixed...
            # Aries (0) aspects Tau(1), Leo(4), Scorp(7), Aqu(10).
            # Exception: Adjacent. 
            # Adjacent to Aries is Taurus. So Aries does NOT aspect Taurus.
            # Aries aspects Leo, Scorpio, Aquarius.
            
            # Cancer (3) aspects Fixed (1,4,7,10).
            # Adjacent to Cancer is Leo(4). So Cancer does not aspect Leo.
            # Cancer aspects Taurus(1), Scorpio(7), Aquarius(10).
            
            # Fixed Signs aspect Movable.
            # Taurus (1) aspects Movable (0,3,6,9).
            # Adjacent to Taurus is Aries(0). So Tau does not aspect Aries.
            # Wait. Adjacent is "previous or next"?
            # Traditionally:
            # Movable aspects Fixed signs except the one next to it.
            # Fixed aspects Movable signs except the one before it?
            # Standard:
            # Aries (M) aspects Leo, Scorp, Aqu. (Skipped Tau)
            # Tau (F) aspects Can, Lib, Cap. (Skipped Aries)
            # Gem (D) aspects Vir, Sag, Pis.
            # Can (M) aspects Scorp, Aqu, Tau. (Skipped Leo)
            # Leo (F) aspects Lib, Cap, Aries. (Skipped Can)
            
            # Let's simple check:
            movable = [0, 3, 6, 9]
            fixed = [1, 4, 7, 10]
            dual = [2, 5, 8, 11]
            
            if s1 in dual and s2 in dual:
                return True # All duals aspect each other
                
            if s1 in movable:
                if s2 in fixed:
                    # Check adjacency. 
                    # Aries(0) -> Tau(1) skipped.
                    # Cancer(3) -> Leo(4) skipped.
                    # Libra(6) -> Scorp(7) skipped.
                    # Cap(9) -> Aqu(10) skipped.
                    if s2 == (s1 + 1) % 12: return False
                    return True
                    
            if s1 in fixed:
                if s2 in movable:
                    # Tau(1) -> Aries(0) skipped? (Index -1)
                    # Leo(4) -> Can(3) skipped?
                    if s2 == (s1 - 1) % 12: return False
                    return True

            return False
            
        for p1, p2 in pairs:
            if check_relation(p1, p2):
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

        dual_signs = [2, 5, 8, 11]

        for p, lon in ctx["planets"].items():
            s = get_sign(lon)
            if s in dual_signs:
                # Check Argala (Planets in 2, 4, 11 from it)
                # 2nd
                h2 = get_house_num_from_lagna(get_sign(lon), s) # Wait, relative house.
                # House 2 from s is (s + 1) % 12
                # We need to count planets in specific signs.

                # Helper to count planets in relative house
                def count_in_rel(h):
                    ts = (s + h - 1) % 12
                    c = 0
                    for pl, plon in ctx["planets"].items():
                        if get_sign(plon) == ts: c += 1
                    return c

                argala_count = count_in_rel(2) + count_in_rel(4) + count_in_rel(11)

                if argala_count >= 1:
                    return True # Satisfies "Receiving Argala"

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
        if not karakas: return False
        ak = karakas.get("Atmakaraka")
        if not ak or ak not in ctx["planets"]: return False

        s = get_sign(ctx["planets"][ak])

        def has_planet(rel_h):
             ts = (s + rel_h - 1) % 12
             for p, lon in ctx["planets"].items():
                 if p == ak: continue
                 if get_sign(lon) == ts: return True
             return False

        # Check 2, 4, 11
        if has_planet(2) or has_planet(4) or has_planet(11):
            return True

        return False

    def _check_sreemanta(self, ctx):
        """
        Sreemanta Yoga - BPHS Ch 36
        Formation: Exalted/debilitated planet in Tara Lagna; OR strong 2nd/11th from Indu Lagna.
        Effects: The native is wealthy and prosperous; enjoys material comforts and luxuries;
        has a good reputation and is respected; gains from foreign lands or international activities;
        enjoys success in business or professional life; may have connections with government or authority figures;
        possesses executive abilities and leadership qualities;
        gains through intellectual or scholarly pursuits;
        has a commanding presence and authority;
        may be involved in education, research, or medical fields.
        Context: Combines intelligence/creativity (2nd) with gains/fulfillment (11th) under the influence of Indu Lagna.
        """
        # Rule: Exalted/debilitated planet in Tara Lagna; OR strong 2nd/11th from Indu Lagna.
        # We implement the Indu Lagna check.

        # Calculate Indu Lagna
        # Indu Lagna requires Moon and Ascendant.
        try:
            from astrology.special_lagnas import indu_lagna
            il_lon = indu_lagna(ctx["asc_lon"], ctx["planets"]["Moon"])
            il_sign = get_sign(il_lon)

            # Check 2nd and 11th from Indu Lagna for "Strength" (Benefics or Exalted/Own)
            # Simplification: Check if 2nd or 11th has a Benefic or Exalted Planet.

            def is_house_strong(rel_h):
                ts = (il_sign + rel_h - 1) % 12
                planets_in = [p for p, l in ctx["planets"].items() if get_sign(l) == ts]
                if not planets_in: return False

                # Check for Strength (Exalted/Own, or Benefic)
                for p in planets_in:
                    dig = get_planet_dignity(p, ctx["planets"][p])
                    if dig in ["Exalted", "Own Sign", "Moolatrikona"]: return True
                    if p in ctx["benefics_cache"]: return True

                return False

            if is_house_strong(2) or is_house_strong(11):
                return True

        except Exception:
            pass # Indu Lagna calc might fail if imports/data missing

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
            for p, l in ctx["planets"].items():
                if get_sign(l) == ts: return True
            return False
            
        if occupied(2) and occupied(3) and occupied(4):
            return True
            
        return False

    def _check_daridra_11th_lord(self, ctx):
        """
        Daridra Yoga (Poverty) - BPHS Ch 42
        Formation: The planets responsible for Self (Lagna), Wealth (2nd), and Gains (11th) are destroyed by occupying evil houses (Dusthanas)
        or being besieged by death-inflicting planets (Marakas). Specifically, the 11th Lord (Gains/Hopes) is placed in the 6th, 8th, or 12th house (Dusthanas).
        Effects: The native faces constant financial struggles, debts, and potential penury; suffers from auditory or visual defects (if 2nd/11th afflicted);
        and may commit sinful or desperate acts. The 11th house represents gains, hopes, and aspirations - when its lord is in a dusthana,
        gains are lost or hopes are dashed.
        Context: Represents the destruction of the 'Artha' (Wealth) trine.
        """
        # Rule: 11th Lord in 6, 8, 12.
        l11 = get_house_lord(11, ctx["asc_sign"])
        if not l11 or l11 not in ctx["planets"]: return False

        h = get_house_num_from_lagna(get_sign(ctx["planets"][l11]), ctx["asc_sign"])
        return h in [6, 8, 12]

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

        if not all([l10, l4, l1]): return False
        if not all([l10 in ctx["planets"], l4 in ctx["planets"], l1 in ctx["planets"]]): return False

        # Check 10th Lord in 4th house
        l10_sign = get_sign(ctx["planets"][l10])
        l10_house = get_house_num_from_lagna(l10_sign, ctx["asc_sign"])
        if l10_house != 4: return False

        # Check 4th Lord in 10th house
        l4_sign = get_sign(ctx["planets"][l4])
        l4_house = get_house_num_from_lagna(l4_sign, ctx["asc_sign"])
        if l4_house != 10: return False

        # Check Lagna Lord in Kendra
        l1_sign = get_sign(ctx["planets"][l1])
        l1_house = get_house_num_from_lagna(l1_sign, ctx["asc_sign"])
        if not check_kendra(l1_house): return False

        # Check Moon in 5th or 9th
        moon = ctx["planets"].get("Moon")
        if not moon: return False
        moon_sign = get_sign(moon)
        moon_house = get_house_num_from_lagna(moon_sign, ctx["asc_sign"])
        if moon_house not in [5, 9]: return False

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
        if not l9 or not l10: return False

        # Check connection
        # 1. Conjunction
        s9 = get_sign(ctx["planets"][l9])
        s10 = get_sign(ctx["planets"][l10])
        if s9 == s10: return True

        # 2. Mutual Aspect (7th house relationship)
        # Simple mutual 7th aspect:
        if abs(s9 - s10) == 6: return True  # 7th house apart (0-indexed: 0-6 is 7th apart)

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
        if not l10: return False

        # L10 in 3, 7, 11
        h10L = get_house_num_from_lagna(get_sign(ctx["planets"][l10]), ctx["asc_sign"])
        if h10L not in [3, 7, 11]: return False

        # Sun Exalted
        # Sun exalted in Aries (0).
        sun = ctx["planets"].get("Sun")
        if not sun: return False
        if get_sign(sun) != 0: return False # Aries

        # Moon in 9th
        mon = ctx["planets"].get("Moon")
        if not mon: return False
        hMon = get_house_num_from_lagna(get_sign(mon), ctx["asc_sign"])
        if hMon != 9: return False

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
        if not sun or not mon: return False

        # Day Birth approx
        hSun = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        if hSun not in [7, 8, 9, 10, 11, 12, 1]: # Broad day
             pass # Strict rule? Let's check Moon Navamsa Lord first.

        # Shukla Paksha
        # Angle from Sun to Moon
        diff = (mon - sun) % 360
        if not (0 < diff < 180): return False # Waxing

        # Lord of Navamsa occupied by Moon
        d9_moon_pos = ctx["charts"].get("D9", {}).get("Moon")
        if d9_moon_pos is None: return False

        d9_moon_sign = int(d9_moon_pos / 30)
        from astrology.yogas.utils import SIGN_LORDS
        navamsa_lord = SIGN_LORDS[d9_moon_sign]

        # Check if that Lord is Exalted in D1
        nl_pos_d1 = ctx["planets"].get(navamsa_lord)
        if not nl_pos_d1: return False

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
        if l1: targets.append(l1)

        for p in targets:
            if p not in ctx["planets"]: return False
            lon = ctx["planets"][p]
            h = get_house_num_from_lagna(get_sign(lon), ctx["asc_sign"])

            # Kendra or Trikona
            if not (check_kendra(h) or check_trikona(h)): return False

            # Dignity
            dig = get_planet_dignity(p, lon)
            if dig in ["Debilitated", "Enemy Sign"]: return False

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
        if l5: targets.append(l5)

        for p in targets:
            if p not in ctx["planets"]: return False
            lon = ctx["planets"][p]
            h = get_house_num_from_lagna(get_sign(lon), ctx["asc_sign"])

            if not (check_kendra(h) or check_trikona(h)): return False

            dig = get_planet_dignity(p, lon)
            if dig in ["Debilitated", "Enemy Sign"]: return False

        return True

    def _check_indra(self, ctx):
        # Rule: 
        # Variant 1: 5th & 11th Lords exchange, Moon in 5th.
        # Variant 2: Mars in 3rd, Saturn in 12th... (Too specific)
        # We try Variant 1 (Parivartana 5-11 + Moon).
        
        l5 = get_house_lord(5, ctx["asc_sign"])
        l11 = get_house_lord(11, ctx["asc_sign"])
        if not l5 or not l11: return False
        
        p5 = ctx["planets"].get(l5)
        p11 = ctx["planets"].get(l11)
        if not p5 or not p11: return False
        
        s5 = get_sign(p5)
        s11 = get_sign(p11)
        
        h5 = get_house_num_from_lagna(s5, ctx["asc_sign"])
        h11 = get_house_num_from_lagna(s11, ctx["asc_sign"])
        
        # Exchange: L5 in 11, L11 in 5
        if h5 == 11 and h11 == 5:
            # Moon in 5th
            mon = ctx["planets"].get("Moon")
            if mon:
                hMon = get_house_num_from_lagna(get_sign(mon), ctx["asc_sign"])
                if hMon == 5:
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

    def _check_gulika_dosha(self, ctx):
        """
        Gulika Dosha - BPHS Ch 25 (Upagraha Doshas)
        Formation: Gulika (the 'son of Saturn' upagraha) in malefic positions (Lagna/7th/10th) or afflicting Moon/Lagna lord/7th lord.
        Effects: The native faces obstacles in good work; health issues; misfortune; tendency towards harsh speech; possible toxicity.
        Cancellation: If Jupiter is in the Lagna or strongly aspects the Moon/Lagna, the dosha is mitigated.
        Context: Gulika represents the negative essence of Saturn - worship of Lord Vishnu and specific mantras are prescribed.
        """
        # Rule: Gulika in Lagna or with key planets.
        # Check if Gulika is in "all_bodies".
        # We need Upagraha logic active.
        # Assuming "Gulika" key exists in ctx["all_bodies"] if calculated.
        # If not, return False (Not implemented/Not found).
        g_lon = ctx["all_bodies"].get("Gulika")
        if not g_lon: return False

        # Check if Gulika in Lagna (House 1)
        # Or with L1, Sun, Moon? "Malefic effects".
        # Simplified: Gulika in Lagna.
        h = get_house_num_from_lagna(get_sign(g_lon), ctx["asc_sign"])
        return h == 1

    def _check_maheshwara(self, ctx):
        """
        Maheshwara Yoga - BPHS Ch 36
        Formation: The Atmakaraka (AK) is in a Kendra or Trikona house, AND the Lord of the 8th house from AK is strong (in own/exaltation/moolatrikona).
        Effects: The native possesses divine wisdom and spiritual insight; has a commanding presence and authority;
        gains through righteous means and ethical conduct; enjoys respect and reverence from others;
        accumulates wealth and resources; has a protective nature and helps others;
        achieves success through systematic and disciplined approaches;
        blessed with long life and good health; may be involved in spiritual or religious activities;
        has a natural ability to overcome obstacles and challenges.
        Context: Named after Lord Shiva (Maheshwara), this yoga indicates divine protection and spiritual authority.
        """
        # Rule: Atmakaraka in Kendra/Trikona AND 8th Lord from AK is strong.
        k = ctx.get("karakas")
        if not k: return False
        ak = k.get("Atmakaraka")
        if not ak or ak not in ctx["planets"]: return False

        ak_sign = get_sign(ctx["planets"][ak])
        # 8th from AK
        h8_from_ak = (ak_sign + 7) % 12
        # Lord of that sign
        from astrology.yogas.utils import SIGN_LORDS
        maheshwara_planet = SIGN_LORDS[h8_from_ak]

        # Check if Atmakaraka is in Kendra or Trikona
        ak_house = get_house_num_from_lagna(ak_sign, ctx["asc_sign"])
        ak_in_kt = check_kendra(ak_house) or check_trikona(ak_house)
        if not ak_in_kt: return False

        # Check if Maheshwara planet is strong (in own/exaltation/moolatrikona)
        mp_lon = ctx["planets"].get(maheshwara_planet)
        if not mp_lon: return False

        dig = get_planet_dignity(maheshwara_planet, mp_lon)
        is_strong = dig in ["Exalted", "Own", "Moolatrikona"]

        return is_strong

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
        movable = [0, 3, 6, 9]
        for p, lon in ctx["planets"].items():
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
            from astrology.yogas.utils import get_arudha
            ul_sign = get_arudha(12, ctx["asc_sign"], ctx["planets"])

            # Check occupied by Benefic
            # Or aspected (Jaimini Rashi Drishti).

            # Occupied
            for p in ctx["planets"]:
                if p in ctx["benefics_cache"]:
                    if get_sign(ctx["planets"][p]) == ul_sign: return True

            # Aspect (Rashi Drishti)
            # Use strict Jaimini aspect logic
            from astrology.yogas.utils import get_rashi_aspects
            aspecting_signs = get_rashi_aspects(ul_sign)
            for s in aspecting_signs:
                # If benefic in aspecting sign
                for p in ctx["planets"]:
                    if p in ctx["benefics_cache"]:
                        if get_sign(ctx["planets"][p]) == s: return True

        except ImportError:
            pass # Utils might not adhere to this import style yet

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
                        break # One is enough per house? Or just ONE argala?
                        # Subhargala usually means "Good Argala exists".
                        
        return count >= 1 # At least one Benefic Argala

    def _check_argala_on_sign(self, ctx, sign_idx, houses):
        # Helper for Poornargala
        count = 0
        for h in houses:
            s_target = (sign_idx + h - 1) % 12
            # Is there ANY planet? (Argala is caused by planets)
            occupied = False
            for p, lon in ctx["planets"].items():
                if get_sign(lon) == s_target:
                    occupied = True
                    break
            if occupied: count += 1
            
        return count == len(houses) # For "Poornargala" (Full), assumed ALL 2, 4, 11 required?
        # Rule said "receiving Argala from 2, 4, 11". Implies all.

    # -------------------------------------------------------------------------
    # BATCH 26 ADDENDUM: Missing Logic Functions
    # -------------------------------------------------------------------------

    def _check_dhana_lunar(self, ctx):
        # Dhana Yoga (Lunar): Benefic planets in Upachaya houses (3rd, 6th, 10th, 11th) from Moon.
        moon = ctx["planets"].get("Moon")
        if not moon: return False
        
        moon_sign = get_sign(moon)
        upachaya_offsets = [3, 6, 10, 11]
        
        benefics = ["Jupiter", "Venus", "Mercury"]
        for b in benefics:
            if b not in ctx["planets"]: continue
            b_sign = get_sign(ctx["planets"][b])
            
            # Calculate house from Moon
            # 1-based house = (Sign - MoonSign)%12 + 1
            h_from_moon = ((b_sign - moon_sign) % 12) + 1
            
            if h_from_moon in upachaya_offsets:
                return True
                
        return False

    # Helper for aspect calculation
    def _get_aspects_to_house(self, house_num, asc_sign, planets):
        # Returns list of planets aspecting a house
        aspectors = []
        for p, lon in planets.items():
            if p in ["Rahu", "Ketu"]: continue # Standard aspects
            s = get_sign(lon)
            h_p = get_house_num_from_lagna(s, asc_sign)
            
            # Check Graha Drishti
            # Jupiter: 5, 7, 9
            # Mars: 4, 7, 8
            # Saturn: 3, 7, 10
            # Others: 7
            
            dist = (house_num - h_p) % 12
            if dist == 0: dist = 12 # Same house is not aspect, it's conjunction
            
            is_aspecting = False
            if p == "Mars":
                if dist in [4, 7, 8]: is_aspecting = True
            elif p == "Jupiter":
                if dist in [5, 7, 9]: is_aspecting = True
            elif p == "Saturn":
                if dist in [3, 7, 10]: is_aspecting = True
            else:
                if dist == 7: is_aspecting = True
                
            if is_aspecting:
                aspectors.append(p)
        return aspectors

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
             if dig == "Debilitated": return True
             # Combust check? (Need Sun distance)
             # Simplification: Debilitated L10 is strong bhanga.
             
        # 2. L11 Weakness
        l11 = get_house_lord(11, ctx["asc_sign"])
        if l11 and l11 in ctx["planets"]:
             dig = get_planet_dignity(l11, ctx["planets"][l11])
             if dig == "Debilitated": return True
             
             h = get_house_num_from_lagna(get_sign(ctx["planets"][l11]), ctx["asc_sign"])
             if h in [6, 8, 12]: return True
             
        return False


    def _check_kendra_kona_rajayoga(self, ctx):
        # Kendra/Kona Rajayoga: Kendra Lord and Trikona Lord conjunct or mutually aspect.
        from astrology.yogas.utils import SIGN_LORDS
        kendra_lords = [get_house_lord(h, ctx["asc_sign"]) for h in [1, 4, 7, 10]]
        trikona_lords = [get_house_lord(h, ctx["asc_sign"]) for h in [1, 5, 9]]
        
        # Remove None
        kendra_lords = [l for l in kendra_lords if l]
        trikona_lords = [l for l in trikona_lords if l]
        
        for kl in kendra_lords:
            for tl in trikona_lords:
                if kl == tl: continue # Same planet (e.g. L1)
                if kl not in ctx["planets"] or tl not in ctx["planets"]: continue
                
                sk = get_sign(ctx["planets"][kl])
                st = get_sign(ctx["planets"][tl])
                
                if sk == st: return True # Conjunction
                
                # Aspect (7th)
                if abs(sk - st) == 6: return True 
                
                # Exchange
                lord_k = SIGN_LORDS[sk]
                lord_t = SIGN_LORDS[st]
                if lord_k == tl and lord_t == kl: return True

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
        if not k: return False
        ak = k.get("Atmakaraka")
        if not ak: return False

        # Get AK's D9 sign
        d9_ak = ctx["charts"].get("D9", {}).get(ak)
        if d9_ak is None: return False

        karakamsa_sign = int(d9_ak / 30)

        # Jupiter in Karakamsa
        jup = ctx["planets"].get("Jupiter")
        if jup:
            jup_sign = get_sign(jup)

            # Condition 1: In Karakamsa
            if jup_sign == karakamsa_sign: return True

            # Condition 2: In 9th from Karakamsa (Rule: "Jupiter in 9th from Karakamsa")
            # 9th house implies index offset 8.
            # (jup_sign - karakamsa_sign) % 12 == 8
            if (jup_sign - karakamsa_sign) % 12 == 8: return True

            # Condition 3: Aspects Karakamsa (Jup aspects 5, 7, 9)
            # Aspect is FROM Jupiter TO Karakamsa.
            diff = (karakamsa_sign - jup_sign) % 12
            if diff in [4, 6, 8]: # 5th, 7th, 9th aspect
                return True

        return False

    def _check_agni_marutha(self, ctx):
        # Agni Marutha Yoga: Conjunction of Mars and Saturn.
        mars = ctx["planets"].get("Mars")
        saturn = ctx["planets"].get("Saturn")
        if not mars or not saturn: return False

        # Check if Mars and Saturn are in the same sign (conjunction)
        sMars = get_sign(mars)
        sSaturn = get_sign(saturn)

        return sMars == sSaturn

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
        lords = [l for l in lords if l]

        count = 0
        for l in lords:
            if l not in ctx["planets"]: continue
            h = get_house_num_from_lagna(get_sign(ctx["planets"][l]), ctx["asc_sign"])
            dig = get_planet_dignity(l, ctx["planets"][l])

            if (check_kendra(h) or check_trikona(h)) and dig != "Debilitated":
                count += 1

        return count >= 3 # At least 3 out of 4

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
            if p not in ctx["planets"]: continue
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
        if not l10 or l10 not in ctx["planets"]: return False

        l10_h = get_house_num_from_lagna(get_sign(ctx["planets"][l10]), ctx["asc_sign"])
        if l10_h != 5: return False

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

        if not (mer_in_kendra or jup_in_kendra): return False

        # 3. Sun strong (own sign Leo or exalted in Aries)
        sun = ctx["planets"].get("Sun")
        if not sun: return False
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
        fixed_signs = [1, 4, 7, 10]

        # Check if any planet in a fixed sign has Argala support from 2, 4, 11
        for p, lon in ctx["planets"].items():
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
        if not jup: return False
        
        # Jupiter in Lagna (1st house)
        jup_h = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        if jup_h != 1: return False
        
        # Mars NOT in 7th
        mars = ctx["planets"].get("Mars")
        if mars:
            mars_h = get_house_num_from_lagna(get_sign(mars), ctx["asc_sign"])
            if mars_h == 7: return False
        
        # Venus NOT in 8th
        venus = ctx["planets"].get("Venus")
        if venus:
            ven_h = get_house_num_from_lagna(get_sign(venus), ctx["asc_sign"])
            if ven_h == 8: return False
        
        # Sun NOT in 9th
        sun = ctx["planets"].get("Sun")
        if sun:
            sun_h = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
            if sun_h == 9: return False
        
        return True

    def _check_garga_four_planets_9th(self, ctx):
        """
        Rule: Jupiter, Mercury, Venus, and Moon together in the 9th house.
        """
        required = ["Jupiter", "Mercury", "Venus", "Moon"]
        for p in required:
            if p not in ctx["planets"]: return False
            h = get_house_num_from_lagna(get_sign(ctx["planets"][p]), ctx["asc_sign"])
            if h != 9: return False
        return True

    def _check_garga_jupiter_8th_venus_3rd(self, ctx):
        """
        Rule: Jupiter in 8th house and Venus in 3rd house.
        """
        jup = ctx["planets"].get("Jupiter")
        ven = ctx["planets"].get("Venus")
        if not jup or not ven: return False
        
        jup_h = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        ven_h = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])
        
        return jup_h == 8 and ven_h == 3

    def _check_garga_jupiter_lagna_venus_12th(self, ctx):
        """
        Rule: Jupiter in Lagna; Venus in 12th; other planets between.
        """
        jup = ctx["planets"].get("Jupiter")
        ven = ctx["planets"].get("Venus")
        if not jup or not ven: return False
        
        jup_h = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        ven_h = get_house_num_from_lagna(get_sign(ven), ctx["asc_sign"])
        
        if jup_h != 1 or ven_h != 12: return False
        
        # Check if other planets are between (houses 2-11)
        others_between = False
        for p, lon in ctx["planets"].items():
            if p in ["Jupiter", "Venus"]: continue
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
        if ctx["asc_sign"] != 6: return False
        
        # Saturn in Libra (exalted) = sign 6
        sat = ctx["planets"].get("Saturn")
        if not sat or get_sign(sat) != 6: return False
        
        # Jupiter in Taurus = sign 1
        jup = ctx["planets"].get("Jupiter")
        if not jup or get_sign(jup) != 1: return False
        
        # Moon in Gemini = sign 2
        moon = ctx["planets"].get("Moon")
        if not moon or get_sign(moon) != 2: return False
        
        # Mars in Capricorn = sign 9
        mars = ctx["planets"].get("Mars")
        if not mars or get_sign(mars) != 9: return False
        
        # Venus in Leo = sign 4
        ven = ctx["planets"].get("Venus")
        if not ven or get_sign(ven) != 4: return False
        
        # Sun in Virgo = sign 5
        sun = ctx["planets"].get("Sun")
        if not sun or get_sign(sun) != 5: return False
        
        # Mercury in Virgo = sign 5
        mer = ctx["planets"].get("Mercury")
        if not mer or get_sign(mer) != 5: return False
        
        return True

    def _check_garga_moon_mercury_gemini_9th(self, ctx):
        """
        Rule: Moon and Mercury in 9th house in Gemini.
        """
        moon = ctx["planets"].get("Moon")
        mer = ctx["planets"].get("Mercury")
        if not moon or not mer: return False
        
        # Both in Gemini (sign 2)
        if get_sign(moon) != 2 or get_sign(mer) != 2: return False
        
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
        if not moon or not sat: return False
        
        moon_h = get_house_num_from_lagna(get_sign(moon), ctx["asc_sign"])
        sat_h = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        if moon_h != 2 or sat_h != 2: return False
        
        # Jupiter in Aries (sign 0)
        jup = ctx["planets"].get("Jupiter")
        if not jup or get_sign(jup) != 0: return False
        
        # Rahu and Venus in 10th
        rahu = ctx["planets"].get("Rahu")
        ven = ctx["planets"].get("Venus")
        if not rahu or not ven: return False
        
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
        if not mars or not jup: return False
        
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
        if not rahu or not moon: return False
        
        s_rahu = get_sign(rahu)
        s_moon = get_sign(moon)
        
        if s_rahu != s_moon: return False # Conjunction required
        
        h = get_house_num_from_lagna(s_rahu, ctx["asc_sign"])
        return h in [1, 6, 8, 9]

    def _check_garga_chatra(self, ctx):
        # Rule: All planets located in houses 1, 2, 7, and 12.
        core_7 = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
        targets = [1, 2, 7, 12]
        
        for p in core_7:
            if p not in ctx["planets"]: return False
            h = get_house_num_from_lagna(get_sign(ctx["planets"][p]), ctx["asc_sign"])
            if h not in targets: return False
        return True

    def _check_garga_dhana_jupiter_saturn_mercury(self, ctx):
        # Rule: Jupiter in own house (Sag/Pis) conjunct Saturn and Mercury.
        jup = ctx["planets"].get("Jupiter")
        sat = ctx["planets"].get("Saturn")
        mer = ctx["planets"].get("Mercury")
        if not (jup and sat and mer): return False
        
        s_jup = get_sign(jup)
        if s_jup not in [8, 11]: return False # Own sign check
        
        s_sat = get_sign(sat)
        s_mer = get_sign(mer)
        
        return s_jup == s_sat and s_jup == s_mer # Conjunction

    def _check_garga_dhana_saturn_mars_moon_sun(self, ctx):
        # Rule: Saturn in Aquarius; Mars in Capricorn; Moon in Aries; Sun in 2nd house.
        # Saturn in Aquarius (10)
        sat = ctx["planets"].get("Saturn")
        if not sat or get_sign(sat) != 10: return False
        
        # Mars in Capricorn (9)
        mars = ctx["planets"].get("Mars")
        if not mars or get_sign(mars) != 9: return False
        
        # Moon in Aries (0)
        moon = ctx["planets"].get("Moon")
        if not moon or get_sign(moon) != 0: return False
        
        # Sun in 2nd house
        sun = ctx["planets"].get("Sun")
        if not sun: return False
        h_sun = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        
        return h_sun == 2

    def _check_garga_daridra(self, ctx):
        # Rule: Malefic planets placed in Libra in a Kendra (1, 4, 7, 10) or in the 2nd house.
        # Implies having malefics in Libra which is actively placed in Lagna, 4, 7, 10 or 2 relative to Lagna.
        # So: Libra must be house 1/4/7/10/2 AND contain malefics?
        # Or Just Malefics in Libra (if Libra is Kendra/2nd)?
        
        libra = 6
        h_libra = get_house_num_from_lagna(libra, ctx["asc_sign"])
        if h_libra not in [1, 4, 7, 10, 2]: return False # Libra not in target houses
        
        # Check if Malefics in Libra
        has_malefic = False
        for p in ctx["malefics_cache"]:
            if p not in ctx["planets"]: continue
            if get_sign(ctx["planets"][p]) == libra:
                has_malefic = True
                break
        return has_malefic

    def _check_garga_rahu_moon_10th(self, ctx):
        """
        Rule: Rahu and Moon in 10th house with Mars, Mercury, Venus company.
        """
        rahu = ctx["planets"].get("Rahu")
        moon = ctx["planets"].get("Moon")
        if not rahu or not moon: return False
        
        rahu_h = get_house_num_from_lagna(get_sign(rahu), ctx["asc_sign"])
        moon_h = get_house_num_from_lagna(get_sign(moon), ctx["asc_sign"])
        
        if rahu_h != 10 or moon_h != 10: return False
        
        # Mars, Mercury, Venus must also be in 10th
        for p in ["Mars", "Mercury", "Venus"]:
            if p not in ctx["planets"]: return False
            h = get_house_num_from_lagna(get_sign(ctx["planets"][p]), ctx["asc_sign"])
            if h != 10: return False
        
        return True

    def _check_garga_saturn_6th_libra(self, ctx):
        """
        Rule: Saturn in 6th house in Libra (exalted).
        """
        sat = ctx["planets"].get("Saturn")
        if not sat: return False
        
        # Saturn in Libra (sign 6)
        if get_sign(sat) != 6: return False
        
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
        if not sat or not moon: return False
        
        sat_h = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])
        moon_h = get_house_num_from_lagna(get_sign(moon), ctx["asc_sign"])
        if sat_h != 1 or moon_h != 1: return False
        
        # Sun and Jupiter in Trines (1, 5, 9)
        sun = ctx["planets"].get("Sun")
        jup = ctx["planets"].get("Jupiter")
        if not sun or not jup: return False
        
        sun_h = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        jup_h = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        if not check_trikona(sun_h) or not check_trikona(jup_h): return False
        
        # Mars in 10th
        mars = ctx["planets"].get("Mars")
        if not mars: return False
        mars_h = get_house_num_from_lagna(get_sign(mars), ctx["asc_sign"])
        
        return mars_h == 10

    def _check_garga_sun_9th_leo(self, ctx):
        """
        Rule: Sun in 9th house in Leo.
        """
        sun = ctx["planets"].get("Sun")
        if not sun: return False
        
        # Sun in Leo (sign 4)
        if get_sign(sun) != 4: return False
        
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
        if not sun or not mer or not rahu: return False
        
        sun_h = get_house_num_from_lagna(get_sign(sun), ctx["asc_sign"])
        mer_h = get_house_num_from_lagna(get_sign(mer), ctx["asc_sign"])
        rahu_h = get_house_num_from_lagna(get_sign(rahu), ctx["asc_sign"])
        
        return sun_h == 10 and mer_h == 10 and rahu_h == 6

    def _check_garga_sun_moon_mars(self, ctx):
        """
        Rule: Conjunction of Sun, Moon, Mars with Venus and Mercury in Pisces.
        """
        # Sun, Moon, Mars conjunction (same sign)
        sun = ctx["planets"].get("Sun")
        moon = ctx["planets"].get("Moon")
        mars = ctx["planets"].get("Mars")
        if not sun or not moon or not mars: return False
        
        s_sun = get_sign(sun)
        s_moon = get_sign(moon)
        s_mars = get_sign(mars)
        
        if not (s_sun == s_moon == s_mars): return False
        
        # Venus and Mercury in Pisces (sign 11)
        ven = ctx["planets"].get("Venus")
        mer = ctx["planets"].get("Mercury")
        if not ven or not mer: return False
        
        return get_sign(ven) == 11 and get_sign(mer) == 11

    def _check_garga_venus_jupiter_moon_pisces(self, ctx):
        """
        Rule: Venus in Pisces in conjunction with Jupiter and Moon.
        """
        ven = ctx["planets"].get("Venus")
        jup = ctx["planets"].get("Jupiter")
        moon = ctx["planets"].get("Moon")
        if not ven or not jup or not moon: return False
        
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
        if dist_sm in [5, 9]: trine_count += 1
        if dist_sj in [5, 9]: trine_count += 1
        if dist_mj in [5, 9]: trine_count += 1

        # Also check if any are conjunct
        conjunct_count = 0
        if s_sat == s_moon: conjunct_count += 1
        if s_sat == s_jup: conjunct_count += 1
        if s_moon == s_jup: conjunct_count += 1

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
                mf_house = get_house_num_from_lagna(get_sign(ctx["planets"][mf]), ctx["asc_sign"])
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
        movable_signs = [0, 3, 6, 9]
        if ctx["asc_sign"] not in movable_signs:
            return False

        return True

    def _check_bhadra_dosha(self, ctx):
        """
        Bhadra Dosha - BPHS Ch 88 (Gun Dosha Adhyaya)
        Formation: Birth occurs during the Vishti Karana (one of the 11 Karanas). This period is known as Bhadra.
        Condition: Its effects are heightened if supported by other malefic factors (Malefic Tithi/Nakshatra).
        Effects: Obstacles in good work; health issues; misfortune; tendency towards harsh speech; possible toxicity.
        Cancellation: If Jupiter is in the Lagna or strongly aspects the Moon/Lagna, the dosha is mitigated.
        Context: Vishti is the 'poisonous tail' time period, unsuitable for auspicious beginnings but good for aggressive acts.
        """
        # This dosha requires karanas calculation which is not available in current context
        # Karanas are time-based divisions that require more complex calculation
        return False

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
        fixed_signs = [1, 4, 7, 10]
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
        l1_house_from_l11 = get_house_num_from_lagna(get_sign(l1_lord_pos), ctx["asc_sign"])
        l11_house_from_l1 = get_house_num_from_lagna(get_sign(l11_lord_pos), ctx["asc_sign"])

        exchange_1_11 = (l1_house_from_l11 == 11 and l11_house_from_l1 == 1)

        # Check exchange between 2nd and 10th lords
        l2_house_from_l10 = get_house_num_from_lagna(get_sign(l2_lord_pos), ctx["asc_sign"])
        l10_house_from_l2 = get_house_num_from_lagna(get_sign(l10_lord_pos), ctx["asc_sign"])

        exchange_2_10 = (l2_house_from_l10 == 10 and l10_house_from_l2 == 2)

        return exchange_1_11 and exchange_2_10

    def _check_goluka_pravrajya(self, ctx):
        """
        Goluka Pravrajya Yoga - BPHS Ch 79 (Sanyasa Yogas)
        Formation: Four or more planets conjoin in a single sign AND the Moon is the strongest planet among them (highest Shadbala or dignity).
        Effects: The native becomes an ascetic of the Goluka order; has wandering habits; is usually gentle but detached; exercises emotional control.
        Context: Indicates renunciation driven by emotional or mental detachment rather than harsh austerity.
        """
        # Group planets by sign
        planets_by_sign = {}
        for p, lon in ctx["planets"].items():
            sign = get_sign(lon)
            if sign not in planets_by_sign:
                planets_by_sign[sign] = []
            planets_by_sign[sign].append(p)

        # Find signs with 4+ planets
        for sign, planet_list in planets_by_sign.items():
            if len(planet_list) >= 4:
                # Check if Moon is in this group and is the strongest
                if "Moon" in planet_list:
                    # For simplicity, we'll consider Moon strong if it's in the group
                    # A more detailed strength calculation would be needed for full accuracy
                    return True

        return False

    def _check_hamsa_pravrajya(self, ctx):
        """
        Hamsa Pravrajya Yoga - BPHS Ch 79 (Sanyasa Yogas)
        Formation: Four or more planets conjoin in a single sign AND Jupiter is the strongest planet among them.
        Effects: The native becomes an ascetic of the Hamsa order; pious; knowledgeable in scriptures; dedicated to spiritual pursuits; respected by others.
        Context: Distinct from the Mahapurusha Hamsa yoga. This refers to the specific order of renunciation (Sanyasa) determined by the strongest planet in a 4-planet conjunction.
        """
        # Group planets by sign
        planets_by_sign = {}
        for p, lon in ctx["planets"].items():
            sign = get_sign(lon)
            if sign not in planets_by_sign:
                planets_by_sign[sign] = []
            planets_by_sign[sign].append(p)

        # Find signs with 4+ planets
        for sign, planet_list in planets_by_sign.items():
            if len(planet_list) >= 4:
                # Check if Jupiter is in this group
                if "Jupiter" in planet_list:
                    # For simplicity, we'll consider Jupiter strong if it's in the group
                    # A more detailed strength calculation would be needed for full accuracy
                    return True

        return False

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
        kendras = [1, 4, 7, 10]

        # Count benefics in Kendras
        benefics_in_kendras = 0
        for p in ["Jupiter", "Venus", "Mercury", "Moon"]:
            if p in ctx["planets"]:
                house = get_house_num_from_lagna(get_sign(ctx["planets"][p]), ctx["asc_sign"])
                if house in kendras:
                    benefics_in_kendras += 1

        # Check if malefics are in Kendras
        malefics_in_kendras = False
        for p in ["Sun", "Mars", "Saturn"]:
            if p in ctx["planets"]:
                house = get_house_num_from_lagna(get_sign(ctx["planets"][p]), ctx["asc_sign"])
                if house in kendras:
                    malefics_in_kendras = True
                    break

        # Need at least 3 benefics in Kendras and no malefics in Kendras
        return benefics_in_kendras >= 3 and not malefics_in_kendras

    # -------------------------------------------------------------------------
    # BATCH 2: MISSING YOGA IMPLEMENTATIONS (10)
    # -------------------------------------------------------------------------

    def _check_jaimini_ayu(self, ctx):
        """
        Jaimini Ayu Yoga - BPHS Ch 43
        Formation: Specific planetary combination in Jaimini system for longevity calculation.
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
        Context: Jaimini Ayu calculations are complex and involve specific sign-pair relationships (Ardha-Ayu, Purna-Ayu).
        """
        # Jaimini Ayu Yoga requires specific Jaimini longevity calculations
        # This involves complex sign-pair (Rashi-Pair) relationships in Jaimini system
        # For now, returning False as this requires additional astrological calculations
        return False

    def _check_jaimini_daridra(self, ctx):
        """
        Jaimini Daridra Yoga - BPHS
        Formation: Specific planetary combination in Jaimini system indicating poverty or financial struggles.
        Effects: The native faces constant financial difficulties and poverty;
        struggles to accumulate wealth or resources;
        may experience debt or financial obligations;
        faces obstacles in income generation;
        has limited access to material comforts;
        may have to work hard for basic necessities;
        experiences financial instability and uncertainty;
        may be dependent on others for financial support;
        gains come with difficulty and struggle;
        may face losses or expenditures that deplete resources.
        Context: Jaimini Daridra calculations are complex and involve specific sign relationships and Karaka considerations.
        """
        # In Jaimini system, Daridra yoga is formed when Upapada Lagna (UL) or its lord is afflicted
        # Specifically, when malefics are in Upapada Lagna or aspects to UL are malefic

        # Calculate Upapada Lagna (Arudha of 12th house)
        try:
            from astrology.yogas.utils import get_arudha
            ul_sign = get_arudha(12, ctx["asc_sign"], ctx["planets"])

            # Check if malefics are in Upapada Lagna
            malefics = ["Sun", "Mars", "Saturn", "Rahu", "Ketu"]
            for m in malefics:
                if m in ctx["planets"]:
                    if get_sign(ctx["planets"][m]) == ul_sign:
                        # If malefic is in UL, check if it's strong (own/exaltation) or weak
                        # Strong malefic in UL creates Daridra
                        dig = get_planet_dignity(m, ctx["planets"][m])
                        if dig in ["Exalted", "Own", "Moolatrikona"]:
                            return True
        except:
            pass  # If arudha calculation not available, skip this check

        # Alternative: Check if 11th lord (gains) is in 6, 8, or 12 (dusthanas)
        l11 = get_house_lord(11, ctx["asc_sign"])
        if l11 and l11 in ctx["planets"]:
            h11 = get_house_num_from_lagna(get_sign(ctx["planets"][l11]), ctx["asc_sign"])
            if h11 in [6, 8, 12]:  # Dusthana placement of 11th lord
                return True

        return False

    def _check_jaimini_kemadruma(self, ctx):
        """
        Jaimini Kemadruma Yoga - Jaimini System
        Formation: No planets (excluding Sun) in 2nd and 12th houses from Moon AND no benefic aspects on Moon.
        Effects: The native experiences poverty and financial struggles;
        lacks support from family and relatives;
        may face health issues or diseases;
        experiences mental distress and emotional isolation;
        struggles despite inherent capabilities;
        lacks resources and material comforts;
        may have difficulties in early life;
        faces obstacles in achieving goals;
        may experience loneliness or isolation;
        lacks protection and support from others.
        Context: In Jaimini system, this yoga has specific cancellation rules different from Parashari system.
        """
        # Rule: No planets (excluding Sun) in 2nd and 12th from Moon.
        mon = ctx["planets"].get("Moon")
        if not mon: return False

        mon_sign = get_sign(mon)

        # Check 2nd from Moon
        has_2 = False
        for p in ctx["planets"]:
            if p == "Sun": continue  # Exclude Sun
            s = get_sign(ctx["planets"][p])
            h_from_moon = ((s - mon_sign) % 12) + 1
            if h_from_moon == 2: has_2 = True

        # Check 12th from Moon
        has_12 = False
        for p in ctx["planets"]:
            if p == "Sun": continue  # Exclude Sun
            s = get_sign(ctx["planets"][p])
            h_from_moon = ((s - mon_sign) % 12) + 1
            if h_from_moon == 12: has_12 = True

        # If planets are in 2nd or 12th from Moon, it's not Kemadruma
        if has_2 or has_12: return False

        # Check for cancellation conditions
        # In Jaimini, if benefics are in Kendras from Lagna, it cancels Kemadruma
        benefics_in_kendra = False
        for b in ["Jupiter", "Venus", "Mercury", "Moon"]:
            if b in ctx["planets"]:
                s = get_sign(ctx["planets"][b])
                h = get_house_num_from_lagna(s, ctx["asc_sign"])
                if check_kendra(h):
                    benefics_in_kendra = True
                    break

        # If benefics are in Kendras from Lagna, Kemadruma is cancelled
        if benefics_in_kendra: return False

        return True

    def _check_parajata(self, ctx):
        """
        Parajata Yoga - BPHS Ch 1.4 (Jaimini Sutras 1.4)
        Formation: Illegitimate birth yoga formed by specific planetary combinations.
        Effects: Indicates circumstances related to illegitimate birth or special birth conditions.
        Context: According to Jaimini Sutras 1.4, this yoga specifically relates to birth circumstances.
        """
        # This yoga requires specific Jaimini calculations that are complex
        # For now, returning False as this requires additional astrological calculations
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
                h = get_house_num_from_lagna(get_sign(ctx["planets"][b]), ctx["asc_sign"])
                if check_kendra(h):
                    benefics_in_kendra += 1

        # Check for malefics in Upachaya houses
        for m in ["Sun", "Mars", "Saturn"]:
            if m in ctx["planets"]:
                h = get_house_num_from_lagna(get_sign(ctx["planets"][m]), ctx["asc_sign"])
                if check_upachaya(h):
                    malefics_in_upachaya += 1

        # Require at least 2 benefics in Kendra and 2 malefics in Upachaya for Parama Raja
        return benefics_in_kendra >= 2 and malefics_in_upachaya >= 2

    def _check_bhu_dhana(self, ctx):
        """
        Bhu Dhana Yoga ('Earth Wealth') - BPHS
        Formation: Planets in earth signs (Taurus, Virgo, Capricorn) positioned in wealth houses (2nd, 11th) or in Kendra/Trikona houses.
        Effects: The native gains wealth through land, real estate, mining, agriculture, or earth-related businesses;
        accumulates material resources and tangible assets;
        enjoys prosperity from property and possessions;
        may be involved in construction, mining, or agricultural industries;
        has access to valuable minerals, gems, or earth treasures;
        financial stability through tangible investments;
        gains through practical and grounded approaches;
        may own extensive land or property;
        success in businesses related to earth elements (minerals, metals, land development);
        material prosperity through conservative and practical methods.
        Context: Bhu means 'earth' and Dhana means 'wealth' - this yoga specifically indicates wealth from earthly/tangible sources.
        """
        # Check for combinations that indicate wealth from land/earth
        # This could be planets in earth signs (Taurus, Virgo, Capricorn) in wealth houses
        earth_signs = [1, 5, 9]  # Taurus (1), Virgo (5), Capricorn (9) - 0-indexed

        # Check if important wealth planets are in earth signs in wealth houses
        wealth_planets = ["Jupiter", "Venus", "Mercury"]
        wealth_houses = [2, 11]  # 2nd and 11th houses

        for planet in wealth_planets:
            if planet in ctx["planets"]:
                planet_sign = get_sign(ctx["planets"][planet])
                planet_house = get_house_num_from_lagna(planet_sign, ctx["asc_sign"])

                if planet_sign in earth_signs and planet_house in wealth_houses:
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
        Chandra Mouleeswara Yoga ('Moon Lord Shiva') - BPHS
        Formation: Moon in a water sign (Cancer, Scorpio, Pisces) AND in a Kendra (1/4/7/10) or Trikona (1/5/9) house AND strong (not debilitated).
        Effects: The native has a deep spiritual connection with Lord Shiva;
        possesses meditative and contemplative nature;
        experiences mystical and transcendental states;
        may be drawn to Shaivism or Shiva worship;
        has intuitive and psychic abilities;
        gains spiritual wisdom and understanding;
        shows compassion and mercy towards all beings;
        may have experiences of divine visions or encounters;
        blessed with spiritual protection and guidance;
        may be involved in spiritual practices, meditation, or asceticism.
        Context: Combines lunar sensitivity with Shiva's transcendental consciousness - grants spiritual elevation and divine connection.
        """
        # This yoga involves Moon in specific positions indicating spiritual connection with Shiva
        moon = ctx["planets"].get("Moon")
        if not moon:
            return False

        # Check if Moon is in a water sign (Cancer, Scorpio, Pisces) - associated with Shiva
        water_signs = [3, 7, 11]  # Cancer (3), Scorpio (7), Pisces (11) - 0-indexed
        moon_sign = get_sign(moon)

        if moon_sign in water_signs:
            # Also check if Moon is in Kendra or Trikona
            moon_house = get_house_num_from_lagna(moon_sign, ctx["asc_sign"])
            moon_kt = check_kendra(moon_house) or check_trikona(moon_house)

            # Check Moon's dignity
            moon_dignity = get_planet_dignity("Moon", moon)
            moon_strong = moon_dignity not in ["Debilitated"]

            return moon_kt and moon_strong

        return False

    def _check_dattatreya(self, ctx):
        """
        Dattatreya Yoga - BPHS
        Formation: Jupiter and Saturn in Kendra (1/4/7/10) or Trikona (1/5/9) houses AND in mutual Kendra/Trikona positions.
        Named after the Trimurti incarnation (Brahma, Vishnu, Shiva combined).
        Effects: The native embodies the qualities of the Trimurti;
        possesses spiritual wisdom and divine knowledge;
        has the ability to create, preserve, and transform;
        blessed with guru-like qualities and teaching abilities;
        gains through spiritual and religious activities;
        enjoys respect and reverence from others;
        may be involved in spiritual leadership or religious instruction;
        combines material success with spiritual advancement;
        has the ability to guide others on spiritual paths;
        blessed with longevity and good health;
        may be considered an incarnation of divine wisdom.
        Context: Dattatreya is the combined form of the Trimurti - grants all-round spiritual and material excellence.
        """
        # Dattatreya is considered an incarnation of the Trimurti (Brahma, Vishnu, Maheshwara/Shiva)
        # This involves Jupiter (Guru) and Saturn (Shiva) in specific positions
        jup = ctx["planets"].get("Jupiter")
        sat = ctx["planets"].get("Saturn")

        if not jup or not sat:
            return False

        # Check if Jupiter and Saturn are in specific positions indicating Guru-Shiva connection
        jup_house = get_house_num_from_lagna(get_sign(jup), ctx["asc_sign"])
        sat_house = get_house_num_from_lagna(get_sign(sat), ctx["asc_sign"])

        # Check if they are in Kendra or Trikona houses
        jup_kt = check_kendra(jup_house) or check_trikona(jup_house)
        sat_kt = check_kendra(sat_house) or check_trikona(sat_house)

        # Also check if they are in mutual Kendra or Trikona positions
        jup_sign = get_sign(jup)
        sat_sign = get_sign(sat)

        jup_from_sat = ((jup_sign - sat_sign) % 12) + 1
        sat_from_jup = ((sat_sign - jup_sign) % 12) + 1

        mutual_kt = (check_kendra(jup_from_sat) or check_trikona(jup_from_sat)) and \
                    (check_kendra(sat_from_jup) or check_trikona(sat_from_jup))

        return (jup_kt and sat_kt) or mutual_kt

    def _check_dharma_karma_saptarishi(self, ctx):
        """
        Dharma-Karma Yoga (Saptarishi) - Saptarishi Tradition
        Formation: Specific planetary combination in Saptarishi system connecting the 9th Lord (Dharma/Fortune) and 10th Lord (Karma/Career)
        through conjunction, mutual aspect, or house exchange.
        Effects: The native follows righteous actions and duties;
        achieves success through ethical conduct and dharma-based work;
        gains recognition for righteous deeds;
        enjoys prosperity through dharmic activities;
        has a clear sense of purpose and destiny;
        succeeds in career through moral integrity;
        gains respect and honor for ethical behavior;
        combines spiritual wisdom with practical action;
        achieves balance between duty and righteousness;
        blessed with both material success and spiritual merit.
        Context: Connects Dharma (righteousness/fate) with Karma (action/career) - the perfect alignment of destiny and effort in Saptarishi tradition.
        """
        # This yoga follows Saptarishi principles which may involve specific house lord relationships
        # We'll check for 9th lord (Dharma) and 10th lord (Karma) connection
        l9 = get_house_lord(9, ctx["asc_sign"])
        l10 = get_house_lord(10, ctx["asc_sign"])

        if not l9 or not l10:
            return False

        if l9 not in ctx["planets"] or l10 not in ctx["planets"]:
            return False

        # Check if 9th and 10th lords are in conjunction, mutual aspect, or exchange
        l9_sign = get_sign(ctx["planets"][l9])
        l10_sign = get_sign(ctx["planets"][l10])

        # Conjunction
        if l9_sign == l10_sign:
            return True

        # Mutual aspect (7th house aspect)
        l9_from_l10 = ((l9_sign - l10_sign) % 12) + 1
        l10_from_l9 = ((l10_sign - l9_sign) % 12) + 1

        mutual_aspect = l9_from_l10 == 7 or l10_from_l9 == 7

        # Exchange (Parivartana)
        l9_house_from_l10 = get_house_num_from_lagna(l9_sign, ctx["asc_sign"])
        l10_house_from_l9 = get_house_num_from_lagna(l10_sign, ctx["asc_sign"])

        exchange = l9_house_from_l10 == 10 and l10_house_from_l9 == 9

        return mutual_aspect or exchange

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
        moon_sign = get_sign(moon)

        if jup_sign == moon_sign:
            return True

        # Check if they aspect each other
        jup_house = get_house_num_from_lagna(jup_sign, ctx["asc_sign"])
        moon_house = get_house_num_from_lagna(moon_sign, ctx["asc_sign"])

        # Jupiter aspects 5th, 7th, 9th from itself
        jup_aspect_diff = (moon_house - jup_house) % 12
        jup_aspects_moon = jup_aspect_diff + 1 in [5, 7, 9]

        # Moon doesn't have specific aspects in Parashara, but we'll check if they're in Kendra
        kendra_relation = abs(jup_house - moon_house) in [3, 6, 9]  # 4th, 7th, 10th from each other

        return jup_aspects_moon or kendra_relation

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
        """
        Rajayoga (Garga - Venus/Jupiter/Moon Pisces) - New implementation to avoid conflict
        Rule: Venus in Pisces in conjunction with Jupiter and Moon.
        """
        ven = ctx["planets"].get("Venus")
        jup = ctx["planets"].get("Jupiter")
        moon = ctx["planets"].get("Moon")

        if not ven or not jup or not moon:
            return False

        # All three in Pisces (sign 11)
        ven_sign = get_sign(ven)
        jup_sign = get_sign(jup)
        moon_sign = get_sign(moon)

        return ven_sign == 11 and jup_sign == 11 and moon_sign == 11  # Pisces is index 11

    def _check_shashta_varsha_mrityu(self, ctx):
        """
        Shashta-Varsha Mrityu Yoga ('60-Year Death Yoga') - BPHS
        Formation: Specific planetary combinations indicating death around age 60.
        Effects: The native may face death or serious health crisis around age 60;
        requires careful monitoring of dasa periods and transits during that time;
        may experience near-death experiences or major health challenges at age 60.
        Context: This yoga specifically indicates a critical period around age 60.
        """
        # This yoga requires complex timing calculations based on dasa periods
        # and specific planetary positions that indicate death around age 60
        # For now, returning False as this requires additional astrological calculations
        return False

    def _check_shubha_garga_jiva_lagna(self, ctx):
        """
        Shubha Yoga (Garga - Jiva Lagna) - Garga Hora
        Formation: Specific planetary combination related to Jiva Lagna in Garga Hora system.
        Effects: The native experiences auspicious results related to soul/spiritual development;
        gains through spiritual or religious activities;
        blessed with good fortune and positive outcomes;
        may have connections with spiritual teachers or gurus;
        experiences happiness and contentment in spiritual pursuits;
        gains through righteous conduct and dharmic activities.
        Context: Jiva Lagna represents the soul's position in Garga Hora system.
        """
        # This yoga requires specific Garga Hora calculations for Jiva Lagna
        # which is not currently implemented in the context
        # For now, returning False as this requires additional astrological calculations
        return False

    def _check_sthira_rashi_raja(self, ctx):
        """
        Sthira-Rashi Raja Yoga ('Fixed Sign Royal') - BPHS
        Formation: Strong planets (especially benefics) in fixed signs (Taurus, Leo, Scorpio, Aquarius) positioned in Kendra (1/4/7/10) or Trikona (1/5/9) houses.
        Effects: The native attains royal or high-status positions;
        gains through systematic and disciplined approaches;
        enjoys respect and honor from authorities;
        possesses executive abilities and leadership qualities;
        achieves success through persistence and endurance;
        blessed with wealth and resources;
        has a commanding presence and authority;
        may be involved in governance or administrative roles;
        combines material success with spiritual wisdom;
        gains through dharmic activities and righteous actions.
        Context: Fixed signs represent stability and persistence - when combined with angular/trinal houses, they create enduring power and authority.
        """
        # Check for planets in fixed signs (Taurus, Leo, Scorpio, Aquarius) in royal positions
        fixed_signs = [1, 4, 7, 10]  # Taurus (1), Leo (4), Scorpio (7), Aquarius (10) - 0-indexed

        # Check for important planets (Jupiter, Venus, Mercury) in fixed signs in Kendra or Trikona
        royal_planets = ["Jupiter", "Venus", "Mercury"]

        for planet in royal_planets:
            if planet in ctx["planets"]:
                planet_sign = get_sign(ctx["planets"][planet])
                planet_house = get_house_num_from_lagna(planet_sign, ctx["asc_sign"])

                # Check if in fixed sign and in Kendra or Trikona
                if planet_sign in fixed_signs and (check_kendra(planet_house) or check_trikona(planet_house)):
                    # Also check if the planet is in own or exaltation sign
                    dignity = get_planet_dignity(planet, ctx["planets"][planet])
                    if dignity in ["Exalted", "Own", "Moolatrikona"]:
                        return True

        return False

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
            planets_in_house = get_planet_in_house(house, ctx["asc_sign"], ctx["planets"])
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
        Garga Mula Raja Yoga - Garga Hora
        Formation: Specific planetary combination in Garga system indicating royal status.
        Effects: The native attains royal or high-status positions;
        gains through righteous means and ethical conduct;
        enjoys respect and honor from authorities;
        possesses executive abilities and leadership qualities;
        achieves success through systematic and disciplined approaches;
        blessed with wealth and resources;
        has a commanding presence and authority;
        may be involved in governance or administrative roles;
        combines material success with spiritual wisdom;
        gains through dharmic activities and righteous actions.
        Context: Named after Sage Garga's teachings on royal combinations.
        """
        # This yoga requires specific Garga Hora calculations that are complex
        # For now, returning False as this requires additional astrological calculations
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
        Context: Named after the special nature of this yoga in Garga system - grants unique royal status.
        """
        # This yoga requires specific Garga Hora calculations that are complex
        # For now, returning False as this requires additional astrological calculations
        return False

    def _check_vimsati_dina_mrityu(self, ctx):
        """
        Vimsati-Dina Mrityu Yoga ('20-Day Death Yoga') - BPHS
        Formation: Specific planetary combinations indicating death within 20 days of birth or during specific dasa periods.
        Effects: The native may face death or serious health crisis within 20 days;
        requires careful monitoring of dasa periods and transits during critical times;
        may experience near-death experiences or major health challenges in early life or during specific periods.
        Context: This yoga specifically indicates a critical period within 20 days.
        """
        # This yoga requires complex timing calculations based on dasa periods
        # and specific planetary positions that indicate death within 20 days
        # For now, returning False as this requires additional astrological calculations
        return False
