from typing import Any


class ShraddhaKalaCalculator:
    """Classical daylight windows used by pitru rites.

    Daylight is divided into fifteen equal muhurtas. The eighth is Kutapa,
    the ninth Rauhina, and the usual fivefold-day Aparahna is muhurtas 10-12.
    The five-muhurta shraddha span is therefore Kutapa through the end of
    Aparahna (muhurtas 8-12).
    """

    def kutapa(self, details: dict[str, Any]) -> dict[str, float]:
        sunrise, _, day_muhurta = self._day_parts(details)
        return {
            "start_jd": sunrise + (7.0 * day_muhurta),
            "end_jd": sunrise + (8.0 * day_muhurta),
        }

    def rauhina(self, details: dict[str, Any]) -> dict[str, float]:
        sunrise, _, day_muhurta = self._day_parts(details)
        return {
            "start_jd": sunrise + (8.0 * day_muhurta),
            "end_jd": sunrise + (9.0 * day_muhurta),
        }

    def aparahna(self, details: dict[str, Any]) -> dict[str, float]:
        """Fivefold-day Aparahna = muhurtas 10-12."""
        sunrise, _, day_muhurta = self._day_parts(details)
        return {
            "start_jd": sunrise + (9.0 * day_muhurta),
            "end_jd": sunrise + (12.0 * day_muhurta),
        }

    def shraddha_muhurta_panchaka(self, details: dict[str, Any]) -> dict[str, float]:
        """Kutapa through end of Aparahna = muhurtas 8-12."""
        sunrise, _, day_muhurta = self._day_parts(details)
        return {
            "start_jd": sunrise + (7.0 * day_muhurta),
            "end_jd": sunrise + (12.0 * day_muhurta),
        }

    def _day_parts(self, details: dict[str, Any]) -> tuple[float, float, float]:
        ctx = details.get("Resolution_Context") or {}
        sunrise = ctx.get("sunrise_jd")
        sunset = ctx.get("sunset_jd")
        try:
            sunrise_f = float(sunrise)
            sunset_f = float(sunset)
        except (TypeError, ValueError) as exc:
            raise ValueError(
                "Shraddha kala requires valid sunrise_jd and sunset_jd."
            ) from exc
        if sunset_f <= sunrise_f:
            raise ValueError("Shraddha kala requires valid sunrise_jd and sunset_jd.")
        return sunrise_f, sunset_f, (sunset_f - sunrise_f) / 15.0
