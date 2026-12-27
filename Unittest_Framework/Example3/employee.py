# In this example, i will user basic oops concept with unittest.

class Employee:

    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

    def anual_salary(self):
        return self.salary *12
    