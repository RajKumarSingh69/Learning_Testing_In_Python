# Assertion: It is a statement which check given statement is correct or not
# if error happens then given error with given msg 
# if not then it continue the exectuion.

'''age= int (input("Entere your age: "))

assert age >=18, " Age is not greater than 18 here " # this is error msg it means 
                                                    # if error comes if shows
                                        
def calculate_total(price, quantity):
    return price * quantity


result = calculate_total(100, 5)

assert result == 500
a= input("Enter name")
assert result > 0
assert isinstance(result, int)

print("All checks passed!")
print(a)'''

# Assertion example in a sample testing code 
def multiply(a, b):
    return a * b

# test cases
assert multiply(2, 3) == 6
assert multiply(5, 4) == 20
assert multiply(10, 0) == 0

print("All test cases are passed here")