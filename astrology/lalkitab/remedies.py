
# Schema Definition for Lal Kitab Remedies

REMEDY_TYPES = [
    "General",
    "Planet-Specific",
    "House-Specific",
    "Conjunction-Specific",
    "Varshphal-Specific"
]

class LalKitabRemedy:
    def __init__(self, description, type, planet=None, house=None, duration_days=43):
        self.description = description
        self.type = type
        self.planet = planet # e.g. "Sun"
        self.house = house # e.g. 10
        self.duration_days = duration_days # Default 40-43 days
        
    def to_dict(self):
        return {
            "description": self.description,
            "type": self.type,
            "planet": self.planet,
            "house": self.house,
            "duration": self.duration_days
        }

# Example Database (Placeholder for full DB)
COMMON_REMEDIES = {
    "Sun": [
        LalKitabRemedy("Throw wheat/copper coin in running water.", "General", "Sun"),
        LalKitabRemedy("Do not accept wheat/jaggery as charity.", "General", "Sun")
    ],
    "Moon": [
        LalKitabRemedy("Keep a vessel of water at bedside at night, pour in roots of Kikar tree in morning.", "General", "Moon")
    ],
    "Mars": [
        LalKitabRemedy("Float Batasha (sugar drops) in running water.", "General", "Mars")
    ],
    # ... extensible
}

def get_remedies_for_planet(planet_name):
    return [r.to_dict() for r in COMMON_REMEDIES.get(planet_name, [])]
