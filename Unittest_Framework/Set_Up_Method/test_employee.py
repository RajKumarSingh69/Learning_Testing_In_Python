import unittest
from employees import Employee

class TestEmployee (unittest.TestCase):

    def setUp(self):
        print("Initalizing setup")
        self.employee=Employee("Raj",30000)

    def test_employee_name(self):
        self.assertEqual(self.employee.get_name(),"Raj")

    def test_employee_salary(self):
        self.assertEqual(self.employee.get_salary(), 30000)

if __name__ == "__main__":
    unittest.main()