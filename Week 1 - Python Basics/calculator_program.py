"""
Write a program that asks for two numbers and an operator (+, -, *, /)
and prints the answer, showing an error message when dividing by zero.
"""

x = float(input("Enter First Number      : "))
opr = input("Enter Operator (+, -, *, /) : ")
y = float(input("Enter Second Number     : "))

if opr == "+":
  print("Addition : ", x + y)
elif opr == "-":
  print("Subtraction : ", x - y)
elif opr == "*":
  print("Multiplication : ", x * y)
elif opr == "/":
  if y == 0:
    print("\nERROR : Number can't be divided by Zero")
  else:
    print("Division : ", x / y)
else:
  print("Invalid Operator, Please Try Again!")
