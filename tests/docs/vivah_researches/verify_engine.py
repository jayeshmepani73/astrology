import json

from astrology.relationship.master_engine import MasterMarriageEngine

# Mock Data for Verification
mock_planets = {
    "Sun": 10.5,
    "Moon": 45.2,
    "Mars": 88.1,
    "Mercury": 15.3,
    "Jupiter": 120.4,
    "Venus": 210.6,
    "Saturn": 305.2,
    "Rahu": 15.5,
    "Ketu": 195.5,
}
mock_d9_planets = mock_planets.copy()
mock_dasha = [
    {
        "lord": "Venus",
        "start": "2020-01-01",
        "end": "2040-01-01",
        "sub_periods": [
            {
                "lord": "Jupiter",
                "start": "2026-01-01",
                "end": "2028-01-01",
                "sub_periods": [],
            }
        ],
    }
]
mock_jaimini = {
    "Chara_Karakas": {"DK": "Venus", "AK": "Jupiter"},
    "Arudha_Lagnas": {"UL": 3, "12": 3},
    "Chara_Dasha": mock_dasha,
}
mock_kp = {
    "cusps": [{"sub_lord": "Jupiter"}] * 12,
    "planets": {"Jupiter": {"star_lord": "Venus"}},
    "significators": {"2": ["Jupiter"], "7": ["Venus"], "11": ["Jupiter", "Venus"]},
}

engine = MasterMarriageEngine(
    birth_data={"gender": "male", "date": "1995-05-15"},
    planets=mock_planets,
    asc_lon=10.0,
    d9_planets=mock_d9_planets,
    d9_asc_lon=45.0,
    dasha_data=mock_dasha,
    jaimini_data=mock_jaimini,
    kp_data=mock_kp,
    current_mundane_planets={"Jupiter": 65.0, "Saturn": 310.0},
)

output = engine.generate_complete_analysis()
print(json.dumps(output, indent=2))
