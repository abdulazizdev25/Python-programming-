# Student Grade Calculator
# A small beginner Python project.

print("=== Student Grade Calculator ===")

name = input("Enter student name: ")

try:
    marks = float(input("Enter marks (0-100): "))

    if marks < 0 or marks > 100:
        print("Please enter marks between 0 and 100.")
    else:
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

        print("\n--- Result ---")
        print("Student:", name)
        print("Marks:", marks)
        print("Grade:", grade)

except ValueError:
    print("Invalid input. Please enter marks as a number.")
