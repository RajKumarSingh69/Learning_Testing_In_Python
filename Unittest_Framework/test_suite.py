
import unittest


class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(10 + 20, 30)

    def test_subtraction(self):
        self.assertEqual(20 - 10, 10)

    def test_multiplication(self):
        self.assertEqual(5 * 5, 25)


class TestConfidence(unittest.TestCase):

    def test_valid_confidence(self):
        confidence = 0.85
        self.assertGreaterEqual(confidence, 0)
        self.assertLessEqual(confidence, 1)

    def test_invalid_confidence(self):
        confidence = 1.5
        self.assertFalse(0 <= confidence <= 1)


if __name__ == "__main__":

    # Creating a test suite
    suite = unittest.TestSuite()

    # Adding selected test methods
    suite.addTest(TestCalculator("test_addition"))
    suite.addTest(TestCalculator("test_multiplication"))
    suite.addTest(TestConfidence("test_valid_confidence"))

    # Creating a test runner
    runner = unittest.TextTestRunner(verbosity=2)

    # Execute the suite
    runner.run(suite)
