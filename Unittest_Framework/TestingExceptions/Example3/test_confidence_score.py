import unittest
from confidence_score import validate_confidence

class TestConfidenceScore(unittest.TestCase):

    def test_valid_confidence(self):
        confidence=0.85

        self.assertGreaterEqual(confidence,0)
        self.assertLessEqual(confidence,1)

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            validate_confidence("0.85")

    def test_negative_confidence(self):
        with self.assertRaises(ValueError):
            validate_confidence(-0.5)

    def test_excedding_confidence(self):
        with self.assertRaises(ValueError):
            validate_confidence(1.5)

if __name__ == "__main__":
    unittest.main()