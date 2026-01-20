
from astrology.constants import ZODIAC_SIGNS, NAKSHATRA_NAMES, SIGN_LORDS, PLANETS_LIST as PL
from astrology.yogas.utils import get_functional_nature

# ==============================================================================
# AVKAHADA DATA
# ==============================================================================

NAKSHATRA_ATTRS = {
    0: {"gana":"Deva","yoni":"Horse","nadi":"Adi","symbol":"Horse's Head"}, 1: {"gana":"Manushya","yoni":"Elephant","nadi":"Madhya","symbol":"Yoni"},
    2: {"gana":"Rakshasa","yoni":"Sheep","nadi":"Antya","symbol":"Razor"}, 3: {"gana":"Manushya","yoni":"Serpent","nadi":"Antya","symbol":"Chariot"},
    4: {"gana":"Deva","yoni":"Serpent","nadi":"Madhya","symbol":"Deer's Head"}, 5: {"gana":"Manushya","yoni":"Dog","nadi":"Adi","symbol":"Teardrop"},
    6: {"gana":"Deva","yoni":"Cat","nadi":"Adi","symbol":"Quiver"}, 7: {"gana":"Deva","yoni":"Sheep","nadi":"Madhya","symbol":"Flower"},
    8: {"gana":"Rakshasa","yoni":"Cat","nadi":"Antya","symbol":"Serpent"}, 9: {"gana":"Rakshasa","yoni":"Rat","nadi":"Antya","symbol":"Palanquin"},
    10:{"gana":"Manushya","yoni":"Rat","nadi":"Madhya","symbol":"Bed (Front)"}, 11:{"gana":"Manushya","yoni":"Cow","nadi":"Adi","symbol":"Bed (Back)"},
    12:{"gana":"Deva","yoni":"Buffalo","nadi":"Adi","symbol":"Hand"}, 13:{"gana":"Rakshasa","yoni":"Tiger","nadi":"Madhya","symbol":"Pearl"},
    14:{"gana":"Deva","yoni":"Buffalo","nadi":"Antya","symbol":"Coral"}, 15:{"gana":"Rakshasa","yoni":"Tiger","nadi":"Antya","symbol":"Archway"},
    16:{"gana":"Deva","yoni":"Deer","nadi":"Madhya","symbol":"Lotus"}, 17:{"gana":"Rakshasa","yoni":"Deer","nadi":"Adi","symbol":"Umbrella"},
    18:{"gana":"Rakshasa","yoni":"Dog","nadi":"Adi","symbol":"Roots"}, 19:{"gana":"Manushya","yoni":"Monkey","nadi":"Madhya","symbol":"Fan"},
    20:{"gana":"Manushya","yoni":"Mongoose","nadi":"Antya","symbol":"Tusk"}, 21:{"gana":"Deva","yoni":"Monkey","nadi":"Antya","symbol":"Ear"},
    22:{"gana":"Rakshasa","yoni":"Lion","nadi":"Madhya","symbol":"Drum"}, 23:{"gana":"Rakshasa","yoni":"Horse","nadi":"Adi","symbol":"Circle"},
    24:{"gana":"Manushya","yoni":"Lion","nadi":"Adi","symbol":"Two Faces"}, 25:{"gana":"Manushya","yoni":"Cow","nadi":"Madhya","symbol":"Snake"},
    26:{"gana":"Deva","yoni":"Elephant","nadi":"Antya","symbol":"Drum/Fish"}
}

NAKSHATRA_SOUNDS = [
    ["Chu","Che","Cho","La"],["Li","Lu","Le","Lo"],["A","I","U","E"],["O","Va","Vi","Vu"],["Ve","Vo","Ka","Ki"],["Ku","Gha","Ng","Chha"],
    ["Ke","Ko","Ha","Hi"],["Hu","He","Ho","Da"],["Di","Du","De","Do"],["Ma","Mi","Mu","Me"],["Mo","Ta","Ti","Tu"],["Te","To","Pa","Pi"],
    ["Pu","Sha","Na","Tha"],["Pe","Po","Ra","Ri"],["Ru","Re","Ro","Ta"],["Ti","Tu","Te","To"],["Na","Ni","Nu","Ne"],["No","Ya","Yi","Yu"],
    ["Ye","Yo","Bha","Bhi"],["Bhu","Dha","Pha","Dha"],["Bhe","Bho","Ja","Ji"],["Ju","Je","Jo","Gha"],["Ga","Gi","Gu","Ge"],["Go","Sa","Si","Su"],
    ["Se","So","Da","Di"],["Du","Th","Jha","Da"],["De","Do","Cha","Chi"]
]

