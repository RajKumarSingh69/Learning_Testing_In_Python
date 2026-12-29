from confidence import (
    is_valid_confidence,
    get_confidence_category
)


def test_valid_confidence():

    assert is_valid_confidence(0.85)


def test_invalid_confidence():

    assert not is_valid_confidence(1.5)


def test_negative_confidence():

    assert not is_valid_confidence(-0.2)


def test_boolean_confidence():

    assert not is_valid_confidence(True)


def test_high_confidence_category():

    assert get_confidence_category(0.9) == "High"


def test_medium_confidence_category():

    assert get_confidence_category(0.6) == "Medium"


def test_low_confidence_category():

    assert get_confidence_category(0.3) == "Low"


def test_invalid_confidence_category():

    assert get_confidence_category(1.5) == "Invalid"
