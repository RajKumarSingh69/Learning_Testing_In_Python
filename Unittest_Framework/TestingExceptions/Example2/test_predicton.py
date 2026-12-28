import unittest
from prediction import predict_price


class TestPrediction(unittest.TestCase):

    def test_valid_prediction(self):
        result = predict_price(1000)

        self.assertEqual(result, 2000000)

    def test_string_input(self):
        with self.assertRaises(TypeError):
            predict_price("1000")

    def test_negative_area(self):
        with self.assertRaises(ValueError):
            predict_price(-1000)

    def test_zero_area(self):
        with self.assertRaises(ValueError):
            predict_price(0)


if __name__ == "__main__":
    unittest.main()