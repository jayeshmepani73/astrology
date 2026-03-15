with open('astrology/relationship/marriage_prediction.py', 'r') as f:
    content = f.read()

# Make sure `check_arudha_lagna_transit` or any other complex logic is well formed.
# Right now, `MarriagePredictionEngine` looks robust but I will make it perfect.

# Add the final touch: checking the 8th house for secret marriages and the 12th house for bed pleasures.
new_karma = """    def _analyze_past_life_karma(self) -> Dict[str, Any]:
        \"\"\"
        Analyzes Nadi rules regarding past life relationship karma.
        Specifically looking at Venus, Rahu, Ketu, Saturn, 8th and 12th houses.
        \"\"\"
        karma = {}
        
        # 1. Bhrigu Nandi Nadi: Planets Behind Venus
        if "Venus" in self.planets:
            ven_deg = self.planets["Venus"] % 30
            ven_sign = get_sign(self.planets["Venus"])
            
            planets_behind_venus = []
            for p in PLANETS_LIST:
                if p != "Venus" and p in self.planets:
                    p_sign = get_sign(self.planets[p])
                    p_deg = self.planets[p] % 30
                    
                    # Same sign, lower degree
                    if p_sign == ven_sign and p_deg < ven_deg:
                        planets_behind_venus.append(p)
                    # Previous sign (allow wrap around)
                    elif p_sign == (ven_sign - 1) % 12:
                        planets_behind_venus.append(p)

            karma_notes = []
            for p in planets_behind_venus:
                if p == "Rahu": karma_notes.append("Rahu behind Venus: Partner's past affair or cheating pattern carrying over.")
                elif p == "Moon": karma_notes.append("Moon behind Venus: Unhappy married life due to past emotional karma.")
                elif p == "Jupiter": karma_notes.append("Jupiter behind Venus: Past life wisdom positively affecting the relationship.")
                elif p == "Saturn": karma_notes.append("Saturn behind Venus: Severe karmic debt causing delayed marriage.")
                elif p == "Ketu": karma_notes.append("Ketu behind Venus: Spiritual past-life connection, potential for detachment.")
            
            karma["Bhrigu_Nandi_Nadi_Venus_Karma"] = karma_notes if karma_notes else ["No immediate planets found behind Venus indicating severe unresolved past love karma."]

        # 2. 12th House from 7th (6th House) - Past Relationship Debts
        sixth_sign = (self.asc_sign + 5) % 12
        occupants_6 = self.get_planet_in_house(1, 6)
        karma["Past_Relationship_Debts_6H"] = {
            "Sign": ZODIAC_SIGNS[sixth_sign],
            "Occupants": occupants_6,
            "Meaning": "The 6th house (12th from 7th) represents the 'loss' of past partnerships and the debts (Rinanubandha) brought into this life. Malefics here indicate turbulent past-life endings."
        }

        # 3. 8th House - Hidden Karma
        occupants_8 = self.get_planet_in_house(1, 8)
        if occupants_8:
            karma["Hidden_Trauma_8H"] = f"Planets in 8H ({', '.join(occupants_8)}) indicate past life secrets, sudden events, or deeply transformative relationship karma."

        # 4. 12th House - Bed Pleasures & Foreign Connections
        occupants_12 = self.get_planet_in_house(1, 12)
        if occupants_12:
            karma["Shayana_Sukha_12H"] = f"Planets in 12H ({', '.join(occupants_12)}) indicate karmic isolation, foreign settlement after marriage, or unique private/bed pleasures (Shayana Sukha)."

        # 5. Nadi Conjunctions
        conjunctions = []
        if "Venus" in self.planets and "Rahu" in self.planets and is_conjunct("Venus", "Rahu", self.planets, orb_deg=10):
            conjunctions.append("Venus-Rahu Conjunction: Unconventional relationships, affairs, or inter-caste marriages.")
        if "Venus" in self.planets and "Saturn" in self.planets and is_conjunct("Venus", "Saturn", self.planets, orb_deg=10):
            conjunctions.append("Venus-Saturn Conjunction: Cold marriage, relationships based on heavy duty or past debts rather than passion.")
        if "Moon" in self.planets and "Saturn" in self.planets and is_conjunct("Moon", "Saturn", self.planets, orb_deg=10):
            conjunctions.append("Punarphoo Yoga (Moon-Saturn): Melancholy, emotional isolation, significant delays in marriage manifestation.")
            
        karma["Significant_Nadi_Yogas"] = conjunctions if conjunctions else ["No major Nadi karmic doshas found between primary relationship significators."]

        return karma"""

