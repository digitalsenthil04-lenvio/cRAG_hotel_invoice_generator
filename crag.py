# crag.py

REQUIRED_FIELDS = [
    "Booking ID",
    "Guest",
    "Room charge",
    "Restaurant",
    "Advance"
]


def evaluate_scores(context: str):
    """
    Simple rule-based scoring.
    Later we can replace with LLM judge.
    """
    found = sum(1 for field in REQUIRED_FIELDS if field in context)
    score = found / len(REQUIRED_FIELDS)

    relevance = score
    completeness = score
    accuracy = score
    specificity = score

    return relevance, completeness, accuracy, specificity


def overall_quality(avg_score):
    if avg_score >= 0.85:
        return "Excellent"
    elif avg_score >= 0.65:
        return "Good"
    elif avg_score >= 0.4:
        return "Fair"
    else:
        return "Poor"


def correction_decision(quality):
    if quality in ["Poor", "Fair"]:
        return {
            "action": "Retrieve_again",
            "refined_query": "Complete charges, POS, taxes and payments for booking",
            "reason": "Some mandatory invoice components are missing."
        }
    else:
        confidence = "High" if quality == "Excellent" else "Medium"
        return {
            "action": "PROCEED_WITH_ANSWER",
            "confidence": confidence
        }


def run_crag(context):
    relevance, completeness, accuracy, specificity = evaluate_scores(context)

    avg = (relevance + completeness + accuracy + specificity) / 4
    quality = overall_quality(avg)

    decision = correction_decision(quality)

    return {
        "relevance": relevance,
        "completeness": completeness,
        "accuracy": accuracy,
        "specificity": specificity,
        "quality": quality,
        "decision": decision
    }
