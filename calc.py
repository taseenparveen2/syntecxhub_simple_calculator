import math

num1 = input("Enter your number: ")
operator = input("Enter your operator: ")
num2 = input("Enter next number: ")

num1 = float(num1)
num2 = float(num2)


if operator == "+":
    result = num1 + num2

elif operator == "-":
    result = num1 - num2

elif operator == "*":
    result == num1 * num2

elif operator == "/":
    result = num1 / num2

else:
    print("Number or operator is invalid")


print(num1, operator, num2, '=', result)
