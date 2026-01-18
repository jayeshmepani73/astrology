
"""
Hindu Calendar & Constants Module.
Calculates Ayana, Ritu, Month, Samvat, Samvatsara.
"""

from astrology.constants import ZODIAC_SIGNS

# ==============================================================================
# CONSTANTS
# ==============================================================================

RITU_NAMES = [
    "Vasant (Spring)", "Grishma (Summer)", "Varsha (Monsoon)", 
    "Sharad (Autumn)", "Hemant (Pre-Winter)", "Shishir (Winter)"
]

# Lunar Months (Amanta/Purnimanta logic is complex, we will approximate based on Sun Sign for MVP
# or map Tithi/Sun combos. Standard mapping Sun in Aries -> Chaitra/Vaisakha).
# Simple Mapping based on Sun Sign (Saur Maas vs Chandramana).
# User screenshot shows "Pausha (Amavasyant)" / "Magha (Purnimant)" for Jan 18.
# Sun in Capricorn -> Pausha/Magha.
HINDU_MONTHS = [
    "Chaitra", "Vaisakha", "Jyeshtha", "Ashadha", "Shravana", "Bhadrapada",
    "Ashvina", "Kartika", "Margashirsha", "Pausha", "Magha", "Phalguna"
]

# Samvatsara (60-year cycle)
# Starts from Prabhava.
SAMVATSARA_NAMES = [
    "Prabhava", "Vibhava", "Shukla", "Pramoda", "Prajapati", "Angirasa",
    "Srimukha", "Bhava", "Yuva", "Dhatri", "Ishvara", "Bahudhanya",
    "Pramathi", "Vikrama", "Vrishaprajapati", "Chitrabhanu", "Subhanu", "Tarana",
    "Parthiva", "Vyaya", "Sarvajit", "Sarvadhari", "Virodhi", "Vikriti",
    "Khara", "Nandana", "Vijaya", "Jaya", "Manmatha", "Durmukhi",
    "Hemalamba", "Vilambi", "Vikari", "Sharvari", "Plava", "Shubhakrit",
    "Shobhakrit", "Krodhi", "Vishvavasu", "Parabhava", "Plavanga", "Kilaka",
    "Saumya", "Sadharana", "Virodhikrit", "Paridhavi", "Pramadi", "Ananda",
    "Rakshasa", "Nala", "Pingala", "Kalayukta", "Siddharthi", "Raudra",
    "Durmati", "Dundubhi", "Rudhirodgari", "Raktakshi", "Krodhana", "Kshaya"
]


# ==============================================================================
# LOGIC
# ==============================================================================

def get_ayana(sun_lon):
    """
    Ayana: Course of Sun.
    Uttarayana: Cap(270) to Gem(90).
    Dakshinayana: Can(90) to Sag(270).
    """
    if 90 <= sun_lon < 270:
        return "Dakshinayana"
    else:
        return "Uttarayana"

def get_ritu(sun_lon):
    """
    Ritu (Season) - 2 Signs per Ritu.
    Starts with Vasant (Sun in Pisces/Aries? Or standard?).
    Standard:
    - Vasant: Min-Mesh (Pis-Ari)
    - Grishma: Vrish-Mith (Tau-Gem)
    - Varsha: Kark-Simha (Can-Leo)
    - Sharad: Kanya-Tula (Vir-Lib)
    - Hemant: Vris-Dhan (Sco-Sag)
    - Shishir: Mak-Kum (Cap-Aqu)
    """
    sign_idx = int(sun_lon / 30)
    
    # Map Sign to Ritu Index
    # Pis(11), Ari(0) -> Vasant(0)
    # Tau(1), Gem(2) -> Grishma(1)
    # Can(3), Leo(4) -> Varsha(2)
    # Vir(5), Lib(6) -> Sharad(3)
    # Sco(7), Sag(8) -> Hemant(4)
    # Cap(9), Aqu(10) -> Shishir(5)
    
    if sign_idx in [11, 0]: return RITU_NAMES[0]
    if sign_idx in [1, 2]: return RITU_NAMES[1]
    if sign_idx in [3, 4]: return RITU_NAMES[2]
    if sign_idx in [5, 6]: return RITU_NAMES[3]
    if sign_idx in [7, 8]: return RITU_NAMES[4]
    if sign_idx in [9, 10]: return RITU_NAMES[5]
    return "Unknown"

def get_samvat(year, month):
    """
    Calculates Vikram and Saka Samvat.
    Approximate based on Gregorian Year.
    Vikram = Year + 57 (Starts Chaitra, approx Mar/Apr)
    Saka = Year - 78 (Starts Chaitra)
    If Month < 4 (Jan-Mar), it might be prev Samvat.
    Simplification: If month < 3 (April), subtract 1.
    """
    vikram_offset = 57
    saka_offset = -78
    
    # Chaitra typically starts mid-March to mid-April.
    # If date is before Chaitra Shukla 1, it is previous year.
    # For MVP, split at April.
    is_new_hindu_year = (month >= 4)
    
    offset_adj = 0 if is_new_hindu_year else -1
    
    return {
        "Vikram_Samvat": year + vikram_offset + offset_adj,
        "Saka_Samvat": year + saka_offset + offset_adj
    }

