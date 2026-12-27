import unittest
from employee import calculate_annual_salary, calculate_salary,is_eligible_for_bonus

class TestEmployee (unittest.TestCase):

    def test_calculate_salary(self):
        result= calculate_salary(30000,5000)
        self.assertEqual(result,35000)

    def test_calculate_annual_salary(self):
        result= calculate_annual_salary(40000)
        self.assertEqual(result,480000)

    def test_is_eligible_for_bonus(self):
        result= is_eligible_for_bonus(90)
        self.assertEqual(result,True)

if __name__ == "__main__":
    unittest.main()