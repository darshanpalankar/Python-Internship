"""
Write a program that prints the multiplication table 
of any number the user enters, using a for loop.
"""

number = int(input("Enter a number : "))

print("Multiplication Table of ", number)
for i in range(1, 11):
    print(f"{number} x {i} = ", number * i)
