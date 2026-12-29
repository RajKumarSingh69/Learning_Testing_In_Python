def is_valid_confidence(score):

    if not isinstance(score, (int, float)):
        return False

    if isinstance(score, bool):
        return False

    return 0 <= score <= 1


def get_confidence_category(score):

    if not is_valid_confidence(score):
        return "Invalid"

    if score >= 0.8:
        return "High"

    elif score >= 0.5:
        return "Medium"

    return "Low"
