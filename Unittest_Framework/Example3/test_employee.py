import unittest
from employee import Employee

class TestEmployee(unittest.TestCase):

    def test_employee_name(self):
        employee=Employee("Raj",30000)
        self.assertEqual(employee.name,"Raj")

    def test_monthly_salary(self):
        employee= Employee("Raj",30000)
        self.assertEqual(employee.salary,30000)

    def test_annual_salary(self):
        employee=Employee("Raj",30000)
        self.assertEqual(employee.anual_salary(),360000)

if __name__ == "__main__":
    unittest.main()

