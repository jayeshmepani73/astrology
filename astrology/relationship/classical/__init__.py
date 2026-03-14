"""
Classical Parāśari System Module

Covers:
- Bṛhat Parāśara Horā Śāstra (BPHS)
- Bṛhat Jātaka (Varāhamihira)
- Sārāvalī (Kalyāṇavarman)
- Phaladīpikā (Mantreśvara)
- Jātaka Pārijāta (Vaidyanātha Dīkṣita)
- Uttarā Kālāmṛta (Kālidāsa)
- Chamatkāra Cintāmaṇi (Bhatta Narayana)
"""

from astrology.relationship.classical.bphs import BPHSEngine
from astrology.relationship.classical.consolidated import (
    BrihatJatakaEngine,
    SaravaliEngine,
    PhaladipikaEngine,
    JatakaParijataEngine,
    UttaraKalamritaEngine,
    ChamatkaraCintamaniEngine,
)

__all__ = [
    "BPHSEngine",
    "BrihatJatakaEngine",
    "SaravaliEngine",
    "PhaladipikaEngine",
    "JatakaParijataEngine",
    "UttaraKalamritaEngine",
    "ChamatkaraCintamaniEngine",
]
