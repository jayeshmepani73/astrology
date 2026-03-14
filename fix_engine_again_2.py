with open('astrology/relationship/marriage_prediction.py', 'r') as f:
    content = f.read()

# Make the engine output the exact traits dictionary from master.md. 

new_init = """    def __init__(
        self,
        d1_planets: Dict[str, float],
        asc_lon: float,
        moon_lon: float,
        gender: str = "Male",  # "Male" or "Female" to distinguish Venus vs Jupiter Karakas
        vimsottari_dasha: list = None,
        chara_karakas: dict = None,
        arudha_lagnas: dict = None,
        birth_datetime: Optional[datetime.datetime] = None,
        is_day_birth: bool = True
    ):
        self.planets = d1_planets
        self.asc_lon = asc_lon
        self.moon_lon = moon_lon
        self.gender = gender
        self.birth_datetime = birth_datetime
        self.is_day_birth = is_day_birth
        
        self.asc_sign = get_sign(self.asc_lon)
        self.moon_sign = get_sign(self.moon_lon)
        self.vimsottari_dasha = vimsottari_dasha or []
        
        # Jaimini specific
        self.chara_karakas = chara_karakas or {}
        self.arudha_lagnas = arudha_lagnas or {}

        # Derived Key Points
        self.seventh_sign = (self.asc_sign + 6) % 12
        self.seventh_lord = SIGN_LORDS[self.seventh_sign]
        
        # Calculate Base Div Charts
        self.d_charts = {
            1: self._batch_divisional(1),
            9: self._batch_divisional(9),
        }
        
        # Load external data if possible, but keep local fallback
        pass"""

old_init = """    def __init__(
        self,
        d1_planets: Dict[str, float],
        asc_lon: float,
        moon_lon: float,
        gender: str = "Male",  # "Male" or "Female" to distinguish Venus vs Jupiter Karakas
        vimsottari_dasha: list = None,
        chara_karakas: dict = None,
        arudha_lagnas: dict = None,
        birth_datetime: Optional[datetime.datetime] = None,
        is_day_birth: bool = True
    ):
        self.planets = d1_planets
        self.asc_lon = asc_lon
        self.moon_lon = moon_lon
        self.gender = gender
        self.birth_datetime = birth_datetime
        self.is_day_birth = is_day_birth
        
        self.asc_sign = get_sign(self.asc_lon)
        self.moon_sign = get_sign(self.moon_lon)
        self.vimsottari_dasha = vimsottari_dasha or []
        
        # Jaimini specific
        self.chara_karakas = chara_karakas or {}
        self.arudha_lagnas = arudha_lagnas or {}

        # Derived Key Points
        self.seventh_sign = (self.asc_sign + 6) % 12
        self.seventh_lord = SIGN_LORDS[self.seventh_sign]
        
        # Calculate Base Div Charts
        self.d_charts = {
            1: self._batch_divisional(1),
            9: self._batch_divisional(9),
        }"""
        
if old_init in content:
    content = content.replace(old_init, new_init)
    with open('astrology/relationship/marriage_prediction.py', 'w') as f:
        f.write(content)
    print("Init adjusted.")