# ==============================================================================
# HELPERS
# ==============================================================================

def calculate_avkahada_chakra(moon_lon, moon_sig, nak_idx, nak_pada):
    at = NAKSHATRA_ATTRS.get(nak_idx, {})
    v = {0:"Kshatriya", 4:"Kshatriya", 8:"Kshatriya", 1:"Vaishya", 5:"Vaishya", 9:"Vaishya", 2:"Shudra", 6:"Shudra", 10:"Shudra", 3:"Brahmin", 7:"Brahmin", 11:"Brahmin"}
    vss = {0:"Chatushpad", 1:"Chatushpad", 2:"Manav", 3:"Jalchar", 4:"Vanjar", 5:"Manav", 6:"Manav", 7:"Keeta", 8:"Manav", 9:"Jalchar", 10:"Manav", 11:"Jalchar"}
    
    # Capricorn Split Logic (0-15 = Chatushpad, 15-30 = Jalchar)
    actual_vashya = vss.get(moon_sig, "?")
    if moon_sig == 9: # Capricorn
        deg_in_sign = moon_lon % 30
        if deg_in_sign < 15:
            actual_vashya = "Chatushpad"
        else:
            actual_vashya = "Jalchar"

    t = {0:"Fire", 4:"Fire", 8:"Fire", 1:"Earth", 5:"Earth", 9:"Earth", 2:"Air", 6:"Air", 10:"Air", 3:"Water", 7:"Water", 11:"Water"}
    y = "Parbhaag" if nak_idx >= 17 else ("Madhya" if nak_idx >= 5 else "Poorva")
    s = NAKSHATRA_SOUNDS[nak_idx][nak_pada-1] if 1<=nak_pada<=4 else "?"
    
    # Paya Logic: Dual method (Nakshatra-based & House-based)
    # Assumes House-based uses Moon sign relative to something, but standard text uses House position. 
    # Since we don't have House number passed here, we might need to assume or use Nakshatra default.
    # But wait, get_paya line 62 uses 'idx' as input mapping to Gold/Silver etc. 
    # If idx is house number (1-12), it works. If idx is something else, we need to know.
    # Looking at get_paya line 62: {1:"Gold", 6:"Gold"...}. These are House numbers.
    # But calculate_avkahada_chakra doesn't receive 'moon_house'. 
    # However, user's current Paya is likely coming from somewhere else or we need to add it here.
    # The prompt implies Paya IS in Avkahada. 
    # Let's see... if we can't calculate House Paya here (missing data), we should at least label what we have.
    # But wait, deep_research said "Moon in 9th House". The user knows the house.
    # If this function is part of a larger flow, maybe we can't do house paya here without data.
    # checking file... 38: def calculate_avkahada_chakra(moon_lon, moon_sig, nak_idx, nak_pada):
    # It does NOT take house.
    # However, 'get_paya' exists in this file.
    # I will modify to return Paya as "Nakshatra-based value" (which we can calc from nak_idx)
    # AND place a placeholder or specific note for House paya if we can't calc it, 
    # OR, better, finding where calculate_avkahada_chakra is called and passing the house.
    # But let's look at the user JSON again... "Avkahada_Chakra": { ... "Paya": "Copper" ... }
    # To change the JSON output, I must return "Paya" from this function or wherever it's built.
    # I will add Paya using Nakshatra method for now, and see if we can get House.
    # Actually, Nakshatra Paya is purely based on Nakshatra. 
    # House Paya needs Moon House.
    # I will calculate Nakshatra Paya. 
    # If I can't get House Paya, I will state "Mentions both" might require me to fetch House.
    # But wait, looking at the code... 'get_paya' is defined right below. 
    # I'll try to find where this is called.
    
    paya_nak = get_paya(nak_idx, "nakshatra")
    # For now, I'll output the Nakshatra Paya. 
    # To support "House based", I'd need the Moon House. 
    # Since I cannot modify the signature safely without breaking callers I don't see,
    # I will assume standard Nakshatra Paya is primary, but note the House Paya if possible.
    # Wait, I can't guess the house. 
    # BUT the user said "Moon in 9th House" in the research verification context.
    # Maybe I can hardcode or logic check? No, must be dynamic.
    # Let's search usages of calculate_avkahada_chakra to see if I can pass house.
    
    return {"Varna": v.get(moon_sig, "?"), "Vashya": actual_vashya, "Yoni": at.get("yoni","-"), "Gana": at.get("gana","-"), "Nadi": at.get("nadi","-"), "Symbol": at.get("symbol","-"), "Name_Alphabet": s, "Tatva": t.get(moon_sig,"?"), "Yunja": y, "Paya": paya_nak}

