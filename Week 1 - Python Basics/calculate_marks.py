"""
Write a program that takes a student's marks in 5 subjects and prints the total,
percentage and grade (A, B, C, D or Fail).
"""

# Total Subjects are 5
# Each subject is of 100 marks
# Total Marks = 5 * 100

# Get the input of marks of 5 Subjects one by one

marathi = int(input("Enter Marks of Marathi : "))
hindi = int(input("Enter Marks of Hindi : "))
english = int(input("Enter marks of English : "))
mathematics = int(input("Enter Marks of Mathematics : "))
science = int(input("Enter Marks of Science : "))

total_marks = 5 * 100 # Total Marks = Sum of all Subjects
total_marks_obtained = marathi + hindi + english + mathematics + science

percentage = (total_marks_obtained / total_marks) * 100

# Displays the Total Marks and Percentage
print("\nTotal Marks : ", total_marks_obtained)
print("Percentage : ", percentage)


# Conditions to Check the Grade
if percentage >= 85:
  print("Grade : A")
elif percentage >= 75 and percentage < 85:
  print("Grade : B")
elif percentage >= 65 and percentage < 75:
  print("Grade : C")
elif percentage >= 55 and percentage < 65:
  print("Grade : D")
elif percentage < 35:
  print("Fail")
else:
  print("Error : Something Went Wrong!")