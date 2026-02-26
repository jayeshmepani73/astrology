from typing import Dict, Any
from astrology.constants import IDEAL_PROPORTIONS



# The 7 Golden Principles of Samudrika evaluation factors
# (Simplified computational model based on classical texts)
def evaluate_samudrika_traits(
    physical_measurements: Dict[str, float], traits: Dict[str, str]
) -> Dict[str, Any]:
    """
    Evaluates physical measurements and traits against classical Samudrika Shastra ideals.

    Args:
        physical_measurements (dict): A dictionary mapping body part names to their measured
                                      lengths in "Angulas" (finger widths).
                                      Example: {"face_length_angulas": 12.5, "nose_length_angulas": 3.8}
        traits (dict): Descriptive qualitative features (e.g., {"gait": "elephant-like", "complexion": "golden"})
    """

    eval_results = []
    harmony_score = 0.0
    total_checks = 0

    # 1. Measurement Analysis (Unmana / Dimension)
    for part, ideal_val in IDEAL_PROPORTIONS.items():
        if part in physical_measurements:
            total_checks += 1
            actual_val = physical_measurements[part]
            variance = abs(actual_val - ideal_val) / ideal_val

            if variance <= 0.05:  # Within 5% of ideal
                harmony_score += 1.0
                eval_results.append(
                    f"{part.replace('_', ' ').title()} is perfectly proportioned ({actual_val} Angulas). Indicates balanced karma in this area."
                )
            elif actual_val > ideal_val:
                harmony_score += 0.5  # Long is often better than short, but unbalanced
                eval_results.append(
                    f"{part.replace('_', ' ').title()} is elongated ({actual_val} vs {ideal_val} ideal). Suggests over-development or excess energy in related traits."
                )
            else:
                eval_results.append(
                    f"{part.replace('_', ' ').title()} is diminished ({actual_val} vs {ideal_val} ideal). Suggests restriction or challenges in related life areas."
                )

    # Calculate symmetry ratio (Face length should roughly equal 3x Nose length)
    if (
        "face_length_angulas" in physical_measurements
        and "nose_length_angulas" in physical_measurements
    ):
        total_checks += 1
        face = float(physical_measurements["face_length_angulas"])
        nose = float(physical_measurements["nose_length_angulas"])
        precision_variance = round(abs(face - (nose * 3.0)), 9)

        if precision_variance <= 0.5:
            harmony_score += 1.5
            eval_results.append(
                f"High structural symmetry (Tri-bhaga precision var: {precision_variance:.9f}). Indicates a life of stability and righteous conduct (Dharma)."
            )
        else:
            eval_results.append(
                f"Asymmetrical Tri-bhaga structure (var: {precision_variance:.9f}). Indicates periods of instability or non-traditional life path."
            )

    score_percentage = (
        round((harmony_score / total_checks * 100.0), 9) if total_checks > 0 else 0.0
    )

    # 2. Qualitative Trait Analysis (Gati, Varna, Swara)
    qualitative_results = []
    gait = traits.get("gait", "").lower()
    if gait in ["elephant", "lion", "bull", "swan"]:
        qualitative_results.append(
            f"Gait ({gait.title()}): Highly auspicious. Indicates royalty, leadership, and steady progress."
        )
    elif gait in ["fast", "erratic", "shuffling"]:
        qualitative_results.append(
            f"Gait ({gait.title()}): Inauspicious. Indicates anxiety, instability, or poverty."
        )

    complexion = traits.get("complexion", "").lower()
    if "golden" in complexion or "glowing" in complexion or "clear" in complexion:
        qualitative_results.append(
            f"Varna/Kanti ({complexion.title()}): Auspicious glow (Prabha). Indicates good health, sattvic nature, and fortune."
        )
    elif "dull" in complexion or "pale" in complexion:
        qualitative_results.append(
            f"Varna/Kanti ({complexion.title()}): Lacks luster (Nishprabha). May indicate hidden sorrow or poor health."
        )

    voice = traits.get("voice", "").lower()
    if voice in ["deep", "resonant", "cloud-like", "clear"]:
        qualitative_results.append(
            f"Swara ({voice.title()}): Auspicious voice. Commands respect and indicates intellectual depth."
        )
    elif voice in ["broken", "harsh", "shrill"]:
        qualitative_results.append(
            f"Swara ({voice.title()}): Discordant voice. Suggests harsh speech or internal conflict."
        )

    # Astrological Correlation (Mukhapriti -> Graha)
    # E.g., prominent forehead = Jupiter/Sun, sharp eyes = Mars/Sun
    graha_hints = []
    if physical_measurements.get("forehead_height_angulas", 0) > 4.5:
        graha_hints.append(
            "Prominent Forehead suggests strong Jupiter (Brihaspati) influence."
        )
    if physical_measurements.get("nose_length_angulas", 0) > 4.5:
        graha_hints.append(
            "Extended Nose profile suggests strong Sun (Surya) or Mars (Mangala) influence."
        )
    if "large" in traits.get("eyes", "").lower():
        graha_hints.append(
            "Large, expressive eyes suggest strong Moon (Chandra) or Venus (Shukra) influence."
        )

    return {
        "paradigm": "Embodied Timeless Anchor (Paradigm 9)",
        "harmony_percentage": round(score_percentage, 2),
        "dimensional_analysis": eval_results,
        "qualitative_analysis": qualitative_results,
        "astrological_correlations": graha_hints,
        "overall_verdict": (
            "Highly Auspicious (Raja Yoga)"
            if score_percentage >= 80
            else (
                "Balanced (Madhyama)" if score_percentage >= 50 else "Challenged (Alpa)"
            )
        ),
    }
