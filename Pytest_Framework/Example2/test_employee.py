from employee import Employee


def test_employee_name():

    employee = Employee("Raj", 30000)

    assert employee.get_name() == "Raj"


def test_employee_salary():

    employee = Employee("Raj", 30000)

    assert employee.get_salary() == 30000


def test_high_salary():

    employee = Employee("Rahul", 60000)

    assert employee.is_high_salary() == True


def test_low_salary():

    employee = Employee("Raj", 30000)

    assert employee.is_high_salary() == False