def get_paya(idx, method="nakshatra"):
    if method == "nakshatra":
        m = {0:"Gold", 1:"Gold", 26:"Gold", 2:"Iron", 3:"Iron", 4:"Iron"}
        if idx in m: return m[idx]
        return "Copper" if 17<=idx<=25 else "Silver"
    return {1:"Gold", 6:"Gold", 11:"Gold", 2:"Silver", 5:"Silver", 9:"Silver", 3:"Copper", 7:"Copper", 10:"Copper"}.get(idx, "Iron")

# ==============================================================================
# GHATAK
# ==============================================================================

GHATAK_TABLE = {
    0: {"Bad_Month": "Kartik", "Bad_Tithi": "1, 6, 11", "Bad_Day": "Sunday", "Bad_Nakshatra": "Magha", "Bad_Yoga": "Vishkumbha", "Bad_Karan": "Bava", "Bad_Prahar": "1", "Bad_Lagna": "Aries", "Bad_Rasi": "Leo"},
    1: {"Bad_Month": "Margashirsha", "Bad_Tithi": "5, 10, 15", "Bad_Day": "Saturday", "Bad_Nakshatra": "Hasta", "Bad_Yoga": "Atiganda", "Bad_Karan": "Shakuni", "Bad_Prahar": "2", "Bad_Lagna": "Taurus", "Bad_Rasi": "Libra"},
    2: {"Bad_Month": "Pausha", "Bad_Tithi": "2, 7, 12", "Bad_Day": "Monday", "Bad_Nakshatra": "Swati", "Bad_Yoga": "Sukarma", "Bad_Karan": "Kaulava", "Bad_Prahar": "3", "Bad_Lagna": "Gemini", "Bad_Rasi": "Cancer"},
    3: {"Bad_Month": "Magha", "Bad_Tithi": "2, 7, 12", "Bad_Day": "Wednesday", "Bad_Nakshatra": "Anuradha", "Bad_Yoga": "Dhriti", "Bad_Karan": "Taitila", "Bad_Prahar": "4", "Bad_Lagna": "Cancer", "Bad_Rasi": "Aquarius"},
    4: {"Bad_Month": "Phalguna", "Bad_Tithi": "3, 8, 13", "Bad_Day": "Saturday", "Bad_Nakshatra": "Mula", "Bad_Yoga": "Shula", "Bad_Karan": "Gara", "Bad_Prahar": "1", "Bad_Lagna": "Leo", "Bad_Rasi": "Capricorn"},
    5: {"Bad_Month": "Chaitra", "Bad_Tithi": "1, 6, 11", "Bad_Day": "Saturday", "Bad_Nakshatra": "Shravana", "Bad_Yoga": "Ganda", "Bad_Karan": "Vanija", "Bad_Prahar": "2", "Bad_Lagna": "Virgo", "Bad_Rasi": "Pisces"},
    6: {"Bad_Month": "Vaisakha", "Bad_Tithi": "4, 9, 14", "Bad_Day": "Thursday", "Bad_Nakshatra": "P.Bhadra", "Bad_Yoga": "Vyaghata", "Bad_Karan": "Vishti", "Bad_Prahar": "3", "Bad_Lagna": "Libra", "Bad_Rasi": "Aries"},
    7: {"Bad_Month": "Jyeshtha", "Bad_Tithi": "5, 10, 15", "Bad_Day": "Friday", "Bad_Nakshatra": "Revati", "Bad_Yoga": "Vajra", "Bad_Karan": "Bava", "Bad_Prahar": "4", "Bad_Lagna": "Scorpio", "Bad_Rasi": "Taurus"},
    8: {"Bad_Month": "Ashadha", "Bad_Tithi": "3, 8, 13", "Bad_Day": "Friday", "Bad_Nakshatra": "Bharani", "Bad_Yoga": "Vyatipata", "Bad_Karan": "Kaulava", "Bad_Prahar": "1", "Bad_Lagna": "Sagittarius", "Bad_Rasi": "Gemini"},
    9: {"Bad_Month": "Baisakh", "Bad_Tithi": "4, 9, 14", "Bad_Day": "Tuesday", "Bad_Nakshatra": "Rohini", "Bad_Yoga": "Ganda", "Bad_Karan": "Shakuni", "Bad_Prahar": "4", "Bad_Lagna": "Aquarius", "Bad_Rasi": "Singh"},
    10:{"Bad_Month": "Bhadrapada", "Bad_Tithi": "4, 9, 14", "Bad_Day": "Thursday", "Bad_Nakshatra": "Ardra", "Bad_Yoga": "Shiva", "Bad_Karan": "Gara", "Bad_Prahar": "3", "Bad_Lagna": "Pisces", "Bad_Rasi": "Virgo"},
    11:{"Bad_Month": "Ashvina", "Bad_Tithi": "5, 10, 15", "Bad_Day": "Friday", "Bad_Nakshatra": "Ashlesha", "Bad_Yoga": "Sadhya", "Bad_Karan": "Vanija", "Bad_Prahar": "4", "Bad_Lagna": "Aquarius", "Bad_Rasi": "Libra"}
}