old_karma = """    def _analyze_past_life_karma(self) -> Dict[str, Any]:
        \"\"\"
        Analyzes Nadi rules regarding past life relationship karma.
        Specifically looking at Venus, Rahu, Ketu, Saturn, 8th and 12th houses.
        \"\"\"
        karma = {}
        
        # 1. Bhrigu Nandi Nadi: Planets Behind Venus
        if "Venus" in self.planets:
            ven_deg = self.planets["Venus"] % 30
            ven_sign = get_sign(self.planets["Venus"])
            
            planets_behind_venus = []
            for p in PLANETS_LIST:
                if p != "Venus" and p in self.planets:
                    p_sign = get_sign(self.planets[p])
                    p_deg = self.planets[p] % 30
                    
                    # Same sign, lower degree
                    if p_sign == ven_sign and p_deg < ven_deg:
                        planets_behind_venus.append(p)
                    # Previous sign (allow wrap around)
                    elif p_sign == (ven_sign - 1) % 12:
                        planets_behind_venus.append(p)

            karma_notes = []
            for p in planets_behind_venus:
                if p == "Rahu": karma_notes.append("Rahu behind Venus: Partner's past affair or cheating pattern carrying over.")
                elif p == "Moon": karma_notes.append("Moon behind Venus: Unhappy married life due to past emotional karma.")
                elif p == "Jupiter": karma_notes.append("Jupiter behind Venus: Past life wisdom positively affecting the relationship.")
                elif p == "Saturn": karma_notes.append("Saturn behind Venus: Severe karmic debt causing delayed marriage.")
                elif p == "Ketu": karma_notes.append("Ketu behind Venus: Spiritual past-life connection, potential for detachment.")
            
            karma["Bhrigu_Nandi_Nadi_Venus_Karma"] = karma_notes if karma_notes else ["No immediate planets found behind Venus indicating severe unresolved past love karma."]

        # 2. 12th House from 7th (6th House) - Past Relationship Debts
        sixth_sign = (self.asc_sign + 5) % 12
        occupants_6 = self.get_planet_in_house(1, 6)
        karma["Past_Relationship_Debts_6H"] = {
            "Sign": ZODIAC_SIGNS[sixth_sign],
            "Occupants": occupants_6,
            "Meaning": "The 6th house (12th from 7th) represents the 'loss' of past partnerships and the debts (Rinanubandha) brought into this life. Malefics here indicate turbulent past-life endings."
        }

        # 3. 8th House - Hidden Karma
        occupants_8 = self.get_planet_in_house(1, 8)
        if occupants_8:
            karma["Hidden_Trauma_8H"] = f"Planets in 8H ({', '.join(occupants_8)}) indicate past life secrets, sudden events, or deeply transformative relationship karma."

        # 4. Nadi Conjunctions
        conjunctions = []
        if "Venus" in self.planets and "Rahu" in self.planets and is_conjunct("Venus", "Rahu", self.planets, orb_deg=10):
            conjunctions.append("Venus-Rahu Conjunction: Unconventional relationships, affairs, or inter-caste marriages.")
        if "Venus" in self.planets and "Saturn" in self.planets and is_conjunct("Venus", "Saturn", self.planets, orb_deg=10):
            conjunctions.append("Venus-Saturn Conjunction: Cold marriage, relationships based on heavy duty or past debts rather than passion.")
        if "Moon" in self.planets and "Saturn" in self.planets and is_conjunct("Moon", "Saturn", self.planets, orb_deg=10):
            conjunctions.append("Punarphoo Yoga (Moon-Saturn): Melancholy, emotional isolation, significant delays in marriage manifestation.")
            
        karma["Significant_Nadi_Yogas"] = conjunctions if conjunctions else ["No major Nadi karmic doshas found between primary relationship significators."]

        return karma"""

if old_karma in content:
    content = content.replace(old_karma, new_karma)
    with open('astrology/relationship/marriage_prediction.py', 'w') as f:
        f.write(content)
    print("Fixed 12th house logic in engine.")
