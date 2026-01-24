from .sage_nadi import SageNadi
from .non_sage_nadi import NonSageNadi

def calculate_all_nadi_systems(birth_data):
    """
    Facade to calculate all Sage and Non-Sage Nadi systems.
    """
    sage = SageNadi()
    non_sage = NonSageNadi()
    
    results = {
        "Sage_Attributed": {
            "Agastya": sage.calculate_agastya_nadi(birth_data),
            "Bhrigu": sage.calculate_bhrigu_nadi(birth_data),
            "Saptarishi": sage.calculate_saptarishi_nadi(birth_data),
            "Dhruva": sage.calculate_dhruva_nadi(birth_data),
            "Shuka": sage.calculate_shuka_nadi(birth_data)
        },
        "Non_Sage_Attributed": {
            "Chandra_Kala": non_sage.calculate_chandra_kala_nadi(birth_data),
            "Budha": non_sage.calculate_planetary_nadi("Mercury", birth_data),
            "Guru": non_sage.calculate_planetary_nadi("Jupiter", birth_data)
        }
    }
    return results
