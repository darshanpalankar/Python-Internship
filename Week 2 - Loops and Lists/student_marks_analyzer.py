"""
Store the names and marks of 10 students in lists and print the topper,
the lowest scorer, the class average and how many students scored above average.

"""

names = []  # Stores the Names of the students
marks = []  # Stores the Marks of the students

# Gets the Names and Marks of the STudents
for i in range(10):
    name  = input(f"Enter the name of Student {i+1} : ")
    score = float(input(f"Enter marks of Student {name} : "))

    names.append(name)
    marks.append(score)

highest_score = max(marks)          # Stores the Highest Marks
lowest_score = min(marks)           # Stores the Lowest Marks
average = sum(marks) / len(marks)   # Calculate and Store the average of class

toppers = []      # Stores the Name of Highest Score Students
for i in range(len(marks)):
    if marks[i] == highest_score:
        toppers.append(names[i])

lowest_scorers = [] # Stores the Name of Lowest Score Students
for j in range(len(marks)):
    if marks[i] == lowest_score:
        lowest_scorers.append(names[i])

above_average = 0 # Count the number of students has score is greater the average
for score in marks:
    if score > average:
        above_average += 1

print(f"Toppers : {', '.join(toppers)} ({highest_score})")
print(f"Lowest Scorers : {', '.join(lowest_scorers)} ({lowest_score})")
print(f"Class average : {average}")
print(f"No. of Students above average : {above_average}")