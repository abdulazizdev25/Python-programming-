# Student Grade Calculator
# Beginner Python project

name = "Ali"
marks = 75

print("=== Student Grade Calculator ===")
print("Student Name:", name)
print("Marks:", marks)

if marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >= 50:
    grade = "D"
else:
    grade = "F"

print("Grade:", grade)
