# def function_name(parameter):
# body of the function
# return value optiopnal

# exmple:
def square(n):  # here we are declare the variable
    return n * n  # multip the variable
result = square(5)  # calling the function and assign the variable value
print(result)  # print the output
print('=====================================================')
# ============================================================#

print('DEFINING FUNCTION')
# problem 1:
print('problem1:Write a function called say_hello() that prints welcome to python')
def say_hello():  # there you are going fun name has say_hello
    print('Welcome to python !')  # print the value
say_hello()  # call the function

# problem 2:
print('problem2:Write a function called add(a, b) that returns the sum of two numbers')
def add(a, b):  # declarining the variable a,b
    return a + b  # add the both var
result = add(2, 5)  # there we are call var value
print(result)  # print the output

# problem 3:
print('problem 3:What is the output of a function that has no return statement? Write a function to verify this')
def hello():  # declare the function
    print('HI')  # Print HI when the function is called
X = hello()  # Call the function and store its returned value in x
# Since there is no return statement, x gets None
print(X)  # Print the value stored in x

# problem 4:
print('problem 4:Write a function area_of_rectangle(length, width) that returns length * width. Call it withvalues 6 and 4.')
def AOR(length, width):  # here we are declare the variable
    return length * width  # multip the variable
R = AOR(6, 4)  # calling the function and assign the variable value
print(R)  # Print the value stored in R
print('=============================================================')

print('PARMETER')
print('problem 1:Write a function multiply(a, b, c) that returns the product of three numbe')
def fun(a, b, c):
    return a * b * c
R = fun(2, 4, 6)
print(R)

print('problem 2:Create a function describe_pet(animal, name) that prints: My animal is named name')
def describe_pet(animal, name):
    print("My animal", animal, "is named", name)
describe_pet("Dog","Rock")  # will call function varible if it in words or name must be inside quotes because they are strings.

###print('problem 3:What happens if you call a function with fewer arguments than parameters? Try it and note the error.')

##def fun (a):
###  print("hello")###
###fun("nana",23)# o/p :will be error it will be :takes 0 positional arguments but 2 were given###

print('problem 4: Write a function power(base, exponent) that returns base raised to exponent using the ** operator..')
def power(base, exponent):
    return base ** exponent
S = power(2, 3)
print(S)

print('problem 5:Create a function full_name(first, middle, last) that returns the full name as a singlestring...')
def fullname(frist, middle, last):
    print(frist, middle, last)
fullname("Vigneshwar", "Reddy", "Gangidi")  # will call function varible if it in words or name must be inside quotes because they are strings.