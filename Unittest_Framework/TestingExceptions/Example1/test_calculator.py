import unittest
from calculator import divide

class TestCalculator(unittest.TestCase):

    def test_division_by_zero(self):
        self.assertRaises(ZeroDivisionError,divide,10,0)
        # here if the function does not raise the expected exception , the test fails.


if __name__ =="__main__":
    unittest.main()