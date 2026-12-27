import unittest
from calculator import add, substract, multiply

class TestCalculator(unittest.TestCase):

    def test_addition(slef):
        result=add(10,20)
        slef.assertEqual(result,30)

    def test_substraction(self):
        result=substract(20,10)
        self.assertEqual(result,10)

    def test_multiplication(self):
        result=multiply(5,4)
        self.assertEqual(result,20)

if __name__ == "__main__":
    unittest.main()