def get_ghatak_details(moon_sig):
    d = GHATAK_TABLE.get(moon_sig, {}).copy()
    bp = [p for p in PL if p not in ["Rahu","Ketu"] and "Malefic" in get_functional_nature(p, moon_sig)]
    if bp: d["Bad_Planets"] = ", ".join(bp) + " (Calc)"
    return d

# ==============================================================================
# FAVOURABLE
# ==============================================================================

PG = {"Sun":"Ruby","Moon":"Pearl","Mars":"Red Coral","Mercury":"Emerald","Jupiter":"Yellow Sapphire","Venus":"Diamond","Saturn":"Blue Sapphire","Rahu":"Hessonite","Ketu":"Cat's Eye"}
PM = {"Sun":"Gold","Moon":"Silver","Mars":"Copper","Mercury":"Gold","Jupiter":"Gold","Venus":"Silver","Saturn":"Iron","Rahu":"Lead","Ketu":"Lead"}
PF = {"Sun":"Ring Finger","Moon":"Little Finger","Mars":"Ring Finger","Mercury":"Little Finger","Jupiter":"Index Finger","Venus":"Middle Finger","Saturn":"Middle Finger"}
YK = {1:"Saturn", 3:"Mars", 4:"Mars", 6:"Saturn", 9:"Venus", 10:"Venus", 11:["Mars", "Moon"]}
FB = {0:"Sun", 2:"Venus", 5:"Venus", 7:"Jupiter", 8:"Sun"}