def get_samvatsara(vikram_samvat):
    """
    Calculates Jovian Year name (North Indian System uses Vikram).
    Formula: (Vikram Samvat + 9) % 60 ?
    Or Kali Yuga based.
    Standard approximation: (Vikram - ?).
    Check: 2026 AD -> Vikram 2083.
    User screenshot: 2026 -> Vikram 2082. (So Jan 2026 is still 2082).
    Samvatsara: Vishvavasu (North: Siddharthi).
    Let's find formula that yields 2082 -> Vishvavasu or Siddharthi.
    
    Index of Vishvavasu is 38.
    Index of Siddharthi is 52.
    
    (2082 + X) % 60 = 38?
    2082 % 60 = 42.
    42 - 4 = 38. So X = -4.
    
    Let's try 1947 Saka (2025 AD).
    Let's use a standard implementation:
    (Saka + 11) % 60 ?
    (1947 + 11) = 1958.
    1958 % 60 = 38 (Vishvavasu). Match!
    
    Formula: (Saka Samvat + 11) % 60 -> North/Standard mapping.
    """
    # Requires Saka Input
    # We calculated Vikram. Saka = Vikram - 135.
    saka = vikram_samvat - 135
    idx = (saka + 11) % 60
    # Formula is cyclic. 
    # 0 = Prabhava.
    
    return SAMVATSARA_NAMES[idx]

def get_hindu_month(sun_lon, moon_lon, paksha="Shukla"):
    """
    Calculates Hindu Month (Chandramana).
    
    Base Logic:
    Sun in Pisces -> Chaitra (Index 0).
    Sun in Leo -> Bhadrapada (Index 5).
    Formula: Base Index = (Sun_Sign_Idx + 1) % 12.
    
    Paksha Rule (Amanta vs Purnimanta):
    - Shukla Paksha: Both systems are in the SAME month (Base Index).
    - Krishna Paksha: 
        - Purnimanta is ahead (Base Index).
        - Amanta is behind (Base Index - 1).
        
    Example (Sun Leo, Shukla):
    Base = 5 (Bhadrapada). Paksha=Shukla.
    Amanta = 5, Purnimanta = 5. (Matches user case).
    
    Example (Sun Leo, Krishna):
    Base = 5 (Bhadrapada). Paksha=Krishna.
    Purnimanta = 5 (Bhadrapada).
    Amanta = 4 (Shravana).
    """
    sun_sign_idx = int(sun_lon / 30)
    
    # Base Month Index (Solar approximation of Lunar Month)
    base_idx = (sun_sign_idx + 1) % 12
    
    purnimanta_idx = base_idx
    
    if paksha == "Shukla":
        amanta_idx = base_idx
    else:
        # Krishna Paksha
        amanta_idx = (base_idx - 1) % 12
        
    return {
        "Amanta": HINDU_MONTHS[amanta_idx],
        "Purnimanta": HINDU_MONTHS[purnimanta_idx],
        "Amanta_Index": amanta_idx,
        "Purnimanta_Index": purnimanta_idx
    }

def get_gujarati_samvat(vikram_samvat, hindu_month_idx):
    """
    Calculates Gujarati Samvat (Kartik-adi).
    Starts in Kartik (Month Index 7, if Chaitra=0).
    Kartik is Oct/Nov.
    
    Rule:
    Standard Vikram (Chaitra-adi) starts Chaitra (Month 0).
    Gujarati Vikram (Kartik-adi) starts Kartik (Month 7).
    
    Compare relative to Gregorian Year.
    Example: 2002 AD.
    Mar 2002: Chaitra starts. Std Vikram 2059.
    Oct 2002: Kartik starts. Guj Vikram 2059 starts.
    
    So between Chaitra (Mar) and Kartik (Oct), 
    Std is 2059, but Guj is still 2058 (waiting for Diwali).
    
    So if Month < Kartik (7), Guj = Std - 1.
    If Month >= Kartik (7), Guj = Std.
    
    Note: Index 0=Chaitra, ..., 7=Kartik.
    """
    if hindu_month_idx < 7:
        return vikram_samvat - 1
    else:
        return vikram_samvat

def get_kali_samvat(vikram_samvat):
    """
    Calculates Kali Samvat.
    Reference: User Screenshot (Vikram 2059 -> Kali 5103).
    Difference: 5103 - 2059 = 3044.
    Formula: Kali = Vikram + 3044.
    Also: Kali Yuga start 3102 BC.
    Vikram Start 57 BC.
    Difference 3102 - 57 = 3045? 
    Depends on elapsed vs current.
    Using data-driven offset 3044.
    """
    return vikram_samvat + 3044

def get_samvatsara_north(vikram_samvat):
    """
    Calculates North Indian Samvatsara (Vikram Based).
    Reference: User Screenshot (Vikram 2059 -> Manmatha).
    Manmatha is index 28 (29th name).
    Vikram 2059 % 60 = 19.
    Target 28.
    Offset: 9.
    Formula: (Vikram + 9) % 60.
    """
    idx = (vikram_samvat + 9) % 60
    return SAMVATSARA_NAMES[idx]
