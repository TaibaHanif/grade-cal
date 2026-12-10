# GPA Calculator - Python Camp Mini Project
# Created by: [Your Name]

print("=== GPA CALCULATOR ===")
print("Welcome! Let's calculate your GPA")
print("----------------------")

num = int(input("How many subjects do you have? "))

total_points = 0
total_credits = 0

for i in range(num):
    print(f"\nSubject {i+1}:")
    subject = input("Enter subject name: ")
    marks = float(input(f"Enter marks for {subject} (0-100): "))
    credit = int(input(f"Enter credit hours for {subject} (e.g. 3): "))

    # Marks to Grade Point
    if marks >= 85:
        gp = 4.0
        grade = "A"
    elif marks >= 75:
        gp = 3.0
        grade = "B"
    elif marks >= 65:
        gp = 2.0
        grade = "C"
    elif marks >= 50:
        gp = 1.0
        grade = "D"
    else:
        gp = 0.0
        grade = "F"

    print(f"{subject}: Marks {marks} = Grade {grade} = {gp} points")
    total_points = total_points + (gp * credit)
    total_credits = total_credits + credit

gpa = total_points / total_credits

print("\n----------------------")
print(f"Your GPA is: {gpa:.2f} / 4.0")

if gpa >= 3.5:
    print("Excellent! Keep it up!")
elif gpa >= 3.0:
    print("Great job! You are doing well!")
elif gpa >= 2.0:
    print("Good, you can do even better!")
else:
    print("Don't give up, keep trying!")