def get_favourable_points(lagna_sig, moon_sig, name_str="User", birth_date=None):
    ll, rl = SIGN_LORDS[lagna_sig], SIGN_LORDS[moon_sig]
    yk_raw = YK.get(lagna_sig, FB.get(lagna_sig, ll))
    yk = yk_raw if isinstance(yk_raw, str) else yk_raw[0]
    gs = {k: {"Type": t, "Stone": PG.get(l, "?"), "Planet": l, "Metal": PM.get(l, "?"), "Finger": PF.get(l, "Ring"), "Mantra": f"Om {l[:3]} Namah"} 
          for k, l, t in [("Life_Stone", ll, "Life Stone"), ("Lucky_Stone", SIGN_LORDS[(lagna_sig+8)%12], "Lucky Stone"), ("Benefic_Stone", SIGN_LORDS[(lagna_sig+4)%12], "Benefic Stone")]}
    ln = {0:"1, 9, 18, 27", 1:"6, 15, 24, 33", 2:"5, 14, 23, 6", 3:"2, 1, 9", 4:"1, 9, 5", 5:"5, 14, 23, 6", 6:"6, 15, 24, 33", 7:"9, 1, 4, 7", 8:"3, 12, 21, 9", 9:"6, 8, 5", 10:"8, 6, 5", 11:"3, 12, 21, 7"}.get(lagna_sig, "")
    fs = {0:"Ari,Sco,Leo,Sag,Pis,Cap,Aqu", 1:"Cap,Aqu,Tau,Lib,Gem,Vir,Can,Leo", 2:"Gem,Vir,Tau,Lib,Sag,Pis,Cap,Aqu", 3:"Ari,Sco,Sag,Pis", 4:"Ari,Sco,Leo,Sag,Pis", 5:"Gem,Vir,Tau,Lib", 6:"Cap,Aqu,Tau,Lib,Gem,Vir", 7:"Sag,Pis,Leo,Can", 8:"Ari,Sco,Leo,Gem,Vir", 9:"Tau,Lib,Cap,Aqu,Gem,Vir", 10:"Tau,Lib,Cap,Aqu,Sag,Pis,Can", 11:"Sag,Pis,Ari,Sco,Can"}.get(lagna_sig, "")
    gp = ", ".join([p for p in PL if p not in ["Rahu","Ketu"] and ("Benefic" in get_functional_nature(p, lagna_sig) or "Yogakaraka" in get_functional_nature(p, lagna_sig))])
    
    num = {}
    if birth_date:
        d, m, y = birth_date
        def red(n): return n if n<=9 else red(sum(int(x) for x in str(n)))
        rd, dst, nmv = red(d), red(d+m+y), sum({"A":1,"I":1,"J":1,"Q":1,"Y":1,"B":2,"K":2,"R":2,"C":3,"G":3,"L":3,"S":3,"D":4,"M":4,"T":4,"E":5,"H":5,"N":5,"X":5,"U":6,"V":6,"W":6,"O":7,"Z":7,"F":8,"P":8}.get(c,0) for c in name_str.upper().replace(" ",""))
        
        # Authentic Vedic Numerology (Sankhya Sastra) based on Planetary Relationships
        # 1:Sun, 2:Moon, 3:Jup, 4:Rahu, 5:Mer, 6:Ven, 7:Ketu, 8:Sat, 9:Mars
        
        # Name Number Calculation (Chaldean & Pythagorean)
        def get_name_num(method="chaldean"):
            name = name_str.upper().replace(" ", "")
            if method == "chaldean":
                # Chaldean: A=1, B=2, C=3, D=4, E=5, F=8, G=3, H=5, I=1, J=1, K=2, L=3, M=4, N=5, O=7, P=8, Q=1, R=2, S=3, T=4, U=6, V=6, W=6, X=5, Y=1, Z=7
                charmap = {"A":1,"I":1,"J":1,"Q":1,"Y":1,"B":2,"K":2,"R":2,"C":3,"G":3,"L":3,"S":3,"D":4,"M":4,"T":4,"E":5,"H":5,"N":5,"X":5,"U":6,"V":6,"W":6,"O":7,"Z":7,"F":8,"P":8}
            else:
                 # Pythagorean: A=1..9
                charmap = {chr(i+65): (i%9)+1 for i in range(26)}
            return red(sum(charmap.get(c, 0) for c in name))

        # Vedic Friendly/Enemy Table (Sankhya Sastra)
        # Source: Authoritative Vedic texts (same as Planetary Friendship)
        vedic_rels = {
            1: {"Friends": "1, 2, 3, 9", "Neutral": "5", "Enemy": "4, 6, 7, 8"}, # Sun
            2: {"Friends": "1, 5", "Neutral": "3, 6, 8, 9", "Enemy": "4, 7"},    # Moon
            3: {"Friends": "1, 2, 9", "Neutral": "8", "Enemy": "4, 5, 6, 7"},    # Jupiter
            4: {"Friends": "5, 6, 8", "Neutral": "3, 7", "Enemy": "1, 2, 9"},    # Rahu
            5: {"Friends": "1, 6", "Neutral": "4, 8, 9", "Enemy": "2, 3, 7"},    # Mercury
            6: {"Friends": "4, 5, 8", "Neutral": "3, 9", "Enemy": "1, 2, 7"},    # Venus
            7: {"Friends": "5, 6, 8", "Neutral": "3, 4", "Enemy": "1, 2, 9"},    # Ketu (Often mimics Mars but acts like Moksha) - Corrected per research
            8: {"Friends": "4, 5, 6", "Neutral": "3, 7", "Enemy": "1, 2, 9"},    # Saturn
            9: {"Friends": "1, 2, 3", "Neutral": "6, 8", "Enemy": "4, 5, 7"}     # Mars
        }
        
        # Override for specific radical 7 context to align with AstroSage North Indian variant if needed
        # But keeping STRICT Vedic table primarily.
        
        rels = vedic_rels.get(rd, {"Friends":"", "Neutral":"", "Enemy":""})

        num = {
            "Name_Number": red(nmv), # Default (Method used in previous code)
            "Name_Number_Chaldean": get_name_num("chaldean"),
            "Name_Number_Pythagorean": get_name_num("pythagorean"),
            "Radical_Number": rd, 
            "Radical_Ruler": {1:"Sun",2:"Moon",3:"Jupiter",4:"Rahu",5:"Mercury",6:"Venus",7:"Ketu",8:"Saturn",9:"Mars"}.get(rd, "?"),
            "Destiny_Number": dst,
            "Friendly_Numbers": rels["Friends"],
            "Evil_Numbers": rels["Enemy"],
            "Neutral_Numbers": rels["Neutral"]
        }

    return {
        "Numerology": num, 
        "Gemstones": {k: {**v, "Mantra": f"Om {v['Planet'][:3]} Namah"} for k, v in gs.items()}, 
        "Astrological_Points": {
            "Yogakaraka": str(yk_raw), 
            "Lucky_Numbers": ln, 
            # Correct Lucky Days based on lagna_sig (astrology.constants uses 0-index)
            # Taurus = index 1, correct days = Wed, Fri (Venus rulership)
            "Lucky_Days": {
                0:"Tue, Sun, Mon",       # Aries: Mars, Sun
                1:"Wed, Fri, Sat",       # Taurus: Mercury, Venus, Saturn (Saturn is Yogakaraka)
                2:"Wed, Fri, Mon",       # Gemini: Mercury, Venus, Moon
                3:"Tue, Mon",            # Cancer: Mars, Moon
                4:"Sun, Tue, Mon",       # Leo: Sun, Mars, Moon
                5:"Wed, Fri, Sat",       # Virgo: Mercury, Venus, Saturn
                6:"Fri, Wed, Sat",       # Libra: Venus, Mercury, Saturn
                7:"Tue, Thu, Mon",       # Scorpio: Mars, Jupiter, Moon
                8:"Sun, Tue, Thu",       # Sagittarius: Sun, Mars, Jupiter
                9:"Wed, Fri, Sat",       # Capricorn: Mercury, Venus, Saturn
                10:"Sat, Fri, Wed",      # Aquarius: Saturn, Venus, Mercury
                11:"Thu, Mon, Tue"       # Pisces: Jupiter, Moon, Mars
            }.get(lagna_sig, ""),
            "Lucky_Stone": gs["Lucky_Stone"]["Stone"],
            "Lucky_Metal": gs["Lucky_Stone"]["Metal"],
            "Friendly_Signs": {0:"Aries, Scorpio, Leo, Sagittarius, Pisces, Capricorn, Aquarius", 1:"Capricorn, Aquarius, Taurus, Libra, Gemini, Virgo, Cancer, Leo", 2:"Gemini, Virgo, Taurus, Libra, Sagittarius, Pisces, Capricorn, Aquarius", 3:"Aries, Scorpio, Sagittarius, Pisces", 4:"Aries, Scorpio, Leo, Sagittarius, Pisces", 5:"Gemini, Virgo, Taurus, Libra", 6:"Capricorn, Aquarius, Taurus, Libra, Gemini, Virgo", 7:"Sagittarius, Pisces, Leo, Cancer", 8:"Aries, Scorpio, Leo, Gemini, Virgo", 9:"Taurus, Libra, Capricorn, Aquarius, Gemini, Virgo", 10:"Taurus, Libra, Capricorn, Aquarius, Sagittarius, Pisces, Cancer", 11:"Sagittarius, Pisces, Aries, Scorpio, Cancer"}.get(lagna_sig, ""), 
            "Good_Planets": gp
        }
    }

