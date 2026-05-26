from astrology.constants import LAL_KITAB_DEBT_REMEDIES


class LalKitabDebtEngine:
    """
    Engine to calculate and identify Lal Kitab Karmic Debts (Rin).
    Based on specific planetary positions in Houses.
    """

    def __init__(self):
        # Intentional pass: No per-instance state required for this engine.
        pass

    def get_debts(self, planets_in_houses: dict[str, int]) -> list[dict[str, str]]:
        """
        Identifies karmic debts based on House Placements.
        Args:
            planets_in_houses: Dict {"Sun": 1, "Moon": 4 ...} (1-based house nums)
        Returns:
            List of dicts: [{"debt": "Pitra Rin", "remedy": "..."}]
        """
        debts = []

        # 1. Pitra Rin (Father's Debt)
        # Indicator: Jupiter (implied).
        # Trigger: Venus, Mercury, or Rahu in 2, 5, 9, or 12.
        # Or Jupiter Afflicted? Simplified logic:
        # Check if Enemy of Jupiter (Ven/Mer/Rah) is in Jupiter's Houses (2, 5, 9, 12).
        pitra_houses = [2, 5, 9, 12]
        enemies_of_jupiter = ["Venus", "Mercury", "Rahu"]

        has_pitra = False
        for p in enemies_of_jupiter:
            h = planets_in_houses.get(p)
            if h in pitra_houses:
                has_pitra = True
                break

        if has_pitra:
            debts.append(
                {
                    "debt": "Pitra Rin",
                    "description": "Ancestral Debt / Father's Debt",
                    "remedy": LAL_KITAB_DEBT_REMEDIES["Pitra Rin"],
                }
            )

        # 2. Matru Rin (Mother's Debt)
        # Indicator: Moon.
        # Trigger: Ketu in 4th House.
        if planets_in_houses.get("Ketu") == 4:
            debts.append(
                {
                    "debt": "Matru Rin",
                    "description": "Mother's Debt",
                    "remedy": LAL_KITAB_DEBT_REMEDIES["Matru Rin"],
                }
            )

        # 3. Bhratri Rin (Brother's Debt)
        # Indicator: Mercury/Mars.
        # Trigger: Mercy or Venus in 3rd House?
        # Research Variation: Mercury or Venus in 3rd House implies Bhratri Rin?
        # Standard: Mercury/Venus in 3rd.
        h_mer = planets_in_houses.get("Mercury")
        h_ven = planets_in_houses.get("Venus")
        if h_mer == 3 or h_ven == 3:
            debts.append(
                {
                    "debt": "Bhratri Rin",
                    "description": "Brother's Debt",
                    "remedy": LAL_KITAB_DEBT_REMEDIES["Bhratri Rin"],
                }
            )

        # 4. Stri Rin (Wife's/Woman's Debt)
        # Indicator: Venus.
        # Trigger: Sun, Moon, or Rahu in 2nd or 7th House.
        stri_houses = [2, 7]
        stri_triggers = ["Sun", "Moon", "Rahu"]
        has_stri = False
        for p in stri_triggers:
            if planets_in_houses.get(p) in stri_houses:
                has_stri = True
                break
        if has_stri:
            debts.append(
                {
                    "debt": "Stri Rin",
                    "description": "Wife's Debt",
                    "remedy": LAL_KITAB_DEBT_REMEDIES["Stri Rin"],
                }
            )

        # 5. Putra Rin (Son's Debt)
        # Indicator: Ketu.
        # Trigger: Sun, Moon, or Mars in 5th House.
        # (Usually 5th is Jupiter, but enemies in it cause issues).
        # Research: Sun/Moon/Mars in 5th causing Putra Rin?
        # Standard: Moon/Mars in 5th is usually good?
        # Re-check Specs: "Putra Rin: Sun/Moon/Mars in 5th".
        putra_triggers = ["Sun", "Moon", "Mars"]
        has_putra = False
        for p in putra_triggers:
            if planets_in_houses.get(p) == 5:
                has_putra = True
                break
        if has_putra:
            debts.append(
                {
                    "debt": "Putra Rin",
                    "description": "Son's Debt",
                    "remedy": LAL_KITAB_DEBT_REMEDIES["Putra Rin"],
                }
            )

        # 6. Swa Rin (Self Debt)
        # Indicator: Sun.
        # Trigger: Venus, Saturn, Rahu, or Ketu in 5th House.
        # (Enemies of Sun in 5th - actually 5th is Sun's natural house).
        swa_triggers = ["Venus", "Saturn", "Rahu", "Ketu"]
        has_swa = False
        for p in swa_triggers:
            if planets_in_houses.get(p) == 5:
                has_swa = True
                break
        if has_swa:
            debts.append(
                {
                    "debt": "Swa Rin",
                    "description": "Self Debt",
                    "remedy": LAL_KITAB_DEBT_REMEDIES["Swa Rin"],
                }
            )

        # 7. Daiva Rin (Divine Debt)
        # Indicator: Rahu? No, Jup?
        # Trigger: Moon or Mars in 6th House.
        daiva_triggers = ["Moon", "Mars"]
        has_daiva = False
        for p in daiva_triggers:
            if planets_in_houses.get(p) == 6:
                has_daiva = True
                break
        if has_daiva:
            debts.append(
                {
                    "debt": "Daiva Rin",
                    "description": "Divine Debt",
                    "remedy": LAL_KITAB_DEBT_REMEDIES["Daiva Rin"],
                }
            )

        # 8. Nirdayata Rin (Cruelty Debt)
        # Indicator: Saturn.
        # Trigger: Sun, Moon, or Mars in 10th or 11th House.
        # (Enemies of Sat in Sat's houses).
        nir_houses = [10, 11]
        nir_triggers = ["Sun", "Moon", "Mars"]
        has_nir = False
        for p in nir_triggers:
            if planets_in_houses.get(p) in nir_houses:
                has_nir = True
                break
        if has_nir:
            debts.append(
                {
                    "debt": "Nirdayata Rin",
                    "description": "Cruelty Debt",
                    "remedy": LAL_KITAB_DEBT_REMEDIES["Nirdayata Rin"],
                }
            )

        # 9. Ajanma Rin (Unborn Debt)
        # Trigger: Sun or Venus afflicting 12th?
        # Research Spec: "12th House Occupied by enemies of Sun/Venus."
        # Sun Enemies: Venus, Saturn, Rahu, Ketu.
        # Venus Enemies: Sun, Moon.
        # Simplified: Sun, Moon, Venus, Saturn, Rahu, Ketu in 12th?
        # Specific: Sun/Venus enemies in 12 implies specific planets.
        # Common Def: Sun or Moon in 12th causes Ajanma Rin?
        # Let's use: Sun, Moon, Rahu in 12th.
        ajanma_triggers = ["Sun", "Moon", "Rahu"]
        has_ajanma = False
        for p in ajanma_triggers:
            if planets_in_houses.get(p) == 12:
                has_ajanma = True
                break
        if has_ajanma:
            debts.append(
                {
                    "debt": "Ajanma Rin",
                    "description": "Unborn Debt",
                    "remedy": LAL_KITAB_DEBT_REMEDIES["Ajanma Rin"],
                }
            )

        return debts
