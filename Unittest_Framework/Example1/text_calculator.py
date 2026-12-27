import unittest
from calculator import add, substract, multiply

class TestCalculator(unittest.TestCase):

    def test_addition(slef):
        result=add(10,20)
        slef.assertEqual(result,30) # the assertEqual check the actual result valud is equal to 30 or expected value.

    def test_substraction(self):
        result=substract(20,10)
        self.assertEqual(result,10)

    def test_multiplication(self):
        result=multiply(5,4)
        self.assertEqual(result,20)

if __name__ == "__main__":
    unittest.main() # it discovers and runs the tests in the current module, then displays the results.


# the basic test case structure in unittest:
    '''import unittest

    class TestExample(unittest.TestCase):

        def test_something(self):

            # Arrange
            # Prepare input data

            # Act
            # Execute the function

            # Assert
            # Verify the expected result'''

# The given structure is commonly known as AAA( Arange, Act, Assert)

