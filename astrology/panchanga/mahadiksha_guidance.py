from typing import Any


class MahadikshaGuidance:
    @staticmethod
    def rules() -> dict[str, Any]:
        return {
            "type": "ritual_guidance",
            "calendar_event": False,
            "guidance_key": "mahadiksha",
            "prohibitions": [
                "guru_asta",
                "shukra_asta",
                "adhika_masa",
                "varsha_ritu",
            ],
            "exceptions": [
                "eclipse_exception_for_eclipse_related_diksha",
            ],
            "notes": [
                "This is initiation guidance and is intentionally not emitted as a festival or vrat date.",
                "Use this alongside graha asta, masa, ritu, and eclipse context when a Mahadiksha election is requested.",
            ],
        }

    @staticmethod
    def evaluate(context: dict[str, bool]) -> dict[str, Any]:
        rules = MahadikshaGuidance.rules()
        blocking = []
        for key in rules["prohibitions"]:
            if context.get(key, False):
                blocking.append(key)

        has_eclipse_exception = context.get(
            "eclipse_exception_for_eclipse_related_diksha", False
        )
        if has_eclipse_exception:
            blocking = [
                key for key in blocking if key != "guru_asta" and key != "shukra_asta"
            ]

        res = dict(rules)
        res.update(
            {
                "eligible": len(blocking) == 0,
                "blocking_conditions": blocking,
                "exception_applied": has_eclipse_exception,
            }
        )
        return res
