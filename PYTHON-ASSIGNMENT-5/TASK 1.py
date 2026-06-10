# Create dictionary of student marks
student_marks = {
    "Alice": 85,
    "Bob": 78,
    "Charlie": 92
}

# Input student name
name = input("Enter the student name: ")

# Check and display marks
if name in student_marks:
    print(name, "marks:", student_marks[name])
else:
    print("Student not found") 