def validate_confidence(score):

    if not isinstance(score, (int, float)):
        raise TypeError("Confidence must be numeric")

    if score < 0 or score > 1:
        raise ValueError("Confidence must be between 0 and 1")

    return True