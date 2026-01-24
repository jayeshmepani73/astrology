from typing import Dict, Any, List
import math

# Standard 150 Nadi Amsa Names (Deva Keralam / Chandra Kala Nadi)
NADI_AMSA_NAMES = [
    "Vasudha", "Vaishnavi", "Brahmi", "Kaalakoota", "Shaankari", 
    "Sudhaakari", "Samaa", "Saumyaa", "Surah", "Maya", 
    "Manohara", "Maadhavi", "Manjuswanaa", "Ghoraa", "Kumbhini", 
    "Kutilaa", "Prabhaa", "Para", "Payaswini", "Maalaa", 
    "Jagati", "Jarjharaa", "Dhruvaa", "Musalaa", "Mudgaraa", 
    "Paashaa", "Champakaa", "Daamakaa", "Mahi", "Kalusha", 
    "Kamala", "Kaantaa", "Kaalaa", "Karikaraa", "Kshamaa", 
    "Durdharaa", "Durbhaga", "Vishwaa", "Visheernaa", "Vicata", 
    "Avila", "Vibhramaa", "Sukhadaa", "Snigdhaa", "Sodaraa", 
    "Surasundari", "Amritaplaavini", "Kaaraa", "Kaamadhruk", "Dundubhi", # 50 corrected
    "Gahvaraa", "Kundini", "Raudraa", "Vishaakhyaa", "Vishanaashini", 
    "Nirmadaa", "Sheetalaa", "Nimnaa", "Preeta", "Priyavardhini", 
    "Maanaghnaa", "Durbhaga", "Chitra", "Chitrini", "Chiranjeevi", 
    "Bhoopaa", "Gadaharaa", "Naalaa", "Nalini", "Nirmala", 
    "Nadi", "Sudhaamritaamshu", "Kalushankuraa", "Trailokyamohankari", "Mahaamaari", 
    "Susheetalaa", "Sukhadaa", "Suprabhaa", "Shobhaa", "Shobhanaa", 
    "Shivadaa", "Shiva", "Balaa", "Jwaalaa", "Kaala", # 85 corrected
    "Gaadhaa", "Nootanaa", "Sumanoharaa", "Somavalli", "Somali", 
    "Mangala", "Medha", "Shudhaa", "Mokshaapavargaa", "Valayaa", # 92 corrected
    "Navaneetha", "Nishaachari", "Nivrutti", "Nigadaa", "Sarah", 
    "Sangeeta", "Saamadaa", "Samaa", "Vishwambharaa", "Kumari", 
    "Kokilaa", "Kunjaraakriti", "Aindraa", "Swaahaa", "Swaraa", 
    "Brahmi", "Preeta", "Rakshajalaaplavaa", "Vaaruni", "Madira", # 115 corrected
    "Maitri", "Haarini", "Harini", "Marut", "Dhananjyaa", 
    "Dhanakari", "Dhanadaa", "Kachchhapa", "Ambuja", "Maanshani", 
    "Shoolini", "Raudri", "Shiva", "Shivakari", "Kalaa", 
    "Kundaa", "Mukunda", "Bharata", "Hasitaa", "Kadalee", 
    "Smara", "Kandalaa", "Kokilaa", "Paapaa", "Kaamini", 
    "Kalashodbhavaa", "Veeraprasoo", "Sangara", "Shatayagnaa", "Shatavari", 
    "Pravihaa", "Patalini", "Naagaa", "Pankajaa", "Parameshwari" # 146 corrected
]

class NadiSystem:
    def __init__(self):
        pass

    def calculate_nadi_amsa(self, longitude: float, sign_type: str) -> Dict[str, Any]:
        """
        Calculates the Nadi Amsa (150th division of a sign).
        
        Args:
            longitude (float): Absolute longitude (0-360).
            sign_type (str): "Movable", "Fixed", or "Dual".
            
        Returns:
            Dict containing Nadi Amsa index (1-150), start/end degrees, description, and Nadi Name.
        """
        # 1. Sign and Degree
        sign_idx = int(longitude / 30)
        deg_in_sign = longitude % 30
        
        # 2. Each Nadi Amsa is 12 minutes (0.2 degrees)
        amsa_span = 0.2
        amsa_idx_raw = int(deg_in_sign / amsa_span) + 1
        
        # 3. Adjust for Sign Type (Counting Direction)
        # Movable: Direct (1 to 150)
        # Fixed: Reverse (150 to 1)
        # Dual: Middle-out (76..150 then 1..75) - Commonly cited as specific to Deva Keralam
        
        final_idx = amsa_idx_raw
        
        if sign_type == "Movable":
            final_idx = amsa_idx_raw
        elif sign_type == "Fixed":
            final_idx = 151 - amsa_idx_raw
        elif sign_type == "Dual":
            # "Counting begins from the middle of the sign (76), proceeds to the end (150),
            # and then continues from the beginning (1) up to the middle (75)."
            # amsa_idx_raw is 1..150.
            # 0-based part index = amsa_idx_raw - 1
            part_idx = amsa_idx_raw - 1
            
            # Logic from divisional.py d150_nadi_amsha:
            # val = 75 + part
            # if val >= 150: val -= 150
            # ds = val % 12 (for chart)
            
            # Here we want the 1-based Index (1..150)
            val = 75 + part_idx
            if val >= 150:
                val -= 150
            
            final_idx = val + 1 # Convert back to 1-based

        # Get Name
        nadi_name = "Unknown"
        if 1 <= final_idx <= len(NADI_AMSA_NAMES):
            nadi_name = NADI_AMSA_NAMES[final_idx - 1]

        return {
            "amsa_index": final_idx,
            "sign_index": sign_idx,
            "degree_in_sign": deg_in_sign,
            "sign_type": sign_type,
            "nadi_name": nadi_name
        }

