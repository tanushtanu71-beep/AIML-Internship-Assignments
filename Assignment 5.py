# Student Data Manager

students = {}

total_marks = 0
topper_name = ""
topper_marks = 0
for i in range(5):
    name = input("Enter  student name: ")
    marks = int(input("Enter marks: "))

    students[name] = marks
    total_marks = total_marks + marks


    if marks > topper_marks:
        topper_marks = marks
        topper_name = name


average = total_marks / 5

print("\nStudent Grades:")
for name, marks in students.items():

    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 50:
        grade = "C"
    else:
        grade = "F"

    print(name, ":", marks, "Grade:", grade)


print("\nTopper:", topper_name, "with", topper_marks, "marks")
print("Class Average:", average)