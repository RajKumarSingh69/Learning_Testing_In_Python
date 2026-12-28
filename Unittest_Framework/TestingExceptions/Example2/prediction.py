def predict_price(area):

    if not isinstance(area, (int, float)):
        raise TypeError("Area must be a number")

    if area <= 0:
        raise ValueError("Area must be positive")

    return area * 2000