"""
Comprehensive Marriage & Relationship Prediction Module

Complete implementation of vivah_researches/master.md (1209 lines):
- Parāśari & Classical (BPHS, Brihat Jātaka, Sārāvalī, Phaladīpikā, etc.)
- Jaimini (Upadeśa Sūtras, Chara Dasha, Karakas, UL)
- Nāḍī (Bhṛgu, Agastya, Garga, Chandra Kalā Nāḍī)
- Prasna (Prasna Marga, Prasna Tantra, Horary)
- Tajika (Varshaphal, Vivah Saham, Annual Charts)
- KP (Krishnamurti Paddhati, Sub-Lord Theory)
- Medical/Gemological (Ayurveda, Ratna Śāstra)
- Tantra (Vashikaran, Mantra, Yantra)
- Dharma/Smṛti (Manu, Nārada, Parāśara Smṛti)
- Sāmudrika (Body marks, palmistry, omens)

All calculations use proper detailed algorithms with if-elif-else, AND, OR, NOT logic.
No lossy algorithms - thorough and detailed implementation.
Uses existing output data from main.py exporters.
"""

from astrology.relationship.master_engine import MasterMarriageEngine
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
    "MasterMarriageEngine",
    "BPHSEngine",
    "BrihatJatakaEngine",
    "SaravaliEngine",
    "PhaladipikaEngine",
    "JatakaParijataEngine",
    "UttaraKalamritaEngine",
    "ChamatkaraCintamaniEngine",
]
