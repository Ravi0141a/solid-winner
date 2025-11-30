#   Task 1: Perform Basic Mathematical Operations
# Problem Statement: Write a Python program that does the following:
# 1.  Takes two numbers as input from the user.
# 2.  Performs the basic mathematical operations on these two numbers:
# o	Addition
# o	Subtraction
# o	Multiplication
# o	Division

num1 = float(input("Enter first number :  "))
num2 = float(input("Enter second number :  "))

A = num1 + num2
S = num1 - num2
M = num1 * num2
D = num1 / num2

print('Addition: ' , A)
print('Subtraction: ' , S)
print('Multiplication: ' , M)
print('Division: ' , round(D,2))