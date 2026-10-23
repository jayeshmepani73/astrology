from astrology.constants import TAJIKA_ASPECTS, TAJIKA_DEEPTAMSHA, TAJIKA_SPEED_ORDER


class TajikaYogaEngine:
    """
    Implementation of the 16 Tajika Yogas (Varshphal).

    Yogas Covered:
    1. Ithasala (Muthashila)
    2. Easarpha (Musaripha)
    3. Nakta
    4. Yamaya
    5. Manau (Manahoo)
    6. Kamboola
    7. Gairi-Kamboola
    8. Khallasara
    9. Rudda
    10. Duhphali Kutth
    11. Dutthota Davira
    12. Tambira
    13. Kutta
    14. Durapha
    15. Ikkavala
    16. Induvara
    """

    def __init__(self):
        # Speed mapping for easy comparison (0 is fastest)
        self.planet_speed_index = {p: i for i, p in enumerate(TAJIKA_SPEED_ORDER)}

    def _normalize(self, v: float) -> float:
        return v % 360.0

    def _get_sign(self, lon: float) -> int:
        return int(lon / 30.0)

    def _get_sign_deg(self, lon: float) -> float:
        return lon % 30.0

    def get_planet_speed_rank(self, planet_name: str) -> int:
        """Returns smaller int for faster planet."""
        return self.planet_speed_index.get(planet_name, 99)

    def is_faster(self, p1: str, p2: str) -> bool:
        """Returns True if p1 is faster than p2."""
        return self.get_planet_speed_rank(p1) < self.get_planet_speed_rank(p2)

    def get_mean_deeptamsha(self, p1: str, p2: str) -> float:
        orb1 = TAJIKA_DEEPTAMSHA.get(p1, 0.0)
        orb2 = TAJIKA_DEEPTAMSHA.get(p2, 0.0)
        return (orb1 + orb2) / 2.0

    def get_tajika_aspect(self, sign1: int, sign2: int) -> str | None:
        """
        Determines Tajika aspect between two signs.
        Returns 'Friendly', 'Hostile', 'Neutral' or None.
        Count is inclusive (1-based).
        """
        if sign1 == sign2:
            return "Conjunction"

        # Count from sign1 to sign2
        count = ((sign2 - sign1) % 12) + 1

        # Friendly: 3, 5, 9, 11
        if count in TAJIKA_ASPECTS["Friendly"]:
            return "Friendly"
        # Hostile: 1 (Self is conj), 4, 7, 10
        if count in TAJIKA_ASPECTS["Hostile"]:
            if count == 1:
                return "Conjunction"
            return "Hostile"
        # Neutral: 2, 6, 8, 12
        if count in TAJIKA_ASPECTS["Neutral"]:
            return "Neutral"

        return None

    def check_ithasala(self, p_fast: str, p_slow: str, ctx: dict) -> bool:
        """
        Ithasala (Muthashila) Yoga:
        1. Planets must strictly be in Mutual Aspect (Friendly/Hostile/Conjunction).
           - Note: Some texts say Neutral doesn't form effective Ithasala, but standard is Aspect.
           - We will require Aspect (Friendly/Hostile/Conj).
        2. Fast planet must be behind Slow planet in degrees (Applying).
        3. Difference must be within Mean Deeptamsha.
        """
        # Ensure order
        if not self.is_faster(p_fast, p_slow):
            # Swap if passed incorrectly, or fail
            if self.is_faster(p_slow, p_fast):
                p_fast, p_slow = p_slow, p_fast
            else:
                return False  # Same speed?

        lon_f = ctx["planets"][p_fast]
        lon_s = ctx["planets"][p_slow]

        sign_f = self._get_sign(lon_f)
        sign_s = self._get_sign(lon_s)

        deg_f = self._get_sign_deg(lon_f)
        deg_s = self._get_sign_deg(lon_s)

        # 1. Aspect Check
        aspect = self.get_tajika_aspect(sign_f, sign_s)
        if not aspect or aspect == "Neutral":
            # Some schools allow Ithasala on 2/12? No, standard is Aspect.
            return False

        # 2. Applying Check (Fast < Slow)
        if deg_f >= deg_s:
            return False  # Separating

        # 3. Orb Check
        diff = deg_s - deg_f
        mean_orb = self.get_mean_deeptamsha(p_fast, p_slow)

        if diff <= mean_orb:
            return True

        return False

    def check_easarpha(self, p_fast: str, p_slow: str, ctx: dict) -> bool:
        """
        Easarpha (Musaripha):
        Separating Aspect. Fast planet has passed the Slow planet.
        Within Orb limit usually (up to 1 degree separation often cited, or just Separating within Orb).
        """
        # Ensure order
        if not self.is_faster(p_fast, p_slow):
            if self.is_faster(p_slow, p_fast):
                p_fast, p_slow = p_slow, p_fast
            else:
                return False

        lon_f = ctx["planets"][p_fast]
        lon_s = ctx["planets"][p_slow]

        sign_f = self._get_sign(lon_f)
        sign_s = self._get_sign(lon_s)

        deg_f = self._get_sign_deg(lon_f)
        deg_s = self._get_sign_deg(lon_s)

        aspect = self.get_tajika_aspect(sign_f, sign_s)
        if not aspect:
            return False

        # Separating: Fast > Slow
        if deg_f > deg_s:
            # Check if within reasonable orb to be properly "Easarpha" (Separation just happened)
            # Usually up to 1-2 degrees is cited as impactful Easarpha
            diff = deg_f - deg_s
            mean_orb = self.get_mean_deeptamsha(p_fast, p_slow)
            if diff <= mean_orb:
                return True

        return False

    def check_nakta(self, p_lagna: str, p_karya: str, ctx: dict) -> str | None:
        """
        Nakta Yoga:
        1. No Ithasala between Lagnesh and Karyesh.
        2. A faster planet (usually Moon/Mercury) is between them.
        3. Fast Planet has Ithasala with BOTH.
        Returns name of helping planet or None.
        """
        # Sort P1, P2 by speed just to handle Ithasala check generically
        # But Nakta logic: Access P1 and P2 via P_Fast

        all_planets = [p for p in TAJIKA_SPEED_ORDER if p != p_lagna and p != p_karya]

        # Check direct Ithasala first - if exists, Nakta is redundant?
        # Nakta specifically forms when Direct is ABSENT.
        if self.check_ithasala(p_lagna, p_karya, ctx) or self.check_ithasala(
            p_karya, p_lagna, ctx
        ):
            return None

        for helper in all_planets:
            # Helper must be faster than BOTH?
            # Or just faster than the one it's transferring from?
            # Definition: "A planet faster than both is in between."
            if not (
                self.is_faster(helper, p_lagna) and self.is_faster(helper, p_karya)
            ):
                continue

            # Must form Ithasala with both
            ith_1 = self.check_ithasala(helper, p_lagna, ctx)
            ith_2 = self.check_ithasala(helper, p_karya, ctx)

            if ith_1 and ith_2:
                return helper

        return None

    def check_yamaya(self, p_lagna: str, p_karya: str, ctx: dict) -> str | None:
        """
        Yamaya Yoga:
        1. No Ithasala between Lagnesh and Karyesh.
        2. A SLOWER planet is involved.
        3. Lagnesh and Karyesh both have Ithasala with the SLOWER planet.
        """
        # Direct check
        if self.check_ithasala(p_lagna, p_karya, ctx) or self.check_ithasala(
            p_karya, p_lagna, ctx
        ):
            return None

        all_planets = [p for p in TAJIKA_SPEED_ORDER if p != p_lagna and p != p_karya]

        for helper in all_planets:
            # Helper must be SLOWER than both
            if not (
                self.is_faster(p_lagna, helper) and self.is_faster(p_karya, helper)
            ):
                continue

            # Both P1 and P2 apply to Helper
            ith_1 = self.check_ithasala(p_lagna, helper, ctx)
            ith_2 = self.check_ithasala(p_karya, helper, ctx)

            if ith_1 and ith_2:
                return helper

        return None

    def check_manau(self, p_lagna: str, p_karya: str, ctx: dict) -> bool:
        """
        Manau (Manahoo) Yoga:
        1. Ithasala exists between P1 and P2.
        2. Malefic (Mars/Saturn) is in conjunct or aspect with the FASTER planet.
        3. Malefic is within Deeptamsha of Fast planet.
        4. Effectively "confiscates" the light.
        """
        # 1. Establish who is Fast/Slow
        p_fast, p_slow = (
            (p_lagna, p_karya)
            if self.is_faster(p_lagna, p_karya)
            else (p_karya, p_lagna)
        )

        if not self.check_ithasala(p_fast, p_slow, ctx):
            return False

        # Check malefics
        malefics = ["Mars", "Saturn"]
        # In strict Tajika, sometimes Rahu/Ketu/Sun considered? Usually Mars/Saturn.

        for mal in malefics:
            if mal == p_fast or mal == p_slow:
                continue

            # Check aspect to Fast
            sign_f = self._get_sign(ctx["planets"][p_fast])
            sign_m = self._get_sign(ctx["planets"][mal])

            aspect = self.get_tajika_aspect(
                sign_m, sign_f
            )  # Aspect from Malefic to Fast

            # Manau usually requires Hostile aspect or Conjunction?
            # "Aspecting and confiscating". Even Friendly aspect can seize.
            # But usually it means "Affliction".
            if aspect:
                # Check Orb. Malefic must be applying or tight orb?
                # If Malefic is within Orb of Fast Planet.
                deg_f = self._get_sign_deg(ctx["planets"][p_fast])
                deg_m = self._get_sign_deg(ctx["planets"][mal])

                diff = abs(deg_f - deg_m)
                mean_orb = self.get_mean_deeptamsha(p_fast, mal)

                if diff <= mean_orb:
                    return True

        return False

    def check_kamboola(self, p_lagna: str, p_karya: str, ctx: dict) -> bool:
        """
        Kamboola Yoga:
        1. Itoasala exists between P1 and P2.
        2. Moon is also in Ithasala with one or both.
        3. Strengthens the yoga.
        (If Moon is one of the planets, it is self-Kamboola/Powerful).
        """
        if not self.check_ithasala(p_lagna, p_karya, ctx) and not self.check_ithasala(
            p_karya, p_lagna, ctx
        ):
            return False

        if "Moon" in [p_lagna, p_karya]:
            return True

        # Check Moon connection
        ith_1 = self.check_ithasala("Moon", p_lagna, ctx)
        ith_2 = self.check_ithasala("Moon", p_karya, ctx)

        return ith_1 or ith_2

    def check_gairi_kamboola(self, p_lagna: str, p_karya: str, ctx: dict) -> bool:
        """
        Gairi-Kamboola:
        Moon is at the very end of sign (29+ deg) or weak,
        but connects with a strong planet in the NEXT sign.
        Or: Moon transfers light when it is about to leave sign.
        Implementation: Moon > 29 deg AND applying to Strong Planet in next sign.
        """
        moon_lon = ctx["planets"].get("Moon")
        if moon_lon is None:
            return False

        deg = self._get_sign_deg(moon_lon)
        if deg < 29.0:
            return False

        # Check if Moon will form Ithasala immediately upon entering next sign
        # For now, simplistic check: Is Moon 29+? And are p_lagna/p_karya involved?
        if "Moon" in [p_lagna, p_karya]:
            return True  # Broad simplification for now

        return False

    def check_khallasara(self, dx: dict = None) -> bool:
        """
        Khallasara Yoga:
        Void of Course Moon. Moon has no Ithasala with any planet in the chart.
        Indicates failure.
        """
        # Iterate all planets, check if Moon has Ithasala with any
        ctx = dx if dx else {}  # Flexible signature
        moon = "Moon"
        if moon not in ctx.get("planets", {}):
            return False

        for p in TAJIKA_SPEED_ORDER:
            if p == moon:
                continue
            if self.check_ithasala(moon, p, ctx) or self.check_ithasala(p, moon, ctx):
                return False  # Connected

        return True

    def is_planet_retrograde(self, p: str, ctx: dict) -> bool:
        if "retrograde_list" in ctx:
            return p in ctx["retrograde_list"]
        return False

    def check_rudda(self, p_lagna: str, p_karya: str, ctx: dict) -> bool:
        """
        Rudda Yoga:
        Ithasala exists, but one planet is Retrograde, Combust, or Debilitated.
        Reduces power.
        """
        if not (
            self.check_ithasala(p_lagna, p_karya, ctx)
            or self.check_ithasala(p_karya, p_lagna, ctx)
        ):
            return False

        if self.is_planet_retrograde(p_lagna, ctx) or self.is_planet_retrograde(
            p_karya, ctx
        ):
            return True

        # Combust logic (Needs Sun)
        sun_lon = ctx["planets"].get("Sun")
        if sun_lon is not None:
            for p in [p_lagna, p_karya]:
                if p == "Sun":
                    continue
                plon = ctx["planets"][p]
                diff = abs(plon - sun_lon)
                if diff > 180:
                    diff = 360 - diff
                # Combustion Orb (General 6-10 deg?) Tajika specific?
                if diff < 6.0:
                    return True

        return False

    def check_duhphali_kutth(self, p_lagna: str, p_karya: str, ctx: dict) -> bool:
        """
        Duhphali Kutth:
        Ithasala exists. One planet is Exalted or Own House (Strong).
        Other is Neutral/Weak.
        Partial success.
        """
        if not (
            self.check_ithasala(p_lagna, p_karya, ctx)
            or self.check_ithasala(p_karya, p_lagna, ctx)
        ):
            return False

        # Check Strength (Simplified: Own Sign)
        count_strong = 0
        own_signs = {
            "Sun": [4],
            "Moon": [3],
            "Mars": [0, 7],
            "Mercury": [2, 5],
            "Jupiter": [8, 11],
            "Venus": [1, 6],
            "Saturn": [9, 10],
        }

        for p in [p_lagna, p_karya]:
            lon = ctx["planets"][p]
            sign = self._get_sign(lon)
            if sign in own_signs.get(p, []):
                count_strong += 1

        return count_strong == 1

    def check_dutthota_davira(self, p_lagna: str, p_karya: str, ctx: dict) -> bool:
        """
        Dutthota Davira:
        Ithasala exists, but BOTH planets are Weak (Combust, Debilitated, Enemy Sign).
        Failure/Weakness.
        """
        if not (
            self.check_ithasala(p_lagna, p_karya, ctx)
            or self.check_ithasala(p_karya, p_lagna, ctx)
        ):
            return False

        # Simplistic check: Both must represent weakness.
        # Check Retro as a proxy for 'Affliction/Abnormal' or Combustion
        weak_count = 0
        if self.is_planet_retrograde(p_lagna, ctx):
            weak_count += 1
        if self.is_planet_retrograde(p_karya, ctx):
            weak_count += 1

        return weak_count == 2

    def check_tambira(self, p_lagna: str, p_karya: str, ctx: dict) -> bool:
        """
        Tambira Yoga:
        Fast planet is at end of sign (29+),
        Slow planet is at beginning of sign (0-1).
        Ithasala is imminent. Future success.
        """
        # Identify Fast/Slow
        p_fast, p_slow = (
            (p_lagna, p_karya)
            if self.is_faster(p_lagna, p_karya)
            else (p_karya, p_lagna)
        )

        deg_f = self._get_sign_deg(ctx["planets"][p_fast])
        deg_s = self._get_sign_deg(ctx["planets"][p_slow])

        if deg_f >= 29.0 and deg_s <= 1.0:
            return True
        return False

    def check_kutta(self, p_lagna: str, p_karya: str, ctx: dict) -> bool:
        """
        Kutta Yoga:
        Planets in Kendras/Panaparas (1,4,7,10, 2,5,8,11).
        But NO Aspect between them.
        """
        # 1. No Aspect check handled by caller/wrapper usually, but here:
        aspect = self.get_tajika_aspect(
            self._get_sign(ctx["planets"][p_lagna]),
            self._get_sign(ctx["planets"][p_karya]),
        )
        if aspect and aspect != "Neutral":
            return False

        # 2. Check Houses (Kendra/Panapara)
        # Assuming we need house relative to Lagna or generic?
        # Tajika usually refers to House Placemnet in Varshphal.
        # If 'houses' dict exists in ctx:
        h1 = ctx.get("houses", {}).get(p_lagna)
        h2 = ctx.get("houses", {}).get(p_karya)

        valid_houses = [1, 4, 7, 10, 2, 5, 8, 11]

        if h1 in valid_houses and h2 in valid_houses:
            return True
        return False

    def check_durapha(self, p_lagna: str, p_karya: str, ctx: dict) -> bool:
        """
        Durapha Yoga:
        Ithasala exists.
        But planets involved are Combust or Retrograde OR Weak.
        Similar to Rudda but specifically implies "Weakening" of result.
        Often synonymous with 'Duhphali' or 'Rudda' variants in texts.
        We differentiate: Durapha = Mars/Saturn affliction to Ithasala pair?
        Strict Def: "Ithasala + Malefic Aspect/Junction".
        """
        if not (
            self.check_ithasala(p_lagna, p_karya, ctx)
            or self.check_ithasala(p_karya, p_lagna, ctx)
        ):
            return False

        # Check Malefic Aspect (Mars/Saturn) on the pair
        malefics = ["Mars", "Saturn"]
        for m in malefics:
            if m in [p_lagna, p_karya]:
                continue

            sign_m = self._get_sign(ctx["planets"][m])
            # Check aspect to either L or K
            for p in [p_lagna, p_karya]:
                sign_p = self._get_sign(ctx["planets"][p])
                if self.get_tajika_aspect(sign_m, sign_p):
                    return True

        return False

    def check_ikkavala(self, ctx: dict) -> bool:
        """
        Ikkavala Yoga:
        All planets in Kendras (1,4,7,10) and Panaparas (2,5,8,11).
        (No planet in Apoklima: 3, 6, 9, 12).
        Great strength.
        """
        houses = ctx.get("houses", {})  # {Planet: HouseNum}
        apoklimas = [3, 6, 9, 12]

        for p, h in houses.items():
            if p not in TAJIKA_SPEED_ORDER:
                continue  # Skip nodes?
            if h in apoklimas:
                return False
        return True

    def check_induvara(self, ctx: dict) -> bool:
        """
        Induvara Yoga:
        All planets in Apoklimas (3, 6, 9, 12).
        Disappointment, weakness.
        """
        houses = ctx.get("houses", {})
        apoklimas = [3, 6, 9, 12]

        planet_count = 0
        for p, h in houses.items():
            if p not in TAJIKA_SPEED_ORDER:
                continue
            planet_count += 1
            if h not in apoklimas:
                return False

        return planet_count > 0  # Must have planets

    # --------------------------------------------------------------------------

    def calculate_all_yogas(self, p_lagna: str, p_karya: str, ctx: dict) -> list[str]:
        """
        Calculates all applicable Yogas between two primary significators.
        """
        yogas = []

        # 1. Ithasala Group
        has_ithasala = False
        if self.check_ithasala(p_lagna, p_karya, ctx) or self.check_ithasala(
            p_karya, p_lagna, ctx
        ):
            yogas.append("Ithasala")
            has_ithasala = True

        if self.check_easarpha(p_lagna, p_karya, ctx) or self.check_easarpha(
            p_karya, p_lagna, ctx
        ):
            yogas.append("Easarpha")

        nakta = self.check_nakta(p_lagna, p_karya, ctx)
        if nakta:
            yogas.append(f"Nakta (via {nakta})")

        yamaya = self.check_yamaya(p_lagna, p_karya, ctx)
        if yamaya:
            yogas.append(f"Yamaya (via {yamaya})")

        if has_ithasala:
            if self.check_manau(p_lagna, p_karya, ctx):
                yogas.append("Manau")
            if self.check_kamboola(p_lagna, p_karya, ctx):
                yogas.append("Kamboola")
            if self.check_rudda(p_lagna, p_karya, ctx):
                yogas.append("Rudda")
            if self.check_duhphali_kutth(p_lagna, p_karya, ctx):
                yogas.append("Duhphali Kutth")
            if self.check_dutthota_davira(p_lagna, p_karya, ctx):
                yogas.append("Dutthota Davira")
            if self.check_durapha(p_lagna, p_karya, ctx):
                yogas.append("Durapha")

        # Non-Ithasala dependent
        if self.check_gairi_kamboola(p_lagna, p_karya, ctx):
            yogas.append("Gairi-Kamboola")
        if self.check_tambira(p_lagna, p_karya, ctx):
            yogas.append("Tambira")
        if self.check_kutta(p_lagna, p_karya, ctx):
            yogas.append("Kutta")

        # Global Chart Yogas (Context Check)
        if self.check_khallasara(ctx):
            yogas.append("Khallasara")
        if self.check_ikkavala(ctx):
            yogas.append("Ikkavala")
        if self.check_induvara(ctx):
            yogas.append("Induvara")

        return yogas
